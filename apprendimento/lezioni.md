# Lezioni apprese — aggiornate al 28/12/2026

*Parte generata da `apprendimento/valuta.py`. Il livello AI aggiunge sotto le sue interpretazioni.*

- KPI seguiti: 193 (46 in osservazione, 147 da misurare a mano)
- Misure adottate valutate: 0 KPI — raggiunti 0, in linea 0, in ritardo 0, peggiorati 0

**Indicatori che si allontanano dall'obiettivo anche senza intervento** (priorità da rivalutare):
- 01-P13 «Spesa in R&S delle imprese, % PIL»: 0.76 % PIL (2025) contro base 0.8
- 05-C3 «Spesa totale in R&S, % PIL»: 1.37 % PIL (2025) contro base 1.41
- 09-C5 «16-74enni con competenze digitali almeno di base»: 51.12 % (2026) contro base 54.27
- 08-P5 «Quota APS spesa per rifugiati in Italia»: 18.88 % APS netto (2025) contro base 18.5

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

### 2026-12-14

- **Un'allerta che rientra non è un livello che rientra.** Lo spread è uscito dalle allerte perché è sceso sul mese, ma resta a 120,4 punti base, 40 sopra un anno fa. Esperti, ministri e capo di governo hanno letto tutti il dato allo stesso modo e non hanno aperto spazio di spesa. Il bollettino dovrebbe dire perché un'allerta esce: per la variazione o per il livello.
- **Il controllo indipendente serve anche quando concorda.** Sull'inflazione la direzione coincide, ma le imprese si aspettano il 2,6% contro il 5,6% misurato. Un divario così largo tra attese e dato va guardato alla fonte, anche se la regola confronta solo la direzione.
- **Una fonte indipendente che non copre la misura non è un controllo.** Il report INPS arriva con cinque mesi di ritardo e non ha tavole per età: per la disoccupazione giovanile l'esito sarà sempre «non disponibile». Serve un'altra fonte, o va dichiarato che il controllo non esiste.
- **La nota del lunedì si perde.** Il bollettino del giorno viene rigenerato dopo l'attività quotidiana e la sezione 6 torna al segnaposto: la nota del 7 dicembre non è più nel file. La nota andrebbe conservata in un file a parte e reinserita a ogni rigenerazione.
- **Mandati aperti, schede vecchie.** L'opposizione conta 95 mandati aperti e nessuno chiuso, con schede pubbliche ancora nel testo censurato. I riesami confermano l'impianto ma non fanno avanzare le consegne: la regola nuova (un mandato nuovo solo chiudendone uno) va verificata tra un mese.
- **Rassegna Atreju chiusa.** Nell'ultimo giorno non c'erano repliche fattuali delle opposizioni: le due bozze sono entrambe su frasi della maggioranza. Il pari trattamento va misurato sull'insieme dei dieci giorni.

### 2026-12-21

- **Un controllo indipendente uscito prima del dato è una previsione.** Il Bollettino della Banca d'Italia sul 3° trimestre è del 16 ottobre, due settimane prima della stima Istat: concorda, ma non è un riscontro. Il campo `periodo` dovrebbe dire sempre se la fonte è uscita prima o dopo il dato che controlla.
- **Due indicatori, una sola fonte.** Spread e rendimento dei BTP si controllano sulla stessa asta del Tesoro, che dà un rendimento assoluto: per lo spread è un controllo debole. Servirebbe anche l'asta tedesca dello stesso mese, oppure dichiararlo.
- **Vicino a zero la direzione non dice nulla.** Produzione industriale +0,2 sul mese, consumi elettrici -0,2: segni opposti, ma entrambi «stabili». Serve una soglia sotto la quale l'esito è «stabile», altrimenti il rumore produce divergenze finte.
- **Il motore e il Consiglio tirano in direzioni diverse.** Con le allerte il motore indica varianti più alte; il Consiglio le ha tenute ferme, con 20 deroghe dichiarate su 30 adozioni. Quando la deroga diventa la regola, va rivista la regola: o le allerte non alzano le varianti senza una copertura certificata, o il Consiglio spiega una volta sola perché non le segue.
- **Le scadenze di calendario contano più delle allerte.** I pareri e le posizioni di oggi convergono su tre norme che scadono il 31 dicembre, non sugli indicatori. Il bollettino non ha una sezione per le scadenze di legge dei mandati.
- **Il bollettino del lunedì manca per la seconda volta.** Anche oggi la nota va sul bollettino del venerdì, e sarà cancellata alla prossima rigenerazione, come segnalato il 14/12.
- **Coda delle notizie ferma sulle approvazioni.** 23 bozze in attesa e nessuna candidata utile: le sei riverifiche hanno già una bozza, quindi il lavoro del giorno è zero finché una persona non decide.

### 2026-12-28

- **Un riesame per una riga di configurazione.** Il riesame di oggi è scattato perché le regole risultano cambiate, ma il cambio è un solo parametro (lo scarico quotidiano delle gare ferroviarie). Sette esperti su sette hanno confermato il parere di sei giorni fa. La verifica delle sedute dovrebbe distinguere le regole che toccano le decisioni da quelle che toccano solo gli scarichi.
- **I riesami si rincorrono.** In coda ci sono quattro riesami di riesami, e ogni seduta chiusa ne genera un altro entro pochi giorni. A una seduta al giorno la coda non scende. Servirebbe un intervallo minimo tra due riesami della stessa seduta, salvo allerte nuove.
- **Stabile in euro, migliore in rapporto al PIL.** Il fabbisogno di cassa 2025 è fermo in euro mentre il deficit migliora di 0,3 punti di PIL. Quando l'indicatore è un rapporto e la fonte indipendente è in euro, la direzione va confrontata dopo aver diviso per il PIL, oppure l'esito «diverge» nasce dal denominatore.
- **Fonti indipendenti che non si lasciano leggere.** I PDF dell'UPB e del Ministero della Salute rifiutano lo scarico automatico: due controlli su quattro poggiano su una pagina di sintesi. Il campo `fonte` dovrebbe dire se è il documento o una sintesi.
- **La manovra vista solo dalla stampa.** Quasi tutti i pareri di oggi segnano «da verificare» sulla legge di bilancio 2027, perché l'archivio della Gazzetta si ferma al 24 dicembre. A fine anno conviene osservare anche gli atti del Senato, non solo la Gazzetta.
- **Un errore di console non è un errore di fonte.** Lo script 03f si ferma su un simbolo che la console di Windows non codifica: la fonte risponde. Nel bollettino i due casi andrebbero separati.
- **Il bollettino del lunedì c'è.** Per la prima volta in tre settimane la nota va sul bollettino del giorno giusto; resta da vedere se sopravvive alla prossima rigenerazione.
