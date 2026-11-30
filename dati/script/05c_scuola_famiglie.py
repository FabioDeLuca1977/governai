"""Area 05c (istruzione): quanto contano il reddito e il titolo di studio dei genitori a scuola.
Risultati, scelta dell'indirizzo, abbandono, costi per le famiglie e interventi valutati.

Una sola serie è scaricata in diretta: gli indici dei prezzi al consumo armonizzati (Eurostat prc_hicp_aind, Italia)
per libri di testo, cancelleria, mense, istruzione e indice generale.
Le altre serie sono TRASCRITTE A MANO da rapporti in PDF o da articoli scientifici (nota di ricerca del 30/11/2026,
`scuola_famiglie.md`): ogni riga riporta fonte, URL e una nota. Le tabelle dei PDF non sono leggibili a macchina
(sono figure o testo), quindi qui si riportano solo i valori scritti nel testo dei documenti. I valori marcati
"stampa" vengono da articoli di giornale che citano l'indagine originale, non dal documento originale.

Esecuzione: python 05c_scuola_famiglie.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive in dati/serie:
- 05c_prezzi_scuola.csv            (scaricata: indici HICP 2015=100 e variazioni)
- 05c_divari_apprendimenti.csv      (trascritta: PISA 2022 e 2025, INVALSI 2025)
- 05c_scelte_abbandono.csv          (trascritta: AlmaDiploma 2025, consiglio orientativo, ISTAT, MIM)
- 05c_costi_famiglie.csv            (trascritta: Federconsumatori, Cittadinanzattiva, MIM, fondi pubblici)
- 05c_interventi_valutati.csv       (trascritta: effetti e costi degli interventi valutati)
e i registri _registro_05c.csv.
"""
from __future__ import annotations

import sys

import pandas as pd

from fonti import eurostat, salva

AREA = "05c"
VOCI = {"CP00": "Indice generale", "CP09512": "Libri di testo (tutti i livelli)", "CP0954": "Cancelleria e materiale da disegno",
        "CP1112": "Mense (incluse scolastiche)", "CP10": "Servizi di istruzione", "CP102": "Istruzione secondaria (rette)"}


def prezzi() -> None:
    d = eurostat("prc_hicp_aind", since="2015", geo="IT", unit="INX_A_AVG", coicop=list(VOCI))
    p = d.pivot(index="coicop", columns="time", values="valore")
    ultimo = max(p.columns)
    out = pd.DataFrame({
        "coicop": p.index, "voce": [VOCI[c] for c in p.index],
        **{f"indice_{a}": p[a].values for a in ("2015", "2021", ultimo)},
        f"var_2015_{ultimo}_pct": ((p[ultimo] / p["2015"] - 1) * 100).round(1).values,
        f"var_2021_{ultimo}_pct": ((p[ultimo] / p["2021"] - 1) * 100).round(1).values,
    })
    out.attrs["aggiornato"] = d.attrs.get("aggiornato", "")
    salva(out, "05c_prezzi_scuola", "Eurostat, HICP indici annuali medi (prc_hicp_aind), Italia", d.attrs["url"],
          "2015=100. CP09512 comprende i libri di testo di tutti i livelli (anche universitari); CP1112 tutte le mense, "
          "non solo scolastiche; CP10 cala nel 2017-2018 per le minori tasse universitarie (no tax area). I prezzi non dicono quanto spendono le famiglie: conta anche quanti libri si adottano.", area=AREA)
    print(out.to_string(index=False))


# --- Trascrizioni ---------------------------------------------------------------------------------------

PISA22 = "https://www.invalsi.it/wp-content/uploads/2025/05/countrynote_ITA_translated.pdf"
PISA25 = "https://www.invalsi.it/wp-content/uploads/2026/09/PISA_2025_Sintesi-risultati.pdf"
INV25 = "https://invalsi-areaprove.cineca.it/docs/2025/Rilevazioni_Nazionali/Rapporto/Rapporto%20prove%20INVALSI%202025.pdf"
INV25_COPIA = "https://istruzione.regione.calabria.it/files/upload/Generic/allegati/rapporto%20prove%20invalsi%202025____.pdf"

