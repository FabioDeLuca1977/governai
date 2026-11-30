"""Area 02 (lavoro): quanto conta dove abiti per lavorare, guadagnare, essere controllati e restare sani.

Cinque blocchi, tutti per regione o provincia:
1. Occupazione 20-64 e 55-64, totale e donne: regioni NUTS2 (Eurostat lfst_r_lfe2emprt, 2015-2025, confronto con
   le 240 regioni UE) e province (ISTAT, Rilevazione forze di lavoro, flusso 150_915, 2018-2025).
   Conta quante province e regioni stanno sotto soglie candidate.
2. Salari: retribuzione oraria media dei posti di lavoro dipendente privati per provincia (ISTAT RACLI, flusso
   533_957, 2019 e ultimo anno) e reddito da lavoro dipendente per contribuente per provincia (MEF-DF, open data
   IRPEF comunale, anni d'imposta 2019 e 2024). Variazione reale con l'indice HICP dell'Italia (Eurostat).
3. Vigilanza: ispezioni dell'INL per regione nel 2022-2024, TRASCRITTE dalle tabelle 14-31 e 35 della
   deliberazione della Corte dei conti n. 44/2025/G (estratte con pdfplumber e controllate a mano), rapportate ai
   dipendenti (Eurostat lfst_r_lfe2estat). Dati nazionali 2025 TRASCRITTI dal Rapporto annuale INL 2025.
   L'INL non pubblica il numero di ispettori per regione: non si può calcolare «ispettori ogni 10.000 dipendenti».
4. Infortuni: denunce totali e mortali per regione di accadimento 2021-2025 e definizione amministrativa dei
   mortali 2025, lette dalle tabelle nazionali semestrali INAIL (open data, dati al 30/4/2026, PDF scaricato e
   letto con pdfplumber), rapportate agli occupati (Eurostat lfst_r_lfe2emp).
5. Pendolarismo: occupati che lavorano fuori dalla propria regione (Eurostat lfst_r_lfe2ecomm).

Esecuzione: PYTHONIOENCODING=utf-8 python 02e_lavoro_territori.py   (dalla cartella dati/script)
Scrive dati/serie/02e_*.csv e il registro _registro_02e.csv. I file scaricati sono in dati/raw/02e_*.
Il servizio ISTAT è lento e a volte irraggiungibile: se il download fallisce si usa la copia in dati/raw.
"""
from __future__ import annotations

import io
import re
import sys
import zipfile

import pandas as pd
import pdfplumber

from fonti import RAW, eurostat, istat, salva, scarica

AREA = "02e"
EU27 = ("AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU",
        "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK")
ES = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
ISTAT_WS = "https://esploradati.istat.it/SDMXWS/rest/data/IT1,{},1.0/{}"
URL_MEF = ("https://www1.finanze.gov.it/finanze/analisi_stat/public/v_4_0_0/contenuti/"
           "Redditi_e_principali_variabili_IRPEF_su_base_comunale_CSV_{}.zip")
URL_CDC = "https://www.fpcgil.it/wp-content/uploads/2025/06/delibera_44_2025_ammstato.pdf"
URL_INL = "https://www.ispettorato.gov.it/files/2026/04/Rapporto-annuale-Vigilanza-2025.pdf"
URL_INL_RIEP = "https://www.ispettorato.gov.it/files/2026/04/Riepilogo-dati-vigilanza1gennaio-31dicembre-2025.pdf"
URL_INL_PROG = "https://www.ispettorato.gov.it/files/2025/09/INL-Documento-di-programmazione-vigilanza-2025.pdf"
URL_INAIL = ("https://dati.inail.it/opendata_files/downloads/daticoncadenzasemestraleinfortuni/"
             "Tabelle_nazionali_cadenza_semestrale.pdf")

REGIONI = {  # NUTS 2021 (Eurostat)
    "ITC1": "Piemonte", "ITC2": "Valle d'Aosta", "ITC3": "Liguria", "ITC4": "Lombardia", "ITH1": "Bolzano",
    "ITH2": "Trento", "ITH3": "Veneto", "ITH4": "Friuli-Venezia Giulia", "ITH5": "Emilia-Romagna", "ITI1": "Toscana",
    "ITI2": "Umbria", "ITI3": "Marche", "ITI4": "Lazio", "ITF1": "Abruzzo", "ITF2": "Molise", "ITF3": "Campania",
    "ITF4": "Puglia", "ITF5": "Basilicata", "ITF6": "Calabria", "ITG1": "Sicilia", "ITG2": "Sardegna"}
MEZZOGIORNO = {"Abruzzo", "Molise", "Campania", "Puglia", "Basilicata", "Calabria", "Sicilia", "Sardegna"}

