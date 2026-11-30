# Quanto guadagni conta per la casa: chi riesce a pagarla e a chi vanno i soldi pubblici per l'abitazione

*Nota di ricerca del 30 novembre 2026 per l'area 04 (casa). Bozza scritta da un agente AI, non rivista da una persona. Non rifà la proposta 04-P2 (ERP vuoti, Agenzie sociali per l'affitto, Fondo di garanzia per l'affitto sociale), la 02-C7 (Housing First), il lavoro sul catasto e sull'IMU di `benchmark/fisco_territori.md` (10b) né le coperture già scritte nel menu (SF01 e SF11 cedolare, SF09 detrazioni edilizie sulle seconde case, SF12 prima casa, SF13 catasto, FN03 mutuo). Dove le azioni candidate si sovrappongono lo dico.*

Script nuovo: `dati/script/04c_casa_redditi.py` (gira in circa un minuto). Serie in `dati/serie/`, registro `_registro_04c.csv`:
- scaricate in diretta: Eurostat EU-SILC (`04c_sovraccarico_quintili`, `04c_sovraccarico_poverta`, `04c_arretrati_affitto_mutuo`, `04c_arretrati_bollette`, `04c_sovraffollamento_quintili`, `04c_casa_fredda_poverta`, `04c_titolo_godimento_poverta`, `04c_quota_costo_abitativo`, `04c_quota_affitto`, `04c_poverta_dopo_casa`, `04c_eta_uscita_famiglia`, `04c_giovani_con_genitori`); BCE (`04c_tassi_mutui`); MEF-DF, dichiarazioni IRPEF 2024 per classe di reddito (`04c_df_agevolazioni_casa_classi`);
- calcolate dai microdati Banca d'Italia, Indagine sui bilanci delle famiglie (IBF) 2022: `04c_ibf_titolo_decili`, `04c_ibf_affittuari_sovraccarico`, `04c_ibf_costo_tetto_affitto`, `04c_ibf_agevolazioni_quintili`;
- calcolata con ipotesi dichiarate: `04c_spesa_casa_distribuzione`;
- trascritte: `04c_fondi_affitto`, `04c_sfratti`, `04c_cifre_trascritte`.

Il sovraccarico per titolo di godimento (Eurostat `ilc_lvho07c`) è già nella serie `04_sovraccarico_costo_abitativo_per_titolo` e non è ripetuto.

Legenda: **[Fatto]** dato ufficiale, testo normativo o risultato pubblicato; **[Stima]** calcolo GovernAI con ipotesi dichiarate; **[Valutazione]** giudizio.

---

## In breve

1. **[Stima] Lo Stato spende per la casa soprattutto attraverso le tasse, e queste vanno a chi guadagna di più.** Le agevolazioni fiscali per l'abitazione valgono circa **55,5 miliardi nel 2026** (Rapporto spese fiscali 2025, bonus edilizi IRPEF compresi). Ripartite come nelle dichiarazioni dei redditi, circa il **60% va al 20% dei contribuenti con più reddito** e circa l'**8% al 40% con meno reddito**. Senza i bonus edilizi le quote sono 50% e 13%. Il sostegno diretto a chi è in affitto vale **42 milioni** nel 2026: circa 1 euro ogni 1.300 di agevolazioni fiscali.
2. **[Fatto] Il Fondo per l'affitto è a zero da quattro anni.** Il fondo dell'art. 11 della L. 431/1998 aveva **330 milioni nel 2022** e **zero dal 2023 al 2026**. Il fondo per la morosità incolpevole è passato da 50 milioni (2021) a zero (2022-2024), poi a 10 (2025) e 22 (2026).
3. **[Fatto] Il problema dei costi della casa è quasi tutto nel quinto più povero.** Nel 2025 il **20,6%** delle persone del primo quintile di reddito spende per la casa oltre il 40% del reddito; nel secondo quintile il 3,0%, nel quinto lo 0,1%. La media UE del primo quintile è 25,8%. L'Italia sta meglio dell'UE perché il 77% vive in casa propria, non perché gli affitti siano bassi.
4. **[Stima] Nel quinto più povero metà delle famiglie in affitto è schiacciata dal canone.** Su circa **1,6 milioni di famiglie in affitto** del primo quintile, **527.000 pagano di solo canone più del 40% del reddito** e **830.000 più del 30%** (IBF 2022). Portare il canone al 35% del reddito per le famiglie in affitto dei due quinti più bassi costerebbe circa **1,1-1,5 miliardi l'anno** (euro 2022).
5. **[Fatto] Gli sfratti per morosità restano 27.000 l'anno.** Nel 2025 i provvedimenti di sfratto sono **37.122**: il 72% per morosità e **18.292** eseguiti con la forza pubblica. Sono meno del picco del 2014 (77.526), ma senza fondi per la morosità lo sfratto resta lo strumento principale.
6. **[Fatto] I giovani escono di casa quattro anni dopo la media UE.** In Italia si esce dalla famiglia d'origine a **30,2 anni** (UE 26,3). Tra i 25 e i 34 anni vive con i genitori il **50,7%** (UE 30,1%). Il Fondo prima casa Consap è ormai uno strumento per gli under 36: **93,5%** delle operazioni a inizio 2026 (stampa).

