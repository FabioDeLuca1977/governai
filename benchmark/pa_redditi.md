# Pubblica amministrazione più equa: quanto guadagni

*Nota di ricerca del 4 dicembre 2026 per l'area 09 (pubblica amministrazione). Bozza scritta da un agente AI, non rivista da una persona. Non rifà 09-C2 (once-only con indennizzo, servizi proattivi su 5 prestazioni), 09-C10 (bandi con istruttoria assistita), 01-P7 (conto fiscale «zero» e crediti degli incapienti), 01-P18 (registro mensile dei redditi), 01-P12 e 01-P28 (riscossione, liti fiscali, rateizzazione automatica), 03-P6 (buono energia automatico). Dove le azioni candidate si sovrappongono lo dico. I tempi di pagamento per Comune e per Regione sono nello script parallelo `09h_pa_territori.py`: qui non li ripeto.*

Script: `dati/script/09i_pa_redditi.py` (gira in circa due minuti; registro `dati/serie/_registro_09i.csv`). Scarica 6 PDF in `dati/raw/09i_*` e controlla 25 frasi chiave: ogni cifra trascritta deve comparire nel testo del PDF, altrimenti lo script si ferma. Serie in `dati/serie/`:
- da Eurostat: `09i_egov_per_gruppo` (isoc_ciegi_ac: uso dei servizi pubblici online per istruzione, età, condizione, cittadinanza; Italia e 9 confronti), `09i_competenze_digitali_gruppo` (isoc_sk_dskl_i21);
- lette nei documenti: `09i_take_up_prestazioni` (28 righe), `09i_dsu_canali` (DSU ISEE per canale 2020-2025), `09i_auu_per_isee` (Assegno unico per classe di ISEE);
- calcolate: `09i_stime`;
- trascritte: `09i_cifre_trascritte` (43 cifre con fonte e URL).

Legenda: **[Fatto]** dato ufficiale, testo normativo o risultato pubblicato; **[Stima]** calcolo GovernAI con ipotesi dichiarate; **[Valutazione]** giudizio.

**Fonti lette in testo integrale:** Osservatorio nazionale per l'Assegno unico, *Relazione annuale nov. 2024-ott. 2025*; INPS, *XXV Rapporto annuale* (luglio 2026), par. 2.2-2.3 e box 4.2; INPS, *Statistiche generali sull'AUU e take-up* (20/4/2023); Gatta, Gallo, Baldini, WorkINPS n. 94 (2025) sul non take-up del Reddito di cittadinanza; Baldini, Toso, *L'Assegno di inclusione e l'Assegno unico* (Politica economica, 2024); Ministero del lavoro, decreto di riparto del Fondo patronati 2022 e *Relazione al Parlamento sui patronati 2024* (Doc. CXCIII n. 4). **Lette solo in sintesi web o nella pagina:** INPS, convenzione CAF-ISEE 2026; informazionefiscale.it sui compensi CAF per il 730; OCPI sui tempi di pagamento della PA; OCSE, *Modernising Access to Social Protection* (2024); DREES sul non-recours al RSA; EIPA sulla tariffa sociale automatica portoghese; OCSE-OPSI sugli assegni familiari proattivi estoni; ARERA, DCO 204/2020; Flash Eurobarometer PMI 2025; circolare del Consiglio di Stato sul contributo unificato. **Riprese da note GovernAI già scritte:** `benchmark/fisco_amministrazione.md` (cartelle e rottamazioni), `programma/schede/10_fisco_semplice.md` (incapienti), `benchmark/giustizia_accesso.md` (contributo unificato civile).

---

## In breve

1. **[Fatto] Più la prestazione è complicata, meno arriva a chi ha meno.** L'Assegno unico, quasi automatico dopo la prima domanda, raggiunge il **94,8%** dei figli (2024), il 98,4% al Sud. Il Bonus asilo nido, che va chiesto con ricevute, arriva al **31%** dei bambini con ISEE sotto 25.000 euro e al **55%** di quelli tra 25.000 e 40.000 (INPS 2025). Il Reddito di cittadinanza arrivava al **61%** degli aventi diritto, al 44-54% nel Nord-Est.
2. **[Fatto] Chi non presenta l'ISEE prende il minimo.** A dicembre 2024 **1,2 milioni** di famiglie ricevevano l'Assegno unico senza ISEE: **82 euro** al mese in media, contro **372** per le famiglie con ISEE sotto 17.090 euro (Osservatorio AUU). [Stima] Se anche solo il 5-10% di loro avesse un ISEE basso, perderebbe **0,2-0,4 miliardi** l'anno.
3. **[Fatto] L'ISEE passa quasi tutto dai CAF.** Nel 2025 le DSU sono state **11,0 milioni**: l'**83,4%** presentate tramite CAF, il 16% con la precompilata, quasi sempre senza CAF. Pensionati e non occupati sono il 34% di chi usa la DSU tradizionale e il 13% di chi usa la precompilata (INPS). Anche il 730 passa per l'**80%** da CAF e professionisti (19,7 milioni su 24,7).
4. **[Fatto] Lo Stato paga gli intermediari, ma non sa per chi lavorano.** [Stima] Almeno **0,68 miliardi** l'anno: 195 milioni ai CAF per il 730 (tetto 2026, tagliato del 10%), 487 milioni al Fondo patronati (2022), più i compensi INPS per le DSU, non pubblicati. Il riparto definitivo del Fondo patronati è fermo all'anno **2017**, per i ritardi delle ispezioni. Il 54% delle domande di Assegno unico arriva dai patronati.
5. **[Fatto] Il divario digitale è un divario di istruzione, e quindi di reddito.** Nel 2025 ha usato online la PA il **43,5%** degli italiani (UE 57,7%): il **67,8%** dei laureati, il **24,0%** di chi ha al massimo la licenza media (UE 36,2%). Ha fatto la dichiarazione dei redditi online l'**11,8%** (UE 38,2%). L'Italia non trasmette a Eurostat il dato per quartile di reddito.
6. **[Fatto] L'Assegno di inclusione raggiunge meno famiglie povere di prima.** A dicembre 2024 i nuclei pagati erano **608 mila**, il 69% al Sud. [Stima] Sono circa la **metà** della platea potenziale stimata dalla Banca d'Italia (1,2 milioni) e il **27%** delle famiglie in povertà assoluta. Solo il **9%** dei nuclei ha un richiedente straniero, contro il 31% delle famiglie povere con stranieri.
7. **[Fatto] Le piccole imprese aspettano meno di prima, ma non sempre.** Nel 2024 la PA paga in media in **30 giorni** (43 nel 2019); il 18,5% degli importi è ancora pagato in ritardo, il 30,5% per lo Stato centrale (OCPI su dati MEF). Nella UE il **64%** delle PMI indica la complessità delle regole come primo problema, poi i ritardi di pagamento.
8. **[Fatto] Ricorrere contro la PA costa uguale a tutti.** Un ricorso al TAR costa **650 euro** di contributo unificato (300 per silenzio, accesso, ottemperanza; fino a 6.000 per gli appalti), più l'avvocato, a prescindere dal reddito e dal valore. Per le cartelle, il 71% dei debitori sono persone senza partita IVA con 19.000 euro di debito medio, ma il 58% di quanto si incassa viene da chi deve più di 100.000 euro (`fisco_amministrazione.md`).