# Province nella codifica che usa ISTAT nei flussi della Rilevazione forze di lavoro e di RACLI (NUTS 2006 più i
# codici ISTAT per Monza, Fermo, Barletta-Andria-Trani e Sud Sardegna; Bolzano e Trento sono ITD1 e ITD2).
PROVINCE = {
    "ITC11": "Torino", "ITC12": "Vercelli", "ITC13": "Biella", "ITC14": "Verbano-Cusio-Ossola", "ITC15": "Novara",
    "ITC16": "Cuneo", "ITC17": "Asti", "ITC18": "Alessandria", "ITC20": "Valle d'Aosta", "ITC31": "Imperia",
    "ITC32": "Savona", "ITC33": "Genova", "ITC34": "La Spezia", "ITC41": "Varese", "ITC42": "Como", "ITC43": "Lecco",
    "ITC44": "Sondrio", "ITC45": "Milano", "ITC46": "Bergamo", "ITC47": "Brescia", "ITC48": "Pavia", "ITC49": "Lodi",
    "ITC4A": "Cremona", "ITC4B": "Mantova", "IT108": "Monza e Brianza", "ITD1": "Bolzano", "ITD2": "Trento",
    "ITD31": "Verona", "ITD32": "Vicenza", "ITD33": "Belluno", "ITD34": "Treviso", "ITD35": "Venezia",
    "ITD36": "Padova", "ITD37": "Rovigo", "ITD41": "Pordenone", "ITD42": "Udine", "ITD43": "Gorizia",
    "ITD44": "Trieste", "ITD51": "Piacenza", "ITD52": "Parma", "ITD53": "Reggio Emilia", "ITD54": "Modena",
    "ITD55": "Bologna", "ITD56": "Ferrara", "ITD57": "Ravenna", "ITD58": "Forlì-Cesena", "ITD59": "Rimini",
    "ITE11": "Massa-Carrara", "ITE12": "Lucca", "ITE13": "Pistoia", "ITE14": "Firenze", "ITE15": "Prato",
    "ITE16": "Livorno", "ITE17": "Pisa", "ITE18": "Arezzo", "ITE19": "Siena", "ITE1A": "Grosseto", "ITE21": "Perugia",
    "ITE22": "Terni", "ITE31": "Pesaro e Urbino", "ITE32": "Ancona", "ITE33": "Macerata", "ITE34": "Ascoli Piceno",
    "IT109": "Fermo", "ITE41": "Viterbo", "ITE42": "Rieti", "ITE43": "Roma", "ITE44": "Latina", "ITE45": "Frosinone",
    "ITF11": "L'Aquila", "ITF12": "Teramo", "ITF13": "Pescara", "ITF14": "Chieti", "ITF21": "Isernia",
    "ITF22": "Campobasso", "ITF31": "Caserta", "ITF32": "Benevento", "ITF33": "Napoli", "ITF34": "Avellino",
    "ITF35": "Salerno", "ITF41": "Foggia", "ITF42": "Bari", "ITF43": "Taranto", "ITF44": "Brindisi", "ITF45": "Lecce",
    "IT110": "Barletta-Andria-Trani", "ITF51": "Potenza", "ITF52": "Matera", "ITF61": "Cosenza", "ITF62": "Crotone",
    "ITF63": "Catanzaro", "ITF64": "Vibo Valentia", "ITF65": "Reggio Calabria", "ITG11": "Trapani",
    "ITG12": "Palermo", "ITG13": "Messina", "ITG14": "Agrigento", "ITG15": "Caltanissetta", "ITG16": "Enna",
    "ITG17": "Catania", "ITG18": "Ragusa", "ITG19": "Siracusa", "ITG25": "Sassari", "ITG26": "Nuoro",
    "ITG27": "Cagliari", "ITG28": "Oristano", "IT111": "Sud Sardegna"}
# Regione della provincia (dalle prime 4 lettere del codice NUTS 2006)
REG06 = {"ITC1": "Piemonte", "ITC2": "Valle d'Aosta", "ITC3": "Liguria", "ITC4": "Lombardia", "ITD1": "Bolzano",
         "ITD2": "Trento", "ITD3": "Veneto", "ITD4": "Friuli-Venezia Giulia", "ITD5": "Emilia-Romagna",
         "ITE1": "Toscana", "ITE2": "Umbria", "ITE3": "Marche", "ITE4": "Lazio", "ITF1": "Abruzzo", "ITF2": "Molise",
         "ITF3": "Campania", "ITF4": "Puglia", "ITF5": "Basilicata", "ITF6": "Calabria", "ITG1": "Sicilia",
         "ITG2": "Sardegna", "IT108": "Lombardia", "IT109": "Marche", "IT110": "Puglia", "IT111": "Sardegna"}


def reg_prov(cod: str) -> str:
    return REG06.get(cod) or REG06.get(cod[:4], "")


def istat_cache(flusso: str, chiave: str, nome: str, since: str | None = None) -> pd.DataFrame:
    """Scarica un flusso ISTAT e lo salva in dati/raw; se il servizio non risponde usa la copia salvata."""
    dest = RAW / f"02e_istat_{nome}.csv"
    try:
        d = istat(flusso, chiave, since=since, timeout=(30, 900))  # type: ignore[arg-type]
        RAW.mkdir(parents=True, exist_ok=True)
        d.to_csv(dest, index=False)
    except Exception as e:  # noqa: BLE001 - servizio ISTAT instabile
        if not dest.exists():
            raise
        print(f"attenzione: ISTAT {flusso} non raggiungibile ({e.__class__.__name__}), uso {dest.name}")
        d = pd.read_csv(dest)
    return d


# --- 1. Occupazione ------------------------------------------------------------------------------------------

