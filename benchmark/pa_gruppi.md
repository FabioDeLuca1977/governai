# Una PA più equa: chi sei conta (stranieri, disabilità, anziani, bassa istruzione, donne, giovani, senza dimora, detenuti)

*Nota di ricerca GovernAI, area 09 (Pubblica amministrazione), 4 dicembre 2026. Bozza scritta da un agente AI, non rivista da una persona. Script: `dati/script/09j_pa_gruppi.py` (da `dati/script`: `PYTHONIOENCODING=utf-8 python 09j_pa_gruppi.py`). Serie: `dati/serie/09j_*.csv` (9 file), registro `_registro_09j.csv`. PDF grezzi in `dati/raw/09j_*`.*
*Etichette: **[Fatto]** = numero letto da una fonte; **[Stima]** = calcolo GovernAI con ipotesi dichiarate; **[Valutazione]** = giudizio.*

**Fonti lette.**
- **Eurostat:** `isoc_ciegi_ac` (uso dei servizi pubblici online per età, istruzione, nascita e cittadinanza, 2025), `isoc_sk_dskl_i21` (competenze digitali, 2025), `lfsa_egan2` (occupati nella PA per età, 2025).
- **EIGE:** `wmid_natadmin` (donne ai vertici dei ministeri).
- **ISTAT:** *Cittadini non comunitari 2025* (22/10/2026); *Cittadini e ICT 2025* (22/4/2026); *Le persone senza dimora* (16/11/2026); *Censimento 2021*.
- **UNAR:** Relazioni al Parlamento 2023 e 2024.
- **INPS-CIV:** Rendiconto sociale 2024 e Relazione di verifica 2025.
- **Funzione pubblica:** Relazione sui concorsi unici 2025 (Doc. CCXLVIII n. 1).
- **Leggi e sentenze:** d.lgs. 83/2026 su Normattiva; Corte costituzionale, sentenze 186/2020 e 63/2026.
- **Notizie AgID sull'accessibilità:** lette da estratti, perché il sito rifiuta lo scarico automatico.
- **Altri Paesi:** OCSE PIAAC 2023; Défenseur des droits (Francia, luglio 2026); governo portoghese (AIMA).
- **Fonti secondarie, segnate come tali:** FPA, *Lavoro pubblico 2025* (su Conto annuale RGS), Agenda Digitale, AccessiWay, fio.PSD, CGIL, stampa.

**Non ripete:**
- 09-C2 (once-only e indennizzo);
- 09-C6, 09-C8 e 09-C11 (valutazione, ricambio, chiusura del doppio canale);
- 02-C5 (progetto di vita e unità di valutazione per la disabilità);
- 02-C7 (Housing First);
- 02-C13 (titoli esteri in 90 giorni, dati sul decreto flussi, test di discriminazione nelle assunzioni);
- 07-C3 (asilo in 6 mesi, Osservatorio sui flussi);
- 07-C8 (giustizia e carcere);
- `23_equita_e_linguaggio.md`, regola R4 (dati disaggregati) e guida al linguaggio chiaro, che qui si applica agli atti e non solo ai testi del programma.

## In breve

1. **Lo Stato digitale lascia indietro le stesse persone, e più che nel resto d'Europa.**
   - Nel 2025 ha usato online un servizio pubblico il **24,0%** di chi ha al più la licenza media, contro il **67,8%** dei laureati (UE: 36,2% e 77,1%).
   - Lo ha usato il **13,2%** delle persone di 75-89 anni, contro il 23,9% nella UE. Tra le donne di 75-89 anni la quota scende all'**8,8%**.
   - Lo ha usato il **28,3%** degli stranieri extra UE, contro il 45,0% degli italiani. [Fatto, Eurostat `isoc_ciegi_ac`]
   - Usa SPID o CIE il **24,7%** degli adulti con la licenza media, contro il 77,0% dei laureati. [Fatto, ISTAT]
2. **Anche i giovani italiani usano poco i servizi pubblici online.**
   - Ha usato online un servizio pubblico solo il **31,4%** dei 16-24enni, contro il 52,8% nella UE.
   - Ha prenotato online un appuntamento il **21,1%**, contro il 36,6%. [Fatto]
   - [Valutazione] Una spiegazione probabile: molti vivono con i genitori, che sbrigano le pratiche al loro posto. Non è un problema di competenze: il 68,5% dei giovani ha competenze digitali di base.
3. **Gli stranieri passano per gli sportelli più carichi, e nessuno ne misura i tempi.**
   - Nel 2025 i permessi validi erano **4,03 milioni**, il 53,4% con una scadenza. I nuovi permessi rilasciati sono stati **426.956** (+47%). [Fatto, ISTAT]
   - [Stima] Le Questure gestiscono circa **1,9 milioni di pratiche l'anno** tra nuovi permessi e rinnovi.
   - Dal 22/5/2026 il termine di legge per rilasciare o rinnovare un permesso è passato da 60 a **90 giorni**. Per il permesso unico di lavoro vale un termine speciale di **30 giorni** (d.lgs. 83/2026). [Fatto]
   - Nessuno pubblica i tempi reali. Le associazioni segnalano appuntamenti fissati fino a **due anni** dopo, a Firenze. [Fatto, fonte secondaria]
   - Per la cittadinanza la legge fissa un termine di 24-36 mesi. Il Ministero dell'interno non pubblica le domande pendenti. Le cause in tribunale sulla cittadinanza sarebbero passate da 23.654 a **61.628** tra il 2022 e il 2024 (dato riferito da una parte alla Corte costituzionale, non accertato dalla Corte). [Fatto, fonte secondaria]
