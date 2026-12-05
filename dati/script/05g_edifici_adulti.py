"""Area 05 (Istruzione), secondo giro sull'equità per gruppo: edifici scolastici e adulti con poche competenze.

Metodo. Tre blocchi.
1. Anagrafe dell'edilizia scolastica (MIM, open data, a.s. 2024/25, dati forniti da Comuni e Province, edifici
   statali e della Valle d'Aosta; mancano Trento e Bolzano). Si scaricano sei file per edificio e punto di erogazione
   del servizio (PES): anagrafica (comune, provincia), età, certificazioni di sicurezza, vincoli e zona sismica,
   ambienti (mensa, palestra), barriere architettoniche; il file delle unità strutturali (stato sismico) è lo stesso
   usato da 05b. Per ogni edificio un attributo vale «SI» se almeno una riga dell'edificio dice SI, «NON DEFINITO» se
   tutte le righe dicono NON DEFINITO, altrimenti «NO» (gli «IN PARTE» contano come NO). Si producono indicatori per
   regione e per provincia (sigla), e un incrocio tra zona sismica 1-2 e stato sismico dell'edificio.
2. Serie Eurostat: adulti 25-64 con al più la licenza media per regione NUTS2 e sesso (edat_lfse_04); formazione
   nelle ultime 4 settimane per titolo di studio e condizione (trng_lfse_03, trng_lfse_02) e per regione (trng_lfse_04);
   indagine sull'educazione degli adulti AES, 12 mesi, per titolo, condizione e professione (trng_aes_102/103/104);
   imprese che formano e partecipanti per dimensione d'impresa (CVTS: trng_cvt_01s, trng_cvt_12s).
3. Cifre trascritte a mano da PDF e pagine ufficiali (tabella 05g_cifre_trascritte, con fonte e URL per riga):
   OCSE e INAPP su PIAAC 2023; MIM-INDIRE e MIM sui CPIA; Cittadinanzattiva, XXIV Rapporto sulla sicurezza delle
   scuole (settembre 2026, fonte secondaria su dati MIM, INAIL, Italia Domani); Fondazione Agnelli, PNRR per
   l'istruzione (dati Italia Domani al 26/2/2026); Ministero del lavoro, report di monitoraggio GOL (ottobre 2026,
   dati al 31/8/2026); INAPP, XXV Rapporto sulla formazione continua 2024-2025 (giugno 2026); MEXT (Giappone).

Esecuzione: python 05g_edifici_adulti.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive dati/serie/05g_*.csv e le registra in _registro_05g.csv. I file grezzi sono in dati/raw/05g_*.
Limiti: l'anagrafe è compilata dagli enti proprietari e la Corte dei conti ne segnala l'incompletezza; «NO» per un
certificato può voler dire «non caricato». La zona sismica è quella nazionale del comune (1 = più alta). Le cifre
PNRR di Cittadinanzattiva (13/6/2026) e della Fondazione Agnelli (26/2/2026) hanno date e definizioni diverse.
"""
from __future__ import annotations

import shutil
import sys
import time
from pathlib import Path

import pandas as pd
import requests

from fonti import HEADERS, RAW, eurostat, salva, scarica

AREA = "05g"
MIM = "https://dati.istruzione.it/opendata/opendata/catalogo/elements1/"
SUFFISSO = "202120242520250806.csv"
FILE_MIM = {k: f"{k}{SUFFISSO}" for k in
            ("EDIANAGRAFESTA", "EDIETAORIGINESTA", "EDICONSICUREZZASTA", "EDIVINCOLISTA", "EDIAMBFUNZSTA", "EDISUPBARARCSTA")}
FILE_MIM["EDIUNITASTRUTSTA"] = "EDIUNITASTRUTSTA20242520250806.csv"
URL_MIM_CATALOGO = "https://dati.istruzione.it/opendata/opendata/catalogo/elements1/?area=Edilizia%20Scolastica"

SIGLE = {
    "Piemonte": "TO VC NO CN AT AL BI VB", "Valle d'Aosta": "AO", "Liguria": "IM SV GE SP",
    "Lombardia": "VA CO SO MI BG BS PV CR MN LC LO MB", "Veneto": "VR VI BL TV VE PD RO",
    "Friuli-Venezia Giulia": "UD GO TS PN", "Emilia-Romagna": "PC PR RE MO BO FE RA FC RN",
    "Toscana": "MS LU PT FI LI PI AR SI GR PO", "Umbria": "PG TR", "Marche": "PU AN MC AP FM",
    "Lazio": "VT RI RM LT FR", "Abruzzo": "AQ TE PE CH", "Molise": "CB IS", "Campania": "CE BN NA AV SA",
    "Puglia": "FG BA TA BR LE BT", "Basilicata": "PZ MT", "Calabria": "CS CZ RC KR VV",
    "Sicilia": "TP PA ME AG CL EN CT RG SR", "Sardegna": "SS NU CA OR SU",
}
SIGLA_REGIONE = {s: r for r, ss in SIGLE.items() for s in ss.split()}
MEZZOGIORNO = {"Abruzzo", "Molise", "Campania", "Puglia", "Basilicata", "Calabria", "Sicilia", "Sardegna"}
NUTS2_IT = ["ITC1", "ITC2", "ITC3", "ITC4", "ITH1", "ITH2", "ITH3", "ITH4", "ITH5", "ITI1", "ITI2", "ITI3", "ITI4",
            "ITF1", "ITF2", "ITF3", "ITF4", "ITF5", "ITF6", "ITG1", "ITG2"]
GEO5 = ["IT", "EU27_2020", "DE", "FR", "ES"]


# --- Utilità -------------------------------------------------------------------------------------------------

