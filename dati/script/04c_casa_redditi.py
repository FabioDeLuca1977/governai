"""Area 04c (casa): quanto guadagni conta per la casa. Chi riesce a pagarla e chi riceve i soldi pubblici per l'abitazione.

Cinque blocchi:
1. Eurostat EU-SILC (scaricati in diretta, Italia e UE27, 2010-2025): sovraccarico del costo abitativo per quintile di
   reddito (ilc_lvho07b) e per condizione di povertà (ilc_lvho07a), arretrati su affitto o mutuo (ilc_mdes06) e bollette
   (ilc_mdes07), sovraffollamento per quintile (ilc_lvho05q), casa non riscaldata (ilc_mdes01), titolo di godimento per
   condizione di povertà (ilc_lvho02), quota del costo abitativo e dell'affitto sul reddito (ilc_mded01, ilc_mded02),
   povertà dopo le spese per la casa (ilc_li45), età di uscita dalla famiglia d'origine (yth_demo_030), numero di
   famiglie (lfst_hhnhtych). Tassi sui mutui per la casa (BCE, MIR) Italia e area euro.
2. Banca d'Italia, Indagine sui bilanci delle famiglie 2022 (microdati, archivio annuale ASCII): titolo di godimento per
   decile di reddito equivalente, affittuari con canone oltre il 30% e il 40% del reddito per quintile (con il numero di
   famiglie riportato alla popolazione), uso delle detrazioni edilizie per quintile.
3. MEF-Dipartimento delle finanze, dichiarazioni IRPEF 2024 (anno d'imposta 2023) per classe di reddito complessivo:
   detrazioni edilizie, interessi sul mutuo, detrazione per l'affitto, deduzione per l'abitazione principale,
   base della cedolare secca.
4. Calcolo GovernAI: come si ripartiscono tra i contribuenti più poveri (40% più basso) e più ricchi (20% più alto) le
   agevolazioni fiscali per la casa del Rapporto spese fiscali 2025 e i fondi diretti per chi è in affitto. Le ipotesi
   sono scritte nella colonna «metodo» di ogni riga.
5. Trascrizioni a mano (fondi per l'affitto, sfratti, Fondo prima casa Consap, povertà energetica, Superbonus):
   ogni riga ha fonte, URL e nota. Le cifre marcate «stampa» vengono da articoli che citano la fonte originale.

Esecuzione: python 04c_casa_redditi.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive in dati/serie (registro _registro_04c.csv; serve la connessione, circa 1 minuto):
- scaricate: 04c_sovraccarico_quintili, 04c_sovraccarico_poverta, 04c_arretrati_affitto_mutuo, 04c_arretrati_bollette,
  04c_sovraffollamento_quintili, 04c_casa_fredda_poverta, 04c_titolo_godimento_poverta, 04c_quota_costo_abitativo,
  04c_quota_affitto, 04c_poverta_dopo_casa, 04c_eta_uscita_famiglia, 04c_giovani_con_genitori, 04c_tassi_mutui,
  04c_df_agevolazioni_casa_classi;
- calcolate dai microdati: 04c_ibf_titolo_decili, 04c_ibf_affittuari_sovraccarico, 04c_ibf_costo_tetto_affitto,
  04c_ibf_agevolazioni_quintili;
- calcolata con ipotesi: 04c_spesa_casa_distribuzione;
- trascritte: 04c_fondi_affitto, 04c_sfratti, 04c_cifre_trascritte.
Il sovraccarico per titolo di godimento (ilc_lvho07c) è già nella serie 04_sovraccarico_costo_abitativo_per_titolo.
"""
from __future__ import annotations

import io
import re
import sys
import zipfile

import numpy as np
import pandas as pd
import requests

from fonti import eurostat, salva

AREA = "04c"
GEO = ["IT", "EU27_2020"]
UA = {"User-Agent": "Mozilla/5.0 (GovernAI ricerca)"}
ANNI = ["2010", "2015", "2019", "2022", "2023", "2024", "2025"]

# --- 1. Eurostat e BCE ------------------------------------------------------------------------------------------


def _es(nome: str, ds: str, dim: list[str], nota: str, **filtri) -> pd.DataFrame:
    d = eurostat(ds, since="2010", geo=GEO, **filtri)
    p = d.pivot_table(index=["geo"] + dim, columns="time", values="valore").reset_index()
    f = d[d.flag != ""].assign(fl=lambda g: g.time + ":" + g.flag)
    if len(f):
        fl = f.groupby(["geo"] + dim).fl.agg(", ".join).reset_index().rename(columns={"fl": "flag"})
        p = p.merge(fl, on=["geo"] + dim, how="left")
        p["flag"] = p.flag.fillna("")
    else:
        p["flag"] = ""
    p.attrs["aggiornato"] = d.attrs.get("aggiornato", "")
    salva(p, nome, f"Eurostat, EU-SILC ({ds})", d.attrs["url"], nota, area=AREA)
    cols = ["geo"] + dim + [a for a in ANNI if a in p.columns]
    print(f"\n== {nome}\n" + p[cols].to_string(index=False))
    return p


