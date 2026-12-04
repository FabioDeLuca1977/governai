"""Area 09 (PA): quanto conta dove abiti per i servizi amministrativi che ricevi.

Sei blocchi, per regione, classe di popolazione del comune, area interna e ripartizione:
1. Tempi di pagamento delle fatture commerciali per singolo ente (MEF-RGS, Piattaforma crediti commerciali, file
   «Pagamenti e relativi tempi medi ponderati», fatture 2023 e 2025): comuni, Regioni, enti sanitari.
   Gli enti sono collegati al comune con l'Indice PA (codice IPA -> codice ISTAT del comune).
2. PA digitale 2026 (PNRR, Missione 1, misure 1.2, 1.3.1, 1.4.1, 1.4.3, 1.4.4, 1.4.5): candidature dei comuni con
   stato (A assegnata, E erogata dopo l'asseverazione, R rinuncia), open data del Dipartimento per la
   trasformazione digitale su GitHub. Quota di comuni che hanno completato ciascun servizio digitale.
3. Uso dei servizi pubblici online per regione NUTS2 (Eurostat isoc_r_gov_i), confronto con le regioni UE.
4. Qualità percepita del governo locale: European Quality of Government Index 2024 (Università di Göteborg) per
   regione NUTS2, confronto con le 210 regioni UE.
5. Capacità di spesa della coesione 2021-2027: pagamenti UE per programma (Commissione, Cohesion Open Data,
   dataset pbbz-hmfu), programmi regionali italiani e media degli Stati membri.
6. Cifre TRASCRITTE da PDF (09h_cifre_trascritte): segretari comunali e sedi vacanti (DPCM 2024 e 2026), personale
   dei comuni per regione, classe, età e titolo di studio (IFEL 2025 su Conto annuale RGS), dissesti e
   riequilibri (Camera dei deputati su Corte dei conti), tempi di pagamento nazionali (RGS).

Esecuzione: PYTHONIOENCODING=utf-8 python 09h_pa_territori.py   (dalla cartella dati/script)
Scrive dati/serie/09h_*.csv e il registro _registro_09h.csv. I file scaricati sono in dati/raw/09h_*.
"""
from __future__ import annotations

import io
import re
import zipfile

import numpy as np
import pandas as pd
import requests

from fonti import HEADERS, RAW, eurostat, salva, scarica

AREA = "09h"
EU27 = ("AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU",
        "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK")

RGS_DIR = ("https://www.rgs.mef.gov.it/_Documenti/VERSIONE-I/tempi_di_pagamento_e_debiti_commerciali_delle_pubbliche_"
           "amministrazioni/monitoraggio_dei_tempi_di_pagamento_delle_pubbliche_amministrazioni/"
           "il_monitoraggio_dello_stock_di_debiti_commerciali_residui")
URL_TP = {
    2023: f"{RGS_DIR}/2023/Tempi-di-pagamento/Fatture-del-2023-Pagamenti-e-relativi-tempi-medi-ponderati-di-pagamento-e-di-ritardo.xlsx",
    2025: f"{RGS_DIR}/2025/Tempi-di-pagamento/Fatture-del-2025-Pagamenti-e-relativi-tempi-medi-ponderati-di-pagamento-e-di-ritardo.xlsx",
}
URL_TP_PAGINA = ("https://www.rgs.mef.gov.it/VERSIONE-I/tempi_di_pagamento_e_debiti_commerciali_delle_pubbliche_"
                 "amministrazioni/monitoraggio/dati_per_singola_amministrazione/")
URL_TP_NOTA = ("https://www.rgs.mef.gov.it/VERSIONE-I/tempi_di_pagamento_e_debiti_commerciali_delle_pubbliche_"
               "amministrazioni/monitoraggio/monitoraggio_dei_tempi_di_pagamento/")
URL_IPA = ("https://indicepa.gov.it/ipa-dati/dataset/5baa3eb8-266e-455a-8de8-b1f434c279b2/resource/"
           "d09adf99-dc10-4349-8c53-27b1e5aa97b6/download/enti.xlsx")
URL_ELENCO = "https://www.istat.it/storage/codici-unita-amministrative/Elenco-comuni-italiani.csv"
URL_AI = "https://www.istat.it/wp-content/uploads/2022/07/20220715_Elenco_Comuni_Classi_di_Aree_Interne.xlsx"
URL_POSAS = "https://demo.istat.it/data/posas/POSAS_2026_it_Comuni.zip"
URL_PAD = "https://raw.githubusercontent.com/teamdigitale/padigitale2026-opendata/main/data/candidature_comuni_finanziate.csv"
URL_PAD_REPO = "https://github.com/teamdigitale/padigitale2026-opendata"
URL_EQI = "https://www.qogdata.pol.gu.se/data/qog_eqi_long_24.csv"
URL_EQI_PAG = "https://www.gu.se/en/quality-government/european-quality-of-government-index"
URL_COH = "https://cohesiondata.ec.europa.eu/resource/pbbz-hmfu.json"
URL_COH_PAG = "https://cohesiondata.ec.europa.eu/2021-2027-Finances/2021-2027-EU-payment-details-timeseries-/pbbz-hmfu"
URL_DPCM24 = "https://www.funzionepubblica.gov.it/media/jtpboltg/dpcm_20-9-24_autorizzazione_ex_ages_125_segretari.pdf"
URL_DPCM26 = "https://www.funzionepubblica.gov.it/media/5pxhuzqu/dpcm-8-gennaio-2026_98_segretari_comunali.pdf"
URL_IFEL = "https://lavoripubblici.it/documenti2025/lvpb1/rapporto-ifel-personale-comuni-italiani.pdf"
URL_CAMERA_DISS = "https://temi.camera.it/leg19/temi/19_dissesto-e-predissesto-finanziario-degli-enti-locali.html"
ES = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"

