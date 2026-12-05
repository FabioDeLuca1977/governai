"""Area 05 (istruzione), secondo giro sull'equità: università e diritto allo studio, «quanto guadagna la tua famiglia».

Che cosa fa:
1. Scarica da Eurostat:
   - la quota di 25-34enni con titolo terziario in Italia, UE, Germania, Francia, Spagna, per sesso (edat_lfse_03);
   - la stessa quota per regione (NUTS 2, edat_lfse_04), 2015-2025;
   - la popolazione di 18 anni al 1° gennaio 2025 per regione (demo_r_d2jan), denominatore dell'indicatore 7.
2. Scarica dal portale open data del MUR-USTAT (dati-ustat.mur.gov.it, API CKAN):
   - diritto allo studio regionale (DSU) 2024/25: domande, idonei e borse per regione, spesa per borse e quota pagata
     con fondi europei (FSE, PON, PNRR), posti alloggio, domande di alloggio e alloggi assegnati, prestiti d'onore;
   - la serie degli idonei e delle borse dal 2015/16 al 2024/25 (un file per anno);
   - contribuzione studentesca 2024/25 per ateneo: tassa media, esoneri totali per motivo (no tax area, borsisti,
     disabilità), distribuzione degli studenti per classe di importo, iscritti;
   - iscritti 2025/26 per regione di residenza e sede del corso (atenei non telematici): chi studia fuori regione
     e quanti residenti del Mezzogiorno studiano al Centro-Nord;
   - immatricolati 2025/26 nati dal 2006 in poi per provincia di residenza (immatricolazione «subito dopo il diploma»).
3. Calcola [Stima]:
   - il tasso di immatricolazione dei 18-19enni per regione (immatricolati nati dal 2006 / residenti di 18 anni);
   - il costo annuo di uno studente fuori sede e la parte che la borsa non copre.
4. Registra le cifre trascritte a mano da documenti ufficiali (ISTAT, AlmaLaurea, ANVUR, MUR, MEF, SVIMEZ,
   Consap, studi valutativi, sistemi esteri), con la fonte e l'URL.

Esecuzione: python 05e_universita_redditi.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive dati/serie/05e_*.csv e li registra in _registro_05e.csv. I file grezzi vanno in dati/raw/05e_*.
"""
from __future__ import annotations

import sys

import pandas as pd
import requests

from fonti import HEADERS, RAW, eurostat, salva, scarica

AREA = "05e"
CKAN = "https://dati-ustat.mur.gov.it/api/3/action/package_show?id="
FONTE_DSU = "MUR-USTAT, Diritto allo studio universitario (DSU) regionale"
FONTE_TC = "MUR-USTAT, Contribuzione e interventi degli atenei 2025 (a.a. 2024/25, anno solare 2024)"
PAESI = ["IT", "EU27_2020", "DE", "FR", "ES"]

# NUTS 2 italiane (versione 2021) e nomi usati nei file MUR
NUTS = {"ITC1": "Piemonte", "ITC2": "Valle d'Aosta", "ITC3": "Liguria", "ITC4": "Lombardia", "ITH1": "Bolzano",
        "ITH2": "Trento", "ITH3": "Veneto", "ITH4": "Friuli-Venezia Giulia", "ITH5": "Emilia-Romagna", "ITI1": "Toscana",
        "ITI2": "Umbria", "ITI3": "Marche", "ITI4": "Lazio", "ITF1": "Abruzzo", "ITF2": "Molise", "ITF3": "Campania",
        "ITF4": "Puglia", "ITF5": "Basilicata", "ITF6": "Calabria", "ITG1": "Sicilia", "ITG2": "Sardegna"}
SUD = {"Abruzzo", "Molise", "Campania", "Puglia", "Basilicata", "Calabria", "Sicilia", "Sardegna"}

# Codici ISTAT delle province -> regione (le città metropolitane compaiono anche come 2xx; le nuove province sarde 111-118)
PROV_REG = {}
for reg, cods in {
    "Piemonte": [1, 2, 3, 4, 5, 6, 96, 103], "Valle d'Aosta": [7], "Liguria": [8, 9, 10, 11],
    "Lombardia": [12, 13, 14, 15, 16, 17, 18, 19, 20, 97, 98, 108], "Trento": [22], "Bolzano": [21],
    "Veneto": [23, 24, 25, 26, 27, 28, 29], "Friuli-Venezia Giulia": [30, 31, 32, 93],
    "Emilia-Romagna": [33, 34, 35, 36, 37, 38, 39, 40, 99], "Toscana": [45, 46, 47, 48, 49, 50, 51, 52, 53, 100],
    "Umbria": [54, 55], "Marche": [41, 42, 43, 44, 109], "Lazio": [56, 57, 58, 59, 60], "Abruzzo": [66, 67, 68, 69],
    "Molise": [70, 94], "Campania": [61, 62, 63, 64, 65], "Puglia": [71, 72, 73, 74, 75, 110], "Basilicata": [76, 77],
    "Calabria": [78, 79, 80, 101, 102], "Sicilia": [81, 82, 83, 84, 85, 86, 87, 88, 89],
    "Sardegna": [90, 91, 92, 95, 104, 105, 106, 107, 111, 112, 113, 114, 115, 116, 117, 118],
}.items():
    for c in cods:
        PROV_REG[c] = reg


def prov_regione(c) -> str | None:
    c = int(c)
    if c >= 200:
        c -= 200
    return PROV_REG.get(c)


