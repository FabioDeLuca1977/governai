"""Area 09 (pubblica amministrazione): quanto guadagni. Come pesa il rapporto con la burocrazia per livello di reddito.

Che cosa fa:
1. Scarica da Eurostat:
   - l'uso dei servizi pubblici online (isoc_ciegi_ac) per titolo di studio, età, condizione e cittadinanza:
     interazione con la PA, richiesta di prestazioni, dichiarazione dei redditi online, richiesta di certificati.
     L'Italia non trasmette a Eurostat la scomposizione per quartile di reddito familiare (HHI_Q1-Q4: nessun dato
     dal 2015), quindi il titolo di studio fa da indicatore indiretto del reddito;
     Italia a confronto con UE, Germania, Francia, Spagna, Estonia, Paesi Bassi, Belgio, Danimarca, Portogallo;
   - le competenze digitali almeno di base (isoc_sk_dskl_i21) per gli stessi gruppi.
2. Scarica i documenti ufficiali (PDF) in dati/raw/09i_* e controlla che le frasi chiave con le cifre trascritte
   compaiano davvero nel testo (come 10d_fisco_amministrazione.py). Se un controllo fallisce lo script si ferma.
3. Salva le tabelle lette nei documenti:
   - take-up (quota di aventi diritto che ricevono la prestazione) di Assegno unico, Bonus nuovi nati,
     Bonus asilo nido per ISEE, Reddito di cittadinanza (INPS, Osservatorio AUU, WorkINPS);
   - DSU ISEE per canale di presentazione 2020-2025 (INPS, XXV Rapporto annuale, tab. b4.2.1);
   - Assegno unico per classe di ISEE: chi non presenta l'ISEE riceve l'importo minimo (Osservatorio AUU, tav. 5.1).
4. Calcola [Stima]:
   - la copertura dell'Assegno di inclusione rispetto alla platea potenziale stimata dalla Banca d'Italia e alle
     famiglie in povertà assoluta;
   - quanto perdono, in scenari, le famiglie con ISEE basso che non presentano l'ISEE e ricevono l'AUU minimo;
   - la spesa pubblica per l'intermediazione (CAF e patronati).
5. Registra le cifre trascritte a mano (09i_cifre_trascritte) con fonte e URL per ogni cifra.

Esecuzione: python 09i_pa_redditi.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive dati/serie/09i_*.csv e li registra in _registro_09i.csv. I PDF vanno in dati/raw/ (ignorata da git).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pandas as pd

from fonti import RAW, eurostat, salva, scarica

AREA = "09i"
PAESI = ["IT", "EU27_2020", "DE", "FR", "ES", "EE", "NL", "BE", "DK", "PT"]
GRUPPI = {
    "IND_TOTAL": "tutti (16-74 anni)",
    "I0_2": "istruzione bassa (fino alla licenza media)",
    "I3_4": "istruzione media (diploma)",
    "I5_8": "istruzione alta (laurea)",
    "Y16_24": "16-24 anni",
    "Y65_74": "65-74 anni",
    "Y75_MAX": "75 anni e più",
    "RF_GE2": "almeno due tra: 55-74 anni, istruzione bassa, non occupato o pensionato",
    "IND_DEG3": "abita in zone rurali",
    "CC_EXT_EU": "cittadini di Paesi extra UE",
}
INDICATORI = {
    "I_IUGOV1": "ha interagito online con la PA negli ultimi 12 mesi",
    "I_IGOVBE": "ha chiesto online prestazioni o agevolazioni",
    "I_IGOVTAX2": "ha presentato online la propria dichiarazione dei redditi",
    "I_IGOVODC": "ha chiesto online documenti o certificati",
}

# --- Documenti ufficiali -------------------------------------------------------------------------------------------

DOC = {
    "09i_auu_relazione_2025.pdf": "https://famiglia.governo.it/media/22fijmv1/relazione-quinta-auu_def_vistata.pdf",
    "09i_inps_auu_takeup_2023.pdf": ("https://www.inps.it/content/dam/inps-site/pdf/allegatinews/Statistiche_%20generali_su_AUU_e_"
                                     "takeup_della_misura_intervento_di_Elisabetta_Di_Tommaso_(Coordinamento_Generale_"
                                     "Statistico_Attuariale-INPS).pdf"),
    "09i_inps_rapporto_annuale_2026.pdf": "https://www.affaritaliani.it/wp-content/uploads/2026/07/Rapporto_annuale_XXV_2026.pdf",
    "09i_workinps_94_rdc_takeup.pdf": ("https://www.inps.it/content/dam/inps-site/pdf/dati-analisi-bilanci/attivita-ricerca/"
                                       "visitinps-scholars/2025/94_WIP25_Gatta_Gallo_Baldini.pdf"),
    "09i_baldini_toso_adi_auu.pdf": ("https://cris.unibo.it/retrieve/fbd4b17d-1dbe-4298-aac4-06c3f13ea0bd/"
                                     "baldini_toso_1marzo2025%20finale%20rev%2015%20aprile.pdf"),
    "09i_mlps_patronati_riparto_2022.pdf": "https://www.bollettinoadapt.it/wp-content/uploads/2025/11/111394.pdf",
}
URL = {k.removeprefix("09i_").removesuffix(".pdf"): v for k, v in DOC.items()}
FONTE = {
    "auu_relazione_2025": "Osservatorio nazionale per l'Assegno unico, Relazione annuale nov. 2024-ott. 2025 (Dipartimento per le politiche della famiglia)",
    "inps_auu_takeup_2023": "INPS, Coordinamento generale statistico attuariale, «Statistiche generali sull'AUU e take-up della misura» (E. Di Tommaso), 20/4/2023",
    "inps_rapporto_annuale_2026": "INPS, XXV Rapporto annuale (luglio 2026; copia del PDF pubblicata da affaritaliani.it)",
    "workinps_94_rdc_takeup": "Gatta, Gallo, Baldini, «Understanding the non-take-up of the Italian Minimum Income Scheme», WorkINPS Papers n. 94, 2025",
    "baldini_toso_adi_auu": "Baldini, Toso, «L'Assegno di inclusione e l'Assegno unico e universale per i figli», Politica economica 2024 (postprint)",
    "mlps_patronati_riparto_2022": "Ministero del lavoro, decreto di riparto provvisorio del Fondo patronati, anno di attività 2022 (copia ADAPT)",
}

# Frasi che devono comparire nei PDF (spazi e a-capo ignorati): garantiscono che le cifre trascritte sotto ci siano.
CONTROLLI = [
    ("09i_auu_relazione_2025.pdf", "il take-up si attesta al 94,8%, con 10,13 milioni di figli beneficiari a fronte di 10,69 milioni"),
    ("09i_auu_relazione_2025.pdf", "pari al 93,9%, con 9,90 milioni di figli"),
    ("09i_auu_relazione_2025.pdf", "attestandosi nel 2024 al 98,4% e nel 2025 al 97,9%, a fronte di valori pari rispettivamente al"),
    ("09i_auu_relazione_2025.pdf", "92,7% e 91,6% nel Nord e al 93,2% e 92,2% nel Centro"),
    ("09i_auu_relazione_2025.pdf", "tramite i patronati (circa 54,3% del totale)"),
    ("09i_auu_relazione_2025.pdf", "attraverso i canali telematici dell'INPS (circa 41,1%)"),
    ("09i_inps_auu_takeup_2023.pdf", "Takeup generale: 88%(9,65 milioni/10,92 milioni)"),
    ("09i_inps_auu_takeup_2023.pdf", "Prato (takeup 1-17 76%)"),
    ("09i_inps_auu_takeup_2023.pdf", "Crotone(takeup 1-17 96%)"),
    ("09i_inps_rapporto_annuale_2026.pdf", "con un take-up di circa il 31% nel 2025"),
    ("09i_inps_rapporto_annuale_2026.pdf", "che raggiungono circa il 55% nel 2025"),
    ("09i_inps_rapporto_annuale_2026.pdf", "attestate intorno al 41%"),
    ("09i_inps_rapporto_annuale_2026.pdf", "0 e 3 anni e con ISEE inferiore a 25.000 euro, il take-up nel periodo 2017-"),
    ("09i_inps_rapporto_annuale_2026.pdf", "2019 era pari al 8,78%, mentre dopo il cambiamento normativo è aumenta-"),
    ("09i_inps_rapporto_annuale_2026.pdf", "Nel 2025 in Italia sono nati 355.435"),
    ("09i_inps_rapporto_annuale_2026.pdf", "259.287 hanno ricevuto il BNN e 330.213 l'AUU"),
    ("09i_inps_rapporto_annuale_2026.pdf", "il 16% del totale delle DSU presentate (11 mln)"),
    ("09i_inps_rapporto_annuale_2026.pdf", "il 99% delle DSU presentate senza la modalità precompilata è stato trasmesso tramite CAF"),
    ("09i_workinps_94_rdc_takeup.pdf", "estimate an average take-up of 61.3% in 2021"),
    ("09i_workinps_94_rdc_takeup.pdf", "where the highest take-up is 53.8% in April 2021 and the lowest is 44.2% in December 2021"),
    ("09i_workinps_94_rdc_takeup.pdf", "reaches a maximum of 71.8% in March"),
    ("09i_baldini_toso_adi_auu.pdf", "quasi 608 mila (il numero di persone coinvolte quasi 1,409 milioni) e l'importo medio erogato di 627 euro"),
    ("09i_baldini_toso_adi_auu.pdf", "Italia 608 2.217 100 100"),
    ("09i_baldini_toso_adi_auu.pdf", "solo il 9% dei nuclei che"),
    ("09i_mlps_patronati_riparto_2022.pdf", "l'importo definitivo del Fondo è attestato in euro 486.665.801,94"),
]


def testo_pdf(path: Path) -> str:
    import pymupdf  # PyMuPDF
    with pymupdf.open(path) as doc:
        return "\n".join(p.get_text() for p in doc)


def _norm(s: str) -> str:
    s = s.replace("’", "'").replace("‘", "'").replace("­", "")
    return re.sub(r"\s+", "", s)


def documenti() -> dict[str, str]:
    testi = {}
    for nome, url in DOC.items():
        p = RAW / nome
        if not p.exists() or p.stat().st_size < 10_000:
            scarica(url, nome)
        testi[nome] = testo_pdf(p)
    errori = [(f, s) for f, s in CONTROLLI if _norm(s) not in _norm(testi[f])]
    for f, s in errori:
        print(f"CONTROLLO FALLITO in {f}: «{s}»")
    if errori:
        raise SystemExit("cifre trascritte non trovate nei PDF: verificare prima di usare le serie")
    print(f"controlli sulle trascrizioni: {len(CONTROLLI)} superati")
    return testi


# --- Eurostat ----------------------------------------------------------------------------------------------------

def egov_gruppi() -> pd.DataFrame:
    """Uso dei servizi pubblici online per gruppo sociale (% delle persone 16-74 anni)."""
    d = eurostat("isoc_ciegi_ac", geo=PAESI, unit="PC_IND", indic_is=list(INDICATORI), ind_type=list(GRUPPI), since="2022")
    d["indicatore"] = d.indic_is.map(INDICATORI)
    d["gruppo"] = d.ind_type.map(GRUPPI)
    out = d[["indic_is", "indicatore", "ind_type", "gruppo", "geo", "time", "valore", "flag"]].copy()
    out.attrs.update(d.attrs)
    return out


def competenze_gruppi() -> pd.DataFrame:
    """Persone con competenze digitali almeno di base (% 16-74 anni) per gruppo sociale."""
    d = eurostat("isoc_sk_dskl_i21", geo=PAESI, unit="PC_IND", indic_is="I_DSK2_BAB", ind_type=list(GRUPPI), since="2021")
    d["gruppo"] = d.ind_type.map(GRUPPI)
    out = d[["ind_type", "gruppo", "geo", "time", "valore", "flag"]].copy()
    out.attrs.update(d.attrs)
    return out


# --- Tabelle lette nei documenti ---------------------------------------------------------------------------------

def take_up() -> pd.DataFrame:
    """Take-up delle prestazioni a domanda: quota degli aventi diritto (o della popolazione di riferimento) che le riceve."""
    A, T, R, W = URL["auu_relazione_2025"], URL["inps_auu_takeup_2023"], URL["inps_rapporto_annuale_2026"], URL["workinps_94_rdc_takeup"]
    r = [
        # prestazione, gruppo, periodo, take-up %, definizione, fonte, url
        ("Assegno unico", "Italia, figli 0-20 anni", "2022", 88.0, "figli pagati / residenti 0-20 (9,65 / 10,92 mln)", FONTE["inps_auu_takeup_2023"], T),
        ("Assegno unico", "Italia, figli 1-17 anni", "2022", 90.0, "7,8 / 8,6 mln", FONTE["inps_auu_takeup_2023"], T),
        ("Assegno unico", "provincia di Prato, 1-17 anni (molti stranieri)", "2022", 76.0, "minimo provinciale indicato", FONTE["inps_auu_takeup_2023"], T),
        ("Assegno unico", "provincia di Crotone, 1-17 anni", "2022", 96.0, "", FONTE["inps_auu_takeup_2023"], T),
        ("Assegno unico", "provincia di Milano, 1-17 anni", "2022", 87.0, "reddito medio alto", FONTE["inps_auu_takeup_2023"], T),
        ("Assegno unico", "Italia, figli 0-20 anni", "2024", 94.8, "10,13 / 10,69 mln", FONTE["auu_relazione_2025"], A),
        ("Assegno unico", "Nord", "2024", 92.7, "", FONTE["auu_relazione_2025"], A),
        ("Assegno unico", "Centro", "2024", 93.2, "", FONTE["auu_relazione_2025"], A),
        ("Assegno unico", "Mezzogiorno", "2024", 98.4, "", FONTE["auu_relazione_2025"], A),
        ("Assegno unico", "Italia, figli 0-20 anni", "gen-ott 2025", 93.9, "9,90 / 10,54 mln", FONTE["auu_relazione_2025"], A),
        ("Assegno unico", "nati nel 2025", "2025", 92.9, "330.213 / 355.435 nati", FONTE["inps_rapporto_annuale_2026"], R),
        ("Bonus nuovi nati (1.000 euro, ISEE fino a 40.000)", "nati nel 2025", "2025", 72.9, "259.287 / 355.435 nati, compresi i non aventi diritto per ISEE", FONTE["inps_rapporto_annuale_2026"], R),
        ("Bonus asilo nido", "ISEE sotto 25.000 euro", "2025", 31.0, "bambini 0-3 anni con AUU", FONTE["inps_rapporto_annuale_2026"], R),
        ("Bonus asilo nido", "ISEE 25.000-40.000 euro", "2025", 55.0, "bambini 0-3 anni con AUU", FONTE["inps_rapporto_annuale_2026"], R),
        ("Bonus asilo nido", "ISEE oltre 40.000 o non presentato", "2025", 41.0, "bambini 0-3 anni con AUU", FONTE["inps_rapporto_annuale_2026"], R),
        ("Bonus asilo nido", "ISEE sotto 25.000 euro", "2017-2019", 8.78, "prima della riforma 2020", FONTE["inps_rapporto_annuale_2026"], R),
        ("Bonus asilo nido", "ISEE sotto 25.000 euro", "2020-2023", 18.87, "dopo la riforma 2020", FONTE["inps_rapporto_annuale_2026"], R),
        ("Bonus asilo nido", "ISEE 25.000-40.000 euro", "2017-2019", 22.59, "", FONTE["inps_rapporto_annuale_2026"], R),
        ("Bonus asilo nido", "ISEE 25.000-40.000 euro", "2020-2023", 39.0, "circa", FONTE["inps_rapporto_annuale_2026"], R),
        ("Bonus asilo nido", "ISEE oltre 40.000 o non presentato", "2017-2019", 19.25, "", FONTE["inps_rapporto_annuale_2026"], R),
        ("Bonus asilo nido", "ISEE oltre 40.000 o non presentato", "2020-2023", 29.98, "", FONTE["inps_rapporto_annuale_2026"], R),
        ("Reddito di cittadinanza", "Italia", "2019", 61.3, "microsimulazione, 1,1 mln percettori su 1,8 mln aventi diritto", FONTE["workinps_94_rdc_takeup"], W),
        ("Reddito di cittadinanza", "Italia", "2020", 73.4, "microsimulazione", FONTE["workinps_94_rdc_takeup"], W),
        ("Reddito di cittadinanza", "Italia", "2021", 61.3, "dati INPS sui nuclei con ISEE; limite superiore (esclude chi non ha ISEE)", FONTE["workinps_94_rdc_takeup"], W),
        ("Reddito di cittadinanza", "Nord-Est, minimo mensile", "dic 2021", 44.2, "", FONTE["workinps_94_rdc_takeup"], W),
        ("Reddito di cittadinanza", "Nord-Est, massimo mensile", "apr 2021", 53.8, "", FONTE["workinps_94_rdc_takeup"], W),
        ("Reddito di cittadinanza", "Sud e Isole, massimo mensile", "mar 2021", 71.8, "", FONTE["workinps_94_rdc_takeup"], W),
        ("Reddito di cittadinanza", "Sud e Isole, minimo mensile", "nov 2021", 61.7, "", FONTE["workinps_94_rdc_takeup"], W),
    ]
    return pd.DataFrame(r, columns=["prestazione", "gruppo", "periodo", "take_up_pct", "definizione", "fonte", "url"])


def dsu_canali() -> pd.DataFrame:
    """DSU ISEE per compilatore e modalità (INPS, XXV Rapporto annuale, tab. b4.2.1). Ogni riga somma al totale."""
    righe = [  # anno, non precompilata cittadino, non precompilata CAF, precompilata cittadino, precompilata CAF, totale
        (2020, 280_140, 7_919_004, 442_205, 1_849, 8_643_198),
        (2021, 204_731, 8_145_581, 574_531, 6_176, 8_931_019),
        (2022, 225_331, 9_569_437, 956_857, 10_899, 10_762_524),
        (2023, 181_508, 9_510_596, 1_109_105, 12_414, 10_813_623),
        (2024, 106_632, 8_821_112, 1_431_739, 14_347, 10_373_830),
        (2025, 95_622, 9_183_539, 1_737_564, 15_839, 11_032_564),
    ]
    d = pd.DataFrame(righe, columns=["anno", "non_precompilata_cittadino", "non_precompilata_caf", "precompilata_cittadino",
                                     "precompilata_caf", "totale"])
    somma = d.iloc[:, 1:5].sum(axis=1)
    assert (somma == d.totale).all(), "le righe della tabella b4.2.1 non sommano al totale"
    d["quota_caf_pct"] = ((d.non_precompilata_caf + d.precompilata_caf) / d.totale * 100).round(1)
    d["quota_precompilata_pct"] = ((d.precompilata_cittadino + d.precompilata_caf) / d.totale * 100).round(1)
    return d


def auu_per_isee() -> pd.DataFrame:
    """Richiedenti AUU pagati per classe di ISEE, dicembre 2024 (Osservatorio AUU, tav. 5.1, ultima colonna)."""
    r = [
        ("fino a 17.090,61", 2_831_952, 1.67, 372),
        ("di cui fino a 5.696,87", 916_246, 1.73, 388),
        ("5.696,88-11.393,74", 1_052_303, 1.71, 379),
        ("11.393,75-17.090,61", 863_403, 1.57, 346),
        ("17.090,62-22.787,48", 662_459, 1.52, 312),
        ("22.787,49-28.484,35", 461_046, 1.49, 257),
        ("28.484,36-34.181,22", 297_174, 1.48, 205),
        ("34.181,23-39.878,09", 183_433, 1.47, 155),
        ("39.878,10-45.574,96", 104_474, 1.46, 108),
        ("oltre 45.574,96", 176_028, 1.42, 78),
        ("ISEE non presentato", 1_204_461, 1.43, 82),
        ("totale", 5_921_027, 1.56, 269),
    ]
    d = pd.DataFrame(r, columns=["classe_isee_euro", "richiedenti_pagati", "figli_medi", "importo_medio_mensile_euro"])
    d["mese"] = "dicembre 2024"
    return d


# --- Stime ----------------------------------------------------------------------------------------------------------

def stime() -> pd.DataFrame:
    """[Stima] Calcoli GovernAI con ipotesi dichiarate."""
    righe = []
    # 1. Copertura ADI
    adi_dic24, platea_bdi, poveri_ass_23 = 608_000, 1_200_000, 2_217_000
    righe.append(("copertura_adi_su_platea_bdi", round(adi_dic24 / platea_bdi * 100, 1), "%",
                  "nuclei ADI pagati a dic. 2024 (608 mila, INPS via Baldini-Toso) / platea potenziale stimata da Banca d'Italia "
                  "con il modello BIMic (1,2 mln, Occasional paper dic. 2023). Anni e definizioni diversi: ordine di grandezza."))
    righe.append(("copertura_adi_su_poveri_assoluti", round(adi_dic24 / poveri_ass_23 * 100, 1), "%",
                  "608 mila nuclei ADI / 2,217 mln famiglie in povertà assoluta 2023 (ISTAT). Non è un take-up: molte famiglie povere "
                  "non hanno diritto all'ADI (requisiti categoriali, patrimonio, residenza)."))
    # 2. AUU senza ISEE: perdita in scenari
    senza_isee, imp_senza, imp_basso = 1_204_461, 82, 372
    perdita_annua = (imp_basso - imp_senza) * 12
    for quota in (0.05, 0.10, 0.20):
        n = senza_isee * quota
        righe.append((f"auu_perdita_senza_isee_scenario_{int(quota*100)}pct", round(n * perdita_annua / 1e9, 2), "mld euro/anno",
                      f"se il {int(quota*100)}% dei {senza_isee:,} richiedenti AUU senza ISEE (dic. 2024) avesse un ISEE sotto 17.090 euro, "
                      f"perderebbe {perdita_annua:,} euro l'anno a nucleo (372 contro 82 euro al mese, medie di dicembre 2024). "
                      "La quota vera non è nota: scenario illustrativo.".replace(",", ".")))
    # 3. Bonus nuovi nati: nati con AUU ma senza BNN
    righe.append(("bnn_nati_con_auu_senza_bnn_quota", 22, "% dei nati 2025 con AUU",
                  "INPS RA XXV: il 22% dei nati 2025 con almeno un pagamento AUU non ha avuto il BNN; parte ha ISEE oltre 40.000 o non lo ha presentato."))
    # 4. Intermediazione pubblica
    caf_730, patronati = 0.195, 0.487
    righe.append(("spesa_pubblica_intermediazione_nota", round(caf_730 + patronati, 2), "mld euro/anno",
                  "tetto compensi CAF e professionisti per il 730 (195,3 mln, decreto MEF 29/4/2026) + Fondo patronati (486,7 mln, anno 2022). "
                  "Esclusi i compensi INPS ai CAF per le DSU ISEE (importo non trovato): la spesa totale è più alta."))
    # 5. Quote dei canali
    righe.append(("dsu_tramite_caf_2025", 83.4, "%", "(9.183.539 + 15.839) / 11.032.564, INPS RA XXV tab. b4.2.1"))
    righe.append(("730_tramite_intermediari_2025", round(19.7 / 24.7 * 100, 1), "%",
                  "19,7 mln di 730 inviati da CAF e professionisti su 24,7 mln (campagna 2025, informazionefiscale.it su dati AdE)"))
    return pd.DataFrame(righe, columns=["stima", "valore", "unita", "ipotesi"])


def cifre_trascritte() -> pd.DataFrame:
    """Cifre lette in documenti ufficiali e studi (PDF o pagine web): non scaricabili come serie."""
    A, T, R, W, B, P = (URL[k] for k in ["auu_relazione_2025", "inps_auu_takeup_2023", "inps_rapporto_annuale_2026",
                                          "workinps_94_rdc_takeup", "baldini_toso_adi_auu", "mlps_patronati_riparto_2022"])
    BDI = "https://www.bancaditalia.it/pubblicazioni/qef/2023-0820/index.html"
    CAF = "https://www.informazionefiscale.it/precompilata-2026-caf-rimborsi-taglio-risorse"
    CAF2 = "https://www.informazionefiscale.it/Taglio-rimborsi-CAF-730-precompilato-Legge-di-Bilancio-2026"
    INPSC = "https://www.inps.it/it/it/inps-comunica/notizie/dettaglio-news-page.news.2026.04.certificazione-isee-2026-convenzione-tra-l-istituto-e-i-caf.html"
    PATR = "https://www.camera.it/temiap/2026/01/14/OCD177-8735.pdf"
    OCPI = "https://osservatoriocpi.unicatt.it/pubblicazioni/2025/i-tempi-di-pagamento-della-pa-migliorano-ma-sono-sottostimati.html"
    CDS = "https://trasparenza.cds.giustizia-amministrativa.it/documents/1284375/1478421/01+.pdf/f933d5cb-5b5b-196f-4504-d7a9de17dc0b"
    OECD = "https://www.oecd.org/en/publications/modernising-access-to-social-protection_af31746d-en.html"
    DREES = "https://drees.solidarites-sante.gouv.fr/publications-communique-de-presse/etudes-et-resultats/260506-non-recours-au-rsa-fin-2021"
    EIPA = "https://www.eipa.eu/epsa/aset-automatic-social-energy-tariff/"
    OPSI = "https://oecd-opsi.org/innovations/proactive-family-benefits/"
    ARERA = "https://arera.it/allegati/docs/20/204-20.pdf"
    ROTT = "https://www.investireoggi.it/rottamazione-quinquies-domande-chiuse-non-per-tutti-i-numeri-in-attesa-del-verdetto/"
    EB = "https://single-market-economy.ec.europa.eu/news/europes-small-and-medium-sized-enterprises-remain-ambitious-continue-face-persistent-hurdles-scaling-2025-07-02_en"
    r = [
        # Assegno unico
        ("auu_takeup_2022", 88, "%", "2022", "INPS, take-up AUU (9,65 mln figli con almeno un AUU / 10,92 mln residenti 0-20)", T),
        ("auu_takeup_1_17_2022", 90, "%", "2022", "INPS, take-up AUU 1-17 anni (7,8 / 8,6 mln); più basso dove i redditi sono alti e dove ci sono più stranieri", T),
        ("auu_takeup_2024", 94.8, "%", "2024", "Osservatorio AUU, Relazione 2025, tav. 2.1", A),
        ("auu_takeup_mezzogiorno_2024", 98.4, "%", "2024", "Osservatorio AUU, Relazione 2025 (Nord 92,7%, Centro 93,2%)", A),
        ("auu_domande_tramite_patronato", 54.3, "% domande", "2024-2025", "Osservatorio AUU, Relazione 2025, par. 1.3 (cittadini online 41,1%, altri canali 4,4%)", A),
        ("auu_richiedenti_senza_isee_dic2024", 1_204_461, "richiedenti", "dic-2024", "Osservatorio AUU, Relazione 2025, tav. 5.1 (importo medio 82 euro/mese)", A),
        ("auu_importo_medio_isee_basso_dic2024", 372, "euro/mese per richiedente", "dic-2024", "Osservatorio AUU, tav. 5.1 (ISEE fino a 17.090,61 euro; 2,83 mln richiedenti)", A),
        ("auu_figli_senza_isee_2025", 1_678_635, "figli", "2025", "Osservatorio AUU, Relazione 2025, tavola dei figli per classe di ISEE (importo medio 58 euro/figlio)", A),
        # Bonus nuovi nati e nido
        ("bnn_quota_nati_2025", 72.9, "% dei nati", "2025", "INPS, XXV Rapporto annuale, tab. 2.11 (259.287 su 355.435 nati)", R),
        ("auu_takeup_nati_2025", 92.9, "% dei nati", "2025", "INPS, XXV Rapporto annuale, tab. 2.11", R),
        ("bonus_nido_takeup_isee_basso_2025", 31, "%", "2025", "INPS, XXV Rapporto annuale, graf. 2.5 (ISEE < 25.000)", R),
        ("bonus_nido_takeup_isee_medio_2025", 55, "%", "2025", "INPS, XXV Rapporto annuale, graf. 2.5 (ISEE 25.000-40.000)", R),
        ("bonus_nido_takeup_isee_alto_2025", 41, "%", "2025", "INPS, XXV Rapporto annuale, graf. 2.5 (ISEE > 40.000 o non presentato)", R),
        ("bonus_nido_takeup_sud_2025", 29, "%", "2025", "INPS, XXV Rapporto annuale, graf. 2.6 (Centro 43%, Nord 38%)", R),
        # ISEE
        ("dsu_presentate_2025", 11_032_564, "DSU", "2025", "INPS, XXV Rapporto annuale, tab. b4.2.1", R),
        ("dsu_precompilate_2025", 1.7, "mln (16%)", "2025", "INPS, XXV Rapporto annuale, box 4.2 (99,1% senza CAF)", R),
        ("dsu_non_precompilate_tramite_caf", 99, "%", "2025", "INPS, XXV Rapporto annuale, box 4.2", R),
        ("dsu_pensionati_non_occupati_non_precompilata", 34, "% dichiaranti", "2025", "INPS, XXV Rapporto annuale, box 4.2 (13% nella precompilata)", R),
        # Reddito minimo
        ("rdc_takeup_2021", 61.3, "%", "2021", "WorkINPS 94 (limite superiore: esclude le famiglie povere senza ISEE)", W),
        ("rdc_aventi_diritto_2021", 2.0, "mln nuclei", "2021", "WorkINPS 94, tab. 2", W),
        ("adi_nuclei_dic2024", 608_000, "nuclei", "dic-2024", "Baldini-Toso su dati INPS (1,409 mln persone; 627 euro medi)", B),
        ("adi_nuclei_almeno_un_pagamento_2024", 752_000, "nuclei", "2024", "Baldini-Toso su dati INPS", B),
        ("adi_nuclei_sud_isole_dic2024", 421_000, "nuclei (69%)", "dic-2024", "Baldini-Toso, tab. 2 (famiglie in povertà assoluta 2023: 39% al Sud, 45% al Nord)", B),
        ("adi_richiedente_straniero", 9, "% nuclei", "dic-2024", "Baldini-Toso (31% delle famiglie in povertà assoluta ha componenti stranieri)", B),
        ("adi_platea_potenziale_bdi", 1.2, "mln nuclei", "2023", "Banca d'Italia, Bovini-Dicarlo-Tomasi, Occasional paper 820, dic. 2023 (RdC: 2,1 mln)", BDI),
        # CAF e patronati
        ("caf_730_tetto_compensi_2026", 195.3, "mln euro", "2026", "Decreto MEF 29/4/2026 (taglio di 21,6 mln, -10%, art. 129 c. 5 ddl bilancio 2026)", CAF),
        ("730_inviati_totale_2025", 24.7, "mln", "2025", "AdE via informazionefiscale.it (5 mln inviati direttamente, 19,7 tramite intermediari)", CAF2),
        ("convenzione_inps_caf_isee_2026", 1442, "n. messaggio INPS", "30-apr-2026", "INPS, messaggio n. 1442/2026: convenzione CAF-ISEE 2026 (compensi non pubblicati nella notizia)", INPSC),
        ("fondo_patronati_2022", 486.67, "mln euro", "2022", "MLPS, decreto di riparto provvisorio anno 2022 (0,199% dei contributi previdenziali)", P),
        ("patronati_ultimo_riparto_definitivo", 2017, "anno di attività", "mag-2025", "MLPS, Relazione al Parlamento ex art. 19 l. 152/2001, anno 2024 (Doc. CXCIII n. 4): riparto definitivo fermo al 2017 per ritardi delle ispezioni", PATR),
        ("patronati_punti_dichiarati_2023", 8_140_174, "punti", "2023", "MLPS, Relazione patronati 2024, tab. 1 (attività dichiarata; non verificata dalle ispezioni)", PATR),
        # Pagamenti PA
        ("pa_tempo_medio_pagamento_2024", 30, "giorni", "2024", "OCPI su dati MEF-PCC (43 nel 2019), ponderato per importo dalla data della fattura", OCPI),
        ("pa_importi_pagati_in_tempo_2024", 81.5, "%", "2024", "OCPI su dati MEF-PCC (69,5% nel 2019; Stato 69,5%)", OCPI),
        ("pa_tempo_pagamento_intrum_2024", 70, "giorni", "2024", "Intrum citato da OCPI (60 nel 2019; metodo diverso)", OCPI),
        ("pmi_ue_complessita_normativa_2025", 64, "% PMI", "2025", "Flash Eurobarometer 2025, UE: la complessità delle regole è il primo problema, poi i ritardi di pagamento", EB),
        # Giustizia amministrativa
        ("tar_contributo_unificato_ordinario", 650, "euro", "vigente", "Art. 13 c. 6-bis d.P.R. 115/2002 (circolare Consiglio di Stato); 300 euro per silenzio, accesso, ottemperanza", CDS),
        ("tar_contributo_unificato_appalti_max", 6000, "euro", "vigente", "Art. 13 c. 6-bis d.P.R. 115/2002: 2.000, 4.000 o 6.000 euro secondo il valore dell'appalto", CDS),
        # Riscossione
        ("rottamazione_quinquies_domande", 1.8, "mln (stampa)", "apr-2026", "Investireoggi 5/5/2026, dato non ufficiale; nessuna distribuzione per fascia di debito pubblicata", ROTT),
        # Estero
        ("belgio_non_take_up_assistenza_sociale", "37-51", "% aventi diritto in età da lavoro", "", "OCSE, Modernising Access to Social Protection, 2024", OECD),
        ("francia_non_recours_rsa_2021", "33-37", "% foyers éligibles", "fine 2021", "DREES, Études et Résultats n. 1370, 6/5/2026", DREES),
        ("portogallo_tariffa_sociale_automatica_aumento", 400, "% beneficiari in più", "dal 2016", "EIPA, caso ASET (tariffa sociale dell'energia automatica dal 2016)", EIPA),
        ("estonia_assegni_famiglia_proattivi", 2019, "anno di avvio", "ott-2019", "OCSE-OPSI: prima il 30% delle chiamate riguardava le domande e il 30% delle domande era errato", OPSI),
        ("bonus_sociale_automatico_famiglie_attese", 2.5, "mln famiglie", "2021", "ARERA, DCO 204/2020: riconoscimento automatico dal 2021 per chi presenta la DSU", ARERA),
    ]
    return pd.DataFrame(r, columns=["dato", "valore", "unita", "periodo", "fonte", "url"])


def main() -> int:
    documenti()

    e = egov_gruppi()
    salva(e, "09i_egov_per_gruppo", "Eurostat isoc_ciegi_ac", e.attrs["url"],
          "% persone 16-74 anni; gruppi per istruzione, età, condizione, cittadinanza (quartili di reddito non disponibili per l'Italia)", area=AREA)
    c = competenze_gruppi()
    salva(c, "09i_competenze_digitali_gruppo", "Eurostat isoc_sk_dskl_i21 (I_DSK2_BAB)", c.attrs["url"],
          "% persone 16-74 con competenze digitali almeno di base", area=AREA)
    tu = take_up()
    salva(tu, "09i_take_up_prestazioni", "INPS, Osservatorio AUU, WorkINPS (documenti)", "vedi colonna url",
          "take-up = beneficiari / aventi diritto o popolazione di riferimento; definizioni diverse per misura", area=AREA)
    dc = dsu_canali()
    salva(dc, "09i_dsu_canali", FONTE["inps_rapporto_annuale_2026"] + ", tab. b4.2.1", URL["inps_rapporto_annuale_2026"],
          "DSU ISEE per compilatore (cittadino o CAF) e modalità (precompilata o no)", area=AREA)
    ai = auu_per_isee()
    salva(ai, "09i_auu_per_isee", FONTE["auu_relazione_2025"] + ", tav. 5.1", URL["auu_relazione_2025"],
          "richiedenti pagati, figli medi e importo medio mensile per classe di ISEE, dicembre 2024", area=AREA)
    st = stime()
    salva(st, "09i_stime", "Elaborazione GovernAI su INPS, Banca d'Italia, ISTAT, MEF, MLPS", "vedi 09i_cifre_trascritte",
          "[Stima] ipotesi nella colonna ipotesi", area=AREA)
    ct = cifre_trascritte()
    salva(ct, "09i_cifre_trascritte", "INPS, Osservatorio AUU, MLPS, MEF, Banca d'Italia, OCPI, OCSE, DREES, EIPA, ARERA",
          "vedi colonna url", "cifre lette in PDF e pagine web", area=AREA)

    ult = e[e.time == e[e.geo == "IT"].time.max()]
    for ind in INDICATORI:
        t = ult[ult.indic_is == ind].pivot_table(index="gruppo", columns="geo", values="valore")
        cols = [g for g in ["IT", "EU27_2020", "DE", "FR", "ES", "EE", "NL", "DK"] if g in t.columns]
        print(f"\n{INDICATORI[ind]} ({ult.time.iloc[0]})\n", t[cols].to_string())
    print("\nCompetenze digitali di base, ultimo anno per Paese\n",
          c.sort_values("time").groupby(["gruppo", "geo"]).valore.last().unstack()[["IT", "EU27_2020", "DE", "ES"]].to_string())
    print("\nDSU per canale\n", dc.to_string(index=False))
    print("\nStime\n", st[["stima", "valore", "unita"]].to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
