"""Area 03 (energia): quanto pesa l'energia secondo quanto guadagni.

Che cosa fa:
1. ISTAT, Indagine sulle spese delle famiglie (flusso SDMX 31_740_DF_DCCV_SPEMEFAM_COICOP_2018_7, Coicop 2018):
   spesa media mensile per energia della casa (045: elettricità 0451, gas 0452, combustibili 0453-0455) e per
   carburanti (0722), per quinto di spesa equivalente, 2022-2025, e quota sulla spesa totale.
2. Banca d'Italia, Indagine sui bilanci delle famiglie (IBF) 2022, microdati (file ind22_ascii.zip):
   - spesa annua per elettricità e gas (domanda E11, gas comprensivo del riscaldamento) per decile di reddito
     equivalente, in euro e in % del reddito netto e dei consumi;
   - mercato libero o tutelato (E19-E20), cambi di contratto (E21);
   - reazioni ai rincari del 2022 (E22: bonus sociale, bollette pagate in ritardo, riduzione dei consumi...);
   - arretrati di almeno 90 giorni sulle bollette (E25) e intenzione di investire in efficienza (E23);
   - chi ha usato bonus ristrutturazioni, ecobonus e Superbonus nel 2022 (D26), per quinto di reddito.
3. Eurostat:
   - prezzo dell'elettricità e del gas per le famiglie per fascia di consumo, con e senza imposte
     (nrg_pc_204, nrg_pc_202), Italia e UE: il peso di imposte e oneri per chi consuma poco;
   - componenti del prezzo elettrico per fascia di consumo (nrg_pc_204_c);
   - casa non riscaldata adeguatamente (ilc_mdes01) e arretrati sulle bollette (ilc_mdes07), totale e sotto la soglia
     di povertà, Italia e UE.
4. Trascrive la tavola della Banca d'Italia (QEF 738/2022) sull'effetto dei rincari 2022 e delle misure per quinto
   di reddito e calcola [Stima] il tasso di compensazione per quinto.
5. Registra le cifre lette in documenti ufficiali (ARERA, OIPE, Banca d'Italia, Camera/RGS, Commissione UE, ISTAT)
   con fonte e URL in 03c_cifre_trascritte.

Esecuzione: python 03c_energia_redditi.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive dati/serie/03c_*.csv e li registra in _registro_03c.csv. Gira in circa 1-3 minuti (ISTAT è lento).
"""
from __future__ import annotations

import io
import sys
import zipfile

import numpy as np
import pandas as pd
import requests

from fonti import HEADERS, eurostat, istat, salva

AREA = "03c"
GEO = ["IT", "EU27_2020"]

# --- 1. ISTAT: spesa per energia e carburanti per quinto di spesa -----------------------------------------------

FLUSSO_ISTAT = "31_740_DF_DCCV_SPEMEFAM_COICOP_2018_7"
FONTE_ISTAT = "ISTAT, Indagine sulle spese delle famiglie (Coicop 2018), spesa media mensile per quinto di spesa equivalente"
VOCI = {"ALL": "spesa totale", "045": "energia della casa (elettricità, gas, altri combustibili)", "0451": "elettricità",
        "0452": "gas", "0453": "combustibili liquidi", "0454": "combustibili solidi", "0455": "calore e altra energia",
        "0722": "carburanti e lubrificanti per veicoli privati", "073": "servizi di trasporto"}
QUINTI = {"I_FIFL": 1, "II_FIFL": 2, "III_FIFL": 3, "IV_FIFL": 4, "V_FIFH": 5, "ALL": 0}


def istat_quinti() -> pd.DataFrame:
    d = istat(FLUSSO_ISTAT, since="2022", timeout=400)
    url = d.attrs["url"]
    d = d[d.COICOP_2018.astype(str).isin(VOCI) & d.TOT_EQUI_EXPEND_QUANTILE.isin(QUINTI)]
    d = d.assign(voce=d.COICOP_2018.astype(str), quinto=d.TOT_EQUI_EXPEND_QUANTILE.map(QUINTI), anno=d.TIME_PERIOD.astype(int))
    p = d.pivot_table(index=["anno", "quinto"], columns="voce", values="OBS_VALUE").reset_index()
    out = []
    for v, nome in VOCI.items():
        if v == "ALL" or v not in p:
            continue
        x = p[["anno", "quinto"]].copy()
        x["voce"], x["coicop"] = nome, v
        x["euro_mese"] = p[v].round(2)
        x["quota_spesa_totale_pct"] = (p[v] / p["ALL"] * 100).round(2)
        out.append(x)
    o = pd.concat(out, ignore_index=True)
    o["quinto"] = o.quinto.map(lambda q: "totale" if q == 0 else f"{q}° (spesa più bassa)" if q == 1 else f"{q}°")
    o.attrs["url"] = url
    return o


# --- 2. Banca d'Italia, IBF 2022 ----------------------------------------------------------------------------------

IBF = ("https://www.bancaditalia.it/statistiche/tematiche/indagini-famiglie-imprese/bilanci-famiglie/"
       "distribuzione-microdati/documenti/ind22_ascii.zip")
