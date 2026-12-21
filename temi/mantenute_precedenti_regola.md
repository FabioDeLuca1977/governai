# Promesse mantenute dei governi precedenti: la regola

*Scritta il 21 dicembre 2026, prima di scegliere le promesse e prima di raccogliere i dati sui risultati.*

Questa regola estende `temi/mantenute_regola.md` ai due governi che hanno preceduto quello in carica: il governo Conte II
(5 settembre 2019 - 13 febbraio 2021) e il governo Draghi (13 febbraio 2021 - 22 ottobre 2022). Vale tutto quello che dice quella
regola, salvo quello che è scritto qui sotto.

**Trasparenza.** Chi scrive questa regola conosce già molti fatti di quegli anni: per esempio, che il governo Conte II ha affrontato
la pandemia e che il governo Draghi ha preparato il PNRR. Per questo le promesse si prendono con una regola fissa, nell'ordine del
testo, e per ognuna la prova si scrive prima di cercare le leggi.

## 1. Da quale testo si prendono le promesse
- Questi due governi non avevano un programma comune depositato per le elezioni: sono nati in Parlamento, con maggioranze diverse
  da quelle che si erano presentate agli elettori nel 2018.
- Gli impegni presi davanti a tutti sono nelle **dichiarazioni programmatiche**: il discorso con cui il Presidente del Consiglio chiede
  la fiducia alle Camere. È l'atto ufficiale più vicino a un programma.
- Si usa il resoconto stenografico ufficiale della Camera dei deputati:
  - governo Conte II: seduta 222 del 9 settembre 2019, solo le parole del Presidente del Consiglio prima del dibattito;
  - governo Draghi: seduta 458 del 17 febbraio 2021, testo delle dichiarazioni lette la mattina al Senato e consegnato alla Camera.
- I testi si scaricano con `dati/script/16_discorsi_fiducia.py`, che ne registra l'impronta.
- Non valgono il programma in 29 punti dei partiti della maggioranza del 2019, le interviste, le repliche dopo il dibattito.

**Attenzione al confronto.** Per il governo in carica le promesse vengono dal programma elettorale, qui da un discorso. Un discorso è
più corto e più generico: è più facile che un tema resti senza promessa. Il confronto tra governi va letto con questo limite.

## 2. Quale promessa per ogni tema
- Gli stessi dieci temi e le stesse tre prove di `temi/promesse_regola.md`, sezione 3: si prende la **prima** promessa del testo sul
  tema che è concreta, si può controllare e richiede una legge dello Stato o un atto del governo nazionale.
- In un discorso gli impegni sono spesso scritti come «occorre», «dobbiamo», «intendiamo». Contano se dicono che cosa si farà
  (per esempio «introdurre il salario minimo»), non se indicano solo un obiettivo («sostenere i giovani»).
- Per il governo Draghi conta anche un atto del governo nazionale che non è una legge, come un piano nazionale o un decreto
  del Presidente del Consiglio, perché il discorso parla molto di piani e di riforme legate al PNRR. Vale anche per il governo Conte II.
- Le promesse le scelgono due assistenti AI separati, con il solo testo e questa regola. Dove non concordano vale la promessa che
  nel testo viene prima, e l'altra resta indicata. Se nessuna promessa supera le prove, la casella resta vuota.

## 3. Quando si guarda il risultato
- Il governo è finito: l'esito si giudica **al suo ultimo giorno** (13 febbraio 2021 per il governo Conte II, 22 ottobre 2022 per il
  governo Draghi). Non si scrive «finora».
- Quello che è successo dopo, con i governi seguenti, si scrive a parte («dopo») e non cambia l'esito.
- Se una misura era già prevista prima dell'inizio del governo, la pagina lo scrive, come per il governo in carica.
- Il contesto si scrive accanto all'esito e non lo cambia: per il governo Conte II la pandemia, iniziata sei mesi dopo il giuramento;
  per il governo Draghi la fine anticipata, con le dimissioni di luglio 2022.

## 4. Gli esiti e chi controlla
- Gli stessi esiti di `temi/mantenute_regola.md`, sezione 3: Fatta, Fatta in parte, Avviata, Fermata, Non fatta, Non si può dire.
- Per ogni promessa la prova («Fatta vuol dire...») si scrive dopo la scelta e prima di cercare leggi e dati, nella sezione 5 qui sotto.
- Due assistenti AI separati danno l'esito senza vedere il lavoro dell'altro. Se non concordano: «Non si può dire», con tutte e due
  le letture. Poi si controllano gli atti citati.
- Come per il governo in carica: nessuna percentuale, nessun punteggio, nessuna classifica tra governi.

## 5. La prova per ogni promessa
*Scritta il 21 dicembre 2026, dopo la scelta (`temi/mantenute_precedenti_scelte.yaml`) e prima di cercare leggi e dati.*

