"""Area 04 (trasporti): quanto conta dove abiti per muoversi.

Il programma copre già il Fondo TPL, l'abbonamento unico e la tariffa sociale (04-P3), le aree interne (04-P6), il
post-PNRR (04-P1), la valutazione delle grandi opere (04-P4), le merci (04-P7/P8/P9) e il bonus clima per chi non ha
trasporto pubblico (03-P1). Qui si misura solo ciò che cambia con il luogo, in sette blocchi:
1. Offerta e flotte del trasporto pubblico locale nei 112 Comuni capoluogo (ISTAT, Dati ambientali nelle città,
   flusso SDMX 609_1_DF_DCCV_URBANENV_13, 2019-2024): posti-km per abitante, autobus, quota Euro 6 ed elettrici.
2. Fondo nazionale TPL 2025 per Regione e per abitante (decreto MIT-MEF n. 337 del 17/12/2025, tabelle 3 e 7, LETTE
   dal PDF con pdfplumber) e confronto tra quota storica e quota a costi standard.
3. Treni regionali: età media e quota di treni con più di 15 anni per Regione (Legambiente, Pendolaria 2025, tabella a
   p. 36, LETTA dal PDF) e rete ferroviaria RFI per Regione (Eurostat tran_r_net: elettrificata, a doppio binario).
4. Auto: tasso di motorizzazione per provincia (ISTAT 41_288 su dati PRA-ACI, popolazione ISTAT 22_289), per regione
   NUTS2 rispetto alle regioni UE (Eurostat tran_r_vehst) ed età del parco (Eurostat road_eqs_carage).
5. Sicurezza stradale: morti per milione di abitanti per regione NUTS2 rispetto alle regioni UE (Eurostat
   tran_r_acci), confronto nazionale (tran_sf_roadus) e indice di mortalità per provincia (ISTAT-ACI, flusso 41_287).
6. Come ci si muove: ripartizione modale dei passeggeri (Eurostat tran_hv_psmod) e indicatori Urban Audit delle città
   (Eurostat urb_ctran: tempo medio verso il lavoro, quota auto, costo dell'abbonamento mensile).
7. Cifre trascritte (04e_cifre_trascritte): Pendolaria, ISTAT, AGCM (prezzi dei voli per le isole), Corte dei conti
   (PNRR Missione 3), mappa aree interne 2020; per ognuna fonte e URL.

Il pendolarismo fuori regione è già nella serie 02e_pendolari_regioni (nota benchmark/lavoro_territori.md).

Esecuzione: PYTHONIOENCODING=utf-8 python 04e_trasporti_territori.py   (dalla cartella dati/script)
Scrive dati/serie/04e_*.csv e il registro _registro_04e.csv. I file scaricati sono in dati/raw/04e_*.
Il servizio ISTAT è lento e a volte irraggiungibile: se il download fallisce si usa la copia in dati/raw.
"""
from __future__ import annotations

import json
import re
import sys

import pandas as pd
import pdfplumber

from fonti import RAW, _get, eurostat, istat, salva, scarica

AREA = "04e"
ES = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
ISTAT_WS = "https://esploradati.istat.it/SDMXWS/rest/data/IT1,{},1.0/{}"
URL_CL = "https://esploradati.istat.it/SDMXWS/rest/codelist/IT1/CL_ITTER107"
URL_DM337 = ("https://mit.gov.it/nfsmitgov/files/media/normativa/2026-07/"
             "m_inf.A866FAA.REG_DECRETI_R_.0000337.17-12-2025.pdf")
URL_PEND = "https://www.legambiente.it/wp-content/uploads/2025/12/Rapporto-Pendolaria-20esima-edizione-1.pdf"
URL_AMB = "https://www.istat.it/wp-content/uploads/2026/09/Report_Ambiente-urbano_Anno-2024.pdf"
URL_PARCO = ("https://www.istat.it/wp-content/uploads/2026/02/"
             "Statistica-Today_Indicatori-del-parco-veicolare_Anno-2024.pdf")
URL_INC = "https://www.istat.it/wp-content/uploads/2025/10/CS_Incidenti-stradali_provinciali_Anno-2024.pdf"
URL_AGCM = "https://www.agcm.it/dotcmsdoc/bollettini/2026/1-26_all2.pdf"
URL_CDC = ("https://documenti.camera.it/_dati/leg19/lavori/documentiparlamentari/indiceetesti/013bis/007_RS/"
           "INTERO_COM.pdf")
URL_AI = "https://www.istat.it/it/files/2022/07/FOCUS-AREE-INTERNE-2021.pdf"
URL_NUVAP = "https://politichecoesione.governo.it/media/2831/20220214-mappa-ai-2020-nota-tecnica-nuvap_rev.pdf"

REGIONI = {  # NUTS 2021 (Eurostat)
    "ITC1": "Piemonte", "ITC2": "Valle d'Aosta", "ITC3": "Liguria", "ITC4": "Lombardia", "ITH1": "Bolzano",
    "ITH2": "Trento", "ITH3": "Veneto", "ITH4": "Friuli-Venezia Giulia", "ITH5": "Emilia-Romagna", "ITI1": "Toscana",
    "ITI2": "Umbria", "ITI3": "Marche", "ITI4": "Lazio", "ITF1": "Abruzzo", "ITF2": "Molise", "ITF3": "Campania",
    "ITF4": "Puglia", "ITF5": "Basilicata", "ITF6": "Calabria", "ITG1": "Sicilia", "ITG2": "Sardegna"}
