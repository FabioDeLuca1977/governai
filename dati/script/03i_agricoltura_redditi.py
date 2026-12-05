"""Area 03i (agricoltura e cibo): quanto guadagni. Chi produce e chi mangia.

Che cosa fa:
1. Chi produce.
   - Legge il PDF della Commissione europea «Distribution of direct aid to farmers - indicative figures,
     financial year 2023» (ultimo pubblicato, luglio 2025): importi e numero di beneficiari dei pagamenti
     diretti PAC per classe di importo, per Italia, Francia, Spagna, Germania e UE 27.
     Calcola la quota incassata dal 10%, 5% e 1% dei beneficiari che prendono di più (interpolando
     dentro la classe) e [Stima] quanto si libererebbe con un tetto a 100.000 o 150.000 euro per beneficiario.
     Nessun nome di beneficiario: sono solo classi aggregate.
   - Scarica da Eurostat i conti economici dell'agricoltura (aact_eaa01: reddito dei fattori, reddito
     d'impresa, sussidi; aact_ali01: unità di lavoro) e la retribuzione media per dipendente a tempo pieno
     equivalente (nama_10_fte). Calcola il reddito agricolo per unità di lavoro rispetto al salario medio.
   - Scarica l'indicatore «A» del reddito agricolo reale per unità di lavoro (sdg_02_20).
2. Chi mangia.
   - Eurostat ilc_mdes03: chi non può permettersi un pasto proteico ogni due giorni, totale, poveri e non poveri.
   - Eurostat prc_hicp_aind: inflazione alimentare (CP011) e generale; indice cumulato 2021-2024.
   - Eurostat prc_ppp_ind: livello dei prezzi alimentari rispetto alla media UE.
   - Eurostat hbs_str_t223: quota della spesa alimentare per quinto di reddito (2015 e 2020; l'Italia ha
     solo il totale 2015).
   - ONU, banca dati SDG (indicatore 2.1.2, stime FAO FIES): insicurezza alimentare moderata o grave.
3. Registra le cifre trascritte da documenti ufficiali (ISTAT, ICQRF, MEF, ISMEA, AGEA, MASAF, INPS,
   PSP PAC, Cittadinanzattiva), con fonte e URL.

Esecuzione: python 03i_agricoltura_redditi.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive dati/serie/03i_*.csv e li registra in _registro_03i.csv. I file grezzi vanno in dati/raw/03i_*.
"""
from __future__ import annotations

import json
import re
import sys

import pandas as pd

from fonti import eurostat, salva, scarica

AREA = "03i"
PAESI = ["IT", "EU27_2020", "DE", "FR", "ES"]

URL_CE_PAC = ("https://agriculture.ec.europa.eu/document/download/dbffd2f0-a4e0-4ce4-adc0-82c037b01b1c_en"
              "?filename=direct-aid-indicative-figures-2023_en.pdf")
FONTE_CE_PAC = "Commissione europea, DG AGRI, Distribution of direct aid to farmers - indicative figures, financial year 2023 (luglio 2025)"
PAGINA_CE = "https://agriculture.ec.europa.eu/common-agricultural-policy/financing-cap/beneficiaries/direct-aid-breakdown_en"

# Classi del PDF: limite inferiore e superiore in euro
CLASSI = [("< 0 €", None, 0), ("≥ 0 and < 0.5 K €", 0, 500), ("≥ 0.5 K and < 1.25 K €", 500, 1250),
          ("≥ 1.25 K and < 2 K €", 1250, 2000), ("≥ 2 K and < 5 K €", 2000, 5000), ("≥ 5 K and < 10 K €", 5000, 10000),
          ("≥ 10 K and < 20 K €", 10000, 20000), ("≥ 20 K and < 50 K €", 20000, 50000),
          ("≥ 50 K and < 100 K €", 50000, 100000), ("≥ 100 K and < 150 K €", 100000, 150000),
          ("≥ 150 K and < 200 K €", 150000, 200000), ("≥ 200 K and < 250 K €", 200000, 250000),
          ("≥ 250 K and < 300 K €", 250000, 300000), ("≥ 300 K and < 500 K €", 300000, 500000), ("≥ 500 K €", 500000, None)]


# --- 1. Pagamenti diretti PAC per classe di importo ---------------------------