def eurostat_casa() -> dict:
    out = {}
    out["q"] = _es("04c_sovraccarico_quintili", "ilc_lvho07b", ["quant_inc"],
                   "% persone con costo abitativo (al netto dei sussidi per la casa) oltre il 40% del reddito disponibile, "
                   "per quintile di reddito equivalente. In Italia il costo comprende solo gli interessi del mutuo, non il capitale.",
                   unit="PC")
    _es("04c_sovraccarico_poverta", "ilc_lvho07a", ["rskpovth"],
        "% persone in sovraccarico; B_60 = sotto la soglia di povertà (60% del reddito mediano)", age="TOTAL", sex="T")
    _es("04c_arretrati_affitto_mutuo", "ilc_mdes06", ["rskpovth"],
        "% persone in famiglie con arretrati su affitto o mutuo negli ultimi 12 mesi", hhcomp="TOTAL")
    _es("04c_arretrati_bollette", "ilc_mdes07", ["rskpovth"],
        "% persone in famiglie con arretrati sulle bollette negli ultimi 12 mesi", hhcomp="TOTAL")
    _es("04c_sovraffollamento_quintili", "ilc_lvho05q", ["quant_inc"],
        "% persone in abitazioni sovraffollate (definizione Eurostat), per quintile di reddito", unit="PC")
    _es("04c_casa_fredda_poverta", "ilc_mdes01", ["rskpovth"],
        "% persone che non riescono a riscaldare adeguatamente la casa", hhcomp="TOTAL")
    out["t"] = _es("04c_titolo_godimento_poverta", "ilc_lvho02", ["rskpovth", "tenure"],
                   "% persone per titolo di godimento. Nel 2025 per l'Italia i proprietari con mutuo salgono da 12,7 a 17,3 "
                   "e gli affittuari a prezzo di mercato scendono da 16,0 a 13,6 senza segnalazione di rottura: da verificare",
                   hhcomp="TOTAL")
    _es("04c_quota_costo_abitativo", "ilc_mded01", ["rskpovth"],
        "costo abitativo in % del reddito disponibile (media)", hhcomp="TOTAL")
    _es("04c_quota_affitto", "ilc_mded02", ["rskpovth"],
        "affitto in % del reddito disponibile, solo famiglie in affitto (media)", hhcomp="TOTAL")
    _es("04c_poverta_dopo_casa", "ilc_li45", ["age"],
        "% persone sotto il 60% del reddito mediano dopo aver tolto le spese per la casa", sex="T")
    _es("04c_eta_uscita_famiglia", "yth_demo_030", ["sex"], "età media stimata all'uscita dalla famiglia d'origine")
    _es("04c_giovani_con_genitori", "ilc_lvps08", ["age"],
        "% giovani che vivono con i genitori", sex="T", age=["Y18-34", "Y25-29", "Y25-34"])
    fam = eurostat("lfst_hhnhtych", since="2022", geo="IT", agechild="TOTAL", n_child="TOTAL", phhcomp="TOTAL", unit="THS_HH")
    out["famiglie_2022"] = float(fam.loc[fam.time == "2022", "valore"].iloc[0]) * 1000
    return out


ECB = "https://data-api.ecb.europa.eu/service/data/MIR/{k}?format=csvdata&startPeriod=2010-01"
SERIE_BCE = {"M.IT.B.A2C.AM.R.A.2250.EUR.N": "Italia, nuovi mutui per la casa, tasso medio (TAN)",
             "M.U2.B.A2C.AM.R.A.2250.EUR.N": "Area euro, nuovi mutui per la casa, tasso medio (TAN)",
             "M.IT.B.A2C.F.R.A.2250.EUR.N": "Italia, nuovi mutui per la casa a tasso variabile o fisso fino a 1 anno"}


def tassi_mutui() -> None:
    righe = []
    for k, nome in SERIE_BCE.items():
        r = requests.get(ECB.format(k=k), headers=UA, timeout=120)
        r.raise_for_status()
        d = pd.read_csv(io.StringIO(r.text))
        d["anno"] = d.TIME_PERIOD.str[:4]
        a = d.groupby("anno").OBS_VALUE.mean().round(2)
        righe.append({"serie": nome, "codice": k, **a.to_dict(), "ultimo_mese": d.TIME_PERIOD.iloc[-1],
                      "ultimo_valore": d.OBS_VALUE.iloc[-1]})
    out = pd.DataFrame(righe)
    salva(out, "04c_tassi_mutui", "BCE, statistiche sui tassi d'interesse bancari (MIR)", ECB.format(k="M.IT.B.A2C.AM.R.A.2250.EUR.N"),
          "medie annue dei valori mensili, % annuo, nuove operazioni", area=AREA)
    print("\n== 04c_tassi_mutui\n" + out[["serie", "2015", "2021", "2023", "2024", "2025", "ultimo_mese", "ultimo_valore"]].to_string(index=False))


# --- 2. Banca d'Italia, Indagine sui bilanci delle famiglie 2022 -----------------------------------------------

