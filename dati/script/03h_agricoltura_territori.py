"""Area 03 (agricoltura): quanto conta dove abiti per chi coltiva e alleva.

Nove blocchi, per regione, provincia o zona altimetrica, con il confronto UE dove esiste:
1. Reddito agricolo per regione: conti economici dell'agricoltura per regione NUTS2 (Eurostat aact_eaa01_r) e
   lavoro agricolo in unità di lavoro annue (aact_ali01_r): valore aggiunto e reddito dei fattori per ULA,
   sussidi per ettaro (SAU da ef_m_farmleg) e per ULA, peso dei sussidi sul reddito; posizione tra le regioni UE.
2. Valore aggiunto per occupato per provincia: conti regionali NUTS3 (nama_10r_3gva, nama_10r_3empers,
   NACE A = agricoltura, silvicoltura e pesca).
3. Aziende per dimensione e cessazioni: indagine sulla struttura delle aziende (Eurostat ef_m_farmleg 2010, 2020,
   2023), età dei capi azienda (ef_m_farmang 2023).
4. Montagna, collina, pianura: 7° Censimento dell'agricoltura 2020 (ISTAT, flusso SDMX
   DF_DCAT_CENSAGRIC2020_SAU_AZONE_ALL), aziende e SAU per zona altimetrica e classe di superficie.
5. Acqua: SAU irrigabile e irrigata per regione (Eurostat ef_m_irri 2010 e 2023).
6. Pagamenti diretti PAC per classe di importo: Commissione europea, DG AGRI, «Indicative figures on the
   distribution of aid» esercizio finanziario 2023 (PDF letto con pdfplumber, tabella 4.1), Italia e UE.
7. Sviluppo rurale: tassi di pagamento UE dei 21 PSR regionali 2014-2022 per anno (Commissione europea, Cohesion
   Open Data, dataset gayr-92qh, FEASR esclusa la quota EURI-Next Generation EU) e confronto con gli Stati UE.
8. Assicurazioni agevolate per regione: Rapporto ISMEA sulla gestione del rischio in agricoltura 2023
   (tabelle 3.8, 3.9, 3.10, 1.6; PDF letto con pdfplumber), anno 2022.
9. Prezzi e affitti dei terreni per regione (Eurostat apri_lprc, apri_lrnt).
Cifre lette da PDF o da comunicati: serie 03h_cifre_trascritte (fonte e URL per ogni cifra).

Esecuzione: PYTHONIOENCODING=utf-8 python 03h_agricoltura_territori.py   (dalla cartella dati/script)
Scrive dati/serie/03h_*.csv e il registro _registro_03h.csv. I file scaricati sono in dati/raw/03h_*.
Non si salvano nomi di beneficiari: i dati PAC sono solo aggregati per classe di importo o per regione.
"""
from __future__ import annotations

import re
import sys

import pandas as pd
import pdfplumber
import requests

from fonti import HEADERS, RAW, eurostat, istat, salva, scarica

AREA = "03h"
EU27 = ("AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU",
        "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK")
ES = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
URL_DA = ("https://agriculture.ec.europa.eu/document/download/dbffd2f0-a4e0-4ce4-adc0-82c037b01b1c_en"
          "?filename=direct-aid-indicative-figures-2023_en.pdf")
URL_COH = "https://cohesiondata.ec.europa.eu/resource/gayr-92qh.json"
URL_ISMEA_RISCHIO = "https://www.efanews.eu/resources/originals/c814b99a34d32d48a6836726ec663085.pdf"
URL_CENS = "https://www.istat.it/it/files/2022/06/REPORT-CENSIAGRI_2021-def.pdf"
URL_SPA23 = ("https://www.istat.it/wp-content/uploads/2026/07/Focus-Struttura-produttiva-pratiche-gestionali-e-"
             "forza-lavoro-delle-aziende-agricole_Anno-2023.pdf")
URL_RICA = "https://zenodo.org/records/7920673/files/Factsheet_RICA_2022_10_05_23.pdf"
URL_SOLE_CATENA = ("https://en.ilsole24ore.com/art/only-7-euro-profits-farmers-for-every-100-euro-spent-fresh-"
                   "agricultural-products-AGtGfsJB")
URL_SOLE_ASS = "https://en.ilsole24ore.com/art/insured-agricultural-policies-worth-96-billion-2024-AHEmIiC"
FLUSSO_ZONE = "DF_DCAT_CENSAGRIC2020_SAU_AZONE_ALL"

REGIONI = {  # NUTS 2021 (Eurostat)
    "ITC1": "Piemonte", "ITC2": "Valle d'Aosta", "ITC3": "Liguria", "ITC4": "Lombardia", "ITH1": "Bolzano",
    "ITH2": "Trento", "ITH3": "Veneto", "ITH4": "Friuli-Venezia Giulia", "ITH5": "Emilia-Romagna", "ITI1": "Toscana",
    "ITI2": "Umbria", "ITI3": "Marche", "ITI4": "Lazio", "ITF1": "Abruzzo", "ITF2": "Molise", "ITF3": "Campania",
    "ITF4": "Puglia", "ITF5": "Basilicata", "ITF6": "Calabria", "ITG1": "Sicilia", "ITG2": "Sardegna"}
# Codici regionali usati da ISTAT nei flussi del censimento (NUTS 2006; Bolzano e Trento sono ITD1 e ITD2)
REG_ISTAT = {"ITC1": "Piemonte", "ITC2": "Valle d'Aosta", "ITC3": "Liguria", "ITC4": "Lombardia", "ITD1": "Bolzano",
             "ITD2": "Trento", "ITD3": "Veneto", "ITD4": "Friuli-Venezia Giulia", "ITD5": "Emilia-Romagna",
             "ITE1": "Toscana", "ITE2": "Umbria", "ITE3": "Marche", "ITE4": "Lazio", "ITF1": "Abruzzo",
             "ITF2": "Molise", "ITF3": "Campania", "ITF4": "Puglia", "ITF5": "Basilicata", "ITF6": "Calabria",
             "ITG1": "Sicilia", "ITG2": "Sardegna", "IT": "Italia"}
MEZZOGIORNO = {"Abruzzo", "Molise", "Campania", "Puglia", "Basilicata", "Calabria", "Sicilia", "Sardegna"}
CENTRO = {"Toscana", "Umbria", "Marche", "Lazio"}


def macro(regione: str) -> str:
    if regione in MEZZOGIORNO:
        return "Mezzogiorno"
    if regione in CENTRO:
        return "Centro"
    if regione in set(REGIONI.values()) | {"Trentino-Alto Adige", "Friuli Venezia Giulia"}:
        return "Nord"
    return ""


def etichette_geo(dataset: str, filtro: str) -> dict:
    """Nomi delle aree (es. province NUTS3) dal dataset Eurostat, in inglese/lingua locale."""
    url = f"https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/{dataset}?{filtro}"
    js = requests.get(url, timeout=120, headers=HEADERS).json()
    return js["dimension"]["geo"]["category"]["label"]


