"""Area 04 (casa): quanto costa abitare dipende da dove vivi.

Misura, per territorio, cinque cose che il programma copre solo in parte (04-P2 ERP e agenzie sociali, 02-C7 Housing
First, 01-P6 affitti brevi e dati CIN, 05-C4 residenze universitarie; catasto e IMU sono nella nota fisco_territori):
1. accessibilità: canoni e prezzi delle abitazioni rispetto ai redditi dichiarati, per regione e per le 8 grandi città,
   e quanti territori superano una soglia candidata (affitto di 60 m2 oltre il 30% del reddito mediano);
2. abitazioni non occupate da residenti (censimento permanente ISTAT 2021 e 2023), per regione e tipo di comune;
3. affitti brevi in sei città (Inside Airbnb, dati aperti CC BY 4.0: NON è una fonte ufficiale);
4. edilizia residenziale pubblica (cifre trascritte da Federcasa, Camera, OCSE; nessuna serie regionale ufficiale);
5. studenti fuori sede per sede del corso (MUR-USTAT) e posti letto del PNRR.

Metodo e avvertenze principali
- I canoni sono quelli dei contratti registrati (OMI, Rapporto immobiliare residenziale 2026, dati 2025, e 2017, dati
  2016). Sono canoni dichiarati di nuovi contratti, non l'intero stock, e non includono il nero.
- Il reddito è il reddito complessivo lordo per contribuente dichiarato all'IRPEF (MEF-DF, open data comunali). Il
  mediano è stimato interpolando linearmente le classi di reddito del file MEF: è una stima, non un dato pubblicato.
  È un reddito individuale, non familiare: in una famiglia con due redditi l'onere è più basso. Lo stesso criterio
  (canone su reddito individuale lordo) è usato da MEF-OMI in «Gli immobili in Italia 2026», cap. 6.
- Le tabelle dei PDF sono TRASCRITTE nel codice; per ognuna lo script cerca la riga nel testo del PDF scaricato e
  riporta nella colonna «trovato» se l'ha ritrovata (controllo di trascrizione).

Esecuzione (dalla cartella dati/script):  PYTHONIOENCODING=utf-8 python 04b_casa_territori.py
Scrive dati/serie/04b_*.csv e li registra in _registro_04b.csv. I file grezzi vanno in dati/raw/04b_*.
"""
from __future__ import annotations

import io
import re
import sys
import zipfile
from datetime import date

import numpy as np
import pandas as pd
import requests

from fonti import HEADERS, RAW, eurostat, salva, scarica

AREA = "04b"
OGGI = date.today().isoformat()

# --- Fonti ------------------------------------------------------------------------------------------------
URL_RI26 = ("https://www.agenziaentrate.gov.it/portale/documents/20143/263076/RI2026_Residenziale20260521.pdf/"
            "892125df-86a3-c21a-f8a1-86323f45ae93")
URL_RI26_COPIA = ("https://inumeridibolognametropolitana.it/sites/inumeridibolognametropolitana.it/files/altri_enti/omi/"
                  "ri2026_residenziale20260521.pdf")
URL_RI17 = ("https://www.agenziaentrate.gov.it/portale/documents/20143/263178/rapporto+immobiliare2017_RI_2017_QuadroGenerale"
            "_15052017.pdf/a5d10a1d-b106-4f0b-44d2-8010c5c40a13")
GII = "https://www.agenziaentrate.gov.it/portale/documents/20143/10400870/Gli+immobili+in+Italia+2026_Capitolo+{n}.pdf/{h}"
URL_GII1 = GII.format(n=1, h="119fbfbc-d54a-daae-8619-0bd84bb42f99")
URL_GII6 = GII.format(n=6, h="863a73c5-708b-2a18-a823-4368566b68dc")
URL_IRPEF = ("https://www1.finanze.gov.it/finanze/analisi_stat/public/v_4_0_0/contenuti/"
             "Redditi_e_principali_variabili_IRPEF_su_base_comunale_CSV_{anno}.zip")
URL_ISTAT_AB = "https://esploradati.istat.it/SDMXWS/rest/data/IT1,DF_DCSS_ABITAZIONI_TV_1,1.0/ALL"
URL_CORONE = "https://www.istat.it/wp-content/uploads/2026/02/Corone-urbane_Comuni_dal-31-12-2021-luglio26.xlsx"
URL_ALT = "https://www.istat.it/wp-content/uploads/2026/02/Altimetria_Comuni-al-31_12_2021.xlsx"
URL_USTAT = ("https://dati-ustat.mur.gov.it/dataset/3dd9ca7f-9cc9-4a1a-915c-e569b181dbd5/resource/"
             "b270ef1a-c219-48b1-8399-b1458e225d39/download/14a_iscrittixresidenzasedecorsogruppo.csv")
URL_IAB = "https://data.insideairbnb.com/italy/{p}/visualisations/listings.csv"
URL_FEDERCASA = ("https://documenti.camera.it/leg19/documentiAcquisiti/COM08/Audizioni/"
                 "leg19.com08.Audizioni.Memoria.PUBBLICO.ideGes.90828.19-05-2026-12-28-54.481.pdf")
URL_CAMERA_TEMI = "https://temi.camera.it/leg19/temi/politiche-abitative.html"
URL_SOLE_ERP = "https://en.ilsole24ore.com/art/council-houses-lombardy-record-empty-housing-plan-concentrated-north-AIctrpfC"
URL_OECD = "https://webfs.oecd.org/Els-com/Affordable_Housing_Database/PH4-2-Social-rental-housing-stock.pdf"
URL_MUR_HOUSING = "https://www.mur.gov.it/it/news/mercoledi-02092026/universita-housing-mur-superato-il-target-pnrr-oltre-63200-nuovi-posti"

CITTA = {  # codice ISTAT comune
    "ROMA": "058091", "MILANO": "015146", "NAPOLI": "063049", "TORINO": "001272",
    "PALERMO": "082053", "GENOVA": "010025", "BOLOGNA": "037006", "FIRENZE": "048017",
}
REGIONI = {1: "Piemonte", 2: "Valle d'Aosta", 3: "Lombardia", 4: "Trentino-Alto Adige", 5: "Veneto",
           6: "Friuli-Venezia Giulia", 7: "Liguria", 8: "Emilia-Romagna", 9: "Toscana", 10: "Umbria", 11: "Marche",
           12: "Lazio", 13: "Abruzzo", 14: "Molise", 15: "Campania", 16: "Puglia", 17: "Basilicata", 18: "Calabria",
           19: "Sicilia", 20: "Sardegna"}
MQ = 60          # abitazione di riferimento: 60 m2 (due locali)
SOGLIE = [0.25, 0.30, 0.35, 0.40]


# --- Utilità ----------------------------------------------------------------------------------------------