GEO = {v: k for k, v in REGIONI.items()}
MEZZOGIORNO = {"Abruzzo", "Molise", "Campania", "Puglia", "Basilicata", "Calabria", "Sicilia", "Sardegna"}
# Regione dalla codifica ISTAT (NUTS 2006 più i codici ISTAT delle province nuove)
REG06 = {"ITC1": "Piemonte", "ITC2": "Valle d'Aosta", "ITC3": "Liguria", "ITC4": "Lombardia", "ITD1": "Bolzano",
         "ITD2": "Trento", "ITD3": "Veneto", "ITD4": "Friuli-Venezia Giulia", "ITD5": "Emilia-Romagna",
         "ITE1": "Toscana", "ITE2": "Umbria", "ITE3": "Marche", "ITE4": "Lazio", "ITF1": "Abruzzo", "ITF2": "Molise",
         "ITF3": "Campania", "ITF4": "Puglia", "ITF5": "Basilicata", "ITF6": "Calabria", "ITG1": "Sicilia",
         "ITG2": "Sardegna", "IT108": "Lombardia", "IT109": "Marche", "IT110": "Puglia", "IT111": "Sardegna"}
EU27 = ("AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU",
        "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK")


def reg_istat(cod: str) -> str:
    if not isinstance(cod, str):
        return ""
    return REG06.get(cod) or REG06.get(cod[:4], "")


def ripartizione(reg: str) -> str:
    return "Mezzogiorno" if reg in MEZZOGIORNO else ("" if not reg else "Centro-Nord")


def istat_cache(flusso: str, chiave: str, nome: str, since: str | None = None) -> pd.DataFrame:
    """Scarica un flusso ISTAT e lo salva in dati/raw; se il servizio non risponde usa la copia salvata."""
    dest = RAW / f"04e_istat_{nome}.csv"
    try:
        d = istat(flusso, chiave, since=since, timeout=(30, 900))  # type: ignore[arg-type]
        RAW.mkdir(parents=True, exist_ok=True)
        d.to_csv(dest, index=False)
    except Exception as e:  # noqa: BLE001 - servizio ISTAT instabile
        if not dest.exists():
            raise
        print(f"attenzione: ISTAT {flusso} non raggiungibile ({e.__class__.__name__}), uso {dest.name}")
        d = pd.read_csv(dest, dtype={"REF_AREA": str})
    d["REF_AREA"] = d.REF_AREA.astype(str)
    return d


def territori() -> tuple[dict, dict]:
    """Nomi e codice padre (provincia) dei territori ISTAT (codelist CL_ITTER107), con copia in dati/raw."""
    dest = RAW / "04e_istat_cl_itter107.json"
    try:
        txt = _get(URL_CL, timeout=(30, 600), headers={"Accept": "application/vnd.sdmx.structure+json;version=1.0"}).text
        dest.write_text(txt, encoding="utf-8")
    except Exception as e:  # noqa: BLE001
        if not dest.exists():
            raise
        print(f"attenzione: codelist ISTAT non raggiungibile ({e.__class__.__name__}), uso {dest.name}")
        txt = dest.read_text(encoding="utf-8")
    codes = json.loads(txt)["data"]["codelists"][0]["codes"]
    nomi = {c["id"]: (c.get("names", {}).get("it") or c.get("name")) for c in codes}
    padre = {c["id"]: c.get("parent") for c in codes}
    return nomi, padre


def pdf_testo(url: str, nome: str) -> list[str]:
    pdf = pdfplumber.open(scarica(url, nome))
    return [p.extract_text() or "" for p in pdf.pages]


def num_it(s: str) -> float:
    return float(s.replace(".", "").replace(",", "."))


def popolazione_regioni(anno: int = 2025) -> pd.Series:
    p = eurostat("demo_r_d2jan", since=str(anno), sex="T", age="TOTAL", unit="NR")
    p = p[(p.time.astype(int) == anno) & p.geo.isin(list(REGIONI) + ["IT"])]
    return p.set_index("geo").valore


# --- 1. Offerta di TPL nei capoluoghi ---------------------------------------------------------------------------