def istat_cache(flusso: str, nome: str) -> pd.DataFrame:
    """Scarica un flusso ISTAT e lo salva in dati/raw; se il servizio non risponde usa la copia salvata."""
    dest = RAW / f"03h_istat_{nome}.csv"
    try:
        d = istat(flusso, timeout=(30, 420))  # type: ignore[arg-type]
        RAW.mkdir(parents=True, exist_ok=True)
        d.to_csv(dest, index=False)
    except Exception as e:  # noqa: BLE001 - servizio ISTAT lento e instabile
        if not dest.exists():
            raise
        print(f"attenzione: ISTAT {flusso} non raggiungibile ({e.__class__.__name__}), uso {dest.name}")
        d = pd.read_csv(dest, dtype={"REF_AREA": str}, low_memory=False)
    d["REF_AREA"] = d["REF_AREA"].astype(str)
    return d


# --- 1. Reddito agricolo per regione -------------------------------------------------------------------------

VOCI = {"AM180000": "produzione", "AM200000": "consumi_intermedi", "AM260000": "valore_aggiunto",
        "AM310000": "altri_sussidi", "AM320000": "reddito_fattori", "AM290000": "redditi_dipendenti",
        "AM370000": "reddito_impresa"}


def reddito_regioni() -> dict:
    d = eurostat("aact_eaa01_r", since="2015", am_item=list(VOCI), unit="MIO_EUR")
    d["time"] = d.time.astype(int)
    d = d[d.geo.str.len().eq(4) & d.geo.str[:2].isin(EU27) | d.geo.isin(["IT", "EU27_2020"])]
    prd = d[d.indic_agr == "PRD_BP"]
    sub = d[(d.indic_agr == "SUB") & (d.am_item == "AM180000")]  # sussidi sui prodotti (aiuti accoppiati)
    lav = eurostat("aact_ali01_r", since="2015", unit="THS_AWU")
    lav["time"] = lav.time.astype(int)
    sau = eurostat("ef_m_farmleg", statinfo=["TOTAL", "ABVTH"], leg_form="TOTAL", farmtype="TOTAL", so_eur="TOTAL",
                   uaarea="TOTAL", unit="HA")
    sau = sau[(sau.time == "2020") & (sau.statinfo == "TOTAL")].set_index("geo").valore

    anni = [2022, 2023, 2024]
    pv = prd[prd.time.isin(anni)].pivot_table(index="geo", columns="am_item", values="valore", aggfunc="mean")
    sv = sub[sub.time.isin(anni)].groupby("geo").valore.mean()
    lv = lav[lav.time.isin(anni)].groupby("geo").valore.mean() * 1000  # ULA
    t = pd.DataFrame(index=pv.index)
    for k, n in VOCI.items():
        t[f"{n}_mln_media_2022_2024"] = pv.get(k)
    t["sussidi_prodotti_mln_media_2022_2024"] = sv
    t["sussidi_totali_mln_media_2022_2024"] = t.altri_sussidi_mln_media_2022_2024 + sv.reindex(t.index).fillna(0)
    t["ula_media_2022_2024"] = lv
    t["sau_ha_2020"] = sau
    t["valore_aggiunto_per_ula_eur"] = t.valore_aggiunto_mln_media_2022_2024 * 1e6 / t.ula_media_2022_2024
    t["reddito_fattori_per_ula_eur"] = t.reddito_fattori_mln_media_2022_2024 * 1e6 / t.ula_media_2022_2024
    t["valore_aggiunto_per_ha_eur"] = t.valore_aggiunto_mln_media_2022_2024 * 1e6 / t.sau_ha_2020
    t["sussidi_per_ha_eur"] = t.sussidi_totali_mln_media_2022_2024 * 1e6 / t.sau_ha_2020
    t["sussidi_per_ula_eur"] = t.sussidi_totali_mln_media_2022_2024 * 1e6 / t.ula_media_2022_2024
    t["sussidi_su_reddito_fattori_pct"] = t.sussidi_totali_mln_media_2022_2024 / t.reddito_fattori_mln_media_2022_2024 * 100
    t = t.reset_index().rename(columns={"index": "geo"})
    ue = t[t.geo.str.len().eq(4)].dropna(subset=["reddito_fattori_per_ula_eur"])
    pos = ue.sort_values("reddito_fattori_per_ula_eur").reset_index(drop=True)
    pos = {g: i + 1 for i, g in enumerate(pos.geo)}
    t["posizione_ue_reddito_per_ula"] = t.geo.map(pos)
    n_ue = len(pos)
    # UE27 come somma delle regioni NUTS2 con dati completi (il file regionale non ha il totale UE)
    s = ue.dropna(subset=["valore_aggiunto_mln_media_2022_2024", "sussidi_totali_mln_media_2022_2024", "sau_ha_2020"])
    tot = s[["valore_aggiunto_mln_media_2022_2024", "reddito_fattori_mln_media_2022_2024",
             "sussidi_totali_mln_media_2022_2024", "ula_media_2022_2024", "sau_ha_2020"]].sum()
    t.loc[len(t), ["geo", "valore_aggiunto_per_ula_eur", "reddito_fattori_per_ula_eur", "valore_aggiunto_per_ha_eur",
                   "sussidi_per_ha_eur", "sussidi_per_ula_eur", "sussidi_su_reddito_fattori_pct"]] = [
        "EU27_2020", tot.iloc[0] * 1e6 / tot.iloc[3], tot.iloc[1] * 1e6 / tot.iloc[3], tot.iloc[0] * 1e6 / tot.iloc[4],
        tot.iloc[2] * 1e6 / tot.iloc[4], tot.iloc[2] * 1e6 / tot.iloc[3], tot.iloc[2] / tot.iloc[1] * 100]
    print(f"UE27 come somma di {len(s)} regioni NUTS2")
    it = t[t.geo.isin(list(REGIONI) + ["IT", "EU27_2020"])].copy()
    it.insert(1, "regione", it.geo.map({**REGIONI, "IT": "Italia", "EU27_2020": "UE27"}))
    it.insert(2, "macroarea", it.regione.map(macro))
    # UE27 come somma delle regioni dove il dato nazionale manca
    num = [c for c in it.columns if c.endswith(("_eur", "_pct"))]
    it[num] = it[num].round(1)
    it = it.sort_values("reddito_fattori_per_ula_eur").reset_index(drop=True)
    salva(it, "03h_reddito_agricolo_regioni",
          "Eurostat, conti economici dell'agricoltura per regione (aact_eaa01_r), lavoro agricolo (aact_ali01_r), "
          "SAU dal censimento 2020 (ef_m_farmleg)", ES.format("aact_eaa01_r"),
          f"medie 2022-2024 a prezzi correnti; ULA = unità di lavoro annue; sussidi = altri sussidi alla produzione "
          f"(pagamenti disaccoppiati, agroambiente, indennità compensative) + sussidi sui prodotti (aiuti accoppiati); "
          f"posizione tra {n_ue} regioni NUTS2 UE27 per reddito dei fattori per ULA (1 = il più basso)", area=AREA)
    # Mezzogiorno e Centro-Nord aggregati
    agg = it[it.regione.isin(REGIONI.values())].copy()
    agg["gruppo"] = agg.regione.map(lambda r: "Mezzogiorno" if r in MEZZOGIORNO else "Centro-Nord")
    cols = ["valore_aggiunto_mln_media_2022_2024", "reddito_fattori_mln_media_2022_2024",
            "sussidi_totali_mln_media_2022_2024", "ula_media_2022_2024", "sau_ha_2020"]
    g = agg.groupby("gruppo")[cols].sum()
    g["valore_aggiunto_per_ula_eur"] = g.valore_aggiunto_mln_media_2022_2024 * 1e6 / g.ula_media_2022_2024
    g["reddito_fattori_per_ula_eur"] = g.reddito_fattori_mln_media_2022_2024 * 1e6 / g.ula_media_2022_2024
    g["valore_aggiunto_per_ha_eur"] = g.valore_aggiunto_mln_media_2022_2024 * 1e6 / g.sau_ha_2020
    g["sussidi_per_ha_eur"] = g.sussidi_totali_mln_media_2022_2024 * 1e6 / g.sau_ha_2020
    g["sussidi_per_ula_eur"] = g.sussidi_totali_mln_media_2022_2024 * 1e6 / g.ula_media_2022_2024
    g["sussidi_su_reddito_fattori_pct"] = g.sussidi_totali_mln_media_2022_2024 / g.reddito_fattori_mln_media_2022_2024 * 100
    g["quota_sussidi_pct"] = g.sussidi_totali_mln_media_2022_2024 / g.sussidi_totali_mln_media_2022_2024.sum() * 100
    g["quota_sau_pct"] = g.sau_ha_2020 / g.sau_ha_2020.sum() * 100
    g["quota_ula_pct"] = g.ula_media_2022_2024 / g.ula_media_2022_2024.sum() * 100
    g = g.round(1).reset_index()
    salva(g, "03h_reddito_agricolo_macroaree", "Elaborazione GovernAI su Eurostat aact_eaa01_r, aact_ali01_r, ef_m_farmleg",
          ES.format("aact_eaa01_r"), "Mezzogiorno contro Centro-Nord, medie 2022-2024", area=AREA)
    return {"reg": it, "agg": g, "n_ue": n_ue, "tutte": t}


