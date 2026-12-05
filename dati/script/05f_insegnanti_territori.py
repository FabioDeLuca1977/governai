"""Area 05 (istruzione), secondo giro sull'equità: gli insegnanti e il territorio.

Sei blocchi:
1. Stipendi rispetto ai laureati e all'UE: OCSE, Education at a Glance (API SDMX, dataflow DSD_EAG_SAL_ACT
   TCH_REL, DSD_EAG_SAL_STA TCH, DSD_EAG_SAL_TREND ACT). Ultimo anno nell'API: 2022 (EAG 2024). Le cifre più
   recenti (EAG 2025-2026, Eurydice 2024/25, CCNL 2025-27) sono TRASCRITTE in `05f_cifre_trascritte`.
2. Età dei docenti: Eurostat educ_uoe_perp01 (Italia e UE, ISCED 1-3) e MIM open data per regione
   (DOCTIT e DOCSUPXXV 2024/25, fasce d'età).
3. Precari per regione nel tempo: MIM open data, supplenti annuali e fino al termine, 2016/17 e 2024/25.
4. Personale ATA: titolari e supplenti per regione, MIM open data 2024/25 (ATATIT, ATASUP).
5. Stesso stipendio, affitti diversi: canoni medi dei nuovi contratti ordinari di lungo periodo 2025 per regione
   e per grande città (Agenzia delle entrate, OMI, Rapporto immobiliare 2026, tabelle 53 e 54, lette dal PDF con
   pdfplumber) confrontati con lo stipendio d'ingresso del CCNL 2025-27 (tabelle A2 e A5, trascritte) e con un
   netto stimato da GovernAI (regole IRPEF 2026 semplificate, vedi `netto_stimato`).
6. Incentivi per le sedi difficili all'estero (Francia, Portogallo, Inghilterra, Stati Uniti): tabella trascritta.

Avvertenze: i file MIM riguardano le sole scuole statali e non coprono Valle d'Aosta, Trento e Bolzano. I supplenti
non comprendono le supplenze brevi. Il netto è una stima a fini di confronto, non una busta paga. Il canone OMI è
quello registrato nei nuovi contratti, non quello chiesto negli annunci (più alto).

Esecuzione: python 05f_insegnanti_territori.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive dati/serie/05f_*.csv e il registro _registro_05f.csv. I file scaricati sono in dati/raw/05f_*.
"""
from __future__ import annotations

import io
import re
import sys

import pandas as pd
import pdfplumber

from fonti import RAW, SERIE, eurostat, salva, scarica

AREA = "05f"
MIM = "https://dati.istruzione.it/opendata/opendata/catalogo/elements1/"
OCSE = "https://sdmx.oecd.org/public/rest/data/OECD.EDU.IMEP,{},/all?format=csvfile"
URL_OMI = ("https://inumeridibolognametropolitana.it/sites/inumeridibolognametropolitana.it/files/altri_enti/omi/"
           "ri2026_residenziale20260521.pdf")
URL_OMI_UFF = "https://www.agenziaentrate.gov.it/portale/schede/fabbricatiterreni/omi/pubblicazioni/rapporti-immobiliari-residenziali"
URL_CCNL = "https://lentepubblica.it/wp-content/uploads/2026/07/2026_07_01_CCNL_C_IR_2025-2027-completo.pdf"
URL_TALIS = "https://invalsi-areaprove.cineca.it/docs/2025/Indagini_Internazionali/RAPPORTI/TALIS_Nota_Paese_OCSE.pdf"
ES = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
MEZZOGIORNO = {"Abruzzo", "Molise", "Campania", "Puglia", "Basilicata", "Calabria", "Sicilia", "Sardegna"}


def area_geo(regione: str) -> str:
    return "Mezzogiorno" if regione in MEZZOGIORNO else "Centro-Nord"


# --- 1. OCSE: stipendi ------------------------------------------------------------------------------------------
PAESI = ["ITA", "FRA", "DEU", "ESP", "PRT", "EU25", "OECD"]
LIVELLI = {"ISCED11_02": "infanzia", "ISCED11_1": "primaria", "ISCED11_24": "secondaria I grado",
           "ISCED11_34": "secondaria II grado"}


def ocse(flusso: str, nome: str) -> pd.DataFrame:
    url = OCSE.format(flusso)
    p = scarica(url, f"05f_ocse_{nome}.csv")
    d = pd.read_csv(p, low_memory=False)
    d = d[d.REF_AREA.isin(PAESI)].copy()
    d["livello"] = d.EDUCATION_LEV.map(LIVELLI)
    if "TIME_PERIOD" not in d.columns:  # alcuni flussi danno l'anno solo come attributo REF_PERIOD
        d["TIME_PERIOD"] = d.REF_PERIOD
    d = d.dropna(subset=["OBS_VALUE"])
    d.attrs["url"] = url
    return d


