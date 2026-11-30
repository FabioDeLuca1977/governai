# Quanto si guadagna: salari reali, lavoro povero, contratti scaduti e soglie orarie

*Nota di ricerca del 30 novembre 2026 per l'area 02 (lavoro). Bozza scritta da un agente AI, non rivista da una persona. Non rifà 02-C1 «Soglia di dignità» (TEC come parametro dell'art. 36, Commissione per la soglia, 750 ispettori), 02-C4 (ADI con «lavoro che conviene»), né le aliquote marginali e gli scalini di `benchmark/fisco_aliquote.md` e 01-P9. Dove le azioni candidate si sovrappongono lo dico.*

Script nuovo: `dati/script/02f_lavoro_salari.py` (gira in circa un minuto; registro `dati/serie/_registro_02f.csv`). Serie in `dati/serie/`:
- scaricate da Eurostat: `02f_salari_reali_ue` (nama_10_fte + prc_hicp_aind), `02f_working_poor_tipo` (ilc_iw01, ilc_iw05, ilc_iw07), `02f_low_wage_ses` (earn_ses_pub1s), `02f_part_time_involontario` (lfsa_eppga, lfsa_eppgai), `02f_gender_pay_gap` (earn_gr_gpgr2);
- lette dal file ISTAT delle retribuzioni contrattuali (set. 2026): `02f_tensione_contrattuale` (Tabella 4), `02f_ccnl_vigenza_istat` (Tabella 3, elenco parziale);
- calcolate: `02f_soglie_orarie`;
- trascritte dai PDF: `02f_cifre_trascritte` (41 cifre con fonte e URL).

Legenda: **[Fatto]** dato ufficiale, testo normativo o risultato pubblicato; **[Stima]** calcolo GovernAI con ipotesi dichiarate; **[Valutazione]** giudizio.

Fonti lette in testo integrale: ISTAT, audizione sul salario minimo del 12/7/2023; ISTAT, *La struttura delle retribuzioni in Italia 2022* (20/1/2025); ISTAT, *Contratti collettivi e retribuzioni contrattuali* III trim. 2026 (30/10/2026) e serie storiche; Banca d'Italia, QEF 1070 (ottobre 2026) sulla contrattazione 2000-2025; INPS, XXV Rapporto annuale (luglio 2026), par. 1.4.2; INPS, audizione sul DL 62/2026 (13/5/2026); Camera, dossier n. 177 sul DL 62/2026 (13/5/2026); INL, *Relazione sulle convalide 2025* (11/6/2026); INAPP, *V Rapporto di monitoraggio dei tirocini extracurricolari* (novembre 2025); CNEL, relazione sul dumping contrattuale (2025); Confcommercio-Faioli, sintesi del 1/10/2025; Report CISL sulla contrattazione n. 3 (aprile 2026). Letti solo nella sintesi web: OCSE *Employment Outlook 2026* (nota Italia), XXVII Rapporto CNEL (via ItaliaOggi), OCPI sul «giusto salario», money.it sul testo convertito del DL 62/2026, studi INPS-Bocconi sulla *child penalty*.

---

## In breve

1. **[Fatto] La novità che cambia 02-C1: il DL 62/2026 («Primo Maggio», convertito a giugno 2026) ha già fatto metà della scheda.** Nel settore privato il trattamento economico complessivo (TEC) non può essere inferiore a quello del CCNL stipulato dalle organizzazioni comparativamente più rappresentative (art. 7); il codice CNEL del contratto va in busta paga e nelle comunicazioni (art. 11); CNEL, INPS, ISTAT, INAPP e INL costruiscono indicatori di adeguatezza (artt. 8-9); se un CCNL non è rinnovato scatta un anticipo automatico legato ai prezzi (art. 10). **Mancano** proprio le parti più difficili: i criteri per misurare la rappresentatività, una soglia quando il contratto «leader» è esso stesso troppo basso, i controlli.
2. **[Fatto] I salari reali italiani sono ancora sotto il 2019.** Retribuzione per dipendente a tempo pieno equivalente nel 2025: **94,1** (2019 = 100) in Italia, contro 100,0 nella UE, 100,5 in Germania, 102,7 in Spagna (Eurostat). L'OCSE misura −6,1% rispetto al primo trimestre 2021, il divario più ampio tra le grandi economie, e prevede −0,9% nel 2026 per l'aumento dei prezzi dell'energia.
3. **[Fatto] In Italia il lavoro povero nasce più dalle ore e dalle settimane che dalla paga oraria.** I dipendenti a bassa paga oraria sono l'**8,8%** (SES 2022, UE 14,7%), ma il part-time è involontario nel **51%** dei casi (UE 17,8%), e su 21 milioni di dipendenti solo **9,4 milioni** lavorano tutto l'anno a tempo pieno. I 3,7 milioni che lavorano parte dell'anno e a tempo parziale guadagnano in media **9.170 euro** lordi l'anno (INPS 2025).
4. **[Fatto] Rinnovi: la situazione è migliorata ma resta lenta.** A settembre 2026 aspettano il rinnovo **2,5 milioni** di dipendenti (19,2%; erano il 43,1% un anno prima): 1,1 milioni nel privato, per una media di **20,4 mesi**, e 23,7 mesi nei servizi. Tra il 2020 e il 2025 l'**86%** dei rinnovi è arrivato con almeno tre mesi di ritardo (61% nel 2000-2004). Nei servizi privati i minimi tabellari hanno perso il **5,9%** reale in 25 anni (Banca d'Italia).
5. **[Fatto] I contratti «pirata» sono tanti ma coprono poche persone; il problema più grande sono i minimi bassi dei contratti veri.** Su 1.038 CCNL depositati al CNEL, 626 (il 72,4%) coprono lo **0,4%** dei dipendenti privati. Nel terziario e nel turismo i contratti pirata riguardano circa **160 mila** dipendenti, con fino a quasi 8.000 euro lordi l'anno in meno. Ma nel 2023 la Cassazione ha giudicato contrari all'art. 36 Cost. anche i minimi di un contratto firmato dai sindacati maggiori (vigilanza privata, servizi fiduciari).
6. **[Stima] Platea di una soglia oraria.** Sui dati 2019 l'ISTAT contava 3,6 milioni di rapporti (18,2%) sotto 9 euro lordi l'ora. Rivalutata con l'indice delle retribuzioni contrattuali (+15,2% al settembre 2026), quella soglia vale oggi **circa 10,4 euro**. Una soglia di 9 euro nominali nel 2026 riguarda molti meno rapporti, probabilmente **meno di 2,5 milioni**: la cifra esatta non è pubblicata.