IBF = ("https://www.bancaditalia.it/statistiche/tematiche/indagini-famiglie-imprese/bilanci-famiglie/"
       "distribuzione-microdati/documenti/ind22_ascii.zip")
FONTE_IBF = "Banca d'Italia, Indagine sui bilanci delle famiglie italiane, archivio annuale 2022 (versione ottobre 2025)"


def _quantile_pesati(s: pd.Series, w: pd.Series, n: int) -> np.ndarray:
    o = np.argsort(s.values, kind="stable")
    cw = np.cumsum(w.values[o]) / w.sum()
    q = np.empty(len(s), int)
    q[o] = np.minimum(np.ceil(cw * n - 1e-9).astype(int), n)
    return np.maximum(q, 1)


def ibf(famiglie: float) -> None:
    r = requests.get(IBF, headers=UA, timeout=300)
    r.raise_for_status()
    z = zipfile.ZipFile(io.BytesIO(r.content))
    leggi = lambda nome: pd.read_csv(z.open(next(n for n in z.namelist() if n.lower().endswith(nome))), low_memory=False)
    a, d, y = leggi("q22a.csv"), leggi("q22d.csv"), leggi("rfam22.csv")
    x = a[["NQUEST", "pesofit", "NEQU"]].merge(d, on="NQUEST").merge(y[["NQUEST", "Y", "YCA2"]], on="NQUEST")
    # reddito disponibile senza l'affitto figurativo della casa in cui si vive (come Eurostat), reso equivalente
    x["ynet"] = x.Y - x.YCA2.fillna(0)
    x["dec"] = _quantile_pesati(x.ynet / x.NEQU, x.pesofit, 10)
    x["qui"] = (x.dec + 1) // 2
    scala = famiglie / x.pesofit.sum()  # i pesi sommano al campione: si riportano alle famiglie residenti (Eurostat)
    tit = {1: "proprietà", 2: "affitto", 3: "riscatto", 4: "usufrutto", 5: "uso gratuito"}
    t = pd.crosstab(x.dec, x.GODABIT.map(tit), values=x.pesofit, aggfunc="sum", normalize="index").mul(100).round(1)
    t = t.reset_index().rename(columns={"dec": "decile_reddito_equivalente"})
    salva(t, "04c_ibf_titolo_decili", FONTE_IBF, IBF,
          "% famiglie per titolo di godimento dell'abitazione e decile del reddito familiare equivalente (scala in NEQU), "
          "reddito netto senza affitti figurativi; elaborazione GovernAI sui microdati", area=AREA)
    print("\n== 04c_ibf_titolo_decili\n" + t.to_string(index=False))

    af = x[x.GODABIT == 2].copy()
    af["quota"] = np.where(af.ynet > 0, af.TFITTO * 12 / af.ynet, np.inf)  # TFITTO = affitto mensile pagato
    righe = []
    for q, g in af.groupby("qui"):
        w = g.pesofit
        riga = {"quintile_reddito": q, "famiglie_in_affitto": round(w.sum() * scala), "osservazioni": len(g),
                "affitto_mensile_mediano": float(g.TFITTO.median()),
                "quota_affitto_su_reddito_mediana_pct": round(float(g.quota.replace(np.inf, np.nan).median()) * 100, 1)}
        for s in (30, 40):
            o = g.quota > s / 100
            riga[f"pct_oltre_{s}"] = round(float(np.average(o, weights=w)) * 100, 1)
            riga[f"famiglie_oltre_{s}"] = round(float((o * w).sum() * scala))
        righe.append(riga)
    righe.append({"quintile_reddito": "totale", "famiglie_in_affitto": round(af.pesofit.sum() * scala), "osservazioni": len(af),
                  "affitto_mensile_mediano": float(af.TFITTO.median()),
                  "quota_affitto_su_reddito_mediana_pct": round(float(af.quota.replace(np.inf, np.nan).median()) * 100, 1),
                  **{f"pct_oltre_{s}": round(float(np.average(af.quota > s / 100, weights=af.pesofit)) * 100, 1) for s in (30, 40)},
                  **{f"famiglie_oltre_{s}": round(float(((af.quota > s / 100) * af.pesofit).sum() * scala)) for s in (30, 40)}})
    o = pd.DataFrame(righe)
    salva(o, "04c_ibf_affittuari_sovraccarico", FONTE_IBF, IBF,
          "famiglie in affitto per quintile del reddito familiare equivalente: affitto pagato (solo canone, senza spese "
          "condominiali e bollette) in % del reddito netto. Le famiglie sono riportate al numero di famiglie residenti 2022 "
          "(Eurostat lfst_hhnhtych). Campione piccolo nel quinto più alto. Stima GovernAI", area=AREA)
    print("\n== 04c_ibf_affittuari_sovraccarico\n" + o.to_string(index=False))

    # quanto costerebbe portare l'affitto al 30% (o 35%) del reddito per gli affittuari dei due quinti più bassi,
    # con un tetto annuo per famiglia (ordine di grandezza per un contributo all'affitto mirato; euro 2022)
    righe = []
    base = af[(af.qui <= 2) & (af.ynet > 0)]
    for soglia in (0.30, 0.35, 0.40):
        for tetto in (2400, 3600, None):
            gap = (base.TFITTO * 12 - soglia * base.ynet).clip(lower=0)
            if tetto:
                gap = gap.clip(upper=tetto)
            w = base.pesofit * scala
            righe.append({"soglia_pct_reddito": int(soglia * 100), "tetto_annuo_euro": tetto or "nessuno",
                          "famiglie_beneficiarie": round(float(((gap > 0) * w).sum())),
                          "contributo_medio_euro": round(float((gap * w).sum() / ((gap > 0) * w).sum())),
                          "costo_mld_euro_2022": round(float((gap * w).sum()) / 1e9, 2)})
    k = pd.DataFrame(righe)
    salva(k, "04c_ibf_costo_tetto_affitto", FONTE_IBF, IBF,
          "affittuari nei due quintili più bassi del reddito equivalente (senza redditi nulli o negativi): contributo pari alla "
          "parte di affitto sopra la soglia di reddito, con eventuale tetto. Statico, senza effetti sui canoni né mancato "
          "utilizzo; reddito e affitti 2022 (per il 2026 aggiungere circa il 10-15%). Stima GovernAI", area=AREA)
    print("\n== 04c_ibf_costo_tetto_affitto\n" + k.to_string(index=False))

    x["detr"] = (x[[f"DETRIMM{i}" for i in range(1, 8)]] == 1).any(axis=1)
    x["mutuo"] = x.DEBITA1 == 1
    x["proprieta"] = x.GODABIT == 1
    g = x.groupby("qui")
    b = pd.DataFrame({
        "pct_famiglie_con_detrazioni_edilizie": g.apply(lambda h: np.average(h.detr, weights=h.pesofit) * 100, include_groups=False).round(1),
        "quota_delle_famiglie_che_le_usano": (x[x.detr].groupby("qui").pesofit.sum() / x[x.detr].pesofit.sum() * 100).round(1),
        "pct_famiglie_proprietarie": g.apply(lambda h: np.average(h.proprieta, weights=h.pesofit) * 100, include_groups=False).round(1),
        "pct_famiglie_con_mutuo_casa": g.apply(lambda h: np.average(h.mutuo, weights=h.pesofit) * 100, include_groups=False).round(1),
        "quota_dei_mutui_casa": (x[x.mutuo].groupby("qui").pesofit.sum() / x[x.mutuo].pesofit.sum() * 100).round(1),
    }).reset_index().rename(columns={"qui": "quintile_reddito"})
    salva(b, "04c_ibf_agevolazioni_quintili", FONTE_IBF, IBF,
          "per quintile del reddito familiare equivalente. «Detrazioni edilizie» = almeno una risposta sì alle domande "
          "DETRIMM1-7 della sezione D (agevolazioni fiscali per lavori sulla casa): significato delle singole voci da "
          "verificare sul questionario 2022, non scaricabile durante la ricerca. Conta le famiglie, non gli importi", area=AREA)
    print("\n== 04c_ibf_agevolazioni_quintili\n" + b.to_string(index=False))