APPRENDIMENTI = [
    # indicatore, gruppo, valore, unita, anno, confronto, fonte, url, nota
    ["Divario in matematica tra quarto più avvantaggiato e quarto più svantaggiato (ESCS)", "Italia", 85, "punti PISA", 2022,
     "OCSE 93", "OCSE PISA 2022, nota Paese (trad. INVALSI)", PISA22, "stabile 2012-2022"],
    ["Variabilità dei risultati in matematica spiegata dall'ESCS", "Italia", 13, "%", 2022, "OCSE 15",
     "OCSE PISA 2022, nota Paese", PISA22, ""],
    ["Studenti svantaggiati «resilienti» (quarto superiore dei risultati in matematica)", "Italia", 11, "%", 2022, "OCSE 10",
     "OCSE PISA 2022, nota Paese", PISA22, "definizione nazionale: quarto superiore dei risultati del proprio Paese"],
    ["Studenti migranti tra gli svantaggiati", "Italia", 52, "%", 2022, "25% su tutti gli studenti",
     "OCSE PISA 2022, nota Paese", PISA22, "divario in matematica migranti/non migranti 30 punti, non significativo a parità di ESCS"],
    ["Divario avvantaggiati-svantaggiati in matematica e lettura", "Italia", 79, "punti PISA", 2025, "vicino alla media OCSE",
     "INVALSI, PISA 2025 sintesi", PISA25, "80 in scienze; oltre un livello di competenza; stabile dal 2022. L'OCSE segnala che "
     "per l'Italia gli standard di campionamento non sono stati pienamente rispettati (nota Paese inglese): da verificare"],
    ["Variabilità dei risultati in matematica e scienze spiegata dall'ESCS", "Italia", 11, "%", 2025, "vicino alla media OCSE",
     "INVALSI, PISA 2025 sintesi", PISA25, "10% in lettura"],
    ["Studenti svantaggiati «resilienti» (scienze, lettura e matematica)", "Italia", 12.5, "%", 2025, "OCSE 11,9",
     "INVALSI, PISA 2025 sintesi", PISA25, ""],
    ["Svantaggiati sotto il livello base in matematica", "Italia", 50, "% circa", 2025, "",
     "INVALSI, PISA 2025 sintesi", PISA25, "«quasi uno su due»; in scienze 36% (OCSE 37%), in lettura 38% (OCSE 42%)"],
    ["Vantaggio individuale per ESCS più alto, matematica III media", "grado 8", 6.7, "punti INVALSI", 2025,
     "+10,8 punti se la scuola accoglie in media studenti più avvantaggiati", "INVALSI, Rapporto nazionale 2025, par. 3.4.3", INV25,
     "coefficienti di un modello multilivello; il peso della composizione sociale della scuola supera quello individuale"],
    ["Vantaggio individuale per ESCS più alto, italiano III media", "grado 8", 2.0, "punti INVALSI", 2025,
     "+10,3 punti a livello di scuola", "INVALSI, Rapporto nazionale 2025, par. 3.3.3", INV25, ""],
    ["Vantaggio individuale per ESCS più alto, matematica ultimo anno", "grado 13", 1.3, "punti INVALSI", 2025,
     "+10,9 punti a livello di scuola", "INVALSI, Rapporto nazionale 2025, par. 4.7.3", INV25,
     "dopo la scelta dell'indirizzo la differenza passa quasi tutta tra scuole"],
    ["Quota di variabilità dovuta a scuola e classe, matematica II e V primaria", "grado 2 e 5", 27, "%", 2025,
     "soglia di accettabilità 15%", "INVALSI, Rapporto nazionale 2025, par. 5.2", INV25,
     "20% in III media; italiano 21% in primaria e 17% in III media; in aumento rispetto al 2023"],
    ["Rischio di dispersione implicita a fine III media", "tutti", 12.3, "%", 2025, "15,1% nel 2019",
     "INVALSI, Rapporto nazionale 2025, par. 5.3", INV25, "più che doppio tra chi ha ESCS sotto la media (+7,4 punti)"],
    ["Dispersione implicita all'ultimo anno delle superiori", "tutti", 8.7, "%", 2025, "licei 3,9; tecnici 10,8; professionali 22,8",
     "INVALSI, Rapporto nazionale 2025, par. 5.3", INV25, "quasi doppia tra chi ha ESCS sotto la media"],
]

ALMA = "https://www.almadiploma.it/info/pdf/scuole/profilo2025/02_Profilo-dei-Diplomati-2025.pdf"
NBER = "https://www.nber.org/papers/w35701"
ISTAT_AUD = "https://www.istat.it/wp-content/uploads/2025/10/Istat-Audizione-poverta-educativa-7-ottobre-2025.pdf"

