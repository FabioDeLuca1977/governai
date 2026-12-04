"""Area 04 (infrastrutture e trasporti): quanto pesa muoversi secondo quanto guadagni.

Che cosa fa:
1. ISTAT, Indagine sulle spese delle famiglie (flusso SDMX 31_740_DF_DCCV_SPEMEFAM_COICOP_2018_7, Coicop 2018):
   spesa media mensile per trasporti (07) e sue voci (acquisto di mezzi 071, carburanti 0722, manutenzione 0723,
   altri servizi come pedaggi e parcheggi 0724, treno 0731, bus e taxi 0732, aereo 0733, abbonamenti
   multimodali 0735) per quinto di spesa equivalente, 2022-2025, e quota sulla spesa totale.
   L'assicurazione RC auto (Coicop 1254) non è nel flusso: manca.
2. Banca d'Italia, Indagine sui bilanci delle famiglie (IBF) 2022, microdati: per decile di reddito equivalente,
   famiglie senza automobile (valore delle auto possedute, domanda E05, JWDURAT1A = 0), valore medio delle auto,
   acquisto di un'auto nel 2022 (E01-E02), debiti per l'acquisto di mezzi di trasporto (D34c), leasing (E06).
3. Eurostat:
   - persone che non possono permettersi un'auto, per rischio di povertà e per grado di urbanizzazione
     (ilc_mddu05b, ilc_mddu05a), Italia e UE e grandi Paesi;
   - prezzi al consumo armonizzati delle voci di trasporto (prc_hicp_aind, Coicop 2018), 2019 = 100;
   - ripartizione modale dei passeggeri-km a terra (tran_hv_psmod);
   - tempi casa-lavoro per grado di urbanizzazione (modulo LFS 2019, lfso_19plwk28);
   - quota della spesa per trasporti per quinto di reddito (HBS, hbs_str_t223).
4. IVASS, rilevazione IPER II trimestre 2026: premio medio RC auto delle autovetture per provincia, e per
   provincia e classe d'età; [Stima] rapporto con il reddito medio IRPEF per contribuente della provincia (MEF,
   dichiarazioni 2025, anno d'imposta 2024), con le sigle automobilistiche dell'elenco comuni ISTAT.
5. [Stima] accise sui carburanti pagate per quinto di spesa (accisa 2026 e prezzo medio ipotizzato).
6. Registra le cifre trascritte da documenti ufficiali e di stampa (MEF, MLPS, MASE, IVASS, ART, Legambiente,
   Commissione UE, governi e corti dei conti esteri) con fonte e URL in 04f_cifre_trascritte.

Esecuzione: python 04f_trasporti_redditi.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive dati/serie/04f_*.csv e li registra in _registro_04f.csv. Gira in circa 2-5 minuti (ISTAT è lento).
"""
from __future__ import annotations

import io
import sys
import unicodedata
import zipfile

import numpy as np
import pandas as pd

from fonti import eurostat, istat, salva, scarica

AREA = "04f"
PAESI = ["IT", "EU27_2020", "DE", "FR", "ES"]

# --- 1. ISTAT: spesa per trasporti per quinto di spesa ----------------------------------------------------------

FLUSSO_ISTAT = "31_740_DF_DCCV_SPEMEFAM_COICOP_2018_7"
FONTE_ISTAT = "ISTAT, Indagine sulle spese delle famiglie (Coicop 2018), spesa media mensile per quinto di spesa equivalente"
VOCI = {"07": "trasporti, totale", "071": "acquisto di mezzi di trasporto", "072": "esercizio dei mezzi privati",
        "0721": "ricambi e accessori", "0722": "carburanti e lubrificanti", "0723": "manutenzione e riparazione",
        "0724": "altri servizi (pedaggi, parcheggi, noleggi, patente)", "073": "servizi di trasporto passeggeri",
        "0731": "treno", "0732": "autobus, pullman e taxi", "0733": "aereo", "0734": "nave",
        "0735": "abbonamenti e biglietti multimodali", "0736": "altri servizi di trasporto",
        "074": "servizi di trasporto merci e consegne"}
QUINTI = {"I_FIFL": 1, "II_FIFL": 2, "III_FIFL": 3, "IV_FIFL": 4, "V_FIFH": 5, "ALL": 0}


def istat_quinti() -> pd.DataFrame:
    d = istat(FLUSSO_ISTAT, since="2022", timeout=500)
    url = d.attrs["url"]
    d = d.assign(voce=d.COICOP_2018.astype(str).str.zfill(2).where(d.COICOP_2018.astype(str) != "ALL", "ALL"))
    d = d[d.voce.isin(list(VOCI) + ["ALL"]) & d.TOT_EQUI_EXPEND_QUANTILE.isin(QUINTI)]
    d = d[(d.get("DATA_TYPE", "SPESA_MEDIA") == "SPESA_MEDIA")]
    d = d.assign(quinto=d.TOT_EQUI_EXPEND_QUANTILE.map(QUINTI), anno=d.TIME_PERIOD.astype(int))
    p = d.pivot_table(index=["anno", "quinto"], columns="voce", values="OBS_VALUE").reset_index()
    out = []
    for v, nome in VOCI.items():
        if v not in p:
            continue
        x = p[["anno", "quinto"]].copy()
        x["coicop"], x["voce"] = v, nome
        x["euro_mese"] = p[v].round(2)
        x["quota_spesa_totale_pct"] = (p[v] / p["ALL"] * 100).round(2)
        out.append(x)
    o = pd.concat(out, ignore_index=True)
    o["quinto"] = o.quinto.map(lambda q: "totale" if q == 0 else f"{q}° (spesa più bassa)" if q == 1 else f"{q}°")
    o.attrs["url"] = url
    return o


# --- 2. Banca d'Italia, IBF 2022: auto per decile di reddito ----------------------------------------------------

IBF = ("https://www.bancaditalia.it/statistiche/tematiche/indagini-famiglie-imprese/bilanci-famiglie/"
       "distribuzione-microdati/documenti/ind22_ascii.zip")
FONTE_IBF = "Banca d'Italia, Indagine sui bilanci delle famiglie italiane, archivio annuale 2022 (versione ottobre 2025)"


def _quantile_pesati(s: pd.Series, w: pd.Series, n: int) -> np.ndarray:
    o = np.argsort(s.values, kind="stable")
    cw = np.cumsum(w.values[o]) / w.sum()
    q = np.empty(len(s), int)
    q[o] = np.minimum(np.ceil(cw * n - 1e-9).astype(int), n)
    return np.maximum(q, 1)