# --- 3. MEF-DF, dichiarazioni IRPEF per classe di reddito -------------------------------------------------------

DF = "https://www1.finanze.gov.it/finanze/analisi_stat/public/"
DF_TAB = DF + "index.php?tree=2024AAPFTOT{t}&page=1&media=media&personalizza=no&export=3&aggiornato=1615465800"
DF_CALC = DF + "v_4_0_0/contenuti/cla_anno_calcolo_irpef_2024.csv?d=1615465800"
FONTE_DF = "MEF, Dipartimento delle finanze, statistiche dichiarazioni IRPEF 2024 (anno d'imposta 2023), per classe di reddito complessivo"


def _num(s: pd.Series) -> pd.Series:
    return pd.to_numeric(s.astype(str).str.replace(".", "", regex=False).str.replace(",", ".", regex=False)
                         .replace({"***": None, "nan": None}), errors="coerce").fillna(0)


def _tab_df(t: str) -> pd.DataFrame:
    r = requests.get(DF_TAB.format(t=t), headers=UA, timeout=180)
    r.raise_for_status()
    righe = r.content.decode("utf-8-sig").splitlines()
    i = next(k for k, l in enumerate(righe) if l.startswith("Classi di reddito"))
    corpo = [l.rstrip(";") for l in righe[i:] if l.strip() and not l.startswith("Ammontare")]
    d = pd.read_csv(io.StringIO("\n".join(corpo)), sep=";", dtype=str)
    return d[d.iloc[:, 0] != "TOTALE"].reset_index(drop=True)


def _limiti(c: str) -> tuple[float, float]:
    c = c.strip()
    if c == "zero":
        return 0.0, 0.0
    if c.startswith("minore"):
        return -2000.0, -1000.0
    if c.startswith("oltre"):
        return 300000.0, 500000.0
    n = [float(v.replace(".", "")) for v in re.findall(r"-?[\d.]+", c)]
    return n[0], n[1]


