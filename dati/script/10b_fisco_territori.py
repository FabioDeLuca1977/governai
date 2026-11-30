"""Area 10b (fisco): equità territoriale del fisco. Quanto paga lo stesso reddito, e la stessa casa, a seconda di dove abiti.

Che cosa misura:
1. Addizionali IRPEF. Regole 2026 di ogni Regione e Provincia autonoma (MEF, Dipartimento delle finanze, elenco
   generale delle delibere sull'addizionale regionale, CSV) e di ogni Comune (elenco generale dell'addizionale
   comunale, CSV 2026, con le aliquote 2025 per i Comuni che a fine novembre 2026 non risultano ancora deliberati:
   è la regola che il MEF applica dopo il 20 dicembre). Per ogni Comune si calcola quanto pagano di addizionali
   un reddito imponibile di 10.000, 15.000, 27.243 (lavoro dipendente con RAL 30.000 meno i contributi INPS del
   9,19%), 50.000 e 100.000 euro. Le medie sono pesate con il numero di contribuenti del Comune (MEF, open data
   IRPEF su base comunale, anno d'imposta 2024).
   Semplificazioni: contribuente senza familiari a carico e senza disabilità (si ignorano le detrazioni regionali
   per figli e le esenzioni comunali riservate a pensionati o a singole categorie, FLAG 5 e 6 del MEF); la soglia di
   esenzione comunale è una soglia, non una franchigia (sopra la soglia si paga su tutto il reddito, art. 1, c. 3-bis,
   d.lgs. 360/1998); le aliquote a scaglioni si applicano per scaglione. Le regole speciali di Valle d'Aosta, Umbria,
   Friuli-Venezia Giulia, Lazio, Trento e Bolzano sono TRASCRITTE dal campo «DISPOSIZIONE» del CSV regionale 2026
   (vedi REGOLE_SPECIALI). I casi comunali che il MEF classifica «specifici» (FLAG 0) sono letti dal testo delle fasce;
   quelli non interpretabili restano vuoti.
2. Gettito effettivo delle addizionali e dell'IRPEF per regione (open data IRPEF comunale 2024): importi dovuti,
   per contribuente, e aliquota media effettiva (addizionale / reddito imponibile ai fini delle addizionali).
3. Catasto e mercato. Rapporto tra valore di mercato stimato (VSM) e valore imponibile IMU (VIP = rendita x 1,05 x 160)
   per regione di residenza del proprietario, 2014 e 2023 (MEF-DF e Agenzia delle entrate-OMI, «Gli immobili in Italia
   2026», tabelle 3.7 e 3.7A). Le tabelle sono testo nel PDF ma sono TRASCRITTE qui sotto (TAB_3_7A) per stabilità.
   Il volume non dà il rapporto per provincia, per zona urbana o per epoca di costruzione: vedi la nota di ricerca.
4. IMU: gettito per tipo di immobile 2015-2024 (tab. 4.4), gettito e spazio fiscale residuo per regione (tab. 5.11),
   aliquote degli «altri fabbricati» nei Comuni per regione (tab. 5.4), indice di compliance IMU per regione
   (tabella della fig. 4.16), tutto TRASCRITTO dallo stesso volume; tax gap IMU 2018-2023 (MEF, Relazione evasione
   2026, tab. III.1.9.2, trascritta).
5. Aliquote IMU 2025/2026 degli «altri fabbricati» in 18 grandi città, lette dai prospetti ufficiali pubblicati dal MEF
   (con valori trascritti di riserva se il sito non risponde).
6. Una famiglia di riferimento in 18 città: lavoro dipendente con RAL 30.000 e una seconda casa sfitta con valore di
   mercato di 150.000 euro. Addizionali 2026 + IMU, con base imponibile stimata dividendo il valore di mercato per il
   rapporto VSM/VIP della regione (approssimazione: il rapporto varia molto dentro la regione).
7. Economia non osservata per regione (MEF, Relazione evasione 2026, par. II.2.3, valori dal testo) come contesto.

Esecuzione: python 10b_fisco_territori.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
I file scaricati sono salvati in dati/raw/10b_* e riusati per 30 giorni.
Scrive dati/serie/10b_*.csv, registrati in _registro_10b.csv.
"""
from __future__ import annotations

import io
import re
import sys
import time
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import pypdf
import requests

from fonti import HEADERS, RAW, salva

AREA = "10b"
DF = "https://www1.finanze.gov.it/finanze2/dipartimentopolitichefiscali/fiscalitalocale"
URL_ADD_COM = DF + "/nuova_addcomirpef/download/download.php?anno={anno}"
URL_ADD_REG = DF + "/addregirpef/download/download.php?tipo=reg&anno={anno}"
URL_IRPEF_COM = ("https://www1.finanze.gov.it/finanze/analisi_stat/public/v_4_0_0/contenuti/"
                 "Redditi_e_principali_variabili_IRPEF_su_base_comunale_CSV_2024.zip")
URL_IMU_RIC = DF + "/nuova_imu/risultato.htm?anno={anno}&cc={cc}"
URL_GII = "https://www.agenziaentrate.gov.it/portale/gli-immobili-in-italia-2026"
URL_GII_C3 = ("https://www.agenziaentrate.gov.it/portale/documents/20143/10400870/Gli+immobili+in+Italia+2026_Capitolo+3.pdf/"
              "72522b5c-5d07-3cfd-1279-2c69496342b6")
