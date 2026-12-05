# Istruzione più equa, secondo giro: università e diritto allo studio

*Nota di ricerca del 5 dicembre 2026 per l'area 05. Bozza scritta da un agente AI, non rivista da una persona. È il seguito di `benchmark/scuola_equita.md`, che si fermava alle superiori. Non rifà 05-C4 (borsa a tutti gli idonei come LEP, ITS, residenze su immobili pubblici), 05-C12 (orientamento senza pregiudizi), 02-C10 (apprendistato, anche di alta formazione), 02-C11 (sportelli per i giovani), né la casa dei fuori sede già trattata in `benchmark/casa_territori.md` e `casa_gruppi.md` (874.000 fuori provincia, 63.200 posti PNRR, garanzia sull'affitto di 04-P10). Dove le azioni si sovrappongono lo dico.*

Script nuovo: `dati/script/05e_universita_redditi.py` (gira in 2-3 minuti; registro `dati/serie/_registro_05e.csv`; file grezzi `dati/raw/05e_*`). Serie in `dati/serie/`:
- da Eurostat: `05e_laureati_25_34_ue` (edat_lfse_03), `05e_laureati_25_34_regioni` (edat_lfse_04, NUTS 2);
- dal portale open data MUR-USTAT: `05e_dsu_serie` (idonei, borse, alloggi, prestiti 2015/16-2024/25), `05e_dsu_regioni` (2024/25), `05e_tasse_medie`, `05e_esoneri_totali`, `05e_classi_contribuzione` (2024/25), `05e_mobilita_regioni` (2025/26);
- calcolate: `05e_immatricolazione_18enni`, `05e_costo_fuori_sede`;
- trascritte dai documenti: `05e_cifre_trascritte` (49 cifre con fonte e URL).

Legenda: **[Fatto]** dato ufficiale, norma o risultato pubblicato; **[Stima]** calcolo GovernAI con ipotesi dichiarate; **[Valutazione]** giudizio.

## Fonti lette

In testo integrale: ISTAT, *Livelli di istruzione e ritorni occupazionali, 2025* (novembre 2026); AlmaLaurea, *Sintesi del Rapporto 2026 sui Percorsi di laurea*; SVIMEZ, *Un Paese, due emigrazioni* (febbraio 2026); Modena, Rettore e Tanzi, IZA DP 12886 (2020); EUROSTUDENT 8, *Synopsis of Indicators 2021-2024*; scheda Consap-Unimore sul Fondo per lo studio; MEF, *Rapporto sulle spese fiscali 2025* (voci 277 e 279). File di dati MUR-USTAT: DSU regionale 2016-2025, contribuzione e interventi degli atenei 2025, iscritti per residenza e sede 2025/26, immatricolati per anno di nascita. Pagine e comunicati: MUR (FIS 2026/27, importi e soglie delle borse, no tax area), sintesi del Rapporto ANVUR 2026, Immobiliare.it Insights (stampa), Fack e Grenet (2015), BAföG, Junta de Andalucía.

---

## In breve

1. **[Fatto] La famiglia pesa più della scuola.** Tra i 25-34enni è laureato il **66,8%** dei figli di almeno un genitore laureato, il 41,6% dei figli di diplomati e il **12,9%** dei figli di chi ha al più la licenza media (ISTAT 2025). Tra i laureati del 2025 ha un genitore laureato il **34,7%**, contro il 28,5% del 2015 (AlmaLaurea): l'università non si sta aprendo, si sta chiudendo un po'.
2. **[Fatto] Le borse coprono quasi tutti gli idonei, ma gli idonei sono pochi.** Nel 2024/25 gli idonei sono **299.539** e le borse **298.901** (99,8%). Erano 149.485 nel 2015/16. Ma sono solo **16,6 iscritti su 100** negli atenei non telematici: **9,3** in Lombardia, 35,3 in Calabria. Nei 25 Paesi EUROSTUDENT riceve un aiuto pubblico nazionale (borse o prestiti) il **41%** degli studenti. La soglia ISEE per la borsa è 28.340 euro nel 2026/27.
3. **[Fatto] Quasi un terzo delle borse è pagato da fondi europei.** Nel 2024 gli enti hanno speso **1,30 miliardi** per le borse dei corsi di laurea; di questi **397 milioni (30,6%)** vengono da FSE, PON e PNRR. In Puglia, Sicilia, Marche, Umbria e Molise la quota supera il 42%. Il FIS statale sale a **845,8 milioni** nel 2026/27 (+250 milioni strutturali dal 2026), ma quando finiscono FSE+ 2021-27 e PNRR il buco può tornare.
4. **[Fatto] Il problema vero è la casa.** Nel 2024/25 le domande di posto alloggio agli enti DSU sono **101.866**, gli alloggi assegnati **37.592**: restano fuori **circa 64.000** richieste (31.000 nel 2015/16). Le borse a fuori sede sono 131.070, i posti negli enti DSU 46.453. **[Stima]** Un fuori sede a Milano spende circa **14.500 euro l'anno**; la borsa minima è 7.072 euro: mancano **5.000-6.300 euro** anche a chi ha la borsa.
5. **[Fatto] Tasse: un terzo non paga, chi paga paga in media 1.550 euro negli atenei statali.** Il **31,8%** degli iscritti è esonerato del tutto, il 20,2% per i requisiti della no tax area (ISEE fino a 22.000 euro). Per tutti gli iscritti degli atenei statali la tassa media è 1.111 euro al Centro-Nord e **651** nel Mezzogiorno; nei non statali del Centro-Nord 8.125 euro.
6. **[Fatto] Dal Sud si parte, e chi resta abbandona di più.** Il **24,2%** degli iscritti residenti nel Mezzogiorno studia fuori regione e il **19,6%** (117.700) in un ateneo del Centro-Nord (atenei non telematici, 2025/26). Il 43% degli immatricolati alle telematiche risiede al Sud (SVIMEZ). L'abbandono tra primo e secondo anno è del **13,3%** negli atenei statali e del **18,8%** nelle telematiche (ANVUR 2026).
7. **[Fatto] La borsa funziona.** Con i dati di tutti gli atenei italiani (2003-2013), **circa un borsista su tre** avrebbe lasciato al primo anno senza la borsa (Modena, Rettore e Tanzi). In Francia 1.500 euro l'anno aumentano iscrizioni, permanenza e lauree (Fack e Grenet, 2015).
8. **[Fatto] Il prestito d'onore in Italia non esiste nei numeri.** Gli enti DSU hanno concesso **101 prestiti** nel 2024/25 (288 nel 2015/16). Il nuovo Fondo per lo studio (decreto del 17/11/2025) garantisce fino al 70% di prestiti bancari fino a 50.000 euro, ma chiede un voto minimo e non è legato al reddito futuro.

