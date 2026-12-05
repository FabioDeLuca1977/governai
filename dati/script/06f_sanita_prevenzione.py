"""Area 06 (Salute), secondo giro sull'equità: dove abiti conta anche per la prevenzione.

Che cosa fa. Raccoglie e confronta i dati su:
  1. screening oncologici (mammella, cervice, colon-retto): test dentro i programmi pubblici e test fatti
     «su iniziativa spontanea» (di tasca propria o fuori programma) per regione, sorveglianza PASSI 2019-2023;
     confronto UE dei programmi (Eurostat hlth_ps_scre);
  2. vaccinazioni: antinfluenzale over 65 per regione 2014/15-2023/24 e UE (Eurostat hlth_ps_immu);
     vaccini a 24 mesi (polio, morbillo) per regione 2023; cifre nazionali HPV 2024;
  3. mortalità per titolo di studio e regione, 30-69 anni (ISTAT, 2019-2022); mortalità evitabile e speranza
     di vita per provincia (ISTAT, BES dei territori, edizione 2026); speranza di vita per regione europea (Eurostat);
  4. stili di vita per regione (fumo ISTAT 2025; eccesso di peso, sedentarietà, alcol a rischio ISTAT 2023 da
     Osservasalute 2025) e per titolo di studio, Italia e UE (Eurostat EHIS 2019);
  5. spesa per prevenzione sulla spesa sanitaria corrente, Italia e UE (Eurostat hlth_sha11_hc, HC.6);
  6. stime GovernAI: donne senza mammografia per regione, quanti test servono per portare le regioni indietro a un
     obiettivo, costo indicativo di screening, antinfluenzale e HPV.

Fonti trascritte a mano (tabelle in PDF, valori copiati senza modifiche):
  - Osservatorio nazionale sulla salute nelle regioni italiane, Rapporto Osservasalute 2025, capitoli
    «Prevenzione» e «Fattori di rischio» (dati Ministero della salute, PASSI-ISS, ISTAT);
  - Ministero della salute, commento tecnico coperture HPV al 31/12/2024;
  - ONS, monitoraggio 2025 (via Quotidiano Sanità), ISTAT Fattori di rischio 2025, altre cifre in
    06f_cifre_trascritte con fonte e URL.

Esecuzione (dalla cartella dati/script):  PYTHONIOENCODING=utf-8 python 06f_sanita_prevenzione.py
Scrive dati/serie/06f_*.csv e le registra in _registro_06f.csv; i PDF sono in dati/raw/06f_*.
"""
from __future__ import annotations

import sys

import pandas as pd
import requests

from fonti import HEADERS, RAW, SERIE, eurostat, istat, salva, scarica

AREA = "06f"

URL_OSS_PREV = "https://osservatoriosullasalute.it/wp-content/uploads/2025/12/ro-2025-prevenzione.pdf"
URL_OSS_FR = "https://osservatoriosullasalute.it/wp-content/uploads/2025/12/ro-2025-fattori-di-rischio.pdf"
URL_HPV = "https://www.epicentro.iss.it/Hpv/pdf/commento_tecnico_cv_hpv_2024%20rev18_09.pdf"
URL_ISTAT_FR = ("https://www.istat.it/wp-content/uploads/2026/04/"
                "Report_Fattori-di-rischio-per-la-salute-peso-sedentarieta-fumo-e-alcol_Anno-2025.pdf")
URL_ONS_QS = ("https://www.quotidianosanita.it/studi-e-analisi/screening-oncologici-2025-pi-di-un-italiano-su-2-non-"
              "aderisce-migliora-la-mammografia-e-frena-lo-screening-cervicale-resta-il-divario-nord-sud/")
URL_FLU_QS = ("https://www.quotidianosanita.it/studi-e-analisi/influenza-anziani-sempre-pi-scettici-sui-vaccini-ma-"
              "crescono-le-coperture-nella-popolazione-generale-mentre-permangono-ampie-differenze-regionali-ecco-i-nuovi-dati/")
URL_CV2024_QS = "https://www.quotidianosanita.it/?p=148022"
URL_PASSI_CCR = "https://www.epicentro.iss.it/passi/dati/ScreeningColorettale"
URL_RGS_QS = "https://www.quotidianosanita.it/?p=143752"
FONTE_OSS = "Osservasalute 2025 (Università Cattolica), cap. Prevenzione"
FONTE_OSS_FR = "Osservasalute 2025 (Università Cattolica), cap. Fattori di rischio, dati ISTAT AVQ 2023"

# Regioni con codice NUTS 2 e ripartizione (stesso ordine di 06b)
REGIONI = [
    ("Piemonte", "ITC1", "Nord"), ("Valle d'Aosta", "ITC2", "Nord"), ("Lombardia", "ITC4", "Nord"),
    ("PA Bolzano", "ITH1", "Nord"), ("PA Trento", "ITH2", "Nord"), ("Veneto", "ITH3", "Nord"),
    ("Friuli-Venezia Giulia", "ITH4", "Nord"), ("Liguria", "ITC3", "Nord"), ("Emilia-Romagna", "ITH5", "Nord"),
    ("Toscana", "ITI1", "Centro"), ("Umbria", "ITI2", "Centro"), ("Marche", "ITI3", "Centro"), ("Lazio", "ITI4", "Centro"),
    ("Abruzzo", "ITF1", "Mezzogiorno"), ("Molise", "ITF2", "Mezzogiorno"), ("Campania", "ITF3", "Mezzogiorno"),
    ("Puglia", "ITF4", "Mezzogiorno"), ("Basilicata", "ITF5", "Mezzogiorno"), ("Calabria", "ITF6", "Mezzogiorno"),
    ("Sicilia", "ITG1", "Mezzogiorno"), ("Sardegna", "ITG2", "Mezzogiorno"),
]
NOMI = [r[0] for r in REGIONI]
NUTS = {r[1]: r[0] for r in REGIONI}
RIP = {r[0]: r[2] for r in REGIONI}
ALIAS = {"Valle d’Aosta-Vallée d’Aoste": "Valle d'Aosta", "Valle d'Aosta-Vallée d'Aoste": "Valle d'Aosta",
         "Valle d’Aosta": "Valle d'Aosta", "Bolzano-Bozen": "PA Bolzano", "Trento": "PA Trento",
         "Friuli Venezia Giulia": "Friuli-Venezia Giulia"}
