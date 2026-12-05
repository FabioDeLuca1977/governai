"""Area 03 (Agricoltura): equità dell'agricoltura per gruppo. Chi sei conta: braccianti e operai agricoli (stranieri,
lavoro irregolare, caporalato, giornate e paghe), giovani agricoltori e ricambio, donne capo azienda, piccoli produttori
e grandi aziende (terra, produzione, aiuti PAC), agricoltori anziani e pensioni, famiglie con diete povere (obesità
infantile per regione e reddito, pasti proteici), comunità rurali.

Metodo. Due blocchi.
1. Serie scaricate in automatico da Eurostat:
   - capi azienda per sesso, età, classe di produzione standard e di superficie (ef_m_farmang, censimenti 2010-2020 e
     indagine 2023, che per l'Italia copre solo le aziende sopra la soglia statistica: statinfo ABVTH);
   - forza lavoro agricola per posizione (familiari, dipendenti regolari, non regolari), sesso ed età (ef_lf_main);
   - lavoro agricolo in unità di lavoro, familiare e non familiare (aact_ali01);
   - reddito agricolo reale per unità di lavoro, indicatore A (aact_eaa06);
   - occupati in agricoltura per sesso (lfsa_egan2);
   - redditi da lavoro dipendente e ore lavorate dei dipendenti in agricoltura e nel totale dell'economia
     (nama_10_a10, nama_10_a10_e);
   - sovrappeso e obesità degli adulti per quinto di reddito (hlth_ehis_bm1i), frutta e verdura per quinto
     (hlth_ehis_fv3i), famiglie che non possono permettersi un pasto proteico ogni due giorni (ilc_mdes03);
   - rischio di povertà o esclusione per grado di urbanizzazione (ilc_peps13n, DEG3 = zone rurali).
2. Tabelle trascritte a mano da fonti ufficiali o studi, in `03j_cifre_trascritte` (una riga per cifra, con fonte e
   URL) e in poche tabelle di dettaglio (OKkio per regione, distribuzione dei pagamenti diretti PAC). I PDF letti sono
   scaricati in dati/raw/03j_* quando il sito lo consente:
   - INL, Rapporto annuale dell'attività di vigilanza 2025 (aprile 2026), tabelle 3, 5, 9, 10 e contributi evasi;
   - INPS, XXV Rapporto annuale (luglio 2026), tabelle 1.5 e 1.13 e testo; Osservatorio sul mondo agricolo 2025
     (novembre 2026, sintesi di stampa); Monitoraggio dei flussi di pensionamento (ottobre 2025), tav. 11;
   - AGEA, Annual report 2025 (condizionalità sociale; sostegno complementare ai giovani);
   - Commissione europea, DG AGRI, Distribuzione indicativa dei pagamenti diretti, esercizio 2023; AGEA, Centro studi,
     distribuzione per classe di superficie (sintesi ItaliaOggi, marzo 2025);
   - ISS, OKkio alla SALUTE 2023 (infografica e relazione al convegno del 10 maggio 2024);
   - CCNL operai agricoli e florovivaisti, rinnovo del 28 maggio 2026 (sintesi di stampa);
   - ISMEA, Banca nazionale delle terre agricole; Confesercenti (desertificazione commerciale, fonte secondaria);
     Osservatorio Placido Rizzotto (stime del lavoro irregolare, fonte secondaria).

Esecuzione: python 03j_agricoltura_gruppi.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive dati/serie/03j_*.csv e le registra in _registro_03j.csv.
Limiti: l'indagine sulle forze di lavoro e il censimento contano poco o niente chi lavora in nero e chi vive negli
insediamenti informali. I dati INPS contano rapporti e giornate dichiarati, non quelli lavorati davvero. Il dato INL
sulle vittime di caporalato riguarda chi è stato trovato in un anno, con indagini non concluse. L'indagine 2023 sulle
aziende agricole non è confrontabile con il censimento 2020 per le aziende piccolissime (sotto soglia).
"""
from __future__ import annotations

import sys

import pandas as pd

from fonti import SERIE, eurostat, istat, salva, scarica

AREA = "03j"
GEO = ["IT", "EU27_2020"]
GEO5 = ["IT", "EU27_2020", "DE", "FR", "ES"]


def _es(dataset: str, **filtri) -> pd.DataFrame:
    df = eurostat(dataset, **filtri)
    return df.drop(columns=[c for c in ("freq",) if c in df.columns])


def _salva_es(df: pd.DataFrame, nome: str, dataset: str, nota: str) -> pd.DataFrame:
    salva(df, nome, f"Eurostat {dataset}", df.attrs.get("url", ""), nota, area=AREA)
    return df


def _salva_tab(righe: list[dict], nome: str, fonte: str, url: str, nota: str) -> pd.DataFrame:
    df = pd.DataFrame(righe)
    salva(df, nome, fonte, url, nota, area=AREA)
    return df


def _prova(funzione, *a, **k):
    """Una serie non essenziale che non si scarica non deve fermare lo script."""
    try:
        return funzione(*a, **k)
    except Exception as ex:  # noqa: BLE001
        print(f"attenzione: {funzione.__name__} {a[:1]} non riuscito: {ex.__class__.__name__} {ex}")
        return None


# --- 1. Serie Eurostat ----------------------------------------------------------------------------------------

def capi_azienda() -> pd.DataFrame:
    """Capi azienda per sesso, età, classe di produzione standard (so_eur) e di superficie (uaarea)."""
    d = _es("ef_m_farmang", geo=GEO5, unit=["HLD", "HA", "EUR"], uaarea="TOTAL")
    _salva_es(d, "03j_capi_azienda_eta_sesso_produzione", "ef_m_farmang",
              "capi azienda (HLD = aziende, HA = superficie agricola utilizzata, EUR = produzione standard) per sesso, età e classe "
              "di produzione standard (KE_GE0_LT2 = meno di 2.000 euro ... KE_GE100 = 100.000 euro e più). statinfo TOTAL = tutte le "
              "aziende (censimenti fino al 2020); ABVTH = solo aziende sopra la soglia statistica (unico dato 2023 per l'Italia)")
    s = _es("ef_m_farmang", geo=GEO5, unit=["HLD", "HA", "EUR"], so_eur="TOTAL", age="TOTAL", sex="T")
    _salva_es(s, "03j_aziende_per_superficie", "ef_m_farmang",
              "aziende, superficie e produzione standard per classe di superficie (uaarea, HA_GT0_LT5 = meno di 5 ettari)")
    return d