---

## 1. Chi arriva alla laurea

**Origine familiare.**
- **[Fatto]** ISTAT 2025, figli di 25-34 anni che vivono in famiglia: laureati il **66,8%** con almeno un genitore laureato, il 41,6% con genitori diplomati (-1,1 punti sul 2024), il **12,9%** con genitori al più con licenza media. Tra questi ultimi si laurea il 17,5% delle ragazze e meno di un ragazzo su dieci. https://www.istat.it/wp-content/uploads/2026/11/Report_LivelliRitorniOccupazionali_Anno-2025.pdf
- **[Fatto]** AlmaLaurea 2026 (laureati 2025, 81 atenei). Ha almeno un genitore laureato il **34,7%** (35,6% esclusi i telematici; 28,5% nel 2015): 32,4% nelle triennali, **46,3%** nelle magistrali a ciclo unico, 55,1% in medicina e farmacia. Tra i padri dei laureati è laureato il 21,1%, contro il 15,1% degli uomini di 45-64 anni. Origine sociale alta (imprenditori, liberi professionisti, dirigenti) 22,4%, esecutiva (operai, impiegati esecutivi) 23,3%; nel ciclo unico 32,3% contro 17,2%.
- **[Valutazione]** La quota crescente di laureati con genitori laureati riflette anche il fatto che i genitori di oggi sono più istruiti. Ma il ciclo unico (medicina, giurisprudenza, architettura) resta il percorso più chiuso: è anche il più lungo e il più caro da mantenere.

**Territorio** (Eurostat `edat_lfse_04`, serie `05e_laureati_25_34_regioni`).

| 25-34enni laureati, % | 2015 | 2025 | Variazione |
|---|---|---|---|
| Sardegna | 17,3 | **23,8** | +6,5 |
| Sicilia | 17,7 | 24,0 | +6,3 |
| Calabria | 24,3 | 25,7 | +1,4 |
| Campania | 19,9 | 27,1 | +7,2 |
| Puglia | 19,7 | 27,8 | +8,1 |
| Lombardia | 29,3 | 34,0 | +4,7 |
| Emilia-Romagna | 28,7 | 36,2 | +7,5 |
| Lazio | 29,4 | **37,4** | +8,0 |
| Italia | | **31,1** | UE 44,8 |

- **[Fatto]** Nessuna regione italiana arriva alla media UE. Il divario Nord-Sud si riduce (ISTAT: Mezzogiorno 26,5%, +0,6 punti nel 2025; Nord 33,0%, -1,5). Il dato è per residenza: un laureato del Sud che lavora a Milano conta per la Lombardia.
- **[Fatto]** I titoli terziari brevi (ITS) sono meno dell'1% dei titoli dei 25-34enni in Italia, contro il 29,2% in Spagna e il 22,5% in Francia (ISTAT). È il terreno di 05-C4.

**Passaggio all'università** [Stima, serie `05e_immatricolazione_18enni`]. Immatricolati nel 2025/26 nati dal 2006 in poi, per 100 residenti di 18 anni: Italia **41,9**. Più bassi in Sardegna (35,9), Lombardia (36,4), Veneto (38,1) e Sicilia (39,9); più alti in Abruzzo, Umbria, Lazio, Basilicata, Molise (circa 50). Bolzano (11,6) è un caso a parte: molti studiano in Austria. *Avvertenze*: conta solo chi si iscrive subito; include le telematiche; nelle regioni del Nord pesano di più ITS e lavoro. Il tasso di passaggio ISTAT dei diplomati è del 52,4% (2023).