QUEST = ("https://www.bancaditalia.it/statistiche/tematiche/indagini-famiglie-imprese/bilanci-famiglie/"
         "documentazione/documenti/2022/Questionario_2022.pdf")
FONTE_IBF = "Banca d'Italia, Indagine sui bilanci delle famiglie italiane, archivio annuale 2022 (versione ottobre 2025)"
REAZIONI = {1: "ha ridotto i consumi di energia", 2: "ha ridotto altre spese", 3: "ha rinviato acquisti durevoli",
            4: "ha usato risparmi", 5: "ha ricevuto aiuti pubblici (es. bonus sociale)", 6: "ha fatto o rinegoziato debiti",
            7: "aiuto da familiari o amici", 8: "ha ritardato il pagamento di bollette",
            9: "ha investito in risparmio energetico", 10: "nessun cambiamento", 11: "altro"}
BONUS_CASA = {"DETRIMM1": "bonus ristrutturazioni 50%", "DETRIMM2": "ecobonus 50-65%", "DETRIMM3": "Superbonus 110%",
              "DETRIMM4": "bonus facciate", "DETRIMM5": "bonus mobili"}


def _quantile_pesati(s: pd.Series, w: pd.Series, n: int) -> np.ndarray:
    o = np.argsort(s.values, kind="stable")
    cw = np.cumsum(w.values[o]) / w.sum()
    q = np.empty(len(s), int)
    q[o] = np.minimum(np.ceil(cw * n - 1e-9).astype(int), n)
    return np.maximum(q, 1)


def _wmean(v: pd.Series, w: pd.Series) -> float:
    return float((v * w).sum() / w.sum())


def _wmedian(v: pd.Series, w: pd.Series) -> float:
    o = np.argsort(v.values)
    cw = np.cumsum(w.values[o]) / w.sum()
    return float(v.values[o][np.searchsorted(cw, 0.5)])


def ibf_carica() -> pd.DataFrame:
    r = requests.get(IBF, headers=HEADERS, timeout=300)
    r.raise_for_status()
    z = zipfile.ZipFile(io.BytesIO(r.content))
    leggi = lambda nome: pd.read_csv(z.open(next(n for n in z.namelist() if n.lower().endswith(nome))), low_memory=False)
    a, d, e, y = leggi("q22a.csv"), leggi("q22d.csv"), leggi("q22e.csv"), leggi("rfam22.csv")
    x = (a[["NQUEST", "pesofit", "NEQU"]].merge(d[["NQUEST", "GODABIT"] + list(BONUS_CASA)], on="NQUEST")
         .merge(e, on="NQUEST").merge(y[["NQUEST", "Y", "YCA2"]], on="NQUEST"))
    x["ynet"] = x.Y - x.YCA2.fillna(0)  # reddito netto senza affitto figurativo, come Eurostat
    x["dec"] = _quantile_pesati(x.ynet / x.NEQU, x.pesofit, 10)
    x["qui"] = (x.dec + 1) // 2
    x["elettricita"] = x.BOLLETTE2.fillna(0)
    x["gas"] = x.BOLLETTE3.fillna(0)
    x["energia"] = x.elettricita + x.gas
    # consumi annui come nel questionario (E09 + E10 + E11/12 + E13/12 + E14) x 12
    boll = x[[f"BOLLETTE{i}" for i in range(1, 7)]].fillna(0).sum(axis=1)
    x["consumi"] = 12 * (x.JCONSALC2.fillna(0) + x.JCONSALF2.fillna(0) + x.CONS2.fillna(0)) + boll + x.VIAGGIT.fillna(0)
    return x


def ibf_energia(x: pd.DataFrame) -> pd.DataFrame:
    righe = []
    for dec, g in list(x.groupby("dec")) + [(0, x)]:
        w = g.pesofit
        pos = g.ynet > 0
        quota_r = (g.energia / g.ynet).where(pos)
        quota_c = (g.energia / g.consumi).where(g.consumi > 0)
        righe.append({
            "decile_reddito_equivalente": "totale" if dec == 0 else dec,
            "famiglie_campione": len(g),
            "reddito_netto_medio_eur": round(_wmean(g.ynet, w)),
            "spesa_elettricita_media_eur": round(_wmean(g.elettricita, w)),
            "spesa_gas_media_eur": round(_wmean(g.gas, w)),
            "spesa_elettricita_gas_media_eur": round(_wmean(g.energia, w)),
            "quota_su_reddito_aggregata_pct": round(_wmean(g.energia, w) / _wmean(g.ynet, w) * 100, 1),
            "quota_su_reddito_mediana_pct": round(_wmedian(quota_r[pos], w[pos]) * 100, 1),
            "quota_su_consumi_mediana_pct": round(_wmedian(quota_c.dropna(), w[quota_c.notna()]) * 100, 1),
            "famiglie_oltre_10pct_reddito_pct": round(_wmean((quota_r > 0.10).astype(float)[pos], w[pos]) * 100, 1),
            "elettricita_mercato_tutelato_pct": round(_wmean((g.MKTEL == 2).astype(float), w) * 100, 1),
            "elettricita_non_sa_pct": round(_wmean((g.MKTEL == 3).astype(float), w) * 100, 1),
            "gas_mercato_tutelato_pct": round(_wmean((g.MKTGAS == 2).astype(float), w) * 100, 1),
            "cambio_contratto_da_meta_2021_pct": round(_wmean((g.MKSWC < 4).astype(float), w) * 100, 1),
            "arretrati_bollette_90gg_pct": round(_wmean((g.RITBOL == 1).astype(float), w) * 100, 1),
            "intende_investire_efficienza_pct": round(_wmean((g.ENINVEST == 1).astype(float), w) * 100, 1),
        })
    return pd.DataFrame(righe)


