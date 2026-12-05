"""Area 03 (ambiente): quanto conta dove abiti per l'aria che respiri, i rifiuti, l'acqua, il verde, il suolo e il rischio.

Otto blocchi, per capoluogo, provincia, regione e paese UE:
1. Aria nei capoluoghi: concentrazione media annua più alta tra le stazioni fisse (traffico, industriali, fondo) di
   PM2,5, PM10 e NO2 e giorni di superamento del limite giornaliero del PM10 (ISTAT, Dati ambientali nelle città,
   flusso 609_1_DF_DCCV_URBANENV_4, 2019-2024). Confronto con i limiti in vigore (direttiva 2008/50/CE) e con i limiti
   2030 della direttiva (UE) 2024/2881. Popolazione dei capoluoghi dal file comunale ISPRA 2024.
2. Morti premature attribuibili al PM2,5 per paese UE (Eurostat hlth_cd_iap, stime EEA, 2005-2023) e fonti delle
   emissioni primarie di PM2,5 e di ammoniaca (Eurostat env_air_emis, 2023).
3. Rifiuti urbani: raccolta differenziata per regione, provincia e comune (ISPRA, Catasto rifiuti, file comunale
   2024 e 2019), costi del servizio per abitante (ISPRA, costi comunali 2024: base della TARI), rifiuti in discarica e
   inceneriti per regione dove si trova l'impianto (ISPRA, elenco impianti 2024). Confronto UE (Eurostat env_wasmun).
4. Acque reflue: popolazione allacciata ad almeno un trattamento secondario per paese UE (Eurostat sdg_06_20).
5. Verde urbano e rumore nei capoluoghi (ISTAT, flussi 609_1_DF_DCCV_URBANENV_19 e _16) e rumore percepito per paese
   UE (Eurostat sdg_11_20).
6. Consumo di suolo per regione e comune (ISPRA-SNPA, Rapporto 2026, file dati principali 2006-2025).
7. Rischio idrogeologico per regione: popolazione in aree a pericolosità idraulica media e da frana elevata e molto
   elevata (ISPRA, piattaforma IdroGEO, API pubblica, mosaicatura 2024).
8. Cifre TRASCRITTE da PDF e pagine ufficiali (sanzioni UE pagate, SIN, SENTIERI, Terra dei fuochi, qualità dell'aria
   2025, depurazione): serie 03e_cifre_trascritte con fonte e URL per ogni cifra.

Esecuzione: PYTHONIOENCODING=utf-8 python 03e_ambiente_territori.py   (dalla cartella dati/script)
Scrive dati/serie/03e_*.csv e il registro _registro_03e.csv. I file scaricati sono in dati/raw/03e_*.
Il servizio ISTAT è lento e a volte irraggiungibile: se il download fallisce si usa la copia in dati/raw.
"""
from __future__ import annotations

import io
import json
import sys

import pandas as pd

from fonti import RAW, _get, eurostat, istat, salva, scarica

AREA = "03e"
EU27 = ("AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU",
        "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK")
ES = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
ISTAT_WS = "https://esploradati.istat.it/SDMXWS/rest/data/IT1,{},1.0/{}"
CATASTO = "https://www.catasto-rifiuti.isprambiente.it"
URL_RU = CATASTO + "/get/getDettaglioComunale.csv.php?&aa={}"
URL_COSTI = CATASTO + "/costi/getCostiComunaleproc.csv.php?costicomuneproc&aa={}&regid=1&regid2=Italia&reg1=Italia&p=1"
URL_IMP = CATASTO + "/gestione/getDettaglioImpianto.csv.php?&aa={}"
URL_SUOLO = "https://www.snpambiente.it/wp-content/uploads/2026/10/consumo_suolo_2026_dati_principali-1.xlsx"
URL_IDROGEO = "https://idrogeo.isprambiente.it/api/pir/regioni/{}"

REG_COD = {"01": "Piemonte", "02": "Valle d'Aosta", "03": "Lombardia", "04": "Trentino-Alto Adige", "05": "Veneto",
           "06": "Friuli-Venezia Giulia", "07": "Liguria", "08": "Emilia-Romagna", "09": "Toscana", "10": "Umbria",
           "11": "Marche", "12": "Lazio", "13": "Abruzzo", "14": "Molise", "15": "Campania", "16": "Puglia",
           "17": "Basilicata", "18": "Calabria", "19": "Sicilia", "20": "Sardegna"}
MEZZOGIORNO = {"Abruzzo", "Molise", "Campania", "Puglia", "Basilicata", "Calabria", "Sicilia", "Sardegna"}
PADANE = {"Piemonte", "Lombardia", "Veneto", "Emilia-Romagna"}  # regioni del bacino padano (accordo di bacino 2017)


def ripartizione(reg: str) -> str:
    return "Mezzogiorno" if reg in MEZZOGIORNO else ("" if not reg else "Centro-Nord")


def num_it(x) -> float:
    """Numero in formato italiano ('1.412,641', '64,79%', '-') -> float."""
    if x is None or (isinstance(x, float) and pd.isna(x)):
        return float("nan")
    s = str(x).strip().replace("%", "").replace(".", "").replace(",", ".").replace(" ", "")
    if s in ("", "-"):
        return float("nan")
    try:
        return float(s)
    except ValueError:
        return float("nan")


def istat_cache(flusso: str, nome: str, since: str | None = None) -> pd.DataFrame:
    """Scarica un flusso ISTAT e lo salva in dati/raw; se il servizio non risponde usa la copia salvata."""
    dest = RAW / f"03e_istat_{nome}.csv"
    try:
        d = istat(flusso, "", since=since, timeout=(30, 900))  # type: ignore[arg-type]
        RAW.mkdir(parents=True, exist_ok=True)
        d.to_csv(dest, index=False)
    except Exception as e:  # noqa: BLE001 - servizio ISTAT instabile
        if not dest.exists():
            raise
        print(f"attenzione: ISTAT {flusso} non raggiungibile ({e.__class__.__name__}), uso {dest.name}")
        d = pd.read_csv(dest, dtype={"REF_AREA": str})
    d["REF_AREA"] = d.REF_AREA.astype(str).str.zfill(6).where(d.REF_AREA.astype(str).str.fullmatch(r"\d+"),
                                                            d.REF_AREA.astype(str))
    return d


# --- Anagrafe comunale dal file ISPRA (nome, provincia, regione, popolazione 2024) --------------------------------

