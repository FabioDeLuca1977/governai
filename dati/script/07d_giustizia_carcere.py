"""Area 07 (Giustizia): equità del carcere. Chi è in custodia cautelare, chi viene detenuto ingiustamente, chi finisce
in carcere e chi potrebbe scontare la pena fuori.

Metodo:
1. DAP (giustizia.it, sezione Statistiche): tabelle HTML lette dal testo della pagina.
   - posizione giuridica semestrale 1991-2026 (imputati = in attesa di primo giudizio + condannati non definitivi);
   - dettaglio dell'ultimo aggiornamento mensile, italiani e stranieri (in attesa di primo giudizio, appellanti, ...);
   - condannati definitivi per pena residua 2005-2025; titolo di studio 2005-2025; ingressi dalla libertà 1991-2025;
     eventi critici (suicidi e decessi) 1992-2025; usciti con la legge 199/2010.
2. DGMC, «Adulti in area penale esterna» al 31/12/2025 (PDF): persone in carico agli UEPE per tipo di misura e
   nazionalità.
3. Ministero della Giustizia, Relazione al Parlamento ex legge 47/2015 sulle misure cautelari personali e sulla
   riparazione per ingiusta detenzione (gennaio 2025, dati 2018-2024; PDF): misure emesse, esiti dei procedimenti con
   custodia in carcere, domande di riparazione, ordinanze e importi pagati (dati MEF), procedimenti disciplinari.
4. OpenBDAP-RGS, Rendiconto per capitolo 2011-2025 (CKAN package_search): capitolo MEF 1312 (equa riparazione per
   ingiusta detenzione ed errori giudiziari), 1254 (spese di giudizio), e impegni dei programmi «Amministrazione
   penitenziaria» e «Giustizia minorile e di comunità» del Ministero della Giustizia per il costo giornaliero.
5. Consiglio d'Europa, SPACE I 2025 (Aebi e Cocco, UNIL; PDF, dati al 31/1/2025 e anno 2024): Italia e mediana europea
   per detenuti senza condanna definitiva, stranieri, densità, durata della custodia, suicidi, costo al giorno.
6. Eurostat: popolazione 25-64 anni con al massimo la licenza media (edat_lfse_03) e tasso standardizzato di suicidio
   (hlth_cd_asdr2), per confrontare detenuti e popolazione.
Tutti i numeri sono letti dalle fonti; i pochi valori presi a mano (righe della SPACE I) sono controllati con asserzioni.
I file scaricati sono tenuti in una cartella temporanea del sistema, non nel repository.

Esecuzione: python 07d_giustizia_carcere.py   (dalla cartella dati/script; serve aver già eseguito 07_giustizia.py
per 07_residenti_per_cittadinanza.csv)
Scrive dati/serie/07d_*.csv e le registra in _registro_07d.csv.
"""
from __future__ import annotations

import html
import io
import re
import sys
import tempfile
from pathlib import Path

import pandas as pd
import logging

import pypdf
import requests

from fonti import SERIE, eurostat, salva

AREA = "07d"
logging.getLogger("pypdf").setLevel(logging.ERROR)
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"}
CACHE = Path(tempfile.gettempdir()) / "governai_07d"
GIU = "https://www.giustizia.it/giustizia/it/mg_1_14_1.page?contentId="
DAP = "Ministero della Giustizia - DAP, Sezione statistica"

URL_RELAZIONE = "https://www.giustizia.it/cmsresources/cms/documents/misure_cautelari_personali_2024_aggiornamento_gennaio2025.pdf"
URL_UEPE = "https://www.giustizia.it/cmsresources/cms/documents/Adulti_in_area_penale_esterna_31.12.2025Dati_convalidatiG.pdf"
URL_SPACE = "https://wp.unil.ch/space/files/2026/06/260626_rapport-space-i-2025.pdf"
URL_CKAN = "https://bdap-opendata.rgs.mef.gov.it/SpodCkanApi/api/3/action/package_search?q=rendiconto%20pubblicato%20elaborabile&rows=100"


def log(msg: str):
    sys.stdout.buffer.write((str(msg) + "\n").encode("utf-8", "replace"))


def get(url: str, nome: str | None = None) -> bytes:
    """Scarica con UA da browser (giustizia.it lo richiede); se nome è dato usa la cache temporanea."""
    if nome:
        CACHE.mkdir(exist_ok=True)
        p = CACHE / nome
        if p.exists() and p.stat().st_size > 1000:
            return p.read_bytes()
    r = requests.get(url, headers=UA, timeout=600)
    r.raise_for_status()
    if nome:
        (CACHE / nome).write_bytes(r.content)
    return r.content