Regole comuni: un disegno di legge approvato da una sola Camera, o una legge costituzionale non ancora approvata in tutti i voti,
non è un atto in vigore: l'esito è «non fatta», e la pagina scrive fin dove si è arrivati. Quello che la promessa dice sul modo
(«senza sconti», «a totale vantaggio») si racconta, ma non decide l'esito.

**Governo Conte II** (esito al 13 febbraio 2021)

| Promessa | Parti | «Fatta» vuol dire |
|---|---|---|
| **Lavoro e salari.** «individuare una retribuzione giusta, il cosiddetto salario minimo» | unica | Legge in vigore che fissa una paga minima, con un importo o con un rinvio obbligatorio ai contratti |
| **Tasse.** «ridurre le tasse sul lavoro, il cosiddetto cuneo fiscale» | unica | Taglio in vigore per la maggior parte dei dipendenti. Solo per alcuni: in parte |
| **Sanità.** «un piano di assunzioni straordinarie di medici e infermieri» | unica | Norma nazionale che permette e finanzia assunzioni straordinarie di medici e infermieri, con persone davvero assunte. Solo contratti a tempo, o una sola delle due categorie: in parte |
| **Scuola e università.** «contrastare il precariato, attraverso lo strumento di concorsi ordinari e straordinari» | a) concorso straordinario; b) concorsi ordinari | Concorsi banditi e conclusi, con insegnanti assunti a tempo indeterminato. Solo banditi: avviata |
| **Giustizia e sicurezza.** «una riforma del metodo di elezione dei membri del Consiglio superiore della magistratura» | unica | Legge in vigore che cambia il modo di eleggere il CSM |
| **Energia e ambiente.** «introdurre una normativa che non consenta più il rilascio di nuove concessioni di trivellazione per estrazione di idrocarburi» | unica | Norma in vigore che vieta in modo stabile nuove concessioni. A tempo o solo in alcune zone: in parte |
| **Famiglia e natalità.** «azzerare totalmente le rette per la frequenza di asili nido e micro nidi» | unica | Nessuna retta per tutte le famiglie. Solo per alcune, o retta solo ridotta: in parte |
| **Casa, trasporti e grandi opere.** «porterà a completamento il procedimento» sulle concessioni autostradali dopo il crollo del Ponte Morandi | unica | Procedimento chiuso con un atto finale firmato: revoca, oppure nuovo accordo che cambia la concessione. Solo trattative o un accordo di massima: avviata |
| **Immigrazione e cittadinanza.** «Rivedremo la disciplina in materia di sicurezza alla luce delle osservazioni formulate dal Presidente della Repubblica» | unica | Norma in vigore che cambia i decreti sicurezza del 2018 e del 2019 nei punti indicati dal Presidente della Repubblica |
| **Istituzioni e riforme della Costituzione.** «la protezione dell'ambiente, delle biodiversità [...] tra i principi fondamentali» della Costituzione | unica | Legge costituzionale in vigore |

**Governo Draghi** (esito al 22 ottobre 2022). Quattro temi senza promessa: Scuola e università, Famiglia e natalità,
Casa, trasporti e grandi opere, Immigrazione e cittadinanza.

| Promessa | Parti | «Fatta» vuol dire |
|---|---|---|
| **Lavoro e salari.** «migliorare gli strumenti esistenti, come l'assegno di riallocazione, rafforzando le politiche di formazione dei lavoratori occupati e disoccupati» | a) assegno di ricollocazione; b) formazione | a) Norma in vigore che cambia l'assegno o lo sostituisce con uno strumento nuovo; b) programma nazionale di formazione per occupati e disoccupati, finanziato e in uso |
| **Tasse.** «va studiata una revisione profonda dell'Irpef [...] riducendo gradualmente il carico fiscale e preservando la progressività» | unica | Nuove aliquote o scaglioni Irpef in vigore, con meno tasse. Solo una legge delega: avviata |
| **Sanità.** Vaccinazioni contro il Covid «possibili in tutte le strutture disponibili, pubbliche e private» | unica | Atto nazionale che permette i vaccini anche fuori dai centri dedicati (farmacie, medici di famiglia, aziende), usato davvero |
| **Giustizia e sicurezza.** Giustizia civile più efficiente: riforma dell'insolvenza e «norme procedurali più semplici» | a) crisi d'impresa e insolvenza; b) processo civile | a) Codice della crisi d'impresa in vigore; b) legge che semplifica il processo civile in vigore. Solo la legge delega: avviata |
| **Energia e ambiente.** «rafforzeremo la dimensione strategica del Programma [PNRR] [...] produzione di energia da fonti rinnovabili» | unica | Piano approvato con obiettivi sulle rinnovabili più forti rispetto alla bozza di gennaio 2021. Qui il dato decide: soldi e obiettivi nelle due versioni |
| **Istituzioni e riforme della Costituzione.** «Agli uffici verrà chiesto di predisporre un piano di smaltimento dell'arretrato e comunicarlo ai cittadini» | unica | Atto nazionale che chiede agli uffici pubblici un piano per l'arretrato, con piani davvero pubblicati. Solo l'atto: avviata |