def _wmean(v: pd.Series, w: pd.Series) -> float:
    return float((v * w).sum() / w.sum()) if w.sum() > 0 else float("nan")


def ibf_auto() -> pd.DataFrame:
    z = zipfile.ZipFile(scarica(IBF, "04f_ibf22_ascii.zip"))
    leggi = lambda nome: pd.read_csv(z.open(next(n for n in z.namelist() if n.lower().endswith(nome))), low_memory=False)
    a, d, e, y = leggi("q22a.csv"), leggi("q22d.csv"), leggi("q22e.csv"), leggi("rfam22.csv")
    c = leggi("carcom22.csv")
    area = c[c.PARENT == 1][["NQUEST", "IREG"]].drop_duplicates("NQUEST") if "IREG" in c else None
    x = (a[["NQUEST", "pesofit", "NEQU", "NCOMP"]].merge(d[["NQUEST", "DEBITC"]], on="NQUEST")
         .merge(e[["NQUEST", "ACQUI21", "ACQUISB1", "ACQUI22", "JWDURAT1A", "JWDURAT1B", "LEASING"]], on="NQUEST")
         .merge(y[["NQUEST", "Y", "YCA2"]], on="NQUEST"))
    if area is not None:
        x = x.merge(area, on="NQUEST", how="left")
        # ripartizione: 1-8 Nord, 9-12 Centro, 13-20 Sud e Isole (codici ISTAT delle regioni)
        x["ripartizione"] = pd.cut(x.IREG, [0, 8, 12, 20], labels=["Nord", "Centro", "Sud e Isole"])
    x["ynet"] = x.Y - x.YCA2.fillna(0)  # reddito netto senza affitto figurativo
    x["dec"] = _quantile_pesati(x.ynet / x.NEQU, x.pesofit, 10)
    x["senza_auto"] = (x.JWDURAT1A.fillna(0) <= 0).astype(float)
    x["senza_mezzi"] = ((x.JWDURAT1A.fillna(0) <= 0) & (x.JWDURAT1B.fillna(0) <= 0)).astype(float)
    x["compra_auto"] = (x.ACQUI21 == 1).astype(float)
    x["debito_mezzi"] = (x.DEBITC == 1).astype(float)
    x["leasing"] = (x.LEASING == 1).astype(float)

    def riga(nome, g):
        w = g.pesofit
        com = g.compra_auto == 1
        return {"gruppo": nome, "famiglie_campione": len(g),
                "reddito_netto_medio_eur": round(_wmean(g.ynet, w)),
                "famiglie_senza_auto_pct": round(_wmean(g.senza_auto, w) * 100, 1),
                "famiglie_senza_alcun_mezzo_pct": round(_wmean(g.senza_mezzi, w) * 100, 1),
                "valore_medio_auto_possedute_eur": round(_wmean(g.JWDURAT1A.fillna(0), w)),
                "valore_auto_su_reddito_pct": round(_wmean(g.JWDURAT1A.fillna(0), w) / _wmean(g.ynet, w) * 100, 1),
                "ha_comprato_auto_2022_pct": round(_wmean(g.compra_auto, w) * 100, 1),
                "spesa_media_chi_compra_eur": round(_wmean(g.ACQUISB1.fillna(0)[com], w[com])) if com.sum() >= 10 else None,
                "debiti_per_mezzi_di_trasporto_pct": round(_wmean(g.debito_mezzi, w) * 100, 1),
                "leasing_pct": round(_wmean(g.leasing, w) * 100, 1)}

    righe = [riga(f"decile {k}", g) for k, g in x.groupby("dec")] + [riga("totale", x)]
    if "ripartizione" in x:
        for r, g in x.groupby("ripartizione", observed=True):
            righe.append(riga(f"{r}, primi 3 decili", g[g.dec <= 3]))
            righe.append(riga(f"{r}, totale", g))
    return pd.DataFrame(righe)


# --- 3. Eurostat ---------------------------------------------------------------------------------------------------

def eurostat_auto() -> pd.DataFrame:
    a = eurostat("ilc_mddu05b", geo=PAESI, age="TOTAL", sex="T", unit="PC", since="2018")
    a["gruppo"] = a.rskpovth.map({"TOTAL": "tutte le persone", "A_P": "a rischio di povertà", "NAP": "non a rischio di povertà"})
    b = eurostat("ilc_mddu05a", geo=PAESI, age="TOTAL", sex="T", unit="PC", since="2018")
    b["gruppo"] = b.deg_urb.map({"TOTAL": None, "DEG1": "città", "DEG2": "piccole città e sobborghi", "DEG3": "aree rurali"})
    out = pd.concat([x[x.gruppo.notna()][["gruppo", "geo", "time", "valore", "flag"]] for x in (a, b)], ignore_index=True)
    out.attrs["url"] = a.attrs["url"] + " ; " + b.attrs["url"]
    out.attrs["aggiornato"] = a.attrs.get("aggiornato")
    return out


PREZZI = {"CP00": "indice generale", "CP0711": "automobili", "CP0722": "carburanti e lubrificanti",
          "CP07221": "gasolio", "CP07222": "benzina", "CP0723": "manutenzione e riparazione",
          "CP0724": "altri servizi per i mezzi privati (pedaggi, parcheggi)", "CP0731": "treno",
          "CP0732": "autobus, pullman e taxi", "CP0733": "aereo", "CP0735": "biglietti e abbonamenti multimodali",
          "CP1254": "assicurazione dei mezzi di trasporto"}


def prezzi_trasporti() -> pd.DataFrame:
    d = eurostat("prc_hicp_aind", geo=PAESI, unit="INX_A_AVG", coicop=list(PREZZI), since="2019")
    d["time"] = d.time.astype(int)
    base = d[d.time == 2019].set_index(["geo", "coicop"]).valore
    d["indice_2019_100"] = (d.valore / d.set_index(["geo", "coicop"]).index.map(base) * 100).round(1)
    d["voce"] = d.coicop.map(PREZZI)
    out = d[["voce", "coicop", "geo", "time", "valore", "indice_2019_100", "flag"]].rename(columns={"valore": "indice_eurostat"})
    out.attrs.update(d.attrs)
    return out


def ripartizione_modale() -> pd.DataFrame:
    d = eurostat("tran_hv_psmod", geo=PAESI, unit="PC", since="2013")
    d["mezzo"] = d.vehicle.map({"CAR": "auto", "BUS_TOT": "autobus e pullman", "TRN": "treno"})
    out = d[d.mezzo.notna()][["mezzo", "geo", "time", "valore", "flag"]]
    out.attrs.update(d.attrs)
    return out