def tpl_capoluoghi(nomi: dict, padre: dict) -> dict:
    d = istat_cache("609_1_DF_DCCV_URBANENV_13", "", "tpl_capoluoghi", since="2019")
    d = d[d.TIME_PERIOD.isin([2019, 2022, 2024])]
    pv = d.pivot_table(index="REF_AREA", columns=["DATA_TYPE", "TIME_PERIOD"], values="OBS_VALUE")
    com = pv[pv.index.str.fullmatch(r"\d{6}")]

    def col(k, a):
        return com[(k, a)] if (k, a) in com.columns else pd.Series(index=com.index, dtype=float)

    t = pd.DataFrame({"codice": com.index, "comune": com.index.map(nomi), "provincia": com.index.map(lambda c: nomi.get(padre.get(c), "")),
                      "regione": com.index.map(lambda c: reg_istat(padre.get(c)))})
    t["ripartizione"] = t.regione.map(ripartizione)
    t["posti_km_ab_2019"] = col("TOFTKM", 2019).values
    t["posti_km_ab_2022"] = col("TOFTKM", 2022).values
    t["posti_km_ab_2024"] = col("TOFTKM", 2024).values
    t["posti_km_mln_2024"] = col("TOFTKMMIL", 2024).values
    t["popolazione_2024"] = (t.posti_km_mln_2024 * 1e6 / t.posti_km_ab_2024).round(0)
    t["autobus_ogni_100000_ab_2024"] = col("BUSESINH", 2024).values
    t["quota_bus_euro6_o_elettrici_2024"] = col("E6FULEL100BUS", 2024).values
    t["km_metro_2024"] = col("EXTMETRKM", 2024).values
    t["km_tram_2024"] = col("EXTTRAMKM", 2024).values
    t["var_posti_km_2019_2024_pct"] = ((t.posti_km_ab_2024 / t.posti_km_ab_2019 - 1) * 100).round(1)
    t = t.sort_values("posti_km_ab_2024").reset_index(drop=True)
    url = ISTAT_WS.format("609_1_DF_DCCV_URBANENV_13", "ALL")
    salva(t, "04e_tpl_capoluoghi", "ISTAT, Dati ambientali nelle città, flusso 609_1_DF_DCCV_URBANENV_13", url,
          "posti-km per abitante (offerta complessiva di bus, tram, metro, filobus, funivie, navigazione); popolazione "
          "ricavata come posti-km totali / posti-km per abitante; i co-capoluoghi (Barletta, Andria, Trani, Forlì, "
          "Cesena, Pesaro, Urbino, Massa, Carrara, Carbonia) sono righe separate", area=AREA)

    # Aggregati pubblicati da ISTAT (ripartizioni e tipi di capoluogo)
    agg = pv[~pv.index.str.fullmatch(r"\d{6}")]
    ag = pd.DataFrame({"codice": agg.index, "aggregato": agg.index.map(nomi),
                       "posti_km_ab_2019": agg.get(("TOFTKM", 2019)), "posti_km_ab_2022": agg.get(("TOFTKM", 2022)),
                       "posti_km_ab_2024": agg.get(("TOFTKM", 2024)),
                       "autobus_ogni_100000_ab_2024": agg.get(("BUSESINH", 2024)),
                       "quota_bus_euro6_o_elettrici_2024": agg.get(("E6FULEL100BUS", 2024))}).reset_index(drop=True)
    salva(ag, "04e_tpl_capoluoghi_aggregati", "ISTAT, Dati ambientali nelle città, flusso 609_1_DF_DCCV_URBANENV_13",
          url, "aggregati pubblicati da ISTAT per ripartizione e tipo di capoluogo (metropolitano o di provincia)",
          area=AREA)

    # Per regione: media ponderata con la popolazione dei capoluoghi
    x = t.dropna(subset=["posti_km_mln_2024"])
    rg = x.groupby("regione").agg(capoluoghi=("comune", "count"), posti_km_mln=("posti_km_mln_2024", "sum"),
                                  popolazione=("popolazione_2024", "sum"),
                                  minimo=("posti_km_ab_2024", "min"), massimo=("posti_km_ab_2024", "max"))
    rg["posti_km_ab_2024"] = (rg.posti_km_mln * 1e6 / rg.popolazione).round(0)
    rg = rg.sort_values("posti_km_ab_2024").reset_index()
    salva(rg, "04e_tpl_capoluoghi_regioni", "Elaborazione GovernAI su ISTAT, Dati ambientali nelle città", url,
          "media dei capoluoghi della regione ponderata con la popolazione; NON rappresenta i comuni non capoluogo",
          area=AREA)

    # Soglie
    righe = []
    it = float(agg.loc["IT", ("TOFTKM", 2024)]) if "IT" in agg.index else None
    for s in (1000, 1500, 2000, 2340):
        y = x[x.posti_km_ab_2024 < s]
        righe.append({"soglia": f"capoluoghi con meno di {s} posti-km per abitante (2024)", "capoluoghi": len(y),
                      "di_cui_mezzogiorno": int((y.ripartizione == "Mezzogiorno").sum()),
                      "popolazione": int(y.popolazione_2024.sum()), "comuni": ", ".join(y.comune)})
    salva(pd.DataFrame(righe), "04e_tpl_capoluoghi_soglie", "Elaborazione GovernAI su ISTAT, Dati ambientali nelle città",
          url, f"2.340 = media dei capoluoghi di provincia non metropolitani; media di tutti i capoluoghi {it}", area=AREA)
    return {"cap": t, "agg": ag, "reg": rg, "soglie": pd.DataFrame(righe)}


# --- 2. Fondo nazionale TPL ---------------------------------------------------------------------------------------

def fondo_tpl() -> pd.DataFrame:
    pagine = pdf_testo(URL_DM337, "04e_mit_riparto_fondo_tpl_337_2025.pdf")
    testo = "\n".join(pagine)
    nomi = {"ABRUZZO": "Abruzzo", "BASILICATA": "Basilicata", "CALABRIA": "Calabria", "CAMPANIA": "Campania",
            "EMILIA ROMAGNA": "Emilia-Romagna", "LAZIO": "Lazio", "LIGURIA": "Liguria", "LOMBARDIA": "Lombardia",
            "MARCHE": "Marche", "MOLISE": "Molise", "PIEMONTE": "Piemonte", "PUGLIA": "Puglia", "TOSCANA": "Toscana",
            "UMBRIA": "Umbria", "VENETO": "Veneto"}
    num = r"(-|[\d.]+,\d+)"
    # Tabella 7: riparto complessivo (storico, costi standard, quota 120 mln, mobilità ridotta, totale)
    t7 = testo[testo.index("TABELLA n. 7"):testo.index("TABELLA n. 8")]
    # Tabella 3: percentuali a costi standard (A) e storiche (B)
    t3 = testo[testo.index("TABELLA n. 3"):testo.index("TABELLA n. 4")]
    righe = []
    for k, reg in nomi.items():
        m = re.search(rf"^{k} {num} {num} {num} {num} {num}$", t7, re.M)
        m3 = re.search(rf"^{k} ([\d,]+)% ([\d,]+)% (-?[\d,]+)%", t3, re.M)
        if not m or not m3:
            raise ValueError(f"riga non trovata nel DM 337/2025: {k}")
        v = [0.0 if g == "-" else num_it(g) for g in m.groups()]
        righe.append({"regione": reg, "quota_storica_euro": v[0], "quota_costi_standard_euro": v[1],
                      "quota_120_mln_euro": v[2], "mobilita_ridotta_euro": v[3], "totale_euro": v[4],
                      "percentuale_costi_standard": num_it(m3.group(1)), "percentuale_storica": num_it(m3.group(2))})
    f = pd.DataFrame(righe)
    assert abs(f.totale_euro.sum() - 5_341_554_000) < 10, f.totale_euro.sum()
    pop = popolazione_regioni(2025)
    f["popolazione_2025"] = f.regione.map(lambda r: pop.get(GEO[r]))
    f["euro_per_abitante"] = (f.totale_euro / f.popolazione_2025).round(1)
    media = f.totale_euro.sum() / f.popolazione_2025.sum()
    f["indice_media_rso"] = (f.euro_per_abitante / media * 100).round(0)
    f["scarto_costi_standard_meno_storica_punti"] = (f.percentuale_costi_standard - f.percentuale_storica).round(2)
    # quanto riceverebbe la Regione se tutto il Fondo fosse ripartito a costi standard (simulazione)
    f["simulazione_tutto_costi_standard_euro"] = (f.percentuale_costi_standard / 100 * f.totale_euro.sum()).round(0)
    f["differenza_simulazione_euro"] = (f.simulazione_tutto_costi_standard_euro - f.totale_euro).round(0)
    f["mezzogiorno"] = f.regione.isin(MEZZOGIORNO)
    f = f.sort_values("euro_per_abitante").reset_index(drop=True)
    salva(f, "04e_fondo_tpl_regioni", "MIT-MEF, decreto n. 337 del 17/12/2025, riparto del Fondo nazionale TPL 2025, "
          "tabelle 3 e 7 (lette dal PDF con pdfplumber); popolazione Eurostat demo_r_d2jan al 1/1/2025", URL_DM337,
          f"solo Regioni a statuto ordinario (Sicilia, Sardegna, Valle d'Aosta, Friuli-Venezia Giulia, Trento e "
          f"Bolzano finanziano il TPL con risorse proprie dello statuto); media RSO {media:.1f} euro per abitante; "
          "la simulazione applica a tutto il Fondo le percentuali a costi standard della tabella 3 (oggi valgono solo "
          "per 347 mln su 5.342)", area=AREA)
    return f