## 2. Borse di studio: copertura piena, platea stretta

**Serie nazionale** (MUR-USTAT, DSU regionale, corsi di laurea, tutti gli istituti; serie `05e_dsu_serie`).

| | 2015/16 | 2019/20 | 2022/23 | 2024/25 |
|---|---|---|---|---|
| Domande di borsa | 225.282 | 331.378 | 391.918 | **445.414** |
| Idonei | 149.485 | 227.814 | 257.615 | **299.539** |
| Borse concesse | 140.044 | 222.334 | 257.019 | **298.901** |
| Copertura | 93,7% | 97,6% | 99,8% | **99,8%** |
| di cui a fuori sede | 66.850 | 98.193 | 109.167 | 131.070 |

- **[Fatto]** Gli idonei sono raddoppiati in nove anni. Hanno pesato l'aumento delle soglie e degli importi (DM 1320/2021), il PNRR e i fondi regionali. Gli «idonei non beneficiari» sono quasi spariti: 638 nel 2024/25.
- **[Fatto] Regole 2025/26 e 2026/27.** Soglia ISEE 27.948,60 euro (2025/26) e **28.339,88** (2026/27); ISPE 61.608,48. Borsa minima per i fuori sede **7.072,10** euro (2025/26) e 7.171,11 (2026/27); pendolari 4.190,71; in sede 2.890,16 (DD MUR 175 e 176/2026). Le Regioni possono dare di più, ma non abbassare le soglie.
- **[Fatto] Finanziamento.** FIS 2026/27: **845,8 milioni**, +19,5% sul 2025/26 (708 milioni, di cui 150 PNRR); erano 307,8 milioni nel 2020. La legge di bilancio 2026 lo aumenta di **250 milioni l'anno** in modo strutturale (art. 1 c. 713). Le Regioni devono cofinanziare almeno il 40%.

**Per regione** (2024/25, solo atenei; serie `05e_dsu_regioni`).

| Regione | Idonei per 100 iscritti | Spesa borse 2024, mln | di cui fondi UE |
|---|---|---|---|
| Lombardia | **9,3** | 121,5 | 18,1% |
| Toscana | 11,9 | 60,7 | 37,3% |
| Liguria | 12,2 | 12,9 | 26,2% |
| Lazio | 13,7 | 151,2 | 23,2% |
| Emilia-Romagna | 14,9 | 123,2 | 28,6% |
| Campania | 26,9 | 159,4 | 21,5% |
| Puglia | 25,2 | 109,4 | **46,8%** |
| Sicilia | 22,7 | 94,9 | **42,8%** |
| Calabria | **35,3** | 70,0 | 39,3% |
| **Italia** | **16,6** | **1.296** | **30,6%** |

- **[Fatto]** La spesa per borsa è in media di circa **4.580 euro** (spesa 2024 divisa per le borse 2024/25).
- **[Valutazione]** Due fatti spiegano il «16,6 su 100». Primo, la soglia ISEE: una famiglia con due figli e due redditi medi la supera facilmente. Secondo, al Nord ci sono più famiglie sopra soglia e più studenti che arrivano dal Sud con l'ISEE della famiglia d'origine. La copertura al 99,8% è un successo vero, ma misura il rapporto tra borse e idonei, non tra borse e bisogno.
- **[Valutazione] Rischio da segnalare a 05-C4.** La scheda 05-C4 conta 150 milioni di PNRR. In realtà il peso dei fondi europei è più grande: **circa 400 milioni l'anno** di borse pagate da FSE+, PON e PNRR (2024). L'aumento strutturale del FIS (+250 milioni) copre il PNRR, non il FSE+ regionale. Quando finisce il ciclo 2021-27 (spese ammissibili fino al 2029), se il ciclo 2028-34 non lo sostituisce, possono tornare gli idonei senza borsa, soprattutto al Sud.

## 3. Casa e costo dei fuori sede