def ru_comunale(anno: int) -> pd.DataFrame:
    p = scarica(URL_RU.format(anno), f"03e_ispra_ru_comuni_{anno}.csv")
    d = pd.read_csv(p, sep=";", skiprows=1, encoding="latin-1", dtype=str, index_col=False)
    d.columns = [c.strip() for c in d.columns]
    d["IstatComune"] = d.IstatComune.astype(str).str.strip()
    d = d[d.IstatComune.str.fullmatch(r"\d{8}")].copy()
    d["pro_com"] = d.IstatComune.str[2:]
    d["Provincia"] = d.Provincia.str.replace(r"\s*\[fino 2024\]", "", regex=True)
    d["pop"] = d.Popolazione.map(num_it)
    for c in ("Totale RD (t)", "Totale RU (t)", "Indifferenziato (t)"):
        d[c] = d[c].map(num_it)
    d["rd_pct"] = d["Percentuale RD (%)"].map(num_it)
    return d


# --- 1. Aria nei capoluoghi ---------------------------------------------------------------------------------------

LIMITI = {  # µg/m³; giorni
    "pm25": ("HIGMEANPM2", 25, 10), "pm10": ("HIGDPM10", 40, 20), "no2": ("HIGMEANNO2", 40, 20)}


def aria(anag: pd.DataFrame) -> dict:
    d = istat_cache("609_1_DF_DCCV_URBANENV_4", "aria_capoluoghi", since="2019")
    d["TIME_PERIOD"] = d.TIME_PERIOD.astype(int)
    com = d[d.REF_AREA.str.fullmatch(r"\d{6}")]
    pv = com.pivot_table(index="REF_AREA", columns=["DATA_TYPE", "TIME_PERIOD"], values="OBS_VALUE")
    a = anag.set_index("pro_com")
    t = pd.DataFrame({"codice": pv.index})
    t["comune"] = t.codice.map(a.Comune).str.title()
    t["provincia"] = t.codice.map(a.Provincia)
    t["regione"] = t.codice.map(a.Regione)
    t["ripartizione"] = t.regione.map(ripartizione)
    t["bacino_padano"] = t.regione.isin(PADANE)
    t["popolazione_2024"] = t.codice.map(a["pop"])

    def col(k, anno):
        return pv[(k, anno)].values if (k, anno) in pv.columns else float("nan")

    for nome, (k, _, _) in LIMITI.items():
        t[f"{nome}_max_2019"] = col(k, 2019)
        t[f"{nome}_max_2024"] = col(k, 2024)
    t["giorni_pm10_oltre_50_2024"] = col("MAXDPM10", 2024)
    t["giorni_pm10_oltre_50_2019"] = col("MAXDPM10", 2019)
    for nome, (_, oggi, l2030) in LIMITI.items():
        t[f"{nome}_oltre_limite_attuale_2024"] = t[f"{nome}_max_2024"] > oggi
        t[f"{nome}_oltre_limite_2030_2024"] = t[f"{nome}_max_2024"] > l2030
        t[f"{nome}_volte_limite_2030"] = (t[f"{nome}_max_2024"] / l2030).round(2)
    t["pm10_giorni_oltre_35_2024"] = t.giorni_pm10_oltre_50_2024 > 35
    misurati = t[["pm25_max_2024", "pm10_max_2024", "no2_max_2024"]].notna().any(axis=1)
    t["almeno_un_limite_2030_superato"] = t[[f"{n}_oltre_limite_2030_2024" for n in LIMITI]].any(axis=1) & misurati
    t = t.sort_values("pm25_max_2024", ascending=False).reset_index(drop=True)
    url = ISTAT_WS.format("609_1_DF_DCCV_URBANENV_4", "ALL")
    salva(t, "03e_aria_capoluoghi", "ISTAT, Dati ambientali nelle città, flusso 609_1_DF_DCCV_URBANENV_4", url,
          "valore medio annuo più alto tra tutte le stazioni fisse del comune (traffico, industriali, fondo), µg/m³; "
          "giorni = numero massimo di giorni con PM10 oltre 50 µg/m³; limiti attuali dir. 2008/50/CE (PM2,5 25, "
          "PM10 40, NO2 40 µg/m³, 35 giorni); limiti 2030 dir. (UE) 2024/2881 (PM2,5 10, PM10 20, NO2 20 µg/m³); "
          "popolazione: file comunale ISPRA 2024; NaN = inquinante non misurato", area=AREA)

    # Quanti capoluoghi e quanti abitanti sopra ciascuna soglia, per ripartizione
    righe = []
    soglie = [("PM2,5 media annua > 25 (limite attuale)", "pm25_oltre_limite_attuale_2024", "pm25_max_2024"),
              ("PM2,5 media annua > 10 (limite 2030)", "pm25_oltre_limite_2030_2024", "pm25_max_2024"),
              ("PM10 media annua > 40 (limite attuale)", "pm10_oltre_limite_attuale_2024", "pm10_max_2024"),
              ("PM10 media annua > 20 (limite 2030)", "pm10_oltre_limite_2030_2024", "pm10_max_2024"),
              ("PM10 oltre 50 µg/m³ per più di 35 giorni (limite attuale)", "pm10_giorni_oltre_35_2024",
               "giorni_pm10_oltre_50_2024"),
              ("NO2 media annua > 40 (limite attuale)", "no2_oltre_limite_attuale_2024", "no2_max_2024"),
              ("NO2 media annua > 20 (limite 2030)", "no2_oltre_limite_2030_2024", "no2_max_2024"),
              ("Almeno un limite 2030 superato (PM2,5, PM10 o NO2)", "almeno_un_limite_2030_superato",
               "pm10_max_2024")]
    for nome, flag, misura in soglie:
        base = t[t[misura].notna()] if "Almeno" not in nome else t[t[["pm25_max_2024", "pm10_max_2024",
                                                                       "no2_max_2024"]].notna().any(axis=1)]
        sel = base[base[flag].astype(bool)]
        righe.append({"soglia": nome, "capoluoghi_misurati": len(base), "capoluoghi_sopra": len(sel),
                      "di_cui_bacino_padano": int(sel.bacino_padano.sum()),
                      "di_cui_mezzogiorno": int((sel.ripartizione == "Mezzogiorno").sum()),
                      "abitanti_capoluoghi_sopra_mln": round(sel.popolazione_2024.sum() / 1e6, 2),
                      "abitanti_capoluoghi_misurati_mln": round(base.popolazione_2024.sum() / 1e6, 2)})
    s = pd.DataFrame(righe)
    salva(s, "03e_aria_soglie_2030", "Elaborazione GovernAI su ISTAT (609_1_DF_DCCV_URBANENV_4) e ISPRA", url,
          "anno 2024; un capoluogo è 'sopra' se almeno una stazione supera la soglia (criterio di conformità della "
          "direttiva: il limite vale in ogni punto di campionamento); abitanti = residenti dell'intero comune", area=AREA)

    # Aggregati pubblicati da ISTAT (ripartizioni, tipo di capoluogo): media dei valori più alti
    tend = com.pivot_table(index="TIME_PERIOD", columns="DATA_TYPE", values="OBS_VALUE", aggfunc="median")
    tend = tend[["HIGMEANPM2", "HIGDPM10", "HIGMEANNO2", "MAXDPM10"]].rename(columns={
        "HIGMEANPM2": "pm25_mediana_capoluoghi", "HIGDPM10": "pm10_mediana_capoluoghi",
        "HIGMEANNO2": "no2_mediana_capoluoghi", "MAXDPM10": "giorni_pm10_mediana_capoluoghi"}).round(1).reset_index()
    salva(tend, "03e_aria_tendenza", "Elaborazione GovernAI su ISTAT (609_1_DF_DCCV_URBANENV_4)", url,
          "mediana tra i capoluoghi del valore più alto misurato, 2019-2024", area=AREA)
    return {"cap": t, "soglie": s, "tend": tend}