# --- 3. Treni regionali e rete ----------------------------------------------------------------------------------

def treni_regionali() -> dict:
    pagine = pdf_testo(URL_PEND, "04e_pendolaria_2025.pdf")
    p = next(t for t in pagine if "Composizione delle flotte regionali" in t)
    righe = []
    for m in re.finditer(r"^([A-Z][A-Za-z' -]+?) ([\d,]+)\*? (\d+) ([\d,]+)$", p, re.M):
        righe.append({"regione": m.group(1).replace("d'Aosta", "d'Aosta"), "eta_media_anni": num_it(m.group(2)),
                      "treni": int(m.group(3)), "quota_oltre_15_anni_pct": num_it(m.group(4)),
                      "solo_trenitalia": "*" in m.group(0)})
    t = pd.DataFrame(righe)
    assert len(t) == 22, f"Pendolaria: righe lette {len(t)}"
    pop = popolazione_regioni(2025)
    t["geo"] = t.regione.map(lambda r: GEO.get(r, "IT" if r == "Italia" else None))
    t["treni_ogni_100000_ab"] = (t.treni / t.geo.map(pop) * 1e5).round(1)
    t["mezzogiorno"] = t.regione.isin(MEZZOGIORNO)
    t = t.sort_values("eta_media_anni", ascending=False).reset_index(drop=True)
    salva(t.drop(columns="geo"), "04e_treni_regionali_eta", "Legambiente, Rapporto Pendolaria 2025, tabella "
          "«Composizione delle flotte regionali» (p. 36), letta dal PDF con pdfplumber", URL_PEND,
          "fonte di settore, su dati di Regioni e gestori (anno 2024); Sardegna e Sicilia: solo flotta Trenitalia "
          "(ARST in Sardegna 38 anni, Circumetnea 34,1); treni per abitante: elaborazione GovernAI con Eurostat "
          "demo_r_d2jan 2025", area=AREA)

    # Rete RFI per regione (Eurostat)
    n = eurostat("tran_r_net", since="2024", unit="KM", tra_infr=["RL", "RL_ELC", "RL_TGE2"])
    n = n[(n.time.astype(int) == 2024) & n.geo.isin(list(REGIONI) + ["IT"])]
    pv = n.pivot_table(index="geo", columns="tra_infr", values="valore")
    r = pd.DataFrame({"geo": pv.index, "regione": pv.index.map(lambda g: REGIONI.get(g, "Italia")),
                      "km_linee": pv.RL.values, "km_elettrificate": pv.RL_ELC.values, "km_doppio_binario": pv.RL_TGE2.values})
    r["quota_elettrificata_pct"] = (r.km_elettrificate / r.km_linee * 100).round(1)
    r["quota_doppio_binario_pct"] = (r.km_doppio_binario / r.km_linee * 100).round(1)
    r["km_ogni_100000_ab"] = (r.km_linee / r.geo.map(pop) * 1e5).round(1)
    r = r.sort_values("quota_doppio_binario_pct").reset_index(drop=True)
    ue = eurostat("tran_r_net", since="2022", unit="KM", tra_infr=["RL", "RL_ELC", "RL_TGE2"], geo=["EU27_2020", "DE", "FR", "ES"])
    salva(r, "04e_rete_ferroviaria_regioni", "Eurostat, tran_r_net (rete ferroviaria per regione NUTS2, 2024)",
          ES.format("tran_r_net"), "solo rete RFI: esclude le ferrovie regionali in concessione (ARST, FdC, FAL, "
          "Circumetnea, EAV, Cotral...); Trento manca (il dato di Bolzano copre probabilmente il Trentino-Alto Adige)",
          area=AREA)
    if len(ue):
        salva(ue, "04e_rete_ferroviaria_ue", "Eurostat, tran_r_net", ES.format("tran_r_net"), "confronto nazionale",
              area=AREA)
    return {"eta": t, "rete": r}


# --- 4. Auto ----------------------------------------------------------------------------------------------------