URL_REL_EVA = "https://www.mef.gov.it/documenti-pubblicazioni/rapporti-relazioni/"

REDDITI = [10_000, 15_000, 27_243, 50_000, 100_000]  # 27.243 = RAL 30.000 - INPS 9,19%
RIF = 27_243
VSM_SECONDA_CASA = 150_000


# --- Download con cache -------------------------------------------------------

def scarica(url: str, nome: str, giorni: int = 30) -> bytes:
    dest = RAW / f"10b_{nome}"
    RAW.mkdir(parents=True, exist_ok=True)
    if dest.exists() and time.time() - dest.stat().st_mtime < giorni * 86400:
        return dest.read_bytes()
    try:
        r = requests.get(url, headers=HEADERS, timeout=180)
        r.raise_for_status()
        dest.write_bytes(r.content)
        return r.content
    except requests.RequestException as e:
        if dest.exists():
            print(f"attenzione: {nome} non riscaricato ({e.__class__.__name__}), uso la copia locale")
            return dest.read_bytes()
        raise


def num_it(s: str) -> float:
    """'28.000,01' -> 28000.01; '15000.00' -> 15000.0; ',8' -> 0.8."""
    s = s.strip().replace("€", "").replace(" ", "")
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d{1,3}(\.\d{3})+", s):
        s = s.replace(".", "")
    elif s.count(".") > 1:  # '15.000.00': l'ultimo punto separa i decimali
        testa, coda = s.rsplit(".", 1)
        s = testa.replace(".", "") + ("." + coda if len(coda) <= 2 else coda)
    return float(s)


def imposta_scaglioni(y: float, scaglioni: list[tuple[float, float, float]]) -> float:
    """scaglioni = [(da, a, aliquota %)], applicati per scaglione."""
    return sum(max(0.0, min(y, a) - da) * al / 100 for da, a, al in scaglioni if y > da)


# --- 1a. Addizionale regionale --------------------------------------------------

# Regole speciali 2026 TRASCRITTE dal campo DISPOSIZIONE del CSV MEF (anno 2026). Contribuente senza figli né disabilità.
def _vda(y):  # esenzione fino a 15.000 di reddito complessivo, poi 1,23% su tutto
    return 0.0 if y <= 15_000 else y * 0.0123


def _fvg(y):  # 0,70% fino a 15.000, oltre 1,23% sull'intero importo
    return y * (0.0070 if y <= 15_000 else 0.0123)


def _umbria(y):  # fino a 28.000 non si applicano le maggiorazioni (resta 1,23%); 150 euro di detrazione tra 28.001 e 50.000
    if y <= 28_000:
        return y * 0.0123
    t = imposta_scaglioni(y, [(0, 15_000, 1.73), (15_000, 28_000, 3.02), (28_000, 50_000, 3.12), (50_000, 1e12, 3.33)])
    return max(0.0, t - (150 if y <= 50_000 else 0))


def _lazio(y):  # fino a 28.000 aliquota 1,73% su tutto; 60 euro di detrazione tra 28.001 e 30.000
    if y <= 28_000:
        return y * 0.0173
    t = imposta_scaglioni(y, [(0, 15_000, 1.73), (15_000, 1e12, 3.33)])
    return max(0.0, t - (60 if y <= 30_000 else 0))


def _trento(y):  # deduzione di 30.000 per redditi fino a 30.000 (quindi zero); 1,23% fino a 50.000, 1,73% oltre
    if y <= 30_000:
        return 0.0
    return imposta_scaglioni(y, [(0, 50_000, 1.23), (50_000, 1e12, 1.73)])


def _bolzano(y):  # detrazione 430,50 fino a 90.000; oltre 50.000 detrazione aggiuntiva fino a 125
    t = imposta_scaglioni(y, [(0, 50_000, 1.23), (50_000, 1e12, 1.73)])
    d = (430.5 if y <= 90_000 else 0) + (min(125.0, 125 * (y - 50_000) / 25_000) if y > 50_000 else 0)
    return max(0.0, t - d)


REGOLE_SPECIALI = {"VALLE D'AOSTA": _vda, "FRIULI VENEZIA GIULIA": _fvg, "UMBRIA": _umbria, "LAZIO": _lazio,
                   "TRENTO": _trento, "BOLZANO": _bolzano}
# Regioni con piano di rientro sanitario (Ministero della Salute): elenco DA VERIFICARE sul sito del Ministero.
PIANO_RIENTRO = {"ABRUZZO", "CALABRIA", "CAMPANIA", "LAZIO", "MOLISE", "PUGLIA", "SICILIA"}


def nome_regione(s: str) -> str:
    s = s.upper().replace("REGIONE ", "").replace("PROVINCIA AUTONOMA DI ", "").replace("-", " ")
    s = s.replace("TRENTINO ALTO ADIGE(P.A.BOLZANO)", "BOLZANO").replace("TRENTINO ALTO ADIGE(P.A.TRENTO)", "TRENTO")
    return {"EMILIA ROMAGNA": "EMILIA ROMAGNA", "VALLE D'AOSTA": "VALLE D'AOSTA"}.get(s.strip(), s.strip())