# --- 2. Morti premature e fonti del PM2,5 ------------------------------------------------------------------------

def salute_aria() -> dict:
    d = eurostat("hlth_cd_iap", since="2005", airpol="PM2_5", effect="PMD")
    d = d[d.geo.isin(list(EU27) + ["EU27_2020"])]
    d["time"] = d.time.astype(int)
    pv = d.pivot_table(index="geo", columns=["unit", "time"], values="valore")
    ultimo = int(d.time.max())
    t = pd.DataFrame({"geo": pv.index,
                      "morti_premature_2005": pv[("NR", 2005)].values,
                      f"morti_premature_{ultimo}": pv[("NR", ultimo)].values,
                      "ogni_100000_ab_2005": pv[("RT", 2005)].values,
                      f"ogni_100000_ab_{ultimo}": pv[("RT", ultimo)].values})
    t["var_2005_ultimo_pct"] = ((t[f"morti_premature_{ultimo}"] / t.morti_premature_2005 - 1) * 100).round(1)
    ue = float(t.loc[t.geo == "EU27_2020", f"morti_premature_{ultimo}"].iloc[0])
    t["quota_su_ue27_pct"] = (t[f"morti_premature_{ultimo}"] / ue * 100).round(1)
    t = t.sort_values(f"ogni_100000_ab_{ultimo}", ascending=False).reset_index(drop=True)
    salva(t, "03e_morti_premature_pm25_ue", "Eurostat hlth_cd_iap (stime EEA)", ES.format("hlth_cd_iap"),
          f"morti premature attribuibili all'esposizione al PM2,5 oltre il livello guida OMS (5 µg/m³), 2005 e "
          f"{ultimo}; tasso ogni 100.000 abitanti; le stime EEA per NO2 e ozono non sono sommabili", area=AREA)

    e = eurostat("env_air_emis", since="2023", geo=["IT", "EU27_2020"], airpol=["PM2_5", "NH3"], unit="T")
    e = e[e.time == "2023"]
    sett = {"NFR1A4B1": "riscaldamento domestico (legna, pellet, gasolio, gas)",
            "NFR11B": "incendi di boschi e vegetazione", "NFR1A3D1_1": "navigazione internazionale",
            "NFR1A3B6": "usura di freni e pneumatici", "NFR1A3B1": "auto (scarico)",
            "NFR3B1A": "allevamenti bovini da latte", "NFR3B1B": "altri allevamenti bovini",
            "NFR3D": "suoli agricoli e fertilizzanti", "NFR3B": "gestione delle deiezioni (totale)",
            "NFR3": "agricoltura (totale)"}
    righe = []
    for pol in ("PM2_5", "NH3"):
        for geo in ("IT", "EU27_2020"):
            x = e[(e.airpol == pol) & (e.geo == geo)].set_index("src_nfr").valore
            tot = x.get("NFR_TOT_NAT")
            for k, nome in sett.items():
                if k in x.index:
                    righe.append({"inquinante": pol, "geo": geo, "settore": nome, "codice_nfr": k,
                                  "tonnellate_2023": x[k], "quota_pct": round(x[k] / tot * 100, 1)})
    s = pd.DataFrame(righe)
    salva(s, "03e_fonti_pm25_nh3", "Eurostat env_air_emis (inventario nazionale UNECE/NEC)", ES.format("env_air_emis"),
          "emissioni primarie 2023; l'ammoniaca (NH3) degli allevamenti forma particolato secondario, decisivo nella "
          "Pianura Padana", area=AREA)
    return {"morti": t, "fonti": s, "ultimo": ultimo}


# --- 3. Rifiuti urbani ------------------------------------------------------------------------------------------

def leggi_impianti(anno: int) -> pd.DataFrame:
    """Sezioni 'Smaltimento in discarica' e 'Incenerimento' del file impianti ISPRA: tonnellate per regione."""
    p = scarica(URL_IMP.format(anno), f"03e_ispra_impianti_{anno}.csv")
    righe, sezione = [], None
    for riga in p.read_text(encoding="latin-1").splitlines():
        r = riga.strip()
        if ";" not in r:  # riga di titolo di sezione (o vuota)
            if r:
                sezione = r
            continue
        if r.startswith("Regione") or r.startswith("TOTALE"):
            continue
        if sezione in ("Smaltimento in discarica", "Incenerimento"):
            f = r.split(";")
            righe.append({"sezione": sezione, "regione_raw": f[0], "comune": f[2], "tot_ru_t": num_it(f[5])})
    d = pd.DataFrame(righe)
    norm = {k: v for k, v in ((n.upper().replace("-", " ").replace("'", " "), n) for n in REG_COD.values())}
    d["regione"] = d.regione_raw.str.upper().str.replace("-", " ").str.replace("'", " ").str.replace("_", " ") \
        .str.strip().map(norm)
    return d