def norm(s: str) -> str:
    """Testo normalizzato per il controllo di trascrizione: spazi singoli, senza apostrofi tipografici."""
    return re.sub(r"\s+", " ", s.replace("’", "'").replace(" ", " ")).strip()


def testo_pdf(url: str, nome: str, url_riserva: str | None = None) -> str:
    import pymupdf
    try:
        p = scarica(url, nome)
    except requests.RequestException:
        if not url_riserva:
            raise
        print(f"attenzione: {nome} non scaricato dal sito ufficiale, uso la copia pubblica {url_riserva}")
        p = scarica(url_riserva, nome)
    with pymupdf.open(p) as d:
        return norm(" ".join(pg.get_text() for pg in d))


def scarica_lento(url: str, nome: str, timeout: int = 900, accept: str | None = None) -> bytes:
    """Per servizi lenti (ISTAT SDMX): se esiste già una copia locale la riusa; cancellarla per riscaricare."""
    dest = RAW / nome
    if dest.exists():
        print(f"uso la copia locale di {nome} del {date.fromtimestamp(dest.stat().st_mtime)}")
        return dest.read_bytes()
    h = dict(HEADERS)
    if accept:
        h["Accept"] = accept
    r = requests.get(url, headers=h, timeout=timeout)
    r.raise_for_status()
    RAW.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(r.content)
    return r.content


def compatto(s: str) -> str:
    """Senza spazi e in minuscolo: il testo estratto dai PDF spezza a volte numeri e parole."""
    return re.sub(r"\s+", "", s.replace("’", "'")).lower()


def controlla(testo: str, righe: list[str]) -> list[bool]:
    t = compatto(testo)
    return [compatto(x) in t for x in righe]


# --- 1. Redditi IRPEF per comune (MEF-DF) -----------------------------------------------------------------

CLASSI = [("minore o uguale a zero euro", 0, 0), ("da 0 a 10000 euro", 0, 10000), ("da 10000 a 15000 euro", 10000, 15000),
          ("da 15000 a 26000 euro", 15000, 26000), ("da 26000 a 55000 euro", 26000, 55000),
          ("da 55000 a 75000 euro", 55000, 75000), ("da 75000 a 120000 euro", 75000, 120000),
          ("oltre 120000 euro", 120000, 200000)]


def irpef(anno: int) -> pd.DataFrame:
    z = zipfile.ZipFile(io.BytesIO(scarica(URL_IRPEF.format(anno=anno), f"04b_irpef_comunale_{anno}.zip").read_bytes()))
    d = pd.read_csv(io.BytesIO(z.read(z.namelist()[0])), sep=";", dtype=str, encoding="latin-1")
    d.columns = [c.strip() for c in d.columns]
    out = pd.DataFrame({"comune": d["Codice Istat Comune"].str.zfill(6),
                        "reg": pd.to_numeric(d["Codice Istat Regione"], errors="coerce")})
    for i, (k, _, _) in enumerate(CLASSI):
        out[f"n{i}"] = pd.to_numeric(d[f"Reddito complessivo {k} - Frequenza"], errors="coerce").fillna(0)
        out[f"a{i}"] = pd.to_numeric(d[f"Reddito complessivo {k} - Ammontare in euro"], errors="coerce").fillna(0)
    out["dip_n"] = pd.to_numeric(d["Reddito da lavoro dipendente e assimilati - Frequenza"], errors="coerce")
    out["dip_a"] = pd.to_numeric(d["Reddito da lavoro dipendente e assimilati - Ammontare in euro"], errors="coerce")
    return out


def sintesi_redditi(g: pd.DataFrame) -> pd.Series:
    """Media e mediana (interpolata nelle classi) del reddito complessivo per contribuente di un aggregato di comuni."""
    n = np.array([g[f"n{i}"].sum() for i in range(len(CLASSI))])
    a = np.array([g[f"a{i}"].sum() for i in range(len(CLASSI))])
    meta, cum = n.sum() / 2, 0.0
    mediana = np.nan
    for i, (_, lo, hi) in enumerate(CLASSI):
        if cum + n[i] >= meta and n[i] > 0:
            mediana = lo + (meta - cum) / n[i] * (hi - lo)
            break
        cum += n[i]
    return pd.Series({"contribuenti": int(n.sum()), "reddito_medio": a.sum() / n.sum(), "reddito_mediano": mediana,
                      "dipendente_medio": g.dip_a.sum() / g.dip_n.sum()})


# --- 2. Trascrizioni OMI (Rapporto immobiliare residenziale 2026 e 2017) ---------------------------------

# Tab. 53 (ORD_L regioni 2025): (abitazioni locate, IML, superficie tot, sup. media, canone tot mln, canone €/m2)
RI26_T53 = {
    "Abruzzo": "4.812 1,1% 466.554 97,0 23,3 50,0", "Basilicata": "2.386 1,4% 231.146 96,9 10,9 47,1",
    "Calabria": "6.442 0,9% 649.738 100,9 24,2 37,3", "Campania": "31.642 2,3% 3.091.414 97,7 173,1 56,0",
    "Emilia-Romagna": "39.758 3,6% 3.216.890 80,9 296,2 92,1", "Friuli-Venezia Giulia": "6.008 3,3% 628.204 104,6 42,1 67,1",
    "Lazio": "23.503 1,8% 1.972.017 83,9 212,2 107,6", "Liguria": "9.271 1,5% 739.053 79,7 60,1 81,4",
    "Lombardia": "113.506 5,0% 8.701.486 76,7 966,5 111,1", "Marche": "6.505 1,7% 592.251 91,0 34,6 58,4",
    "Molise": "1.163 1,0% 117.705 101,2 4,7 39,7", "Piemonte": "49.871 3,7% 4.053.718 81,3 284,2 70,1",
    "Puglia": "20.658 2,1% 1.881.537 91,1 101,6 54,0", "Sardegna": "6.825 1,5% 623.917 91,4 42,6 68,3",
    "Sicilia": "23.945 1,6% 2.348.803 98,1 115,8 49,3", "Toscana": "25.488 2,8% 2.208.152 86,6 205,7 93,1",
    "Umbria": "3.790 1,8% 341.364 90,1 18,3 53,7", "Valle d'Aosta": "1.873 2,0% 145.904 77,9 10,0 68,4",
    "Veneto": "32.540 3,2% 2.950.432 90,7 221,9 75,2", "Italia": "409.986 2,7% 34.960.279 85,3 2.848,2 81,5",
}
# Tab. 31 (fatturato medio per abitazione compravenduta 2025, €): (fatturato mln, quota, var%, medio)
RI26_T31 = {
    "Abruzzo": "1.761 1,4% 3,5% 105.000", "Basilicata": "367 0,3% 3,5% 86.400", "Calabria": "1.344 1,1% 10,0% 74.700",
    "Campania": "6.310 5,1% 5,9% 143.800", "Emilia-Romagna": "11.215 9,0% 9,3% 164.100",
    "Friuli-Venezia Giulia": "1.429 1,1% 8,8% 129.400", "Lazio": "15.104 12,2% 8,3% 204.600",
    "Liguria": "5.528 4,4% 9,4% 195.100", "Lombardia": "32.683 26,3% 11,0% 201.500", "Marche": "2.531 2,0% 5,4% 145.400",
    "Molise": "291 0,2% 7,9% 82.700", "Piemonte": "9.282 7,5% 10,9% 130.900", "Puglia": "4.936 4,0% 0,2% 113.600",
    "Sardegna": "3.102 2,5% 9,1% 164.800", "Sicilia": "5.136 4,1% 8,7% 95.800", "Toscana": "10.150 8,2% 9,0% 196.800",
    "Umbria": "1.205 1,0% 14,1% 108.200", "Valle d'Aosta": "455 0,4% 20,1% 177.700", "Veneto": "11.487 9,2% 7,1% 171.000",
    "Italia": "124.313 100,0% 8,8% 162.100",
}
# Tab. 54 (ORD_L 8 città 2025) e Tab. 57 (ORD_T 8 città 2025): ultima cifra = canone annuo medio €/m2
RI26_T54 = {"ROMA": "10.818 2,0% 866.644 80,1 140,5 162,2", "MILANO": "29.173 7,4% 2.002.564 68,6 412,5 206,0",
            "NAPOLI": "5.632 2,6% 423.196 75,1 38,9 91,8", "TORINO": "14.125 6,4% 953.610 67,5 108,0 113,3",
            "PALERMO": "4.639 3,0% 405.040 87,3 27,8 68,5", "GENOVA": "1.944 1,6% 154.776 79,6 13,5 87,1",
            "BOLOGNA": "7.863 7,4% 552.992 70,3 86,4 156,3", "FIRENZE": "4.232 4,9% 346.306 81,8 57,8 167,0"}
