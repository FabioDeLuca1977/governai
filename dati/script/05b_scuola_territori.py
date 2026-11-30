"""Area 05 (istruzione): scuola ed equità territoriale. Dove abiti e in quale scuola finisci.

Che cosa misura, regione per regione (e per provincia dove i dati lo consentono):
1. Apprendimenti. Quota di studenti che raggiungono i traguardi INVALSI 2026 in Italiano, Matematica e Inglese
   (V primaria, III secondaria di primo grado, II e ultimo anno della secondaria di secondo grado), serie dal 2018.
   Le tabelle sono testo nel PDF del Rapporto nazionale INVALSI 2026 e vengono lette in automatico.
   La dispersione implicita per regione (figure 8.2.2 e 8.2.6) e per macro-area (figura 8.2.5) è in grafici-immagine:
   i valori sono TRASCRITTI A MANO qui sotto (TRASCRIZIONI), con il numero di figura.
2. Differenze tra scuole e tra classi. Indicatore INVALSI di eterogeneità delle opportunità formative (Rapporto 2025,
   figure 5.2.1, 5.2.2, 5.2.4: quota della variabilità dei punteggi dovuta alla scuola e alla classe, per macro-area).
   Grafici-immagine, valori trascritti a mano. Il Rapporto 2026 non ripete l'analisi.
3. PISA 2022 per macro-area (INVALSI, Sintesi dei risultati, tabella 5, immagine trascritta a mano).
4. Tempo e servizi (MIM, open data dati.istruzione.it, scuole statali, a.s. 2024/25): alunni della primaria a tempo
   pieno per regione e provincia; pluriclassi e alunni per classe; mensa e palestra negli edifici (anagrafe edilizia
   2018/19, ultimo anno con questi campi in open data); stato sismico delle unità strutturali (2024/25).
   Scelta del tempo scuola alle iscrizioni 2025/26 (MIM, PDF «Dati iscrizioni online», letto in automatico).
5. Insegnanti (MIM, open data 2024/25): supplenti annuali e fino al termine delle attività sul totale
   (supplenti + docenti a tempo indeterminato), per provincia, posti comuni e sostegno.
6. Abbandono precoce 18-24 anni per regione (Eurostat edat_lfse_16, NUTS2).
7. Quante regioni e province rispettano oggi alcuni standard candidati (ipotesi di lavoro, non norme), come in
   07e_giustizia_sla.py e 06b_sanita_territori.py.

Avvertenze: i dati MIM riguardano le sole scuole statali e non coprono Valle d'Aosta, Trento e Bolzano (scuole
provinciali o regionali). I supplenti non comprendono le supplenze brevi. Mensa e palestra sono «macro ambiti
funzionali» dichiarati dagli enti proprietari nel 2018/19: un refettorio ricavato in aula può non risultare.
Il file sismico 2024/25 ha molti «NON DEFINITO»: la quota di edifici adeguati è un minimo, non una stima puntuale.

Esecuzione: python 05b_scuola_territori.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
I file grandi del MIM sono lenti: vengono salvati in dati/raw/05b_* e riusati per 30 giorni.
Scrive dati/serie/05b_*.csv, registrati in _registro_05b.csv.
"""
from __future__ import annotations

import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd
import pypdf
import requests

from fonti import HEADERS, RAW, eurostat, salva

AREA = "05b"
MIM = "https://dati.istruzione.it/opendata/opendata/catalogo/elements1/"
FILE_MIM = {
    "anagrafe": "SCUANAGRAFESTAT20242520250831.csv",
    "tempo_scuola": "ALUTEMPOSCUOLASTA20242520250831.csv",
    "classi": "ALUCORSOINDCLASTA20242520250831.csv",
    "supplenti": "DOCSUPXXV20242520250831.csv",
    "titolari": "DOCTIT20242520250831.csv",
    "ambiti": "EDIAMBFUNZSTA20181920180901.csv",
    "eta_edifici": "EDIETAORIGINESTA20181920190530.csv",
    "sismica": "EDIUNITASTRUTSTA20242520250806.csv",
}
URL_INVALSI = "https://www.invalsi.it/wp-content/uploads/2026/07/Rapporto-Prove-INVALSI-2026.pdf"
URL_INVALSI_25 = "https://www.invalsi.it/wp-content/uploads/2025/10/Rapporto-prove-INVALSI-2025.pdf"
URL_PISA = "https://www.invalsi.it/wp-content/uploads/2025/05/Sintesi_Risultati_PISA2022.pdf"
URL_ISCRIZIONI = "https://mim.gov.it/documents/20182/8885683/Allegato+1+-+Dati+iscrizioni+online+2025-2026.pdf"

