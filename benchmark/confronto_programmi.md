# GovernAI e i programmi dei partiti: confronto

*Aggiornato all'8 novembre 2026.*

Sono stati confrontati tre gruppi di attori sugli stessi temi e con lo stesso schema:
- **il governo in carica**: cosa ha fatto dal 2022 e cosa contiene la manovra 2027, cioè il disegno di legge A.C. 3174;
- **i partiti di maggioranza**: FdI, Lega, Forza Italia, Noi Moderati;
- **i partiti di opposizione**: PD, M5S, AVS, Azione, Italia Viva, +Europa.

I rapporti dettagliati, con tutte le fonti, sono in `benchmark/programmi/`:
- `fisco_conti.md`;
- `lavoro_welfare.md`;
- `servizi_pubblici.md`;
- `ambiente_territori_europa.md`.

Per ogni rapporto c'è un file `.csv` con le singole misure.

## Come è stato fatto

Quattro ricerche indipendenti hanno coperto ciascuna un gruppo di temi, con tre regole:
1. **Neutralità**: si descrivono le misure, non si giudicano i partiti.
2. **Fonte per ogni misura**: leggi in Normattiva, testo della manovra, dossier parlamentari, UPB, programmi elettorali 2022, proposte di legge e stampa citata con il link.
3. **Stato della misura**: per ciascuna è indicato se è *approvata*, *in discussione* o soltanto *proposta*.

Ogni misura è collegata alla proposta di GovernAI più vicina, con una di queste relazioni:
- **convergente**: stesso obiettivo, stesso strumento;
- **parziale**: stesso obiettivo, strumento diverso, oppure strumento simile con dosi diverse;
- **divergente**: va in senso opposto;
- **assente in GovernAI**: GovernAI non ha una posizione su quel punto.

## I numeri

Le misure censite sono 318.

| | Assente in GovernAI | Convergente | Parziale | Divergente | Da verificare | Totale |
|---|---|---|---|---|---|---|
| Governo (fatto o in manovra) | 33 | 19 | 59 | 30 | 0 | 141 |
| Partiti di maggioranza | 19 | 5 | 22 | 19 | 5 | 70 |
| Partiti di opposizione | 23 | 6 | 55 | 7 | 16 | 107 |
| **Totale** | **75** | **30** | **136** | **56** | **21** | **318** |

**Come leggere la tabella.** I conteggi dipendono da quante misure si sono trovate per ciascun attore, quindi non misurano la "vicinanza" a un partito. Il governo ha molte righe perché ha leggi approvate e una manovra da esaminare. Per alcuni partiti le proposte recenti non sono state trovate: quelle righe sono marcate come lacune della ricerca, non come assenza di posizione.

**Cosa mostra.** GovernAI converge e diverge con tutti gli attori.
- **Con il governo** converge su:
  - il salario minimo legato ai contratti collettivi;
  - la legge sul merito nella PA;
  - la legge sull'intelligenza artificiale;
  - i contratti di lungo periodo per l'energia rinnovabile;
  - il limite alla crescita della spesa pubblica fissato dalle regole UE.
- **Con le opposizioni** converge su:
  - l'aumento delle tasse dovuto all'inflazione;
  - il cashback fiscale;
  - l'IRPEF senza scalini;
  - nessuna spesa in deficit per la difesa.

La gran parte delle relazioni è *parziale*: obiettivi condivisi, strumenti diversi.

## Cosa distingue GovernAI

| Tema | Scelta di GovernAI | Differenza principale |
|---|---|---|
| Conti pubblici | Nessuna spesa in deficit; coperture contate al minimo e certificate; 1,15 mld l'anno riservati alla riduzione del deficit | La manovra 2027 usa la clausola nazionale UE per circa 13 mld in deficit (difesa ed energia) |
| Evasione | Nessun condono né rottamazione; il recupero di evasione non diventa copertura | Il governo ha approvato tregua fiscale e rottamazioni; la manovra 2027 conta l'evasione recuperata come copertura |
| Fisco | Semplificazione (dichiarazione zero), riordino delle spese fiscali con scadenza, nessuna nuova imposta sostitutiva | Maggioranza: flat tax e regimi sostitutivi. Opposizioni: più progressività |
| Lavoro | Salario minimo solo dove serve, sul contratto più rappresentativo | Opposizioni: soglia uguale per tutti (9-10 €). Governo: stesso criterio di GovernAI (DL 62/2026) |
| Povertà | Assegno universale provato prima con un pilota randomizzato | Governo: Assegno di inclusione per categorie. M5S: ritorno a un reddito più ampio |
| Pensioni | Uscita flessibile con ricalcolo contributivo, nessuna nuova "quota" | Quota 103, Quota 41, blocco dell'età proposti da diversi attori |
| Famiglia | Prima nidi esigibili e congedo dei padri, poi i bonus | Prevalenza dei bonus monetari nelle manovre |
| Sanità | Nessun aumento automatico del fondo; regole, personale infermieristico, spesa per i farmaci, risparmi solo se accertati | Governo +2,4 mld nel 2027; opposizioni chiedono il 7,5-8% del PIL |
| Scuola | Il calo della popolazione scolastica libera risorse in parte reinvestite contro la dispersione | La manovra 2027 riduce l'organico senza reinvestire |
| PA | Ogni sostituzione di personale decisa per competenze; automazione certificata | Turn over al 75% per il 2027 |
| Grandi opere | Nessuna opera senza valutazione indipendente dei numeri, Ponte compreso | Il governo procede con il Ponte sullo Stretto |
| Trasporto locale | Fondo vincolato e indicizzato | Il d.lgs. 147/2026 sopprime il Fondo TPL dal 2027 e lo sostituisce con una compartecipazione regionale all'IRPEF; la manovra 2027 ne registra l'effetto |
| Anticorruzione | Trasparenza dei dati degli appalti, prima di nuovi reati o divieti | Opposizioni: nuove fattispecie. Governo: abrogazione dell'abuso d'ufficio |

