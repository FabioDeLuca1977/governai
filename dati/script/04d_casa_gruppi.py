"""Area 04 (Casa): equità dell'abitare per gruppo. Chi sei conta: stranieri, giovani, anziani, persone con disabilità,
famiglie monoparentali e donne vittime di violenza, lavoratori stagionali, famiglie sfrattate, rom e sinti.

Metodo. Due blocchi.
1. Serie scaricate in automatico da Eurostat (indagine EU-SILC e popolazione residente):
   sovraffollamento, costo abitativo eccessivo (oltre il 40% del reddito) e titolo di godimento per cittadinanza (18+);
   giovani di 25-34 anni che vivono con i genitori, anche per condizione lavorativa, ed età media di uscita di casa;
   sovraffollamento, costo eccessivo, grave deprivazione abitativa e sottoutilizzo dell'alloggio per età;
   gli stessi indicatori per tipo di famiglia (genitore solo con figli, anziano solo, famiglie numerose);
   sovraffollamento per titolo di godimento; arretrati e rischio di povertà per grado di limitazione nelle attività;
   popolazione residente per cittadinanza e per età, per stimare la dimensione dei gruppi.
2. Tabelle trascritte a mano da fonti ufficiali o studi, perché non esistono in formato aperto (ogni riga riporta fonte
   e URL; i valori sono copiati senza modifiche, le sole elaborazioni sono indicate come stime):
   - Ministero dell'interno, procedure di rilascio di immobili ad uso abitativo (serie 2001-2024 ripresa da SICET-CISL;
     2025 da Il Fatto Quotidiano, che cita il Ministero);
   - ISTAT, Case rifugio e strutture residenziali per le vittime di violenza, anni 2023 e 2024;
   - ISTAT, Condizione abitativa degli anziani, Censimento permanente 2023 (prospetto 5: piano e ascensore);
   - studi sul mercato dell'affitto: Baldini e Federici (2011), test per corrispondenza in 41 città italiane; Città di
     Gent, test ripetuti 2015-2019; UNAR, Relazione al Parlamento 2024;
   - alloggi per studenti: CDP (2022) e MUR (comunicato del 2 settembre 2026);
   - insediamenti informali dei braccianti (Ministero del lavoro-ANCI 2022, PNRR M5C2 inv. 2.2) e insediamenti rom
     (Associazione 21 luglio, rapporto 2026);
   - «Dopo di noi» (L. 112/2016): seconda Relazione al Parlamento (dati al 31/12/2018);
   - che cosa funziona all'estero: Fack (2006) sull'incidenza dei sussidi all'affitto in Francia, Wohngeld in Germania
     (Destatis), garanzia Visale in Francia (Action Logement), agenzie sociali per l'affitto a Bruxelles.

Esecuzione: python 04d_casa_gruppi.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive dati/serie/04d_*.csv e le registra in _registro_04d.csv.
Limiti: EU-SILC intervista solo famiglie residenti in abitazioni: chi vive in insediamenti informali, strutture o
alloggi non dichiarati non è contato. I campioni di stranieri sono piccoli: le variazioni tra un anno e l'altro (per
esempio il calo degli stranieri in affitto dal 2023 al 2025) vanno lette con cautela.
"""
from __future__ import annotations

import sys

import pandas as pd

from fonti import eurostat, salva

AREA = "04d"
GEO = ["IT", "EU27_2020"]
GEO5 = ["IT", "EU27_2020", "DE", "FR", "ES"]
CITT = ["NAT", "EU27_2020_FOR", "NEU27_2020_FOR", "FOR"]
FAM = ["TOTAL", "A1", "A1_DCH", "A1_GE65", "A1_LT65", "A2_DCH_GE3", "A_GE2_DCH", "DCH", "NDCH"]


def _es(dataset: str, **filtri) -> pd.DataFrame:
    df = eurostat(dataset, **filtri)
    return df.drop(columns=[c for c in ("freq",) if c in df.columns])