def testo_pagina(url: str) -> str:
    t = get(url).decode("utf-8", "replace")
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S)
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
    i = t.find("Statistiche /")
    j = t.find("Ministero della Giustizia Via Arenula", i)
    return t[i:j]


def testo_pdf(url: str, nome: str) -> str:
    return "\n".join((pg.extract_text() or "") for pg in pypdf.PdfReader(io.BytesIO(get(url, nome))).pages)


def n(s: str) -> float:
    s = s.strip()
    return float("nan") if s in {"nd", "-", ""} else float(s.replace(".", "").replace(",", "."))


def righe_anno(t: str, ncol: int, anno0: int = 2005) -> pd.DataFrame:
    """Righe «anno v1 ... vN» di una tabella DAP annuale (numeri con il punto delle migliaia)."""
    num = r"(\d{1,3}(?:\.\d{3})*)"
    rr = [[int(m.group(1))] + [n(x) for x in m.groups()[1:]]
          for m in re.finditer(r"\b((?:19|20)\d{2}) " + " ".join([num] * ncol) + r"(?= |$)", t)]
    return pd.DataFrame([r for r in rr if r[0] >= anno0]).drop_duplicates(0)


# --- 1. DAP --------------------------------------------------------------------------------------------------------

def dap() -> dict:
    out = {}
    # 1a. Posizione giuridica, serie semestrale 1991-2026
    url = GIU + "SST165666"
    t = testo_pagina(url)
    rr = []
    for m in re.finditer(r"(\d{2})/(\d{2})/(\d{4}) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d,]+) (nd|[\d.]+) (nd|[\d,]+)", t):
        rr.append({"data": f"{m.group(3)}-{m.group(2)}-{m.group(1)}", "imputati": n(m.group(4)), "condannati": n(m.group(5)),
                   "internati": n(m.group(6)), "totale": n(m.group(7)), "donne": n(m.group(8)), "stranieri": n(m.group(10))})
    pg = pd.DataFrame(rr)
    assert (pg.imputati + pg.condannati + pg.internati - pg.totale).abs().max() <= 1, "serie posizione giuridica incoerente"
    pg["quota_imputati_pct"] = (pg.imputati / pg.totale * 100).round(1)
    pg["quota_stranieri_pct"] = (pg.stranieri / pg.totale * 100).round(1)
    salva(pg, "07d_posizione_giuridica_semestrale", f"{DAP}, Detenuti presenti per posizione giuridica, sesso e nazionalità 1991-2026",
          url, "imputati = in attesa di primo giudizio + condannati non definitivi (appellanti, ricorrenti, misti); al 30/6 e 31/12. "
          "Calo di fine 2006 dovuto all'indulto (L. 241/2006)", AREA)
    out["pg"] = pg

    # 1b. Ultimo aggiornamento mensile: posizione giuridica di dettaglio, italiani e stranieri
    indice = get("https://www.giustizia.it/giustizia/it/mg_1_14.page").decode("utf-8", "replace")
    m = re.search(r'contentId=(SST\d+)">Detenuti presenti - aggiornamento al ([^<]+)<', indice)
    cid, quando = (m.group(1), m.group(2).strip()) if m else ("SST1527188", "31 ottobre 2026")
    url = GIU + cid
    t = testo_pagina(url)
    tot = re.findall(r"Totale ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)(?= |$)", t)
    assert len(tot) >= 2, "tabella posizione giuridica non trovata"
    col = ["attesa_primo_giudizio", "appellanti", "ricorrenti", "misti", "non_definitivi", "definitivi", "internati", "da_impostare", "totale"]
    a, s = [dict(zip(col, map(n, x))) for x in tot[:2]]
    it = {k: a[k] - s[k] for k in col}
    det = pd.DataFrame([{"gruppo": g, **d} for g, d in [("totale", a), ("italiani", it), ("stranieri", s)]])
    det.insert(0, "data", quando)
    det["senza_condanna_definitiva_pct"] = ((det.attesa_primo_giudizio + det.non_definitivi) / det.totale * 100).round(1)
    det["attesa_primo_giudizio_pct"] = (det.attesa_primo_giudizio / det.totale * 100).round(1)
    salva(det, "07d_posizione_giuridica_dettaglio", f"{DAP}, Detenuti presenti per posizione giuridica, {quando}", url,
          "italiani = totale - stranieri", AREA)
    out["det"] = det

    # 1c. Condannati definitivi per pena residua
    url = GIU + "SST674047"
    pr = righe_anno(testo_pagina(url), 14)
    pr.columns = ["anno", "fino_1", "1_2", "2_3", "3_4", "4_5", "5_6", "6_7", "7_8", "8_9", "9_10", "10_20", "oltre_20", "ergastolo", "totale"]
    assert (pr.iloc[:, 1:14].sum(axis=1) - pr.totale).abs().max() <= 1
    pr["fino_2"] = pr.fino_1 + pr["1_2"]
    pr["fino_3"] = pr.fino_2 + pr["2_3"]
    pr["fino_4"] = pr.fino_3 + pr["3_4"]
    for k in ["fino_1", "fino_2", "fino_3", "fino_4"]:
        pr[k + "_pct"] = (pr[k] / pr.totale * 100).round(1)
    salva(pr, "07d_pena_residua", f"{DAP}, Condannati definitivi per durata della pena residua 2005-2025", url,
          "al 31/12; anni di pena residua; esclusi imputati e internati", AREA)
    out["pr"] = pr

    # 1d. Titolo di studio
    url = GIU + "SST613897"
    ts = righe_anno(testo_pagina(url), 9)
    ts.columns = ["anno", "laurea", "diploma_superiore", "diploma_professionale", "licenza_media", "licenza_elementare",
                  "privo_titolo", "analfabeta", "non_rilevato", "totale"]
    rilev = ts.totale - ts.non_rilevato
    ts["al_massimo_licenza_media_pct_rilevati"] = ((ts.licenza_media + ts.licenza_elementare + ts.privo_titolo + ts.analfabeta) / rilev * 100).round(1)
    ts["laurea_pct_rilevati"] = (ts.laurea / rilev * 100).round(1)
    ts["non_rilevato_pct"] = (ts.non_rilevato / ts.totale * 100).round(1)
    salva(ts, "07d_titolo_studio", f"{DAP}, Detenuti presenti per titolo di studio 2005-2025", url,
          "al 31/12; il titolo non è rilevato per circa metà dei detenuti: percentuali sui soli rilevati", AREA)
    out["ts"] = ts

    # 1e. Ingressi dalla libertà
    url = GIU + "SST165653"
    ing = righe_anno(testo_pagina(url), 9, 1991)
    ing.columns = ["anno", "it_uomini", "it_donne", "italiani", "str_uomini", "str_donne", "stranieri", "uomini", "donne", "totale"]
    ing["stranieri_pct"] = (ing.stranieri / ing.totale * 100).round(1)
    salva(ing, "07d_ingressi_liberta", f"{DAP}, Ingressi in carcere dalla libertà 1991-2025", url,
          "flusso annuo; la stessa persona può entrare più volte", AREA)
    out["ing"] = ing

    # 1f. Eventi critici: suicidi e decessi
    url = GIU + "SST241783"
    t = testo_pagina(url)
    rr = [[int(m.group(1)), n(m.group(2)), n(m.group(3)), n(m.group(4)), n(m.group(5)), n(m.group(7)), n(m.group(8))]
          for m in re.finditer(r"\b((?:19|20)\d{2}) ([\d.]+) ([\d.]+) (\d+) ([\d,]+) ([\d,]+) (\d+) ([\d,]+) ([\d,]+)", t)]
    ev = pd.DataFrame(rr, columns=["anno", "presenza_media", "in_custodia_nell_anno", "suicidi", "suicidi_per_10mila",
                                   "decessi_naturali", "decessi_naturali_per_10mila"]).drop_duplicates("anno")
    salva(ev, "07d_suicidi_decessi", f"{DAP}, Eventi critici negli istituti penitenziari 1992-2025", url,
          "tassi per 10.000 detenuti mediamente presenti; presenza media = media dei presenti a fine mese", AREA)
    out["ev"] = ev

    # 1g. Usciti con la legge 199/2010 (esecuzione presso il domicilio delle pene fino a 18 mesi)
    m = re.search(r'contentId=(SST\d+)">Detenuti usciti dagli istituti penitenziari per effetto della legge 199/2010 - aggiornamento al ([^<]+)<', indice)
    url = GIU + (m.group(1) if m else "SST1527248")
    t = testo_pagina(url)
    x = re.search(r"Totale ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)", t)
    l199 = pd.DataFrame([{"data": m.group(2).strip() if m else "31 ottobre 2026", "usciti_totale": n(x.group(1)), "di_cui_donne": n(x.group(2)),
                          "stranieri": n(x.group(3)), "stranieri_donne": n(x.group(4))}])
    l199["stranieri_pct"] = (l199.stranieri / l199.usciti_totale * 100).round(1)
    salva(l199, "07d_usciti_legge_199", f"{DAP}, Detenuti usciti ex L. 199/2010 dall'entrata in vigore", url,
          "cumulato dal 2010; pena (o residuo) fino a 18 mesi scontata al domicilio: serve un domicilio idoneo", AREA)
    out["l199"] = l199
    return out