def lavoro_agricolo() -> None:
    f = _es("ef_lf_main", geo=GEO5, farmtype="TOTAL", unit=["PER", "AWU"])
    _salva_es(f, "03j_forza_lavoro_aziende", "ef_lf_main",
              "forza lavoro delle aziende agricole per posizione: FLF_MANXGRP/FLF_D_RFAM = familiari, FLF_D_RNFAM = dipendenti "
              "regolari non familiari, FLF_ND = lavoratori non regolari (stagionali, occasionali, anche tramite terzi); PER = persone, "
              "AWU = unità di lavoro annue")
    a = _es("aact_ali01", geo=GEO5, since="2005")
    _salva_es(a, "03j_unita_lavoro_agricole", "aact_ali01",
              "unità di lavoro agricole (migliaia): AM400000 = totale, AM410000 = non salariate (familiari), AM420000 = salariate")
    r = _es("aact_eaa06", geo=GEO5, indic_agr=["IND_A", "RFI_AWU_CLV"], since="2005")
    _salva_es(r, "03j_reddito_agricolo_per_unita_lavoro", "aact_eaa06",
              "IND_A = reddito reale dei fattori per unità di lavoro (indice); RFI_AWU_CLV = in euro a prezzi costanti")
    o = _es("lfsa_egan2", geo=GEO5, nace_r2=["A", "TOTAL"], age="Y15-64", sex=["F", "M", "T"], since="2015")
    _salva_es(o, "03j_occupati_agricoltura_sesso", "lfsa_egan2", "occupati 15-64 anni (migliaia), agricoltura (A) e totale, per sesso")
    c = _es("nama_10_a10", geo=GEO5, nace_r2=["A", "TOTAL"], na_item="D1", unit="CP_MEUR", since="2015")
    _salva_es(c, "03j_redditi_lavoro_dipendente", "nama_10_a10", "redditi da lavoro dipendente (D1), milioni di euro correnti")
    e = _es("nama_10_a10_e", geo=GEO5, nace_r2=["A", "TOTAL"], na_item=["SAL_DC", "SELF_DC", "EMP_DC"], unit=["THS_PER", "THS_HW"], since="2015")
    _salva_es(e, "03j_dipendenti_ore", "nama_10_a10_e",
              "occupati (EMP_DC), dipendenti (SAL_DC) e indipendenti (SELF_DC), persone e ore lavorate (migliaia), contabilità nazionale: "
              "include una stima del lavoro irregolare")


def diete_e_territori() -> None:
    b = _es("hlth_ehis_bm1i", geo=GEO5, sex="T", age="TOTAL")
    _salva_es(b, "03j_obesita_adulti_reddito", "hlth_ehis_bm1i",
              "indice di massa corporea degli adulti (BMI_GE30 = obesità, BMI25-29 = sovrappeso) per quinto di reddito (QU1 = più poveri), "
              "indagine EHIS 2014 e 2019")
    _prova(lambda: _salva_es(_es("hlth_ehis_fv3i", geo=GEO5, sex="T", age="Y_GE18"), "03j_frutta_verdura_reddito", "hlth_ehis_fv3i",
                             "porzioni giornaliere di frutta e verdura per quinto di reddito, adulti (0 = nessuna, GE5 = cinque o più), EHIS 2019"))
    m = _es("ilc_mdes03", geo=GEO5, hhcomp=["TOTAL", "DCH", "A1_DCH", "A2_DCH_GE3"], since="2015")
    _salva_es(m, "03j_pasto_proteico", "ilc_mdes03",
              "% di persone in famiglie che non possono permettersi un pasto con carne, pollo o pesce (o equivalente vegetariano) ogni due "
              "giorni; B_60 = sotto la soglia di povertà; DCH = famiglie con figli, A1_DCH = un genitore solo, A2_DCH_GE3 = tre figli o più")
    p = _es("ilc_peps13n", geo=GEO5, unit="PC", since="2015")
    _salva_es(p, "03j_poverta_urbanizzazione", "ilc_peps13n",
              "% a rischio di povertà o esclusione sociale per grado di urbanizzazione: DEG1 = città, DEG2 = cittadine e periferie, DEG3 = zone rurali")


def irregolari_istat() -> None:
    """Tasso di irregolarità (RUEP) e unità di lavoro (FT) in agricoltura e nel totale, conti nazionali ISTAT."""
    d = istat("93_379", "A.IT.FT+RUEP.A+A01_02+_T....N.2025M12", since="2011", timeout=300)
    keep = ["DATA_TYPE_AGGR", "BRKDW_INDUSTRY_NACE_REV2", "TYPE_EMPLOYMENT", "EMPLOYMENT_STATUS", "TIME_PERIOD", "OBS_VALUE"]
    out = d[keep].rename(columns={"DATA_TYPE_AGGR": "misura", "BRKDW_INDUSTRY_NACE_REV2": "nace", "TYPE_EMPLOYMENT": "tipo",
                                  "EMPLOYMENT_STATUS": "posizione", "TIME_PERIOD": "anno", "OBS_VALUE": "valore"})
    out.attrs["url"] = d.attrs["url"]
    salva(out, "03j_istat_lavoro_irregolare", "ISTAT, Occupazione regolare e irregolare (flusso 93_379, edizione dicembre 2025)", d.attrs["url"],
          "RUEP = tasso di irregolarità (% delle unità di lavoro irregolari sul totale); FT = unità di lavoro equivalenti a tempo pieno (migliaia); "
          "nace A = agricoltura, silvicoltura e pesca, A01_02 = agricoltura e silvicoltura, _T = totale; posizione 1 = dipendenti, 2 = indipendenti, "
          "9 = totale; tipo IR = irregolari, RE = regolari", area=AREA)