def occupazione() -> dict:
    d = eurostat("lfst_r_lfe2emprt", since="2015", sex=["T", "F", "M"], age=["Y20-64", "Y55-64"], unit="PC")
    url = ES.format("lfst_r_lfe2emprt")
    d["time"] = d.time.astype(int)
    ue = d[d.geo.str.len().eq(4) & d.geo.str[:2].isin(EU27)]
    rif = d[d.geo.isin(["EU27_2020", "IT"])]

    def val(df, geo, sex, age, anno):
        x = df[(df.geo == geo) & (df.sex == sex) & (df.age == age) & (df.time == anno)].valore
        return float(x.iloc[0]) if len(x) else None

    righe = []
    for geo, nome in list(REGIONI.items()) + [("IT", "Italia"), ("EU27_2020", "UE27")]:
        src = rif if geo in ("IT", "EU27_2020") else ue
        r = {"codice": geo, "regione": nome}
        for sex, s in [("T", "tot"), ("F", "donne"), ("M", "uomini")]:
            for age, a in [("Y20-64", "20_64"), ("Y55-64", "55_64")]:
                for anno in (2015, 2019, 2025):
                    r[f"{s}_{a}_{anno}"] = val(src, geo, sex, age, anno)
        righe.append(r)
    reg = pd.DataFrame(righe)
    for s in ("tot", "donne"):
        reg[f"{s}_20_64_var_2015_2025"] = (reg[f"{s}_20_64_2025"] - reg[f"{s}_20_64_2015"]).round(1)
        reg[f"{s}_20_64_scarto_ue_2025"] = (reg[f"{s}_20_64_2025"] - val(rif, "EU27_2020", "T" if s == "tot" else "F",
                                                                          "Y20-64", 2025)).round(1)
    reg["divario_genere_20_64_2025"] = (reg.uomini_20_64_2025 - reg.donne_20_64_2025).round(1)
    # posizione tra le regioni UE (1 = la più bassa)
    for sex, s in [("T", "tot"), ("F", "donne")]:
        x = ue[(ue.sex == sex) & (ue.age == "Y20-64") & (ue.time == 2025)].sort_values("valore").reset_index(drop=True)
        pos = {g: i + 1 for i, g in enumerate(x.geo)}
        reg[f"posizione_ue_{s}_20_64_2025"] = reg.codice.map(pos)
    n_ue = int(ue[(ue.sex == "F") & (ue.age == "Y20-64") & (ue.time == 2025)].geo.nunique())
    salva(reg, "02e_occupazione_regioni", "Eurostat, Labour force survey, lfst_r_lfe2emprt", url,
          f"tassi di occupazione %; scarto in punti dalla media UE27; posizione tra {n_ue} regioni NUTS2 UE27 "
          "(1 = tasso più basso)", area=AREA)

    peggiori = ue[(ue.sex == "F") & (ue.age == "Y20-64") & (ue.time == 2025)].nsmallest(20, "valore")
    peggiori = peggiori.assign(regione=peggiori.geo.map(REGIONI).fillna(""))[["geo", "regione", "valore"]]
    salva(peggiori.rename(columns={"valore": "donne_20_64_2025"}), "02e_occupazione_ue_ultime20_donne",
          "Eurostat, lfst_r_lfe2emprt", url, "le 20 regioni NUTS2 UE27 con il tasso di occupazione femminile "
          "20-64 più basso nel 2025", area=AREA)

    # Province (ISTAT RCFL)
    p = istat_cache("150_915", "A..EMP_R.1+2+9.Y20-64+Y55-64+Y15-64.99.TOTAL", "occupazione", since="2015")
    p = p[p.REF_AREA.isin(PROVINCE)]
    pv = p.pivot_table(index="REF_AREA", columns=["SEX", "AGE", "TIME_PERIOD"], values="OBS_VALUE")
    prov = pd.DataFrame({"codice": pv.index, "provincia": pv.index.map(PROVINCE), "regione": pv.index.map(reg_prov)})
    sx = {9: "tot", 2: "donne", 1: "uomini"}
    for (sex, age, anno) in [(9, "Y20-64", 2018), (9, "Y20-64", 2025), (2, "Y20-64", 2018), (2, "Y20-64", 2025),
                             (1, "Y20-64", 2025), (9, "Y55-64", 2025), (2, "Y55-64", 2025)]:
        prov[f"{sx[sex]}_{age[1:].replace('-', '_')}_{anno}"] = pv[(sex, age, anno)].round(1).values
    prov["divario_genere_20_64_2025"] = (prov.uomini_20_64_2025 - prov.donne_20_64_2025).round(1)
    prov = prov.sort_values("donne_20_64_2025").reset_index(drop=True)
    url_p = ISTAT_WS.format("150_915", "A..EMP_R.1+2+9.Y20-64+Y55-64+Y15-64.99.TOTAL")
    salva(prov, "02e_occupazione_province", "ISTAT, Rilevazione sulle forze di lavoro, flusso 150_915", url_p,
          "tassi di occupazione % per provincia; le stime provinciali hanno un errore campionario di 1-3 punti",
          area=AREA)

    # Quante province e regioni sotto soglie candidate
    soglie = [("Occupazione femminile 20-64 sotto il 40%", "donne_20_64_2025", 40),
              ("Occupazione femminile 20-64 sotto il 50%", "donne_20_64_2025", 50),
              ("Occupazione femminile 20-64 sotto il 60% (obiettivo nazionale 02-C2 a 5 anni: 62,5%)",
               "donne_20_64_2025", 60),
              ("Occupazione 20-64 sotto il 60%", "tot_20_64_2025", 60),
              ("Occupazione 20-64 sotto il 70%", "tot_20_64_2025", 70),
              ("Occupazione 20-64 sotto il 73,2% (obiettivo nazionale UE 2030 dell'Italia)", "tot_20_64_2025", 73.2),
              ("Occupazione 55-64 sotto il 50%", "tot_55_64_2025", 50),
              ("Occupazione femminile 55-64 sotto il 40%", "donne_55_64_2025", 40),
              ("Divario di genere 20-64 oltre 20 punti", "divario_genere_20_64_2025", -20)]
    righe = []
    for nome, col, s in soglie:
        def sotto(df):
            return df[col] > -s if s < 0 else df[col] < s
        pr = prov[sotto(prov)]
        rg = reg[reg.codice.isin(REGIONI)]
        rg = rg[sotto(rg)]
        righe.append({"soglia": nome, "province_su_107": len(pr),
                      "di_cui_mezzogiorno": int(pr.regione.isin(MEZZOGIORNO).sum()),
                      "popolazione_coinvolta_nota": "", "regioni_su_21": len(rg),
                      "province": ", ".join(pr.provincia.head(40))})
    s_df = pd.DataFrame(righe).drop(columns="popolazione_coinvolta_nota")
    salva(s_df, "02e_occupazione_soglie", "Elaborazione GovernAI su ISTAT (150_915) ed Eurostat (lfst_r_lfe2emprt)",
          url_p, "quante province (107) e regioni/province autonome (21) sono sotto soglie candidate, anno 2025",
          area=AREA)
    # Regioni UE sotto soglie, per confronto
    f25 = ue[(ue.sex == "F") & (ue.age == "Y20-64") & (ue.time == 2025)]
    return {"reg": reg, "prov": prov, "soglie": s_df,
            "ue_f_sotto50": int((f25.valore < 50).sum()), "ue_f_sotto50_it": int(((f25.valore < 50) & (f25.geo.str[:2] == "IT")).sum()),
            "n_ue": n_ue}


