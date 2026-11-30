"""Area 05 (Istruzione): equità della scuola per gruppo. Chi sei conta: disabilità, origine migratoria, genere, lingua.

Metodo. Tre blocchi.
1. Tavole ISTAT scaricate in automatico (file Excel allegato a «L'inclusione scolastica degli alunni con disabilità,
   a.s. 2024-2025», 27 maggio 2026): quota di alunni con disabilità sugli iscritti dal 2014/15 (fonte MIM) e, per
   regione, docenti per il sostegno presi dalle liste curricolari (cioè senza specializzazione), docenti non ancora
   assegnati al 10 ottobre, alunni per assistente all'autonomia e alla comunicazione, scuole accessibili per la
   disabilità motoria, alunni con altri bisogni educativi speciali.
2. Serie Eurostat scaricate in automatico: abbandono precoce 18-24 anni per cittadinanza e sesso (edat_lfse_01);
   laureate e laureati nelle discipline STEM per sesso (educ_uoe_grad02), con la quota di donne calcolata qui.
3. Tabelle trascritte a mano da PDF ufficiali, perché non esistono in formato aperto. I valori sono copiati senza
   modifiche; ogni tabella riporta fonte e pagina; le sole elaborazioni sono indicate come stime nella nota:
   - ISTAT, Statistica report «L'inclusione scolastica degli alunni con disabilità», a.s. 2024-2025, pp. 1-12;
   - MIM, Focus «Alunni con disabilità aa.ss. 2021/22-2022/23», par. 2.1-2.2 (docenti per il sostegno di ruolo e a
     tempo determinato);
   - MIM, «Principali dati della scuola - Focus avvio anno scolastico 2024/2025», tab. 11 e 13 (alunni con
     cittadinanza non italiana attesi, posti di sostegno e posti in deroga per regione);
   - MIM, Ufficio di statistica, «Gli alunni con cittadinanza non italiana, a.s. 2022/2023» (agosto 2024), tav. 1, 7,
     8, 27, 31 e graf. 15 (ultimo notiziario nazionale pubblicato);
   - INVALSI, Rapporto prove INVALSI 2026 (16 luglio 2026), capp. 2-6 (stime a parità di condizioni), par. 8.2 e
     tav. 9.2;
   - INVALSI, PISA 2025, Sintesi dei risultati (settembre 2026), pp. 11-12;
   - MIM, portale Scuola in ospedale, scheda dati a.s. 2017/18 (unico dato nazionale pubblicato).

Esecuzione: python 05d_scuola_gruppi.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive dati/serie/05d_*.csv e le registra in _registro_05d.csv.
Limiti: l'origine migratoria si misura con la cittadinanza (MIM) o con il luogo di nascita (INVALSI): i due insiemi
non coincidono. Gli alunni con disabilità sono quelli con insegnante per il sostegno, non tutte le persone con
disabilità in età scolare. I posti in deroga 2024/25 del Focus MIM sono provvisori (dato al 5/9, in aggiornamento).
"""
from __future__ import annotations

import io
import re
import sys
import unicodedata
import warnings

import pandas as pd
import requests

from fonti import eurostat, salva

AREA = "05d"

URL_ISTAT_REP = "https://www.istat.it/wp-content/uploads/2026/05/Statistica-Report_Alunni-con-disabilita_AS-24-25.pdf"
URL_ISTAT_XLS = "https://www.istat.it/wp-content/uploads/2026/05/Tavole-alunni-con-disabilita-as.-2024-25.xlsx"
URL_MIM_FOCUS_DIS = "https://www.mim.gov.it/documents/20182/8938897/Focus_Alunni+con+disabilit%C3%A0+aa.ss.202122_202223.pdf"
URL_MIM_AVVIO = ("https://www.mim.gov.it/documents/20182/8426729/"
                 "Principali+dati+della+scuola+-+Focus+avvio+anno+scolastico+2024-2025.pdf")