def _tabelle_pdf(pagina) -> list[dict]:
    """Legge le tabelle di una pagina del PDF assegnando ogni numero alla colonna del Paese più vicina.
    Serve perché le celle vuote spariscono nel testo estratto e le righe si disallineano."""
    parole = pagina.extract_words(keep_blank_chars=False, use_text_flow=False)
    righe: dict[float, list] = {}
    for w in parole:
        k = round(w["top"])
        chiave = next((r for r in righe if abs(r - k) <= 2), k)
        righe.setdefault(chiave, []).append(w)
    tabelle, intest, corrente = [], None, None
    for top in sorted(righe):
        ws = sorted(righe[top], key=lambda w: w["x0"])
        testo = " ".join(w["text"] for w in ws)
        if testo.startswith("Strat."):
            codici = [w for w in ws if re.fullmatch(r"[A-Z]{2}|EU27", w["text"])]
            intest = [(w["text"], (w["x0"] + w["x1"]) / 2) for w in codici]
            tipo = "importo_keur" if "1000)" in testo and "€" in testo else "beneficiari"
            corrente = {"tipo": tipo, "righe": {}}
            tabelle.append(corrente)
            continue
        if intest is None or corrente is None:
            continue
        x_min = min(x for _, x in intest) - 25
        etichetta = " ".join(w["text"] for w in ws if w["x1"] < x_min)
        valori = [w for w in ws if w["x1"] >= x_min and re.fullmatch(r"-?[\d,]+", w["text"])]
        if not etichetta or not valori:
            continue
        riga = {}
        for w in valori:
            xc = w["x1"]  # numeri allineati a destra: si usa il bordo destro
            paese = min(intest, key=lambda c: abs(c[1] - xc + 8))[0]
            riga[paese] = float(w["text"].replace(",", ""))
        corrente["righe"][re.sub(r"\s+", " ", etichetta).strip()] = riga
        if etichetta.startswith("Total"):
            intest, corrente = None, None
    return [t for t in tabelle if t["righe"]]


def pac_distribuzione() -> pd.DataFrame:
    import pdfplumber
    f = scarica(URL_CE_PAC, "03i_ce_direct_aid_2023.pdf")
    righe = []
    with pdfplumber.open(f) as pdf:
        for n in (3, 7):  # pagine (da 0) con importi e numeri di «All direct payments»
            for t in _tabelle_pdf(pdf.pages[n]):
                for et, vals in t["righe"].items():
                    for paese, v in vals.items():
                        righe.append({"tabella": t["tipo"], "classe": et, "paese": paese, "valore": v})
    d = pd.DataFrame(righe)
    d = d.pivot_table(index=["paese", "classe"], columns="tabella", values="valore", aggfunc="first").reset_index()
    d = d[d.paese.isin(["IT", "FR", "ES", "DE", "EU27"])]
    ordine = {c[0]: i for i, c in enumerate(CLASSI)}
    d["ordine"] = d.classe.map(ordine)
    tot = d[d.classe == "Total"].set_index("paese")
    d = d[d.ordine.notna()].fillna({"importo_keur": 0, "beneficiari": 0}).sort_values(["paese", "ordine"])
    d["limite_inf_eur"] = d.ordine.map(lambda i: CLASSI[int(i)][1])
    d["limite_sup_eur"] = d.ordine.map(lambda i: CLASSI[int(i)][2])
    d["quota_importo_pct"] = (d.importo_keur / d.paese.map(tot.importo_keur) * 100).round(2)
    d["quota_beneficiari_pct"] = (d.beneficiari / d.paese.map(tot.beneficiari) * 100).round(2)
    d["importo_medio_eur"] = (d.importo_keur * 1000 / d.beneficiari.where(d.beneficiari > 0)).round(0)
    # controllo: la somma delle classi deve coincidere con il totale del PDF
    somma = d.groupby("paese")[["importo_keur", "beneficiari"]].sum()
    scarto = (somma - tot[["importo_keur", "beneficiari"]]).abs()
    if (scarto.importo_keur > 5).any() or (scarto.beneficiari > 5).any():
        print("attenzione: le classi non sommano al totale del PDF\n", scarto)
    return d.drop(columns="ordine")


