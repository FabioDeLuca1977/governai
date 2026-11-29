"""Area 07 (Giustizia): accesso alla giustizia per chi ha redditi bassi o medi.

Domande: chi può avere l'avvocato pagato dallo Stato (patrocinio a spese dello Stato, d.P.R. 115/2002), quanto
vale la soglia rispetto alla linea di povertà, quante persone lo usano, quanto spende lo Stato, quanto aspettano gli
avvocati per essere pagati, quanto costa iniziare una causa (contributo unificato) e una mediazione, e come si colloca
l'Italia nell'EU Justice Scoreboard.

Metodo e fonti (una serie per punto):
1. 07c_soglia_poverta: soglia di reddito del patrocinio (art. 76 d.P.R. 115/2002; 13.659,64 euro dal decreto
   interdirigenziale 22/4/2025, GU n. 159 dell'11/7/2025; 12.838,01 euro prima) confrontata con la soglia di rischio
   di povertà Eurostat (60% del reddito mediano equivalente, ilc_li01) per una persona sola e per una coppia con due
   figli sotto 14 anni. Attenzione: la soglia del patrocinio è sul reddito imponibile IRPEF di tutta la famiglia
   convivente (lordo, senza scala di equivalenza; nel solo penale +1.032,91 euro per familiare); la soglia Eurostat è
   sul reddito disponibile equivalente. Il confronto è indicativo, non esatto. Anno Eurostat = anno dell'indagine
   (i redditi sono dell'anno prima).
2. 07c_irpef_classi: contribuenti IRPEF per classe di reddito complessivo (MEF, Dipartimento delle finanze, open
   data comunali, anno d'imposta 2024), sommati a livello nazionale, con la quota stimata sotto la soglia
   (interpolazione lineare nella classe 10-15 mila). Sono persone, non famiglie: è un tetto massimo degli idonei.
3. 07c_patrocinio_civile e 07c_patrocinio_penale: istanze, ammissioni e spesa liquidata, dalla Relazione biennale al
   Parlamento sul patrocinio a spese dello Stato, biennio 2023-2024 (art. 294 d.P.R. 115/2002, trasmessa il
   24/6/2025, Camera OCD177-8213 = Doc. XCVI n. 2). Il penale (tab. 16, persone ammesse e costi lordi a prezzi 2024,
   1995-2024) si legge dal PDF; i numeri del civile sono trascritti dalle tabelle e lo script verifica che
   compaiano nel testo del PDF.
4. 07c_spese_difensori: spesa per difensori d'ufficio e di persone ammesse al patrocinio (capitolo 1360), 2018-2025,
   dalla Relazione sullo stato delle spese di giustizia 2025 (art. 37, c. 16, d.l. 98/2011; Camera OCD177-9089,
   giugno 2026). Trascritta dal testo, con verifica.
5. 07c_capitoli_bilancio: capitoli 1360 (spese di giustizia), 1362 (magistratura onoraria) e 1363 (intercettazioni)
   del Ministero della giustizia per piano gestionale, dal Rendiconto generale dello Stato (OpenBDAP-RGS, «Rendiconto
   Pubblicato Elaborabile Spese Piano Gestionale»), più il gettito del contributo unificato (capitolo di entrata
   3321, «Rendiconto Pubblicato Elaborabile Entrate Articolo»). Si trovano i pacchetti con package_search.
6. 07c_contributo_unificato: importi dell'art. 13, c. 1, d.P.R. 115/2002 (in vigore dal 2014, trascritti da
   Normattiva) più l'anticipazione forfettaria di 27 euro (art. 30), e quanto pesano su cause di valore tipico.
7. 07c_scoreboard_2026: EU Justice Scoreboard 2026 (Commissione europea con CCBE), figura 22 (soglia del patrocinio
   in una causa di consumo da 6.000 euro, differenza % dalla soglia di povertà) e figura 23 (contributo per avviare
   la causa in % del valore: causa da 6.000 euro e causa di valore pari alla soglia di povertà mensile). I grafici
   non hanno etichette numeriche: i valori si ricavano dalla geometria vettoriale delle barre nel PDF (precisione
   circa 1 punto percentuale). Dipende da PyMuPDF (pip install pymupdf).
8. 07c_mediazione_2025: mediazioni civili 2025 (Ministero della giustizia, DG statistica, Relazione mediazione 2025)
   e indennità di mediazione del d.m. 150/2023 (valori medi dell'Allegato A, come pubblicati dalla Camera di
   commercio di Cosenza, organismo pubblico). Trascritti, con verifica sul testo.
9. 07c_cepej: spesa per il patrocinio per abitante, Italia, dati 2022 (CEPEJ, ciclo di valutazione 2024, scheda
   Italia). Il sito del Consiglio d'Europa blocca a volte i download automatici: in quel caso resta il valore
   trascritto (6,4 euro per abitante; 6,3% del bilancio della giustizia).

Esecuzione: python 07c_giustizia_accesso.py   (dalla cartella dati/script; con PYTHONIOENCODING=utf-8 su Windows)
Dipendenze: pandas, requests, pypdf, pymupdf.
Scrive dati/serie/07c_*.csv e le registra in _registro_07c.csv.
"""
from __future__ import annotations