---

## 1. Chi non riesce a pagare la casa

### 1.1 Sovraccarico del costo abitativo per quintile di reddito (Eurostat `ilc_lvho07b`)

**[Fatto]** Quota di persone con costo abitativo (al netto dei sussidi per la casa) oltre il 40% del reddito disponibile.

| Quintile | IT 2010 | IT 2015 | IT 2019 | IT 2022 | IT 2025 | UE 2025 |
|---|---|---|---|---|---|---|
| 1° (più povero) | 30,0 | 32,9 | **34,9** | 24,0 | **20,6** | 25,8 |
| 2° | 5,3 | 5,8 | 5,3 | 5,7 | 3,0 | 6,9 |
| 3° | 1,9 | 2,8 | 2,5 | 2,4 | 1,2 | 3,1 |
| 4° | 0,9 | 1,2 | 0,6 | 0,8 | 0,3 | 1,5 |
| 5° | 0,4 | 0,3 | 0,1 | 0,1 | 0,1 | 0,5 |
| Totale | 7,7 | 8,6 | 8,7 | 6,6 | 5,0 | 7,6 |

**Lettura.** Il calo dal 2019 al 2022 (da 34,9% a 24,0% nel primo quintile) coincide con il Reddito di cittadinanza, la sua quota per l'affitto e i fondi affitto 2020-2022 (220, 210 e 330 milioni). Dopo il 2022 il dato è stabile intorno al 21%, nonostante la fine di quei fondi. Non è possibile attribuire il calo a una sola misura.

**[Fatto] Altre misure per condizione di povertà** (B_60 = persone sotto il 60% del reddito mediano; serie `04c_*`):

| Indicatore 2025 | IT sotto soglia | IT sopra soglia | UE sotto soglia |
|---|---|---|---|
| Sovraccarico oltre 40% (`ilc_lvho07a`) | 21,7 | 1,2 | 29,0 |
| Costo abitativo medio in % del reddito (`ilc_mded01`) | 28,6 | 10,8 | 36,3 |
| Affitto medio in % del reddito, solo affittuari (`ilc_mded02`) | 29,5 | 16,3 | 33,4 |
| Arretrati su affitto o mutuo (`ilc_mdes06`) | 5,6 (3,3 nel 2024) | 1,2 | 7,4 |
| Arretrati sulle bollette (`ilc_mdes07`) | **12,0** (9,6 nel 2024) | 4,5 | 16,8 |
| Casa non riscaldata adeguatamente (`ilc_mdes01`) | 20,9 | 5,8 | 19,6 |
| In affitto (`ilc_lvho02`) | 39,0 | 19,2 | 52,2 |