RI26_T57 = {"ROMA": "7.867 1,5% 623.489 79,3 82,6 132,5", "MILANO": "23.592 6,0% 1.524.472 64,6 254,4 166,9",
            "NAPOLI": "2.123 1,0% 159.897 75,3 13,1 82,1", "TORINO": "8.503 3,8% 562.563 66,2 55,2 98,1",
            "PALERMO": "2.773 1,8% 245.283 88,5 15,7 64,0", "GENOVA": "2.664 2,2% 223.550 83,9 17,8 79,4",
            "BOLOGNA": "2.389 2,2% 174.377 73,0 20,9 119,9", "FIRENZE": "7.712 8,9% 692.370 89,8 83,5 120,6"}
# Tab. 39 (fatturato medio per abitazione compravenduta 2025, città)
RI26_T39 = {"ROMA": "10.075 32,2% 9,8% 270.200", "MILANO": "11.068 35,3% 11,4% 439.700", "TORINO": "2.999 9,6% 8,9% 185.700",
            "NAPOLI": "1.610 5,1% 5,3% 200.500", "GENOVA": "1.673 5,3% 6,8% 180.400", "PALERMO": "948 3,0% 12,2% 132.800",
            "BOLOGNA": "1.633 5,2% 8,2% 268.200", "FIRENZE": "1.317 4,2% -3,1% 283.700"}
# RI 2017 (dati 2016): Tab. 40 ORD_L città (ultima cifra prima della variazione = €/m2) e Tab. 30 fatturato medio
RI17_T40 = {"ROMA": "22.069 4,2% 1.832.363 83,0 211,9 115,6", "MILANO": "31.636 8,6% 2.239.177 70,8 310,7 138,8",
            "NAPOLI": "10.058 4,9% 844.613 84,0 59,8 70,8", "TORINO": "10.118 4,8% 726.832 71,8 56,2 77,4",
            "PALERMO": "5.947 4,1% 576.469 96,9 30,7 53,2", "GENOVA": "2.405 2,1% 194.506 80,9 12,7 65,2",
            "BOLOGNA": "5.700 5,7% 422.915 74,2 43,8 103,5", "FIRENZE": "3.868 4,7% 323.950 83,8 35,1 108,3"}
RI17_T30 = {"ROMA": "8.610 284.600", "MILANO": "6.996 318.300", "NAPOLI": "1.473 219.300", "TORINO": "2.235 181.100",
            "PALERMO": "658 137.300", "GENOVA": "1.455 219.400", "BOLOGNA": "1.431 257.000", "FIRENZE": "1.406 293.500"}