def num(s: pd.Series) -> pd.Series:
    """Numeri MUR: virgola decimale, punto delle migliaia (raro), codici negativi = dato mancante."""
    v = pd.to_numeric(s.astype(str).str.strip().str.replace(".", "", regex=False).str.replace(",", ".", regex=False),
                      errors="coerce")
    return v.where(v >= 0)


def risorsa(pacchetto: str, *parole: str) -> str:
    """URL della risorsa CKAN il cui nome contiene tutte le parole (i nomi dei file cambiano con le rettifiche)."""
    js = requests.get(CKAN + pacchetto, headers=HEADERS, timeout=60).json()
    for r in js["result"]["resources"]:
        n = r["name"].lower()
        if all(p in n for p in parole):
            return r["url"]
    raise LookupError(f"{pacchetto}: nessuna risorsa con {parole}")


def leggi(url: str, nome: str) -> pd.DataFrame:
    return pd.read_csv(scarica(url, nome), sep=";", encoding="latin-1", dtype=str)


def regione_mur(s: pd.Series) -> pd.Series:
    """Unifica i nomi di regione dei file MUR (maiuscole, trattini, province autonome)."""
    m = {"EMILIA ROMAGNA": "Emilia-Romagna", "FRIULI VENEZIA GIULIA": "Friuli-Venezia Giulia", "VALLE D'AOSTA": "Valle d'Aosta",
         "PROVINCIA AUTONOMA DI TRENTO": "Trento", "PROVINCIA AUTONOMA DI BOLZANO": "Bolzano", "TRENTINO-ALTO ADIGE": "Trentino-Alto Adige"}
    u = s.astype(str).str.strip().str.upper()
    return u.map(m).fillna(s.astype(str).str.strip().str.title().str.replace("D'Aosta", "d'Aosta"))


# --- 1. Eurostat ---------------------------------------------------------------------------------------------

def laureati_ue() -> pd.DataFrame:
    d = eurostat("edat_lfse_03", geo=PAESI, age="Y25-34", isced11="ED5-8", sex=["T", "F", "M"], since="2015")
    return d[["geo", "sex", "time", "valore", "flag"]].assign(indicatore="25-34enni con titolo terziario, %")


def laureati_regioni() -> pd.DataFrame:
    d = eurostat("edat_lfse_04", geo=list(NUTS), age="Y25-34", isced11="ED5-8", sex="T", since="2015")
    d["regione"] = d.geo.map(NUTS)
    d["ripartizione"] = d.regione.map(lambda r: "Mezzogiorno" if r in SUD else "Centro-Nord")
    p = d.pivot_table(index=["geo", "regione", "ripartizione"], columns="time", values="valore").reset_index()
    p.columns = [str(c) for c in p.columns]
    p["variazione_2015_2025_punti"] = (p["2025"] - p["2015"]).round(1)
    p = p.sort_values("2025")
    p.attrs.update(url=d.attrs["url"], aggiornato=d.attrs.get("aggiornato"))
    return p


# --- 2. Diritto allo studio (DSU) ----------------------------------------------------------------------------

VOCI_DSU = {  # parole chiave della descrizione -> nome breve (codici stabili nel tempo, ma si controlla il testo)
    1: "domande_borsa", 2: "idonei", 3: "borse_concesse", 4: "domande_prestito", 5: "prestiti_concessi",
    13: "domande_alloggio", 14: "alloggi_assegnati", 18: "domande_contributo_alloggio", 19: "contributi_alloggio",
    29: "borse_fuori_sede",
}


def dsu_interventi(anno: int) -> pd.DataFrame:
    url = risorsa(f"{anno}-diritto-allo-studio-universitario-dsu-regionale", "numero", "interventi")
    d = leggi(url, f"05e_ustat_dsu_interventi_{anno}.csv")
    d["c"] = pd.to_numeric(d.CODICE_INTERVENTO, errors="coerce")
    d = d[d.c.isin(VOCI_DSU)].copy()
    # controllo: la descrizione del codice 2 deve parlare di idonei
    assert d.loc[d.c == 2, "DESCRIZIONE_INTERVENTO"].str.contains("idonei", case=False).all()
    d["v"] = num(d.INTERVENTI_LAUREA)
    d["voce"] = d.c.map(VOCI_DSU)
    d["url"] = url
    return d


def dsu_serie() -> pd.DataFrame:
    righe, urls = [], []
    for anno in range(2016, 2026):
        try:
            d = dsu_interventi(anno)
        except Exception as e:  # un anno mancante non blocca la serie
            print(f"attenzione: DSU {anno} non letto ({e.__class__.__name__}: {e})")
            continue
        urls.append(d.url.iloc[0])
        s = d.groupby("voce").v.sum()
        righe.append({"anno_accademico": d.ANNO_ACCADEMICO.iloc[0].strip(), **s.to_dict()})
    out = pd.DataFrame(righe)
    out["copertura_borse_pct"] = (out.borse_concesse / out.idonei * 100).round(1)
    out["idonei_senza_borsa"] = out.idonei - out.borse_concesse
    out["domande_alloggio_non_soddisfatte"] = out.domande_alloggio - out.alloggi_assegnati
    out.attrs["url"] = " ; ".join(urls)
    return out