---

## 1. Salari reali: Italia e UE

| Retribuzione per dipendente FTE, 2019 = 100 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|
| Italia | 95,6 | 100,0 | 95,3 | **92,3** | 93,3 | **94,1** |
| UE 27 | 98,5 | 99,9 | 96,2 | 96,0 | 98,3 | 100,0 |
| Germania | 98,7 | 98,5 | 94,7 | 95,4 | 98,5 | 100,5 |
| Spagna | 99,1 | 101,6 | 98,3 | 99,7 | 100,5 | 102,7 |

- **[Fatto]** Eurostat, `nama_10_fte` (retribuzione lorda per dipendente a tempo pieno equivalente, contabilità nazionale) deflazionata con l'IPCA (`prc_hicp_aind`). Nel 2025 la retribuzione FTE è di 34.213 euro in Italia e di 41.464 nella UE. In termini nominali l'Italia cresce del **13,3%** tra il 2019 e il 2025, la UE del 26,5%: il divario nasce dai salari nominali, non da un'inflazione più alta. Serie `02f_salari_reali_ue`.
- **[Fatto] Retribuzioni contrattuali orarie.** A settembre 2026 sono il **10,2%** sotto gennaio 2021 in termini reali (serie esistente `02_retribuzioni_contrattuali_reali`, già in 02-C1). Per il secondo trimestre di fila la crescita tendenziale (+2,5%) è inferiore all'inflazione; nel privato il distacco è di circa 2 punti (ISTAT, 30/10/2026).
- **[Fatto] OCSE.** Nel primo trimestre 2026 i salari reali crescono dell'1,3% sull'anno prima, ma sono ancora del **6,1%** sotto il primo trimestre 2021. Previsione: −0,9% nel 2026 e +0,2% nel 2027 (OCSE, *Employment Outlook 2026*, nota Italia). https://www.oecd.org/en/publications/2026/07/oecd-employment-outlook-2026-country-notes_5aa6f0be/italy_fd32ef4f.html
- **[Fatto] INPS.** Nel 2025 la retribuzione media annua dei 21,0 milioni di dipendenti (esclusi agricoli e domestici) è di **27.649 euro**: +3,6% sul 2024 e +14,5% sul 2019, meno dei prezzi nello stesso periodo (INPS, XXV Rapporto annuale, tab. 1.29).
- **[Fatto] Lungo periodo.** Tra il 2000 e il 2025 i minimi tabellari dei 50 CCNL principali crescono del 61,2% nominale e calano dell'**1,3%** reale: **−5,9%** nei servizi privati, **+4,3%** nell'industria. Gli aggiornamenti dei minimi arrivano in media ogni **16 mesi** nel 2020-2025, contro 11 nel 2000-2004 (Banca d'Italia, QEF 1070, ottobre 2026). https://www.bancaditalia.it/pubblicazioni/qef/2026-1070/QEF_1070_26_IT.pdf

## 2. Rinnovi in ritardo e numero dei contratti

**Tensione contrattuale (ISTAT, Tabella 4; serie `02f_tensione_contrattuale`).**

| Settembre 2026 | Dipendenti in attesa | Mesi di attesa di chi aspetta | Mesi di attesa sul totale |
|---|---|---|---|
| Industria | 5,2% | 8,0 | 0,4 |
| Servizi privati | **16,5%** | **23,7** | 3,9 |
| Totale privato | 10,9% | 20,4 | 2,2 |
| Pubblica amministrazione | 49,3% | 21,0 | 10,4 |
| Totale economia | 19,2% (2,5 milioni) | 20,8 | 4,0 |

- **[Fatto]** A settembre 2025 aspettava il rinnovo il **43,1%** dei dipendenti (5,6 milioni), con 27,9 mesi di attesa. Nel pubblico, dopo oltre sette anni, la quota scende dal 100% al 49,3% grazie ai rinnovi 2025-2027. Senza nuovi rinnovi, la quota di contratti in vigore scenderebbe dal 78,5% al 73,2% a marzo 2027 (ISTAT, III trim. 2026). https://www.istat.it/wp-content/uploads/2026/10/Serie-storiche-SETTEMBRE-retribuzioni-2026.xlsx
- **[Fatto] Contratti privati scaduti nell'elenco ISTAT** (Tabella 3, elenco parziale): servizi socio-assistenziali delle cooperative (Legacoop e Uneba, scaduti a dicembre 2025, 2,1% del monte retributivo), legno, credito (ABI), pelli e cuoio, conciarie. Serie `02f_ccnl_vigenza_istat`.
- **[Fatto] Ritardi strutturali.** L'**86%** dei rinnovi del 2020-2025 arriva con almeno tre mesi di ritardo. La probabilità di un *una tantum* sale di circa un punto per ogni mese di ritardo (Banca d'Italia, QEF 1070). Secondo i dati CNEL ripresi dall'OCPI, a giugno 2025 la vacanza media dei CCNL scaduti era di 19 mesi, con **69,5 mesi** per istruzione e sanità private, 39,5 per i contratti plurisettoriali e 39,1 per il terziario.
- **[Fatto] Il caso estremo: pulizie e multiservizi.** Il CCNL Multiservizi, scaduto nel 2013, è stato rinnovato solo l'8 giugno 2021. Il rinnovo del 13 giugno 2025 (validità 2025-2028) porta circa **+215 euro** al mese a regime (+16,6% sui minimi), in otto tranche fino a marzo 2029.
- **[Fatto] Quanti contratti.** A giugno 2025 i CCNL depositati al CNEL sono **1.038**: 482 si applicano a meno di 100 addetti (OCPI). Secondo il XXVII Rapporto CNEL (aprile 2026) 626 contratti, il 72,4%, coprono lo **0,4%** dei dipendenti privati; 97 contratti con oltre 10.000 addetti ne coprono il **97,2%**. Ad aprile 2026 il CNEL ha riorganizzato l'archivio, indicando per ogni contratto imprese e lavoratori da Uniemens.
- **[Fatto] Contratti pirata.** Nel terziario e nel turismo i contratti firmati da sigle minori sono oltre 200 e riguardano circa **160.000 dipendenti** in 21.000 aziende. I due contratti ANPIT ne coprono 56.743 e 35.870, quello CNAI 15.174. Rispetto al CCNL Terziario si arriva fino a **quasi 8.000 euro** lordi l'anno in meno, con integrazione della malattia al 20-25% invece del 100% (Confcommercio-Faioli su archivio CNEL, 1/10/2025). Un esempio CNEL: circa **250 euro al mese** in meno per una cassiera di livello C2. https://www.confcommerciomilano.it/export/sites/unione/doc/news_comunicati/pdf/2025/Sintesi_stampa_dumping_contrattuale.pdf
- **[Fatto] Il contratto leader può essere esso stesso troppo basso.** Con le sentenze del 2/10/2023 (n. 27711, 27713, 27769) la Cassazione ha ritenuto che i minimi del CCNL Vigilanza privata e servizi fiduciari, firmato dai sindacati maggiori, potessero violare l'art. 36 Cost. I commenti citano paghe orarie lorde di 4,6-5,1 euro prima dei rinnovi del 2023-2024 (cifre da verificare sulle tabelle). https://www.questionegiustizia.it/data/doc/3646/_20231002_snciv-sl0-a2023-n27711-ts.pdf