def motorizzazione(nomi: dict) -> dict:
    out = {}
    v = istat_cache("41_288_DF_DCIS_VEICOLIPRA_1", "A..VEHICFLEET.1", "veicoli_pra", since="2019")
    v = v[(v.DATA_TYPE == "VEHICFLEET") & (v.VEHICLE_TYPE.astype(str) == "1")]
    try:
        p = istat_cache("22_289", "A..JAN.9.TOTAL.99", "popolazione", since="2019")
        p = p[p.REF_AREA.str.fullmatch(r"IT[C-G]\w{2}|IT1\d\d")]
        pop = p.pivot_table(index="REF_AREA", columns="TIME_PERIOD", values="OBS_VALUE")
    except Exception as e:  # noqa: BLE001
        print(f"attenzione: popolazione provinciale ISTAT non disponibile ({e.__class__.__name__})")
        pop = None
    pv = v.pivot_table(index="REF_AREA", columns="TIME_PERIOD", values="OBS_VALUE")
    prov = pv[pv.index.str.fullmatch(r"IT[C-G]\w{2}|IT1\d\d")]  # province: 5 caratteri (regioni 4, ITTOT escluso)
    t = pd.DataFrame({"codice": prov.index, "provincia": prov.index.map(nomi), "regione": prov.index.map(reg_istat)})
    ult = int(max(c for c in prov.columns if prov[c].notna().sum() > 100))
    t[f"auto_{ult}"] = prov[ult].values
    t["auto_2019"] = prov.get(2019, pd.Series(index=prov.index, dtype=float)).values
    if pop is not None:
        anno_pop = ult + 1 if (ult + 1) in pop.columns else ult  # popolazione al 1° gennaio dell'anno dopo
        t["popolazione"] = t.codice.map(pop[anno_pop])
        t[f"auto_ogni_1000_ab_{ult}"] = (t[f"auto_{ult}"] / t.popolazione * 1000).round(0)
        if 2020 in pop.columns:
            t["auto_ogni_1000_ab_2019"] = (t.auto_2019 / t.codice.map(pop[2020]) * 1000).round(0)
    t["ripartizione"] = t.regione.map(ripartizione)
    t = t.sort_values(t.columns[-2] if pop is not None else f"auto_{ult}").reset_index(drop=True)
    salva(t, "04e_auto_province", "ISTAT, Veicoli iscritti al PRA (dati ACI), flusso 41_288; popolazione ISTAT 22_289",
          ISTAT_WS.format("41_288_DF_DCIS_VEICOLIPRA_1", "A..VEHICFLEET.1"),
          f"autovetture iscritte al PRA al 31/12/{ult} ogni 1.000 residenti al 1/1/{ult + 1}; Aosta, Trento e Bolzano "
          "sono gonfiate dalle immatricolazioni delle società di noleggio (tasse di iscrizione più basse)", area=AREA)
    out["prov"] = t
    out["anno"] = ult

    r = eurostat("tran_r_vehst", since="2019", vehicle="CAR", unit="P_THAB")
    r = r[r.geo.str.len().eq(4) & r.geo.str[:2].isin(EU27)]
    ult_e = int(r[r.geo.str.startswith("IT")].time.astype(int).max())
    x = r[r.time.astype(int) == ult_e].sort_values("valore", ascending=False).reset_index(drop=True)
    x["posizione_ue"] = range(1, len(x) + 1)
    it = x[x.geo.isin(REGIONI)].assign(regione=lambda d: d.geo.map(REGIONI))[["geo", "regione", "valore", "posizione_ue"]]
    it = it.rename(columns={"valore": f"auto_ogni_1000_ab_{ult_e}"})
    salva(it, "04e_auto_regioni_ue", "Eurostat, tran_r_vehst", ES.format("tran_r_vehst"),
          f"posizione tra {len(x)} regioni NUTS2 UE con dato (1 = più auto per abitante); mediana UE "
          f"{x.valore.median():.0f}", area=AREA)
    out["reg_ue"] = it
    out["n_ue"] = len(x)
    out["mediana_ue"] = float(x.valore.median())

    a = eurostat("road_eqs_carage", since="2019", geo=["IT", "EU27_2020", "DE", "FR", "ES"], unit="NR")
    a = a.pivot_table(index=["geo", "time"], columns="age", values="valore").reset_index()
    for c in ["Y_LT2", "Y2-5", "Y5-10", "Y10-20", "Y_GT20"]:
        a[f"quota_{c}"] = (a[c] / a["TOTAL"] * 100).round(1)
    salva(a, "04e_eta_auto_ue", "Eurostat, road_eqs_carage", ES.format("road_eqs_carage"),
          "autovetture per classe di età (anni dalla prima immatricolazione)", area=AREA)
    out["eta"] = a
    return out


# --- 5. Sicurezza stradale ------------------------------------------------------------------------------------