CLASSI = [(0, 1000, "fino a 1.000"), (1000, 5000, "1.001-5.000"), (5000, 20000, "5.001-20.000"),
          (20000, 60000, "20.001-60.000"), (60000, 250000, "60.001-250.000"), (250000, 10**8, "oltre 250.000")]
AI_DESC = {"A": "Polo", "B": "Polo intercomunale", "C": "Cintura", "D": "Intermedio", "E": "Periferico",
           "F": "Ultraperiferico"}
RIPART = {"1": "Nord", "2": "Nord", "3": "Centro", "4": "Mezzogiorno", "5": "Mezzogiorno"}


# --- Anagrafe dei comuni -----------------------------------------------------------------------------------------

def anagrafe() -> pd.DataFrame:
    """Un comune per riga: codice ISTAT, catastale, regione, NUTS2, ripartizione, popolazione 2026, classe, area interna."""
    p = scarica(URL_ELENCO, "09h_istat_elenco_comuni.csv")
    e = pd.read_csv(p, sep=";", encoding="latin1", dtype=str)
    e = e.iloc[:, [0, 4, 8, 10, 19, 24]]
    e.columns = ["cod_reg", "istat", "cod_rip", "regione", "catastale", "nuts2"]
    e["ripartizione"] = e.cod_rip.map(RIPART)
    # Trentino-Alto Adige: due NUTS2 (ITH1 Bolzano, ITH2 Trento); nell'elenco la regione è unica
    e.loc[e.nuts2 == "ITH1", "regione"] = "Bolzano"
    e.loc[e.nuts2 == "ITH2", "regione"] = "Trento"
    e["regione"] = e.regione.str.split("/").str[0].str.strip()
    # popolazione al 1.1.2026 (POSAS, riga 999 = totale)
    z = RAW / "09h_POSAS_2026_it_Comuni.zip"
    if not z.exists():
        alt = RAW / "09_POSAS_2026_it_Comuni.zip"
        z = alt if alt.exists() else scarica(URL_POSAS, z.name)
    with zipfile.ZipFile(z) as zf:
        pop = pd.read_csv(zf.open(zf.namelist()[0]), sep=";", skiprows=1, dtype={"Codice comune": str})
    pop = pop[pop["Età"] == 999][["Codice comune", "Totale"]].rename(columns={"Codice comune": "istat", "Totale": "pop"})
    e = e.merge(pop, on="istat", how="left")
    e["classe"] = pd.cut(e["pop"], [c[0] for c in CLASSI] + [CLASSI[-1][1]], labels=[c[2] for c in CLASSI])
    # aree interne 2021-27 (geografia 2020: i comuni fusi dopo il 2020 restano senza classe)
    pa = scarica(URL_AI, "09h_istat_aree_interne_2020.xlsx")
    ai = pd.read_excel(pa, header=2, dtype=str)
    ai = ai[[ai.columns[0], "CODICE_Aree_Interne 2021-2027"]]
    ai.columns = ["istat", "ai"]
    e = e.merge(ai, on="istat", how="left")
    e["area_interna"] = e.ai.map(AI_DESC)
    e["ai_gruppo"] = np.where(e.ai.isin(["D", "E", "F"]), "Aree interne (D-E-F)",
                              np.where(e.ai.isin(["A", "B", "C"]), "Centri e cintura (A-B-C)", None))
    return e


def ipa_comune() -> pd.DataFrame:
    """Codice IPA -> codice ISTAT del comune della sede (solo queste due colonne dell'Indice PA)."""
    p = scarica(URL_IPA, "09h_ipa_enti.xlsx")
    d = pd.read_excel(p, usecols=["Codice_IPA", "Codice_comune_ISTAT", "Tipologia", "Codice_Categoria"], dtype=str)
    d["ipa"] = d.Codice_IPA.str.lower().str.strip()
    d["istat"] = d.Codice_comune_ISTAT.str.replace(r"\.0$", "", regex=True).str.zfill(6)
    return d[["ipa", "istat", "Codice_Categoria"]]


# --- 1. Tempi di pagamento -------------------------------------------------------------------------------------

def leggi_tp(anno: int) -> pd.DataFrame:
    p = scarica(URL_TP[anno], f"09h_rgs_tempi_pagamento_fatture_{anno}.xlsx")
    raw = pd.read_excel(p, header=None)
    # riga di intestazione = quella che contiene "Tempo Medio Ponderato di Pagamento"
    r = next(i for i in range(6) if raw.iloc[i].astype(str).str.contains("Tempo Medio Ponderato di Pagamento").any())
    cols = [str(c).replace("\n", " ").strip() for c in raw.iloc[r]]
    d = raw.iloc[r + 1:].copy()
    d.columns = [f"c{i}" for i in range(len(cols))]
    nome = {}
    for i, c in enumerate(cols):
        if c.startswith("Importo commerciale dovuto"):
            nome[f"c{i}"] = "dovuto"
        elif c.startswith("Importo commerciale pagato"):
            nome[f"c{i}"] = "pagato"
        elif c.startswith("Tempo Medio Ponderato di Pagamento"):
            nome[f"c{i}"] = "tmp"
        elif c.startswith("Tempo Medio ponderato di Ritardo") or c.startswith("Tempo Medio ponderato di  Ritardo"):
            nome[f"c{i}"] = "tmr"
        elif c.startswith("No. Fatture"):
            nome[f"c{i}"] = "n_fatture"
    d = d.rename(columns=nome).rename(columns={"c0": "ente"})
    tip = [c for c in d.columns if c.startswith("c")]
    d["tipologia_rgs"] = d[tip[-1]] if anno >= 2025 and tip else None
    d = d[["ente", "n_fatture", "dovuto", "pagato", "tmp", "tmr", "tipologia_rgs"]]
    d = d[d.ente.notna()]
    d["ipa"] = d.ente.astype(str).str.extract(r"\(([^()]+)\)\s*$")[0].str.lower().str.strip()
    for c in ("n_fatture", "dovuto", "pagato", "tmp", "tmr"):
        d[c] = pd.to_numeric(d[c], errors="coerce")
    d["anno"] = anno
    return d