**Alloggi DSU** (serie `05e_dsu_serie` e `05e_dsu_regioni`).
- **[Fatto]** Domande di posto alloggio **101.866** nel 2024/25 (solo atenei; 104.761 con l'AFAM), alloggi assegnati 37.592: ne ottiene uno **il 37%** di chi lo chiede. Nel 2015/16 le richieste rimaste fuori erano 31.127, nel 2024/25 circa **66.000** (tutti gli istituti).
- **[Fatto]** I contributi per l'affitto agli studenti senza posto letto sono solo **8.418** (15.134 domande), per 28 milioni di spesa. Li danno soprattutto Lazio e Sicilia; Lombardia, Piemonte ed Emilia-Romagna non ne danno.
- **[Fatto]** Posti alloggio degli enti DSU al 1/11/2025: **46.453** (Lombardia 9.923, Toscana 4.680, Emilia-Romagna 4.061; Campania 906 per 44.370 idonei; Molise e Valle d'Aosta zero). I posti PNRR gestiti dagli enti sono solo 894: il grosso dei 63.200 posti del Piano housing è di privati e atenei (`casa_territori.md`).
- **[Fatto]** Tra i laureati 2025 ha avuto un alloggio DSU il **4,2%**, un contributo per l'affitto il 10,3% (AlmaLaurea).

**Quanto costa** [Stima, serie `05e_costo_fuori_sede`]. Stanza singola agli affitti medi di annuncio (Immobiliare.it Insights, agosto 2026: 575 euro in media, 704 a Milano, 615 a Roma, 585 a Bologna) per 11 mesi; vitto, trasporti, libri e spese personali 450 euro al mese (ipotesi); viaggi verso casa 60 euro al mese (ipotesi); tassa media degli atenei statali del Centro-Nord (1.111 euro).

| | Costo annuo | Scoperto per un borsista (borsa 7.072, niente tasse) |
|---|---|---|
| Media nazionale | circa 13.000 € | circa **4.900 €** |
| Milano | circa 14.500 € | circa **6.300 €** |
| Roma | circa 13.500 € | circa 5.300 € |

- **[Valutazione]** Per un figlio di famiglia con ISEE di 30.000 euro, appena sopra soglia, il costo pieno è quasi la metà del reddito disponibile di molte famiglie del Sud. La detrazione del 19% sui canoni dei fuori sede (fino a 2.633 euro di canone) vale al massimo 500 euro e costa allo Stato **103 milioni** l'anno (278.429 beneficiari, 370 euro in media, MEF 2025): va a chi paga IRPEF, non a chi ha ISEE basso.

## 4. Tasse universitarie

Serie `05e_tasse_medie`, `05e_esoneri_totali`, `05e_classi_contribuzione` (MUR-USTAT, a.a. 2024/25).
- **[Fatto] No tax area.** Dal 2021/22 esonero totale per ISEE fino a **22.000 euro** e riduzioni dell'80, 50, 25 e 10% fino a 30.000 (DM 1014/2021). Dal secondo anno servono 10 crediti, poi 25. Molti atenei vanno oltre (Pavia, Bicocca: stampa).
- **[Fatto] Esonerati totali**: 627.433, il **31,8%** degli iscritti ai corsi di laurea (telematici compresi). Per motivo: borsisti 247.656; requisiti no tax area senza borsa 219.850; altre agevolazioni per reddito 69.216; disabilità 27.318. Con i requisiti no tax area, con o senza borsa, sono **399.409** (20,2%).
- **[Fatto] Tassa media per iscritto**, compresi gli esonerati: atenei statali 972 euro (**1.553** per chi paga); al Centro-Nord 1.111, nel Mezzogiorno **651**. Non statali: 8.125 euro al Centro-Nord, 3.412 al Sud. Telematici: circa 2.000-2.300 euro.
- **[Fatto] Gettito** della contribuzione per i corsi di laurea nel 2024: 3,21 miliardi in tutti gli atenei, più 171 milioni di tassa regionale DSU riscossa dalle università.
- **[Valutazione]** Le tasse non sono la barriera principale per chi ha ISEE basso: fino a 22.000 euro non si paga. La barriera è la fascia **22.000-40.000 euro**: troppo «ricca» per la borsa e per l'esonero, troppo povera per pagare 13.000 euro l'anno a un figlio fuori sede. Mancano però i dati: il MUR non pubblica gli iscritti per fascia ISEE.

## 5. Mobilità Sud-Nord, telematiche, abbandoni

Serie `05e_mobilita_regioni` (atenei non telematici, residenti in Italia, 2025/26).

| Regione di residenza | Studia fuori regione | In un ateneo del Centro-Nord |
|---|---|---|
| Basilicata | **77,3%** | 39,8% |
| Molise | 58,8% | 37,7% |
| Abruzzo | 36,9% | 35,7% |
| Puglia | 29,7% | **23,9%** |
| Calabria | 31,1% | 21,7% |
| Sicilia | 20,0% | 18,9% |
| Campania | 14,9% | 12,0% |
| **Mezzogiorno** | **24,2%** | **19,6% (117.700)** |

- **[Fatto]** Saldo tra iscritti negli atenei della regione e residenti iscritti: **+41.000** Emilia-Romagna, +29.000 Lombardia e Lazio; **-30.000** Puglia, -22.000 Sicilia, -21.000 Campania, -17.000 Calabria.
- **[Fatto]** SVIMEZ conta circa **70.000** diplomati del Sud iscritti al Centro-Nord nel 2024/25 (13,4%; 21% in ingegneria), con una definizione diversa (sede del diploma). Gli immatricolati del Sud al Centro-Nord scendono da 24.000 (2021/22) a **17.000**: per SVIMEZ pesano i costi per le famiglie e la crescita delle telematiche.
- **[Fatto] Telematiche.** Sono il **15%** degli iscritti (6,8% nel 2018/19) e hanno fatto il 63,7% della crescita degli ultimi sei anni (ANVUR 2026). Il 43% dei loro immatricolati risiede al Sud (SVIMEZ). Quasi 4 iscritti su 5 avrebbero un ateneo in presenza entro 60 minuti (ANVUR).
- **[Fatto] Abbandoni.** Tra primo e secondo anno lascia il **13,3%** negli statali, il 6,4% nei non statali, il **18,8%** nelle telematiche. Della coorte 2018/19, dopo sei anni il 62,7% si è laureato e il 26,4% ha abbandonato (ANVUR 2026). AlmaLaurea: senza borsa si impiega il 10,8% di tempo in più; chi lavora a tempo pieno il 27,6% in più.
- **[Fatto] Il costo per il Sud.** SVIMEZ stima in **6,8 miliardi l'anno** il valore del capitale umano dei laureati che lasciano il Mezzogiorno per il Centro-Nord (1,1 per l'estero). È una stima del costo pubblico della formazione, non una spesa di cassa.

## 6. Prestiti d'onore

- **[Fatto]** Prestiti concessi dagli enti DSU: 288 nel 2015/16, **101** nel 2024/25 (Veneto e Lombardia).
- **[Fatto]** Fondo per lo studio (ex Fondo per il credito ai giovani, gestito da Consap; DI 17/11/2025, GU 24/1/2026): garanzia statale fino al **70%** su prestiti bancari fino a 50.000 euro (70.000 all'estero), rate annue fino a 15.000, età 18-40, voto minimo (es. 75/100 al diploma), rimborso in 3-15 anni a partire da 30 mesi dopo l'ultima rata. Se lo studente non paga, il debito passa allo Stato. Nessun dato pubblico sui prestiti erogati.
- **[Fatto]** La Sicilia (IRFIS) offre prestiti a tasso zero fino a 10.000 euro senza garanzie: 458 domande in cinque giorni (giugno 2026).
- **[Valutazione]** Il prestito bancario a rata fissa spaventa proprio chi ne avrebbe bisogno. Le famiglie con redditi incerti temono la rata, non l'interesse.

---

## Cosa funziona altrove

| Paese | Strumento | Che cosa sappiamo |
|---|---|---|
| **Italia** | Borsa DSU | **[Fatto]** Circa un borsista su tre avrebbe lasciato al primo anno senza borsa (Modena, Rettore e Tanzi, IZA DP 12886, dati nazionali 2003-2013, confronto tra idonei con e senza borsa). Studi a discontinuità su Pisa e Firenze e sul DSU nazionale trovano effetti su abbandono e ritardo. |
| **Francia** | *Bourses sur critères sociaux* (8 scaglioni, esonero dalle tasse); pasti CROUS a 1 euro per i borsisti | **[Fatto]** 1.500 euro l'anno aumentano iscrizione, permanenza e laurea (Fack e Grenet, *AEJ Applied* 2015). |
| **Germania** | BAföG: fino a **992 euro al mese** (2025/26), metà a fondo perduto e metà prestito senza interessi, rimborso massimo **10.010 euro** | **[Fatto]** Il tetto al debito toglie la paura della rata. L'aiuto copre l'affitto con una quota fissa (380 euro). |
| **Spagna (Andalusia)** | Rimborso del **99%** dei crediti superati al primo tentativo: dal secondo anno l'università costa quasi zero a chi va avanti | **[Fatto]** In vigore dal 2017/18, confermato dalla legge andalusa 1/2026. Nessuna valutazione controfattuale trovata. |
| **Regno Unito, Australia** | Prestiti con rimborso legato al reddito (si paga una quota del reddito sopra una soglia, il resto si cancella dopo 25-30 anni), riscossi dal fisco | **[Valutazione, letteratura]** Non hanno ridotto l'accesso dei più poveri quando c'erano anche aiuti per vivere; sono costosi per lo Stato per la parte cancellata. |
| **Paesi EUROSTUDENT** | Aiuti pubblici nazionali | **[Fatto]** Li riceve in media il **41%** degli studenti (EUROSTUDENT 8). In Italia la borsa arriva a circa il 15-17% degli iscritti. L'Italia **non ha partecipato** a EUROSTUDENT 8: manca un confronto aggiornato su costi, lavoro e casa. |

---

## Azioni candidate

Costi in miliardi di euro l'anno a regime. Le stime sono di GovernAI, con le ipotesi dichiarate.

**1. Borsa con casa: contributo alloggio garantito ai borsisti fuori sede senza posto letto.**
- *Cosa.* Ogni borsista fuori sede che non ottiene un posto in residenza riceve un contributo per l'affitto di **150 euro al mese** per 10 mesi (200 nelle città ad alta tensione abitativa), solo con contratto registrato. Diventa parte del LEP della borsa.
- *Costo* [Stima]: borse a fuori sede 131.070, posti DSU a idonei circa 35.000, contributi già dati 8.400 → circa **85.000-90.000** beneficiari × 1.500-2.000 euro = **0,13-0,18**.
- *Chi paga e copertura*: Stato con il FIS. Copertura: **SF-nuova A** (detrazione canoni fuori sede decrescente, sotto) + RIALLOCAZIONE (dividendo demografico, come 05-C4) + COESIONE_2127/FSE+ nelle regioni meno sviluppate fino al 2029.
- *Strumento*: d.lgs. 68/2012 (art. 7, importi e LEP) e decreto MUR.
- *UE e Costituzione*: art. 34 c. 3-4 (provvidenze per i capaci e meritevoli privi di mezzi), art. 117 c. 2 lett. m (LEP). Nessun aiuto di Stato: il beneficiario è lo studente.
- *Sovrapposizioni*: completa 05-C4 (residenze); si somma alla garanzia sull'affitto di 04-P10 e agli alloggi di 04-P11.

**2. Borsa puntuale e più ampia.**
- *Cosa.* a) Prima rata della borsa entro il 31 ottobre e poi pagamento mensile, invece di due rate tardive. b) Soglia ISEE da 28.340 a **32.000 euro**. c) Garanzia che i 400 milioni di fondi europei siano sostituiti da fondi nazionali alla fine del ciclo 2021-27.
- *Costo* [Stima]: a) quasi zero (anticipo di cassa delle Regioni); b) con un 10-15% di idonei in più (30.000-45.000 borse × 4.580 euro) **0,14-0,21**; c) fino a **0,40** dal 2029-2030 se il FSE+ 2028-34 non copre le borse.
- *Chi paga e copertura*: Stato. b) SPESE_FISCALI (FN01 o SF27, già nel menu) e **SF-nuova B** (tetto alla detrazione delle tasse dei non statali e delle telematiche); c) da programmare ora nella legge di bilancio 2029.
- *Strumento*: decreto MUR sulle soglie (DD annuale); norma di legge per i tempi di pagamento.
- *UE e Costituzione*: art. 34 c. 3-4. Nessun problema UE.
- *Sovrapposizioni*: 05-C4 (LEP borsa: questa azione ne alza il contenuto). Da decidere insieme.