# --- 2. UEPE: area penale esterna --------------------------------------------------------------------------------

def uepe() -> pd.DataFrame:
    t = re.sub(r"[ \t]+", " ", testo_pdf(URL_UEPE, "uepe_2025.pdf"))
    voci = {
        "affidamento in prova": r"Totale soggetti in affidamento in prova al servizio sociale ([\d.]+) ([\d.]+) ([\d.]+)",
        "detenzione domiciliare": r"Totale soggetti in detenzione domiciliare ([\d.]+) ([\d.]+) ([\d.]+)",
        "semilibertà": r"Totale soggetti in carico per semilibertà ([\d.]+) ([\d.]+) ([\d.]+)",
        "misure alternative (totale)": r"Totale soggetti in carico per misure alternative alla detenzione ([\d.]+) ([\d.]+) ([\d.]+)",
        "messa alla prova": r"Messa alla prova ([\d.]+) ([\d.]+) ([\d.]+)",
        "lavoro di pubblica utilità sostitutivo": r"Lavoro di pubblica utilità sostitutivo ([\d.]+) ([\d.]+) ([\d.]+)",
        "detenzione domiciliare sostitutiva": r"Detenzione domiciliare sostitutiva ([\d.]+) ([\d.]+) ([\d.]+)",
        "soggetti in carico per misure": r"Totale soggetti in carico per misure ([\d.]+) ([\d.]+) ([\d.]+)",
        "soggetti in carico (misure, indagini, consulenze)": r"Totale soggetti in carico ([\d.]+) ([\d.]+) ([\d.]+)",
        "  di cui stranieri": r"Stranieri ([\d.]+) ([\d.]+) ([\d.]+)",
    }
    rr = []
    for k, rx in voci.items():
        m = re.search(rx, t)
        rr.append({"voce": k, "maschi": n(m.group(1)), "femmine": n(m.group(2)), "totale": n(m.group(3))})
    d = pd.DataFrame(rr)
    d.insert(0, "data", "2025-12-31")
    salva(d, "07d_area_penale_esterna", "Ministero della Giustizia - DGMC, Adulti in area penale esterna al 31/12/2025 (dati convalidati)",
          URL_UEPE, "persone in carico agli UEPE; i soggetti con più incarichi sono contati una volta", AREA)
    return d