def pendolarismo() -> pd.DataFrame:
    d = eurostat("lfso_19plwk28", geo=PAESI, isced11="TOTAL", age="Y20-64", sex="T", unit="THS_PER")
    url = d.attrs["url"]
    tot = d[d.duration == "MN_GE1"].set_index(["geo", "deg_urb"]).valore
    p = d[d.duration.isin(["MN1-14", "MN15-29", "MN30-59", "MN_GE60", "MN_GE30"])].copy()
    p["quota_pct"] = (p.valore / p.set_index(["geo", "deg_urb"]).index.map(tot) * 100).round(1)
    p["area"] = p.deg_urb.map({"TOTAL": "totale", "DEG1": "città", "DEG2": "piccole città e sobborghi", "DEG3": "aree rurali"})
    out = p[["area", "geo", "duration", "valore", "quota_pct", "flag"]].rename(columns={"valore": "migliaia_persone", "duration": "minuti_andata"})
    out.attrs["url"] = url
    return out


def hbs_quinti() -> pd.DataFrame:
    d = eurostat("hbs_str_t223", geo=PAESI, coicop=["CP07", "CP072", "CP073"])
    d = d[d.quant_inc.str.startswith("QU")]
    d["voce"] = d.coicop.map({"CP07": "trasporti", "CP072": "esercizio dei mezzi privati", "CP073": "servizi di trasporto"})
    out = d[["voce", "quant_inc", "geo", "time", "valore", "flag"]].rename(columns={"valore": "per_mille_della_spesa"})
    out.attrs.update(d.attrs)
    return out


# --- 4. IVASS IPER e reddito provinciale -----------------------------------------------------------------------

URL_IPER = ("https://www.ivass.it/pubblicazioni-e-statistiche/statistiche/comunicazioni-statistiche/2026/cs-n-7-2026/"
            "cs_n_7_2026_tavole_II_trimestre.xlsx")
FONTE_IPER = "IVASS, rilevazione IPER sui prezzi effettivi della garanzia r.c. auto, II trimestre 2026 (Comunicazione statistica n. 7/2026)"
URL_IRPEF = ("https://www1.finanze.gov.it/finanze/analisi_stat/public/v_4_0_0/contenuti/"
             "Redditi_e_principali_variabili_IRPEF_su_base_comunale_CSV_2024.zip")
URL_COMUNI = "https://www.istat.it/storage/codici-unita-amministrative/Elenco-comuni-italiani.csv"


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    s = s.split("/")[0].replace("-", " ").replace("'", " ")
    return " ".join(s.split())


ALIAS_PROV = {"reggio emilia": "reggio nell emilia", "monza brianza": "monza e della brianza", "pesaro urbino": "pesaro e urbino",
              "forli": "forli cesena", "bolzano": "bolzano", "massa": "massa carrara", "barletta": "barletta andria trani",
              "verbania": "verbano cusio ossola", "carbonia iglesias": "sud sardegna", "medio campidano": "sud sardegna"}


def rc_auto_province() -> tuple[pd.DataFrame, pd.DataFrame]:
    f = scarica(URL_IPER, "04f_ivass_iper_II2026.xlsx")
    t = pd.read_excel(f, sheet_name="tavola_12", header=2)
    t.columns = [str(c).replace("\n", " ").strip() for c in t.columns]
    t = t[t.Rilevazione.astype(str).str.startswith("Autovetture")].rename(columns={"Media": "premio_medio_eur"})
    t = t[["Provincia", "premio_medio_eur"] + [c for c in t.columns if "Perc" in c or "variazione" in c or "Num" in c]]
    eta = pd.read_excel(f, sheet_name="tavola_15", header=2)
    eta.columns = ["rilevazione", "periodo", "provincia", "classe_eta", "premio_medio_eur", "contratti"]
    eta = eta[eta.rilevazione.astype(str).str.startswith("Autovetture")].drop(columns=["rilevazione", "periodo"])

    # reddito medio per contribuente della provincia (MEF, anno d'imposta 2024)
    z = zipfile.ZipFile(scarica(URL_IRPEF, "04f_irpef_comunale_2024.zip"))
    m = pd.read_csv(z.open(z.namelist()[0]), sep=";", dtype=str, encoding="latin1", keep_default_na=False)  # "NA" = Napoli
    col_tot = "Reddito complessivo - Ammontare in euro"
    m["contribuenti"] = pd.to_numeric(m["Numero contribuenti"], errors="coerce")
    m["reddito"] = pd.to_numeric(m[col_tot], errors="coerce")
    pr = m.groupby("Sigla Provincia")[["contribuenti", "reddito"]].sum()
    pr["reddito_medio_contribuente_eur"] = (pr.reddito / pr.contribuenti).round(0)

    c = pd.read_csv(scarica(URL_COMUNI, "04f_istat_elenco_comuni.csv"), sep=";", dtype=str, encoding="latin1", keep_default_na=False)
    col_nome = next(x for x in c.columns if x.startswith("Denominazione dell'Unit"))
    col_sigla = next(x for x in c.columns if "Sigla" in x)
    mappa = {_norm(n): s for n, s in c[[col_nome, col_sigla]].drop_duplicates().values}
    mappa.update({k: mappa.get(v) for k, v in ALIAS_PROV.items() if v in mappa})

    t["sigla"] = t.Provincia.map(lambda p: mappa.get(_norm(p)) or mappa.get(ALIAS_PROV.get(_norm(p), "")))
    t = t.merge(pr[["reddito_medio_contribuente_eur"]], left_on="sigla", right_index=True, how="left")
    t["premio_su_reddito_medio_pct"] = (t.premio_medio_eur / t.reddito_medio_contribuente_eur * 100).round(2)
    giov = eta[eta.classe_eta.astype(str).str.startswith("1")][["provincia", "premio_medio_eur"]].rename(
        columns={"provincia": "Provincia", "premio_medio_eur": "premio_under25_eur"})
    t = t.merge(giov, on="Provincia", how="left")
    t["premio_under25_su_reddito_medio_pct"] = (t.premio_under25_eur / t.reddito_medio_contribuente_eur * 100).round(2)
    t = t.sort_values("premio_medio_eur", ascending=False).rename(columns={"Provincia": "provincia"})
    t.attrs["non_abbinate"] = t[t.reddito_medio_contribuente_eur.isna()].provincia.tolist()
    return t, eta