def stipendi_ocse() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    rel = ocse("DSD_EAG_SAL_ACT@DF_EAG_SAL_ACT_TCH_REL", "stipendi_relativi")
    rel = rel[(rel.SEX == "_T") & (rel.AGE == "Y25T64")]
    rel = rel[["REF_AREA", "livello", "TIME_PERIOD", "OBS_VALUE"]].rename(
        columns={"REF_AREA": "paese", "TIME_PERIOD": "anno", "OBS_VALUE": "rapporto_con_laureati"})
    rel = rel.sort_values(["paese", "livello", "anno"]).round(3)

    sta = ocse("DSD_EAG_SAL_STA@DF_EAG_SAL_STA_TCH", "stipendi_tabellari")
    sta = sta[(sta.UNIT_MEASURE == "USD_PPP") & (sta.PERS_QUAL_LEV == "TYP")]
    sta = sta.pivot_table(index=["REF_AREA", "livello", "TIME_PERIOD"], columns="PERS_EXP_LEV", values="OBS_VALUE")
    sta = sta.rename(columns={"EXP0": "ingresso", "EXP10": "dopo_10_anni", "EXP15": "dopo_15_anni",
                              "EXPMAX": "massimo"}).reset_index().rename(
        columns={"REF_AREA": "paese", "TIME_PERIOD": "anno"}).round(0)
    sta["anni"] = sta["anno"]

    tr = ocse("DSD_EAG_SAL_TREND@DF_EAG_SAL_TREND_ACT", "stipendi_trend")
    tr = tr[(tr.UNIT_MEASURE == "IX")]
    tr = tr[["REF_AREA", "livello", "TIME_PERIOD", "OBS_VALUE"]].rename(
        columns={"REF_AREA": "paese", "TIME_PERIOD": "anno", "OBS_VALUE": "indice_reale_2015_100"})
    tr = tr.sort_values(["paese", "livello", "anno"]).round(1)
    return rel, sta.drop(columns="anni"), tr


# --- 2. Età dei docenti -----------------------------------------------------------------------------------------
def eta_eurostat() -> pd.DataFrame:
    d = eurostat("educ_uoe_perp01", since="2018", geo=["IT", "EU27_2020", "DE", "FR", "ES", "PT"], sex="T",
                 isced11=["ED1", "ED2", "ED3"])
    url = d.attrs["url"]
    g = d.groupby(["geo", "time", "age"]).valore.sum().unstack("age")
    out = pd.DataFrame({
        "docenti_isced1_3": g["TOTAL"],
        "quota_50_e_oltre": g["Y_GE50"] / g["TOTAL"],
        "quota_60_e_oltre": (g["Y60-64"] + g["Y_GE65"]) / g["TOTAL"],
        "quota_sotto_30": (g["Y_LT25"] + g["Y25-29"]) / g["TOTAL"],
    }).reset_index().round(3)
    out.attrs["url"] = url
    return out


def province_regioni() -> pd.Series:
    """Mappa provincia (grafia MIM) -> regione, dalla serie già prodotta da 05b."""
    m = pd.read_csv(SERIE / "05b_supplenti_province.csv").set_index("provincia").regione
    storiche = {"BARLETTA-ADRIA-TRANI": "Puglia", "CARBONIA-IGLESIAS": "Sardegna", "MEDIO-CAMPITANO": "Sardegna",
                "OGLIASTRA": "Sardegna", "OLBIA-TEMPIO": "Sardegna", "MASSA": "Toscana", "MONZA E BRIANZA": "Lombardia"}
    return pd.concat([m, pd.Series(storiche)])


def mim(file: str) -> pd.DataFrame:
    p = scarica(MIM + file, f"05f_mim_{file}")
    return pd.read_csv(p, dtype=str)


def conta(d: pd.DataFrame, prefisso: str) -> pd.Series:
    return d[f"{prefisso}MASCHI"].astype(int) + d[f"{prefisso}FEMMINE"].astype(int)


def eta_mim(pr: pd.Series) -> pd.DataFrame:
    t = mim("DOCTIT20242520250831.csv")
    t["n"] = conta(t, "DOCENTITITOLARI")
    s = mim("DOCSUPXXV20242520250831.csv")
    s["n"] = conta(s, "DOCENTISUPPLENTI")
    righe = []
    for nome, d in (("ruolo", t), ("supplenti", s)):
        d["regione"] = d.PROVINCIA.map(pr)
        g = d.pivot_table(index="regione", columns="FASCIAETA", values="n", aggfunc="sum").fillna(0)
        g.columns = [c.strip() for c in g.columns]
        tot = g.sum(axis=1)
        righe.append(pd.DataFrame({f"{nome}_totale": tot, f"{nome}_oltre_54": g.get("OLTRE 54", 0),
                                   f"{nome}_fino_34": g.get("FINO A 34", 0)}))
    x = pd.concat(righe, axis=1)
    x.loc["Italia (statali)"] = x.sum()
    x["quota_ruolo_oltre_54"] = x.ruolo_oltre_54 / x.ruolo_totale
    x["quota_ruolo_fino_34"] = x.ruolo_fino_34 / x.ruolo_totale
    tutti = x.ruolo_totale + x.supplenti_totale
    x["quota_tutti_oltre_54"] = (x.ruolo_oltre_54 + x.supplenti_oltre_54) / tutti
    x["quota_supplenti_fino_34"] = x.supplenti_fino_34 / x.supplenti_totale
    x = x.reset_index().rename(columns={"index": "regione"})
    x["area"] = x.regione.map(lambda r: area_geo(r) if r != "Italia (statali)" else "")
    return x.round(3)


