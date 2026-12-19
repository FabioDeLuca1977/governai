"""Numeri di contesto per la pagina «Promesse mantenute?» (regola: temi/mantenute_regola.md, sezioni 4 e 5).

Crea tre file:
  - 14_indicatori: una riga per serie, territorio e anno (cuneo fiscale, ticket, gas, nidi, nascite, minori non accompagnati);
  - 14_gas_concessioni: gas prodotto ogni anno da ogni concessione, per vedere quali giacimenti sono nuovi o ripartiti dopo il 2022;
  - 14_gas_riepilogo: gas dei giacimenti nuovi e di tutti gli altri, e gli stessi mesi dell'ultimo anno e di quello prima.

Attenzioni:
  - gli euro dei ticket sono anche a prezzi dell'ultimo anno (indice armonizzato dei prezzi, Eurostat);
  - il gas prodotto viene dal ministero, giacimento per giacimento; i dati mensili di Eurostat per il 2025 danno un valore più alto
    (3.427 milioni di metri cubi invece di 3.233) e i bilanci annuali di Eurostat valori più bassi: si usa la fonte nazionale;
  - i posti nei nidi e i minori presenti sono trascritti dai rapporti Istat e del Ministero del Lavoro, che non danno un file;
  - Eurostat dal 2023 conta tra le linee veloci anche tratte prima classificate in altro modo: quei chilometri non sono usati.
Un numero che cambia dopo una legge non prova che sia effetto della legge.
"""
from __future__ import annotations

import io
import re

import pandas as pd
import requests

from fonti import SERIE, _get, eurostat, salva, scarica

AREA = "14"
RGS = ("https://www.rgs.mef.gov.it/_Documenti/VERSIONE-I/Attivit--i/Spesa-soci/Attivit-monitoraggio-RGS/2026/"
       "IMDSS-RS2026-TAVOLE.xlsx")
OCSE = ("https://sdmx.oecd.org/public/rest/data/OECD.CTP.TPS,DSD_TAX_WAGES_COMP@DF_TW_COMP,2.1/"
        "ITA+EU22OECD.........?startPeriod=2015&format=csvfilewithlabels")
GAS = "https://unmig.mase.gov.it/wp-content/uploads/dati/produzione/produzione-2026.csv"
BDAP = "https://bdap-opendata.rgs.mef.gov.it/SpodCkanApi/api/3/action/package_search?q=rendiconto%20pubblicato%20elaborabile&rows=100"
DUMP = "https://bdap-opendata.rgs.mef.gov.it/SpodCkanApi/api/3/datastore/dump/"
RENDICONTI = {2023: DUMP + "57ef91e8-960f-4937-8669-e30998e69bff.csv", 2024: DUMP + "940dd84e-6b32-4286-a3a3-2bbd74d96c4e.csv",
              2025: DUMP + "a7625ae5-79f7-41c5-b7ca-2e45dc40ea21.csv"}
NIDI = {  # anno educativo che inizia nell'anno indicato: posti autorizzati ogni 100 bambini di 0-2 anni
    2019: (27.1, "https://www.istat.it/it/files/2022/10/report-asili-nido-2020-2021.pdf"),
    2020: (27.2, "https://www.istat.it/it/files/2022/10/report-asili-nido-2020-2021.pdf"),
    2021: (28.0, "https://www.istat.it/it/files/2023/11/REPORT-ASILI2021-2022.pdf"),
    2023: (31.6, "https://www.istat.it/wp-content/uploads/2026/02/REPORT_OFFERTA-DI-NIDI-E-SERVIZI-INTEGRATIVI-PER-LA-PRIMA-INFANZIA.pdf"),
}
SEMESTRALE = ("https://www.lavoro.gov.it/documenti-e-norme/studi-e-statistiche/"
              "rapporto-di-approfondimento-semestrale-sulla-presenza-dei-msna-31122025")
MINORI = {  # presenti al 31 dicembre
    2022: (20089, "https://lavoro.gov.it/temi-e-priorita/immigrazione/focus-on/minori-stranieri/Documents/Report-MSNA-mese-dicembre-2022-ENG.pdf"),
    2023: (23226, "https://www.camera.it/temiap/2025/07/22/OCD177-8275.pdf"),
    2024: (18625, SEMESTRALE),
    2025: (17011, SEMESTRALE),
}
righe: list[dict] = []