UE_CONFRONTO = ["IT", "EU27_2020", "DE", "FR", "ES", "NL", "SE", "DK", "FI", "AT", "BE", "PT", "IE"]


def _num(s: str) -> float | None:
    return None if s in ("n.d.", "n.r.", "-", "..") else float(s.replace(",", "."))


def _tabella(testo: str, colonne: list[str]) -> pd.DataFrame:
    """Legge una tabella copiata dal PDF: nome della regione seguito da numeri con la virgola."""
    righe = []
    for riga in testo.strip().splitlines():
        parti = riga.split()
        k = next(i for i, p in enumerate(parti) if p[0].isdigit() or p in ("n.d.", "n.r.", "-"))
        nome = " ".join(parti[:k])
        nome = ALIAS.get(nome, nome)
        valori = [_num(p) for p in parti[k:k + len(colonne)]]
        righe.append({"regione": nome, **dict(zip(colonne, valori))})
    return pd.DataFrame(righe)


# --- 1. Screening: programma organizzato e iniziativa spontanea (PASSI) -------------------------------------
# Osservasalute 2025, cap. Prevenzione, Tabelle 1 e 2 dei tre screening (PASSI, quota della fascia bersaglio con
# test nei tempi raccomandati). Colonne copiate: 2019 e 2023. Lombardia non partecipa a PASSI; per il colon-retto
# il Piemonte usa un protocollo diverso (n.d.).
PASSI_2019_2023 = {
    ("mammella", "organizzato"): """
Piemonte 65,0 63,8
Valle d'Aosta 83,3 53,3
Lombardia n.d. n.d.
Bolzano-Bozen 68,8 59,4
Trento 78,4 77,1
Veneto 68,7 67,5
Friuli-Venezia Giulia 71,5 69,5
Liguria 66,7 63,2
Emilia-Romagna 77,3 76,0
Toscana 78,5 70,7
Umbria 75,0 76,6
Marche 51,7 49,3
Lazio 54,0 46,6
Abruzzo 41,9 32,5
Molise 29,7 49,2
Campania 30,6 28,6
Puglia 33,4 46,8
Basilicata 75,4 34,0
Calabria 34,4 11,4
Sicilia 50,7 45,9
Sardegna 52,5 39,0
Italia 56,7 52,9""",
    ("mammella", "spontaneo"): """
Piemonte 12,5 13,4
Valle d'Aosta 2,8 16,9
Lombardia n.d. n.d.
Bolzano-Bozen 10,9 15,6
Trento 4,1 3,8
Veneto 17,8 21,0
Friuli-Venezia Giulia 19,4 20,4
Liguria 18,7 21,3
Emilia-Romagna 7,8 10,5
Toscana 7,5 9,6
Umbria 13,7 9,4
Marche 40,4 31,3
Lazio 25,2 31,1
Abruzzo 17,1 23,8
Molise 26,4 27,1
Campania 25,0 36,2
Puglia 30,6 18,4
Basilicata 4,2 12,8
Calabria 22,9 36,6
Sicilia 9,4 13,3
Sardegna 14,9 21,5
Italia 17,9 20,9""",
    ("cervice", "organizzato"): """
Piemonte 66,5 60,1
Valle d'Aosta 84,2 36,0
Lombardia n.d. n.d.
Bolzano-Bozen 64,7 55,9
Trento 62,7 64,2
Veneto 61,5 53,5
Friuli-Venezia Giulia 69,4 70,8
Liguria 39,7 43,3
Emilia-Romagna 73,0 63,4
Toscana 74,3 67,0
Umbria 68,5 73,3
Marche 50,5 41,9
Lazio 43,6 33,9
Abruzzo 41,9 29,2
Molise 26,3 29,6
Campania 27,0 20,5
Puglia 35,4 52,8
Basilicata 63,5 38,1
Calabria 36,0 14,5
Sicilia 51,3 39,6
Sardegna 60,3 43,5
Italia 52,3 45,9""",
    ("cervice", "spontaneo"): """
Piemonte 19,3 19,0
Valle d'Aosta 1,4 49,8
Lombardia n.d. n.d.
Bolzano-Bozen 25,2 28,0
Trento 19,3 15,8
Veneto 26,6 29,0
Friuli-Venezia Giulia 23,4 19,4
Liguria 43,6 42,8
Emilia-Romagna 17,0 18,3
Toscana 16,1 16,5
Umbria 20,3 13,5
Marche 32,8 39,1
Lazio 44,2 49,2
Abruzzo 29,7 35,4
Molise 30,8 46,3
Campania 39,1 49,2
Puglia 40,5 24,4
Basilicata 11,8 15,7
Calabria 24,5 42,3
Sicilia 18,3 27,9
Sardegna 15,7 23,0
Italia 28,3 31,2""",
    ("colon-retto", "organizzato"): """
Piemonte n.d. n.d.
Valle d'Aosta 69,5 63,4
Lombardia n.d. n.d.
Bolzano-Bozen 54,3 49,7
Trento 62,2 52,2
Veneto 70,2 68,0
Friuli-Venezia Giulia 67,4 67,1
Liguria 41,6 46,6
Emilia-Romagna 61,8 59,6
Toscana 64,6 54,1
Umbria 56,9 52,8
Marche 54,4 43,8
Lazio 40,8 35,8
Abruzzo 29,2 23,6
Molise 17,7 35,2
Campania 24,0 16,2
Puglia 3,9 18,1
Basilicata 58,2 33,4
Calabria 4,3 2,3
Sicilia 33,7 25,2
Sardegna 35,7 30,7
Italia 42,2 38,7""",
    ("colon-retto", "spontaneo"): """
Piemonte n.d. n.d.
Valle d'Aosta 0,0 6,4
Lombardia n.d. n.d.
Bolzano-Bozen 12,9 9,9
Trento 4,3 4,8
Veneto 6,2 5,6
Friuli-Venezia Giulia 6,0 5,3
Liguria 6,1 5,4
Emilia-Romagna 4,6 7,6
Toscana 5,1 6,2
Umbria 9,8 5,0
Marche 7,1 12,7
Lazio 11,6 12,5
Abruzzo 10,1 8,7
Molise 7,2 10,5
Campania 9,5 11,8
Puglia 5,4 5,1
Basilicata 2,3 8,7
Calabria 4,2 11,9
Sicilia 4,8 3,0
Sardegna 8,1 7,8
Italia 7,0 7,9""",
}