def rifiuti() -> dict:
    c24 = ru_comunale(2024)
    c19 = ru_comunale(2019)
    reg = c24.groupby("Regione").agg(popolazione=("pop", "sum"), ru_t=("Totale RU (t)", "sum"),
                                     rd_t=("Totale RD (t)", "sum")).reset_index()
    r19 = c19.groupby("Regione").agg(ru19=("Totale RU (t)", "sum"), rd19=("Totale RD (t)", "sum"))
    reg["rd_pct_2024"] = (reg.rd_t / reg.ru_t * 100).round(1)
    reg["rd_pct_2019"] = reg.Regione.map(r19.rd19 / r19.ru19 * 100).round(1)
    reg["ru_kg_ab_2024"] = (reg.ru_t * 1000 / reg.popolazione).round(0)
    # Comuni sotto il 65% (obiettivo di legge dal 2012, art. 205 d.lgs. 152/2006)
    sotto = c24[c24.rd_pct < 65]
    reg["comuni_sotto_65"] = reg.Regione.map(sotto.groupby("Regione").size()).fillna(0).astype(int)
    reg["abitanti_comuni_sotto_65_mln"] = reg.Regione.map(sotto.groupby("Regione")["pop"].sum() / 1e6).fillna(0).round(2)
    reg["comuni_totali"] = reg.Regione.map(c24.groupby("Regione").size())

    # Costi del servizio per abitante (base della TARI), media ponderata con la popolazione
    p = scarica(URL_COSTI.format(2024), "03e_ispra_costi_comuni_2024.csv")
    k = pd.read_csv(p, sep=";", skiprows=2, encoding="latin-1", dtype=str, index_col=False)
    k.columns = [x.strip() for x in k.columns]
    k["IstatComune"] = k.IstatComune.astype(str).str.strip()
    k = k[k.IstatComune.str.fullmatch(r"\d{8}")].copy()
    k["regione"] = k.IstatComune.str[:2].map(REG_COD)
    k["pop"] = k["Pop.(abitanti)"].map(num_it)
    k["ctot"] = k["CTOTab"].map(num_it)
    k = k.dropna(subset=["pop", "ctot"])
    k["peso"] = k["pop"] * k["ctot"]
    kc = k.groupby("regione").agg(peso=("peso", "sum"), pop=("pop", "sum"))
    reg["costo_servizio_euro_ab_2024"] = reg.Regione.map(kc.peso / kc["pop"]).round(1)
    reg["copertura_campione_costi_pct"] = (reg.Regione.map(kc["pop"]) / reg.popolazione * 100).round(0)

    # Discarica e incenerimento per regione dove si trova l'impianto
    imp = leggi_impianti(2024)
    disc = imp[imp.sezione == "Smaltimento in discarica"].groupby("regione").tot_ru_t.sum()
    inc = imp[imp.sezione == "Incenerimento"].groupby("regione")
    reg["discarica_t_2024"] = reg.Regione.map(disc).fillna(0).round(0)
    reg["discarica_su_ru_prodotti_pct"] = (reg.discarica_t_2024 / reg.ru_t * 100).round(1)
    reg["inceneritori_n"] = reg.Regione.map(inc.size()).fillna(0).astype(int)
    reg["incenerito_su_ru_prodotti_pct"] = (reg.Regione.map(inc.tot_ru_t.sum()).fillna(0) / reg.ru_t * 100).round(1)
    reg["discariche_n"] = reg.Regione.map(imp[imp.sezione == "Smaltimento in discarica"].groupby("regione").size()) \
        .fillna(0).astype(int)
    reg["ripartizione"] = reg.Regione.map(ripartizione)
    tot = {"Regione": "Italia", "popolazione": reg.popolazione.sum(), "ru_t": reg.ru_t.sum(), "rd_t": reg.rd_t.sum(),
           "rd_pct_2024": round(reg.rd_t.sum() / reg.ru_t.sum() * 100, 1),
           "rd_pct_2019": round(r19.rd19.sum() / r19.ru19.sum() * 100, 1),
           "ru_kg_ab_2024": round(reg.ru_t.sum() * 1000 / reg.popolazione.sum()),
           "comuni_sotto_65": int(reg.comuni_sotto_65.sum()),
           "abitanti_comuni_sotto_65_mln": round(sotto["pop"].sum() / 1e6, 2), "comuni_totali": len(c24),
           "costo_servizio_euro_ab_2024": round(k.peso.sum() / k["pop"].sum(), 1),
           "copertura_campione_costi_pct": round(k["pop"].sum() / reg.popolazione.sum() * 100),
           "discarica_t_2024": round(disc.sum()), "discarica_su_ru_prodotti_pct": round(disc.sum() / reg.ru_t.sum() * 100, 1),
           "inceneritori_n": int(inc.size().sum()), "discariche_n": int(reg.discariche_n.sum()),
           "incenerito_su_ru_prodotti_pct": round(imp[imp.sezione == "Incenerimento"].tot_ru_t.sum() / reg.ru_t.sum() * 100, 1)}
    reg = pd.concat([reg.sort_values("rd_pct_2024"), pd.DataFrame([tot])], ignore_index=True)
    salva(reg.rename(columns={"Regione": "regione"}), "03e_rifiuti_regioni",
          "ISPRA, Catasto nazionale rifiuti: file comunali 2024 e 2019, costi comunali 2024, elenco impianti 2024",
          URL_RU.format(2024),
          "RD = raccolta differenziata (metodo ISPRA); costo = costo totale del servizio di igiene urbana per abitante "
          "(CTOT, base del piano economico finanziario e della TARI), media ponderata sul campione ISPRA; discarica e "
          "incenerimento contati dove si trova l'impianto e comprensivi dei rifiuti da trattamento dei RU (anche di "
          "altre regioni): il rapporto con i RU prodotti è un indicatore di dipendenza, non una quota esatta", area=AREA)

    prov = c24.groupby(["Regione", "Provincia"]).agg(popolazione=("pop", "sum"), ru_t=("Totale RU (t)", "sum"),
                                                     rd_t=("Totale RD (t)", "sum")).reset_index()
    prov["rd_pct_2024"] = (prov.rd_t / prov.ru_t * 100).round(1)
    prov = prov.sort_values("rd_pct_2024").reset_index(drop=True)
    salva(prov, "03e_rifiuti_province", "ISPRA, Catasto nazionale rifiuti, file comunale 2024", URL_RU.format(2024),
          "raccolta differenziata per provincia (province sarde nella delimitazione in vigore fino al 2024)", area=AREA)

    cap = c24[["IstatComune", "Regione", "Provincia", "Comune", "pop", "rd_pct"]].copy()
    cap = cap[cap["pop"] >= 50000].sort_values("rd_pct").reset_index(drop=True)
    salva(cap.rename(columns={"pop": "popolazione", "rd_pct": "rd_pct_2024"}), "03e_rifiuti_comuni_grandi",
          "ISPRA, Catasto nazionale rifiuti, file comunale 2024", URL_RU.format(2024),
          "comuni con almeno 50.000 abitanti, raccolta differenziata 2024", area=AREA)

    w = eurostat("env_wasmun", since="2019", unit="KG_HAB", wst_oper=["GEN", "DSP_L_OTH", "RCY", "DSP_I", "RCV_E"])
    w = w[w.geo.isin(list(EU27) + ["EU27_2020"])]
    ult = w[w.wst_oper == "DSP_L_OTH"].groupby("geo").time.max()
    w = w[w.time == w.geo.map(ult)]
    pw = w.pivot_table(index=["geo", "time"], columns="wst_oper", values="valore").reset_index()
    pw["discarica_pct"] = (pw.DSP_L_OTH / pw.GEN * 100).round(1)
    pw["riciclo_pct"] = (pw.RCY / pw.GEN * 100).round(1)
    pw = pw.sort_values("discarica_pct", ascending=False).reset_index(drop=True)
    salva(pw, "03e_rifiuti_ue", "Eurostat env_wasmun", ES.format("env_wasmun"),
          "rifiuti urbani per abitante e trattamento, ultimo anno disponibile per paese; discarica e riciclo in % dei "
          "rifiuti prodotti (obiettivo UE 2035: discarica sotto il 10%, riciclo 65%)", area=AREA)
    return {"reg": reg, "prov": prov, "ue": pw, "comuni_sotto": sotto}