def aggiungi(serie: str, geo: str, anno: int, valore: float, unita: str, fonte: str, url: str, flag: str = "") -> None:
    righe.append({"serie": serie, "geo": geo, "anno": int(anno), "valore": valore, "unita": unita, "flag": flag, "fonte": fonte, "url": url})


def da_eurostat(serie: str, unita: str, tavola: str, **filtri) -> None:
    d = eurostat(tavola, **filtri)
    for r in d.itertuples():
        aggiungi(serie, "UE" if r.geo == "EU27_2020" else r.geo, r.time, r.valore, unita, f"Eurostat {tavola}", d.attrs["url"], r.flag)


def cuneo() -> None:
    d = pd.read_csv(io.StringIO(_get(OCSE, timeout=300).text))
    d = d[(d.MEASURE == "AV_TW") & (d.HOUSEHOLD_TYPE == "S_C0") & d.INCOME_PRINCIPAL.isin(["AW67", "AW100"])]
    for r in d.drop_duplicates(["REF_AREA", "INCOME_PRINCIPAL", "TIME_PERIOD"]).itertuples():
        nome = "cuneo_salario_medio" if r.INCOME_PRINCIPAL == "AW100" else "cuneo_salario_basso"
        aggiungi(nome, "IT" if r.REF_AREA == "ITA" else "UE22", r.TIME_PERIOD, round(r.OBS_VALUE, 2), "% del costo del lavoro",
                 "OCSE, Taxing Wages, persona sola senza figli", OCSE)


def prezzi_annui() -> dict[int, float]:
    d = eurostat("prc_hicp_aind", geo="IT", unit="INX_A_AVG", coicop="CP00", since="2016")
    return {int(a): v for a, v in zip(d.time, d.valore)}


def ticket() -> None:
    import openpyxl

    foglio = openpyxl.load_workbook(scarica(RGS, "14_rgs_spesa_sanitaria_2026.xlsx"), data_only=True, read_only=True)["Tab. 4.12"]
    tab = [r for r in foglio.iter_rows(max_row=30, max_col=15, values_only=True) if r[1]]
    p = prezzi_annui()
    totale: dict[int, float] = {}
    anni: dict[int, int] = {}
    for r in tab:
        if str(r[1]).startswith("Compartecipazione"):
            anni = {i: int(str(x).strip("*")) for i, x in enumerate(r) if i > 1 and x}
        elif r[1] == "TOTALE":
            for i, a in anni.items():
                totale[a] = totale.get(a, 0) + r[i]
    ultimo = max(a for a in totale if a in p and a < max(totale))  # l'ultimo anno della tavola non è completo
    assert 2022 in totale and ultimo >= 2025, "tavola RGS cambiata"
    for a, v in sorted(totale.items()):
        if a <= ultimo:
            fl = "p" if a == 2025 else ""
            aggiungi("ticket_mld", "IT", a, round(v, 3), "miliardi di euro", "RGS, Monitoraggio della spesa sanitaria 2026, tab. 4.12", RGS, fl)
            aggiungi("ticket_mld_reali", "IT", a, round(v * p[ultimo] / p[a], 3), f"miliardi di euro a prezzi {ultimo}",
                     "RGS, tab. 4.12, ed Eurostat prc_hicp_aind", RGS, fl)