# --- 5. [Stima] accise per quinto -------------------------------------------------------------------------------

ACCISA_2026 = 0.6729  # euro/litro, benzina e gasolio dal 1/1/2026 (L. 199/2025, art. 1 c. 129)
PREZZO_MEDIO = 1.75   # euro/litro, ipotesi: prezzo medio self di benzina e gasolio nel 2025-2026 (da verificare MIMIT)
ETS2_45 = 0.11        # euro/litro a 45 euro/t, ECCO ottobre 2025


def accise_quinti(q: pd.DataFrame) -> pd.DataFrame:
    """Quota dell'accisa (senza IVA) e dell'accisa con l'IVA che grava su di essa nella spesa per carburanti.
    Ipotesi: tutta la voce 0722 è benzina o gasolio (in realtà include GPL, metano, lubrificanti e ricarica elettrica:
    la stima è un massimo); prezzo medio 1,75 euro/litro; consumi invariati."""
    c = q[(q.coicop == "0722") & (q.anno == q.anno.max())].copy()
    tot = q[(q.coicop == "07") & (q.anno == q.anno.max())].set_index("quinto")
    c["spesa_carburanti_anno_eur"] = (c.euro_mese * 12).round(0)
    c["litri_anno_stimati"] = (c.spesa_carburanti_anno_eur / PREZZO_MEDIO).round(0)
    c["accisa_anno_eur"] = (c.litri_anno_stimati * ACCISA_2026).round(0)
    c["accisa_piu_iva_su_accisa_anno_eur"] = (c.accisa_anno_eur * 1.22).round(0)
    spesa_tot = c.euro_mese / (c.quota_spesa_totale_pct / 100) * 12
    c["accisa_piu_iva_su_spesa_totale_pct"] = (c.accisa_piu_iva_su_accisa_anno_eur / spesa_tot * 100).round(2)
    c["ets2_45eur_t_anno_eur"] = (c.litri_anno_stimati * ETS2_45).round(0)
    c["trasporti_su_spesa_totale_pct"] = c.quinto.map(tot.quota_spesa_totale_pct)
    c["ipotesi"] = (f"accisa {ACCISA_2026} euro/l; prezzo medio {PREZZO_MEDIO} euro/l; ETS2 +{ETS2_45} euro/l a 45 euro/t (ECCO); "
                    "voce 0722 trattata come solo benzina e gasolio (stima per eccesso)")
    return c.drop(columns=["coicop", "voce", "euro_mese", "quota_spesa_totale_pct"])


# --- 6. [Stima] ordini di grandezza delle azioni candidate ----------------------------------------------------------

def stime_azioni() -> pd.DataFrame:
    r = [
        ("A tariffa sociale TPL automatica", "utenti con ISEE < 20.000 che comprano un abbonamento", 1.5, 2.5, "mln persone",
         "sconto medio 15-20 euro/mese per 12 mesi", 0.27, 0.60,
         "base: bonus trasporti 2023 = 2,79 mln buoni da 51 euro per redditi < 20.000; il conto mobilità PSC vale 1,74 mld in 6 anni (0,29/anno)"),
        ("B rimborso 50% dell'abbonamento da parte del datore (imprese 50+ addetti)", "dipendenti con abbonamento rimborsato", 1.0, 2.0, "mln persone",
         "rimborso medio 150-200 euro/anno esente; perdita di gettito IRPEF e contributi 30-40%", 0.05, 0.16,
         "base: welfare TPL oggi 126.645 beneficiari, 90 euro medi, 11,4 mln di spesa fiscale (RSF 2025, misura 402)"),
        ("C detrazione TPL trasformata in sconto immediato per incapienti", "abbonati senza imposta da cui detrarre", 0.3, 0.6, "mln persone",
         "47,5 euro massimo per persona", 0.015, 0.03,
         "base: detrazione 19% oggi 38,9 mln, 993.962 beneficiari, 39,1 euro medi (RSF 2025, misura 171)"),
        ("E sconto pendolari autostradale regolato", "pendolari con 20+ transiti/mese su tratte fino a 50 km", 0.2, 0.5, "mln veicoli",
         "sconto 30% su 40-80 euro/mese", 0.03, 0.14,
         "costo a carico delle tariffe (concessionari, nel PEF), non del bilancio; ricavi da pedaggio 7,4 mld nel 2024 (ART)"),
        ("F lavoro raggiungibile (abbonamento o rimborso km per 6 mesi a chi accetta un lavoro lontano)", "nuovi assunti da GOL e ADI/SFL", 0.1, 0.2, "mln persone",
         "300-450 euro a persona", 0.03, 0.09, "finanziabile con FSE+ (GOL); stima molto grezza"),
    ]
    return pd.DataFrame(r, columns=["azione", "platea", "platea_min", "platea_max", "unita_platea", "ipotesi",
                                    "costo_min_mld", "costo_max_mld", "base"])


# --- 7. Cifre trascritte ------------------------------------------------------------------------------------------