def ibf_reazioni(x: pd.DataFrame) -> pd.DataFrame:
    cols = [f"ENREACT{i}" for i in range(1, 5)]
    righe = []
    for q, g in list(x.groupby("qui")) + [(0, x)]:
        r = {"quinto_reddito_equivalente": "totale" if q == 0 else q}
        for k, nome in REAZIONI.items():
            r[nome] = round(_wmean(g[cols].eq(k).any(axis=1).astype(float), g.pesofit) * 100, 1)
        righe.append(r)
    return pd.DataFrame(righe)


def ibf_bonus_casa(x: pd.DataFrame, famiglie: float) -> pd.DataFrame:
    scala = famiglie / x.pesofit.sum()
    righe = []
    for col, nome in BONUS_CASA.items():
        usa = (x[col] == 1)
        tot = (x.pesofit * usa).sum()
        for q, g in x.groupby("qui"):
            u = (g[col] == 1)
            righe.append({"bonus": nome, "quinto_reddito_equivalente": q,
                          "famiglie_che_lo_usano_pct": round(_wmean(u.astype(float), g.pesofit) * 100, 1),
                          "quota_degli_utilizzatori_pct": round((g.pesofit * u).sum() / tot * 100, 1),
                          "famiglie_stimate": int(round((g.pesofit * u).sum() * scala, -3)),
                          "casi_campione": int(u.sum())})
    return pd.DataFrame(righe)


# --- 3. Eurostat: prezzi per fascia di consumo e povertà energetica ---------------------------------------------

def prezzi_fasce() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    e = eurostat("nrg_pc_204", geo=GEO, unit="KWH", currency="EUR", since="2024-S1")
    g = eurostat("nrg_pc_202", geo=GEO, unit="KWH", currency="EUR", since="2024-S1")
    out = []
    for d, nome in ((e, "elettricità"), (g, "gas")):
        p = d.pivot_table(index=["geo", "nrg_cons", "time"], columns="tax", values="valore").reset_index()
        p.insert(0, "vettore", nome)
        p["imposte_e_iva_pct_prezzo_finale"] = ((p.I_TAX - p.X_TAX) / p.I_TAX * 100).round(1)
        p = p.rename(columns={"I_TAX": "eur_kwh_tutto_compreso", "X_VAT": "eur_kwh_senza_iva", "X_TAX": "eur_kwh_senza_imposte"})
        out.append(p)
    prezzi = pd.concat(out, ignore_index=True)
    prezzi.attrs.update(url=e.attrs["url"] + " ; " + g.attrs["url"], aggiornato=e.attrs.get("aggiornato"))

    c = eurostat("nrg_pc_204_c", geo=GEO, currency="EUR", since="2024")
    comp = c.pivot_table(index=["geo", "nrg_cons", "time"], columns="nrg_prc", values="valore").reset_index()
    # TAX_FEE_LEV_CHRG comprende già IVA (VAT), oneri per le rinnovabili (TAX_RNW), capacità (TAX_CAP),
    # imposte ambientali/accise (TAX_ENV), nucleare (TAX_NUC) e altro (OTH); ALLOW_OTH sono gli sgravi
    tot = comp[["NRG_SUP", "NETC", "TAX_FEE_LEV_CHRG"]].sum(axis=1) - comp["ALLOW_OTH"].fillna(0)
    comp["totale_ricostruito_eur_kwh"] = tot.round(4)
    comp["rete_oneri_imposte_pct_totale"] = ((comp.NETC + comp.TAX_FEE_LEV_CHRG - comp.ALLOW_OTH.fillna(0)) / tot * 100).round(1)
    comp["oneri_rinnovabili_eur_kwh"] = comp.TAX_RNW
    comp.attrs.update(url=c.attrs["url"], aggiornato=c.attrs.get("aggiornato"))

    p1 = eurostat("ilc_mdes01", geo=GEO, hhcomp="TOTAL", since="2015")
    p1["indicatore"] = "non riesce a riscaldare adeguatamente la casa, % persone"
    p2 = eurostat("ilc_mdes07", geo=GEO, hhcomp="TOTAL", since="2015")
    p2["indicatore"] = "arretrati sulle bollette, % persone"
    pov = pd.concat([p1, p2], ignore_index=True)
    pov["gruppo"] = pov.rskpovth.map({"TOTAL": "tutti", "A_60": "sopra la soglia di povertà", "B_60": "sotto la soglia di povertà"})
    pov = pov[["indicatore", "geo", "gruppo", "time", "valore", "flag"]]
    pov.attrs.update(url=p1.attrs["url"] + " ; " + p2.attrs["url"], aggiornato=p1.attrs.get("aggiornato"))
    return prezzi, comp, pov