# --- 2. Salari -----------------------------------------------------------------------------------------------

def hicp() -> dict:
    h = eurostat("prc_hicp_aind", since="2019", geo="IT", unit="INX_A_AVG", coicop="CP00")
    return {int(t): v for t, v in zip(h.time, h.valore)}


def salari(h: dict) -> dict:
    out = {}
    # 2a. RACLI: retribuzione oraria media dei posti di lavoro dipendente nel settore privato
    chiave = "A..HOUWAG_ENTEMP_AV_MI.9.TOTAL.99.WORLD..9.9.99..TOTAL..TOTAL"
    try:
        r = istat_cache("533_957", chiave, "racli", since="2019")
    except Exception as e:  # noqa: BLE001
        print(f"attenzione: RACLI non disponibile ({e.__class__.__name__}): salto le retribuzioni orarie")
        r = None
    if r is not None:
        out.update(_racli(r, h, chiave))
    return _mef(h, out)


def _racli(r: pd.DataFrame, h: dict, chiave: str) -> dict:
    out = {}
    r = r[r.DATA_TYPE.eq("HOUWAG_ENTEMP_AV_MI") & r.SEX.astype(str).eq("9") & r.AGE.eq("TOTAL")
          & r.EDU_LEV_HIGHEST.astype(str).eq("99") & r.COUNTRY_BIRTH.eq("WORLD")
          & r.TYPE_OF_CONTRACT.astype(str).eq("9") & r.FULL_PART_TIME.astype(str).eq("9")
          & r.CONTARCTUAL_OCCUPATION.astype(str).eq("99") & r.PAID_DAYS.eq("TOTAL") & r.EMPLOYESS_CLASS.eq("TOTAL")]
    if "ECON_ACTIVITY_NACE_2007" in r:
        r = r[r.ECON_ACTIVITY_NACE_2007.astype(str).isin(["0010", "10", "TOTAL"])] if r.ECON_ACTIVITY_NACE_2007.nunique() > 1 else r
    ultimo = int(r.TIME_PERIOD.max())
    pv = r.pivot_table(index="REF_AREA", columns="TIME_PERIOD", values="OBS_VALUE")
    deflatore = h[ultimo] / h[2019]
    def tab(codici: dict, livello: str) -> pd.DataFrame:
        x = pv[pv.index.isin(codici)]
        t = pd.DataFrame({"codice": x.index, livello: x.index.map(codici), "euro_ora_2019": x[2019].values,
                          f"euro_ora_{ultimo}": x[ultimo].values})
        t["var_nominale_pct"] = ((t[f"euro_ora_{ultimo}"] / t.euro_ora_2019 - 1) * 100).round(1)
        t["var_reale_pct"] = ((t[f"euro_ora_{ultimo}"] / t.euro_ora_2019 / deflatore - 1) * 100).round(1)
        return t
    prov = tab(PROVINCE, "provincia")
    prov["regione"] = prov.codice.map(reg_prov)
    it = pv.loc["IT"] if "IT" in pv.index else None
    prov["rapporto_media_italia"] = (prov[f"euro_ora_{ultimo}"] / it[ultimo]).round(3) if it is not None else None
    prov = prov.sort_values(f"euro_ora_{ultimo}").reset_index(drop=True)
    salva(prov, "02e_retribuzioni_orarie_province", "ISTAT, RACLI (registro su lavoro, retribuzioni e costo del "
          "lavoro), flusso 533_957", ISTAT_WS.format("533_957", chiave),
          f"retribuzione oraria media dei posti di lavoro dipendente nel settore privato, euro lordi; deflatore HICP "
          f"Italia {ultimo}/2019 = {deflatore:.3f}; Italia {it[2019] if it is not None else ''} → "
          f"{it[ultimo] if it is not None else ''}", area=AREA)
    out.update(racli=prov, racli_anno=ultimo, racli_it=it, defl_racli=deflatore)
    return out


