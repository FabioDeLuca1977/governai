"""Area 06 (Salute): equità dell'accesso alle cure secondo il reddito. Rinunce, attese, spesa di tasca propria, ticket e agevolazioni fiscali.

Che cosa misura:
1. Rinuncia a cure mediche e dentistiche per quinto di reddito (Eurostat, EU-SILC hlth_silc_08 e hlth_silc_09), Italia,
   UE e tre paesi di confronto, con i motivi: costo, distanza, attesa. Attenzione: per l'Italia la domanda EU-SILC è
   cambiata nel 2017 e i valori prima e dopo non sono confrontabili. Si aggiunge l'indagine EHIS 2019 (hlth_ehis_un1i).
2. Spesa sanitaria di tasca propria (out-of-pocket, HF3) per funzione e quota sul totale di ciascuna funzione
   (Eurostat hlth_sha11_hchf, conti SHA dell'ISTAT).
3. Rinuncia a visite ed esami per regione (ISTAT, Rapporto BES 2026, cap. 12, dati 2025) messa accanto alla quota di
   prenotazioni nei tempi e all'uso della classe P (Agenas, Bollettino liste d'attesa n. 1, gennaio-settembre 2026).
   Tabelle trascritte dai PDF: le tabelle regionali Agenas sono immagini.
4. Spesa sanitaria privata trasmessa al Sistema Tessera Sanitaria per tipo di erogatore e per regione, 2019 e 2023
   (RGS, Il monitoraggio della spesa sanitaria, rapporto n. 11, tab. 3.12 e 3.13, trascritte) e spesa per abitante
   (popolazione Eurostat demo_r_d2jan).
5. Ticket su farmaci e specialistica 2016-2023 (RGS, rapporto n. 11, tab. 3.10, trascritta).
6. Detrazione del 19% per spese sanitarie: spese dichiarate per ventile e per classe di reddito (Dipartimento delle
   finanze, dichiarazioni 2025, anno d'imposta 2024, open data) e stima della detrazione goduta; costo e beneficiari
   delle spese fiscali per la salute (MEF, Rapporto sulle spese fiscali 2025, misure 231-233, trascritte).
7. Protezione finanziaria (OMS Europa, «Can people afford to pay for health care? Italy», 2025, trascritto) e
   libera professione intramuraria (Ministero della salute, Relazione ALPI 2023, Doc. al Parlamento luglio 2025).

Esecuzione: python 06c_sanita_accesso.py   (dalla cartella dati/script; su Windows con PYTHONIOENCODING=utf-8)
Scrive dati/serie/06c_*.csv e li registra in _registro_06c.csv.
"""
from __future__ import annotations

import io
import sys

import pandas as pd
import requests

from fonti import eurostat, salva

AREA = "06c"
GEO = ["IT", "EU27_2020", "ES", "FR", "DE"]
H = {"User-Agent": "Mozilla/5.0 (GovernAI ricerca)"}

URL_BES = "https://www.istat.it/wp-content/uploads/2026/10/12-Qualita-dei-servizi.pdf"
URL_AGENAS = "https://www.regione.piemonte.it/web/media/58983/download"
URL_RGS = ("https://finanze.regione.emilia-romagna.it/documenti-di-finanza/"
           "mef-monitoraggio-spesa-sanitaria-2024-rapporto-11-dic-2024.pdf/@@download/file")
URL_DF = ("https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?tree=2025AAPFTOT02{t}"
          "&export=3&aggiornato=1615465800")
URL_RSF = "https://www.mef.gov.it/ministero/commissioni/red_spe_fis/ (Rapporto 2025, copia in dati/raw/01_mef_rapporto_spese_fiscali_2025.pdf)"
URL_OMS = "https://iris.who.int/server/api/core/bitstreams/66f86dc3-7d83-4745-ace0-c1aacfec6a26/content"
URL_ALPI = "https://www.camera.it/temiap/2025/07/14/OCD177-8245.pdf"