# --- 4. Caro energia 2022: chi è stato compensato (Banca d'Italia, QEF 738) ------------------------------------

QEF738 = "https://www.bancaditalia.it/pubblicazioni/qef/2022-0738/QEF_738_22.pdf"


def caro_energia_quinti() -> pd.DataFrame:
    """Tavola 2 del QEF 738 (Curci, Savegnago, Zevi, Zizza, dicembre 2022), euro per famiglia, 2022, modello BIMic.
    Perdita di potere d'acquisto per i rincari senza misure e attenuazione delle misure, per quinto di reddito."""
    t = pd.DataFrame({
        "quinto_reddito": [1, 2, 3, 4, 5, "media"],
        "perdita_senza_misure_eur": [2305, 2675, 3160, 3497, 4292, 3186],
        "attenuazione_totale_eur": [1307, 1356, 1205, 1224, 1115, 1241],
        "di_cui_oneri_accise_iva_eur": [468, 567, 642, 685, 811, None],
        "di_cui_bonus_sociale_eur": [365, 206, 27, 3, 0, None],
        "di_cui_una_tantum_200_150_eur": [392, 441, 374, 341, 189, None],
    })
    t["tasso_compensazione_pct"] = (t.attenuazione_totale_eur / t.perdita_senza_misure_eur * 100).round(0)
    t["quota_misure_non_mirate_su_attenuazione_pct"] = (t.di_cui_oneri_accise_iva_eur / t.attenuazione_totale_eur * 100).round(0)
    return t


# --- 4b. [Stima] costo dell'ETS2 per quinto di spesa -----------------------------------------------------------

def ets2_stima(s: pd.DataFrame, famiglie: float) -> pd.DataFrame:
    """[Stima] GovernAI del costo diretto dell'ETS2 per le famiglie, per quinto di spesa equivalente (spesa ISTAT 2025).

    Ipotesi: prezzo della CO2 di 45 euro/t (il riferimento del tetto della direttiva, in euro 2020), trasferito per intero.
    Gas: 1,97 kg CO2/Smc -> 0,089 euro/Smc, con IVA circa 0,10 su un prezzo al dettaglio di circa 1,12-1,25 euro/Smc
    (ARERA 2025: 112,4 c/m3 nel libero) = +8%. Carburanti: benzina 2,3 e gasolio 2,65 kg CO2/litro -> 0,10-0,12 euro/l,
    con IVA 0,13-0,15 su circa 1,70-1,80 euro/l = +8%. Combustibili liquidi (gasolio e GPL da riscaldamento) +8%.
    Nessuna reazione dei consumi (limite superiore nel breve periodo); esclusi gli effetti indiretti sui prezzi di beni e servizi.
    A 100 euro/t il costo è circa 2,2 volte."""
    a = s[(s.anno == s.anno.max()) & s.coicop.isin(["0452", "0453", "0722"])]
    tot = s[(s.anno == s.anno.max()) & (s.coicop == "0452")][["quinto", "euro_mese", "quota_spesa_totale_pct"]]
    tot = tot.assign(spesa_totale_mese=tot.euro_mese / tot.quota_spesa_totale_pct * 100)[["quinto", "spesa_totale_mese"]]
    g = a.pivot_table(index="quinto", columns="coicop", values="euro_mese").reset_index().merge(tot, on="quinto")
    aumento = 0.08
    g["spesa_fossile_annua_eur"] = ((g["0452"] + g["0453"] + g["0722"]) * 12).round(0)
    g["costo_ets2_45_eur_anno"] = (g.spesa_fossile_annua_eur * aumento).round(0)
    g["costo_ets2_45_pct_spesa_totale"] = (g.costo_ets2_45_eur_anno / (g.spesa_totale_mese * 12) * 100).round(2)
    g["di_cui_carburanti_eur"] = (g["0722"] * 12 * aumento).round(0)
    g["costo_ets2_100_eur_anno"] = (g.costo_ets2_45_eur_anno * 100 / 45).round(0)
    g["costo_totale_45_mld"] = (g.costo_ets2_45_eur_anno * famiglie / 5 / 1e9).round(2)
    g.loc[g.quinto == "totale", "costo_totale_45_mld"] = round(float(g.loc[g.quinto == "totale", "costo_ets2_45_eur_anno"].iloc[0]) * famiglie / 1e9, 2)
    g = g.rename(columns={"0452": "gas_eur_mese", "0453": "combustibili_liquidi_eur_mese", "0722": "carburanti_eur_mese"})
    g["spesa_totale_mese"] = g.spesa_totale_mese.round(0)
    g["anno_spesa"] = int(s.anno.max())
    return g


# --- 5. Cifre trascritte --------------------------------------------------------------------------------------