URL_MIM_CNI = "https://immigrazione.it/docs/2024/alunni-non-italiani-22-23.pdf"  # copia integrale del notiziario MIM
URL_INVALSI = "https://invalsi-areaprove.cineca.it/docs/2026/Rilevazioni_Nazionali/Rapporto/Rapporto_Prove_INVALSI_2026.pdf"
URL_PISA = "https://www.invalsi.it/wp-content/uploads/2026/09/PISA_2025_Sintesi-risultati.pdf"
URL_SIO = "https://scuolainospedale.mim.gov.it/sio/assets/PDF/91eccb5d69/Dati.pdf"

NOTA_TRASCR = "trascritto a mano dal PDF ufficiale; valori copiati senza modifiche"


def _salva(righe: list[dict] | pd.DataFrame, nome: str, fonte: str, url: str, nota: str) -> pd.DataFrame:
    df = righe if isinstance(righe, pd.DataFrame) else pd.DataFrame(righe)
    salva(df, nome, fonte, url, nota, area=AREA)
    print(f"  {nome}: {len(df)} righe")
    return df


# --- 1. Tavole ISTAT (Excel) -----------------------------------------------------------------------------------

def _chiave_regione(s: str) -> str:
    """Nome di regione normalizzato, per unire tavole che scrivono i nomi in modo diverso."""
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z]+", " ", s).strip()
    for k, v in {"valle d": "Valle d'Aosta", "bolzano": "Bolzano", "trento": "Trento", "friuli": "Friuli-Venezia Giulia",
                 "emilia": "Emilia-Romagna"}.items():
        if s.startswith(k) or k in s:
            return v
    return s.title()


def _tavola(xls: pd.ExcelFile, foglio: str, colonna: int, nome_val: str, prima_riga: str) -> pd.DataFrame:
    d = xls.parse(foglio, header=None)
    inizio = d.index[d[0].astype(str).str.strip().str.lower() == prima_riga.lower()][0]
    righe = []
    for _, r in d.loc[inizio:].iterrows():
        nome = str(r[0]).strip()
        if nome.startswith("Fonte") or nome == "nan":
            break
        if pd.isna(pd.to_numeric(r[colonna], errors="coerce")):
            continue  # riga di intestazione
        righe.append({"regione": _chiave_regione(nome), nome_val: round(float(r[colonna]), 1)})
    return pd.DataFrame(righe)


def istat_tavole() -> None:
    r = requests.get(URL_ISTAT_XLS, headers={"User-Agent": "Mozilla/5.0 (GovernAI ricerca)"}, timeout=180)
    r.raise_for_status()
    warnings.filterwarnings("ignore", module="openpyxl")  # intestazioni di pagina del file ISTAT non leggibili
    xls = pd.ExcelFile(io.BytesIO(r.content))

    t1 = xls.parse("Tavola 1", header=None)
    inizio = t1.index[t1[0].astype(str).str.startswith("a.s.")][0]
    serie = t1.loc[inizio:inizio + 30]
    serie = serie[serie[0].astype(str).str.startswith("a.s.")]
    serie = pd.DataFrame({"anno_scolastico": serie[0].str.replace("a.s.", "", regex=False).str.replace("*", "", regex=False),
                          "infanzia": serie[1], "primaria": serie[2], "secondaria_1": serie[3], "secondaria_2": serie[4],
                          "totale": serie[5]})
    _salva(serie, "05d_disabilita_quota_iscritti", "ISTAT su dati MIM, Tavole alunni con disabilità a.s. 2024-25, tav. 1",
           URL_ISTAT_XLS, "alunni con disabilità per 100 iscritti, scuole statali e non statali; 2024/25 provvisorio")

    t2 = _tavola(xls, "Tavola 2", 5, "docenti_sostegno_non_specializzati_pct", "REGIONE")
    t3 = _tavola(xls, "Tavola 3", 5, "docenti_sostegno_non_assegnati_10ott_pct", "REGIONE")
    t4 = _tavola(xls, "Tavola 4", 1, "alunni_per_assistente_aec", "Piemonte")
    t9 = _tavola(xls, "Tavola 9", 1, "scuole_accessibili_motoria_pct", "Piemonte")
    t9b = _tavola(xls, "Tavola 9", 7, "scuole_segnali_visivi_sordi_pct", "Piemonte")
    t11 = _tavola(xls, "Tavola 11", 5, "alunni_bes_non_disabili_pct", "Piemonte")
    reg = t2.merge(t3, on="regione", how="outer").merge(t4, on="regione", how="outer") \
            .merge(t9, on="regione", how="outer").merge(t9b, on="regione", how="outer") \
            .merge(t11, on="regione", how="outer")
    _salva(reg, "05d_sostegno_regioni", "ISTAT, Tavole alunni con disabilità a.s. 2024-25, tav. 2, 3, 4, 9, 11", URL_ISTAT_XLS,
           "a.s. 2024/25; non specializzati = docenti per il sostegno presi dalle liste curricolari, per 100; "
           "non assegnati al 10/10/2024, per 100; alunni con disabilità per assistente all'autonomia e comunicazione "
           "(AEC, pagato dai Comuni); scuole accessibili per 100 scuole (la quota restante comprende le non rispondenti); "
           "alunni con altri bisogni educativi speciali (DSA, svantaggio; esclusa la disabilità) per 100 alunni")