# --- 3. Relazione ex L. 47/2015 ------------------------------------------------------------------------------------

def relazione() -> dict:
    t = testo_pdf(URL_RELAZIONE, "relazione_l47_2024.pdf")
    tt = re.sub(r"\s+", " ", t)
    anni = list(range(2018, 2025))
    righe = []

    def serie(etichetta: str, rx: str, testo: str = tt):
        m = re.search(rx, testo)
        assert m, f"non trovato: {etichetta}"
        v = [n(x) for x in m.groups()]
        righe.extend({"indicatore": etichetta, "anno": a, "valore": x} for a, x in zip(anni, v))
        return v

    N7 = " ".join([r"([\d.]+)"] * 7)
    serie("misure cautelari coercitive emesse (totale)", r"TOTALE NAZIONALE ([\d.]+) \(\*\*\*\) " + " ".join([r"([\d.]+)"] * 6))
    serie("custodia cautelare in carcere emesse", r"Art\. 285 c\.p\.p\.: Custodia cautelare in carcere " + N7)
    serie("arresti domiciliari con braccialetto emessi", r"\(con ‘braccialetto’\) ([\d.]+) \(\*\*\*\) ([\d.]+) \(\*\*\) " + " ".join([r"([\d.]+)"] * 5))
    serie("riparazione: domande sopravvenute", r"PROCEDIMENTI SOPRAVVENUTI: ANNI 2018-2024.*?TOTALE " + N7)
    serie("riparazione: procedimenti definiti", r"PROCEDIMENTI DEFINITI: ANNI 2018-2024.*?TOTALE \(\*\*\) " + N7)
    serie("riparazione: accoglimenti", r"ACCOGLIMENTO \(1\) " + N7)
    serie("riparazione: rigetti", r"RIGETTO " + N7)
    serie("riparazione: ordinanze di pagamento (MEF)", r"SCHEMA 6 – ORDINANZE DI PAGAMENTO.*?TOTALE " + N7)
    # Importi: somma delle righe distrettuali dello schema 7 (euro), controllata con i totali in milioni del testo
    blocco = tt[tt.find("SCHEMA 7 – ENTITA"):tt.find("SCHEMA 8 –IMPORTO")]
    tot_mln = [float(x.replace(" ", "").replace(",", ".")) for x in re.findall(r"€ ([\d, ]+?) ?milioni", blocco)]
    valori = [n(x) for x in re.findall(r"€ ?([\d.]+)", blocco[:blocco.find("TOTALE")])]
    assert len(valori) % 7 == 0, f"schema 7: {len(valori)} valori"
    somme = pd.DataFrame([valori[i:i + 7] for i in range(0, len(valori), 7)]).sum()
    for a, s, tm in zip(anni, somme, tot_mln):
        assert abs(s / 1e6 - tm) < 0.15, (a, s, tm)
        righe.append({"indicatore": "riparazione: importi pagati, euro (MEF)", "anno": a, "valore": round(s)})
    serie_d = pd.DataFrame(righe)

    # Esiti dei procedimenti definiti nel 2024 in cui era stata disposta la custodia cautelare in carcere (schema 9)
    m = re.search(r"Custodia cautelare in carcere ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d,]+)%", tt)
    k = ["condanna_def_senza_sospensione", "condanna_def_con_sospensione", "condanna_nondef_senza_sospensione",
         "condanna_nondef_con_sospensione", "assoluzione", "altra_sentenza", "totale"]
    es = dict(zip(k, (n(x) for x in m.groups()[:7])))
    assert sum(list(es.values())[:6]) == es["totale"]
    esiti = pd.DataFrame([{"misura": "custodia cautelare in carcere", "anno": 2024, **es}])
    esiti["con_sospensione_pct"] = round((es["condanna_def_con_sospensione"] + es["condanna_nondef_con_sospensione"]) / es["totale"] * 100, 1)
    esiti["assoluzione_o_altro_pct"] = round((es["assoluzione"] + es["altra_sentenza"]) / es["totale"] * 100, 1)

    # Procedimenti disciplinari (art. 2, lett. gg, d.lgs. 109/2006) per ingiuste detenzioni
    disc = [[int(m.group(1))] + [int(x) for x in m.groups()[1:]] for m in
            re.finditer(r"\b(20(?:1[7-9]|2[0-4]))(?:\(\*\*\))? (\d+) (\d+) (\d+) (\d+) (\d+) (\d+) (\d+) (\d+) (\d+)", tt[tt.find("SCHEMA 9 – RILEVAZIONE"):])]
    disc = pd.DataFrame(disc, columns=["anno", "azioni", "pg_cassazione", "ministro", "assoluzione", "censura",
                                       "non_doversi_procedere", "ammonimento", "trasferimento", "in_corso"]).drop_duplicates("anno")

    fonte = "Ministero della Giustizia, Misure cautelari personali emesse nel 2024 - Relazione al Parlamento ex L. 47/2015 (gennaio 2025)"
    salva(serie_d, "07d_misure_cautelari_ingiusta_detenzione", fonte, URL_RELAZIONE,
          "misure: dati stimati dove gli uffici non hanno risposto (tasso di risposta 70-89%); riparazione: Corti d'appello "
          "(Ispettorato e DG Statistica) e MEF; importi = somma dei distretti dello schema 7", AREA)
    salva(esiti, "07d_esiti_custodia_cautelare", fonte, URL_RELAZIONE,
          "misure emesse nel 2024 in procedimenti definiti nello stesso anno (schema 9); non è un campione di tutte le custodie", AREA)
    salva(disc, "07d_disciplinari_ingiusta_detenzione", fonte, URL_RELAZIONE, "situazione al 31/12/2024 (schema 9)", AREA)
    return {"serie": serie_d, "esiti": esiti, "disc": disc}