def gas_riepilogo(d: pd.DataFrame, nuove: set[str]) -> None:
    """Giacimenti nuovi e tutti gli altri: anni completi dal 2022, poi gli stessi mesi dell'ultimo anno (parziale) e di quello prima."""
    mesi = list(d.columns[6:18])
    tot = d.groupby("Anno")[mesi].sum()
    ultimo = int(tot.index.max())
    fatti = [m for m in mesi if tot.loc[ultimo, m] > 0]
    gruppi = {"totale": d, "giacimenti nuovi": d[d.Titolo.isin(nuove)], "tutti gli altri": d[~d.Titolo.isin(nuove)], **{t: d[d.Titolo == t] for t in sorted(nuove)}}
    out = []
    for nome, g in gruppi.items():
        for anno in range(2022, ultimo + 1):
            if (tot.loc[anno] > 0).all():
                out.append({"gruppo": nome, "anno": anno, "periodo": "anno intero", "milioni_m3": g[g.Anno == anno][mesi].sum().sum() / 1e6})
        if len(fatti) < 12:
            periodo = f"{fatti[0]}-{fatti[-1]}".lower()
            out += [{"gruppo": nome, "anno": a, "periodo": periodo, "milioni_m3": g[g.Anno == a][fatti].sum().sum() / 1e6} for a in (ultimo - 1, ultimo)]
    out = pd.DataFrame(out).round({"milioni_m3": 1})
    salva(out, "14_gas_riepilogo", "MASE, UNMIG, produzione nazionale di idrocarburi", GAS, area=AREA,
          nota="Milioni di metri cubi; nuovi = mai produttivi dal 2004 al 2022; G.C 1.AG è Argo-Cassiopea")
    print(out.to_string())


def gas() -> None:
    d = pd.read_csv(scarica(GAS, "14_gas_concessioni.csv"), sep=";", encoding="utf-8-sig")
    d = d[d.Minerale == "Gas"]
    c = d.groupby(["Titolo", "Anno"], as_index=False).Totale.sum().rename(columns={"Titolo": "concessione", "Anno": "anno"})
    c["milioni_m3"] = (c.pop("Totale") / 1e6).round(3)
    prima = c[c.anno <= 2022].groupby("concessione").milioni_m3.sum()
    nel_2022 = c[c.anno == 2022].set_index("concessione").milioni_m3
    c["tipo"] = [
        "nuova" if prima.get(t, 0) == 0 else "ripartita" if nel_2022.get(t, 0) == 0 and prima.get(t, 0) > 0 else "gia_attiva" for t in c.concessione]
    dopo = c[c.anno > 2022].groupby("concessione").milioni_m3.sum()
    c = c[(c.anno >= 2015) & c.concessione.map(dopo).fillna(0).gt(0) | (c.anno >= 2015) & (c.tipo == "gia_attiva")]
    salva(c.sort_values(["concessione", "anno"]), "14_gas_concessioni", "MASE, UNMIG, produzione nazionale di idrocarburi", GAS, area=AREA,
          nota="Gas per concessione e anno, milioni di metri cubi; nuova = mai produttiva dal 2004 al 2022, ripartita = ferma nel 2022; "
               "l'ultimo anno è parziale")
    print(c[c.tipo != "gia_attiva"].pivot_table(index=["tipo", "concessione"], columns="anno", values="milioni_m3").round(1).to_string())

    gas_riepilogo(d, set(c[c.tipo == "nuova"].concessione))

    tot = d.groupby("Anno")[list(d.columns[6:18])].sum()  # i dodici mesi
    anni = tot[(tot > 0).all(axis=1)].sum(axis=1) / 1e6  # solo anni completi
    m = eurostat("nrg_cb_gasm", geo="IT", nrg_bal="IC_OBS", unit="MIO_M3", siec="G3000", since="2014-01")
    m["anno"] = m.time.str[:4].astype(int)
    consumi = m.groupby("anno").valore.agg(["sum", "count"]).query("count == 12")["sum"]
    for a, v in anni.items():
        if a >= 2012:
            aggiungi("gas_prodotto", "IT", a, round(v), "milioni di metri cubi", "MASE, UNMIG, produzione nazionale di idrocarburi", GAS)
            if a in consumi:
                aggiungi("gas_quota_consumi", "IT", a, round(100 * v / consumi[a], 2), "% del gas consumato",
                         "MASE, UNMIG, ed Eurostat nrg_cb_gasm (consumi)", m.attrs["url"])