4. **Per l'invalidità civile si aspetta in media 140 giorni, e il tempo cambia molto da regione a regione.**
   - Dalla domanda alla visita passano in media **140 giorni** (2024). Di questi, 125 sono di fase sanitaria e 15 di fase INPS (2025).
   - Tra la regione più rapida e la più lenta si va da **40 a 260 giorni**. [Fatto, INPS-CIV]
   - La nuova «valutazione di base» del d.lgs. 62/2024 è in prova in 60 province. Dal **1/1/2027** si applica ovunque. [Fatto]
5. **L'accessibilità dei siti pubblici è dichiarata, non verificata.**
   - Nel 2023 solo il **35,7%** dei siti istituzionali aveva una dichiarazione di accessibilità.
   - Tra chi l'aveva, si dichiarava «parzialmente conforme» il **56%** nel 2023 e il **62,2%** nel 2025 (fonte secondaria).
   - Sono dichiarazioni fatte dagli stessi enti, che non dimostrano la conformità. [Fatto, AgID]
   - Nell'unico studio indipendente sui Comuni, **nessun sito** è risultato pienamente accessibile. [Fatto, studio di un'azienda]
6. **Il linguaggio degli atti è scritto per una minoranza.**
   - Il **35%** degli adulti è al livello 1 o sotto nella comprensione dei testi (OCSE 26%). Nel 2012 era il 28%. [Fatto, PIAAC 2023]
   - Nessuno misura la leggibilità di moduli e lettere della PA.
   - Dove è stato misurato, all'estero, un avviso semplificato porta dal **17% al 23-31%** le persone che chiedono un aiuto a cui hanno diritto (USA, credito d'imposta EITC). [Fatto]
7. **Le donne sono il 60% della PA ma comandano meno.**
   - Nel 2023 era dirigente il **4,9%** delle donne che lavorano nella PA, contro il **7,4%** degli uomini. [Fatto, FPA su Conto annuale]
   - Ai vertici dei ministeri (livello 1) le donne sono il **31,8%**, contro il 44,2% nella UE. In Francia erano il 21,9% nel 2012 e sono il 39,7% nel 2026, con una quota obbligatoria sulle nomine. [Fatto, EIGE]
8. **La PA è vecchia e i giovani entrano tardi.**
   - Nella PA in senso stretto (sezione NACE O) ha meno di 40 anni il **19,8%** degli occupati, contro il 32,9% nella UE. Ha 55-64 anni il **32,8%**, contro il 23,3%. [Stima su Eurostat `lfsa_egan2`]
   - Nessuno pubblica l'età dei vincitori di concorso, la durata misurata dei concorsi e le rinunce. [Fatto]
   - Ai margini, il **28,1%** delle persone senza dimora non ha la residenza e il **25,9%** non ha né tessera sanitaria né codice STP/ENI. [Fatto, ISTAT 2026]

---

## 1. Persone straniere: Questure, cittadinanza, residenza

- **[Fatto] Quante pratiche** (ISTAT, *Cittadini non comunitari 2025*; `09j_cifre_trascritte.csv`).
  - Permessi validi al 31/12/2025: **4.030.016** (+5,8%), il 46,6% di lungo periodo.
  - Nuovi rilasci: **426.956**, di cui 168.733 per famiglia, 135.831 per asilo e protezione e circa 59.000 per lavoro.
  - I permessi ai profughi ucraini sono scesi da 160.600 a **64.306**. L'ISTAT lo spiega con permessi scaduti e non rinnovati, dopo che è finito il rinnovo automatico.
- **[Stima] Il carico delle Questure.** Circa 2,15 milioni di permessi hanno una scadenza. Con una durata media di 1,5 anni (ipotesi GovernAI) fanno circa **1,43 milioni di rinnovi l'anno**. Con i nuovi rilasci si arriva a circa **1,86 milioni di pratiche** (`09j_stime_gruppi.csv`). Non contiamo aggiornamenti, duplicati e conversioni.
- **[Fatto] Termini di legge.** Il d.lgs. 16 aprile 2026, n. 83 recepisce la direttiva UE 2024/1233 sul permesso unico.
  - Porta da 60 a **90 giorni** il termine per rilascio, rinnovo e conversione (art. 5, commi 4, 9 e 9-bis del Testo unico immigrazione).
  - Fissa **30 giorni** per il permesso unico di lavoro, dal completamento della domanda.
  - Si applica dal 22/5/2026 (Normattiva). Il sito della Polizia di Stato dice ancora che il permesso arriva «in media in 60 giorni»: è una frase, non una misura.
- **[Fatto] Tempi reali: nessun dato.** Non esiste una statistica pubblica su tempi, code, prenotazioni o arretrati per Questura. PrenotaFacile è stato attivato Questura per Questura, senza dati d'uso. Ci sono solo testimonianze:
  - appuntamenti fissati oltre due anni dopo a Firenze (lettera ASGI e associazioni, 2024);
  - rinnovi fino a 18 mesi a Bergamo e Brescia (stampa).
- **[Fatto] Cittadinanza.**
  - Acquisizioni: **217.448** nel 2024 (record) e **196.955** nel 2025.
  - Termine del procedimento: 24 mesi, prorogabili a 36 (l. 91/1992, art. 9-ter, come modificato dal d.l. 130/2020).
  - Non sono pubblicati né le domande pendenti né i tempi medi.
  - Il d.l. 36/2025 ha ristretto la cittadinanza per discendenza. La Corte costituzionale l'ha ritenuto legittimo (sentenza 63/2026).
  - Il referendum del giugno 2025, che portava da 10 a 5 anni la residenza richiesta, non ha raggiunto il quorum: affluenza circa 30% (stampa su dati Eligendo).