def _salva_es(df: pd.DataFrame, nome: str, dataset: str, nota: str) -> pd.DataFrame:
    salva(df, nome, f"Eurostat {dataset}", df.attrs.get("url", ""), nota, area=AREA)
    return df


def _salva_tab(righe: list[dict], nome: str, fonte: str, url: str, nota: str) -> pd.DataFrame:
    df = pd.DataFrame(righe)
    salva(df, nome, fonte, url, nota, area=AREA)
    return df


# --- 1. Serie Eurostat ----------------------------------------------------------------------------------------

def stranieri() -> None:
    """Sovraffollamento, costo eccessivo e affitto per cittadinanza (popolazione di 18 anni e più)."""
    d = _es("ilc_lvho15", since="2015", geo=GEO, sex="T", age=["Y_GE18", "Y18-64"], citizen=CITT, unit="PC")
    _salva_es(d, "04d_stranieri_sovraffollamento", "ilc_lvho15",
              "% in abitazione sovraffollata per cittadinanza (NAT = italiani, NEU27_2020_FOR = extra UE, FOR = tutti gli stranieri)")
    d = _es("ilc_lvho25", since="2015", geo=GEO, sex="T", age="Y_GE18", citizen=CITT, unit="PC")
    _salva_es(d, "04d_stranieri_costo_eccessivo", "ilc_lvho25", "% con costo abitativo oltre il 40% del reddito disponibile, per cittadinanza")
    d = _es("ilc_lvps15", since="2015", geo=GEO, sex="T", age="Y_GE18", citizen=CITT, unit="PC")
    _salva_es(d, "04d_stranieri_titolo_godimento", "ilc_lvps15",
              "% proprietari (OWN) e in affitto o altro titolo (RENT) per cittadinanza; campione stranieri piccolo, cautela sul 2024-25")


def giovani() -> None:
    """Giovani che vivono con i genitori e età di uscita dalla casa dei genitori."""
    d = _es("ilc_lvps08", since="2010", geo=GEO5, sex=["T", "M", "F"], age=["Y18-34", "Y25-34"], unit="PC")
    _salva_es(d, "04d_giovani_con_genitori", "ilc_lvps08", "% di 18-34 e 25-34 anni che vivono con almeno un genitore")
    d = _es("ilc_lvps09", since="2015", geo=GEO, age="Y25-34", unit="PC")
    _salva_es(d, "04d_giovani_con_genitori_condizione", "ilc_lvps09",
              "composizione % dei 25-34enni che vivono con i genitori per condizione (EMP_FT = occupati a tempo pieno, UNE = disoccupati, EDUC = studenti)")
    d = _es("yth_demo_030", since="2005", geo=GEO5, sex=["T", "M", "F"], unit="AVG")
    _salva_es(d, "04d_eta_uscita_casa", "yth_demo_030", "età media stimata di uscita dalla casa dei genitori")


def per_eta() -> None:
    """Sovraffollamento, costo eccessivo, grave deprivazione e sottoutilizzo per classe d'età."""
    eta = ["TOTAL", "Y_LT18", "Y15-29", "Y25-29", "Y18-64", "Y_GE65"]
    d = _es("ilc_lvho05a", since="2015", geo=GEO, sex="T", rskpovth=["TOTAL", "A_60"], age=eta, unit="PC")
    _salva_es(d, "04d_sovraffollamento_eta", "ilc_lvho05a", "% in abitazione sovraffollata per età; A_60 = a rischio di povertà")
    d = _es("ilc_lvho07a", since="2015", geo=GEO, sex="T", rskpovth=["TOTAL", "A_60"], age=["TOTAL", "Y15-29", "Y18-64", "Y_GE65"], unit="PC")
    _salva_es(d, "04d_costo_eccessivo_eta", "ilc_lvho07a", "% con costo abitativo oltre il 40% del reddito, per età")
    d = _es("ilc_mdho06a", since="2015", geo=GEO, sex="T", rskpovth="TOTAL", age=["TOTAL", "Y15-29", "Y_LT18", "Y_GE65"], unit="PC")
    _salva_es(d, "04d_deprivazione_grave_eta", "ilc_mdho06a",
              "% in grave deprivazione abitativa (sovraffollamento più almeno un problema strutturale); rilevazione triennale dopo il 2020")
    d = _es("ilc_lvho50a", since="2015", geo=GEO5, sex="T", rskpovth="TOTAL", age=["TOTAL", "Y_GE65"], unit="PC")
    _salva_es(d, "04d_sottoutilizzo_eta", "ilc_lvho50a", "% in abitazione sottoutilizzata (più stanze del necessario), totale e 65+")