def screening_passi() -> pd.DataFrame:
    parti = []
    for (esame, canale), testo in PASSI_2019_2023.items():
        t = _tabella(testo, ["2019", "2023"]).melt(id_vars="regione", var_name="anno", value_name="pct")
        t["esame"], t["canale"] = esame, canale
        parti.append(t)
    lungo = pd.concat(parti)
    largo = lungo.pivot_table(index=["esame", "regione", "anno"], columns="canale", values="pct").reset_index()
    largo["totale"] = largo["organizzato"] + largo["spontaneo"]
    largo["senza_test"] = 100 - largo["totale"]  # [Stima] quota della fascia bersaglio senza test nei tempi
    largo["quota_spontaneo_sul_totale"] = (largo["spontaneo"] / largo["totale"] * 100).round(1)
    largo["ripartizione"] = largo["regione"].map(RIP).fillna("Italia")
    salva(largo, "06f_screening_passi_regioni", f"{FONTE_OSS}, Tabelle 1-2 di mammella, cervice e colon-retto (PASSI)",
          URL_OSS_PREV, "% fascia bersaglio con test nei tempi raccomandati, dentro i programmi (organizzato) o fuori "
          "(spontaneo); mammella 50-69 anni ultimi 2 anni, cervice 25-64 ultimi 3-5 anni, colon-retto 50-69 (SOF 2 anni "
          "o endoscopia 5 anni). senza_test = 100 - organizzato - spontaneo (stima GovernAI). Lombardia non in PASSI", area=AREA)
    return largo


def screening_ue() -> None:
    d = eurostat("hlth_ps_scre", since="2010", geo=UE_CONFRONTO)
    d = d.drop(columns=["freq"])
    salva(d, "06f_screening_programmi_ue", "Eurostat hlth_ps_scre", d.attrs["url"],
          "% donne nella fascia bersaglio con test negli ultimi 2 anni (mammella, C50) o 3 anni (cervice, C53); "
          "source PRG = dati dei programmi, SRV = indagine. Serie storica chiusa al 2020-2021", area=AREA)


# --- 2. Vaccinazioni --------------------------------------------------------------------------------------
# Osservasalute 2025, cap. Prevenzione, Tabella 2 copertura antinfluenzale 65+ per regione, stagioni 2014/15-2023/24
# (Ministero della salute, aggiornamento agosto 2024)
FLU65 = """
Piemonte 46,3 46,9 48,2 47,9 49,0 51,0 62,4 55,4 54,3 51,0
Valle d'Aosta 43,5 42,2 44,4 44,1 45,2 45,4 52,6 49,3 45,9 44,3
Lombardia 46,3 47,7 47,5 47,7 48,2 49,9 60,6 56,0 55,3 53,4
Bolzano-Bozen 36,6 37,8 37,3 35,3 38,3 32,5 41,1 36,1 38,7 39,9
Trento 51,9 50,2 53,2 53,5 54,8 55,2 65,9 46,5 54,8 53,4
Veneto 53,4 54,0 55,8 55,1 55,6 53,9 59,6 51,8 54,7 51,6
Friuli-Venezia Giulia 49,0 51,1 54,1 55,7 57,7 60,7 66,5 60,3 58,3 55,7
Liguria 46,6 45,7 47,3 50,1 50,1 53,0 68,4 55,8 53,7 54,5
Emilia-Romagna 50,0 51,9 52,7 53,3 54,7 57,4 70,1 65,1 62,3 59,4
Toscana 49,9 52,2 54,8 55,3 56,0 56,4 65,5 58,4 58,9 57,9
Umbria 61,8 62,8 63,1 63,4 64,8 64,3 77,4 68,8 68,7 65,8
Marche 46,2 50,1 51,0 50,0 51,6 56,9 65,0 62,8 55,1 56,1
Lazio 49,5 51,0 51,5 51,8 52,3 52,7 67,7 61,2 60,2 57,5
Abruzzo 38,5 45,7 48,6 49,1 52,4 55,3 64,1 64,2 62,5 48,5
Molise 49,0 43,8 52,4 61,0 61,7 65,4 62,3 50,7 52,8 52,8
Campania 52,9 52,8 56,7 57,4 60,3 62,1 66,1 58,1 53,9 45,0
Puglia 48,6 50,8 57,4 59,4 51,4 51,4 61,1 58,2 56,7 53,1
Basilicata 45,6 47,9 49,8 53,2 66,6 60,7 56,4 68,5 66,3 58,9
Calabria 53,3 51,7 57,9 61,2 59,8 61,8 79,0 62,9 62,1 54,9
Sicilia 47,4 49,5 52,9 54,3 53,0 59,4 75,3 63,7 58,9 54,3
Sardegna 40,6 40,0 41,6 44,0 46,5 46,2 61,0 41,2 37,3 35,7
Italia 48,6 49,9 52,0 52,7 53,1 54,6 65,3 58,1 56,7 53,3"""
STAGIONI = [f"{a}/{str(a + 1)[2:]}" for a in range(2014, 2024)]