# «Gli immobili in Italia 2026», cap. 6, tab. A6.5: canone medio annuo €/m2 pagato dai locatari, 2018-2023
GII_A65 = {
    "Valle d'Aosta": "81 83 84 88 95 102 26%", "Lombardia": "78 80 82 85 89 93 19%", "Liguria": "83 81 84 86 92 97 16%",
    "Friuli-Venezia Giulia": "57 57 59 61 63 66 16%", "Basilicata": "35 34 35 36 46 41 16%",
    "Toscana": "82 83 83 86 88 91 12%", "Trentino-Alto Adige": "65 65 68 67 69 72 11%",
    "Emilia-Romagna": "63 63 65 66 67 69 11%", "Piemonte": "55 56 56 57 59 61 10%", "Campania": "47 47 48 49 50 51 10%",
    "Puglia": "41 41 43 43 44 45 10%", "Veneto": "63 62 55 64 67 69 9%", "Abruzzo": "41 46 42 43 43 45 9%",
    "Umbria": "45 45 45 46 47 49 9%", "Marche": "51 50 50 52 53 54 7%", "Calabria": "36 35 35 36 38 38 6%",
    "Lazio": "81 81 82 81 83 86 6%", "Sicilia": "39 38 40 39 39 40 4%", "Molise": "32 32 33 31 32 33 3%",
    "Sardegna": "50 49 52 49 49 50 0%", "Italia": "63 63 63 65 67 69 10%",
}
# Tab. A6.8: 10 capoluoghi con più e 10 con meno difficoltà di accesso alla locazione (2023). Colonne: reddito medio
# locatario, reddito medio residente, canone €/m2, peso del canone (100 m2) sul 30% del reddito: italiano medio,
# residente, acquirente; sostenibilità (reciproco)
GII_A68 = {
    "Massa": "28.656 23.285 103 1,41 1,47 1,2 0,68", "Como": "26.572 29.520 105 1,44 1,19 1,32 0,84",
    "Barletta": "17.426 18.330 65 0,88 1,17 1,23 0,85", "Ravenna": "25.876 26.004 90 1,24 1,16 1,17 0,86",
    "Milano": "35.658 40.521 140 1,92 1,15 1,31 0,87", "Prato": "22.338 23.870 82 1,12 1,14 1,22 0,87",
    "Grosseto": "25.027 24.461 82 1,12 1,12 1,09 0,9", "Venezia": "21.892 27.290 90 1,23 1,09 1,36 0,91",
    "Roma": "28.446 31.360 103 1,41 1,09 1,2 0,92", "Verbania": "23.338 24.362 78 1,07 1,07 1,11 0,94",
    "Sassari": "15.193 24.301 42 0,57 0,57 0,91 1,76", "Benevento": "22.480 23.334 39 0,53 0,56 0,58 1,8",
    "Agrigento": "20.542 22.890 38 0,52 0,56 0,62 1,8", "Vibo Valentia": "18.809 22.680 37 0,5 0,54 0,65 1,85",
    "Lecce": "19.897 26.446 43 0,58 0,54 0,72 1,86", "Teramo": "16.783 24.400 39 0,53 0,53 0,77 1,89",
    "Caltanissetta": "17.184 21.341 34 0,46 0,53 0,66 1,89", "Campobasso": "16.464 24.170 36 0,49 0,49 0,72 2,04",
    "Cagliari": "19.997 29.277 39 0,54 0,45 0,66 2,22", "Enna": "14.355 22.947 29 0,4 0,42 0,67 2,37",
}
GII6_FRASI = [  # (dato, valore, unità, frase di controllo)
    ("Comuni in cui il canone di 100 m2 supera il 30% del reddito medio dei residenti (2023)", 697, "comuni",
     "697 comuni in cui il canone di locazione assorbe"),
    ("Comuni a bassa sostenibilità (canone 100 m2 tra il 15% e il 30% del reddito medio)", 4138, "comuni", "4.138 comuni"),
    ("Comuni ad alta sostenibilità (canone 100 m2 sotto il 15% del reddito medio)", 657, "comuni",
     "657 che presentano un"),
    ("Comuni esclusi (meno di 10 contratti)", 2415, "comuni", "sono 2.415"),
    ("Peso medio nazionale del canone di 100 m2 sul 30% del reddito medio, 2018", 0.95, "rapporto", "passa da 0,95 nel 2018"),
    ("Peso medio nazionale del canone di 100 m2 sul 30% del reddito medio, 2023", 0.92, "rapporto", "a 0,92 nel 2023"),
    ("Comuni con sostenibilità peggiorata di oltre il 10% (2018-2023)", 752, "comuni", "752 comuni registrano"),
    ("Nuovi locatari 2023", 1486143, "persone", "1.486.143"),
    ("Quota under 36 tra i nuovi locatari 2023", 54, "%", "il 54% del totale"),
    ("Reddito medio dei locatari 2023", 25080, "euro", "25.080 euro"),
    ("Reddito medio dei locatari under 36, 2023", 18541, "euro", "18.541 euro"),
]
# «Gli immobili in Italia 2026», cap. 1, tab. 1.6 (2023): abitazioni per utilizzo nei comuni ad alta tensione abitativa
GII_T16 = [  # (voce, totale, a.t.a., non a.t.a., frase)
    ("Abitazioni principali", 20147097, 10402768, 9744329, "20.147.097 56,6% 10.402.768 58,5% 9.744.329 54,8%"),
    ("A disposizione (proprietari persone fisiche)", 5852070, 2054614, 3797456, "5.852.070 16,4% 2.054.614 11,5% 3.797.456 21,4%"),
    ("Locate (proprietari persone fisiche)", 3788484, 2419056, 1369428, "3.788.484 10,6% 2.419.056 13,6% 1.369.428 7,7%"),
    ("Di proprietà di persone non fisiche (enti, società, ERP)", 2450657, 1527141, 923516, "2.450.657 6,9% 1.527.141 8,6% 923.516 5,2%"),
    ("Totale abitazioni", 35581285, 17797077, 17784208, "35.581.285 100,0% 17.797.077 100,0% 17.784.208 100,0%"),
    ("Famiglie residenti", 26562568, 14774814, 11787754, "26.562.568 14.774.814 11.787.754"),
    ("Abitazioni non utilizzate da famiglie residenti", 9018717, 3022263, 5996454, "9.018.717 25,3% 3.022.263 17,0% 5.996.454 33,7%"),
]


def num(s: str) -> float:
    return float(s.replace(".", "").replace(",", ".").replace("%", ""))


def ultimo(s: str, k: int = -1) -> float:
    return num(s.split()[k])


# --- Sezioni -----------------------------------------------------------------------------------------------