## Dove GovernAI non ha (ancora) una posizione

Sono lacune dichiarate, non scelte di merito.
- **Istituzioni**: premierato, separazione delle carriere (respinta al referendum di marzo 2026), legge elettorale, autonomia differenziata, salvo l'istruttoria sui LEP.
- **Nucleare**: GovernAI propone uno studio indipendente di costi e tempi, ma non prende posizione.
- **Migrazioni e cittadinanza**.
- **Cultura e beni culturali**: manca un'area dedicata.
- **Abuso d'ufficio e responsabilità erariale**.

Per i temi istituzionali le ricerche suggeriscono il formato già usato per la Difesa: una **scheda di opzioni** con pro e contro, senza raccomandazione, lasciando la scelta alle persone.

## Da correggere nel programma di GovernAI

Il confronto ha fatto emergere quattro punti in cui il programma va aggiornato alla legislazione vigente:
1. **02-C1, salario.** L'art. 2 ripete in parte l'art. 7 del DL 62/2026, già in vigore. Va riscritto come modifica della norma vigente.
2. **02-C3, pensioni.** L'art. 5 (adesione automatica alla previdenza complementare) ripete una norma della L. 199/2025. Si rischia il doppio conteggio di costi e risultati.
3. **04-P3, treni dei pendolari.** È costruita sul Fondo nazionale TPL, soppresso dal 2027 dal d.lgs. 147/2026. Va riformulata: secondo il controllo costituzionale, ricreare un fondo statale vincolato in una materia regionale rischia l'illegittimità (artt. 117 e 119); le strade conformi sono indicizzare la compartecipazione o un pilota con risorse aggiuntive e intesa con le Regioni.
4. **Direttiva UE 2026/1021 sulla corruzione.** Va recepita, e GovernAI non ha ancora una proposta.

## Idee di altri da valutare

Sono le idee più promettenti segnalate dalle ricerche, ognuna con la sua fonte nei rapporti. Spetta al Consiglio dei ministri valutarle con il metodo del programma: costi, coperture, valori, robustezza.

**Fisco**
- Conto unico per compensare crediti e debiti con la PA (centrodestra 2022).
- Accordo preventivo per le piccole imprese (+Europa).
- Tassazione negativa per gli incapienti (Terzo Polo).
- IRPEF continua senza scaglioni (AVS).
- Riforma del catasto ai valori di mercato con invarianza sulla prima casa (PD).
- Contributo temporaneo del settore finanziario, da destinare solo a spese una tantum o alla riserva (manovra 2027, M5S).

**Lavoro e famiglia**
- Sgravi contributivi condizionati al salario del contratto di riferimento (DL 62/2026).
- Congedo paritario di 5 mesi per genitore (A.C. 2228).
- Voucher di cura per i genitori autonomi e conto di risparmio per i nuovi nati (manovra 2027).
- Apprendistato come canale principale d'ingresso dei giovani (+Europa).

**Servizi**
- Documento al paziente con la tariffa della prestazione (manovra 2027).
- Tempi massimi di accesso ai farmaci innovativi (FI).
- Soglia minima del fondo sanitario indicizzata all'inflazione (PD, M5S, in forma ridotta).
- Tempo pieno mirato nelle scuole a rischio di dispersione (Azione).
- Libri di testo digitali a prezzo ridotto (manovra 2027).

**Appalti**
- Costi della manodopera esclusi dal ribasso (PD).
- Limite al subappalto a cascata come indicatore di rischio (FI).

**Energia e territorio**
- Acquirente unico pubblico per le famiglie vulnerabili (PD).
- Comunità energetiche per i redditi bassi (M5S).
- Fondi alle ferrovie erogati in base alla spesa effettiva (manovra 2027).
- Risorse delle opere non confermate dalla valutazione destinate al trasporto pubblico (AVS).
- Poteri sostitutivi sui LEP (manovra 2027).

**Europa e migrazioni**
- Difesa europea finanziata con debito comune UE (PD).
- Permesso di soggiorno per ricerca di lavoro con sponsor, da sperimentare con valutazione (PDL "Ero straniero").

## Limiti

- **Programmi elettorali 2022:** per alcuni partiti sono stati letti tramite sintesi di fact-checking (Pagella Politica, AGI) e non sui documenti depositati al Ministero dell'Interno.
- **Proposte recenti non trovate:** per alcuni partiti e temi le proposte 2025-2026 non sono state reperite (21 righe "da verificare"), soprattutto su cultura, acqua e trasporto locale.
- **Manovra 2027:** il Parlamento l'ha approvata il 29 dicembre 2026. Questo confronto usa il testo di ottobre e non è ancora stato ricontrollato su quello approvato. Le stime distributive dell'UPB e i dossier parlamentari non erano ancora disponibili. Alcune cifre vengono dalla relazione illustrativa del disegno di legge, altre da stampa specializzata.
- **Aggiornamento:** questo confronto si aggiorna con la stessa procedura quando cambia la manovra o arrivano nuovi programmi.