# Regioni: nome, codice NUTS 2 (per la popolazione)
NUTS = {"Piemonte": "ITC1", "Valle d'Aosta": "ITC2", "Liguria": "ITC3", "Lombardia": "ITC4", "Bolzano": "ITH1",
        "Trento": "ITH2", "Veneto": "ITH3", "Friuli-Venezia Giulia": "ITH4", "Emilia-Romagna": "ITH5",
        "Toscana": "ITI1", "Umbria": "ITI2", "Marche": "ITI3", "Lazio": "ITI4", "Abruzzo": "ITF1", "Molise": "ITF2",
        "Campania": "ITF3", "Puglia": "ITF4", "Basilicata": "ITF5", "Calabria": "ITF6", "Sicilia": "ITG1",
        "Sardegna": "ITG2"}
REG = list(NUTS)

# ISTAT BES 2026, cap. 12, tavola regionale: % persone che hanno rinunciato a visite o esami (esclusi i dentisti), 2025
RINUNCIA_2025 = [9.0, 6.0, 9.9, 10.1, 5.3, 5.4, 7.5, 6.4, 7.7, 7.9, 11.6, 12.0, 12.1, 8.5, 9.1, 9.4, 10.4, 11.4,
                 10.4, 8.8, 19.5]
# Agenas, Bollettino n. 1 (dati al 30/9/2026), pp. 14-16: % prenotazioni nei tempi (gen-set 2025, gen-set 2026)
# e % prime visite prescritte in classe P. Ordine di REG.
VISITE = [(69.2, 72.2), (76.4, 76.8), (68.5, 79.9), (73.2, 82.7), (76.2, 77.8), (66.5, 70.3), (90.4, 90.5),
          (64.2, 67.8), (72.3, 76.3), (78.6, 77.5), (59.2, 62.7), (93.2, 94.7), (95.6, 92.3), (75.7, 84.9),
          (88.5, 88.3), (84.8, 83.9), (53.5, 55.3), (94.0, 99.0), (89.9, 87.2), (86.6, 77.8), (68.0, 64.3)]
ESAMI = [(82.4, 82.7), (69.4, 69.7), (77.6, 84.7), (78.6, 86.1), (85.3, 79.6), (79.7, 86.4), (96.4, 97.0),
         (76.8, 80.7), (83.0, 87.0), (91.5, 90.0), (54.5, 64.7), (90.0, 92.5), (92.7, 90.7), (74.7, 79.8),
         (87.8, 87.5), (96.1, 95.8), (59.8, 63.4), (91.8, 95.1), (87.5, 85.4), (75.5, 72.3), (72.8, 78.0)]
CLASSE_P = [(8.2, 8.8), (28.2, 28.0), (25.8, 28.7), (51.8, 52.5), (25.9, 28.0), (36.0, 43.3), (29.2, 28.7),
            (27.6, 28.7), (8.9, 9.3), (7.6, 4.1), (13.5, 12.3), (26.4, 26.8), (51.2, 52.9), (28.8, 39.1),
            (69.7, 73.7), (80.5, 76.2), (51.4, 53.6), (85.6, 85.4), (66.6, 66.0), (39.3, 34.5), (42.4, 40.1)]
# RGS rapporto n. 11, tab. 3.13: spesa sanitaria privata trasmessa al Sistema TS, miliardi (2019, 2023)
TS_REG = [(2.84, 3.46), (0.07, 0.08), (1.05, 1.24), (8.08, 10.20), (0.33, 0.45), (0.38, 0.46), (3.52, 4.11),
          (0.71, 0.88), (3.45, 3.82), (2.30, 2.94), (0.44, 0.55), (0.80, 0.95), (3.83, 4.87), (0.54, 0.67),
          (0.11, 0.13), (1.83, 2.42), (1.54, 1.95), (0.17, 0.20), (0.60, 0.77), (1.62, 2.08), (0.65, 0.86)]