def tempi_pagamento(an: pd.DataFrame, ipa: pd.DataFrame) -> dict:
    righe_ente = []
    for anno in URL_TP:
        d = leggi_tp(anno)
        d = d.merge(ipa, on="ipa", how="left")
        # comuni: codice IPA c_<catastale>
        cat = d.ipa.str.extract(r"^c_([a-z]\d{3})$")[0].str.upper()
        d["catastale"] = cat
        righe_ente.append(d)
    tp = pd.concat(righe_ente, ignore_index=True)
    com = tp[tp.catastale.notna()].drop(columns=["istat"]).merge(
        an[["catastale", "istat", "regione", "ripartizione", "pop", "classe", "ai_gruppo", "area_interna"]],
        on="catastale", how="inner")
    com["valido"] = com.pagato.gt(0) & com.tmp.notna()
    com["in_ritardo"] = com.valido & com.tmr.gt(0)
    com["ritardo_oltre_30"] = com.valido & com.tmr.gt(30)

    def agg(g: pd.DataFrame) -> pd.Series:
        v = g[g.valido]
        w = v.pagato
        return pd.Series({
            "comuni": len(g), "comuni_con_dati": int(len(v)),
            "abitanti_mln": round(g["pop"].sum() / 1e6, 2),
            "pagato_mld": round(w.sum() / 1e9, 2),
            "tmp_ponderato_gg": round((v.tmp * w).sum() / w.sum(), 1) if w.sum() else None,
            "tmr_ponderato_gg": round((v.tmr * w).sum() / w.sum(), 1) if w.sum() else None,
            "tmp_mediano_gg": round(v.tmp.median(), 1) if len(v) else None,
            "quota_comuni_in_ritardo_pct": round(100 * g.in_ritardo.sum() / max(len(v), 1), 1),
            "quota_comuni_ritardo_oltre_30gg_pct": round(100 * g.ritardo_oltre_30.sum() / max(len(v), 1), 1),
            "abitanti_in_comuni_in_ritardo_mln": round(g.loc[g.in_ritardo, "pop"].sum() / 1e6, 2),
        })

    out = {}
    for chiave, col in [("regioni", "regione"), ("classi", "classe"), ("ripartizioni", "ripartizione"),
                        ("aree_interne", "ai_gruppo")]:
        r = com.groupby(["anno", col], observed=True).apply(agg, include_groups=False).reset_index()
        r = r.rename(columns={col: "gruppo"})
        r.insert(1, "dimensione", col)
        out[chiave] = r
    tot = com.groupby("anno").apply(agg, include_groups=False).reset_index()
    tot.insert(1, "dimensione", "totale")
    tot.insert(2, "gruppo", "Italia (comuni)")
    # ripartizione x classe, per vedere se il divario Nord-Sud regge a parità di dimensione
    rc = com.groupby(["anno", "ripartizione", "classe"], observed=True).apply(agg, include_groups=False).reset_index()
    rc["gruppo"] = rc.ripartizione + " | " + rc.classe.astype(str)
    rc = rc.drop(columns=["ripartizione", "classe"])
    rc.insert(1, "dimensione", "ripartizione_x_classe")
    comuni_tab = pd.concat([tot] + list(out.values()) + [rc], ignore_index=True)
    salva(comuni_tab, "09h_tempi_pagamento_comuni", fonte="MEF-RGS, Piattaforma crediti commerciali: pagamenti e tempi "
          "medi ponderati per amministrazione (fatture 2023 e 2025); ISTAT (elenco comuni, POSAS 2026, aree interne 2020)",
          url=URL_TP_PAGINA, nota="Elaborazione GovernAI. TMP e TMR ponderati sull'importo pagato; ritardo = TMR>0 "
          "(pagamento oltre la scadenza, di norma 30 giorni). Comuni collegati con il codice IPA c_<catastale>.", area=AREA)

    # Regioni ed enti sanitari, per regione della sede
    reg_cod = an.drop_duplicates("istat").set_index("istat").regione
    altri = tp[tp.Codice_Categoria.isin(["L4", "L5", "L7", "L8"]) | tp.tipologia_rgs.isin(
        ["REGIONI E PROVINCE AUTONOME", "ENTI SANITARI LOCALI"])].copy()
    altri["regione"] = altri.istat.map(reg_cod)
    altri["tipo"] = np.where(altri.Codice_Categoria.eq("L4") | altri.tipologia_rgs.eq("REGIONI E PROVINCE AUTONOME")
                             | altri.ente.str.contains(r"^Regione |Provincia Autonoma", case=False, regex=True),
                             "Regione o Provincia autonoma", "Enti sanitari (ASL e ospedali)")
    altri = altri[altri.pagato.gt(0) & altri.tmp.notna() & altri.regione.notna()]
    rs = altri.groupby(["anno", "tipo", "regione"]).apply(lambda g: pd.Series({
        "enti": len(g), "pagato_mld": round(g.pagato.sum() / 1e9, 2),
        "tmp_ponderato_gg": round((g.tmp * g.pagato).sum() / g.pagato.sum(), 1),
        "tmr_ponderato_gg": round((g.tmr * g.pagato).sum() / g.pagato.sum(), 1)}), include_groups=False).reset_index()
    salva(rs, "09h_tempi_pagamento_regioni_sanita", fonte="MEF-RGS, Piattaforma crediti commerciali (fatture 2023 e 2025)",
          url=URL_TP_PAGINA, nota="Regione della sede legale dall'Indice PA. Enti sanitari = categorie IPA L7/L8 "
          "(ASL, aziende ospedaliere) o tipologia RGS 'Enti sanitari locali'.", area=AREA)

    # i comuni più lenti (sopra 20.000 abitanti) nel 2025, utile per gli esempi
    lenti = com[(com.anno == 2025) & com.valido & com["pop"].gt(20000)].nlargest(25, "tmr")[
        ["ente", "regione", "pop", "tmp", "tmr", "pagato"]]
    salva(lenti, "09h_tempi_pagamento_comuni_piu_lenti_2025", fonte="MEF-RGS, Piattaforma crediti commerciali (fatture 2025)",
          url=URL_TP_PAGINA, nota="Comuni sopra 20.000 abitanti con il ritardo medio ponderato più alto", area=AREA)
    return {"comuni": comuni_tab, "regioni_sanita": rs, "dettaglio": com}