def iscritti_atenei() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Anagrafica degli atenei (regione, statale/non statale, telematico) e iscritti 2024/25 ai corsi di laurea."""
    pk = "2025-contribuzione-e-interventi-atenei"
    cod = pd.read_excel(scarica(risorsa(pk, "codific"), "05e_ustat_tc_codici_2025.xlsx"), sheet_name="2025_ATENEI", dtype=str)
    cod = cod[cod.COD_Ateneo.str.fullmatch(r"\d{5}", na=False)].rename(columns={"COD_Ateneo": "cod"})
    cod["telematico"] = cod.Tipologia.eq("UT")
    isc = leggi(risorsa(pk, "iscritti"), "05e_ustat_tc_iscritti_2025.csv")
    isc = isc[isc.CODICE_ISCRIZIONE.str.strip() == "T1"].rename(columns={"COD_ATENEO": "cod"})
    isc["iscritti"] = num(isc.ISCRITTI_LAUREA)
    a = cod.merge(isc[["cod", "iscritti"]], on="cod", how="left")
    return a, isc


def dsu_regioni(atenei: pd.DataFrame) -> pd.DataFrame:
    pk = "2025-diritto-allo-studio-universitario-dsu-regionale"
    d = dsu_interventi(2025)
    d = d[d.TIPO_ISTITUTO.str.strip() == "Ateneo"]
    t = d.pivot_table(index="NOME_REGIONE", columns="voce", values="v", aggfunc="sum")
    s = leggi(risorsa(pk, "spesa", "interventi"), "05e_ustat_dsu_spesa_2025.csv")
    s = s[s.TIPO_ISTITUTO.str.strip() == "Ateneo"]
    s["c"] = pd.to_numeric(s.CODICE_SPESA, errors="coerce")
    s["v"] = num(s.SPESA_LAUREA)
    sp = s.pivot_table(index="NOME_REGIONE", columns="c", values="v", aggfunc="sum")
    t["spesa_borse_mln"] = sp[1] / 1e6
    t["spesa_borse_fondi_ue_mln"] = sp[2] / 1e6
    t["spesa_contributi_alloggio_mln"] = sp[7] / 1e6
    al = leggi(risorsa(pk, "alloggi", "mense"), "05e_ustat_dsu_alloggi_2025.csv")
    al["n"] = num(al.NUMERO)
    pa = al.pivot_table(index="NOME_REGIONE", columns="CODICE_SERVIZIO", values="n", aggfunc="sum")
    t["posti_alloggio_enti_dsu"] = pa.get("1")
    t["posti_alloggio_pnrr_enti_dsu"] = pa.get("130", 0).fillna(0) + pa.get("134", 0).fillna(0)
    # iscritti agli atenei non telematici della regione (denominatore degli idonei)
    a = atenei[~atenei.telematico].copy()
    a["reg"] = a.Regione.replace({"Trentino-Alto Adige": "Trentino-Alto Adige", "Friuli Venezia Giulia": "Friuli-Venezia Giulia",
                                  "Emilia Romagna": "Emilia-Romagna", "Valle d'Aosta": "Valle d'Aosta"})
    t["iscritti_atenei_non_telematici"] = a.groupby("reg").iscritti.sum()
    t.loc["ITALIA"] = t.sum(numeric_only=True)
    t["idonei_per_100_iscritti"] = (t.idonei / t.iscritti_atenei_non_telematici * 100).round(1)
    t["copertura_borse_pct"] = (t.borse_concesse / t.idonei * 100).round(1)
    t["quota_spesa_borse_fondi_ue_pct"] = (t.spesa_borse_fondi_ue_mln / t.spesa_borse_mln * 100).round(1)
    t["spesa_media_per_borsa_eur"] = (t.spesa_borse_mln * 1e6 / t.borse_concesse).round(0)
    t["domande_alloggio_non_soddisfatte"] = t.domande_alloggio - t.alloggi_assegnati
    t["alloggi_assegnati_per_100_domande"] = (t.alloggi_assegnati / t.domande_alloggio * 100).round(1)
    t["posti_enti_dsu_per_100_borse_fuori_sede"] = (t.posti_alloggio_enti_dsu / t.borse_fuori_sede * 100).round(1)
    for c in ["spesa_borse_mln", "spesa_borse_fondi_ue_mln", "spesa_contributi_alloggio_mln"]:
        t[c] = t[c].round(1)
    t = t.reset_index().rename(columns={"NOME_REGIONE": "regione"})
    t.attrs["url"] = d.url.iloc[0] + " ; " + risorsa(pk, "spesa", "interventi") + " ; " + risorsa(pk, "alloggi", "mense")
    return t


# --- 3. Tasse universitarie ----------------------------------------------------------------------------------

def contribuzione(atenei: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    pk = "2025-contribuzione-e-interventi-atenei"
    m = leggi(risorsa(pk, "contribuzione media"), "05e_ustat_tc_contribuzione_media_2025.csv")
    m = m.rename(columns={"COD_Ateneo": "cod"})
    m["tassa_media_paganti"] = num(m.TASSA_MEDIA_PAGANTI_LAUREA)
    m["tassa_media_tutti_iscritti"] = num(m.TASSA_MEDIA_TOTALE_ISCRITTI_LAUREA)
    tot = m[~m.cod.str.fullmatch(r"\d{5}", na=False)][["NOME_ATENEO", "tassa_media_paganti", "tassa_media_tutti_iscritti"]]
    m = m.merge(atenei[["cod", "Regione", "Zona Geografica", "StataleLibera", "telematico", "iscritti"]], on="cod")
    m["tipo"] = m.apply(lambda r: "telematico" if r.telematico else ("statale" if r.StataleLibera == "S" else "non statale"), axis=1)
    m["area"] = m.Regione.map(lambda r: "Mezzogiorno" if str(r) in SUD | {"Molise"} else "Centro-Nord")
    w = lambda x: pd.Series({"iscritti": x.iscritti.sum(),
                             "tassa_media_tutti_iscritti": (x.tassa_media_tutti_iscritti * x.iscritti).sum() / x.iscritti.sum()})
    agg = m.dropna(subset=["iscritti", "tassa_media_tutti_iscritti"]).groupby(["tipo", "area"]).apply(w, include_groups=False).reset_index()
    agg["tassa_media_tutti_iscritti"] = agg.tassa_media_tutti_iscritti.round(0)
    agg = pd.concat([agg, tot.rename(columns={"NOME_ATENEO": "tipo"}).assign(area="Italia")], ignore_index=True)
    agg.attrs["url"] = risorsa(pk, "contribuzione media") + " ; " + risorsa(pk, "codific") + " ; " + risorsa(pk, "iscritti")

    e = leggi(risorsa(pk, "esonero totale"), "05e_ustat_tc_esonero_totale_2025.csv").rename(columns={"COD_ATENEO": "cod"})
    e["n"] = num(e.ESONERO_TOTALE_LAUREA)
    e = e.merge(atenei[["cod", "StataleLibera", "telematico"]], on="cod", how="left")
    gruppi = {"01": "borsisti", "16": "borsisti", "22": "borsisti", "02": "idonei non borsisti", "17": "idonei non borsisti",
              "23": "idonei non borsisti", "18": "no tax area (ISEE fino a 22.000 euro) senza borsa", "24": "altre agevolazioni per reddito",
              "03": "disabilità", "19": "disabilità", "15": "altro"}
    e["motivo"] = e.CODICE_ESONERO_TOTALE.str.strip().map(gruppi).fillna("altro")
    es = e.groupby("motivo").n.sum().to_frame("esonerati_totali")
    iscr_tot = atenei.iscritti.sum()
    es.loc["totale"] = es.esonerati_totali.sum()
    es["per_100_iscritti"] = (es.esonerati_totali / iscr_tot * 100).round(1)
    nta = e[e.CODICE_ESONERO_TOTALE.str.strip().isin(["16", "17", "18"])].n.sum()
    es.loc["con requisiti no tax area (con o senza borsa)", ["esonerati_totali", "per_100_iscritti"]] = [nta, round(nta / iscr_tot * 100, 1)]
    es = es.reset_index().rename(columns={"index": "motivo"})
    es.attrs["url"] = risorsa(pk, "esonero totale")

    c = leggi(risorsa(pk, "classi contribuzione"), "05e_ustat_tc_classi_2025.csv").rename(columns={"COD_Ateneo": "cod"})
    c["n"] = num(c.CONTRIBUZIONE_LAUREA)
    c = c.merge(atenei[["cod", "StataleLibera", "telematico"]], on="cod", how="left")
    c["tipo"] = c.apply(lambda r: "telematico" if r.telematico else ("statale" if r.StataleLibera == "S" else "non statale"), axis=1)
    cl = c.pivot_table(index=["CODICE_CLASSE", "DESCRIZIONE_CLASSE"], columns="tipo", values="n", aggfunc="sum").reset_index()
    cl["CODICE_CLASSE"] = cl.CODICE_CLASSE.str.strip()
    cl.attrs["url"] = risorsa(pk, "classi contribuzione")
    return agg, es, cl


# --- 4. Mobilità e immatricolazione --------------------------------------------------------------------------

URL_ISCR_RES = ("https://dati-ustat.mur.gov.it/dataset/3dd9ca7f-9cc9-4a1a-915c-e569b181dbd5/resource/"
                "b270ef1a-c219-48b1-8399-b1458e225d39/download/14a_iscrittixresidenzasedecorsogruppo.csv")


def mobilita(atenei: pd.DataFrame) -> pd.DataFrame:
    d = pd.read_csv(scarica(URL_ISCR_RES, "05e_ustat_iscritti_residenza_sede.csv"), sep=";", encoding="latin-1")
    d = d[d.AnnoA == "2025/2026"].copy()
    d["cod"] = d.AteneoCOD.astype(str).str.zfill(5)
    d = d.merge(atenei[["cod", "Regione"]], on="cod", how="left")
    d["reg_res"] = regione_mur(d.ResidenzaR)
    d.loc[d.reg_res.isin(["Trento", "Bolzano"]), "reg_res"] = "Trentino-Alto Adige"
    d = d[~d.ResidenzaR.str.contains("ESTERA|NON FORNITA", na=False)]
    d["reg_sede"] = d.Regione.replace({"Friuli Venezia Giulia": "Friuli-Venezia Giulia", "Emilia Romagna": "Emilia-Romagna"})
    d["fuori_regione"] = d.reg_res != d.reg_sede
    sud = SUD | {"Molise"}
    d["sud_verso_centronord"] = d.reg_res.isin(sud) & ~d.reg_sede.isin(sud)
    g = d.groupby("reg_res").apply(lambda x: pd.Series({
        "iscritti_residenti": x.Iscritti.sum(),
        "studiano_fuori_regione": x.loc[x.fuori_regione, "Iscritti"].sum(),
        "residenti_sud_in_atenei_centronord": x.loc[x.sud_verso_centronord, "Iscritti"].sum(),
        "iscritti_in_atenei_della_regione": d.loc[d.reg_sede == x.name, "Iscritti"].sum()}), include_groups=False)
    g.loc["ITALIA"] = g.sum()
    g["quota_fuori_regione_pct"] = (g.studiano_fuori_regione / g.iscritti_residenti * 100).round(1)
    g["saldo_iscritti_sede_meno_residenti"] = g.iscritti_in_atenei_della_regione - g.iscritti_residenti
    m = d[d.reg_res.isin(sud)]
    g.loc["Mezzogiorno", ["iscritti_residenti", "studiano_fuori_regione", "residenti_sud_in_atenei_centronord"]] = [
        m.Iscritti.sum(), m.loc[m.fuori_regione, "Iscritti"].sum(), m.loc[m.sud_verso_centronord, "Iscritti"].sum()]
    g.loc["Mezzogiorno", "quota_fuori_regione_pct"] = round(m.loc[m.fuori_regione, "Iscritti"].sum() / m.Iscritti.sum() * 100, 1)
    g["quota_sud_verso_centronord_pct"] = (g.residenti_sud_in_atenei_centronord / g.iscritti_residenti * 100).round(1)
    return g.reset_index().rename(columns={"reg_res": "regione_residenza", "index": "regione_residenza"})


URL_IMM_NASCITA = ("https://dati-ustat.mur.gov.it/dataset/14aeb712-4665-4311-9e90-3e13639e8f50/resource/"
                   "8996efe1-60ab-419a-bc82-ec9e6f7177e9/download/14_immatricolatixresidenzaannonascita-.csv")


def immatricolazione_giovani() -> pd.DataFrame:
    """[Stima] Immatricolati 2025/26 nati nel 2006 o dopo, per regione di residenza, su 100 residenti di 18 anni al 1/1/2025
    (cioè nati nel 2006). Include gli atenei telematici. Approssima il passaggio diretto dalla scuola all'università."""
    d = pd.read_csv(scarica(URL_IMM_NASCITA, "05e_ustat_immatricolati_residenza_nascita.csv"), sep=";", encoding="latin-1")
    d = d[(d.AnnoA == "2025/2026") & d.AnnoNascita.astype(str).str.startswith("2006")].copy()
    d["regione"] = d.CODIstatProv.map(prov_regione)
    non_mappati = d[d.regione.isna()].Immatricolati.sum()
    imm = d.groupby("regione").Immatricolati.sum()
    p = eurostat("demo_r_d2jan", geo=list(NUTS), age="Y18", sex="T", time="2025")
    p["regione"] = p.geo.map(NUTS)
    pop = p.groupby("regione").valore.sum()
    out = pd.DataFrame({"immatricolati_nati_dal_2006": imm, "residenti_18_anni_2025": pop})
    out.loc["ITALIA"] = out.sum()
    out["immatricolati_per_100_diciottenni"] = (out.immatricolati_nati_dal_2006 / out.residenti_18_anni_2025 * 100).round(1)
    out["ripartizione"] = [("Mezzogiorno" if r in SUD else ("Italia" if r == "ITALIA" else "Centro-Nord")) for r in out.index]
    out = out.reset_index().rename(columns={"index": "regione"}).sort_values("immatricolati_per_100_diciottenni")
    out.attrs["url"] = URL_IMM_NASCITA + " ; " + p.attrs["url"]
    out.attrs["nota"] = f"immatricolati non attribuiti a una regione: {int(non_mappati)}"
    return out