# --- 2. Cifre trascritte ---------------------------------------------------------------------------------------

U_INL = "https://www.certifico.com/component/attachments/download/48235"
F_INL = "INL, Rapporto annuale dell'attività di vigilanza 2025 (aprile 2026)"
U_INPS_RA = "https://www.affaritaliani.it/wp-content/uploads/2026/07/Rapporto_annuale_XXV_2026.pdf"
F_INPS_RA = "INPS, XXV Rapporto annuale (luglio 2026)"
U_OSS = "https://www.dottrinalavoro.it/notizie-c/inps-osservatorio-sul-mondo-agricolo-i-dati-del-2025"
F_OSS = "INPS, Osservatorio sul mondo agricolo, dati 2025 (19/11/2026), sintesi di stampa"
U_OSS24 = "https://www.dottrinalavoro.it/notizie-c/inps-osservatorio-sul-mondo-agricolo-2024"
U_FLUSSI = ("https://www.inps.it/content/dam/inps-site/pdf/dati-analisi-bilanci/osservatori-statistici/flussi-pensionamento/"
            "Pensioni_decorrenti_nel_2024_e_nei_primi_nove_mesi_del_2025-Rilevazione_al_2_ottobre_2025.pdf")
F_FLUSSI = "INPS, Monitoraggio dei flussi di pensionamento, rilevazione al 2/10/2025, tav. 11 (coltivatori diretti, mezzadri e coloni)"
U_AGEA = "https://www.agea.gov.it/documents-apigw/documents/d/agea/agea_annual-report2025"
F_AGEA = "AGEA, Annual report 2025, par. 3.4 e 5.2"
U_DGAGRI = ("https://agriculture.ec.europa.eu/document/download/dbffd2f0-a4e0-4ce4-adc0-82c037b01b1c_en?"
            "filename=direct-aid-indicative-figures-2023_en.pdf")
F_DGAGRI = "Commissione europea, DG AGRI, Direct aid to producers: indicative figures, financial year 2023"
U_OKKIO = "https://www.epicentro.iss.it/okkioallasalute/pdf2024/INFOGRAFICA%20OKKIO%202023_2%20maggio%20DEFINITIVA.pdf"
U_OKKIO_C = ("https://www.epicentro.iss.it/OKKIOALLASALUTE/pdf2024/convegno-2024/Conv.10-Mag%2010.40%20-%20Lo%20stato%20ponderale"
             "%20dei%20bambini%20e%20delle%20bambine%20-%20Nardone%20Ciardullo.pdf")
F_OKKIO = "ISS, OKkio alla SALUTE 2023 (bambini di 8-9 anni, soglie IOTF)"


def scarica_pdf() -> None:
    """Copie locali dei PDF letti (dati/raw, ignorata da git). Se un sito rifiuta il download si prosegue."""
    for url, nome in [(U_INL, "03j_inl_rapporto_vigilanza_2025.pdf"), (U_FLUSSI, "03j_inps_flussi_pensionamento_ott2025.pdf"),
                      (U_AGEA, "03j_agea_annual_report_2025.pdf"), (U_DGAGRI, "03j_dgagri_pagamenti_diretti_2023.pdf"),
                      (U_OKKIO, "03j_okkio_2023_infografica.pdf"), (U_OKKIO_C, "03j_okkio_2023_convegno.pdf"),
                      (U_INPS_RA, "03j_inps_rapporto_annuale_xxv.pdf")]:
        _prova(scarica, url, nome)