def _aliquota_marginale_2023(y: float) -> float:
    """IRPEF 2023 (23/25/35/43) più circa 2 punti di addizionali; zero sotto 8.500 euro (no tax area dei dipendenti)."""
    if y < 8500:
        return 0.0
    return (0.23 if y <= 15000 else 0.25 if y <= 28000 else 0.35 if y <= 50000 else 0.43) + 0.02


def df_classi() -> pd.DataFrame:
    det, one = _tab_df("020802"), _tab_df("020902")
    col = lambda d, testo: _num(d[next(c for c in d.columns if testo in c and c.endswith("Ammontare"))]) * 1000
    out = pd.DataFrame({"classe": det.iloc[:, 0], "contribuenti": _num(det["Numero contribuenti"])})
    out["detr_recupero_edilizio"] = col(det, "recupero patrimonio edilizio")
    out["detr_risparmio_energetico"] = col(det, "risparmio energetico")
    out["detr_arredo_altre_casa"] = col(det, "arredo, giovani coppie")
    out["detr_canoni_locazione"] = col(det, "canoni di locazione")
    out["spese_interessi_mutuo_abitazione"] = (col(one, "abitazione principale stipulati ante") + col(one, "abitazione principale stipulati post")
                                               + col(one, "mutui costruzione abitazione principale"))
    r = requests.get(DF_CALC, headers=UA, timeout=180)
    r.raise_for_status()
    c = pd.read_csv(io.BytesIO(r.content), sep=";", dtype=str, encoding="latin-1")
    c.columns = [k.strip('"') for k in c.columns]
    k0 = c.columns[0]
    for k in ["Reddito complessivo - Ammontare in euro", "Reddito complessivo al netto della cedolare secca - Ammontare in euro",
              "Deduzione per abitazione principale - Ammontare in euro"]:
        c[k] = _num(c[k])
    c = c.groupby(k0, sort=False)[c.columns[3:]].sum(numeric_only=True)
    c.index = c.index.str.strip()
    out["base_cedolare"] = out.classe.str.strip().map(c["Reddito complessivo - Ammontare in euro"]
                                                      - c["Reddito complessivo al netto della cedolare secca - Ammontare in euro"]).fillna(0)
    out["deduzione_abitazione_principale"] = out.classe.str.strip().map(c["Deduzione per abitazione principale - Ammontare in euro"]).fillna(0)
    lim = out.classe.map(_limiti)
    out["reddito_min"], out["reddito_max"] = [l[0] for l in lim], [l[1] for l in lim]
    sal = out.drop(columns=["reddito_min", "reddito_max"])
    salva(sal, "04c_df_agevolazioni_casa_classi", FONTE_DF, DF_TAB.format(t="020802"),
          "euro; detrazioni edilizie e per l'affitto = importo detratto nell'anno; interessi = spesa (detrazione 19%); "
          "base cedolare = reddito complessivo meno reddito al netto della cedolare (tavola cla_anno_calcolo_irpef_2024). "
          "Non comprende i bonus usati con cessione del credito o sconto in fattura", area=AREA)
    return out


# --- 4. Chi riceve la spesa pubblica per la casa ----------------------------------------------------------------

RSF = "https://www.mef.gov.it/export/sites/MEF/documenti-allegati/2025/RSF-2025-bis.pdf"
CAMERA = "https://temi.camera.it/leg19/temi/politiche-abitative.html"


def _quote_contribuenti(cl: pd.DataFrame, valori: pd.Series) -> tuple[float, float, float]:
    """Quota dei valori che va al 40% dei contribuenti con reddito più basso, al 40-80% e al 20% più alto.
    Dentro ogni classe si suppone una distribuzione uniforme di contribuenti e importi."""
    n = cl.contribuenti.values
    cum = np.concatenate([[0], np.cumsum(n)]) / n.sum()
    v = valori.values / valori.sum()
    def quota(lo: float, hi: float) -> float:
        dentro = np.clip(np.minimum(cum[1:], hi) - np.maximum(cum[:-1], lo), 0, None)
        return float((v * np.where(n > 0, dentro / np.where(n > 0, n / n.sum(), 1), 0)).sum())
    return quota(0, 0.4), quota(0.4, 0.8), quota(0.8, 1.0)