def regole_regionali(anno: int = 2026) -> dict:
    raw = scarica(URL_ADD_REG.format(anno=anno), f"addreg_{anno}.csv")
    d = pd.read_csv(io.BytesIO(raw), sep=";", dtype=str, encoding="latin-1")
    d.columns = [c.strip() for c in d.columns]
    d["reg"] = d["REGIONE"].map(nome_regione)
    d["NUMERO"] = d["NUMERO"].astype(int)
    d = d[d.NUMERO == d.groupby("reg").NUMERO.transform("max")]  # vale l'ultima pubblicazione (es. Puglia e Molise)
    regole = {}
    for reg, g in d.groupby("reg"):
        sc = []
        for _, r in g.iterrows():
            al = float(r["ALIQUOTA"])
            f = str(r["FASCIA"]).lower()
            n = [num_it(x) for x in re.findall(r"\d+(?:\.\d+)?", f)]
            if "unica" in f:
                sc = [(0, 1e12, al)]
            elif f.startswith("fino"):
                sc.append((0, n[0], al))
            elif "e fino" in f:
                sc.append((n[0], n[1], al))
            else:
                sc.append((n[0], 1e12, al))
        sc = sorted(sc)
        regole[reg] = {"scaglioni": sc, "num": int(g.NUMERO.iloc[0]), "note": str(g["NOTE"].iloc[0]).strip(),
                       "funzione": REGOLE_SPECIALI.get(reg)}
    return regole


def add_regionale(reg: str, y: float, regole: dict) -> float:
    r = regole[reg]
    return r["funzione"](y) if r["funzione"] else imposta_scaglioni(y, r["scaglioni"])


# --- 1b. Addizionale comunale -------------------------------------------------------

def leggi_comunali() -> pd.DataFrame:
    d26 = pd.read_csv(io.BytesIO(scarica(URL_ADD_COM.format(anno=2026), "addcom_2026.csv")), sep=";", dtype=str)
    d25 = pd.read_csv(io.BytesIO(scarica(URL_ADD_COM.format(anno=2025), "addcom_2025.csv")), sep=";", dtype=str)
    d26["anno_regole"] = 2026
    d25["anno_regole"] = 2025
    manca = d26.ALIQUOTA.eq("0*") & d26.CODICE_CATASTALE.isin(d25.loc[~d25.ALIQUOTA.eq("0*"), "CODICE_CATASTALE"])
    d = pd.concat([d26[~manca], d25[d25.CODICE_CATASTALE.isin(d26.loc[manca, "CODICE_CATASTALE"])]], ignore_index=True)
    return d


def regole_comune(r: pd.Series) -> dict:
    """Restituisce soglia di esenzione, scaglioni o aliquota unica; None se non interpretabile."""
    out = {"soglia": 0.0, "scaglioni": [], "max": np.nan, "tipo": "", "ok": True}
    if str(r.ALIQUOTA).strip() == "0*":
        out.update(tipo="non istituita", max=0.0)
        return out
    try:
        out["soglia"] = float(r.IMPORTO_ESENTE or 0)
    except ValueError:
        pass
    for i in range(1, 13):
        a, f = (r["ALIQUOTA"], r["FASCIA"]) if i == 1 else (r[f"ALIQUOTA_{i}"], r[f"FASCIA_{i}"])
        if pd.isna(a) or pd.isna(f):
            continue
        f = str(f)
        fl = f.lower()
        try:
            al = num_it(str(a))
        except ValueError:
            continue
        if fl.startswith("esenzione"):
            m = re.search(r"redditi(?: imponibili)? fino a (?:euro )?([\d\.,]+)", fl)
            if m and out["soglia"] == 0 and r.FLAG_NUOVA in ("0", "2", "4"):
                out["soglia"] = num_it(m.group(1).rstrip(".,"))
            continue
        if "unica" in fl:
            out["scaglioni"] = [(0, 1e12, al)]
            continue
        n = []
        for x in re.findall(r"\d[\d\.]*(?:,\d+)?", f.replace("€", " ")):
            try:
                n.append(num_it(x.rstrip(".,")))
            except ValueError:
                pass
        n = [x for x in n if x >= 100 or x == 0]  # scarta numeri spuri (es. riferimenti normativi brevi)
        if len(n) == 1 and ("oltre" in fl or re.search(r"\bda\b", fl)):  # «oltre 50.000» o «da 50.000,01»
            out["scaglioni"].append((n[0], 1e12, al))
        elif len(n) == 1:
            out["scaglioni"].append((0, n[0], al))
        elif len(n) >= 2:
            out["scaglioni"].append((n[0], n[1], al))
    sc = sorted({(round(da), a, al) for da, a, al in out["scaglioni"]})
    if not sc:
        out.update(ok=False, tipo="non interpretabile")
        return out
    out["scaglioni"] = sc
    out["max"] = max(al for *_, al in sc)
    piu = len({al for *_, al in sc}) > 1
    out["tipo"] = ("scaglioni" if piu else "aliquota unica") + (" con soglia di esenzione" if out["soglia"] > 0 else "")
    return out


def add_comunale(reg: dict, y: float) -> float:
    if not reg["ok"]:
        return np.nan
    if y <= reg["soglia"]:
        return 0.0
    return imposta_scaglioni(y, reg["scaglioni"])


# --- 2. Open data IRPEF comunale ---------------------------------------------------