- **[Fatto] Residenza.** La Corte costituzionale ha cancellato il divieto di iscrizione anagrafica per i richiedenti asilo (sentenza 186/2020). Non esiste un dato su quante iscrizioni vengono rifiutate o ritardate.
- **[Fatto] Digitale.** Tra gli stranieri extra UE ha usato online un servizio pubblico il **28,3%**, contro il 45,0% degli italiani (UE 45,7% contro 58,4%). Chiede online prestazioni il 20,1%, come gli italiani (21,8%). Il divario sta nei documenti e nelle prenotazioni, cioè proprio nei servizi di Questure e anagrafi. [Valutazione]
- **[Fatto] Discriminazione segnalata** (UNAR, *Relazione 2024*):
  - 641 casi diretti trattati, il 70,5% per origine etnica o colore della pelle;
  - **63 casi (9,8%)** riguardano «Enti pubblici e PA», quinto ambito dopo lavoro, vita pubblica, credito e casa (8,6% nel 2023).
  - [Valutazione] Le segnalazioni misurano chi denuncia, non quanto succede.
  - In Italia nessun test sul campo ha misurato se uffici e anagrafi rispondono in modo diverso a nomi stranieri. Negli Stati Uniti un test con circa 19.000 email agli uffici locali ha trovato circa 4 punti di risposte in meno per i nomi afroamericani (Giulietti, Tonin, Vlassopoulos, 2019).

## 2. Persone con disabilità: accertamento e accessibilità

- **[Fatto] Invalidità civile** (INPS-CIV).
  - Tempo medio dalla domanda alla visita: 144 giorni nel 2023, **140** nel 2024.
  - Nel 2025 la fase sanitaria, soprattutto nelle ASL, dura 125 giorni; la fase INPS 15 giorni. Tra le regioni si va da **40 a 260 giorni**.
  - [Stima] Chi abita nella regione più lenta aspetta circa **7 mesi in più** di chi abita nella più rapida, per lo stesso diritto.
  - Le prestazioni di invalidità civile in pagamento sono 2,96 milioni (2024). Il numero di domande all'anno non è pubblicato.
- **[Fatto] Riforma del d.lgs. 62/2024.** La valutazione di base passa all'INPS.
  - Sperimentazione in 9 province dal 1/1/2025, in 20 dal 30/9/2025 e in 60 dal 1/3/2026. Su tutto il territorio dal **1/1/2027**.
  - Non ci sono dati ufficiali sui tempi della sperimentazione.
  - Secondo la CGIL le domande sono calate del 13,1% nelle province pilota (fonte sindacale). Il CIV INPS segnala due rischi: mancano medici e i patronati hanno meno spazio.
  - [Valutazione] Il calo può voler dire meno domande inutili, oppure persone scoraggiate. Senza dati per provincia non si può distinguere.
- **[Fatto] Accessibilità digitale** (AgID, notizie 2023-2025, lette da estratti).
  - Dichiarazioni di accessibilità online: 65.681 a fine 2024. Nel quarto trimestre 2024 AgID ha controllato in automatico 29.409 siti.
  - Nel 2023 il 35,7% dei siti istituzionali aveva una dichiarazione. Il 43% si dichiarava conforme e il 56% parzialmente conforme; nel 2025 i parzialmente conformi erano il 62,2% (Agenda Digitale).
  - Lo studio AccessiWay 2024 sui Comuni (fonte privata) trova che il **68%** si dichiara conforme senza esserlo.
  - Dal 2026 AgID ha un nuovo regolamento di vigilanza (maggio 2026) e una piattaforma per le segnalazioni (marzo 2026). Non risultano sanzioni pubblicate.
  - Sulle app pubbliche (IO, INPS) non ci sono dati.
- **[Fatto] Uffici fisici.** Nessun dato nazionale sull'accessibilità degli uffici pubblici.
  - Il piano per l'eliminazione delle barriere architettoniche (PEBA) è obbligatorio dal 1986. È approvato in **43 capoluoghi su 118** (Associazione Luca Coscioni, 2026, fonte secondaria).
  - Il Garante nazionale dei diritti delle persone con disabilità ha avviato un monitoraggio su 6 Comuni.

## 3. Persone anziane e canali di aiuto

- **[Fatto] Uso dei servizi pubblici online, 2025** (Eurostat `isoc_ciegi_ac`, `09j_egov_per_gruppo.csv`):

  | % che ha usato online un servizio pubblico | Italia | UE | Francia |
  |---|---|---|---|
  | 16-74 anni, totale | 43,5 | 57,6 | 68,5 |
  | 65-74 anni | 32,0 | 41,4 | 57,8 |
  | 75-89 anni | **13,2** | 23,9 | 31,8 |
  | donne 75-89 | **8,8** | 18,8 | 25,2 |
  | 55-74, istruzione bassa | 22,3 | 29,8 | 42,9 |
  | 55-74, istruzione alta | 65,6 | 73,4 | 84,3 |

  [Stima] Tra i 55-74enni la distanza tra istruzione alta e bassa è di **43 punti**: pesa più l'istruzione che l'età. Ha chiesto online un certificato il **2,1%** dei 75-89enni.
- **[Fatto] ISTAT, *Cittadini e ICT 2025*:**
  - ha usato internet negli ultimi 3 mesi il 72,5% dei 65-74enni e il **35,7%** degli over 75;
  - ha competenze digitali di base il 27,4% dei 65-74enni;
  - usa SPID o CIE il 47,0% delle persone di 15 anni e più. Tra gli over 75 lo usa circa il **9,5%** delle donne e il 20,9% degli uomini (lettura dal grafico).