# RGS rapporto n. 11, tab. 3.12: per tipo di erogatore, miliardi (2019, 2023)
TS_EROGATORI = {
    "Farmacie pubbliche e private": (9.93, 12.16), "Strutture pubbliche (ticket e intramoenia)": (2.28, 2.23),
    "Strutture private accreditate": (6.35, 7.62), "Medici (non dentisti)": (2.38, 2.60), "Odontoiatri": (5.47, 5.88),
    "Strutture autorizzate non accreditate": (4.79, 7.23), "Ottici": (2.06, 2.54), "Psicologi": (0.61, 1.20),
    "Parafarmacie e altri operatori sanitari": (0.47, 0.74), "Esercenti professioni sanitarie e altri": (0.49, 0.92),
    "Totale": (34.85, 43.10)}
# RGS rapporto n. 11, tab. 3.10: compartecipazione (ticket), miliardi. 2024 = solo gennaio-ottobre.
TICKET = {"anno": [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, "2024 gen-ott"],
          "farmaci_quota_fissa": [0.51, 0.49, 0.47, 0.45, 0.41, 0.40, 0.42, 0.43, 0.37],
          "farmaci_differenza_prezzo_generico": [1.08, 1.08, 1.12, 1.12, 1.07, 1.08, 1.08, 1.06, 0.89],
          "specialistica_ticket_base": [1.29, 1.31, 1.33, 1.35, 1.02, 1.44, 1.54, 1.66, 1.50],
          "specialistica_quota_fissa_superticket": [0.49, 0.48, 0.49, 0.49, 0.20, 0.05, 0.04, 0.05, 0.05]}
# MEF, Rapporto spese fiscali 2025 (tavola missione 20 e misure IRPEF): mln di euro, beneficiari, euro pro capite
SPESE_FISCALI = [
    ("233", "Detrazione 19% delle spese sanitarie oltre 129,11 euro (art. 15, c. 1, lett. c, TUIR)", 4873.9, 22832827, 213.5),
    ("232", "Deduzione dei contributi ai fondi sanitari integrativi fino a 3.615,20 euro (art. 10, c. 1, lett. e-ter)", 838.3, 9968168, 84.1),
    ("231", "Deduzione delle spese mediche per grave e permanente invalidità (art. 10, c. 1, lett. b)", 435.9, 306584, 1421.9),
    ("409", "Esclusione dal reddito dei rimborsi aziendali di spese sanitarie (art. 51, c. 2, lett. h)", None, None, None),
]
# OMS Europa, rapporto Italia 2025: dati dell'indagine ISTAT sulle spese delle famiglie, 2022
OMS = [("Famiglie con spesa sanitaria catastrofica (>40% della capacità di pagare)", "totale", 8.6),
       ("Famiglie con spesa sanitaria catastrofica", "quinto più povero (consumi)", 27.5),
       ("Famiglie con spesa sanitaria catastrofica", "quinto più ricco (consumi)", 1.6),
       ("Famiglie con spesa sanitaria catastrofica", "Sud", 13.0),
       ("Famiglie con spesa sanitaria catastrofica", "Nord", 6.0),
       ("Famiglie con spesa sanitaria catastrofica", "anziani soli over 65", 13.0),
       ("Famiglie con spesa sanitaria catastrofica", "due o più figli", 11.0),
       ("Famiglie impoverite o ulteriormente impoverite dalla spesa sanitaria", "totale", 3.7),
       ("Spesa sanitaria di tasca propria in % dei consumi", "media", 5.5),
       ("Spesa sanitaria di tasca propria in % dei consumi", "quinto più povero", 4.9),
       ("Quota dei farmaci sulla spesa di tasca propria", "quinto più povero", 54.0),
       ("Quota dei farmaci sulla spesa di tasca propria", "quinto più ricco", 33.0),
       ("Quota del dentista sulla spesa di tasca propria", "quinto più povero", 10.0),
       ("Quota del dentista sulla spesa di tasca propria", "quinto più ricco", 29.0),
       ("Composizione della spesa catastrofica: dentista", "totale", 40.0),
       ("Composizione della spesa catastrofica: farmaci", "totale", 30.0),
       ("Composizione della spesa catastrofica: visite e cure ambulatoriali", "totale", 19.0),
       ("Composizione della spesa catastrofica: prodotti medici", "totale", 9.0),
       ("Prestazioni specialistiche senza ticket (esenti), 2021", "visite", 23.0),
       ("Prestazioni specialistiche senza ticket (esenti), 2021", "diagnostica per immagini", 30.0)]