def accessibilita(ir16, ir18, ir23, ir24, t26, t17, t6) -> tuple[pd.DataFrame, pd.DataFrame]:
    # Città
    righe = []
    for c, cod in CITTA.items():
        r16 = sintesi_redditi(ir16[ir16.comune == cod]); r24 = sintesi_redditi(ir24[ir24.comune == cod])
        can16, can25 = ultimo(RI17_T40[c]), ultimo(RI26_T54[c])
        p16, p25 = ultimo(RI17_T30[c]), ultimo(RI26_T39[c])
        aff = can25 * MQ
        righe.append({
            "citta": c.title(), "canone_ordL_2016_eur_m2": can16, "canone_ordL_2025_eur_m2": can25,
            "canone_ordT_2025_eur_m2": ultimo(RI26_T57[c]), "var_canone_2016_2025_pct": round((can25 / can16 - 1) * 100, 1),
            "reddito_medio_2016": round(r16.reddito_medio), "reddito_medio_2024": round(r24.reddito_medio),
            "reddito_mediano_2016_stima": round(r16.reddito_mediano), "reddito_mediano_2024_stima": round(r24.reddito_mediano),
            "var_reddito_mediano_2016_2024_pct": round((r24.reddito_mediano / r16.reddito_mediano - 1) * 100, 1),
            "reddito_lavoro_dipendente_medio_2024": round(r24.dipendente_medio),
            "affitto_60m2_mese_2025": round(aff / 12), "affitto_60m2_su_reddito_mediano_pct": round(aff / r24.reddito_mediano * 100, 1),
            "affitto_60m2_su_reddito_medio_pct": round(aff / r24.reddito_medio * 100, 1),
            "affitto_60m2_su_reddito_dipendente_pct": round(aff / r24.dipendente_medio * 100, 1),
            "affitto_60m2_su_reddito_mediano_2016_pct": round(can16 * MQ / r16.reddito_mediano * 100, 1),
            "prezzo_medio_abitazione_2016": p16, "prezzo_medio_abitazione_2025": p25,
            "prezzo_su_reddito_mediano_2025": round(p25 / r24.reddito_mediano, 1),
            "prezzo_su_reddito_mediano_2016": round(p16 / r16.reddito_mediano, 1),
            "trovato_ri2026": all(controlla(t26, [f"{c} {RI26_T54[c]}", f"{c} {RI26_T39[c]}", f"{c} {RI26_T57[c]}"])),
            "trovato_ri2017": all(controlla(t17, [f"{c} {RI17_T40[c]}", f"{c} {RI17_T30[c]}"])),
        })
    citta = pd.DataFrame(righe)

    # Regioni
    righe = []
    for reg in RI26_T53:
        if reg == "Italia":
            g24, g18, g23 = ir24, ir18, ir23
        else:
            k = [k for k, v in REGIONI.items() if v == reg][0]
            g24, g18, g23 = ir24[ir24.reg == k], ir18[ir18.reg == k], ir23[ir23.reg == k]
        r24, r18, r23 = sintesi_redditi(g24), sintesi_redditi(g18), sintesi_redditi(g23)
        can = ultimo(RI26_T53[reg]); prezzo = ultimo(RI26_T31[reg])
        a65 = GII_A65[reg].split()
        nome_pdf = "Friuli- Venezia Giulia" if reg == "Friuli-Venezia Giulia" else reg
        righe.append({
            "regione": reg, "canone_ordL_2025_eur_m2": can, "superficie_media_locata_m2": ultimo(RI26_T53[reg], -3),
            "reddito_medio_2024": round(r24.reddito_medio), "reddito_mediano_2024_stima": round(r24.reddito_mediano),
            "affitto_60m2_mese_2025": round(can * MQ / 12),
            "affitto_60m2_su_reddito_mediano_pct": round(can * MQ / r24.reddito_mediano * 100, 1),
            "affitto_60m2_su_reddito_medio_pct": round(can * MQ / r24.reddito_medio * 100, 1),
            "prezzo_medio_abitazione_2025": prezzo, "prezzo_su_reddito_mediano": round(prezzo / r24.reddito_mediano, 1),
            "canone_locatari_2018_eur_m2_gii": num(a65[0]), "canone_locatari_2023_eur_m2_gii": num(a65[5]),
            "var_canone_2018_2023_pct_gii": num(a65[6]),
            "var_reddito_medio_2018_2023_pct": round((r23.reddito_medio / r18.reddito_medio - 1) * 100, 1),
            "trovato": all(controlla(t26, [f"{nome_pdf} {RI26_T53[reg]}", f"{nome_pdf} {RI26_T31[reg]}"]) +
                           controlla(t6, [GII_A65[reg]])),
        })
    regioni = pd.DataFrame(righe)
    regioni["canone_cresce_piu_del_reddito"] = regioni.var_canone_2018_2023_pct_gii > regioni.var_reddito_medio_2018_2023_pct
    return citta, regioni


def soglie(citta: pd.DataFrame, regioni: pd.DataFrame, capol: pd.DataFrame) -> pd.DataFrame:
    reg = regioni[regioni.regione != "Italia"]
    righe = []
    for s in SOGLIE:
        righe.append({
            "soglia_affitto_60m2_su_reddito": f"{int(s * 100)}%",
            "citta_su_8_reddito_mediano": int((citta.affitto_60m2_su_reddito_mediano_pct > s * 100).sum()),
            "citta_su_8_reddito_medio": int((citta.affitto_60m2_su_reddito_medio_pct > s * 100).sum()),
            "regioni_su_19_reddito_mediano": int((reg.affitto_60m2_su_reddito_mediano_pct > s * 100).sum()),
            "regioni_su_19_reddito_medio": int((reg.affitto_60m2_su_reddito_medio_pct > s * 100).sum()),
            "capoluoghi_su_20_estremi_gii_reddito_medio": int((capol.affitto_60m2_su_reddito_medio_pct > s * 100).sum()),
            "elenco_citta_mediano": ", ".join(citta.loc[citta.affitto_60m2_su_reddito_mediano_pct > s * 100, "citta"]),
            "elenco_regioni_mediano": ", ".join(reg.loc[reg.affitto_60m2_su_reddito_mediano_pct > s * 100, "regione"]),
        })
    return pd.DataFrame(righe)


def capoluoghi_gii(t6: str) -> pd.DataFrame:
    righe = []
    for c, s in GII_A68.items():
        v = [num(x) for x in s.split()]
        righe.append({"capoluogo": c, "gruppo": "più difficili" if len(righe) < 10 else "più facili",
                      "reddito_medio_locatario": v[0], "reddito_medio_residente": v[1], "canone_eur_m2_2023": v[2],
                      "peso_canone_100m2_su_30pct_reddito_residente": v[4],
                      # canone di 60 m2 / reddito medio = peso(100 m2 su 30%) × 0,3 × 0,6
                      "affitto_60m2_su_reddito_medio_pct": round(v[4] * 0.3 * 0.6 * 100, 1),
                      "trovato": controlla(t6, [s])[0]})
    return pd.DataFrame(righe)