# --- 2. PA digitale 2026 ---------------------------------------------------------------------------------------

def misura(avviso: str) -> str:
    a = avviso.lower()
    if a.startswith("1.2"):
        return "1.2 Cloud"
    if "anncsu" in a:
        return "1.3.1 PDND-ANNCSU"
    if a.startswith("1.3.1"):
        return "1.3.1 PDND"
    if a.startswith("1.4.1"):
        return "1.4.1 Sito e servizi"
    if "pagopa" in a:
        return "1.4.3 pagoPA"
    if "app io" in a:
        return "1.4.3 App IO"
    if "spid" in a:
        return "1.4.4 SPID-CIE"
    if "anpr" in a or "ansc" in a:
        return "1.4.4 ANPR-ANSC"
    if a.startswith("1.4.5"):
        return "1.4.5 Notifiche (SEND)"
    return "altro"


PACCHETTO = ["1.2 Cloud", "1.4.1 Sito e servizi", "1.4.3 pagoPA", "1.4.3 App IO", "1.4.4 SPID-CIE",
             "1.4.5 Notifiche (SEND)"]


def pa_digitale(an: pd.DataFrame) -> pd.DataFrame:
    p = scarica(URL_PAD, "09h_padigitale2026_candidature_comuni.csv")
    d = pd.read_csv(p, dtype=str)
    d["misura"] = d.avviso.map(misura)
    d["importo"] = pd.to_numeric(d.importo_finanziamento, errors="coerce")
    ordine = {"E": 3, "A": 2, "R": 1}
    d["s"] = d.stato_candidatura.map(ordine)
    # i codici ISTAT del file sono quelli dell'IPA, in parte vecchi (Sardegna e Friuli hanno cambiato province):
    # si collega il comune con il codice IPA c_<catastale>, come per i tempi di pagamento
    cat2istat = an.drop_duplicates("catastale").set_index("catastale").istat
    cat = d.codice_ipa.str.extract(r"^c_([a-z]\d{3})$", expand=False).str.upper()
    d["cod_comune"] = cat.map(cat2istat).fillna(d.cod_comune)
    best = d.groupby(["cod_comune", "misura"]).s.max().unstack()  # stato migliore per comune e misura
    erog = d[d.stato_candidatura == "E"].groupby("cod_comune").importo.sum()
    base = an[an["pop"].notna()].drop_duplicates("istat").set_index("istat")
    m = base.join(best, how="left").join(erog.rename("erogato_eur"), how="left")
    m["erogato_eur"] = m.erogato_eur.fillna(0)
    for c in PACCHETTO:
        m[c] = m.get(c)
    m["pacchetto_completo"] = m[PACCHETTO].eq(3).all(axis=1)
    m["n_servizi_erogati"] = m[PACCHETTO].eq(3).sum(axis=1)
    m["nessuna_candidatura"] = m[PACCHETTO].isna().all(axis=1)
    rin = d[d.stato_candidatura == "R"].groupby("cod_comune").size()
    m["rinunce"] = m.index.map(rin).fillna(0)

    def agg(g):
        s = {"comuni": len(g), "abitanti_mln": round(g["pop"].sum() / 1e6, 2)}
        for c in PACCHETTO + ["1.3.1 PDND", "1.4.4 ANPR-ANSC"]:
            if c in g:
                s[f"erogato_{c}_pct"] = round(100 * g[c].eq(3).mean(), 1)
        s["pacchetto_completo_pct"] = round(100 * g.pacchetto_completo.mean(), 1)
        s["servizi_erogati_medi_su_6"] = round(g.n_servizi_erogati.mean(), 2)
        s["comuni_con_almeno_una_rinuncia_pct"] = round(100 * g.rinunce.gt(0).mean(), 1)
        s["erogato_eur_per_abitante"] = round(g.erogato_eur.sum() / g["pop"].sum(), 1)
        return pd.Series(s)

    parti = []
    for col in ("regione", "classe", "ripartizione", "ai_gruppo", "area_interna"):
        r = m.groupby(col, observed=True).apply(agg, include_groups=False).reset_index().rename(columns={col: "gruppo"})
        r.insert(0, "dimensione", col)
        parti.append(r)
    tot = agg(m).to_frame().T
    tot.insert(0, "dimensione", "totale")
    tot.insert(1, "gruppo", "Italia")
    out = pd.concat([tot] + parti, ignore_index=True)
    salva(out, "09h_pa_digitale_comuni", fonte="Dipartimento per la trasformazione digitale, PA digitale 2026, open data "
          "candidature dei comuni finanziate (aggiornamento quotidiano)", url=URL_PAD_REPO,
          nota="Elaborazione GovernAI. 'erogato' = voucher pagato dopo l'asseverazione del progetto (stato E): il "
          "servizio è attivo. Pacchetto = cloud, sito/servizi, pagoPA, app IO, SPID/CIE, notifiche. Comuni con "
          "popolazione POSAS 2026.", area=AREA)
    return out