def fondo_minori() -> None:
    """Fondo per l'accoglienza dei minori stranieri non accompagnati (Interno, capitolo 2353) nei rendiconti dello Stato."""
    indirizzi = dict(RENDICONTI)
    try:
        for x in _get(BDAP, timeout=120).json()["result"]["results"]:
            m = re.fullmatch(r"spd_rnd_spe_elb_cap_01_(\d{4})", x["name"])
            if m and int(m[1]) >= 2018:
                indirizzi[int(m[1])] = next(r["url"] for r in x["resources"] if "datastore/dump" in (r.get("url") or "")).replace("http://", "https://")
    except ValueError:  # portale in manutenzione: risponde con una pagina invece dei dati
        print("attenzione: catalogo OpenBDAP non disponibile, restano solo gli anni con indirizzo noto")
    vecchi = SERIE / "14_indicatori.csv"
    vecchi = pd.read_csv(vecchi, keep_default_na=False) if vecchi.exists() else pd.DataFrame(columns=["serie", "anno"])
    p = prezzi_annui()
    ultimo = max(p)
    for anno, url in sorted(indirizzi.items()):
        nome = f"00b_openbdap_rendiconto_{anno}_spese_capitolo.csv"
        try:
            corpo = scarica(url, nome).read_bytes()
        except requests.RequestException:
            prima = vecchi[vecchi.serie.str.startswith("fondo_minori") & (vecchi.anno == anno)]
            righe.extend(prima.to_dict("records"))
            print(f"attenzione: rendiconto {anno} non disponibile, righe tenute dall'ultima volta: {len(prima)}")
            continue
        d = pd.read_csv(io.BytesIO(corpo), sep=";", dtype=str, encoding="latin-1")
        d = d[(d["Numero Capitolo di Spesa"] == "2353") & d["Capitolo di Spesa"].str.contains("MINORI STRANIERI NON ACCOMPAGNATI", na=False)]
        if d.empty:
            print("capitolo 2353 assente nel", anno)
            continue
        for serie, colonna in (("fondo_minori_stanziato", "Previsioni Definitive CP"), ("fondo_minori_pagato", "Pagato CS")):
            v = pd.to_numeric(d[colonna]).sum() / 1e6
            aggiungi(serie, "IT", anno, round(v, 1), "milioni di euro", "RGS, OpenBDAP, rendiconto dello Stato, capitolo 2353", url)
            if anno in p:
                aggiungi(serie + "_reali", "IT", anno, round(v * p[ultimo] / p[anno], 1), f"milioni di euro a prezzi {ultimo}",
                         "RGS, OpenBDAP, capitolo 2353, ed Eurostat prc_hicp_aind", url)


def main() -> None:
    cuneo()
    ticket()
    gas()
    fondo_minori()
    for a, (v, u) in NIDI.items():
        aggiungi("posti_nido", "IT", a, v, "posti ogni 100 bambini di 0-2 anni", "Istat, nidi e servizi integrativi (trascritto)", u)
    d = eurostat("ilc_caindformal", geo=["IT", "EU27_2020"], age="Y_LT3", duration=["H1-29", "H_GE30"], since="2015")
    for (g, a), x in d.groupby(["geo", "time"]):
        if len(x) == 2:
            aggiungi("bambini_al_nido", "UE" if g == "EU27_2020" else g, a, round(x.valore.sum(), 1), "% dei bambini sotto i 3 anni", "Eurostat ilc_caindformal",
                     d.attrs["url"], "".join(sorted(set("".join(x.flag)))))
    da_eurostat("nascite", "nati vivi", "demo_gind", geo="IT", indic_de="LBIRTH", since="2012")
    for a, (v, u) in MINORI.items():
        aggiungi("minori_presenti", "IT", a, v, "minori presenti al 31 dicembre", "Ministero del Lavoro (trascritto)", u)
    out = pd.DataFrame(righe).sort_values(["serie", "geo", "anno"])
    assert out.valore.notna().all() and not out.duplicated(["serie", "geo", "anno"]).any()
    salva(out, "14_indicatori", "Eurostat, OCSE, RGS, MASE, Istat, Ministero del Lavoro (fonte di ogni riga nel file)", "https://ec.europa.eu/eurostat/", area=AREA,
          nota="Numeri di contesto per le promesse mantenute; flag: p = provvisorio, b = rottura di serie, e = stima")
    print(out[out.anno >= 2021].pivot_table(index=["serie", "geo"], columns="anno", values="valore").to_string())


if __name__ == "__main__":
    main()