def pac_concentrazione(d: pd.DataFrame) -> pd.DataFrame:
    """Quota dei pagamenti al top x% dei beneficiari (interpolazione lineare dentro la classe) e
    [Stima] importo oltre un tetto per beneficiario (esatto per tetti al bordo delle classi)."""
    out = []
    for paese, g in d[d.limite_inf_eur.notna()].groupby("paese"):
        g = g.sort_values("limite_inf_eur", ascending=False)
        n_tot, a_tot = g.beneficiari.sum(), g.importo_keur.sum()
        r = {"paese": paese, "beneficiari": int(n_tot), "pagamenti_mln_eur": round(a_tot / 1000, 1)}
        for q in (1, 5, 10, 20):
            resto, quota = n_tot * q / 100, 0.0
            for _, c in g.iterrows():
                if resto <= 0:
                    break
                prendi = min(resto, c.beneficiari)
                quota += c.importo_keur * (prendi / c.beneficiari if c.beneficiari else 0)
                resto -= prendi
            r[f"quota_top{q}pct_beneficiari"] = round(quota / a_tot * 100, 1)
        sotto5 = g[g.limite_sup_eur.notna() & (g.limite_sup_eur <= 5000)]
        r["quota_beneficiari_sotto_5000_eur"] = round(sotto5.beneficiari.sum() / n_tot * 100, 1)
        r["quota_pagamenti_sotto_5000_eur"] = round(sotto5.importo_keur.sum() / a_tot * 100, 1)
        for tetto in (50000, 100000, 150000):
            sopra = g[g.limite_inf_eur >= tetto]
            r[f"beneficiari_sopra_{tetto//1000}k"] = int(sopra.beneficiari.sum())
            r[f"pagamenti_ai_beneficiari_sopra_{tetto//1000}k_mln_eur"] = round(sopra.importo_keur.sum() / 1000, 1)
            r[f"eccedenza_oltre_{tetto//1000}k_mln_eur"] = round((sopra.importo_keur.sum() * 1000 - sopra.beneficiari.sum() * tetto) / 1e6, 1)
        out.append(r)
    return pd.DataFrame(out)


# --- 2. Reddito agricolo rispetto ai salari ------------------------------------

def reddito_agricolo() -> pd.DataFrame:
    """Reddito dei fattori per unità di lavoro (ULA) e reddito d'impresa per ULA non salariata,
    confrontati con la retribuzione media per dipendente a tempo pieno equivalente (tutta l'economia).
    È l'approccio dell'indicatore PAC «reddito agricolo rispetto al salario medio» (con ULA non salariate al denominatore)."""
    e = eurostat("aact_eaa01", geo=PAESI, unit="MIO_EUR", indic_agr="PRD_BP",
                 am_item=["AM320000", "AM370000", "AM310000", "AM290000"], since="2010")
    lab = eurostat("aact_ali01", geo=PAESI, am_item=["AM400000", "AM410000", "AM420000"], since="2010")
    w = eurostat("nama_10_fte", geo=PAESI, unit="EUR", since="2010")
    nomi = {"AM320000": "reddito_fattori_mln", "AM370000": "reddito_impresa_mln", "AM310000": "altri_sussidi_produzione_mln",
            "AM290000": "redditi_dipendenti_mln", "AM400000": "ula_totali_migliaia", "AM410000": "ula_non_salariate_migliaia",
            "AM420000": "ula_salariate_migliaia"}
    a = pd.concat([e[["geo", "time", "am_item", "valore"]], lab[["geo", "time", "am_item", "valore"]]])
    a = a.pivot_table(index=["geo", "time"], columns="am_item", values="valore").rename(columns=nomi).reset_index()
    a = a.merge(w[["geo", "time", "valore"]].rename(columns={"valore": "salario_medio_fte_eur"}), on=["geo", "time"], how="left")
    a["reddito_fattori_per_ula_eur"] = (a.reddito_fattori_mln / a.ula_totali_migliaia * 1000).round(0)
    a["reddito_impresa_per_ula_non_salariata_eur"] = (a.reddito_impresa_mln / a.ula_non_salariate_migliaia * 1000).round(0)
    a["rapporto_fattori_ula_su_salario_pct"] = (a.reddito_fattori_per_ula_eur / a.salario_medio_fte_eur * 100).round(1)
    a["rapporto_impresa_ula_nonsal_su_salario_pct"] = (a.reddito_impresa_per_ula_non_salariata_eur / a.salario_medio_fte_eur * 100).round(1)
    a["sussidi_su_reddito_fattori_pct"] = (a.altri_sussidi_produzione_mln / a.reddito_fattori_mln * 100).round(1)
    a.attrs["url"] = " ; ".join(x.attrs["url"] for x in (e, lab, w))
    a.attrs["aggiornato"] = e.attrs.get("aggiornato")
    return a


# --- 3. Chi mangia --------------------------------------------------------------