# --- 3. Uso dei servizi online (Eurostat) ------------------------------------------------------------------------

def egov_regioni() -> pd.DataFrame:
    d = eurostat("isoc_r_gov_i", since="2023", unit="PC_IND", indic_is="I_IUGOV1")
    d["time"] = d.time.astype(int)
    u = d[(d.time == 2025) & d.geo.str.len().eq(4) & d.geo.str[:2].isin(EU27)].copy()
    u["rango_ue_dal_basso"] = u.valore.rank(method="min").astype(int)
    u["regioni_ue_con_dato"] = len(u)
    it = u[u.geo.str.startswith("IT")][["geo", "valore", "rango_ue_dal_basso", "regioni_ue_con_dato"]]
    rif = d[(d.time == 2025) & d.geo.isin(["IT", "EU27_2020"])][["geo", "valore"]]
    out = pd.concat([rif, it], ignore_index=True).rename(columns={"valore": "uso_pa_online_2025_pct"})
    v23 = d[d.time == 2023].set_index("geo").valore
    out["uso_pa_online_2023_pct"] = out.geo.map(v23)
    out["ultime_10_ue"] = ", ".join(u.nsmallest(10, "valore").geo)
    salva(out, "09h_uso_pa_online_regioni", fonte="Eurostat isoc_r_gov_i (I_IUGOV1: persone 16-74 che hanno usato "
          "internet per interagire con la PA negli ultimi 12 mesi)", url=ES.format("isoc_r_gov_i"), area=AREA)
    return out


# --- 4. EQI 2024 ---------------------------------------------------------------------------------------------

def eqi() -> pd.DataFrame:
    p = scarica(URL_EQI, "09h_qog_eqi_long_24.csv")
    d = pd.read_csv(p)
    d = d[d.year.isin([2021, 2024])]
    cols = ["EQI", "qualityp", "impartialityp", "corruptionp"]
    for c in cols:
        d[c] = pd.to_numeric(d[c], errors="coerce")
    d24 = d[d.year == 2024].copy()
    d24["rango_ue_dal_basso"] = d24.EQI.rank(method="min")
    d24["regioni_ue"] = d24.EQI.notna().sum()
    d24["rango_qualita_dal_basso"] = d24.qualityp.rank(method="min")
    it = d24[d24.cname == "Italy"][["region_code", "name"] + cols + ["rango_ue_dal_basso", "rango_qualita_dal_basso",
                                                                       "regioni_ue"]].copy()
    v21 = d[(d.year == 2021) & (d.cname == "Italy")].set_index("region_code").EQI
    it["EQI_2021"] = it.region_code.map(v21)
    # medie per paese (non ponderate) per il confronto
    paesi = d24.groupby("cname")[cols].mean().round(3).reset_index().rename(columns={"cname": "name"})
    paesi["region_code"] = "media regioni " + paesi.name
    out = pd.concat([it, paesi], ignore_index=True)
    salva(out, "09h_eqi_2024_regioni", fonte="Università di Göteborg, QoG Institute, European Quality of Government "
          "Index 2024 (dati lunghi, NUTS2; 0 = media UE, deviazioni standard)", url=URL_EQI_PAG,
          nota="qualityp, impartialityp, corruptionp = pilastri su qualità, imparzialità e corruzione percepite dei "
          "servizi pubblici (sanità, scuola, polizia). Media regioni per paese non ponderata.", area=AREA)
    return out


# --- 5. Coesione 2021-2027 -----------------------------------------------------------------------------------