# --- 3. Precari nel tempo ---------------------------------------------------------------------------------------
def supplenti_trend(pr: pd.Series) -> pd.DataFrame:
    anni = {"2016/17": ("DOCSUP20161720170831.csv", "DOCTIT20161720170831.csv"),
            "2024/25": ("DOCSUPXXV20242520250831.csv", "DOCTIT20242520250831.csv")}
    out = []
    for anno, (fs, ft) in anni.items():
        s, t = mim(fs), mim(ft)
        s["n"], t["n"] = conta(s, "DOCENTISUPPLENTI"), conta(t, "DOCENTITITOLARI")
        for d in (s, t):
            d["regione"] = d.PROVINCIA.str.strip().map(pr)
        manca = sorted(set(s.PROVINCIA[s.regione.isna()]) | set(t.PROVINCIA[t.regione.isna()]))
        if manca:
            print(f"attenzione {anno}: province non ricondotte a una regione: {manca}")
        S = s.pivot_table(index="regione", columns="TIPOPOSTO", values="n", aggfunc="sum")
        T = t.pivot_table(index="regione", columns="TIPOPOSTO", values="n", aggfunc="sum")
        x = pd.DataFrame({"supplenti_comuni": S["NORMALE"], "supplenti_sostegno": S["SOSTEGNO"],
                          "ruolo_comuni": T["NORMALE"], "ruolo_sostegno": T["SOSTEGNO"]}).fillna(0)
        x.loc["Centro-Nord"] = x[~x.index.isin(MEZZOGIORNO)].sum()
        x.loc["Mezzogiorno"] = x[x.index.isin(MEZZOGIORNO) & (x.index != "Centro-Nord")].sum()
        x.loc["Italia (statali)"] = x.loc[["Centro-Nord", "Mezzogiorno"]].sum()
        x["quota_supplenti_comuni"] = x.supplenti_comuni / (x.supplenti_comuni + x.ruolo_comuni)
        x["quota_supplenti_sostegno"] = x.supplenti_sostegno / (x.supplenti_sostegno + x.ruolo_sostegno)
        tot_s = x.supplenti_comuni + x.supplenti_sostegno
        x["quota_supplenti_totale"] = tot_s / (tot_s + x.ruolo_comuni + x.ruolo_sostegno)
        x["anno"] = anno
        out.append(x.reset_index().rename(columns={"index": "regione"}))
    return pd.concat(out).round(3)


# --- 4. ATA -------------------------------------------------------------------------------------------------------
def ata(pr: pd.Series) -> pd.DataFrame:
    t = mim("ATATIT20242520250831.csv")
    s = mim("ATASUP20242520250831.csv")
    t["n"], s["n"] = conta(t, "ATATITOLARI"), conta(s, "ATASUPPLENTI")
    for d in (t, s):
        d["regione"] = d.PROVINCIA.str.strip().map(pr)
    x = pd.DataFrame({"ata_ruolo": t.groupby("regione").n.sum(), "ata_supplenti": s.groupby("regione").n.sum(),
                      "ata_ruolo_oltre_54": t[t.FASCIAETA.str.strip() == "OLTRE 54"].groupby("regione").n.sum()})
    x.loc["Centro-Nord"] = x[~x.index.isin(MEZZOGIORNO)].sum()
    x.loc["Mezzogiorno"] = x[x.index.isin(MEZZOGIORNO) & (x.index != "Centro-Nord")].sum()
    x.loc["Italia (statali)"] = x.loc[["Centro-Nord", "Mezzogiorno"]].sum()
    x["quota_supplenti"] = x.ata_supplenti / (x.ata_supplenti + x.ata_ruolo)
    x["quota_ruolo_oltre_54"] = x.ata_ruolo_oltre_54 / x.ata_ruolo
    return x.reset_index().rename(columns={"index": "regione"}).round(3)


# --- 5. Stipendio e affitti -------------------------------------------------------------------------------------
# CCNL Istruzione e ricerca 2025-27 (firma definitiva 1/7/2026), dal 1/1/2027. Tabella A2: stipendio tabellare
# annuo per 12 mensilità (si aggiunge la tredicesima). Tabella A5: retribuzione professionale docenti (RPD)
# mensile per 12 mensilità. TRASCRITTE dal testo del contratto (URL_CCNL, p. 16 e seguenti).
CCNL = {  # profilo: (tabellare 0-8, 15-20, 35+), RPD (0-14, 15-27, 28+)
    "primaria": ((23742.40, 28458.31, 34362.76), (210.40, 258.70, 328.60)),
    "secondaria II grado (laureati)": ((25699.16, 32130.11, 39953.75), (210.40, 258.70, 328.60)),
}


def lordo(profilo: str, i: int) -> float:
    tab, rpd = CCNL[profilo]
    return tab[i] * 13 / 12 + rpd[i] * 12