**3. Tasse giuste fino a 40.000 euro di ISEE.**
- *Cosa.* No tax area da 22.000 a **30.000 euro**; da 30.000 a 40.000 tassa ridotta in modo lineare. Lo Stato compensa gli atenei statali con una quota vincolata del FFO. Requisiti di merito invariati.
- *Costo* [Stima, ipotesi forte perché il MUR non pubblica gli iscritti per ISEE]: 120.000-150.000 studenti tra 22.000 e 30.000 euro che oggi pagano in media 300-500 euro, più 100.000-130.000 tra 30.000 e 40.000 con un risparmio medio di 400-500 euro → **0,10-0,15**.
- *Chi paga e copertura*: Stato (FFO). RIALLOCAZIONE (dividendo demografico) e SPESE_FISCALI.
- *Strumento*: modifica dell'art. 1 c. 255-257 L. 232/2016 e decreto MUR.
- *UE e Costituzione*: art. 33 c. 6 (autonomia degli atenei: la compensazione evita tagli ai bilanci); art. 34.
- *Sovrapposizioni*: FN01 (se si abolisce la detrazione delle spese di istruzione, questa azione è la compensazione naturale per chi frequenta atenei statali).

**4. Il primo anno che non si perde.**
- *Cosa.* a) Per i borsisti al primo anno, se non raggiungono i crediti richiesti, la borsa non va restituita ma si riduce, e c'è un tutor (anche studente senior pagato con collaborazioni a tempo parziale). b) Una quota premiale del FFO va agli atenei che riducono l'abbandono degli studenti con ISEE basso, misurato con l'Anagrafe nazionale degli studenti.
- *Costo* [Stima]: **0,05-0,08** (minori restituzioni e tutor).
- *Chi paga e copertura*: Stato. RIALLOCAZIONE.
- *Strumento*: d.lgs. 68/2012; decreto FFO.
- *UE e Costituzione*: art. 34 («capaci e meritevoli»: il merito resta, cambia la sanzione).
- *Sovrapposizioni*: 02-C11 (chi lascia va agganciato dallo sportello giovani); 05-C12 (orientamento).