SCELTE = [
    ["Diplomati con almeno un genitore laureato", "licei", 51.6, "%", 2025, "classico 74,7; scientifico 57,9",
     "AlmaDiploma, Profilo dei Diplomati 2025", ALMA, "campione delle scuole aderenti ad AlmaDiploma, non nazionale"],
    ["Diplomati con almeno un genitore laureato", "tecnici", 24.2, "%", 2025, "", "AlmaDiploma 2025", ALMA, ""],
    ["Diplomati con almeno un genitore laureato", "professionali", 14.3, "%", 2025, "totale 38,2", "AlmaDiploma 2025", ALMA, ""],
    ["Quota che sceglie un liceo", "figli di laureati", 73.4, "%", 2025, "", "AlmaDiploma 2025", ALMA, ""],
    ["Quota che sceglie un liceo", "genitori diplomati", 47.0, "%", 2025, "", "AlmaDiploma 2025", ALMA, ""],
    ["Quota che sceglie un liceo", "genitori senza diploma", 32.5, "%", 2025, "", "AlmaDiploma 2025", ALMA,
     "a parità di altre condizioni (regressione logistica) genitori laureati = probabilità di liceo oltre 3 volte"],
    ["Quota che sceglie un liceo", "voto 6 all'esame di III media", 13.6, "%", 2025, "88,1% con 10 o 10 e lode",
     "AlmaDiploma 2025", ALMA, ""],
    ["Intende solo studiare dopo il diploma", "figli di laureati", 73.7, "%", 2025, "44,4% con genitori senza diploma",
     "AlmaDiploma 2025", ALMA, ""],
    ["Consiglio orientativo verso licei classico/scientifico: studenti nel 20% migliore in matematica", "basso status", 51, "%",
     None, "62% alto status", "Carlana, Miserocchi e Patacchini, NBER WP 35701 (2026)", NBER,
     "dati amministrativi nazionali MIM-INVALSI; divario 16,3 punti, 7,8 a parità di prove, scuola e caratteristiche, 4,8 anche a parità di voti"],
    ["Consiglio verso licei impegnativi: profilo identico con genitori di basso status (vignette)", "esperimento", -6.2,
     "punti percentuali", None, "−17% sul tasso dei profili di alto status", "NBER WP 35701", NBER,
     "i docenti sovrastimano le bocciature dei bravi studenti svantaggiati"],
    ["Iscrizione all'università dei diplomati", "licei", 66.4, "%", 2022, "tecnici 38,6; professionali 19,2",
     "MIM, Ufficio statistico 2022, citato in NBER WP 35701", NBER, ""],
    ["Uscita precoce 18-24 anni con genitori al più con licenza media", "ELET", 22.8, "%", 2024,
     "5,3% con almeno un genitore diplomato; 1,2% con un genitore laureato", "ISTAT, audizione 7/10/2025", ISTAT_AUD,
     "media nazionale 9,8% (definizione ISTAT); stranieri 24,3%"],
    ["Bambini al nido", "genitori laureati", 49.3, "%", 2024, "33,0 diplomati; 22,1 al più obbligo",
     "ISTAT, audizione 7/10/2025", ISTAT_AUD, "anno educativo 2023/24"],
]