def per_famiglia() -> None:
    """Gli stessi indicatori per tipo di famiglia: genitore solo, anziano solo, famiglie numerose."""
    pezzi = []
    for ds, ind, anni in [("ilc_lvho05b", "sovraffollamento", "2015"), ("ilc_lvho07e", "costo oltre il 40% del reddito", "2015"),
                          ("ilc_mdho06b", "grave deprivazione abitativa", "2015")]:
        d = _es(ds, since=anni, geo=GEO, hhcomp=[h for h in FAM if not (ds == "ilc_lvho05b" and h == "TOTAL")], unit="PC")
        d.insert(0, "indicatore", ind)
        d["dataset"] = ds
        pezzi.append(d)
    d = pd.concat(pezzi, ignore_index=True)
    salva(d, "04d_tipo_famiglia", "Eurostat ilc_lvho05b, ilc_lvho07e, ilc_mdho06b", pezzi[0].attrs.get("url", ""),
          "% per tipo di famiglia: A1_DCH = un adulto con figli a carico (in gran parte madri sole), A1_GE65 = anziano solo, "
          "A2_DCH_GE3 = coppia con 3 figli o più", area=AREA)
    d = _es("ilc_lvho05c", since="2015", geo=GEO, unit="PC")
    _salva_es(d, "04d_sovraffollamento_titolo", "ilc_lvho05c",
              "% sovraffollamento per titolo: OWN_L proprietari con mutuo, OWN_NL senza mutuo, RENT_MKT affitto di mercato, RENT_FR affitto ridotto o gratuito")


def disabilita() -> None:
    """Arretrati su affitto, mutuo o bollette e rischio di povertà per grado di limitazione nelle attività."""
    d = _es("hlth_dm050", since="2015", geo=GEO, sex="T", age=["Y16-64", "Y_GE65"], lev_limit=["SEV", "SOME", "NONE"], unit="PC")
    _salva_es(d, "04d_disabilita_arretrati", "hlth_dm050", "% con arretrati su affitto, mutuo o bollette; SEV = limitazione grave")
    d = _es("hlth_dpe010", since="2015", geo=GEO, sex="T", age=["Y16-64", "Y_GE65"], lev_limit=["SEV", "SOME", "NONE"], unit="PC")
    _salva_es(d, "04d_disabilita_poverta", "hlth_dpe010", "% a rischio di povertà o esclusione sociale per grado di limitazione")