**5. Prestito che si restituisce in base a quanto guadagni.**
- *Cosa.* Il Fondo per lo studio diventa un prestito pubblico per le spese di vita, senza voto minimo, per chi è sopra la soglia della borsa (ISEE fino a 60.000 euro) o ha bisogno di più della borsa. Si restituisce con il 730 o il sostituto d'imposta: il **5% del reddito oltre 25.000 euro**; il residuo si cancella dopo 25 anni. Tetto al debito di 20.000 euro, come in Germania.
- *Costo* [Stima]: con 20.000 prestiti l'anno da 5.000 euro (100 milioni prestati) e una perdita del 30-40% tra cancellazioni e tasso zero → **0,03-0,04** l'anno di costo a regime (la cassa prestata è debito, non deficit, secondo le regole Eurostat da verificare).
- *Chi paga e copertura*: Stato, con riscossione dell'Agenzia delle entrate. SPESE_FISCALI.
- *Strumento*: modifica delle norme del Fondo per lo studio e del DI 17/11/2025 (gestione Consap).
- *UE e Costituzione*: art. 34; art. 53 (la rata segue la capacità contributiva). Classificazione statistica dei prestiti da verificare con ISTAT ed Eurostat.
- *Sovrapposizioni*: nessuna diretta.

**6. Telematiche: stesse regole di qualità e trasparenza.**
- *Cosa.* Le università telematiche pubblicano ogni anno abbandoni, tempi di laurea ed esiti a uno anno per corso (come i dati ANVUR degli altri atenei); rapporto minimo docenti/studenti uguale a quello degli atenei in presenza per l'accreditamento; esami in presenza con identificazione.
- *Costo*: **0** (costi di vigilanza ANVUR minimi).
- *Strumento*: decreto MUR sull'accreditamento (AVA).
- *UE e Costituzione*: art. 33 c. 2 e 6 (lo Stato detta le norme generali sull'istruzione); libertà d'impresa (art. 41) rispettata perché le regole sono uguali per tutti.
- *Sovrapposizioni*: nessuna.

**7. Il conto del diritto allo studio.**
- *Cosa.* MUR, INPS e ISTAT pubblicano ogni anno: iscritti, idonei, borsisti, abbandoni e lauree per fascia ISEE e regione; posti alloggio e domande non soddisfatte per città; costo della vita dei fuori sede. L'Italia rientra in EUROSTUDENT.
- *Costo*: **meno di 0,005**.
- *Strumento*: decreto MUR; accordo con INPS sull'ISEE (dati già nell'Anagrafe nazionale degli studenti).
- *Sovrapposizioni*: 05-C4 (indicatori) e 05-C12.