def _mef(h: dict, out: dict) -> dict:
    # 2b. MEF: reddito da lavoro dipendente per contribuente, per provincia
    tabs = {}
    for anno in (2019, 2024):
        z = zipfile.ZipFile(scarica(URL_MEF.format(anno), f"02e_irpef_comunale_{anno}.zip"))
        d = pd.read_csv(z.open(z.namelist()[0]), sep=";", dtype=str, encoding="latin-1", index_col=False)
        d.columns = [c.strip() for c in d.columns]
        f = "Reddito da lavoro dipendente e assimilati - Frequenza"
        a = "Reddito da lavoro dipendente e assimilati - Ammontare in euro"
        for c in (f, a):
            d[c] = pd.to_numeric(d[c], errors="coerce")
        g = d.groupby(["Sigla Provincia", "Regione"])[[f, a]].sum()
        tabs[anno] = g
    m = tabs[2019].join(tabs[2024], lsuffix="_2019", rsuffix="_2024").reset_index()
    m.columns = ["sigla", "regione", "dipendenti_2019", "ammontare_2019", "dipendenti_2024", "ammontare_2024"]
    m = m[m.sigla.str.fullmatch(r"[A-Z]{2}")].copy()  # esclude la riga «Mancante/errata»
    m["medio_2019"] = (m.ammontare_2019 / m.dipendenti_2019).round(0)
    m["medio_2024"] = (m.ammontare_2024 / m.dipendenti_2024).round(0)
    defl = h[2024] / h[2019]
    m["var_reale_pct"] = ((m.medio_2024 / m.medio_2019 / defl - 1) * 100).round(1)
    tot = m[["dipendenti_2019", "ammontare_2019", "dipendenti_2024", "ammontare_2024"]].sum()
    medio_it = {2019: tot.ammontare_2019 / tot.dipendenti_2019, 2024: tot.ammontare_2024 / tot.dipendenti_2024}
    m["rapporto_media_italia_2024"] = (m.medio_2024 / medio_it[2024]).round(3)
    m = m.sort_values("medio_2024").reset_index(drop=True)
    salva(m.drop(columns=["ammontare_2019", "ammontare_2024"]), "02e_redditi_dipendenti_province",
          "MEF-DF, open data IRPEF su base comunale, anni d'imposta 2019 e 2024", URL_MEF.format(2024),
          f"reddito da lavoro dipendente e assimilati per contribuente che lo dichiara (comprende part-time, lavoro "
          f"di parte dell'anno, PA); sigle provinciali del file MEF; deflatore HICP 2024/2019 = {defl:.3f}; "
          f"media Italia {medio_it[2019]:.0f} → {medio_it[2024]:.0f} euro", area=AREA)
    # per regione e quante province sotto soglie
    rg = m.groupby("regione")[["dipendenti_2019", "ammontare_2019", "dipendenti_2024", "ammontare_2024"]].sum()
    rg["medio_2019"] = (rg.ammontare_2019 / rg.dipendenti_2019).round(0)
    rg["medio_2024"] = (rg.ammontare_2024 / rg.dipendenti_2024).round(0)
    rg["var_reale_pct"] = ((rg.medio_2024 / rg.medio_2019 / defl - 1) * 100).round(1)
    rg["rapporto_media_italia_2024"] = (rg.medio_2024 / medio_it[2024]).round(3)
    rg = rg.drop(columns=["ammontare_2019", "ammontare_2024"]).sort_values("medio_2024").reset_index()
    salva(rg, "02e_redditi_dipendenti_regioni", "MEF-DF, open data IRPEF su base comunale, 2019 e 2024",
          URL_MEF.format(2024), "somma dei Comuni; reddito da lavoro dipendente per contribuente", area=AREA)
    righe = []
    for q in (0.70, 0.75, 0.80, 0.90):
        x = m[m.rapporto_media_italia_2024 < q]
        righe.append({"soglia": f"reddito da lavoro dipendente medio sotto il {q:.0%} della media italiana",
                      "province": len(x), "dipendenti_coinvolti": int(x.dipendenti_2024.sum()),
                      "sigle": ", ".join(x.sigla)})
    x = m[m.var_reale_pct < 0]
    righe.append({"soglia": "reddito da lavoro dipendente medio sceso in termini reali 2019-2024", "province": len(x),
                  "dipendenti_coinvolti": int(x.dipendenti_2024.sum()), "sigle": ", ".join(x.sigla)})
    salva(pd.DataFrame(righe), "02e_redditi_dipendenti_soglie", "Elaborazione GovernAI su MEF-DF", URL_MEF.format(2024),
          f"province MEF ({len(m)}); media Italia 2024 {medio_it[2024]:.0f} euro", area=AREA)
    out.update(mef=m, mef_reg=rg, mef_it=medio_it, defl_mef=defl)
    return out