# --- Regioni: nome canonico, codice NUTS2, Mezzogiorno -------------------------------------------------------
REGIONI = [("Piemonte", "ITC1"), ("Valle d'Aosta", "ITC2"), ("Liguria", "ITC3"), ("Lombardia", "ITC4"),
           ("Bolzano", "ITH1"), ("Trento", "ITH2"), ("Veneto", "ITH3"), ("Friuli-Venezia Giulia", "ITH4"),
           ("Emilia-Romagna", "ITH5"), ("Toscana", "ITI1"), ("Umbria", "ITI2"), ("Marche", "ITI3"),
           ("Lazio", "ITI4"), ("Abruzzo", "ITF1"), ("Molise", "ITF2"), ("Campania", "ITF3"), ("Puglia", "ITF4"),
           ("Basilicata", "ITF5"), ("Calabria", "ITF6"), ("Sicilia", "ITG1"), ("Sardegna", "ITG2")]
NUTS = dict(REGIONI)
MEZZOGIORNO = {"Abruzzo", "Molise", "Campania", "Puglia", "Basilicata", "Calabria", "Sicilia", "Sardegna"}
_PREFISSI = [("trentino", "Trentino-Alto Adige"), ("bolzano", "Bolzano"), ("trento", "Trento"), ("valle", "Valle d'Aosta"),
             ("piem", "Piemonte"), ("ligu", "Liguria"), ("lomb", "Lombardia"), ("vene", "Veneto"),
             ("friu", "Friuli-Venezia Giulia"), ("emil", "Emilia-Romagna"), ("tosc", "Toscana"), ("umbr", "Umbria"),
             ("marc", "Marche"), ("lazi", "Lazio"), ("abru", "Abruzzo"), ("moli", "Molise"), ("camp", "Campania"),
             ("pugl", "Puglia"), ("basi", "Basilicata"), ("cala", "Calabria"), ("sici", "Sicilia"), ("sard", "Sardegna")]


def regione(nome: str) -> str | None:
    """Riconduce le diverse grafie (INVALSI, MIM, «Prov. aut. Bolzano (lingua it.)», «FRIULI-VENEZIA G.») al nome canonico."""
    k = re.sub(r"[^a-z]", "", str(nome).lower())
    for chiave in ("trentino", "bolzano", "trento"):
        if chiave in k:
            return dict(_PREFISSI)[chiave]
    for p, r in _PREFISSI:
        if k.startswith(p):
            return r
    return None


# --- Scaricamento con copia locale ----------------------------------------------------------------------------

def scarica_lento(url: str, nome: str, giorni: int = 30, timeout: int = 900) -> Path:
    """Scarica in dati/raw/<nome>, riusando la copia se ha meno di `giorni` giorni. Il sito MIM è lento (minuti per file)
    e a volte interrompe il trasferimento: si controlla la lunghezza dichiarata e si riprova una volta."""
    dest = RAW / nome
    if dest.exists() and time.time() - dest.stat().st_mtime < giorni * 86400:
        return dest
    RAW.mkdir(parents=True, exist_ok=True)
    for tentativo in (1, 2):
        try:
            r = requests.get(url, headers=HEADERS, timeout=timeout)
            r.raise_for_status()
            atteso = int(r.headers.get("Content-Length", 0) or 0)
            if atteso and len(r.content) < atteso:
                raise requests.RequestException(f"scaricati {len(r.content)} byte su {atteso}")
            if r.content[:15].lstrip().lower().startswith(b"<!doctype html"):
                raise requests.RequestException("il sito ha restituito una pagina HTML, non il file")
            dest.write_bytes(r.content)
            return dest
        except requests.RequestException as e:
            if tentativo == 2:
                if dest.exists():
                    print(f"attenzione: {nome} non riscaricato ({e}), uso la copia locale")
                    return dest
                raise
    return dest


def leggi_mim(chiave: str) -> pd.DataFrame:
    return pd.read_csv(RAW / f"05b_mim_{FILE_MIM[chiave]}", dtype=str)


# --- 1. INVALSI 2026: tabelle dei traguardi per regione (testo nel PDF) ----------------------------------------

FIGURE_TRAGUARDI = [
    ("3.3.2.3", "V primaria", "Inglese Reading (A1)"),
    ("3.3.2.4", "V primaria", "Inglese Listening (A1)"),
    ("4.1.2.2", "III secondaria I grado", "Italiano"),
    ("4.2.2.2", "III secondaria I grado", "Matematica"),
    ("4.3.2.3", "III secondaria I grado", "Inglese Reading (A2)"),
    ("4.3.2.4", "III secondaria I grado", "Inglese Listening (A2)"),
    ("5.1.2.3", "II secondaria II grado", "Italiano"),
    ("5.2.2.3", "II secondaria II grado", "Matematica"),
    ("6.1.2.3", "Ultimo anno secondaria II grado", "Italiano"),
    ("6.2.2.3", "Ultimo anno secondaria II grado", "Matematica"),
    ("6.3.2.3", "Ultimo anno secondaria II grado", "Inglese Reading (B2)"),
    ("6.3.2.4", "Ultimo anno secondaria II grado", "Inglese Listening (B2)"),
]
RIGA = re.compile(r"^(?P<nome>[^\d%]+?)\s+(?P<val>(?:(?:n\.d\.|\d{1,3}%)\s*){5,})$")
ANNI = re.compile(r"^\s*((?:20\d\d\s+){4,}20\d\d)\s*$")