def netto_stimato(lordo_annuo: float) -> float:
    """Netto annuo stimato (GovernAI). Ipotesi: contributi a carico del dipendente 11% (pensione 8,80%, fondo
    credito 0,35%, TFS circa 2% sull'80%); IRPEF 2026 23% fino a 28.000 €, 33% fino a 50.000, 43% oltre;
    detrazione per lavoro dipendente (art. 13 TUIR); ulteriore detrazione del cuneo (L. 207/2024: 1.000 € fino a
    32.000 €, a scendere fino a 40.000); addizionali regionale e comunale 2% dell imponibile. Stima di ordine di
    grandezza: il netto vero cambia con familiari a carico e addizionali locali."""
    imp = lordo_annuo * (1 - 0.11)
    irpef = 0.23 * min(imp, 28000) + 0.33 * max(min(imp, 50000) - 28000, 0) + 0.43 * max(imp - 50000, 0)
    if imp <= 15000:
        det = 1955
    elif imp <= 28000:
        det = 1910 + 1190 * (28000 - imp) / 13000
    elif imp <= 50000:
        det = 1910 * (50000 - imp) / 22000
    else:
        det = 0
    cuneo = 1000 if 20000 < imp <= 32000 else (1000 * (40000 - imp) / 8000 if 32000 < imp <= 40000 else 0)
    tasse = max(irpef - det - cuneo, 0) + 0.02 * imp
    return imp - tasse


def omi_tabelle(pdf) -> tuple[pd.DataFrame, pd.DataFrame]:
    num = lambda s: float(s.replace(".", "").replace(",", ".").replace("%", ""))  # noqa: E731
    reg, citta = [], []
    with pdfplumber.open(pdf) as p:
        testo = "\n".join((p.pages[i].extract_text() or "") for i in range(70, 85))
    t53 = testo.split("Tabella 53")[1].split("Le principali citt")[0]
    for riga in t53.splitlines():
        m = re.match(r"^([A-Z][A-Za-z' \-]+?) ([\d\.]+) ([\d,]+%) ([\d\.]+) ([\d,]+) ([\d\.,]+) ([\d,]+)$", riga.strip())
        if m:
            reg.append({"regione": re.sub(r"Friuli- ?Venezia", "Friuli-Venezia", m.group(1)).strip(),
                        "abitazioni_locate_2025": int(num(m.group(2))), "superficie_media_m2": num(m.group(5)),
                        "canone_annuo_medio_eur_m2": num(m.group(7))})
    t54 = testo.split("Tabella 54")[1].split("6.3 Il mercato")[0]
    for riga in t54.splitlines():
        m = re.match(r"^([A-Z]{4,})\s+([\d\.]+) ([\d,]+%) ([\d\.]+) ([\d,]+) ([\d\.,]+) ([\d,]+)$", riga.strip())
        if m:
            citta.append({"citta": m.group(1).title(), "abitazioni_locate_2025": int(num(m.group(2))),
                          "superficie_media_m2": num(m.group(5)), "canone_annuo_medio_eur_m2": num(m.group(7))})
    print("OMI città lette:", [c["citta"] for c in citta])
    if len(reg) != 20 or len(citta) != 9:
        raise ValueError(f"OMI: lette {len(reg)} regioni e {len(citta)} città, attese 20 e 9: controllare il PDF")
    return pd.DataFrame(reg), pd.DataFrame(citta)


def potere_acquisto(tab: pd.DataFrame, chiave: str, m2: int = 60) -> pd.DataFrame:
    d = tab.copy()
    lordo_ing = lordo("primaria", 0)
    netto_mese = netto_stimato(lordo_ing) / 12
    d["affitto_mensile_60m2"] = d.canone_annuo_medio_eur_m2 * m2 / 12
    d["netto_mensile_docente_ingresso"] = netto_mese
    d["quota_netto_per_affitto"] = d.affitto_mensile_60m2 / netto_mese
    d["resta_dopo_affitto"] = netto_mese - d.affitto_mensile_60m2
    if chiave == "regione":
        d["area"] = d.regione.map(lambda r: area_geo(r) if r != "Italia" else "")
    return d.round(3)