# Relazione ALPI 2023 (Ministero della salute, luglio 2025)
ALPI = [("Ricavi ALPI delle aziende sanitarie, mln euro", 2020, 816.9),
        ("Ricavi ALPI delle aziende sanitarie, mln euro", 2023, 1286.0),
        ("Prestazioni ambulatoriali traccianti in ALPI, numero", 2019, 4765345),
        ("Prestazioni ambulatoriali traccianti in ALPI, numero", 2022, 6921256),
        ("Prestazioni ambulatoriali traccianti in ALPI, numero", 2023, 7293826),
        ("Prestazioni ambulatoriali traccianti in attività istituzionale, numero", 2019, 58992277),
        ("Prestazioni ambulatoriali traccianti in attività istituzionale, numero", 2022, 59899829),
        ("Prestazioni ambulatoriali traccianti in attività istituzionale, numero", 2023, 60473051),
        ("Rapporto ALPI/istituzionale, visite specialistiche, %", 2023, 16.0),
        ("Rapporto ALPI/istituzionale, esami diagnostici, %", 2023, 8.0),
        ("Prenotazioni ALPI con attesa sotto 10 giorni, %", 2023, 53.0),
        ("Prenotazioni ALPI con attesa oltre 30/60 giorni, %", 2023, 16.0),
        ("Medici del SSN che esercitano l'ALPI, %", 2023, 37.9)]


def _n(s: pd.Series) -> pd.Series:
    return pd.to_numeric(s.astype(str).str.replace(".", "", regex=False).str.replace(",", ".", regex=False),
                         errors="coerce")


def rinunce_eurostat() -> None:
    righe = []
    for ds, tipo in (("hlth_silc_08", "medico"), ("hlth_silc_09", "dentista")):
        d = eurostat(ds, since="2015", geo=GEO, sex="T", age="Y_GE16", reason=["TXP", "WLIST", "TFAR", "TXP_TFAR_WLIST"])
        d["cura"] = tipo
        righe.append(d)
    url = " ; ".join(x.attrs.get("url", "") for x in righe)
    d = pd.concat(righe)
    salva(d, "06c_rinuncia_quintili", "Eurostat hlth_silc_08 e hlth_silc_09 (EU-SILC)", url,
          "% persone 16+ con bisogno non soddisfatto; TXP costo, WLIST attesa, TFAR distanza; quant_inc = quinto di reddito "
          "equivalente. Italia: domanda cambiata nel 2017, serie non confrontabile prima e dopo; 2020 assente.", area=AREA)
    p = d[(d.geo == "IT") & (d.time == "2025")].pivot_table(index=["cura", "reason"], columns="quant_inc", values="valore")
    print("Rinuncia per quinto di reddito, Italia 2025:\n", p)
    q = d[(d.time == "2025") & (d.reason == "TXP_TFAR_WLIST")].pivot_table(index=["cura", "geo"], columns="quant_inc", values="valore")
    q["QU1/QU5"] = (q.QU1 / q.QU5).round(1)
    print(q)

    e = eurostat("hlth_ehis_un1i", geo=["IT", "EU27_2020"], sex="T", age="TOTAL", reason=["FIN", "WLIST", "FIN_DST_TRA_WAIT"])
    salva(e, "06c_rinuncia_ehis_2019", "Eurostat hlth_ehis_un1i (EHIS 2019)", e.attrs.get("url", ""),
          "% persone 15+ con bisogno non soddisfatto di cure (visite, dentista, farmaci) per motivi economici (FIN) o attesa", area=AREA)
    print("EHIS 2019:\n", e.pivot_table(index=["geo", "reason"], columns="quant_inc", values="valore").round(1))