# --- 4. OpenBDAP: capitoli di riparazione e costo del carcere ----------------------------------------------------

def rendiconto(presenze: pd.DataFrame) -> dict:
    pacchetti = requests.get(URL_CKAN, timeout=120).json()["result"]["results"]
    cap, prog, urls = [], [], []
    for anno in range(2011, 2026):
        p = next((x for x in pacchetti if x["name"] == f"spd_rnd_spe_elb_cap_01_{anno}"), None)
        if p is None:
            continue
        url = next(r["url"] for r in p["resources"] if "datastore/dump" in (r.get("url") or "")).replace("http://", "https://")
        urls.append(url)
        d = pd.read_csv(io.BytesIO(get(url, f"rendiconto_{anno}.csv")), sep=";", dtype=str, encoding="latin-1")
        d.columns = [c.replace("�", "") for c in d.columns]
        for c in ["Previsioni Definitive CP", "Totale CP", "Pagato CP", "Pagato RS"]:
            d[c] = pd.to_numeric(d[c], errors="coerce")
        mef = d[d["Amministrazione"].str.contains("ECONOMIA", na=False) & d["Numero Capitolo di Spesa"].isin(["1312", "1254"])]
        g = mef.groupby(["Numero Capitolo di Spesa", "Capitolo di Spesa"], as_index=False)[["Previsioni Definitive CP", "Totale CP", "Pagato CP", "Pagato RS"]].sum()
        g.insert(0, "anno", anno)
        cap.append(g)
        giu = d[d["Amministrazione"].str.contains("GIUSTIZIA", na=False)]
        for nome, rx in [("Amministrazione penitenziaria", "penitenziaria"), ("Giustizia minorile e di comunità", "minorile")]:
            x = giu[giu["Programma"].str.contains(rx, case=False, na=False)]
            prog.append({"anno": anno, "programma": nome, "impegni_mln": round(x["Totale CP"].sum() / 1e6, 1),
                         "pagato_competenza_mln": round(x["Pagato CP"].sum() / 1e6, 1)})
    cap = pd.concat(cap).rename(columns={"Numero Capitolo di Spesa": "capitolo", "Capitolo di Spesa": "denominazione",
                                         "Previsioni Definitive CP": "stanziamento", "Totale CP": "impegni",
                                         "Pagato CP": "pagato_competenza", "Pagato RS": "pagato_residui"})
    prog = pd.DataFrame(prog)
    pen = prog[prog.programma == "Amministrazione penitenziaria"].merge(presenze[["anno", "presenza_media"]], on="anno")
    pen["costo_giornaliero_eur"] = (pen.impegni_mln * 1e6 / pen.presenza_media / 365).round(1)
    prog = prog.merge(pen[["anno", "programma", "presenza_media", "costo_giornaliero_eur"]], on=["anno", "programma"], how="left")
    fonte = "OpenBDAP-RGS, Rendiconto Pubblicato Elaborabile Spese Capitolo 2011-2025"
    salva(cap, "07d_rendiconto_riparazioni", fonte, " ".join(urls),
          "MEF cap. 1312 (equa riparazione per ingiusta detenzione ed errori giudiziari: un solo capitolo per entrambi) e cap. 1254 "
          "(spese di giudizio); euro; competenza e residui", AREA)
    salva(prog, "07d_costo_carcere_comunita", fonte + "; presenze medie DAP (eventi critici)", " ".join(urls),
          "impegni di competenza dei programmi del Ministero della Giustizia; costo giornaliero = impegni / presenza media / 365. "
          "Il programma Giustizia minorile e di comunità comprende anche i servizi minorili: non è separabile la spesa per gli UEPE", AREA)
    return {"cap": cap, "prog": prog}