**Nuove coperture proposte al menu** (gettito vincolato alle azioni 1-3):
- **SF-nuova A. Detrazione per i canoni dei fuori sede (art. 15 c. 1 lett. i-sexies TUIR) decrescente tra 50.000 e 120.000 euro di reddito**, come SF27 per le spese di istruzione. Costo attuale 103,2 milioni. Gettito [Stima]: **0,02-0,03**. *Chi paga*: famiglie con reddito alto che pagano l'affitto a un figlio fuori sede.
- **SF-nuova B. Detrazione delle tasse degli atenei non statali e telematici limitata alla tassa media degli atenei statali della stessa area** (circa 1.100-1.600 euro invece dei tetti del decreto MUR attuale). Le tasse dei non statali e delle telematiche valgono circa 1,5 miliardi l'anno. Gettito [Stima, da verificare con il Dipartimento delle finanze]: **0,05-0,08**. Non si somma a FN01 (che abolisce tutta la detrazione) e si sovrappone in parte a SF27.
- **AS-nuova C. Tassa regionale per il diritto allo studio progressiva**: oggi 140-200 euro; fino a 300 euro per ISEE oltre 50.000 euro, gettito alle Regioni per le borse. Gettito [Stima]: circa 400.000 iscritti × 100 euro = **0,03-0,04**. Strumento: art. 3 c. 21 d.lgs. 68/2012.

**Quadro dei costi** [Stima]: azioni 1-5 = **0,35-0,50** l'anno, più fino a 0,40 dal 2029-2030 per sostituire i fondi europei (azione 2c). Le nuove coperture A-C danno 0,10-0,15; il resto va trovato in FN01/SF27 (spese di istruzione), RIALLOCAZIONE e COESIONE_2127.

---

## Scelte politiche aperte

1. **Più borsisti o borse più ricche?** Con lo stesso euro si può alzare la soglia ISEE (azione 2b: più famiglie del ceto medio) o dare la casa ai borsisti fuori sede (azione 1: meno persone, più povere, più bisogno). Le prove più solide riguardano chi ha ISEE basso.
2. **Debito per studiare: sì o no?** Un prestito a rimborso legato al reddito (azione 5) costa poco allo Stato ma introduce il debito studentesco. L'alternativa è solo aiuto a fondo perduto, più caro.
3. **Partire o restare al Sud?** Aiutare chi parte (casa al Centro-Nord, azione 1) o investire negli atenei del Sud perché chi resta finisca gli studi (azione 4 e FFO)? Le due cose si possono fare, ma il peso del bilancio va scelto.
4. **Telematiche.** Solo trasparenza e regole uguali (azione 6), o anche meno sconti fiscali (SF-nuova B)? Per molti studenti lavoratori e del Sud sono l'unica via; per altri sostituiscono un ateneo vicino.

## Dati mancanti