def oop_funzioni() -> None:
    d = eurostat("hlth_sha11_hchf", since="2015", geo="IT", unit="MIO_EUR", icha11_hf=["HF3", "TOT_HF"],
                 icha11_hc=["TOT_HC", "HC1_2", "HC13_23", "HC11_21", "HC3", "HC4", "HC5", "HC51", "HC52", "HC6"])
    p = d.pivot_table(index=["icha11_hc", "time"], columns="icha11_hf", values="valore").reset_index()
    p["quota_oop_pc"] = (100 * p.HF3 / p.TOT_HF).round(1)
    p = p.rename(columns={"HF3": "oop_mln", "TOT_HF": "totale_mln"})
    salva(p, "06c_oop_funzioni", "Eurostat hlth_sha11_hchf (conti SHA, fonte ISTAT)", d.attrs.get("url", ""),
          "HC13_23 = cure ambulatoriali specialistiche e dentistiche (non separate nella fonte); HC4 = diagnostica; "
          "HC51 = farmaci; HC52 = dispositivi; HC3 = lungodegenza", area=AREA)
    print("Spesa di tasca propria per funzione (ultimo anno):\n", p[p.time == p.time.max()])


def regioni() -> pd.DataFrame:
    pop = eurostat("demo_r_d2jan", geo=list(NUTS.values()), sex="T", age="TOTAL", unit="NR", since="2023")
    pop = pop[pop.time == "2023"].set_index("geo").valore
    d = pd.DataFrame({"regione": REG, "nuts2": [NUTS[r] for r in REG],
                      "rinuncia_visite_esami_2025_pc": RINUNCIA_2025,
                      "visite_nei_tempi_2025_pc": [v[0] for v in VISITE], "visite_nei_tempi_2026_pc": [v[1] for v in VISITE],
                      "esami_nei_tempi_2025_pc": [v[0] for v in ESAMI], "esami_nei_tempi_2026_pc": [v[1] for v in ESAMI],
                      "visite_classe_P_2025_pc": [v[0] for v in CLASSE_P], "visite_classe_P_2026_pc": [v[1] for v in CLASSE_P],
                      "spesa_privata_ts_2019_mld": [v[0] for v in TS_REG], "spesa_privata_ts_2023_mld": [v[1] for v in TS_REG]})
    d["popolazione_2023"] = d.nuts2.map(pop)
    d["spesa_privata_ts_2023_pro_capite"] = (d.spesa_privata_ts_2023_mld * 1e9 / d.popolazione_2023).round(0)
    d["crescita_ts_2019_2023_pc"] = (100 * (d.spesa_privata_ts_2023_mld / d.spesa_privata_ts_2019_mld - 1)).round(1)
    salva(d, "06c_regioni_accesso", "ISTAT BES 2026 cap. 12; Agenas Bollettino liste d'attesa n. 1; RGS Monitoraggio spesa sanitaria n. 11; Eurostat demo_r_d2jan",
          f"{URL_BES} ; {URL_AGENAS} ; {URL_RGS}",
          "valori trascritti dai PDF (tabelle Agenas in immagine, pp. 14-16; RGS tab. 3.13); periodi Agenas gen-set; "
          "spesa TS comprende ticket e intramoenia e solo le spese tracciate per la precompilata", area=AREA)
    c = d[["rinuncia_visite_esami_2025_pc", "visite_nei_tempi_2025_pc", "esami_nei_tempi_2025_pc",
           "visite_classe_P_2025_pc", "spesa_privata_ts_2023_pro_capite"]].corr(method="spearman").round(2)
    print("Correlazioni di rango tra regioni (21):\n", c)
    print("Spesa privata TS 2023 pro capite: Nord-Sud\n", d.sort_values("spesa_privata_ts_2023_pro_capite")[
        ["regione", "spesa_privata_ts_2023_pro_capite", "rinuncia_visite_esami_2025_pc"]].to_string(index=False))
    print("Somma regioni TS 2023:", round(d.spesa_privata_ts_2023_mld.sum(), 2), "(totale tab. 3.12: 43,10)")
    return d