def cifre_trascritte() -> pd.DataFrame:
    """Una riga per cifra: gruppo, indicatore, valore, unità, anno, fonte, URL. Valori copiati senza modifiche."""
    r = []

    def add(gruppo, indicatore, valore, unita, anno, fonte, url, nota=""):
        r.append({"gruppo": gruppo, "indicatore": indicatore, "valore": valore, "unita": unita, "anno": anno,
                  "fonte": fonte, "url": url, "nota": nota})

    # Braccianti: controlli INL in agricoltura
    g = "braccianti: controlli"
    add(g, "ispezioni avviate in agricoltura (INL compresi i Carabinieri)", 10044, "n.", 2025, F_INL, U_INL, "tab. 3; 8.847 nel 2024")
    add(g, "ispezioni avviate in agricoltura", 8847, "n.", 2024, F_INL, U_INL, "tab. 3")
    add(g, "ispezioni avviate, tutti i settori", 130579, "n.", 2025, F_INL, U_INL, "tab. 3")
    add(g, "ispezioni definite in agricoltura", 7166, "n.", 2025, F_INL, U_INL, "tabella sul tasso di irregolarità per settore")
    add(g, "ispezioni irregolari in agricoltura", 4646, "n.", 2025, F_INL, U_INL, "")
    add(g, "tasso di irregolarità in agricoltura", 74.1, "%", 2025, F_INL, U_INL, "tutti i settori 71,9%")
    add(g, "lavoratori con violazioni accertate in agricoltura", 8851, "n.", 2025, F_INL, U_INL, "tab. 9")
    add(g, "lavoratori in nero in agricoltura", 1713, "n.", 2025, F_INL, U_INL, "tab. 9; 1.819 nel 2024 (tab. 10)")
    add(g, "lavoratori extra UE senza permesso trovati in agricoltura", 311, "n.", 2025, F_INL, U_INL, "tab. 9; 254 nel 2024; 1.725 in tutti i settori")
    add(g, "vittime di caporalato (art. 603-bis c.p.) in agricoltura, dato provvisorio", 227, "n.", 2025, F_INL, U_INL, "tab. 9; 895 in tutti i settori")
    add(g, "vittime di caporalato in agricoltura", 519, "n.", 2024, F_INL, U_INL, "tab. 10; 1.226 in tutti i settori")
    add(g, "lavoratori in interposizione illecita di manodopera in agricoltura", 324, "n.", 2025, F_INL, U_INL, "tab. 9; 444 nel 2024")
    add(g, "violazioni penali e amministrative sulla sicurezza in agricoltura", 7528, "n.", 2025, F_INL, U_INL, "tab. 9")
    add(g, "violazioni sulla sicurezza in agricoltura: formazione e informazione", 57.6, "% degli illeciti ostativi al DURC", 2025, F_INL, U_INL, "tab. 12")
    add(g, "contributi INPS non versati accertati in agricoltura", 4743387, "euro", 2025, F_INL, U_INL, "tutti i settori oltre 245 milioni")
    add(g, "vittime di caporalato in agricoltura (dato INL citato dalla stampa)", 2123, "n.", 2023,
        "INL, citato da QuiFinanza (giugno 2026)", "https://quifinanza.it/lavoro/sfruttamento-agricoltura-caporalato-giugno-2026/996731/amp/",
        "fonte secondaria; 3.208 in tutti i settori")

    # Braccianti: quanti, quanto lavorano, quanto guadagnano
    g = "braccianti: lavoro e paghe"
    add(g, "operai agricoli assicurati (posizione principale)", 880, "migliaia", 2025, F_INPS_RA, U_INPS_RA, "tab. 1.5")
    add(g, "settimane lavorate in media: operai agricoli", 22.1, "settimane", 2025, F_INPS_RA, U_INPS_RA, "tab. 1.5")
    add(g, "settimane lavorate in media: dipendenti privati", 42.1, "settimane", 2025, F_INPS_RA, U_INPS_RA, "tab. 1.5")
    add(g, "posizioni di operai agricoli", 1018, "migliaia", 2025, F_INPS_RA, U_INPS_RA, "tab. 1.13")
    add(g, "giornate retribuite agli operai agricoli", 122, "milioni", 2025, F_INPS_RA, U_INPS_RA, "tab. 1.13")
    add(g, "imponibile previdenziale degli operai agricoli", 10004, "milioni di euro", 2025, F_INPS_RA, U_INPS_RA, "tab. 1.13")
    add(g, "posizioni di dipendenti privati extra agricoli", 18186, "migliaia", 2025, F_INPS_RA, U_INPS_RA, "tab. 1.13")
    add(g, "giornate retribuite ai dipendenti privati extra agricoli", 4474, "milioni", 2025, F_INPS_RA, U_INPS_RA, "tab. 1.13")
    add(g, "imponibile dei dipendenti privati extra agricoli", 461039, "milioni di euro", 2025, F_INPS_RA, U_INPS_RA, "tab. 1.13")
    add(g, "quota di stranieri (UE ed extra UE) tra gli operai agricoli", 42.0, "%", 2025, F_INPS_RA, U_INPS_RA, "testo par. 1.4; dipendenti privati 17%")
    add(g, "quota di giovani tra operai a tempo indeterminato e determinato", 31.0, "%", 2025, F_INPS_RA, U_INPS_RA, "testo; senior 26%")
    add(g, "operai agricoli dipendenti", 1021689, "n.", 2025, F_OSS, U_OSS, "1.019.177 nel 2024; definizione diversa dalla tab. 1.13 del Rapporto")
    add(g, "aziende che occupano operai agricoli", 164551, "n.", 2025, F_OSS, U_OSS, "-1,9% sul 2024")
    add(g, "operai agricoli: quota con 50 anni e più", 36.1, "%", 2025, F_OSS, U_OSS, "")
    add(g, "operai agricoli: quota sotto i 30 anni", 22.5, "%", 2025, F_OSS, U_OSS, "")
    add(g, "operai agricoli: quota in Puglia, Sicilia, Calabria", 36.0, "%", 2025, F_OSS, U_OSS, "14,8 + 13,5 + 7,7")
    add(g, "operai agricoli: quota di donne", 30.2, "%", 2024, "INPS, Osservatorio sul mondo agricolo, dati 2024", U_OSS24, "")
    add(g, "retribuzione media annua degli stranieri in agricoltura", 9700, "euro", 2024, "INPS, Osservatorio sugli stranieri, dati 2024",
        "https://www.inps.it/it/it/inps-comunica/notizie/dettaglio-news-page.news.2025.12.osservatorio-sugli-stranieri-i-dati-del-2024.html", "")
    add(g, "quota di stranieri tra gli occupati in agricoltura (indagine forze di lavoro)", 21.5, "%", 2025,
        "Ministero del lavoro, XVI Rapporto Gli stranieri nel mercato del lavoro (sintesi)",
        "https://www.lavoro.gov.it/documenti-e-norme/studi-e-statistiche/sintesi-xvi-rapporto-mdl-stranieri-2026-rev",
        "la quota INPS (42%) è più alta perché conta tutti i rapporti dell'anno, anche brevi")
    add(g, "tasso di irregolarità del lavoro in agricoltura", 18.4, "%", 2024, "ISTAT, Economia non osservata 2021-2024",
        "https://www.istat.it/comunicato-stampa/economia-non-osservata-nei-conti-nazionali-anni-2021-2024/", "totale economia 13,1%; da sintesi")
    add(g, "lavoratori agricoli irregolari (stima)", 200000, "n.", 2024, "Osservatorio Placido Rizzotto (FLAI CGIL), VII Rapporto Agromafie e caporalato, citato dalla stampa",
        "https://www.avvenire.it/attualita/non-solo-sud-il-caporalato-e-diffuso-in-tutta-italia-200mila-schiavi_83331",
        "fonte secondaria, stima di un sindacato; circa 55.000 donne secondo QuiFinanza (giugno 2026)")
    add(g, "CCNL operai agricoli: minimo mensile nazionale area 3 (comuni) dal 1/6/2026", 1042.43, "euro", 2026,
        "CCNL operai agricoli e florovivaisti, rinnovo 28/5/2026 (sintesi di stampa)",
        "https://www.pmi.it/economia/lavoro/496024/ccnl-agricoli-florovivaisti-aumenti-minimi-salariali.html",
        "aumento 5,1% nel 2026-2027; i contratti provinciali possono solo alzare; area 1: 1.533 euro")
    add(g, "CCNL florovivaisti: minimo orario area 3 dal 1/6/2026", 7.99, "euro/ora", 2026,
        "CCNL operai agricoli e florovivaisti, rinnovo 28/5/2026 (sintesi di stampa)",
        "https://www.pmi.it/economia/lavoro/496024/ccnl-agricoli-florovivaisti-aumenti-minimi-salariali.html", "")
    add(g, "Rete del lavoro agricolo di qualità: imprese iscritte", 12408, "n.", 2026, "INPS, elenco al 29/7/2026",
        "https://www.inps.it/content/dam/inps-site/pdf/allegati/2026/RLAQ_imprese_ammesse_al_29_luglio_2026.pdf", "")
    add(g, "lavoratori agricoli migranti negli insediamenti informali (almeno)", 10000, "n.", 2022, "Ministero del lavoro e ANCI",
        "https://lavoro.gov.it/stampa-e-media/comunicati/pagine/pubblicato-il-rapporto-ministero-lavoro-anci-su-insediamenti-informali",
        "150 insediamenti in 38 Comuni; già in benchmark/casa_gruppi.md e 04-P11")
    add(g, "Piano triennale contro lo sfruttamento in agricoltura: ultimo approvato", 2020, "anno", 2020, "Ministero del lavoro, Tavolo caporalato",
        "https://lavoro.gov.it/temi-e-priorita/immigrazione/focus-on/tavolo-caporalato/pagine/piano-triennale-2020-2022",
        "piano 2020-2022; nessun piano successivo trovato a dicembre 2026; Tavolo prorogato al 3/9/2025 e poi modificato dal d.l. 146/2025")

    # Condizionalità sociale PAC
    g = "braccianti: condizionalità sociale PAC"
    add(g, "aziende sanzionate dall'INL comunicate ad AGEA, campagna 2023", 26, "n.", 2023, F_AGEA, U_AGEA, "riduzione degli aiuti di fatto 0% per adempimento")
    add(g, "aziende sanzionate dall'INL comunicate ad AGEA, campagna 2024", 319, "n.", 2024, F_AGEA, U_AGEA, "405 rilievi, soprattutto formazione (d.lgs. 81/2008 art. 37) e informazioni sul rapporto (d.lgs. 104/2022)")
    add(g, "aziende sanzionate dai Vigili del fuoco, campagna 2024", 15, "n.", 2024, F_AGEA, U_AGEA, "solo una rilevante per la riduzione degli aiuti")
    add(g, "data della convenzione AGEA-INL per lo scambio dei dati", 2025, "anno", 2025, F_AGEA, U_AGEA, "24/3/2025; Carabinieri 22/1/2026; Regioni e ASL 2/10/2025")

    # Giovani, terra, PAC
    g = "giovani e terra"
    add(g, "sostegno complementare al reddito dei giovani agricoltori pagato da AGEA dal 2023", 73.6, "milioni di euro", 2025, F_AGEA, U_AGEA, "solo organismo pagatore AGEA (57% dei pagamenti)")
    add(g, "Banca delle terre ISMEA: ettari in vendita, edizione 2025", 14000, "ettari", 2025, "ISMEA, sintesi di stampa",
        "https://quifinanza.it/lifestyle/food-economy/ismea-banca-terre-2026/1006497/", "oltre 14.000 ha, base d'asta oltre 180 mln; mutui agevolati per under 41")
    add(g, "Banca delle terre ISMEA: ettari messi in vendita da luglio 2016 a giugno 2021", 15478, "ettari", 2021, "ISMEA, sintesi di stampa",
        "https://www.gamberorosso.it/notizie/attualita/bando-ismea-banca-terra-terreni-agricoli/", "8.345 ettari aggiudicati, 84 mln incassati; nessun dato sui giovani acquirenti")

    # PAC: chi riceve
    g = "piccoli e grandi: PAC"
    add(g, "pagamenti diretti PAC alle aziende oltre 15 ettari", 74.0, "% dei pagamenti", 2024, "AGEA, Centro studi, citato da ItaliaOggi (26/3/2025)",
        "https://www.italiaoggi.it/settori/agroalimentare/chi-ha-piu-terra-ha-piu-aiuti-il-74-va-a-chi-possiede-oltre-15-ettari-vh9rvwzj",
        "3-15 ettari 21%, meno di 3 ettari 5%; anno non indicato, PAC 2023-2027")
    add(g, "donne tra i richiedenti degli aiuti PAC (campagna 2024)", 25.0, "%", 2024, "AGEA, Centro studi, citato da ItaliaOggi (26/3/2025)",
        "https://www.italiaoggi.it/settori/agroalimentare/chi-ha-piu-terra-ha-piu-aiuti-il-74-va-a-chi-possiede-oltre-15-ettari-vh9rvwzj", "")
    add(g, "quota dei sussidi PAC al 20% dei beneficiari più grandi", 82.0, "%", 2024, "Greenpeace, Chi si intasca la PAC (gennaio 2026)",
        "https://www.greenpeace.org/static/planet4-italy-stateless/2026/01/1dca26be-briefing-greenpeace_chi-si-intasca-la-pac_gennaio-2026.pdf",
        "fonte secondaria; top 10% 69%, top 1% 31%")

    # Anziani e pensioni
    g = "agricoltori anziani: pensioni"
    add(g, "nuove pensioni coltivatori diretti, mezzadri e coloni", 33885, "n.", 2024, F_FLUSSI, U_FLUSSI, "")
    add(g, "importo medio mensile alla decorrenza, CDCM, tutte le pensioni", 724, "euro", 2024, F_FLUSSI, U_FLUSSI, "vecchiaia 704, anticipate 1.014, superstiti 600")
    add(g, "importo medio mensile alla decorrenza, CDCM, gennaio-settembre 2025", 742, "euro", 2025, F_FLUSSI, U_FLUSSI, "22.415 pensioni")
    add(g, "importo medio mensile alla decorrenza, tutte le gestioni", 1229, "euro", 2025, "INPS, Osservatorio flussi di pensionamento, dati 2025 (sintesi di stampa)",
        "https://www.orizzontescuola.it/inps-nel-2025-erogate-831mila-nuove-pensioni-con-importo-medio-mensile-di-1-229-euro-in-calo-rispetto-al-2024/", "")
    add(g, "lavoratori agricoli autonomi iscritti", 406224, "n.", 2025, F_OSS, U_OSS, "-2,1%; coltivatori diretti, coloni e mezzadri 88,2%")
    add(g, "reddito medio convenzionale giornaliero degli autonomi agricoli", 66.86, "euro", 2026, "INPS, circolare 67 del 18/6/2026 (sintesi di stampa)",
        "https://www.ipsoa.it/documents/quotidiano/2026/06/19/contributi-agricoli-2026-coltivatori-diretti-coloni-mezzadri-iap",
        "base contributiva per fasce di reddito agrario, non il reddito vero")

    # Consumatori
    g = "consumatori: diete e obesità infantile"
    for cond, normo, sovr, obes in [("entrambi i genitori con al più la licenza media", 63.8, 20.4, 15.8), ("almeno un genitore diplomato", 69.2, 19.9, 10.9),
                                    ("almeno un genitore laureato", 76.9, 17.2, 5.9)]:
        add(g, f"bambini 8-9 anni con obesità: {cond}", obes, "%", 2023, F_OKKIO, U_OKKIO_C, f"sovrappeso {sovr}%")
    for cond, sovr, obes in [("molto facilmente", 17.1, 7.0), ("abbastanza facilmente", 18.3, 8.3), ("con qualche difficoltà", 20.5, 12.4),
                             ("con molte difficoltà", 23.4, 13.5)]:
        add(g, f"bambini 8-9 anni con obesità: famiglia che arriva a fine mese {cond}", obes, "%", 2023, F_OKKIO, U_OKKIO_C, f"sovrappeso {sovr}%")
    add(g, "bambini 8-9 anni con obesità, Italia", 9.8, "%", 2023, F_OKKIO, U_OKKIO, "sovrappeso 19,0%; obesità grave 2,6%")
    add(g, "bambini che consumano frutta o verdura meno di una volta al giorno", 25.9, "%", 2023, F_OKKIO, U_OKKIO, "")
    add(g, "bambini che bevono bibite zuccherate o gassate ogni giorno", 24.6, "%", 2023, F_OKKIO, U_OKKIO, "")
    add(g, "bambini che non fanno colazione ogni giorno", 10.9, "%", 2023, F_OKKIO, U_OKKIO, "")
    add(g, "comuni in cui non c'è più un forno o una panetteria vicina", 565, "n.", 2024, "Confesercenti, citata da AGI (25/10/2024)",
        "https://www.agi.it/economia/news/2024-10-25/confesercenti-in-10-anni-spariti-140mila-negozi-al-dettaglio-28423964/",
        "fonte secondaria; oltre 3,8 milioni di residenti; 5.653 comuni con desertificazione commerciale")

    return _salva_tab(r, "03j_cifre_trascritte", "INL, INPS, AGEA, ISS, ISMEA, CCNL, altre (vedi colonne fonte e url)", "vedi colonna url",
                      "trascritto a mano dai PDF e dalle pagine indicate; le fonti secondarie sono segnalate nella colonna nota o nella fonte")