def dimensioni() -> pd.DataFrame:
    """Stima della dimensione dei gruppi: popolazione per cittadinanza ed età (1 gennaio), per le quote EU-SILC."""
    p = _es("migr_pop1ctz", geo="IT", citizen=["TOTAL", "NAT"], age=["TOTAL", "Y_LT15", "Y15-19"], sex="T", unit="NR", since="2025")
    v = p.pivot_table(index="age", columns="citizen", values="valore")
    stranieri = v.loc["TOTAL", "TOTAL"] - v.loc["TOTAL", "NAT"]  # comprende gli apolidi, poche migliaia
    under18 = (v.loc["Y_LT15", "TOTAL"] - v.loc["Y_LT15", "NAT"]) + 0.6 * (v.loc["Y15-19", "TOTAL"] - v.loc["Y15-19", "NAT"])
    stranieri18 = stranieri - under18
    q = _es("demo_pjan", geo="IT", age=[f"Y{a}" for a in range(25, 35)], sex="T", unit="NR", since="2025")
    pop2534 = q.valore.sum()
    anno = int(p.time.max())
    so = _es("ilc_lvho15", geo="IT", sex="T", age="Y_GE18", citizen=["FOR", "NAT"], unit="PC", since=str(anno))
    ce = _es("ilc_lvho25", geo="IT", sex="T", age="Y_GE18", citizen=["FOR", "NAT"], unit="PC", since=str(anno))
    gp = _es("ilc_lvps08", geo="IT", sex="T", age="Y25-34", unit="PC", since=str(anno))
    val = lambda d, c: float(d[(d.citizen == c) & (d.time == str(anno))].valore.iloc[0])
    righe = [
        {"gruppo": "Stranieri residenti", "anno": anno, "persone": round(stranieri), "metodo": "popolazione totale meno cittadini italiani (Eurostat migr_pop1ctz)"},
        {"gruppo": "Stranieri di 18 anni e più (stima)", "anno": anno, "persone": round(stranieri18),
         "metodo": "stranieri meno under 15 e 3/5 dei 15-19enni"},
        {"gruppo": "Stranieri adulti in abitazione sovraffollata (stima)", "anno": anno,
         "persone": round(stranieri18 * val(so, "FOR") / 100), "metodo": f"stranieri 18+ × {val(so, 'FOR')}% (ilc_lvho15); italiani {val(so, 'NAT')}%"},
        {"gruppo": "Stranieri adulti con costo abitativo oltre il 40% del reddito (stima)", "anno": anno,
         "persone": round(stranieri18 * val(ce, "FOR") / 100), "metodo": f"stranieri 18+ × {val(ce, 'FOR')}% (ilc_lvho25); italiani {val(ce, 'NAT')}%"},
        {"gruppo": "Residenti di 25-34 anni", "anno": anno, "persone": int(pop2534), "metodo": "Eurostat demo_pjan, somma età 25-34"},
        {"gruppo": "25-34enni che vivono con i genitori (stima)", "anno": anno,
         "persone": round(pop2534 * float(gp.valore.iloc[-1]) / 100), "metodo": f"residenti 25-34 × {float(gp.valore.iloc[-1])}% (ilc_lvps08)"},
    ]
    d = pd.DataFrame(righe)
    salva(d, "04d_dimensione_gruppi", "Eurostat migr_pop1ctz, demo_pjan, ilc_lvho15, ilc_lvho25, ilc_lvps08", p.attrs.get("url", ""),
          "stima GovernAI: quote EU-SILC applicate alla popolazione residente al 1° gennaio; ordine di grandezza", area=AREA)
    return d


# --- 2. Tabelle trascritte da fonti ufficiali e studi -----------------------------------------------------------

def sfratti() -> None:
    """Sfratti: provvedimenti emessi (totale e per morosità), richieste di esecuzione, sfratti eseguiti con la forza pubblica."""
    serie = {  # anno: (morosità, totale, richieste, eseguiti) - SICET su dati Ministero dell'interno
        2014: (69250, 77526, 150076, 36083), 2015: (57015, 64676, 153568, 32546), 2016: (54829, 61718, 158720, 35336),
        2017: (52590, 59609, 132107, 32069), 2018: (49290, 56140, 118823, 30127), 2019: (42326, 48543, 100595, 25930),
        2020: (27988, 32500, 22841, 5270), 2021: (32083, 38163, 33208, 9537), 2022: (33522, 41849, 99316, 30385),
        2023: (30702, 39373, 73800, 21345), 2024: (30041, 40158, 81054, 21337), 2025: (26632, 37122, 61856, 18292)}
    righe = [{"anno": a, "provvedimenti_morosita": m, "provvedimenti_totale": t, "quota_morosita_pct": round(100 * m / t, 1),
              "richieste_esecuzione": r, "sfratti_eseguiti_forza_pubblica": e,
              "fonte": "Il Fatto Quotidiano 7/10/2026 su dati Ministero dell'interno" if a == 2025 else "SICET-CISL su dati Ministero dell'interno"}
             for a, (m, t, r, e) in serie.items()]
    _salva_tab(righe, "04d_sfratti", "Ministero dell'interno, Ufficio centrale di statistica (via SICET-CISL e Il Fatto Quotidiano)",
               "https://www.cisl.it/wp-content/uploads/2025/09/Sfratti-Italia-serie-storica-2001-24.pdf",
               "2025: https://www.ilfattoquotidiano.it/2026/10/07/sfratti-italia-2025-dati-notizie/8530411/ ; il dato di Milano 2025 "
               "(richieste -98,7%) è anomalo; esclusi sgomberi di occupazioni abusive")