def tabelle_trascritte() -> None:
    e = pd.DataFrame([(k, v[0], v[1]) for k, v in TS_EROGATORI.items()], columns=["erogatore", "mld_2019", "mld_2023"])
    e["quota_2023_pc"] = (100 * e.mld_2023 / 43.10).round(1)
    salva(e, "06c_spesa_privata_erogatori", "RGS, Il monitoraggio della spesa sanitaria, rapporto n. 11 (dic. 2024), tab. 3.12",
          URL_RGS, "spesa trasmessa al Sistema TS per la precompilata, comprende i ticket; trascritta dal PDF; "
          "le voci 'parafarmacie e altri' e 'esercenti e altri' sono aggregate da GovernAI", area=AREA)
    t = pd.DataFrame(TICKET)
    t["totale_mld"] = t.iloc[:, 1:].sum(axis=1).round(2)
    salva(t, "06c_ticket", "RGS, Il monitoraggio della spesa sanitaria, rapporto n. 11, tab. 3.10", URL_RGS,
          "miliardi; valori calcolati dal Sistema TS; superticket abolito dal 1/9/2020; 2024 solo gen-ott; trascritta", area=AREA)
    print("Ticket (mld):\n", t.to_string(index=False))
    s = pd.DataFrame(SPESE_FISCALI, columns=["misura_rsf", "descrizione", "effetto_annuo_mln", "beneficiari", "euro_pro_capite"])
    salva(s, "06c_spese_fiscali_salute", "MEF, Rapporto annuale sulle spese fiscali 2025", URL_RSF,
          "effetti finanziari 2026-2028 (uguali nei tre anni); misura 409 non quantificata dal MEF; trascritta", area=AREA)
    o = pd.DataFrame(OMS, columns=["indicatore", "gruppo", "valore_pc"])
    salva(o, "06c_oms_protezione_finanziaria", "OMS Europa, Can people afford to pay for health care? New evidence on financial protection in Italy (2025)",
          URL_OMS, "dati 2022 dall'indagine ISTAT sulle spese delle famiglie, quinti di consumo; trascritti dal testo", area=AREA)
    a = pd.DataFrame(ALPI, columns=["indicatore", "anno", "valore"])
    salva(a, "06c_alpi", "Ministero della salute, Relazione sullo stato di attuazione dell'ALPI, anno 2023 (trasmessa luglio 2025)",
          URL_ALPI, "trascritti dal testo; i volumi riguardano le 36 prestazioni traccianti del PNGLA 2019-2021, "
          "istituzionale comprende privati accreditati e controlli", area=AREA)