def incidenti(nomi: dict) -> dict:
    a = eurostat("tran_r_acci", since="2019", victim="KIL", unit="P_MHAB")
    a = a[a.geo.str.len().eq(4) & a.geo.str[:2].isin(EU27)]
    a["time"] = a.time.astype(int)
    ult = int(a[a.geo.str.startswith("IT")].time.max())
    x = a[a.time == ult].sort_values("valore", ascending=False).reset_index(drop=True)
    x["posizione_ue"] = range(1, len(x) + 1)
    pv = a[a.geo.isin(REGIONI)].pivot_table(index="geo", columns="time", values="valore")
    r = pd.DataFrame({"geo": pv.index, "regione": pv.index.map(REGIONI), "morti_per_milione_2019": pv[2019].values,
                      f"morti_per_milione_{ult}": pv[ult].values})
    r["var_2019_pct"] = ((r[f"morti_per_milione_{ult}"] / r.morti_per_milione_2019 - 1) * 100).round(0)
    r["posizione_ue"] = r.geo.map(x.set_index("geo").posizione_ue)
    r["mezzogiorno"] = r.regione.isin(MEZZOGIORNO)
    r = r.sort_values(f"morti_per_milione_{ult}", ascending=False).reset_index(drop=True)
    salva(r, "04e_morti_strada_regioni", "Eurostat, tran_r_acci", ES.format("tran_r_acci"),
          f"morti entro 30 giorni per milione di abitanti; posizione tra {len(x)} regioni NUTS2 UE con dato nel {ult} "
          f"(1 = più morti); mediana UE {x.valore.median():.1f}; obiettivo UE: dimezzare i morti 2019 entro il 2030",
          area=AREA)
    n = eurostat("tran_sf_roadus", since="2019", geo=["IT", "EU27_2020", "DE", "FR", "ES"], sex="T", age="TOTAL",
                 pers_cat="TOTAL", unit="P_MHAB")
    salva(n, "04e_morti_strada_ue", "Eurostat, tran_sf_roadus", ES.format("tran_sf_roadus"),
          "morti per milione di abitanti, confronto nazionale", area=AREA)

    p = istat_cache("41_287", "", "indicatori_incidenti", since="2019")
    p = p[(p.DATA_TYPE == "KILLEDINDX")]
    pv2 = p.pivot_table(index="REF_AREA", columns=["ACCIDENT_LOCALIZATON", "TIME_PERIOD"], values="OBS_VALUE")
    pr = pv2[pv2.index.map(lambda c: (len(c) == 5 and c[:3] in ("ITC", "ITD", "ITE", "ITF", "ITG")) or c.startswith("IT1"))]
    anni = sorted({a for _, a in pv2.columns})
    u = max(a for a in anni if pr[(9, a)].notna().sum() > 100)
    t = pd.DataFrame({"codice": pr.index, "provincia": pr.index.map(nomi), "regione": pr.index.map(reg_istat),
                      f"morti_ogni_100_incidenti_{u}": pr[(9, u)].round(2).values,
                      f"strade_urbane_{u}": pr[(1, u)].round(2).values,
                      f"strade_extraurbane_{u}": pr[(2, u)].round(2).values,
                      "morti_ogni_100_incidenti_2019": pr[(9, 2019)].round(2).values if (9, 2019) in pr.columns else None})
    t["ripartizione"] = t.regione.map(ripartizione)
    t = t.sort_values(f"morti_ogni_100_incidenti_{u}", ascending=False).reset_index(drop=True)
    it = float(pv2.loc["IT", (9, u)])
    salva(t, "04e_mortalita_incidenti_province", "ISTAT-ACI, Rilevazione degli incidenti stradali con lesioni, "
          "flusso 41_287 (indicatori)", ISTAT_WS.format("41_287", "ALL"),
          f"indice di mortalità = morti ogni 100 incidenti con lesioni; Italia {it:.2f} nel {u}; misura la gravità "
          "degli incidenti (velocità, strade extraurbane, soccorsi), non il rischio per abitante", area=AREA)
    return {"reg": r, "ult": ult, "mediana_ue": float(x.valore.median()), "n_ue": len(x), "prov": t, "u": u,
            "naz": n}


# --- 6. Come ci si muove ----------------------------------------------------------------------------------------

def modi_e_citta() -> dict:
    m = eurostat("tran_hv_psmod", since="2015", geo=["IT", "EU27_2020", "DE", "FR", "ES", "AT"], unit="PC")
    salva(m, "04e_ripartizione_modale_ue", "Eurostat, tran_hv_psmod", ES.format("tran_hv_psmod"),
          "quota % dei passeggeri-km su terra: auto, autobus e pullman, treni", area=AREA)
    c = eurostat("urb_ctran", since="2015", indic_ur=["TT1019V", "TT1003V", "TT1010V", "TT1080V", "TT1060I", "TT1057I"])
    c = c[c.cities.str[:2].isin(EU27) & c.cities.str.endswith("C")]
    c["time"] = c.time.astype(int)
    ult = c.sort_values("time").groupby(["cities", "indic_ur"]).tail(1)
    pv = ult.pivot_table(index="cities", columns="indic_ur", values="valore")
    anni = ult.pivot_table(index="cities", columns="indic_ur", values="time")
    pv.columns = [f"{k}" for k in pv.columns]
    nomi = {"TT1019V": "minuti_medi_casa_lavoro", "TT1003V": "quota_auto_casa_lavoro_pct",
            "TT1010V": "quota_tpl_casa_lavoro_pct", "TT1080V": "abbonamento_mensile_euro",
            "TT1060I": "morti_strada_ogni_10000_ab", "TT1057I": "auto_ogni_1000_ab"}
    pv = pv.rename(columns=nomi)
    pv["anno_ultimo_dato"] = anni.max(axis=1)
    pv["paese"] = pv.index.str[:2]
    try:
        etichette = _get(c.attrs["url"]).json()["dimension"]["cities"]["category"]["label"]
    except Exception:  # noqa: BLE001
        etichette = {}
    pv.insert(0, "citta", pv.index.map(lambda k: etichette.get(k, k)))
    it = pv[pv.paese == "IT"].dropna(axis=1, how="all").copy()
    med = pv.groupby(pv.paese == "IT").median(numeric_only=True)
    salva(it.reset_index(), "04e_citta_urban_audit_it", "Eurostat, urb_ctran (Urban Audit)", ES.format("urb_ctran"),
          "ultimo anno disponibile per città e indicatore; per le città italiane Eurostat non ha i dati sugli "
          "spostamenti casa-lavoro (tempo, mezzo) né sul costo dell'abbonamento; tassi auto gonfiati dal noleggio "
          "a Aosta, Trento, Bolzano", area=AREA)
    salva(med.reset_index().rename(columns={"paese": "italia"}), "04e_citta_urban_audit_mediane",
          "Elaborazione GovernAI su Eurostat urb_ctran", ES.format("urb_ctran"),
          "mediana delle città con dato: italia=True città italiane, False altre città UE27", area=AREA)
    return {"modale": m, "citta_it": it, "mediane": med}


# --- 7. Cifre trascritte ----------------------------------------------------------------------------------------