import io
import re
import sys
import zipfile

import pandas as pd
import requests
from pypdf import PdfReader

from fonti import eurostat, salva

AREA = "07c"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"}
SOGLIA_2025, SOGLIA_2023, PER_FAMILIARE = 13659.64, 12838.01, 1032.91

URL_REL_PATROCINIO = "https://www.camera.it/temiap/2025/07/08/OCD177-8213.pdf"
URL_REL_SPESE = "https://www.camera.it/temiap/2026/06/30/OCD177-9089.pdf"
URL_SCOREBOARD = ("https://commission.europa.eu/document/download/d1367f58-9eed-4ebd-8eb3-68646b7c7ddc_en"
                  "?filename=2026_eu_justice_scoreboard.PDF")
URL_MEDIAZIONE = "https://datiestatistiche.giustizia.it/cmsresources/cms/documents/Relazione_mediazione_2025.pdf"
URL_TARIFFE_MED = "https://www.cs.camcom.it//sites/default/files/Nuove%20Tabelle%20Spese%20di%20Mediazione.pdf"
URL_CEPEJ = "https://rm.coe.int/italy/1680b1df6e"
URL_IRPEF = ("https://www1.finanze.gov.it/finanze/analisi_stat/public/v_4_0_0/contenuti/"
             "Redditi_e_principali_variabili_IRPEF_su_base_comunale_CSV_2024.zip?d=1615465800")
URL_CU = "https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:2002-05-30;115~art13"
CKAN = "https://bdap-opendata.rgs.mef.gov.it/SpodCkanApi/api/3/action/package_search?q=rendiconto%20pubblicato%20elaborabile&rows=200"
ANNI_BILANCIO = range(2018, 2026)


def get(url: str, timeout: int = 300) -> bytes:
    r = requests.get(url, headers=UA, timeout=timeout)
    r.raise_for_status()
    return r.content


def testo_pdf(url: str) -> str:
    """Testo del PDF con spazi normalizzati (per le verifiche delle trascrizioni)."""
    t = "\n".join(p.extract_text() or "" for p in PdfReader(io.BytesIO(get(url))).pages)
    return re.sub(r"[ \t]+", " ", t)


def verifica(testo: str, valori: list[str], fonte: str) -> None:
    compatto = testo.replace(" ", "")
    mancanti = [v for v in valori if v.replace(" ", "") not in compatto]
    if mancanti:
        raise ValueError(f"{fonte}: valori trascritti non trovati nel PDF: {mancanti}")


def num(s: str) -> float:
    return float(s.replace(".", "").replace(",", "."))