def _salva_es(df: pd.DataFrame, nome: str, dataset: str, nota: str) -> pd.DataFrame:
    df = df.drop(columns=[c for c in ("freq",) if c in df.columns])
    salva(df, nome, f"Eurostat {dataset}", df.attrs.get("url", ""), nota, area=AREA)
    return df


def _v(df: pd.DataFrame, **f) -> float | None:
    m = pd.Series(True, index=df.index)
    for k, v in f.items():
        m &= df[k].astype(str) == str(v)
    s = df.loc[m, "valore"]
    return float(s.iloc[0]) if len(s) else None


def scarica_mim(chiave: str, giorni: int = 60, timeout: int = 900) -> Path:
    """Scarica un file MIM in dati/raw/05g_mim_<file>, riusando la copia se recente (il sito MIM è lento).
    Per le unità strutturali riusa la copia già scaricata da 05b, se presente."""
    nome = f"05g_mim_{FILE_MIM[chiave]}"
    dest = RAW / nome
    if dest.exists() and time.time() - dest.stat().st_mtime < giorni * 86400:
        return dest
    vecchio = RAW / f"05b_mim_{FILE_MIM[chiave]}"
    if not dest.exists() and vecchio.exists():
        shutil.copyfile(vecchio, dest)
        return dest
    try:
        r = requests.get(MIM + FILE_MIM[chiave], headers=HEADERS, timeout=timeout)
        r.raise_for_status()
        if r.content[:15].lstrip().lower().startswith(b"<!doctype html"):
            raise requests.RequestException("pagina HTML invece del file")
        dest.write_bytes(r.content)
    except requests.RequestException as e:
        if not dest.exists():
            raise
        print(f"attenzione: {nome} non riscaricato ({e}), uso la copia locale")
    return dest


def _per_edificio(d: pd.DataFrame, col: str) -> pd.Series:
    """SI se almeno una riga dell'edificio è SI; NON DEFINITO se tutte lo sono; altrimenti NO."""
    g = d.groupby("CODICEEDIFICIO")[col]
    si = g.apply(lambda s: (s == "SI").any())
    nd = g.apply(lambda s: (s == "NON DEFINITO").all())
    return pd.Series(["SI" if a else ("NON DEFINITO" if b else "NO") for a, b in zip(si, nd)], index=si.index)


# --- 1. Edifici scolastici -----------------------------------------------------------------------------------