def distribuzione(cl: pd.DataFrame) -> None:
    mid = (cl.reddito_min + cl.reddito_max) / 2
    marg = mid.map(_aliquota_marginale_2023)
    voci = [
        # voce, costo 2026 mln, indicatore per la ripartizione, metodo
        ("Bonus edilizi IRPEF (tutte le detrazioni per lavori sulla casa)", 37970.8,
         cl.detr_recupero_edilizio + cl.detr_risparmio_energetico + cl.detr_arredo_altre_casa,
         "come le detrazioni edilizie dichiarate nel 2024 (sez. III-A, III-C e IV del quadro RP); i crediti ceduti non sono osservati"),
        ("Esenzione IMU sull'abitazione principale", 5602.0, cl.deduzione_abitazione_principale,
         "come la rendita dell'abitazione principale dedotta in dichiarazione (proxy del valore catastale)"),
        ("Deduzione della rendita dell'abitazione principale (IRPEF)", 3762.8, cl.deduzione_abitazione_principale * marg,
         "rendita dedotta per aliquota marginale stimata della classe"),
        ("Cedolare secca sugli affitti", 3353.9, cl.base_cedolare * (marg - 0.21).clip(lower=0),
         "base della cedolare per (aliquota marginale stimata meno 21%); ignora la quota al 10% del canone concordato"),
        ("Registro al 2% e catastale fissa sulla prima casa", 3073.2, cl.spese_interessi_mutuo_abitazione,
         "nessun dato per reddito: si usa la distribuzione degli interessi sul mutuo (ipotesi debole)"),
        ("Detrazione interessi del mutuo sull'abitazione principale", 1380.7, cl.spese_interessi_mutuo_abitazione,
         "interessi dichiarati (detrazione 19%)"),
        ("Detrazioni per l'affitto dell'abitazione principale (inquilini, giovani, studenti fuori sede esclusi)", 347.5, cl.detr_canoni_locazione,
         "detrazioni sez. V del quadro RP (comprende l'affitto di terreni agricoli)"),
    ]
    righe = []
    for voce, costo, ind, metodo in voci:
        b40, m, t20 = _quote_contribuenti(cl, ind)
        righe.append({"voce": voce, "tipo": "spesa fiscale", "costo_2026_mln": costo, "quota_40pct_piu_poveri": round(b40 * 100, 1),
                      "quota_40_80": round(m * 100, 1), "quota_20pct_piu_ricchi": round(t20 * 100, 1), "metodo": metodo})
    dirette = [("Fondo inquilini morosi incolpevoli (2026)", 22.0), ("Fondo sostegno affitto L. 431/1998 (2026)", 0.0),
               ("Fondo per genitori separati o divorziati in affitto (2026)", 20.0)]
    for voce, costo in dirette:
        righe.append({"voce": voce, "tipo": "spesa diretta", "costo_2026_mln": costo, "quota_40pct_piu_poveri": 90.0,
                      "quota_40_80": 10.0, "quota_20pct_piu_ricchi": 0.0,
                      "metodo": "ipotesi: accesso con ISEE basso, 90% al 40% più povero"})
    t = pd.DataFrame(righe)
    for nome, filtro in [("Totale spese fiscali per la casa", t.tipo == "spesa fiscale"),
                         ("Totale senza bonus edilizi", (t.tipo == "spesa fiscale") & ~t.voce.str.startswith("Bonus")),
                         ("Totale con i fondi diretti", t.tipo.notna())]:
        s = t[filtro]
        w = s.costo_2026_mln
        righe.append({"voce": nome, "tipo": "totale", "costo_2026_mln": round(w.sum(), 1),
                      **{k: round(float((s[k] * w).sum() / w.sum()), 1) for k in ["quota_40pct_piu_poveri", "quota_40_80", "quota_20pct_piu_ricchi"]},
                      "metodo": "media ponderata per il costo"})
    t = pd.DataFrame(righe)
    t["mln_al_40pct_piu_poveri"] = (t.costo_2026_mln * t.quota_40pct_piu_poveri / 100).round(0)
    t["mln_al_20pct_piu_ricchi"] = (t.costo_2026_mln * t.quota_20pct_piu_ricchi / 100).round(0)
    salva(t, "04c_spesa_casa_distribuzione", "Elaborazione GovernAI su MEF, Rapporto spese fiscali 2025 (costi 2026), "
          "MEF-DF dichiarazioni 2024 (ripartizione) e Camera dei deputati (fondi diretti)", RSF,
          "quote per contribuente IRPEF ordinato per reddito complessivo individuale (non per famiglia): il 40% più povero "
          "comprende anche secondi percettori di famiglie agiate. Bonus edilizi IRPEF: senza la parte IRES (15,3 mld nel 2026). "
          "Non comprende l'edilizia residenziale pubblica (canoni sotto il mercato), che non ha un costo annuo nazionale pubblicato", area=AREA)
    print("\n== 04c_spesa_casa_distribuzione\n" + t.drop(columns="metodo").to_string(index=False))


# --- 5. Trascrizioni --------------------------------------------------------------------------------------------

