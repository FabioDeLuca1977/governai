# Lezioni apprese — aggiornate al 11/12/2026

*Parte generata da `apprendimento/valuta.py`. Il livello AI aggiunge sotto le sue interpretazioni.*

- KPI seguiti: 193 (46 in osservazione, 147 da misurare a mano)
- Misure adottate valutate: 0 KPI — raggiunti 0, in linea 0, in ritardo 0, peggiorati 0

**Indicatori che si allontanano dall'obiettivo anche senza intervento** (priorità da rivalutare):
- 01-P13 «Spesa in R&S delle imprese, % PIL»: 0.76 % PIL (2025) contro base 0.8
- 05-C3 «Spesa totale in R&S, % PIL»: 1.37 % PIL (2025) contro base 1.41

## Interpretazioni del livello AI

### 2026-11-09

- **Il segnale non sta nei documenti di oggi.** I documenti nuovi (due delibere della Corte dei conti su piccoli Comuni umbri e il DL 200/2026 sull'ANAC) non hanno rilievo per i dati del programma. I filtri della sentinella sulla Corte dei conti segnalano anche le pronunce sui singoli enti locali: conviene distinguerle dalle relazioni di finanza pubblica, per non sprecare le revisioni.
- **Stagflazione leggera.** Inflazione al 5,6%, PIL fermo, spread e rendimenti in salita, debito in aumento: le misure a costo zero o regolatorie (02-C1 ZERO, 03-P2 ZERO) guadagnano valore relativo, perché proteggono i redditi reali senza consumare coperture.
- **R&S in arretramento** (05-C3: 1,37% del PIL contro una base di 1,41) senza intervento: è un segnale da tenere presente quando il Consiglio esamina le proposte su ricerca e innovazione.

### 2026-11-16

- **Settimana senza documenti nuovi, programma molto cambiato.** Quindici misure hanno cambiato variante rispetto al bollettino precedente. La causa sono le coperture nuove, non i dati macro. Conviene che il bollettino distingua le due cause, per non attribuire al momento economico gli effetti del menu.
- **Le allerte persistono da almeno una settimana** (inflazione, spread, debito, fiducia). Un'allerta che dura più settimane andrebbe trattata come uno stato e non come un evento. Il riesame della seduta sui conti, aperto il 12/11, è il luogo giusto per farlo.
- **Coda del Consiglio ferma dall'8/11.** L'attività quotidiana non tiene le sedute: le quattro domande in `governo/richieste/` aspettano una sessione dedicata.

### 2026-11-23

- **Falsi documenti nuovi.** La sentinella ha segnalato come "documento nuovo" la pagina delle statistiche di EUR-Lex, che cambia a ogni pubblicazione ma non è un atto. Conviene escludere dalle pagine osservate quelle di sola statistica, come già suggerito per le pronunce della Corte dei conti sui singoli enti.
- **Gli obblighi UE senza proposta.** La direttiva 2024/869 (piombo e diisocianati) ha il termine scaduto, la messa in mora e zero misure italiane, ma nessuna proposta del programma la collega. Le scadenze critiche senza proposta andrebbero mostrate a parte nel bollettino: sono le più facili da trasformare in misure a basso costo.
- **Errore del modulo europa.** Un testo mancante blocca l'esame degli atti UE del giorno. Un file assente dovrebbe saltare il singolo atto, non fermare il modulo.
- **Coda del Consiglio ancora ferma.** Terza settimana con le stesse quattro domande in attesa: l'attività quotidiana non basta a smaltirla.

### 2026-11-30

- **Un mese di allerte uguali.** Le cinque allerte sono le stesse dal 9/11 e i valori mensili non si sono mossi: il bollettino ripete ogni giorno la stessa notizia. Conviene che mostri da quanti giorni dura ogni allerta e segnali solo l'ingresso, l'uscita e i peggioramenti.
- **Le serie archiviate non sono un segnale.** 48 serie cambiate in un giorno vengono dagli script di ricerca nuovi (giustizia, Comuni, appalti, opere), non dalle fonti. Come per i cambi di variante notati il 16/11, il bollettino dovrebbe separare ciò che cambia alla fonte da ciò che cambia perché il progetto ha aggiunto dati.
- **Errori che si ripetono.** L'errore del modulo europa è alla seconda settimana e si aggiunge lo script 07c fermo per un modulo mancante (`pymupdf`) nell'ambiente automatico. Un errore che dura più di tre giorni andrebbe portato in cima al bollettino, non lasciato nel registro tecnico.
- **Coda del Consiglio: quarta settimana.** Le stesse quattro domande e un riesame, con due sedute che la verifica indica da riesaminare. Le previsioni registrate (95, di cui 10 verificate) invecchiano senza sedute nuove.

### 2026-12-07

- **Un'allerta nuova in un mese fermo.** La disoccupazione giovanile sopra il 20% è il primo ingresso dal 9/11: conferma che il bollettino dovrebbe mettere in evidenza ingressi e uscite, e mostrare le altre allerte come stato con la loro durata.
- **Quando l'errore cambia causa.** Lo script 07c è ancora fermo, ma non più per il modulo mancante: ora la fonte restituisce una risposta che non è JSON. Un errore che cambia messaggio sembra nuovo ogni volta; contare i giorni di fermo per script, non per messaggio, lo renderebbe visibile.
- **Scadenze UE appena passate.** La direttiva 2024/1260 (confisca) è scaduta il 23/11 senza misure notificate, ed è collegata a proposte del programma (07-C2, 07-C4). Il momento utile per segnalarla al Consiglio è prima del termine: servirebbe un avviso a 90 giorni per le direttive collegate a proposte.
- **La coda del Consiglio si muove.** La prima seduta a richiesta tenuta dall'attività quotidiana riduce la coda da quattro a tre voci (due domande e un riesame). A una al giorno si esaurisce in settimana, salvo riesami nuovi: le due sedute «da riesaminare» ne produrranno.
- **Verifica delle notizie senza candidate.** Le verifiche recenti degli altri riguardano quasi solo immagini e video generati: nessuna tocca decisioni pubbliche, conti o leggi. La coda delle fonti esterne andrebbe filtrata per tema, per non rileggere ogni giorno voci non candidabili.