# --- Cifre trascritte -------------------------------------------------------------------------------------------
TS = "https://www.tecnicadellascuola.it/docenti-immissioni-in-ruolo-precari-e-idonei-2025-26-quasi-20mila-posti-non-assegnati-e-i-precari-aumentano-gia-180mila-contratti-annuali"
CIFRE = [  # (tema, indicatore, valore, unità, anno, fonte, url, tipo fonte)
    ("stipendi", "stipendio docenti/laureati a tempo pieno, secondaria I grado (Italia)", 0.67, "rapporto", "EAG 2026",
     "OCSE, Education at a Glance 2026, nota Italia (-33% rispetto agli altri laureati)",
     "https://www.oecd.org/en/publications/education-at-a-glance-2026_c0e523a9-en/italy_da0c3097-en.html", "ufficiale"),
    ("stipendi", "stipendio docenti/laureati, infanzia (Italia)", 0.64, "rapporto", "EAG 2026",
     "OCSE, Education at a Glance 2026, nota Italia (-36%)",
     "https://www.oecd.org/en/publications/education-at-a-glance-2026_c0e523a9-en/italy_da0c3097-en.html", "ufficiale"),
    ("stipendi", "variazione reale stipendi docenti primaria 2015-2024, Italia", -4.4, "%", "2015-2024",
     "OCSE EAG 2025, riportato da Il Sole 24 Ore (media OCSE +14,6%)",
     "https://en.ilsole24ore.com/art/oecse-italy-only-21-per-cent-of-students-obtain-a-stem-degree-AHU4OrWC", "stampa su fonte ufficiale"),
    ("stipendi", "stipendio lordo tabellare d'ingresso, primaria", 25200, "euro/anno", "2024/25",
     "Eurydice, Teachers' salaries 2024/25, riportato da Orizzonte Scuola",
     "https://eurydice.eacea.ec.europa.eu/data-and-visuals/teachers-salaries", "stampa su fonte ufficiale"),
    ("stipendi", "stipendio lordo tabellare massimo, secondaria II grado", 42100, "euro/anno", "2024/25",
     "Eurydice, Teachers' salaries 2024/25, riportato da Orizzonte Scuola",
     "https://eurydice.eacea.ec.europa.eu/data-and-visuals/teachers-salaries", "stampa su fonte ufficiale"),
    ("stipendi", "variazione del potere d'acquisto degli stipendi tabellari 2023/24-2024/25, Italia", -1.6, "%", "2024/25",
     "Eurydice, riportato da Euronews (terzo peggior dato UE)",
     "https://it.euronews.com/my-europe/2026/09/03/ritorno-a-scuola-quali-paesi-ue-pagano-di-piu-gli-insegnanti", "stampa su fonte ufficiale"),
    ("stipendi", "aumento medio mensile lordo docenti a regime, CCNL 2025-27", 143, "euro/mese", "1/1/2027",
     "ARAN, CCNL Istruzione e ricerca 2025-27, parte economica, firma definitiva 1/7/2026", URL_CCNL, "ufficiale"),
    ("stipendi", "retribuzione media comparto scuola", 33100, "euro/anno", "2023",
     "RGS, Conto annuale 2023, riportato da Orizzonte Scuola (non verificato sul portale)",
     "https://contoannuale.rgs.mef.gov.it/", "stampa su fonte ufficiale"),
    ("stipendi", "Bolzano: aumento provinciale massimo per i docenti", 7500, "euro lordi/anno", "2026",
     "Provincia di Bolzano, accordo integrativo, riportato da Orizzonte Scuola",
     "https://www.orizzontescuola.it/stipendi-docenti-in-alto-adige-fino-a-7-500-euro-lordi-in-piu-allanno-in-busta-paga-per-10mila-docenti/", "stampa"),
    ("TALIS", "età media docenti secondaria I grado", 48, "anni", "2024", "OCSE TALIS 2024, nota paese (OCSE 45)", URL_TALIS, "ufficiale"),
    ("TALIS", "docenti con 50 anni e più, secondaria I grado", 49, "%", "2024", "OCSE TALIS 2024 (OCSE 37%)", URL_TALIS, "ufficiale"),
    ("TALIS", "docenti sotto i 30 anni", 3, "%", "2024", "OCSE TALIS 2024 (OCSE 10%)", URL_TALIS, "ufficiale"),
    ("TALIS", "nuovi docenti con un mentore assegnato", 16, "%", "2024", "OCSE TALIS 2024 (OCSE 26%)", URL_TALIS, "ufficiale"),
    ("TALIS", "ostacolo alla formazione: mancano incentivi", 63, "%", "2024", "OCSE TALIS 2024", URL_TALIS, "ufficiale"),
    ("TALIS", "ostacolo alla formazione: manca il tempo", 61, "%", "2024", "OCSE TALIS 2024", URL_TALIS, "ufficiale"),
    ("TALIS", "docenti che si sentono apprezzati dalla società", 14, "%", "2024", "OCSE TALIS 2024 (OCSE 22%)", URL_TALIS, "ufficiale"),
    ("TALIS", "docenti soddisfatti dello stipendio", 23, "%", "2024", "OCSE TALIS 2024 (OCSE 39%)", URL_TALIS, "ufficiale"),
    ("TALIS", "lavoro amministrativo come prima fonte di stress", 56, "%", "2024", "OCSE TALIS 2024", URL_TALIS, "ufficiale"),
    ("organici", "immissioni in ruolo autorizzate", 48504, "posti", "2025/26", "MIM, DM 137 dell'11/7/2025",
     "https://funzionepubblica.gov.it/media/cxehn5nf/dpcm_07_10_25_autorizzazione_mim_posti_as_2025_26.pdf", "ufficiale"),
    ("organici", "immissioni in ruolo effettuate al 24/9/2025", 29685, "docenti", "2025/26",
     "Dati MIM ai sindacati del 7/10/2025, riportati da Tecnica della Scuola", TS, "stampa su fonte ufficiale"),
    ("organici", "contratti di supplenza annuale al 24/9/2025", 182641, "contratti", "2025/26",
     "Dati MIM ai sindacati, riportati da Tecnica della Scuola (di cui 76.100 sul sostegno)", TS, "stampa su fonte ufficiale"),
    ("organici", "Lombardia: posti autorizzati e immissioni", "12.129 / 7.826", "posti / docenti", "2025/26",
     "Orizzonte Scuola, Centro studi",
     "https://www.orizzontescuola.it/assunzioni-docenti-oltre-7mila-posti-non-coperti-lombardia-oltre-un-terzo-veneto-e-liguria-tra-le-regioni-con-le-maggiori-scoperture-tutti-i-dati/", "stampa"),
    ("organici", "immissioni in ruolo autorizzate", 46642, "posti", "2026/27", "MIM, DM 136 del 10/7/2026",
     "https://lentepubblica.it/wp-content/uploads/2026/08/Decreto-Ministeriale-136.10-07-2026.pdf", "ufficiale"),
    ("organici", "posti persi per mancanza di aspiranti o tempi stretti", 9356, "posti", "2026/27", "Orizzonte Scuola",
     "https://www.orizzontescuola.it/immissioni-in-ruolo-docenti-2026-27-bruciati-piu-di-9-000-posti-mancanza-di-aspiranti-nelle-graduatorie-o-tempi-troppo-stretti/", "stampa"),
    ("organici", "posti vacanti dopo la mobilità", 46826, "posti", "2026/27", "Elaborazione CISL e UIL su dati MIM (11.461 sostegno)",
     "https://www.tecnicadellascuola.it/esiti-mobilita-docenti-2026-posti-e-bollettini-59-536-movimenti-totali-i-dati-cisl-scuola", "stampa su fonte ufficiale"),
    ("mobilità", "movimenti totali / interprovinciali", "59.536 / 10.963", "movimenti", "2026/27",
     "Esiti mobilità 29/5/2026, dati CISL riportati da Il Sole 24 Ore",
     "https://en.ilsole24ore.com/art/profs-the-september-case-59000-transfers-AILLHRMD", "stampa su fonte ufficiale"),
    ("mobilità", "domande soddisfatte / interprovinciali", "50.338 / 14.081", "domande", "2025/26", "Dati MIM, Tecnica della Scuola",
     "https://www.tecnicadellascuola.it/mobilita-docenti-2025-2026-dati", "stampa su fonte ufficiale"),
    ("mobilità", "quota dei trasferimenti accolti dal Nord al Sud", 33.3, "%", "2023/24", "Orizzonte Scuola su esiti MIM",
     "https://www.orizzontescuola.it/mobilita-2023-il-33-delle-domande-accolte-ha-trasferito-docenti-da-nord-a-sud-la-percentuale-maggiore-di-trasferimenti-e-intraregionale/", "stampa"),
    ("mobilità", "concorso PNRR, posti e candidati Lombardia / Campania / Sicilia", "6.552-11.280 / 338-21.080 / 233-16.516",
     "posti-candidati", "dic. 2024", "ItaliaOggi", "https://www.italiaoggi.it/", "stampa"),
    ("dirigenti", "scuole in reggenza", 439, "istituzioni", "2026/27", "Il Sole 24 Ore (5,9% del totale)",
     "https://en.ilsole24ore.com/art/schools-with-at-least-ten-years-standing-have-been-assigned-an-acting-headteacher-AJoWgIAB", "stampa"),
    ("dirigenti", "assunzioni di dirigenti scolastici autorizzate", 365, "posti", "2026/27", "MIM, DM 165 del 7/8/2026, riportato dalla stampa",
     "https://en.ilsole24ore.com/art/schools-with-at-least-ten-years-standing-have-been-assigned-an-acting-headteacher-AJoWgIAB", "stampa su fonte ufficiale"),
    ("ATA", "assunzioni ATA autorizzate / posti vacanti", "12.284 / circa 34.000", "posti", "2026/27", "MIM, DM 166 del 7/8/2026, riportato da ANIEF e stampa",
     "https://www.orizzontescuola.it/", "stampa su fonte ufficiale"),
    ("ATA", "posti di DSGA (funzionari) senza titolare dopo le assunzioni", 663, "posti", "2026/27", "Stampa specializzata su DM 166/2026 (326 assunti su 989)",
     "https://www.orizzontescuola.it/", "stampa"),
    ("studi", "effetto dell'insegnante non di ruolo sugli apprendimenti", -0.21, "deviazioni standard", "2012-2022",
     "Aparicio Fenoll e Quaranta, IZA DP 16380 (2023), dati INVALSI", "https://docs.iza.org/dp16380.pdf", "studio"),
    ("studi", "docenti di scuola media che restano nella stessa scuola l'anno dopo", 67, "%", "2017/18",
     "Fondazione Agnelli 2021, riportato dalla stampa (primaria 83%, superiori 75%)",
     "https://www.fondazioneagnelli.it/wp-content/uploads/2017/10/Fondazione_Agnelli_-_Mobilita_docenti_-_testo.pdf", "studio"),
    ("costo della vita", "livello dei prezzi: Milano rispetto a Napoli", 50, "% in più", "2025",
     "Osservatorio CPI, Le vere gabbie salariali", "https://osservatoriocpi.unicatt.it/pubblicazioni/2025/le-vere-gabbie-salariali.html", "studio"),
    ("casa", "fondo nazionale Piano casa (docenti e ATA fuori sede tra le priorità)", 100, "milioni di euro", "2026",
     "DL 66/2026 convertito dalla L. 116/2026",
     "https://www.orizzontescuola.it/piano-casa-in-gazzetta-ufficiale-legge-116-2026-agevolazioni-per-docenti-fuori-sede-fondi-universitari-e-sconti-affitti/", "stampa su fonte ufficiale"),
]

