"""Area 10e (Fisco): dati per l'osservatorio della tassazione del lavoro e delle famiglie.

Scarica dalle fonti ufficiali le regole che servono al calcolatore analisi/chi_paga/osservatorio.py, per i 21 capoluoghi
di regione e province autonome:

1. Addizionale regionale e comunale all'IRPEF 2026 (MEF, Dipartimento delle finanze, elenchi generali delle delibere,
   CSV). La lettura riusa le funzioni dello script 10b; qui le regole sono scritte in una forma che il calcolatore può
   applicare a qualsiasi reddito («regimi» per fascia di reddito, con scaglioni e detrazioni). Le regole regionali
   speciali (Valle d'Aosta, Friuli-Venezia Giulia, Umbria, Lazio, Trento, Bolzano) sono le stesse TRASCRITTE in 10b dal
   campo «DISPOSIZIONE» del CSV MEF: lo script controlla che diano gli stessi euro di 10b su una griglia di redditi.
   Contribuente senza figli a carico: le detrazioni regionali per i figli (dove esistono) non sono considerate.
2. IRAP: aliquota ordinaria 2026 di ogni Regione (MEF-DF, banca dati «aliquote IRAP applicabili», servizio JSON).
3. IMU 2026 (o 2025 se il prospetto 2026 non c'è) dei capoluoghi: aliquota dell'abitazione principale di lusso
   (A/1, A/8, A/9) e degli «altri fabbricati» (MEF-DF, prospetti delle aliquote, sezione delibere). Trento, Bolzano e
   Trieste applicano IMIS, IMI e ILIA (tributi delle autonomie speciali), non l'IMU: restano vuoti.
4. Imposta provinciale sulle assicurazioni RC auto: aliquota di ogni Provincia e Città metropolitana (MEF-DF, elenco
   generale delle delibere RC auto, CSV). Non ci sono Trento, Bolzano e le province del Friuli-Venezia Giulia, che hanno
   regole proprie. L'IPT non è calcolata: il MEF pubblica l'elenco delle delibere, non le tariffe.
   Premio medio RC auto per provincia: IVASS, indagine IPER (ultima comunicazione statistica trovata, XLSX).
7. Costo del servizio rifiuti per abitante nei capoluoghi (ISPRA, Catasto rifiuti, CSV): è il costo che la TARI deve
   coprire, usato come stima della TARI delle famiglie.
5. Assegno unico universale 2026: importi mensili per fascia ISEE (INPS, circolare n. 7 del 30/1/2026, allegato 1, PDF).
8. OCSE Taxing Wages: imposte, contributi, prestazioni e reddito netto di famiglie tipo in Italia, Francia, Germania e
   Spagna (dataflow DF_TW_COMP via SDMX).

Esecuzione: python 10e_fisco_lavoro_famiglie.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive dati/serie/10e_*.csv, registrati in _registro_10e.csv. I file grezzi vanno in dati/raw/10e_* (non nel repository).
"""
from __future__ import annotations

import importlib.util
import io
import json
import re
import sys
from pathlib import Path

import pandas as pd
import pypdf
import requests

from fonti import RAW, salva

AREA = "10e"
QUI = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fisco10b", QUI / "10b_fisco_territori.py")
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)  # funzioni di lettura delle addizionali (MEF-DF) già usate dallo script 10b

H = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"}
DF = "https://www1.finanze.gov.it/finanze2/dipartimentopolitichefiscali/fiscalitalocale"
URL_IRAP_PUB = DF + "/aliquoteirap/server_processing.php?anno={anno}&reg={reg}"
URL_IRAP_ALI = DF + "/aliquoteirap/server_dett_aliquote.php?id={id}&anno={anno}"
URL_IRAP_PAG = "https://www.finanze.gov.it/it/fiscalita/fiscalita-regionale-e-locale/IRAP/aliquoteapplicabili/"
URL_RCA = "https://www.finanze.gov.it/system/modules/it.gov.sogei.tributi.formatters/formatters/exportxls-v2.jsp?&t=Tributi"
URL_RCA_PAG = ("https://www.finanze.gov.it/it/fiscalita/fiscalita-regionale-e-locale/imposta-rc-auto/"
               "delibere-aliquote-ricerca/elenchi-generali-aggiornati-in-tempo-reale/")