# --- 5. Costo di uno studente fuori sede (stima) -------------------------------------------------------------

def costo_fuori_sede(tasse: pd.DataFrame) -> pd.DataFrame:
    """[Stima] Costo annuo di uno studente fuori sede in un ateneo statale, per 11 mesi di affitto.
    Ipotesi dichiarate: stanza singola ai prezzi medi di annuncio (Immobiliare.it Insights, agosto 2026);
    vitto, trasporti locali, libri e spese personali 450 euro al mese (ipotesi GovernAI, da verificare con Eurostudent);
    due viaggi di andata e ritorno Sud-Nord al mese in media d'anno 60 euro (ipotesi). Tasse: media degli atenei statali
    del Centro-Nord per tutti gli iscritti (chi paga ne paga di più)."""
    t = tasse[(tasse.tipo == "statale") & (tasse.area == "Centro-Nord")].tassa_media_tutti_iscritti.iloc[0]
    righe = []
    for citta, stanza in [("media nazionale", 575), ("Milano", 704), ("Bologna", 585), ("Roma", 615)]:
        affitto = stanza * 11
        vita = 450 * 11
        viaggi = 60 * 11
        tot = affitto + vita + viaggi + t
        righe.append({"citta": citta, "affitto_stanza_mese": stanza, "affitto_anno": affitto, "vita_anno": vita,
                      "viaggi_anno": viaggi, "tasse_medie_statali_centronord": round(t), "costo_totale_anno": round(tot),
                      "borsa_minima_fuori_sede_2025_26": 7072.10,
                      "scoperto_per_un_borsista": round(tot - t - 7072.10),  # il borsista non paga le tasse
                      "costo_netto_detrazione_canone_19pct_max": round(tot - min(affitto, 2633) * 0.19)})
    return pd.DataFrame(righe)