INCENTIVI = [  # (paese, misura, importo, condizioni, effetto valutato, fonte, url)
    ("Francia", "Indennità REP", "1.734 €/anno", "scuole dell'éducation prioritaire", "non isolato",
     "Ministère de l'Éducation nationale", "https://www.education.gouv.fr/la-remuneration-des-enseignants-7565"),
    ("Francia", "Indennità REP+ (fissa più parte variabile)", "fino a circa 5.100 €/anno",
     "scuole REP+ (le più svantaggiate)",
     "+3,1 punti nella quota di docenti che chiedono una REP+ come prima scelta (circa +1,4 punti ogni 1.000 €); attira soprattutto i giovani",
     "Insee Analyses n. 87 (2023)", "https://www.insee.fr/fr/statistiques/7658358"),
    ("Francia", "Bilancio dell'éducation prioritaire", "1,4 mld €/anno di costo aggiuntivo",
     "", "docenti ancora meno esperti e più assenti; rigidità nella gestione del personale",
     "Cour des comptes, ottobre 2018", "https://www.vie-publique.fr/sites/default/files/rapport/pdf/184000681.pdf"),
    ("Portogallo", "Contributo all'affitto per docenti fuori sede", "fino a 200 €/mese",
     "sede a più di 70 km da casa, prima Lisbona e Algarve (DL 130/2023)", "non valutato",
     "Governo portoghese", "https://eportugal.gov.pt/noticias/professores-deslocados-em-lisboa-e-no-algarve-vao-ter-renda-apoiada"),
    ("Portogallo", "Contributo allo spostamento", "150-450 €/mese per 11 mesi (165-500 nelle zone carenti, 2025/26)",
     "sede a più di 70 km; nel 2024/25 2.807 docenti in 234 scuole; circa 25 mln € nel 2025/26", "non valutato",
     "Governo portoghese", "https://portugal.gov.pt/gc25/comunicacao/noticias/apoio-a-deslocacao-alargado-a-todos-os-professores-e-reforcado-nas-zonas-com-carencia-de-docentes"),
    ("Inghilterra", "Targeted retention incentive (ex levelling up premium)", "3.000-6.000 £/anno netti",
     "docenti di matematica, fisica, chimica, informatica nei primi anni, in scuole svantaggiate", "troppo recente",
     "Department for Education", "https://www.gov.uk/guidance/levelling-up-premium-payments-for-teachers"),
    ("Inghilterra", "Pilota 2018-2020", "2.000 £/anno (circa 8% dello stipendio)",
     "docenti di matematica e fisica a inizio carriera",
     "+23% di probabilità di restare dopo 2 anni; circa 63.000 £ per docente trattenuto contro 92.000 £ per formarne uno nuovo",
     "Sims e Benhenda, CEPEO WP 22-04 (2022)", "https://repec-cepeo.ucl.ac.uk/cepeow/cepeowp22-04.pdf"),
    ("Stati Uniti", "Bonus Carolina del Nord", "1.800 $/anno",
     "matematica, scienze, sostegno in scuole povere o con bassi risultati", "turnover -12%, più forte per i docenti esperti",
     "Clotfelter, Glennie, Ladd, Vigdor, J. Public Economics 2008", "https://www.nber.org/papers/w12285"),
    ("Stati Uniti", "Florida Critical Teacher Shortage Program", "rimborso del prestito o bonus una tantum",
     "materie carenti", "abbandoni -10% circa con il rimborso, fino a -32% con il bonus",
     "Feng e Sass, JPAM 2018", "https://econpapers.repec.org/RePEc:wly:jpamgt:v:37:y:2018:i:1:p:112-135"),
    ("Stati Uniti", "Talent Transfer Initiative (sperimentazione casuale)", "20.000 $ in 2 anni",
     "docenti migliori che si spostano in scuole con bassi risultati",
     "88% dei posti coperti; primaria +4-10 percentili; la permanenza torna come prima quando il bonus finisce",
     "Glazerman e altri, IES 2013", "https://ies.ed.gov/ncee/pubs/20144003/"),
]