URL_AUU = ("https://www.inps.it/content/dam/inps-site/it/scorporati/circolari-e-messaggi/2026/01/Circolare_15152/Allegati/"
           "16549_Circolare-numero-7-del-30-01-2026_Allegato-n-1.pdf")
URL_AUU_PAG = ("https://www.inps.it/it/it/inps-comunica/atti/circolari-messaggi-e-normativa/"
               "dettaglio.circolari-e-messaggi.2026.01.circolare-numero-7-del-30-01-2026_15152.html")
URL_OCSE = ("https://sdmx.oecd.org/public/rest/data/OECD.CTP.TPS,DSD_TAX_WAGES_COMP@DF_TW_COMP,2.1/"
            "ITA+FRA+DEU+ESP.........?startPeriod={da}&format=csvfilewithlabels")

# Capoluogo: (regione come nei CSV MEF delle addizionali, codice IRAP MEF della regione, provincia nel CSV RC auto)
CAPOLUOGHI = {
    "TORINO": ("PIEMONTE", "13", "TORINO"), "AOSTA": ("VALLE D'AOSTA", "20", "AOSTA"),
    "MILANO": ("LOMBARDIA", "10", "MILANO"), "TRENTO": ("TRENTO", "18", "TRENTO"),
    "BOLZANO": ("BOLZANO", "03", "BOLZANO"), "VENEZIA": ("VENETO", "21", "VENEZIA"),
    "TRIESTE": ("FRIULI VENEZIA GIULIA", "07", "TRIESTE"), "GENOVA": ("LIGURIA", "09", "GENOVA"),
    "BOLOGNA": ("EMILIA ROMAGNA", "06", "BOLOGNA"), "FIRENZE": ("TOSCANA", "17", "FIRENZE"),
    "PERUGIA": ("UMBRIA", "19", "PERUGIA"), "ANCONA": ("MARCHE", "11", "ANCONA"),
    "ROMA": ("LAZIO", "08", "ROMA"), "L'AQUILA": ("ABRUZZO", "01", "L'AQUILA"),
    "CAMPOBASSO": ("MOLISE", "12", "CAMPOBASSO"), "NAPOLI": ("CAMPANIA", "05", "NAPOLI"),
    "BARI": ("PUGLIA", "14", "BARI"), "POTENZA": ("BASILICATA", "02", "POTENZA"),
    "CATANZARO": ("CALABRIA", "04", "CATANZARO"), "PALERMO": ("SICILIA", "16", "PALERMO"),
    "CAGLIARI": ("SARDEGNA", "15", "CAGLIARI"),
}
INF = 1e12


def scarica(url: str, nome: str, giorni: int = 7) -> bytes:
    """Come 10b.scarica, con prefisso 10e_ e controllo che non arrivi una pagina HTML al posto di un PDF o CSV."""
    import time
    dest = RAW / f"10e_{nome}"
    RAW.mkdir(parents=True, exist_ok=True)
    if dest.exists() and time.time() - dest.stat().st_mtime < giorni * 86400:
        return dest.read_bytes()
    try:
        r = requests.get(url, headers=H, timeout=300)
        r.raise_for_status()
        if not nome.endswith((".htm", ".json")) and r.content.lstrip()[:15].lower().startswith((b"<!doctype", b"<html")):
            raise requests.RequestException(f"{url}: pagina HTML invece del file")
        dest.write_bytes(r.content)
        return r.content
    except requests.RequestException as e:
        if dest.exists():
            print(f"attenzione: {nome} non riscaricato ({e.__class__.__name__}), uso la copia locale")
            return dest.read_bytes()
        raise


# ------------------------------------------------------------------ 1. addizionali come «regimi»
def _sc(scaglioni) -> list:
    return [[float(da), float(min(a, INF)), float(al)] for da, a, al in scaglioni]