FONDI = [
    # fondo, anno, mln, fonte, url, nota
    *[("Fondo sostegno affitto (art. 11 L. 431/1998)", a, v, "Camera dei deputati, tema «Politiche abitative»", CAMERA, n) for a, v, n in [
        (2019, None, "importo nazionale non verificato"), (2020, 220.0, "50 L. 160/2019 + 10 L. 205/2017 + 160 DL 34/2020"),
        (2021, 210.0, "50 L. 160/2019 + 160 L. 178/2020"), (2022, 330.0, "50 + 180 L. 178/2020 + 100 DL 50/2022"),
        (2023, 0.0, "nessuna risorsa statale"), (2024, 0.0, "nessuna risorsa statale"), (2025, 0.0, "nessuna risorsa statale; alcune Regioni finanziano con fondi propri"),
        (2026, 0.0, "nessuna risorsa; nuovo fondo di 20 mln/anno per genitori separati o divorziati sullo stesso capitolo (L. 199/2025, c. 234-235)")]],
    *[("Fondo inquilini morosi incolpevoli (art. 6, c. 5, DL 102/2013)", a, v, "Camera dei deputati, tema «Politiche abitative»", CAMERA, n) for a, v, n in [
        (2019, None, "importo nazionale non verificato"), (2020, 9.5, ""), (2021, 50.0, "DM 30/7/2021"), (2022, 0.0, ""), (2023, 0.0, ""),
        (2024, 0.0, ""), (2025, 10.0, "L. 207/2024, c. 117-119"), (2026, 22.0, "20 L. 207/2024 + 2 L. 199/2025, c. 908; dal 2026 il DL 66/2026 le sposta in un fondo rotativo di garanzia al MEF"),
        (2027, 2.0, "L. 199/2025, c. 908")]],
    *[("Fondo garanzia mutui prima casa (Consap), rifinanziamento", a, v, "Camera dei deputati, tema «Politiche abitative»", CAMERA, n) for a, v, n in [
        (2025, 235.6, "130 L. 207/2024 + 30 DL 95/2025 + 75,6 DL 156/2025"), (2026, 276.0, "270 L. 207/2024 + 6 DL 66/2026"),
        (2027, 278.0, "270 + 8 DL 66/2026")]],
    ("Piano casa (DL 66/2026, art. 2, c. 4)", "2026-2030", 970.0, "Camera dei deputati, tema «Politiche abitative»", CAMERA,
     "più quota del Fondo sociale per il clima e fino a 4,8 mld 2027-2034 dai fondi per la rigenerazione urbana"),
]

SICET = "https://www.cisl.it/wp-content/uploads/2025/09/Sfratti-Italia-serie-storica-2001-24.pdf"
FQ25 = "https://www.ilfattoquotidiano.it/2026/10/07/sfratti-italia-2025-dati-notizie/8530411/"
SFRATTI = [  # anno, emessi per morosità, emessi totali, richieste di esecuzione, eseguiti con forza pubblica
    (2010, 56269, 65664, 110048, 29825), (2011, 55543, 63846, 123914, 28641), (2012, 62501, 70315, 120903, 27695),
    (2013, 65521, 73612, 129577, 31399), (2014, 69250, 77526, 150076, 36083), (2015, 57015, 64676, 153568, 32546),
    (2016, 54829, 61718, 158720, 35336), (2017, 52590, 59609, 132107, 32069), (2018, 49290, 56140, 118823, 30127),
    (2019, 42326, 48543, 100595, 25930), (2020, 27988, 32500, 22841, 5270), (2021, 32083, 38163, 33208, 9537),
    (2022, 33522, 41849, 99316, 30385), (2023, 30702, 39373, 73800, 21345), (2024, 30041, 40158, 81054, 21337),
    (2025, 26632, 37122, 61856, 18292),
]

CONSAP = "https://m.dellevittorie.it/mutui-consap-2025-relazione-2026/"
SEGUGIO = "https://www.segugio.it/news-mutui/mutui-consap-crescono-i-finanziamenti-e-boom-tra-gli-under-36-00047911.asp"
OIPE_BDI = "https://www.bancaditalia.it/pubblicazioni/qef/2024-0845/QEF_845_24_ITA.pdf"
OIPE_24 = "https://www.milanofinanza.it/news/tanti-poveri-di-energia-2711261"
BDI_SB = "https://www.bancaditalia.it/pubblicazioni/memorie/memorie-2024/Memoria-22-aprile-2024-superbonus.pdf"
LAVOCE = "https://lavoce.info/archives/91866/limpatto-sullequita-distributiva-della-revisione-irpef-e-del-superbonus/"