# --- 1. soglia del patrocinio e soglia di povertà ---------------------------------------------------------------
def soglia_poverta() -> pd.DataFrame:
    d = eurostat("ilc_li01", since="2015", geo="IT", unit="EUR", statinfo="MED_EI", rskpovth="B_60",
                 hhcomp=["A1", "A2_CH2_LT14"])
    p = d.pivot_table(index="time", columns="hhcomp", values="valore").reset_index()
    p.columns = ["anno_indagine", "soglia_poverta_single", "soglia_poverta_coppia_2figli"]
    p["anno_indagine"] = p["anno_indagine"].astype(int)
    # soglia del patrocinio in vigore nella maggior parte dell'anno (decreti 2023 e 2025; prima valori precedenti)
    p["soglia_patrocinio"] = p["anno_indagine"].map(lambda a: SOGLIA_2025 if a >= 2025 else (SOGLIA_2023 if a >= 2023 else None))
    p["patrocinio_su_poverta_single_pct"] = (p.soglia_patrocinio / p.soglia_poverta_single * 100 - 100).round(1)
    # coppia con due figli nel penale: soglia + 3 familiari; nel civile nessuna maggiorazione
    p["patrocinio_penale_famiglia4"] = p.soglia_patrocinio + 3 * PER_FAMILIARE
    p["patrocinio_civile_su_poverta_famiglia4_pct"] = (p.soglia_patrocinio / p.soglia_poverta_coppia_2figli * 100 - 100).round(1)
    p.attrs.update(d.attrs)
    return p


# --- 2. contribuenti IRPEF per classe di reddito ------------------------------------------------------------------
def irpef_classi() -> pd.DataFrame:
    z = zipfile.ZipFile(io.BytesIO(get(URL_IRPEF, 600)))
    d = pd.read_csv(z.open(z.namelist()[0]), sep=";", encoding="latin-1", dtype=str)
    classi = [("minore o uguale a zero euro", 0, 0), ("da 0 a 10000 euro", 0, 10000), ("da 10000 a 15000 euro", 10000, 15000),
              ("da 15000 a 26000 euro", 15000, 26000), ("da 26000 a 55000 euro", 26000, 55000),
              ("da 55000 a 75000 euro", 55000, 75000), ("da 75000 a 120000 euro", 75000, 120000), ("oltre 120000 euro", 120000, None)]
    righe = []
    for nome, lo, hi in classi:
        c = f"Reddito complessivo {nome} - Frequenza"
        righe.append({"classe_reddito_complessivo": nome, "da": lo, "a": hi,
                      "contribuenti": int(pd.to_numeric(d[c], errors="coerce").fillna(0).sum())})
    out = pd.DataFrame(righe)
    tot = int(pd.to_numeric(d["Numero contribuenti"], errors="coerce").sum())
    out["quota_pct"] = (out.contribuenti / tot * 100).round(1)
    sotto = out.contribuenti.iloc[:2].sum() + out.contribuenti.iloc[2] * (SOGLIA_2025 - 10000) / 5000
    fascia = out.contribuenti.iloc[2] * (15000 - SOGLIA_2025) / 5000 + out.contribuenti.iloc[3]
    out = pd.concat([out, pd.DataFrame([
        {"classe_reddito_complessivo": "STIMA: sotto la soglia del patrocinio (13.659,64; interpolazione lineare)",
         "contribuenti": int(sotto), "quota_pct": round(sotto / tot * 100, 1)},
        {"classe_reddito_complessivo": "STIMA: fascia media esclusa (da 13.659,64 a 26.000)",
         "contribuenti": int(fascia), "quota_pct": round(fascia / tot * 100, 1)},
        {"classe_reddito_complessivo": "Totale contribuenti", "contribuenti": tot, "quota_pct": 100.0}])], ignore_index=True)
    return out