# Osservasalute 2025, cap. Prevenzione, Tabella 1 coperture a 24 mesi per antigene e regione, anno 2023 (coorte 2021).
# Ordine colonne nel PDF: polio, difterite, tetano, pertosse, epatite B, Hib, morbillo, parotite, rosolia, varicella,
# meningococco C, pneumococco. Si copiano polio (proxy dell'esavalente), morbillo, varicella e pneumococco.
VACC24 = """
Piemonte 94,50 95,77 94,47 93,81 90,75
Valle d'Aosta 95,01 95,01 94,33 93,39 94,74
Lombardia 96,78 96,67 96,71 96,12 94,27
Bolzano-Bozen 85,28 85,34 83,81 83,38 78,39
Trento 96,02 95,95 96,11 95,56 92,08
Veneto 95,49 95,35 95,30 94,62 96,26
Friuli-Venezia Giulia 97,97 97,87 96,98 96,39 92,59
Liguria 93,64 94,03 91,61 90,70 91,49
Emilia-Romagna 97,42 97,28 97,28 96,44 94,03
Toscana 97,70 98,02 97,33 96,43 93,42
Umbria 97,28 97,18 96,47 95,23 94,70
Marche 92,82 93,34 92,04 90,73 88,71
Lazio 94,93 94,82 95,75 94,91 94,38
Abruzzo 96,67 96,78 94,59 93,09 92,93
Molise 95,14 96,33 95,45 95,14 93,21
Campania 96,33 96,28 95,98 93,72 87,44
Puglia 90,36 90,31 90,01 89,55 87,38
Basilicata 95,41 95,31 92,42 91,41 93,80
Calabria 93,40 93,42 92,43 92,03 89,89
Sicilia 89,44 89,42 90,79 90,12 84,81
Sardegna 91,82 91,78 91,96 91,40 90,19
Italia 94,76 94,83 94,64 93,76 91,57"""


def vaccinazioni() -> pd.DataFrame:
    f = _tabella(FLU65, STAGIONI)
    f["ripartizione"] = f["regione"].map(RIP).fillna("Italia")
    f["variazione_2019_20_2023_24"] = (f["2023/24"] - f["2019/20"]).round(1)
    salva(f, "06f_antinfluenzale_65_regioni", f"{FONTE_OSS}, Tabella 2 influenza 65+ (Ministero della salute)",
          URL_OSS_PREV, "% persone di 65 anni e più vaccinate, per stagione; obiettivo minimo 75%, ottimale 95%. "
          "Stagione 2024/25 solo nazionale ed estremi in 06f_cifre_trascritte", area=AREA)
    # La tabella PDF ha 12 colonne; qui si legge l'ordine corretto prendendo le colonne 1, 6, 7, 10, 12
    v = _tabella(VACC24, ["polio", "hib", "morbillo", "varicella", "pneumococco"])
    v = v.rename(columns={"hib": "hib_controllo"})
    salva(v, "06f_vaccini_24mesi_regioni", f"{FONTE_OSS}, Tabella 1 coperture a 24 mesi 2023 (Ministero della salute)",
          URL_OSS_PREV, "% bambini vaccinati a 24 mesi, anno 2023 (coorte 2021); soglia 95%. Copiate le colonne "
          "polio, Hib (solo controllo), morbillo, varicella, pneumococco; 2024 solo estremi in 06f_cifre_trascritte", area=AREA)
    d = eurostat("hlth_ps_immu", since="2015").drop(columns=["freq", "unit"])
    salva(d, "06f_antinfluenzale_65_ue", "Eurostat hlth_ps_immu", d.attrs["url"],
          "% persone di 65 anni e più vaccinate contro l'influenza, tutti i paesi", area=AREA)
    return f


# --- 3. Mortalità e speranza di vita -------------------------------------------------------------------------

def _nomi_istat() -> dict[str, str]:
    r = requests.get("https://esploradati.istat.it/SDMXWS/rest/codelist/IT1/CL_ITTER107", timeout=240,
                     headers={**HEADERS, "Accept": "application/vnd.sdmx.structure+json;version=1.0"})
    r.raise_for_status()
    codici = r.json()["data"]["codelists"][0]["codes"]
    return {c["id"]: (c.get("names", {}).get("it") or c.get("name")) for c in codici}


def mortalita_istruzione() -> pd.DataFrame:
    d = istat("39_1_DF_DCIS_IND_MORT_EDU_1", chiave="A..STMRATE..Y30-69..", timeout=300)
    d = d[d.CAUSE_DEATH.astype(str).isin(["99", "2", "7"])]
    t = d.pivot_table(index=["REF_AREA", "SEX", "CAUSE_DEATH", "TIME_PERIOD"], columns="EDU_LEV_HIGHEST",
                      values="OBS_VALUE").reset_index()
    t = t.rename(columns={"LSE": "fino_licenza_media", "USE_IF": "diploma", "BL_ML_RDD": "laurea", "ALL": "totale",
                          "NP": "non_noto", "CAUSE_DEATH": "causa", "TIME_PERIOD": "anno", "SEX": "sesso"})
    t["causa"] = t["causa"].astype(str).map({"99": "tutte le cause", "2": "tumori", "7": "sistema circolatorio"})
    t["rapporto_bassa_laurea"] = (t["fino_licenza_media"] / t["laurea"]).round(2)  # [Stima]
    t["eccesso_bassa_vs_laurea"] = (t["fino_licenza_media"] - t["laurea"]).round(1)
    nomi = {**{k: v for k, v in NUTS.items()}, "IT": "Italia", "ITC": "Nord-ovest", "ITD": "Nord-est", "ITE": "Centro",
            "ITF": "Sud", "ITG": "Isole", "ITD1": "PA Bolzano", "ITD2": "PA Trento", "ITD3": "Veneto",
            "ITD4": "Friuli-Venezia Giulia", "ITD5": "Emilia-Romagna", "ITE1": "Toscana", "ITE2": "Umbria",
            "ITE3": "Marche", "ITE4": "Lazio"}
    t.insert(0, "territorio", t["REF_AREA"].map(nomi).fillna(t["REF_AREA"]))
    salva(t, "06f_mortalita_istruzione_regioni", "ISTAT, Indicatori di disuguaglianza nella mortalità per titolo di "
          "studio (flusso 39_1_DF_DCIS_IND_MORT_EDU_1)", d.attrs.get("url", ""),
          "Tassi standardizzati di mortalità 30-69 anni per 10.000, per titolo di studio, regione (codici NUTS 2010: "
          "ITD = Nord-est, ITE = Centro), sesso e causa; rapporto e differenza tra fino alla licenza media e laurea "
          "calcolati da GovernAI", area=AREA)
    return t


