"""02d - Giovani, NEET e «gavetta»: tabella delle valutazioni raccolte a mano (30/11/2026).

Non scarica dati: registra in forma di serie le stime d'effetto e i costi per partecipante
trovati nelle fonti citate in benchmark/giovani_cosa_funziona.md (nota di ricerca).
Ogni riga ha la fonte e il metodo; i valori marcati "da verificare" non sono stati riletti
sul documento originale.
"""
import pandas as pd

from fonti import salva

COLONNE = ["paese", "politica", "esito", "effetto", "unita", "orizzonte_mesi", "metodo",
           "costo_per_partecipante", "valuta", "qualita_evidenza", "fonte", "url", "nota"]

RIGHE = [
    ["IT", "Garanzia Giovani (PON IOG), tutte le misure", "tasso di occupazione", 12.3, "punti percentuali", 18,
     "confronto trattati-controlli (ANPAL, II rapporto di valutazione)", None, "EUR", "media",
     "ANPAL via INAPP/ETF 2025", "https://www.etf.europa.eu/sites/default/files/2025-03/Garanzia%20Giovani%20Paola%20Stocco%2006032025_EN.pdf",
     "-6,7 pp a 6 mesi (effetto aggancio), +8,9 a 12; include assunzioni incentivate; impiego continuativo +7,6 pp che scende a +3,4 al netto degli incentivi"],
    ["FR", "Garantie jeunes", "tasso di occupazione", 7.1, "punti percentuali", 16,
     "valutazione con territori pilota (comitato scientifico DARES)", None, "EUR", "media-alta",
     "DARES, rapporto finale 2018", "https://dares.travail-emploi.gouv.fr/sites/default/files/e32132ee755e571c9f51ac1bca773450/4-annexe_5_9fev.docx.pdf",
     "+6,4 pp emploi durable; la seconda coorte non conferma"],
    ["UK", "Kickstart (lavoro sovvenzionato 6 mesi, 16-24 anni con Universal Credit)", "occupazione non sovvenzionata", 11.0,
     "punti percentuali", 24, "abbinamento con idonei non partecipanti (DWP RR 1053)", 7000, "GBP", "media",
     "DWP 2024; NAO 2021 per il costo", "https://www.gov.uk/government/publications/kickstart-scheme-a-quantitative-impact-assessment/kickstart-scheme-a-quantitative-impact-assessment",
     "ritorno per l'erario 0,27 £ a 2 anni, 0,49 a 5; ritorno sociale 3,15 a 5 anni; 163.000 posti; addizionalità dei posti non verificata (NAO)"],
    ["US", "Year Up (formazione settoriale 6 mesi + tirocinio 6 mesi)", "reddito da lavoro", 38.0, "% sul gruppo di controllo",
     60, "RCT (PACE, 2.544 giovani)", None, "USD", "alta", "OPRE/ACF 2022",
     "https://acf.gov/opre/report/benefits-last-long-term-impact-and-cost-benefit-findings-year-up",
     "effetto stabile fino a 7 anni; 1,66 $ di benefici sociali per 1 $ speso"],
    ["FR", "Apprendistato vs scuola professionale (stesso diploma)", "tasso di occupazione", 15.0, "punti percentuali", 24,
     "dato osservato + esperimento di candidature fittizie (3.110 CV) senza differenza di richiamo",
     None, "EUR", "media", "Cahuc e Hervelin, European Economic Review 2024", "https://docs.iza.org/dp13154.pdf",
     "il vantaggio viene dal restare nell'impresa formatrice, non da una preferenza dei datori"],
    ["FR", "Esperienza di lavoro di un anno per chi ha lasciato la scuola", "probabilità di colloquio", 11.7, "punti percentuali",
     None, "esperimento di candidature fittizie", None, "EUR", "media", "Hervelin e Villedieu",
     "https://halshs.archives-ouvertes.fr/halshs-03618526", "da 7,6% a 19,3%; più forte con certificazione delle competenze"],
    ["FR", "Contratti sovvenzionati senza formazione per chi ha lasciato la scuola", "probabilità di richiamo", 0.0,
     "punti percentuali", None, "esperimento di candidature fittizie", None, "EUR", "media",
     "Cahuc, Carcillo e Minea, Journal of Human Resources 2021", "https://jhr.uwpress.org/content/wpjhr/56/1/159.full.pdf",
     "nessun effetto senza certificazione; certificazione utile solo dove la disoccupazione locale è bassa"],
    ["FR", "Apprendistato dopo la riforma 2018 e l'aiuto all'assunzione", "nuovi contratti l'anno", 879000, "contratti",
     None, "dato amministrativo (306.000 nel 2017)", 14700, "EUR", "descrittiva",
     "Direction générale du Trésor 2025", "https://www.tresor.economie.gouv.fr/Articles/2025/11/25/l-apprentissage-en-france-quel-bilan-pour-quels-objectifs",
     "costo pubblico ~15 mld nel 2023; aiuto ridotto nel 2025 a 5.000 € (<250 addetti) e 2.000 €; 847.000 contratti nel 2025 (OFCE)"],
    ["DE", "Apprendistato duale: costo netto per l'impresa", "costo netto annuo per apprendista", 6478, "EUR", 12,
     "indagine costi-benefici BIBB 2017/18", None, "EUR", "descrittiva", "BIBB Report 1/2020",
     "https://www.bibb.de/de/pressemitteilung_123901.php", "costi lordi 20.855 €, ricavi 14.377 €; ripagato durante la formazione per il 28% degli apprendisti"],
    ["CH", "Apprendistato duale: beneficio netto per l'impresa", "beneficio netto annuo per contratto", 4500, "CHF", 12,
     "quarta indagine costi-benefici (Gehret e altri, 2019)", None, "CHF", "descrittiva", "SECO/KMU portal",
     "https://www.kmu.admin.ch/kmu/en/home/concrete-know-how/personnel/personnel-management/vocational-training/cost-benefit.html",
     "il 71% dei contratti si ripaga durante la formazione; differenza con la Germania dovuta alla quota di compiti produttivi"],
    ["IT", "Apprendistato: occupati medi", "apprendisti medi annui 2022", 569264, "persone", None,
     "dato amministrativo INPS", None, "EUR", "descrittiva", "INAPP-INPS, XXII Rapporto 2024",
     "https://bollettinoadapt.it/wp-content/uploads/2024/11/INAPP_XXII-Rapporto-apprendistato_ES_2024.pdf",
     "97,7% professionalizzante; primo livello 11.775 contratti, terzo 1.307; iscritti alla formazione pubblica 120.228 (circa 21%)"],
    ["IT", "Esoneri 2015 per assunzioni a tempo indeterminato", "quota di assunzioni stabili dovute all'incentivo", 40.0,
     "%", None, "dati Veneto (Sestito e Viviano, Banca d'Italia QEF 325)", None, "EUR", "media",
     "Banca d'Italia 2016", "https://econpapers.repec.org/RePEc:bdi:opques:qef_325_16",
     "da verificare sul testo: altra citazione riporta 20%; il resto si sarebbe avuto comunque"],
    ["UK", "Apprenticeship levy (2017)", "avvii di apprendistato", -23.0, "% 2015/16-2018/19", None,
     "dato amministrativo, attribuzione causale contestata", None, "GBP", "bassa", "NFER; CVER",
     "https://www.nfer.ac.uk/media/4532/nfer_imap_apprenticeships_report.pdf",
     "da 509.000 a 393.000; calo concentrato tra i giovani e nelle PMI, crescita ai livelli alti"],
    ["FR", "Écoles de la deuxième chance", "uscite positive", 61.0, "% dei partecipanti", 6,
     "dato di rete senza controfattuale", 6150, "EUR", "bassa", "E2C France via Banque des Territoires",
     "https://www.banquedesterritoires.fr/les-ecoles-de-la-2eme-chance-e2c-enregistrent-leur-plus-forte-progression-de-ces-10-dernieres",
     "19% verso un lavoro; Cour des comptes: 24% con CDI o CDD di almeno 6 mesi"],
    ["INT", "Interventi per NEET (meta-analisi)", "occupazione", 4.0, "punti percentuali", None,
     "meta-analisi di 3 RCT di alta qualità (Mawn e altri 2017)", None, "", "media",
     "Systematic Reviews 2017", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5264339/",
     "programmi più intensivi hanno effetti più lunghi; evidenza di qualità limitata"],
    ["US", "Giovani 22-25 anni in mestieri esposti all'AI generativa", "occupazione relativa", -19.0, "%", None,
     "descrittivo su dati paga ADP (non causale)", None, "", "bassa per la causalità",
     "Brynjolfsson, Chandar e Chen, revisione agosto 2026", "https://digitaleconomy.stanford.edu/news/canariesaug26/",
     "calo dovuto a meno assunzioni, non a più uscite; tendenze in parte precedenti all'AI"],
]


def main() -> None:
    df = pd.DataFrame(RIGHE, columns=COLONNE)
    df.attrs["aggiornato"] = "2026-11-30"
    salva(df, "02d_giovani_valutazioni",
          "raccolta GovernAI da valutazioni pubblicate (vedi colonna fonte)",
          "benchmark/giovani_cosa_funziona.md",
          "una riga per stima; unità diverse, non confrontabili senza leggere la colonna nota", area="02d")
    print(df[["paese", "politica", "effetto", "unita"]].to_string(index=False))


if __name__ == "__main__":
    main()