# --- 6. Cifre trascritte -------------------------------------------------------------------------------------

def cifre_trascritte() -> pd.DataFrame:
    ISTAT = "https://www.istat.it/wp-content/uploads/2026/11/Report_LivelliRitorniOccupazionali_Anno-2025.pdf"
    ALMA = "https://www.almalaurea.it/document-download/sintesi-rapporto-almalaurea-2026-sui-percorsi-di-laurea"
    ANVUR = "https://www.universita.it/rapporto-anvur-2026-universita-italiana/"  # sintesi del Rapporto ANVUR 2026; rapporto: https://www.anvur.it/it/dati-e-pubblicazioni/rapporto-anvur
    MUR_FIS = "https://www.mur.gov.it/it/news/giovedi-12112026/universita-borse-di-studio-dal-mur-8458-milioni-di-euro-lanno-accademico"
    MUR_FIS25 = "https://www.orizzontescuola.it/universita-borse-di-studio-2025-26-in-arrivo-150-milioni-extra-dal-pnrr-il-fondo-complessivo-sale-a-708-milioni/"
    LOMB = "https://www.regione.lombardia.it/content/dam/rl/canali-tematici-servizi/03-istruzione-formazione-e-lavoro/06-universita-e-formazione-accademica/red-borse-di-studio-universitarie/allegati/DGR%206298%20Criteri%20e%20linee%20di%20finanziamento%20borse%20di%20studio%202026%202027.pdf"
    BORSE25 = "https://www.mur.gov.it/it/news/giovedi-20032025/universita-aumentano-gli-importi-delle-borse-di-studio-gli-studenti"
    BORSE26 = "https://www.pmi.it/?p=467391"
    NOTAX = "https://www.mur.gov.it/it/news/martedi-31082021/universita-pubblicato-il-decreto-ministeriale-gli-esoneri-dal-contributo"
    RSF = "https://www.mef.gov.it/export/sites/MEF/documenti-allegati/2025/RSF-2025-bis.pdf"
    SVIMEZ = "https://www.svimez.it/wp-content/uploads/2026/02/report_emgrazioni_informazioni_web_.pdf"
    CONSAP = "https://www.unimore.it/sites/default/files/2026-02/Fondo%20per%20lo%20Studio.pdf"
    IRFIS = "https://regione.sicilia.it/index%2Ephp/la-regione-informa/prestito-d-onore-inviate-irfis-458-domande-5-giorni"
    STANZE = "https://www.agi.it/economia/news/2026-08-12/affitto-stanze-studenti-38483571/"
    IZA = "https://repec.iza.org/dp12886.pdf"
    FG = "https://halshs.archives-ouvertes.fr/halshs-01155638v1/file/Fack_Grenet_2014.pdf"
    BAFOEG = "https://www.verbraucherzentrale.de/node/44033"
    ANDAL = "https://www.juntadeandalucia.es/organismos/universidadinvestigacioneinnovacion/areas/universidad/talento/paginas/guia-99.html"
    CDP = "https://www.cdp.it/resources/cms/documents/CDP_Brief_Student_housing_quale_futuro_tra_pubblico_e_privato.pdf"
    r = [
        # Origine familiare
        ("laureati_25_34_genitore_laureato", 66.8, "%", "2025", "ISTAT, Livelli di istruzione 2025, figli 25-34enni che vivono in famiglia, almeno un genitore laureato", ISTAT),
        ("laureati_25_34_genitore_diplomato", 41.6, "%", "2025", "ISTAT, Livelli di istruzione 2025", ISTAT),
        ("laureati_25_34_genitori_licenza_media", 12.9, "%", "2025", "ISTAT, Livelli di istruzione 2025 (ragazze 17,5%, ragazzi meno del 10%)", ISTAT),
        ("laureati_25_34_mezzogiorno", 26.5, "%", "2025", "ISTAT, Livelli di istruzione 2025 (Centro 34,5, Nord 33,0)", ISTAT),
        ("laureati_25_34_stranieri", 12.5, "%", "2025", "ISTAT, Livelli di istruzione 2025 (italiani 34,0)", ISTAT),
        ("terziario_ciclo_breve_quota_titoli_italia", 1.0, "% meno di", "2025", "ISTAT, Livelli di istruzione 2025 (Spagna 29,2, Francia 22,5)", ISTAT),
        ("laureati_almeno_un_genitore_laureato", 34.7, "%", "2025", "AlmaLaurea, Percorsi di laurea 2026 (28,5% nel 2015; 35,6% esclusi i telematici)", ALMA),
        ("laureati_ciclo_unico_genitore_laureato", 46.3, "%", "2025", "AlmaLaurea 2026 (primo livello 32,4)", ALMA),
        ("padri_dei_laureati_con_laurea", 21.1, "%", "2025", "AlmaLaurea 2026 (uomini 45-64 anni nella popolazione 15,1)", ALMA),
        ("laureati_origine_sociale_elevata", 22.4, "%", "2025", "AlmaLaurea 2026 (ciclo unico 32,3)", ALMA),
        ("laureati_origine_esecutiva", 23.3, "%", "2025", "AlmaLaurea 2026 (ciclo unico 17,2)", ALMA),
        ("laureati_con_borsa_di_studio", 28.8, "%", "2025", "AlmaLaurea 2026 (ciclo unico 22,6; primo livello 29,4)", ALMA),
        ("laureati_alloggio_dsu", 4.2, "%", "2025", "AlmaLaurea 2026 (contributo affitto 10,3)", ALMA),
        ("laureati_lavoratori_studenti", 11.3, "%", "2025", "AlmaLaurea 2026 (lavoro continuativo a tempo pieno; con qualsiasi lavoro 68,0)", ALMA),
        ("ritardo_in_piu_senza_borsa", 10.8, "% di tempo in più", "2025", "AlmaLaurea 2026, modello sulla durata degli studi", ALMA),
        ("ritardo_in_piu_lavoratori_studenti", 27.6, "% di tempo in più", "2025", "AlmaLaurea 2026", ALMA),
        ("laureati_studio_vicino_casa", 68.4, "%", "2025", "AlmaLaurea 2026 (al più provincia limitrofa al diploma; 73,7 nel 2015)", ALMA),
        ("tasso_passaggio_universita", 52.4, "%", "2023", "ISTAT citato da AlmaLaurea 2026", ALMA),
        ("iscritti_idonei_borsa_2023_24", 16.8, "% degli iscritti", "2023/24", "Osservatorio regionale per l'università del Piemonte citato da AlmaLaurea 2026", ALMA),
        # Abbandoni e telematiche
        ("abbandono_1_2_anno_statali", 13.3, "%", "2024/25", "ANVUR, Rapporto 2026, triennali (sintesi Università.it)", ANVUR),
        ("abbandono_1_2_anno_non_statali", 6.4, "%", "2024/25", "ANVUR, Rapporto 2026", ANVUR),
        ("abbandono_1_2_anno_telematiche", 18.8, "%", "2024/25", "ANVUR, Rapporto 2026", ANVUR),
        ("coorte_2018_abbandoni_6_anni", 26.4, "%", "2018/19", "ANVUR, Rapporto 2026 (laureati 62,7)", ANVUR),
        ("quota_iscritti_telematiche", 15.0, "%", "2024/25", "ANVUR, Rapporto 2026 (6,8 nel 2018/19)", ANVUR),
        ("immatricolati_telematiche_residenti_sud", 43.0, "%", "2024/25", "SVIMEZ, Un Paese, due emigrazioni (febbraio 2026), p. 13", SVIMEZ),
        # Mobilità Sud-Nord
        ("diplomati_sud_iscritti_centronord", 69995, "iscritti", "2024/25", "SVIMEZ, Un Paese, due emigrazioni, tab. 2 (13,4% di 521.048)", SVIMEZ),
        ("immatricolati_sud_centronord_2021", 24000, "immatricolati", "2021/22", "SVIMEZ 2026 (17.000 nel 2024/25)", SVIMEZ),
        ("costo_emigrazione_laureati_sud", 6.8, "mld euro/anno", "2026", "SVIMEZ 2026, valore del capitale umano dei laureati emigrati verso il Centro-Nord (estero 1,1)", SVIMEZ),
        # Borse, soglie, fondi
        ("soglia_isee_borsa_2025_26", 27948.60, "euro", "2025/26", "MUR, DD 180/2025 (ISPE 60.757,87)", BORSE25),
        ("soglia_isee_borsa_2026_27", 28339.88, "euro", "2026/27", "MUR, DD 176/2026 (ISPE 61.608,48)", BORSE26),
        ("borsa_minima_fuori_sede_2025_26", 7072.10, "euro", "2025/26", "MUR, DD 181/2025 (pendolari 4.132,85)", BORSE25),
        ("borsa_minima_fuori_sede_2026_27", 7171.11, "euro", "2026/27", "MUR, DD 175/2026 (pendolari 4.190,71; in sede 2.890,16)", BORSE26),
        ("fis_2026_27", 845.8, "mln euro", "2026/27", "MUR, comunicato 12/11/2026 (+19,5%; 307,8 nel 2020)", MUR_FIS),
        ("fis_2025_26", 708.0, "mln euro", "2025/26", "stampa su riparto MUR, di cui 150 PNRR", MUR_FIS25),
        ("fis_incremento_strutturale_dal_2026", 250.0, "mln euro/anno", "2026", "L. di bilancio 2026, art. 1 c. 713, citata da Regione Lombardia DGR 6298", LOMB),
        ("borse_2024_25", 299618, "borse", "2024/25", "MUR, comunicato 12/11/2026 (99,8% degli idonei; 244.171 nel 2020/21)", MUR_FIS),
        ("cofinanziamento_regionale_minimo", 40.0, "% del FIS", "2026", "MUR, comunicato 12/11/2026", MUR_FIS),
        ("no_tax_area_isee", 22000, "euro", "dal 2021/22", "DM 1014/2021: esonero totale fino a 22.000; riduzioni 80-50-25-10% fino a 30.000", NOTAX),
        ("detrazione_spese_istruzione_costo", 737.2, "mln euro", "2025", "MEF, Rapporto spese fiscali 2025, n. 277 (scuola e università; 4.435.926 beneficiari)", RSF),
        ("detrazione_canoni_fuori_sede_costo", 103.2, "mln euro", "2025", "MEF, Rapporto spese fiscali 2025, n. 279 (278.429 beneficiari, 370,5 euro in media)", RSF),
        ("posti_letto_pubblici_pre_pnrr", 62000, "posti", "2019", "CDP, marzo 2022 (meno dell'8% di 830.000 fuori sede)", CDP),
        # Prestiti
        ("prestito_fondo_studio_massimo_italia", 50000, "euro", "2026", "Fondo per lo studio (Consap), DI 17/11/2025: garanzia statale fino al 70%, 18-40 anni, requisito di voto, rimborso 3-15 anni", CONSAP),
        ("prestito_irfis_sicilia_massimo", 10000, "euro", "2026", "Regione Siciliana-IRFIS, tasso zero, 458 domande in 5 giorni", IRFIS),
        # Affitti stanze
        ("stanza_singola_media_italia", 575, "euro/mese", "ago 2026", "Immobiliare.it Insights (stampa; -6,2% in un anno)", STANZE),
        ("stanza_singola_milano", 704, "euro/mese", "ago 2026", "Immobiliare.it Insights (stampa)", STANZE),
        # Valutazioni
        ("effetto_borsa_abbandono_primo_anno", 33.0, "% dei borsisti che avrebbe lasciato", "2003-2013", "Modena, Rettore e Tanzi, IZA DP 12886 (2020), dati di tutti gli atenei", IZA),
        ("effetto_bourse_francia_iscrizione", 5.0, "punti % fino a", "2008-2010", "Fack e Grenet, AEJ Applied 2015: 1.500 euro l'anno aumentano iscrizione, permanenza e laurea", FG),
        ("bafoeg_massimo_mensile", 992, "euro/mese", "2025/26", "BAföG (Germania): metà prestito senza interessi, rimborso massimo 10.010 euro", BAFOEG),
        ("andalucia_bonifica_crediti", 99, "% dei crediti superati", "dal 2017/18", "Junta de Andalucía: matrícula gratuita dal 2° anno per i crediti superati al primo tentativo", ANDAL),
    ]
    return pd.DataFrame(r, columns=["indicatore", "valore", "unita", "periodo", "fonte", "url"])