# --- 2. Serie Eurostat ----------------------------------------------------------------------------------------

def eurostat_serie() -> None:
    d = eurostat("edat_lfse_01", since="2015", geo=["IT", "EU27_2020"], wstatus="POP", age="Y18-24", unit="PC",
                 citizen=["NAT", "FOR", "TOTAL"])
    d = d.drop(columns=[c for c in ("freq", "wstatus", "age", "unit") if c in d.columns])
    salva(d, "05d_elet_cittadinanza", "Eurostat edat_lfse_01", d.attrs.get("url", ""),
          "% 18-24 anni con al massimo la licenza media e fuori da istruzione e formazione, per cittadinanza "
          "(NAT italiana, FOR straniera) e sesso", area=AREA)
    print(f"  05d_elet_cittadinanza: {len(d)} righe")

    g = eurostat("educ_uoe_grad02", since="2015", geo=["IT", "EU27_2020"], isced11="ED5-8",
                 iscedf13=["F05", "F06", "F07"], sex=["F", "T"])
    p = g.pivot_table(index=["geo", "time", "iscedf13"], columns="sex", values="valore").reset_index()
    stem = p.groupby(["geo", "time"])[["F", "T"]].sum().reset_index().assign(iscedf13="STEM (F05+F06+F07)")
    p = pd.concat([p, stem], ignore_index=True)
    p["quota_donne_pct"] = (p["F"] / p["T"] * 100).round(1)
    p = p.rename(columns={"F": "laureate", "T": "laureati_totale"}).sort_values(["iscedf13", "geo", "time"])
    salva(p, "05d_stem_laureate", "Eurostat educ_uoe_grad02", g.attrs.get("url", ""),
          "laureati ISCED 5-8 per campo: F05 scienze naturali, matematica e statistica; F06 ICT; F07 ingegneria e "
          "architettura; quota di donne calcolata da GovernAI", area=AREA)
    print(f"  05d_stem_laureate: {len(p)} righe")


# --- 3. Tabelle trascritte da PDF ------------------------------------------------------------------------------