def cifre_trascritte() -> pd.DataFrame:
    A_RA = "https://www.arera.it/fileadmin/allegati/com_stampa/26/Comunicato_stampa_ARERA__I_numeri_della_Relazione_Annuale_2025.pdf"
    A_B23 = "https://www.arera.it/comunicati-stampa/dettaglio/energia-nel-2023-oltre-75-milioni-di-bonus-sociali-24"
    A_B25 = "https://www.arera.it/fileadmin/allegati/com_stampa/26/26.11.16_Comunicato_ARERA_Rapporto_Bonus_sociali_energia_2025.pdf"
    A_ISEE = "https://www.arera.it/comunicati-stampa/dettaglio/bonus-sociali-arera-alza-a-9796-euro-la-soglia-isee-per-laccesso-alle-agevolazioni-per-acqua-luce-gas-e-rifiuti"
    A_TAB = "https://www.arera.it/fileadmin/allegati/docs/25/588-2025-R-com-TABELLE.xlsx"
    A_MON = "https://www.arera.it/fileadmin/allegati/docs/26/354-2026-I-com.pdf"
    A_EL = "https://www.arera.it/comunicati-stampa/dettaglio/elettricita-maggior-tutela-373-nel-iv-trimestre-2026-per-i-clienti-vulnerabili"
    A_GAS = "https://www.arera.it/fileadmin/allegati/com_stampa/26/Nota_stampa_aggiornamento_mensile_vulnerabili_gas_SETTEMBRE_2026.pdf"
    A_21 = "https://www.arera.it/fileadmin/EN/PRESS/2021/210630eng.pdf"
    OIPE = "https://oipeosservatorio.it/wp-content/uploads/2025/12/2025_PE_ITA_2024.pdf"
    BI1083 = "https://www.bancaditalia.it/pubblicazioni/qef/2026-1083/QEF_1083_26.pdf"
    DFP = "https://documenti.camera.it/leg19/dossier/testi/DFP008.htm"
    UPB = "https://www.upbilancio.it/wp-content/uploads/2022/10/Sintesi-Flash-2_2022.pdf"
    BRU = "https://www.bruegel.org/blog-post/fiscal-side-europes-energy-crisis-facts-problems-and-prospects"
    SCF = "https://eur-lex.europa.eu/eli/C/2025/1597/oj/eng"
    PSC = "https://www.qualenergia.it/articoli/piano-sociale-per-clima-93-miliardi-pronto-invio-bruxelles/"
    AI = "https://www.istat.it/it/files/2022/07/FOCUS-AREE-INTERNE-2021.pdf"
    TE = "https://www.teleborsa.it/DettaglioNews/99_2026-10-13_TLB/Transport-poverty-quasi-una-famiglia-italiana-su-cinque-fatica-a-sostenere-il-costo-della-mobilit.html"
    UPB23 = "https://www.upbilancio.it/wp-content/uploads/2023/03/Sintesi-Audizione-incentivi-fisc_edil.pdf"
    ENEA = "https://www.avvenire.it/rubriche/zerovirgola/il-superbonus-ci-e-costato-come-sei-finanziarie-pero_103976"
    r = [
        # Bonus sociale
        ("bonus_soglia_isee_2025", 9530, "euro ISEE", "2025", "ARERA, I numeri della Relazione annuale 2025 (20.000 con 4+ figli)", A_RA),
        ("bonus_soglia_isee_2026", 9796, "euro ISEE", "2026", "ARERA, delibera 2/2026/R/com (comunicato 23/1/2026)", A_ISEE),
        ("bonus_soglia_isee_2023_rafforzata", 15000, "euro ISEE", "2023", "L. 197/2022 art. 1 c. 17 (via comunicato ARERA)", A_B23),
        ("bonus_elettrico_beneficiari_2021", 2.5, "mln", "2021", "ARERA, comunicato 19/7/2024 (gas 1,5 mln)", A_B23),
        ("bonus_elettrico_beneficiari_2022", 3.8, "mln", "2022", "ARERA, comunicato 19/7/2024 (gas 2,4 mln)", A_B23),
        ("bonus_elettrico_beneficiari_2023", 4.576, "mln", "2023", "ARERA, comunicato 19/7/2024 (gas poco più di 3 mln; 7,6 mln bonus, oltre 2,4 mld)", A_B23),
        ("bonus_elettrico_beneficiari_2024", 2.8, "mln", "2024", "ARERA, Rapporto bonus sociali 2025, comunicato 17/11/2026 (gas 1,7 mln)", A_B25),
        ("bonus_elettrico_beneficiari_2025", 2.7, "mln", "2025", "ARERA, Rapporto bonus sociali 2025 (gas oltre 1,6 mln)", A_B25),
        ("bonus_ordinari_costo_2025", 1.3, "mld euro", "2025", "ARERA, Rapporto bonus sociali 2025 ('quasi'; la Relazione annuale riporta cifre diverse)", A_B25),
        ("bonus_straordinario_200_famiglie_2025", 3.4, "mln", "2025", "ARERA, Rapporto bonus sociali 2025 (DL 19/2025, ISEE fino a 25.000; 683 mln)", A_B25),
        ("famiglie_isee_sotto_soglia_2025", 4.0, "mln (oltre)", "2025", "ARERA, Relazione annuale 2025 (famiglie con ISEE sotto 9.530 entrate nella procedura)", A_RA),
        ("bonus_elettrico_importo_2026_1_2_comp", 146.00, "euro/anno", "2026", "ARERA, delibera 588/2025, tab. 10 (3-4 comp. 186,15; oltre 4: 204,40)", A_TAB),
        ("bonus_gas_importo_2026_zona_E_riscald", 157.29, "euro/anno", "2026", "ARERA, delibera 588/2025, tab. 11-12 (solo acqua calda e cottura 39,16)", A_TAB),
        ("bonus_automatico_famiglie_mai_domanda_2021", 66, "% dei beneficiari 2021", "2021", "ARERA, comunicato giugno 2021: oltre 3 mln, due terzi mai fatto domanda", A_21),
        # Mercato e vulnerabili
        ("pod_domestici_maggior_tutela_vulnerabili_2025", 3.2, "mln", "2025", "ARERA, Relazione annuale 2025 (10,4% dei 30,5 mln)", A_RA),
        ("pod_domestici_stg_2025", 3.0, "mln", "2025", "ARERA, Relazione annuale 2025 (9,9%)", A_RA),
        ("pod_domestici_mercato_libero_2025", 24.3, "mln", "2025", "ARERA, Relazione annuale 2025 (79,7%)", A_RA),
        ("prezzo_maggior_tutela_gen2026", 27.97, "c€/kWh con imposte", "gen-2026", "ARERA, Relazione annuale 2025 (cliente 2.000 kWh, 3 kW)", A_RA),
        ("prezzo_stg_gen2026", 25.3, "c€/kWh con imposte", "gen-2026", "ARERA, Relazione annuale 2025", A_RA),
        ("gas_prezzo_libero_2025", 112.4, "c€/m3", "2025", "ARERA, Relazione annuale 2025 (vulnerabili 93,5)", A_RA),
        ("gas_prezzo_vulnerabili_2025", 93.5, "c€/m3", "2025", "ARERA, Relazione annuale 2025", A_RA),
        ("risparmio_migliore_offerta_elettricita_2025", 114, "euro/anno", "2025", "ARERA, Monitoraggio retail 2025 (rapporto 354/2026, -16%, 2.000 kWh)", A_MON),
        ("risparmio_migliore_offerta_gas_2025", 195, "euro/anno", "2025", "ARERA, Monitoraggio retail 2025 (-11%, 1.400 Smc)", A_MON),
        ("vulnerabili_quota_pod_domestici_dic2025", 36.4, "%", "dic-2025", "ARERA, Monitoraggio retail 2025 (26,1% nel libero, 9,9% in maggior tutela)", A_MON),
        ("sospensioni_richieste_libero_elettr_2025", 3.3, "% punti domestici", "2025", "ARERA, Monitoraggio retail 2025, cap. 8 (maggior tutela 2,6; STG 2,1)", A_MON),
        ("sospensioni_richieste_libero_gas_2025", 2.0, "% punti domestici", "2025", "ARERA, Monitoraggio retail 2025, cap. 8 (tutela vulnerabili 1,9)", A_MON),
        # Struttura bolletta
        ("bolletta_el_vulnerabili_IVtrim2026", 43.43, "c€/kWh", "IV-2026", "ARERA, comunicato 29/9/2026 (+37,3% sul trimestre)", A_EL),
        ("bolletta_el_quota_materia_energia", 68.6, "%", "IV-2026", "ARERA, comunicato 29/9/2026 (approvvigionamento 63,7 + vendita 4,9)", A_EL),
        ("bolletta_el_quota_rete", 14.2, "%", "IV-2026", "ARERA, comunicato 29/9/2026", A_EL),
        ("bolletta_el_quota_oneri_sistema", 7.6, "%", "IV-2026", "ARERA, comunicato 29/9/2026 (3,32 c€/kWh)", A_EL),
        ("bolletta_el_quota_imposte", 9.6, "%", "IV-2026", "ARERA, comunicato 29/9/2026 (IVA e accise 4,18 c€/kWh)", A_EL),
        ("bolletta_el_spesa_annua_2026", 665.38, "euro/anno", "2026", "ARERA, comunicato 29/9/2026 (2025: 608,72)", A_EL),
        ("bolletta_gas_vulnerabili_set2026", 162.02, "c€/m3", "set-2026", "ARERA, nota 2/10/2026 (cliente tipo 1.100 m3)", A_GAS),
        ("bolletta_gas_quota_imposte", 24.41, "%", "set-2026", "ARERA, nota 2/10/2026 (oneri 3,07; rete 14,93; materia 53,99)", A_GAS),
        # Povertà energetica
        ("oipe_famiglie_pe_2024", 2.4, "mln", "2024", "OIPE, La povertà energetica in Italia nel 2024 (17/12/2025): 9,1%, IC 8,4-9,7", OIPE),
        ("oipe_pe_famiglie_con_minori_2024", 11.4, "%", "2024", "OIPE 2024", OIPE),
        ("oipe_pe_puglia_2024", 18.1, "%", "2024", "OIPE 2024 (minimo Lazio 5,0)", OIPE),
        ("oipe_bonus_erogati_2024", 4.5, "mln", "2024", "OIPE 2024 su dati ARERA (7,58 mln nel 2023; importi da 2.143 a 453 mln)", OIPE),
        ("oipe_quota_pe_con_bonus_elettrico", 20, "% circa (meno di un quinto)", "2024", "OIPE 2024", OIPE),
        ("pniec2020_obiettivo_pe_2030", 7.5, "% famiglie (7-8)", "2030", "PNIEC 2020, citato in Banca d'Italia QEF 1083/2026", BI1083),
        ("mercato_libero_quota_famiglie_el_2023", 70.7, "%", "2023", "Banca d'Italia QEF 1083/2026 (gas 74,1%)", BI1083),
        # Caro energia
        ("misure_caro_energia_2022_totale", 60.47, "mld euro", "2022", "Camera-RGS, dossier DFP 8 (marzo 2023)", DFP),
        ("misure_2022_azzeramento_oneri", 12.447, "mld euro", "2022", "Camera-RGS, dossier DFP 8 (elettricità 9,015; gas 3,432)", DFP),
        ("misure_2022_accise_iva_carburanti", 5.955, "mld euro", "2022", "Camera-RGS, dossier DFP 8", DFP),
        ("misure_2022_iva_gas_5", 2.489, "mld euro", "2022", "Camera-RGS, dossier DFP 8", DFP),
        ("misure_2022_crediti_imposta_imprese", 20.263, "mld euro", "2022", "Camera-RGS, dossier DFP 8", DFP),
        ("misure_2022_bonus_sociale", 2.811, "mld euro", "2022", "Camera-RGS, dossier DFP 8", DFP),
        ("misure_2022_indennita_200_150", 8.866, "mld euro", "2022", "Camera-RGS, dossier DFP 8", DFP),
        ("misure_set2021_gen2023_bruegel", 92.7, "mld euro", "set-2021/gen-2023", "Bruegel, dataset sulle misure nazionali (stanziamenti)", BRU),
        ("bi738_perdita_potere_acquisto_senza_misure", 81.3, "mld euro", "2022", "Banca d'Italia QEF 738 (49,6 con le misure)", QEF738),
        ("bi738_gini_neutralizzato", 70, "% dell'aumento", "2022", "Banca d'Italia QEF 738 (Gini da 34,7 a 36,7 senza misure)", QEF738),
        ("upb_accise_decile_ricco_su_povero", 6.5, "volte", "2022", "UPB, Flash 2/2022, p. 13, via Pagella Politica (stampa; sito UPB non raggiungibile)", UPB),
        ("upb_misure_contenimento_aumento_spesa", 46, "%", "2022", "UPB, Flash 2/2022 (via sintesi; primo decile -88%)", UPB),
        # ETS2 e Fondo sociale per il clima
        ("fsc_dotazione_ue_2026_2032", 65, "mld euro", "2026-2032", "Commissione UE, orientamenti C/2025/1597 (54,6 se ETS2 dal 2028)", SCF),
        ("fsc_italia_quota_ue", 7.02, "mld euro", "2026-2032", "stampa (Renewable Matter, 7/8/2026), coerente con il 10,81% del Reg. 2023/955", PSC),
        ("piano_sociale_clima_totale", 9.3, "mld euro", "2026-2032", "stampa (QualEnergia): circa 7 UE + 2,3 cofinanziamento", PSC),
        ("piano_sociale_clima_sostegno_reddito", 1.34, "mld euro", "2026-2032", "stampa (QualEnergia, Renewable Matter): 'bonus sociale plus' fino a 400 euro/anno, ISEE fino a 25.000", PSC),
        ("piano_sociale_clima_trasporti", 4.6, "mld euro", "2026-2032", "stampa (QualEnergia): di cui Il mio conto mobilità circa 1,74", PSC),
        ("piano_sociale_clima_edifici", 3.3, "mld euro", "2026-2032", "stampa (QualEnergia): soprattutto ERP in classe F-G", PSC),
        # Superbonus
        ("superbonus_onere_stato_fine2025", 124, "mld euro", "2025", "ENEA via stampa (Avvenire)", ENEA),
        ("upb_bonus_edilizi_2008_2019_meta_al_10pct", 50, "% delle detrazioni", "2008-2019", "UPB, audizione 16/3/2023 (al 10% più ricco dei contribuenti; oltre il 60% al Nord)", UPB23),
        # Trasporti
        ("aree_interne_residenti", 13.43, "mln", "2020", "ISTAT, Focus aree interne 2022 (22,7% della popolazione, 3.834 comuni)", AI),
        ("aree_interne_periferici_ultraperiferici", 5.3, "mln (circa)", "2020", "ISTAT, Focus aree interne 2022 (periferici 7,9%, ultraperiferici circa 1,2%)", AI),
        ("comuni_scarse_alternative_auto", 766, "comuni", "2024", "T&E/Università della Tuscia via stampa (Teleborsa, 13/10/2026)", TE),
        ("famiglie_poverta_trasporti", 4.9, "mln", "2024", "T&E/Università della Tuscia via stampa (18,46%; 643.189 dei primi tre decili vulnerabili ai carburanti)", TE),
    ]
    return pd.DataFrame(r, columns=["dato", "valore", "unita", "periodo", "fonte", "url"])