# --- 3. Vigilanza INL -----------------------------------------------------------------------------------------

# Corte dei conti, delib. 44/2025/G, tabelle 14-31 (regioni) e 35 (contingente INL in Sicilia, dal 2023).
# Colonne: ispezioni lavoro e legislazione sociale 2024, ispezioni salute e sicurezza 2024, totale ispezioni 2022,
# 2023, 2024, aziende ispezionate 2024, violazioni salute e sicurezza 2024, totale accessi 2024.
# Fonte: «elaborazione Cdc su dati Inl». In Sicilia e nelle province autonome di Trento e Bolzano la vigilanza è
# di competenza regionale/provinciale: l'INL opera in Sicilia solo con un contingente (59-69 ispettori).
VIGILANZA_CDC = {
    "Abruzzo": (2899, 1860, 2858, 3622, 4758, 2837, 2680, 5191),
    "Basilicata": (2082, 1252, 2404, 2900, 3334, 1765, 1212, 3554),
    "Calabria": (4365, 2103, 4098, 4730, 6468, 3988, 2991, 7145),
    "Campania": (10548, 6449, 5599, 7987, 16996, 10987, 10936, 18460),
    "Emilia-Romagna": (6888, 3220, 5332, 6735, 10108, 6764, 5180, 10766),
    "Friuli-Venezia Giulia": (1824, 1077, 1697, 1915, 2901, 1456, 1372, 3102),
    "Lazio": (7141, 5536, 5599, 7308, 12677, 7569, 9251, 13595),
    "Liguria": (2114, 1228, 1801, 2206, 3341, 2022, 1529, 3619),
    "Lombardia": (8652, 4481, 6371, 8300, 13133, 8831, 6681, 14553),
    "Marche": (2887, 1639, 2790, 3361, 4526, 2947, 3346, 4984),
    "Molise": (699, 631, 1104, 1138, 1330, 785, 1072, 1396),
    "Piemonte": (5532, 2812, 4109, 5399, 8344, 5645, 5341, 9218),
    "Puglia": (7314, 4932, 6360, 7923, 12246, 8200, 12981, 13228),
    "Sardegna": (4948, 1528, 3070, 4130, 6476, 4650, 1150, 6730),
    "Toscana": (5454, 3076, 4820, 5900, 8530, 5283, 6234, 9018),
    "Umbria": (1945, 703, 1762, 2107, 2648, 1816, 1522, 2944),
    "Valle d'Aosta": (150, 41, 163, 220, 190, 93, 87, 223),
    "Veneto": (5156, 3792, 3634, 5031, 8948, 5182, 7370, 9686),
    "Sicilia (contingente INL)": (1623, 634, None, 524, 2256, 1867, 2410, 2290),
}

# Rapporto annuale INL 2025 (aprile 2026) e riepilogo dati vigilanza 2025: valori nazionali.
INL_2025 = [
    ("Ispettori in forza al 31/12/2025 (INL civili, INPS, INAIL, Carabinieri)", 4366, URL_INL),
    ("di cui ispettori civili INL", 2969, URL_INL),
    ("di cui ispettori tecnici INL (salute e sicurezza)", 949, URL_INL),
    ("di cui ispettori INPS", 730, URL_INL),
    ("di cui ispettori INAIL", 175, URL_INL),
    ("di cui Carabinieri dei Nuclei ispettorato del lavoro", 492, URL_INL),
    ("Ispettori in forza al 31/12/2024 (stesso perimetro)", 4585, URL_INL),
    ("Ispezioni avviate INL (compresi Carabinieri) 2025", 130579, URL_INL),
    ("Accessi ispettivi INL, INPS e INAIL 2025", 157381, URL_INL),
    ("Ispezioni definite 2025 (tutti gli enti)", 112768, URL_INL_RIEP),
    ("Ispezioni irregolari 2025 (tutti gli enti)", 83488, URL_INL_RIEP),
    ("Tasso di irregolarità 2025, % (tutti gli enti)", 74.0, URL_INL),
    ("Tasso di irregolarità vigilanza lavoro 2025, %", 72.0, URL_INL_RIEP),
    ("Lavoratori irregolari 2025", 328524, URL_INL_RIEP),
    ("Lavoratori totalmente in nero 2025", 22503, URL_INL_RIEP),
    ("Lavoratori vittime di caporalato o sfruttamento (art. 603-bis c.p.) 2025", 895, URL_INL),
    ("Contributi e premi recuperati 2025, euro", 1290424538, URL_INL),
    ("Obiettivo minimo di accessi INL 2025 (programmazione)", 119000, URL_INL_PROG),
    ("di cui Direzione interregionale Nord", 34354, URL_INL_PROG),
    ("di cui Direzione interregionale Centro", 25293, URL_INL_PROG),
    ("di cui Direzione interregionale Sud e contingente Sicilia", 40353, URL_INL_PROG),
    ("di cui Carabinieri NIL", 19000, URL_INL_PROG),
    ("Ispettori ordinari INL impiegati in tutto o in parte in compiti amministrativi (Corte dei conti 2025)", 900, URL_CDC),
]