def abitazioni_vuote() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    raw = scarica_lento(URL_ISTAT_AB, "04b_istat_abitazioni_comuni.csv", accept="application/vnd.sdmx.data+csv;version=1.0.0")
    d = pd.read_csv(io.BytesIO(raw), dtype={"REF_AREA": str})
    d = d[d.REF_AREA.str.fullmatch(r"\d+")].copy()
    d["PRO_COM"] = d.REF_AREA.astype(int)
    p = d.pivot_table(index=["PRO_COM", "TIME_PERIOD"], columns="INDICATOR", values="OBS_VALUE", aggfunc="sum").reset_index()
    p = p.rename(columns={"NUM_DW_AV": "abitazioni", "NUM_OCC_DW_AV": "occupate", "NUM_UNOCC_DW_AV": "non_occupate"})
    cor = pd.read_excel(scarica(URL_CORONE, "04b_istat_corone_urbane.xlsx"), sheet_name="Comuni_31-12-2023")
    alt = pd.read_excel(scarica(URL_ALT, "04b_istat_altimetria.xlsx"), sheet_name=0, header=1)
    cor = cor.merge(alt[["PRO_COM", "ALT CENTR MUN"]], on="PRO_COM", how="left")
    m = p.merge(cor[["PRO_COM", "COMUNE", "DEN_REG", "DEN_UTS", "CC_UTS", "CORONA_N", "ALT CENTR MUN"]], on="PRO_COM", how="inner")
    print(f"censimento abitazioni: {p.PRO_COM.nunique()} codici comunali, {m.PRO_COM.nunique()} abbinati ai comuni 2023")

    def agg(g):
        s = g[["abitazioni", "occupate", "non_occupate"]].sum()
        return pd.Series({**s.to_dict(), "comuni": g.PRO_COM.nunique(), "quota_non_occupate_pct": round(s.non_occupate / s.abitazioni * 100, 1)})

    reg = m.groupby(["DEN_REG", "TIME_PERIOD"]).apply(agg, include_groups=False).reset_index()
    it = m.groupby("TIME_PERIOD").apply(agg, include_groups=False).reset_index().assign(DEN_REG="Italia")
    reg = pd.concat([reg, it]).rename(columns={"DEN_REG": "regione", "TIME_PERIOD": "anno"})

    m23 = m[m.TIME_PERIOD == 2023].copy()
    m23["tipo"] = np.select(
        [m23.CC_UTS == 1, m23.CORONA_N.isin([1, 2]), m23.occupate < 1000, m23.occupate < 4000],
        ["Capoluoghi di provincia", "Corone urbane dei capoluoghi regionali e metropolitani",
         "Comuni piccolissimi (meno di 1.000 famiglie)", "Comuni piccoli (1.000-4.000 famiglie)"],
        "Altri comuni (oltre 4.000 famiglie)")
    m23["quota"] = m23.non_occupate / m23.abitazioni
    tipi = m23.groupby("tipo").apply(agg, include_groups=False).reset_index()
    mont = m23.assign(tipo=np.where(m23["ALT CENTR MUN"] >= 600, "Centro comunale sopra i 600 m", "Centro comunale sotto i 600 m"))
    tipi = pd.concat([tipi, mont.groupby("tipo").apply(agg, include_groups=False).reset_index()])
    oltre = pd.DataFrame([{"tipo": f"Comuni con oltre il {q}% di abitazioni non occupate", "comuni": int((m23.quota > q / 100).sum()),
                           "abitazioni": m23.loc[m23.quota > q / 100, "abitazioni"].sum(),
                           "non_occupate": m23.loc[m23.quota > q / 100, "non_occupate"].sum()} for q in (30, 50)])
    tipi = pd.concat([tipi, oltre])
    prov = m23.groupby(["DEN_REG", "DEN_UTS"]).apply(agg, include_groups=False).reset_index().sort_values("quota_non_occupate_pct")
    # grandi città: non occupate (stock potenzialmente usato da studenti, lavoratori non residenti, affitti brevi, sfitto)
    return reg, tipi, prov.rename(columns={"DEN_REG": "regione", "DEN_UTS": "provincia"}), m23


def affitti_brevi(m23: pd.DataFrame) -> pd.DataFrame:
    citta = {"Roma": ("lazio/rome/2026-09-17", 58091, ["I Centro Storico"]),
             "Milano": ("lombardy/milan/2026-09-19", 15146, ["DUOMO", "BRERA", "GUASTALLA", "MAGENTA - S. VITTORE",
                                                               "PARCO SEMPIONE", "TICINESE", "XXII MARZO"]),
             "Napoli": ("campania/naples/2026-09-19", 63049, ["San Lorenzo", "Pendino", "San Ferdinando", "Montecalvario",
                                                              "Avvocata", "Porto", "San Giuseppe", "Mercato", "Chiaia"]),
             "Venezia": ("veneto/venice/2026-09-16", 27042, ["Castello", "Cannaregio", "San Marco", "Dorsoduro", "San Polo",
                                                             "Santa Croce", "Giudecca"]),
             "Firenze": ("toscana/florence/2026-09-19", 48017, ["Centro Storico"]),
             "Bologna": ("emilia-romagna/bologna/2026-09-19", 37006, ["Santo Stefano", "Porto - Saragozza"])}
    righe = []
    for c, (p, cod, centro) in citta.items():
        f = scarica(URL_IAB.format(p=p), f"04b_insideairbnb_{c.lower()}.csv")
        d = pd.read_csv(f)
        intero = d[d.room_type == "Entire home/apt"]
        attivi = intero[intero.number_of_reviews_ltm > 0]
        multi = attivi[attivi.calculated_host_listings_count >= 2]
        ab = m23.loc[m23.PRO_COM == cod, ["abitazioni", "occupate"]].sum()
        righe.append({"citta": c, "data_estrazione": p.split("/")[-1], "annunci": len(d), "case_intere": len(intero),
                      "case_intere_attive_12_mesi": len(attivi),
                      "quota_case_intere_attive_di_host_con_2_o_piu_annunci_pct": round(len(multi) / len(attivi) * 100, 1),
                      "abitazioni_censimento_2023": int(ab.abitazioni), "famiglie_residenti_proxy_2023": int(ab.occupate),
                      "case_intere_attive_per_100_abitazioni": round(len(attivi) / ab.abitazioni * 100, 2),
                      "zona_centrale": ", ".join(centro),
                      "quota_case_intere_attive_nella_zona_centrale_pct": round(attivi.neighbourhood.isin(centro).mean() * 100, 1),
                      "case_intere_attive_zona_centrale": int(attivi.neighbourhood.isin(centro).sum()),
                      "con_codice_cin_o_licenza_pct": round(attivi.license.notna().mean() * 100, 1)})
    return pd.DataFrame(righe)