def bes_province() -> pd.DataFrame:
    d = istat("DF_BES_TERRIT_1", timeout=300)
    d = d[d.SEX.eq("T") & d.DATA_TYPE.isin(["01SAL001", "01SAL020"])]
    ultimo = d.groupby("DATA_TYPE").TIME_PERIOD.transform("max")
    d = d[d.TIME_PERIOD.eq(ultimo) | d.TIME_PERIOD.isin([2019])]
    t = d.pivot_table(index="REF_AREA", columns=["DATA_TYPE", "TIME_PERIOD"], values="OBS_VALUE")
    t.columns = [f"{'speranza_vita' if a == '01SAL001' else 'mortalita_evitabile_0_74_per10000'}_{b}" for a, b in t.columns]
    t = t.reset_index()
    nomi = _nomi_istat()
    t.insert(1, "territorio", t["REF_AREA"].map(nomi))
    t.insert(2, "livello", t["REF_AREA"].str.len().map({2: "Italia", 3: "ripartizione", 4: "regione", 5: "provincia"}))
    salva(t, "06f_bes_province", "ISTAT, BES dei territori edizione 2026 (flusso DF_BES_TERRIT_1, dominio Salute)",
          d.attrs.get("url", ""), "Speranza di vita alla nascita (anni) e mortalità evitabile 0-74 anni (tasso "
          "standardizzato per 10.000) per provincia; ultimo anno disponibile e 2019", area=AREA)
    return t


def speranza_vita_ue() -> None:
    d = eurostat("demo_r_mlifexp", since="2019", sex="T", age="Y_LT1", unit="YR").drop(columns=["freq", "unit", "age", "sex"])
    d = d[d.geo.str.len() == 4]
    salva(d, "06f_speranza_vita_nuts2_ue", "Eurostat demo_r_mlifexp", d.attrs["url"],
          "Speranza di vita alla nascita (anni) per regione NUTS 2 dell'UE e dei paesi associati", area=AREA)


# --- 4. Stili di vita ------------------------------------------------------------------------------------
# Osservasalute 2025, cap. Fattori di rischio (ISTAT AVQ 2023): sovrappeso e obesità 18+ (Tab. 1 eccesso ponderale,
# colonne Totale), persone di 3 anni e più che non praticano né sport né attività fisica (Tab. 3 attività fisica,
# colonna «Nessuno sport»), almeno un comportamento di consumo di alcol a rischio 11+ (Tab. 4 alcol, colonna Totale).
STILI_2023 = """
Piemonte 31,7 10,3 30,2 19,2
Valle d'Aosta 32,3 8,3 26,2 23,7
Lombardia 32,7 11,0 26,3 16,1
Bolzano-Bozen 29,1 9,3 12,8 21,2
Trento 29,4 9,4 16,1 15,8
Veneto 34,1 11,3 24,0 18,9
Friuli-Venezia Giulia 33,8 12,3 24,0 19,4
Liguria 30,0 10,6 31,1 14,3
Emilia-Romagna 36,0 12,6 26,8 17,5
Toscana 32,2 10,1 30,5 16,5
Umbria 34,4 12,4 32,6 15,4
Marche 29,9 12,4 30,5 13,6
Lazio 35,8 10,7 32,4 13,4
Abruzzo 33,3 11,1 32,3 15,7
Molise 36,4 14,9 40,2 17,9
Campania 38,7 13,1 53,1 11,4
Puglia 37,5 15,0 49,7 11,7
Basilicata 37,9 14,2 54,2 14,2
Calabria 38,7 12,6 48,5 13,3
Sicilia 36,8 13,5 52,7 9,0
Sardegna 31,0 10,1 35,9 16,4
Italia 34,6 11,8 35,0 .."""


def stili_vita() -> None:
    s = _tabella(STILI_2023, ["sovrappeso_18piu", "obesi_18piu", "sedentari_3piu", "alcol_rischio_11piu"])
    s["eccesso_peso_18piu"] = s["sovrappeso_18piu"] + s["obesi_18piu"]
    # Fumo: ISTAT AVQ, flusso 83_63_DF_DCCV_AVQ_PERSONE_204, fumatori 14+ per regione, ultimi anni (scaricato)
    try:
        f = istat("83_63_DF_DCCV_AVQ_PERSONE_204", chiave="A..14_FUMO_SI.HSC....", since="2019", timeout=300)
        f = f[f.REF_AREA.isin(list(NUTS) + ["IT", "ITD1", "ITD2", "ITD3", "ITD4", "ITD5", "ITE1", "ITE2", "ITE3", "ITE4"])]
        nomi = {**NUTS, "IT": "Italia", "ITD1": "PA Bolzano", "ITD2": "PA Trento", "ITD3": "Veneto",
                "ITD4": "Friuli-Venezia Giulia", "ITD5": "Emilia-Romagna", "ITE1": "Toscana", "ITE2": "Umbria",
                "ITE3": "Marche", "ITE4": "Lazio"}
        fp = f.assign(regione=f.REF_AREA.map(nomi)).pivot_table(index="regione", columns="TIME_PERIOD", values="OBS_VALUE")
        fp.columns = [f"fumatori_14piu_{c}" for c in fp.columns]
        s = s.merge(fp.reset_index(), on="regione", how="left")
        url_fumo = f.attrs.get("url", "")
    except Exception as e:  # il servizio ISTAT è lento: la serie resta senza fumo ma il resto si salva
        print(f"attenzione: fumo ISTAT non scaricato ({e.__class__.__name__})")
        url_fumo = ""
    s["ripartizione"] = s["regione"].map(RIP).fillna("Italia")
    salva(s, "06f_stili_vita_regioni", f"{FONTE_OSS_FR}; fumo ISTAT AVQ flusso 83_63_DF_DCCV_AVQ_PERSONE_204",
          f"{URL_OSS_FR} ; {url_fumo}", "% persone: sovrappeso e obese 18+, sedentarie (né sport né attività fisica) 3+, "
          "almeno un comportamento di consumo di alcol a rischio 11+ (2023, Osservasalute su ISTAT); fumatori 14+ "
          "per anno (ISTAT, scaricato)", area=AREA)
    # Confronto UE per titolo di studio, EHIS 2019, 15-64 anni (la fascia 25-64 non c'è nel 2019)
    parti = []
    for ds, dim, cod, nome in [("hlth_ehis_sk1e", "smoking", "SM_DAY", "fumatori quotidiani"),
                               ("hlth_ehis_bm1e", "bmi", "BMI_GE30", "obesi"),
                               ("hlth_ehis_pe9e", "physact", "MV_AERO", "attività aerobica raccomandata")]:
        x = eurostat(ds, geo=["IT", "EU27_2020", "DE", "FR", "ES", "SE", "NL"], sex="T", age="Y15-64", **{dim: cod})
        x = x[x.time == "2019"].drop(columns=["freq", "unit", dim])
        x["indicatore"], x["dataset"] = nome, ds
        parti.append(x)
    u = pd.concat(parti)
    salva(u, "06f_stili_vita_istruzione_ue", "Eurostat EHIS 2019: hlth_ehis_sk1e, hlth_ehis_bm1e, hlth_ehis_pe9e",
          parti[0].attrs.get("url", ""), "% persone 15-64 anni per titolo di studio ISCED (ED0-2 fino alla licenza "
          "media, ED3_4 diploma, ED5-8 laurea): fumatori quotidiani, obesi (BMI 30+), attività aerobica di almeno "
          "150 minuti a settimana", area=AREA)