FEDER = "https://www.open.online/2026/09/02/caro-scuola-2026-corredo-libri-costi-famiglie/"
COSTI = [
    ["Libri di testo e 2 dizionari, prima media", 561.61, "euro per alunno", "2026/27", "con corredo 1.235,21",
     "Federconsumatori (stampa)", FEDER, "include testi consigliati; non è un dato ufficiale"],
    ["Libri di testo e 4 dizionari, prima superiore", 805.15, "euro per alunno", "2026/27", "con corredo 1.478,75",
     "Federconsumatori (stampa)", "https://www.borsaitaliana.it/borsa/notizie/teleborsa/economia/scuola-in-crescita-spesa-per-corredo-scolastico-e-libri-57_2026-08-26_TLB.html",
     "i tetti di spesa del MIM valgono solo per i testi obbligatori e sono adeguati all'inflazione programmata (DM 58/2025)"],
    ["Mensa scolastica (infanzia e primaria), famiglia tipo", 85, "euro al mese", "2024/25", "Sardegna 61-64",
     "Cittadinanzattiva, VIII indagine (stampa)", "https://www.orizzontescuola.it/mense-scolastiche-85-euro-il-costo-medio-al-mese-per-famiglie-3-rispetto-al-2023-indagine-cittadinanzattiva/",
     "capoluoghi di provincia, famiglia di 3 persone; tariffe ridotte per ISEE variabili per Comune"],
    ["Contributi volontari delle famiglie alle scuole statali", 224, "milioni di euro", "2023", "−17,5% sul 2019",
     "MIM, dati di bilancio delle scuole (stampa: Tecnica della Scuola 7/11/2024)", "https://dati.istruzione.it/opendata/approfondimenti/statistiche/?catalogo=Bilanci",
     "calo più forte al Sud: le scuole di famiglie più povere raccolgono meno"],
    ["Fondo nazionale libri gratuiti o semigratuiti (L. 448/1998, art. 27)", 136, "milioni di euro", "2025/26",
     "139 mln per il 2026/27 (stampa)", "MIM, decreto di riparto n. 542 del 18/3/2025",
     "https://mim.gov.it/documents/20182/8782792/m_pi.AOODPIT.REGISTRO+DECRETI+DIPARTIMENTALI%28R%29.0000542.18-03-2025.pdf",
     "soglie ISEE fissate dalle Regioni (es. Sicilia 13.000 €)"],
    ["Borse di studio statali per le superiori (Fondo unico welfare dello studente)", 37.715, "milioni di euro", "2025",
     "150-500 € a borsa; ISEE fino a 15.748,78 € (alcune Regioni meno)", "MIM, DM 201 del 31/10/2025",
     "https://www.unisannio.it/sites/default/files/sito/pagina-base/allegati/DM%20201_31-10-2025-2.pdf", ""],
    ["Detrazione IRPEF 19% per spese di istruzione (non universitarie e universitarie)", 513, "milioni di euro", "2021",
     "tetto per alunno da 800 a 1.000 € dal 2025", "UPB via Osservatorio CPI",
     "https://osservatoriocpi.unicatt.it/ocpi-Le%20detrazioni%20fiscali%20per%20spese%20sanitarie.pdf",
     "chi è incapiente non ne beneficia; dato da aggiornare sul Rapporto spese fiscali MEF"],
    ["Ripetizioni private: spesa media per studente", 450, "euro l'anno", "2026", "stime di mercato 0,5-1 mld l'anno",
     "indagini di piattaforme private (stampa)", "https://www.orizzontescuola.it/ripetizioni-in-italia-la-tariffa-media-e-di-13-euro-allora-per-le-lezioni-di-persona-e-15-euro-online-lindagine/",
     "campioni autoselezionati; nessun dato ufficiale per reddito"],
]