**[Fatto] Sovraffollamento per quintile (`ilc_lvho05q`).** Nel 2025 vive in una casa sovraffollata il **35,2%** del primo quintile e il 13,4% del quinto; nell'UE 28,5% e 8,2%. Qui l'Italia sta peggio dell'UE in tutti i quintili.

**[Fatto] Povertà dopo le spese per la casa (`ilc_li45`).** Il 27,3% delle persone è sotto il 60% del reddito mediano dopo aver pagato la casa (UE 29,4%); tra i minori il 33,1%.

### 1.2 Le famiglie in affitto, per reddito (IBF 2022, microdati)

**[Stima] Titolo di godimento per decile di reddito equivalente** (`04c_ibf_titolo_decili`): è in affitto il **32%** delle famiglie del decile più povero e il 29% del secondo, contro il 5-7% dei due decili più ricchi. Il 12% del decile più povero vive in una casa in uso gratuito, spesso di parenti.

**[Stima] Affittuari con canone pesante** (`04c_ibf_affittuari_sovraccarico`; solo il canone, senza condominio e bollette, sul reddito netto senza affitti figurativi; famiglie riportate ai 26,15 milioni di famiglie del 2022, Eurostat `lfst_hhnhtych`):

| Quintile | Famiglie in affitto | Canone mensile mediano | Canone/reddito mediano | Oltre il 30% | Oltre il 40% |
|---|---|---|---|---|---|
| 1° | 1.608.000 | 300 € | 29,7% | 51,6% (**830.000**) | 32,8% (**527.000**) |
| 2° | 1.072.000 | 350 € | 21,3% | 20,4% (219.000) | 7,8% (83.000) |
| 3° | 945.000 | 400 € | 22,0% | 20,2% (191.000) | 3,1% (30.000) |
| 4° | 560.000 | 465 € | 19,4% | 10,4% (58.000) | 4,1% (23.000) |
| 5° | 307.000 | 610 € | 14,7% | 5,5% | 0,0% |
| Totale | 4.492.000 | 400 € | 21,6% | 29,3% (1.316.000) | 14,8% (664.000) |

Il campione del quinto più ricco ha 157 famiglie in affitto: le quote alte vanno lette come ordini di grandezza.

### 1.3 Sfratti (Ministero dell'interno)

**[Fatto]** Serie `04c_sfratti` (dati del Ministero dell'interno, Ufficio centrale di statistica, nella tabella SICET 2001-2024 e, per il 2025, nell'articolo del Fatto Quotidiano del 7/10/2026):

| Anno | Provvedimenti | di cui morosità | % morosità | Richieste di esecuzione | Eseguiti con forza pubblica |
|---|---|---|---|---|---|
| 2014 | 77.526 | 69.250 | 89% | 150.076 | 36.083 |
| 2019 | 48.543 | 42.326 | 87% | 100.595 | 25.930 |
| 2020 | 32.500 | 27.988 | 86% | 22.841 | 5.270 (blocco Covid) |
| 2022 | 41.849 | 33.522 | 80% | 99.316 | 30.385 |
| 2024 | 40.158 | 30.041 | 75% | 81.054 | 21.337 |
| 2025 | 37.122 | 26.632 | 72% | 61.856 | 18.292 |

Nel 2025 i provvedimenti si concentrano in Lombardia (6.128), Lazio (5.693), Campania (3.649) e Piemonte (3.574); la sola provincia di Roma ne ha 4.793. Calabria, Molise, Basilicata e Valle d'Aosta sono sotto i 200, ma alcune province del Sud non comunicano dati completi.

### 1.4 Povertà energetica

**[Fatto]** Per l'OIPE le famiglie in povertà energetica sono **2,4 milioni nel 2024 (9,1%)**; meno di una su cinque riceve il bonus elettrico (stampa che cita il rapporto OIPE di dicembre 2025). Nel 2022 erano 2,0 milioni (7,7%): circa **600.000 in affitto**, metà in alloggi pubblici (Banca d'Italia, QEF 845/2024). La Banca d'Italia (QEF 1083/2026) indica l'indicatore m-LIHC come il più adatto: non c'è ancora una statistica ufficiale ISTAT.