## 3. Il DL 62/2026: che cosa c'è già e che cosa manca

Fonte: Camera, dossier n. 177 (testo del decreto); per il testo convertito, sintesi di stampa e OCPI. **Il testo coordinato in Gazzetta Ufficiale non l'ho letto: va verificato.**

| Contenuto | Stato | Rapporto con 02-C1 |
|---|---|---|
| TEC del CCNL comparativamente più rappresentativo come trattamento minimo nel privato; per i settori scoperti, il CCNL più connesso (art. 7, c. 1-4) | **legge** | Copre l'art. 2 di 02-C1 (che però vale anche per appalti e subappalti) |
| Incentivi all'assunzione solo a chi paga almeno il TEC (art. 7, c. 5; artt. 1 e 4) | legge | Nuovo; coerente con RA15 |
| Codice CNEL del contratto nella lettera di assunzione e in busta paga; incrocio delle banche dati per vigilanza e dumping (art. 11) | legge | Copre in gran parte l'art. 5, c. 2 di 02-C1 |
| Rapporto annuale CNEL sulle retribuzioni; indicatori di copertura e adeguatezza (artt. 8-9) | legge, decreto attuativo da adottare | Base per il KPI «dipendenti sotto il contratto di riferimento» di 02-C1 |
| Anticipo per i CCNL scaduti: nel testo originario il 30% dell'IPCA dopo 12 mesi; dopo la conversione, secondo la stampa, **il 50% dopo 9 mesi** (IPCA per money.it, IPCA-NEI per l'OCPI), solo per i contratti che scadono dopo la conversione | legge, **testo da verificare** | Nuovo: 02-C1 non lo prevede |
| Criteri di misura della rappresentatività | **mancano** (l'OCPI lo segnala) | Art. 3 di 02-C1: resta necessario |
| Soglia di garanzia quando il TEC del contratto leader è troppo basso | **manca** | Art. 4 di 02-C1: resta necessario |
| Più ispettori | **manca** | Art. 5, c. 1 di 02-C1: resta necessario |

**[Valutazione]** 02-C1 va riscritta come **completamento** del DL 62/2026 e non come legge nuova: misura della rappresentatività, soglia di garanzia, ispettori, estensione esplicita ad appalti e subappalti. La parte TEC dell'articolato oggi duplica una legge vigente. Il costo di 02-C1 (0,20 mld, soprattutto i 750 ispettori) non cambia molto; cambiano il testo e il KPI.

## 4. Lavoro povero: chi e perché

**Rischio di povertà di chi lavora, 18 anni e più (Eurostat EU-SILC 2025, redditi 2024; serie `02f_working_poor_tipo`).**

| | Italia | UE 27 |
|---|---|---|
| Occupati | **10,2%** | 8,3% |
| Uomini occupati | 11,7% | 9,0% |
| Donne occupate | 8,3% | 7,5% |
| Dipendenti | 7,9% | 6,5% |
| Dipendenti a termine | 14,1% | 12,9% |
| Dipendenti a tempo indeterminato | 6,8% | 5,2% |
| Occupati a tempo parziale | **16,2%** | 13,5% |
| Occupati a tempo pieno | 8,9% | 6,8% |
| Occupati indipendenti (`02_working_poor`) | **18,8%** | 19,7% |

- **[Fatto] La povertà di chi lavora si misura sulla famiglia.** Gli uomini risultano più poveri delle donne perché più spesso sono l'unico reddito di una famiglia numerosa. Il dato dice poco sulla paga di ciascuno. Tra i dipendenti a rischio di povertà, il 65% è a tempo indeterminato e il 56,3% lavora a tempo pieno; il 54,3% vive nel Mezzogiorno (ISTAT, audizione 2023, p. 11).
- **[Fatto] Bassa paga oraria: l'Italia è sotto la media UE.** Dipendenti sotto i 2/3 della retribuzione oraria mediana (imprese con 10 e più dipendenti, apprendisti esclusi): **8,8%** in Italia nel 2022, contro il 14,7% della UE e il 19,0% della Germania (Eurostat SES; serie `02f_low_wage_ses`). Con la definizione ISTAT, che conta anche gli apprendisti, la quota è il **10,7%** (soglia 8,9 euro). Il 10% meno pagato prende al massimo **8,8 euro l'ora**. I dipendenti a termine guadagnano all'ora il 24,6% in meno di quelli a tempo indeterminato (ISTAT, *Struttura delle retribuzioni 2022*). https://www.istat.it/wp-content/uploads/2025/01/REPORT_STRUTTURA_RETRIBUZIONI_2022.pdf
- **[Fatto] Bassa paga annua: un dipendente privato su tre.** Nel 2021 **4,6 milioni** di dipendenti privati extra-agricoli (il 30%) avevano una retribuzione annua sotto 12.093 euro, il 60% della mediana. Pesano la breve durata dei contratti e le poche ore, oltre alla paga oraria. Quasi metà è in alloggio e ristorazione, servizi alle imprese (agenzie interinali, pulizie) e servizi alla persona. Oltre il **40%** lavora in imprese con meno di 10 addetti (ISTAT, audizione 2023, p. 12-13, dati Uniemens).
- **[Fatto] Povertà di ore e di settimane (INPS 2025, tab. 1.29).**
  - Su 21,0 milioni di dipendenti, **9,44 milioni** lavorano tutto l'anno a tempo pieno (41.872 euro in media).
  - 5,52 milioni lavorano parte dell'anno a tempo pieno (19.388 euro) e 2,39 milioni tutto l'anno a tempo parziale (19.135 euro).
  - **3,70 milioni** lavorano parte dell'anno e a tempo parziale: **9.170 euro** in media, per 171 giornate retribuite.
- **[Fatto] Part-time involontario.** Nel 2025 il part-time è il 15,5% degli occupati 15-64 (27,9% tra le donne). Ma è involontario nel **51,0%** dei casi, contro il 17,8% nella UE: il 46,6% per le donne e il 65,9% per gli uomini. Nel 2019 era il 65,6% (Eurostat; serie `02f_part_time_involontario`). **[Stima]** Si tratta di circa **1,8-1,9 milioni** di persone che vorrebbero lavorare a tempo pieno (51% di circa 3,6-3,7 milioni di part-time).
- **[Fatto] I settori a paga bassa** (ISTAT 2019, quota di rapporti sotto 9 euro):
  - altre attività di servizi **59,6%**;
  - noleggio, agenzie di viaggio e servizi di supporto alle imprese, cioè pulizie, vigilanza e somministrazione: **32,9%**;
  - attività artistiche e di intrattenimento 28%;
  - alloggio e ristorazione 23,2%;
  - apprendisti 53,4%, operai 23,3%, sotto i 30 anni 29,2%, Sud 28,5%.

  Secondo i Conti nazionali la retribuzione per ora lavorata nel 2022 è di **7,6 euro** nel lavoro domestico e di 10,0 nell'agricoltura, comprese le ore irregolari. Il CCNL domestico va da 5,27 a 9,36 euro l'ora (ISTAT, audizione 2023, p. 17). Agricoltura e lavoro domestico **non sono nelle stime RACLI**.

## 5. Quante persone sotto una soglia oraria

- **[Fatto] ISTAT, dati 2019** (RACLI: settore privato extra-agricolo, 19,7 milioni di rapporti, 15,3 milioni di persone).
  - Sotto **9 euro** lordi l'ora: **3,6 milioni di rapporti** (18,2%), circa 3 milioni di persone. Portarli a 9 euro costerebbe 804 euro l'anno per rapporto, **2,8 miliardi** di monte salari.
  - Sotto **10 euro**: 6,0 milioni di rapporti (30,6%), 5,2 milioni di persone, **6,4 miliardi**.
  - I rapporti sotto 9 euro hanno in media 688 ore retribuite l'anno, contro 1.107: la paga oraria bassa si somma a poche ore. Il 39,2% di queste persone ha più di un rapporto di lavoro nell'anno.
- **[Stima] Che cosa vale oggi la soglia** (serie `02f_soglie_orarie`). L'indice ISTAT delle retribuzioni contrattuali orarie sale del **15,2%** tra la media del 2019 (98,5, ricostruita) e settembre 2026 (113,5).
  - I 9 euro del 2019 equivalgono a **10,37 euro** di oggi, i 10 euro a 11,52.
  - Se la distribuzione è cresciuta in modo uniforme, sotto 10,4 euro di oggi c'è ancora circa il **18% dei rapporti** (circa 3,6 milioni).
  - Una soglia di **9 euro nominali** nel 2026 vale circa 7,8 euro del 2019. Riguarda quindi meno del 18,2% dei rapporti: con l'SES 2022, rivalutato del +12% fino al 2026, sotto 9 euro resta meno del 10% dei dipendenti delle imprese con almeno 10 addetti.
  - **Ordine di grandezza** per il 2026: **1,5-2,5 milioni di rapporti** sotto 9 euro, più agricoltura e lavoro domestico, che sono esclusi. L'intervallo è largo e non pubblicato: va chiesto all'ISTAT (RACLI 2023-2024) o all'INPS.
- **[Fatto] Una cifra da non usare.** Un'agenzia attribuisce al Rapporto INPS 2026 il dato del «28% dei dipendenti sotto 9 euro». Nel rapporto (par. 1.4) non l'ho trovato, e la citazione è attribuita a un ex presidente dell'INPS: **non è verificato**.

## 6. Donne e madri

- **[Fatto] Differenziale orario di genere basso, ma non è una buona notizia.** Eurostat: **5,3%** nel 2024 (industria e servizi esclusa la PA), contro l'11,1% della UE (serie `02f_gender_pay_gap`). L'ISTAT trova il 15,9% nel comparto a controllo privato e il 16,6% tra i laureati (SES 2022). Il dato basso riflette la **selezione**: lavorano soprattutto le donne più istruite.
- **[Fatto] Penalità della maternità.** Sui dati INPS 1985-2018 dei dipendenti privati, 15 anni dopo la nascita la retribuzione annua delle madri è del **57%** più bassa di quella delle donne senza figli. La perdita viene soprattutto da meno settimane lavorate, non da una paga oraria più bassa (sintesi Bocconi; stima di 52 punti log in *Journal of Population Economics*). Un *working paper* INPS del 2025 trova che, contando le indennità di congedo, la penalità quasi sparisce nell'anno della nascita e si dimezza l'anno dopo, ma non si recupera più (sintesi, non letto per intero). https://www.inps.it/content/dam/inps-site/pdf/dati-analisi-bilanci/attivita-ricerca/visitinps-scholars/2025/WIP_95_BIASI_DE_PAOLA.pdf
- **[Fatto] Dimissioni convalidate.** Nel 2025 sono **59.770**, di cui **40.628** di madri (68%), il 98,1% dimissioni volontarie. Le madri indicano come motivo la mancanza di servizi nel **46,4%** dei casi e l'organizzazione del lavoro nel 32,6%. I padri indicano il passaggio ad altra azienda nel 62,3% dei casi (INL, *Relazione convalide 2025*). Erano 42.237 le madri nel 2024 e 44.188 nel 2023. https://www.ispettorato.gov.it/files/2026/06/RELAZIONE-CONVALIDE-2025-11-giugno-2026-.pdf
- **[Valutazione]** Per le madri il tema è il tempo e i servizi (02-C2), più che la paga oraria. Il part-time involontario e la rigidità degli orari sono il punto di contatto con questa nota.

## 7. Appalti, esternalizzazioni e cooperative

- **[Fatto] Regola vigente.** L'art. 11 del d.lgs. 36/2023 impone di applicare al personale degli appalti il CCNL del settore stipulato dalle organizzazioni comparativamente più rappresentative. Un contratto diverso è ammesso solo se le tutele economiche e normative sono «equivalenti» (c. 4), anche nei subappalti (art. 119). Il correttivo d.lgs. 209/2024 ha aggiunto l'allegato I.01 sul metodo di verifica: la stazione appaltante deve indicare il CCNL già negli atti iniziali. L'ANAC ha dato istruzioni operative con il comunicato n. 2 del 10/2/2026. Il contenzioso è ampio (es. TAR Brescia sul Multiservizi; Consiglio di Stato, sez. V, n. 5575/2026, non letta).
- **[Fatto] I settori più esternalizzati sono quelli a paga più bassa.** Pulizie, vigilanza e servizi di supporto (Ateco N): 32,9% dei rapporti sotto 9 euro nel 2019. I servizi socio-assistenziali delle cooperative sono pagati in gran parte dalla PA, e i loro CCNL (Legacoop, Uneba) sono **scaduti a dicembre 2025**.
- **[Valutazione]** Con l'art. 11 la regola sul contratto da applicare c'è già. Il punto debole è un altro: quando un CCNL si rinnova durante un appalto o un accreditamento, le tariffe pubbliche non si adeguano in automatico. Così la PA scarica sui rinnovi il proprio vincolo di bilancio. **Non ho trovato dati** su quanto spende la PA in servizi ad alta intensità di lavoro, né su quante persone lavorano negli appalti pubblici.

## 8. Tirocini extracurricolari

- **[Fatto]** Nel 2023 sono stati avviati **281.000** tirocini (−32.000 sul 2022, −75.000 sul 2019), 924.000 nel 2021-2023, ospitati da 286.000 imprese. Il settore con più imprese ospitanti è alloggio e ristorazione (20,2%) (INAPP, V Rapporto, novembre 2025).
- **[Fatto] Esiti.** Sei mesi dopo la fine, il **55,5%** ha un rapporto di lavoro e l'8,5% un nuovo tirocinio; per il **36%** non risulta nulla. Nei tirocini delle professioni non qualificate, che «non richiedono componente formativa», trova lavoro solo il **30,9%**. Nelle professioni intellettuali e tecniche la quota è del 66,8%. I tirocini di 4-6 mesi funzionano meglio (64,5%, con il 42,6% assunto dallo stesso datore).
- **[Fatto] Indennità.** Il minimo delle Linee guida Stato-Regioni del 2017 è di **300 euro** al mese; le Regioni fissano importi tra 300 e circa 800 euro. L'INAPP chiede di aggiornarlo e di ridurre le differenze tra territori. La proposta di direttiva UE sui tirocini (COM(2024) 132) è in discussione.
- **[Valutazione]** Il tirocinio senza formazione nelle mansioni non qualificate somiglia a lavoro a basso costo. Questo dato, più del numero totale, giustifica una stretta mirata.

## 9. Che cosa i dati non dicono

- **Nessuna cifra ufficiale recente su quanti sono sotto 9 o 10 euro.** L'ultima stima ISTAT è sui dati 2019; la mia rivalutazione suppone che tutta la distribuzione sia cresciuta come i minimi contrattuali. Non è vero per chi ha contratti scaduti o pirata, né per chi ha avuto aumenti aziendali. Il DL 62/2026 (artt. 8-11) crea le condizioni per misurarlo con il codice CNEL in Uniemens: il primo rapporto CNEL non è ancora uscito.
- **Quanti sono pagati sotto il TEC del contratto leader**, oggi illegale per l'art. 7: non lo sa nessuno. Le cifre sui contratti pirata (160.000 nel terziario e nel turismo) vengono da uno studio commissionato da un'associazione datoriale. Manca il resto dell'economia: logistica, vigilanza, multiservizi, cooperative.
- **Contratti scaduti da più di 2 anni**: l'ISTAT pubblica solo medie per settore (23,7 mesi nei servizi privati) e monitora 75 contratti circa, non i 1.038 del CNEL. La distribuzione per durata della vacanza esiste solo nei report semestrali CNEL, e l'ultimo che ho visto citato è di giugno 2025. Nell'elenco parziale ISTAT nessun contratto privato risulta scaduto da oltre 2 anni a settembre 2026; nella PA la Presidenza del Consiglio è a 57 mesi.
- **Lavoro povero e famiglia.** `ilc_iw01` misura il reddito familiare dell'anno precedente: confonde paga, ore, carichi familiari e trasferimenti. La serie per contratto a termine è molto volatile (dal 20,4% al 14,1% in un anno), segno di un campione piccolo.
- **Agricoltura, lavoro domestico e sommerso** restano fuori da RACLI e Uniemens, ma sono proprio i settori con le paghe più basse: 7,6 euro l'ora nel lavoro domestico, comprese le ore irregolari.
- **DL 62/2026 convertito.** Non ho letto il testo coordinato in Gazzetta Ufficiale. Restano da verificare: percentuale e indice dell'anticipo per i CCNL scaduti, contratti già scaduti inclusi o esclusi, numero della legge di conversione (L. 112/2026 secondo una fonte).
- **Appalti.** Non ho trovato una misura della spesa pubblica per servizi esternalizzati ad alta intensità di lavoro, né dei lavoratori coinvolti, né delle catene di subappalto.
- **Penalità della maternità.** Le stime vengono da studi su dati INPS fino al 2018; non ho trovato una stima della Banca d'Italia o dell'INPS su anni recenti. L'effetto del bonus madri non è valutato.
- **Effetti sull'occupazione** di una soglia o di minimi più alti: le simulazioni ISTAT sono statiche. Gli studi tedeschi, britannici e spagnoli trovano effetti piccoli sull'occupazione e grandi sulle ore. Non li ho verificati per questa nota.

## 10. Azioni candidate (ordini di grandezza)

Costi annui a regime per la finanza pubblica, **[Stima]** GovernAI da verificare. Il programma non ha margine, quindi le azioni sono regolatorie o si finanziano da sole.

**A. «Rinnovo puntuale»: completare l'art. 10 del DL 62/2026 senza toccare l'autonomia delle parti**
- L'anticipo automatico per i CCNL scaduti si applica anche ai contratti **già scaduti** all'entrata in vigore, se la conversione li ha esclusi (da verificare). Si ripete ogni 12 mesi di vacanza e diventa un acconto sul rinnovo.
- I regimi fiscali di favore sulle retribuzioni contrattuali valgono solo per i CCNL rinnovati entro 6-9 mesi dalla scadenza: l'imposta del 5% sugli aumenti contrattuali (manovra 2027) e la detassazione dei premi di risultato (L. 199/2025). La Banca d'Italia li descrive come in parte un differimento e come fonte di scalini.
- Costo: **≈0**; se meno contratti hanno diritto al regime agevolato, è un **risparmio** di 0-0,1 mld.
- Sovrapposizioni: DL 62/2026 art. 10; `fisco_aliquote.md` § 7 (regimi sostitutivi); FN04 nel menu delle coperture.
- **Scelta politica**: un anticipo per legge sui minimi contrattuali è un intervento sull'autonomia collettiva (art. 39 Cost.). Il governo uscente l'ha già fatto. GovernAI vuole rafforzarlo o lasciarlo così?

**B. Completare 02-C1 invece di duplicare il DL 62** (riscrittura della scheda, non una proposta nuova)
- Restano da fare:
  - i criteri di misura della rappresentatività (art. 3 di 02-C1);
  - la soglia oraria di garanzia, che scatta quando il TEC del contratto leader è sotto soglia. È il caso vigilanza della Cassazione 2023: il DL 62 non lo risolve;
  - l'estensione esplicita del TEC agli appalti e ai subappalti privati;
  - gli ispettori.
- Va tolto dall'articolato ciò che è già legge (TEC come minimo, codice CNEL, flussi di dati). Il KPI «dipendenti sotto il contratto di riferimento» si misura con il rapporto CNEL dell'art. 9 del DL 62.
- Costo: invariato rispetto a 02-C1 ESSENZIALE (**0,20 mld**).
- Copertura coerente con l'equità [Stima]:
  - i contributi recuperati sulle differenze retributive accertate. Se 160.000 dipendenti con contratto pirata risalgono di 1.500-3.000 euro l'anno, si hanno 0,24-0,48 mld di retribuzioni e **0,1-0,2 mld** tra contributi e IRPEF; contare solo la parte accertata;
  - RA15 (incentivi senza effetto aggiuntivo).
- **Scelta politica**: un valore di riferimento per la soglia di garanzia. 9 euro nominali: platea bassa, effetto simbolico. 10-10,5 euro, cioè i 9 euro del 2019 aggiornati: circa il 18% dei rapporti, effetto vero sulle micro-imprese del Sud.

**C. «Appalti che pagano il contratto»: adeguamento automatico delle tariffe pubbliche ai rinnovi**
- In appalti, concessioni e accreditamenti sociosanitari di servizi ad alta intensità di lavoro (pulizie, vigilanza, mense, servizi sociali e di cura), la parte «costo del lavoro» della tariffa si adegua automaticamente agli aumenti del CCNL leader. Oggi la revisione prezzi dell'art. 60 del d.lgs. 36/2023 usa indici generali.
- Le stazioni appaltanti pubblicano nella Banca dati nazionale dei contratti pubblici (BDNCP) il CCNL e il codice CNEL di appaltatori e subappaltatori.
- Il committente risponde in solido delle differenze rispetto al TEC lungo tutta la catena.
- Costo [Stima molto grezza]: per le cooperative sociali di tipo A, monte salari di 8-9 mld e circa due terzi pagati dalla PA. Un rinnovo del 5% riconosciuto in tariffa vale **0,2-0,3 mld** in tre anni per Comuni, ASL e Stato; per pulizie e vigilanza manca il dato. Non è una spesa nuova: è il costo dei rinnovi che oggi ricade su chi lavora.
- Finanziamento: dentro i fondi di parte corrente già destinati ai servizi (FSC, Fondo sanitario), con priorità nei riparti.
- Sovrapposizioni: 02-C1 (art. 2, c. 2); 12_pa_produttiva R12-1 (clausola sociale nelle esternalizzazioni); area 09 (appalti).
- **Scelta politica**: pagare di più i servizi esternalizzati, con meno servizi a parità di spesa, oppure accettare salari che restano indietro?

**D. «Tirocinio che forma, non che sostituisce»**
- Il tirocinio extracurricolare nelle professioni non qualificate è ammesso solo per persone svantaggiate o con un progetto formativo certificato dal soggetto promotore.
- Indennità minima nazionale di **500 euro** al mese (600 a tempo pieno), a carico dell'ospitante, con intesa in Conferenza Stato-Regioni.
- Tetto ai tirocinanti in rapporto ai dipendenti, con verifica automatica dalle comunicazioni obbligatorie.
- Divieto di tirocinio dopo un rapporto di lavoro nella stessa mansione.
- Costo pubblico: **≈0-0,05 mld**, solo per i tirocini pagati da GOL o dalle Regioni, finanziabili su FSE+.
- Sovrapposizioni: 02-C10 (il «primo lavoro con formazione» è l'alternativa per chi è lontano dal lavoro); 02-C9 (GOL); recepimento della direttiva UE sui tirocini.
- **Scelta politica**: un'indennità più alta riduce il numero di tirocini. GovernAI preferisce meno tirocini e migliori?

**E. «Part-time scelto»: diritto alle ore e meno part-time involontario**
- Chi è a tempo parziale ha la precedenza sulle ore e sui posti a tempo pieno nella stessa unità produttiva. Il datore che assume a tempo pieno nella stessa mansione deve prima offrire le ore a chi è part-time, e la risposta motivata è obbligatoria (Dir. 2019/1152, art. 12, oggi recepito in modo debole).
- Durata minima del part-time di **18 ore settimanali**, salvo richiesta della persona o studio. Il modello è la Francia, con 24 ore dal 2014 e deroghe per contratto. Fanno eccezione gli accordi del CCNL leader.
- Il datore che stabilizza a tempo pieno un part-time involontario può usare gli incentivi del DL 62/2026 a parità di spesa, senza nuovi fondi.
- Costo: **0**.
- Sovrapposizioni: 02-C2 (servizi e tempi per le madri); `fisco_aliquote.md` (OCSE: passare dal 67% al 100% delle ore costa il 44-46% in tasse e contributi, quindi conviene anche agire sul fisco della fascia 35-43 mila con 01-P9).
- **Scelta politica**: con una durata minima possono sparire alcuni posti di poche ore, soprattutto nel commercio e nelle pulizie. GovernAI accetta questo rischio?

## 11. Scelte politiche che i dati non risolvono

1. **Salario minimo legale o TEC contrattuale?** Il DL 62/2026 ha scelto il TEC. I dati dicono che il TEC basta quasi ovunque (97 contratti coprono il 97% dei dipendenti), ma non dove il contratto leader è basso: vigilanza fino al 2024, domestico, alcune cooperative. Serve o no una soglia legale di garanzia, e a quale livello: 9 euro, 10,4 euro (i 9 del 2019 aggiornati), oppure il 60% della mediana come nella direttiva UE?
2. **Quanto intervenire sui rinnovi.** Anticipo automatico (più certezza per chi lavora, meno incentivo a firmare presto) oppure incentivi fiscali solo ai rinnovi puntuali (premia le parti, ma usa la leva fiscale)?
3. **Chi paga i rinnovi nei servizi pubblici esternalizzati.** Più spesa corrente, oppure meno servizi, oppure salari che restano indietro.
4. **Ore contro posti.** Durata minima del part-time e stretta sui tirocini migliorano la qualità del lavoro ma possono ridurre i posti di pochissime ore. Quale peso dare all'occupazione rispetto alla dignità della singola posizione?
5. **Priorità tra problemi.** Il lavoro povero italiano è soprattutto un problema di ore, durata e famiglie monoreddito (`ilc_iw01`), più che di paga oraria (SES 8,8%). Allora la leva principale è il salario (02-C1) o lavoro e servizi (02-C2, 02-C4, part-time)? Il programma ha margine per una sola delle due in versione piena.

## 12. Fonti principali

- ISTAT, audizione sulle proposte di legge sul salario minimo, 12/7/2023: https://www.istat.it/it/files/2023/07/Audizione-Salario-minimo-12072023.pdf
- ISTAT, *La struttura delle retribuzioni in Italia, anno 2022*, 20/1/2025: https://www.istat.it/wp-content/uploads/2025/01/REPORT_STRUTTURA_RETRIBUZIONI_2022.pdf
- ISTAT, *Contratti collettivi e retribuzioni contrattuali*, luglio-settembre 2026 (30/10/2026), serie storiche: https://www.istat.it/wp-content/uploads/2026/10/Serie-storiche-SETTEMBRE-retribuzioni-2026.xlsx
- Banca d'Italia, Bovini, Nizzi e Basso, QEF 1070, ottobre 2026: https://www.bancaditalia.it/pubblicazioni/qef/2026-1070/QEF_1070_26_IT.pdf
- INPS, XXV Rapporto annuale, luglio 2026 (par. 1.4.2, tab. 1.29); audizione sul DL 62/2026, 13/5/2026: https://www.inps.it/content/dam/inps-site/pdf/inpscomunica/Audizione_INPS_DL_1%20Maggio_13_maggio%202026.pdf
- Camera dei deputati, dossier n. 177 sul DL 62/2026, 13/5/2026: https://documenti.camera.it/leg19/dossier/Pdf/NC0177.pdf
- OCPI, *Giusto salario: potenzialmente un cambiamento importante*, 2026: https://osservatoriocpi.unicatt.it/pubblicazioni/2026/giusto-salario-potenzialmente-un-cambiamento-importante.html
- money.it sul testo convertito del DL 62/2026: https://www.money.it/decreto-lavoro-2026-gazzetta-ufficiale-novita-con-emendamenti
- XXVII Rapporto CNEL, sintesi ItaliaOggi 22/4/2026: https://www.italiaoggi.it/economia-e-politica/attualita/rapporto-cnel-il-72-4-dei-contratti-collettivi-e-unillusione-copre-solo-lo-0-4-adk2bc19
- CNEL, relazione sul dumping contrattuale 2025: https://bollettinoadapt.it/wp-content/uploads/2025/01/RELAZIONE_DUMPING_CNEL_2025_GP-1.pdf ; Confcommercio-Faioli, 1/10/2025 (link sopra)
- Report CISL sulla contrattazione n. 3, aprile 2026: https://www.cisl.it/wp-content/uploads/2026/04/Report-Contrattazione-n3.pdf
- Cassazione, sez. lavoro, 2/10/2023 n. 27711: https://www.questionegiustizia.it/data/doc/3646/_20231002_snciv-sl0-a2023-n27711-ts.pdf
- INL, *Relazione sulle convalide 2025*, 11/6/2026 (link sopra)
- INAPP, *V Rapporto di monitoraggio nazionale sui tirocini extracurricolari*, novembre 2025: https://www.bollettinoadapt.it/wp-content/uploads/2025/12/INAPP_Chiozza-Senatore_V-Rapporto-monitoraggio-nazionale-Tirocini-extracurricolari_2025.pdf
- OCSE, *Employment Outlook 2026*, nota Italia (link sopra)
- Bocconi, sintesi sulla *child penalty* su dati INPS: https://www.unibocconi.it/en/news/how-child-leads-permanent-cut-mothers-salary ; INPS WorkINPS paper 95/2025 (link sopra)
- Eurostat: nama_10_fte, prc_hicp_aind, ilc_iw01, ilc_iw05, ilc_iw07, earn_ses_pub1s, lfsa_eppga, lfsa_eppgai, earn_gr_gpgr2 (URL API nel registro `_registro_02f.csv`)