# --- 2. Province ---------------------------------------------------------------------------------------------

def province() -> pd.DataFrame:
    va = eurostat("nama_10r_3gva", since="2015", unit="CP_MEUR", nace_r2="A")
    oc = eurostat("nama_10r_3empers", since="2015", unit="THS", nace_r2="A", wstatus=["EMP", "SAL"])
    va = va[va.geo.str.startswith("IT") & va.geo.str.len().eq(5) & (va.geo != "ITZZZ")]
    oc = oc[oc.geo.str.startswith("IT") & oc.geo.str.len().eq(5) & (oc.geo != "ITZZZ")]
    nomi = etichette_geo("nama_10r_3gva", "nace_r2=A&unit=CP_MEUR&time=2022")
    anni = ["2022", "2023", "2024"]
    v = va[va.time.isin(anni)].groupby("geo").valore.mean()
    e = oc[(oc.wstatus == "EMP") & oc.time.isin(anni)].groupby("geo").valore.mean()
    s = oc[(oc.wstatus == "SAL") & oc.time.isin(anni)].groupby("geo").valore.mean()
    v15 = va[va.time.isin(["2015", "2016", "2017"])].groupby("geo").valore.mean()
    e15 = oc[(oc.wstatus == "EMP") & oc.time.isin(["2015", "2016", "2017"])].groupby("geo").valore.mean()
    t = pd.DataFrame({"va_mln": v, "occupati_migliaia": e, "dipendenti_migliaia": s, "va_mln_2015_17": v15,
                      "occupati_migliaia_2015_17": e15}).dropna(subset=["va_mln", "occupati_migliaia"])
    t["va_per_occupato_eur"] = (t.va_mln / t.occupati_migliaia * 1000).round(0)
    t["quota_dipendenti_pct"] = (t.dipendenti_migliaia / t.occupati_migliaia * 100).round(1)
    t["var_occupati_pct"] = (t.occupati_migliaia / t.occupati_migliaia_2015_17 * 100 - 100).round(1)
    t = t.reset_index().rename(columns={"index": "geo"})
    t.insert(1, "provincia", t.geo.map(nomi))
    reg = {k[:4]: v for k, v in REGIONI.items()}
    t.insert(2, "regione", t.geo.str[:4].map(reg))
    t.insert(3, "macroarea", t.regione.map(macro))
    media = t.va_mln.sum() / t.occupati_migliaia.sum() * 1000
    t["indice_italia_100"] = (t.va_per_occupato_eur / media * 100).round(0)
    t = t.sort_values("va_per_occupato_eur").reset_index(drop=True).round(2)
    salva(t, "03h_va_agricolo_province", "Eurostat, conti regionali NUTS3: nama_10r_3gva e nama_10r_3empers (NACE A)",
          ES.format("nama_10r_3gva"),
          f"valore aggiunto ai prezzi base, prezzi correnti, e occupati (teste, non ULA) di agricoltura, silvicoltura e "
          f"pesca; medie 2022-2024 e 2015-2017; media italiana {media:,.0f} euro per occupato", area=AREA)
    return t


# --- 3. Aziende, dimensioni, cessazioni, età -----------------------------------------------------------------

def aziende() -> dict:
    d = eurostat("ef_m_farmleg", statinfo=["TOTAL", "ABVTH"], leg_form="TOTAL", farmtype="TOTAL", so_eur="TOTAL",
                 uaarea=["TOTAL", "HA_GT0_LT5", "HA_GE100"], unit=["HLD", "HA", "AWU", "EUR"])
    d = d[d.geo.isin(list(REGIONI) + ["IT", "EU27_2020", "FR", "ES", "DE", "PL", "RO", "EL", "PT", "AT"])]

    def v(stat, ua, unit, anno):
        x = d[(d.statinfo == stat) & (d.uaarea == ua) & (d.unit == unit) & (d.time == anno)]
        return x.set_index("geo").valore

    t = pd.DataFrame(index=sorted(d.geo.unique()))
    t["aziende_2010"] = v("TOTAL", "TOTAL", "HLD", "2010")
    t["aziende_2020"] = v("TOTAL", "TOTAL", "HLD", "2020")
    t["aziende_2023_sopra_soglia"] = v("ABVTH", "TOTAL", "HLD", "2023")
    t["sau_ha_2010"] = v("TOTAL", "TOTAL", "HA", "2010")
    t["sau_ha_2020"] = v("TOTAL", "TOTAL", "HA", "2020")
    t["var_aziende_2010_2020_pct"] = (t.aziende_2020 / t.aziende_2010 * 100 - 100).round(1)
    t["var_sau_2010_2020_pct"] = (t.sau_ha_2020 / t.sau_ha_2010 * 100 - 100).round(1)
    t["sau_media_ha_2020"] = (t.sau_ha_2020 / t.aziende_2020).round(1)
    t["quota_aziende_sotto_5ha_2020_pct"] = (v("TOTAL", "HA_GT0_LT5", "HLD", "2020") / t.aziende_2020 * 100).round(1)
    t["quota_sau_aziende_100ha_e_oltre_2020_pct"] = (v("TOTAL", "HA_GE100", "HA", "2020") / t.sau_ha_2020 * 100).round(1)
    t["produzione_standard_media_eur_2020"] = (v("TOTAL", "TOTAL", "EUR", "2020") / t.aziende_2020).round(0)
    t["ula_per_azienda_2020"] = (v("TOTAL", "TOTAL", "AWU", "2020") / t.aziende_2020).round(2)

    a = eurostat("ef_m_farmang", statinfo=["TOTAL", "ABVTH"], sex="T", age=["TOTAL", "Y_LT25", "Y25-34", "Y35-39",
                 "Y_GE65"], so_eur="TOTAL", uaarea="TOTAL", unit="HLD")
    for anno in ("2020", "2023"):
        stat = "TOTAL" if anno == "2020" else "ABVTH"
        x = a[(a.time == anno) & (a.statinfo == stat)].pivot_table(index="geo", columns="age", values="valore")
        if x.empty:
            continue
        sotto40 = x[["Y_LT25", "Y25-34", "Y35-39"]].sum(axis=1)
        t[f"capi_sotto_40_anni_{anno}_pct"] = (sotto40 / x.TOTAL * 100).round(1)
        t[f"capi_65_e_oltre_{anno}_pct"] = (x.Y_GE65 / x.TOTAL * 100).round(1)
    t = t.reset_index().rename(columns={"index": "geo"})
    t.insert(1, "area", t.geo.map({**REGIONI, "IT": "Italia", "EU27_2020": "UE27"}).fillna(t.geo))
    t.insert(2, "macroarea", t.area.map(macro))
    salva(t, "03h_aziende_regioni", "Eurostat, indagine sulla struttura delle aziende agricole: ef_m_farmleg, ef_m_farmang",
          ES.format("ef_m_farmleg"),
          "2010 e 2020 = censimenti (tutte le aziende); 2023 = indagine campionaria, solo aziende sopra la soglia "
          "statistica (non confrontabile alla lettera); SAU per sede dell'azienda; produzione standard = valore "
          "potenziale della produzione; capi azienda sotto 40 = meno di 40 anni", area=AREA)
    return {"t": t}