CIFRE = [
    # indicatore, valore, unita, anno, fonte, url, nota
    ["Viaggiatori al giorno sui treni regionali", 2538000, "persone", 2024, "Legambiente, Pendolaria 2025, p. 31", URL_PEND,
     "2.471.000 nel 2023; 2.873.000 nel 2019; 2.671.000 nel 2009"],
    ["Treni regionali in servizio", 2605, "treni", 2024, "Legambiente, Pendolaria 2025, p. 34", URL_PEND, "2.790 nel 2023"],
    ["Età media dei treni regionali, Italia", 14.7, "anni", 2024, "Legambiente, Pendolaria 2025, p. 34", URL_PEND,
     "14,8 nel 2023; 18,6 nel 2014; Mezzogiorno 16,6, regioni settentrionali 13,2"],
    ["Età media dei treni regionali, Mezzogiorno", 16.6, "anni", 2024, "Legambiente, Pendolaria 2025, p. 34-35", URL_PEND, ""],
    ["Età media dei treni regionali, regioni settentrionali", 13.2, "anni", 2024, "Legambiente, Pendolaria 2025, p. 35", URL_PEND, ""],
    ["Età media dei treni EAV (Campania)", 23.9, "anni", 2024, "Legambiente, Pendolaria 2025, p. 34", URL_PEND, "Trenitalia Campania 14"],
    ["Età media dei treni ex concessi Cotral (Lazio)", 22, "anni", 2024, "Legambiente, Pendolaria 2025, p. 34", URL_PEND, ""],
    ["Età media dei treni ARST (Sardegna)", 38, "anni", 2024, "Legambiente, Pendolaria 2025, p. 34-36", URL_PEND, "Trenitalia Sardegna 9"],
    ["Età media dei treni Circumetnea (Sicilia)", 34.1, "anni", 2024, "Legambiente, Pendolaria 2025, p. 36", URL_PEND, "Trenitalia Sicilia 11"],
    ["Fondo TPL (trasferimenti statali per TPL e ferrovie regionali)", 5.345, "mld €", 2025, "Legambiente, Pendolaria 2025, p. 29", URL_PEND,
     "circa 6,2 mld nel 2009; -14,8% nominale e circa -35% reale sul 2009; per tornare ai livelli reali del 2009 servirebbero circa 8 mld"],
    ["Stanziamenti regionali per ferrovie regionali, media", 0.59, "% dei bilanci regionali", 2024, "Legambiente, Pendolaria 2025, p. 30",
     URL_PEND, "0,69% nel 2023, 0,34% nel 2020; Valle d'Aosta 1,96%, Abruzzo 1,49%, Lombardia 1,34%; Puglia 0,03%, Sardegna e Marche 0,01%, Umbria e Molise 0"],
    ["Rete metropolitana in Italia", 271.7, "km", 2025, "Legambiente, Pendolaria 2025, p. 16", URL_PEND,
     "Regno Unito 680,4; Germania 657,2; Spagna 620,5; Madrid da sola 296,5"],
    ["Rete tranviaria in Italia", 404.4, "km", 2025, "Legambiente, Pendolaria 2025, p. 16", URL_PEND, "Francia 889,5; Germania 2.044,5"],
    ["Ferrovie suburbane in Italia", 721.9, "km", 2025, "Legambiente, Pendolaria 2025, p. 16", URL_PEND, "Germania 2.041,3; Regno Unito 1.817,3; Spagna 1.442,7"],
    ["Km in treno per abitante, Italia", 911, "km/ab", 2023, "Legambiente, Pendolaria 2025, p. 53 (dati IRG-Rail)", URL_PEND,
     "media europea 962; Svizzera 2.487; Austria 1.597; Francia 1.542; Germania 1.254"],
    ["Offerta di TPL nei capoluoghi, Mezzogiorno", 2240, "posti-km per abitante", 2024, "ISTAT, Ambiente urbano 2024", URL_AMB,
     "Nord 5.979, Centro 5.263; +13,2% nel Mezzogiorno in due anni"],
    ["Domanda di TPL nei capoluoghi, Mezzogiorno", 56.6, "passeggeri per abitante", 2024, "ISTAT, Ambiente urbano 2024", URL_AMB,
     "Nord 237,9; Centro 204,9; Italia 176,4; -8,2% sul 2019"],
    ["Autobus Euro 6 o a emissioni zero nei capoluoghi", 61, "% della flotta", 2024, "ISTAT, Ambiente urbano 2024", URL_AMB, "+29,3 punti dal 2019"],
    ["Bike sharing nei capoluoghi, Mezzogiorno", 5.9, "bici ogni 10.000 ab.", 2024, "ISTAT, Ambiente urbano 2024", URL_AMB, "Nord 39,0; Centro 23,3"],
    ["Auto ogni 1.000 abitanti, Italia", 701, "auto", 2024, "ISTAT, Indicatori del parco veicolare 2024", URL_PARCO,
     "UE27 578; Spagna 544; Francia 579; Germania 590; +4,5% dal 2020"],
    ["Auto ogni 1.000 abitanti nei capoluoghi delle Isole", 723, "auto", 2024, "ISTAT, Indicatori del parco veicolare 2024", URL_PARCO,
     "capoluoghi del Nord-ovest 594; Catania 824, Reggio Calabria 725, Cagliari 709; Venezia 460 (minimo), Frosinone 856 (massimo)"],
    ["Auto con 20 anni e più", 24.3, "% del parco", 2024, "ISTAT, Indicatori del parco veicolare 2024", URL_PARCO, "Spagna 25,6; Germania 10; Francia 12,5"],
    ["Auto a basse emissioni, Mezzogiorno", 13.1, "% del parco", 2024, "ISTAT, Indicatori del parco veicolare 2024", URL_PARCO, "Centro 20,8; Nord 19,6; Italia 17,6"],
    ["Morti in incidenti stradali", 3030, "persone", 2024, "ISTAT-ACI, Incidenti stradali, dati provinciali 2024", URL_INC,
     "-4,5% sul 2019 (obiettivo UE: -50% al 2030); 44 province su 107 con più morti del 2019"],
    ["Indice di mortalità più alto: Sud Sardegna", 59.6, "morti ogni 1.000 incidenti", 2024, "ISTAT-ACI, dati provinciali 2024", URL_INC,
     "Nuoro 51,4; Italia 17,5; 11 province almeno al doppio della media"],
    ["Voli per Sicilia e Sardegna: prezzo medio di una tratta", 70, "€", 2023, "AGCM, indagine conoscitiva IC56, rapporto finale", URL_AGCM,
     "circa l'80% dei passeggeri paga meno di 100 €"],
    ["Voli verso la Sicilia nei giorni prima di Natale: passeggeri che pagano più di 150 € a tratta", 50, "% (più del)", 2023,
     "AGCM, indagine conoscitiva IC56, rapporto finale", URL_AGCM, "spesso oltre 200 €; per la Sardegna (con OSP) 10-15%"],
    ["Voli verso le isole a inizio agosto: passeggeri che pagano più di 150 € a tratta", 30, "% circa", 2023,
     "AGCM, indagine conoscitiva IC56, rapporto finale", URL_AGCM, ""],
    ["Sconto ai residenti in Sicilia sui voli nazionali (aiuto sociale regionale)", 25, "% del biglietto", 2025,
     "AGCM, indagine conoscitiva IC56, rapporto finale", URL_AGCM, "ulteriore 25% per alcune categorie; Comiso in OSP dal 1/11/2025"],
    ["PNRR Missione 3, spesa sostenuta al 28/2/2026", 16.54, "mld €", 2026, "Corte dei conti, Relazione PNRR maggio 2026, tavola 13",
     URL_CDC, "66,3% delle risorse; 11,7 mld ad agosto 2025; 16,4 mld sulla rete ferroviaria (M3C1)"],
    ["AV Salerno-Reggio Calabria: spesa PNRR sulla dotazione al 31/12/2025", 51, "%", 2025, "Corte dei conti, Relazione PNRR maggio 2026, p. 57",
     URL_CDC, "obiettivo 61%; ritardi nella produzione di cantiere; Napoli-Bari e Palermo-Catania hanno raggiunto i loro target"],
    ["PNRR, risorse per le aree interne del Mezzogiorno", 16.9, "mld €", 2026, "Corte dei conti, Relazione PNRR maggio 2026, p. 150",
     URL_CDC, "54% del totale; 2.024 €/ab nel Mezzogiorno, 1.669 nel Nord, 711 nel Centro (tutte le missioni, non solo trasporti)"],
    ["Popolazione nei comuni periferici e ultraperiferici", 5.37, "milioni", 2020, "ISTAT, La geografia delle aree interne nel 2020", URL_AI,
     "periferici 4.653.355 (oltre 40,9 minuti dal polo), ultraperiferici 720.052 (oltre 66,9 minuti); aree interne 13,4 mln (22,7%)"],
    ["Soglia dei comuni ultraperiferici: tempo dal polo più vicino", 66.9, "minuti in auto", 2020, "NUVAP, nota tecnica mappa AI 2020", URL_NUVAP,
     "mediana 27,7; terzo quartile 40,9; tempi stradali nell'ora di punta, ottobre 2019; il polo ha DEA, liceo e istituto tecnico, stazione Silver"],
    ["Capoluoghi classificati come aree interne per mancanza di una stazione almeno Silver", 3, "capoluoghi", 2020,
     "ISTAT, La geografia delle aree interne nel 2020", URL_AI, "Matera, Nuoro, Enna; anche Gela (72.000 ab.) e Altamura"],
]