def erp(t_fed: str) -> pd.DataFrame:
    tot_ab, fam = 35581285, 26562568   # GII 2026 tab. 1.6 (2023)
    righe = [
        ("Alloggi gestiti dagli enti Federcasa", 823734, "alloggi", "Federcasa-Nomisma, Osservatorio nazionale ERP 2024/25 (23.4.2026), via Il Sole 24 Ore e rinnovabili.it", "secondaria", None),
        ("di cui ERP", 797034, "alloggi", "come sopra", "secondaria", None),
        ("ERP non assegnabili per manutenzione straordinaria", 61300, "alloggi", "come sopra (7,7% dello stock)", "secondaria", None),
        ("ERP occupati abusivamente", 22700, "alloggi", "come sopra", "secondaria", None),
        ("Famiglie in graduatoria ERP", 650000, "famiglie", "Federcasa, memoria Camera 19.5.2026", URL_FEDERCASA, "oltre 650.000 famiglie"),
        ("Alloggi ERP temporaneamente non assegnabili", 60000, "alloggi", "Federcasa, memoria Camera 19.5.2026", URL_FEDERCASA, "circa 60 mila alloggi"),
        ("Alloggi ERP totali (stima SVIMEZ 2025)", 900000, "alloggi", "Camera, tema Politiche abitative (3.7.2026)", URL_CAMERA_TEMI, None),
        ("Alloggi ERP totali (ANCE, audizione 12.3.2026)", 980000, "alloggi", "come sopra", URL_CAMERA_TEMI, None),
        ("Alloggi ERP vuoti (ANCE)", 80000, "alloggi", "come sopra", URL_CAMERA_TEMI, None),
        ("Provvedimenti di sfratto l'anno (almeno)", 40000, "provvedimenti", "SVIMEZ 2025 via Camera", URL_CAMERA_TEMI, None),
        ("Fondo affitti (L. 431/1998) dal 2023", 0, "mln euro", "Camera: nessuna risorsa statale dal 2023", URL_CAMERA_TEMI, None),
        ("Piano Casa DL 66/2026, recupero ERP 2026-2030", 970, "mln euro", "Federcasa, memoria Camera 19.5.2026", URL_FEDERCASA, "970 milioni di euro 2026-2030"),
    ]
    out = []
    for dato, v, u, fonte, url, frase in righe:
        out.append({"dato": dato, "valore": v, "unita": u, "fonte": fonte, "url": url if url.startswith("http") else "",
                    "trovato": controlla(t_fed, [frase])[0] if frase else None})
    # Non assegnabili per regione (parziale): Il Sole 24 Ore, 2026, su censimento Federcasa 2024-2025
    for reg, v in [("Lombardia", 17352), ("Veneto", 6474), ("Emilia-Romagna", 5374), ("Liguria", 4266), ("Toscana", 4265),
                   ("Piemonte", 3836), ("Nord", 42378), ("Centro", 8823), ("Sud e Isole", 10098)]:
        out.append({"dato": f"ERP non assegnabili, {reg}", "valore": v, "unita": "alloggi",
                    "fonte": "Il Sole 24 Ore su censimento Federcasa 2024-2025 (fonte secondaria)", "url": URL_SOLE_ERP, "trovato": None})
    out.append({"dato": "ERP (Federcasa) per 100 famiglie residenti [stima]", "valore": round(797034 / fam * 100, 1),
                "unita": "per 100 famiglie", "fonte": "elaborazione su Federcasa e GII 2026 tab. 1.6", "url": URL_GII1, "trovato": None})
    out.append({"dato": "ERP (stima SVIMEZ 900.000) per 100 famiglie [stima]", "valore": round(900000 / fam * 100, 1),
                "unita": "per 100 famiglie", "fonte": "elaborazione", "url": URL_GII1, "trovato": None})
    out.append({"dato": "ERP (Federcasa) su totale abitazioni [stima]", "valore": round(797034 / tot_ab * 100, 1),
                "unita": "%", "fonte": "elaborazione", "url": URL_GII1, "trovato": None})
    out.append({"dato": "Graduatorie ERP per 100 alloggi ERP [stima]", "valore": round(650000 / 797034 * 100),
                "unita": "domande per 100 alloggi", "fonte": "elaborazione", "url": URL_FEDERCASA, "trovato": None})
    out.append({"dato": "Media OCSE / UE di alloggi sociali in affitto sul totale abitazioni", "valore": 7, "unita": "% (UE 8%)",
                "fonte": "OCSE, Affordable Housing Database PH4.2 (agg. 24.11.2025); Italia nella fascia 2-10%", "url": URL_OECD, "trovato": None})
    return pd.DataFrame(out)


def studenti() -> pd.DataFrame:
    d = pd.read_csv(scarica(URL_USTAT, "04b_ustat_iscritti_residenza_sede.csv"), sep=";", encoding="latin-1")
    d = d[d.AnnoA == "2025/2026"].copy()
    cor = pd.read_excel(RAW / "04b_istat_corone_urbane.xlsx", sheet_name="Comuni_01-01-2026")
    uts = cor.drop_duplicates("COD_UTS").set_index("COD_UTS")[["DEN_UTS", "DEN_REG"]]
    uts.loc[90] = ["Sassari", "Sardegna"]
    n = lambda s: re.sub(r"[^a-z]", "", str(s).lower().split("/")[0])
    d = d.join(uts, on="SedeP")
    d["fuori_provincia"] = d.ResidenzaP.map(n) != d.DEN_UTS.map(n)
    d["fuori_regione"] = d.ResidenzaR.map(n).str.replace("provinciaautonomadi", "") != d.DEN_REG.map(n).str.replace("trentinoaltoadige", "")
    d.loc[d.DEN_REG.str.startswith("Trentino", na=False), "fuori_regione"] = ~d.ResidenzaR.str.contains("TRENTO|BOLZANO", na=False)
    d = d[d.DEN_UTS.notna()]
    g = lambda x: pd.Series({"iscritti": x.Iscritti.sum(), "fuori_provincia": x.loc[x.fuori_provincia, "Iscritti"].sum(),
                             "fuori_regione": x.loc[x.fuori_regione, "Iscritti"].sum()})
    reg = d.groupby("DEN_REG").apply(g, include_groups=False).reset_index().rename(columns={"DEN_REG": "territorio"}).assign(livello="regione")
    prov = d.groupby("DEN_UTS").apply(g, include_groups=False).reset_index().rename(columns={"DEN_UTS": "territorio"}).assign(livello="provincia")
    prov = prov.sort_values("fuori_provincia", ascending=False).head(20)
    it = g(d).to_frame().T.assign(territorio="Italia", livello="Italia")
    out = pd.concat([it, reg.sort_values("fuori_provincia", ascending=False), prov])
    out["quota_fuori_provincia_pct"] = (out.fuori_provincia / out.iscritti * 100).round(1)
    return out


# --- main ----------------------------------------------------------------------------------------------------