# --- 3. patrocinio civile e penale (Relazione biennale 2023-2024) -------------------------------------------------
CIVILE = [  # anno, istanze presentate ai COA, accolte, respinte, inammissibili, spesa liquidata (euro), onorari ai difensori
    (2020, 161121, 146561, None, 3247, None, None),
    (2021, 177643, 161616, None, 3266, 138891260.07, None),
    (2022, 169928, 157058, None, 3134, 147399849.83, None),
    (2023, 167197, 153763, 4578, 3008, 162849123.20, 140986464.12),
    (2024, 190495, 176523, 3613, 5292, 158518766.07, 137213580.96),
]


def patrocinio(testo: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    verifica(testo, ["167.197", "190.495", "161.121", "177.643", "169.928", "153.763", "176.523", "146.561", "161.616",
                     "157.058", "162.849.123,20", "158.518.766,07", "138.891.260,07", "147.399.849,83",
                     "140.986.464,12", "137.213.580,96", "4.578", "3.613", "5.292"], "Relazione patrocinio")
    civ = pd.DataFrame(CIVILE, columns=["anno", "istanze", "accolte", "respinte", "inammissibili", "spesa_liquidata_euro",
                                        "onorari_difensori_euro"])
    civ["spesa_per_ammissione_euro_indicativa"] = (civ.spesa_liquidata_euro / civ.accolte).round(0)
    # Tab. 16 penale: "2024 180.328 € 266.541.954 € 1.414" (costi lordi a prezzi 2024; pro capite su base triennale)
    righe = re.findall(r"\n\s*((?:19|20)\d\d)\s*(?:\(\*+\))?\s+(\d{1,3}(?:\.\d{3})*)\s+€\s*([\d.]+)\s+(?:€\s*([\d.]+)|-+)", testo)
    pen = pd.DataFrame([{"anno": int(a), "persone_ammesse": int(num(p)), "costi_lordi_prezzi_2024_euro": num(c),
                         "costo_pro_capite_stimato_euro": num(pc) if pc else None} for a, p, c, pc in righe])
    pen = pen.drop_duplicates("anno").sort_values("anno")
    # Tab. 15 penale, costi nominali: "2024 93,8% 6,2% 100,0% € 266.541.954"
    nom = re.findall(r"\n\s*((?:19|20)\d\d)\s*(?:\(\*+\))?\s+[\d,]+%.*?100,0%\s*(?:\(\*+\))?\s*€\s*([\d.]+)", testo)
    pen = pen.merge(pd.DataFrame([{"anno": int(a), "costi_lordi_nominali_euro": num(c)} for a, c in nom]).drop_duplicates("anno"),
                    on="anno", how="left")
    if pen.empty or pen.anno.max() < 2024 or pen.loc[pen.anno == 2024, "persone_ammesse"].iloc[0] != 180328:
        raise ValueError("Tabella 16 del penale non letta correttamente")
    return civ, pen


# --- 4. spesa per i difensori (Relazione spese di giustizia 2025) --------------------------------------------------
DIFENSORI = {2018: 325, 2019: 359, 2020: 364, 2021: 370, 2022: 402, 2023: 453, 2024: 468, 2025: 482}


def spese_difensori(testo: str) -> pd.DataFrame:
    verifica(testo, ["nel 2018 di 325 milioni", "nel 2019 di 359", "nel 2023 di 453 milioni", "nel 2024 di 468 milioni",
                     "nel 2025 di circa 482 milioni", "793.468.008", "75.724.000", "271,5 milioni"], "Relazione spese giustizia")
    return pd.DataFrame({"anno": list(DIFENSORI), "spesa_difensori_ufficio_e_patrocinio_mln": list(DIFENSORI.values())})


# --- 5. capitoli di bilancio (OpenBDAP) -----------------------------------------------------------------------------
def capitoli_bilancio() -> tuple[pd.DataFrame, pd.DataFrame, list[str]]:
    pacchetti = requests.get(CKAN, timeout=120).json()["result"]["results"]
    per_nome = {p["name"]: p for p in pacchetti}

    def dump(nome: str) -> pd.DataFrame | None:
        p = per_nome.get(nome)
        if not p:
            return None
        url = next(r["url"] for r in p["resources"] if "datastore/dump" in (r.get("url") or "")).replace("http://", "https://")
        urls.append(url)
        d = pd.read_csv(io.BytesIO(get(url, 600)), sep=";", dtype=str, encoding="latin-1")
        d.columns = [c.replace("�", "").replace("�", "") for c in d.columns]
        return d

    urls: list[str] = []
    spese, entrate = [], []
    for anno in ANNI_BILANCIO:
        s = dump(f"spd_rnd_spe_elb_pig_01_{anno}")
        if s is not None:
            s = s[s["Amministrazione"].str.contains("GIUSTIZIA", na=False) & s["Numero Capitolo di Spesa"].isin(["1360", "1362", "1363"])]
            spese.append(s)
        e = dump(f"spd_rnd_ent_elb_art_01_{anno}")
        if e is not None:
            entrate.append(e[e["Numero Capitolo di Entrata"] == "3321"])
    s = pd.concat(spese)
    v = ["Previsioni Iniziali CP", "Previsioni Definitive CP", "Pagato CP", "Totale CP", "RS al 31/12"]
    for c in v:
        s[c] = pd.to_numeric(s[c], errors="coerce")
    g = s.groupby(["Esercizio Finanziario", "Numero Capitolo di Spesa", "Numero Piano di Gestione", "Piano di Gestione"],
                  as_index=False)[v].sum()
    g = g[(g[v].abs().sum(axis=1)) > 0]
    g[v] = (g[v] / 1e6).round(1)
    g.columns = ["anno", "capitolo", "piano_gestione", "descrizione_pg", "stanziamento_iniziale_mln", "stanziamento_definitivo_mln",
                 "pagato_competenza_mln", "impegnato_competenza_mln", "residui_fine_anno_mln"]
    e = pd.concat(entrate)
    for c in ["Previsioni Iniziali CP", "Totale CP", "Versato CP"]:
        e[c] = pd.to_numeric(e[c], errors="coerce")
    cu = e.groupby("Esercizio Finanziario", as_index=False)[["Previsioni Iniziali CP", "Totale CP", "Versato CP"]].sum()
    cu[["Previsioni Iniziali CP", "Totale CP", "Versato CP"]] = (cu[["Previsioni Iniziali CP", "Totale CP", "Versato CP"]] / 1e6).round(1)
    cu.columns = ["anno", "previsione_iniziale_mln", "accertato_competenza_mln", "versato_competenza_mln"]
    return g, cu, urls


# --- 6. contributo unificato -------------------------------------------------------------------------------------
CU = [(0, 1100, 43), (1100, 5200, 98), (5200, 26000, 237), (26000, 52000, 518), (52000, 260000, 759),
      (260000, 520000, 1214), (520000, None, 1686)]
ANTICIPAZIONE = 27


def contributo_unificato(soglia_mensile: float) -> pd.DataFrame:
    def importo(v: float) -> int:
        return next(c for lo, hi, c in CU if hi is None or v <= hi)

    esempi = [("Soglia di povertà mensile (single)", round(soglia_mensile)), ("Causa da 1.000 euro", 1000),
              ("Causa da 3.000 euro", 3000), ("Causa da 6.000 euro (scenario Scoreboard)", 6000),
              ("Causa da 20.000 euro", 20000), ("Causa da 50.000 euro", 50000)]
    righe = [{"voce": f"Scaglione {lo:,}-{hi:,}".replace(",", ".") if hi else f"Oltre {lo:,}".replace(",", "."),
              "valore_causa_euro": None, "contributo_unificato_euro": c, "con_anticipazione_27_euro": c + ANTICIPAZIONE,
              "pct_del_valore": None} for lo, hi, c in CU]
    for nome, v in esempi:
        c = importo(v)
        righe.append({"voce": nome, "valore_causa_euro": v, "contributo_unificato_euro": c,
                      "con_anticipazione_27_euro": c + ANTICIPAZIONE, "pct_del_valore": round((c + ANTICIPAZIONE) / v * 100, 1)})
    return pd.DataFrame(righe)


# --- 7. EU Justice Scoreboard 2026, figure 22 e 23 -----------------------------------------------------------------
PAESI = set("BE BG CZ DK DE EE IE EL ES FR HR IT CY LV LT LU HU MT NL AT PL PT RO SI SK FI SE".split())


def leggi_figura(pdf, titolo: str, colori: dict[str, tuple]) -> pd.DataFrame:
    import pymupdf  # noqa: F401  (usato tramite l'oggetto pdf)
    pg = next(p for p in pdf if titolo in p.get_text())
    ytit = pg.search_for(titolo)[0].y1
    parole = [w for w in pg.get_text("words") if w[1] > ytit]
    # asse: etichette percentuali a sinistra, sotto il titolo, nel primo blocco verticale
    assi = [w for w in parole if re.fullmatch(r"-?\d+%", w[4]) and w[0] < 80]
    assi = [w for w in assi if w[1] < assi[0][1] + 250]
    ys = [((w[1] + w[3]) / 2, int(w[4][:-1])) for w in assi]
    (y1, v1), (y2, v2) = max(ys, key=lambda t: t[1]), min(ys, key=lambda t: t[1])
    scala = (y2 - y1) / (v1 - v2)  # pixel per punto percentuale
    y0 = y1 + v1 * scala  # posizione dello zero
    etich = [w for w in parole if w[4] in PAESI and abs(w[1] - y0) < 30]
    etich = {w[4]: (w[0] + w[2]) / 2 for w in etich}
    out = {k: {c: 0.0 for c in colori} for k in etich}
    for d in pg.get_drawings():
        f, r = d.get("fill"), d["rect"]
        if not f or r.width > 9 or r.height < 0.5:
            continue
        nome = next((n for n, col in colori.items() if all(abs(a - b) < 0.03 for a, b in zip(f, col))), None)
        if not nome:
            continue
        if abs(r.y1 - y0) < 2:
            val = (y0 - r.y0) / scala
        elif abs(r.y0 - y0) < 2:
            val = -(r.y1 - y0) / scala
        else:
            continue
        cx = (r.x0 + r.x1) / 2
        paese, dist = min(((k, abs(x - cx)) for k, x in etich.items()), key=lambda t: t[1])
        if dist < 13:
            out[paese][nome] = round(val, 1)
    return pd.DataFrame(out).T.rename_axis("paese").reset_index()


def scoreboard() -> pd.DataFrame:
    import pymupdf
    pdf = pymupdf.open(stream=get(URL_SCOREBOARD, 600), filetype="pdf")
    f22 = leggi_figura(pdf, "Figure 22 Income threshold for legal aid",
                       {"soglia_patrocinio_pieno_vs_poverta_pct": (0.99, 0.78, 0.31), "soglia_patrocinio_parziale_vs_poverta_pct": (0.57, 0.66, 0.83)})
    f23 = leggi_figura(pdf, "Figure 23 Court fee to start judicial proceedings",
                       {"contributo_causa_6000_pct": (0.15, 0.53, 0.56), "contributo_causa_valore_basso_pct": (0.88, 0.43, 0.55)})
    d = f22.merge(f23, on="paese", how="outer").sort_values("paese")
    if "IT" not in set(d.paese):
        raise ValueError("Scoreboard: Italia non trovata nei grafici")
    return d


# --- 8. mediazione ------------------------------------------------------------------------------------------------
def mediazione() -> pd.DataFrame:
    t = testo_pdf(URL_MEDIAZIONE)
    verifica(t, ["163.473", "78%", "20.294", "54,8%", "30,6%", "53,1%", "1.027", "477", "303", "5.269", "546"], "Relazione mediazione")
    tar = testo_pdf(URL_TARIFFE_MED)
    verifica(tar, ["40,00", "75,00", "60,00", "120,00", "225,00", "365,00", "96,00", "180,00", "292,00"], "Tariffe mediazione")
    r = [("Mediazioni civili iscritte nel 2025", 163473, "numero"),
         ("di cui obbligatorie per legge", 78, "%"), ("demandate dal giudice", 20294, "numero"),
         ("Aderente comparso al primo incontro", 54.8, "%"), ("Accordo quando l'aderente compare", 30.6, "%"),
         ("Accordo quando si prosegue oltre il primo incontro", 53.1, "%"),
         ("Istanze di patrocinio a spese dello Stato in mediazione presentate ai COA", 1027, "numero"),
         ("accolte dai COA", 477, "numero"), ("accolte dal DAG", 303, "numero"),
         ("Istanze di patrocinio in mediazione per 100 mediazioni iscritte", round(1027 / 163473 * 100, 2), "%"),
         ("Organismi di mediazione attivi al 31/12/2025", 546, "numero"),
         ("Spese di avvio per parte, lite fino a 1.000 euro (facoltativa; obbligatoria -1/5)", 40, "euro + IVA"),
         ("Spese di avvio per parte, lite 1.000-50.000 euro", 75, "euro + IVA"),
         ("Spese di mediazione primo incontro per parte, lite 1.000-50.000 euro (facoltativa)", 120, "euro + IVA"),
         ("Spese di mediazione per parte se si prosegue, lite 1.001-5.000 euro (obbligatoria)", 180, "euro + IVA"),
         ("Spese di mediazione per parte se si prosegue, lite 5.001-10.000 euro (obbligatoria)", 292, "euro + IVA")]
    return pd.DataFrame(r, columns=["voce", "valore", "unita"])


# --- 9. CEPEJ -----------------------------------------------------------------------------------------------------
def cepej() -> tuple[pd.DataFrame, str]:
    nota = "trascritto dalla scheda Italia CEPEJ 2024 (dati 2022)"
    try:
        import pymupdf
        t = "\n".join(p.get_text() for p in pymupdf.open(stream=get(URL_CEPEJ), filetype="pdf"))
        verifica(t, ["6,3% of the total budget", "6,4 € per"], "CEPEJ")
        nota += "; verificato sul PDF scaricato"
    except Exception as e:  # Cloudflare del Consiglio d'Europa
        nota += f"; PDF non verificabile in automatico ({type(e).__name__})"
    d = pd.DataFrame([("Bilancio del sistema giudiziario per abitante", 100.6, "euro, 2022"),
                      ("Bilancio dei tribunali per abitante", 67.2, "euro, 2022"),
                      ("Patrocinio a spese dello Stato per abitante", 6.4, "euro, 2022 (sopra la mediana CdE)"),
                      ("Patrocinio in % del bilancio del sistema giudiziario", 6.3, "%, 2022")],
                     columns=["voce", "valore", "unita"])
    return d, nota


def main() -> int:
    sp = soglia_poverta()
    salva(sp, "07c_soglia_poverta", "Eurostat ilc_li01 (soglia di rischio di povertà); d.P.R. 115/2002 art. 76 e decreti di aggiornamento",
          sp.attrs.get("url", ""), "soglia patrocinio su reddito imponibile familiare; soglia Eurostat su reddito disponibile equivalente: confronto indicativo", area=AREA)
    ir = irpef_classi()
    salva(ir, "07c_irpef_classi", "MEF, Dipartimento delle finanze, Redditi e principali variabili IRPEF su base comunale, a.i. 2024",
          URL_IRPEF, "persone, non famiglie; quota sotto soglia stimata per interpolazione lineare", area=AREA)
    rel = testo_pdf(URL_REL_PATROCINIO)
    civ, pen = patrocinio(rel)
    salva(civ, "07c_patrocinio_civile", "Ministero della giustizia, Relazione al Parlamento sul patrocinio a spese dello Stato 2023-2024 (art. 294 d.P.R. 115/2002)",
          URL_REL_PATROCINIO, "istanze ai Consigli dell'ordine; spesa liquidata mod. 1/A/SG; spesa per ammissione solo indicativa (sfasamento temporale)", area=AREA)
    salva(pen, "07c_patrocinio_penale", "Ministero della giustizia, Relazione al Parlamento sul patrocinio a spese dello Stato 2023-2024, tab. 15 e 16",
          URL_REL_PATROCINIO, "persone ammesse; costi lordi a prezzi 2024 (indice FOI) e nominali", area=AREA)
    sd = spese_difensori(testo_pdf(URL_REL_SPESE))
    salva(sd, "07c_spese_difensori", "Ministero della giustizia, Relazione sullo stato delle spese di giustizia 2025 (art. 37 c. 16 d.l. 98/2011)",
          URL_REL_SPESE, "difensori d'ufficio e di persone ammesse al patrocinio, dati DGSTAT al netto di imposte e oneri, milioni", area=AREA)
    cap, cu, urls = capitoli_bilancio()
    salva(cap, "07c_capitoli_bilancio", "OpenBDAP-RGS, Rendiconto Pubblicato Elaborabile Spese Piano Gestionale", " ".join(u for u in urls if "dump" in u),
          "Ministero della giustizia, capitoli 1360, 1362, 1363; milioni di euro", area=AREA)
    salva(cu, "07c_contributo_unificato_gettito", "OpenBDAP-RGS, Rendiconto Pubblicato Elaborabile Entrate Articolo, capitolo 3321",
          " ".join(u for u in urls if "dump" in u), "contributo unificato escluso tributario e amministrativo; milioni di euro", area=AREA)
    mensile = sp.dropna(subset=["soglia_poverta_single"]).iloc[-1].soglia_poverta_single / 12
    cuf = contributo_unificato(mensile)
    salva(cuf, "07c_contributo_unificato", "d.P.R. 115/2002, art. 13 c. 1 e art. 30 (importi in vigore dal 2014)", URL_CU,
          "primo grado civile; esclusi raddoppi e riduzioni speciali", area=AREA)
    sb = scoreboard()
    salva(sb, "07c_scoreboard_2026", "Commissione europea, 2026 EU Justice Scoreboard, figure 22 e 23 (con CCBE)", URL_SCOREBOARD,
          "valori ricavati dalla geometria delle barre (±1 punto); fig. 22 su soglia di povertà 2023; 0 = barra assente", area=AREA)
    md = mediazione()
    salva(md, "07c_mediazione_2025", "Ministero della giustizia, DG statistica, Relazione mediazione 2025; d.m. 150/2023 Allegato A (tariffe CCIAA Cosenza)",
          f"{URL_MEDIAZIONE} {URL_TARIFFE_MED}", "trascritto e verificato sul testo dei PDF", area=AREA)
    ce, nota = cepej()
    salva(ce, "07c_cepej", "CEPEJ, European judicial systems, ciclo di valutazione 2024 (dati 2022), scheda Italia", URL_CEPEJ, nota, area=AREA)

    pd.set_option("display.width", 200)
    print(sp.to_string(index=False)); print(ir.to_string(index=False)); print(civ.to_string(index=False))
    print(pen.tail(8).to_string(index=False)); print(sd.to_string(index=False))
    print(cap[cap.capitolo == "1360"].to_string(index=False)); print(cu.to_string(index=False)); print(cuf.to_string(index=False))
    print(sb.to_string(index=False)); print(md.to_string(index=False)); print(ce.to_string(index=False), nota)
    return 0


if __name__ == "__main__":
    sys.exit(main())