EUROSTAT_REG = {v: k for k, v in REGIONI.items()}


def vigilanza() -> dict:
    dip = eurostat("lfst_r_lfe2estat", since="2022", wstatus="SAL", sex="T", age="Y15-74", unit="THS_PER")
    dip = dip[dip.time.astype(int) == 2024].set_index("geo").valore
    righe = []
    for reg, v in VIGILANZA_CDC.items():
        geo = EUROSTAT_REG.get(reg.split(" (")[0])
        n_dip = float(dip.get(geo, float("nan"))) * 1000
        righe.append({"regione": reg, "isp_lavoro_2024": v[0], "isp_salute_sicurezza_2024": v[1],
                      "isp_totali_2022": v[2], "isp_totali_2023": v[3], "isp_totali_2024": v[4],
                      "aziende_ispezionate_2024": v[5], "violazioni_salute_sicurezza_2024": v[6],
                      "accessi_totali_2024": v[7], "dipendenti_2024": round(n_dip),
                      "ispezioni_ogni_10000_dipendenti_2024": round(v[4] / n_dip * 10000, 1),
                      "isp_salute_sicurezza_ogni_10000_dipendenti": round(v[1] / n_dip * 10000, 1)})
    t = pd.DataFrame(righe)
    t["var_ispezioni_2022_2024_pct"] = ((t.isp_totali_2024 / t.isp_totali_2022 - 1) * 100).round(0)
    no_sic = t[~t.regione.str.startswith("Sicilia")]
    med = no_sic.ispezioni_ogni_10000_dipendenti_2024.median()
    t["sotto_mediana"] = t.ispezioni_ogni_10000_dipendenti_2024 < med
    t = t.sort_values("ispezioni_ogni_10000_dipendenti_2024").reset_index(drop=True)
    salva(t, "02e_vigilanza_regioni", "Corte dei conti, delib. 44/2025/G, tabelle 14-31 e 35 (elaborazione Cdc su "
          "dati INL); dipendenti Eurostat lfst_r_lfe2estat", URL_CDC,
          f"TRASCRITTA dal PDF (pdfplumber, controllo manuale); ispezioni avviate INL compresi Carabinieri; mediana "
          f"18 regioni {med:.1f} ispezioni ogni 10.000 dipendenti; esclusi Trento e Bolzano (vigilanza provinciale); "
          f"Sicilia solo contingente INL (dal 2023), la vigilanza ordinaria è regionale", area=AREA)
    n = pd.DataFrame(INL_2025, columns=["voce", "valore", "url"])
    salva(n, "02e_vigilanza_nazionale_2025", "INL, Rapporto annuale vigilanza 2025 e riepilogo dati; Corte dei conti",
          URL_INL, "TRASCRITTI dai PDF; l'INL non pubblica gli ispettori per regione", area=AREA)
    return {"reg": t, "mediana": med, "tot2024": int(no_sic.isp_totali_2024.sum())}


# --- 4. Infortuni INAIL ---------------------------------------------------------------------------------------

INAIL_REG = {"Piemonte": "ITC1", "Valle D'Aosta": "ITC2", "Lombardia": "ITC4", "Liguria": "ITC3",
             "Bolzano - Bozen": "ITH1", "Trento": "ITH2", "Veneto": "ITH3", "Friuli Venezia Giulia": "ITH4",
             "Emilia Romagna": "ITH5", "Toscana": "ITI1", "Umbria": "ITI2", "Marche": "ITI3", "Lazio": "ITI4",
             "Abruzzo": "ITF1", "Molise": "ITF2", "Campania": "ITF3", "Puglia": "ITF4", "Basilicata": "ITF5",
             "Calabria": "ITF6", "Sicilia": "ITG1", "Sardegna": "ITG2"}


def leggi_tabella_inail(testo: str, ncol: int) -> dict:
    righe = {}
    for nome in INAIL_REG:
        m = re.search(rf"^{re.escape(nome)} ((?:[\d.]+ ?){{{ncol}}})$", testo, re.M)
        if m:
            righe[nome] = [int(x.replace(".", "")) for x in m.group(1).split()]
    return righe