# --- 4. Montagna, collina, pianura (censimento 2020) ---------------------------------------------------------

ZONE = {"IM": "montagna", "LM": "montagna", "IH": "collina", "LH": "collina", "PL": "pianura"}
PICCOLE = ["HE0_01-0_99", "HE1-1_99", "HE_0"]  # sotto i 2 ettari


def zone_altimetriche() -> dict:
    d = istat_cache(FLUSSO_ZONE, "censimento2020_zone")
    d = d[d.REF_AREA.isin(REG_ISTAT) & d.ALTIMETRIC_ZONE.isin(ZONE)]
    d = d.assign(zona=d.ALTIMETRIC_ZONE.map(ZONE), area=d.REF_AREA.map(REG_ISTAT))
    tot = d[d.AGRI_AREA_CLASS == "TOT"]
    az = tot[tot.DATA_TYPE == "FUAA"].groupby(["area", "zona"]).OBS_VALUE.sum().unstack()
    sau = tot[tot.DATA_TYPE == "ARU"].groupby(["area", "zona"]).OBS_VALUE.sum().unstack()
    pic = d[(d.DATA_TYPE == "FUAA") & d.AGRI_AREA_CLASS.isin(PICCOLE)].groupby(["area", "zona"]).OBS_VALUE.sum().unstack()
    t = pd.DataFrame(index=az.index)
    for z in ("montagna", "collina", "pianura"):
        t[f"aziende_{z}"] = az.get(z)
        t[f"sau_ha_{z}"] = sau.get(z).round(0)
        t[f"sau_media_ha_{z}"] = (sau.get(z) / az.get(z)).round(1)
        t[f"quota_aziende_sotto_2ha_{z}_pct"] = (pic.get(z) / az.get(z) * 100).round(1)
    tot_sau = sau.sum(axis=1)
    for z in ("montagna", "collina", "pianura"):
        t[f"quota_sau_{z}_pct"] = (sau.get(z).fillna(0) / tot_sau * 100).round(1)
    t = t.reset_index()
    t.insert(1, "macroarea", t.area.map(macro))
    t = t.sort_values("quota_sau_montagna_pct", ascending=False).reset_index(drop=True)
    url = f"https://esploradati.istat.it/SDMXWS/rest/data/IT1,{FLUSSO_ZONE},1.0/ALL"
    salva(t, "03h_zone_altimetriche_regioni", f"ISTAT, 7° Censimento generale dell'agricoltura 2020, flusso {FLUSSO_ZONE}",
          url, "aziende con SAU e SAU (ettari) per zona altimetrica ISTAT (montagna = interna + litoranea; collina = "
          "interna + litoranea); aziende sotto 2 ettari di SAU, comprese quelle senza SAU", area=AREA)
    # Mezzogiorno per zona
    t2 = t[t.area != "Italia"].copy()
    t2["gruppo"] = t2.area.map(lambda r: "Mezzogiorno" if r in MEZZOGIORNO else "Centro-Nord")
    righe = []
    for gnome, g in list(t2.groupby("gruppo")) + [("Italia", t[t.area == "Italia"])]:
        for z in ("montagna", "collina", "pianura"):
            a_, s_ = g[f"aziende_{z}"].sum(), g[f"sau_ha_{z}"].sum()
            righe.append({"gruppo": gnome, "zona": z, "aziende": int(a_), "sau_ha": int(s_),
                          "sau_media_ha": round(s_ / a_, 1)})
    z = pd.DataFrame(righe)
    salva(z, "03h_zone_altimetriche_sintesi", f"Elaborazione GovernAI su ISTAT, censimento 2020, flusso {FLUSSO_ZONE}",
          url, "aziende e SAU per zona altimetrica, Mezzogiorno contro Centro-Nord", area=AREA)
    return {"t": t, "z": z}


# --- 5. Acqua -------------------------------------------------------------------------------------------------

def irrigazione() -> pd.DataFrame:
    d = eurostat("ef_m_irri", statinfo=["TOTAL", "ABVTH"], uaarea="TOTAL", so_eur="TOTAL", farmtype="TOTAL", unit="HA",
                 irr_area=["UAA", "UAA_IB", "UAA_IT"])
    d = d[d.geo.isin(list(REGIONI) + ["IT", "EU27_2020", "ES", "FR", "EL", "PT"])]
    righe = []
    for geo, g in d.groupby("geo"):
        r = {"geo": geo, "area": {**REGIONI, "IT": "Italia", "EU27_2020": "UE27"}.get(geo, geo)}
        for anno, stat in (("2010", "TOTAL"), ("2020", "TOTAL"), ("2023", "ABVTH")):
            x = g[(g.time == anno) & (g.statinfo == stat)].set_index("irr_area").valore
            if {"UAA", "UAA_IB", "UAA_IT"} <= set(x.index):
                r[f"irrigabile_su_sau_{anno}_pct"] = round(x.UAA_IB / x.UAA * 100, 1)
                r[f"irrigata_su_sau_{anno}_pct"] = round(x.UAA_IT / x.UAA * 100, 1)
                r[f"irrigata_ha_{anno}"] = round(x.UAA_IT)
        righe.append(r)
    t = pd.DataFrame(righe)
    t.insert(2, "macroarea", t.area.map(macro))
    t = t.sort_values("irrigata_su_sau_2023_pct", ascending=False).reset_index(drop=True)
    salva(t, "03h_irrigazione_regioni", "Eurostat, ef_m_irri (struttura delle aziende agricole)", ES.format("ef_m_irri"),
          "SAU irrigabile e irrigata in % della SAU; 2010 e 2020 censimenti, 2023 indagine (aziende sopra soglia)",
          area=AREA)
    return t