---

## 2. Comprare casa da giovani

- **[Fatto] Età di uscita dalla famiglia** (`yth_demo_030`): 30,2 anni nel 2025 (uomini 30,9, donne 29,3), ferma dal 2015; UE 26,3.
- **[Fatto] Giovani che vivono con i genitori** (`ilc_lvps08`): 69,1% tra 18 e 34 anni (UE 49,8%); 50,7% tra 25 e 34 (UE 30,1%). Nel 2010 erano 61,4% e 45,2%.
- **[Fatto] Tassi sui nuovi mutui per la casa** (BCE MIR, `04c_tassi_mutui`): media 1,39% nel 2021, 4,20% nel 2023, 3,26% nel 2025, 3,61% a settembre 2026 (area euro 3,62%).
- **[Stima] Chi ha il mutuo** (IBF 2022, `04c_ibf_agevolazioni_quintili`): ha un mutuo sulla casa il 5,3% delle famiglie del primo quintile e il 19,4% del quinto. Il 57% dei mutui sulla casa è nei due quinti più ricchi.
- **[Fatto, stampa] Fondo di garanzia prima casa (Consap).** Nel 2025 garantisce **64.081 mutui** (71.298 nel 2024) per **8,13 miliardi**; **56.937** con la garanzia all'80%, riservata a chi ha ISEE fino a 40.000 euro e chiede più dell'80% del prezzo. Dal 2014 circa 544.000 domande accolte (circa 65 miliardi). Gli under 36 sono il 93,5% delle operazioni a inizio 2026. Il fondo è stato rifinanziato con 235,6 milioni nel 2025 e 276 nel 2026 (Camera dei deputati). Non ho trovato dati Consap ufficiali per reddito o per regione dei mutuatari: le cifre vengono da articoli che citano la relazione Consap.

---

## 3. A chi vanno i soldi pubblici per la casa

### 3.1 Quanto vale ogni voce (Rapporto spese fiscali 2025, costi 2026)

**[Fatto]**
- **Bonus edilizi**: 37,97 miliardi di IRPEF e 15,27 di IRES nel 2026, in calo a 27,48 e 6,77 nel 2027 e a 12,44 e 2,70 nel 2028. Sono rate decennali di lavori già fatti, Superbonus compreso.
- **Esenzione IMU sull'abitazione principale**: 5,60 miliardi.
- **Deduzione della rendita dell'abitazione principale**: 3,76 miliardi.
- **Cedolare secca**: 3,35 miliardi.
- **Prima casa**: registro al 2% 2,19 miliardi, catastale fissa 0,89.
- **Detrazione degli interessi del mutuo**: 1,38 miliardi (4,58 milioni di beneficiari, 302 euro medi).
- **Detrazioni per l'affitto dell'abitazione principale** (inquilini e giovani): 0,35 miliardi (1,75 milioni di beneficiari, 199 euro medi).

Sul lato della spesa diretta, nel 2026 ci sono: Fondo affitto 0; morosità incolpevole 22 milioni; fondo per genitori separati o divorziati in affitto 20 milioni; Piano casa 970 milioni nel 2026-2030 (DL 66/2026), che però finanzia alloggi e non famiglie (Camera dei deputati, *Politiche abitative*).

**[Fatto] Superbonus.** Per la Banca d'Italia (memoria al Senato, 22/4/2024) i crediti maturati nel 2021-2023 valgono quasi l'**8% del PIL**: 1% nel 2021, quasi 3% nel 2022, 3,7% nel 2023. Le relazioni tecniche prevedevano meno di 2 punti. Le irregolarità individuate valgono circa 15 miliardi. La Banca d'Italia (QEF 845/2024) giudica il Superbonus «regressivo», con l'attenuante della cessione del credito.

### 3.2 Chi riceve le detrazioni edilizie