# --- 4. Acque reflue ------------------------------------------------------------------------------------------

def acque() -> pd.DataFrame:
    d = eurostat("sdg_06_20", since="2010", ww_tp="WWT_GE2", unit="PC")
    d = d[d.geo.isin(list(EU27) + ["EU27_2020"])]
    ult = d.groupby("geo").time.max()
    t = d[d.time == d.geo.map(ult)][["geo", "time", "valore", "flag"]].sort_values("valore").reset_index(drop=True)
    salva(t.rename(columns={"valore": "pop_trattamento_secondario_pct"}), "03e_depurazione_ue", "Eurostat sdg_06_20",
          ES.format("sdg_06_20"), "popolazione allacciata ad almeno un trattamento secondario delle acque reflue, "
          "ultimo anno per paese (l'Italia trasmette il dato con cadenza irregolare)", area=AREA)
    return t


# --- 5. Verde urbano e rumore ----------------------------------------------------------------------------------

def verde_rumore(anag: pd.DataFrame) -> dict:
    a = anag.set_index("pro_com")
    v = istat_cache("609_1_DF_DCCV_URBANENV_19", "verde_capoluoghi", since="2019")
    v["TIME_PERIOD"] = v.TIME_PERIOD.astype(int)
    vc = v[v.REF_AREA.str.fullmatch(r"\d{6}")].pivot_table(index="REF_AREA", columns=["DATA_TYPE", "TIME_PERIOD"],
                                                          values="OBS_VALUE")
    anno = int(v.TIME_PERIOD.max())
    t = pd.DataFrame({"codice": vc.index})
    t["comune"] = t.codice.map(a.Comune).str.title()
    t["regione"] = t.codice.map(a.Regione)
    t["ripartizione"] = t.regione.map(ripartizione)
    t["popolazione_2024"] = t.codice.map(a["pop"])
    t[f"verde_m2_ab_{anno}"] = vc[("AVURSQM", anno)].values
    t[f"verde_fruibile_m2_ab_{anno}"] = vc[("AVUSURSQM", anno)].values if ("AVUSURSQM", anno) in vc.columns else None
    t = t.sort_values(f"verde_fruibile_m2_ab_{anno}").reset_index(drop=True)
    url_v = ISTAT_WS.format("609_1_DF_DCCV_URBANENV_19", "ALL")
    salva(t, "03e_verde_capoluoghi", "ISTAT, Dati ambientali nelle città, flusso 609_1_DF_DCCV_URBANENV_19", url_v,
          f"m² di verde urbano per abitante ({anno}), totale e fruibile (parchi, giardini, aree gioco, verde attrezzato); "
          "il verde totale comprende aree naturali protette e boschi urbani, che gonfiano il dato di alcuni comuni",
          area=AREA)

    n = istat_cache("609_1_DF_DCCV_URBANENV_16", "rumore_capoluoghi", since="2019")
    n["TIME_PERIOD"] = n.TIME_PERIOD.astype(int)
    agg = n[~n.REF_AREA.str.fullmatch(r"\d{6}")].pivot_table(index=["REF_AREA"], columns=["DATA_TYPE", "TIME_PERIOD"],
                                                              values="OBS_VALUE")
    ultimo_n = int(n.TIME_PERIOD.max())
    rn = pd.DataFrame({"aggregato": agg.index,
                       f"controlli_ogni_10000_ab_{ultimo_n}": agg.get(("NOISEC10000", ultimo_n)),
                       f"esposti_ogni_10000_ab_{ultimo_n}": agg.get(("COMPCNP10000", ultimo_n)),
                       f"controlli_oltre_limite_pct_{ultimo_n}": agg.get(("EXNLP", ultimo_n))}).round(1) \
        .reset_index(drop=True)
    salva(rn, "03e_rumore_capoluoghi_aggregati", "ISTAT, Dati ambientali nelle città, flusso 609_1_DF_DCCV_URBANENV_16",
          ISTAT_WS.format("609_1_DF_DCCV_URBANENV_16", "ALL"),
          "aggregati ISTAT (codici ITTER107: IT, ripartizioni, capoluoghi metropolitani IT_C_M e di provincia IT_C_P); "
          "esposti = esposti dei cittadini per rumore; controlli oltre limite = % dei controlli con superamento",
          area=AREA)

    s = eurostat("sdg_11_20", since="2015", hhcomp="TOTAL", rskpovth=["TOTAL", "A_60", "B_60"], unit="PC")
    s = s[s.geo.isin(["IT", "EU27_2020", "DE", "FR", "ES", "PL", "NL"])]
    s = s.pivot_table(index=["geo", "rskpovth"], columns="time", values="valore").reset_index()
    salva(s, "03e_rumore_percepito_ue", "Eurostat sdg_11_20 (EU-SILC)", ES.format("sdg_11_20"),
          "% di persone in famiglie che dichiarano rumore dai vicini o dalla strada; B_60 = reddito sotto il 60% "
          "della mediana (a rischio di povertà), A_60 = sopra", area=AREA)
    return {"verde": t, "anno": anno, "rumore": rn}


