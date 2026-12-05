# Un'agricoltura più equa: chi sei conta (braccianti, giovani, donne, piccoli produttori, agricoltori anziani, chi mangia male, chi vive in campagna)

*Nota di ricerca GovernAI, area 03 (Ambiente, energia, agricoltura), 5 dicembre 2026. Bozza scritta da un agente AI, non rivista da una persona. Script: `dati/script/03j_agricoltura_gruppi.py` (da `dati/script`: `PYTHONIOENCODING=utf-8 python 03j_agricoltura_gruppi.py`). Serie: `dati/serie/03j_*.csv` (18 file), registro `_registro_03j.csv`; cifre lette dai PDF in `03j_cifre_trascritte.csv`, con fonte e URL per riga. PDF in `dati/raw/03j_*`.*
*Etichette: **[Fatto]** = numero letto da una fonte ufficiale o da uno studio; **[Stima]** = calcolo GovernAI sui dati, con le ipotesi dette; **[Valutazione]** = giudizio.*

**Fonti lette.** Eurostat (capi azienda per età, sesso e dimensione `ef_m_farmang`; forza lavoro agricola `ef_lf_main`; unità di lavoro `aact_ali01`; reddito agricolo `aact_eaa06`; occupati `lfsa_egan2`; conti nazionali `nama_10_a10`; obesità, frutta e verdura per reddito EHIS; pasto proteico `ilc_mdes03`; povertà per grado di urbanizzazione `ilc_peps13n`). ISTAT, occupazione regolare e irregolare (flusso 93_379). INL, *Rapporto annuale vigilanza 2025*. INPS, *XXV Rapporto annuale* (2026), *Osservatorio sul mondo agricolo 2025*, *Flussi di pensionamento* (ottobre 2025). AGEA, *Annual report 2025*. Commissione europea, *Distribuzione dei pagamenti diretti, esercizio 2023*. ISS, *OKkio alla SALUTE 2023*. CCNL operai agricoli (rinnovo 28/5/2026). ISMEA, Banca delle terre. Fonti secondarie, segnalate: Osservatorio Placido Rizzotto, Confesercenti, Greenpeace.

**Non ripete:** 02-C13 (intermediari del lavoro stagionale autorizzati, controlli 90% mirati e 10% casuali, decreto flussi, sicurezza), 02-C12 (mappa pubblica delle paghe, appalti), 04-P11 e `benchmark/casa_gruppi.md` (alloggi e ghetti dei braccianti), 04-P13 (navette per i braccianti), 03-P5 (pagamenti PAC per risultati, consulenza alle piccole aziende), 03-P9 (caldo al lavoro, pesticidi), 05-C12 (mensa gratuita con ISEE basso), AS03 (raddoppio della sugar tax). Le note parallele `03h` (territori) e `03i` (redditi) trattano la PAC per regione e per classe di reddito: qui la PAC compare solo per chi la riceve.

## In breve

1. **Il bracciante lavora 22 settimane l'anno e guadagna meno di 10.000 euro.** Gli operai agricoli sono circa **1,02 milioni** (2025). Il **42%** è straniero. In media sono pagati per **22 settimane** l'anno, contro 42 degli altri dipendenti privati. L'imponibile medio è circa **9.800 euro** l'anno, contro 25.400 [Fatto, INPS; Stima]. Un'ora di lavoro dipendente in agricoltura costa **13,1 euro**, la metà della media (26,6) [Stima, Eurostat].
2. **Un lavoro agricolo su cinque è irregolare, il doppio della media.** Il tasso di irregolarità è del **20,8%** delle unità di lavoro, contro il 10,0% di tutta l'economia (2023). Non è sceso in dieci anni (21,0% nel 2015) [Fatto, ISTAT].
3. **I controlli trovano tre aziende irregolari su quattro, ma toccano un'azienda su sedici.** Nel 2025 l'INL ha avviato **10.044 ispezioni** in agricoltura, circa **6 ogni 100 aziende** con operai [Stima]. Erano irregolari il **74,1%**. Le vittime di caporalato trovate sono scese da 519 a **227**, ma il dato è provvisorio [Fatto, INL]. La Rete del lavoro agricolo di qualità ha **12.408 imprese**, il **7,5%** di quelle con operai [Stima].
4. **La PAC punisce lo sfruttamento quasi solo sulla carta.** La condizionalità sociale vale dal 2023. Nella campagna 2024 l'INL ha segnalato **319 aziende** su circa 700.000 beneficiari. Nel 2023 erano 26, con riduzione di fatto nulla. La convenzione per passare i dati dall'INL all'AGEA è stata firmata solo a **marzo 2025** [Fatto, AGEA].
5. **Pochi giovani e molti anziani.** Solo il **9,3%** dei capi azienda ha meno di 40 anni (UE 11,9%). Il **42,6%** ha 65 anni o più (UE 33,2%): **4,6 anziani per ogni giovane**, contro 2,8 nella UE (2020). Nelle aziende più strutturate il divario cresce: 7,9% contro 45,1% nel 2023 [Fatto, Eurostat; Stima]. Gli over 65 guidano il **27%** della terra. Le aziende dei giovani producono tre volte quelle degli anziani (81.000 euro contro 27.000) [Stima].
6. **Tanti piccoli, pochi grandi.** Il **52%** delle aziende produce meno di 8.000 euro l'anno e fa il **3%** della produzione. Il **9%** delle aziende fa il **73%** [Stima, Eurostat 2020]. Nella PAC l'**80%** dei beneficiari riceve meno di 5.000 euro e prende il **22%** dei pagamenti diretti. Il **5%** che riceve 20.000 euro e più prende il **47%** [Fatto, Commissione europea, 2023].
7. **Le pensioni agricole sono le più basse.** Le nuove pensioni di coltivatori diretti, coloni e mezzadri valgono in media **724 euro** al mese (2024), il **59%** della media di tutte le gestioni. Quelle ai superstiti 600 euro, sotto il minimo (circa 612 euro nel 2026) [Fatto, INPS; Stima].
8. **Il bambino povero del Sud mangia peggio e pesa di più.** È obeso il **9,8%** dei bambini di 8-9 anni. In Campania il **18,6%**, a Bolzano il 3,3%. È obeso il **15,8%** dei figli di genitori con al più la licenza media, contro il **5,9%** dei figli di laureati. Nelle famiglie con molte difficoltà economiche il 13,5%, contro il 7,0% [Fatto, ISS 2023]. Il **27,9%** delle famiglie povere con tre figli o più non può permettersi un pasto proteico ogni due giorni (UE 21,1%) [Fatto, Eurostat 2025].