# --- main ----------------------------------------------------------------------------------------------------

def main() -> int:
    errori = []

    def passo(nome, f):
        try:
            return f()
        except Exception as e:  # un passo fallito non blocca gli altri
            errori.append(nome)
            print(f"ERRORE in {nome}: {e.__class__.__name__}: {e}")
            return None

    d = passo("laureati_ue", laureati_ue)
    if d is not None:
        salva(d, "05e_laureati_25_34_ue", "Eurostat edat_lfse_03", d.attrs.get("url", ""), area=AREA)
        print(d[(d.sex == "T") & (d.time.astype(int) >= 2024)].to_string(index=False))
    d = passo("laureati_regioni", laureati_regioni)
    if d is not None:
        salva(d, "05e_laureati_25_34_regioni", "Eurostat edat_lfse_04 (NUTS 2)", d.attrs["url"], area=AREA)
        print(d[["regione", "2015", "2025", "variazione_2015_2025_punti"]].to_string(index=False))

    s = passo("dsu_serie", dsu_serie)
    if s is not None:
        salva(s, "05e_dsu_serie", FONTE_DSU + ", numero di interventi 2015/16-2024/25 (corsi di laurea)", s.attrs["url"], area=AREA,
              nota="tutti gli istituti (atenei e AFAM); valori negativi del MUR = dato mancante")
        print(s.to_string(index=False))

    at = passo("anagrafica atenei", iscritti_atenei)
    if at is not None:
        atenei, _ = at
        r = passo("dsu_regioni", lambda: dsu_regioni(atenei))
        if r is not None:
            salva(r, "05e_dsu_regioni", FONTE_DSU + " 2024/25 (solo atenei) e iscritti 2024/25", r.attrs["url"], area=AREA,
                  nota="spesa anno solare 2024; posti alloggio al 1/11/2025 di tutti gli enti DSU; denominatore: iscritti agli atenei non telematici della regione")
            print(r[["regione", "idonei", "borse_concesse", "idonei_per_100_iscritti", "spesa_borse_mln", "quota_spesa_borse_fondi_ue_pct",
                     "domande_alloggio", "alloggi_assegnati", "posti_alloggio_enti_dsu", "prestiti_concessi"]].to_string(index=False))
        c = passo("contribuzione", lambda: contribuzione(atenei))
        if c is not None:
            agg, es, cl = c
            salva(agg, "05e_tasse_medie", FONTE_TC + ", contribuzione media per ateneo, media ponderata per iscritti", agg.attrs["url"], area=AREA)
            salva(es, "05e_esoneri_totali", FONTE_TC + ", esoneri totali per motivo", es.attrs["url"], area=AREA,
                  nota="iscritti ai corsi di laurea di tutti gli atenei, telematici compresi")
            salva(cl, "05e_classi_contribuzione", FONTE_TC + ", studenti per classe di importo", cl.attrs["url"], area=AREA,
                  nota="esclusi gli esonerati totali")
            print(agg.to_string(index=False)); print(es.to_string(index=False))
            costo = costo_fuori_sede(agg)
            salva(costo, "05e_costo_fuori_sede", "Stima GovernAI su MUR-USTAT, Immobiliare.it Insights e ipotesi dichiarate",
                  agg.attrs["url"], area=AREA, nota="vedi docstring di costo_fuori_sede(): vitto e spese 450 euro/mese e viaggi 60 euro/mese sono ipotesi")
            print(costo.to_string(index=False))
        m = passo("mobilita", lambda: mobilita(atenei))
        if m is not None:
            salva(m, "05e_mobilita_regioni", "MUR-USTAT, iscritti per ateneo, residenza e sede del corso, a.a. 2025/26 (atenei non telematici)",
                  URL_ISCR_RES, area=AREA)
            print(m.to_string(index=False))

    i = passo("immatricolazione_giovani", immatricolazione_giovani)
    if i is not None:
        salva(i, "05e_immatricolazione_18enni", "Stima GovernAI su MUR-USTAT (immatricolati per anno di nascita) ed Eurostat demo_r_d2jan",
              i.attrs["url"], area=AREA, nota=i.attrs["nota"] + "; include gli atenei telematici")
        print(i.to_string(index=False))

    t = cifre_trascritte()
    salva(t, "05e_cifre_trascritte", "Documenti ufficiali e studi (vedi colonna fonte)", "vedi colonna url", area=AREA)
    print(f"cifre trascritte: {len(t)}")
    if errori:
        print("passi non riusciti:", ", ".join(errori))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