def regimi_regione(reg: str, regole: dict) -> list[dict]:
    """Lista di regimi: il primo con reddito <= `fino` si applica. imposta = scaglioni - detrazione - detrazione lineare."""
    U = [[0, 15000, 1.73], [15000, 28000, 3.02], [28000, 50000, 3.12], [50000, INF, 3.33]]  # Umbria, CSV 2026
    L = [[0, 15000, 1.73], [15000, INF, 3.33]]                                           # Lazio, CSV 2026
    B = [[0, 50000, 1.23], [50000, INF, 1.73]]                                           # Trento e Bolzano
    lin = {"da": 50000, "ampiezza": 25000, "max": 125}
    speciali = {
        "VALLE D'AOSTA": [{"fino": 15000, "scaglioni": []}, {"fino": None, "scaglioni": [[0, INF, 1.23]]}],
        "FRIULI VENEZIA GIULIA": [{"fino": 15000, "scaglioni": [[0, INF, 0.70]]}, {"fino": None, "scaglioni": [[0, INF, 1.23]]}],
        "UMBRIA": [{"fino": 28000, "scaglioni": [[0, INF, 1.23]]}, {"fino": 50000, "scaglioni": U, "detrazione": 150},
                   {"fino": None, "scaglioni": U}],
        "LAZIO": [{"fino": 28000, "scaglioni": [[0, INF, 1.73]]}, {"fino": 30000, "scaglioni": L, "detrazione": 60},
                  {"fino": None, "scaglioni": L}],
        "TRENTO": [{"fino": 30000, "scaglioni": []}, {"fino": None, "scaglioni": B}],
        "BOLZANO": [{"fino": 50000, "scaglioni": B, "detrazione": 430.5},
                    {"fino": 90000, "scaglioni": B, "detrazione": 430.5, "lineare": lin},
                    {"fino": None, "scaglioni": B, "lineare": lin}],
    }
    if reg in speciali:
        return speciali[reg]
    return [{"fino": None, "scaglioni": _sc(regole[reg]["scaglioni"])}]


def applica_regimi(y: float, regimi: list[dict]) -> float:
    """Stessa funzione del calcolatore (analisi/chi_paga/calcola.py, addizionale_da_regimi)."""
    for r in regimi:
        if r.get("fino") is None or y <= r["fino"]:
            t = sum(max(0.0, min(y, a) - da) * al / 100 for da, a, al in r["scaglioni"] if y > da)
            d = r.get("detrazione", 0.0)
            li = r.get("lineare")
            if li and y > li["da"]:
                d += min(li["max"], li["max"] * (y - li["da"]) / li["ampiezza"])
            return max(0.0, t - d)
    return 0.0


def addizionali() -> pd.DataFrame:
    regole = F.regole_regionali(2026)
    com = F.leggi_comunali()
    righe = []
    for citta, (reg, _, _) in CAPOLUOGHI.items():
        rr = regimi_regione(reg, regole)
        for y in range(0, 300_001, 250):  # le regole trascritte devono dare gli stessi euro di 10b
            a, b = applica_regimi(y, rr), F.add_regionale(reg, y, regole)
            assert abs(a - b) < 0.01, (citta, y, a, b)
        r = com[com.COMUNE.str.upper() == citta]
        if len(r) != 1:
            raise RuntimeError(f"addizionale comunale di {citta}: {len(r)} righe nel CSV MEF")
        r = r.iloc[0]
        rc = F.regole_comune(r)
        if not rc["ok"]:
            raise RuntimeError(f"addizionale comunale di {citta} non interpretabile")
        regimi_c = [{"fino": rc["soglia"], "scaglioni": []}] if rc["soglia"] > 0 else []
        regimi_c.append({"fino": None, "scaglioni": _sc(rc["scaglioni"])})
        for y in range(0, 300_001, 250):
            a, b = applica_regimi(y, regimi_c), F.add_comunale(rc, y)
            assert abs(a - b) < 0.01, (citta, y, a, b)
        righe.append({"citta": citta, "codice_catastale": r.CODICE_CATASTALE, "provincia": r.PR, "regione": reg,
                      "anno_regole_regione": 2026, "anno_regole_comune": int(r.anno_regole),
                      "regola_regione": "speciale (trascritta dal campo DISPOSIZIONE)" if reg in F.REGOLE_SPECIALI else "scaglioni o aliquota unica del CSV",
                      "regimi_regione": json.dumps(rr), "comune_tipo": rc["tipo"], "comune_soglia_esenzione": rc["soglia"],
                      "comune_aliquota_massima_pct": rc["max"], "regimi_comune": json.dumps(regimi_c),
                      "add_reg_30000": round(applica_regimi(30000, rr), 2), "add_com_30000": round(applica_regimi(30000, regimi_c), 2),
                      "chi_decide": "Regione (addizionale regionale, d.lgs. 446/1997 art. 50; d.lgs. 68/2011 art. 6) e Consiglio comunale (d.lgs. 360/1998 art. 1)"})
    return pd.DataFrame(righe)