def okkio_regioni() -> None:
    reg = [("PA Bolzano", 12.0, 3.3), ("PA Trento", 12.6, 3.9), ("Valle d'Aosta", 13.5, 5.9), ("Lombardia", 16.8, 6.1), ("Toscana", 17.0, 7.0),
           ("Sardegna", 17.4, 6.7), ("Veneto", 17.3, 6.9), ("Piemonte", 16.9, 7.8), ("Friuli Venezia Giulia", 18.2, 7.0), ("Emilia-Romagna", 18.6, 7.1),
           ("Umbria", 18.4, 8.2), ("Marche", 18.9, 8.3), ("Liguria", 18.2, 9.1), ("Italia", 19.0, 9.8), ("Lazio", 19.7, 9.2), ("Sicilia", 20.5, 13.3),
           ("Abruzzo", 21.6, 13.8), ("Puglia", 21.1, 14.8), ("Basilicata", 22.5, 14.0), ("Calabria", 22.3, 15.5), ("Molise", 21.7, 16.1),
           ("Campania", 24.6, 18.6)]
    _salva_tab([{"regione": a, "sovrappeso_pct": b, "obesita_pct": c, "anno": 2023, "fonte": F_OKKIO} for a, b, c in reg],
               "03j_okkio_regioni_2023", F_OKKIO, U_OKKIO_C,
               "trascritto dal grafico per regione (soglie IOTF); l'obesità comprende l'obesità grave")