def disabilita_istat() -> None:
    """ISTAT, a.s. 2024-25: indicatori nazionali e per ripartizione (pp. 1-12 del report)."""
    R = [  # indicatore, Nord, Centro, Mezzogiorno, Italia, unità, pagina
        ("Alunni con disabilità (migliaia)", None, None, None, 377, "migliaia", 2),
        ("Alunni con disabilità per 100 iscritti", None, None, None, 4.8, "%", 2),
        ("Maschi ogni 100 femmine tra gli alunni con disabilità", None, None, None, 236, "rapporto", 2),
        ("Docenti per il sostegno (migliaia, statali e non statali)", None, None, None, 261, "migliaia", 3),
        ("Alunni per docente per il sostegno, scuola statale", None, None, None, 1.4, "rapporto", 3),
        ("Ore settimanali di sostegno per alunno", 14.3, None, 17.4, 15.8, "ore", 3),
        ("Famiglie con ricorso al TAR per più ore di sostegno", 2.9, None, 5.3, 3.8, "%", 3),
        ("Docenti per il sostegno specializzati", None, None, None, 78, "%", 3),
        ("Docenti per il sostegno senza specializzazione", 32, None, 11, 22, "%", 3),
        ("Docenti per il sostegno non assegnati all'inizio dell'anno", 25.8, 22.8, 18.6, 22.3, "%", 3),
        ("Docenti per il sostegno non assegnati al 10 ottobre", 11.5, 10.5, 8.7, 10.2, "%", 3),
        ("Alunni che hanno cambiato docente per il sostegno rispetto all'anno prima", None, None, None, 58, "%", 4),
        ("Alunni che hanno cambiato docente per il sostegno (anno prima, durante o entrambi)", None, None, None, 59.7, "%", 1),
        ("Assistenti all'autonomia e alla comunicazione (migliaia)", None, None, None, 85, "migliaia", 4),
        ("Alunni per assistente all'autonomia e alla comunicazione", 4.5, 3.4, 4.0, 4.0, "rapporto", 4),
        ("Alunni che avrebbero bisogno dell'assistente e non lo hanno", None, None, 4.9, 4.3, "%", 4),
        ("Alunni senza l'assistenza necessaria (assistente AEC o igienico-personale)", None, None, None, 18, "migliaia", 4),
        ("Alunni che avrebbero bisogno di un ausilio didattico di cui non dispongono", None, None, None, 31, "%", 6),
        ("Alunni per cui il PEI non era pronto al 31 ottobre", None, None, None, 17, "%", 9),
        ("Alunni con PEI coerente con un progetto di vita", None, None, None, 40, "%", 9),
        ("Alunni senza progetto di vita formalizzato", None, None, None, 55, "%", 9),
        ("Alunni di secondaria II grado con percorso non equipollente (niente diploma)", None, None, None, 37, "%", 10),
        ("Alunni che partecipano alle gite con pernottamento", None, None, 46, 59, "%", 8),
        ("Alunni con attività di sostegno solo individuale, fuori dal gruppo classe", None, None, None, 19, "%", 7),
        ("Scuole accessibili per la disabilità motoria", 44.4, 41.7, 34.8, 40.1, "%", 12),
        ("Scuole con segnalazioni visive per sordi", 19.7, 17.3, 12.7, 16.5, "%", 12),
        ("Scuole con mappe a rilievo e percorsi tattili", 1.0, 1.1, 1.3, 1.2, "%", 12),
        ("Scuole che hanno fatto lavori contro le barriere nell'anno", None, None, None, 12, "%", 12),
        ("Scuole con postazioni informatiche adattate in classe (2018/19: 37)", None, None, None, 49.7, "%", 5),
    ]
    righe = [{"indicatore": i, "nord": n, "centro": c, "mezzogiorno": m, "italia": it, "unita": u, "pagina": p}
             for i, n, c, m, it, u, p in R]
    _salva(righe, "05d_disabilita_indicatori", "ISTAT, L'inclusione scolastica degli alunni con disabilità, a.s. 2024-2025",
           URL_ISTAT_REP, NOTA_TRASCR + "; a.s. 2024/25; scuole statali e non statali salvo diversa indicazione")