# ------------------------------------------------------------------ 2. IRAP
def irap() -> pd.DataFrame:
    righe = []
    for citta, (reg, cod, _) in CAPOLUOGHI.items():
        pubs = json.loads(scarica(URL_IRAP_PUB.format(anno=2026, reg=cod), f"irap_pub_{cod}.json"))["data"]
        if not pubs:
            raise RuntimeError(f"IRAP {reg}: nessuna pubblicazione 2026")
        idp = max(int(p["ID_IRAP"]) for p in pubs)  # vale l'ultima pubblicazione dell'anno
        ali = json.loads(scarica(URL_IRAP_ALI.format(id=idp, anno=2026), f"irap_ali_{cod}.json"))["data"]
        # il codice 001 è l'aliquota generale (ordinaria, o «ridotta» per la generalità dei soggetti come a Trento)
        o = [a for a in ali if a["CODICE_ALI"] == "001"
             and not re.search(r"banch|assicura|concession|amministrazion|gioco", a["REGIME_ALI"], re.I)]
        if not o:
            raise RuntimeError(f"IRAP {reg}: aliquota ordinaria non trovata")
        righe.append({"regione": reg, "codice_regione_mef": cod, "anno": 2026, "id_pubblicazione": idp,
                      "aliquota_ordinaria_pct": float(o[0]["VALORE_ALI"]), "norma": o[0]["NORMA_ALI"].strip(),
                      "descrizione": o[0]["REGIME_ALI"].strip()[:160],
                      "chi_decide": "Regione (d.lgs. 446/1997 art. 16, c. 3: maggiorazione o riduzione fino a 0,92 punti)"})
    return pd.DataFrame(righe).drop_duplicates("regione")


# ------------------------------------------------------------------ 3. IMU
def imu_capoluogo(cc: str) -> dict:
    for anno in (2026, 2025):
        try:
            html = scarica(F.URL_IMU_RIC.format(anno=anno, cc=cc), f"imu_{cc}_{anno}.htm").decode("latin-1")
            m = re.search(r"download_lib\.php\?key=[^\"']*DIMUNIC[^\"']*\.pdf", html)
            if not m:
                continue
            pdf = scarica(f"{DF}/nuova_imu/" + m.group(0).replace("&amp;", "&"), f"imu_{cc}_{anno}.pdf")
            t = re.sub(r"\s+", " ", " ".join(p.extract_text() or "" for p in pypdf.PdfReader(io.BytesIO(pdf)).pages))
            ap = re.search(r"Abitazione principale di categoria catastale A/1, A/8 e A/9 e relative pertinenze (\d+(?:,\d+)?)%", t)
            af = re.search(r"Altri fabbricati \(fabbricati diversi dall'abitazione principale e dai fabbricati "
                           r"appartenenti al gruppo catastale D\) (\d+(?:,\d+)?)%", t)
            idp = re.search(r"ID Prospetto (\d+)", t)
            if ap and af:
                return {"anno_prospetto": anno, "id_prospetto": idp.group(1) if idp else "",
                        "abitazione_principale_lusso_pct": float(ap.group(1).replace(",", ".")),
                        "altri_fabbricati_pct": float(af.group(1).replace(",", ".")),
                        "url": F.URL_IMU_RIC.format(anno=anno, cc=cc)}
        except (requests.RequestException, pypdf.errors.PdfReadError) as e:
            print(f"attenzione: prospetto IMU {cc} {anno} non letto ({e.__class__.__name__})")
    return {}


def imu(add: pd.DataFrame) -> pd.DataFrame:
    righe = []
    for r in add.itertuples():
        if r.citta in ("TRENTO", "BOLZANO", "TRIESTE"):
            righe.append({"citta": r.citta, "codice_catastale": r.codice_catastale, "nota":
                          "IMIS (Trento), IMI (Bolzano) e ILIA (Friuli-Venezia Giulia, L.R. 17/2022) al posto dell'IMU: "
                          "aliquote non lette", "url": ""})
            continue
        x = imu_capoluogo(r.codice_catastale)
        righe.append({"citta": r.citta, "codice_catastale": r.codice_catastale, **x,
                      "nota": "" if x else "prospetto non trovato o non leggibile"})
    d = pd.DataFrame(righe)
    d["chi_decide"] = "Consiglio comunale (L. 160/2019, art. 1, c. 748-754; prospetto obbligatorio, c. 757)"
    d["detrazione_abitazione_principale_euro"] = 200  # L. 160/2019, art. 1, c. 749
    return d