def detrazione_reddito() -> None:
    """Spese sanitarie dichiarate e detrazione stimata per ventile e per classe di reddito complessivo."""
    K = "Totale spese sanitarie, spese sanitarie per portatori di handicap e acquisto cani guida"
    out = []
    for t, nome in (("03", "ventile"), ("02", "classe")):
        r = requests.get(URL_DF.format(t=t), headers=H, timeout=300)
        r.raise_for_status()
        d = pd.read_csv(io.StringIO(r.content.decode("utf-8-sig")), sep=";", dtype=str, skiprows=9)
        d = d[d.iloc[:, 1].notna() & (d.iloc[:, 0] != "TOTALE")].copy()
        x = pd.DataFrame({"gruppo": d.iloc[:, 0].str.strip(), "tipo": nome,
                          "contribuenti": _n(d["Reddito complessivo - Frequenza"]),
                          "con_spese_sanitarie": _n(d[K + " - Frequenza"]),
                          "spese_sanitarie_mln": _n(d[K + " - Ammontare"]) / 1e3,
                          "oneri_19_mln": _n(d["Totale oneri detraibili al 19% - Ammontare"]) / 1e3,
                          "detrazione_sez1_mln": _n(d["Detrazione oneri sez. I del quadro RP - Ammontare"]) / 1e3})
        if nome == "ventile":
            x["estremo_superiore_euro"] = d["Reddito complessivo all'estremo del ventile in euro"].values
            x["contribuenti"] = 41691785 / 20  # ventili: stessi contribuenti per costruzione
        # Stima: detrazione teorica = 19% della spesa oltre la franchigia di 129,11 euro per dichiarante (le spese
        # sanitarie sono escluse dalla riduzione delle detrazioni oltre 120.000 euro). Il totale (4,79 mld) è vicino
        # al Rapporto spese fiscali (4,87 mld). L'incapienza non si vede in queste tavole: la quota sanitaria della
        # detrazione della sezione I del quadro RP non è mai inferiore alla teorica, quindi non si corregge.
        x["detrazione_teorica_mln"] = (0.19 * (x.spese_sanitarie_mln - x.con_spese_sanitarie * 129.11 / 1e6)).round(1)
        x["detrazione_sanitaria_stimata_mln"] = x.detrazione_teorica_mln
        x["quota_contribuenti_con_spese_pc"] = (100 * x.con_spese_sanitarie / x.contribuenti).round(1)
        x["detrazione_media_per_contribuente_euro"] = (x.detrazione_sanitaria_stimata_mln * 1e6 / x.contribuenti).round(0)
        out.append(x)
    v, c = out
    tot = v.detrazione_sanitaria_stimata_mln.sum()
    v["quota_detrazione_pc"] = (100 * v.detrazione_sanitaria_stimata_mln / tot).round(1)
    salva(v, "06c_detrazione_sanitaria_ventili", "Dipartimento delle finanze, dichiarazioni 2025 (a.i. 2024), persone fisiche per ventili di reddito complessivo",
          URL_DF.format(t="03"), "importi in mln; detrazione stimata da GovernAI: 19% della spesa oltre la franchigia di 129,11 euro; "
          "incapienza non osservabile; totale stimato 4,79 mld contro 4,87 del Rapporto spese fiscali", area=AREA)
    lim = [-1e12, 15000, 29000, 50000, 120000, 1e12]
    etich = ["fino a 15.000", "15.000-29.000", "29.000-50.000", "50.000-120.000", "oltre 120.000"]
    inf = c.gruppo.str.extract(r"da (-?[\d.]+) a")[0].str.replace(".", "", regex=False).astype(float)
    inf = inf.fillna(c.gruppo.map(lambda s: 300000 if "oltre" in s else -1e6))
    c["fascia"] = pd.cut(inf, lim, right=False, labels=etich)
    f = c.groupby("fascia", observed=True)[["contribuenti", "con_spese_sanitarie", "spese_sanitarie_mln",
                                            "detrazione_sanitaria_stimata_mln"]].sum().reset_index()
    f["quota_contribuenti_pc"] = (100 * f.contribuenti / f.contribuenti.sum()).round(1)
    f["quota_detrazione_pc"] = (100 * f.detrazione_sanitaria_stimata_mln / f.detrazione_sanitaria_stimata_mln.sum()).round(1)
    f["detrazione_media_per_contribuente_euro"] = (f.detrazione_sanitaria_stimata_mln * 1e6 / f.contribuenti).round(0)
    f["detrazione_media_per_chi_dichiara_spese_euro"] = (f.detrazione_sanitaria_stimata_mln * 1e6 / f.con_spese_sanitarie).round(0)
    salva(f, "06c_detrazione_sanitaria_fasce", "Dipartimento delle finanze, dichiarazioni 2025 (a.i. 2024), persone fisiche per classi di reddito complessivo",
          URL_DF.format(t="02"), "aggregazione GovernAI delle classi; stessa stima della detrazione dei ventili", area=AREA)
    print(f"Detrazione sanitaria stimata: {tot:,.0f} mln (RSF 2025: 4.874)")
    print(v[["gruppo", "estremo_superiore_euro", "quota_contribuenti_con_spese_pc", "detrazione_media_per_contribuente_euro", "quota_detrazione_pc"]].to_string(index=False))
    print(f.to_string(index=False))


def main() -> int:
    rinunce_eurostat()
    oop_funzioni()
    regioni()
    tabelle_trascritte()
    detrazione_reddito()
    return 0


if __name__ == "__main__":
    sys.exit(main())