# --- 6. Pagamenti diretti per classe di importo ---------------------------------------------------------------

CLASSI = ["< 0", "0-0,5", "0,5-1,25", "1,25-2", "2-5", "5-10", "10-20", "20-50", "50-100", "100-150", "150-200",
          "200-250", "250-300", "300-500", "> 500"]


def _tabella_pagina(pg) -> dict:
    """Legge una pagina della tabella 4.1 per posizione delle parole: {paese: [valori per classe]}."""
    parole = pg.extract_words(keep_blank_chars=False, use_text_flow=False)
    righe: dict[float, list] = {}
    for w in sorted(parole, key=lambda w: w["top"]):  # raggruppa le parole della stessa riga (scarto < 3 punti)
        vicina = next((t for t in righe if abs(t - w["top"]) < 3), None)
        righe.setdefault(w["top"] if vicina is None else vicina, []).append(w)
    tops = sorted(righe)
    # intestazioni: righe che iniziano con "Strat."
    blocchi = []
    for tp in tops:
        ws = sorted(righe[tp], key=lambda w: w["x0"])
        if ws[0]["text"].startswith("Strat"):
            paesi = [w for w in ws if re.fullmatch(r"[A-Z]{2}|EU27", w["text"])]
            blocchi.append((tp, {w["text"]: (w["x0"] + w["x1"]) / 2 for w in paesi}))
    out = []
    for i, (tp, col) in enumerate(blocchi):
        fine = blocchi[i + 1][0] if i + 1 < len(blocchi) else 1e9
        dati = {p: [] for p in col}
        for t2 in [t for t in tops if tp < t < fine]:
            ws = sorted(righe[t2], key=lambda w: w["x0"])
            testo = " ".join(w["text"] for w in ws)
            if not (testo.startswith(("<", "≥", "Total"))):
                continue
            num = [w for w in ws if re.fullmatch(r"-?[\d,]+", w["text"]) and w["x0"] > 150]
            riga = {p: None for p in col}
            for w in num:
                xc = (w["x0"] + w["x1"]) / 2
                p = min(col, key=lambda k: abs(col[k] - xc))
                if abs(col[p] - xc) < 25:
                    riga[p] = float(w["text"].replace(",", ""))
            for p in col:
                dati[p].append(riga[p] or 0.0)
        out.append(dati)
    return out


def pagamenti_diretti() -> dict:
    p = scarica(URL_DA, "03h_direct_aid_2023.pdf")
    with pdfplumber.open(p) as pdf:
        pagine = [_tabella_pagina(pdf.pages[3]), _tabella_pagina(pdf.pages[7])]
    importi, numeri = {}, {}
    for blocchi in pagine:
        importi.update(blocchi[0])
        numeri.update(blocchi[1])
    righe = []
    for paese in importi:
        imp, num = importi[paese], numeri[paese]
        if len(imp) != 16 or len(num) != 16:
            print(f"attenzione: tabella pagamenti diretti incompleta per {paese}")
            continue
        for i, c in enumerate(CLASSI + ["Totale"]):
            righe.append({"paese": paese, "classe_migliaia_eur": c, "importo_migliaia_eur": imp[i],
                          "beneficiari": num[i]})
    lunga = pd.DataFrame(righe)
    # controllo: la somma delle classi deve uguagliare il totale (scarto < 0,5%)
    chk = lunga[lunga.classe_migliaia_eur != "Totale"].groupby("paese")[["importo_migliaia_eur", "beneficiari"]].sum()
    tot = lunga[lunga.classe_migliaia_eur == "Totale"].set_index("paese")[["importo_migliaia_eur", "beneficiari"]]
    scarto = ((chk - tot).abs() / tot).max(axis=1)
    if (scarto > 0.005).any():
        print("attenzione: classi che non tornano col totale:", scarto[scarto > 0.005].round(3).to_dict())
    lunga = lunga[lunga.paese.isin(scarto[scarto <= 0.005].index)]
    salva(lunga[lunga.paese.isin(["IT", "EU27", "ES", "FR", "DE", "EL", "PL", "AT", "PT", "RO"])],
          "03h_pagamenti_diretti_classi", "Commissione europea, DG AGRI, Indicative figures on the distribution of aid, "
          "by size-class of aid, financial year 2023, tabella 4.1 (tutti i pagamenti diretti)", URL_DA,
          "importi in migliaia di euro e numero di beneficiari per classe di importo ricevuto; letto dal PDF con "
          "pdfplumber e controllato sulla somma delle classi; nessun dato individuale", area=AREA)
    # Sintesi per paese
    s = []
    for paese, g in lunga.groupby("paese"):
        g = g[g.classe_migliaia_eur != "Totale"].reset_index(drop=True)
        T_imp, T_num = g.importo_migliaia_eur.sum(), g.beneficiari.sum()
        sotto = g.classe_migliaia_eur.isin(["< 0", "0-0,5", "0,5-1,25", "1,25-2"])
        sotto5 = sotto | g.classe_migliaia_eur.eq("2-5")
        sopra50 = g.classe_migliaia_eur.isin(CLASSI[8:])
        sopra100 = g.classe_migliaia_eur.isin(CLASSI[9:])
        s.append({"paese": paese, "beneficiari": int(T_num), "importo_mln_eur": round(T_imp / 1000, 1),
                  "media_per_beneficiario_eur": round(T_imp / T_num * 1000),
                  "quota_beneficiari_sotto_2000_pct": round(g[sotto].beneficiari.sum() / T_num * 100, 1),
                  "quota_importo_beneficiari_sotto_2000_pct": round(g[sotto].importo_migliaia_eur.sum() / T_imp * 100, 1),
                  "quota_beneficiari_sotto_5000_pct": round(g[sotto5].beneficiari.sum() / T_num * 100, 1),
                  "quota_importo_beneficiari_sotto_5000_pct": round(g[sotto5].importo_migliaia_eur.sum() / T_imp * 100, 1),
                  "quota_beneficiari_oltre_50000_pct": round(g[sopra50].beneficiari.sum() / T_num * 100, 2),
                  "quota_importo_beneficiari_oltre_50000_pct": round(g[sopra50].importo_migliaia_eur.sum() / T_imp * 100, 1),
                  "beneficiari_oltre_100000": int(g[sopra100].beneficiari.sum()),
                  "importo_beneficiari_oltre_100000_mln_eur": round(g[sopra100].importo_migliaia_eur.sum() / 1000, 1)})
    s = pd.DataFrame(s).sort_values("quota_importo_beneficiari_oltre_50000_pct").reset_index(drop=True)
    salva(s, "03h_pagamenti_diretti_sintesi", "Elaborazione GovernAI su Commissione europea, DG AGRI, distribuzione "
          "degli aiuti diretti per classe, esercizio 2023", URL_DA,
          "per paese: quote di beneficiari e di importo sotto 2.000 e 5.000 euro e oltre 50.000 euro", area=AREA)
    return {"lunga": lunga, "sintesi": s}


# --- 7. Sviluppo rurale 2014-2022: velocità di spesa ----------------------------------------------------------