# ------------------------------------------------------------------ 4. RC auto
def rcauto() -> pd.DataFrame:
    raw = scarica(URL_RCA, "rcauto.csv", giorni=1)
    d = pd.read_csv(io.BytesIO(raw), sep=";", dtype=str, encoding="cp1252")
    d.columns = [c.strip() for c in d.columns]
    d = d.rename(columns={"Provincia": "provincia", "Delibera": "delibera", "Data pubblicazione": "data_pubblicazione",
                          "Variazione aliquota": "variazione_punti", "Aliquota applicabile": "aliquota_pct"})
    d["aliquota_pct"] = pd.to_numeric(d["aliquota_pct"].str.replace(",", "."), errors="coerce")
    d["variazione_punti"] = pd.to_numeric(d["variazione_punti"].str.replace(",", "."), errors="coerce")
    d = d[["provincia", "aliquota_pct", "variazione_punti", "delibera", "data_pubblicazione"]]
    d["chi_decide"] = "Provincia o Città metropolitana (d.lgs. 446/1997 art. 60; d.lgs. 68/2011 art. 17: 12,5% ± 3,5 punti)"
    if d.aliquota_pct.isna().any() or not d.aliquota_pct.between(9, 16).all():
        raise RuntimeError("RC auto: aliquote fuori dal campo 9-16% previsto dalla legge")
    return d.sort_values("provincia")


URL_IVASS = "https://www.ivass.it/pubblicazioni-e-statistiche/statistiche/comunicazioni-statistiche/{anno}/cs-n-{n}-{anno}/"


def premio_rcauto() -> pd.DataFrame:
    """IVASS, IPER: prezzo medio effettivo della RC auto per provincia (autovetture), ultima comunicazione IPER trovata.
    Le comunicazioni statistiche sono numerate n. 1, 2, ... ogni anno: si cerca dall'ultima la prima con «IPER»."""
    from datetime import date
    for anno in (date.today().year, date.today().year - 1):
        for n in range(20, 0, -1):
            pag = URL_IVASS.format(anno=anno, n=n)
            try:
                r = requests.get(pag + "index.html", headers=H, timeout=60)
            except requests.RequestException:
                continue
            if r.status_code != 200 or "IPER" not in r.text:
                continue
            m = re.search(r'href="([^"]*tavole[^"]*\.xlsx)', r.text)
            if not m:
                continue
            xurl = m.group(1) if m.group(1).startswith("http") else requests.compat.urljoin(pag, m.group(1))
            x = pd.read_excel(io.BytesIO(scarica(xurl, f"iper_{anno}_{n}.xlsx", giorni=30)), sheet_name=None, header=None)
            foglio = next(k for k, v in x.items() if "provincia" in str(v.iloc[0, 0]).lower() and "premio" in str(v.iloc[0, 0]).lower())
            t = x[foglio]
            t.columns = [str(c).split("\n")[0].strip() for c in t.iloc[2]]
            t = t.iloc[3:]
            t = t[t["Rilevazione"].astype(str).str.strip() == "Autovetture"]
            out = pd.DataFrame({"provincia": t["Provincia"].astype(str).str.strip().str.upper(),
                                "periodo": t["Periodo"].astype(str).str.replace("\n", " "),
                                "premio_medio_euro": pd.to_numeric(t["Media"], errors="coerce"),
                                "premio_mediano_euro": pd.to_numeric(t[[c for c in t.columns if c.startswith("50")][0]], errors="coerce")})
            out["provincia"] = out["provincia"].replace({"VALLE D'AOSTA": "AOSTA"})
            out["comunicazione"] = f"IVASS, comunicazione statistica n. {n}/{anno} (IPER)"
            out.attrs["url"] = xurl
            if len(out) < 100:
                raise RuntimeError(f"IVASS IPER: solo {len(out)} province")
            return out
    raise RuntimeError("IVASS: nessuna comunicazione IPER trovata")


URL_ISPRA = ("https://www.catasto-rifiuti.isprambiente.it/costi/getCostiComunaleproc.csv.php?costicomuneproc&aa={anno}"
             "&regid=1&regid2=Italia&reg1=Italia&p=1")