# --- 5. SPACE I 2025 -----------------------------------------------------------------------------------------------

def space() -> pd.DataFrame:
    t = testo_pdf(URL_SPACE, "space_i_2025.pdf").replace("\t", " ")
    t = re.sub(r" +", " ", t)

    def riga(titolo: str, chi: str, k: int) -> list[str]:
        i = [m.start() for m in re.finditer(re.escape(titolo), t)][-1]
        j = t.find(chi + " ", i)
        return t[j + len(chi) + 1:j + 2000].split()[:k]

    def num(x: str) -> float:
        return float(x.replace("€", "").replace(",", "")) if re.match(r"^[\d.,]+$", x) else float("nan")

    it8, me8 = riga("Table 8: Prison population by legal status", "Italy", 16), riga("Table 8: Prison population by legal status", "Median", 8)
    it13, me13 = riga("Table 13: Prison populations by nationality", "Italy", 4), riga("Table 13: Prison populations by nationality", "Median", 4)
    it16, me16 = riga("Table 16. Prison capacity", "Italy", 8), riga("Table 16. Prison capacity", "Median", 4)
    it28, me28 = riga("Table 28: Inmates who died inside", "Italy", 22), riga("Table 28: Inmates who died inside", "Median", 10)
    it31, me31 = riga("Table 31: Average length of imprisonment", "Italy", 19), riga("Table 31: Average length of imprisonment", "Median", 4)
    it33, me33 = riga("Table 33: Expenses in penal institutions", "Italy", 2), riga("Table 33: Expenses in penal institutions", "Median", 1)
    # Controlli sulle posizioni (i numeri sono separati da spazi nelle migliaia, quindi si contano i token)
    assert it8[0] == "61916" and it16[:2] == ["61", "916"] and it31[:2] == ["61", "916"], (it8[:3], it16[:3], it31[:3])
    assert re.match(r"^\d+\.\d$", it31[18]) and re.match(r"^\d+\.\d$", it16[5]), (it31, it16)
    righe = [
        ("detenuti senza condanna definitiva, % dei presenti", num(it8[2]), num(me8[0])),
        ("in attesa di primo giudizio, % dei non definitivi", num(it8[4]), num(me8[1])),
        ("condannati appellanti o ricorrenti, % dei non definitivi", num(it8[8]), num(me8[3])),
        ("stranieri, % dei presenti", num(it13[3]), num(me13[3])),
        ("densità: detenuti per 100 posti", num(it16[5]), num(me16[2])),
        ("suicidi per 10.000 detenuti (2024)", num(it28[-1]), num(me28[-1])),
        ("durata media della detenzione, mesi (2024)", num(it31[9]), num(me31[0])),
        ("durata media della custodia senza condanna definitiva, mesi (2024)", num(it31[18]), num(me31[2])),
        ("costo medio giornaliero per detenuto, euro (2024)", num(it33[0]), num(me33[0])),
    ]
    d = pd.DataFrame(righe, columns=["indicatore", "italia", "mediana_europea"])
    # giorni trascorsi in istituto dai detenuti non definitivi nel 2024 (Table 33: colonne 3-5 dopo il costo)
    j = t.find("Italy ", [m.start() for m in re.finditer("Table 33: Expenses in penal institutions", t)][-1])
    tok = t[j:j + 400].split()
    # tok: Italy 149.15 € NA NA 22 492 341 5 763 469 16 728 872 3 354 732 660.15 € ...
    giorni_tot, giorni_nd = float("".join(tok[5:8])), float("".join(tok[8:11]))
    assert abs(giorni_tot - 22492341) < 1 and abs(giorni_nd - 5763469) < 1, tok[:20]
    d.loc[len(d)] = ["giorni di detenzione di non definitivi, 2024", giorni_nd, float("nan")]
    d.loc[len(d)] = ["giorni di detenzione totali, 2024", giorni_tot, float("nan")]
    d.loc[len(d)] = ["spesa stimata per i non definitivi, euro (2024)", round(giorni_nd * num(it33[0])), float("nan")]
    assert d.loc[d.indicatore.str.startswith("detenuti senza"), "italia"].item() == 24.7
    salva(d, "07d_space_confronto", "Consiglio d'Europa, SPACE I 2025 - Prison populations (Aebi e Cocco, UNIL, aggiornato giugno 2026)",
          URL_SPACE, "stock al 31/1/2025, flussi e costi 2024; mediana dei paesi che rispondono (fino a 51 amministrazioni); "
          "spesa per i non definitivi = giorni x costo medio (stima GovernAI)", AREA)
    return d