def invalsi_traguardi(pdf: Path) -> pd.DataFrame:
    pagine = [p.extract_text() or "" for p in pypdf.PdfReader(pdf).pages]
    righe = []
    for fig, grado, materia in FIGURE_TRAGUARDI:
        i = next(i for i, t in enumerate(pagine) if re.search(rf"Figura {re.escape(fig)}\s", t))
        testo = pagine[i] + "\n" + pagine[i + 1]
        testo = testo[testo.index(f"Figura {fig}"):]
        anni = None
        trovate = {}
        for linea in testo.splitlines():
            linea = linea.strip()
            if anni is None and ANNI.match(linea):
                anni = [int(a) for a in linea.split()]
                continue
            m = RIGA.match(linea)
            if anni and m:
                r = regione(m["nome"])
                if r and r not in trovate:
                    v = m["val"].split()
                    if len(v) == len(anni):
                        trovate[r] = v
            if anni and len(trovate) == 21:
                break
        if len(trovate) != 21:
            raise ValueError(f"Figura {fig}: lette {len(trovate)} regioni su 21, controllare il PDF")
        for r, v in trovate.items():
            for a, x in zip(anni, v):
                if x != "n.d.":
                    righe.append({"figura": fig, "grado": grado, "materia": materia, "regione": r, "anno": a,
                                  "quota_traguardi": int(x.rstrip("%")) / 100})
    d = pd.DataFrame(righe)
    d["quota_sotto_traguardi"] = (1 - d.quota_traguardi).round(2)
    d["mezzogiorno"] = d.regione.isin(MEZZOGIORNO)
    return d


# --- TRASCRIZIONI A MANO da grafici-immagine (valori stampati sulle barre) ------------------------------------

ORDINE_INVALSI = ["Valle d'Aosta", "Piemonte", "Liguria", "Lombardia", "Bolzano", "Trento", "Veneto",
                  "Friuli-Venezia Giulia", "Emilia-Romagna", "Toscana", "Umbria", "Marche", "Lazio", "Abruzzo",
                  "Molise", "Campania", "Puglia", "Basilicata", "Calabria", "Sicilia", "Sardegna"]
# Rapporto INVALSI 2026, fig. 8.2.2: rischio di dispersione implicita, III secondaria I grado (Italia 12,3%)
DISP_G8_2026 = [7.4, 11.0, 12.8, 8.1, 8.2, 7.2, 6.9, 6.3, 9.5, 10.6, 8.4, 7.9, 11.8, 11.3, 13.8, 18.0, 14.6,
                15.4, 19.5, 22.6, 20.2]
# Rapporto INVALSI 2026, fig. 8.2.6: dispersione implicita, ultimo anno secondaria II grado (Italia 6,3%)
DISP_G13_2026 = [2.5, 3.2, 4.6, 2.6, 4.1, 1.3, 1.9, 1.7, 3.4, 5.4, 6.1, 4.5, 8.1, 7.0, 8.4, 12.6, 6.5, 8.5,
                 9.1, 9.2, 11.9]
# Rapporto INVALSI 2026, fig. 8.2.5: dispersione implicita ultimo anno, per macro-area, 2019 e 2021-2026
DISP_G13_MACRO = {"Nord Ovest": [2.7, 4.6, 3.9, 3.5, 3.0, 4.3, 3.0], "Nord Est": [2.6, 3.9, 3.5, 3.0, 2.5, 3.6, 2.5],
                  "Centro": [7.2, 9.6, 9.2, 8.0, 6.1, 8.9, 6.7], "Sud": [11.5, 17.7, 16.4, 15.2, 11.8, 14.1, 10.2],
                  "Sud e Isole": [14.5, 17.5, 16.6, 13.6, 9.2, 12.5, 9.5], "Italia": [7.5, 9.8, 9.7, 8.7, 6.6, 8.7, 6.3]}