def edifici() -> dict:
    # keep_default_na=False: la sigla "NA" (Napoli) non deve diventare un valore mancante
    leggi = {k: pd.read_csv(scarica_mim(k), dtype=str, keep_default_na=False, na_values=[""]) for k in FILE_MIM}
    an = leggi["EDIANAGRAFESTA"].drop_duplicates("CODICEEDIFICIO").set_index("CODICEEDIFICIO")
    e = pd.DataFrame(index=an.index)
    e["sigla"] = an.SIGLAPROVINCIA
    e["regione"] = e.sigla.map(SIGLA_REGIONE)
    e["comune"] = an.DESCRIZIONECOMUNE
    # età
    eta = leggi["EDIETAORIGINESTA"].drop_duplicates("CODICEEDIFICIO").set_index("CODICEEDIFICIO")
    per = eta.PERIODOCOSTRUZIONE
    prima76 = {"prima del 1800", "tra il 1800 e il 1899", "tra il 1900 e il 1933", "tra il 1934 e il 1949",
               "tra il 1950 e il 1970", "tra il 1971 e il 1975"}
    e["eta_nota"] = per != "NON DEFINITO"
    e["prima_1976"] = per.isin(prima76)
    e["dal_2009"] = per.isin({"tra il 2009 e il 2017", "dal 2018 in poi"})
    anno = pd.to_numeric(eta.ANNOCOSTRUZIONE, errors="coerce")
    e["anno_costruzione"] = anno.where((anno > 1000) & (anno <= 2025))
    # certificazioni
    c = leggi["EDICONSICUREZZASTA"]
    e["agibilita"] = _per_edificio(c, "CERTIFICATOSEGNALAZIONEAGIBILITA")
    e["cpi"] = _per_edificio(c, "CERTIFICATOPREVENZIONEINCENDI")
    e["scia_antincendio"] = _per_edificio(c, "SCIAANTINCENDIO")
    e["antincendio"] = ["SI" if a == "SI" or b == "SI" else ("NON DEFINITO" if a == "NON DEFINITO" and b == "NON DEFINITO" else "NO")
                        for a, b in zip(e.cpi, e.scia_antincendio)]
    e["piano_evacuazione"] = _per_edificio(c, "PIANOEVACUAZIONE")
    # zona sismica e stato sismico
    v = leggi["EDIVINCOLISTA"].drop_duplicates("CODICEEDIFICIO").set_index("CODICEEDIFICIO")
    e["zona_sismica"] = pd.to_numeric(v.CLASSIFICAZIONESISMICANAZIONALE, errors="coerce")
    s = leggi["EDIUNITASTRUTSTA"]
    gs = s.groupby("CODICEEDIFICIO")
    st = pd.DataFrame({
        "progettato_antisismico": gs.PROGETTATONORMATIVATECNICAANTISISMICA.apply(lambda x: (x == "SI").any()),
        "adeguato": gs.ADEGUAMENTOSISMICO.apply(lambda x: (x == "SI").any()),
        "migliorato": gs.MIGLIORAMENTOSISMICO.apply(lambda x: (x == "SI").any()),
        "sismica_non_definita": gs.ADEGUAMENTOSISMICO.apply(lambda x: (x == "NON DEFINITO").all()),
        "collaudo_statico": gs.CERTIFICATOCOLLAUDOSTATICO.apply(lambda x: (x == "SI").all()),
    })
    e = e.join(st)
    for col in ("progettato_antisismico", "adeguato", "migliorato", "sismica_non_definita", "collaudo_statico"):
        e[col] = e[col].fillna(False).astype(bool)
    e["sicuro_sismico"] = e.progettato_antisismico | e.adeguato
    e["zona_alta"] = e.zona_sismica.isin([1, 2])
    e["alta_non_sicuro"] = e.zona_alta & ~e.sicuro_sismico & ~e.migliorato
    # ambienti e barriere
    a = leggi["EDIAMBFUNZSTA"]
    e["mensa"] = _per_edificio(a, "MENSA")
    e["palestra"] = _per_edificio(a, "PALESTRA")
    b = leggi["EDISUPBARARCSTA"]
    e["barriere_superate"] = _per_edificio(b, "ACCORGIMENTISUPERAMENTOBARRIEREARCHITETTONICHE")
    e["ascensore_disabili"] = _per_edificio(b, "ASCENSORETRASPORTODISABILI")
    e = e.reset_index()

    def quote(g: pd.DataFrame) -> pd.Series:
        n = len(g)
        nota = g.eta_nota.sum()
        za = g.zona_alta.sum()
        return pd.Series({
            "edifici": n,
            "quota_eta_non_nota": round(1 - nota / n, 3),
            "quota_prima_1976_su_eta_nota": round(g.prima_1976.sum() / nota, 3) if nota else None,
            "quota_dal_2009_su_eta_nota": round(g.dal_2009.sum() / nota, 3) if nota else None,
            "eta_media_anni": round(2025 - g.anno_costruzione.mean(), 1) if g.anno_costruzione.notna().any() else None,
            "quota_agibilita_si": round((g.agibilita == "SI").mean(), 3),
            "quota_agibilita_non_definita": round((g.agibilita == "NON DEFINITO").mean(), 3),
            "quota_antincendio_si_cpi_o_scia": round((g.antincendio == "SI").mean(), 3),
            "quota_piano_evacuazione_si": round((g.piano_evacuazione == "SI").mean(), 3),
            "quota_collaudo_statico_tutte_unita": round(g.collaudo_statico.mean(), 3),
            "quota_zona_sismica_1_2": round(za / n, 3),
            "edifici_zona_1_2": int(za),
            "quota_progettati_o_adeguati_tutti": round(g.sicuro_sismico.mean(), 3),
            "quota_progettati_o_adeguati_in_zona_1_2": round(g.loc[g.zona_alta, "sicuro_sismico"].mean(), 3) if za else None,
            "quota_sismica_non_definita_in_zona_1_2": round(g.loc[g.zona_alta, "sismica_non_definita"].mean(), 3) if za else None,
            "edifici_zona_1_2_non_progettati_ne_adeguati_ne_migliorati": int(g.alta_non_sicuro.sum()),
            "quota_mensa_si": round((g.mensa == "SI").mean(), 3),
            "quota_palestra_si": round((g.palestra == "SI").mean(), 3),
            "quota_barriere_superate_si": round((g.barriere_superate == "SI").mean(), 3),
            "quota_ascensore_disabili_si": round((g.ascensore_disabili == "SI").mean(), 3),
        })

    e["area"] = e.regione.map(lambda r: "Mezzogiorno" if r in MEZZOGIORNO else ("Centro-Nord" if isinstance(r, str) else None))
    naz = pd.concat([quote(e).rename("Italia"), quote(e[e.area == "Mezzogiorno"]).rename("Mezzogiorno"),
                     quote(e[e.area == "Centro-Nord"]).rename("Centro-Nord")], axis=1).T
    reg = e.groupby("regione")[e.columns.drop("regione")].apply(quote)
    prov = e.groupby(["regione", "sigla"])[e.columns.drop(["regione", "sigla"])].apply(quote)
    tutte = pd.concat([naz.reset_index(names="territorio").assign(livello="nazionale"),
                       reg.reset_index().rename(columns={"regione": "territorio"}).assign(livello="regione")])
    nota = ("Anagrafe edilizia scolastica MIM 2024/25, edifici attivi statali + Valle d'Aosta (Trento e Bolzano esclusi); "
            "un edificio è SI se almeno una riga (punto di erogazione) è SI. Antincendio = CPI o SCIA. Zona sismica nazionale "
            "del comune (1-2 = alta). «Progettati o adeguati» = progettato con norme antisismiche o adeguato; il «miglioramento» "
            "è contato a parte. Età media su anno di costruzione noto. Dati dichiarati dagli enti proprietari.")
    salva(tutte, "05g_edifici_regioni", "MIM, Anagrafe edilizia scolastica, open data 2024/25", URL_MIM_CATALOGO, nota, area=AREA)
    salva(prov.reset_index(), "05g_edifici_province", "MIM, Anagrafe edilizia scolastica, open data 2024/25", URL_MIM_CATALOGO, nota, area=AREA)

    # plessi di primaria: mensa e palestra (per punto di erogazione del servizio)
    am = leggi["EDIAMBFUNZSTA"]
    am = am[am.CODICESCUOLA.str[2:4] == "EE"]
    pl = am.groupby("CODICESCUOLA").agg(mensa=("MENSA", lambda x: (x == "SI").any()), palestra=("PALESTRA", lambda x: (x == "SI").any()),
                                        edificio=("CODICEEDIFICIO", "first"))
    pl["regione"] = pl.edificio.map(e.set_index("CODICEEDIFICIO").regione)
    pl["sigla"] = pl.edificio.map(e.set_index("CODICEEDIFICIO").sigla)
    pr = pl.groupby("regione").agg(plessi_primaria=("mensa", "size"), quota_con_mensa=("mensa", "mean"), quota_con_palestra=("palestra", "mean")).round(3)
    pp = pl.groupby(["regione", "sigla"]).agg(plessi_primaria=("mensa", "size"), quota_con_mensa=("mensa", "mean"), quota_con_palestra=("palestra", "mean")).round(3)
    salva(pd.concat([pr.reset_index().assign(livello="regione"), pp.reset_index().assign(livello="provincia")]),
          "05g_primaria_mensa_palestra", "MIM, Anagrafe edilizia scolastica, open data 2024/25 (ambienti funzionali)", URL_MIM_CATALOGO,
          "plessi di scuola primaria (codice EE) con almeno un edificio dotato di mensa o palestra, 2024/25; confronto con il 2018/19 in 05b", area=AREA)

    # incrocio zona sismica x stato sismico (nazionale)
    e["stato_sismico"] = e.apply(lambda r: "progettato o adeguato" if r.sicuro_sismico else ("migliorato" if r.migliorato else
                                 ("non definito" if r.sismica_non_definita else "nessun intervento registrato")), axis=1)
    x = pd.crosstab(e.zona_sismica, e.stato_sismico, margins=True, margins_name="totale").reset_index()
    salva(x, "05g_zona_stato_sismico", "MIM, Anagrafe edilizia scolastica, open data 2024/25 (vincoli + unità strutturali)", URL_MIM_CATALOGO,
          "numero di edifici per zona sismica nazionale del comune (1 = pericolosità più alta) e stato sismico dichiarato", area=AREA)

    i = naz.loc["Italia"]
    return {"edifici": int(i.edifici), "agibilita": i.quota_agibilita_si, "antincendio": i.quota_antincendio_si_cpi_o_scia,
            "zona12": int(i.edifici_zona_1_2), "zona12_sicuri": i.quota_progettati_o_adeguati_in_zona_1_2,
            "zona12_non_sicuri": int(i.edifici_zona_1_2_non_progettati_ne_adeguati_ne_migliorati),
            "prima1976": i.quota_prima_1976_su_eta_nota, "mensa_primaria": round(pl.mensa.mean(), 3),
            "palestra_primaria": round(pl.palestra.mean(), 3)}