def coesione() -> pd.DataFrame:
    dest = RAW / "09h_cohesion_pbbz_hmfu_latest.json"
    try:
        r = requests.get(URL_COH, params={"is_latest_period": "Y", "$limit": 50000}, headers=HEADERS, timeout=120)
        r.raise_for_status()
        RAW.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(r.content)
    except requests.RequestException as e:
        if not dest.exists():
            raise
        print(f"attenzione: Cohesion Open Data non raggiungibile ({e.__class__.__name__}), uso la copia salvata")
    d = pd.read_json(dest)
    for c in ("actual_plan_eu_amt_latest_adop", "total_net_payments", "net_interim_payments"):
        d[c] = pd.to_numeric(d[c], errors="coerce")
    d = d[d.fund.isin(["ERDF", "ESF+", "CF", "JTF"])].copy()
    d["title"] = d.title.astype(str).str.replace("\xa0", " ").str.replace("–", "-").str.replace(r"\s+", " ", regex=True)
    anno = int(d.year.max())
    # Stati membri
    ms = d.groupby("ms").agg(piano=("actual_plan_eu_amt_latest_adop", "sum"), pagato=("total_net_payments", "sum"),
                             interim=("net_interim_payments", "sum")).reset_index()
    ms = ms[ms.ms.isin(EU27)]
    ue = ms[["piano", "pagato", "interim"]].sum()
    # programmi italiani
    it = d[d.ms == "IT"].groupby("title").agg(piano=("actual_plan_eu_amt_latest_adop", "sum"),
                                                pagato=("total_net_payments", "sum"),
                                                interim=("net_interim_payments", "sum")).reset_index()
    it["tipo"] = np.where(it.title.str.contains(r" - IT - |Italy|– IT –", regex=True), "Programma nazionale",
                          "Programma regionale")
    righe = []
    for _, r in it.iterrows():
        righe.append({"livello": r.tipo, "nome": r.title, "piano_ue_mln": round(r.piano / 1e6, 1),
                      "pagato_ue_pct": round(100 * r.pagato / r.piano, 1),
                      "spesa_rimborsata_pct": round(100 * r.interim / r.piano, 1)})
    for _, r in ms.iterrows():
        righe.append({"livello": "Stato membro", "nome": r.ms, "piano_ue_mln": round(r.piano / 1e6, 1),
                      "pagato_ue_pct": round(100 * r.pagato / r.piano, 1),
                      "spesa_rimborsata_pct": round(100 * r.interim / r.piano, 1)})
    righe.append({"livello": "UE27", "nome": "UE27", "piano_ue_mln": round(ue.piano / 1e6, 1),
                  "pagato_ue_pct": round(100 * ue.pagato / ue.piano, 1),
                  "spesa_rimborsata_pct": round(100 * ue.interim / ue.piano, 1)})
    out = pd.DataFrame(righe)
    out["anno_dato"] = anno
    salva(out, "09h_coesione_2127_pagamenti", fonte="Commissione europea, Cohesion Open Data, 2021-2027 EU payment "
          "details (pbbz-hmfu), ultimo periodo", url=URL_COH_PAG,
          nota="FESR, FSE+, FC, JTF. pagato_ue_pct = pagamenti netti UE (prefinanziamento compreso) su dotazione UE; "
          "spesa_rimborsata_pct = solo pagamenti intermedi, cioè spesa certificata e rimborsata.", area=AREA)
    return out


# --- 6. Cifre trascritte --------------------------------------------------------------------------------------

CIFRE = [
    # (indicatore, valore, unità, data, fonte, url, nota)
    ("Segretari comunali in servizio", 2661, "persone", "2025-10-20", "DPCM 8.1.2026 (autorizzazione 98 segretari), premesse",
     URL_DPCM26, "di cui 2.429 titolari di sede, 136 in disponibilità, 96 in aspettativa o comando"),
    ("Sedi di segreteria gestite dall'Albo", 4924, "sedi", "2025-10-20", "DPCM 8.1.2026", URL_DPCM26, "singole e convenzionate"),
    ("Sedi di segreteria vacanti", 2495, "sedi", "2025-10-20", "DPCM 8.1.2026", URL_DPCM26, ""),
    ("Sedi vacanti: comuni fino a 3.000 abitanti", 1561, "sedi", "2025-10-20", "DPCM 8.1.2026", URL_DPCM26, ""),
    ("Sedi vacanti: comuni 3.001-10.000", 761, "sedi", "2025-10-20", "DPCM 8.1.2026", URL_DPCM26, ""),
    ("Sedi vacanti: comuni 10.001-65.000", 154, "sedi", "2025-10-20", "DPCM 8.1.2026", URL_DPCM26, ""),
    ("Sedi vacanti: comuni 65.001-250.000", 15, "sedi", "2025-10-20", "DPCM 8.1.2026", URL_DPCM26, ""),
    ("Sedi vacanti: oltre 250.000, capoluoghi e province", 4, "sedi", "2025-10-20", "DPCM 8.1.2026", URL_DPCM26, ""),
    ("Carenza di segretari (sedi meno segretari in servizio)", 2263, "persone", "2025-10-20", "DPCM 8.1.2026", URL_DPCM26, ""),
    ("Segretari comunali in servizio", 2471, "persone", "2024-07-08", "DPCM 20.9.2024 (autorizzazione 125 segretari)",
     URL_DPCM24, "di cui 2.236 titolari di sede"),
    ("Sedi di segreteria gestite dall'Albo", 5193, "sedi", "2024-07-08", "DPCM 20.9.2024", URL_DPCM24, ""),
    ("Sedi di segreteria vacanti", 2957, "sedi", "2024-07-08", "DPCM 20.9.2024", URL_DPCM24,
     "1.994 fino a 3.000 ab., 770 tra 3.001 e 10.000, 160 tra 10.001 e 65.000, 23 tra 65.001 e 250.000, 10 oltre"),
    ("Personale in servizio nei comuni", 341659, "persone", "2023", "IFEL, Il personale dei Comuni italiani, ed. 2025, p. 9",
     URL_IFEL, "Conto annuale RGS-IGOP; 7.643 comuni censiti; 479.233 nel 2007 (-28,7%)"),
    ("Personale comunale ogni 1.000 abitanti", 5.84, "per 1.000 ab.", "2023", "IFEL 2025, p. 10", URL_IFEL, "8,04 nel 2007"),
    ("Dipendenti comunali (esclusi dirigenti e segretari)", 335546, "persone", "2023", "IFEL 2025, Tabella 3", URL_IFEL, "5,75 ogni 1.000 ab."),
    ("Personale comunale stimato 2024", 343500, "persone", "2024", "IFEL 2025, p. 10 (stima su dati MEF)", URL_IFEL,
     "primo aumento, soprattutto al Sud con la stabilizzazione degli LSU"),
    ("Età media dei dipendenti comunali a tempo indeterminato", 51, "anni", "2023", "IFEL 2025, p. 37", URL_IFEL, "dirigenti 55"),
    ("Dipendenti comunali con 55 anni e più", 45.0, "%", "2023", "IFEL 2025, Tabella 10", URL_IFEL, "55-59: 22,9%; 60 e oltre: 22,1%"),
    ("Dipendenti comunali con laurea o titolo superiore", 33.9, "%", "2023", "IFEL 2025, Tabella 11", URL_IFEL,
     "laurea breve 5,3 + laurea 26,7 + dottorato 1,1 + post laurea 0,8"),
    ("Personale comunale in organizzazione generale e contabilità", 29.4, "%", "2023", "IFEL 2025, Figura 5", URL_IFEL,
     "27,7% nel 2015; urbanistica ed edilizia circa 15%"),
    ("Comuni senza piano di formazione", 66.0, "%", "2023", "IFEL 2025, Tabella 14", URL_IFEL,
     "82,5% fino a 1.000 ab.; 8,3% oltre 250.000"),
    ("Comuni con un ufficio per la formazione", 12.9, "%", "2023", "IFEL 2025, p. 48", URL_IFEL, "3,9% fino a 1.000 ab.; 93,8% tra 100.001 e 250.000"),
    ("Procedure di dissesto avviate 1989-2023", 762, "procedure", "2023", "Camera dei deputati, tema Dissesto e predissesto (24.7.2025)",
     URL_CAMERA_DISS, "uno stesso ente può avere più procedure"),
    ("Procedure di riequilibrio avviate 2012-2023", 547, "procedure", "2023", "Camera dei deputati, tema Dissesto", URL_CAMERA_DISS, ""),
    ("Nuovi dissesti nel 2024", 34, "procedure", "2024", "Camera, su Corte dei conti, Relazione gestione finanziaria enti locali 2025",
     URL_CAMERA_DISS, "21 nel 2021, 25 nel 2022, 29 nel 2023"),
    ("Nuove procedure di riequilibrio nel 2024", 30, "procedure", "2024", "Camera, su Corte dei conti 2025", URL_CAMERA_DISS, ""),
    ("Procedure attive al 31.12.2024", 487, "procedure", "2024-12-31", "Camera, su Corte dei conti 2025", URL_CAMERA_DISS,
     "227 dissesti e 260 riequilibri, in 485 comuni"),
    ("Quota dei dissesti 2019-2023 in Calabria, Sicilia e Campania", 80, "% circa", "2019-2023", "Camera, su Corte dei conti", URL_CAMERA_DISS, ""),
    ("Comuni con liquidazione del dissesto ancora aperta dopo 5 anni", 123, "comuni", "2025-03-04",
     "Camera, su DM 4.3.2025 (allegato A)", URL_CAMERA_DISS, ""),
    ("Tempo medio ponderato di pagamento, totale PA, fatture 2025", 27.2, "giorni", "2025", "MEF-RGS, monitoraggio tempi di pagamento",
     URL_TP_NOTA, "33,7 nel 2023, 29,9 nel 2024; ritardo medio -16,1 giorni (anticipo)"),
]

