# Trasporti più equi: chi sei conta (disabilità, anziani, donne, bambini e ragazzi, giovani, chi non ha l'auto, pedoni e ciclisti, chi lavora fuori orario, braccianti; rispetto delle regole)

*Nota di ricerca GovernAI, area 04 (Infrastrutture e trasporti), 4 dicembre 2026. Bozza scritta da un agente AI, non rivista da una persona. Script: `dati/script/04g_trasporti_gruppi.py` (da `dati/script`: `PYTHONIOENCODING=utf-8 python 04g_trasporti_gruppi.py`). Serie: `dati/serie/04g_*.csv` (17 file), registro `_registro_04g.csv`. PDF ufficiali in `dati/raw/04g_*` (cartella ignorata da git).*
*Etichette: **[Fatto]** = numero letto da una fonte ufficiale o da uno studio; **[Stima]** = calcolo GovernAI sui dati, con le ipotesi scritte; **[Valutazione]** = giudizio.*

**Fonti lette.** Eurostat: morti sulle strade per età, sesso, utente, veicolo e strada (`tran_sf_roadus`, `tran_sf_roadve`, `tran_sf_roadro`, fino al 2024); modulo EU-SILC 2024 sul trasporto pubblico (`ilc_atst01-04`, `ilc_atst06`); mezzo principale e tempi verso lavoro e scuola, EU-SILC 2025 (`ilc_enevt_01`, `ilc_enevt_02`); chi non può permettersi un'auto (`ilc_mddu05b`, `hlth_dm110`); lavoro di sera e di notte (`lfsa_ewpnig`, `lfsa_ewpeve`). ISTAT-ACI, *Incidenti stradali 2025* (luglio 2026). ISTAT, *Percezione della sicurezza 2022-2023* (novembre 2024) e *Molestie sessuali 2015-2016* (2018). ISTAT, *Alunni con disabilità 2024-2025* (non contiene dati sul trasporto). RFI, comunicato FIABADAY 2026. MIT, *Relazione al Parlamento sul TPL 2023* (non contiene dati sull'accessibilità dei bus). INAIL, *Relazione annuale 2025*. Comune di Bologna, report Città 30 (via stampa). SIOPE via Facile.it e Codacons (multe). MIT e AGI (autovelox). Studi su zone 30, autovelox e multe legate al reddito (Finlandia, Svizzera, Galles, Londra, Cochrane). Direttiva (UE) 2024/2841.