# --- 6. Consumo di suolo -----------------------------------------------------------------------------------------

def suolo() -> dict:
    p = scarica(URL_SUOLO, "03e_ispra_consumo_suolo_2026.xlsx")
    r = pd.read_excel(p, "Regioni_2006_2025")
    c = pd.read_excel(p, "Comuni_2006_2025")
    keep = ["Incremento netto 2024-2025 [ettari]", "Incremento netto 2023-2024 [ettari]", "Ripristino 2024-2025 [ettari]",
            "Suolo consumato 2025 [ettari]", "Suolo consumato 2025 [%]"]
    netti = [x for x in r.columns if x.startswith("Incremento netto")]
    r["incremento_netto_2006_2025_ha"] = r[netti].sum(axis=1).round(0)
    reg = r[["Nome_Regione"] + keep + ["incremento_netto_2006_2025_ha"]].copy()
    reg.columns = ["regione", "netto_2024_2025_ha", "netto_2023_2024_ha", "ripristino_2024_2025_ha",
                   "suolo_consumato_2025_ha", "suolo_consumato_2025_pct", "netto_2006_2025_ha"]
    reg["suolo_consumato_2025_pct"] = reg.suolo_consumato_2025_pct.round(2)
    reg = reg.sort_values("suolo_consumato_2025_pct", ascending=False).reset_index(drop=True)
    salva(reg, "03e_suolo_regioni", "ISPRA-SNPA, Consumo di suolo, ecosistemi urbani e stato del territorio, ed. 2026",
          URL_SUOLO, "ettari; netto = nuovo suolo consumato meno aree ripristinate; % = superficie artificiale sul "
          "totale regionale", area=AREA)
    c["netto_2024_2025_ha"] = c["Incremento netto 2024-2025 [ettari]"]
    c["netto_2006_2025_ha"] = c[[x for x in c.columns if x.startswith("Incremento netto")]].sum(axis=1)
    com = c[["PRO_COM", "Nome_Comune", "Nome_Provincia", "Nome_Regione", "netto_2024_2025_ha", "netto_2006_2025_ha",
             "Suolo consumato 2025 [%]"]].rename(columns={"Suolo consumato 2025 [%]": "suolo_consumato_2025_pct"})
    top = com.nlargest(30, "netto_2024_2025_ha").reset_index(drop=True)
    salva(top, "03e_suolo_comuni_top30", "ISPRA-SNPA, Consumo di suolo, ed. 2026", URL_SUOLO,
          "i 30 comuni con il maggiore consumo di suolo netto nel 2024-2025 (ettari)", area=AREA)
    quote = pd.DataFrame([{"comuni": len(com), "comuni_oltre_50pct_consumato": int((com.suolo_consumato_2025_pct > 50).sum()),
                           "comuni_oltre_30pct": int((com.suolo_consumato_2025_pct > 30).sum()),
                           "comuni_con_consumo_netto_positivo_2024_2025": int((com.netto_2024_2025_ha > 0).sum()),
                           "comuni_con_saldo_negativo_2024_2025": int((com.netto_2024_2025_ha < 0).sum())}])
    salva(quote, "03e_suolo_comuni_soglie", "Elaborazione GovernAI su ISPRA-SNPA, Consumo di suolo, ed. 2026",
          URL_SUOLO, "conteggio dei comuni per soglia di suolo consumato e segno del saldo 2024-2025", area=AREA)
    return {"reg": reg, "top": top, "quote": quote}


# --- 7. Rischio idrogeologico ----------------------------------------------------------------------------------

def idrogeo() -> pd.DataFrame:
    dest = RAW / "03e_idrogeo_regioni.json"
    try:
        dati = [_get(URL_IDROGEO.format(uid), timeout=60).json() for uid in range(1, 21)]
        dest.write_text(json.dumps(dati), encoding="utf-8")
    except Exception as e:  # noqa: BLE001
        if not dest.exists():
            raise
        print(f"attenzione: IdroGEO non raggiungibile ({e.__class__.__name__}), uso {dest.name}")
        dati = json.loads(dest.read_text(encoding="utf-8"))
    righe = []
    for x in dati:
        righe.append({"regione": x["nome"], "popolazione_2021": x["pop_res021"],
                      "pop_alluvione_p2": x["pop_idr_p2"], "pop_alluvione_p2_pct": round(x["popidp2_p"], 1),
                      "pop_alluvione_p3": x["pop_idr_p3"], "pop_frana_p3p4": x["popfr_p3p4"],
                      "pop_frana_p3p4_pct": round(x["popfrp3p4p"], 2),
                      "edifici_alluvione_p2": x["ed_idr_p2"], "imprese_alluvione_p2": x["im_idr_p2"],
                      "beni_culturali_frana_p3p4": x["bbccfrp3p4"],
                      "anziani_quota_pct": round(x["pop_anz_p"], 1)})
    t = pd.DataFrame(righe)
    it = _get("https://idrogeo.isprambiente.it/api/pir/italia", timeout=60).json()
    t = pd.concat([t, pd.DataFrame([{"regione": "Italia", "popolazione_2021": it["pop_res021"],
                                     "pop_alluvione_p2": it["pop_idr_p2"], "pop_alluvione_p2_pct": round(it["popidp2_p"], 1),
                                     "pop_alluvione_p3": it["pop_idr_p3"], "pop_frana_p3p4": it["popfr_p3p4"],
                                     "pop_frana_p3p4_pct": round(it["popfrp3p4p"], 2),
                                     "edifici_alluvione_p2": it["ed_idr_p2"], "imprese_alluvione_p2": it["im_idr_p2"],
                                     "beni_culturali_frana_p3p4": it["bbccfrp3p4"],
                                     "anziani_quota_pct": round(it["pop_anz_p"], 1)}])], ignore_index=True)
    t = t.sort_values("pop_alluvione_p2_pct", ascending=False).reset_index(drop=True)
    salva(t, "03e_rischio_idro_regioni", "ISPRA, IdroGEO (Rapporto dissesto idrogeologico ed. 2024)",
          URL_IDROGEO.format("<uid>"), "residenti (censimento 2021) in aree a pericolosità idraulica media P2 "
          "(alluvioni con tempo di ritorno 100-200 anni) ed elevata P3, e a pericolosità da frana elevata e molto "
          "elevata P3+P4 (PAI)", area=AREA)
    return t


# --- 8. Cifre trascritte -------------------------------------------------------------------------------------------