def pasto_proteico() -> pd.DataFrame:
    d = eurostat("ilc_mdes03", geo=PAESI, hhcomp=["TOTAL", "A2_DCH_GE3", "A1_DCH", "A1_GE65"], since="2015")
    d["gruppo"] = d.rskpovth.map({"TOTAL": "tutti", "A_60": "sopra la soglia di povertà", "B_60": "sotto la soglia di povertà"})
    d["famiglia"] = d.hhcomp.map({"TOTAL": "tutte", "A2_DCH_GE3": "due adulti con 3+ figli", "A1_DCH": "genitore solo con figli",
                                  "A1_GE65": "persona sola 65+"})
    out = d[["famiglia", "gruppo", "geo", "time", "valore", "flag"]]
    out.attrs.update(d.attrs)
    return out


def prezzi_alimentari_livello() -> pd.DataFrame:
    return eurostat("prc_ppp_ind", geo=PAESI, ppp_cat="A010101", na_item="PLI_EU27_2020", since="2015")


def spesa_alimentare_quinti() -> pd.DataFrame:
    d = eurostat("hbs_str_t223", geo=PAESI, coicop=["CP01", "CP011"], since="2015")
    d["permille_su_spesa"] = d.valore
    out = d[["geo", "quant_inc", "coicop", "time", "permille_su_spesa", "flag"]]
    out.attrs.update(d.attrs)
    return out


def fies_fao() -> pd.DataFrame:
    """Insicurezza alimentare (FAO, scala FIES) dalla banca dati ONU degli indicatori SDG.
    Le prevalenze sono medie su tre anni; i numeri sono in migliaia di persone."""
    serie = {"AG_PRD_FIESMS": "insicurezza moderata o grave, % popolazione",
             "AG_PRD_FIESS": "insicurezza grave, % popolazione",
             "AG_PRD_FIESMSN": "insicurezza moderata o grave, migliaia di persone",
             "AG_PRD_FIESSN": "insicurezza grave, migliaia di persone"}
    aree = {"380": "IT", "250": "FR", "276": "DE", "724": "ES"}
    righe, urls = [], []
    for s, nome in serie.items():
        url = f"https://unstats.un.org/sdgapi/v1/sdg/Series/Data?seriesCode={s}&{'&'.join('areaCode=' + a for a in aree)}&pageSize=1000"
        urls.append(url)
        f = scarica(url, f"03i_onu_sdg_{s}.json")
        js = json.loads(f.read_text(encoding="utf-8"))
        for x in js["data"]:
            dim = x.get("dimensions", {})
            if dim.get("Sex", "BOTHSEX") != "BOTHSEX" and dim.get("Sex") is not None:
                continue
            try:
                val = float(x["value"])
            except (TypeError, ValueError):
                continue
            if val != val:  # NaN
                continue
            righe.append({"indicatore": nome, "serie": s, "paese": aree.get(str(x["geoAreaCode"]), x["geoAreaCode"]),
                          "anno": int(float(x["timePeriodStart"])), "valore": val, "natura": x.get("attributes", {}).get("Nature", "")})
    d = pd.DataFrame(righe).drop_duplicates().sort_values(["serie", "paese", "anno"])
    d.attrs["url"] = " ; ".join(urls)
    return d


# --- 4. Cifre trascritte ------------------------------------------------------