def main() -> int:
    t26 = testo_pdf(URL_RI26, "04b_omi_ri2026_residenziale.pdf", URL_RI26_COPIA)
    t17 = testo_pdf(URL_RI17, "04b_omi_ri2017_residenziale.pdf")
    t6 = testo_pdf(URL_GII6, "04b_gii2026_cap6.pdf")
    t1 = testo_pdf(URL_GII1, "04b_gii2026_cap1.pdf")
    t_fed = testo_pdf(URL_FEDERCASA, "04b_federcasa_memoria_19mag2026.pdf")
    ir = {a: irpef(a) for a in (2016, 2018, 2023, 2024)}

    citta, regioni = accessibilita(ir[2016], ir[2018], ir[2023], ir[2024], t26, t17, t6)
    capol = capoluoghi_gii(t6)
    nota_red = ("reddito complessivo lordo per contribuente (MEF-DF, IRPEF comunale); mediano stimato per interpolazione "
                "delle classi; affitto di 60 m2 = canone annuo €/m2 × 60")
    salva(citta, "04b_citta_affitto_reddito", "OMI, Rapporto immobiliare residenziale 2026 (tab. 39, 54, 57) e 2017 (tab. 30, 40); "
          "MEF-DF, IRPEF su base comunale 2016 e 2024", URL_RI26, "TRASCRITTA dai PDF OMI (colonne trovato_*); contratti "
          "ordinari di lungo periodo registrati nell'anno; " + nota_red, area=AREA)
    salva(regioni, "04b_regioni_affitto_reddito", "OMI RI 2026 (tab. 31, 53); MEF-OMI, Gli immobili in Italia 2026, cap. 6, "
          "tab. A6.5; MEF-DF IRPEF comunale 2018, 2023, 2024", URL_RI26, "TRASCRITTA (colonna trovato); Trentino-Alto Adige "
          "assente nelle tabelle OMI (catasto tavolare); " + nota_red, area=AREA)
    salva(capol, "04b_capoluoghi_locazione_gii2026", "MEF-DF e Agenzia delle entrate-OMI, Gli immobili in Italia 2026, cap. 6, tab. A6.8",
          URL_GII6, "TRASCRITTA; i 10 capoluoghi con più e i 10 con meno difficoltà; peso = canone di 100 m2 / 30% del reddito "
          "complessivo medio dei residenti (2023); colonna derivata: affitto di 60 m2 su reddito medio", area=AREA)
    sg = soglie(citta, regioni, capol)
    salva(sg, "04b_soglie_accessibilita", "Elaborazione GovernAI su OMI, MEF-DF e Gli immobili in Italia 2026", URL_RI26,
          "quanti territori superano la soglia candidata: affitto di 60 m2 oltre X% del reddito lordo per contribuente", area=AREA)
    gii6 = pd.DataFrame([{"dato": a, "valore": v, "unita": u, "trovato": controlla(t6, [f])[0]} for a, v, u, f in GII6_FRASI])
    salva(gii6, "04b_gii2026_accesso_locazione", "MEF-DF e Agenzia delle entrate-OMI, Gli immobili in Italia 2026, cap. 6, par. 6.3",
          URL_GII6, "cifre estratte dal testo; trovato = frase verificata nel PDF", area=AREA)
    t16 = pd.DataFrame([{"voce": v, "italia": a, "comuni_ata": b, "comuni_non_ata": c, "trovato": controlla(t1, [f])[0]}
                        for v, a, b, c, f in GII_T16])
    salva(t16, "04b_utilizzi_abitazioni_ata_2023", "MEF-DF e Agenzia delle entrate-OMI, Gli immobili in Italia 2026, cap. 1, tab. 1.6",
          URL_GII1, "TRASCRITTA; comuni ad alta tensione abitativa (a.t.a., 788 comuni) e altri; 2023", area=AREA)

    reg_v, tipi_v, prov_v, m23 = abitazioni_vuote()
    salva(reg_v, "04b_abitazioni_non_occupate_regioni", "ISTAT, Censimento permanente, Abitazioni occupate e non occupate - comuni",
          URL_ISTAT_AB, "non occupate = non occupate da persone residenti (seconde case, case per turisti, studenti e lavoratori "
          "non residenti, sfitte); somma dei comuni", area=AREA)
    salva(tipi_v, "04b_abitazioni_non_occupate_tipi_comune", "ISTAT, Censimento permanente 2023; ISTAT corone urbane e altimetria",
          URL_ISTAT_AB, "anno 2023; famiglie = abitazioni occupate da residenti (proxy); corone = I e II corona dei 24 capoluoghi "
          "di regione, provincia autonoma o città metropolitana", area=AREA)
    salva(prov_v, "04b_abitazioni_non_occupate_province", "ISTAT, Censimento permanente 2023", URL_ISTAT_AB,
          "anno 2023; province (UTS) ordinate per quota di non occupate", area=AREA)

    ab = affitti_brevi(m23)
    salva(ab, "04b_affitti_brevi_citta", "Inside Airbnb (CC BY 4.0), listings.csv settembre 2026; ISTAT censimento 2023",
          "https://insideairbnb.com/get-the-data/", "NON UFFICIALE: annunci di una sola piattaforma; attive = almeno una recensione "
          "negli ultimi 12 mesi; zona centrale definita da GovernAI con i quartieri Inside Airbnb (vedi colonna)", area=AREA)
    e = erp(t_fed)
    salva(e, "04b_erp_indicatori", "Federcasa (memoria Camera 19.5.2026); Camera, tema Politiche abitative; Il Sole 24 Ore; OCSE PH4.2",
          URL_FEDERCASA, "cifre trascritte; nessuna serie regionale ufficiale dello stock ERP e delle graduatorie; le fonti "
          "danno totali diversi (797.000-980.000)", area=AREA)
    tf = eurostat("ilc_lvho02", since="2024", geo=["IT", "EU27_2020", "DE", "FR", "ES", "NL", "AT"], tenure="RENT_FR",
                  rskpovth="TOTAL", hhcomp="TOTAL", unit="PC")
    salva(tf, "04b_affitto_ridotto_o_gratuito_ue", "Eurostat ilc_lvho02", tf.attrs["url"],
          "quota di popolazione in affitto a canone ridotto o gratuito (include alloggi ceduti da familiari: non è solo ERP)", area=AREA)
    ov = eurostat("ilc_lvho07d", since="2015", geo=["IT", "EU27_2020"])
    salva(ov, "04b_sovraccarico_per_urbanizzazione", "Eurostat ilc_lvho07d", ov.attrs["url"],
          "costo abitativo oltre il 40% del reddito disponibile; DEG1 città, DEG2 piccole città e periferie, DEG3 aree rurali", area=AREA)
    st = studenti()
    salva(st, "04b_studenti_fuori_sede", "MUR-USTAT, Iscritti per ateneo, residenza e sede del corso, a.a. 2025/26", URL_USTAT,
          "fuori provincia = provincia di residenza diversa da quella della sede del corso (include i pendolari); esclusi gli "
          "atenei telematici (non presenti nel file); prime 20 province per fuori sede", area=AREA)
    posti = pd.DataFrame([{"dato": "Posti letto attivati con il Piano housing MUR (settembre 2026)", "valore": 63200,
                           "nota": "di cui circa 33.000 realizzati; circa 30.000 con atti d'obbligo sottoscritti (CDP)"},
                          {"dato": "Target PNRR M4C1 Riforma 1.7", "valore": 60000, "nota": "entro giugno 2026"}])
    salva(posti, "04b_posti_letto_pnrr", "MUR, comunicato 2.9.2026", URL_MUR_HOUSING, "trascritto dal comunicato", area=AREA)

    pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
    print(citta.to_string(index=False)); print(regioni.to_string(index=False)); print(sg.to_string(index=False))
    print(capol.to_string(index=False)); print(gii6.to_string(index=False)); print(t16.to_string(index=False))
    print(reg_v.to_string(index=False)); print(tipi_v.to_string(index=False))
    print(prov_v.head(10).to_string(index=False)); print(prov_v.tail(10).to_string(index=False))
    print(ab.to_string(index=False)); print(e.to_string(index=False)); print(st.to_string(index=False))
    print(tf[["geo", "time", "valore"]].to_string(index=False))
    print(ov[ov.time.isin(["2015", "2024", "2025"])][["geo", "deg_urb", "time", "valore"]].to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