U_MEF = "https://www.camera.it/temiap/2025/11/18/OCD177-8602.pdf"
U_CURIA = "https://curia.europa.eu/jcms/upload/docs/application/pdf/2025-03/cp250040it.pdf"
U_SNPA = "https://www.isprambiente.gov.it/it/news/qualita-dell2019aria-in-italia-valori-stabili-nel-2025"
U_CAM = "https://temi.camera.it/leg19/temi/aria.html"
U_SIN = ("https://indicatoriambientali.isprambiente.it/sites/default/files/pdf/Ambiente%20in%20Italia%202024/"
         "23%20Siti%20contaminati.pdf")
U_SENT = ("https://epiprev.it/pubblicazioni/sentieri-studio-epidemiologico-nazionale-dei-territori-e-degli-"
          "insediamenti-esposti-a-rischio-da-inquinamento-sesto-rapporto")
U_ISTAT_ACQ = "https://www.istat.it/wp-content/uploads/2025/03/Report-Statistiche-sullacqua_Anni-2020-2024.pdf"
U_ANAC = "https://www.ilpost.it/2025/07/07/anac-depuratori-ritardi-fondi/"
U_CEDU = "https://internazionale.camera.it/sites/internazionale/files/osservatorio_cedu/sentenze/CANNAVACCIUOLOANDOTHERS.pdf"
U_EIR = "https://op.europa.eu/webpub/env/eir-country-reports-summaries/en/italy.html"

CIFRE = [
    # Sanzioni UE pagate (MEF-RGS, relazione semestrale, dati al 31/12/2024)
    ("Sanzioni UE pagate, discariche abusive (C-196/13, proc. 2003/2077), totale al 31/12/2024", 270.09, "mln €",
     "MEF-RGS, Relazione semestrale contenzioso Italia-UE, II sem. 2024, pp. 22-23", U_MEF),
    ("Discariche abusive: ultima penalità semestrale pagata (18ª)", 2.0, "mln €", "MEF-RGS, II sem. 2024", U_MEF),
    ("Sanzioni UE pagate, rifiuti in Campania (C-653/13, proc. 2007/2195), totale al 31/12/2024", 325.76, "mln €",
     "MEF-RGS, II sem. 2024, p. 21", U_MEF),
    ("Rifiuti in Campania: ultima penalità semestrale pagata (15ª)", 14.72, "mln €", "MEF-RGS, II sem. 2024", U_MEF),
    ("Sanzioni UE pagate, acque reflue (C-251/17, proc. 2004/2034), totale al 31/12/2024", 210.55, "mln €",
     "MEF-RGS, II sem. 2024, pp. 21-22", U_MEF),
    ("Acque reflue C-251/17: ultima penalità semestrale pagata (8ª)", 22.56, "mln €", "MEF-RGS, II sem. 2024", U_MEF),
    ("Totale sanzioni UE pagate per discariche, rifiuti Campania e acque reflue al 31/12/2024", 806.4, "mln €",
     "Somma GovernAI delle tre voci precedenti (la Commissione UE indica 'oltre 806 milioni' per l'ambiente)", U_EIR),
    ("Acque reflue C-515/23 (proc. 2009/2034): somma forfettaria", 10.0, "mln €",
     "Corte di giustizia UE, comunicato 40/25 del 27/3/2025", U_CURIA),
    ("Acque reflue C-515/23: penalità per semestre di ritardo (4 agglomerati: Castellammare del Golfo I, Cinisi, "
     "Terrasini in Sicilia; Courmayeur)", 13.6875, "mln €", "Corte di giustizia UE, comunicato 40/25", U_CURIA),
    ("Proc. 2009/2034: penalità giornaliera chiesta dalla Commissione nel 2023", 122760, "€ al giorno",
     "MEF-RGS, II sem. 2024, p. 20", U_MEF),
    ("Discariche 'esistenti' (proc. 2011/2215): ancora aperte secondo la messa in mora ex art. 260", 12, "su 44",
     "MEF-RGS, II sem. 2024, p. 20", U_MEF),
    ("PM10 (proc. 2014/2147, sentenza C-644/18 del 10/11/2020): zone in superamento costante alla messa in mora 2024",
     24, "su 27 zone", "MEF-RGS, II sem. 2024, p. 19", U_MEF),
    ("Agglomerati ancora non conformi alla direttiva acque reflue (dati MASE marzo 2025)", 560, "agglomerati",
     "ANAC, lettera di giugno 2025, riportata da Il Post 7/7/2025 (da riscontrare sulla fonte primaria)", U_ANAC),
    ("Fondi del Commissario unico per la depurazione disponibili (ottobre 2023)", 2.17, "mld €",
     "ANAC via Il Post (da riscontrare)", U_ANAC),
    ("Quota dei fondi del Commissario depurazione impegnata in procedure avviate a dicembre 2024", 30, "%",
     "ANAC via Il Post (da riscontrare)", U_ANAC),
    # Acqua e fognatura (ISTAT)
    ("Residenti non allacciati alla fognatura pubblica (2022)", 6.6, "milioni",
     "ISTAT, Le statistiche dell'Istat sull'acqua 2020-2024, marzo 2025", U_ISTAT_ACQ),
    ("Comuni senza servizio di fognatura (2022)", 41, "comuni (397.000 abitanti; 26 in Sicilia)",
     "ISTAT, statistiche sull'acqua 2020-2024", U_ISTAT_ACQ),
    ("Copertura della fognatura pubblica in Sicilia (2022)", 76.5, "% residenti", "ISTAT, statistiche sull'acqua", U_ISTAT_ACQ),
    ("Copertura della fognatura pubblica nella città metropolitana di Catania (2022)", 35.8, "% residenti",
     "ISTAT, statistiche sull'acqua", U_ISTAT_ACQ),
    ("Impianti di depurazione in esercizio (2022)", 18118, "impianti (56% Imhoff/primari)",
     "ISTAT, statistiche sull'acqua", U_ISTAT_ACQ),
    ("Gestori della depurazione in economia (comuni) (2022)", 1067, "su 1.277 gestori", "ISTAT, statistiche sull'acqua",
     U_ISTAT_ACQ),
    ("Capoluoghi del Mezzogiorno con razionamento dell'acqua (2023)", 14, "capoluoghi", "ISTAT, statistiche sull'acqua",
     U_ISTAT_ACQ),
    # Qualità dell'aria 2025 (SNPA)
    ("Stazioni che rispettano il limite giornaliero PM10 (50 µg/m³ per non più di 35 giorni), 2025", 92, "%",
     "ISPRA-SNPA, Qualità dell'aria in Italia: valori stabili nel 2025 (aprile 2026)", U_SNPA),
    ("Stazioni che rispettano il limite annuale NO2, 2025", 99, "%", "ISPRA-SNPA, aprile 2026", U_SNPA),
    ("Stazioni che rispettano l'obiettivo a lungo termine per l'ozono, 2025", 9, "%", "ISPRA-SNPA, aprile 2026", U_SNPA),
    ("Riduzione media PM2,5 2025 rispetto alla media 2015-2024", 14, "%", "ISPRA-SNPA, aprile 2026", U_SNPA),
    ("Termine di recepimento della direttiva (UE) 2024/2881 (schema di d.lgs. AG 435)", 2026.1211, "data 11/12/2026",
     "Camera dei deputati, tema Qualità dell'aria (15/9/2026)", U_CAM),
    # Siti contaminati
    ("Siti di interesse nazionale (SIN)", 42, "siti", "ISPRA, Annuario Ambiente in Italia 2024, indicatore SIN", U_SIN),
    ("Superficie terrestre dei SIN", 148594, "ettari (0,49% del territorio)", "ISPRA, indicatore SIN", U_SIN),
    ("Superficie marina dei SIN", 77136, "ettari", "ISPRA, indicatore SIN", U_SIN),
    ("SIN: suoli con iter di bonifica concluso (30/6/2024, 36 SIN, 65% dell'estensione con dati)", 17, "%",
     "ISPRA, indicatore SIN", U_SIN),
    ("SIN: acque sotterranee con iter concluso (30/6/2024)", 6, "%", "ISPRA, indicatore SIN", U_SIN),
    ("SIN: suoli con caratterizzazione completata (30/6/2024)", 59, "%", "ISPRA, indicatore SIN", U_SIN),
    ("SIN: suoli con progetto di bonifica o messa in sicurezza approvato (30/6/2024)", 13, "%", "ISPRA, indicatore SIN",
     U_SIN),
    ("Siti con procedimento di bonifica regionale registrati (2023)", 38556, "siti, di cui 22.191 conclusi",
     "ISPRA, indicatore siti regionali", U_SIN),
    ("Siti regionali contaminati accertati con procedimento in corso (2023)", 3974, "siti", "ISPRA", U_SIN),
    ("SENTIERI: siti studiati (sesto rapporto)", 46, "siti", "ISS, SENTIERI 6° rapporto, E&P 2023;47(1-2) suppl. 1", U_SENT),
    ("SENTIERI: eccesso di mortalità nei 46 siti, 2013-2017", 2.6, "% (circa 1.668 decessi l'anno)",
     "ISS, SENTIERI 6° rapporto", U_SENT),
    ("SENTIERI: quota dell'eccesso dovuta a tumori maligni", 56, "%", "ISS, SENTIERI 6° rapporto", U_SENT),
    ("SENTIERI: eccesso di ricoveri per cause naturali, 2014-2018", 3, "%", "ISS, SENTIERI 6° rapporto", U_SENT),
    ("SENTIERI: aree con eccesso di ricoveri tra 0 e 19 anni", 43, "% delle aree", "ISS, SENTIERI 6° rapporto", U_SENT),
    ("SENTIERI: popolazione residente nei siti studiati", 10.4, "% della popolazione italiana (circa 6 milioni)",
     "sintesi di stampa del 6° rapporto (da riscontrare sul volume)", U_SENT),
    ("Terra dei fuochi: comuni nel perimetro (decreti 2013-2015)", 90, "comuni (province di Napoli e Caserta)",
     "Corte EDU, Cannavacciuolo e altri c. Italia, 30/1/2025", U_CEDU),
    ("Terra dei fuochi: aree contaminate bonificate al 2019 (dato regionale citato dalla Corte EDU)", 3, "%",
     "Corte EDU, Cannavacciuolo e altri c. Italia", U_CEDU),
    ("Terra dei fuochi: termine dato all'Italia per misure generali", 2, "anni dalla sentenza definitiva",
     "Corte EDU, Cannavacciuolo e altri c. Italia", U_CEDU),
    ("Fabbisogno di investimenti ambientali non coperto (Italia)", 8.29, "mld €/anno (0,43% del PIL)",
     "Commissione europea, Environmental Implementation Review 2025", U_EIR),
]