def cifre_trascritte() -> pd.DataFrame:
    """Cifre lette nei documenti ufficiali (PDF e pagine web): non scaricabili come serie."""
    ISTAT_SP = "https://www.istat.it/wp-content/uploads/2026/10/REPORT_Spese-per-consumi-2025.docx.pdf"
    ISTAT_PR = "https://www.istat.it/it/files/2023/01/Prezzi-al-consumo_Def_Dic2022.pdf"
    ICQRF = "https://consulenzaagricola.it/files/file/normativa/varie/relazione_icqrf_attivit___svolta_nel_2024___pratiche_commercial_p33399.pdf"
    ICQRF25 = "https://www.vinetur.com/it/20260716104417/italys-food-fraud-inspectorate-seized-euro478-million-in-goods-in-2025.html"
    MEF = "https://www.mef.gov.it/export/sites/MEF/documenti-allegati/2025/RSF-2025-bis.pdf"
    ISMEA = "https://www.cuneodice.it/rubriche/saluzzese/su-100-euro-di-spesa-alimentare-solo-uno-e-50-agli-agricoltori-varrone-cia-scandaloso_94737.html"
    ISMEA_S24 = "https://en.ilsole24ore.com/art/only-7-euro-profits-farmers-for-every-100-euro-spent-fresh-agricultural-products-AGtGfsJB"
    ISMEA18 = "https://pagellapolitica.it/fact-checking/bellanova-ha-ragione-agli-agricoltori-rimangono-le-briciole"
    PSP = "https://consulenzaagricola.it/files/file/prassi/pac-psr/pagamenti_diretti.pdf"
    CDT = "https://www.mysolution.it/lavoro/informazioni/news/2026/07/02/definiti-dal-masaf-requisiti-importi-e-modalita-per-20262027-della-carta-dedicata-a-te/"
    AGEA_FNI = "https://agea.gov.it/portale-apigw/documents/d/agea/agea-2024-0062936-allegato-io9920240813"
    CAMERA_IND = "https://temi.camera.it/leg19/temi/politiche-a-sostegno-degli-indigenti.html"
    CITT = "https://www.tecnicadellascuola.it/mense-scolastiche-quanto-costano-alle-famiglie-lindagine-di-cittadinanzattiva-sullanno-scolastico-2025-26"
    RICA = "https://zenodo.org/records/7920673/files/Factsheet_RICA_2022_10_05_23.pdf"
    CITT8 = "https://www.orizzontescuola.it/mense-scolastiche-85-euro-il-costo-medio-piu-di-un-terzo-delle-scuole-ha-un-locale-mensa-i-dati-di-cittadinanzattiva/"
    r = [
        # Chi mangia: ISTAT spese per consumi 2025
        ("spesa_media_mensile_famiglie_2025", 2782, "euro/mese", "2025", "ISTAT, Spese per consumi delle famiglie 2025 (8/10/2026), p. 1", ISTAT_SP),
        ("spesa_alimentare_mensile_2025", 552, "euro/mese", "2025", "ISTAT, Spese per consumi 2025 (533 nel 2024, +3,6%)", ISTAT_SP),
        ("quota_alimentari_su_spesa_2025", 19.8, "%", "2025", "ISTAT, Spese per consumi 2025 (19,3% nel 2024)", ISTAT_SP),
        ("quota_alimentari_su_spesa_sud_2025", 25.4, "%", "2025", "ISTAT, Spese per consumi 2025, p. 4 (Isole 24,1%, Nord-ovest 17,7%)", ISTAT_SP),
        ("famiglie_che_limitano_cibo_2025", 29.4, "% famiglie", "2025", "ISTAT, Spese per consumi 2025, p. 5 (31,1% nel 2024)", ISTAT_SP),
        ("spesa_reale_equivalente_primo_quinto_2018_2025", -6.3, "%", "2018-2025", "ISTAT, Spese per consumi 2025, p. 10 (secondo quinto -8,9%, ultimo -5,1%)", ISTAT_SP),
        ("rapporto_interquintilico_spesa_2025", 4.8, "volte", "2025", "ISTAT, Spese per consumi 2025 (5,0 a prezzi deflazionati per quinto)", ISTAT_SP),
        # ISTAT, inflazione per classi di spesa 2022
        ("inflazione_2022_famiglie_minore_spesa", 12.1, "%", "2022", "ISTAT, Prezzi al consumo dicembre 2022 (12/1/2023), p. 1 e 16", ISTAT_PR),
        ("inflazione_2022_famiglie_maggiore_spesa", 7.2, "%", "2022", "ISTAT, Prezzi al consumo dicembre 2022, p. 1", ISTAT_PR),
        ("inflazione_IV_trim_2022_famiglie_minore_spesa", 18.4, "%", "IV trim 2022", "ISTAT, Prezzi al consumo dicembre 2022, p. 16", ISTAT_PR),
        ("peso_alimentari_classe1_2022", 33.2, "% paniere IPCA", "2022", "ISTAT, Prezzi al consumo dic. 2022, prospetto 3 (lavorati 21,94 + non lavorati 11,27; include bevande alcoliche e tabacchi)", ISTAT_PR),
        ("peso_alimentari_classe5_2022", 16.5, "% paniere IPCA", "2022", "ISTAT, Prezzi al consumo dic. 2022, prospetto 3 (lavorati 11,55 + non lavorati 4,93)", ISTAT_PR),
        ("peso_energia_classe1_2022", 14.6, "% paniere IPCA", "2022", "ISTAT, Prezzi al consumo dic. 2022, p. 16 (classe 5: 6,7%)", ISTAT_PR),
        # Pratiche sleali (d.lgs. 198/2021)
        ("icqrf_pcs_controlli_2024", 809, "n.", "2024", "ICQRF, Relazione pratiche commerciali sleali 2024, tab. 1 (178 ispezioni, 631 controlli interni)", ICQRF),
        ("icqrf_pcs_operatori_controllati_2024", 325, "n.", "2024", "ICQRF, Relazione PCS 2024, tab. 1 (57 irregolari)", ICQRF),
        ("icqrf_pcs_contestazioni_2024", 564, "n.", "2024", "ICQRF, Relazione PCS 2024, tab. 1 (lattiero-caseario 396, ortofrutta 93)", ICQRF),
        ("icqrf_pcs_modifica_unilaterale_2024", 236, "contestazioni", "2024", "ICQRF, Relazione PCS 2024, tab. 3", ICQRF),
        ("icqrf_pcs_ritardi_pagamento_2024", 164, "contestazioni", "2024", "ICQRF, Relazione PCS 2024, tab. 3", ICQRF),
        ("icqrf_pcs_senza_contratto_scritto_2024", 80, "contestazioni", "2024", "ICQRF, Relazione PCS 2024, tab. 3", ICQRF),
        ("icqrf_pcs_prezzi_sotto_costi_2024", 1, "contestazioni", "2024", "ICQRF, Relazione PCS 2024, tab. 3 (condizioni gravose, compresa vendita sotto i costi di produzione)", ICQRF),
        ("icqrf_pcs_denunce_2024", 25, "segnalazioni", "2024", "ICQRF, Relazione PCS 2024, par. 5.1", ICQRF),
        ("icqrf_pcs_sanzioni_irrogate_2024", 0.656, "mln euro", "2024", "ICQRF, Relazione PCS 2024, pp. 17-18 (26 ordinanze, somma GovernAI; indagini 2022-2023)", ICQRF),
        ("icqrf_pcs_sanzione_massima_fatturato", 10, "% fatturato", "a regime", "d.lgs. 198/2021 art. 10 (minimo da 1.000 a 30.000 euro), in ICQRF Relazione PCS 2024 p. 15", ICQRF),
        ("icqrf_pcs_controlli_2025", 3536, "n.", "2025", "ICQRF, rapporto attività 2025 via Vinetur 16/7/2026 (488 nel 2023): fonte secondaria", ICQRF25),
        # Catena del valore (ISMEA)
        ("ismea_trasformati_va_agricoltura_su100", 4.4, "euro su 100", "2022-2023", "ISMEA, Rapporto agroalimentare 2024 (21/11/2024), via Cuneodice", ISMEA),
        ("ismea_trasformati_margine_agricoltura_su100", 1.5, "euro su 100", "2022-2023", "ISMEA, Rapporto 2024, via Cuneodice (industria: VA 9,7, margine 2,2)", ISMEA),
        ("ismea_trasformati_va_commercio_trasporto_su100", 30.1, "euro su 100", "2022-2023", "ISMEA, Rapporto 2024, via Cuneodice (margine netto 13,1)", ISMEA),
        ("ismea_freschi_margine_agricoltura_su100", 7, "euro su 100", "2022-2023", "ISMEA, Rapporto 2024, via Il Sole 24 Ore 21/11/2024 (VA agricolo meno di 20; commercio e trasporto circa 19)", ISMEA_S24),
        ("ismea_freschi_va_agricoltura_su100_ed2018", 22, "euro su 100", "2018", "ISMEA, Rapporto 2018, via Pagella politica (margine netto 6,3; commercio e trasporto 17)", ISMEA18),
        # CREA, RICA
        ("rica_reddito_operativo_per_ul_2022", 24000, "euro per unità di lavoro (circa)", "2022", "CREA, Factsheet RICA 2022 (maggio 2023), p. 35 (+5,9% sul 2021)", RICA),
        ("rica_retribuzione_media_altri_settori_2022", 26660, "euro per dipendente", "2022", "CREA, Factsheet RICA 2022, p. 35 (riferimento del grafico)", RICA),
        ("rica_aiuti_su_reddito_operativo_olivicoltura_2022", 101, "%", "2022", "CREA, Factsheet RICA 2022, p. 38 (oltre metà nel 2021)", RICA),
        # Spese fiscali agricole (MEF, Rapporto spese fiscali 2025, valori in mln)
        ("mef_sf_irpef_redditi_agrari_cd_iap", -130.3, "mln euro", "2025", "MEF, RSF 2025, Missione 9 misura 24 (art. 1 c. 44 L. 232/2016; +89,8 nel 2026 per effetto di cassa, 0 nel 2027)", MEF),
        ("mef_sf_irap_produttori_agricoli", -226.0, "mln euro", "a regime", "MEF, RSF 2025, IRAP misura 5 (215.000 beneficiari, 1.051 euro medi)", MEF),
        ("mef_sf_imu_terreni_cd_iap", -153.6, "mln euro", "a regime", "MEF, RSF 2025, IMU misura 18 (solo comuni non montani)", MEF),
        ("mef_sf_imu_terreni_montani_collina", -465.0, "mln euro", "a regime", "MEF, RSF 2025, IMU misura 21 (circ. 9/1993)", MEF),
        ("mef_sf_iva_regime_speciale_agricoltori", -500.0, "mln euro", "a regime", "MEF, RSF 2025, IVA misura 2 (art. 34 DPR 633/1972)", MEF),
        ("mef_sf_accisa_gasolio_agricolo", -1107.2, "mln euro", "a regime", "MEF, RSF 2025, misura 13 (Tab. A punto 5 TUA; 22% dell'aliquota normale)", MEF),
        ("mef_missione9_totale_spese_fiscali", -2352.2, "mln euro", "2026", "MEF, RSF 2025, tab. C (30 misure)", MEF),
        # PAC: scelte italiane nel Piano strategico
        ("psp_criss_euro_ha", 81.7, "euro/ha", "2023-2027", "PSP Italia, intervento PD 02 CRISS: primi 14 ha per aziende 0,5-50 ha", PSP),
        ("psp_criss_quota_pagamenti_diretti", 10, "%", "2023-2027", "PSP Italia, CRISS: 10% del massimale dei pagamenti diretti (minimo UE)", PSP),
        ("psp_superficie_media_beneficiari_ha", 14, "ha", "2020", "PSP Italia, PD 01-02 (dimensione media quasi 14 ha)", PSP),
        # Aiuti alimentari
        ("carta_dedicata_a_te_importo_2026", 500, "euro/famiglia", "2026", "DM MASAF-MEF-Lavoro giugno 2026, via MySolution 2/7/2026; ISEE fino a 15.000", CDT),
        ("carta_dedicata_a_te_famiglie_2026", 1177597, "famiglie", "2026", "DM giugno 2026 e INPS, via stampa specializzata (numero da verificare su GU)", CDT),
        ("carta_dedicata_a_te_fondo_2026", 591, "mln euro", "2026", "L. bilancio 2026: 500 mln annui 2026-2027 + 91,03 mln non usati nel 2025", CDT),
        ("carta_dedicata_a_te_residui_2025", 91.0, "mln euro", "2025", "DM giugno 2026: 91.029.831 euro di residui 2025 (circa il 18% dei 500 mln)", CDT),
        ("fondo_nazionale_indigenti_2024", 54.9, "mln euro", "2024", "AGEA, programma annuale di distribuzione 2024 (DL 83/2012)", AGEA_FNI),
        ("fse_plus_aiuti_alimentari_2021_2027", 690, "mln euro", "2021-2027", "AGEA, azione di contrasto alla povertà alimentare FSE+ (Programma nazionale Inclusione)", AGEA_FNI),
        # Mense scolastiche
        ("mensa_primaria_costo_mensile_2025_26", 89, "euro/mese", "a.s. 2025/26", "Cittadinanzattiva, IX indagine mense (famiglia di 3 persone, ISEE 19.900), 4,41 euro a pasto", CITT),
        ("mensa_primaria_costo_mensile_2024_25", 85, "euro/mese", "a.s. 2024/25", "Cittadinanzattiva, VIII indagine (Emilia-Romagna 108, Sardegna 64)", CITT8),
    ]
    return pd.DataFrame(r, columns=["dato", "valore", "unita", "periodo", "fonte", "url"])