def pac_distribuzione() -> None:
    # Cumulate crescenti per classe di pagamento, colonna IT della tabella "All direct payments", FY 2023 (ultimo anno PAC 2015-2022)
    righe = [("< 0,5 mila", 17.39, 1.32), ("< 1,25 mila", 49.28, 6.62), ("< 2 mila", 61.73, 10.66), ("< 5 mila", 80.01, 22.48),
             ("< 10 mila", 89.20, 35.71), ("< 20 mila", 95.10, 52.57), ("< 50 mila", 98.77, 75.25), ("< 100 mila", 99.68, 87.86),
             ("< 150 mila", 99.87, 92.47), ("< 300 mila", 99.98, 96.72), ("< 500 mila", 99.99, 97.91)]
    _salva_tab([{"pagamento_annuo_euro": a, "beneficiari_cumulati_pct": b, "importi_cumulati_pct": c, "esercizio": 2023, "geo": "IT"} for a, b, c in righe],
               "03j_pac_pagamenti_diretti_distribuzione", F_DGAGRI, U_DGAGRI,
               "trascritto dalle tabelle cumulate crescenti (cum. nr % A e cum. % A), colonna IT; esercizio 2023 = domande 2022")


def cosa_funziona() -> None:
    r = [
        ("Tassa sulle bevande zuccherate", "Regno Unito, Soft Drinks Industry Levy (2018), a scaglioni per contenuto di zucchero",
         "obesità nelle bambine di 10-11 anni -8% rispetto alla tendenza (circa 5.000 casi l'anno); nessun effetto significativo nei maschi",
         "Rogers e altri, PLOS Medicine 20(1), 2023", "https://doi.org/10.1371/journal.pmed.1004160"),
        ("Buono frutta e verdura per chi riceve aiuti alimentari", "Stati Uniti, Healthy Incentives Pilot (2011-2012), sperimentazione casuale: 30 centesimi in più per ogni dollaro speso in frutta e verdura",
         "consumo di frutta e verdura +26% (circa 0,24 tazze al giorno) rispetto al gruppo di controllo",
         "USDA, Evaluation of the Healthy Incentives Pilot, final report (2014)", "https://www.fns.usda.gov/snap/healthy-incentives-pilot-final-evaluation-report"),
        ("Mense scolastiche dall'agricoltura familiare", "Brasile, legge 11.947/2009: almeno il 30% degli acquisti del programma nazionale di alimentazione scolastica da agricoltori familiari",
         "studi riportano più reddito e vendite stabili per i piccoli produttori; la quota del 30% non è raggiunta ovunque",
         "Lei 11.947/2009", "https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2009/lei/l11947.htm"),
        ("Divieto di comprare sotto il costo di produzione", "Spagna, Ley 16/2021 sulla catena alimentare: ogni contratto copre il costo effettivo di produzione",
         "più contratti scritti e controlli AICA; non c'è una valutazione controfattuale sui redditi agricoli",
         "Ley 12/2013 modificata dalla Ley 16/2021", "https://www.boe.es/buscar/act.php?id=BOE-A-2013-7827"),
        ("Diritto di prelazione pubblica sulla terra", "Francia, SAFER: prelazione sulle vendite di terreni agricoli e riassegnazione con priorità all'insediamento",
         "strumento storico per l'insediamento; prezzi della terra in Francia tra i più bassi dell'Europa occidentale; effetti causali non isolati",
         "SAFER", "https://www.safer.fr/"),
        ("Aiuti ai giovani agricoltori", "UE, aiuti del primo e del secondo pilastro (Corte dei conti europea, relazione speciale 10/2017)",
         "aiuto del primo pilastro senza analisi dei bisogni e spesso a aziende dove il giovane ha un ruolo minore; il secondo pilastro (terra, capitale, formazione) funziona meglio",
         "Corte dei conti europea, relazione speciale 10/2017", "https://www.eca.europa.eu/Lists/ECADocuments/SR17_10/SR_YOUNG_FARMERS_IT.pdf"),
        ("Licenze per gli intermediari di manodopera", "Regno Unito, Gangmasters and Labour Abuse Authority",
         "buona pratica citata; nessuna valutazione controfattuale trovata (già in benchmark/lavoro_gruppi.md)",
         "GLAA", "https://www.gla.gov.uk/"),
        ("Condizionalità sociale della PAC", "Italia dal 2023 (anticipo sull'obbligo UE del 2025)",
         "319 aziende sanzionate comunicate ad AGEA nella campagna 2024; la convenzione per lo scambio dati con l'INL è del marzo 2025",
         "AGEA, Annual report 2025", U_AGEA),
    ]
    _salva_tab([{"misura": a, "contesto": b, "risultato": c, "studio_o_fonte": d, "url": e} for a, b, c, d, e in r],
               "03j_cosa_funziona", "studi e fonti ufficiali (vedi colonna url)", "vedi colonna url",
               "sintesi trascritte; i numeri sono degli autori o delle fonti; la ricerca sul Brasile è citata senza averla letta per intero")