ANNI_DISP = [2019, 2021, 2022, 2023, 2024, 2025, 2026]
# Rapporto INVALSI 2025, fig. 5.2.1, 5.2.2, 5.2.4: quota della variabilità dei punteggi tra scuole / tra classi
# della stessa scuola / dentro le classi (%), per macro-area. Classificazione INVALSI: «Sud» = Abruzzo, Molise,
# Campania, Puglia; «Sud e Isole» = Basilicata, Calabria, Sicilia, Sardegna.
VARIANZA_2025 = [  # grado, materia, area, tra_scuole, tra_classi, nelle_classi
    ("II primaria", "Italiano", "Nord Ovest", 13, 7, 80), ("II primaria", "Matematica", "Nord Ovest", 17, 9, 75),
    ("II primaria", "Italiano", "Nord Est", 8, 7, 85), ("II primaria", "Matematica", "Nord Est", 10, 9, 80),
    ("II primaria", "Italiano", "Centro", 12, 7, 81), ("II primaria", "Matematica", "Centro", 14, 9, 78),
    ("II primaria", "Italiano", "Sud", 16, 9, 75), ("II primaria", "Matematica", "Sud", 19, 11, 70),
    ("II primaria", "Italiano", "Sud e Isole", 21, 10, 69), ("II primaria", "Matematica", "Sud e Isole", 22, 17, 61),
    ("II primaria", "Italiano", "Italia", 14, 7, 79), ("II primaria", "Matematica", "Italia", 17, 10, 73),
    ("V primaria", "Italiano", "Nord Ovest", 14, 6, 80), ("V primaria", "Matematica", "Nord Ovest", 13, 9, 78),
    ("V primaria", "Italiano", "Nord Est", 11, 5, 85), ("V primaria", "Matematica", "Nord Est", 11, 7, 82),
    ("V primaria", "Italiano", "Centro", 11, 6, 83), ("V primaria", "Matematica", "Centro", 16, 8, 76),
    ("V primaria", "Italiano", "Sud", 17, 9, 74), ("V primaria", "Matematica", "Sud", 19, 15, 66),
    ("V primaria", "Italiano", "Sud e Isole", 16, 15, 69), ("V primaria", "Matematica", "Sud e Isole", 18, 21, 61),
    ("V primaria", "Italiano", "Italia", 15, 6, 79), ("V primaria", "Matematica", "Italia", 16, 11, 73),
    ("III secondaria I grado", "Italiano", "Nord Ovest", 11, 4, 85),
    ("III secondaria I grado", "Matematica", "Nord Ovest", 13, 3, 85),
    ("III secondaria I grado", "Italiano", "Nord Est", 7, 3, 90),
    ("III secondaria I grado", "Matematica", "Nord Est", 8, 2, 90),
    ("III secondaria I grado", "Italiano", "Centro", 6, 2, 92),
    ("III secondaria I grado", "Matematica", "Centro", 8, 4, 88),
    ("III secondaria I grado", "Italiano", "Sud", 15, 9, 76), ("III secondaria I grado", "Matematica", "Sud", 15, 13, 72),
    ("III secondaria I grado", "Italiano", "Sud e Isole", 19, 15, 65),
    ("III secondaria I grado", "Matematica", "Sud e Isole", 15, 26, 59),
    ("III secondaria I grado", "Italiano", "Italia", 12, 5, 82),
    ("III secondaria I grado", "Matematica", "Italia", 15, 5, 80),
]
# INVALSI, Sintesi dei risultati PISA 2022, tabella 5: punteggio medio (15enni) e differenza 90°-10° percentile
PISA_2022 = [  # area, mat, mat_90_10, lett, lett_90_10, sci, sci_90_10
    ("Nord Ovest", 500, 230, 503, 232, 507, 234), ("Nord Est", 496, 216, 505, 222, 504, 222),
    ("Centro", 472, 217, 485, 228, 476, 226), ("Sud", 434, 218, 449, 235, 439, 233),
    ("Sud Isole", 441, 214, 456, 238, 450, 229)]


# --- 4. MIM: tempo pieno, classi, edifici --------------------------------------------------------------------

def geo_scuole() -> pd.DataFrame:
    """Provincia e regione di ogni codice scuola dall'anagrafe 2024/25. I codici non presenti (anni precedenti)
    si collocano con la sigla iniziale del codice: va bene per la regione, non sempre per la provincia
    (Fermo usa codici AP, Sud Sardegna codici CA), quindi per quei codici la provincia resta vuota."""
    an = leggi_mim("anagrafe")
    an["regione"] = an.REGIONE.map(regione)
    esatto = an.drop_duplicates("CODICESCUOLA").set_index("CODICESCUOLA")[["regione", "PROVINCIA"]]
    esatto = esatto.rename(columns={"PROVINCIA": "provincia"})
    sigla = an.groupby(an.CODICESCUOLA.str[:2]).regione.first()
    esatto.attrs["sigla"] = sigla
    return esatto


def colloca(d: pd.DataFrame, geo: pd.DataFrame) -> pd.DataFrame:
    d = d.join(geo, on="CODICESCUOLA")
    manca = d.regione.isna()
    d.loc[manca, "regione"] = d.loc[manca, "CODICESCUOLA"].str[:2].map(geo.attrs["sigla"])
    return d