def cifre_trascritte() -> pd.DataFrame:
    RSF = "https://www.mef.gov.it/export/sites/MEF/documenti-allegati/2025/RSF-2025-bis.pdf"
    RSF23 = "https://www.camera.it/temiap/2025/01/20/OCD177-7804.pdf"
    MASE25 = "https://www.camera.it/temiap/2025/11/26/OCD177-8641.pdf"
    BT23 = "https://www.lavoro.gov.it/priorita/pagine/i-numeri-del-bonus-trasporti-2023"
    BT22 = "https://www.lavoro.gov.it/stampa-e-media/comunicati/pagine/bonus-trasporti-orlando-superato-un-milione-di-voucher-emessi-al-via-da-oggi-nuove-richieste"
    PSC = "https://www.italiaoggi.it/economia-e-politica/cosa-prevede-il-piano-sociale-per-il-clima-da-9-3-miliardi-di-euro-le-misure-per-famiglie-e-imprese-e1gk5myk"
    PSC_M = "https://www.mase.gov.it/portale/-/il-cdm-ha-esaminato-il-piano-sociale-per-il-clima-9-3-miliardi-per-famiglie-microimprese-e-mobilita"
    REC = "https://www.boe.es/doue/2025/1021/L00001-00012.pdf"
    TE = "https://www.transportenvironment.org/te-italia/articles/poverta-dei-trasporti-quasi-una-famiglia-italiana-su-cinque-fatica-a-sostenere-il-costo-della-mobilita"
    TE_AZ = "https://www.transportenvironment.org/uploads/files/Parte-flotte-TE-briefing_31_10_25.pdf"
    FSS = "https://www.avvenire.it/attualita/economica-o-di-accesso-la-poverta-dei-trasporti-genera-esclusione-sociale_106513"
    ECCO = "https://www.rinnovabili.it/wp-content/uploads/2025/10/Policy-briefing_ETS2-e-costi-dell-energia_convenienza-per-i-consumatori-1.pdf"
    ACC = "https://temi.camera.it/leg19/temi/19_tl18_accise.html"
    UPB = "https://www.upbilancio.it/wp-content/uploads/2022/10/Flash_2_2022.pdf"
    IPER = "https://www.ivass.it/pubblicazioni-e-statistiche/statistiche/comunicazioni-statistiche/2026/cs-n-7-2026/cs_n_7_2026_Report_IPER.pdf"
    IVR = "https://www.camera.it/temiap/2026/06/30/OCD177-9091.pdf"
    ANFIA = "https://s3.eu-south-1.amazonaws.com/wp.cluster01.trucknews.it/wp-content/uploads/2025/12/CS_FISCALITA_2024-PREV.2025_DEF.pdf"
    ART = "https://www.autorita-trasporti.it/wp-content/uploads/2026/09/2026-ART-Relazione-Annuale_web.pdf"
    PEN = "https://www.legambiente.it/wp-content/uploads/2025/12/Rapporto-Pendolaria-20esima-edizione-1.pdf"
    TOS = ("https://www.trenitalia.com/content/dam/trenitalia/allegati/info/condizioni-generali-di-trasporto/parte-iii-trasporto-regionale/"
           "tariffa-40-versioni-precedenti/Tariffa_40_17_Toscana%20dal%2006.02.26%20al%2031.07.26.pdf")
    ATM = "https://www.atm.it/it/ViaggiaConNoi/Documents/TARIFFE%20ATM.pdf"
    ATAC = "https://www.atac.roma.it/biglietti-e-abbonamenti"
    GTT = "https://www.gtt.to.it/cms/en/fares"
    SALTA = "https://mobilita.regione.emilia-romagna.it/saltasu"
    FI = "https://www.lanazione.it/firenze (29/7/2026, aumento tariffe Autolinee Toscane; articolo di stampa)"
    ISTAT_SP = "https://www.istat.it/wp-content/uploads/2026/10/REPORT_Spese-per-consumi-2025.docx.pdf"
    ISTAT_SDG = "https://www.istat.it/storage/rapporti-tematici/sdgs/2025/Goal11-2025.pdf"
    AVQ = "https://www.regione.vda.it/statistica/pubblicazioni/annuari/annuario2025/SITE/21/25.PDF"
    DT = "https://www.bundesregierung.de/breg-de/aktuell/deutschlandticket-2134074"
    DT_EV = "https://www.bmv.de/SharedDocs/DE/Pressemitteilungen/2026/027-schnieder-evaluation-deutschlandticket.html"
    DT_INF = "https://www.infas.de/wp-content/uploads/2026/08/evaluation-deutschlandticket_Nutzung_Verbreitung.pdf"
    DT_BT = "https://www.bundestag.de/presse/hib/kurzmeldungen-1107716"
    PIK = "https://doi.org/10.48485/pik.2025.005"
    KT = "https://rechnungshof.gv.at/rh/home/home_1/fragen-medien/Presseinformation_KlimaTicket_31.10.2025.pdf"
    LU = "https://gouvernement.lu/fr/actualites/toutes_actualites/communiques/2025/02-fevrier/28-bilan-transport-gratuit.html"
    LU0 = "https://transports.public.lu/dam-assets/publications/mobilite/transports-collectifs/20200212-mobilite-gratuite-fr-texte-faq.pdf"
    MT = "https://www.independent.com.mt/articles/2024-01-30/local-news/31-6m-spent-by-government-on-free-public-transport-in-15-months-6736258210"
    MT2 = "https://nso.gov.mt/road-transport-public-transport/"
    ES = "https://www.esade.edu/ecpol/wp-content/uploads/2023/10/AAFF_ESP_EsadeEcPol_Brief44_Cercanias_v7.pdf"
    ES2 = "https://www.cnmc.es/prensa/panel-hogares-gratuidad-trenes-20260612"
    ES3 = "https://valenciaplaza.com/valenciaplaza/nacional/el-gobierno-cifra-en-1371-millones-el-coste-del-abono-unico-y-la-prorroga-de-los-descuentos-en-2026"
    FR = "https://www.banquedesterritoires.fr/transports-collectifs-urbains-la-gratuite-peut-couter-cher-pointe-la-cour-des-comptes"
    FMD = "https://www.ecologie.gouv.fr/politiques-publiques/faq-forfait-mobilites-durables-fmd"
    EY = "https://www.nationaltransport.ie/wp-content/uploads/2023/03/EY_Fare-Free-Travel-Report_Final-To-Publish.pdf"
    PAU = "https://doi.org/10.1016/j.tranpol.2005.12.004"
    GP = "https://www.euronews.com/2026/09/17/which-european-cities-have-the-most-expensive-public-transport"
    SIC = "https://www.regione.sicilia.it/index%2Ephp/system/files/2026-11/DDG%203029_Caro_Voli_Estensione_10_gennaio_2027_e_Massimali%20%281%29.pdf"
    r = [
        # Spese fiscali e bonus
        ("detrazione_19_abbonamenti_tpl_costo", 38.9, "mln euro/anno", "2026-2028", "MEF, Rapporto spese fiscali 2025, misura 171, p. 45", RSF),
        ("detrazione_19_abbonamenti_tpl_beneficiari", 993962, "persone", "2024", "MEF, RSF 2025, misura 171 (era 747.966 nel RSF 2023, misura 182)", RSF),
        ("detrazione_19_abbonamenti_tpl_importo_medio", 39.1, "euro", "2024", "MEF, RSF 2025, misura 171 (massimo teorico 47,50 euro)", RSF),
        ("detrazione_19_abbonamenti_tpl_beneficiari_rsf2023", 747966, "persone", "2022", "MEF, RSF 2023, misura 182", RSF23),
        ("welfare_aziendale_tpl_costo", 11.4, "mln euro/anno", "2026-2028", "MEF, RSF 2025, misura 402, p. 66 (art. 51 c. 2 lett. d-bis TUIR)", RSF),
        ("welfare_aziendale_tpl_beneficiari", 126645, "persone", "2024", "MEF, RSF 2025, misura 402 (media 90,3 euro)", RSF),
        ("auto_aziendali_fringe_benefit_sad", 1589, "mln euro/anno", "2024", "MASE, Catalogo SAD 2025, TR.SI.04, pp. 187 e 191 (minimo di una forchetta 1.231-2.371)", MASE25),
        ("auto_aziendali_riforma_2025_maggior_gettito", 38.4, "mln euro/anno", "2026", "MEF, RSF 2025, misura 413, p. 66 (L. 207/2024 c. 48)", RSF),
        ("auto_aziendali_sussidi_non_elettriche_te", 14.3, "mld euro/anno", "2025", "T&E, briefing 31/10/2025 (quattro leve: fringe benefit, ammortamento, IVA, carte carburante; stima di una ONG)", TE_AZ),
        ("bonus_trasporti_2023_buoni_riscattati", 2792906, "buoni", "2023", "MLPS, I numeri del Bonus trasporti 2023 (reddito 2022 fino a 20.000 euro)", BT23),
        ("bonus_trasporti_2023_valore", 142.69, "mln euro", "2023", "MLPS, I numeri del Bonus trasporti 2023 (circa 51 euro a buono)", BT23),
        ("bonus_trasporti_2023_under30", 60.34, "% dei buoni", "2023", "MLPS, I numeri del Bonus trasporti 2023", BT23),
        ("bonus_trasporti_2023_trenitalia", 560713, "buoni", "2023", "MLPS (Trenord 267.230, ATM 179.103, ATAC 176.576; 1.042 gestori)", BT23),
        ("bonus_trasporti_2022_dotazione", 190, "mln euro", "2022", "DL 50/2022 art. 35 e decreti Aiuti-bis e ter (dato di stampa; consuntivo ufficiale non trovato)", BT22),
        ("bonus_trasporti_2022_buoni_primo_mese", 1.0, "mln buoni", "ott-2022", "MLPS, comunicato ottobre 2022 (oltre 1 milione)", BT22),
        # Povertà da trasporto
        ("ue_non_puo_permettersi_auto_poveri_it_2023", 5.5, "% persone a rischio di povertà", "2023", "Raccomandazione (UE) 2025/1021, considerando 9 (minimo UE; Finlandia 34,3%)", REC),
        ("psc_trasporti", 4.63, "mld euro 2026-2032", "2026", "Piano sociale per il clima, CdM 4/8/2026 (dato di stampa, ItaliaOggi 31/8/2026; totale piano 9,3 mld)", PSC),
        ("psc_conto_mobilita", 1.74, "mld euro 2027-2032", "2026", "Piano sociale per il clima, «Il mio conto mobilità», 100-200-400 euro/anno, ISEE fino a 20.000 (stampa)", PSC),
        ("psc_totale", 9.3, "mld euro 2026-2032", "2026", "MASE, comunicato CdM 4/8/2026 (7 mld FSC + 2,3 cofinanziamento)", PSC_M),
        ("te_famiglie_rischio_poverta_trasporti", 4.9, "mln famiglie", "2024", "T&E e Univ. Tuscia, 13/10/2026 (18,46%: spesa per mobilità oltre il doppio della quota mediana)", TE),
        ("te_spesa_media_mobilita", 297, "euro/mese", "2024", "T&E e Univ. Tuscia (10,78% del budget; 9,32% nel 2020)", TE),
        ("te_famiglie_primi3decili_esposte_carburante", 643189, "famiglie", "2024", "T&E e Univ. Tuscia (47,7% in Sicilia, Puglia, Campania, Calabria)", TE),
        ("te_comuni_senza_alternative_auto", 766, "comuni", "2024", "T&E e Univ. Tuscia, indicatore LAP (9,7% dei comuni)", TE),
        ("fss_famiglie_poverta_trasporti_acuta", 1.2, "mln famiglie", "2026", "Transport Poverty Lab, Fondazione Sviluppo Sostenibile, Green Paper (via Avvenire 30/3/2026)", FSS),
        ("istat_famiglie_difficolta_collegamento_tpl", 34.5, "% famiglie", "2024", "ISTAT, Rapporto SDGs 2025, Goal 11 (32,7% nel 2023)", ISTAT_SDG),
        ("istat_occupati_al_lavoro_in_auto_conducente", 71.1, "% occupati che escono per lavoro", "2023", "ISTAT AVQ, via Annuario statistico Valle d'Aosta 2025, tav. 21.25 (colonne da verificare)", AVQ),
        ("istat_spesa_trasporti_famiglie", 294.06, "euro/mese", "2025", "ISTAT, Spese per consumi delle famiglie 2025 (10,6% della spesa)", ISTAT_SP),
        # Carburanti ed ETS2
        ("accisa_benzina_gasolio_2026", 672.90, "euro/1.000 litri", "2026", "L. 199/2025, art. 1 c. 129 (via Camera, tema accise, 10/11/2026)", ACC),
        ("ets2_effetto_carburanti_45eur", 0.11, "euro/litro", "2028", "ECCO, policy briefing ottobre 2025, pp. 4 e 8 (0,25 a 100 euro/t)", ECCO),
        ("ets2_maggiori_costi_famiglie_vulnerabili", 1.3, "mld euro/anno (massimo forchetta 0,6-1,3)", "2028", "ECCO, ottobre 2025", ECCO),
        ("taglio_accise_2022_rapporto_ricchi_poveri", 6.5, "volte (beneficio 10° decile / 1° decile)", "2022", "UPB, Flash 2/2022, p. 13 (verificato via Pagella Politica)", UPB),
        # RC auto
        ("rc_auto_premio_medio_II_trim_2026", 421.5, "euro", "II-2026", "IVASS, IPER II trim. 2026, p. 1 (+1,6% annuo; -13,6% sul 2014)", IPER),
        ("rc_auto_differenziale_napoli_aosta", 255, "euro", "II-2026", "IVASS, IPER II trim. 2026, p. 2 (-46,8% sul 2014)", IPER),
        ("rc_auto_premio_under25", 937.4, "euro", "II-2026", "IVASS, IPER II trim. 2026, tavola 3 (60 anni e più: 390,7)", IPER),
        ("rc_auto_scatola_nera_quota", 16.0, "% polizze", "II-2026", "IVASS, IPER II trim. 2026, pp. 3-4 (Caserta 53,9%)", IPER),
        ("rc_auto_utile_tecnico_2025", 731, "mln euro", "2025", "IVASS, Relazione annuale 2026, p. 49 (392 nel 2024; combined ratio 98,1%)", IVR),
        ("rc_auto_premio_medio_italia_netto_tasse", 320, "euro", "2024", "IVASS, Relazione annuale 2026, p. 66 (Francia 194, Spagna 197)", IVR),
        ("rc_auto_divario_italia_ue", 41, "euro", "2024", "IVASS, Relazione annuale 2026, pp. 8 e 68 (165 euro nel 2008)", IVR),
        ("tributi_su_premi_rc_furto_incendio", 4.14, "mld euro", "2024", "ANFIA, fiscalità auto 2024, p. 4 (fonte di settore)", ANFIA),
        ("gettito_fiscale_motorizzazione", 83.04, "mld euro", "2024", "ANFIA, fiscalità auto 2024 (carburanti 39,73; bollo 7,48; fonte di settore)", ANFIA),
        # Pedaggi e treni
        ("pedaggi_ricavi_lordi", 7.4, "mld euro", "2024", "ART, XIII Relazione annuale 2026, p. 228 (leggeri 5,3, pesanti 2,1)", ART),
        ("pedaggi_aumento_2026", 1.5, "%", "2026", "ART, Relazione 2026, tab. 5 (ASPI e quasi tutte; alcune 0%)", ART),
        ("tpl_copertura_costi_tariffe_osservatorio", 25.58, "%", "2023", "Osservatorio TPL via ART, Relazione 2026, nota 335 (obiettivo 35%, d.lgs. 422/1997)", ART),
        ("fondo_tpl_2025", 5.345, "mld euro", "2025", "Legambiente, Pendolaria 2025, p. 29 (6,2 nel 2009; circa -35% reale)", PEN),
        ("av_roma_milano_tariffa_base", 95, "euro", "2025", "Legambiente, Pendolaria 2025, p. 58 (circa 0,16 euro/km)", PEN),
        ("abbonamento_regionale_toscana_41_50km", 88.10, "euro/mese", "2026", "Trenitalia, Tariffa 40/17 Toscana (6/2-31/7/2026)", TOS),
        ("abbonamento_annuale_illimitato_germania", 4900, "euro/anno", "2025", "Legambiente, Pendolaria 2025 (BahnCard 100; Austria 1.400, Svizzera 4.300)", PEN),
        # Tariffe urbane 2026
        ("milano_mensile", 39, "euro", "2026", "ATM, tariffe gennaio 2026, p. 9 (annuale 330; under 27 22/mese)", ATM),
        ("milano_annuale_isee_6000", 50, "euro/anno", "2026", "ATM, tariffe gennaio 2026 (anche disoccupati con ISEE fino a 16.955)", ATM),
        ("roma_mensile", 35, "euro", "2026", "ATAC, pagina biglietti e abbonamenti (annuale 250; BIT 1,50)", ATAC),
        ("torino_under26_mensile", 25, "euro", "2026", "GTT, tariffe (annuale under 26: 258)", GTT),
        ("firenze_mensile", 42.40, "euro", "ago-2026", "Autolinee Toscane, nuove tariffe dal 1/8/2026 (stampa, La Nazione)", FI),
        ("emilia_romagna_salta_su_isee_superiori", 30000, "euro ISEE", "2026/27", "Regione Emilia-Romagna, Salta su! (gratis elementari e medie)", SALTA),
        # Voli
        ("sicilia_sconto_voli_residenti", 25, "%", "2026", "Regione Siciliana, DDG 3029/2026 (50% per categorie prioritarie, ISEE < 15.000)", SIC),
        # Estero
        ("deutschlandticket_prezzo_2026", 63, "euro/mese", "2026", "Bundesregierung (66,80 dal 2027)", DT),
        ("deutschlandticket_abbonati", 14.5, "mln", "dic-2025", "BMV 14/4/2026 e infas 2026", DT_EV),
        ("deutschlandticket_costo_pubblico", 3.0, "mld euro/anno", "2026", "Bundestag hib (1,5 Bund + 1,5 Länder fino al 2030)", DT_BT),
        ("deutschlandticket_co2_evitata", 2.75, "Mt/anno (forchetta 2,5-3,0)", "2025", "BMV, valutazione ufficiale (sondaggi)", DT_EV),
        ("deutschlandticket_km_auto", -5, "%", "2023-2024", "Amberg e Koch 2025, controllo sintetico, via rassegna Ariadne/PIK", PIK),
        ("deutschlandticket_nuovi_utenti", 5, "% abbonati (massimo)", "2025", "Rassegna Ariadne/PIK 2025", PIK),
        ("deutschlandticket_effetto_per_reddito", 0, "interazione non significativa", "2025", "infas, rapporto intermedio 2026", DT_INF),
        ("klimaticket_contributi_2021_2024", 520, "mln euro", "2021-2024", "Rechnungshof Austria 31/10/2025 (più 610 per i biglietti regionali)", KT),
        ("klimaticket_co2_evitata_2024", 0.11, "Mt", "2024", "Rechnungshof Austria (0,2% delle emissioni dei trasporti)", KT),
        ("klimaticket_venduti_2023", 243754, "biglietti", "2023", "Rechnungshof Austria (attesi 124.000)", KT),
        ("lussemburgo_ricavi_persi", 41, "mln euro/anno", "2020", "Ministero della mobilità, FAQ 12/2/2020", LU0),
        ("lussemburgo_passeggeri_treno", 31.3, "mln", "2024", "Governo del Lussemburgo, bilancio 28/2/2025 (25,0 nel 2019)", LU),
        ("malta_costo_gratuita_15_mesi", 31.6, "mln euro", "ott-2022/gen-2024", "The Malta Independent 30/1/2024 (stampa)", MT),
        ("malta_viaggi_bus_2025", 82.9, "mln", "2025", "NSO Malta (+9,5%)", MT2),
        ("spagna_gratuita_renfe_costo_2023", 700, "mln euro", "2023", "EsadeEcPol, brief 44 (tutte le misure di sostegno al trasporto)", ES),
        ("spagna_gratuita_traffico_madrid", 0, "effetto non significativo", "2022-2023", "EsadeEcPol, controllo sintetico", ES),
        ("spagna_dopo_gratuita_hanno_smesso", 25.7, "% beneficiari", "2025", "CNMC, panel famiglie 12/6/2026", ES2),
        ("spagna_abono_unico_e_sconti_2026", 1371, "mln euro", "2026", "Governo spagnolo via Valencia Plaza (60 euro/mese, 30 under 26)", ES3),
        ("francia_rimborso_datore_abbonamento", 50, "% abbonamento", "vigente", "Code du travail L3261-2 (da verificare su fonte primaria)", FMD),
        ("francia_forfait_mobilites_durables_max", 600, "euro/anno esenti", "2026", "Ministero transizione ecologica, FAQ FMD (900 se cumulato)", FMD),
        ("francia_citta_gratuite", 40, "enti locali", "2025", "Cour des comptes 15/9/2025, via Banque des Territoires", FR),
        ("irlanda_gratuita_simulazione_auto", -1, "% viaggi in auto", "2023", "EY per NTA (passeggeri +22%, piedi -7%, bici -13%)", EY),
        ("elasticita_prezzo_bus_breve", -0.4, "elasticità", "2006", "Paulley e altri, Transport Policy 13(4) (-1,0 nel lungo periodo)", PAU),
        ("greenpeace_roma_posto_capitali", 5, "posto su 30", "2026", "Greenpeace via Euronews 17/9/2026 (opzione lunga più economica ~21 euro/mese)", GP),
    ]
    return pd.DataFrame(r, columns=["dato", "valore", "unita", "periodo", "fonte", "url"])