---

## 1. Il non take-up: chi non riceve ciò che gli spetta

**Che cosa misuriamo.** Il take-up è la quota di aventi diritto che riceve davvero una prestazione. Il non take-up è il resto. Si misura male, perché bisogna stimare gli aventi diritto. Le cifre sotto usano definizioni diverse e vanno lette come ordini di grandezza.

| Prestazione | Chi | Anno | Take-up | Come si fa la domanda |
|---|---|---|---|---|
| Assegno unico | figli 0-20 anni, Italia | 2024 | **94,8%** | una domanda, poi rinnovo d'ufficio; senza ISEE si prende il minimo |
| Assegno unico | Mezzogiorno / Nord | 2024 | 98,4% / 92,7% | |
| Assegno unico | provincia di Prato (molti stranieri) / Crotone | 2022 | 76% / 96% | |
| Assegno unico | nati nel 2025 | 2025 | 92,9% | |
| Bonus nuovi nati (1.000 euro, ISEE fino a 40.000) | nati nel 2025 | 2025 | 72,9% dei nati | domanda separata entro 60 giorni |
| Bonus asilo nido | ISEE sotto 25.000 | 2025 | **31%** | domanda e ricevute mensili |
| Bonus asilo nido | ISEE 25.000-40.000 | 2025 | **55%** | |
| Bonus asilo nido | ISEE oltre 40.000 o senza ISEE | 2025 | 41% | |
| Reddito di cittadinanza | Italia | 2021 | **61,3%** (limite superiore) | domanda, ISEE, requisiti |
| Reddito di cittadinanza | Nord-Est / Sud e Isole | 2021 | 44-54% / 62-72% | |

Fonti: Osservatorio AUU, Relazione 2025, tav. 2.1; INPS, take-up AUU 2023; INPS, XXV Rapporto annuale, graf. 2.5-2.6 e tab. 2.11; WorkINPS n. 94. Serie `09i_take_up_prestazioni`.