def irpef_comunale() -> pd.DataFrame:
    z = zipfile.ZipFile(io.BytesIO(scarica(URL_IRPEF_COM, "irpef_comunale_2024.zip")))
    d = pd.read_csv(io.BytesIO(z.read(z.namelist()[0])), sep=";", dtype=str, encoding="latin-1")
    d = d[d.Regione != "Mancante/errata"].copy()
    for c in d.columns[7:]:
        d[c] = pd.to_numeric(d[c], errors="coerce")
    d["reg"] = d["Regione"].map(nome_regione)
    return d


# --- 3-4. Trascrizioni da «Gli immobili in Italia 2026» e Relazione evasione 2026 ------------

# Tab. 3.7A: regione di residenza del proprietario; VSM medio in migliaia di euro e rapporto VSM/VIP,
# abitazioni principali (AP) e diverse dall'abitazione principale (ALTRE), senza pertinenze. Anni 2014 e 2023.
TAB_3_7A = """regione;vsm_ap_2014;ratio_ap_2014;vsm_altre_2014;ratio_altre_2014;vsm_ap_2023;ratio_ap_2023;vsm_altre_2023;ratio_altre_2023
VALLE D'AOSTA;293;2.26;178;2.36;291;2.12;177;2.20
LOMBARDIA;177;2.09;146;2.19;203;2.24;160;2.29
LIGURIA;273;2.16;182;2.20;245;1.83;162;1.90
PIEMONTE;174;1.83;132;1.98;165;1.62;123;1.76
TRENTINO ALTO ADIGE;336;3.22;251;3.34;367;3.39;282;3.49
VENETO;193;2.17;148;2.22;176;1.90;134;1.96
FRIULI VENEZIA GIULIA;151;1.67;115;1.80;154;1.61;113;1.72
EMILIA ROMAGNA;194;1.96;152;2.03;196;1.88;146;1.93
TOSCANA;245;2.37;177;2.38;222;2.04;160;2.06
UMBRIA;151;1.88;103;1.90;130;1.53;90;1.56
MARCHE;172;2.35;117;2.35;161;2.07;109;2.05
LAZIO;268;2.02;172;2.06;239;1.73;156;1.78
ABRUZZO;148;1.84;95;1.82;135;1.60;85;1.63
MOLISE;112;1.53;62;1.65;108;1.36;57;1.44
CAMPANIA;206;2.29;138;2.32;201;2.18;133;2.22
PUGLIA;138;1.72;88;1.75;137;1.64;85;1.67
BASILICATA;105;1.89;54;1.93;102;1.68;53;1.71
CALABRIA;115;1.97;64;1.99;115;1.86;61;1.89
SICILIA;143;2.07;89;2.11;132;1.80;81;1.84
SARDEGNA;163;2.20;101;2.28;163;2.08;98;2.14
ITALIA;191;2.08;135;2.14;187;1.93;130;2.00"""

# Tab. 5.11 (gettito IMU effettivo e sforzo fiscale residuo per abitante, 2023) e tabella della fig. 4.16
# (indice di compliance IMU 2023, media regionale). Euro per abitante e percentuali.
TAB_IMU_REG = """regione;gettito_imu_per_abitante;spazio_residuo_per_abitante;spazio_residuo_pct_potenziale;compliance_imu_pct
ABRUZZO;276;21;7;82
BASILICATA;174;15;8;69
CALABRIA;171;7;4;63
CAMPANIA;194;9;4;66
EMILIA ROMAGNA;343;25;7;87
LAZIO;350;5;1;72
LIGURIA;518;37;7;88
LOMBARDIA;314;17;5;85
MARCHE;252;16;6;85
MOLISE;246;15;6;74
PIEMONTE;305;29;9;81
PUGLIA;235;11;4;75
SARDEGNA;228;39;15;70
SICILIA;196;7;3;68
TOSCANA;346;19;5;81
UMBRIA;262;9;3;76
VALLE D'AOSTA;631;211;25;89
VENETO;278;35;11;81
ITALIA;285;18;6;78"""

# Tab. 5.4: Comuni per aliquota IMU degli «altri fabbricati» (prospetti 2025).
TAB_5_4 = """regione;sotto_8_6;pari_8_6;tra_8_6_e_10_6;oltre_10_6_fino_11_4;totale
ABRUZZO;15;28;253;8;304
BASILICATA;19;34;72;3;128
CALABRIA;21;59;293;7;380
CAMPANIA;18;60;457;6;541
EMILIA ROMAGNA;3;1;321;5;330
LAZIO;2;18;339;11;370
LIGURIA;3;3;209;14;229
LOMBARDIA;63;90;1304;45;1502
MARCHE;1;5;215;4;225
MOLISE;3;27;103;1;134
PIEMONTE;56;93;1013;11;1173
PUGLIA;3;14;231;9;257
SARDEGNA;190;101;76;1;368
SICILIA;18;42;307;8;375
TOSCANA;5;5;246;17;273
UMBRIA;1;0;85;5;91
VALLE D'AOSTA;62;5;7;0;74
VENETO;33;48;470;9;560
ITALIA;516;633;6001;164;7314"""