IFEL_REGIONI = {  # Tabella 3: dipendenti comunali per 1.000 abitanti, 2023
    "Piemonte": (23688, 5.64), "Valle d'Aosta": (1342, 10.92), "Lombardia": (51511, 5.24),
    "Trentino-Alto Adige": (10109, 9.34), "Veneto": (24054, 4.99), "Friuli-Venezia Giulia": (9051, 7.58),
    "Liguria": (11862, 7.86), "Emilia-Romagna": (26200, 6.01), "Toscana": (23403, 6.40), "Umbria": (5000, 5.86),
    "Marche": (8902, 6.07), "Lazio": (35830, 6.30), "Abruzzo": (6257, 5.03), "Molise": (1311, 4.56),
    "Campania": (21958, 4.02), "Puglia": (14511, 3.74), "Basilicata": (2595, 5.01), "Calabria": (10930, 6.08),
    "Sicilia": (36390, 7.59), "Sardegna": (10640, 6.82), "Italia": (335546, 5.75)}
IFEL_CLASSI = {  # Figura 4: dipendenti per 1.000 abitanti per classe, 2023 (letti dal grafico)
    "fino a 1.000": 9.40, "1.001-5.000": 5.79, "5.001-10.000": 4.73, "10.001-20.000": 4.60, "20.001-60.000": 4.79,
    "60.001-100.000": 5.27, "100.001-250.000": 6.80, "oltre 250.000": 8.57}


def cifre_trascritte() -> pd.DataFrame:
    righe = [dict(zip(["indicatore", "valore", "unita", "data", "fonte", "url", "nota"], c)) for c in CIFRE]
    for reg, (n, x) in IFEL_REGIONI.items():
        righe.append({"indicatore": f"Dipendenti comunali per 1.000 abitanti - {reg}", "valore": x,
                      "unita": "per 1.000 ab.", "data": "2023", "fonte": "IFEL 2025, Tabella 3", "url": URL_IFEL,
                      "nota": f"{n} dipendenti"})
    for cl, x in IFEL_CLASSI.items():
        righe.append({"indicatore": f"Dipendenti comunali per 1.000 abitanti - comuni {cl}", "valore": x,
                      "unita": "per 1.000 ab.", "data": "2023", "fonte": "IFEL 2025, Figura 4", "url": URL_IFEL,
                      "nota": "valori letti dalle etichette del grafico"})
    d = pd.DataFrame(righe)
    salva(d, "09h_cifre_trascritte", fonte="Trascrizione GovernAI da PDF e pagine ufficiali (DPCM, IFEL, Camera, RGS)",
          url=URL_IFEL, nota="Ogni riga riporta fonte e URL propri; cifre da riscontrare sul documento prima di una scheda",
          area=AREA)
    return d


# --- Sintesi regionale ---------------------------------------------------------------------------------------