- **[Fatto] Per reddito individuale** (MEF-DF, dichiarazioni 2024, anno d'imposta 2023, `04c_df_agevolazioni_casa_classi`). Le detrazioni edilizie usate in dichiarazione valgono 12,4 miliardi (recupero edilizio, risparmio energetico, arredo):
  - il **7,1%** dei contribuenti con più di 50.000 euro ne riceve il **39,4%**;
  - il **3,1%** sopra i 75.000 euro ne riceve il **24,8%**;
  - il 17,2% sopra i 35.000 euro ne riceve il 60,7%.
- **[Stima] Per famiglia** (IBF 2022). Ha usato almeno un'agevolazione per lavori sulla casa il **3,0%** delle famiglie del primo quintile e il **17,0%** del quinto. Il quinto più ricco è il **38%** delle famiglie che le usano, il più povero il **7%**.

### 3.3 La ripartizione complessiva (calcolo GovernAI, `04c_spesa_casa_distribuzione`)

**Metodo [Stima].**
- **Base del calcolo.** Ogni voce del Rapporto spese fiscali (costo 2026) è ripartita tra i contribuenti in ordine di reddito complessivo individuale. Dentro ogni classe si suppone una distribuzione uniforme.
- **Indicatore usato per ogni voce:**
  - bonus edilizi: le detrazioni edilizie dichiarate;
  - IMU: la rendita dell'abitazione principale dedotta;
  - deduzione IRPEF: la stessa rendita per l'aliquota marginale stimata;
  - cedolare: la base della cedolare per la differenza tra l'aliquota marginale stimata e il 21%;
  - mutuo: gli interessi dichiarati;
  - registro prima casa: in mancanza di dati, come il mutuo (ipotesi debole);
  - detrazioni per l'affitto: la sezione V del quadro RP.
- **Fondi diretti.** Si ipotizza che il 90% vada al 40% più povero.

| Voce | Costo 2026 (mln) | 40% più povero | 40-80% | 20% più ricco |
|---|---|---|---|---|
| Bonus edilizi IRPEF | 37.971 | 5,6% | 29,9% | **64,5%** |
| Esenzione IMU prima casa | 5.602 | 20,5% | 40,5% | 39,0% |
| Deduzione rendita abitazione principale | 3.763 | 10,0% | 38,7% | 51,3% |
| Cedolare secca | 3.354 | 1,8% | 11,6% | **86,6%** |
| Registro 2% e catastale prima casa (proxy) | 3.073 | 11,1% | 49,6% | 39,3% |
| Interessi del mutuo | 1.381 | 11,1% | 49,6% | 39,3% |
| Detrazioni per l'affitto | 348 | 41,2% | 57,3% | 1,5% |
| Fondi diretti (morosità, genitori separati) | 42 | 90% (ipotesi) | 10% | 0% |
| **Totale** | **55.533** | **7,9%** (4,4 mld) | 32,2% | **59,9%** (33,3 mld) |
| Totale senza bonus edilizi | 17.520 | 12,7% (2,2 mld) | 37,2% | 50,1% (8,8 mld) |

**Lettura [Valutazione].** Anche togliendo i bonus edilizi, che sono in gran parte rate di lavori già fatti, la spesa pubblica per la casa va per metà al quinto più ricco dei contribuenti. L'unica voce progressiva, le detrazioni per l'affitto, vale lo 0,6% del totale. Il risultato tiene anche se si cambia l'ordinamento: con le famiglie IBF al posto dei contribuenti, il quinto più ricco usa i bonus edilizi cinque volte più spesso del più povero.

---

## 4. Che cosa i dati non dicono

- **Contribuenti, non famiglie.** La ripartizione del par. 3.3 ordina i contribuenti per reddito individuale. Nel 40% più povero ci sono anche pensionati con la casa di proprietà e secondi percettori di famiglie agiate. Per le famiglie servirebbe un modello di microsimulazione che unisca dichiarazioni e ISEE: il MEF-DF lo ha, ma non pubblica i risultati per la casa.
- **I bonus ceduti non si vedono.** Le dichiarazioni mostrano solo le detrazioni usate in proprio (12,4 miliardi), non i crediti ceduti alle banche o lo sconto in fattura, cioè gran parte del Superbonus. Se la cessione ha davvero attenuato la regressività, come dice la Banca d'Italia, la quota del 64,5% al quinto più ricco è un tetto massimo per il Superbonus e una stima ragionevole per i bonus ordinari. Una distribuzione ufficiale del Superbonus per reddito non è pubblica.
- **Registro prima casa senza dati per reddito.** La ripartizione segue gli interessi sul mutuo: è l'ipotesi più debole della tabella.
- **Non è contato tutto il sostegno a chi è in affitto:**
  - la quota per l'affitto dell'Assegno di inclusione (fino a 3.360 euro l'anno), che non ha un costo separato pubblicato;
  - i fondi regionali e comunali (alcune Regioni, come il Lazio, hanno finanziato l'affitto con fondi propri nel 2025);
  - il sussidio implicito dell'edilizia pubblica (canoni ERP sotto il mercato), che non ha un costo annuo nazionale.

  Con queste voci la quota al 40% più povero salirebbe, probabilmente di qualche punto. È la lacuna più importante della nota.
- **IBF 2022.** È di quattro anni fa e ha 1.353 famiglie in affitto. Misura solo il canone, senza condominio e bollette (Eurostat li conta). Il significato delle singole domande DETRIMM1-7 sulle agevolazioni per lavori va verificato sul questionario 2022, che il sito della Banca d'Italia (trasferito al Portale delle statistiche a ottobre 2026) non mi ha permesso di scaricare. Uso solo «almeno una risposta sì». Non ho usato la domanda sul fondo di garanzia (FONDGAR), perché la codifica non è documentata.
- **EU-SILC 2025.** Per l'Italia i proprietari con mutuo passano dal 12,7% al 17,3% e gli affittuari a prezzo di mercato dal 16,0% al 13,6%, senza segnalazione di rottura di serie: è un salto da verificare con l'ISTAT prima di usarlo. In Italia il costo abitativo comprende gli interessi del mutuo ma non il capitale.
- **Fonti di seconda mano:**
  - Consap e OIPE 2024: articoli che citano i rapporti;
  - sfratti: dati ministeriali nella tabella SICET e, per il 2025, nel Fatto Quotidiano, perché il sito UCS rinnovato non restituisce il file;
  - fondi affitto e morosità per il 2019: non verificati.
- **Effetto sui prezzi.** Nessun dato qui dice quanto di un contributo all'affitto finirebbe nei canoni. La letteratura internazionale (Francia, Regno Unito) trova una traslazione dal 30% all'80% nei mercati rigidi.

---

## 5. Azioni candidate

| # | Azione | Contenuto | Costo (ordine di grandezza) | Copertura coerente con l'equità | Sovrapposizioni |
|---|---|---|---|---|---|
| 1 | **Affitto che non schiaccia** | Contributo all'affitto stabile, su ISEE, per chi è in affitto nei due quinti più bassi: paga la parte di canone sopra il 35% del reddito, con un tetto di 2.400 €/anno. Solo contratti registrati, con premio al canone concordato. Pagato da INPS con la piattaforma dell'Assegno unico e dell'ADI, senza bandi comunali | **1,1-1,3 mld/anno** (770.000 famiglie, circa 1.400 € medi; 1,10 mld in euro 2022 da `04c_ibf_costo_tetto_affitto`). PILOTA: soglia 40%, 0,85-1,0 mld | SF01 (cedolare libera dal 21 al 23%, 0,15-0,25) e SF11 (abolizione a canone libero, 0,6-1,1): la cedolare va all'87% al quinto più ricco. Parte della SF12 | 04-P2 (integrazione del canone nel Fondo di garanzia ASA: evitare il doppio contributo); 02-C4 e ADI (sottrarre la quota affitto ADI, che già copre parte del primo quintile) |
| 2 | **Bonus casa a misura di reddito** | Per i nuovi lavori dal 2028 l'aliquota delle detrazioni edilizie scende con il reddito oltre 50.000 € (per esempio 50% fino a 50.000, 36% fino a 75.000, 20% oltre). Per chi ha ISEE sotto 15.000 € e per i condomini con molti incapienti, contributo diretto al posto della detrazione, con priorità all'efficienza energetica | Saldo **positivo**: circa 0,1-0,2 mld di risparmio per ogni anno di lavori, che crescono di un decimo l'anno fino a 1-1,5 mld a regime. Il contributo per gli incapienti costa 0,2-0,4 mld | Si autofinanzia; il saldo può coprire l'azione 1 dal 2030 | SF09 (seconde case, già in 04-P2 art. 6): sommarle senza contare due volte. Va coordinata con il limite alle detrazioni oltre 75.000 € (art. 16-ter TUIR, L. 207/2024), di cui va verificato il perimetro, e con il Fondo sociale per il clima (03-P1) |
| 3 | **Prima della porta** | Fondo morosità incolpevole stabile a 100 mln, gestito con le Agenzie sociali di 04-P2 come garanzia e passaggio «da casa a casa». Obbligo per la prefettura di segnalare ai servizi sociali ogni sfratto per morosità prima dell'esecuzione | **0,08-0,1 mld/anno** in più dei 22 attuali (circa 10.000 casi l'anno a 6-8.000 €: ipotesi da verificare, non esiste un dato pubblico sull'arretrato medio) | SF12 (prima casa oltre 400.000 €, 0,2-0,4) | 04-P2 art. 4 (Fondo di garanzia per l'affitto sociale); DL 66/2026, che sposta già il fondo in un fondo rotativo MEF |
| 4 | **Prima casa ai giovani, non ai grandi acquisti** | Garanzia Consap all'80% resa permanente per under 36 con ISEE fino a 40.000 €; contributo all'anticipo di 10.000 € per ISEE sotto 25.000 € in comuni ad alta tensione abitativa | Garanzia già finanziata (276 mln nel 2026). Anticipo: **0,15-0,25 mld/anno** (15-25.000 famiglie) | FN03 (stop alla detrazione degli interessi per i nuovi mutui, il 39% va al quinto più ricco) e SF12 | 10_fisco_semplice (FN03 rinvia già all'area 04 per i giovani); 02-C10 e 02-C11 (giovani) |
| 5 | **Il conto della casa in chiaro** | Ogni anno MEF-DF e ISTAT pubblicano la distribuzione per decile di famiglie (ISEE e reddito) di tutta la spesa pubblica per la casa: spese fiscali, ADI quota affitto, ERP, fondi regionali. Statistica ufficiale sulla povertà energetica (m-LIHC) e microdati Consap per reddito e regione | < 0,005 mld | Nessuna | 01-P23 (statistica delle aliquote effettive): si può unire |

**[Valutazione]** Le azioni 1 e 2 vanno insieme. Riorientare la spesa fiscale per la casa dal quinto più ricco agli affittuari poveri è la misura più coerente con l'equità, ma il gettito dell'azione 2 arriva lentamente, perché le detrazioni sono in dieci rate. Nel 2027-2029 l'azione 1 si può coprire solo con la cedolare (SF01/SF11) o con la SF12. Le stesse coperture sono già usate da 04-P2 e da altre proposte: nel menu SPESE_FISCALI va controllato che non vengano spese due volte.

---

## 6. Scelte politiche che i dati non risolvono

1. **Proprietà o affitto.** Gli aiuti all'acquisto (garanzia, registro, mutuo) aiutano i giovani del ceto medio, mentre il contributo all'affitto aiuta i più poveri. I dati dicono chi riceve cosa, ma non quale delle due strade preferire.
2. **I bonus edilizi come politica del clima o della casa.** Se servono a ridurre le emissioni, conta il costo per tonnellata di CO2 risparmiata; se servono alla casa, conta chi li riceve. Le due logiche portano a regole diverse.
3. **Proprietari che affittano.** Togliere la cedolare a canone libero è progressivo (87% al quinto più ricco), ma può ridurre l'offerta o spingere verso il nero e gli affitti brevi. Quanto rischio accettare è una scelta politica.
4. **Traslazione.** Un contributo all'affitto in un mercato rigido può alzare i canoni. Si può accettare il rischio, legarlo al canone concordato o puntare prima sull'offerta (04-P2).
5. **ISEE o reddito.** L'ISEE conta il patrimonio ma esclude chi non lo chiede; il reddito fiscale è automatico ma ignora la casa di proprietà. Per l'azione 1 il progetto deve scegliere.
6. **Sfratti.** Sospendere l'esecuzione o accompagnare chi la subisce. I dati mostrano dove si concentrano (grandi città del Centro-Nord), non quanto pesare il diritto del proprietario rispetto a quello dell'inquilino.

---

## Fonti

- Eurostat, EU-SILC: `ilc_lvho07b`, `ilc_lvho07a`, `ilc_mdes06`, `ilc_mdes07`, `ilc_lvho05q`, `ilc_mdes01`, `ilc_lvho02`, `ilc_mded01`, `ilc_mded02`, `ilc_li45`, `yth_demo_030`, `ilc_lvps08`, `lfst_hhnhtych`: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/
- BCE, tassi bancari MIR: https://data-api.ecb.europa.eu/service/data/MIR/M.IT.B.A2C.AM.R.A.2250.EUR.N
- Banca d'Italia, IBF 2022, microdati: https://www.bancaditalia.it/statistiche/tematiche/indagini-famiglie-imprese/bilanci-famiglie/distribuzione-microdati/documenti/ind22_ascii.zip
- MEF-DF, statistiche dichiarazioni 2024, detrazioni e oneri per classe di reddito: https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?tree=2024AAPFTOT020802 (e 020902; tavola `cla_anno_calcolo_irpef_2024.csv`)
- MEF, Rapporto annuale spese fiscali 2025: https://www.mef.gov.it/export/sites/MEF/documenti-allegati/2025/RSF-2025-bis.pdf (copia in `dati/raw/01_mef_rapporto_spese_fiscali_2025.txt`)
- Camera dei deputati, *Politiche abitative*: https://temi.camera.it/leg19/temi/politiche-abitative.html
- Sfratti, serie storica 2001-2024 (dati Ministero dell'interno, tabella SICET): https://www.cisl.it/wp-content/uploads/2025/09/Sfratti-Italia-serie-storica-2001-24.pdf; 2025: https://www.ilfattoquotidiano.it/2026/10/07/sfratti-italia-2025-dati-notizie/8530411/
- Consap (stampa): https://m.dellevittorie.it/mutui-consap-2025-relazione-2026/ ; https://www.segugio.it/news-mutui/mutui-consap-crescono-i-finanziamenti-e-boom-tra-gli-under-36-00047911.asp
- Banca d'Italia, memoria Superbonus 22/4/2024: https://www.bancaditalia.it/pubblicazioni/memorie/memorie-2024/Memoria-22-aprile-2024-superbonus.pdf
- Banca d'Italia, QEF 845/2024 (efficienza energetica degli edifici): https://www.bancaditalia.it/pubblicazioni/qef/2024-0845/QEF_845_24_ITA.pdf ; QEF 1083/2026 (povertà energetica): https://www.bancaditalia.it/pubblicazioni/qef/2026-1083/index.html
- OIPE 2024 (stampa): https://www.milanofinanza.it/news/tanti-poveri-di-energia-2711261
- Larcinese, Rizzo e Secomandi, lavoce.info, 24/12/2021: https://lavoce.info/archives/91866/limpatto-sullequita-distributiva-della-revisione-irpef-e-del-superbonus/