def tempo_pieno(geo: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    t = leggi_mim("tempo_scuola")
    t = t[t.ORDINESCUOLA == "SCUOLA PRIMARIA"].copy()
    t["alunni"] = t.ALUNNIMASCHI.astype(int) + t.ALUNNIFEMMINE.astype(int)
    t = colloca(t, geo)
    t["tp"] = t.alunni.where(t.TEMPOSCUOLA == "TEMPO PIENO", 0)
    plesso = t.groupby("CODICESCUOLA").agg(regione=("regione", "first"), provincia=("provincia", "first"),
                                           alunni=("alunni", "sum"), tp=("tp", "sum"))
    plesso["ha_tp"] = plesso.tp > 0

    def agg(by):
        a = plesso.groupby(by).agg(alunni_primaria=("alunni", "sum"), alunni_tempo_pieno=("tp", "sum"),
                                   plessi=("alunni", "size"), plessi_senza_tempo_pieno=("ha_tp", lambda s: int((~s).sum())))
        a["quota_tempo_pieno"] = (a.alunni_tempo_pieno / a.alunni_primaria).round(3)
        a["quota_plessi_senza_tp"] = (a.plessi_senza_tempo_pieno / a.plessi).round(3)
        return a.reset_index()

    return agg("regione"), agg(["regione", "provincia"])


def classi(geo: pd.DataFrame) -> pd.DataFrame:
    """Alunni per classe e pluriclassi (ANNOCORSOCLASSE = 7 nella primaria)."""
    c = leggi_mim("classi")
    c["alunni"] = c.ALUNNIMASCHI.astype(int) + c.ALUNNIFEMMINE.astype(int)
    c["classi"] = c.CLASSI.astype(int)
    c = colloca(c, geo)
    out = []
    for ordine, nome in [("SCUOLA PRIMARIA", "primaria"), ("SCUOLA SECONDARIA I GRADO", "sec_I"),
                         ("SCUOLA SECONDARIA II GRADO", "sec_II")]:
        x = c[c.ORDINESCUOLA == ordine]
        g = x.groupby("regione").agg(alunni=("alunni", "sum"), classi=("classi", "sum"))
        g[f"alunni_per_classe_{nome}"] = (g.alunni / g.classi).round(1)
        out.append(g[[f"alunni_per_classe_{nome}"]])
    p = c[(c.ORDINESCUOLA == "SCUOLA PRIMARIA")]
    pl = p[p.ANNOCORSOCLASSE == "7"].groupby("regione").agg(pluriclassi=("classi", "sum"), alunni_in_pluriclassi=("alunni", "sum"))
    tot = p.groupby("regione").agg(alunni_primaria_tot=("alunni", "sum"))
    r = pd.concat(out, axis=1).join(pl).join(tot).fillna(0)
    r["quota_alunni_primaria_in_pluriclassi"] = (r.alunni_in_pluriclassi / r.alunni_primaria_tot).round(4)
    return r.drop(columns="alunni_primaria_tot").reset_index()


def edifici(geo: pd.DataFrame) -> pd.DataFrame:
    """Mensa e palestra nei plessi di primaria (2018/19), età degli edifici (2018/19), stato sismico (2024/25)."""
    a = leggi_mim("ambiti")
    a = a[a.CODICESCUOLA.str[2:4] == "EE"]  # EE = scuola primaria
    p = a.groupby("CODICESCUOLA").agg(mensa=("MENSA", lambda s: (s == "Esiste").any()),
                                      palestra=("PALESTRAPISCINA", lambda s: (s == "Esiste").any()))
    p = colloca(p.reset_index(), geo).set_index("CODICESCUOLA")
    r = p.groupby("regione").agg(plessi_primaria_2018=("mensa", "size"), quota_plessi_primaria_con_mensa=("mensa", "mean"),
                                 quota_plessi_primaria_con_palestra=("palestra", "mean"))
    e = leggi_mim("eta_edifici").drop_duplicates("CODICEEDIFICIO")
    e = colloca(e, geo)
    e = e[e.FASCIAETACOSTRUZIONE != "Informazione assente"]
    e["prima_1976"] = e.FASCIAETACOSTRUZIONE != "dal 1976 in poi"
    r = r.join(e.groupby("regione").prima_1976.mean().rename("quota_edifici_costruiti_prima_1976"))
    if not (RAW / f"05b_mim_{FILE_MIM['sismica']}").exists():
        print("attenzione: file sismico MIM non disponibile, colonne sismiche omesse")
        return r.round(3).reset_index()
    s = leggi_mim("sismica")
    s = colloca(s, geo)
    b = s.groupby("CODICEEDIFICIO").agg(
        regione=("regione", "first"),
        antisismico=("PROGETTATONORMATIVATECNICAANTISISMICA", lambda x: (x == "SI").any()),
        adeguato=("ADEGUAMENTOSISMICO", lambda x: (x == "SI").any()),
        migliorato=("MIGLIORAMENTOSISMICO", lambda x: (x == "SI").any()),
        non_definito=("ADEGUAMENTOSISMICO", lambda x: (x == "NON DEFINITO").all()))
    b["progettato_o_adeguato"] = b.antisismico | b.adeguato
    r = r.join(b.groupby("regione").agg(edifici_sismica_2024=("adeguato", "size"),
                                        quota_progettati_antisismici_o_adeguati=("progettato_o_adeguato", "mean"),
                                        quota_con_miglioramento_sismico=("migliorato", "mean"),
                                        quota_stato_sismico_non_definito=("non_definito", "mean")))
    return r.round(3).reset_index()


# --- 5. MIM: supplenti -----------------------------------------------------------------------------------------

def supplenti(geo: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    s = leggi_mim("supplenti")
    s["n"] = s.DOCENTISUPPLENTIMASCHI.astype(int) + s.DOCENTISUPPLENTIFEMMINE.astype(int)
    t = leggi_mim("titolari")
    t["n"] = t.DOCENTITITOLARIMASCHI.astype(int) + t.DOCENTITITOLARIFEMMINE.astype(int)
    S = s.pivot_table(index="PROVINCIA", columns="TIPOPOSTO", values="n", aggfunc="sum").add_prefix("supplenti_")
    T = t.pivot_table(index="PROVINCIA", columns="TIPOPOSTO", values="n", aggfunc="sum").add_prefix("ruolo_")
    pr = geo.dropna().drop_duplicates("provincia").set_index("provincia").regione
    x = S.join(T).fillna(0).astype(int)
    x["regione"] = pr.reindex(x.index).values

    def quote(d):
        d = d.copy()
        d["quota_supplenti_posti_comuni"] = (d.supplenti_NORMALE / (d.supplenti_NORMALE + d.ruolo_NORMALE)).round(3)
        d["quota_supplenti_sostegno"] = (d.supplenti_SOSTEGNO / (d.supplenti_SOSTEGNO + d.ruolo_SOSTEGNO)).round(3)
        tot_s = d.supplenti_NORMALE + d.supplenti_SOSTEGNO
        d["quota_supplenti_totale"] = (tot_s / (tot_s + d.ruolo_NORMALE + d.ruolo_SOSTEGNO)).round(3)
        return d

    prov = quote(x).reset_index().rename(columns={"PROVINCIA": "provincia"})
    reg = quote(x.groupby("regione").sum(numeric_only=True)).reset_index()
    return reg, prov


# --- MIM: iscrizioni 2025/26, tempo scuola scelto in prima primaria ------------------------------------------

def iscrizioni(pdf: Path) -> pd.DataFrame:
    testo = pypdf.PdfReader(pdf).pages[0].extract_text()
    righe = []
    for m in re.finditer(r"^([A-Za-z' ]+?)\s+(\d+,\d)%\s+(\d+,\d)%\s+(\d+,\d)%\s+(\d+,\d)%", testo, re.M):
        r = regione(m[1]) or ("Italia" if m[1].strip() == "Totale" else None)
        if r:
            v = [float(x.replace(",", ".")) / 100 for x in m.groups()[1:]]
            righe.append({"regione": r, "ore_24": v[0], "ore_27": v[1], "fino_30_ore": v[2], "tempo_pieno_40_ore": v[3]})
    d = pd.DataFrame(righe)
    if len(d) != 19:
        raise ValueError(f"iscrizioni: lette {len(d)} righe su 19 (18 regioni + totale)")
    return d


# --- 7. Standard candidati -----------------------------------------------------------------------------------

def conta(nome: str, d: pd.DataFrame, ok: pd.Series, unita: str = "regioni", peso: str | None = None) -> dict:
    v = d[ok.notna()]
    ok = ok[ok.notna()].astype(bool)
    mz = v.regione.isin(MEZZOGIORNO)
    r = {"standard": nome, "unita": unita, "valutate": len(v), "lo_rispettano": int(ok.sum()),
         "di_cui_mezzogiorno": int((ok & mz).sum()), "mezzogiorno_valutate": int(mz.sum()),
         "chi_lo_rispetta_nel_mezzogiorno": ", ".join(sorted(v.loc[ok & mz, "regione"].unique())) if unita == "regioni" else ""}
    if peso:
        r["quota_alunni_coperti"] = round(v.loc[ok, peso].sum() / v[peso].sum(), 3)
    return r


def main() -> int:
    # Download (in parallelo: il sito MIM impiega minuti per file)
    with ThreadPoolExecutor(max_workers=6) as ex:
        lavori = {k: ex.submit(scarica_lento, MIM + f, f"05b_mim_{f}") for k, f in FILE_MIM.items()}
        lavori["invalsi"] = ex.submit(scarica_lento, URL_INVALSI, "05b_invalsi_rapporto_2026.pdf")
        lavori["iscrizioni"] = ex.submit(scarica_lento, URL_ISCRIZIONI, "05b_mim_iscrizioni_2025_26.pdf")
        percorsi = {}
        for k, f in lavori.items():
            try:
                percorsi[k] = f.result()
            except requests.RequestException as e:
                if k != "sismica":  # il file sismico è facoltativo; gli altri no
                    raise
                print(f"attenzione: {k} non scaricato ({e})")

    fonte_inv = "INVALSI, Rapporto nazionale prove INVALSI 2026"
    trag = invalsi_traguardi(percorsi["invalsi"])
    salva(trag, "05b_invalsi_traguardi_regioni", fonte_inv, URL_INVALSI,
          "quota di studenti che raggiungono i traguardi (livello 3+ in Italiano e Matematica; A1/A2/B2 in Inglese), "
          "per regione e anno; tabelle lette dal testo del PDF", area=AREA)

    disp = pd.DataFrame({"regione": ORDINE_INVALSI, "rischio_disp_implicita_III_media_2026": DISP_G8_2026,
                         "disp_implicita_ultimo_anno_2026": DISP_G13_2026})
    disp["mezzogiorno"] = disp.regione.isin(MEZZOGIORNO)
    salva(disp, "05b_invalsi_dispersione_implicita_regioni", fonte_inv + ", figure 8.2.2 e 8.2.6", URL_INVALSI,
          "valori % trascritti a mano dai grafici; Bolzano = scuole in lingua italiana", area=AREA)
    dm = pd.DataFrame([{"area": a, "anno": y, "disp_implicita_ultimo_anno": v}
                       for a, vs in DISP_G13_MACRO.items() for y, v in zip(ANNI_DISP, vs)])
    salva(dm, "05b_invalsi_dispersione_implicita_macroaree", fonte_inv + ", figura 8.2.5", URL_INVALSI,
          "valori % trascritti a mano dal grafico", area=AREA)
    var = pd.DataFrame(VARIANZA_2025, columns=["grado", "materia", "area", "tra_scuole", "tra_classi", "nelle_classi"])
    var["scuola_piu_classe"] = var.tra_scuole + var.tra_classi
    salva(var, "05b_invalsi_varianza_scuole_classi", "INVALSI, Rapporto nazionale 2025, figure 5.2.1, 5.2.2, 5.2.4",
          URL_INVALSI_25, "% della variabilità dei punteggi tra scuole, tra classi della stessa scuola, dentro le classi; "
          "soglia di accettabilità indicata da INVALSI: scuola+classe sotto il 15%; trascritti a mano", area=AREA)
    pisa = pd.DataFrame(PISA_2022, columns=["area", "matematica", "mat_90_10", "lettura", "lett_90_10", "scienze", "sci_90_10"])
    salva(pisa, "05b_pisa2022_macroaree", "OCSE PISA 2022, INVALSI Sintesi dei risultati, tabella 5", URL_PISA,
          "punteggi medi dei 15enni; trascritti a mano", area=AREA)

    geo = geo_scuole()
    tp_reg, tp_prov = tempo_pieno(geo)
    fonte_mim = "MIM, open data dati.istruzione.it"
    salva(tp_reg, "05b_tempo_pieno_regioni", fonte_mim + ", studenti per tempo scuola, scuola statale, a.s. 2024/25",
          MIM + FILE_MIM["tempo_scuola"], "alunni della primaria statale a tempo pieno; plessi senza alcuna classe a "
          "tempo pieno. Esclusi VdA, Trento, Bolzano", area=AREA)
    salva(tp_prov, "05b_tempo_pieno_province", fonte_mim + ", studenti per tempo scuola, a.s. 2024/25",
          MIM + FILE_MIM["tempo_scuola"], "come sopra, per provincia", area=AREA)
    iscr = iscrizioni(percorsi["iscrizioni"])
    salva(iscr, "05b_iscrizioni_tempo_scuola_2025_26", "MIM, Dati iscrizioni online a.s. 2025/26, Allegato 1",
          URL_ISCRIZIONI, "tempo scuola scelto dalle famiglie all'iscrizione in prima primaria (domande online)", area=AREA)
    cl = classi(geo)
    salva(cl, "05b_classi_regioni", fonte_mim + ", studenti per anno di corso e classe, a.s. 2024/25",
          MIM + FILE_MIM["classi"], "alunni per classe (media regionale) e pluriclassi della primaria", area=AREA)
    ed = edifici(geo)
    salva(ed, "05b_edifici_regioni", fonte_mim + ", anagrafe edilizia scolastica (2018/19 ambiti ed età; 2024/25 sismica)",
          "; ".join(MIM + FILE_MIM[k] for k in ("ambiti", "eta_edifici", "sismica")),
          "mensa e palestra: plessi di primaria con almeno un edificio che le ha; sismica: edifici progettati con "
          "norme antisismiche o adeguati (minimo, molti dati non definiti)", area=AREA)
    sup_reg, sup_prov = supplenti(geo)
    salva(sup_reg, "05b_supplenti_regioni", fonte_mim + ", docenti supplenti e a tempo indeterminato, a.s. 2024/25",
          MIM + FILE_MIM["supplenti"] + "; " + MIM + FILE_MIM["titolari"],
          "supplenti annuali e fino al termine delle attività (escluse supplenze brevi) / (supplenti + ruolo)", area=AREA)
    salva(sup_prov, "05b_supplenti_province", fonte_mim + ", docenti, a.s. 2024/25",
          MIM + FILE_MIM["supplenti"], "come sopra, per provincia", area=AREA)

    el = eurostat("edat_lfse_16", since="2019", sex="T", unit="PC", age="Y18-24")
    el = el[el.geo.str.match(r"^IT[C-I]\d$") | el.geo.isin(["IT", "EU27_2020"])]
    salva(el, "05b_elet_regioni", "Eurostat edat_lfse_16", el.attrs["url"],
          "abbandono precoce 18-24 anni per regione (NUTS2); flag u = dato poco affidabile", area=AREA)

    # --- Tabella regionale unica e standard candidati
    reg = pd.DataFrame(REGIONI, columns=["regione", "nuts2"])
    x = trag[trag.anno == 2026].pivot_table(index="regione", columns=["grado", "materia"], values="quota_traguardi")
    sel = {("III secondaria I grado", "Italiano"): "trag_III_media_ita", ("III secondaria I grado", "Matematica"): "trag_III_media_mat",
           ("Ultimo anno secondaria II grado", "Italiano"): "trag_ultimo_ita", ("Ultimo anno secondaria II grado", "Matematica"): "trag_ultimo_mat",
           ("V primaria", "Inglese Listening (A1)"): "trag_V_prim_listening"}
    x = x[list(sel)].set_axis(list(sel.values()), axis=1)
    elet = el[el.time == el.time.max()].set_index("geo").valore
    reg = (reg.merge(x, left_on="regione", right_index=True, how="left")
           .merge(disp.drop(columns="mezzogiorno"), on="regione", how="left")
           .merge(tp_reg[["regione", "alunni_primaria", "quota_tempo_pieno", "quota_plessi_senza_tp"]], on="regione", how="left")
           .merge(ed[["regione", "quota_plessi_primaria_con_mensa", "quota_plessi_primaria_con_palestra",
                      "quota_edifici_costruiti_prima_1976", "quota_progettati_antisismici_o_adeguati"]], on="regione", how="left")
           .merge(sup_reg[["regione", "quota_supplenti_posti_comuni", "quota_supplenti_sostegno"]], on="regione", how="left")
           .merge(cl[["regione", "alunni_per_classe_primaria", "quota_alunni_primaria_in_pluriclassi"]], on="regione", how="left"))
    reg["elet_2025"] = reg.nuts2.map(elet)
    reg["mezzogiorno"] = reg.regione.isin(MEZZOGIORNO)
    salva(reg, "05b_regioni_equita", "INVALSI 2026, MIM open data 2024/25, Eurostat edat_lfse_16; elaborazione GovernAI",
          URL_INVALSI + "; " + MIM, "una riga per regione o provincia autonoma (21); dati MIM assenti per VdA, Trento, "
          "Bolzano; Bolzano INVALSI = lingua italiana", area=AREA)

    w = "alunni_primaria"
    std = [
        conta("Tempo pieno >= 40% degli alunni della primaria statale (2024/25)", reg, (reg.quota_tempo_pieno >= 0.40).where(reg.quota_tempo_pieno.notna()), peso=w),
        conta("Tempo pieno >= 50% degli alunni della primaria statale (2024/25)", reg, (reg.quota_tempo_pieno >= 0.50).where(reg.quota_tempo_pieno.notna()), peso=w),
        conta("Tempo pieno >= 40%, per provincia (2024/25)", tp_prov, tp_prov.quota_tempo_pieno >= 0.40, "province", peso="alunni_primaria"),
        conta("Tempo pieno >= 25%, per provincia (2024/25)", tp_prov, tp_prov.quota_tempo_pieno >= 0.25, "province", peso="alunni_primaria"),
        conta("Rischio dispersione implicita in III media <= 10% (2026)", reg, reg.rischio_disp_implicita_III_media_2026 <= 10),
        conta("Rischio dispersione implicita in III media <= 15% (2026)", reg, reg.rischio_disp_implicita_III_media_2026 <= 15),
        conta("Dispersione implicita all'ultimo anno <= 5% (2026)", reg, reg.disp_implicita_ultimo_anno_2026 <= 5),
        conta("Sotto i traguardi in III media <= 40% sia in Italiano sia in Matematica (2026)", reg,
              (reg.trag_III_media_ita >= 0.60) & (reg.trag_III_media_mat >= 0.60)),
        conta("Sotto i traguardi all'ultimo anno <= 50% in Matematica (2026)", reg, reg.trag_ultimo_mat >= 0.50),
        conta("Abbandono precoce 18-24 <= 9% (obiettivo UE 2030, dato 2025)", reg, (reg.elet_2025 <= 9).where(reg.elet_2025.notna())),
        conta("Supplenti su posti comuni <= 10% (2024/25)", reg, (reg.quota_supplenti_posti_comuni <= 0.10).where(reg.quota_supplenti_posti_comuni.notna())),
        conta("Supplenti su posti comuni <= 10%, per provincia (2024/25)", sup_prov, sup_prov.quota_supplenti_posti_comuni <= 0.10, "province"),
        conta("Supplenti sul sostegno <= 40%, per provincia (2024/25)", sup_prov, sup_prov.quota_supplenti_sostegno <= 0.40, "province"),
        conta("Mensa in almeno metà dei plessi di primaria (2018/19)", reg, (reg.quota_plessi_primaria_con_mensa >= 0.5).where(reg.quota_plessi_primaria_con_mensa.notna()), peso=w),
    ]
    sintesi = pd.DataFrame(std)
    salva(sintesi, "05b_standard_regioni", "INVALSI 2026, MIM open data, Eurostat; elaborazione GovernAI", URL_INVALSI + "; " + MIM,
          "quante regioni o province rispettano soglie candidate (ipotesi di lavoro, non norme); Mezzogiorno = 8 regioni", area=AREA)

    pd.set_option("display.width", 250)
    print(reg.drop(columns=["nuts2"]).to_string(index=False))
    print()
    print(sintesi.to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