def main() -> int:
    d = pac_distribuzione()
    salva(d, "03i_pac_classi_importo", FONTE_CE_PAC, URL_CE_PAC,
          "pagamenti diretti per classe di importo; importo in migliaia di euro; dati aggregati, senza nomi", area=AREA)
    c = pac_concentrazione(d)
    salva(c, "03i_pac_concentrazione", "Elaborazione GovernAI su " + FONTE_CE_PAC, URL_CE_PAC + " ; " + PAGINA_CE,
          "[Stima] quote top x% per interpolazione lineare dentro la classe; eccedenza oltre il tetto esatta (tetti al bordo delle classi), "
          "prima di dedurre il costo del lavoro come prevede il reg. UE 2021/2115", area=AREA)
    ra = reddito_agricolo()
    salva(ra, "03i_reddito_agricolo_vs_salari", "Eurostat aact_eaa01, aact_ali01, nama_10_fte", ra.attrs["url"],
          "reddito per unità di lavoro annua (ULA) rispetto alla retribuzione media per dipendente FTE; valori correnti", area=AREA)
    ia = eurostat("sdg_02_20", geo=PAESI, since="2010")
    salva(ia, "03i_reddito_agricolo_reale_ula", "Eurostat sdg_02_20", ia.attrs["url"],
          "reddito dei fattori reale per ULA: indice 2020=100 e euro a prezzi 2020", area=AREA)
    pp = pasto_proteico()
    salva(pp, "03i_pasto_proteico", "Eurostat ilc_mdes03", pp.attrs["url"],
          "% persone che non possono permettersi un pasto con carne, pesce o equivalente vegetariano ogni due giorni", area=AREA)
    v = eurostat("prc_hicp_aind", geo=PAESI, unit=["RCH_A_AVG", "INX_A_AVG"], coicop=["CP00", "CP011", "CP045"], since="2019")
    url_v = v.attrs["url"]
    idx = v[v.unit == "INX_A_AVG"].pivot_table(index=["geo", "coicop"], columns="time", values="valore")
    cum = ((idx["2024"] / idx["2021"] - 1) * 100).round(1).rename("valore").reset_index().assign(unit="VAR_2021_2024_PCT", time="2021-2024")
    inf = pd.concat([v[v.unit == "RCH_A_AVG"][["geo", "coicop", "unit", "time", "valore", "flag"]], cum], ignore_index=True)
    inf["voce"] = inf.coicop.map({"CP00": "indice generale", "CP011": "alimentari", "CP045": "elettricità, gas e combustibili"})
    salva(inf, "03i_inflazione_alimentare", "Eurostat prc_hicp_aind", url_v,
          "variazione media annua IPCA; VAR_2021_2024_PCT = variazione cumulata della media 2024 sulla media 2021", area=AREA)
    pl = prezzi_alimentari_livello()
    salva(pl, "03i_livello_prezzi_alimentari", "Eurostat prc_ppp_ind", pl.attrs["url"], "livello prezzi alimentari, UE27 = 100", area=AREA)
    hb = spesa_alimentare_quinti()
    salva(hb, "03i_spesa_alimentare_quinti_ue", "Eurostat hbs_str_t223", hb.attrs["url"], "per mille della spesa; Italia senza quinti", area=AREA)
    fi = fies_fao()
    salva(fi, "03i_insicurezza_alimentare_fies", "ONU, banca dati SDG, indicatore 2.1.2 (stime FAO FIES)", fi.attrs["url"],
          "prevalenze medie triennali; numeri in migliaia di persone", area=AREA)
    ct = cifre_trascritte()
    salva(ct, "03i_cifre_trascritte", "ISTAT, ICQRF, MEF, ISMEA, PSP PAC, MASAF, AGEA, Cittadinanzattiva (documenti)",
          "vedi colonna url", "cifre lette nei PDF e nelle pagine web", area=AREA)

    pd.set_option("display.width", 250)
    print("PAC: concentrazione dei pagamenti diretti, esercizio 2023\n", c.T.to_string())
    print("\nPAC Italia per classe\n", d[d.paese == "IT"][["classe", "beneficiari", "importo_keur", "quota_beneficiari_pct", "quota_importo_pct", "importo_medio_eur"]].to_string(index=False))
    ult = ra[ra.time.astype(int) >= 2019]
    print("\nReddito agricolo rispetto al salario medio\n", ult.pivot_table(index="time", columns="geo", values=["rapporto_fattori_ula_su_salario_pct", "rapporto_impresa_ula_nonsal_su_salario_pct"]).to_string())
    print("\nIndicatore A, reddito reale per ULA\n", ia[ia.unit == "CLV_I20"].pivot(index="time", columns="geo", values="valore").tail(8).to_string())
    print("\nPasto proteico, tutte le famiglie\n", pp[pp.famiglia == "tutte"].pivot_table(index=["gruppo", "time"], columns="geo", values="valore").to_string())
    print("\nPasto proteico per tipo di famiglia, ultimo anno\n", pp[pp.time == pp.time.max()].pivot_table(index=["famiglia", "gruppo"], columns="geo", values="valore").to_string())
    print("\nInflazione\n", inf.pivot_table(index=["voce", "time"], columns="geo", values="valore").to_string())
    print("\nLivello prezzi alimentari (UE=100)\n", pl.pivot(index="time", columns="geo", values="valore").to_string())
    print("\nSpesa alimentare per quinto (per mille)\n", hb[hb.coicop == "CP01"].pivot_table(index=["geo", "time"], columns="quant_inc", values="permille_su_spesa").to_string())
    print("\nFIES\n", fi.pivot_table(index=["indicatore", "anno"], columns="paese", values="valore").to_string())
    return 0


if __name__ == "__main__":
    sys.exit(main())