# Tab. 4.4: prelievo sugli immobili, miliardi di euro (selezione di righe), e tax gap IMU (Relazione evasione 2026,
# tab. III.1.9.2, milioni di euro, esclusi Friuli-Venezia Giulia, Trento e Bolzano).
TAB_PRELIEVO = """voce;2015;2016;2017;2018;2019;2020;2021;2022;2023;2024
IRPEF sugli immobili (mld);5.5;5.53;5.25;5.22;4.94;4.4;4.44;4.6;4.91;5.01
Cedolare secca (mld);2.07;2.32;2.56;2.75;2.97;3.01;3.11;3.43;3.63;3.85
IMU totale (mld);21.1;20.3;20.3;20.3;20.4;21.0;21.1;21.2;21.1;20.98
IMU abitazione principale (mld);0.1;0.1;0.1;0.1;0.1;0.1;0.1;0.1;0.1;0.08
IMU altri immobili - quota Comuni (mld);17.1;16.6;16.6;16.5;16.5;17.3;17.2;17.2;17.1;16.97
IMU altri immobili - quota Stato (mld);3.9;3.7;3.7;3.8;3.8;3.7;3.8;4.0;3.9;3.93
TASI (mld);4.9;1.2;1.2;1.2;1.2;0;0;0;0;0
Successioni e donazioni (mld);0.67;0.72;0.79;0.79;0.77;0.42;0.82;1.04;0.98;1.01
Totale prelievo sugli immobili (mld);44.34;40.77;42.20;41.76;41.70;38.64;41.56;43.13;42.88;44.57
Tax gap IMU altri fabbricati (mln);;;;5377;5381;5110;4976;4925;4908;
Propensione al gap IMU (%);;;;22.8;22.8;22.2;21.4;20.9;20.8;"""

# Relazione evasione 2026, par. II.2.3: economia non osservata (NOE) in % del valore aggiunto, 2023 (valori dal testo).
TAB_NOE = """area;noe_pct_va;sottodichiarazione_pct_va;lavoro_irregolare_pct_va;quota_noe_nazionale_pct
Mezzogiorno;16.5;7.6;6.5;32.4
Centro;11.8;;4.0;22.2
Nord-est;9.3;;3.1;19.1
Nord-ovest;8.9;4.5;3.0;26.3
Calabria;19.0;7.5;8.3;3.1
Campania;;7.4;7.0;9.2
Sicilia;;7.4;6.4;7.4
Puglia;;8.3;6.3;6.6
Lombardia;;;2.8;16.5
Lazio;;;;11.3
PA Bolzano;7.4;2.9;2.9;
PA Trento;;3.5;;
Italia;11.3;;4.0;100"""

# Aliquota IMU «altri fabbricati» (ordinaria, immobile non locato), valori di riserva trascritti dai prospetti MEF
# 2025/2026 (Comune: (codice catastale, regione, aliquota %)).
CITTA = {"ROMA": ("H501", "LAZIO", 1.14), "MILANO": ("F205", "LOMBARDIA", 1.14), "NAPOLI": ("F839", "CAMPANIA", 1.06),
         "TORINO": ("L219", "PIEMONTE", 1.06), "PALERMO": ("G273", "SICILIA", 1.06), "GENOVA": ("D969", "LIGURIA", 1.06),
         "BOLOGNA": ("A944", "EMILIA ROMAGNA", 1.06), "FIRENZE": ("D612", "TOSCANA", 1.06),
         "BARI": ("A662", "PUGLIA", 1.06), "CATANIA": ("C351", "SICILIA", 1.06), "VENEZIA": ("L736", "VENETO", 1.10),
         "VERONA": ("L781", "VENETO", 1.14), "MESSINA": ("F158", "SICILIA", 1.06), "CAGLIARI": ("B354", "SARDEGNA", 1.06),
         "REGGIO CALABRIA": ("H224", "CALABRIA", 1.06), "CATANZARO": ("C352", "CALABRIA", 1.06),
         "LECCE": ("E506", "PUGLIA", 1.10), "FOGGIA": ("D643", "PUGLIA", 1.06)}


def tab(testo: str) -> pd.DataFrame:
    return pd.read_csv(io.StringIO(testo), sep=";")


def aliquota_imu(cc: str, riserva: float) -> tuple[float, str]:
    """Legge l'aliquota degli «altri fabbricati» dal prospetto IMU più recente (2026, altrimenti 2025)."""
    for anno in (2026, 2025):
        try:
            html = scarica(URL_IMU_RIC.format(anno=anno, cc=cc), f"imu_{cc}_{anno}.htm").decode("latin-1")
            m = re.search(r"download_lib\.php\?key=[^\"']*DIMUNIC[^\"']*\.pdf", html)
            if not m:
                continue
            pdf = scarica(f"{DF}/nuova_imu/" + m.group(0).replace("&amp;", "&"), f"imu_{cc}_{anno}.pdf")
            t = re.sub(r"\s+", " ", " ".join(p.extract_text() or "" for p in pypdf.PdfReader(io.BytesIO(pdf)).pages))
            a = re.search(r"Altri fabbricati \(fabbricati diversi dall'abitazione principale e dai fabbricati "
                          r"appartenenti al gruppo catastale D\) (\d+(?:,\d+)?)%", t)
            if a:
                return float(a.group(1).replace(",", ".")), f"prospetto {anno}"
        except (requests.RequestException, pypdf.errors.PdfReadError) as e:
            print(f"attenzione: prospetto IMU {cc} non letto ({e.__class__.__name__})")
    return riserva, "valore trascritto"