---

## 1. Braccianti e operai agricoli

- **[Fatto] Quanti sono.** Nel 2025 gli operai agricoli dipendenti sono **1.021.689**, in **164.551 aziende** (-1,9%). Il 36% lavora in Puglia, Sicilia e Calabria. Il 36,1% ha 50 anni o più, il 22,5% meno di 30. Le donne sono il **30,2%** (2024) (INPS, *Osservatorio sul mondo agricolo 2025*, sintesi: https://www.dottrinalavoro.it/notizie-c/inps-osservatorio-sul-mondo-agricolo-i-dati-del-2025).
- **[Fatto] Quanto sono stranieri.** Il **42%** degli operai agricoli è straniero, UE o extra UE, contro il 17% dei dipendenti privati (INPS, *XXV Rapporto annuale*, par. 1.4). Nell'indagine sulle forze di lavoro gli stranieri sono il **21,5%** degli occupati agricoli (Ministero del lavoro, XVI Rapporto). [Valutazione] La differenza dice che gli stranieri sono soprattutto nei rapporti brevi e stagionali, che l'indagine sulle famiglie vede poco.
- **[Fatto] Quanto lavorano e quanto prendono** (INPS, *XXV Rapporto annuale*, tab. 1.5 e 1.13, 2025; `03j_cifre_trascritte.csv`):

  | | Operai agricoli | Dipendenti privati extra agricoli |
  |---|---|---|
  | Settimane lavorate in media (posizione principale) | **22,1** | 42,1 |
  | Giornate retribuite per posizione [Stima] | **120** | 246 |
  | Imponibile annuo per posizione [Stima] | **9.827 €** | 25.351 € |
  | Imponibile per giornata [Stima] | **82 €** | 103 € |

  Per gli stranieri in agricoltura la retribuzione media annua è **9.700 euro** (INPS, *Osservatorio stranieri*, 2024). [Stima] Dai conti nazionali, i redditi da lavoro dipendente per ora sono **13,1 euro** in agricoltura e 26,6 nella media (Eurostat `nama_10_a10`, 2025, contributi del datore compresi).
- **[Fatto] Il contratto.** Il CCNL rinnovato il 28/5/2026 porta il minimo nazionale dell'operaio comune (area 3) a **1.042 euro al mese** dal 1° giugno 2026, con +5,1% nel biennio. Per i florovivaisti di area 3 il minimo è **7,99 euro l'ora**. I contratti provinciali possono solo alzare (sintesi: https://www.pmi.it/economia/lavoro/496024/ccnl-agricoli-florovivaisti-aumenti-minimi-salariali.html). [Valutazione] Il problema non è il minimo scritto: è quante giornate vengono dichiarate rispetto a quelle lavorate.
- **[Fatto] Il lavoro irregolare.** Il tasso di irregolarità delle unità di lavoro in agricoltura è **20,8%** nel 2023, contro il 10,0% del totale. Era 19,5% nel 2011 e 21,0% nel 2015 (ISTAT, flusso 93_379, edizione dicembre 2025; `03j_istat_lavoro_irregolare.csv`). Il comunicato sull'economia non osservata del 2026 dà 18,4% contro 13,1% per il 2024, con una definizione da verificare. L'Osservatorio Placido Rizzotto stima circa **200.000 lavoratori agricoli irregolari** (fonte secondaria, stima sindacale).
- **[Fatto] Chi lavora nei campi cambia.** Le unità di lavoro familiari sono scese da 899.000 nel 2005 a **683.000** nel 2025. Quelle salariate sono salite da 341.000 a **390.000** (Eurostat `aact_ali01`). [Valutazione] L'agricoltura italiana diventa più un datore di lavoro e meno un'impresa di famiglia: la tutela del salariato pesa sempre di più.
- **[Fatto] I controlli** (INL, *Rapporto annuale 2025*, tab. 3, 9, 10; https://www.certifico.com/component/attachments/download/48235):
  - **10.044 ispezioni** avviate in agricoltura nel 2025 (+13,5%); 7.166 concluse, irregolari il **74,1%**;
  - **8.851** lavoratori con violazioni, **1.713 in nero** (1.819 nel 2024), **311** extra UE senza permesso;
  - **227 vittime di caporalato** (519 nel 2024; 2.123 nel 2023 secondo un dato INL citato dalla stampa); 324 lavoratori in interposizione illecita;
  - il 57,6% delle violazioni gravi sulla sicurezza riguarda la mancata formazione;
  - contributi evasi accertati in agricoltura: **4,7 milioni** di euro, su oltre 245 milioni in tutti i settori.
  - [Stima] **6,1 ispezioni ogni 100 aziende** con operai. A questo ritmo un'azienda viene controllata in media ogni 16 anni.
- **[Fatto] La Rete del lavoro agricolo di qualità** ha **12.408 imprese** al 29/7/2026 (INPS). [Stima] Sono il 7,5% delle aziende con operai. L'iscrizione è volontaria e dà in cambio solo una minore probabilità di controllo.
- **[Fatto] Il Piano triennale contro lo sfruttamento** è fermo al **2020-2022**. Non abbiamo trovato un piano successivo. Il Tavolo caporalato è stato prorogato al 3/9/2025 e poi modificato dal d.l. 146/2025. Un protocollo INL-OIM del marzo 2026 cita ancora il piano 2020 (https://lavoro.gov.it/temi-e-priorita/immigrazione/focus-on/tavolo-caporalato/pagine/piano-triennale-2020-2022).
- **[Fatto] La condizionalità sociale della PAC** (AGEA, *Annual report 2025*, par. 3.4; https://www.agea.gov.it/documents-apigw/documents/d/agea/agea_annual-report2025). L'Italia l'applica dal 1° gennaio 2023, due anni prima dell'obbligo UE. Riguarda solo tre direttive: condizioni di lavoro trasparenti, sicurezza, attrezzature. Non riguarda il lavoro nero, il caporalato né le paghe sotto il contratto.
  - Campagna 2023: **26 aziende** sanzionate dall'INL, riduzione di fatto 0% perché l'azienda si è messa in regola.
  - Campagna 2024: **319 aziende**, 405 rilievi, soprattutto formazione e informazioni sul contratto. Vigili del fuoco: 15 aziende, una sola rilevante.
  - Convenzioni per lo scambio dei dati: INL **24/3/2025**, Vigili del fuoco 25/7/2025, Regioni e ASL 2/10/2025, Carabinieri 22/1/2026. AGEA scrive che il sistema è stato «lungo e complicato» per la titolarità dei dati e l'assenza di interoperabilità.
  - [Stima] 319 aziende su circa 700.000 beneficiari dei pagamenti diretti sono **meno di 0,5 ogni 1.000** (il numero dei beneficiari è un ordine di grandezza).
- **Alloggi, trasporto, caldo:** almeno 10.000 braccianti vivono in 150 insediamenti informali. Sono temi già coperti da 04-P11, 04-P13 e 03-P9.

## 2. Giovani agricoltori e ricambio

- **[Fatto] Età dei capi azienda** (Eurostat `ef_m_farmang`; `03j_stime_gruppi.csv`):

  | | Sotto i 40 anni | 65 anni e più | Anziani per ogni giovane |
  |---|---|---|---|
  | Italia 2020, tutte le aziende | **9,3%** | **42,6%** | **4,6** |
  | UE 2020 | 11,9% | 33,2% | 2,8 |
  | Italia 2023, aziende sopra la soglia statistica | **7,9%** | **45,1%** | **5,7** |
  | UE 2023, sopra soglia | 11,8% | 32,4% | 2,8 |

  Il dato 2023 non è confrontabile con il censimento per le aziende piccolissime, ma la direzione è chiara: il ricambio peggiora.
- **[Stima] Chi tiene la terra.** I capi di 65 anni e più guidano il **27,1%** della superficie agricola. Producono in media **27.000 euro** l'anno per azienda, contro **81.000** dei capi di 25-34 anni (produzione standard 2020).
- **[Fatto] Gli aiuti.** AGEA ha pagato **73,6 milioni** di sostegno complementare al reddito dei giovani dal 2023 (solo il suo organismo pagatore, il 57% dei pagamenti). L'insediamento (intervento SRE01) è regionale: in Piemonte il premio va da 35.000 a 55.000 euro, con bandi da 20-45 milioni.
- **[Fatto] La terra.** La Banca nazionale delle terre agricole (ISMEA) ha messo in vendita oltre **14.000 ettari** nel 2025, con base d'asta oltre 180 milioni e mutui agevolati per gli under 41. Dal 2016 al 2021 aveva messo in vendita 15.478 ettari e ne aveva aggiudicati **8.345**. Una parte dell'invenduto ora va in comodato decennale ai giovani. **ISMEA non pubblica quanti acquirenti sono giovani.** [Valutazione] 14.000 ettari sono lo 0,1% della superficie agricola: la Banca è utile, ma non sposta il mercato.
- **[Fatto] Cosa dice la Corte dei conti europea** (relazione speciale 10/2017, Italia nel campione): l'aiuto del primo pilastro ai giovani non si basa su un'analisi dei bisogni e spesso va ad aziende dove il giovane conta poco. Quello del secondo pilastro (terra, capitale, formazione) funziona meglio. Ad ottobre 2025 la Commissione ha adottato una strategia per il ricambio: raddoppiare i giovani entro il 2040 e un «pacchetto di avvio» fino a 300.000 euro nella PAC dopo il 2027.

## 3. Donne in agricoltura

- **[Fatto]** Le donne sono il **31,5%** dei capi azienda (UE 31,6%, 2020). Nelle aziende sopra soglia sono il **32,9%** nel 2023 (UE 28,4%). Sono il **24%** degli occupati agricoli (185.000 su 771.000, 2025) e il 30,2% degli operai. Sono il **25%** dei richiedenti PAC nel 2024 (AGEA, Centro studi).
- **[Stima] Ma le loro aziende sono più piccole.** Le aziende guidate da donne hanno il **22,8%** della superficie e il **17,8%** della produzione standard (UE 17,4% e 14,9%).
- [Valutazione] Nel numero di aziende l'Italia è già in linea con l'Europa. Il divario è di scala e di reddito, non di accesso. Le donne braccianti sono spesso vittime di sfruttamento multiplo (lavoro, ricatto sessuale), ma non esistono dati ufficiali: l'INL non pubblica le vittime di caporalato per sesso.

## 4. Piccoli produttori e grandi aziende

- **[Stima] Produzione** (Eurostat `ef_m_farmang`, 2020):
  - il **52,2%** delle aziende produce meno di 8.000 euro l'anno e fa il **3,2%** della produzione;
  - il **9,0%** produce 100.000 euro e più, fa il **72,8%** della produzione e usa il **45,9%** della terra.
- **[Fatto] Pagamenti diretti PAC, esercizio 2023** (Commissione europea, colonna Italia; `03j_pac_pagamenti_diretti_distribuzione.csv`):
  - il **49%** dei beneficiari riceve meno di 1.250 euro e prende il 6,6% dei soldi;
  - l'**80%** riceve meno di 5.000 euro e prende il **22,5%**;
  - il **4,9%** riceve 20.000 euro e più e prende il **47,4%**.
  - AGEA: il **74%** dei pagamenti va alle aziende oltre 15 ettari, il 5% a quelle sotto 3 ettari.
- [Valutazione] Il pagamento per ettaro segue la terra, non il lavoro. Una grande azienda con braccianti in nero riceve più di una piccola in regola. È il punto dove l'equità dei piccoli e quella dei braccianti si toccano.
- **[Fatto] Il reddito medio cresce.** Il reddito agricolo reale per unità di lavoro è salito del **30%** dal 2020 (Eurostat `aact_eaa06`, indice 129,9 nel 2025). Non sappiamo come si distribuisce tra piccoli e grandi: lo tratta la nota `03i`.

## 5. Agricoltori anziani e pensioni

- **[Fatto] Nuove pensioni** della gestione coltivatori diretti, coloni e mezzadri (INPS, *Flussi di pensionamento*, tav. 11): **33.885** nel 2024, importo medio **724 euro** al mese (vecchiaia 704, anticipate 1.014, superstiti 600). Nei primi nove mesi del 2025: 22.415, 742 euro. La media di tutte le gestioni è circa 1.220 euro.
- **[Stima]** Le nuove pensioni agricole valgono il **59%** della media. Il trattamento minimo 2026 è circa **612 euro** (dal valore di 244,74 euro pari al 40%, INPS circ. 69/2026).
- **[Fatto] Perché sono basse.** I contributi degli autonomi agricoli si pagano su un reddito convenzionale per fasce di reddito agrario (66,86 euro al giorno nel 2026), non sul reddito vero. Gli iscritti sono **406.224** (-2,1% in un anno).
- [Valutazione] Le pensioni basse e il mancato ricambio sono lo stesso problema. Chi ha una pensione di 700 euro tiene la terra come integrazione e non la cede. Un'uscita accompagnata deve dare un reddito a chi cede, non solo un premio a chi entra.

## 6. Chi mangia male: diete povere e obesità infantile

- **[Fatto] Bambini di 8-9 anni, 2023** (ISS, *OKkio alla SALUTE*; `03j_okkio_regioni_2023.csv`): sovrappeso **19,0%**, obesità **9,8%** (grave 2,6%). Il sovrappeso cala dal 2008, l'obesità è ferma dal 2014.
  - Per regione l'obesità va dal **3,3%** di Bolzano al **18,6%** della Campania; Molise 16,1%, Calabria 15,5%, Puglia 14,8%, Basilicata 14,0%. Tutte le regioni del Sud sono sopra la media.
  - Per titolo di studio dei genitori: **15,8%** se entrambi hanno al più la licenza media, 10,9% con un diploma, **5,9%** con una laurea.
  - Per difficoltà economiche: **13,5%** nelle famiglie con molte difficoltà ad arrivare a fine mese, **7,0%** in quelle che ci arrivano molto facilmente.
  - Abitudini: il **25,9%** non mangia frutta o verdura ogni giorno, il **24,6%** beve bibite zuccherate ogni giorno.
- **[Fatto] Adulti** (EHIS 2019): non mangia frutta o verdura ogni giorno il **30,5%** del quinto più povero, contro il 20,6% del più ricco. L'obesità degli adulti cresce poco con la povertà: 12,2% contro 10,2% (UE 18,0% contro 12,7%).
- **[Fatto] Pasto proteico** (Eurostat `ilc_mdes03`, 2025): non può permettersi un pasto con carne, pesce o equivalente ogni due giorni il **9,3%** delle persone (UE 8,5%), il **18,4%** dei poveri e il **27,9%** dei poveri in famiglie con tre figli o più (UE 21,1%).
- **[Fatto] Aiuto alimentare.** La *Carta dedicata a te* dà **500 euro una volta l'anno** a **1.177.597 famiglie** con ISEE sotto 15.000 euro, con 500 milioni nel 2026 e nel 2027. Non premia i cibi sani.
- **[Fatto, fonte secondaria] Deserti alimentari.** Secondo Confesercenti in **565 comuni** non c'è più un forno vicino, per oltre **3,8 milioni** di residenti; 5.653 comuni hanno perso negozi. Non esiste una mappa ufficiale dell'accesso fisico al cibo fresco.

## 7. Comunità rurali

- **[Fatto]** Nel 2025 è a rischio di povertà o esclusione il **24,0%** di chi vive in zone rurali, contro il 21,3% nelle città (UE 21,4% e 21,0%). Nel 2023 era il contrario (22,0% contro 23,7%) (Eurostat `ilc_peps13n`). [Valutazione] Il dato oscilla molto: da solo non basta per dire che le campagne si stanno impoverendo. I servizi nelle aree interne sono in 04-P6.

---

## Cosa funziona altrove

- **Tassa sulle bevande zuccherate.** [Fatto] Nel Regno Unito la tassa a scaglioni del 2018 ha ridotto l'obesità delle bambine di 10-11 anni dell'**8%** rispetto alla tendenza, circa 5.000 casi l'anno; nessun effetto significativo nei maschi (Rogers e altri, *PLOS Medicine*, 2023). In Italia la sugar tax parte dal 1/7/2027 ed è già nei conti (AS03 per il raddoppio).
- **Buono per frutta e verdura.** [Fatto] Negli Stati Uniti una sperimentazione casuale ha dato 30 centesimi in più per ogni dollaro di aiuto alimentare speso in frutta e verdura. Il consumo è salito del **26%** (USDA, *Healthy Incentives Pilot*, 2014).
- **Mense dall'agricoltura familiare.** [Fatto] In Brasile dal 2009 almeno il **30%** degli acquisti delle mense scolastiche deve venire da agricoltori familiari (legge 11.947/2009). [Valutazione] È citato come buona pratica per i redditi dei piccoli; la quota non è raggiunta ovunque e non abbiamo letto una valutazione causale.
- **Niente acquisti sotto costo.** [Fatto] In Spagna dal 2021 ogni contratto della filiera deve coprire il costo effettivo di produzione (Ley 16/2021). Non abbiamo trovato una valutazione sui redditi agricoli.
- **Prelazione pubblica sulla terra.** [Fatto] In Francia le SAFER possono comprare per prime i terreni in vendita e riassegnarli, con priorità all'insediamento dei giovani. [Valutazione] È lo strumento più forte d'Europa sul mercato della terra; costa poco perché si ripaga con le rivendite, ma limita la libertà di vendere.
- **Aiuti ai giovani che passano dalla terra.** [Fatto] La Corte dei conti europea trova che l'aiuto per ettaro ai giovani è poco mirato, mentre quello per l'insediamento, la terra e il credito funziona meglio (relazione 10/2017).
- **Congruità della manodopera.** [Fatto] In Italia dal 1° novembre 2021 nell'edilizia ogni cantiere deve dichiarare un numero minimo di ore di lavoro rispetto al valore dell'opera (DM 143/2021, su accordo delle parti sociali, d.l. 76/2020 art. 8 c. 10-bis). Chi è sotto soglia paga la differenza o non ha il DURC. [Valutazione] Non abbiamo trovato una valutazione d'impatto. In agricoltura lo stesso principio si può applicare per ettaro e coltura, con i dati che AGEA e INPS hanno già.

---

## Azioni candidate

Tutti i costi sono [Stima], ordini di grandezza. Le azioni 1, 2 e 3 sono quasi solo regole e dati; la 3 sposta soldi europei, non nazionali.

| # | Azione | Che cosa cambia | Costo l'anno | Chi paga e copertura | Strumento | UE e Costituzione | Sovrapposizioni |
|---|---|---|---|---|---|---|---|
| 1 | **Giornate vere: la congruità della manodopera in agricoltura** | Come nell'edilizia, per ogni azienda con operai l'INPS confronta ogni anno le giornate dichiarate con il fabbisogno di lavoro per ettaro e coltura, dai dati del fascicolo aziendale AGEA. Le tabelle si fanno con le parti sociali. Sotto soglia: l'azienda spiega o regolarizza; se no, niente DURC e controllo dell'INL. Nei 10 distretti a più rischio del Piano triennale, le giornate degli stagionali si comunicano il giorno prima, come per il lavoro intermittente. Nuovo **Piano triennale 2027-2029** contro lo sfruttamento, con obiettivi misurabili (tasso di irregolarità dal 20,8% al 15%) e dati annuali pubblici: ispezioni, vittime per sesso e nazionalità, condanne per l'art. 603-bis | 0,005-0,01 mld (sviluppo INPS-AGEA, poi gestione) | Stato (INPS). Si ripaga in parte: [Stima] se emerge il 5% delle 240.000 unità di lavoro irregolari, circa 12.000, entrano 0,03-0,04 mld di contributi | Legge (norma come l'art. 8 c. 10-bis d.l. 76/2020) e decreto Lavoro-MASAF su accordo delle parti sociali | Compatibile. Artt. 36 e 41 Cost.: il limite all'iniziativa economica per la dignità del lavoro è legittimo; dati trattati con valutazione d'impatto e parere del Garante | Completa **02-C13** (controlli, intermediari autorizzati) e **02-C12** art. 5 (mappa delle paghe): la congruità dice **dove** mandare gli ispettori |
| 2 | **Aiuti pubblici solo a chi rispetta il lavoro** | (a) Esclusione per tre anni da tutti gli aiuti **nazionali** all'agricoltura (garanzie ISMEA, contratti di filiera, crediti d'imposta, bandi MASAF) per chi è condannato o sanzionato in via definitiva per caporalato, lavoro nero grave o paghe sotto il contratto. (b) Nei bandi dello sviluppo rurale un punteggio per chi è nella Rete del lavoro agricolo di qualità. (c) La Rete diventa automatica: entra chi ha DURC, nessuna sanzione grave e congruità rispettata, senza domanda. (d) Condizionalità sociale: l'INL e i Carabinieri mandano le sanzioni ad AGEA entro 30 giorni; AGEA pubblica ogni anno aziende sanzionate e riduzioni applicate | 0,002-0,005 mld (sistemi) | Stato; nessuna copertura nuova: dentro le risorse di INL e AGEA | Legge ordinaria; criteri di selezione nel PSP | Compatibile: la condizionalità sociale UE (reg. 2021/2115, art. 14) fissa un minimo; le esclusioni toccano solo aiuti nazionali e criteri di selezione, che sono nazionali. Rispettare il principio di proporzionalità | Estende **02-C13** (sanzioni e intermediari). Nessun doppione con 03-P5 |
| 3 | **PAC che segue il lavoro e i piccoli** | Nella modifica del Piano strategico e nella PAC dopo il 2027: (a) pagamento redistributivo sui primi ettari dal 10% al 15-20% dei pagamenti diretti; (b) tetto per azienda (per esempio 100.000 euro), dal quale si può togliere solo il costo del lavoro **regolare pagato al contratto**, verificato con i dati INPS; (c) regime semplice e forfettario per i piccoli sotto 1.250 euro; (d) pubblicazione annuale dei pagamenti per classe, sesso ed età del beneficiario | 0 sul bilancio nazionale; sposta circa 0,2-0,4 mld di fondi UE verso i primi ettari [Stima, sul 5-10% di circa 3,6 mld di pagamenti diretti] | Pagano le aziende sopra il tetto e quelle con molti ettari e poco lavoro | Modifica del PSP approvata dalla Commissione; posizione italiana nel negoziato 2028-2034 | Previsto dal reg. 2021/2115 (art. 17 riduzione e tetto, art. 29 redistributivo). Le regole oggi applicate in Italia su riduzione e tetto vanno verificate sul PSP vigente | Si somma a **03-P5** (pagamenti per risultati): stesso negoziato, obiettivi diversi |
| 4 | **Terra a chi comincia, reddito a chi cede** | (a) Chi affitta terra per almeno 10 anni a un agricoltore sotto i 41 anni paga sul canone un'imposta fissa del 10% al posto dell'IRPEF; vale anche per l'agricoltore anziano che cede l'azienda e tiene la proprietà. (b) Garanzia ISMEA all'80% sui mutui per comprare terra degli under 41, senza altre garanzie. (c) Nella PAC dopo il 2027 il sostegno ai giovani passa dall'aiuto per ettaro al «pacchetto di avvio» legato a terra, credito e formazione. (d) ISMEA pubblica le vendite della Banca delle terre per età dell'acquirente e mette in comodato tutto l'invenduto dopo due aste | 0,02-0,05 mld (minore IRPEF sui canoni [Stima: 0,3-0,6 milioni di ettari in 10 anni, 300 euro di canone per ettaro, circa 20 punti di imposta in meno] e fondo di garanzia) | Stato. Copertura possibile: SF25 (fine del regime catastale per le società agricole sopra 1 mln di ricavi, 0,04-0,09 mld) se non già usata; altrimenti RA20 (linee MASAF che non spendono) | Legge di bilancio (imposta sostitutiva); decreto MASAF-MEF per la garanzia; PSP | Aiuti alle imprese agricole: regolamento di esenzione agricolo o de minimis per la garanzia. Art. 44 Cost. (la legge promuove la proprietà coltivatrice e la piccola e media proprietà) | Nessuna proposta del programma tocca oggi la terra |
| 5 | **Cibo sano per chi ha poco** | (a) La *Carta dedicata a te* diventa una ricarica ogni due mesi invece di una volta l'anno, a parità di spesa. (b) Su frutta, verdura e legumi comprati con la carta si aggiunge un bonus del 30%. Prima una sperimentazione casuale in Campania, Molise e Calabria, le regioni con più obesità infantile, valutata dall'ISS. (c) Nei criteri ambientali minimi delle mense: lotti piccoli e prodotti freschi di stagione, per far partecipare i piccoli produttori | Pilota 0,01 mld; a regime 0,05-0,08 mld [Stima: 1,18 milioni di famiglie, 15 euro al mese di frutta e verdura con la carta, bonus 30%] | Stato. Copertura: quota del gettito della sugar tax (fondo ACCISE_SALUTE), se non già assegnata; altrimenti riduzione di stanziamenti MASAF. Il pilota si fa dentro i 500 milioni della carta | Decreto MASAF-MIMIT-Lavoro sulla carta; decreto MASE sui criteri delle mense | Mense: niente preferenza per il prodotto «locale», vietata dalle regole UE sugli appalti; si usano lotti piccoli e freschezza (dir. 2014/24, art. 46). Artt. 31 e 32 Cost. | Complementare a **05-C12** (mensa gratuita) e alla sugar tax (**AS03**): AS03 riduce lo zucchero, questa azione aumenta frutta e verdura |
| 6 | **Agricoltori anziani: pensione e passaggio** | Chi ha 65 anni e più e una pensione agricola sotto 800 euro, se affitta per 10 anni l'azienda a un under 41 (azione 4), riceve una maggiorazione di 100 euro al mese per 10 anni. In cambio l'azienda passa a chi la lavora, invece di restare ferma | 0,01-0,03 mld [Stima: 8.000-25.000 cessioni nei primi anni, 1.200 euro l'anno ciascuna] | Stato (INPS). Copertura: stessa dell'azione 4 | Legge di bilancio | Va scritta come misura di politica agricola e non come aiuto alla persona per età. Art. 38 Cost. | Collegata all'azione 4; da coordinare con l'area previdenza |

**Ordine di grandezza complessivo** [Stima]: **0,05-0,18 mld l'anno** di spesa nazionale, più lo spostamento di 0,2-0,4 mld di fondi PAC dentro il settore. Le azioni 1 e 2 costano quasi nulla e sono le più utili per i braccianti.

## Scelte politiche aperte [Valutazione]

1. **Controllare chi lavora o chi riceve.** Opzioni: (a) congruità per tutte le aziende con operai, come nell'edilizia; (b) solo per chi riceve aiuti pubblici; (c) solo nei distretti a rischio. La (a) colpisce di più il nero, ma pesa anche sulle aziende in regola e sui piccoli. La (b) usa gli aiuti come leva e lascia fuori chi non li chiede.
2. **Dove va la PAC: terra o lavoro.** Opzioni: (a) più soldi ai primi ettari, che aiuta i piccoli; (b) tetto con sconto per il lavoro regolare, che aiuta i braccianti e le aziende che assumono; (c) lasciare tutto com'è per non creare tensioni con le organizzazioni agricole. Più redistribuzione vuol dire meno soldi a chi produce di più.
3. **Terra ai giovani: incentivo o diritto pubblico di prelazione.** Opzioni: (a) solo incentivi fiscali e garanzie; (b) una prelazione pubblica sulle vendite, come le SAFER in Francia; (c) un'imposta più alta sulla terra lasciata incolta. La (b) e la (c) spostano più terra, ma toccano la proprietà.
4. **Aiuto alimentare: soldi liberi o soldi vincolati.** Opzioni: (a) un sostegno al reddito libero, che rispetta le scelte delle famiglie; (b) un bonus solo per frutta e verdura, che cambia le diete ma decide al posto loro; (c) mense e servizi invece di trasferimenti. Le prove sul bonus sono forti negli Stati Uniti, non ancora in Italia.

## Dati mancanti

- **Braccianti per nazionalità, giornate e paghe.** L'Osservatorio INPS sul mondo agricolo non pubblica in formato aperto le tavole per cittadinanza, giornate e retribuzione; gli open data INPS sugli operai agricoli si fermano al 2015.
- **Vittime di caporalato per sesso, nazionalità e provincia**, e condanne per l'art. 603-bis: INL e Ministero della giustizia non le pubblicano.
- **Le irregolarità nelle ispezioni agricole** non sono un campione casuale: il 74% non misura l'irregolarità vera (vedi la quota casuale in 02-C13).
- **Condizionalità sociale:** AGEA non pubblica gli importi ridotti, per regione e per tipo di violazione.
- **Rete del lavoro agricolo di qualità:** nessuna valutazione degli iscritti rispetto ai non iscritti.
- **Banca delle terre:** ettari venduti per anno e acquirenti per età.
- **Pensioni agricole vigenti:** non abbiamo trovato l'importo medio delle pensioni in pagamento della gestione coltivatori diretti, solo quello delle nuove.
- **Deserti alimentari:** nessuna mappa ufficiale; il dato Confesercenti stima le chiusure, non l'accesso.
- **Obesità infantile per reddito familiare vero:** OKkio misura titolo di studio e difficoltà percepite, non il reddito.
- **Donne braccianti:** nessun dato ufficiale sullo sfruttamento e sulle molestie in agricoltura.
- **Il tasso di irregolarità agricolo** cambia tra le edizioni ISTAT (20,8% nel 2023 nel flusso 93_379, 18,4% nel 2024 nel comunicato): va chiarita la definizione.

## Fonti

- Eurostat, banche dati `ef_m_farmang`, `ef_lf_main`, `aact_ali01`, `aact_eaa06`, `lfsa_egan2`, `nama_10_a10`, `nama_10_a10_e`, `hlth_ehis_bm1i`, `hlth_ehis_fv3i`, `ilc_mdes03`, `ilc_peps13n`: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/ (URL completi nel registro `_registro_03j.csv`)
- ISTAT, Occupazione regolare e irregolare, flusso 93_379: https://esploradati.istat.it/SDMXWS/rest/data/IT1,93_379,1.0/A.IT.FT+RUEP.A+A01_02+_T....N.2025M12?startPeriod=2011
- ISTAT, Economia non osservata 2021-2024: https://www.istat.it/comunicato-stampa/economia-non-osservata-nei-conti-nazionali-anni-2021-2024/
- INL, Rapporto annuale dell'attività di vigilanza 2025: https://www.certifico.com/component/attachments/download/48235 ; riepilogo: https://www.ispettorato.gov.it/files/2026/04/Riepilogo-dati-vigilanza1gennaio-31dicembre-2025.pdf
- INPS, XXV Rapporto annuale (2026): https://www.affaritaliani.it/wp-content/uploads/2026/07/Rapporto_annuale_XXV_2026.pdf
- INPS, Osservatorio sul mondo agricolo 2025 (sintesi): https://www.dottrinalavoro.it/notizie-c/inps-osservatorio-sul-mondo-agricolo-i-dati-del-2025 ; 2024: https://www.dottrinalavoro.it/notizie-c/inps-osservatorio-sul-mondo-agricolo-2024
- INPS, Osservatorio sugli stranieri 2024: https://www.inps.it/it/it/inps-comunica/notizie/dettaglio-news-page.news.2025.12.osservatorio-sugli-stranieri-i-dati-del-2024.html
- INPS, Monitoraggio dei flussi di pensionamento, ottobre 2025: https://www.inps.it/content/dam/inps-site/pdf/dati-analisi-bilanci/osservatori-statistici/flussi-pensionamento/Pensioni_decorrenti_nel_2024_e_nei_primi_nove_mesi_del_2025-Rilevazione_al_2_ottobre_2025.pdf
- INPS, Rete del lavoro agricolo di qualità, elenco al 29/7/2026: https://www.inps.it/content/dam/inps-site/pdf/allegati/2026/RLAQ_imprese_ammesse_al_29_luglio_2026.pdf
- INPS, contributi agricoli 2026 (sintesi): https://www.ipsoa.it/documents/quotidiano/2026/06/19/contributi-agricoli-2026-coltivatori-diretti-coloni-mezzadri-iap
- AGEA, Annual report 2025: https://www.agea.gov.it/documents-apigw/documents/d/agea/agea_annual-report2025
- AGEA, Centro studi, citato da ItaliaOggi (26/3/2025): https://www.italiaoggi.it/settori/agroalimentare/chi-ha-piu-terra-ha-piu-aiuti-il-74-va-a-chi-possiede-oltre-15-ettari-vh9rvwzj
- Commissione europea, DG AGRI, pagamenti diretti esercizio 2023: https://agriculture.ec.europa.eu/document/download/dbffd2f0-a4e0-4ce4-adc0-82c037b01b1c_en?filename=direct-aid-indicative-figures-2023_en.pdf
- Commissione europea, strategia per il ricambio generazionale (ottobre 2025): https://commission.europa.eu/news-and-media/news/building-future-eu-agriculture-young-farmers-focus-2025-10-21_en
- Corte dei conti europea, relazione speciale 10/2017 sui giovani agricoltori: https://www.eca.europa.eu/Lists/ECADocuments/SR17_10/SR_YOUNG_FARMERS_IT.pdf
- ISMEA, Banca delle terre 2025 e 2026 (sintesi): https://quifinanza.it/lifestyle/food-economy/ismea-banca-terre-2026/1006497/ ; bilancio 2016-2021: https://www.gamberorosso.it/notizie/attualita/bando-ismea-banca-terra-terreni-agricoli/
- Regione Piemonte, bando SRE01 2023: https://www.regione.piemonte.it/web/media/39308/download
- ISS, OKkio alla SALUTE 2023, infografica: https://www.epicentro.iss.it/okkioallasalute/pdf2024/INFOGRAFICA%20OKKIO%202023_2%20maggio%20DEFINITIVA.pdf ; relazione al convegno del 10/5/2024: https://www.epicentro.iss.it/OKKIOALLASALUTE/pdf2024/convegno-2024/Conv.10-Mag%2010.40%20-%20Lo%20stato%20ponderale%20dei%20bambini%20e%20delle%20bambine%20-%20Nardone%20Ciardullo.pdf
- CCNL operai agricoli e florovivaisti, rinnovo 28/5/2026 (sintesi): https://www.pmi.it/economia/lavoro/496024/ccnl-agricoli-florovivaisti-aumenti-minimi-salariali.html
- Ministero del lavoro, Piano triennale 2020-2022: https://lavoro.gov.it/temi-e-priorita/immigrazione/focus-on/tavolo-caporalato/pagine/piano-triennale-2020-2022 ; XVI Rapporto stranieri: https://www.lavoro.gov.it/documenti-e-norme/studi-e-statistiche/sintesi-xvi-rapporto-mdl-stranieri-2026-rev
- Ministero del lavoro e ANCI, insediamenti informali: https://lavoro.gov.it/stampa-e-media/comunicati/pagine/pubblicato-il-rapporto-ministero-lavoro-anci-su-insediamenti-informali
- Carta dedicata a te 2026 (sintesi): https://en.ilsole24ore.com/art/dedicated-card-te-2026-500-euros-24-september-lists-of-beneficiaries-for-the-first-payment-on-1-october-AJhKVfMB
- Fonti secondarie: Osservatorio Placido Rizzotto, citato da Avvenire: https://www.avvenire.it/attualita/non-solo-sud-il-caporalato-e-diffuso-in-tutta-italia-200mila-schiavi_83331 ; QuiFinanza (giugno 2026): https://quifinanza.it/lavoro/sfruttamento-agricoltura-caporalato-giugno-2026/996731/amp/ ; Confesercenti via AGI: https://www.agi.it/economia/news/2024-10-25/confesercenti-in-10-anni-spariti-140mila-negozi-al-dettaglio-28423964/ ; Greenpeace, *Chi si intasca la PAC* (2026): https://www.greenpeace.org/static/planet4-italy-stateless/2026/01/1dca26be-briefing-greenpeace_chi-si-intasca-la-pac_gennaio-2026.pdf
- Cosa funziona: Rogers e altri, *PLOS Medicine* 2023: https://doi.org/10.1371/journal.pmed.1004160 ; USDA, Healthy Incentives Pilot: https://www.fns.usda.gov/snap/healthy-incentives-pilot-final-evaluation-report ; Brasile, legge 11.947/2009: https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2009/lei/l11947.htm ; Spagna, Ley 12/2013 come modificata dalla Ley 16/2021: https://www.boe.es/buscar/act.php?id=BOE-A-2013-7827 ; SAFER: https://www.safer.fr/ ; congruità in edilizia, nota INL: https://ispettorato.gov.it/files/2023/01/DCTUTELA-nota-DURC-di-congruita.pdf