- **[Fatto] Assegno unico: il caso che funziona.** Dal marzo 2023 chi ha già una domanda accolta non deve rifarla: l'INPS rinnova d'ufficio. Il take-up sale dall'88% del 2022 al 94,8% del 2024. L'INPS trova adesione più bassa dove i redditi sono più alti (Milano 87%) e dove ci sono più stranieri (Prato 76%). Al Sud è quasi totale. Il 54,3% delle domande passa dai patronati, il 41,1% è fatto online dalle persone.
- **[Fatto] Bonus asilo nido: chi ha meno lo usa meno.** Prima della riforma del 2020, che lo ha reso più generoso per l'ISEE basso, lo usava l'8,8% dei bambini 0-3 anni con ISEE sotto 25.000. Dopo, il 18,9%: è cresciuto meno che nella fascia media (dal 22,6% al 39%). L'INPS cita barriere informative e complessità della domanda. Pesa anche la mancanza di posti al Sud (take-up 29%, contro 43% al Centro) e il fatto che in molte famiglie povere lavora una sola persona.
- **[Fatto] Bonus nuovi nati.** Il 22% dei bambini nati nel 2025 con l'Assegno unico non ha avuto il bonus. Una parte ha ISEE sopra 40.000 o non l'ha presentato; la quota di aventi diritto che non l'ha chiesto non è pubblicata.
- **[Fatto] Reddito di cittadinanza.** Take-up del 61,3% nel 2019, 73,4% nel 2020, 61,3% nel 2021, su circa 2 milioni di nuclei aventi diritto. È un limite superiore: la stima usa solo le famiglie con ISEE, e molte famiglie povere non lo presentano (Boscolo e Gallo, *Italian Economic Journal* 2023; la cifra di 1,1 milioni di famiglie povere senza ISEE nel 2018 l'ho letta solo in sintesi, **da verificare**). Chi ha in casa un lavoratore a tempo indeterminato chiede meno spesso, anche quando ha diritto (WorkINPS 94).
- **[Fatto] Assegno di inclusione.** A dicembre 2024: 608 mila nuclei pagati, 1,41 milioni di persone, 627 euro medi; 752 mila nuclei con almeno un pagamento nel 2024. Il 69% è al Sud, dove vive il 39% delle famiglie in povertà assoluta; il Nord ha il 45% dei poveri assoluti e il 18% dei nuclei ADI (Baldini e Toso, tab. 2). La Banca d'Italia stimava una platea potenziale di 1,2 milioni di nuclei, contro 2,1 del Reddito di cittadinanza (QEF 820, dicembre 2023).
- **[Stima]** Copertura dell'ADI: 608 mila su 1,2 milioni, circa il **51%** della platea potenziale. Non è un vero take-up: anni e definizioni non coincidono. Rispetto ai 2,2 milioni di famiglie in povertà assoluta del 2023, la copertura è il **27%**; ma molte di quelle famiglie non hanno diritto per legge (senza minori, disabili o persone sopra i 60 anni). Serie `09i_stime`.
- **[Fatto] Detrazioni perse dagli incapienti.** Già in 01-P7: 11,3 milioni di contribuenti non versano IRPEF e non possono usare le detrazioni; 9,2 milioni con la sola Certificazione unica non dichiarano e perdono spesso detrazioni già note al fisco. [Stima di 01-P7] 2-3 milioni di persone, 80-120 euro a testa, 0,15-0,35 miliardi l'anno.
- **[Fatto] Bonus sociale energia: la prova che l'automatismo funziona.** Dal 2008 al 2020 andava chiesto ogni anno. Dal 2021 è automatico per chi presenta la DSU; l'ARERA attendeva circa 2,5 milioni di famiglie (DCO 204/2020). Nel 2025 sono 2,7 milioni (`programma/schede/03_ambiente.md`). Il limite resta l'ISEE: chi non lo presenta non lo riceve.
- **[Valutazione]** Il non take-up in Italia ha due forme. Per le prestazioni quasi automatiche (Assegno unico) è piccolo e riguarda soprattutto chi non presenta l'ISEE. Per quelle con domanda, ricevute e condizioni (nido, reddito minimo) è grande e pesa di più su chi ha meno istruzione, meno tempo e meno italiano. La complessità è una tassa regressiva.

## 2. ISEE, dichiarazioni e intermediari

**L'ISEE è la porta d'ingresso.** Serve per Assegno unico pieno, ADI, bonus nido, bonus nuovi nati, bonus energia, mense, università, tariffe locali.

| DSU ISEE | 2020 | 2022 | 2024 | 2025 |
|---|---|---|---|---|
| Totale | 8,64 mln | 10,76 mln | 10,37 mln | **11,03 mln** |
| Presentate tramite CAF | 91,6% | 89,0% | 85,2% | **83,4%** |
| Precompilate | 5,1% | 9,0% | 13,9% | **15,9%** |

Fonte: INPS, XXV Rapporto annuale, tab. b4.2.1 (serie `09i_dsu_canali`; le righe sommano al totale, verificato nello script).

- **[Fatto]** Il 99,1% delle DSU precompilate è presentato senza CAF; il 99% di quelle tradizionali passa dal CAF. La precompilata la usano soprattutto i lavoratori sotto i 55 anni (62% dei dichiaranti). Pensionati e non occupati sono il 13% di chi usa la precompilata e il 34% di chi usa la DSU tradizionale. La quota più bassa è in Trentino-Alto Adige (8%), la più alta in Sardegna (22%) (INPS, box 4.2).
- **[Fatto] La precompilata non è automatica.** Combina i dati di INPS e Agenzia delle entrate con quelli dichiarati dalla persona; serve SPID o CIE e una scelta attiva. La legge di bilancio 2026 chiede ai CAF di usare per prima la modalità precompilata (letto solo in sintesi di stampa, **da verificare** sul testo).
- **[Fatto] Assegno unico per ISEE.** A dicembre 2024: 2,83 milioni di richiedenti con ISEE fino a 17.090 euro, 372 euro al mese in media; 1,20 milioni senza ISEE, 82 euro. Nel 2025 i figli senza ISEE sono 1,68 milioni, con 58 euro medi a figlio (Osservatorio AUU, tav. 5.1). Serie `09i_auu_per_isee`.
- **[Stima] Quanto perde chi non presenta l'ISEE pur avendolo basso.** La differenza tra 372 e 82 euro vale 3.480 euro l'anno a famiglia. Se il 5% delle famiglie senza ISEE avesse un ISEE sotto 17.090 euro, la perdita totale sarebbe **0,21 miliardi** l'anno; con il 10%, 0,42; con il 20%, 0,84. La quota vera non è nota: la gran parte di chi non presenta l'ISEE ha redditi alti e ci rinuncia per scelta. Serve un incrocio INPS-Entrate (vedi «Dati mancanti»).
- **[Fatto] Quanto costa l'intermediazione allo Stato.**
  - CAF e professionisti per il 730: tetto di **195,3 milioni** dal 2026, con un taglio di 21,6 milioni (-10%) che vale anche per l'attività già svolta nel 2025 (decreto MEF del 29/4/2026; ddl di bilancio 2026, art. 129, c. 5). Nel 2025, 19,7 milioni di 730 su 24,7 sono passati da intermediari.
  - CAF per le DSU ISEE: convenzione INPS 2026 (messaggio n. 1442 del 30/4/2026). L'importo per DSU e il totale **non li ho trovati** in fonti ufficiali.
  - Patronati: Fondo alimentato dallo 0,199% dei contributi previdenziali, **486,7 milioni** per l'anno di attività 2022. Il finanziamento va a punti per pratica conclusa (DM 193/2008). L'attività dichiarata è salita da 6,8 milioni di punti nel 2016 a 11,4 nel 2021, poi 8,1 nel 2023. Il riparto definitivo è fermo al 2017 perché le ispezioni arrivano con anni di ritardo (MLPS, Relazione 2024). Dal 2024 i patronati hanno un fondo a parte per le pratiche ADI.
- **[Stima]** Spesa pubblica nota per l'intermediazione: **almeno 0,68 miliardi** l'anno (0,195 + 0,487), più i compensi INPS per l'ISEE.
- **[Fatto] Quanto costa a chi la usa.** La DSU e il 730 precompilato al CAF sono gratuiti nei limiti delle convenzioni; i CAF possono far pagare servizi aggiuntivi o pratiche oltre il numero coperto. Tariffe medie e quote pagate dalle famiglie **non sono pubblicate** (dato di stampa: fino a 25 euro per l'ISEE quando non coperto, da verificare).
- **[Valutazione]** Il sistema funziona perché CAF e patronati sono capillari e gratuiti per chi li usa. Ma lo Stato li paga a pratica, non per aver raggiunto chi non arriva da solo; non sa chi sono i loro utenti per reddito; e con la precompilata taglia i compensi senza chiedersi chi resterà senza aiuto.

## 3. Divario digitale e servizi pubblici online

| % persone 16-74 anni, 2025 | Italia | UE | Germania | Francia | Spagna | Estonia | Paesi Bassi |
|---|---|---|---|---|---|---|---|
| Ha usato online la PA (12 mesi) | **43,5** | 57,7 | 51,1 | 68,5 | 62,6 | 83,1 | 84,9 |
| … con laurea | 67,8 | 77,1 | 67,2 | 82,8 | 78,0 | 90,5 | 92,8 |
| … con al massimo la licenza media | **24,0** | 36,2 | 29,6 | 46,9 | 40,3 | 73,3 | 72,2 |
| … 65-74 anni | 32,0 | 41,4 | 38,9 | 57,8 | 39,4 | 52,6 | 86,9 |
| … cittadini extra UE | 28,3 | 45,7 | 35,8 | 43,6 | 54,8 | 68,7 | 76,8 |
| … almeno due tra: 55-74 anni, istruzione bassa, non occupato | 30,0 | 40,9 | 36,6 | 59,4 | 43,2 | 52,7 | 83,6 |
| Ha chiesto online prestazioni o agevolazioni | 21,6 | 18,1 | 6,7 | 29,4 | 20,9 | 22,1 | 24,0 |
| Ha fatto online la dichiarazione dei redditi | **11,8** | 38,2 | 29,2 | 66,7 | 38,1 | 76,1 | 70,2 |
| … con al massimo la licenza media | 4,5 | 18,8 | 10,6 | 37,9 | 19,0 | 51,2 | 54,0 |

Fonte: Eurostat, isoc_ciegi_ac (indicatori I_IUGOV1, I_IGOVBE, I_IGOVTAX2). Serie `09i_egov_per_gruppo`.

- **[Fatto]** In Italia il divario tra laureati e persone con istruzione bassa nell'uso della PA online è di **44 punti** (67,8 contro 24,0), più che nella UE (41) e molto più che in Estonia (17). Dal 2022 al 2025 chi ha istruzione bassa è passato dal 21,6% al 24,0%, i laureati dal 63,8% al 67,8%: il divario non si chiude.
- **[Fatto] Sopra i 75 anni** l'uso della PA online è al 10,6% (2024). Ha competenze digitali almeno di base il **4,6%** degli italiani sopra i 75 anni, il 28,9% di chi ha istruzione bassa, l'82,0% dei laureati; in media il 54,3%, contro il 60,4% UE (isoc_sk_dskl_i21, serie `09i_competenze_digitali_gruppo`).
- **[Fatto] Un dato a sorpresa.** Le domande online di prestazioni sono sopra la media UE (21,6% contro 18,1%), anche tra chi ha istruzione bassa (12,9% contro 12,0%). L'Assegno unico e l'ISEE hanno portato online molte famiglie con figli. La dichiarazione dei redditi online invece resta bassissima (11,8%), perché il 730 passa dagli intermediari.
- **[Fatto] Manca il reddito.** L'Italia non trasmette a Eurostat il dato per quartile di reddito familiare (nessun valore dal 2015, verificato via API). Il titolo di studio è l'unica approssimazione disponibile. Nella UE nel 2020 usava la PA online il 47,8% del quartile più povero e il 72,6% del più ricco.
- **[Valutazione]** Digitalizzare senza automatizzare sposta il lavoro sulle persone. Per chi ha istruzione bassa o età avanzata l'alternativa al digitale oggi è il CAF o il patronato, non uno sportello pubblico. Per queste persone la soluzione migliore è la prestazione che arriva senza domanda.

## 4. Imprese piccole e grandi davanti alla PA

- **[Fatto] Tempi di pagamento.** Nel 2024 la PA paga in media in 30 giorni dalla fattura, contro 43 nel 2019. Paga in tempo l'81,5% degli importi (69,5% nel 2019). Lo Stato centrale paga in tempo solo il 69,5%, gli enti locali l'80,9%, il servizio sanitario l'86,7% (OCPI, settembre 2025, su dati MEF-PCC). Intrum, con un metodo diverso, misura 70 giorni. La Corte di giustizia UE ha condannato l'Italia per i ritardi nel 2020 (causa C-122/18). Il dettaglio per Comune e Regione è in `09h_pa_territori.py`.
- **[Fatto] Oneri amministrativi.** Nella UE il 64% delle PMI indica la complessità delle regole come primo ostacolo, seguita dai ritardi di pagamento (Flash Eurobarometer 2025). In Italia il 22% delle imprese rinuncia al rimborso IVA perché la procedura è troppo pesante (Banca mondiale, B-READY 2025, in `fisco_amministrazione.md`). L'adempimento collaborativo con il fisco esiste solo per i grandi (221 imprese).
- **[Fatto] Il dato per dimensione d'impresa non c'è.** Né l'ISTAT né il MEF pubblicano tempi di pagamento o costi di adempimento per classe di addetti. Il Censimento permanente delle imprese chiede la percezione degli oneri, ma la tavola per dimensione non l'ho trovata.
- **[Valutazione]** Un ritardo di 30 giorni pesa poco su una grande impresa che si finanzia in banca a tassi bassi. Pesa molto su un artigiano che paga fornitori e contributi a scadenza. Gli interessi di mora previsti dalla legge (d.lgs. 231/2002) vanno chiesti: la grande impresa li chiede, la piccola quasi mai.

## 5. Sanzioni, cartelle e rottamazioni

Già analizzato in `benchmark/fisco_amministrazione.md`, sez. 3. Qui solo ciò che riguarda il reddito.
- **[Fatto]** Il 71,3% dei 21,8 milioni di debitori con il fisco è fatto di persone senza partita IVA, con 19.196 euro di debito medio; le società di capitali sono il 7,8% e hanno il 52% del debito. Il 75,9% delle partite è sotto 1.000 euro. Il 77% dei 10 milioni di destinatari annui di cartelle ne aveva già ricevute negli ultimi tre anni.
- **[Fatto]** Le rottamazioni hanno incassato il 19% di tutto il riscosso dal 2000; tra il 45% e il 70% di quanto dovuto non è poi pagato. Per la rottamazione-quinquies (domande entro il 30/4/2026) la stampa riporta **1,8 milioni** di domande (Investireoggi, 5/5/2026); nessun dato ufficiale per fascia di debito o di reddito.
- **[Valutazione]** Chi beneficia delle rottamazioni non si sa. Si sa che premiano chi aspetta e chi può pagare in un colpo o a rate lunghe. Per chi non può pagare serve una rateizzazione automatica e il discarico, già in 01-P28 (art. 5, c. 4) e 01-P12.

## 6. Ricorrere contro la PA

- **[Fatto]** Contributo unificato per il ricorso al TAR (art. 13, c. 6-bis, d.P.R. 115/2002): **650 euro** nei casi ordinari; 300 euro per silenzio, accesso agli atti, ottemperanza; 2.000, 4.000 o 6.000 euro per gli appalti secondo il valore. Non dipende dal reddito né dal valore della lite (circolare del Consiglio di Stato). Si aggiunge l'avvocato, obbligatorio. Il patrocinio a spese dello Stato vale anche davanti al TAR, sotto una soglia di reddito di circa 13.700 euro (importo **da verificare** sull'ultimo decreto di aggiornamento).
- **[Fatto]** L'Italia non ha un difensore civico nazionale: ci sono difensori civici regionali, non in tutte le Regioni. Per le prestazioni INPS esiste il ricorso amministrativo ai comitati, gratuito, prima del giudice del lavoro. Per l'autotutela non ci sono dati pubblici su quante istanze vengono accolte, né per l'INPS né per i Comuni (per il fisco: 16,9% di accertamenti annullati o con esito negativo, `fisco_amministrazione.md`).
- **[Valutazione]** Per una famiglia che si vede negare un bonus da 1.000 euro o una tariffa scolastica, il ricorso al TAR costa più della posta in gioco. Il diritto esiste, ma solo per chi ha soldi o un avvocato pagato da altri.

## 7. Tempi di risposta di INPS e Agenzia delle entrate per reddito

**[Fatto] Non esistono dati pubblici per reddito.** L'INPS pubblica la Carta dei servizi con i tempi standard per prestazione, non i tempi effettivi per fascia di ISEE o di reddito. L'Agenzia delle entrate pubblica i tempi dei rimborsi IVA per regione (`fisco_amministrazione.md`, sez. 4), non quelli IRPEF per reddito. [Valutazione] È il dato più importante che manca: dice se chi ha meno aspetta di più.

---

## Cosa funziona altrove

- **Estonia: assegni familiari senza domanda (dal 2019).** La nascita registrata in anagrafe attiva da sola gli assegni familiari: il genitore riceve una proposta e la conferma con un clic. Prima il 30% delle chiamate al servizio clienti riguardava le domande e il 30% delle domande era sbagliato (OCSE-OPSI). [Fatto]
- **Portogallo: tariffa sociale dell'energia automatica (dal 2016).** L'ente dell'energia incrocia i dati del fisco e della sicurezza sociale; nessuna domanda. I beneficiari sono aumentati di circa il 400% (EIPA, caso ASET). [Fatto]
- **Belgio: tariffa sociale e rimborsi sanitari maggiorati concessi in automatico** sulla base dei dati della sicurezza sociale. Eppure il non take-up dell'assistenza sociale resta tra il 37% e il 51% degli aventi diritto in età da lavoro (OCSE 2024): l'automatismo funziona dove c'è un dato certo, non dove servono colloqui e condizioni. [Fatto]
- **Francia: misurare per agire.** La DREES stima ogni anno il non-recours al RSA: tra il 33% e il 37% dei nuclei aventi diritto a fine 2021, circa 750 milioni a trimestre non pagati nel 2018. Lo Stato ha avviato il precompilato delle domande con i redditi già dichiarati («solidarité à la source», **stato di attuazione da verificare**). [Fatto]
- **Paesi Bassi: il rischio dell'automatismo sbagliato.** Lo scandalo dei sussidi per l'infanzia (*toeslagenaffaire*, 2013-2019): un algoritmo e regole rigide hanno trattato come frodatori decine di migliaia di genitori, soprattutto con doppia cittadinanza, per errori formali. Il governo si è dimesso nel 2021. [Fatto, da fonti di stampa note; non riletto per questa nota] La lezione: l'automatismo deve servire a dare, non a togliere; ogni decisione sfavorevole va presa da una persona e spiegata.
- **Italia stessa.** Bonus sociale energia automatico dal 2021, rinnovo d'ufficio dell'Assegno unico dal 2023: dove l'INPS ha reso automatica la prestazione, il take-up è salito.

---

## Azioni candidate

Importi in miliardi di euro l'anno a regime. «Stima GovernAI» quando non esiste una quantificazione ufficiale.

| # | Azione | Che cosa cambia | Costo stimato | Chi paga / copertura possibile | Strumento | UE e Costituzione | Sovrapposizioni |
|---|---|---|---|---|---|---|---|
| 1 | **Prestazioni che arrivano da sole** | (a) Alla nascita l'INPS propone d'ufficio Assegno unico e Bonus nuovi nati, come in Estonia; il genitore conferma l'IBAN. (b) A chi riceve l'Assegno unico senza ISEE e ha redditi bassi nei dati del fisco, l'INPS invia un ISEE precompilato «di proposta», che diventa valido se la famiglia lo conferma. (c) Bonus nido pagato direttamente al nido sulla base dell'ISEE, senza ricevute mensili. (d) Ogni decisione sfavorevole è presa da una persona, motivata e contestabile. | 0,30-0,60 [Stima: AUU senza ISEE 0,2-0,4 se il 5-10% ha ISEE basso; BNN dal 73% all'80% dei nati, 0,02-0,03; nido, +10-15 punti di take-up per l'ISEE basso, 0,08-0,17]. Non è spreco: è spesa per diritti già previsti oggi non esercitati | Stato. Copertura: RIORDINO_BONUS (accorpare Bonus nuovi nati e Bonus nido nell'Assegno unico come maggiorazioni, con meno domande); la parte informatica con RIALLOCAZIONE (0,01-0,02) | Decreto legislativo su delega (modifiche al d.lgs. 230/2021 e al DPCM 159/2013); decreto MLPS-MEF per l'ISEE di proposta | GDPR art. 6.1.e e art. 22 (decisione automatica solo se favorevole, con intervento umano); Reg. UE 2024/903 (interoperabilità). Art. 3 c. 2, 31, 38 Cost.; LEP art. 117 c. 2 lett. m | Attua i «servizi proattivi su almeno 5 prestazioni» di **09-C2**; usa il registro mensile di **01-P18**; parallela a **03-P6** (buono energia) e **01-P7** (crediti degli incapienti). Da recepire in 09-C2, non scheda nuova |
| 2 | **Sapere che cosa ti spetta, e misurare chi resta fuori** | (a) Ogni anno l'INPS invia a ogni nucleo con ISEE o con figli un estratto «prestazioni che potresti avere», calcolato con i dati che ha. (b) INPS e ISTAT pubblicano ogni anno il take-up di ADI, Assegno unico, nido, bonus nuovi nati e bonus energia per fascia di ISEE, territorio e cittadinanza, con il metodo dei Paesi che già lo fanno (Francia). | 0,005-0,01 [Stima] | RIALLOCAZIONE (spesa ICT INPS) | Direttiva del Ministro del lavoro; norma nel collegato | Nessun problema; dati aggregati | Usa l'infrastruttura di **09-C1** (Stato a vetro); indicatore nuovo per **02-C4** |
| 3 | **Intermediari pagati per chi raggiungono** | (a) Compensi a CAF e patronati più alti per la prima domanda e per le pratiche di nuclei con ISEE sotto 15.000 euro, più bassi per le pratiche che la persona può fare da sola con la precompilata. (b) Nessun costo per l'utente sotto quella soglia. (c) Il Fondo patronati si ripartisce con i dati INPS sulle pratiche concluse, non con ispezioni che arrivano dopo otto anni. (d) Pubblicazione dei compensi INPS per l'ISEE e dei dati per fascia di reddito degli utenti. | 0 [Stima: riallocazione dentro gli almeno 0,68 mld già spesi] | Stessi fondi (capitolo MEF per il 730, convenzione INPS, Fondo patronati) | Decreto MEF sui compensi; modifica del DM 193/2008 e della l. 152/2001, art. 13 | Libera prestazione dei servizi: convenzioni aperte a tutti i soggetti abilitati. Art. 38 c. 4 Cost. (assistenza anche da istituti privati) | Completa la «transizione in 3 anni dei compensi» CAF di **01-P7** |
| 4 | **Un canale umano garantito** | (a) Per legge, ogni prestazione nazionale ha un canale non digitale gratuito. (b) I punti di facilitazione digitale nati con il PNRR diventano stabili dove l'uso online della PA è più basso, presso Comuni, biblioteche e uffici postali, con la delega digitale per chi non ha SPID. | 0,05-0,10 [Stima: circa 2.000 punti con un operatore a 35.000-45.000 euro; numero e costo dei punti PNRR **da verificare**] | 2027-2029: FSE+ coesione 2021-2027 (inclusione); poi RIALLOCAZIONE | Modifica del CAD (d.lgs. 82/2005, art. 3 e 8) e decreto attuativo | Coerente con il Reg. UE 2018/1724 (sportello digitale unico) e con l'obiettivo del Decennio digitale; art. 3 Cost. | Rafforza **09-C3** (squadre tecniche per i piccoli enti) e **09-C2** (centri di competenza regionali) |
| 5 | **La PA paga prima i piccoli e paga gli interessi da sola** | (a) Gli interessi di mora per i pagamenti in ritardo a imprese sotto 50 addetti sono calcolati dalla Piattaforma crediti commerciali e pagati d'ufficio con la fattura, senza richiesta. (b) Compensazione automatica dei crediti certificati con debiti fiscali e contributivi. (c) Ritardo pubblicato per ente e per dimensione del fornitore. | 0,05-0,15 nei primi anni, in calo con i ritardi [Stima, da affinare con i dati PCC sugli importi pagati in ritardo] | Gli enti in ritardo, nei loro bilanci (come gli indennizzi di 09-C2) | Modifica del d.lgs. 231/2002 e del DL 35/2013 | Attua meglio la direttiva 2011/7/UE e la sentenza C-122/18. Art. 41 e 97 Cost. | Collegata ai tempi per Comune di `09h`; stessa logica dei tempi garantiti di **01-P28** |
| 6 | **Ricorrere costa poco quando la posta è piccola** | (a) Contributo unificato TAR ridotto (es. 100 euro) per ricorsi su prestazioni sociali, ISEE, tariffe e accesso sotto un valore di 5.000 euro, ed esenzione sotto la soglia del patrocinio. (b) Riesame interno gratuito e obbligatorio entro 30 giorni prima del giudice, con un funzionario diverso. (c) Un difensore civico nazionale per i rapporti con le amministrazioni centrali. | 0,02-0,04 [Stima: minori entrate del contributo unificato 0,01-0,02, gettito per materia **non trovato**; difensore civico 0,01-0,015] | RIALLOCAZIONE | Modifica dell'art. 13 d.P.R. 115/2002; legge sul difensore civico | Art. 24 e 113 Cost.; art. 47 Carta UE (accesso effettivo al giudice) | Simmetrica a **01-P28** (gratuito patrocinio tributario fino a 20.000 euro); coerente con `giustizia_accesso.md`; da coordinare con **07-C1** |
| 7 | **Un errore in buona fede non è una frode** | Per errori nelle DSU e nelle domande: nessuna sanzione se l'errore viene dai dati precaricati; restituzione delle somme non dovute (indebiti) a rate automatiche proporzionate all'ISEE; nessuna sospensione della prestazione futura senza contraddittorio. | circa 0 [Stima: si sposta nel tempo il recupero, non lo si cancella] | — | Norma nel collegato lavoro; circolare INPS | GDPR art. 22; art. 3 e 38 Cost.; la lezione dei Paesi Bassi | Estende alle prestazioni sociali la logica di **01-P7** (art. 4) e di **01-P28** (art. 5, c. 4) |

**Totale indicativo:** 0,43-0,90 mld l'anno, quasi tutto per l'azione 1, che è spesa per prestazioni già previste dalla legge. Senza l'azione 1, 0,13-0,30.

---

## Scelte politiche aperte

1. **Dare in automatico o chiedere il consenso?** Le prestazioni automatiche raggiungono chi oggi resta fuori. Ma usano dati su redditi, patrimoni e famiglia, e un errore si moltiplica (Paesi Bassi).
   - *Opzione A:* automatismo pieno sulle prestazioni con requisiti certi (Assegno unico, bonus nuovi nati, nido, energia); la persona può rinunciare.
   - *Opzione B:* proposta automatica che la persona conferma (Estonia): meno rischi, un po' meno take-up.
   - *Opzione C:* restare alla domanda, con più informazione (azione 2): costa meno, cambia poco.
2. **Chi non presenta l'ISEE.** Oggi riceve il minimo dell'Assegno unico.
   - *Opzione A:* l'INPS calcola un ISEE «di proposta» con i dati del fisco e dell'anagrafe dei conti, per tutti; più equità, più dati usati dallo Stato.
   - *Opzione B:* solo per chi ha redditi bassi nei dati del fisco e un Assegno al minimo; più mirato, meno invasivo.
   - *Opzione C:* lasciare tutto com'è e misurare quanti perdono (azione 2) prima di decidere.
3. **CAF e patronati: alleati da pagare meglio o costo da ridurre?**
   - *Opzione A:* restano il canale principale, pagati di più per le famiglie povere e le prime domande (azione 3).
   - *Opzione B:* lo Stato apre propri sportelli (INPS, Comuni, uffici postali) e riduce nel tempo i compensi, come avverrebbe con la dichiarazione «zero» di 01-P7.
   - Il nodo: CAF e patronati sono legati a sindacati e associazioni, e la loro capillarità oggi non ha sostituti pubblici.
4. **Digitale per default o diritto al canale umano?** Un canale non digitale garantito per legge costa e rallenta la spinta al digitale. Senza, il 24% di chi ha istruzione bassa e il 90% degli ultra settantacinquenni dipendono da altri per ogni pratica.

---

## Dati mancanti

1. **Uso della PA online per reddito.** L'Italia non trasmette a Eurostat il dato per quartile di reddito familiare. L'ISTAT potrebbe ricavarlo dall'indagine «Cittadini e ICT».
2. **Take-up ufficiale dell'Assegno di inclusione**, per territorio, cittadinanza e tipo di famiglia. Esiste solo la platea potenziale della Banca d'Italia (2023) e i beneficiari INPS.
3. **Chi non presenta l'ISEE**: quante famiglie con l'Assegno unico al minimo hanno redditi bassi nei dati del fisco. Basta un incrocio INPS-Entrate.
4. **Compensi INPS ai CAF per l'ISEE**, quanto pagano le famiglie ai CAF, e gli utenti di CAF e patronati per fascia di reddito.
5. **Tempi di risposta di INPS e Agenzia delle entrate per fascia di reddito o ISEE**, e quota delle domande respinte e poi accolte dopo ricorso.
6. **Autotutela e ricorsi amministrativi**: quante istanze, quante accolte, per ente e per materia. Gettito del contributo unificato amministrativo per materia.
7. **Tempi di pagamento e costi di adempimento per dimensione d'impresa.**
8. **Rottamazioni e rateizzazioni per fascia di debito e di reddito** del debitore (anche per la quinquies).
9. **Detrazioni perse dagli incapienti**: una stima ufficiale (UPB o Dipartimento delle finanze) al posto della stima GovernAI di 01-P7.

---

## Fonti

- Osservatorio nazionale per l'Assegno unico, *Relazione annuale nov. 2024-ott. 2025*: https://famiglia.governo.it/media/22fijmv1/relazione-quinta-auu_def_vistata.pdf
- INPS, *Statistiche generali sull'AUU e take-up della misura*, 20/4/2023: https://www.inps.it/content/dam/inps-site/pdf/allegatinews/Statistiche_%20generali_su_AUU_e_takeup_della_misura_intervento_di_Elisabetta_Di_Tommaso_(Coordinamento_Generale_Statistico_Attuariale-INPS).pdf
- INPS, *XXV Rapporto annuale*, luglio 2026 (copia del PDF): https://www.affaritaliani.it/wp-content/uploads/2026/07/Rapporto_annuale_XXV_2026.pdf
- Gatta, Gallo, Baldini, WorkINPS Papers n. 94, 2025: https://www.inps.it/content/dam/inps-site/pdf/dati-analisi-bilanci/attivita-ricerca/visitinps-scholars/2025/94_WIP25_Gatta_Gallo_Baldini.pdf
- Baldini, Toso, *L'Assegno di inclusione e l'Assegno unico e universale per i figli*, Politica economica 2024 (postprint): https://cris.unibo.it/retrieve/fbd4b17d-1dbe-4298-aac4-06c3f13ea0bd/baldini_toso_1marzo2025%20finale%20rev%2015%20aprile.pdf
- Banca d'Italia, QEF n. 820, *La revisione delle misure di contrasto alla povertà in Italia*, dicembre 2023: https://www.bancaditalia.it/pubblicazioni/qef/2023-0820/index.html
- Ministero del lavoro, decreto di riparto del Fondo patronati, anno 2022 (copia ADAPT): https://www.bollettinoadapt.it/wp-content/uploads/2025/11/111394.pdf
- Ministero del lavoro, *Relazione al Parlamento sui patronati, anno 2024* (Doc. CXCIII n. 4): https://www.camera.it/temiap/2026/01/14/OCD177-8735.pdf
- INPS, convenzione CAF-ISEE 2026 (messaggio n. 1442/2026): https://www.inps.it/it/it/inps-comunica/notizie/dettaglio-news-page.news.2026.04.certificazione-isee-2026-convenzione-tra-l-istituto-e-i-caf.html
- Compensi CAF per il 730, tetto 2026: https://www.informazionefiscale.it/precompilata-2026-caf-rimborsi-taglio-risorse e https://www.informazionefiscale.it/Taglio-rimborsi-CAF-730-precompilato-Legge-di-Bilancio-2026
- Eurostat, isoc_ciegi_ac e isoc_sk_dskl_i21 (URL completi in `dati/serie/_registro_09i.csv`): https://ec.europa.eu/eurostat/databrowser/view/isoc_ciegi_ac/default/table
- OCPI, *I tempi di pagamento della PA migliorano ma sono sottostimati*, 26/9/2025: https://osservatoriocpi.unicatt.it/pubblicazioni/2025/i-tempi-di-pagamento-della-pa-migliorano-ma-sono-sottostimati.html
- Commissione europea, Flash Eurobarometer PMI 2025: https://single-market-economy.ec.europa.eu/news/europes-small-and-medium-sized-enterprises-remain-ambitious-continue-face-persistent-hurdles-scaling-2025-07-02_en
- Consiglio di Stato, circolare sul contributo unificato: https://trasparenza.cds.giustizia-amministrativa.it/documents/1284375/1478421/01+.pdf/f933d5cb-5b5b-196f-4504-d7a9de17dc0b
- Rottamazione-quinquies, domande (stampa): https://www.investireoggi.it/rottamazione-quinquies-domande-chiuse-non-per-tutti-i-numeri-in-attesa-del-verdetto/
- ARERA, DCO 204/2020 sul bonus sociale automatico: https://arera.it/allegati/docs/20/204-20.pdf
- OCSE, *Modernising Access to Social Protection*, 2024: https://www.oecd.org/en/publications/modernising-access-to-social-protection_af31746d-en.html
- DREES, non-recours au RSA fin 2021: https://drees.solidarites-sante.gouv.fr/publications-communique-de-presse/etudes-et-resultats/260506-non-recours-au-rsa-fin-2021
- EIPA, *ASET – Automatic Social Energy Tariff* (Portogallo): https://www.eipa.eu/epsa/aset-automatic-social-energy-tariff/
- OCSE-OPSI, *Proactive family benefits* (Estonia): https://oecd-opsi.org/innovations/proactive-family-benefits/
- Note GovernAI riprese: `benchmark/fisco_amministrazione.md`, `programma/schede/10_fisco_semplice.md`, `benchmark/giustizia_accesso.md`, `programma/schede/03_ambiente.md`.