NUTS2_NOME = {"ITC1": "Piemonte", "ITC2": "Valle d'Aosta", "ITC3": "Liguria", "ITC4": "Lombardia", "ITH1": "Bolzano",
              "ITH2": "Trento", "ITH3": "Veneto", "ITH4": "Friuli-Venezia Giulia", "ITH5": "Emilia-Romagna",
              "ITI1": "Toscana", "ITI2": "Umbria", "ITI3": "Marche", "ITI4": "Lazio", "ITF1": "Abruzzo",
              "ITF2": "Molise", "ITF3": "Campania", "ITF4": "Puglia", "ITF5": "Basilicata", "ITF6": "Calabria",
              "ITG1": "Sicilia", "ITG2": "Sardegna"}


def sintesi(tp: dict, pad: pd.DataFrame, eg: pd.DataFrame, eq: pd.DataFrame, coh: pd.DataFrame) -> pd.DataFrame:
    r = pd.DataFrame({"nuts2": list(NUTS2_NOME), "regione": list(NUTS2_NOME.values())})
    c = tp["comuni"]
    c25 = c[(c.anno == 2025) & (c.dimensione == "regione")].set_index("gruppo")
    c23 = c[(c.anno == 2023) & (c.dimensione == "regione")].set_index("gruppo")
    r["comuni_tmp_2025_gg"] = r.regione.map(c25.tmp_ponderato_gg)
    r["comuni_tmr_2025_gg"] = r.regione.map(c25.tmr_ponderato_gg)
    r["comuni_tmr_2023_gg"] = r.regione.map(c23.tmr_ponderato_gg)
    r["quota_comuni_in_ritardo_2025_pct"] = r.regione.map(c25.quota_comuni_in_ritardo_pct)
    rs = tp["regioni_sanita"]
    s = rs[(rs.anno == 2025) & (rs.tipo.str.startswith("Enti sanitari"))].set_index("regione")
    g = rs[(rs.anno == 2025) & (rs.tipo.str.startswith("Regione"))].set_index("regione")
    r["sanita_tmr_2025_gg"] = r.regione.map(s.tmr_ponderato_gg)
    r["regione_ente_tmr_2025_gg"] = r.regione.map(g.tmr_ponderato_gg)
    p = pad[pad.dimensione == "regione"].set_index("gruppo")
    r["comuni_pacchetto_digitale_completo_pct"] = r.regione.map(p.pacchetto_completo_pct)
    r["comuni_con_rinunce_pct"] = r.regione.map(p.comuni_con_almeno_una_rinuncia_pct)
    r["uso_pa_online_2025_pct"] = r.nuts2.map(eg.set_index("geo").uso_pa_online_2025_pct)
    e = eq[eq.region_code.str.startswith("IT")].set_index("region_code")
    r["eqi_2024"] = r.nuts2.map(e.EQI)
    r["eqi_rango_ue_dal_basso"] = r.nuts2.map(e.rango_ue_dal_basso)
    r["eqi_2021"] = r.nuts2.map(e.EQI_2021)
    cr = coh[coh.livello == "Programma regionale"].copy()
    cr["regione"] = cr.nome.str.replace("AP ", "", regex=False).str.split(" - ").str[0].str.strip()
    cr = cr.groupby("regione").apply(lambda x: pd.Series({
        "piano": x.piano_ue_mln.sum(),
        "rimb": (x.spesa_rimborsata_pct * x.piano_ue_mln).sum() / x.piano_ue_mln.sum()}), include_groups=False)
    r["coesione_pr_spesa_rimborsata_pct"] = r.regione.map(cr.rimb.round(1))
    r["dipendenti_comunali_per_1000ab_2023"] = r.regione.map({k: v[1] for k, v in IFEL_REGIONI.items()})
    r.loc[r.regione.isin(["Bolzano", "Trento"]), "dipendenti_comunali_per_1000ab_2023"] = IFEL_REGIONI["Trentino-Alto Adige"][1]
    salva(r, "09h_sintesi_regioni", fonte="Elaborazione GovernAI su RGS-PCC, DTD PA digitale 2026, Eurostat, QoG EQI 2024, "
          "Cohesion Open Data, IFEL", url=URL_TP_PAGINA, nota="Una riga per regione NUTS2; ogni colonna ha la fonte "
          "della serie corrispondente 09h_*", area=AREA)
    # correlazioni semplici tra indicatori (21 regioni): solo descrittive
    num = r.drop(columns=["nuts2", "regione"]).apply(pd.to_numeric, errors="coerce")
    cor = num.corr(method="spearman").round(2).reset_index().rename(columns={"index": "indicatore"})
    salva(cor, "09h_sintesi_regioni_correlazioni", fonte="Elaborazione GovernAI su 09h_sintesi_regioni",
          url=URL_TP_PAGINA, nota="Correlazione di rango di Spearman tra regioni (n=21); descrittiva, non causale", area=AREA)
    return r


def main() -> None:
    an = anagrafe()
    ipa = ipa_comune()
    tp = tempi_pagamento(an, ipa)
    print("tempi di pagamento: ok")
    pad = pa_digitale(an)
    print("PA digitale 2026: ok")
    eg = egov_regioni()
    print("Eurostat uso PA online: ok")
    eq = eqi()
    print("EQI 2024: ok")
    coh = coesione()
    print("coesione: ok")
    cifre_trascritte()
    s = sintesi(tp, pad, eg, eq, coh)
    pd.set_option("display.width", 250)
    pd.set_option("display.max_columns", 30)
    print(s.to_string())
    c = tp["comuni"]
    print(c[c.dimensione.isin(["totale", "ripartizione", "classe", "ai_gruppo"])].to_string())
    print(pad[pad.dimensione.isin(["totale", "ripartizione", "classe", "ai_gruppo", "area_interna"])].to_string())


if __name__ == "__main__":
    main()