def psr() -> dict:
    r = requests.get(URL_COH, params={"fund": "EAFRD", "$limit": 50000}, timeout=180, headers=HEADERS)
    r.raise_for_status()
    d = pd.DataFrame(r.json())
    RAW.mkdir(parents=True, exist_ok=True)
    d.to_csv(RAW / "03h_cohesion_eafrd_pagamenti.csv", index=False)
    for c in ("net_planned_eu_amount", "total_net_payments", "eu_payment_rate"):
        d[c] = d[c].astype(float)
    d["year"] = d.year.astype(int)
    d = d[d.category_of_region.isna() | (d.category_of_region != "EURI")]  # esclusa la quota Next Generation EU
    it = d[(d.ms == "IT")].copy()
    it["programma"] = it.title.str.replace(" - Rural Development", "", regex=False)
    pv = it.pivot_table(index="programma", columns="year", values="eu_payment_rate", aggfunc="first")
    pv = pv[[a for a in range(2017, 2027) if a in pv.columns]].round(1)
    pv.columns = [f"pagato_ue_pct_{a}" for a in pv.columns]
    dot = it[it.year == it.year.max()].set_index("programma").net_planned_eu_amount / 1e6
    pv["dotazione_ue_mln"] = dot.round(1)
    pv = pv.reset_index()
    pv.insert(1, "macroarea", pv.programma.map(macro))
    pv = pv.sort_values("pagato_ue_pct_2022").reset_index(drop=True)
    salva(pv, "03h_psr_pagamenti_regioni", "Commissione europea, Cohesion Open Data, ESIF 2014-2020 EU payments "
          "(gayr-92qh), FEASR", URL_COH,
          "pagamenti UE cumulati in % della dotazione UE del programma a fine anno; esclusa la quota EURI (Next "
          "Generation EU 2021-2022); la dotazione cambia con le riprogrammazioni (proroga 2021-2022) e i pagamenti "
          "sono bloccati al 95% fino alla chiusura", area=AREA)
    g = d.groupby(["ms", "year"])[["net_planned_eu_amount", "total_net_payments"]].sum()
    g["pct"] = g.total_net_payments / g.net_planned_eu_amount * 100
    ue = g.pct.unstack()[[2019, 2020, 2021, 2022, 2023, 2024, 2025]].round(1)
    ue.columns = [f"pagato_ue_pct_{a}" for a in ue.columns]
    ue = ue[ue.index.isin(EU27)].reset_index().sort_values("pagato_ue_pct_2022").reset_index(drop=True)
    ue["posizione_2022"] = range(1, len(ue) + 1)
    salva(ue, "03h_psr_pagamenti_ue", "Commissione europea, Cohesion Open Data (gayr-92qh), FEASR 2014-2022",
          URL_COH, "pagamenti UE cumulati in % della dotazione, somma dei programmi di ogni Stato; posizione 1 = più "
          "lento nel 2022", area=AREA)
    return {"it": pv, "ue": ue}


# --- 8. Assicurazioni agevolate per regione (ISMEA, trascritte dal PDF) ---------------------------------------

REG_ISMEA = ["Abruzzo", "Basilicata", "Calabria", "Campania", "Emilia-Romagna", "Emilia Romagna", "Friuli-Venezia Giulia",
             "Lazio", "Liguria", "Lombardia", "Marche", "Molise", "Piemonte", "Puglia", "Sardegna", "Sicilia",
             "Toscana", "Trentino-Alto Adige", "Trentino Alto Adige", "Umbria", "Valle d'Aosta", "Veneto"]


def _num(s: str) -> float:
    return float(s.replace(".", "").replace(",", ".").replace("%", ""))


def assicurazioni() -> pd.DataFrame:
    p = scarica(URL_ISMEA_RISCHIO, "03h_ismea_rischio_2023.pdf")
    with pdfplumber.open(p) as pdf:
        testi = {i: pdf.pages[i].extract_text() or "" for i in (12, 39, 41, 42)}
    pat = r"^(" + "|".join(re.escape(r) for r in REG_ISMEA) + r")\s+(.*)$"
    val, rapp, sup, fa3b = {}, {}, {}, {}
    for riga in testi[39].splitlines():  # tab 3.8: valori assicurati 2022 (migliaia di euro)
        m = re.match(pat, riga)
        n = m.group(2).split() if m else []
        if n and re.fullmatch(r"[\d.,%-]+", n[0]):
            val[m.group(1)] = {"valore_assicurato_migliaia_eur_2022": _num(n[0]), "quota_valore_pct": _num(n[1])}
    for riga in testi[41].splitlines():  # tab 3.9: valore assicurato / produzione ai prezzi di base, 2017-2021
        m = re.match(pat, riga)
        n = m.group(2).split() if m else []
        if n and re.fullmatch(r"[\d.,%-]+", n[0]):
            rapp[m.group(1)] = {"assicurato_su_produzione_2017_pct": _num(n[0]),
                                "assicurato_su_produzione_2021_pct": _num(n[-1])}
    for riga in testi[42].splitlines():  # tab 3.10: superficie assicurata / SAU 2022
        m = re.match(pat, riga)
        n = m.group(2).split() if m else []
        if n and re.fullmatch(r"[\d.,%-]+", n[0]):
            sup[m.group(1)] = {"superficie_assicurata_ha_2022": _num(n[0]), "sau_ha_censimento_2020": _num(n[1]),
                               "superficie_assicurata_su_sau_2022_pct": _num(n[2])}
    for riga in testi[12].replace("Emilia-\n", "Emilia- ").splitlines():  # tab 1.6: PSR regionali, gestione del rischio (focus area 3b)
        m = re.search(r"(" + "|".join(re.escape(r) for r in REG_ISMEA)
                      + r"|Emilia-)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d,]+)%", riga)
        if m:
            nome = "Emilia-Romagna" if m.group(1) == "Emilia-" else m.group(1)
            fa3b[nome] = {"psr_rischio_programmato_eur": _num(m.group(2)), "psr_rischio_speso_eur_2022": _num(m.group(4)),
                          "psr_rischio_avanzamento_2022_pct": _num(m.group(6))}
    norm = {"Emilia Romagna": "Emilia-Romagna", "Trentino Alto Adige": "Trentino-Alto Adige"}
    righe = {}
    for dct in (val, rapp, sup, fa3b):
        for k, v in dct.items():
            righe.setdefault(norm.get(k, k), {}).update(v)
    t = pd.DataFrame.from_dict(righe, orient="index").reset_index().rename(columns={"index": "regione"})
    t.insert(1, "macroarea", t.regione.map(lambda r: macro(r)))
    tot = 7_139_176
    s = t.valore_assicurato_migliaia_eur_2022.sum()
    if abs(s - tot) / tot > 0.005:
        print(f"attenzione: somma valori assicurati {s:,.0f} diversa dal totale ISMEA {tot:,}")
    t = t.sort_values("valore_assicurato_migliaia_eur_2022", ascending=False).reset_index(drop=True)
    salva(t, "03h_assicurazioni_regioni", "ISMEA, Rapporto sulla gestione del rischio in agricoltura 2023, tabelle 1.6, "
          "3.8, 3.9, 3.10 (letto dal PDF con pdfplumber)", URL_ISMEA_RISCHIO,
          "polizze agevolate per le colture vegetali, campagna 2022; rapporto con la produzione ai prezzi di base al "
          "2021; Trentino-Alto Adige non separato; spesa dei PSR regionali per la gestione del rischio al 31/12/2022",
          area=AREA)
    return t