- **Iscritti, idonei e abbandoni per fascia ISEE**: il MUR li ha (ISEE nell'Anagrafe degli studenti) ma non li pubblica. Senza questo dato le stime delle azioni 2b e 3 sono deboli.
- **Abbandoni per regione e per borsa** nel Rapporto ANVUR 2026: non trovati nella sintesi; il PDF integrale non è stato letto.
- **EUROSTUDENT**: l'Italia non partecipa all'ottava indagine (2021-2024). L'ultimo dato su costi, lavoro e casa degli studenti italiani è del 2016-2018.
- **Prestiti del Fondo per lo studio**: Consap non pubblica quanti prestiti sono garantiti.
- **Posti letto PNRR**: quanti sono nuovi, a quale canone dopo i tre anni di contributo, quanti vanno a idonei (anche `casa_territori.md`).
- **Spesa delle famiglie per l'università** per decile (indagine ISTAT sulle spese): non trovata.
- **Composizione dei 400 milioni europei** tra FSE+ regionale, PON e PNRR, e loro programmazione dopo il 2027.
- **Tassa media per fascia ISEE per ateneo**: i regolamenti sono 60 diversi; non esiste un confronto nazionale.

## Fonti

- ISTAT, *Livelli di istruzione e ritorni occupazionali, anno 2025*, https://www.istat.it/wp-content/uploads/2026/11/Report_LivelliRitorniOccupazionali_Anno-2025.pdf
- Eurostat, `edat_lfse_03`, `edat_lfse_04`, `demo_r_d2jan`, https://ec.europa.eu/eurostat/databrowser/
- MUR-USTAT, open data: DSU regionale 2016-2025, contribuzione e interventi degli atenei 2025, iscritti, immatricolati, https://dati-ustat.mur.gov.it/ (API: https://dati-ustat.mur.gov.it/api/3/action/package_list)
- AlmaLaurea, *Sintesi del Rapporto 2026 sui Percorsi di laurea*, https://www.almalaurea.it/document-download/sintesi-rapporto-almalaurea-2026-sui-percorsi-di-laurea
- ANVUR, *Rapporto 2026* (sintesi Università.it), https://www.universita.it/rapporto-anvur-2026-universita-italiana/ ; https://www.anvur.it/it/dati-e-pubblicazioni/rapporto-anvur
- MUR, FIS 2026/27, comunicato del 12/11/2026, https://www.mur.gov.it/it/news/giovedi-12112026/universita-borse-di-studio-dal-mur-8458-milioni-di-euro-lanno-accademico
- MUR, importi borse 2025/26, https://www.mur.gov.it/it/news/giovedi-20032025/universita-aumentano-gli-importi-delle-borse-di-studio-gli-studenti ; importi e soglie 2026/27 (stampa), https://www.pmi.it/?p=467391
- FIS 2025/26 e quota PNRR (stampa), https://www.orizzontescuola.it/universita-borse-di-studio-2025-26-in-arrivo-150-milioni-extra-dal-pnrr-il-fondo-complessivo-sale-a-708-milioni/
- Regione Lombardia, DGR 6298 (incremento FIS L. bilancio 2026), https://www.regione.lombardia.it/content/dam/rl/canali-tematici-servizi/03-istruzione-formazione-e-lavoro/06-universita-e-formazione-accademica/red-borse-di-studio-universitarie/allegati/DGR%206298%20Criteri%20e%20linee%20di%20finanziamento%20borse%20di%20studio%202026%202027.pdf
- MUR, no tax area (DM 1014/2021), https://www.mur.gov.it/it/news/martedi-31082021/universita-pubblicato-il-decreto-ministeriale-gli-esoneri-dal-contributo
- MEF, *Rapporto sulle spese fiscali 2025*, voci 277 e 279, https://www.mef.gov.it/export/sites/MEF/documenti-allegati/2025/RSF-2025-bis.pdf
- SVIMEZ, *Un Paese, due emigrazioni* (febbraio 2026), https://www.svimez.it/wp-content/uploads/2026/02/report_emgrazioni_informazioni_web_.pdf
- Fondo per lo studio (scheda Unimore su norme Consap), https://www.unimore.it/sites/default/files/2026-02/Fondo%20per%20lo%20Studio.pdf
- Regione Siciliana, prestito d'onore IRFIS, https://regione.sicilia.it/index%2Ephp/la-regione-informa/prestito-d-onore-inviate-irfis-458-domande-5-giorni
- Immobiliare.it Insights, stanze in affitto agosto 2026 (stampa), https://www.agi.it/economia/news/2026-08-12/affitto-stanze-studenti-38483571/
- Modena, Rettore, Tanzi, *The Effect of Grants on University Drop-Out Rates: Evidence on the Italian Case*, IZA DP 12886, 2020, https://repec.iza.org/dp12886.pdf
- Fack, Grenet, *Improving College Access and Success for Low-Income Students*, AEJ Applied 7(2), 2015, https://halshs.archives-ouvertes.fr/halshs-01155638v1/file/Fack_Grenet_2014.pdf
- EUROSTUDENT 8, *Synopsis of Indicators 2021-2024*, https://eurostudent.eu/storage/336/EUROSTUDENT_8_Synopsis_of_Indicators.pdf
- BAföG, Verbraucherzentrale, https://www.verbraucherzentrale.de/node/44033
- Junta de Andalucía, bonificación del 99%, https://www.juntadeandalucia.es/organismos/universidadinvestigacioneinnovacion/areas/universidad/talento/paginas/guia-99.html
- CDP, *Student housing* (marzo 2022), https://www.cdp.it/resources/cms/documents/CDP_Brief_Student_housing_quale_futuro_tra_pubblico_e_privato.pdf