# --- 3. Stime GovernAI ----------------------------------------------------------------------------------------

def stime(capi: pd.DataFrame) -> None:
    righe = []

    def add(stima, valore, unita, metodo):
        righe.append({"stima": stima, "valore": valore, "unita": unita, "metodo": metodo})

    # Paghe e giornate (INPS RA XXV, tab. 1.13)
    add("giornate retribuite per posizione di operaio agricolo (2025)", round(122e6 / 1018e3), "giornate", "122 mln giornate / 1.018 mila posizioni")
    add("giornate retribuite per posizione di dipendente privato extra agricolo (2025)", round(4474e6 / 18186e3), "giornate", "4.474 mln / 18.186 mila")
    add("imponibile annuo per posizione di operaio agricolo (2025)", round(10004e6 / 1018e3), "euro", "10.004 mln / 1.018 mila")
    add("imponibile annuo per posizione di dipendente privato extra agricolo (2025)", round(461039e6 / 18186e3), "euro", "461.039 mln / 18.186 mila")
    add("imponibile per giornata: operai agricoli (2025)", round(10004 / 122, 1), "euro", "10.004 mln / 122 mln giornate")
    add("imponibile per giornata: dipendenti privati extra agricoli (2025)", round(461039 / 4474, 1), "euro", "461.039 / 4.474")
    # Controlli
    add("ispezioni avviate in agricoltura ogni 100 aziende con operai (2025)", round(10044 / 164551 * 100, 1), "per 100", "10.044 / 164.551")
    add("imprese nella Rete del lavoro agricolo di qualità ogni 100 aziende con operai", round(12408 / 164551 * 100, 1), "per 100",
        "12.408 (luglio 2026) / 164.551 (2025)")
    add("condizionalità sociale: aziende sanzionate ogni 1.000 beneficiari PAC (campagna 2024, ordine di grandezza)", round(319 / 700000 * 1000, 2),
        "per 1.000", "319 / circa 700.000 beneficiari dei pagamenti diretti (ipotesi GovernAI sull'ordine di grandezza)")

    # Capi azienda (Eurostat ef_m_farmang)
    def v(df, **f):
        m = pd.Series(True, index=df.index)
        for k, x in f.items():
            m &= df[k].astype(str) == str(x)
        s = df.loc[m, "valore"]
        return float(s.sum()) if len(s) else None

    for geo in ["IT", "EU27_2020"]:
        for anno, stat in [("2020", "TOTAL"), ("2023", "ABVTH")]:
            base = dict(geo=geo, time=anno, statinfo=stat, so_eur="TOTAL", unit="HLD")
            tot = v(capi, **base, sex="T", age="TOTAL")
            if not tot:
                continue
            u40 = sum(v(capi, **base, sex="T", age=a) or 0 for a in ["Y_LT25", "Y25-34", "Y35-39"])
            o65 = v(capi, **base, sex="T", age="Y_GE65") or 0
            f = v(capi, **base, sex="F", age="TOTAL") or 0
            add(f"capi azienda sotto i 40 anni, {geo} {anno} ({stat})", round(u40 / tot * 100, 1), "%", "ef_m_farmang, Y_LT25+Y25-34+Y35-39 / TOTAL")
            add(f"capi azienda di 65 anni e più, {geo} {anno} ({stat})", round(o65 / tot * 100, 1), "%", "ef_m_farmang")
            add(f"capi azienda donne, {geo} {anno} ({stat})", round(f / tot * 100, 1), "%", "ef_m_farmang")
            if o65 and u40:
                add(f"capi azienda di 65 anni e più per ogni capo sotto i 40, {geo} {anno} ({stat})", round(o65 / u40, 1), "rapporto", "ef_m_farmang")
    # Piccole e grandi aziende (Italia 2020, tutte le aziende)
    base = dict(geo="IT", time="2020", statinfo="TOTAL", sex="T", age="TOTAL")
    tot_h, tot_e, tot_ha = (v(capi, **base, so_eur="TOTAL", unit=u) for u in ("HLD", "EUR", "HA"))
    if tot_h:
        pic_h = sum(v(capi, **base, so_eur=s, unit="HLD") or 0 for s in ["KE_GE0_LT2", "KE2-7"])
        pic_e = sum(v(capi, **base, so_eur=s, unit="EUR") or 0 for s in ["KE_GE0_LT2", "KE2-7"])
        gr_h, gr_e, gr_ha = (v(capi, **base, so_eur="KE_GE100", unit=u) or 0 for u in ("HLD", "EUR", "HA"))
        add("aziende con produzione standard sotto 8.000 euro, Italia 2020", round(pic_h / tot_h * 100, 1), "% delle aziende", "ef_m_farmang KE_GE0_LT2+KE2-7")
        add("quota della produzione standard delle aziende sotto 8.000 euro, Italia 2020", round(pic_e / tot_e * 100, 1), "% della produzione", "ef_m_farmang")
        add("aziende con produzione standard di 100.000 euro e più, Italia 2020", round(gr_h / tot_h * 100, 1), "% delle aziende", "ef_m_farmang KE_GE100")
        add("quota della produzione standard delle aziende da 100.000 euro e più, Italia 2020", round(gr_e / tot_e * 100, 1), "% della produzione", "ef_m_farmang")
        add("quota della superficie delle aziende da 100.000 euro e più, Italia 2020", round(gr_ha / tot_ha * 100, 1), "% della SAU", "ef_m_farmang")
        o_ha = v(capi, geo="IT", time="2020", statinfo="TOTAL", sex="T", age="Y_GE65", so_eur="TOTAL", unit="HA") or 0
        add("quota della superficie agricola guidata da capi di 65 anni e più, Italia 2020", round(o_ha / tot_ha * 100, 1), "% della SAU", "ef_m_farmang")
        bf = dict(geo="IT", time="2020", statinfo="TOTAL", sex="F", age="TOTAL", so_eur="TOTAL")
        for u, lab in [("HA", "della superficie"), ("EUR", "della produzione standard")]:
            add(f"quota {lab} nelle aziende guidate da donne, Italia 2020", round((v(capi, **bf, unit=u) or 0) / v(capi, **base, so_eur="TOTAL", unit=u) * 100, 1),
                "%", "ef_m_farmang sex=F / T")
        for eta in ["Y25-34", "Y_GE65"]:
            b2 = dict(geo="IT", time="2020", statinfo="TOTAL", sex="T", age=eta, so_eur="TOTAL")
            add(f"produzione standard media per azienda, capi {eta}, Italia 2020", round(v(capi, **b2, unit="EUR") / v(capi, **b2, unit="HLD")),
                "euro", "ef_m_farmang EUR / HLD; media di tutte le aziende 50.079")
    # Paga oraria dei dipendenti: contabilità nazionale
    try:
        c = pd.read_csv(SERIE / "03j_redditi_lavoro_dipendente.csv")
        e = pd.read_csv(SERIE / "03j_dipendenti_ore.csv")
        a = int(min(c[c.geo == "IT"].time.max(), e[e.geo == "IT"].time.max()))
        for nace in ["A", "TOTAL"]:
            d1 = c[(c.geo == "IT") & (c.nace_r2 == nace) & (c.time == a)].valore.iloc[0]
            hw = e[(e.geo == "IT") & (e.nace_r2 == nace) & (e.time == a) & (e.na_item == "SAL_DC") & (e.unit == "THS_HW")].valore.iloc[0]
            add(f"redditi da lavoro dipendente per ora lavorata, {'agricoltura' if nace == 'A' else 'totale economia'}, Italia {a}",
                round(d1 * 1e6 / (hw * 1e3), 1), "euro/ora", "nama_10_a10 D1 / nama_10_a10_e SAL_DC THS_HW; comprende i contributi del datore")
    except Exception as ex:  # noqa: BLE001
        print("stima paga oraria non riuscita:", ex)
    # Pensioni: confronto
    add("importo medio delle nuove pensioni CDCM rispetto alla media di tutte le gestioni", round(724 / 1218 * 100), "%",
        "724 euro (CDCM 2024, INPS flussi) / 1.218 euro (tutte le gestioni 2024, sintesi di stampa dei dati INPS)")
    _salva_tab(righe, "03j_stime_gruppi", "elaborazione GovernAI su Eurostat, INPS, INL, AGEA", "",
               "[Stima]: rapporti semplici tra cifre ufficiali; le posizioni INPS contano rapporti, non persone; il numero di beneficiari PAC è un ordine di grandezza")


def main() -> int:
    scarica_pdf()
    capi = capi_azienda()
    lavoro_agricolo()
    diete_e_territori()
    _prova(irregolari_istat)
    cifre_trascritte()
    okkio_regioni()
    pac_distribuzione()
    cosa_funziona()
    stime(capi)
    s = pd.read_csv(SERIE / "03j_stime_gruppi.csv")
    print(s[["stima", "valore", "unita"]].to_string(index=False))
    print("Serie 03j salvate.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