def case_rifugio() -> None:
    """Case rifugio per donne vittime di violenza, 2023 e 2024."""
    r = [("Case rifugio attive", 464, 503), ("Posti letto autorizzati per casa (media)", 7.2, 6.7),
         ("Posti letto attivati per casa (media)", 8.6, 8.0), ("Donne ospitate nelle case rifugio", 3054, 3148),
         ("Donne ospitate in strutture non specializzate", 520, 667), ("Figli ospitati con le madri nelle case rifugio", 2875, 3013),
         ("Case che segnalano difficoltà ad accogliere per mancanza di posti", 165, 180),
         ("Case rifugio ogni 10.000 donne", None, 0.17), ("Notti medie di permanenza", 141, 148)]
    righe = [{"voce": v, "2023": a, "2024": b} for v, a, b in r]
    righe += [{"voce": "Uscite 2024 con motivo noto: obiettivi del percorso raggiunti (%)", "2023": None, "2024": 39.0},
              {"voce": "Uscite 2024: verso altra struttura o abitazione privata (%)", "2023": None, "2024": 29.5},
              {"voce": "Uscite 2024: ritorno dal maltrattante (%)", "2023": None, "2024": 10.1},
              {"voce": "Quota di straniere tra le ospiti delle case rifugio (%)", "2023": None, "2024": 60.0}]
    _salva_tab(righe, "04d_case_rifugio", "ISTAT, Le case rifugio e le strutture residenziali non specializzate per le vittime di violenza, anno 2024",
               "https://www.istat.it/comunicato-stampa/le-case-rifugio-e-le-strutture-residenziali-non-specializzate-per-le-vittime-di-violenza-anno-2024/",
               "quota straniere: «oltre il 60%» nel comunicato; 0,10 case ogni 10.000 donne al Centro e al Sud, 0,23 nel Nord-ovest")


def anziani_ascensore() -> None:
    """Famiglie di soli anziani per piano e ascensore (Censimento permanente 2023, prospetto 5)."""
    r = [("Italia", "secondo piano e oltre senza ascensore", 30.2, 34.7), ("Città", "secondo piano e oltre senza ascensore", 22.8, 28.1),
         ("Piccole città", "secondo piano e oltre senza ascensore", 33.8, 38.1), ("Zone rurali", "secondo piano e oltre senza ascensore", 35.9, 39.6),
         ("Zone rurali del Centro", "secondo piano e oltre senza ascensore", 41.8, None), ("Zone rurali del Sud", "secondo piano e oltre senza ascensore", 37.2, None),
         ("Nord-ovest", "secondo piano e oltre senza ascensore", 26.3, None), ("Centro", "secondo piano e oltre senza ascensore", 30.6, None),
         ("Italia", "edificio con ascensore", 31.7, 30.0)]
    righe = [{"territorio": t, "condizione": c, "famiglie_solo_anziani_pct": a, "altre_famiglie_pct": b} for t, c, a, b in r]
    righe.append({"territorio": "Italia", "condizione": "famiglie di soli 65+ (numero, milioni)", "famiglie_solo_anziani_pct": 6.9, "altre_famiglie_pct": None})
    righe.append({"territorio": "Italia", "condizione": "stima famiglie di soli anziani al 2° piano o più senza ascensore (milioni) [Stima]",
                  "famiglie_solo_anziani_pct": round(6.9 * 0.302, 1), "altre_famiglie_pct": None})
    _salva_tab(righe, "04d_anziani_ascensore", "ISTAT, Condizione abitativa degli anziani, anno 2023 (Censimento permanente), prospetto 5",
               "https://www.istat.it/wp-content/uploads/2026/02/Condizione-abitativa-anziani-Anno-2023.pdf",
               "Nord-est e Mezzogiorno: oltre il 32% senza ascensore dal secondo piano in su")