**Non ripete:** 04-P3 (Fondo TPL, abbonamento unico, tariffa sociale per under 26 e ISEE basso: nel nucleo robusto ma fuori dal programma intermedio), 04-P6 (aree interne e trasporto a chiamata), 04-P9 (consegne in città), 02-C13 (caporalato e ispettori), 03-P6 e 03-P7 (energia), `benchmark/energia_gruppi.md` (leasing sociale dell'auto elettrica), `benchmark/casa_gruppi.md` (alloggi dei braccianti e degli studenti fuori sede), area giustizia (detenuti in uscita).

---

## In breve

1. **Sulle strade muore chi va a piedi o in bici, e chi è anziano.** Nel 2025 i morti sono stati **2.868** (−5,3%). Ma l'Italia è **20ª su 27** nella UE: 48,7 morti per milione di abitanti contro 43,4. Pedoni, ciclisti e due ruote sono il **53,3%** dei morti. I ciclisti morti sono saliti a **228** (+23%). Il costo sociale è di **18 mld €** l'anno, quasi l'1% del PIL. [Fatto, ISTAT-ACI]
2. **Il pedone che muore ha spesso più di 65 anni.** Nel 2024 il **61%** dei pedoni morti aveva più di 65 anni (288 su 470). Un over 65 rischia di morire da pedone **2,5 volte** più della media. Per milione di over 65 i pedoni morti sono 19,9 in Italia, 12,8 in Germania, 9,0 nei Paesi Bassi. Tra le donne over 65 morte sulla strada, **quasi una su due era a piedi** (118 su 257). [Fatto Eurostat; Stima]
3. **Molti anziani non escono proprio.** Nel 2025 il **9,8%** degli over 65 dice che non riesce a uscire di casa: è più del doppio della UE (4,4%). Tra le donne over 65 è il **13,2%** (UE 5,5%). Solo il 6% delle donne anziane usa il trasporto pubblico come mezzo principale, contro il 19% nella UE. [Fatto, EU-SILC] Sono circa **1,4 milioni di persone** [Stima].
4. **Il problema non è il prezzo del biglietto, è che il servizio non c'è o fa paura.** Chi non usa il trasporto pubblico dà come motivo il costo solo nell'**1,6%** dei casi (UE 3,4%). Gli orari pesano per il 14,6%. La paura pesa il **doppio della UE** (4,0% contro 2,0%), il **10,5%** tra gli over 65 e il **18,9%** tra gli anziani con disabilità. [Fatto, EU-SILC 2024]
5. **Chi ha una disabilità resta più spesso fermo.** L'**80%** delle persone con limitazioni non usa mai il trasporto pubblico (66% senza limitazioni; UE 57%). Le stazioni RFI accessibili sono **678, circa il 32%**, e solo 457 si usano senza assistenza. Le richieste di assistenza sono salite da 160.000 (2011) a oltre **480.000** (2025). [Fatto, EU-SILC e RFI]
6. **Le donne di sera rinunciano.** Il **19,5%** delle donne non esce di sera per paura, contro il 5,3% degli uomini. Le donne che hanno subito molestie fisiche le hanno subite soprattutto **sui mezzi pubblici o in stazione (27,9%)**: è l'ultimo dato disponibile, del 2015-2016. [Fatto, ISTAT]
7. **I giovani poveri arrivano a scuola o al lavoro peggio che nella UE.** Il **65%** dei 16-29enni a rischio di povertà raggiunge lavoro o scuola entro un'ora senza auto, contro l'**81%** nella UE: in Italia i giovani poveri stanno peggio degli altri giovani, in Europa meglio. [Fatto, EU-SILC 2025]
8. **Le regole contano, ma si controlla meno.** Nel 2025 le multe per comportamento sono calate del **13,3%**, quelle delle polizie locali del 17%. Dopo le sentenze sull'omologazione, il MIT ha omologato circa **3.150** autovelox su 4.000 censiti; **850** vanno spenti [fonte secondaria]. A Bologna, con il limite a 30, i morti sono scesi del **43,6%** in due anni (da 39 a 22) [fonte secondaria, report del Comune]. [Fatto]

[Valutazione] I due problemi più grandi sono **la strada che uccide i più deboli** (anziani a piedi, ciclisti, bambini) e **la casa da cui non si esce** (anziani, persone con disabilità, donne di sera). Il prezzo del biglietto conta poco. Contano offerta, orari, sicurezza percepita, marciapiedi e velocità.

---

## 1. Pedoni e ciclisti: chi muore sulla strada

- **[Fatto] Il quadro 2025** (ISTAT-ACI, *Incidenti stradali 2025*, https://www.istat.it/wp-content/uploads/2026/07/REPORT_INCIDENTI_STRADALI_2025.pdf; `04g_cifre_trascritte.csv`).
  - Morti 2.868, feriti 237.822 (+1,7%). Rispetto al 2019 i morti sono −9,6%: l'obiettivo UE è −50% entro il 2030.
  - Pedoni **419** (−10,9%), ciclisti 198 su bici normale (+20%) e 30 su bici elettrica (+50%), monopattini 25. Occupanti di auto 1.125, motociclisti 802.
  - Ogni 100 incidenti con un pedone investito muoiono **2,4** pedoni. Per chi è in auto il rapporto è 0,6: **quattro volte meno**.
  - I ciclisti non hanno fatto progressi dal 2019. I pedoni sono −21,5% dal 2019.
- **[Fatto] La strada urbana pesa di più che altrove.** Nel 2024 sulle strade urbane sono morte **1.301 persone, il 43%** del totale. Nella UE è il 38%, in Germania il 33% (Eurostat `tran_sf_roadro`; `04g_morti_strada_tipo_strada.csv`). Nel 2025 i morti urbani sono scesi a 1.209 (ISTAT).
- **[Fatto] Pedoni, confronto UE, 2024** (Eurostat `tran_sf_roadus`; [Stima] sul tasso, perché Eurostat pubblica il tasso solo per il totale: popolazione = morti totali / tasso):

  | | Pedoni morti per milione | Pedoni over 65 morti per milione di over 65 |
  |---|---|---|
  | Italia | **7,9** | **19,9** |
  | UE27 | 7,8 | 18,6 |
  | Francia | 6,4 | 14,8 |
  | Spagna | 6,6 | 16,8 |
  | Germania | 4,9 | 12,8 |
  | Paesi Bassi | 3,1 | 9,0 |

- **[Fatto] Ciclisti, 2024** (`tran_sf_roadve`, bici più bici elettriche): Italia 185 morti, **3,1 per milione**, come la Francia (3,2) e sotto la Germania (5,3) e i Paesi Bassi (9,6). [Valutazione] Il confronto per abitante inganna: in Italia si pedala molto meno (bici e micromobilità al 5,2% degli spostamenti, ISTAT). Per chilometro percorso il rischio è con ogni probabilità più alto, ma il dato sui chilometri in bici non c'è.
- **[Fatto] Città 30 a Bologna** (report del Comune del 27/1/2026, ripreso da ANSA e L'Adige: fonte secondaria, https://www.ladige.it/attualita/bologna-30-vittime-diminuite-del-43-6-e-709-incidenti-in-meno-hpm49gls). Biennio 2024-2025 contro 2022-2023: morti **da 39 a 22 (−43,6%)**, incidenti −12,5% (709 in meno), feriti −7,2%, codici rossi −22,2%, traffico −9%. Nel 2025 **9 morti su 12** sono avvenuti sulle strade rimaste a 50 km/h. I ciclisti coinvolti in incidenti sono +20%, con un uso della bici +19%. Il Comune stima 66 mln € di costi sociali evitati. Nel primo anno (2024) nessun pedone è morto, per la prima volta dal 1991; nel 2025 sono tornati i pedoni morti. [Valutazione] Il risultato va in una sola direzione, ma è un solo Comune e due anni: serve una valutazione indipendente con gruppo di confronto.

## 2. Anziani: cadere, rinunciare alla guida, restare a casa

- **[Fatto] Mortalità per età** (ISTAT-ACI 2025): il tasso più alto è tra gli **85-89 anni (90,4 per milione)**, poi 80-84 (82,8) e 20-24 (77,1). I morti tra 55 e 69 anni sono **+12,4%** rispetto al 2019. Tra le donne la classe con più morti è oltre i 75 anni.
- **[Fatto] Pedoni anziani** (Eurostat 2024): 288 dei 470 pedoni morti avevano più di 65 anni. [Stima] Il 61%, con un rischio 2,5 volte la media.
- **[Fatto] Chi non esce** (EU-SILC 2025, `ilc_enevt_01`; `04g_mezzo_principale.csv`). Over 65 che «non riescono a uscire di casa»:

  | | Italia | UE27 |
  |---|---|---|
  | Over 65, totale | **9,8%** | 4,4% |
  | Donne over 65 | **13,2%** | 5,5% |
  | Over 65 a rischio di povertà | 12,8% | 6,2% |

  Mezzo principale delle donne over 65: auto 49,5%, **a piedi 28,7%**, trasporto pubblico **6,0%** (UE 19,1%). [Stima] Gli over 65 che non escono sono circa **1,4 milioni** (9,8% di circa 14,4 milioni di over 65).
- **[Fatto] Paura e solitudine** (ISTAT, *Percezione della sicurezza 2022-2023*, https://www.istat.it/it/files//2024/11/Report_Percezione-della-sicurezza_2022-23.pdf). Il **59,2%** delle donne oltre 75 anni e il 39,2% degli uomini non esce mai da solo o non esce mai. Solo il 4,7% di loro dice che è per paura della criminalità: [Valutazione] il motivo è soprattutto salute, mobilità e mancanza di mezzi.
- **[Fatto] Auto e reddito.** Il **6,6%** degli over 75 non può permettersi un'auto (UE 4,3%); tra le donne over 75 l'8,3% (Eurostat `ilc_mddu05b`, 2025). Per i più giovani l'Italia sta meglio della UE (16-29 anni: 3,8% contro 7,6%).
- **[Fatto, fonte secondaria] Patente.** Gli automobilisti con 80 anni e più sarebbero quasi un milione (stima di un comparatore assicurativo sui preventivi RC auto, non ufficiale: https://www.avvenire.it/economia/motori/quasi-1-milione-di-over-80-al-volante-ma-guidare-da-anziani-costa-di-piu_101080). Il rinnovo oltre gli 80 anni è ogni 2 anni. [Valutazione] Chi smette di guidare in un comune senza autobus perde l'autonomia. Non esiste un dato pubblico su quanti rinunciano alla patente e cosa succede dopo.

## 3. Persone con disabilità

- **[Fatto] Uso del trasporto pubblico, 2024** (`ilc_atst03`; `04g_tpl_uso_disabilita.csv`). Non lo usa mai l'**79,9%** delle persone con limitazioni nelle attività (UE 56,5%) e il 66,3% di chi non ne ha. Tra i 16-29enni con limitazioni: 58,7% mai, contro 47,2% dei coetanei.
- **[Fatto] Perché non lo usano** (`ilc_atst04`, % di chi non lo usa regolarmente, più risposte possibili). Persone con limitazioni: accesso fisico difficile 6,3% (UE 8,2%); **sicurezza 15,7%** (UE 3,7%). Over 65 con limitazioni: **sicurezza 18,9%** (UE 4,7%). [Valutazione] Il valore italiano della «sicurezza» è anomalo rispetto agli altri Paesi. Può comprendere la paura di cadere o di non farcela, oltre a quella della criminalità: va chiesto a ISTAT come è stata tradotta la domanda prima di usarlo per una scelta.
- **[Fatto] Auto.** Il 7,2% delle persone con limitazioni gravi non può permettersi un'auto (UE 9,8%; `hlth_dm110`, 2025). In Italia la famiglia compensa con l'auto privata, dove la può pagare.
- **[Fatto] Treni e stazioni** (RFI, 4/10/2026, https://www.rfi.it/it/news-e-media/comunicati-stampa-e-news/2026/10/4/fiabaday-2026--rfi--salgono-a-678-le-stazioni-senza-barriere-arc.html). **678 stazioni accessibili, circa il 32%** del totale, dove passa l'81% dei viaggiatori. **457** si usano in autonomia. L'assistenza delle 16 Sale Blu copre **oltre 380 stazioni**. Le richieste di assistenza sono passate da 160.000 nel 2011 a **oltre 480.000** nel 2025. Il piano di riqualificazione riguarda 600 stazioni principali, senza una data finale nel comunicato. Per alcune tratte Trenitalia chiede un preavviso di 48 ore.
- **[Fatto] Regole UE.** Il regolamento (UE) 2021/782 sui diritti dei passeggeri ferroviari, applicato dal 7/6/2023, fissa un preavviso massimo di 24 ore per l'assistenza. Il regolamento (UE) 181/2011 vale per gli autobus a lunga percorrenza. La **direttiva (UE) 2024/2841** crea la Carta europea della disabilità e il **contrassegno europeo di parcheggio**: recepimento entro il 5/6/2027, applicazione dal 5/6/2028 (https://eur-lex.europa.eu/eli/dir/2024/2841/oj).
- **Dati mancanti.** Non c'è un dato nazionale sulla quota di autobus urbani con pedana o pianale ribassato (la Relazione MIT sul TPL non lo riporta), sul numero di contrassegni attivi e sugli abusi, sul trasporto scolastico degli alunni con disabilità (il report ISTAT 2024-2025 su 377.000 alunni non ne parla).

## 4. Donne: sicurezza di sera e spostamenti di cura

- **[Fatto] Paura** (ISTAT, *Percezione della sicurezza 2022-2023*). Donne insicure uscendo da sole di sera **16,4%** (uomini 7,4%). Donne che **non escono di sera per paura 19,5%** (uomini 5,3%). Il 23,3% evita strade o luoghi a rischio (uomini 16%). Il picco di insicurezza femminile è tra le ragazze di 14-24 anni.
- **[Fatto] Molestie sui mezzi** (ISTAT, *Le molestie e i ricatti sessuali 2015-2016*, https://www.istat.it/it/files/2018/02/statistica-report-MOLESTIE-SESSUALI-13-02-2018.pdf). Le donne hanno subito molestie fisiche soprattutto **su mezzi pubblici o in stazione (27,9%)**, poi in strada (16,1%). L'indagine 2022-2023 ha studiato solo le molestie sul lavoro: **non c'è un dato recente sui mezzi**.
- **[Fatto] La paura come motivo** (`ilc_atst02`, 2024). Tra chi non usa il trasporto pubblico regolarmente, la sicurezza è un motivo per il 5,1% delle donne (uomini 2,9%; donne UE 2,4%). Tra gli anziani soli il 10,5% (UE 3,4%).
- **[Fatto] Più a piedi, più col mezzo pubblico.** Le donne raggiungono lavoro o scuola entro un'ora senza auto più degli uomini (66,7% contro 61,5%, `ilc_enevt_02`, 2025). [Valutazione] Le donne dipendono di più dalle gambe e dal trasporto pubblico, e sono quelle che di sera ne hanno più paura. I percorsi di cura (scuola, medico, spesa, anziani) sono brevi e spezzati: servono fermate vicine, marciapiedi e corse frequenti fuori dall'ora di punta.
- **[Fatto] Morti.** Le donne sono il 19,8% dei morti sulla strada, ma il **40,6% dei pedoni** morti (ISTAT-ACI 2025).

## 5. Bambini e ragazzi

- **[Fatto]** Nel 2025 sono morti **33 bambini tra 0 e 14 anni** (29 nel 2024). I morti tra 0 e 4 anni sono passati da 8 a 14. I morti tra 15 e 17 anni sono +10,4% rispetto al 2019. ISTAT scrive che l'obiettivo «vision zero» per i bambini è ancora lontano, anche per l'uso scorretto dei seggiolini (ISTAT-ACI 2025). Nel 2024 i bambini morti erano soprattutto passeggeri (18 su 29), 7 pedoni (Eurostat).
- **[Fatto] Giovani e tempi.** Il 67,3% dei 16-29enni raggiunge lavoro o scuola entro un'ora senza auto, contro il **75,9%** nella UE. Tra i giovani a rischio di povertà il **65,1%** contro l'**80,6%** (`ilc_enevt_02`, 2025). Il 47% dei 16-29enni non usa mai il trasporto pubblico (UE 32%).
- **Trasporto scolastico.** Non c'è un dato nazionale su quanti studenti usano lo scuolabus o il bus di linea, né sui tempi verso le scuole superiori nei comuni piccoli. Il tema dei tempi di accesso alla scuola secondaria è già un obiettivo di 04-P6.
- **Studenti fuori sede:** la tariffa per gli under 26 è in 04-P3; gli alloggi in `casa_gruppi.md`. Non aggiungiamo azioni qui.

## 6. Chi non ha l'auto, chi è povero, chi lavora fuori orario

- **[Fatto] Il prezzo non è il primo ostacolo** (`ilc_atst02`, 2024). Tra chi non usa regolarmente il trasporto pubblico, il costo è un motivo per l'**1,6%** (UE 3,4%, Germania 8,0%), il 2,9% tra i poveri (UE 6,2%). Gli **orari** per il 14,6%, il **servizio assente** per il 6,0% (17,4% degli orari e 8,0% di servizio assente nelle aree rurali).
- **[Fatto] I poveri camminano.** Il 26% delle persone a rischio di povertà va soprattutto a piedi (UE 18,6%), l'11% usa il trasporto pubblico (UE 27%) (`ilc_enevt_01`, 2025). Il **10,5%** delle persone sotto la soglia di povertà non può permettersi un'auto (UE 16,5%).
- [Valutazione] Questo pesa sulla priorità di 04-P3. La tariffa sociale aiuta poco chi non ha un autobus all'ora giusta. Prima vengono l'offerta e gli orari, come dice già la scheda («prima l'offerta, poi la tariffa»). I dati sostengono la scelta di lasciare la tariffa sociale fuori dal programma intermedio.
- **[Fatto] Lavoro di sera e di notte** (Eurostat `lfsa_ewpnig`, `lfsa_ewpeve`, 2025). Lavora abitualmente di notte il 4,2% degli occupati 15-64 anni, di sera il 9,2%. [Stima] Circa **1,0 milione** di persone di notte e **2,2 milioni** di sera (su circa 24 milioni di occupati). Rider, logistica, sanità, pulizie, turni industriali.
- **[Fatto] Morti nel tragitto casa-lavoro:** **299** denunce di morte in itinere nel 2025 (INAIL, *Relazione annuale 2025*, serie `02g_inail_gruppi_2025`). Non c'è un dato pubblico sui rider morti in strada.

## 7. Braccianti e lavoratori stranieri

- **[Fatto]** Il 4 e il 6 agosto 2018, nel Foggiano, **16 braccianti** sono morti in due incidenti su furgoni che li riportavano dai campi. In uno viaggiavano in 14 su un mezzo omologato per 8 (Il Post, https://www.ilpost.it/2018/08/07/16-morti-in-48-ore/). Il trasporto verso i campi è una delle leve del caporalato: il caporale chiede soldi per il passaggio.
- **[Fatto, fonti regionali]** Esistono servizi gratuiti locali: navette della Regione Puglia per gli ospiti delle foresterie (convenzione per Torretta Antonacci), linee gratuite nel Lazio per chi ha un contratto regolare, due pulmini a Cassano all'Ionio con circa 80 braccianti al giorno (https://www.avvenire.it/attualita/raddoppia-il-pulmino-contro-il-caporalato_110449). Sono piccoli e non valutati.
- Le vittime di caporalato accertate e gli ispettori sono in **02-C13** e in `benchmark/lavoro_gruppi.md`; gli alloggi in `casa_gruppi.md`. **Dato mancante:** non esiste una statistica sui braccianti morti o feriti in strada (né ISTAT né INAIL li separano).

## 8. Rispetto delle regole: controlli, multe, chi paga

- **[Fatto] Meno controlli** (ISTAT-ACI 2025, prospetto 10). Le contravvenzioni alle norme di comportamento di Polizia stradale, Carabinieri e polizie locali dei capoluoghi sono **−13,3%** sul 2024 e −10,1% sul 2019. Le polizie locali, che fanno l'80% delle multe, sono a **−17%**. La velocità è il 37% delle contravvenzioni (−10,3% per le polizie locali; +21,9% per la Polizia stradale). Distrazione, precedenza, velocità e manovre irregolari causano il 43,1% degli incidenti.
- **[Fatto, fonte secondaria] Autovelox.** La Cassazione (ordinanza 10505/2024) ha distinto approvazione e omologazione e ha aperto il contenzioso. Il MIT ha censito i dispositivi (elenco su velox.mit.gov.it dal 30/11/2025) e con il decreto di omologazione del 2026 ne ha omologati circa **3.150 su 4.000**, mentre **850** vanno spenti (AGI, 11/7/2026, https://www.agi.it/cronaca/news/2026-07-11/automibilisti-autovelox-multe-omologazione-37980736/amp/). Le cifre cambiano tra le fonti di stampa e vanno verificate sul decreto.
- **[Fatto, fonte secondaria] Quanto incassano i Comuni.** Le sanzioni del Codice della strada hanno portato ai Comuni **1,77 mld € nel 2025** (Facile.it su SIOPE); 1,89 mld per tutti gli enti locali (Codacons su SIOPE). [Stima] Circa **30 € per abitante**. Il Codice (art. 208 e art. 142) vincola già una parte degli incassi alla sicurezza stradale.
- **[Valutazione] Chi paga.** La multa ha un importo fisso. Per chi ha un reddito basso pesa molto, per chi ha un reddito alto quasi niente: per il secondo non è un deterrente. L'art. 11 della legge 689/1981 e l'art. 195 del Codice della strada già chiedono di tenere conto delle «condizioni economiche», ma solo tra il minimo e il massimo, e quasi tutte le multe si pagano in misura ridotta, cioè fissa.
- **[Fatto] La riforma del Codice** (legge 177/2024) ha inasprito le sanzioni per telefono alla guida, alcol, droghe e monopattini. ISTAT segnala più multe per i monopattini (oltre il triplo nei capoluoghi) e per le cinture.

---

## Cosa funziona altrove

| Misura | Dove | Risultato | Fonte |
|---|---|---|---|
| Multe in proporzione al reddito | Finlandia, dal 1921 | Un «giorno-multa» vale 1/60 del reddito netto mensile meno 255 €, minimo 6 €; da 1 a 120 giorni-multa secondo la gravità. Gli eccessi lievi restano a importo fisso | https://www.oikeus.fi/?p=958 ; https://www.minilex.fi/a/päiväsakko |
| Multe in proporzione al reddito | Svizzera, Codice penale art. 34 | Fino a 180 aliquote giornaliere, fino a 3.000 CHF l'una, per i reati stradali gravi | https://www.fedlex.admin.ch/eli/cc/54/757_781_799/it#art_34 |
| Limite urbano generale a 30 | Galles, 20 mph dal 17/9/2023 | Aprile-giugno 2026 contro lo stesso trimestre 2023: collisioni −37%, feriti −35% sulle strade a 20 e 30 mph. Il Senedd avverte che i dati sono di breve periodo; la misura resta contestata | https://gov.wales/written-statement-provisional-police-recorded-road-collisions-and-casualties-wales-april-june-2026 ; https://research.senedd.wales/research-articles/what-impact-has-20mph-had-on-road-safety-in-wales/ |
| Zone 30 di quartiere | Londra, 1986-2006 | Vittime −41,9% nelle zone, senza spostare gli incidenti nelle strade vicine | Grundy e altri, BMJ 2009, https://www.bmj.com/content/339/bmj.b4469 |
| Autovelox | Revisione Cochrane, 35 studi | Morti e feriti gravi −11% / −44% nelle aree controllate | Wilson e altri, 2010, https://www.cochranelibrary.com/cdsr/doi/10.1002/14651858.CD004607.pub4/full |
| Città 30 | Bologna, dal 2024 | Morti −43,6% nel biennio; i morti 2025 soprattutto sulle strade rimaste a 50 | Comune di Bologna via ANSA (secondaria) |
| Contrassegno unico | UE, direttiva 2024/2841 | Contrassegno di parcheggio valido in tutta l'UE dal 2028 | https://eur-lex.europa.eu/eli/dir/2024/2841/oj |
| Trasporto gratuito dei braccianti | Lazio, Puglia, Calabria | Servizi locali per chi ha un contratto regolare; nessuna valutazione | Avvenire; Regione Puglia |

`04g_cosa_funziona.csv` riporta le stesse righe con le fonti.

---

## Azioni candidate

Tutti i costi sono **[Stima]**, ordini di grandezza. Le azioni sono soprattutto **regole** e **spese piccole**, pagate in gran parte con gli incassi delle multe che la legge già vincola alla sicurezza.

| # | Azione | Che cosa cambia | Costo l'anno | Chi paga e copertura | Strumento | UE e Costituzione | Sovrapposizioni |
|---|---|---|---|---|---|---|---|
| 1 | **Strade che non uccidono: 30 di regola dove si vive** | Nei centri abitati il limite generale diventa 30 km/h sulle strade locali e residenziali. Il Comune può tenere 50 sugli assi principali con una delibera motivata. Ogni Comune sopra 30.000 abitanti pubblica ogni anno dove muoiono pedoni e ciclisti e mette lì attraversamenti rialzati, marciapiedi e illuminazione. Fondo di avvio per i Comuni sotto 30.000 abitanti. [Stima] Con un effetto pari a metà di quello di Bologna su metà dei morti urbani: circa **150 morti in meno l'anno** | 0,05-0,10 mld (fondo per opere piccole, 3 anni) | Comuni; copertura: la quota già vincolata dei proventi delle multe (art. 208), circa 1,8 mld l'anno, più RIALLOCAZIONE per i Comuni piccoli | Modifica degli artt. 142 e 7 del Codice della strada; decreto MIT sui criteri; si supera la direttiva MIT del 2024 sui limiti urbani (da verificare) | Codice della strada: competenza statale; art. 118 Cost. per le scelte dei Comuni; artt. 2 e 32 Cost. (vita e salute). Nessun vincolo UE | 04-P9 (zone a emissioni zero per le merci, stesse città) |
| 2 | **Multe che pesano uguale per tutti** | Per gli eccessi di velocità oltre 40 km/h, la guida col telefono recidiva e il passaggio col rosso, la multa si calcola in «quote giornaliere»: numero di quote secondo la gravità, valore della quota secondo il reddito (dato dell'Agenzia delle entrate, con una quota minima). Gli eccessi lievi restano a importo fisso. Disegno a **gettito invariato**: chi ha meno paga meno di oggi, chi ha di più paga di più | 0,01-0,02 mld (collegamento con l'Agenzia delle entrate, PagoPA) | Il sistema si paga da solo; gettito neutro | Modifica degli artt. 142, 195 e 202 del Codice della strada e dell'art. 11 L. 689/1981 | Art. 3 Cost. (uguaglianza sostanziale) e art. 27 (proporzionalità). Serve una base di legge per i dati fiscali (GDPR, art. 6). Le multe agli stranieri restano a importo fisso (direttiva UE sullo scambio di informazioni sulle infrazioni) | Nessuna |
| 3 | **Autovelox dove si muore, incassi dove si cura** | Gli apparecchi fissi si mettono solo dove i dati mostrano incidenti, con elenco pubblico e motivazione. Gli incassi da velocità vanno in un conto separato del Comune e si spendono per marciapiedi, attraversamenti e controlli, con rendiconto pubblico. Una parte delle polizie locali fa controlli mobili casuali. Si chiude in fretta l'omologazione per non lasciare Comuni senza controlli | 0 (regole e trasparenza) | — | Decreto MIT; modifica dell'art. 142, comma 12-bis, del Codice della strada | Competenza statale; nessun vincolo UE | Azione 1 (stessi fondi) |
| 4 | **Viaggiare con una disabilità, misurato** | Assistenza in stazione con preavviso massimo di 12 ore e senza preavviso nelle stazioni sopra una soglia di frequentazione; stazioni usabili in autonomia da 457 a 700 a fine legislatura, dentro il contratto di programma RFI. I contratti di servizio TPL pubblicano la quota di mezzi accessibili e di fermate con pedana usabile. **Contrassegno digitale unico** collegato alla piattaforma nazionale, recependo in anticipo la direttiva 2024/2841. Il **trasporto scolastico degli alunni con disabilità** entra tra i LEP con un costo standard | 0,06-0,10 mld correnti (personale di assistenza, dati); gli investimenti nelle stazioni sono nel contratto di programma RFI | Stato (RFI), Regioni (contratti TPL); copertura: contratto di programma già finanziato, Fondo TPL; per i LEP scolastici il Fondo di 04-P5 | Contratto di programma RFI; decreto MIT e delibera ART sugli standard; legge di recepimento della direttiva 2024/2841 | Reg. (UE) 2021/782 e 181/2011; direttiva 2024/2841; Convenzione ONU sui diritti delle persone con disabilità (art. 9); artt. 3 e 117, comma 2, lett. m) Cost. | 04-P5 (LEP: trasporto scolastico disabili già citato), 04-P3 (Fondo TPL) |
| 5 | **Uscire di casa a 80 anni** | Per gli over 75 senza auto e per le persone con disabilità grave: **trasporto a chiamata e taxi sociale** con un budget annuo legato all'ISEE, prenotabile per medico, spesa e servizi. Chi restituisce la patente dopo i 75 anni riceve 3 anni di trasporto pubblico gratuito e il budget di trasporto a chiamata. I Comuni sopra 50.000 abitanti fanno un piano marciapiedi e panchine sui percorsi verso ambulatori, farmacie e mercati | 0,15-0,30 mld [Stima: 200.000-300.000 persone × 700-1.000 € l'anno] | Comuni e ambiti sociali; copertura: RIALLOCAZIONE, Fondo per la non autosufficienza per la parte sociale, quota dei proventi delle multe per i marciapiedi | Legge di bilancio; intesa in Conferenza unificata | Art. 38 Cost.; nessun aiuto di Stato (servizio sociale) | 04-P6 (trasporto a chiamata nelle aree interne: questa azione vale nelle città e nei comuni non SNAI), area sanità (assistenza domiciliare) |
| 6 | **La sera si torna a casa** | Sulle corse serali e notturne degli autobus, **discesa tra due fermate su richiesta** (modelli «Entre deux arrêts» di Montréal e «Request Stop» di Toronto) per chiunque la chieda. Audit di sicurezza (luce, visibilità, telecamere, presidio) delle fermate e stazioni più usate di sera, fatto con le utenti. Le città metropolitane garantiscono almeno una rete notturna sulle linee verso ospedali, poli logistici e zone industriali, utile anche a chi lavora di notte (circa 1 milione di persone). ISTAT ripete la domanda sulle molestie nei mezzi | 0,05-0,08 mld (audit e luce una volta; corse notturne aggiuntive) | Comuni e aziende TPL; copertura: Fondo TPL riparto su posti-km (04-P3), RIALLOCAZIONE | Contratti di servizio; decreto MIT; programma statistico nazionale | Art. 3 Cost.; nessun vincolo UE | 04-P3 (Fondo TPL); area pari opportunità |
| 7 | **Nessun bracciante sul furgone del caporale** | Nei 10 distretti agricoli con più lavoro stagionale (Capitanata, Agro Pontino, Piana di Gioia Tauro, Ragusa, Saluzzo e altri), servizio di trasporto gratuito dalle foresterie e dai paesi ai campi, prenotato dalle imprese della Rete del lavoro agricolo di qualità o dai centri per l'impiego. Controlli stradali mirati sui furgoni sovraffollati nei mesi di raccolta, con segnalazione all'INL | 0,02-0,04 mld | Regioni; copertura: fondi europei per l'inclusione (FSE+, FAMI), contributo delle imprese che usano il servizio | Piano triennale contro il caporalato; accordi Regione-prefettura | Art. 36 Cost.; FSE+ compatibile | 02-C13 (ispettori e intermediari con licenza), `casa_gruppi.md` (alloggi) |
| 8 | **Strade scolastiche** | Davanti alle scuole primarie e medie, chiusura al traffico a entrata e uscita dove la strada lo consente, attraversamenti rialzati e Pedibus. Campagna e controlli sui seggiolini (33 bambini morti nel 2025) | 0,02-0,03 mld | Comuni; copertura: quota vincolata dei proventi delle multe | Modifica dell'art. 7 del Codice della strada per rendere semplice la chiusura temporanea | Nessun vincolo | 04-P6 (scuole nelle aree interne) |

**Ordine di grandezza complessivo** [Stima]: **0,3-0,6 mld l'anno**, di cui circa la metà dentro risorse già vincolate (proventi delle multe, contratto di programma RFI, Fondo TPL). Le azioni 2 e 3 sono a costo quasi zero.

**Modifiche a schede esistenti, senza nuove azioni:**
- **04-P3:** fra gli indicatori aggiungere la quota di chi non usa il trasporto pubblico per orari, servizio assente o paura (EU-SILC 2024: 14,6%, 6,0% e 4,0%) e il dato sui giovani poveri che raggiungono scuola e lavoro entro un'ora (65,1%, UE 80,6%). Il riparto «posti-km e puntualità» va completato con un peso per le corse serali.
- **04-P6:** il trasporto a chiamata deve servire anche gli over 75 senza patente e le persone con disabilità, con un obiettivo misurato.
- **04-P5:** il trasporto scolastico degli alunni con disabilità ha bisogno prima di tutto di un dato: quanti lo chiedono e quanti lo ricevono.

## Scelte politiche aperte [Valutazione]

1. **30 all'ora: regola generale o eccezione?** Il 30 di regola salva vite (Bologna, Galles, Londra) ma allunga i tempi in auto ed è impopolare all'inizio. Opzioni: (a) 30 come regola nei centri abitati, 50 solo sugli assi motivati; (b) 30 solo nelle zone residenziali e davanti alle scuole; (c) libertà piena dei Comuni, con i soli dati pubblici sugli incidenti.
2. **Multe uguali o multe giuste?** La multa fissa è semplice e uguale per tutti nell'importo, ma non nel peso. Opzioni: (a) quote giornaliere solo per le infrazioni gravi, a gettito invariato; (b) quote giornaliere per tutte le infrazioni di velocità; (c) importo fisso con sconto per ISEE basso e nessun aumento per i redditi alti.
3. **A chi vanno gli incassi degli autovelox?** Se l'incasso resta al Comune che controlla, c'è il sospetto del «fare cassa» e il calo dei controlli quando i ricorsi aumentano. Opzioni: (a) incasso al Comune con vincolo di spesa e rendiconto (azione 3); (b) incasso a un fondo regionale per la sicurezza stradale, ripartito per morti e feriti; (c) incasso allo Stato, con controlli fatti da Polizia stradale e polizie locali insieme.
4. **Anziani al volante: più controlli o più alternative?** Visite più severe dopo gli 80 anni riducono il rischio, ma chi smette di guidare senza un'alternativa resta in casa (già oggi il 13,2% delle donne over 65). Opzioni: (a) rinnovo più severo con l'alternativa garantita (azione 5); (b) nessun cambiamento sulla patente, solo l'alternativa; (c) patente con limiti (di giorno, nel proprio comune) invece del ritiro.

## Dati mancanti

- **Accessibilità dei mezzi:** quota di autobus urbani ed extraurbani con pedana o pianale ribassato, e di fermate accessibili. Né la Relazione MIT sul TPL né l'ART la pubblicano in modo completo.
- **Assistenza in stazione:** richieste respinte o non soddisfatte, ritardi, stazioni che richiedono 48 ore di preavviso.
- **Contrassegni disabili:** numero di contrassegni attivi, posti riservati, abusi accertati.
- **Trasporto scolastico:** studenti trasportati, tempi verso le scuole superiori, alunni con disabilità che chiedono e non ricevono il trasporto.
- **Molestie sui mezzi pubblici:** l'ultimo dato ISTAT è del 2015-2016. La domanda «sicurezza» di EU-SILC 2024 va chiarita con ISTAT (valori italiani molto più alti degli altri Paesi).
- **Anziani e patente:** patenti attive per età (il dato esiste nell'archivio della Motorizzazione ma non è pubblicato per età), rinunce, cosa succede dopo.
- **Rider e lavoratori delle consegne:** morti e feriti in strada non sono separati né da ISTAT né da INAIL.
- **Braccianti:** morti e feriti nel tragitto verso i campi non sono separati.
- **Ciclisti:** chilometri percorsi in bici, per calcolare il rischio per chilometro.
- **Multe:** importi pagati per fascia di reddito, ricorsi accolti, quota di multe non pagate. SIOPE dà solo gli incassi totali per ente.
- **Città 30:** il report del Comune di Bologna non è stato letto in originale; manca una valutazione indipendente con gruppo di confronto.
- **Eurostat** si ferma al 2024 per i morti per utente ed età; il 2025 è solo nel rapporto ISTAT-ACI.

## Fonti

**Dati statistici**
- Eurostat, `tran_sf_roadus`, `tran_sf_roadve`, `tran_sf_roadro`: https://ec.europa.eu/eurostat/databrowser/view/tran_sf_roadus/default/table
- Eurostat, EU-SILC modulo 2024 sul trasporto pubblico `ilc_atst01`-`ilc_atst06`: https://ec.europa.eu/eurostat/databrowser/view/ilc_atst02/default/table
- Eurostat, EU-SILC 2025 `ilc_enevt_01`, `ilc_enevt_02`: https://ec.europa.eu/eurostat/databrowser/view/ilc_enevt_01/default/table
- Eurostat, `ilc_mddu05b`, `hlth_dm110`, `lfsa_ewpnig`, `lfsa_ewpeve` (URL API nel registro `_registro_04g.csv`)
- ISTAT-ACI, *Incidenti stradali anno 2025*: https://www.istat.it/wp-content/uploads/2026/07/REPORT_INCIDENTI_STRADALI_2025.pdf ; comunicato: https://www.istat.it/comunicato-stampa/incidenti-stradali-in-italia-2025/
- ISTAT, *Percezione della sicurezza 2022-2023*: https://www.istat.it/it/files//2024/11/Report_Percezione-della-sicurezza_2022-23.pdf
- ISTAT, *Le molestie e i ricatti sessuali 2015-2016*: https://www.istat.it/it/files/2018/02/statistica-report-MOLESTIE-SESSUALI-13-02-2018.pdf
- ISTAT, *L'inclusione scolastica degli alunni con disabilità 2024-2025*: https://www.istat.it/wp-content/uploads/2026/05/Statistica-Report_Alunni-con-disabilita_AS-24-25.pdf
- INAIL, *Relazione annuale 2025*: https://certifico.com/sicurezza-lavoro/documenti-sicurezza/guide-sicurezza-lavoro-inail/relazione-annuale-inail-2025
- MIT, *Relazione al Parlamento sul TPL 2023*: https://mit.gov.it/nfsmitgov/files/media/documentazione/2025-10/01_Relazione%20al%20Parlamento%20sul%20TPL%202023%20-%20NAZIONALE.pdf

**Gestori, enti, norme**
- RFI, FIABADAY 2026: https://www.rfi.it/it/news-e-media/comunicati-stampa-e-news/2026/10/4/fiabaday-2026--rfi--salgono-a-678-le-stazioni-senza-barriere-arc.html
- RFI, Sale Blu: https://www.rfi.it/it/stazioni/pagine-stazioni/accessibilita/sale-blu.html
- Trenitalia, assistenza PRM: https://www.trenitalia.com/it/informazioni/assistenza-alle-personecondisabilitaomobilitaridotta.app.html
- Direttiva (UE) 2024/2841: https://eur-lex.europa.eu/eli/dir/2024/2841/oj
- MIT, decreto autovelox notificato a Bruxelles: https://www.mit.gov.it/comunicazione/news/autovelox-avviato-bruxelles-decreto-omologazione-per-notifica
- Finlandia, giorni-multa: https://www.oikeus.fi/?p=958 ; https://www.minilex.fi/a/päiväsakko
- Svizzera, Codice penale art. 34: https://www.fedlex.admin.ch/eli/cc/54/757_781_799/it#art_34
- Galles, 20 mph: https://gov.wales/written-statement-provisional-police-recorded-road-collisions-and-casualties-wales-april-june-2026 ; https://research.senedd.wales/research-articles/what-impact-has-20mph-had-on-road-safety-in-wales/

**Studi**
- Grundy e altri, *Effect of 20 mph traffic speed zones on road injuries in London*, BMJ 2009: https://www.bmj.com/content/339/bmj.b4469
- Wilson e altri, *Speed cameras for the prevention of road traffic injuries and deaths*, Cochrane 2010: https://www.cochranelibrary.com/cdsr/doi/10.1002/14651858.CD004607.pub4/full

**Fonti secondarie (da verificare sull'originale)**
- Bologna Città 30, report 2025 via ANSA/L'Adige: https://www.ladige.it/attualita/bologna-30-vittime-diminuite-del-43-6-e-709-incidenti-in-meno-hpm49gls
- Multe 2025, Facile.it su SIOPE: https://www.automoto.it/news/multe-auto-nel-2025-incassi-record-da-1-77-miliardi-ecco-le-citta-dove-si-paga-di-piu.html ; Codacons su SIOPE: https://motori.quotidiano.net/news/multe-stradali-italia-incassi.htm
- Autovelox omologati e spenti, AGI: https://www.agi.it/cronaca/news/2026-07-11/automibilisti-autovelox-multe-omologazione-37980736/amp/
- Over 80 al volante: https://www.avvenire.it/economia/motori/quasi-1-milione-di-over-80-al-volante-ma-guidare-da-anziani-costa-di-piu_101080
- Braccianti morti nel Foggiano, 2018: https://www.ilpost.it/2018/08/07/16-morti-in-48-ore/
- Pulmini anti-caporalato in Calabria: https://www.avvenire.it/attualita/raddoppia-il-pulmino-contro-il-caporalato_110449 ; trasporto gratuito nel Lazio: https://www.avvenire.it/attualita/contro-il-caporalato-trasporto-gratis-per-italiani-e-stranieri-purche-regolari_39910