def costo_rifiuti() -> pd.DataFrame:
    """ISPRA, Catasto rifiuti: costo totale del servizio rifiuti per abitante (CTOTab, euro/abitante/anno) nei capoluoghi.
    La TARI deve coprire per intero questo costo (L. 147/2013, art. 1, c. 654): è il miglior dato ufficiale per Comune,
    ma non è la bolletta di una famiglia, che dipende da metri quadrati e componenti e include le utenze non domestiche."""
    from datetime import date
    for anno in range(date.today().year - 1, date.today().year - 5, -1):
        url = URL_ISPRA.format(anno=anno)
        try:
            raw = scarica(url, f"ispra_costi_{anno}.csv", giorni=30)
        except requests.RequestException:
            continue
        righe = raw.decode("utf-8", errors="replace").splitlines()
        i = next((k for k, l in enumerate(righe) if l.strip().startswith("IstatComune")), None)
        if i is None:
            continue
        d = pd.read_csv(io.StringIO("\n".join(l.strip() for l in righe[i:])), sep=";", dtype=str, index_col=False)
        d.columns = [c.strip() for c in d.columns]
        d["comune"] = d["Comune o Aggregazione"].str.strip().str.upper()
        d = d[d.comune.isin(CAPOLUOGHI) & (d["Numero di comuni"].str.strip() == "1")]
        if len(d) < 15:
            continue
        num = lambda s: pd.to_numeric(s.str.strip().str.replace(".", "", regex=False).str.replace(",", ".", regex=False), errors="coerce")
        out = pd.DataFrame({"citta": d.comune, "anno": anno, "abitanti": num(d["Pop.(abitanti)"]),
                            "costo_rifiuti_per_abitante_euro": num(d["CTOTab"])})
        out["chi_decide"] = "Consiglio comunale (tariffe TARI, L. 147/2013 art. 1, c. 683), su piano economico validato secondo il metodo ARERA"
        out.attrs["url"] = url
        return out.sort_values("citta")
    raise RuntimeError("ISPRA: costi comunali non scaricati")


# ------------------------------------------------------------------ 5. Assegno unico
COLONNE_AUU = ["minorenne", "maggiorenne_18_20", "con_disabilita", "magg_non_autosufficiente", "magg_disabilita_grave",
               "magg_disabilita_media", "magg_figli_oltre_il_secondo", "magg_madre_under_21", "magg_secondo_percettore"]


def assegno_unico() -> pd.DataFrame:
    pdf = scarica(URL_AUU, "auu_2026_allegato1.pdf", giorni=30)
    t = "\n".join(p.extract_text() or "" for p in pypdf.PdfReader(io.BytesIO(pdf)).pages)
    num = r"(\d{1,3}(?:\.\d{3})*,\d{2})"
    val = r"\s+(\d+,\d|-)"
    righe = []
    for m in re.finditer(r"(fino\s+a|da\s+" + num + r"\s+a|oltre)\s+" + num + (val * 9), t):
        tipo = m.group(1).split()[0]
        da = F.num_it(m.group(2)) if tipo == "da" else (0.0 if tipo == "fino" else F.num_it(m.group(3)) + 0.01)
        a = F.num_it(m.group(3)) if tipo != "oltre" else None
        v = [0.0 if x == "-" else float(x.replace(",", ".")) for x in m.groups()[3:12]]
        righe.append({"isee_da": da, "isee_a": a, **dict(zip(COLONNE_AUU, v))})
    d = pd.DataFrame(righe).drop_duplicates(["isee_da", "isee_a"])
    # controlli sui valori di legge 2026 (circolare INPS 7/2026, punto 2): massimo, minimo e soglie
    prima, ultima = d.iloc[0], d.iloc[-1]
    assert prima.isee_a == 17468.51 and prima.minorenne == 203.8, prima
    assert ultima.isee_a is None or pd.isna(ultima.isee_a), ultima
    assert ultima.minorenne == 58.3 and ultima.isee_da == 46582.72, ultima
    assert len(d) > 200 and d.minorenne.is_monotonic_decreasing, len(d)
    d["unita"] = "euro al mese per figlio"
    return d


# ------------------------------------------------------------------ 6. OCSE Taxing Wages
MISURE_OCSE = {"GEBT": "lordo", "NIAT": "netto_dopo_imposte_e_prestazioni", "NPATR": "aliquota_netta_personale_pct",
               "AV_TW": "cuneo_fiscale_pct", "AV_ITR": "aliquota_media_imposta_reddito_pct",
               "AV_R_EMPEE_SSC": "aliquota_contributi_lavoratore_pct", "GLCBT": "costo_del_lavoro"}