def discriminazione() -> None:
    """Discriminazione nell'accesso all'affitto: test per corrispondenza e test ripetuti."""
    r = [("Italia, 41 città, circa 3.000 email", "risposte positive, nomi italiani (%)", 62.0, "Baldini e Federici 2011"),
         ("Italia, 41 città", "risposte positive, nomi dell'Est Europa (%)", 49.5, "Baldini e Federici 2011"),
         ("Italia, 41 città", "risposte positive, nomi arabi (%)", 44.0, "Baldini e Federici 2011"),
         ("Italia, Nord", "rifiuti per nordafricani al Nord (%, sintesi di stampa dello studio CAPP)", 25.0, "CAPP, Unimore"),
         ("Gent, agenzie immobiliari", "agenzie che discriminano per origine, 2015 (%)", 26.0, "Città di Gent / Verhaeghe"),
         ("Gent, agenzie immobiliari", "agenzie che discriminano per origine, 2019 (%)", 14.0, "Città di Gent / Verhaeghe"),
         ("Gent, proprietari privati", "annunci con discriminazione, 2015 (%)", 47.0, "Città di Gent / Verhaeghe"),
         ("Gent, proprietari privati", "annunci con discriminazione, 2019 (%)", 21.0, "Città di Gent / Verhaeghe"),
         ("Italia, UNAR 2024", "segnalazioni raccolte dal Contact Center (numero)", 17640, "UNAR, Relazione al Parlamento 2024"),
         ("Italia, UNAR 2024", "incidenza degli ambiti alloggi e lavoro sulle segnalazioni per origine etnica (%)", 13.3,
          "UNAR, Relazione al Parlamento 2024, p. 55 (testo ambiguo: quota di ciascun ambito o insieme)")]
    righe = [{"contesto": c, "misura": m, "valore": v, "fonte": f} for c, m, v, f in r]
    _salva_tab(righe, "04d_discriminazione_affitto", "Baldini e Federici, Journal of Housing Economics 20(1), 2011; Città di Gent; UNAR",
               "https://ideas.repec.org/a/eee/jhouse/v20y2011i1p1-14.html",
               "Gent: https://stad.gent/sites/default/files/media/documents/Verhaeghe%20P.P.%20Dincer%2C%20E.%2C%20Luis%20Vieira%20%282023%29.%20Sensibiliserende%20en%20juridische%20praktijktesten%20op%20de%20Gentse%20woningmarkt.pdf ; "
               "dati Gent da sintesi giornalistica; UNAR: https://documenti.camera.it/_dati/leg19/lavori/documentiparlamentari/indiceetesti/130/004_RS/INTERO_COM.pdf")