- **[Fatto] Canali di aiuto.**
  - **Punti Digitale Facile** (PNRR): oltre 3.700 punti e oltre 2,04 milioni di persone assistite a novembre 2025. Obiettivo raggiunto, ma per continuare dopo il PNRR ci sono solo 14 milioni.
  - **Polis**: 5.825 uffici postali trasformati nei Comuni sotto i 15.000 abitanti e oltre 312.000 servizi della PA a giugno 2026, soprattutto passaporti (dati dell'azienda).
  - **Delega dell'identità digitale**: esiste presso l'INPS (massimo 3 deleghe per delegato) ed è in arrivo in ANPR (parere del Garante privacy del 12/11/2026). Il numero di deleghe attive non è pubblicato.
- **[Valutazione]** 09-C11 prevede una data di chiusura del canale di carta «con assistenza per chi non può usare il digitale». I numeri dicono che il gruppo da assistere è grande. Fra le persone di 75-89 anni, circa 87 su 100 non usano i servizi online. Il canale assistito deve essere un diritto con un luogo e un orario, non un'eccezione.

## 4. Persone con bassa istruzione e linguaggio degli atti

- **[Fatto] Competenze** (OCSE PIAAC 2023, nota INAPP): punteggio di literacy 245 (OCSE circa 260); **35%** degli adulti al livello 1 o sotto; solo il 5% ai livelli 4-5. Chi è al livello 1 legge testi brevi e semplici, non un modulo con rimandi a norme.
- **[Fatto] Regole senza misura.** Esistono la direttiva Frattini sul linguaggio dei testi amministrativi (2002), quella del 2005 e la *Guida alla redazione degli atti amministrativi* di ITTIG-CNR e Accademia della Crusca (2011). Non abbiamo trovato nessuna misura di leggibilità (per esempio con l'indice Gulpease) su un campione di atti, moduli o lettere della PA.
- **[Fatto] Effetti misurati altrove.**
  - USA: un avviso semplificato del fisco porta dal 17% al 23% le persone che chiedono il credito d'imposta EITC; il 31% se l'avviso indica l'importo (Bhargava e Manoli, AER 2015).
  - Regno Unito: con lettere riscritte l'HMRC ha incassato 9 milioni di sterline in anticipo (Hallsworth e altri, 2017).
- **[Valutazione]** La lettera è il punto in cui la PA perde chi ha meno istruzione: non chiede ciò che gli spetta o risponde in ritardo e paga una sanzione. Costa poco riscrivere le 100 lettere più spedite e provarle su un campione.

## 5. Donne nella dirigenza pubblica

- **[Fatto] Conto annuale 2023** (elaborazioni FPA, fonte secondaria).
  - Le donne sono il **59,8%** dei 3,33 milioni di dipendenti e il **49%** dei dirigenti.
  - È dirigente il 4,9% delle donne e il 7,4% degli uomini.
  - Per comparto:
    - Funzioni centrali: donne il 54,4% del personale e il 46% dei dirigenti;
    - Funzioni locali: 57,3% del personale e 43% dei dirigenti;
    - Sanità: 69,3% del personale e 56% dei dirigenti.
  - Non abbiamo letto le tavole RGS per qualifica (prima fascia, segretari comunali, primari): vanno estratte.
- **[Fatto] Vertici dei ministeri** (EIGE `wmid_natadmin`, `09j_donne_vertici_ministeri.csv`). Livello 1: Italia **31,8%**, UE 44,2%, Francia 39,7%, Spagna 44,9%. Livello 2: Italia 39,2%, UE 48,5%.
  - Il dato italiano è fermo dal 2024 e si riferisce all'anno prima. Per il 2023 copriva solo 3 ministeri su 16 (metadati EIGE).
  - [Valutazione] La qualità del dato italiano è essa stessa un problema.
- **[Fatto] Francia.** La legge Sauvadet (2012) impone almeno il 40% di ciascun sesso nelle prime nomine ai vertici, con una penale per ogni nomina mancante, e dal 2026 il 50%. Le donne erano il 33% delle prime nomine nel 2013 e il **43%** nel 2024.

## 6. Giovani che entrano nella PA

- **[Fatto] inPA e concorsi** (Funzione pubblica, *Relazione concorsi 2025*).
  - Utenti registrati su inPA: 2,85 milioni a fine 2025, il 25% sotto i 30 anni.
  - Candidature ai concorsi RIPAM del 2025: **1.075.521**, il 28,1% sotto i 30 anni e il 59,7% di donne.
  - Il d.P.R. 82/2023 fissa **180 giorni** per chiudere un concorso.
  - La relazione non riporta l'età dei vincitori, la durata misurata e le rinunce. Sulla durata ci sono solo dichiarazioni del ministro: da 780 giorni prima della riforma a «4 mesi» (stampa).
- **[Stima] Età** (Eurostat `lfsa_egan2`, sezione NACE O, esclusi scuola e sanità, 2025):
  - sotto i 25 anni il **2,2%** degli occupati (UE 4,8%);
  - sotto i 40 anni il **19,8%** (UE 32,9%);
  - tra 55 e 64 anni il **32,8%** (UE 23,3%).
  - Secondo FPA, sull'intera PA gli under 30 sono saliti da circa 158.000 a circa 210.000 tra il 2023 e il 2024 (fonte secondaria).
- **[Valutazione]** I concorsi unici hanno reso la PA più facile da raggiungere. Senza età dei vincitori, tempi e rinunce non si sa se ora i giovani entrino davvero prima. Il ricambio è già in 09-C8: qui serve solo la misura.

## 7. Persone senza dimora e persone detenute: senza indirizzo, senza documenti

- **[Fatto] Persone senza dimora.**
  - Al censimento 2021 risultavano iscritte in anagrafe 96.197 persone, il 38% straniere. Il dato conta le iscrizioni, comprese quelle in via fittizia, non le persone in strada.
  - Nella notte del 26/1/2026 l'ISTAT ne ha contate **10.037** nei 14 grandi Comuni.
  - Nel profilo ISTAT 2026:
    - il **28,1%** non ha residenza;
    - il 27,2% ha la residenza presso un ente o in via fittizia;
    - il **25,9%** non ha né tessera sanitaria né codice STP/ENI;
    - riceve l'assegno di inclusione il 17,4% dei nati in Italia e il **2,1%** dei nati all'estero (pesa il requisito di residenza).
- **[Fatto] Via fittizia.** È un livello essenziale delle prestazioni sociali (LEPS), ma l'ultimo conteggio dei Comuni che la offrono è del 2019 (209 Comuni, fio.PSD).
  - La l. 176/2024 consente a chi non ha residenza di scegliere il medico di base. È una sperimentazione con **1 milione l'anno** per il 2025 e il 2026 nelle città metropolitane.
  - Non abbiamo trovato il decreto di riparto né i dati sugli iscritti.
- **[Fatto] Persone detenute.**
  - A Palermo, dal gennaio 2025, le persone detenute non riuscivano a rinnovare la carta d'identità, perché la carta elettronica (CIE) richiede i dati biometrici raccolti allo sportello. Si è trovata una procedura in carcere nel settembre 2026 (Garante regionale).
  - Non esistono dati nazionali su chi esce dal carcere senza documenti o senza permesso. Il resto del carcere è in 07-C8.
- **[Valutazione]** Senza residenza, documento e SPID non si entra in nessun servizio: medico, assegno di inclusione, centro per l'impiego. È il caso più netto in cui la regola del digitale per default esclude.

---

## Cosa funziona altrove

| Misura | Risultato | Lezione |
|---|---|---|
| **Francia, permessi online (ANEF)** | Oltre l'80% delle domande passa dal portale. Ma i rinnovi passano da 58 giorni (2019) a **117** (2025) e le pratiche in attesa da 243.000 a 402.790 (Défenseur des droits, 2026) | Digitalizzare senza personale e senza aiuto non accorcia i tempi. Utile il metodo: un questionario di 32 indicatori a ogni prefettura |
| **Portogallo, struttura di missione AIMA** | 446.000 pratiche arretrate nel luglio 2024; circa 150.000 permessi consegnati in un anno; chiusa il 31/12/2025 | Squadra temporanea con obiettivo numerico e data di fine |
| **Francia, legge Sauvadet** | Prime nomine di donne dal 33% (2013) al 43% (2024); vertici dei ministeri dal 21,9% al 39,7% (EIGE) | Quota sulle nuove nomine, con penale: cambia il flusso senza rimuovere nessuno |
| **Francia, domiciliation** | Indirizzo amministrativo come diritto, dato dai centri comunali di azione sociale (CCAS) o da associazioni; 256.156 persone in Île-de-France (2024) | Diritto esigibile, non lasciato alla scelta del Comune |
| **USA e Regno Unito, lettere semplificate** | EITC: dal 17% al 23-31% di richieste; HMRC: pagamenti in anticipo per 9 mln £ | Test randomizzati sui testi, a costo quasi nullo |
| **USA, test negli uffici locali** | Circa 4 punti di risposte in meno per i nomi afroamericani su circa 19.000 email | La discriminazione allo sportello si misura con poca spesa |
| **Italia, Punti Digitale Facile** | Oltre 3.700 punti e 2 milioni di persone assistite (2025) | Funziona come rete, ma è finanziata solo dal PNRR |

## Azioni candidate

Le cifre sono in miliardi di euro l'anno a regime e sono stime GovernAI. I fondi sono quelli del menu. Si usa COESIONE_2127 solo una tantum.

| # | Azione | Costo (mld/anno) | Chi paga | Copertura | Strumento | UE e Costituzione | Sovrapposizioni |
|---|---|---|---|---|---|---|---|
| 1 | **Questura e cittadinanza in tempo.** <br>• Cruscotto pubblico mensile per Questura e Prefettura: domande, tempi, arretrati, appuntamenti. È il metodo del Défenseur des droits. <br>• Rinnovo online con ricevuta che vale come permesso. <br>• Permessi per lavoro lunghi quanto il contratto, fino a 5 anni. <br>• Circa 1.000 amministrativi civili in più negli uffici immigrazione, presi dalla mobilità. <br>• Squadra per gli arretrati come AIMA, per 24 mesi, dove i tempi superano 90 giorni. <br>• Cittadinanza: il Ministero pubblica ogni trimestre domande, definite, pendenti e tempi; documenti acquisiti d'ufficio via PDND (casellario, redditi, residenza); dopo 36 mesi obbligo di decidere entro 90 giorni, con l'indennizzo di 09-C2 (modifica dell'art. 9-ter l. 91/1992; requisiti invariati) | 0,045-0,07 (personale) + 0,02 una tantum (sistemi) | Bilancio dello Stato (Interno) | RIALLOCAZIONE (R09-1, facoltà assunzionali); sistemi su COESIONE_2127 | Ddl collegato; decreto del Ministro dell'interno per il cruscotto | Attua la direttiva 2024/1233 (30 giorni per il permesso unico). Artt. 10, 97 Cost. Contributi sui permessi: limite di proporzionalità della Corte di giustizia UE (C-309/14, 2015), quindi non alzarli per coprire | 07-C3 (asilo), 02-C13 (decreto flussi, titoli), 09-C2 (dati già posseduti, indennizzo) |
| 2 | **Accessibile davvero.** <br>• AgID verifica ogni anno a campione 1.000 siti e le app nazionali, con test manuali e utenti con disabilità. <br>• Esiti pubblici e sanzioni dell'art. 9 della l. 4/2004. <br>• Priorità ai 100 servizi più usati di 09-C2. <br>• Il PEBA diventa condizione per i contributi statali agli investimenti dei Comuni | 0,01-0,02 | AgID; enti inadempienti con le sanzioni | RIALLOCAZIONE (R09-3, spesa ICT) | Modifica della l. 4/2004; regolamento AgID | Direttiva 2016/2102 e direttiva (UE) 2019/882 (atto europeo sull'accessibilità); art. 3 Cost. e Convenzione ONU sui diritti delle persone con disabilità | 09-C2, 09-C4; `23_equita` (sezione Accessibilità) |
| 3 | **Invalidità in 90 giorni ovunque.** <br>• Termine massimo di 90 giorni per la valutazione di base del d.lgs. 62/2024. <br>• Tempi pubblicati per provincia ogni mese. <br>• Valutazione sugli atti quando la documentazione sanitaria basta. <br>• Circa 400 medici INPS in più, con distribuzione dove i tempi superano il termine | 0,04-0,05 | INPS (bilancio dello Stato) | RIALLOCAZIONE | Decreto legislativo integrativo del d.lgs. 62/2024 | Art. 38 Cost.; Convenzione ONU | 02-C5 (unità di valutazione e progetto di vita: qui solo l'accertamento) |
| 4 | **Nessuno resta fuori dalla porta digitale.** <br>• Diritto a un canale assistito, di persona o al telefono, per chi non ha SPID o CIE, con luogo e orario garantiti in ogni Comune. <br>• Punti Digitale Facile resi stabili nelle biblioteche, nei Comuni e negli uffici Polis. <br>• Delega digitale in ANPR in un solo passaggio, anche allo sportello. <br>• Pubblicazione del numero di deleghe | 0,05-0,08 | Stato e Regioni | COESIONE_2127 (FSE+) per il 2027-29, poi RIALLOCAZIONE (risparmi certificati di 09-C11) | Modifica del CAD (d.lgs. 82/2005), decreto del Ministro per la PA | Artt. 3 e 97 Cost.; regolamento eIDAS 2 (portafoglio europeo di identità digitale) | 09-C11 (chiusura del doppio canale): questa azione ne è la condizione |
| 5 | **Scritto per essere capito.** <br>• Le 100 lettere e i 100 moduli più spediti (INPS, Agenzia delle entrate, Comuni, Questure) vengono riscritti e provati con un test randomizzato. <br>• Versione in lettura facile e nelle 5 lingue più parlate dai residenti stranieri. <br>• Indice di leggibilità pubblicato | 0,005-0,01 | Enti emittenti | RIALLOCAZIONE | Direttiva del Ministro per la PA; linee guida AgID | Nessun problema; l'italiano resta la lingua ufficiale e la traduzione è un aiuto | `23_equita_e_linguaggio.md`; 09-C5 (IA per le bozze, sempre con revisione umana) |
| 6 | **Sportello senza pregiudizi.** <br>• UNAR e ISTAT fanno ogni anno test per corrispondenza e visite simulate presso anagrafi, ASL, Questure e centri per l'impiego, per origine, disabilità ed età. <br>• Risultati pubblici per tipo di ufficio. <br>• Formazione obbligatoria dove il divario è significativo | 0,002-0,004 | UNAR (Presidenza del Consiglio) | RIALLOCAZIONE | Decreto del Presidente del Consiglio (DPCM) attuativo dell'art. 7 del d.lgs. 215/2003 | Direttiva 2000/43/CE; art. 3 Cost.; base giuridica di ricerca per il GDPR, con parere del Garante | 02-C13 (test nelle assunzioni): si può usare un solo contratto |
| 7 | **Indirizzo e documento per tutti.** <br>• La via fittizia diventa obbligatoria in ogni Comune, con iscrizione entro 2 giorni come per la residenza ordinaria. <br>• La l. 176/2024 sul medico di base si estende a tutto il Paese. <br>• CIE e tessera sanitaria si rilasciano in carcere, con documenti pronti alla scarcerazione. <br>• L'ISTAT monitora ogni anno | 0,005-0,01 | Comuni (con trasferimento), SSN | RIALLOCAZIONE | Modifica del regolamento anagrafico (d.P.R. 223/1989) e della l. 176/2024 | Artt. 3, 16 e 32 Cost.; Corte cost. 186/2020 | 02-C7 (Housing First), 07-C8 (carcere) |
| 8 | **Misurare chi entra e chi comanda.** <br>• Funzione pubblica pubblica per ogni concorso età media dei vincitori, durata reale, rinunce e quota di donne. <br>• Regola come la Sauvadet: almeno 40% di ciascun sesso nelle prime nomine di dirigenti di prima fascia e di direttori generali di Stato, Regioni ed enti nazionali, con penale a carico dell'ente. <br>• La RGS invia all'EIGE dati completi | ~0 (0,001) | Enti inadempienti (penale) | Invarianza | Ddl; modifica del d.lgs. 165/2001, art. 19 | Art. 51 Cost. (pari opportunità nei pubblici uffici); art. 23 della Carta dei diritti fondamentali UE | 09-C6 (valutazione e nomine), 09-C8 (ricambio) |

**Totale** [Stima]: circa **0,16-0,25 mld l'anno** a regime, più 0,02 una tantum. La parte più grande sono le persone negli uffici: Questure (1), medici INPS (3), canali assistiti (4).

## Scelte politiche aperte

1. **Rinnovo veloce o controllo a ogni rinnovo?**
   - Opzione A: permessi lunghi quanto il contratto, rinnovo quasi automatico se i dati (INPS, Agenzia delle entrate, casellario) sono in regola. Meno code, meno lavoro irregolare, meno controllo di persona.
   - Opzione B: controllo completo a ogni rinnovo, con più personale. Più verifica, più costi e tempi.
   - Opzione C: rinnovo automatico solo per chi ha un contratto stabile o vive in Italia da più di 5 anni.
2. **Digitale per default o diritto allo sportello?**
   - Il canale doppio costa. 09-C11 vuole chiuderlo con una data.
   - Opzione A: data di chiusura uguale per tutti, con assistenza su richiesta.
   - Opzione B: canale assistito garantito per sempre a gruppi definiti, cioè over 75, persone senza SPID e persone con disabilità.
   - Opzione C: chiusura per servizio solo quando l'uso online supera una soglia per ogni gruppo, per esempio il 70% tra gli over 65.
3. **Quote nelle nomine dirigenziali?**
   - Opzione A: obbligo del 40% sulle prime nomine, con penale, come in Francia.
   - Opzione B: solo trasparenza (dati per genere su candidature e nomine) e obiettivi senza sanzione.
   - Opzione C: nessuna regola: la scelta va fatta solo sul merito valutato, come in 09-C6.
4. **Lingue diverse dall'italiano negli atti?**
   - Opzione A: traduzione delle 100 lettere più spedite nelle 5 lingue più parlate.
   - Opzione B: solo italiano semplice e lettura facile, con l'aiuto della mediazione culturale allo sportello.
   - Tocca il tema dell'integrazione: chi vuole spingere a imparare l'italiano può preferire B.

## Dati mancanti

- Tempi reali, code, appuntamenti e arretrati per Questura e Prefettura; personale degli uffici immigrazione.
- Domande di cittadinanza presentate, definite e pendenti, con i tempi medi (Ministero dell'interno).
- Tempi di conversione delle patenti, conversione studio-lavoro, riconoscimento dei titoli; dinieghi di iscrizione anagrafica.
- Domande di invalidità civile all'anno, tempi della sperimentazione del d.lgs. 62/2024 per provincia; tempi per regione 2025 (tavola 52 dei Rendiconti sociali regionali INPS, non letta).
- Statistiche AgID 2025-2026 di prima mano: non conformità, sanzioni, app pubbliche. Relazione italiana alla Commissione UE per il 2022-2024.
- Numero di deleghe dell'identità digitale e di sportelli INPS e comunali chiusi.
- Leggibilità di moduli e lettere della PA (nessuna misura).
- Tavole RGS per qualifica (prima fascia, segretari comunali, primari) e divario di paga per genere nella PA.
- Età dei vincitori di concorso, durata misurata, rinunce.
- Comuni con via fittizia dopo il 2019; attuazione della l. 176/2024; persone detenute scarcerate senza documenti.
- Uso dei servizi online per disabilità: Eurostat non ha questa voce nell'indagine ICT.
- Test sul campo verso uffici pubblici italiani.

## Fonti

- Eurostat, `isoc_ciegi_ac`: https://ec.europa.eu/eurostat/databrowser/view/isoc_ciegi_ac/default/table
- Eurostat, `isoc_sk_dskl_i21`: https://ec.europa.eu/eurostat/databrowser/view/isoc_sk_dskl_i21/default/table
- Eurostat, `lfsa_egan2`: https://ec.europa.eu/eurostat/databrowser/view/lfsa_egan2/default/table
- EIGE, `wmid_natadmin`: https://dgs-p.eige.europa.eu/data/information/bpfa_g__wmid_natadmin
- ISTAT, *Cittadini non comunitari in Italia, anno 2025*: https://www.istat.it/wp-content/uploads/2026/10/Cittadini-non-comunitari-2025.pdf
- ISTAT, *Rapporto SDGs 2026, Goal 10*: https://www.istat.it/storage/rapporti-tematici/sdgs/2026/Goal10-2026.pdf
- ISTAT, *Cittadini e ICT 2025*: https://www.istat.it/wp-content/uploads/2026/04/Testo-integrale-e-nota-metodologica.pdf
- ISTAT, *Le persone senza dimora* (2026): https://www.istat.it/wp-content/uploads/2026/11/Focus_Le-persone-senza-dimora.pdf
- ISTAT, *Censimento e dinamica demografica 2021*: https://www.istat.it/it/files/2022/12/CENSIMENTO-E-DINAMICA-DEMOGRAFICA-2021.pdf
- d.lgs. 83/2026 (Normattiva): https://www.normattiva.it/eli/id/2026/05/20/26G00100/CONSOLIDATED/
- Polizia di Stato, permesso di soggiorno: https://poliziadistato.it/articolo/225
- Corte costituzionale, sentenza 63/2026: https://www.cortecostituzionale.it/stampa-pdf-pronuncia/2026/63
- Corte costituzionale, sentenza 186/2020: https://www.gazzettaufficiale.it/eli/id/2020/08/05/T-200186/S1
- ASGI, lettera alla Questura di Firenze (secondaria): https://asgi.it/wp-content/uploads/2024/03/Lettera-Questura-definitiva-Firenze.pdf
- UNAR, Relazione 2024: https://documenti.camera.it/_dati/leg19/lavori/documentiparlamentari/indiceetesti/130/004_RS/INTERO_COM.pdf
- UNAR, Relazione 2023: https://documenti.camera.it/_dati/leg19/lavori/documentiparlamentari/indiceetesti/130/003/INTERO.pdf
- Giulietti, Tonin, Vlassopoulos (2019): https://docs.iza.org/dp9290.pdf
- INPS, Rendiconto sociale 2024 (comunicato CIV): https://italia-informa.com/public/italiainforma/ComunicatiStampa/INPS/INPS_29_OTTOBRE_25.pdf
- INPS, CIV, Relazione di verifica 2025: https://www.inps.it/content/dam/inps-site/it/scorporati/comunicati-stampa/2026/03/Allegati/4064_Comunicato-stampa_CIV-INPS-presenta-relazione-di-verifica-2025-1-.pdf
- INPS, terza fase della riforma della disabilità: https://www.inps.it/it/it/inps-comunica/notizie/dettaglio-news-page.news.2026.03.avviata-la-terza-fase-sperimentale-della-riforma-della-disabilit.html
- CGIL, Osservatorio previdenza (secondaria): https://files.cgil.it/version/c:MjNkODQwYzYtYmFhOC00:NmU3NTM0ZTEtNDJkMC00/Analisi_Osservatorio_previdenza_invalidita_previdenziale_pdf.pdf
- AgID, monitoraggio del quarto trimestre 2024: https://www.agid.gov.it/it/notizie/monitoraggio-accessibilita-online-i-dati-del-quarto-trimestre-2024
- AgID, dichiarazioni di accessibilità 2023: https://www.agid.gov.it/it/agenzia/stampa-e-comunicazione/notizie/2023/08/03/monitoraggio-accessibilita-siti-web-online-statistiche-sulle-dichiarazioni.html
- AgID, regolamento di vigilanza 2026: https://www.agid.gov.it/it/notizie/accessibilita-pubblicato-il-nuovo-regolamento-agid-sulle-attivita-di-vigilanza
- Agenda Digitale (secondaria): https://www.agendadigitale.eu/?p=283447
- AccessiWay 2024 (azienda): https://cr.campania.it/garante-disabili/images/articoli/articoli3/22_Maggio_2024_-_Disabilità_-AccessiWay-il-web-dei-Comuni-italiani-non-è-accessibile.pdf
- AgID, SPID e CIE (ottobre 2025): https://www.agid.gov.it/sites/agid/files/2025-10/2025.10.08_CS_Rinnovo_convenzioni_Spid.pdf
- Poste italiane, Polis (azienda): https://tgposte.poste.it/en/2026/07/24/from-polis-to-the-esg-identity-corporate-index-the-results-of-the-second-quarter/
- Conferenza delle Regioni, Punti Digitale Facile: https://www.regioni.it/download/news/662939/
- Garante privacy, deleghe in ANPR: https://www.garanteprivacy.it/garante/doc.jsp?ID=10323383
- OCSE PIAAC 2023, nota Italia: https://www.inapp.gov.it/wp-content/uploads/Non-organizzati/PIAAC_IIc_Country-note_IT.pdf
- Bhargava e Manoli (2015): https://www.cmu.edu/dietrich/sds/docs/bhargava/bhargava-aer-2015.pdf
- Hallsworth e altri (sintesi NBER): https://www.nber.org/digest/aug14/innovative-ways-increase-tax-compliance
- FPA, *Lavoro pubblico 2025* (secondaria): https://www.astrid-online.it/static/upload/fpa_/fpa_ricerca-lavoro-pubblico-2025.pdf
- Funzione pubblica, Relazione concorsi 2025: https://www.camera.it/temiap/2026/09/08/OCD177-9243.pdf
- Durata dei concorsi, dichiarazioni del ministro (stampa): https://www.orizzontescuola.it/pa-zangrillo-ridotta-a-quattro-mesi-la-durata-dei-concorsi-prima-duravano-2-anni-e-mezzo-assunti-800mila-dipendenti-in-due-anni/
- Under 30 nella PA (stampa): https://lentepubblica.it/cittadini-e-imprese/dipendenti-pubblici-under-30-boom-del-33-in-un-anno-ma-oltre-meta-della-pa-ha-piu-di-50-anni/
- fio.PSD, via fittizia (2019): https://www.fiopsd.org/wp-content/uploads/2019/02/nota_fiopsd_5_2_2019.pdf
- l. 176/2024: https://www.normattiva.it/eli/stato/LEGGE/2024/11/18/176/ORIGINAL
- Garante dei detenuti della Regione Siciliana: https://regione.sicilia.it/index%2Ephp/la-regione-informa/garante-regionale-soluzione-rinnovo-carte-d-identita-detenuti
- Défenseur des droits, prefetture (2026): https://www.defenseurdesdroits.fr/sites/default/files/2026-07/ddd_enquete_prefectures_20260710_3.pdf
- Governo portoghese, AIMA: https://portugal.gov.pt/gc24/comunicacao/noticias/levamos-a-cabo-uma-das-mais-bem-sucedidas-operacoes-de-resposta-do-estado-a-processos-atrasados
- Francia, legge Sauvadet: https://www.fonction-publique.gouv.fr/toutes-les-actualites/legalite-professionnelle-continue-de-progresser-dans-la-fonction-publique
- DRIHL Île-de-France, domiciliation: https://www.drihl.ile-de-france.developpement-durable.gouv.fr/IMG/pdf/pac_domiciliation_2025.pdf