INTERVENTI = [
    # paese, intervento, esito, effetto, unita, metodo, costo_per_studente, valuta, fonte, url, nota
    ["IT", "Tutoring online di studenti universitari volontari (TOP), 3 ore a settimana, scuole medie", "matematica", 0.23,
     "deviazioni standard", "RCT 2020 e 2022 (0,20 DS nel 2022)", 50, "EUR", "Carlana e La Ferrara, AER 2025 (NBER WP 32272)",
     "https://www.nber.org/papers/w32272", "costo organizzativo 2020, esclusi i costi di ricerca; più ore = più effetto; in gruppo effetti minori"],
    ["IT", "Orientamento psicologico (13 incontri) e tutoraggio per immigrati bravi in II-III media (EOP)", "iscrizione a licei o tecnici, maschi",
     8.5, "punti percentuali", "RCT in 5 città del Nord", None, "EUR", "Carlana, La Ferrara e Pinotti, Econometrica 2022",
     "https://www.econometricsociety.org/doi/10.3982/ECTA17458",
     "da 8 a 9 punti su base 67%; chiude il divario con i nativi e quello di bocciature; +0,19 DS in matematica; rendimento sociale 6,6-8,8% con le ricadute; costo per studente non trovato"],
    ["IT", "Ritorno ai docenti dei dati sui consigli orientativi passati e sugli esiti degli studenti", "divario di consiglio per status, bravi studenti",
     -14.1, "punti percentuali", "RCT su 1.104 docenti in 221 scuole", None, "EUR", "Carlana, Miserocchi e Patacchini, NBER WP 35701 (2026)",
     NBER, "nei docenti con grandi divari: da 15,6 a 1,5 punti (braccio con dati sugli esiti); iscrizione dei maschi bravi di basso status ai licei impegnativi +12,9/+15,9 punti; nessun danno sui risultati del primo anno"],
    ["IT", "Mostrare ai docenti il proprio test di associazione implicita prima di dare i voti", "divario di voto nativi-immigrati",
     -27, "%", "esperimento", None, "EUR", "Alesina, Carlana, La Ferrara e Pinotti, AER 2024",
     "https://www.aeaweb.org/articles?id=10.1257/aer.20191184", "riduzione del 27% secondo la sintesi Harvard CID; da verificare sul testo"],
    ["IT", "Tempo pieno alla primaria (40 ore)", "matematica II e V primaria", 0.048, "deviazioni standard", "variabili strumentali sull'assegnazione",
     None, "EUR", "Bovini, Cattadori, De Philippis e Sestito, Banca d'Italia TD 1423 (2023)",
     "https://www.bancaditalia.it/pubblicazioni/temi-discussione/2023/2023-1423/index.html",
     "effetto svanisce in III media; madri +2,2 punti di occupazione; le famiglie svantaggiate lo chiedono e lo ottengono meno"],
    ["IT", "Informazioni su costi e rendimenti dell'università agli studenti dell'ultimo anno", "iscrizione all'università",
     0, "punti percentuali", "RCT su oltre 9.000 studenti in 62 scuole", None, "EUR", "Abbiati, Argentin, Barone e Schizzerotto, BJS 2018; ESR 2017",
     "https://irvapp.fbk.eu/publications/detail/information-matters-but-it-is-not-enough-a-field-experiment-on-the-causal-effect-of-information-barriers-for-participation-in-higher-education/",
     "corregge le percezioni ma non aumenta le iscrizioni; i figli di genitori poco istruiti si spostano verso corsi brevi: l'informazione da sola non basta"],
    ["US", "Tutoring ad alta intensità 2 a 1 durante l'orario (Saga, Chicago)", "matematica", 0.18, "deviazioni standard",
     "due RCT", 3900, "USD", "Guryan e altri, AER 2023", "https://www.nber.org/papers/w28531",
     "0,18-0,40 DS; costo 3.500-4.300 $ l'anno; versione mista con tecnologia 0,24 DS a costo circa -30%"],
]


def trascrizioni() -> None:
    a = pd.DataFrame(APPRENDIMENTI, columns=["indicatore", "gruppo", "valore", "unita", "anno", "confronto", "fonte", "url", "nota"])
    salva(a, "05c_divari_apprendimenti", "OCSE PISA 2022 e 2025 (INVALSI); INVALSI Rapporto nazionale 2025", INV25,
          "trascritta a mano dal testo dei PDF (copia identica del Rapporto INVALSI anche su " + INV25_COPIA + "); "
          "i grafici per quartile ESCS non sono leggibili e non sono riportati", area=AREA)
    s = pd.DataFrame(SCELTE, columns=["indicatore", "gruppo", "valore", "unita", "anno", "confronto", "fonte", "url", "nota"])
    salva(s, "05c_scelte_abbandono", "AlmaDiploma 2025; NBER WP 35701; ISTAT audizione 2025; MIM", ALMA,
          "trascritta a mano; AlmaDiploma copre solo le scuole aderenti", area=AREA)
    c = pd.DataFrame(COSTI, columns=["voce", "valore", "unita", "anno", "confronto", "fonte", "url", "nota"])
    salva(c, "05c_costi_famiglie", "Federconsumatori, Cittadinanzattiva (via stampa); MIM; UPB", FEDER,
          "trascritta a mano; le stime di spesa delle famiglie non sono ufficiali", area=AREA)
    i = pd.DataFrame(INTERVENTI, columns=["paese", "intervento", "esito", "effetto", "unita", "metodo", "costo_per_studente",
                                         "valuta", "fonte", "url", "nota"])
    salva(i, "05c_interventi_valutati", "studi valutativi citati riga per riga", NBER,
          "trascritta a mano dagli articoli; effetti non confrontabili tra esiti diversi", area=AREA)
    print(f"Trascritte: {len(a)} + {len(s)} + {len(c)} + {len(i)} righe")


def main() -> int:
    try:
        prezzi()
    except Exception as e:  # la parte trascritta deve uscire comunque
        print(f"ATTENZIONE: download Eurostat non riuscito ({e}); salvo solo le trascrizioni", file=sys.stderr)
    trascrizioni()
    return 0


if __name__ == "__main__":
    sys.exit(main())