# --- main ----------------------------------------------------------------------------------------------------

def main() -> int:
    pd.set_option("display.width", 250)
    s = istat_quinti()
    salva(s, "03c_spesa_energia_quinti_istat", FONTE_ISTAT, s.attrs["url"],
          "euro al mese per famiglia e % della spesa totale; quinti di spesa equivalente (non di reddito); Coicop 2018", area=AREA)
    print("\n== Quota della spesa per energia della casa e carburanti, per quinto di spesa (ISTAT)\n",
          s[s.coicop.isin(["045", "0722"])].pivot_table(index=["voce", "quinto"], columns="anno", values="quota_spesa_totale_pct").to_string())

    x = ibf_carica()
    fam = 26.15e6  # famiglie residenti 2022 (Eurostat lfst_hhnhtych), come in 04c_casa_redditi.py
    en = ibf_energia(x)
    salva(en, "03c_ibf_energia_decili", FONTE_IBF, IBF + " ; questionario: " + QUEST,
          "elettricità e gas (gas comprensivo del riscaldamento, dom. E11) nel 2022, per decile del reddito netto equivalente "
          "(senza affitti figurativi); mercato (E19-E21), arretrati 90 gg (E25), investimenti (E23); elaborazione GovernAI", area=AREA)
    print("\n== IBF 2022: elettricità e gas per decile di reddito\n", en.to_string(index=False))
    re_ = ibf_reazioni(x)
    salva(re_, "03c_ibf_reazioni_rincari", FONTE_IBF, IBF + " ; questionario: " + QUEST,
          "% famiglie per reazione ai rincari dell'energia 2022 (dom. E22, fino a 4 risposte), per quinto di reddito equivalente", area=AREA)
    print("\n== IBF 2022: reazioni ai rincari per quinto\n", re_.T.to_string())
    bc = ibf_bonus_casa(x, fam)
    salva(bc, "03c_ibf_bonus_casa_quinti", FONTE_IBF, IBF + " ; questionario: " + QUEST,
          "famiglie che nel 2022 hanno goduto di bonus edilizi (dom. D26), per quinto di reddito equivalente; famiglie riportate a 26,15 mln", area=AREA)
    print("\n== IBF 2022: bonus edilizi per quinto\n", bc.pivot_table(index="bonus", columns="quinto_reddito_equivalente", values="quota_degli_utilizzatori_pct").to_string())

    prezzi, comp, pov = prezzi_fasce()
    salva(prezzi, "03c_prezzi_fasce_consumo", "Eurostat nrg_pc_204, nrg_pc_202", prezzi.attrs["url"],
          "prezzi semestrali per le famiglie, euro/kWh, per fascia di consumo annuo; imposte = differenza tra prezzo con tutto e senza imposte", area=AREA)
    salva(comp, "03c_componenti_prezzo_elettrico", "Eurostat nrg_pc_204_c", comp.attrs["url"],
          "componenti annue del prezzo elettrico per fascia: NRG_SUP energia e vendita, NETC rete, TAX_FEE_LEV_CHRG imposte e oneri, ALLOW_OTH sgravi", area=AREA)
    salva(pov, "03c_eurostat_poverta_energetica", "Eurostat ilc_mdes01, ilc_mdes07", pov.attrs["url"],
          "% persone; B_60 = sotto il 60% del reddito mediano", area=AREA)
    t = prezzi[(prezzi.vettore == "elettricità") & (prezzi.time == prezzi.time.max())]
    print("\n== Elettricità, ultimo semestre, per fascia\n", t.to_string(index=False))
    print("\n== Componenti elettricità IT\n", comp[comp.geo == "IT"].to_string(index=False))

    ce = caro_energia_quinti()
    salva(ce, "03c_caro_energia_quinti", "Banca d'Italia, QEF 738/2022 (Curci, Savegnago, Zevi, Zizza), tavola 2; tasso di compensazione calcolato da GovernAI",
          QEF738, "[Stima] tasso = attenuazione / perdita senza misure; euro per famiglia, 2022", area=AREA)
    print("\n== Caro energia 2022 per quinto (Banca d'Italia QEF 738)\n", ce.to_string(index=False))

    et = ets2_stima(s, fam)
    salva(et, "03c_ets2_costo_quinti", "Elaborazione GovernAI su ISTAT, spese delle famiglie (ultimo anno disponibile)", s.attrs["url"],
          "[Stima] costo diretto ETS2 a 45 euro/t (+8% su gas, gasolio da riscaldamento e carburanti), nessuna reazione dei consumi; "
          "famiglie 26,15 mln divise per quinti", area=AREA)
    print("\n== [Stima] ETS2 per quinto di spesa\n", et.to_string(index=False))

    ct = cifre_trascritte()
    salva(ct, "03c_cifre_trascritte", "ARERA, OIPE, Banca d'Italia, Camera-RGS, UPB, Commissione UE, ISTAT, stampa (indicata)",
          "vedi colonna url", "cifre lette nei documenti; '(stampa)' quando la fonte è un articolo", area=AREA)
    print(f"\n{len(ct)} cifre trascritte")
    return 0


if __name__ == "__main__":
    sys.exit(main())