# --- Main ------------------------------------------------------------------------

def main() -> int:
    regole = regole_regionali()
    irp = irpef_comunale()
    contrib = irp.set_index("Codice catastale")["Numero contribuenti"]
    reg_com = irp.set_index("Codice catastale")["reg"]
    pr_reg = irp.groupby("Sigla Provincia")["reg"].first()

    # 1a. Regioni
    righe = []
    for reg, r in sorted(regole.items()):
        riga = {"regione": reg, "regola": "speciale (trascritta)" if r["funzione"] else
                "aliquota unica" if len(r["scaglioni"]) == 1 else "scaglioni",
                "aliquote_pct": " / ".join(f"{al:.2f}" for *_, al in r["scaglioni"]),
                "aliquota_massima_pct": max(al for *_, al in r["scaglioni"]),
                "piano_rientro_sanitario_da_verificare": reg in PIANO_RIENTRO,
                "commissario_o_maggiorazione": "art. 1, c. 174, L. 311/2004" in r["note"] or
                max(al for *_, al in r["scaglioni"]) > 3.33}
        for y in REDDITI:
            riga[f"euro_{y}"] = round(add_regionale(reg, y, regole), 0)
        riga[f"aliquota_media_{RIF}_pct"] = round(100 * riga[f"euro_{RIF}"] / RIF, 2)
        riga["aliquota_media_100000_pct"] = round(100 * riga["euro_100000"] / 100_000, 2)
        righe.append(riga)
    regdf = pd.DataFrame(righe)
    salva(regdf, "10b_addizionale_regionale_2026", "MEF-DF, addizionale regionale all'IRPEF, elenco generale 2026",
          URL_ADD_REG.format(anno=2026), "imposta per reddito imponibile; contribuente senza familiari a carico; "
          "regole speciali trascritte dal campo DISPOSIZIONE; piano di rientro da verificare", area=AREA)

    # 1b. Comuni
    com = leggi_comunali()
    com["reg"] = com.CODICE_CATASTALE.map(reg_com).fillna(com.PR.map(pr_reg))
    com["contribuenti"] = com.CODICE_CATASTALE.map(contrib).fillna(0)
    info = com.apply(regole_comune, axis=1)
    com["tipo"] = [i["tipo"] for i in info]
    com["aliquota_massima"] = [i["max"] for i in info]
    com["soglia_esenzione"] = [i["soglia"] for i in info]
    for y in REDDITI:
        com[f"com_{y}"] = [add_comunale(i, y) for i in info]
        com[f"reg_{y}"] = [add_regionale(r, y, regole) if r in regole else np.nan for r in com.reg]
        com[f"tot_{y}"] = com[f"com_{y}"] + com[f"reg_{y}"]
    out_com = com[["CODICE_CATASTALE", "COMUNE", "PR", "reg", "anno_regole", "FLAG_NUOVA", "tipo", "aliquota_massima",
                   "soglia_esenzione", "contribuenti"] + [f"{p}_{y}" for y in REDDITI for p in ("com", "reg", "tot")]]
    salva(out_com.round(2), "10b_addizionali_comuni_2026",
          "MEF-DF, addizionale comunale all'IRPEF, elenchi generali 2026 e 2025; addizionale regionale 2026; "
          "open data IRPEF comunale 2024 (contribuenti)", URL_ADD_COM.format(anno=2026),
          "regole 2026, o 2025 se il Comune non ha ancora deliberato; soglia di esenzione non franchigia; "
          "esenzioni per categorie specifiche ignorate", area=AREA)

    ok = com[com.tipo != "non interpretabile"]
    w = ok.contribuenti
    sint = [{"voce": "Comuni nel file", "valore": len(com)},
            {"voce": "Comuni non interpretabili (casi specifici)", "valore": int((com.tipo == "non interpretabile").sum())},
            {"voce": "Contribuenti coperti (milioni)", "valore": round(w.sum() / 1e6, 2)}]
    for t, g in ok.groupby("tipo"):
        sint.append({"voce": f"Comuni: {t}", "valore": len(g)})
        sint.append({"voce": f"Quota contribuenti: {t} (%)", "valore": round(100 * g.contribuenti.sum() / w.sum(), 1)})
    sint += [{"voce": "Comuni con aliquota massima pari a 0,8%", "valore": int((ok.aliquota_massima.round(3) == 0.8).sum())},
             {"voce": "Quota contribuenti in Comuni con aliquota massima 0,8% (%)",
              "valore": round(100 * w[ok.aliquota_massima.round(3) == 0.8].sum() / w.sum(), 1)},
             {"voce": "Comuni con aliquota sopra 0,8% (deroghe di legge)", "valore": int((ok.aliquota_massima > 0.8001).sum())},
             {"voce": "Comuni sopra 0,8%: elenco", "valore": ", ".join(
                 f"{c} {a:g}" for c, a in ok.loc[ok.aliquota_massima > 0.8001, ["COMUNE", "aliquota_massima"]]
                 .sort_values("aliquota_massima", ascending=False).itertuples(index=False))}]
    for y in REDDITI:
        sint.append({"voce": f"Addizionali totali, media pesata per contribuente, reddito {y} (euro)",
                     "valore": round(np.average(ok[f"tot_{y}"].fillna(0), weights=w), 0)})
        sint.append({"voce": f"Aliquota media effettiva addizionali, reddito {y} (%)",
                     "valore": round(100 * np.average(ok[f"tot_{y}"].fillna(0), weights=w) / y, 2)})
    sintdf = pd.DataFrame(sint)
    salva(sintdf, "10b_addizionali_sintesi", "Elaborazione GovernAI su MEF-DF (addizionali 2026, IRPEF comunale 2024)",
          URL_ADD_COM.format(anno=2026), "medie pesate con i contribuenti 2024", area=AREA)

    # Distribuzione dell'importo per il reddito di riferimento
    x = ok.dropna(subset=[f"tot_{RIF}"]).sort_values(f"tot_{RIF}")
    cw = x.contribuenti.cumsum() / x.contribuenti.sum()
    q = {p: x[f"tot_{RIF}"].values[np.searchsorted(cw.values, p)] for p in (0.05, 0.10, 0.25, 0.5, 0.75, 0.9, 0.95)}
    dist = [{"misura": f"percentile {int(p * 100)} (pesato contribuenti)", "euro": round(v, 0)} for p, v in q.items()]
    dist += [{"misura": "minimo tra i Comuni", "euro": round(x[f"tot_{RIF}"].min(), 0)},
             {"misura": "massimo tra i Comuni", "euro": round(x[f"tot_{RIF}"].max(), 0)},
             {"misura": "Comuni con il massimo", "euro": np.nan,
              "nota": ", ".join(x.nlargest(5, f"tot_{RIF}").COMUNE)}]
    for reg, g in x.groupby("reg"):
        dist.append({"misura": f"media pesata {reg}", "euro": round(np.average(g[f"tot_{RIF}"], weights=g.contribuenti.clip(lower=1)), 0),
                     "nota": f"min {g[f'tot_{RIF}'].min():.0f}, max {g[f'tot_{RIF}'].max():.0f}"})
    salva(pd.DataFrame(dist), "10b_addizionali_distribuzione_27243",
          "Elaborazione GovernAI su MEF-DF (addizionali 2026, IRPEF comunale 2024)", URL_ADD_COM.format(anno=2026),
          "lavoratore dipendente con RAL 30.000 (imponibile 27.243), senza familiari a carico", area=AREA)

    # Regressività: rapporto tra aliquota media effettiva a 100.000 e a 27.243, per tipo di Comune
    reg_rows = []
    for t, g in ok.groupby("tipo"):
        r = {"tipo_comune": t, "comuni": len(g)}
        for y in REDDITI:
            r[f"aliquota_media_comunale_{y}_pct"] = round(100 * np.average(g[f"com_{y}"].fillna(0), weights=g.contribuenti.clip(lower=1)) / y, 3)
        reg_rows.append(r)
    salva(pd.DataFrame(reg_rows), "10b_addizionale_comunale_progressivita",
          "Elaborazione GovernAI su MEF-DF, addizionale comunale 2026", URL_ADD_COM.format(anno=2026),
          "aliquota media effettiva per livello di reddito e tipo di regola", area=AREA)

    # 2. Gettito effettivo per regione (anno d'imposta 2024)
    g = irp.groupby("reg").agg(contribuenti=("Numero contribuenti", "sum"),
                               imponibile_add=("Reddito imponibile addizionale - Ammontare in euro", "sum"),
                               add_reg=("Addizionale regionale dovuta - Ammontare in euro", "sum"),
                               add_com=("Addizionale comunale dovuta - Ammontare in euro", "sum"),
                               irpef_netta=("Imposta netta - Ammontare in euro", "sum"),
                               reddito_complessivo=("Reddito complessivo - Ammontare in euro", "sum"))
    g.loc["ITALIA"] = g.sum()
    gett = pd.DataFrame({
        "contribuenti": g.contribuenti.astype(int),
        "addizionale_regionale_mln": (g.add_reg / 1e6).round(1),
        "addizionale_comunale_mln": (g.add_com / 1e6).round(1),
        "irpef_netta_mln": (g.irpef_netta / 1e6).round(1),
        "addizionali_per_contribuente": ((g.add_reg + g.add_com) / g.contribuenti).round(0),
        "irpef_netta_per_contribuente": (g.irpef_netta / g.contribuenti).round(0),
        "reddito_complessivo_medio": (g.reddito_complessivo / g.contribuenti).round(0),
        "aliquota_effettiva_add_regionale_pct": (100 * g.add_reg / g.imponibile_add).round(2),
        "aliquota_effettiva_add_comunale_pct": (100 * g.add_com / g.imponibile_add).round(2),
    }).reset_index().rename(columns={"reg": "regione"})
    salva(gett, "10b_gettito_addizionali_regioni_2024", "MEF-DF, open data IRPEF su base comunale, anno d'imposta 2024",
          URL_IRPEF_COM, "importi dovuti dichiarati; aliquota effettiva = addizionale / reddito imponibile ai fini addizionali",
          area=AREA)

    # 3. Catasto e mercato
    vv = tab(TAB_3_7A)
    vv["vip_su_vsm_altre_2023_pct"] = (100 / vv.ratio_altre_2023).round(1)
    ita = vv.loc[vv.regione == "ITALIA", "ratio_altre_2023"].iloc[0]
    vv["imu_su_valore_mercato_variazione_pct"] = (100 * (vv.ratio_altre_2023 / ita - 1)).round(0)
    salva(vv, "10b_catasto_mercato_regioni", "MEF-DF e Agenzia delle entrate-OMI, Gli immobili in Italia 2026, tab. 3.7 e 3.7A",
          URL_GII_C3, "TRASCRITTA dal PDF; regione di residenza del proprietario; ultima colonna = variazione dell'IMU "
          "delle seconde case se la base fosse il valore di mercato con aliquota che lascia invariato il gettito nazionale "
          "(stima GovernAI, effetto medio per regione)", area=AREA)
    reg_only = vv[vv.regione != "ITALIA"]
    soglie = []
    for s in (1.5, 1.8, 2.0, 2.2, 3.0):
        sel = reg_only[reg_only.ratio_altre_2023 > s]
        soglie.append({"soglia_vsm_su_vip": s, "vip_sotto_pct_del_mercato": round(100 / s, 1),
                       "regioni_seconde_case": len(sel), "elenco": ", ".join(sel.regione),
                       "regioni_abitazioni_principali": int((reg_only.ratio_ap_2023 > s).sum())})
    salva(pd.DataFrame(soglie), "10b_catasto_soglie", "Elaborazione GovernAI su Gli immobili in Italia 2026, tab. 3.7",
          URL_GII_C3, "quante regioni (su 20) hanno un valore imponibile IMU sotto una data quota del valore di mercato",
          area=AREA)

    # 4. IMU per regione e aliquote
    imu = tab(TAB_IMU_REG).merge(tab(TAB_5_4), on="regione", how="left")
    imu["quota_comuni_sopra_standard_pct"] = (100 * (imu.tra_8_6_e_10_6 + imu.oltre_10_6_fino_11_4) / imu.totale).round(1)
    imu = imu.merge(vv[["regione", "ratio_altre_2023"]], on="regione", how="left")
    salva(imu, "10b_imu_regioni", "MEF-DF e Agenzia delle entrate-OMI, Gli immobili in Italia 2026, tab. 5.11, 5.4 e fig. 4.16",
          URL_GII, "TRASCRITTE dal PDF; gettito e spazio residuo 2023 per abitante; Comuni per aliquota «altri fabbricati» "
          "dai prospetti 2025; compliance = gettito effettivo / teorico 2023", area=AREA)
    salva(tab(TAB_PRELIEVO), "10b_prelievo_immobili", "Gli immobili in Italia 2026, tab. 4.4; MEF, Relazione evasione 2026, tab. III.1.9.2",
          URL_GII, "TRASCRITTE dai PDF; miliardi di euro salvo il tax gap (milioni)", area=AREA)
    salva(tab(TAB_NOE), "10b_economia_non_osservata_regioni", "MEF, Relazione sull'economia non osservata e sull'evasione 2026, par. II.2.3",
          URL_REL_EVA, "valori riportati nel testo (la figura II.2.2 è un grafico); quota = parte del sommerso nazionale", area=AREA)

    # 5-6. Famiglia di riferimento in 18 città
    fam = []
    for citta, (cc, reg, riserva) in CITTA.items():
        al, fonte = aliquota_imu(cc, riserva)
        row = com[com.CODICE_CATASTALE == cc].iloc[0]
        ratio = vv.loc[vv.regione == reg, "ratio_altre_2023"].iloc[0]
        vip = VSM_SECONDA_CASA / ratio
        fam.append({"citta": citta, "regione": reg, "add_regionale": round(row[f"reg_{RIF}"], 0),
                    "add_comunale": round(row[f"com_{RIF}"], 0), "addizionali_totali": round(row[f"tot_{RIF}"], 0),
                    "aliquota_imu_altri_fabbricati_pct": al, "fonte_aliquota": fonte,
                    "vsm_vip_regione": ratio, "base_imu_stimata": round(vip, 0), "imu_seconda_casa": round(vip * al / 100, 0),
                    "imu_su_valore_mercato_pct": round(al / ratio, 3),
                    "totale_addizionali_piu_imu": round(row[f"tot_{RIF}"] + vip * al / 100, 0)})
    famdf = pd.DataFrame(fam).sort_values("totale_addizionali_piu_imu", ascending=False)
    salva(famdf, "10b_famiglia_riferimento_citta", "Elaborazione GovernAI su MEF-DF (addizionali 2026, prospetti IMU) e "
          "Gli immobili in Italia 2026 (tab. 3.7)", URL_ADD_COM.format(anno=2026),
          "lavoratore dipendente RAL 30.000 (imponibile 27.243), senza familiari a carico; seconda casa sfitta da 150.000 euro "
          "di valore di mercato; base IMU stimata con il rapporto VSM/VIP regionale (approssimazione)", area=AREA)

    pd.set_option("display.width", 250)
    print(regdf[["regione", "aliquote_pct", f"euro_{RIF}", "euro_50000", "euro_100000"]].to_string(index=False))
    print(sintdf.to_string(index=False))
    print(pd.DataFrame(dist).to_string(index=False))
    print(pd.DataFrame(reg_rows).to_string(index=False))
    print(gett.to_string(index=False))
    print(pd.DataFrame(soglie).to_string(index=False))
    print(famdf.to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