# --- 2. Eurostat: adulti con poche competenze e formazione ---------------------------------------------------

def adulti_eurostat() -> dict:
    d = eurostat("edat_lfse_04", since="2015", geo=NUTS2_IT + GEO5, sex=["F", "M", "T"], age="Y25-64", isced11="ED0-2", unit="PC")
    _salva_es(d, "05g_adulti_licenza_media_regioni", "edat_lfse_04",
              "% di persone 25-64 anni con al più la licenza media (ISCED 0-2), per regione NUTS2 e sesso")
    t = eurostat("trng_lfse_03", since="2015", geo=GEO5, sex=["F", "M", "T"], age="Y25-64", isced11=["ED0-2", "ED3_4", "ED5-8", "TOTAL"], unit="PC")
    _salva_es(t, "05g_formazione_per_titolo", "trng_lfse_03", "% di 25-64enni in istruzione o formazione nelle ultime 4 settimane, per titolo di studio")
    w = eurostat("trng_lfse_02", since="2015", geo=GEO5, sex="T", age="Y25-64", wstatus=["EMP", "UNE", "INAC", "POP"], unit="PC")
    _salva_es(w, "05g_formazione_per_condizione", "trng_lfse_02", "% di 25-64enni in formazione (4 settimane) per condizione: occupati, disoccupati, inattivi")
    try:
        r = eurostat("trng_lfse_04", since="2018", geo=NUTS2_IT + ["IT", "EU27_2020"], sex="T", age="Y25-64", unit="PC")
        _salva_es(r, "05g_formazione_regioni", "trng_lfse_04", "% di 25-64enni in formazione (4 settimane) per regione NUTS2")
    except Exception as ex:
        print("trng_lfse_04 non disponibile:", ex)
    for ds, nome, extra, nota in [
        ("trng_aes_102", "05g_aes_per_titolo", {"isced11": ["ED0-2", "ED3_4", "ED5-8", "TOTAL"]}, "AES: % di 25-64enni con istruzione o formazione nei 12 mesi (FE_NFE = formale o non formale; NFE = non formale), per titolo"),
        ("trng_aes_103", "05g_aes_per_condizione", {"wstatus": ["EMP", "UNE", "INAC", "POP"]}, "AES: % di 25-64enni in formazione nei 12 mesi, per condizione"),
        ("trng_aes_104", "05g_aes_per_professione", {"isco08": ["OC1-3", "OC4_5", "OC6-8", "OC9", "TOTAL"]}, "AES: % di 25-64enni in formazione nei 12 mesi, per professione (OC1-3 alte, OC9 elementari)"),
    ]:
        a = eurostat(ds, since="2011", geo=GEO5, age="Y25-64", training=["FE_NFE", "NFE"], unit="PC", **extra)
        _salva_es(a, nome, ds, nota)
    c = eurostat("trng_cvt_01s", geo=GEO5, training=["CO", "OF", "NO_CVT"], size_emp=["10-49", "50-249", "GE250", "TOTAL"], unit="PC")
    _salva_es(c, "05g_cvts_imprese_dimensione", "trng_cvt_01s", "CVTS: % di imprese con 10+ addetti che fanno corsi (CO), altre forme (OF) o nessuna formazione, per dimensione")
    try:
        p = eurostat("trng_cvt_12s", geo=GEO5, size_emp=["10-49", "50-249", "GE250", "TOTAL"], unit="PC")
        _salva_es(p, "05g_cvts_partecipanti_dimensione", "trng_cvt_12s", "CVTS: partecipanti ai corsi in % degli addetti, per dimensione d'impresa")
    except Exception as ex:
        print("trng_cvt_12s non disponibile:", ex)
    a = max(d.time.astype(int))
    at = max(t.time.astype(int))
    return {"anno": a, "licenza_media_IT": _v(d, geo="IT", sex="T", time=a), "licenza_media_UE": _v(d, geo="EU27_2020", sex="T", time=a),
            "formazione_ED02": _v(t, geo="IT", sex="T", isced11="ED0-2", time=at), "formazione_ED58": _v(t, geo="IT", sex="T", isced11="ED5-8", time=at),
            "formazione_ED02_UE": _v(t, geo="EU27_2020", sex="T", isced11="ED0-2", time=at)}