def main() -> int:
    rel, sta, tr = stipendi_ocse()
    u = OCSE.format
    salva(rel, "05f_ocse_stipendi_relativi_laureati",
          "OCSE, Education at a Glance, stipendi effettivi dei docenti rispetto ai laureati a tempo pieno 25-64",
          u("DSD_EAG_SAL_ACT@DF_EAG_SAL_ACT_TCH_REL"), "Scuole pubbliche. Ultimo anno nell'API: vedi colonna anno", AREA)
    salva(sta, "05f_ocse_stipendi_tabellari_ppa",
          "OCSE, Education at a Glance, stipendi tabellari dei docenti (qualifica tipica), USD a parità di potere d'acquisto",
          u("DSD_EAG_SAL_STA@DF_EAG_SAL_STA_TCH"), "Anno di riferimento 2022 (ultimo nell API). PPA = parità di potere d acquisto", AREA)
    salva(tr, "05f_ocse_stipendi_trend_reale", "OCSE, Education at a Glance, indice degli stipendi effettivi reali (2015=100)",
          u("DSD_EAG_SAL_TREND@DF_EAG_SAL_TREND_ACT"), "", AREA)

    eu = eta_eurostat()
    salva(eu, "05f_eta_docenti_ue", "Eurostat educ_uoe_perp01, docenti ISCED 1-3 per età", ES.format("educ_uoe_perp01"),
          "Somma di ISCED 1, 2 e 3; quote su TOTAL", AREA)

    pr = province_regioni()
    em = eta_mim(pr)
    salva(em, "05f_eta_docenti_regioni", "MIM, open data, docenti a tempo indeterminato e supplenti per fascia d'età, a.s. 2024/25",
          MIM + "DOCTIT20242520250831.csv ; " + MIM + "DOCSUPXXV20242520250831.csv",
          "Scuole statali; esclusi Valle d'Aosta, Trento, Bolzano", AREA)
    st = supplenti_trend(pr)
    salva(st, "05f_supplenti_trend_regioni", "MIM, open data, docenti supplenti e a tempo indeterminato, a.s. 2016/17 e 2024/25",
          MIM + "DOCSUP20161720170831.csv ; " + MIM + "DOCSUPXXV20242520250831.csv",
          "Supplenze annuali e fino al termine delle attività; escluse le brevi", AREA)
    at = ata(pr)
    salva(at, "05f_ata_regioni", "MIM, open data, personale ATA a tempo indeterminato e supplente, a.s. 2024/25",
          MIM + "ATATIT20242520250831.csv ; " + MIM + "ATASUP20242520250831.csv", "Scuole statali", AREA)

    pdf = scarica(URL_OMI, "05f_omi_rapporto_residenziale_2026.pdf")
    reg, citta = omi_tabelle(pdf)
    pa_reg = potere_acquisto(reg, "regione")
    pa_cit = potere_acquisto(citta, "citta")
    nota = (f"Canone medio dei nuovi contratti ordinari di lungo periodo 2025 (OMI, tab. 53-54) per 60 m2, confrontato "
            f"con il netto mensile stimato di un docente di primaria al primo gradino (lordo CCNL 2025-27 dal 2027: "
            f"{lordo('primaria', 0):,.0f} euro; netto stimato GovernAI su 12 mesi)")
    salva(pa_reg, "05f_affitti_stipendio_regioni", "Agenzia delle entrate, OMI, Rapporto immobiliare 2026 residenziale, tab. 53; "
          "ARAN, CCNL 2025-27, tab. A2 e A5; stima GovernAI del netto", URL_OMI + " ; " + URL_OMI_UFF + " ; " + URL_CCNL, nota, AREA)
    salva(pa_cit, "05f_affitti_stipendio_citta", "Agenzia delle entrate, OMI, Rapporto immobiliare 2026 residenziale, tab. 54; "
          "ARAN, CCNL 2025-27; stima GovernAI del netto", URL_OMI + " ; " + URL_CCNL, nota, AREA)

    stip = pd.DataFrame([{"profilo": p, "anzianita": a, "lordo_annuo": round(lordo(p, i)),
                          "netto_annuo_stimato": round(netto_stimato(lordo(p, i))),
                          "netto_mensile_su_12": round(netto_stimato(lordo(p, i)) / 12),
                          "netto_mensile_su_13": round(netto_stimato(lordo(p, i)) / 13)}
                         for p in CCNL for i, a in enumerate(("0-8 anni", "15-20 anni", "35 anni e più"))])
    salva(stip, "05f_stipendi_ccnl_2027", "ARAN, CCNL Istruzione e ricerca 2025-27, tabelle A2 (tabellare più tredicesima) "
          "e A5 (RPD); netto stimato GovernAI", URL_CCNL, " ".join(netto_stimato.__doc__.split("Ipotesi:")[1].split()), AREA)

    c = pd.DataFrame(CIFRE, columns=["tema", "indicatore", "valore", "unita", "anno", "fonte", "url", "tipo_fonte"])
    salva(c, "05f_cifre_trascritte", "Cifre trascritte da PDF, pagine ufficiali e stampa specializzata (vedi colonne fonte e url)",
          "vedi colonna url", "Le cifre di stampa vanno verificate sulla fonte ufficiale prima di entrare in una scheda", AREA)
    i = pd.DataFrame(INCENTIVI, columns=["paese", "misura", "importo", "condizioni", "effetto_valutato", "fonte", "url"])
    salva(i, "05f_incentivi_sedi_difficili_estero", "Incentivi per sedi difficili all'estero, da fonti ufficiali e studi",
          "vedi colonna url", "", AREA)

    # Riepilogo a video
    pd.set_option("display.width", 200)
    print(rel[rel.paese.isin(["ITA", "EU25", "OECD"])].pivot_table(index="livello", columns="paese", values="rapporto_con_laureati", aggfunc="last"))
    print(eu[eu.time == eu.time.max()])
    print(em[["regione", "quota_ruolo_oltre_54", "quota_ruolo_fino_34", "quota_tutti_oltre_54"]].sort_values("quota_ruolo_oltre_54").to_string())
    print(st[st.regione.isin(["Centro-Nord", "Mezzogiorno", "Italia (statali)", "Lombardia", "Campania"])].to_string())
    print(at.sort_values("quota_supplenti").to_string())
    print(pa_reg.sort_values("quota_netto_per_affitto").to_string())
    print(pa_cit.to_string())
    print(stip.to_string())
    return 0


if __name__ == "__main__":
    sys.exit(main())