def studenti() -> None:
    """Posti letto per studenti fuori sede."""
    r = [("Studenti fuori sede (2019)", 830000, "CDP 2022, su dati MUR"), ("Posti letto per studenti, totale (2021)", 62000, "CDP 2022, stima JLL"),
         ("Posti letto nelle residenze pubbliche e convenzionate secondo il PNRR (circa)", 40000, "PNRR, citato da CDP 2022"),
         ("Copertura dei fuori sede, Italia (%)", 7.5, "CDP 2022: «meno dell'8%»"), ("Copertura, Francia (%)", 23, "CDP 2022"),
         ("Copertura, Germania (%)", 14, "CDP 2022"), ("Copertura, Spagna (%)", 11, "CDP 2022"),
         ("Nuovi posti letto attivati dal Piano housing PNRR (settembre 2026)", 63200, "MUR, 2/9/2026"),
         ("di cui già disponibili", 33000, "MUR, 2/9/2026"), ("di cui disponibili nel 2027", 30000, "MUR, 2/9/2026"),
         ("Quota minima riservata agli idonei DSU (%)", 30, "DM 481/2024, art. 8"),
         ("Sconto minimo sul canone di mercato per i posti non riservati (%)", 15, "MUR, 2/9/2026")]
    righe = [{"voce": v, "valore": x, "fonte": f} for v, x, f in r]
    _salva_tab(righe, "04d_alloggi_studenti", "CDP, Student housing: quale futuro tra pubblico e privato (marzo 2022); MUR",
               "https://www.cdp.it/resources/cms/documents/CDP_Brief_Student_housing_quale_futuro_tra_pubblico_e_privato.pdf",
               "MUR: https://www.mur.gov.it/it/news/mercoledi-02092026/universita-housing-mur-superato-il-target-pnrr-oltre-63200-nuovi-posti ; "
               "il 7,5% è il punto medio di «meno dell'8%»; i posti PNRR comprendono riconversioni e strutture private con contributo pubblico per i primi anni")


def insediamenti() -> None:
    """Insediamenti informali dei braccianti e insediamenti rom."""
    r = [("Insediamenti informali di lavoratori agricoli migranti (2021-22)", 150, "Ministero del lavoro-ANCI, 2022"),
         ("Comuni che li segnalano", 38, "Ministero del lavoro-ANCI, 2022"),
         ("Lavoratori che vi abitano (almeno)", 10000, "Ministero del lavoro-ANCI, 2022"),
         ("PNRR M5C2 inv. 2.2: dotazione (mln €)", 200, "Ministero del lavoro"),
         ("PNRR M5C2 inv. 2.2: spesa prevista dopo la revisione (mln €)", 24.8, "Avvenire 17/1/2026 su Relazione PNRR al 31/12/2025"),
         ("PNRR M5C2 inv. 2.2: Comuni finanziati / individuati", "11 / 37", "Avvenire 17/1/2026"),
         ("Insediamenti formali rom all'aperto (2026)", 98, "Associazione 21 luglio, rapporto 2026"),
         ("Persone negli insediamenti formali rom (2026)", 10200, "Associazione 21 luglio, rapporto 2026"),
         ("Persone negli insediamenti formali rom circa 10 anni prima", 28000, "Associazione 21 luglio"),
         ("Rom e sinti in emergenza abitativa, stima totale (2026)", 12200, "Associazione 21 luglio, rapporto 2026"),
         ("Quota di cittadini italiani negli insediamenti istituzionali (%)", 70, "Associazione 21 luglio, rapporto 2026")]
    righe = [{"voce": v, "valore": x, "fonte": f} for v, x, f in r]
    _salva_tab(righe, "04d_insediamenti_informali", "Ministero del lavoro-ANCI (2022); Relazione PNRR; Associazione 21 luglio (2026)",
               "https://lavoro.gov.it/stampa-e-media/comunicati/pagine/pubblicato-il-rapporto-ministero-lavoro-anci-su-insediamenti-informali",
               "PNRR: https://www.avvenire.it/attualita/i-ghetti-dei-braccianti-spariti-dallagenda-solo-briciole-dal-pnrr-comuni-lasciati-soli_103371 ; "
               "rom: https://www.avvenire.it/attualita/il-sistema-dei-campi-rom-e-sinti-e-finalmente-in-smantellamento_106919 ; "
               "dati da terzo settore e stampa: da verificare sui documenti originali")