def trascrizioni() -> pd.DataFrame:
    c = pd.DataFrame(CIFRE, columns=["indicatore", "valore", "unita", "anno", "fonte", "url", "nota"])
    salva(c, "04e_cifre_trascritte", "varie (trascritte a mano dai PDF)", URL_PEND, "vedi colonne fonte e url", area=AREA)
    return c


def main() -> int:
    pd.set_option("display.width", 220)
    pd.set_option("display.max_columns", 30)
    nomi, padre = territori()
    t = tpl_capoluoghi(nomi, padre)
    print(t["reg"].to_string(index=False))
    print(t["soglie"][["soglia", "capoluoghi", "di_cui_mezzogiorno", "popolazione"]].to_string(index=False))
    f = fondo_tpl()
    print(f[["regione", "totale_euro", "euro_per_abitante", "indice_media_rso", "percentuale_storica",
             "percentuale_costi_standard", "differenza_simulazione_euro"]].to_string(index=False))
    tr = treni_regionali()
    print(tr["eta"].to_string(index=False))
    print(tr["rete"].to_string(index=False))
    m = motorizzazione(nomi)
    print(m["prov"].head(10).to_string(index=False)); print(m["prov"].tail(10).to_string(index=False))
    print(m["reg_ue"].to_string(index=False), m["n_ue"], m["mediana_ue"])
    print(m["eta"].to_string(index=False))
    i = incidenti(nomi)
    print(i["reg"].to_string(index=False), i["n_ue"], i["mediana_ue"])
    print(i["naz"][["geo", "time", "valore"]].pivot_table(index="geo", columns="time", values="valore").to_string())
    print(i["prov"].head(12).to_string(index=False)); print(i["prov"].tail(6).to_string(index=False))
    mc = modi_e_citta()
    print(mc["modale"].pivot_table(index=["geo", "vehicle"], columns="time", values="valore").to_string())
    ci = mc["citta_it"].sort_values("morti_strada_ogni_10000_ab", ascending=False)
    print(ci.head(12).to_string()); print(mc["mediane"].to_string())
    trascrizioni()
    return 0


if __name__ == "__main__":
    sys.exit(main())