def cifre() -> pd.DataFrame:
    t = pd.DataFrame(CIFRE, columns=["voce", "valore", "unita", "fonte", "url"])
    salva(t, "03e_cifre_trascritte", "PDF e pagine ufficiali (MEF-RGS, Corte di giustizia UE, ISPRA-SNPA, ISTAT, ISS, "
          "Corte EDU, Commissione europea)", U_MEF, "TRASCRITTE a mano; ogni riga ha fonte e URL; le voci 'da "
          "riscontrare' vengono da fonti secondarie", area=AREA)
    return t


def main() -> int:
    pd.set_option("display.width", 230)
    pd.set_option("display.max_columns", 30)
    anag = ru_comunale(2024)
    a = aria(anag)
    print(a["soglie"].to_string(index=False))
    print(a["cap"][["comune", "regione", "pm25_max_2024", "pm10_max_2024", "no2_max_2024", "giorni_pm10_oltre_50_2024"]]
          .head(15).to_string(index=False))
    print(a["tend"].to_string(index=False))
    s = salute_aria()
    print(s["morti"].head(10).to_string(index=False))
    print(s["fonti"].to_string(index=False))
    r = rifiuti()
    print(r["reg"][["regione" if "regione" in r["reg"] else "Regione", "rd_pct_2019", "rd_pct_2024", "ru_kg_ab_2024",
                    "comuni_sotto_65", "abitanti_comuni_sotto_65_mln", "costo_servizio_euro_ab_2024",
                    "discarica_su_ru_prodotti_pct", "incenerito_su_ru_prodotti_pct", "inceneritori_n"]].to_string(index=False))
    print(r["prov"].head(12).to_string(index=False))
    print(r["ue"][["geo", "time", "GEN", "discarica_pct", "riciclo_pct"]].to_string(index=False))
    print(acque().to_string(index=False))
    v = verde_rumore(anag)
    print(v["verde"].head(10).to_string(index=False)); print(v["verde"].tail(5).to_string(index=False))
    print(v["rumore"].to_string(index=False))
    so = suolo()
    print(so["reg"].to_string(index=False)); print(so["top"].head(10).to_string(index=False)); print(so["quote"].to_string())
    print(idrogeo().to_string(index=False))
    print(cifre()[["voce", "valore", "unita"]].to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