# --- 5. Spesa per prevenzione --------------------------------------------------------------------------------

def spesa_prevenzione() -> None:
    d = eurostat("hlth_sha11_hc", since="2015", icha11_hc="HC6", unit=["PC_CHE", "EUR_HAB", "MIO_EUR"],
                 geo=UE_CONFRONTO).drop(columns=["freq", "icha11_hc"])
    salva(d, "06f_spesa_prevenzione_ue", "Eurostat hlth_sha11_hc (HC.6 Servizi di prevenzione)", d.attrs["url"],
          "Spesa per prevenzione (HC.6, conti SHA): % della spesa sanitaria corrente, euro per abitante, milioni. "
          "Non coincide con la macroarea LEA «prevenzione collettiva e sanità pubblica» (5% del fabbisogno), che "
          "comprende anche veterinaria, sicurezza alimentare e luoghi di lavoro", area=AREA)


# --- 6. Cifre trascritte -----------------------------------------------------------------------------------
CIFRE = [
    # Osservatorio nazionale screening, monitoraggio 2025 (inviti 2025, adesioni al 30/4/2026)
    ("ONS 2025, inviti a tutti gli screening (anche fasce estese)", 17717331, "persone", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, adesioni a tutti gli screening", 7514527, "persone", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, mammella 50-69: estensione degli inviti Italia", 96.1, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, mammella 50-69: estensione Sud e Isole", 85.6, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, mammella 50-69: estensione Calabria (minimo)", 33.1, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, mammella 50-69: adesione corretta Italia", 58.4, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, mammella 50-69: adesione Nord", 66.0, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, mammella 50-69: adesione Sud e Isole", 47.9, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, mammella 50-69: adesione Calabria (minimo)", 39.4, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, mammella 50-69: adesione PA Trento (massimo)", 78.7, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, cervice 25-64: adesione Italia", 43.5, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, cervice 25-64: adesione Sud e Isole", 37.0, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, cervice 25-64: adesione Calabria (minimo)", 16.7, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, cervice 25-64: adesione Friuli-Venezia Giulia (massimo)", 72.0, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, colon-retto 50-69: persone invitate", 8249833, "persone", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, colon-retto 50-69: estensione Sud e Isole", 91.0, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, colon-retto 50-69: adesione Italia", 35.8, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, colon-retto 50-69: adesione Nord", 47.2, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, colon-retto 50-69: adesione Centro", 31.1, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, colon-retto 50-69: adesione Sud e Isole", 22.1, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, colon-retto 50-69: adesione Calabria (minimo)", 6.4, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, colon-retto 50-69: adesione Veneto (massimo)", 65.3, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, colon-retto 70-74 (fuori LEA): estensione", 44.0, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    ("ONS 2025, mammella 70-74 (fuori LEA): estensione", 50.3, "%", "2025", "ONS via Quotidiano Sanità", URL_ONS_QS),
    # PASSI colon-retto 2023-2024
    ("PASSI 2023-2024, colon-retto 50-69 nei tempi: totale", 47, "%", "2023-2024", "ISS PASSI", URL_PASSI_CCR),
    ("PASSI 2023-2024, colon-retto 50-69: dentro i programmi", 39, "%", "2023-2024", "ISS PASSI", URL_PASSI_CCR),
    ("PASSI 2023-2024, colon-retto: adesione tra chi non ha ricevuto lettera né consiglio", 5, "%", "2023-2024", "ISS PASSI", URL_PASSI_CCR),
    ("PASSI 2023-2024, colon-retto: fascia bersaglio raggiunta da almeno un intervento di promozione", 67, "%", "2023-2024", "ISS PASSI", URL_PASSI_CCR),
    ("PASSI 2022-2023, mammografia nei programmi: Nord", 67, "%", "2022-2023", FONTE_OSS, URL_OSS_PREV),
    ("PASSI 2022-2023, mammografia nei programmi: Centro", 56, "%", "2022-2023", FONTE_OSS, URL_OSS_PREV),
    ("PASSI 2022-2023, mammografia nei programmi: Sud e Isole", 37, "%", "2022-2023", FONTE_OSS, URL_OSS_PREV),
    ("PASSI 2022-2023, mammografia totale: Nord", 83, "%", "2022-2023", FONTE_OSS, URL_OSS_PREV),
    ("PASSI 2022-2023, mammografia totale: Sud e Isole", 60, "%", "2022-2023", FONTE_OSS, URL_OSS_PREV),
    # HPV
    ("HPV ciclo completo ragazze coorte 2012 (12 anni)", 51.18, "%", "31/12/2024", "Ministero della salute", URL_HPV),
    ("HPV ciclo completo ragazze coorte 2011 (13 anni)", 64.07, "%", "31/12/2024", "Ministero della salute", URL_HPV),
    ("HPV ciclo completo ragazze coorte 2009 (15 anni, riferimento OMS)", 70.58, "%", "31/12/2024", "Ministero della salute", URL_HPV),
    ("HPV ciclo completo ragazzi coorte 2012", 44.65, "%", "31/12/2024", "Ministero della salute", URL_HPV),
    ("HPV ciclo completo ragazzi coorte 2011", 55.80, "%", "31/12/2024", "Ministero della salute", URL_HPV),
    ("HPV: regioni che raggiungono il 95% in almeno una coorte", 0, "regioni", "31/12/2024", "Ministero della salute", URL_HPV),
    # Influenza 2024/25 e vaccini 2024
    ("Antinfluenzale 65+ stagione 2024/25: Italia", 52.5, "%", "2024/25", "Ministero della salute via Quotidiano Sanità", URL_FLU_QS),
    ("Antinfluenzale 65+ stagione 2024/25: Umbria (massimo)", 64.1, "%", "2024/25", "Ministero della salute via Quotidiano Sanità", URL_FLU_QS),
    ("Antinfluenzale 65+ stagione 2024/25: Calabria", 44.3, "%", "2024/25", "Ministero della salute via Quotidiano Sanità", URL_FLU_QS),
    ("Antinfluenzale 65+ stagione 2024/25: Sardegna", 37.6, "%", "2024/25", "Ministero della salute via Quotidiano Sanità", URL_FLU_QS),
    ("Antinfluenzale 65+ stagione 2024/25: PA Bolzano (minimo)", 33.4, "%", "2024/25", "Ministero della salute via Quotidiano Sanità", URL_FLU_QS),
    ("Morbillo 24 mesi, anno 2024 (coorte 2022): Italia", 94.77, "%", "2024", "Ministero della salute via Quotidiano Sanità", URL_CV2024_QS),
    ("Morbillo 24 mesi, anno 2024: Sicilia (minimo)", 87.98, "%", "2024", "Ministero della salute via Quotidiano Sanità", URL_CV2024_QS),
    ("Morbillo 24 mesi, anno 2024: Molise (massimo)", 98.11, "%", "2024", "Ministero della salute via Quotidiano Sanità", URL_CV2024_QS),
    ("Polio 24 mesi, anno 2024: Sicilia (minimo)", 85.13, "%", "2024", "Ministero della salute via Quotidiano Sanità", URL_CV2024_QS),
    ("Casi di morbillo notificati 2024", 1055, "casi", "2024", FONTE_OSS + ", focus morbillo e rosolia", URL_OSS_PREV),
    ("Casi di morbillo 2024 in persone non vaccinate", 85.2, "%", "2024", FONTE_OSS + ", focus morbillo e rosolia", URL_OSS_PREV),
    ("Morbillo seconda dose, Italia", 84.79, "%", "2023", FONTE_OSS + ", focus morbillo e rosolia", URL_OSS_PREV),
    # ISTAT fattori di rischio 2025
    ("ISTAT 2025: sedentari 25+ con al massimo la licenza media", 49.8, "%", "2025", "ISTAT, Fattori di rischio 2025", URL_ISTAT_FR),
    ("ISTAT 2025: sedentari 25+ laureati", 15.0, "%", "2025", "ISTAT, Fattori di rischio 2025", URL_ISTAT_FR),
    ("ISTAT 2025: sedentari 3+ Nord", 20.3, "%", "2025", "ISTAT, Fattori di rischio 2025", URL_ISTAT_FR),
    ("ISTAT 2025: sedentari 3+ Mezzogiorno", 41.2, "%", "2025", "ISTAT, Fattori di rischio 2025", URL_ISTAT_FR),
    ("ISTAT 2025: sedentari 3+ Calabria", 46.0, "%", "2025", "ISTAT, Fattori di rischio 2025", URL_ISTAT_FR),
    ("ISTAT 2025: eccesso di peso 18+ laureati", 35.9, "%", "2025", "ISTAT, Fattori di rischio 2025", URL_ISTAT_FR),
    ("ISTAT 2025: eccesso di peso 18+ fino alla licenza media", 56.4, "%", "2025", "ISTAT, Fattori di rischio 2025", URL_ISTAT_FR),
    ("ISTAT 2025: obesi 18+ laureati", 7.0, "%", "2025", "ISTAT, Fattori di rischio 2025", URL_ISTAT_FR),
    ("ISTAT 2025: eccesso di peso 18+ Mezzogiorno", 49.3, "%", "2025", "ISTAT, Fattori di rischio 2025", URL_ISTAT_FR),
    ("ISTAT 2025: eccesso di peso 18+ Campania", 51.5, "%", "2025", "ISTAT, Fattori di rischio 2025", URL_ISTAT_FR),
    ("ISTAT 2025: fumatori 25-64 laureati", 16.9, "%", "2025", "ISTAT, Fattori di rischio 2025", URL_ISTAT_FR),
    ("ISTAT 2025: fumatori 25-64 con licenza media", 27.8, "%", "2025", "ISTAT, Fattori di rischio 2025", URL_ISTAT_FR),
    ("ISTAT 2025: fumatori 11+ Italia", 18.6, "%", "2025", "ISTAT, Fattori di rischio 2025", URL_ISTAT_FR),
    ("ISTAT 2025: obesi 18+ Italia", 11.6, "%", "2025", "ISTAT, Fattori di rischio 2025", URL_ISTAT_FR),
    ("ISTAT 2025: alcol a rischio 11+ Nord-est", 17.9, "%", "2025", "ISTAT, Fattori di rischio 2025", URL_ISTAT_FR),
    ("ISTAT 2025: alcol a rischio 11+ Isole", 12.1, "%", "2025", "ISTAT, Fattori di rischio 2025", URL_ISTAT_FR),
    # Spesa per prevenzione LEA
    ("Risorse programmate per la prevenzione collettiva (5% del fabbisogno)", 6.0, "mld €", "2024-2025",
     "RGS (A. Adduce), Stati generali della prevenzione, via Quotidiano Sanità 18/6/2025", URL_RGS_QS),
    ("Regioni che non spendono tutta la quota programmata per la prevenzione", 12, "regioni", "2024-2025",
     "RGS (A. Adduce), Stati generali della prevenzione, via Quotidiano Sanità 18/6/2025", URL_RGS_QS),
]


def cifre_trascritte() -> None:
    t = pd.DataFrame(CIFRE, columns=["indicatore", "valore", "unita", "periodo", "fonte", "url"])
    salva(t, "06f_cifre_trascritte", "varie (vedi colonne fonte e url)", "vedi colonna url",
          "Cifre copiate da PDF e pagine web; Quotidiano Sanità riporta dati ONS e del Ministero non scaricabili", area=AREA)


# --- 7. Stime GovernAI ------------------------------------------------------------------------------------
# Ipotesi di costo per persona esaminata, ordine di grandezza da tariffe e letteratura italiana [Stima]:
COSTO_TEST = {"mammella": 80.0, "colon-retto": 45.0, "cervice": 50.0}  # euro: test, inviti, secondo livello medio
OBIETTIVO = {"mammella": 60.0, "colon-retto": 50.0, "cervice": 50.0}   # % della fascia bersaglio nel programma
INTERVALLO = {"mammella": 2, "colon-retto": 2, "cervice": 5}             # anni tra un test e l'altro (HPV ogni 5)
FASCE = {"mammella": (["Y50-54", "Y55-59", "Y60-64", "Y65-69"], "F"),
         "colon-retto": (["Y50-54", "Y55-59", "Y60-64", "Y65-69"], "T"),
         "cervice": (["Y25-29", "Y30-34", "Y35-39", "Y40-44", "Y45-49", "Y50-54", "Y55-59", "Y60-64"], "F")}


def stime() -> None:
    nsg = pd.read_csv(SERIE / "06b_regioni_equita.csv").set_index("regione")
    col = {"mammella": "screening_mammella_pct", "colon-retto": "screening_colon_pct", "cervice": "screening_cervice_pct"}
    righe = []
    for esame, (eta, sesso) in FASCE.items():
        p = eurostat("demo_r_pjangroup", since="2025", sex=sesso, unit="NR", age=eta, geo=[r[1] for r in REGIONI])
        pop = p.groupby("geo").valore.sum().rename(index=NUTS)
        for reg in NOMI:
            attuale = nsg.loc[reg, col[esame]]
            mancano = max(0.0, OBIETTIVO[esame] - attuale) / 100 * pop[reg] / INTERVALLO[esame]
            righe.append({"esame": esame, "regione": reg, "ripartizione": RIP[reg], "popolazione_bersaglio": int(pop[reg]),
                          "copertura_nsg_2024_pct": attuale, "obiettivo_pct": OBIETTIVO[esame],
                          "test_in_piu_anno": round(mancano), "costo_mln_euro_anno": round(mancano * COSTO_TEST[esame] / 1e6, 1)})
    t = pd.DataFrame(righe)
    salva(t, "06f_stima_screening_divario", "Stima GovernAI su NSG 2024 (06b_regioni_equita) e popolazione Eurostat "
          "demo_r_pjangroup 1/1/2025", "", "Test in più l'anno per portare ogni regione all'obiettivo (mammella 60%, "
          "colon-retto 50%, cervice 50% della fascia bersaglio nel programma) e costo con 80 € a mammografia, 45 € a "
          "test del sangue occulto, 50 € a test HPV (inviti e secondo livello medi compresi). Solo ordine di grandezza", area=AREA)
    print(t.groupby("esame")[["test_in_piu_anno", "costo_mln_euro_anno"]].sum())
    print(t.groupby(["esame", "ripartizione"])["costo_mln_euro_anno"].sum())


def main() -> None:
    for url, nome in [(URL_OSS_PREV, "06f_osservasalute_2025_prevenzione.pdf"),
                      (URL_OSS_FR, "06f_osservasalute_2025_fattori_rischio.pdf"),
                      (URL_HPV, "06f_hpv_commento_tecnico_2024.pdf"),
                      (URL_ISTAT_FR, "06f_istat_fattori_rischio_2025.pdf")]:
        try:
            scarica(url, nome)
        except Exception as e:
            print(f"attenzione: {nome} non scaricato ({e.__class__.__name__})")
    passi = screening_passi()
    m = passi[(passi.esame == "mammella") & (passi.anno == "2023") & passi.ripartizione.ne("Italia")].dropna(subset=["organizzato"])
    print("correlazione organizzato-spontaneo, mammella 2023 (regioni):", round(m.organizzato.corr(m.spontaneo), 2))
    print(m.sort_values("senza_test", ascending=False)[["regione", "organizzato", "spontaneo", "senza_test"]].head(6).to_string(index=False))
    screening_ue()
    flu = vaccinazioni()
    print(flu[["regione", "2019/20", "2023/24", "variazione_2019_20_2023_24"]].sort_values("2023/24").head(6).to_string(index=False))
    cifre_trascritte()
    spesa_prevenzione()
    speranza_vita_ue()
    stili_vita()
    stime()
    for f in (mortalita_istruzione, bes_province):  # servizio ISTAT lento: un errore non ferma il resto
        try:
            t = f()
            print(f.__name__, len(t), "righe")
        except Exception as e:
            print(f"attenzione: {f.__name__} non completata ({e.__class__.__name__}: {str(e)[:120]})")


if __name__ == "__main__":
    sys.exit(main())
