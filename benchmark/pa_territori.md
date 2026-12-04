# Una pubblica amministrazione più equa: quanto conta dove abiti

*Ricerca del 4 dicembre 2026 per l'area 09 (pubblica amministrazione). Bozza scritta da un agente AI, non rivista da una persona. Calcoli: `dati/script/09h_pa_territori.py`; dati: `dati/serie/09h_*.csv`, registro `_registro_09h.csv`; file scaricati in `dati/raw/09h_*`. Legenda: [Fatto] con fonte; [Stima] calcolo GovernAI con ipotesi dichiarate; [Valutazione] giudizio. Le cifre lette da PDF sono nella serie `09h_cifre_trascritte`, con fonte e URL per ogni riga, e vanno riscontrate sul documento prima di entrare in una scheda.*

**Fonti lette.**
- *Tempi di pagamento:* MEF-RGS, Piattaforma crediti commerciali, file per singola amministrazione (fatture 2023 e 2025, circa 22.000 enti) e nota di monitoraggio 2025.
- *Servizi digitali dei comuni:* Dipartimento per la trasformazione digitale, open data PA digitale 2026 (72.402 candidature dei comuni, aggiornate al 30 novembre 2026).
- *Uso dei servizi online:* Eurostat `isoc_r_gov_i`, regioni NUTS2, 2023-2025.
- *Qualità percepita:* Università di Göteborg, European Quality of Government Index (EQI) 2024, 210 regioni UE.
- *Spesa della coesione:* Commissione europea, Cohesion Open Data, pagamenti 2021-2027 per programma (dato 2026).
- *Personale dei comuni:* IFEL, *Il personale dei Comuni italiani*, edizione 2025, su dati del Conto annuale RGS 2023.
- *Segretari comunali:* DPCM 20 settembre 2024 e 8 gennaio 2026 (dati dell'Albo al 8 luglio 2024 e al 20 ottobre 2025).
- *Dissesti:* Camera dei deputati, tema «Dissesto e predissesto» (24 luglio 2025), su Corte dei conti, *Relazione sulla gestione finanziaria degli enti locali* 2025.
- *Collegamenti:* Indice PA (codice IPA e comune della sede), ISTAT (elenco comuni, popolazione al 1° gennaio 2026, aree interne 2021-2027).

**Perimetro.** La nota non ripete ciò che il programma copre già:
- 09-C1 «Stato a vetro», 09-C2 «Chiedilo una volta sola», 09-C3 «Squadre tecniche della Repubblica», 09-C4 «Manutenzione digitale», 09-C5 «IA nella PA»;
- 09-C6-09-C13 su lavoro pubblico, automazione, staffetta, bandi, dividendo, riesame delle funzioni e «Comuni sopra lo standard» (`benchmark/comuni_efficienza_fabbisogni.md`).

Misura sei cose che dipendono dal luogo: **pagamenti alle imprese**, **servizi digitali attivati**, **uso dei servizi online**, **qualità percepita**, **capacità di spendere i fondi europei** e **persone che mandano avanti i comuni** (personale, segretari, dissesti).

## In breve

1. **Le fatture si pagano in tempo al Nord, in ritardo al Sud.** Nel 2025 i comuni hanno pagato le fatture in 23,4 giorni in media (ponderata sull'importo). Al Nord in 18,7 giorni, nel Mezzogiorno in 29,7. Paga oltre la scadenza il 6,2% dei comuni del Nord e il 48% di quelli del Mezzogiorno. In Calabria il 76,5% dei comuni paga in ritardo, in Sicilia il 64,2%, in Campania il 58,3%. Vivono in un comune che paga in ritardo 7,8 milioni di persone; 6,3 milioni sono nel Mezzogiorno. [Fatto RGS; Stima per gli aggregati]
2. **Migliora, ma il divario resta.** Dal 2023 al 2025 la quota di comuni in ritardo è scesa dal 32,8% al 22,0%. Nel Mezzogiorno è scesa dal 60,5% al 48,0%. A parità di dimensione il divario regge: tra i comuni da 1.000 a 5.000 abitanti paga in ritardo il 5,9% al Nord e il 51,1% al Sud. Non è quindi solo un problema di comuni piccoli. [Stima su RGS]
3. **I servizi digitali sono stati installati ovunque, ma al Sud si usano molto meno.** Con il PNRR il 42,6% dei comuni ha completato i sei servizi del pacchetto base (cloud, sito, pagoPA, app IO, SPID-CIE, notifiche). Nel Mezzogiorno il 49,9%, al Nord il 38,1%. Ma usa internet per rapporti con la PA il 26,6% delle persone in Calabria e il 59,3% in Emilia-Romagna. La media UE è il 57,7%. Sette regioni del Sud sono tra le 20 più basse delle 190 regioni UE; le altre 13 sono rumene e bulgare. [Fatto DTD ed Eurostat; Stima per le quote]
4. **Sicilia e Molise sono tra le quattro regioni d'Europa dove i cittadini giudicano peggio i servizi pubblici.** Nell'EQI 2024 la Sicilia è terzultima e il Molise quartultimo su 210 regioni UE. La Puglia è 16ª dal basso, la Calabria 14ª. In cima all'Italia stanno Friuli-Venezia Giulia e Trento, sopra la media UE. L'Emilia-Romagna è 33ª dal basso, soprattutto per l'imparzialità percepita. [Fatto QoG]
5. **I fondi europei si spendono la metà al Sud.** A metà 2026 l'Italia si è fatta rimborsare dall'UE il 15,3% della dotazione 2021-2027, contro il 23,1% della media UE: penultima, dopo la Spagna. I programmi regionali del Mezzogiorno sono all'11,6%, quelli del Centro-Nord al 21,7%. La Basilicata è al 5,1%, la Sicilia (FESR) al 7,4%. [Fatto Commissione; Stima per le medie]
6. **Metà delle sedi di segretario comunale è vacante.** Al 20 ottobre 2025 le sedi sono 4.924 e i segretari in servizio 2.661: mancano 2.263 persone. Le sedi vacanti sono 2.495; 1.561 sono in comuni sotto i 3.000 abitanti. Nel 2024 le vacanti erano 2.957. [Fatto, DPCM 8.1.2026 e 20.9.2024]
7. **Pochi dipendenti al Sud continentale, tanti in Sicilia.** Nel 2023 i comuni hanno 3,74 dipendenti ogni 1.000 abitanti in Puglia e 4,02 in Campania, contro 7,59 in Sicilia e 10,92 in Valle d'Aosta (media 5,75). Il 45% dei dipendenti comunali ha 55 anni o più; un terzo è laureato. Due comuni su tre non hanno un piano di formazione. Più personale non vuol dire servizi migliori: la Sicilia ha molti dipendenti e i giudizi peggiori d'Europa. [Fatto IFEL; Valutazione]
8. **I dissesti sono quasi tutti al Sud.** A fine 2024 erano attive 487 procedure di dissesto o riequilibrio in 485 comuni. Calabria, Sicilia e Campania fanno circa l'80% dei dissesti 2019-2023. In 123 comuni la liquidazione del vecchio debito è aperta da più di cinque anni. [Fatto Camera su Corte dei conti]

## 1. Pagare le imprese: tempi per comune

Fonte: MEF-RGS, «Pagamenti e relativi tempi medi ponderati di pagamento e di ritardo», fatture 2023 e 2025, https://www.rgs.mef.gov.it/VERSIONE-I/tempi_di_pagamento_e_debiti_commerciali_delle_pubbliche_amministrazioni/monitoraggio/dati_per_singola_amministrazione/. Serie `09h_tempi_pagamento_comuni`, `09h_tempi_pagamento_regioni_sanita`, `09h_tempi_pagamento_comuni_piu_lenti_2025`.

**Come leggere i numeri.**
- *Tempo di pagamento:* giorni tra la ricezione della fattura e il pagamento.
- *Ritardo:* giorni dopo la scadenza, di norma 30 giorni. Un valore negativo vuol dire che si paga prima della scadenza.
- *Media ponderata:* sull'importo pagato.
- *Comuni collegati:* 7.722 su 7.896, tramite il codice IPA. Mancano soprattutto i comuni nati da fusioni recenti.

**Il quadro nazionale.** Per tutta la PA il tempo medio di pagamento scende da 33,7 giorni (fatture 2023) a 27,2 (fatture 2025) (RGS). L'Osservatorio sui conti pubblici dell'Università Cattolica segnala che l'indicatore sottostima i tempi veri: le fatture pagate a cavallo d'anno sfuggono al calcolo. [Fatto]

**Comuni per ripartizione, 2025** [Fatto RGS; Stima per gli aggregati]

| | Comuni | Tempo medio (gg) | Ritardo medio (gg) | Comuni in ritardo | Ritardo oltre 30 gg | Abitanti in comuni in ritardo |
|---|---|---|---|---|---|---|
| Nord | 4.276 | 18,7 | −12,5 | 6,2% | 1,1% | 0,5 milioni |
| Centro | 943 | 24,1 | −7,9 | 24,8% | 10,7% | 0,9 milioni |
| Mezzogiorno | 2.503 | 29,7 | −2,0 | 48,0% | 16,0% | 6,3 milioni |
| Italia | 7.722 | 23,4 | −8,1 | 22,0% | 7,1% | 7,8 milioni |
| *Italia 2023* | | *30,8* | *−4,8* | *32,8%* | *11,1%* | *14,4 milioni* |

**Le regioni peggiori nel 2025.** Calabria (tempo medio 43,0 giorni, ritardo +13,0, comuni in ritardo 76,5%), Sicilia (34,9; +2,7; 64,2%), Campania (29,2; −1,8; 58,3%), Lazio (26,9; −4,1; 48,9%), Molise (48,5% dei comuni in ritardo), Basilicata (42,3%), Abruzzo (41,1%). Il Lazio è l'unica regione del Centro-Nord con metà dei comuni in ritardo. [Fatto; Stima]

**Per dimensione e area interna, 2025.**
- *Dimensione:* paga in ritardo il 24,5% dei comuni fino a 1.000 abitanti e nessuno degli 11 sopra i 250.000.
- *Aree interne:* il 29,6% dei comuni delle aree interne paga in ritardo, contro il 14,9% dei poli e delle cinture.
- *Il territorio pesa più della dimensione.* Tra i comuni con 5.001-20.000 abitanti paga in ritardo il 2,3% al Nord e il 48,1% al Sud.

[Stima]

**I casi più gravi.** Tra i comuni sopra i 20.000 abitanti, nel 2025 pagano con più di 40 giorni di ritardo medio:
- *Sicilia:* Mazara del Vallo (106 giorni), Noto (87), Avola (69), Biancavilla, Floridia, Modica, Pachino, Palma di Montechiaro, Lentini, Rosolini;
- *Campania:* Capaccio Paestum (74), Qualiano, Orta di Atella, Frattamaggiore, Cava de' Tirreni;
- *Calabria:* Corigliano-Rossano (50).

[Fatto RGS]

**Regioni e sanità.** Nel 2025 le Regioni pagano in media 18 giorni prima della scadenza e gli enti sanitari 25 giorni prima. L'eccezione è il Molise: le sue aziende sanitarie pagano con 84 giorni di ritardo medio (62 nel 2023) e la Regione con 10. In Calabria gli enti sanitari pagano con 3 giorni di ritardo. Per la sanità il problema non è più il Sud, ma due regioni in difficoltà finanziaria. [Fatto; Valutazione]

**Perché conta.** Una piccola impresa che lavora per un comune calabrese aspetta in media 43 giorni, una che lavora per un comune veneto 17. Il ritardo costa interessi di mora a carico del comune (tasso BCE più 8 punti) e allontana le imprese migliori dalle gare. [Fatto per il tasso, d.lgs. 231/2002; Valutazione]

## 2. Servizi digitali: installati ovunque, usati poco al Sud

Fonte: DTD, PA digitale 2026, `candidature_comuni_finanziate.csv`, https://github.com/teamdigitale/padigitale2026-opendata. Serie `09h_pa_digitale_comuni`.

**Che cosa misura.** Per ogni comune e ogni misura PNRR si guarda se il voucher è stato **erogato**. L'erogazione arriva dopo l'asseverazione del progetto, cioè quando il servizio è attivo.
- *Limite 1:* un comune che aveva già il servizio prima del PNRR può non avere il voucher.
- *Limite 2:* Bolzano, Trento e Friuli-Venezia Giulia usano piattaforme regionali per SPID e pagoPA e risultano quasi a zero sul pacchetto. Non vanno letti come ritardo.

**Comuni con il servizio attivato con il PNRR (novembre 2026)** [Fatto DTD; Stima per le quote]

| | Cloud | Sito e servizi | pagoPA | App IO | SPID-CIE | Notifiche | Pacchetto completo |
|---|---|---|---|---|---|---|---|
| Italia | 93,0% | 82,5% | 73,6% | 78,5% | 72,2% | 86,6% | 42,6% |
| Fino a 1.000 abitanti | | | | | | | 36,4% |
| 20.001-60.000 | | | | | | | 54,9% |
| Nord | | | | | | | 38,1% (42,9% senza le regioni con piattaforme proprie) |
| Mezzogiorno | | | | | | | 49,9% |
| Aree interne | | | | | | | 41,1% |

**La lezione.** Il modello a voucher forfettario, uguale per tutti e pagato a risultato, ha raggiunto i piccoli comuni e quelli del Sud quanto gli altri, e in qualche caso di più. Il divario non è nell'offerta del servizio. È nell'uso. [Valutazione]

**L'uso (Eurostat, 2025, persone di 16-74 anni che hanno usato internet per rapporti con la PA).** [Fatto]
- *Le più basse:* Calabria 26,6%, Sicilia 29,4%, Campania 29,4%, Molise 31,5%, Puglia 32,3%, Basilicata 32,3%, Abruzzo 33,8%.
- *Le più alte:* Emilia-Romagna 59,3%, Trento 54,6%, Lombardia 53,5%.
- *Riferimenti:* Italia 43,5%, UE 57,7%.
- *In Europa:* su 190 regioni UE con il dato, la Calabria è 13ª dal basso. Sotto ci sono solo regioni rumene e bulgare.
- *Tendenza:* dal 2023 Campania e Sicilia salgono di circa 4 punti, la Calabria di 1,6.

**Perché.** Pesano le competenze digitali, l'età e il fatto che molti servizi locali restano allo sportello. Il dato non dice quanto pesa ciascun fattore. Non esiste un dato pubblico sull'uso di pagoPA, app IO o SPID per comune. [Valutazione]

## 3. Qualità percepita dei servizi pubblici (EQI 2024)

Fonte: QoG Institute, Università di Göteborg, https://www.gu.se/en/quality-government/european-quality-of-government-index, file `qog_eqi_long_24.csv`. Serie `09h_eqi_2024_regioni`.

**Che cosa misura.** L'EQI è un'indagine su 135.000 cittadini. Chiede come giudicano qualità, imparzialità e corruzione di sanità, scuola e polizia. Lo 0 è la media UE; l'unità è la deviazione standard. È una percezione, non una misura dei servizi.

| Regione | EQI 2024 | Posizione dal basso su 210 | EQI 2021 |
|---|---|---|---|
| Sicilia | −2,06 | 3 | −1,35 |
| Molise | −1,94 | 4 | −1,21 |
| Calabria | −1,28 | 14 | −2,07 |
| Puglia | −1,27 | 16 | −1,33 |
| Campania | −1,22 | 21 | −1,91 |
| Emilia-Romagna | −1,10 | 33 | −0,37 |
| Lazio | −1,07 | 39 | −1,19 |
| Lombardia | −0,23 | 89 | −0,80 |
| Trento | 0,41 | 130 | 0,02 |
| Friuli-Venezia Giulia | 0,72 | 148 | −0,05 |

[Fatto]

- **L'Italia nel suo insieme** ha una media regionale di −0,64 (media non ponderata delle regioni). Fa meglio di Bulgaria (−1,58), Romania, Ungheria, Croazia, Polonia e Grecia (−0,81), peggio di Spagna (−0,15) e Francia (0,24). Il punto più debole è l'imparzialità percepita (−0,99). [Fatto]
- **Le variazioni 2021-2024 sono ampie** (Calabria e Campania migliorano di molto, Sicilia ed Emilia-Romagna peggiorano). Con campioni regionali di qualche centinaio di persone, una sola rilevazione va letta con cautela. [Valutazione]

## 4. Capacità di spesa dei fondi di coesione

Fonte: Commissione europea, Cohesion Open Data, *2021-2027 EU payment details*, https://cohesiondata.ec.europa.eu (dataset `pbbz-hmfu`, ultimo periodo 2026). Serie `09h_coesione_2127_pagamenti`.

**Come leggere i numeri.** «Spesa rimborsata» = pagamenti intermedi UE sulla dotazione UE: misura la spesa davvero fatta e certificata, senza il prefinanziamento.

- **Italia 15,3%, UE 23,1%.** Peggio fa solo la Spagna (13,7%). La Grecia è al 28,7%, la Polonia al 23,3%. [Fatto]
- **Programmi regionali:**
  - *Centro-Nord:* 21,7% (8,3 miliardi di dotazione UE);
  - *Mezzogiorno:* 11,6% (19,1 miliardi). Basilicata 5,1%, Sicilia FESR 7,4%, Abruzzo 9,7-9,9%, Puglia 10,0%, Campania FESR 10,4%, Molise 10,5%.
  - *Al Nord:* Lombardia 16-17% e Lazio 16-17% sono sotto la media UE.
  - *Le migliori:* Friuli-Venezia Giulia (31-32%), Liguria (29-30%) ed Emilia-Romagna (25-31%).

  [Fatto; Stima per le medie]
- **I programmi nazionali** sono al 16,6%. «Scuola e competenze» è all'8,0%, «Inclusione sociale» al 9,8%. Il programma di assistenza tecnica per la capacità amministrativa è al 36,2%: è quello che spende di più. [Fatto]
- **Il PNRR per regione e per soggetto attuatore non è stato elaborato** (vedi «Dati mancanti»). In `programma/schede/12_pa_produttiva.md` (09-C10) c'è già il dato nazionale RGS sui fondi strutturali.

## 5. Le persone che mandano avanti i comuni

**Personale** (IFEL 2025 su Conto annuale RGS 2023; serie `09h_cifre_trascritte`). [Fatto]
- *Quanti sono:* nel 2023 lavorano nei comuni 341.659 persone. Nel 2007 erano 479.233 (−28,7%). Ogni 1.000 abitanti sono 5,84, contro 8,04 nel 2007. Per il 2024 IFEL stima un primo aumento, a circa 343.500, soprattutto al Sud con la stabilizzazione dei lavoratori socialmente utili.
- *Per regione (dipendenti ogni 1.000 abitanti):*
  - *in fondo:* Puglia 3,74, Campania 4,02, Molise 4,56, Veneto 4,99, Basilicata 5,01, Abruzzo 5,03;
  - *in cima:* Valle d'Aosta 10,92, Trentino-Alto Adige 9,34, Liguria 7,86, Sicilia 7,59, Friuli-Venezia Giulia 7,58.
- *Per dimensione (dipendenti ogni 1.000 abitanti):* 9,40 nei comuni fino a 1.000 abitanti e 8,57 sopra i 250.000. Il minimo è tra 5.000 e 60.000 abitanti (4,6-4,8). I piccoli comuni hanno molte persone per abitante, ma ciascuna fa tutto: non ci sono specialisti.
- *Età e studi:* età media 51 anni. Il 45% ha 55 anni o più. Il 33,9% è laureato; il 14,5% ha solo la scuola dell'obbligo.
- *Dove lavorano:* il 29,4% lavora in organizzazione generale e contabilità (27,7% nel 2015), circa il 15% in urbanistica ed edilizia.
- *Formazione:* il 66% dei comuni non ha un piano di formazione (82,5% fino a 1.000 abitanti, 8,3% sopra i 250.000). Solo il 12,9% ha un responsabile della formazione.

**Segretari comunali** (DPCM 8.1.2026 e 20.9.2024). [Fatto]
- *Oggi:* al 20 ottobre 2025 i segretari in servizio sono 2.661, di cui 2.429 titolari di una sede. Le sedi di segreteria, singole o in convenzione, sono 4.924. La carenza è di 2.263 persone. Le sedi vacanti sono 2.495:
  - 1.561 sotto i 3.000 abitanti;
  - 761 tra 3.001 e 10.000;
  - 154 tra 10.001 e 65.000;
  - 15 tra 65.001 e 250.000;
  - 4 grandi enti.
- *Il miglioramento rispetto al 2024* (2.957 vacanti) viene da 190 segretari in più e da 269 sedi in meno, perché più comuni si sono associati.
- *L'Albo non pubblica le vacanze per regione.*

**Comuni senza tecnici.** Non esiste un dato pubblico sui comuni senza un ingegnere, un architetto o un geometra di ruolo. Il Conto annuale per singolo comune non è pubblicato per qualifica. Indizi indiretti:
- 3.919 stazioni appaltanti qualificate su 7.896 comuni (ANAC, già in 09-C3);
- i comuni fino a 1.000 abitanti che non hanno un piano di formazione (82,5%).

[Fatto; Valutazione]

**Dissesti** (Camera su Corte dei conti 2025). [Fatto]
- *Storia:* 762 procedure di dissesto dal 1989 al 2023 e 547 procedure di riequilibrio dal 2012.
- *Ogni anno:* 21 nuovi dissesti nel 2021, 25 nel 2022, 29 nel 2023, 34 nel 2024; 30 riequilibri nel 2024.
- *A fine 2024:* 487 procedure attive (227 dissesti, 260 riequilibri) in 485 comuni.
- *Dove:* circa l'80% dei dissesti 2019-2023 è in Calabria, Sicilia e Campania.
- *Quanto durano:* in 123 comuni l'organo che liquida i vecchi debiti è ancora al lavoro dopo cinque anni.

**Che cosa succede ai servizi in dissesto.** Per legge il comune in dissesto [Fatto, Tuel artt. 244-269]:
- porta le aliquote dei tributi al massimo;
- copre per intero con le tariffe il costo dei servizi a domanda;
- riduce la pianta organica, mettendo in disponibilità il personale in eccesso.

I cittadini pagano di più e ricevono meno, spesso per debiti fatti da amministrazioni precedenti. Il riequilibrio pluriennale fallisce in una parte rilevante dei casi: la stampa riporta «uno su tre» dalla Corte dei conti, cifra da verificare. [Valutazione]

## 6. Un solo «grappolo» di fragilità

Sulle 21 regioni, gli indicatori vanno insieme (correlazione di rango, serie `09h_sintesi_regioni_correlazioni`). [Stima, descrittiva e non causale]

| Il ritardo dei pagamenti dei comuni (2025) e… | Correlazione |
|---|---|
| … il giudizio dei cittadini (EQI 2024) | −0,71 |
| … l'uso dei servizi online | −0,72 |
| … la spesa rimborsata della coesione | −0,65 |
| … i dipendenti comunali per abitante | −0,43 |
| … il pacchetto digitale PNRR completato | +0,21 (nessun legame) |

**Lettura.** Dove l'amministrazione locale è debole, lo è su tutto: paga tardi, spende poco i fondi europei, è giudicata male, e i cittadini la usano poco online. L'unica cosa che non segue questo schema è l'adozione dei servizi digitali con voucher standard e pagamento a risultato. È l'indizio più utile per le politiche: dove lo Stato ha dato uno strumento semplice, uguale per tutti e già pronto, il Sud non è rimasto indietro. [Valutazione]

## Cosa funziona altrove

- **Spagna, le *diputaciones provinciales*.** Per legge (Ley 7/1985, art. 36) le province danno assistenza tecnica, giuridica ed economica ai comuni sotto i 20.000 abitanti. Gestiscono per loro gare, tributi, urbanistica e informatica. È un servizio pubblico stabile, non un progetto. Per l'Italia è il modello più vicino a 09-C3. [Fatto; Valutazione]
- **Francia, *France services*.** Oltre 2.800 sportelli polivalenti a meno di 30 minuti da ogni abitante. Ogni sportello ha almeno due persone formate che aiutano a fare le pratiche online di nove enti nazionali. Il costo è condiviso tra Stato e enti locali, con un contributo fisso per sportello. È la risposta al divario d'uso, non di offerta. [Fatto; cifre da verificare sul sito del governo francese]
- **Germania, *Einer für alle* (legge sull'accesso online, OZG).** Un Land sviluppa un servizio digitale e tutti gli altri lo riusano. È la logica che ha funzionato con i voucher PNRR: piattaforme nazionali (pagoPA, IO, SEND) e adozione standard. [Fatto; Valutazione]
- **Danimarca 2007.** I comuni passano da 271 a 98, con una soglia minima di circa 20.000 abitanti, e le contee sono abolite. Ha dato comuni con uffici specialistici. In Italia, invece, la gestione associata obbligatoria delle funzioni fondamentali (DL 78/2010) è stata rinviata per dieci anni e in parte dichiarata illegittima (Corte costituzionale, sentenza 33/2019). [Fatto; Valutazione]
- **Pagamenti, l'Italia stessa.** Dopo la condanna della Corte di giustizia UE (causa C-122/18, gennaio 2020), le regole su tempi e sanzioni hanno funzionato. Le misure sono il fondo di garanzia dei debiti commerciali, gli obiettivi nel premio di risultato dei dirigenti (DL 13/2023) e la Riforma 1.11 del PNRR. I tempi medi sono passati da 53 giorni (enti statali, 2019) a 27 giorni (totale PA, 2025). Resta da portare la regola dove non ha morso: un comune del Sud su due. [Fatto; Valutazione]

## Azioni candidate

**Vincoli comuni.**
- *Autonomia:* comuni, province e Regioni sono autonomi (art. 114 Cost.) e hanno autonomia finanziaria (art. 119). Lo Stato può fissare i livelli essenziali delle prestazioni (art. 117, c. 2, lett. m) e i principi di coordinamento della finanza pubblica (art. 117, c. 3). Può esercitare il potere sostitutivo (art. 120, c. 2) solo con le garanzie di legge (L. 131/2003, art. 8).
- *Fondo di solidarietà:* secondo la Corte costituzionale (sentenza 71/2023) i fondi con vincolo di destinazione non vanno messi nel Fondo di solidarietà comunale. Vanno in fondi separati (art. 119, c. 5).
- *Bilancio:* come nelle altre note, quasi tutto si finanzia con riallocazioni, coesione e regole.

| # | Azione | Che cosa cambia | Costo l'anno [Stima] | Chi paga e copertura | Strumento | UE e Costituzione | Sovrapposizioni |
|---|---|---|---|---|---|---|---|
| 1 | **Un segretario e un ufficio tecnico per ogni comune** | (a) Due corsi-concorso per segretari in tre anni, circa 1.000 posti in più rispetto al turnover. (b) Le sedi sotto i 3.000 abitanti vacanti da più di 12 mesi entrano d'ufficio in una convenzione di segreteria con i comuni vicini, proposta dalla Prefettura; il comune può scegliere i partner. (c) Ogni convenzione di segreteria ha un tecnico condiviso delle squadre di 09-C3. | 0,03-0,06 lordi; netti 0,01-0,03 | Comuni: pagano già la sede (titolare o reggente). Lo Stato paga solo il corso e il primo anno. Copertura: R09-1 (facoltà assunzionali riservate) | DL o legge annuale semplificazioni; DPCM assunzioni Albo | Compatibile: l'Albo è statale; la convenzione obbligatoria dopo 12 mesi va motivata come «coordinamento» e lasciare la scelta dei partner al comune (art. 114, 118) | Completa 09-C3 (il tecnico) e 09-C6 (uffici disciplinari associati) |
| 2 | **Pagare in 30 giorni anche al Sud** | (a) Ogni comune in ritardo per due anni (circa 1.700 nel 2025) riceve una diagnosi delle squadre 09-C3 e un'anticipazione di liquidità da Cassa depositi e prestiti, restituibile in cinque anni, solo se adotta un piano dei pagamenti (fatture, dotazione dell'ufficio ragioneria, liquidazione digitale). (b) Le imprese possono chiedere il pagamento diretto dall'anticipazione per le fatture scadute da più di 60 giorni. (c) Mappa pubblica per comune, aggiornata ogni trimestre. | 0,01-0,03 (interessi sull'anticipazione: circa 0,5-1 mld una tantum, 3% di costo) | Stato (differenza di interessi); i comuni risparmiano gli interessi di mora. Copertura: riallocazione dentro il fondo anticipazioni già esistente (DL 35/2013 e successivi) | Legge di bilancio; decreto MEF-Interno | Attua la direttiva 2011/7/UE (in linea con la Riforma PNRR 1.11). Le anticipazioni non sono indebitamento se restituite entro l'anno o con piano (art. 119, c. 6: solo per investimenti, quindi va strutturata come anticipazione di cassa, da verificare con la RGS) | 09-C3; 09-C13 (diagnosi); 09-C1 (mappa) |
| 3 | **Facilitatori digitali dove la gente non usa i servizi** | Rete stabile di sportelli di facilitazione sul modello *France services*, dopo la fine dei Punti digitali facilitati PNRR (misura 1.7.2), solo nelle regioni con uso dei servizi online sotto il 35% (Calabria, Sicilia, Campania, Molise, Puglia, Basilicata, Abruzzo; circa 17 milioni di abitanti). Uno sportello ogni 10.000-15.000 abitanti nei centri e uno per ogni unione nelle aree interne: circa 1.200-1.500 sportelli. Ogni sportello fa anche le pratiche dei servizi nazionali (INPS, Agenzia entrate, ANPR). | 0,04-0,06 | Stato e Regioni. Copertura: FSE+ 2021-27 fino al 2029, poi ciclo 2028-34; nel bilancio nazionale riallocazione R09-3 | Accordo in Conferenza unificata; programmi regionali FSE+ | Compatibile: servizio volontario degli enti; diritto a un canale non digitale (CAD) | **Precisa 09-C5 ESSENZIALE** (che già prevede facilitazione in Mezzogiorno e aree interne): da fondere, non da sommare |
| 4 | **Coesione: chi non spende riceve aiuto, poi perde la gestione** | (a) I programmi regionali sotto la metà della media UE di spesa rimborsata (oggi Basilicata, Sicilia, Abruzzo, Puglia, Campania FESR, Molise) ricevono una task force di attuazione dal programma nazionale «Capacità per la coesione», il più veloce (36%). (b) Se a 12 mesi la spesa non sale, le misure in ritardo passano a un programma nazionale o a un'altra amministrazione, con l'intesa della Regione. (c) Cruscotto pubblico trimestrale per programma e per soggetto attuatore. | 0,02-0,05 | Fondi UE di assistenza tecnica: nessun costo per il bilancio nazionale | Accordi per la coesione (DL 60/2024); riprogrammazione con la Commissione | Reg. (UE) 2021/1060 consente la riprogrammazione; il potere sostitutivo statale (art. 120) va usato solo dopo diffida e con intesa | 09-C10 (istruttoria assistita dei bandi); 09-C3 |
| 5 | **Dissesto: chiudere in fretta e garantire i servizi di base** | (a) La liquidazione dei vecchi debiti si chiude in massimo 5 anni. Dopo, lo Stato rileva i debiti residui con un fondo di rotazione restituibile in 20 anni. Interessa oggi 123 comuni. (b) Nei comuni in dissesto o riequilibrio, anagrafe, tributi, protocollo e ragioneria sono garantiti in forma associata o dalle squadre 09-C3: un livello minimo di funzionamento. (c) Responsabilità degli amministratori che hanno causato il dissesto, già prevista dal Tuel (art. 248), applicata e pubblicata. | 0,05-0,10 per 5 anni (fondo di rotazione; costo netto: interessi e perdite attese) | Stato; restituzione dei comuni. Copertura: fondo esistente per i comuni in difficoltà (Fondo di rotazione Tuel, art. 243-ter) rifinanziato con riallocazione | Modifica del Tuel, Titolo VIII | Coordinamento della finanza pubblica (art. 117, c. 3, e 119); attenzione al rischio morale (vedi scelte aperte) | **Complementare a 09-C13**, che esclude i comuni in dissesto |
| 6 | **Assunzioni dei comuni legate al bisogno, non solo alle entrate** | Oggi un comune può assumere in proporzione alle sue entrate correnti (DM 17 marzo 2020). I comuni poveri, con poche entrate, restano con poco personale: Puglia e Campania hanno 3,7-4,0 dipendenti ogni 1.000 abitanti. (a) Le soglie del DM si correggono con i fabbisogni standard (SOSE): un comune sotto lo standard di personale per i servizi essenziali può assumere fino allo standard, se il bilancio è in equilibrio. (b) Un fondo separato per circa 3.000 assunzioni in tre anni nei comuni sotto lo standard (anagrafe, servizi sociali, ragioneria), con obiettivi di servizio misurati. | 0,10-0,15 a regime | Stato. Copertura: quota del dividendo dell'automazione (09-C11/09-C12, 25% ai «servizi che mancano») o riallocazione | DM Interno-MEF-Funzione pubblica (a); legge di bilancio (b) | Fondo vincolato separato dal Fondo di solidarietà (Corte cost. 71/2023); art. 119, c. 5 | 09-C12 (quota ai servizi che mancano); 09-C13 (fabbisogni standard) |
| 7 | **La «PA di dove abiti» in una pagina** | Ogni comune ha una scheda pubblica annuale con: tempi di pagamento, servizi digitali attivi e loro uso (pagoPA, IO, SPID per comune: dati che le piattaforme hanno già), segretario presente, attesa per la carta d'identità, tempi medi per permessi di costruire e SUAP, dissesto, spesa e servizi rispetto allo standard. Dati via PDND, nessuna nuova richiesta ai comuni. | 0,002-0,005 | Stato (DTD, Interno). Copertura: R09-3 | Decreto del Ministro per la PA | Compatibile: dati già detenuti dallo Stato (once-only) | **Parte di 09-C1 e 09-C6** (indicatori di servizio): da integrare nel cruscotto |

**Ordine di grandezza complessivo:** 0,22-0,45 mld l'anno a regime, più 0,5-1 mld di anticipazioni restituibili (azione 2) e un fondo di rotazione per i dissesti (azione 5). Meno della metà è nuova spesa netta: azioni 1, 3, 4 e 7 si coprono con R09-1, R09-3 e fondi UE. Nulla entra in `programma/coperture_menu.csv` finché il panel non lo valuta. [Stima]

## Scelte politiche aperte [Valutazione]

1. **Piccoli comuni: associare per legge o lasciare scegliere?** Le sedi vacanti di segretario sono per due terzi sotto i 3.000 abitanti. I comuni fino a 1.000 abitanti hanno 9,4 dipendenti ogni 1.000 abitanti ma nessuno specialista.
   - *Opzioni:*
     - (a) gestione associata obbligatoria per i comuni sotto una soglia (già tentata e fallita, con limiti fissati dalla Corte costituzionale);
     - (b) servizi tecnici erogati da province o pool regionali, modello *diputaciones* (09-C3, volontario);
     - (c) incentivi forti alle fusioni;
     - (d) convenzione obbligatoria solo dopo un periodo di vacanza (azione 1).
   - *Il dilemma:* più obbligo vuol dire più servizi ma meno autogoverno locale.
2. **Quando lo Stato si sostituisce.** Una Regione che spende il 5% dei fondi europei a metà ciclo, o un comune che paga le imprese dopo 100 giorni: quando è giusto togliere la gestione?
   - *Opzioni:*
     - (a) mai, solo aiuto;
     - (b) dopo una diffida e un periodo di aiuto (azioni 2 e 4);
     - (c) subito, con regole automatiche.
   - *Il dilemma:* l'autonomia (artt. 114 e 120 Cost.) protegge le comunità, ma i cittadini di quei territori pagano il prezzo dell'inefficienza.
3. **Chi paga il dissesto.** Oggi lo pagano i cittadini del comune, con tributi al massimo e servizi minimi, anche anni dopo.
   - *Opzioni:*
     - (a) resta tutto locale (meno rischio morale, più iniquità);
     - (b) lo Stato rileva i debiti dopo 5 anni (azione 5: più equità, rischio che altri comuni si indebitino contando sul salvataggio);
     - (c) via di mezzo: lo Stato rileva, ma con responsabilità personale degli amministratori e un commissario per la spesa.
4. **Più personale al Sud o personale migliore?** Puglia e Campania hanno pochi dipendenti comunali; la Sicilia ne ha molti, ma i peggiori giudizi d'Europa e tempi di pagamento lunghi.
   - *Opzioni:*
     - (a) perequare il personale verso lo standard (azione 6);
     - (b) vincolare le nuove assunzioni a profili tecnici e laureati e a obiettivi di servizio;
     - (c) prima riorganizzare (09-C12, 09-C13), poi assumere.

## Dati mancanti

- **Tempi dei procedimenti per comune.** Non sono pubblicati:
  - l'attesa per la carta d'identità elettronica (il Ministero dell'interno ha le agende CIE, ma non le pubblica);
  - i tempi dei permessi di costruire e delle pratiche SUAP (il portale «impresainungiorno» non pubblica tempi per comune);
  - i tempi del cambio di residenza (ANPR li conosce).
- **Uso reale delle piattaforme per comune.** Non sono pubblicati per ente: transazioni pagoPA, messaggi e servizi su app IO, accessi SPID e CIE, notifiche SEND. PagoPA S.p.A. e il DTD li hanno.
- **Personale per singolo comune e per qualifica.** Il Conto annuale RGS non pubblica per singolo comune quanti tecnici, laureati e informatici ci sono. Non si sa quanti comuni non hanno un tecnico di ruolo. IFEL pubblica solo aggregati.
- **Segretari vacanti per regione.** L'Albo dà solo il totale e le classi di popolazione.
- **Dissesti per comune.** Non c'è un elenco ufficiale in formato aperto. I numeri per regione sono nella relazione della Corte dei conti, non scaricata qui. Non è stato possibile verificare la quota di riequilibri falliti.
- **PNRR per soggetto attuatore e regione.** Gli open data di Italia Domani (progetti e pagamenti) consentirebbero di misurare la spesa dei comuni per classe e regione. Non sono stati elaborati in questa nota per la dimensione dei file: è il prossimo passo.
- **Contenzioso e annullamenti.** Non sono stati raccolti i ricorsi ai TAR per sede e materia (relazioni annuali della giustizia amministrativa) né gli annullamenti di atti dei comuni.
- **DESI regionale.** Dal 2023 la Commissione non lo pubblica più. Si usa Eurostat `isoc_r_gov_i`.
- **Limiti dei dati usati.**
  - *Pagamenti:* i tempi RGS sono sottostimati per le fatture pagate a cavallo d'anno (Osservatorio CPI). 174 comuni nati da fusioni non sono collegati.
  - *PA digitale 2026:* misura i voucher erogati, non i servizi attivi da prima. Bolzano, Trento e Friuli-Venezia Giulia usano piattaforme proprie. Lo stato «rinuncia» comprende anche le rinunce per ripresentare la domanda a un avviso successivo: la quota alta (74% dei comuni) non va letta come abbandono.
  - *EQI:* è una percezione e i campioni regionali sono piccoli.

## Fonti

- MEF-RGS, tempi di pagamento per singola amministrazione (fatture 2023 e 2025): https://www.rgs.mef.gov.it/VERSIONE-I/tempi_di_pagamento_e_debiti_commerciali_delle_pubbliche_amministrazioni/monitoraggio/dati_per_singola_amministrazione/
- MEF-RGS, monitoraggio dei tempi di pagamento (nota 2025): https://www.rgs.mef.gov.it/VERSIONE-I/tempi_di_pagamento_e_debiti_commerciali_delle_pubbliche_amministrazioni/monitoraggio/monitoraggio_dei_tempi_di_pagamento/
- Osservatorio sui conti pubblici italiani, «I tempi di pagamento della PA migliorano ma sono sottostimati» (2025): https://osservatoriocpi.unicatt.it/pubblicazioni/2025/i-tempi-di-pagamento-della-pa-migliorano-ma-sono-sottostimati.html
- Dipartimento per la trasformazione digitale, PA digitale 2026, open data: https://github.com/teamdigitale/padigitale2026-opendata
- Indice PA, open data enti: https://indicepa.gov.it/ipa-dati/dataset/enti
- ISTAT, elenco dei comuni: https://www.istat.it/storage/codici-unita-amministrative/Elenco-comuni-italiani.csv; popolazione al 1° gennaio 2026: https://demo.istat.it/data/posas/POSAS_2026_it_Comuni.zip; classificazione aree interne 2021-27: https://www.istat.it/wp-content/uploads/2022/07/20220715_Elenco_Comuni_Classi_di_Aree_Interne.xlsx
- Eurostat, `isoc_r_gov_i`: https://ec.europa.eu/eurostat/databrowser/view/isoc_r_gov_i/default/table
- QoG Institute, European Quality of Government Index 2024: https://www.gu.se/en/quality-government/european-quality-of-government-index (dati: https://www.qogdata.pol.gu.se/data/qog_eqi_long_24.csv)
- Commissione europea, Cohesion Open Data, 2021-2027 EU payment details: https://cohesiondata.ec.europa.eu/resource/pbbz-hmfu.json
- IFEL, *Il personale dei Comuni italiani*, ed. 2025: https://lavoripubblici.it/documenti2025/lvpb1/rapporto-ifel-personale-comuni-italiani.pdf
- DPCM 8 gennaio 2026 (98 segretari comunali): https://www.funzionepubblica.gov.it/media/5pxhuzqu/dpcm-8-gennaio-2026_98_segretari_comunali.pdf
- DPCM 20 settembre 2024 (125 segretari comunali): https://www.funzionepubblica.gov.it/media/jtpboltg/dpcm_20-9-24_autorizzazione_ex_ages_125_segretari.pdf
- Camera dei deputati, «Dissesto e predissesto finanziario degli enti locali» (24 luglio 2025): https://temi.camera.it/leg19/temi/19_dissesto-e-predissesto-finanziario-degli-enti-locali.html