# --- 9. Terreni: prezzi e affitti -----------------------------------------------------------------------------

def terreni() -> pd.DataFrame:
    pr = eurostat("apri_lprc", unit="EUR_HA", agriprod=["ARA", "ARA_IB", "ARAXIB", "J0000"])
    af = eurostat("apri_lrnt", unit="EUR_HA", agriprod=["ARA_J0000", "ARA", "J0000"])
    righe = []
    for geo, nome in list(REGIONI.items()) + [("IT", "Italia")]:
        r = {"geo": geo, "regione": nome}
        for df, pref in ((pr, "prezzo"), (af, "affitto")):
            g = df[df.geo == geo]
            if g.empty:
                continue
            anno = g.time.max()
            r[f"{pref}_anno"] = anno
            for ap, x in g[g.time == anno].set_index("agriprod").valore.items():
                r[f"{pref}_{ap}_eur_ha"] = x
        righe.append(r)
    t = pd.DataFrame(righe)
    t.insert(2, "macroarea", t.regione.map(macro))
    salva(t, "03h_terreni_regioni", "Eurostat, prezzi (apri_lprc) e canoni d'affitto (apri_lrnt) dei terreni agricoli",
          ES.format("apri_lprc"), "euro per ettaro, ultimo anno disponibile; ARA = seminativi, ARA_IB = seminativi "
          "irrigui, ARAXIB = non irrigui, J0000 = prati e pascoli permanenti", area=AREA)
    return t


# --- 10. Cifre trascritte -------------------------------------------------------------------------------------

def cifre_trascritte() -> pd.DataFrame:
    c = [
        # ISTAT, censimento 2020, prospetto 1
        ("Aziende agricole attive, ottobre 2020", 1133023, "numero", "ISTAT, 7° Censimento generale dell'agricoltura: primi risultati (28/6/2022), prospetto 1", URL_CENS),
        ("Aziende agricole 2010", 1620884, "numero", "ISTAT, censimento 2020, prospetto 1", URL_CENS),
        ("Aziende agricole 1982", 3133118, "numero", "ISTAT, censimento 2020, prospetto 1", URL_CENS),
        ("SAU 2020", 12535, "migliaia di ettari", "ISTAT, censimento 2020, prospetto 1", URL_CENS),
        ("SAU 2010", 12856, "migliaia di ettari", "ISTAT, censimento 2020, prospetto 1", URL_CENS),
        ("SAU 1982", 15833, "migliaia di ettari", "ISTAT, censimento 2020, prospetto 1", URL_CENS),
        ("SAT 2020", 16474, "migliaia di ettari", "ISTAT, censimento 2020, prospetto 1", URL_CENS),
        ("SAT 1982", 22398, "migliaia di ettari", "ISTAT, censimento 2020, prospetto 1", URL_CENS),
        ("SAU media per azienda 2020", 11.1, "ettari", "ISTAT, censimento 2020, prospetto 1", URL_CENS),
        ("Aziende con investimenti innovativi 2018-2020, Nord-est", 22.6, "% aziende", "ISTAT, censimento 2020, p. 19", URL_CENS),
        ("Aziende con investimenti innovativi 2018-2020, Sud", 5.4, "% aziende", "ISTAT, censimento 2020, p. 19", URL_CENS),
        ("Aziende con investimenti innovativi 2018-2020, Puglia", 4.7, "% aziende", "ISTAT, censimento 2020, p. 19", URL_CENS),
        # ISTAT, Indagine SPA 2023
        ("Ricavi da sussidi e aiuti pubblici sul totale ricavi 2023, Nord-ovest", 15.2, "%", "ISTAT, Focus struttura produttiva aziende agricole 2023 (luglio 2026), prospetto 9", URL_SPA23),
        ("Ricavi da sussidi e aiuti pubblici sul totale ricavi 2023, Nord-est", 13.3, "%", "ISTAT, Focus SPA 2023, prospetto 9", URL_SPA23),
        ("Ricavi da sussidi e aiuti pubblici sul totale ricavi 2023, Centro", 37.8, "%", "ISTAT, Focus SPA 2023, prospetto 9", URL_SPA23),
        ("Ricavi da sussidi e aiuti pubblici sul totale ricavi 2023, Sud", 51.1, "%", "ISTAT, Focus SPA 2023, prospetto 9", URL_SPA23),
        ("Ricavi da sussidi e aiuti pubblici sul totale ricavi 2023, Isole", 37.9, "%", "ISTAT, Focus SPA 2023, prospetto 9", URL_SPA23),
        ("Ricavi da sussidi e aiuti pubblici sul totale ricavi 2023, Italia", 36.0, "%", "ISTAT, Focus SPA 2023, prospetto 9", URL_SPA23),
        ("Aziende senza ricavi 2023, Sud", 23.0, "% aziende", "ISTAT, Focus SPA 2023, prospetto 9", URL_SPA23),
        ("Aziende senza ricavi 2023, Nord-est", 9.8, "% aziende", "ISTAT, Focus SPA 2023, prospetto 9", URL_SPA23),
        ("SAU irrigata su irrigabile 2023, Nord-ovest", 79.3, "%", "ISTAT, Focus SPA 2023, prospetto 7", URL_SPA23),
        ("SAU irrigata su irrigabile 2023, Centro", 40.7, "%", "ISTAT, Focus SPA 2023, prospetto 7", URL_SPA23),
        ("SAU irrigata su irrigabile 2023, Sud", 60.6, "%", "ISTAT, Focus SPA 2023, prospetto 7", URL_SPA23),
        ("SAU irrigata su irrigabile 2023, Italia", 61.3, "%", "ISTAT, Focus SPA 2023, prospetto 7", URL_SPA23),
        ("SAU irrigata su irrigabile 2010, Italia", 64.5, "%", "ISTAT, Focus SPA 2023, prospetto 7", URL_SPA23),
        ("SAU irrigabile 2023, Sud", 596796, "ettari", "ISTAT, Focus SPA 2023, prospetto 7", URL_SPA23),
        ("SAU irrigabile 2010, Sud", 749024, "ettari", "ISTAT, Focus SPA 2023, prospetto 7", URL_SPA23),
        ("SAU irrigabile 2023, Nord-est", 1306726, "ettari", "ISTAT, Focus SPA 2023, prospetto 7", URL_SPA23),
        ("SAU irrigabile 2010, Nord-est", 1151642, "ettari", "ISTAT, Focus SPA 2023, prospetto 7", URL_SPA23),
        ("Superfici irrigate con autoapprovvigionamento sul totale irrigato 2023, Italia", 36.4, "%", "ISTAT, Focus SPA 2023, p. 5", URL_SPA23),
        ("Superfici irrigate con autoapprovvigionamento sul totale irrigato 2023, Centro", 69.1, "%", "ISTAT, Focus SPA 2023, p. 5", URL_SPA23),
        ("Persone occupate nelle aziende agricole 2023", 2.49, "milioni", "ISTAT, Focus SPA 2023, prospetto 13", URL_SPA23),
        ("Persone occupate nelle aziende agricole 2010", 3.87, "milioni", "ISTAT, Focus SPA 2023, prospetto 13", URL_SPA23),
        ("Lavoratori stranieri sugli occupati in agricoltura 2023, Nord-est", 24.5, "%", "ISTAT, Focus SPA 2023, figura 3", URL_SPA23),
        ("Lavoratori stranieri sugli occupati in agricoltura 2023, Sud", 9.7, "%", "ISTAT, Focus SPA 2023, figura 3", URL_SPA23),
        ("Aziende che usano macchinari 2023, Isole", 60.3, "% aziende", "ISTAT, Focus SPA 2023, p. 9", URL_SPA23),
        ("Aziende che usano macchinari 2023, Nord-est", 88.2, "% aziende", "ISTAT, Focus SPA 2023, p. 9", URL_SPA23),
        # CREA RICA
        ("Ricavi totali medi per azienda RICA 2020, Nord-ovest", 142000, "euro (circa)", "CREA, RICA, Le prime stime dei risultati economici delle aziende agricole nel 2022 (aprile 2023), p. 25", URL_RICA),
        ("Ricavi totali medi per azienda RICA 2020, Nord-est", 124000, "euro (circa)", "CREA, RICA factsheet 2022, p. 25", URL_RICA),
        ("Ricavi totali medi per azienda RICA 2020, Centro", 80000, "euro (circa)", "CREA, RICA factsheet 2022, p. 25", URL_RICA),
        ("Ricavi totali medi per azienda RICA 2020, Sud e Isole", 50000, "euro (poco più di)", "CREA, RICA factsheet 2022, p. 25", URL_RICA),
        ("Ricavi totali medi per azienda RICA, stima 2022, Sud e Isole", 60000, "euro (poco più di)", "CREA, RICA factsheet 2022, p. 25", URL_RICA),
        # ISMEA, gestione del rischio
        ("Valori assicurati agevolati colture 2022, Italia", 7139176, "migliaia di euro", "ISMEA, Rapporto sulla gestione del rischio in agricoltura 2023, tab. 3.8", URL_ISMEA_RISCHIO),
        ("Valore assicurato su produzione vegetale ai prezzi di base 2021, Italia", 21.0, "%", "ISMEA, Rapporto rischio 2023, tab. 3.9", URL_ISMEA_RISCHIO),
        ("Superficie assicurata su SAU 2022, Italia", 9.9, "%", "ISMEA, Rapporto rischio 2023, tab. 3.10", URL_ISMEA_RISCHIO),
        ("PSRN 2014-2022 misura 17.1 premi assicurativi, spesa pubblica programmata", 2156.4, "milioni di euro", "ISMEA, Rapporto rischio 2023, tab. 1.2", URL_ISMEA_RISCHIO),
        ("PSRN 2014-2022 misura 17, spesa pubblica sostenuta al 31/12/2022", 1831.2, "milioni di euro", "ISMEA, Rapporto rischio 2023, tab. 1.3", URL_ISMEA_RISCHIO),
        ("Contributo pubblico massimo sui premi delle polizze agevolate (produzioni vegetali, soglia 20%)", 70, "% della spesa ammessa", "ISMEA, Rapporto rischio 2023, tab. 1.1", URL_ISMEA_RISCHIO),
        ("PSR regionali, spesa programmata per la gestione del rischio (focus area 3b), quota Sud", 47, "%", "ISMEA, Rapporto rischio 2023, p. 11", URL_ISMEA_RISCHIO),
        ("Valori assicurati agevolati colture 2024, Italia", 9.6, "miliardi di euro (oltre)", "ISMEA, comunicato Vinitaly 2025, ripreso da Il Sole 24 Ore (fonte secondaria)", URL_SOLE_ASS),
        ("Indennizzo massimo polizza «smart» PGRA 2025, Centro e Sud", 90, "% del danno accertato", "ISMEA, ripreso da Il Sole 24 Ore (fonte secondaria)", URL_SOLE_ASS),
        ("Indennizzo massimo polizza «smart» PGRA 2025, Nord", 80, "% del danno accertato", "ISMEA, ripreso da Il Sole 24 Ore (fonte secondaria)", URL_SOLE_ASS),
        # ISMEA catena del valore
        ("Utile dell'agricoltore su 100 euro di spesa per prodotti agricoli freschi", 7, "euro", "ISMEA, Rapporto agroalimentare 2024, ripreso da Il Sole 24 Ore 21/11/2024 (fonte secondaria)", URL_SOLE_CATENA),
        ("Utile dell'agricoltore su 100 euro di spesa per prodotti trasformati", 1.5, "euro", "ISMEA, Rapporto agroalimentare 2024, ripreso da Il Sole 24 Ore 21/11/2024 (fonte secondaria)", URL_SOLE_CATENA),
        ("Valore aggiunto della fase agricola su 100 euro di spesa per prodotti freschi", 20, "euro (meno di)", "ISMEA, Rapporto agroalimentare 2024, ripreso da Il Sole 24 Ore (fonte secondaria)", URL_SOLE_CATENA),
        ("Utile del commercio e trasporto su 100 euro di spesa per prodotti freschi", 19, "euro (circa)", "ISMEA, Rapporto agroalimentare 2024, ripreso da Il Sole 24 Ore (fonte secondaria)", URL_SOLE_CATENA),
    ]
    t = pd.DataFrame(c, columns=["voce", "valore", "unita", "fonte", "url"])
    salva(t, "03h_cifre_trascritte", "Trascrizione GovernAI da documenti ISTAT, CREA, ISMEA (e stampa per i comunicati)",
          URL_CENS, "una riga per cifra, con fonte e URL; le righe «fonte secondaria» vanno riscontrate sul documento "
          "originale prima di entrare in una scheda", area=AREA)
    return t