# --- 3. Cifre trascritte -------------------------------------------------------------------------------------

U_OCSE = "https://inapp.gov.it/wp-content/uploads/Non-organizzati/PIAAC_IIc_Country-note_EN.pdf"
U_INAPP_PIAAC = "https://www.inapp.gov.it/wp-content/uploads/Non-organizzati/INAPP-PIAAC-Short-report.pdf"
U_CPIA = "https://www.italiaoggi.it/settori/scuola/istruzione-adulti-oltre-mezzo-milione-in-formazione-irywcavd"
U_CPIA2 = "https://en.ilsole24ore.com/art/almost-185000-foreign-nationals-have-attended-literacy-and-italian-language-courses-AJ0O7CUB"
U_CITT = "https://certifico.com/component/attachments/download/63808"
U_AGN = "https://www.fondazioneagnelli.it/wp-content/uploads/2026/06/PNRR_istruzione_2026.pdf"
U_GOL = "https://www.lavoro.gov.it/strumenti-e-servizi/report-monitoraggio-programma-gol-ottobre-2026"
U_INAPP_FC = "https://www.camera.it/temiap/2026/07/06/OCD177-9107.pdf"
U_JP = "https://www.preventionweb.net/files/61551_csspolicycasestudyjapanguidinglocal.pdf"

F_OCSE = "OCSE, Survey of Adult Skills 2023, Country note Italia (dicembre 2024)"
F_INAPP_PIAAC = "INAPP, Le competenze cognitive degli adulti in Italia, Short report PIAAC ciclo 2 (dicembre 2024)"
F_CPIA = "MIM-INDIRE, primo rapporto nazionale sull'istruzione degli adulti (giugno 2026), sintesi ItaliaOggi 9/6/2026"
F_CPIA2 = "MIM, dati sull'istruzione degli adulti 2025/26 (settembre 2026), sintesi Il Sole 24 Ore"
F_CITT = "Cittadinanzattiva, XXIV Rapporto sulla sicurezza delle scuole, abstract (settembre 2026)"
F_AGN = "Fondazione Agnelli, Il PNRR per l'istruzione: a che punto siamo? (giugno 2026, dati Italia Domani al 26/2/2026)"
F_GOL = "Ministero del lavoro, Report di monitoraggio GOL, ottobre 2026 (dati al 31/8/2026)"
F_INAPP_FC = "INAPP, XXV Rapporto sulla formazione continua 2024-2025 (trasmesso alla Camera il 26/6/2026)"
F_JP = "MEXT via PreventionWeb/Banca mondiale GPSS, case study Giappone"


PDF = {"05g_inapp_piaac_short_report.pdf": U_INAPP_PIAAC, "05g_cittadinanzattiva_xxiv_abstract.pdf": U_CITT,
       "05g_cittadinanzattiva_xxiv_rapporto.pdf": "https://certifico.com/component/attachments/download/63807",
       "05g_agnelli_pnrr_istruzione_2026.pdf": U_AGN,
       "05g_agnelli_pnrr_comunicato_2026.pdf": "https://www.fondazioneagnelli.it/wp-content/uploads/2026/06/CS-FONDAZIONE-AGNELLI-PNRR-ISTRUZIONE-FINALE-23062026.pdf",
       "05g_inapp_formazione_continua_xxv.pdf": U_INAPP_FC}


def scarica_pdf() -> None:
    """Conserva in dati/raw le fonti PDF da cui sono trascritte le cifre (se il sito rifiuta, si usa la copia esistente).
    Il report GOL di ottobre 2026 è stato salvato a mano dalla pagina del Ministero del lavoro (05g_gol_report_ottobre_2026.pdf)."""
    for nome, url in PDF.items():
        try:
            scarica(url, nome)
        except Exception as ex:
            print(f"attenzione: {nome} non scaricato ({ex.__class__.__name__})")