CIFRE = [
    # indicatore, valore, unita, anno, fonte, url, nota
    ["Mutui con garanzia del Fondo prima casa, controvalore", 8.13, "mld €", 2025, "Consap via stampa", CONSAP, "stampa; +12% sul 2024; istanze -5,6%"],
    ["Mutui erogati con garanzia del Fondo prima casa", 64081, "numero", 2025, "Consap via stampa", CONSAP, "stampa; 71.298 nel 2024"],
    ["Mutui con garanzia potenziata all'80% (ISEE fino a 40.000 €, finanziamento oltre l'80% del prezzo)", 56937, "numero", 2025,
     "Consap via stampa", CONSAP, "stampa; +36% sul 2024; garanzia ordinaria al 50% -33%"],
    ["Domande accolte dal Fondo prima casa dal 2014, cumulate", 544000, "numero circa", 2025, "Consap via stampa", CONSAP,
     "stampa; circa 695.000 domande; controvalore circa 65 mld"],
    ["Quota under 36 sulle operazioni del Fondo prima casa", 93.5, "%", 2026, "Consap via stampa", CONSAP, "stampa; primi mesi 2026"],
    ["Famiglie in povertà energetica (OIPE)", 2.4, "milioni", 2024, "OIPE via stampa", OIPE_24, "stampa; 9,1% delle famiglie; meno di 1 su 5 riceve il bonus elettrico"],
    ["Famiglie in povertà energetica (OIPE)", 2.0, "milioni", 2022, "Banca d'Italia, QEF 845 (2024), che cita OIPE 2024", OIPE_BDI,
     "7,7% delle famiglie; circa 600.000 in affitto, metà in alloggi pubblici"],
    ["Superbonus: crediti maturati 2021-2023", 8.0, "% del PIL circa", 2023, "Banca d'Italia, memoria al Senato 22/4/2024", BDI_SB,
     "1% (2021) + quasi 3% (2022) + 3,7% (2023, stima ISTAT preliminare); costo previsto nelle relazioni tecniche sotto 2 punti di PIL"],
    ["Bonus edilizi: irregolarità individuate", 15.0, "mld €", 2024, "Banca d'Italia, memoria 22/4/2024 (dato Agenzia delle entrate)", BDI_SB, ""],
    ["Bonus edilizi, costo IRPEF", 37970.8, "mln €", 2026, "MEF, Rapporto spese fiscali 2025", RSF, "27.477 nel 2027, 12.441 nel 2028"],
    ["Bonus edilizi, costo IRES", 15273.4, "mln €", 2026, "MEF, Rapporto spese fiscali 2025", RSF, "6.774 nel 2027, 2.704 nel 2028"],
    ["Detrazione interessi mutuo abitazione principale", 1380.7, "mln €", 2026, "MEF, Rapporto spese fiscali 2025", RSF, "4.577.400 beneficiari, 301,6 € medi"],
    ["Deduzione rendita abitazione principale", 3762.8, "mln €", 2026, "MEF, Rapporto spese fiscali 2025", RSF, "26,6 mln beneficiari, 141,5 € medi"],
    ["Detrazioni per l'affitto dell'abitazione principale", 347.5, "mln €", 2026, "MEF, Rapporto spese fiscali 2025", RSF, "1.751.152 beneficiari, 198,5 € medi"],
    ["Cedolare secca", 3353.9, "mln €", 2026, "MEF, Rapporto spese fiscali 2025", RSF, ""],
    ["Registro al 2% prima casa", 2187.9, "mln €", 2026, "MEF, Rapporto spese fiscali 2025", RSF, ""],
    ["Catastale fissa prima casa", 885.3, "mln €", 2026, "MEF, Rapporto spese fiscali 2025", RSF, ""],
    ["Esenzione IMU abitazione principale", 5602.0, "mln €", 2026, "MEF, Rapporto spese fiscali 2025 (via programma/coperture_menu.csv, SF13)", RSF, ""],
    ["Superbonus, beneficio medio simulato per redditi 200-300 mila €", 9500, "€ in 5 anni", 2021, "Larcinese, Rizzo, Secomandi, lavoce.info", LAVOCE,
     "su distribuzione 2019 delle detrazioni edilizie; con un tetto di 50.000 € di reddito si sarebbero risparmiati 9,6 mld in 5 anni"],
]


def trascrizioni() -> None:
    f = pd.DataFrame(FONDI, columns=["fondo", "anno", "mln_euro", "fonte", "url", "nota"])
    salva(f, "04c_fondi_affitto", "Camera dei deputati, Servizio studi, tema «Politiche abitative» (trascritto)", CAMERA,
          "stanziamenti statali; le Regioni possono aggiungere risorse proprie", area=AREA)
    s = pd.DataFrame(SFRATTI, columns=["anno", "emessi_morosita", "emessi_totali", "richieste_esecuzione", "eseguiti_forza_pubblica"])
    s["quota_morosita_pct"] = (s.emessi_morosita / s.emessi_totali * 100).round(1)
    salva(s, "04c_sfratti", "Ministero dell'interno, Ufficio centrale di statistica, via SICET (2010-2024) e il Fatto Quotidiano (2025)", SICET,
          f"provvedimenti di rilascio di immobili ad uso abitativo; 2025 da {FQ25}. Il file ministeriale non era scaricabile "
          "(sito UCS rinnovato). Esclusi gli sfratti eseguiti senza forza pubblica; dati di alcune province del Sud incompleti", area=AREA)
    print("\n== 04c_sfratti\n" + s.to_string(index=False))
    c = pd.DataFrame(CIFRE, columns=["indicatore", "valore", "unita", "anno", "fonte", "url", "nota"])
    salva(c, "04c_cifre_trascritte", "varie (trascritte a mano)", RSF, "vedi colonne fonte e url", area=AREA)


def main() -> int:
    es = eurostat_casa()
    tassi_mutui()
    ibf(es["famiglie_2022"])
    cl = df_classi()
    distribuzione(cl)
    trascrizioni()
    return 0


if __name__ == "__main__":
    sys.exit(main())