def infortuni() -> dict:
    pdf = pdfplumber.open(scarica(URL_INAIL, "02e_inail_tabelle_semestrali.pdf"))
    testi = {}
    for p in pdf.pages:
        t = p.extract_text() or ""
        for k in ("Tabella B1.2 ", "Tabella B2.2 ", "Tabella B4.2 "):
            if k in t:
                testi[k.strip()] = t
    tot = leggi_tabella_inail(testi["Tabella B1.2"], 5)
    mor = leggi_tabella_inail(testi["Tabella B2.2"], 5)
    defn = leggi_tabella_inail(testi["Tabella B4.2"], 4)
    occ = eurostat("lfst_r_lfe2emp", since="2021", sex="T", age="Y_GE15", unit="THS_PER")
    occ["time"] = occ.time.astype(int)
    righe = []
    for nome, geo in INAIL_REG.items():
        o = occ[(occ.geo == geo)].set_index("time").valore * 1000
        r = {"regione": REGIONI[geo], "codice": geo}
        for i, anno in enumerate(range(2021, 2026)):
            r[f"denunce_{anno}"] = tot[nome][i]
            r[f"mortali_{anno}"] = mor[nome][i]
        occ_media = o.reindex(range(2021, 2026)).mean()
        r["occupati_medi_2021_2025"] = round(occ_media)
        r["denunce_ogni_1000_occupati_2025"] = round(tot[nome][4] / o.get(2025, occ_media) * 1000, 1)
        r["mortali_ogni_100000_occupati_media_2021_2025"] = round(sum(mor[nome]) / 5 / occ_media * 1e5, 2)
        r["mortali_ogni_1000_denunce_2021_2025"] = round(sum(mor[nome]) / sum(tot[nome]) * 1000, 2)
        r["mortali_2025_positivi"], r["mortali_2025_negativi"], r["mortali_2025_istruttoria"] = defn[nome][:3]
        righe.append(r)
    t = pd.DataFrame(righe).sort_values("mortali_ogni_100000_occupati_media_2021_2025").reset_index(drop=True)
    salva(t, "02e_infortuni_regioni", "INAIL, open data, tabelle nazionali con cadenza semestrale (B1.2, B2.2, B4.2), "
          "dati al 30/4/2026; occupati Eurostat lfst_r_lfe2emp", URL_INAIL,
          "denunce per regione di accadimento, comprese quelle in itinere e quelle poi respinte; i dati 2025 sono "
          "provvisori; tasso sugli occupati 15+ (non solo assicurati INAIL)", area=AREA)
    return {"reg": t}


# --- 5. Pendolarismo --------------------------------------------------------------------------------------------

def pendolari() -> pd.DataFrame:
    c = eurostat("lfst_r_lfe2ecomm", since="2015", sex="T", age="Y15-64", unit="THS_PER")
    c = c[c.geo.isin(list(REGIONI) + ["IT"]) & c.time.isin(["2015", "2025"])]
    pv = c.pivot_table(index="geo", columns=["c_work", "time"], values="valore")
    t = pd.DataFrame({"codice": pv.index, "regione": pv.index.map(lambda g: REGIONI.get(g, "Italia"))})
    for anno in ("2015", "2025"):
        totale = pv[("INR", anno)] + pv[("OUTR", anno)] + pv[("FOR", anno)].fillna(0)
        t[f"fuori_regione_{anno}_migliaia"] = pv[("OUTR", anno)].values
        t[f"quota_fuori_regione_{anno}_pct"] = (pv[("OUTR", anno)] / totale * 100).round(1).values
        t[f"quota_estero_{anno}_pct"] = (pv[("FOR", anno)] / totale * 100).round(1).values
    t = t.sort_values("quota_fuori_regione_2025_pct", ascending=False).reset_index(drop=True)
    salva(t, "02e_pendolari_regioni", "Eurostat, lfst_r_lfe2ecomm", ES.format("lfst_r_lfe2ecomm"),
          "occupati 15-64 residenti nella regione che lavorano in un'altra regione italiana (OUTR) o all'estero (FOR)",
          area=AREA)
    return t


def main() -> int:
    pd.set_option("display.width", 220)
    pd.set_option("display.max_columns", 30)
    o = occupazione()
    print(o["reg"][["regione", "tot_20_64_2025", "donne_20_64_2015", "donne_20_64_2025", "tot_55_64_2025",
                    "posizione_ue_donne_20_64_2025"]].to_string(index=False))
    print(o["soglie"][["soglia", "province_su_107", "di_cui_mezzogiorno", "regioni_su_21"]].to_string(index=False))
    print(f"Regioni UE27 con occupazione femminile 20-64 sotto il 50%: {o['ue_f_sotto50']} su {o['n_ue']}, "
          f"italiane {o['ue_f_sotto50_it']}")
    h = hicp()
    s = salari(h)
    if "racli" in s:
        print(s["racli"].head(8).to_string(index=False)); print(s["racli"].tail(5).to_string(index=False))
    print(s["mef"].head(8).to_string(index=False)); print(s["mef"].tail(5).to_string(index=False))
    v = vigilanza()
    print(v["reg"][["regione", "isp_totali_2024", "dipendenti_2024", "ispezioni_ogni_10000_dipendenti_2024",
                    "var_ispezioni_2022_2024_pct"]].to_string(index=False))
    i = infortuni()
    print(i["reg"][["regione", "denunce_ogni_1000_occupati_2025", "mortali_ogni_100000_occupati_media_2021_2025",
                    "mortali_ogni_1000_denunce_2021_2025"]].to_string(index=False))
    print(pendolari().to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