def dopo_di_noi() -> None:
    """Attuazione della legge 112/2016 («Dopo di noi»)."""
    righe = [{"voce": "Beneficiari identificati al 31/12/2018", "valore": 5879, "nota": "solo 12 Regioni in grado di identificarli"},
             {"voce": "Riparto annualità 2024 del Fondo (mln €)", "valore": 72.3, "nota": "decreto interministeriale 13/1/2026, da verificare"},
             {"voce": "Relazioni al Parlamento pubblicate dopo la seconda (dicembre 2019)", "valore": 0, "nota": "non trovate"}]
    _salva_tab(righe, "04d_dopo_di_noi", "Ministero del lavoro, Seconda Relazione al Parlamento sulla L. 112/2016 (dicembre 2019)",
               "https://www.welforum.it/wp-content/uploads/2020/02/Seconda-Relazione-Parlamento-legge-112-2016_Ludovisi_RS-17gen20.pdf",
               "pagina ministeriale: https://lavoro.gov.it/temi-e-priorita/disabilita-e-non-autosufficienza/focus-on/Dopo-di-noi/Pagine/default")


def cosa_funziona() -> None:
    """Che cosa funziona all'estero: sussidi all'affitto, garanzie, agenzie sociali."""
    r = [("Francia", "sussidi all'affitto (APL/ALS)", "aumento del canone per 1 € di sussidio in più (centesimi)", 78,
          "Fack, Labour Economics 13(6), 2006", "https://ideas.repec.org/p/hal/journl/hal-00813573.html"),
         ("Germania", "Wohngeld", "famiglie beneficiarie a fine 2023 (milioni)", 1.2, "Destatis", "https://www.presseportal.de/pm/32102/5875504"),
         ("Germania", "Wohngeld", "quota delle famiglie (%)", 2.8, "Destatis", "https://www.presseportal.de/pm/32102/5875504"),
         ("Germania", "Wohngeld", "importo medio mensile, famiglie solo Wohngeld (€)", 297, "Destatis", "https://www.presseportal.de/pm/32102/5875504"),
         ("Germania", "Wohngeld", "spesa di Bund e Länder 2023 (mld €)", 4.3, "stampa su dati ufficiali, da verificare", "https://www.presseportal.de/pm/32102/5875504"),
         ("Francia", "garanzia Visale", "garanzie sottoscritte 2016-2026 (milioni)", 2.0, "Action Logement, 24/7/2026",
          "https://www.actionlogement.fr/actualites/visale-2-millions-de-beneficiaires"),
         ("Francia", "garanzia Visale", "beneficiari sotto i 30 anni (%)", 92, "Action Logement", "https://www.actionlogement.fr/actualites/visale-2-millions-de-beneficiaires"),
         ("Francia", "garanzia Visale", "beneficiari per cui era l'unica garanzia disponibile (%)", 62,
          "valutazione APAGL 2020-2023 su 7.000 beneficiari (indagine, non controfattuale)", "https://www.actionlogement.fr/actualites/visale-2-millions-de-beneficiaires"),
         ("Belgio, Bruxelles", "agenzie immobiliari sociali (AIS)", "alloggi gestiti (oltre)", 8000, "FEDAIS via BX1, data non precisata", "https://bx1.be/?p=819438")]
    righe = [{"paese": p, "strumento": s, "misura": m, "valore": v, "fonte": f, "url": u} for p, s, m, v, f, u in r]
    _salva_tab(righe, "04d_cosa_funziona", "vedi colonna fonte", "https://ideas.repec.org/p/hal/journl/hal-00813573.html",
               "valori di contesto per le azioni candidate; non sono stime di effetto in Italia")


def main() -> int:
    passi = [stranieri, giovani, per_eta, per_famiglia, disabilita, sfratti, case_rifugio, anziani_ascensore,
             discriminazione, studenti, insediamenti, dopo_di_noi, cosa_funziona]
    errori = []
    for f in passi:
        try:
            f()
            print(f"ok  {f.__name__}")
        except Exception as e:  # una fonte che non risponde non deve bloccare le altre
            errori.append(f.__name__)
            print(f"ERR {f.__name__}: {e}")
    try:
        print(dimensioni().to_string(index=False))
    except Exception as e:
        errori.append("dimensioni")
        print(f"ERR dimensioni: {e}")
    return 1 if errori else 0


if __name__ == "__main__":
    sys.exit(main())