def main() -> int:
    pd.set_option("display.width", 250)
    pd.set_option("display.max_columns", 40)
    pd.set_option("display.max_rows", 200)
    r = reddito_regioni()
    print(r["reg"][["regione", "valore_aggiunto_per_ula_eur", "reddito_fattori_per_ula_eur", "valore_aggiunto_per_ha_eur",
                    "sussidi_per_ha_eur", "sussidi_per_ula_eur", "sussidi_su_reddito_fattori_pct",
                    "posizione_ue_reddito_per_ula"]].to_string(index=False))
    print(r["agg"].to_string(index=False))
    print("regioni UE con reddito per ULA:", r["n_ue"])
    p = province()
    print(p[["provincia", "regione", "va_per_occupato_eur", "indice_italia_100", "occupati_migliaia", "var_occupati_pct"]].head(12).to_string(index=False))
    print(p[["provincia", "regione", "va_per_occupato_eur", "indice_italia_100"]].tail(8).to_string(index=False))
    a = aziende()
    print(a["t"].to_string(index=False))
    try:
        z = zone_altimetriche()
        print(z["t"].to_string(index=False))
        print(z["z"].to_string(index=False))
    except Exception as e:  # noqa: BLE001
        print(f"attenzione: zone altimetriche non prodotte ({e.__class__.__name__}: {e})")
    print(irrigazione().to_string(index=False))
    pdd = pagamenti_diretti()
    print(pdd["sintesi"].to_string(index=False))
    s = psr()
    print(s["it"].to_string(index=False))
    print(s["ue"].to_string(index=False))
    print(assicurazioni().to_string(index=False))
    print(terreni().to_string(index=False))
    cifre_trascritte()
    return 0


if __name__ == "__main__":
    sys.exit(main())