# --- 6. Eurostat: confronti con la popolazione ------------------------------------------------------------------

def popolazione() -> pd.DataFrame:
    istr = eurostat("edat_lfse_03", since="2015", geo=["IT", "EU27_2020"], isced11="ED0-2", age="Y25-64", sex="T", unit="PC")
    sui = eurostat("hlth_cd_asdr2", since="2015", geo=["IT", "EU27_2020"], icd10="X60-X84_Y870", sex="T", age="TOTAL", unit="RT")
    d = pd.concat([istr.assign(indicatore="25-64 anni con al massimo la licenza media, %"),
                   sui.assign(indicatore="suicidi, tasso standardizzato per 100.000 abitanti")])[["indicatore", "geo", "time", "valore"]]
    salva(d, "07d_popolazione_confronto", "Eurostat edat_lfse_03 e hlth_cd_asdr2",
          f"{istr.attrs.get('url', '')} ; {sui.attrs.get('url', '')}", "per confrontare detenuti e popolazione", AREA)
    return d


# --- Sintesi -------------------------------------------------------------------------------------------------------

def main() -> int:
    log("== DAP"); D = dap()
    log("== UEPE"); U = uepe()
    log("== Relazione L. 47/2015"); R = relazione()
    log("== OpenBDAP"); B = rendiconto(D["ev"])
    log("== SPACE I"); S = space()
    log("== Eurostat"); P = popolazione()

    pg, det, pr, ts, ing, ev = D["pg"], D["det"], D["pr"], D["ts"], D["ing"], D["ev"]
    res = pd.read_csv(SERIE / "07_residenti_per_cittadinanza.csv", dtype={"time": str})
    r = res[res.time == "2025"].set_index("citizen").valore
    quota_str_pop = (r["TOTAL"] - r["NAT"]) / r["TOTAL"] * 100
    ult = pr.iloc[-1]
    stranieri_uepe = U.set_index("voce").loc["  di cui stranieri", "totale"] / U.set_index("voce").loc["soggetti in carico (misure, indagini, consulenze)", "totale"] * 100
    rs = R["serie"].pivot(index="anno", columns="indicatore", values="valore")
    c25 = B["prog"].query("anno == 2025 and programma == 'Amministrazione penitenziaria'").iloc[0]
    com25 = B["prog"].query("anno == 2025 and programma == 'Giustizia minorile e di comunità'").iloc[0]
    in_carico = U.set_index("voce").loc["soggetti in carico (misure, indagini, consulenze)", "totale"]
    edu = P[(P.geo == "IT") & P.indicatore.str.startswith("25-64")].sort_values("time").iloc[-1]
    sui = P[(P.geo == "IT") & P.indicatore.str.startswith("suicidi")].sort_values("time").iloc[-1]
    sint = [
        ("detenuti senza condanna definitiva, % (DAP, ultimo mese)", det.loc[0, "senza_condanna_definitiva_pct"]),
        ("  italiani, %", det.loc[1, "senza_condanna_definitiva_pct"]),
        ("  stranieri, %", det.loc[2, "senza_condanna_definitiva_pct"]),
        ("imputati, % dei presenti, media 1991-2013 (DAP semestrale)", pg[pg.data < "2014"].quota_imputati_pct.mean().round(1)),
        ("imputati, % dei presenti, ultimo semestre", pg.quota_imputati_pct.iloc[-1]),
        ("stranieri, % dei detenuti presenti (ultimo semestre)", pg.quota_stranieri_pct.iloc[-1]),
        ("stranieri, % dei residenti 1/1/2025 (Eurostat)", round(quota_str_pop, 1)),
        ("stranieri, % degli ingressi dalla libertà, ultimo anno", ing.stranieri_pct.iloc[-1]),
        ("stranieri, % delle persone in carico agli UEPE, 31/12/2025", round(stranieri_uepe, 1)),
        (f"definitivi con pena residua fino a 1 anno, {int(ult.anno)}", ult.fino_1),
        (f"definitivi con pena residua fino a 2 anni, {int(ult.anno)}", ult.fino_2),
        (f"definitivi con pena residua fino a 3 anni, {int(ult.anno)}", ult.fino_3),
        (f"definitivi con pena residua fino a 4 anni, {int(ult.anno)}", ult.fino_4),
        (f"  fino a 3 anni, % dei definitivi", ult.fino_3_pct),
        ("detenuti con al massimo la licenza media, % dei rilevati, ultimo anno", ts.al_massimo_licenza_media_pct_rilevati.iloc[-1]),
        ("popolazione 25-64 con al massimo la licenza media, % (Eurostat)", edu.valore),
        ("suicidi in carcere, ultimo anno", ev.suicidi.iloc[-1]),
        ("suicidi per 10.000 detenuti, ultimo anno", ev.suicidi_per_10mila.iloc[-1]),
        ("suicidi per 10.000 abitanti, tasso standardizzato (Eurostat)", round(sui.valore / 10, 2)),
        ("riparazione per ingiusta detenzione: importi pagati 2024, mln euro (MEF)", round(rs.loc[2024, "riparazione: importi pagati, euro (MEF)"] / 1e6, 1)),
        ("riparazione: media annua importi 2018-2024, mln euro", round(rs["riparazione: importi pagati, euro (MEF)"].mean() / 1e6, 1)),
        ("riparazione: ordinanze di pagamento 2024", rs.loc[2024, "riparazione: ordinanze di pagamento (MEF)"]),
        ("riparazione: accoglimenti 2024", rs.loc[2024, "riparazione: accoglimenti"]),
        ("custodie in carcere 2024 finite con sospensione condizionale, % (procedimenti definiti)", R["esiti"].con_sospensione_pct.item()),
        ("custodie in carcere 2024 finite con assoluzione o altra sentenza non di condanna, %", R["esiti"].assoluzione_o_altro_pct.item()),
        ("costo giornaliero per detenuto 2025, euro (rendiconto / presenza media)", c25.costo_giornaliero_eur),
        ("tetto del costo giornaliero per persona in carico agli UEPE 2025, euro (programma intero / persone in carico)",
         round(com25.impegni_mln * 1e6 / in_carico / 365, 1)),
    ]
    sint = pd.DataFrame(sint, columns=["indicatore", "valore"])
    salva(sint, "07d_indicatori_equita", "Elaborazione GovernAI sulle serie 07d_* (DAP, DGMC, Relazione L. 47/2015, OpenBDAP, Eurostat)",
          "vedi _registro_07d.csv", "sintesi; il costo UEPE è un tetto perché il programma include i servizi minorili", AREA)
    log(sint.to_string(index=False))
    log(S.to_string(index=False))
    log(R["serie"].pivot(index="indicatore", columns="anno", values="valore").to_string())
    log(B["cap"][B["cap"].capitolo == "1312"][["anno", "stanziamento", "impegni", "pagato_competenza"]].to_string(index=False))
    log("Fatto.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