def ocse() -> pd.DataFrame:
    url = URL_OCSE.format(da=2015)
    r = requests.get(url, headers=H, timeout=300)
    r.raise_for_status()
    d = pd.read_csv(io.StringIO(r.text))
    d = d[d.MEASURE.isin(MISURE_OCSE)]
    d = d[(d.UNIT_MEASURE == "XDC") | d.MEASURE.isin(["NPATR", "AV_TW", "AV_ITR", "AV_R_EMPEE_SSC"])]
    d = d[~((d.UNIT_MEASURE != "XDC") & d.MEASURE.isin(["GEBT", "NIAT", "GLCBT"]))]
    d["misura"] = d.MEASURE.map(MISURE_OCSE)
    w = d.pivot_table(index=["REF_AREA", "HOUSEHOLD_TYPE", "INCOME_PRINCIPAL", "INCOME_SPOUSE", "TIME_PERIOD"],
                      columns="misura", values="OBS_VALUE", aggfunc="first").reset_index()
    w = w.rename(columns={"REF_AREA": "paese", "HOUSEHOLD_TYPE": "famiglia", "INCOME_PRINCIPAL": "salario_principale",
                          "INCOME_SPOUSE": "salario_coniuge", "TIME_PERIOD": "anno"})
    w.columns.name = None
    w.attrs["url"] = url
    return w.sort_values(["famiglia", "salario_principale", "salario_coniuge", "paese", "anno"])


# ------------------------------------------------------------------ main
def main() -> int:
    add = addizionali()
    salva(add, "10e_addizionali_capoluoghi", "MEF-DF, addizionale regionale (elenco generale 2026) e comunale (elenchi 2026 e 2025)",
          F.URL_ADD_COM.format(anno=2026), "regole applicabili a qualunque reddito; controllate euro per euro con lo script 10b; "
          "contribuente senza figli a carico", area=AREA)
    salva(irap(), "10e_irap_regioni_2026", "MEF-DF, banca dati delle aliquote IRAP applicabili 2026", URL_IRAP_PAG,
          "aliquota ordinaria dell'ultima pubblicazione 2026 di ogni Regione", area=AREA)
    salva(imu(add), "10e_imu_capoluoghi", "MEF-DF, prospetti delle aliquote IMU dei Comuni (L. 160/2019, c. 757)",
          F.URL_IMU_RIC.format(anno=2026, cc="H501"), "abitazione principale di lusso e altri fabbricati", area=AREA)
    salva(rcauto(), "10e_rcauto_province", "MEF-DF, elenco generale delle delibere sull'imposta RC auto", URL_RCA_PAG,
          "aliquota applicabile per Provincia e Città metropolitana", area=AREA)
    pr = premio_rcauto()
    salva(pr, "10e_premio_rcauto_province", pr["comunicazione"].iloc[0] + ", tavola «Premio per provincia», autovetture",
          pr.attrs["url"], "prezzo medio effettivamente pagato; IVASS è l'autorità indipendente di vigilanza sulle assicurazioni", area=AREA)
    cr = costo_rifiuti()
    salva(cr, "10e_costo_rifiuti_capoluoghi", f"ISPRA, Catasto rifiuti, costi comunali pro capite {cr.anno.iloc[0]}", cr.attrs["url"],
          "costo totale del servizio (CTOTab) che la TARI deve coprire; non è la bolletta della singola famiglia", area=AREA)
    salva(assegno_unico(), "10e_assegno_unico_2026", "INPS, circolare n. 7 del 30/1/2026, allegato 1", URL_AUU,
          "importi mensili per fascia ISEE, letti dal PDF; pagina della circolare: " + URL_AUU_PAG, area=AREA)
    oc = ocse()
    salva(oc, "10e_ocse_taxing_wages", "OCSE, Taxing Wages, DF_TW_COMP (comparative country indicators)", oc.attrs["url"],
          "valori in moneta nazionale e percentuali del salario lordo; AW = salario medio", area=AREA)
    print(f"10e: {len(add)} capoluoghi, OCSE {len(oc)} righe")
    return 0


if __name__ == "__main__":
    sys.exit(main())