def sostegno_mim() -> None:
    """MIM: docenti per il sostegno di ruolo e a tempo determinato; posti di sostegno e in deroga per regione."""
    righe = [
        {"anno_scolastico": "2015/2016", "docenti_sostegno": None, "tempo_indeterminato": None, "tempo_determinato": None,
         "quota_ruolo_pct": 70.6, "alunni_per_posto_sostegno": None},
        {"anno_scolastico": "2009/2010", "docenti_sostegno": None, "tempo_indeterminato": None, "tempo_determinato": None,
         "quota_ruolo_pct": None, "alunni_per_posto_sostegno": 2.09},
        {"anno_scolastico": "2022/2023", "docenti_sostegno": 217796, "tempo_indeterminato": 88498,
         "tempo_determinato": 129298, "quota_ruolo_pct": 40.6, "alunni_per_posto_sostegno": 1.41},
    ]
    _salva(righe, "05d_sostegno_contratti", "MIM, Focus Alunni con disabilità aa.ss. 2021/22-2022/23, par. 2.1-2.2, graf. 12, 17, 18",
           URL_MIM_FOCUS_DIS, NOTA_TRASCR + "; scuola statale, esclusi Trento, Bolzano e Aosta; tempo determinato = "
           "supplenti annuali e fino al termine delle attività didattiche")

    T13 = {  # regione: (posti di sostegno compreso potenziamento, posti in deroga)
        "Piemonte": (7838, 9294), "Lombardia": (18972, 7146), "Veneto": (8106, 4912), "Friuli-Venezia Giulia": (1730, 999),
        "Liguria": (2908, 950), "Emilia-Romagna": (7841, 6424), "Toscana": (6511, 7344), "Umbria": (1754, 2615),
        "Marche": (3300, 3381), "Lazio": (13660, 8720), "Abruzzo": (3249, 3080), "Molise": (783, 347),
        "Campania": (15765, 1854), "Puglia": (10357, 2485), "Basilicata": (1229, 479), "Calabria": (4661, 3599),
        "Sicilia": (13954, 11595), "Sardegna": (3552, 3859), "Italia": (126170, 79083)}
    d = pd.DataFrame([{"regione": k, "posti_organico": a, "posti_deroga": b, "posti_totali": a + b} for k, (a, b) in T13.items()])
    d["quota_deroga_pct"] = (d.posti_deroga / d.posti_totali * 100).round(1)
    _salva(d, "05d_posti_sostegno_regioni", "MIM, Principali dati della scuola - Focus avvio a.s. 2024/2025, tab. 13",
           URL_MIM_AVVIO, NOTA_TRASCR + "; scuole statali; posti in deroga al 5/9/2024, provvisori e sottostimati "
           "(a consuntivo il MIM ne conta circa 125.000 secondo Tuttoscuola); quota deroga calcolata da GovernAI")


def cittadinanza_mim() -> None:
    """MIM, notiziario alunni con cittadinanza non italiana 2022/23 e Focus avvio 2024/25."""
    T1 = {"2012/2013": (786775, 8.8), "2014/2015": (814208, 9.2), "2016/2017": (826091, 9.4), "2018/2019": (857729, 10.0),
          "2019/2020": (876801, 10.3), "2020/2021": (865388, 10.3), "2021/2022": (872360, 10.6),
          "2022/2023": (914860, 11.2)}
    T7 = {"2018/2019": (553176, 64.5), "2019/2020": (573845, 65.4), "2020/2021": (577071, 66.7),
          "2021/2022": (588986, 67.5), "2022/2023": (598745, 65.4)}
    T8 = {"2018/2019": 22984, "2019/2020": 22701, "2020/2021": 16010, "2021/2022": 19214, "2022/2023": 29186}
    righe = [{"anno_scolastico": a, "alunni_cni": n, "quota_su_iscritti_pct": q, "nati_in_italia": T7.get(a, (None,))[0],
              "nati_in_italia_pct_cni": T7.get(a, (None, None))[1], "entrati_per_la_prima_volta": T8.get(a),
              "ambito": "scuole statali e non statali"} for a, (n, q) in T1.items()]
    righe.append({"anno_scolastico": "2024/2025", "alunni_cni": 864425, "quota_su_iscritti_pct": 12.2, "nati_in_italia": None,
                  "nati_in_italia_pct_cni": None, "entrati_per_la_prima_volta": None,
                  "ambito": "solo scuole statali, valore atteso (Focus avvio 2024/25, tab. 11)"})
    _salva(righe, "05d_cni_serie", "MIM, Gli alunni con cittadinanza non italiana a.s. 2022/2023, tav. 1, 7, 8; Focus avvio 2024/25",
           URL_MIM_CNI, NOTA_TRASCR + "; CNI = cittadinanza non italiana; 2024/25 stimato dal MIM su anni precedenti, "
           "solo statali, quota calcolata su 7.073.587 iscritti statali")

    rit = [
        {"gruppo": "Italiani", "ordine": "Tutti", "ritardo_pct": 7.9}, {"gruppo": "CNI", "ordine": "Tutti", "ritardo_pct": 26.4},
        {"gruppo": "Italiani", "ordine": "Secondaria II grado", "ritardo_pct": 16.0},
        {"gruppo": "CNI", "ordine": "Secondaria II grado", "ritardo_pct": 48.0},
        {"gruppo": "CNI 10 anni", "ordine": "Primaria", "ritardo_pct": 12.6},
        {"gruppo": "CNI 14 anni", "ordine": "-", "ritardo_pct": 30.0},
        {"gruppo": "CNI 15 anni", "ordine": "-", "ritardo_pct": 46.7},
        {"gruppo": "CNI 18 anni", "ordine": "-", "ritardo_pct": 53.0},
        {"gruppo": "CNI 18 anni, maschi", "ordine": "-", "ritardo_pct": 59.0},
        {"gruppo": "CNI 18 anni, femmine", "ordine": "-", "ritardo_pct": 47.4},
        {"gruppo": "CNI 18 anni, a.s. 2014/15", "ordine": "-", "ritardo_pct": 72.6},
    ]
    _salva(rit, "05d_cni_ritardo", "MIM, Gli alunni con cittadinanza non italiana a.s. 2022/2023, graf. 14-15, tav. 31, pp. 52-55",
           URL_MIM_CNI, NOTA_TRASCR + "; a.s. 2022/23 salvo diversa indicazione; ritardo = almeno un anno rispetto all'età")

    per = [  # % iscritti al I anno 2023/24 per percorso, secondo il voto all'esame di III media 2022/23 (tav. 27)
        ("Italiani", "Tutti i voti", 57.5, 30.4, 11.7, 0.4), ("CNI", "Tutti i voti", 37.2, 41.3, 20.1, 1.3),
        ("Italiani", "Voto 8", 59.8, 32.9, 7.2, 0.1), ("CNI", "Voto 8", 49.0, 41.1, 9.5, 0.4),
        ("Italiani", "Voto 9", 79.8, 17.9, 2.3, 0.0), ("CNI", "Voto 9", 69.1, 27.4, 3.5, 0.1),
        ("Italiani", "Voto 6", 18.8, 42.5, 37.0, 1.7), ("CNI", "Voto 6", 16.3, 43.5, 37.2, 3.0),
        ("Italiani, femmine", "Tutti i voti", 70.8, 18.3, 10.5, 0.4), ("CNI, femmine", "Tutti i voti", 50.7, 29.5, 18.9, 0.9),
    ]
    _salva([{"gruppo": g, "voto_esame": v, "licei_pct": a, "tecnici_pct": b, "professionali_pct": c, "iefp_pct": d}
            for g, v, a, b, c, d in per], "05d_cni_scelte_percorso",
           "MIM, Gli alunni con cittadinanza non italiana a.s. 2022/2023, tav. 27", URL_MIM_CNI,
           NOTA_TRASCR + "; diplomati di III media 2022/23 iscritti al I anno 2023/24; quota di CNI con voto 6 o 7: 62,1% "
           "contro il 37,2% degli italiani (p. 46)")