def cifre_trascritte() -> pd.DataFrame:
    scarica_pdf()
    r: list[tuple] = []

    def add(tema, indicatore, territorio, valore, unita, anno, fonte, url, nota=""):
        r.append((tema, indicatore, territorio, valore, unita, anno, fonte, url, nota))

    # PIAAC 2023
    for ind, v, u in [("literacy, punteggio medio 16-65", 245, "punti"), ("literacy, media OCSE", 260, "punti"),
                      ("numeracy, punteggio medio", 244, "punti"), ("adulti a livello 1 o inferiore in literacy", 35, "%"),
                      ("idem, media OCSE", 26, "%"), ("adulti a livello 1 o inferiore in numeracy", 35, "%"), ("idem numeracy, media OCSE", 25, "%"),
                      ("adulti a livello 1 o inferiore nel problem solving adattivo", 46, "%"), ("adulti nei due livelli più bassi in tutti e tre i domini", 26, "%"),
                      ("divario di literacy diploma - senza diploma (25-65)", 35, "punti"), ("idem, media OCSE", 43, "punti"),
                      ("divario di literacy nati all'estero da genitori stranieri vs nativi, grezzo", 30, "punti"),
                      ("idem, a parità di caratteristiche", 13, "punti"), ("divario di numeracy uomini - donne", 7, "punti"),
                      ("calo di literacy della generazione 44-54enne nel 2012, a 55-65 anni nel 2023", 18, "punti")]:
        add("PIAAC", ind, "Italia", v, u, 2023, F_OCSE, U_OCSE)
    for terr, lit, num, low_l, low_n in [("Nord-ovest", 255, 253, 30.3, 30.6), ("Nord-est", 262, 263, 21.2, 20.5), ("Centro", 253, 253, 27.5, 26.8),
                                         ("Sud", 225, 223, 48.7, 51.2), ("Isole", 223, 220, 52.9, 54.4)]:
        add("PIAAC", "literacy, punteggio medio", terr, lit, "punti", 2023, F_INAPP_PIAAC, U_INAPP_PIAAC, "p. 7")
        add("PIAAC", "numeracy, punteggio medio", terr, num, "punti", 2023, F_INAPP_PIAAC, U_INAPP_PIAAC, "p. 7")
        add("PIAAC", "low performer (livello 1 o inferiore) in literacy", terr, low_l, "%", 2023, F_INAPP_PIAAC, U_INAPP_PIAAC, "p. 7")
        add("PIAAC", "low performer in numeracy", terr, low_n, "%", 2023, F_INAPP_PIAAC, U_INAPP_PIAAC, "p. 7")
    add("PIAAC", "low performer in literacy, ciclo 1 (2012)", "Italia", 27.7, "%", 2012, F_INAPP_PIAAC, U_INAPP_PIAAC, "p. 10")
    add("PIAAC", "low performer in literacy, ciclo 2 (2023)", "Italia", 34.6, "%", 2023, F_INAPP_PIAAC, U_INAPP_PIAAC, "p. 10")
    add("PIAAC", "aumento dei low performer in literacy 2012-2023", "Sud", 13.9, "punti %", 2023, F_INAPP_PIAAC, U_INAPP_PIAAC, "p. 11")
    add("PIAAC", "aumento dei low performer in literacy 2012-2023", "Isole", 19.0, "punti %", 2023, F_INAPP_PIAAC, U_INAPP_PIAAC, "p. 11")
    for terr, occ, dis, ina in [("Italia", 251, 228, 223), ("Nord-ovest", 257, 241, 241), ("Nord-est", 262, 261, 242), ("Centro", 258, 246, 225),
                                ("Sud", 235, 210, 207), ("Isole", 218, 216, 212), ("Media OCSE", 265, 246, 232)]:
        for cond, v in (("occupati", occ), ("in cerca di occupazione", dis), ("inattivi", ina)):
            add("PIAAC", f"literacy media 25-65 non in istruzione: {cond}", terr, v, "punti", 2023, F_INAPP_PIAAC, U_INAPP_PIAAC, "tab. 1, p. 13")
    # CPIA
    for ind, v, u in [("adulti in percorsi di istruzione degli adulti (CPIA e secondo livello)", 524000, "n. (oltre)"), ("quota stranieri", 75, "% (oltre)"),
                      ("CPIA attivi", 130, "n."), ("sedi associate di primo livello", 936, "n."), ("istituti di secondo livello (serali)", 1018, "n."),
                      ("iscritti alfabetizzazione e italiano per stranieri", 178637, "n."), ("iscritti primo livello (licenza media, biennio)", 64312, "n."),
                      ("iscritti secondo livello (diploma serale)", 83695, "n."), ("iscritti ad ampliamento dell'offerta formativa", 197655, "n."),
                      ("iscritti a rischio di dispersione", 114325, "n."), ("idem, quota", 64, "%"), ("docenti di primo livello", 4100, "n. (oltre)"),
                      ("studenti detenuti", 16678, "n."), ("utenza straniera nei patti formativi", 91, "%")]:
        add("CPIA", ind, "Italia", v, u, "2024/25 (probabile)", F_CPIA, U_CPIA, "anno non indicato nell'articolo: da verificare sul rapporto")
    add("CPIA", "iscritti al sistema di istruzione degli adulti", "Italia", 337045, "n.", "2025/26", F_CPIA2, U_CPIA2, "dato MIM di fine settembre 2026; perimetro diverso dai 524 mila")
    add("CPIA", "frequentanti corsi di alfabetizzazione per stranieri", "Italia", 184946, "n.", "2025/26", F_CPIA2, U_CPIA2)
    add("CPIA", "posti in organico per alfabetizzazione e primo livello 2021/22", "Italia", 5193, "n.", "2021/22", F_CPIA2, U_CPIA2)
    add("CPIA", "posti in organico per alfabetizzazione e primo livello 2025/26", "Italia", 5687, "n.", "2025/26", F_CPIA2, U_CPIA2)
    # Cittadinanzattiva XXIV
    for ind, v, u in [("crolli e distacchi (rassegna stampa) set 2025-ago 2026", 68, "n."), ("feriti nei crolli", 12, "n."), ("crolli anno precedente", 71, "n."),
                      ("infortuni di studenti denunciati all'INAIL 2025", 80871, "n."), ("infortuni di studenti 2024", 78365, "n."),
                      ("infortuni mortali di studenti denunciati gen-mag 2026", 10, "n."),
                      ("edifici adeguati sismicamente", 3386, "n."), ("edifici migliorati sismicamente", 2985, "n."), ("edifici progettati con norma sismica", 13379, "n."),
                      ("interventi PNRR di adeguamento o miglioramento sismico", 864, "n."), ("edifici in aree a pericolosità idraulica P1-P3", 7543, "n."),
                      ("edifici in aree a pericolosità da frana (P1-P4 e attenzione)", 5113, "n."), ("edifici in frana P3-P4", 842, "n."),
                      ("scuole (PES) con condizionamento o ventilazione", 7.42, "%"), ("edifici con amianto stimati (INAIL)", 14000, "n. (oltre)"),
                      ("PES con piano di evacuazione: Abruzzo", 35.89, "%"), ("PES con documento di valutazione dei rischi: Abruzzo", 35.95, "%"),
                      ("PNRR nuove scuole: interventi", 206, "n."), ("PNRR nuove scuole: conclusi o in collaudo", 40, "%"), ("PNRR nuove scuole: fondi", 1150, "mln €"),
                      ("PNRR nidi e infanzia: interventi", 3841, "n."), ("PNRR nidi e infanzia: conclusi o in collaudo", 50, "%"), ("PNRR nidi e infanzia: fondi", 4384, "mln €"),
                      ("PNRR mense: interventi", 1993, "n."), ("PNRR mense: conclusi o in collaudo", 58, "%"), ("PNRR mense: fondi", 954, "mln €"),
                      ("PNRR mense: nuove costruzioni", 935, "n."), ("PNRR mense nuove al Sud", 520, "n."),
                      ("PNRR messa in sicurezza: interventi", 3079, "n."), ("PNRR messa in sicurezza: conclusi o in collaudo", 77, "%"), ("PNRR messa in sicurezza: fondi", 4867, "mln €"),
                      ("PNRR messa in sicurezza: conclusi, Sicilia", 52, "%"), ("PNRR palestre: interventi", 408, "n."), ("PNRR palestre: conclusi o in collaudo", 69, "%"),
                      ("PNRR palestre: fondi", 310, "mln €"), ("palestre: domande al primo avviso", 2555, "n."), ("palestre: fondi richiesti al primo avviso", 2000, "mln € (oltre)"),
                      ("Fondo unico edilizia scolastica, stanziamento definitivo 2025 (Corte dei conti)", 1240, "mln €"),
                      ("taglio investimenti edilizia scolastica 2025 rispetto al 2024 (Corte dei conti)", 307, "mln €"),
                      ("8 per mille Irpef statale scelto per edilizia scolastica, 2025", 70.0, "mln €"),
                      ("proposta Cittadinanzattiva: fondo annuo edilizia scolastica", 1000, "mln €/anno")]:
        add("edifici", ind, "Italia", v, u, 2026, F_CITT, U_CITT, "fonte secondaria: rassegna stampa, INAIL, Italia Domani al 13/6/2026, Corte dei conti")
    for reg, n in [("Piemonte", 1), ("Lombardia", 13), ("Trentino-Alto Adige", 1), ("Veneto", 3), ("Liguria", 7), ("Emilia-Romagna", 5), ("Toscana", 5),
                   ("Marche", 4), ("Lazio", 6), ("Campania", 5), ("Puglia", 1), ("Calabria", 3), ("Sicilia", 10), ("Sardegna", 4)]:
        add("edifici", "crolli e distacchi set 2025-ago 2026", reg, n, "n.", 2026, F_CITT, U_CITT, "rassegna stampa locale: conteggio non esaustivo")
    for reg, v in [("Friuli-Venezia Giulia", 100), ("Umbria", 100), ("Veneto", 91), ("Trentino-Alto Adige", 90), ("Emilia-Romagna", 87),
                   ("Marche", 45), ("Basilicata", 50), ("Lazio", 55), ("Campania", 57)]:
        add("PNRR", "palestre PNRR concluse o in collaudo", reg, v, "%", 2026, F_CITT, U_CITT, "Italia Domani al 13/6/2026")
    # Fondazione Agnelli: tabella 1 (milioni di euro) e tabella 6 (asili per regione)
    for misura, ass, prog, ftot, fpnrr, spesa_pnrr, pct in [
        ("Asili nido e scuole dell'infanzia", 3777, 3849, 5053, 4384, 2118, 48.3), ("Estensione del tempo pieno e mense", 960, 1994, 1086, 955, 386, 40.4),
        ("Infrastrutture sport a scuola", 300, 408, 353, 310, 170, 55.0), ("Messa in sicurezza e riqualificazione dell'edilizia scolastica", 4188, 3104, 6038, 4907, 2855, 58.2),
        ("Costruzione di nuove scuole mediante sostituzione di edifici", 800, 208, 1401, 1156, 556, 48.1), ("Totale istruzione", 19642, 67937, 22269, 19976, 9104, 45.6)]:
        for ind, v, u in [("risorse PNRR assegnate", ass, "mln €"), ("progetti", prog, "n."), ("finanziamento totale progetti", ftot, "mln €"),
                          ("finanziamento PNRR progetti", fpnrr, "mln €"), ("spesa PNRR sostenuta", spesa_pnrr, "mln €"), ("spesa su finanziamento PNRR", pct, "%")]:
            add("PNRR", f"{misura}: {ind}", "Italia", v, u, "26/2/2026", F_AGN, U_AGN, "tab. 1")
    for reg, v in [("Trentino-Alto Adige", 76.8), ("Friuli-Venezia Giulia", 68.2), ("Valle d'Aosta", 58.0), ("Veneto", 58.0), ("Emilia-Romagna", 51.3),
                   ("Lombardia", 46.0), ("Piemonte", 45.5), ("Sardegna", 44.1), ("Umbria", 42.3), ("Toscana", 38.1), ("Marche", 36.9), ("Abruzzo", 32.9),
                   ("Basilicata", 29.2), ("Liguria", 28.5), ("Campania", 27.5), ("Molise", 24.4), ("Puglia", 22.8), ("Calabria", 22.8), ("Sicilia", 21.1),
                   ("Lazio", 17.2), ("Italia", 34.0)]:
        add("PNRR", "asili e infanzia: % del finanziamento su progetti conclusi o in fase conclusiva", reg, v, "%", "26/2/2026", F_AGN, U_AGN, "tab. 6")
    add("PNRR", "asili: comuni sotto 1.000 abitanti con almeno un progetto", "Italia", 15.2, "%", "26/2/2026", F_AGN, U_AGN, "media nazionale 34,6%")
    # GOL
    gol = {"Abruzzo": (80361, 57805, 13251, 8607), "Basilicata": (59165, 36794, 10813, 9039), "Bolzano": (18714, 17341, 1669, 589),
           "Calabria": (209861, 151990, 35821, 27347), "Campania": (627049, 566887, 151733, 148029), "Emilia-Romagna": (328680, 272499, 78767, 72354),
           "Friuli-Venezia Giulia": (125629, 116636, 30385, 17801), "Lazio": (365917, 281157, 88758, 62171), "Liguria": (83666, 69444, 17967, 10043),
           "Lombardia": (656210, 431521, 112163, 61699), "Marche": (129563, 104488, 24532, 16145), "Molise": (19482, 11875, 1962, 1730),
           "Piemonte": (342016, 283615, 78269, 63470), "Puglia": (474204, 341721, 71221, 46124), "Sardegna": (198385, 134544, 26026, 13250),
           "Sicilia": (643601, 293233, 83406, 62338), "Toscana": (334745, 288180, 93137, 49246), "Trento": (34190, 32358, 9043, 4734),
           "Umbria": (75127, 64070, 19256, 8839), "Valle d'Aosta": (8588, 7657, 2192, 1419), "Veneto": (375735, 311384, 106906, 42118)}
    for reg, (pc, ben, form, dig) in gol.items():
        for ind, v in (("presi in carico", pc), ("beneficiari", ben), ("formati", form), ("di cui formati in competenze digitali", dig)):
            add("GOL", ind, reg, v, "n.", "31/8/2026", F_GOL, U_GOL, "tab. 4.1.1 e 4.3.1")
    for ind, v, u in [("presi in carico", 5190888, "n."), ("beneficiari", 3875199, "n."), ("formati", 1057277, "n."), ("formati digitali", 727092, "n."),
                      ("formati digitali sul totale dei formati", 68.8, "%"), ("formati del percorso 1 (vicini al lavoro) sul totale dei formati", 39.6, "%"),
                      ("formati del percorso 4 (lavoro e inclusione) sul totale dei formati", 4.7, "%"), ("ingressi nel percorso 4", 3.5, "%"),
                      ("formati sui presi in carico, percorso 1", 15.6, "%"), ("formati sui presi in carico, percorso 2", 27.7, "%")]:
        add("GOL", ind, "Italia", v, u, "31/8/2026", F_GOL, U_GOL, "nessuna ripartizione per titolo di studio nel report")
    # INAPP formazione continua
    for ind, v, u in [("contributo 0,30% del monte salari, 2024", 1200, "mln € (oltre)"), ("quota inoptata (non destinata ai Fondi)", 20, "% circa"),
                      ("prelievo annuo dello Stato sull'optato (L. 190/2014)", 120, "mln €"), ("quota effettiva del monte salari che arriva ai Fondi", 0.21, "%"),
                      ("lavoratori di imprese aderenti ai Fondi", 10286650, "n."), ("imprese aderenti attive", 761629, "n."),
                      ("dipendenti medi per impresa aderente", 13.5, "n."), ("avvisi dei Fondi 2024: spesa prevista", 328, "mln €"),
                      ("formazione 4 settimane 25-64 con istruzione terziaria, 2024", 22.3, "%"), ("idem, istruzione di base", 2.9, "%"),
                      ("idem, istruzione di base, UE27", 5.5, "%"), ("formazione occupati 25-64, 2024", 10.9, "%"), ("idem UE27", 14.3, "%"),
                      ("formazione disoccupati 25-64, 2024", 6.9, "%"), ("idem UE27", 15.3, "%"),
                      ("formazione dipendenti professioni alte (OC1-3), 2024", 18.0, "%"), ("idem artigiani e operai specializzati (OC6-7)", 4.3, "%"),
                      ("idem conduttori di impianti (OC8)", 4.8, "%"), ("formazione 55-64 anni, 2024", 6.8, "%"), ("idem UE27", 8.2, "%"),
                      ("adulti 18-64 con corsi sull'IA (INDACO 2025)", 2.4, "%"), ("idem, lavoratori meno qualificati", 1.1, "%"),
                      ("imprese grandi che investono in formazione", 70, "% circa"), ("microimprese che investono in formazione", 33, "% (meno di)")]:
        add("formazione continua", ind, "Italia", v, u, "2024-2025", F_INAPP_FC, U_INAPP_FC)
    # Cosa funziona altrove
    add("altrove", "Giappone: edifici scolastici pubblici antisismici 2002", "Giappone", 44.5, "%", 2002, F_JP, U_JP)
    add("altrove", "Giappone: edifici di elementari e medie antisismici 2016", "Giappone", 98, "%", 2016, F_JP, U_JP, "programma MEXT con contributo statale fino a 2/3 e obbligo di diagnosi")
    df = pd.DataFrame(r, columns=["tema", "indicatore", "territorio", "valore", "unita", "anno", "fonte", "url", "nota"])
    salva(df, "05g_cifre_trascritte", "Fonti varie trascritte a mano (vedi colonne fonte e url)", "vedi colonna url",
          "cifre copiate da PDF e pagine ufficiali o secondarie; nessuna elaborazione", area=AREA)
    return df


def main() -> int:
    out = {}
    try:
        out["edifici"] = edifici()
    except Exception as ex:
        print("ERRORE edifici:", ex)
        raise
    out["adulti"] = adulti_eurostat()
    out["trascritte"] = len(cifre_trascritte())
    for k, v in out.items():
        print(k, v)
    return 0


if __name__ == "__main__":
    sys.exit(main())