def main() -> int:
    q = istat_quinti()
    salva(q, "04f_spesa_trasporti_quinti", FONTE_ISTAT, q.attrs["url"],
          "euro al mese e quota sulla spesa totale; quinti di spesa equivalente; Coicop 2018; RC auto non inclusa", area=AREA)
    ac = accise_quinti(q)
    salva(ac, "04f_accise_carburanti_quinti", "Elaborazione GovernAI su ISTAT (spese delle famiglie) e L. 199/2025", q.attrs["url"],
          "[Stima] accise e ETS2 sui carburanti per quinto di spesa; ipotesi nella colonna ipotesi", area=AREA)
    ib = ibf_auto()
    salva(ib, "04f_ibf_auto_decili", FONTE_IBF, IBF,
          "[Stima] elaborazione GovernAI sui microdati: domande E01-E02, E05 (JWDURAT1A), E06, D34c; decili di reddito netto equivalente", area=AREA)
    ea = eurostat_auto()
    salva(ea, "04f_non_puo_permettersi_auto", "Eurostat ilc_mddu05b, ilc_mddu05a", ea.attrs["url"], "% persone; EU-SILC", area=AREA)
    pr = prezzi_trasporti()
    salva(pr, "04f_prezzi_trasporti_hicp", "Eurostat prc_hicp_aind", pr.attrs["url"], "indici medi annui, ribasati 2019 = 100", area=AREA)
    rm = ripartizione_modale()
    salva(rm, "04f_ripartizione_modale", "Eurostat tran_hv_psmod", rm.attrs["url"], "% dei passeggeri-km su terra", area=AREA)
    pe = pendolarismo()
    salva(pe, "04f_tempi_casa_lavoro", "Eurostat lfso_19plwk28 (modulo LFS 2019)", pe.attrs["url"],
          "occupati 20-64 per minuti di viaggio (sola andata) e grado di urbanizzazione", area=AREA)
    try:
        hb = hbs_quinti()
        salva(hb, "04f_hbs_trasporti_quinti_reddito", "Eurostat hbs_str_t223", hb.attrs["url"], "per mille della spesa, quinti di reddito", area=AREA)
    except Exception as e:  # l'Italia può mancare in alcune edizioni
        print("HBS non disponibile:", e)
        hb = pd.DataFrame()
    rc, eta = rc_auto_province()
    salva(rc, "04f_rc_auto_province", FONTE_IPER + "; MEF, IRPEF su base comunale (anno d'imposta 2024)", URL_IPER + " ; " + URL_IRPEF,
          "[Stima] premio medio delle autovetture e rapporto con il reddito complessivo medio per contribuente della provincia", area=AREA)
    salva(eta, "04f_rc_auto_province_eta", FONTE_IPER + ", tavola 15", URL_IPER, "premio medio per provincia e classe d'età del proprietario", area=AREA)
    sa = stime_azioni()
    salva(sa, "04f_stime_azioni", "Elaborazione GovernAI", "vedi colonna base", "[Stima] ordini di grandezza delle azioni candidate", area=AREA)
    ct = cifre_trascritte()
    salva(ct, "04f_cifre_trascritte", "MEF, MLPS, MASE, IVASS, ART, ISTAT, Commissione UE, governi esteri, studi e stampa",
          "vedi colonna url", "cifre lette in documenti e pagine web", area=AREA)

    pd.set_option("display.width", 250)
    ult = q.anno.max()
    print(f"Spesa per trasporti per quinto, {ult} (euro/mese)\n",
          q[q.anno == ult].pivot(index="voce", columns="quinto", values="euro_mese").to_string())
    print("\nQuota sulla spesa totale (%)\n",
          q[(q.anno == ult) & q.coicop.isin(["07", "071", "0722", "073"])].pivot(index="voce", columns="quinto", values="quota_spesa_totale_pct").to_string())
    print("\nAccise per quinto\n", ac.to_string(index=False))
    print("\nIBF 2022, auto per decile\n", ib.to_string(index=False))
    print("\nNon può permettersi un'auto\n", ea.pivot_table(index=["gruppo", "time"], columns="geo", values="valore").to_string())
    print("\nPrezzi 2025 (2019 = 100)\n", pr[pr.time == pr.time.max()].pivot(index="voce", columns="geo", values="indice_2019_100").to_string())
    print("\nRipartizione modale\n", rm[rm.time == rm.time.max()].pivot(index="mezzo", columns="geo", values="valore").to_string())
    print("\nTempi casa-lavoro (quota %)\n", pe.pivot_table(index=["area", "minuti_andata"], columns="geo", values="quota_pct").to_string())
    if len(hb):
        print("\nHBS trasporti per quinto di reddito\n", hb[hb.voce == "trasporti"].pivot_table(index=["geo", "time"], columns="quant_inc", values="per_mille_della_spesa").to_string())
    print("\nRC auto: 8 province più care e 8 meno care\n",
          pd.concat([rc.head(8), rc.tail(8)])[["provincia", "premio_medio_eur", "reddito_medio_contribuente_eur", "premio_su_reddito_medio_pct",
                                              "premio_under25_eur", "premio_under25_su_reddito_medio_pct"]].to_string(index=False))
    print("Province non abbinate al reddito:", rc.attrs.get("non_abbinate"))
    print("Correlazione premio-reddito tra province:", round(rc.premio_medio_eur.corr(rc.reddito_medio_contribuente_eur), 2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