def invalsi() -> None:
    """INVALSI 2026: divari stimati a parità di condizioni (sesso, regolarità, ESCS, territorio, indirizzo)."""
    D = [  # grado, materia, divario ragazze-ragazzi, prima generazione, seconda generazione, unità, pagina
        ("II primaria", "Italiano", 0.3, -19.1, -14.6, "punti percentuali", 17),
        ("II primaria", "Matematica", -3.6, -14.1, -12.4, "punti percentuali", 23),
        ("V primaria", "Italiano", 0.4, -16.2, -9.3, "punti percentuali", 34),
        ("V primaria", "Matematica", -7.3, -9.6, -5.3, "punti percentuali", 40),
        ("III secondaria I grado", "Italiano", 5.9, -22.9, -13.6, "punti scala INVALSI", 61),
        ("III secondaria I grado", "Matematica", -8.7, -13.0, -7.5, "punti scala INVALSI", 69),
        ("II secondaria II grado", "Italiano", 4.8, -13.8, -7.0, "punti scala INVALSI", 95),
        ("II secondaria II grado", "Matematica", -5.8, -6.4, -3.6, "punti scala INVALSI", 105),
        ("V secondaria II grado", "Italiano", 4.7, -8.3, -6.9, "punti scala INVALSI", 119),
        ("V secondaria II grado", "Matematica", -4.5, -2.1, -3.1, "punti scala INVALSI", 129),
    ]
    _salva([{"grado": g, "materia": m, "ragazze_meno_ragazzi": s, "prima_generazione": p1, "seconda_generazione": p2,
             "unita": u, "pagina": pg} for g, m, s, p1, p2, u, pg in D], "05d_invalsi_divari",
           "INVALSI, Rapporto prove INVALSI 2026, capp. 2-6", URL_INVALSI,
           NOTA_TRASCR + "; effetti stimati a parità delle altre condizioni rispetto a un allievo non di origine immigrata; "
           "nell'ultimo anno la popolazione è selezionata da chi ha già lasciato la scuola")

    E = [("Nativi", 77.0, 10.5, 6.2, 5.5, 0.8), ("Prima generazione", 40.5, 16.7, 16.9, 19.9, 6.0),
         ("Seconda generazione", 54.4, 17.9, 12.7, 13.0, 2.0), ("Totale", 73.2, 11.5, 7.3, 6.9, 1.1)]
    _salva([{"origine": o, "regolari_pct": a, "in_ritardo_pct": b, "abbandono_elet_pct": c, "iefp_pct": d, "emigrati_pct": e}
            for o, a, b, c, d, e in E], "05d_invalsi_coorte_2021",
           "INVALSI, Rapporto prove INVALSI 2026, tav. 9.2", URL_INVALSI,
           NOTA_TRASCR + "; condizione a giugno 2026 di chi ha fatto la prova di III media nel 2021; stime per prima e "
           "seconda generazione con incertezza statistica non trascurabile")

    I = [("Fine primo ciclo", "Maschi", 13.5), ("Fine primo ciclo", "Femmine", 11.1),
         ("Fine primo ciclo", "Italiani", 11.5), ("Fine primo ciclo", "Prima generazione", 22.5),
         ("Fine primo ciclo", "Seconda generazione", 10.3),
         ("Fine secondo ciclo", "Maschi", 7.8), ("Fine secondo ciclo", "Femmine", 4.8),
         ("Fine secondo ciclo", "Italiani", 5.7), ("Fine secondo ciclo", "Prima generazione", 5.9),
         ("Fine secondo ciclo", "Seconda generazione", 5.1), ("Fine secondo ciclo", "Professionali", 17.9),
         ("Fine secondo ciclo", "Licei", 2.6)]
    _salva([{"momento": m, "gruppo": g, "dispersione_implicita_pct": v} for m, g, v in I], "05d_invalsi_dispersione_implicita",
           "INVALSI, Rapporto prove INVALSI 2026, par. 8.2, pp. 184-188", URL_INVALSI,
           NOTA_TRASCR + "; dispersione implicita = sotto i livelli minimi in più prove; femmine fine secondo ciclo ricavato "
           "dal testo (maschi 7,8%, +3 punti)")

    P = [("Matematica", "ragazzi +17"), ("Problem solving computazionale", "ragazzi +22"), ("Lettura", "ragazze +28"),
         ("Scienze", "nessuna differenza significativa")]
    _salva([{"ambito": a, "divario_punti_pisa": v} for a, v in P], "05d_pisa2025_genere",
           "INVALSI, PISA 2025 - Sintesi dei risultati, p. 12", URL_PISA,
           NOTA_TRASCR + "; quindicenni, 2025; l'OCSE segnala che l'Italia non ha rispettato tutti gli standard di campionamento")


def altri_gruppi() -> None:
    righe = [
        {"servizio": "Scuola in ospedale", "anno_scolastico": "2017/2018", "studenti": 68900, "docenti": 740,
         "sezioni": "oltre 200", "ore": None},
        {"servizio": "Istruzione domiciliare", "anno_scolastico": "2017/2018", "studenti": 1306, "docenti": None,
         "sezioni": None, "ore": 64715},
    ]
    _salva(righe, "05d_scuola_ospedale_domicilio", "MIM, portale Scuola in ospedale, scheda dati", URL_SIO,
           NOTA_TRASCR + "; ultimo dato nazionale pubblicato; nessuna serie aggiornata disponibile")


def main() -> int:
    print("Tavole ISTAT (Excel)"); istat_tavole()
    print("Eurostat"); eurostat_serie()
    print("Trascrizioni da PDF"); disabilita_istat(); sostegno_mim(); cittadinanza_mim(); invalsi(); altri_gruppi()
    return 0


if __name__ == "__main__":
    sys.exit(main())
