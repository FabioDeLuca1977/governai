# Equità della sanità: quanto guadagni, quanto aspetti, quanto paghi

*Ricerca del 29 novembre 2026, chiesta da chi guida il progetto (equità della sanità, sullo schema di `benchmark/giustizia_accesso.md`). Bozza scritta da un agente AI, non rivista da una persona.*

Dati: `dati/script/06c_sanita_accesso.py` → `dati/serie/06c_*.csv` (registro `_registro_06c.csv`). Lo script scarica le serie Eurostat e gli open data del Dipartimento delle finanze. Le tabelle che esistono solo nei PDF (ISTAT BES, Agenas, RGS, OMS, Relazione ALPI, Rapporto spese fiscali) sono trascritte, e la nota del registro lo dice.
Etichette: [Fatto] dato ufficiale riportato com'è; [Stima] calcolo nostro sui dati ufficiali; [Valutazione] giudizio.

## In breve

1. **Chi ha poco rinuncia di più, e il divario è più ampio che in Europa.** Tra le persone del quinto più povero, il 4,4% rinuncia a cure mediche per costo, distanza o attesa; nel quinto più ricco lo 0,8%. Il rapporto tra i due è 5,5 volte, contro 2,6 nella media UE. Per il dentista il rapporto è 8,6 volte (UE: 5,1).
2. **Si paga molto di tasca propria, soprattutto per dentista, farmaci e dispositivi.** Nel 2025 la spesa di tasca propria è di 42,4 miliardi (22,3% della spesa corrente). L'8,6% delle famiglie ha una spesa sanitaria «catastrofica», il 27,5% nel quinto più povero (OMS, dati 2022).
3. **Le agevolazioni fiscali vanno soprattutto a chi spende di più.** La detrazione del 19% vale 4,9 miliardi. Il 34% dei contribuenti con meno di 15.000 euro di reddito ne riceve l'11%, in media 38 euro a testa; chi supera i 120.000 euro riceve in media 348 euro.
4. **L'indicatore ufficiale delle attese non segue le rinunce.** Tra le regioni, la quota di prenotazioni nei tempi non ha legami con la quota di persone che rinunciano. Le regioni «migliori» sono spesso quelle che prescrivono di più in classe P, la classe meno urgente.

## 1. Rinunce per reddito (EU-SILC ed EHIS)

Fonte: Eurostat hlth_silc_08 (cure mediche) e hlth_silc_09 (dentista), persone di 16 anni e più per quinto di reddito equivalente. Serie `06c_rinuncia_quintili`, https://ec.europa.eu/eurostat/databrowser/view/hlth_silc_08/default/table

- [Fatto] **Cure mediche, 2025**: rinuncia per costo, distanza o attesa il **4,4%** nel quinto più povero, poi 3,5%, 2,1%, 1,7% e **0,8%** nel quinto più ricco (media 2,5%). Nella UE: 3,7% e 1,4% (media 2,4%). Il solo costo pesa il 3,0% nel quinto più povero e lo 0,3% in quello più ricco; la sola attesa l'1,4% e lo 0,5%.
- [Fatto] **Dentista, 2025**: rinuncia il **6,0%** del quinto più povero e lo **0,7%** di quello più ricco (UE: 6,1% e 1,2%). Quasi tutto per costo (5,9%); l'attesa non conta (0,1%).
- [Stima] Rapporto tra quinto più povero e quinto più ricco: **5,5** per le cure mediche (UE 2,6; Francia 2,8; Spagna 1,2; Germania 1,6) e **8,6** per il dentista (UE 5,1). In Italia la media delle rinunce è nella media europea, ma la distanza per reddito è tra le più alte. Il quinto più ricco rinuncia meno della media UE, il quinto più povero di più.
- [Fatto] Andamento. Per l'Italia la domanda EU-SILC è cambiata nel 2017 e i dati di prima (7,2% nel 2015) **non sono confrontabili**; il 2020 manca. Dal 2019 al 2025 la rinuncia media sale dall'1,8% al 2,5%. Le rinunce per sola attesa passano dallo 0,4% allo 0,9%, quelle per costo dall'1,3% all'1,6%, con un salto tra il 2024 (1,0%) e il 2025. Nel quinto più povero la rinuncia al dentista per costo torna al 5,9% (3,6% nel 2024).
- [Fatto] EHIS 2019 (hlth_ehis_un1i, persone con bisogno di cure, dentista e farmaci compresi; serie `06c_rinuncia_ehis_2019`): per motivi economici rinuncia il **23,4%** del quinto più povero e il 7,5% di quello più ricco (UE: 21,9% e 6,5%). Per le liste d'attesa la quota è del 25,2% in Italia contro il 19,4% nella UE, con poca differenza tra i quinti. È il dato più vecchio, ma mostra che **l'attesa colpisce tutti, il costo colpisce i poveri**.

## 2. Rinunce per regione (ISTAT BES)

Fonte: ISTAT, Rapporto BES 2026, cap. 12 «Qualità dei servizi», dati 2025, https://www.istat.it/wp-content/uploads/2026/10/12-Qualita-dei-servizi.pdf (serie `06c_regioni_accesso`)

- [Fatto] Nel 2025 il **9,6%** delle persone (oltre 5,6 milioni) ha rinunciato ad almeno una visita o un esame di cui aveva bisogno, dentista escluso. I motivi sono le liste d'attesa (**6,5%**), il costo (**5,2%**) e la scomodità (1,4%); si può indicare più di un motivo. Il valore è stabile sul 2024 dopo la crescita dal 2019.
- [Fatto] Rinunciano le donne più degli uomini (11,2% contro 8,1%) e soprattutto chi ha 45-54 anni (14,7% le donne, 10,8% gli uomini). Rinuncia il Nord 8,7%, il Centro 10,7% e il Mezzogiorno 10,3%. Le punte sono **Sardegna 19,5%**, Lazio 12,1%, Marche 12,0% e Umbria 11,6%; i valori più bassi sono a Bolzano e Trento (5,3-5,4%) e in Valle d'Aosta (6,0%). Tra gli anziani del Mezzogiorno rinuncia il 14,1% dei meno istruiti e l'8,7% dei più istruiti.
- [Valutazione] Il dato ISTAT (9,6%) e quello EU-SILC (2,5%) misurano cose diverse. L'ISTAT conta qualunque visita o esame, anche di controllo; l'EU-SILC conta solo le cure mediche ritenute necessarie. Sono da leggere insieme, non da sommare.

## 3. Quanto si paga di tasca propria

- [Fatto] Spesa di tasca propria (HF3) 2025: **42,4 miliardi**, il 22,3% della spesa sanitaria corrente (190,1 miliardi). Così si divide: cure ambulatoriali specialistiche e dentistiche **17,1 miliardi**, il 36,7% della spesa per queste cure (la fonte non separa il dentista); farmaci 11,6 miliardi (33,9%); dispositivi e occhiali 3,9 miliardi (**73,9%**); diagnostica 2,9 miliardi (18,5%); assistenza di lungo periodo 4,8 miliardi (24,3%); ricoveri 1,4 miliardi (2,7%). Fonte: Eurostat hlth_sha11_hchf (conti SHA ISTAT), serie `06c_oop_funzioni`, https://ec.europa.eu/eurostat/databrowser/view/hlth_sha11_hchf/default/table
- [Fatto] Spese trasmesse al Sistema Tessera Sanitaria per la dichiarazione precompilata, 2023: **43,1 miliardi**, erano 34,9 nel 2019 (+24%). Così si dividono: farmacie 12,2 miliardi; **odontoiatri 5,9**; strutture private accreditate 7,6; strutture autorizzate non accreditate **7,2** (erano 4,8 nel 2019, +51%); medici 2,6; ottici 2,5; psicologi 1,2 (erano 0,6). Fonte: RGS, *Il monitoraggio della spesa sanitaria*, rapporto n. 11 (dicembre 2024), tab. 3.12-3.13, https://finanze.regione.emilia-romagna.it/documenti-di-finanza/mef-monitoraggio-spesa-sanitaria-2024-rapporto-11-dic-2024.pdf/@@download/file (serie `06c_spesa_privata_erogatori`)
- [Stima] Spesa privata tracciata per abitante nel 2023: **1.022 euro** in Lombardia, 850-860 in Emilia-Romagna, Lazio e Veneto, contro **372 euro** in Basilicata e 417-432 in Calabria, Campania e Sicilia. Tra le regioni, chi spende meno di tasca propria rinuncia di più (correlazione di rango −0,33). Nel Sud non si spende meno perché si sta meglio: si spende meno e si rinuncia di più.
- [Fatto] OMS Europa, *Can people afford to pay for health care? New evidence on financial protection in Italy* (2025, dati ISTAT sulle spese delle famiglie del 2022), https://iris.who.int/server/api/core/bitstreams/66f86dc3-7d83-4745-ace0-c1aacfec6a26/content (serie `06c_oms_protezione_finanziaria`):
  - **8,6%** delle famiglie con spesa sanitaria «catastrofica», cioè oltre il 40% di quanto resta dopo cibo, casa e bollette. Il dato è quasi raddoppiato dal 2006: era 7,6% nel 2014 e 10,7% nel 2021.
  - **3,7%** delle famiglie impoverite o ancora più impoverite dalle spese sanitarie.
  - Nel quinto più povero la spesa catastrofica tocca il **27,5%** delle famiglie, nel più ricco l'1,6%. Tocca il 13% al Sud e il 6% al Nord, il 13% degli anziani soli e l'11% delle famiglie con due o più figli.
  - La spesa catastrofica viene dal dentista (40%), dai farmaci (30%), dalle visite (19%) e dai prodotti medici (9%). Nei due quinti più poveri pesano soprattutto i farmaci, nei tre più ricchi il dentista. Nel quinto più povero i farmaci sono il 54% della spesa di tasca propria e il dentista il 10%; nel più ricco il 33% e il 29%.
  - Secondo l'OMS, in Europa occidentale solo il Portogallo ha più spesa catastrofica dell'Italia.

## 4. Ticket ed esenzioni

- [Fatto] Ticket calcolati dal Sistema TS (RGS, rapporto n. 11, tab. 3.10; serie `06c_ticket`). Nel 2023 sono **3,20 miliardi**, così divisi:
  - specialistica: 1,71 miliardi, di cui 1,66 di ticket base e 0,05 di quota fissa;
  - farmaci: 1,49 miliardi, di cui 0,43 di quota fissa regionale e **1,06 di differenza di prezzo rispetto al farmaco equivalente**.
  Il «superticket» da 10 euro è stato abolito dal 1° settembre 2020: la quota fissa della specialistica scende da 0,49 a 0,05 miliardi. Il ticket base però sale da 1,35 miliardi nel 2019 a **1,66 nel 2023 (+23%)** e cresce ancora nel 2024: 1,50 miliardi in dieci mesi contro 1,44.
- [Fatto] Le esenzioni per reddito sono legate all'età e alla condizione, non al solo reddito:
  - sotto i 6 anni e sopra i 65, con reddito familiare lordo sotto 36.151,98 euro;
  - disoccupati e titolari di pensione sociale o minima, con soglie basse (per l'OMS, circa 8.200-8.500 euro per chi non presenta la dichiarazione).
  Non esiste un tetto annuo ai ticket. Le prestazioni specialistiche esenti per reddito sono circa il **28%** (RGS 2023). Il ticket della specialistica arriva fino a 36,15 euro a ricetta, più le quote regionali; 12 regioni su 21 applicano un ticket sui farmaci. Fonte: OMS 2025, tab. 3, e RGS rapporto n. 11, box 3.1-3.2.
- [Valutazione] Per l'OMS il punto debole è che il ticket si applica **alla maggior parte delle persone in età da lavoro con redditi bassi**, senza tetto. Un lavoratore povero di 40 anni paga lo stesso ticket di un dirigente; un pensionato con 35.000 euro di reddito familiare non paga nulla.
- [Fatto] Il dentista è fuori dai LEA per quasi tutti gli adulti: restano la prima visita e l'urgenza. Cure più ampie spettano solo ai minori di 14 anni, alle persone vulnerabili per salute e a quelle vulnerabili per reddito, e anche per loro non comprendono protesi e impianti. Fonte: OMS 2025, par. 3.2.

## 5. Attese: che cosa misura davvero la Piattaforma nazionale

Fonte: Agenas, *Bollettino liste d'attesa n. 1*, dati al 30/9/2026, ripubblicato dalla Regione Piemonte, https://www.regione.piemonte.it/web/media/58983/download (tabelle regionali alle pp. 14-16, trascritte da immagini; serie `06c_regioni_accesso`)

- [Fatto] Nei primi nove mesi del 2026 le prenotazioni monitorate sono 21,8 milioni (+10%). Le prime visite nei tempi sono il **78,6%** (76,9% nel 2025), gli esami l'85,0%.
  - Per classe di priorità, prime visite: U 81,7%, B 80,6%, **D 73,4%**, P 84,2%.
  - Per classe di priorità, esami: U 77,3%, B 78,2%, D 85,5%, P 87,1%.
  - Fuori dai tempi ci sono **2,11 milioni di prime visite e 1,08 milioni di esami**, cioè 3,2 milioni in nove mesi; altre 0,86 milioni sono vicine alla soglia. Il perimetro è di 36 prestazioni del Piano 2019-2021; dal 2027 le prestazioni monitorate saranno 114.
- [Fatto] Le regioni vanno dal **55,3%** di prime visite nei tempi in Puglia al **99,0%** in Basilicata. L'uso della classe P (programmabile, 120 giorni) va dal 4,1% in Toscana all'**85,4% in Basilicata** e al 76,2% in Campania (media nazionale 34,9%).
- [Stima] Correlazioni di rango tra le 21 regioni e province autonome:
  - tra visite nei tempi (2026) e rinuncia ISTAT (2025): **+0,21**; tra esami nei tempi e rinuncia: +0,06. Nessun legame negativo, quindi dove l'indicatore è migliore non si rinuncia di meno. Esempi: Basilicata 99% nei tempi e 11,4% di rinunce; Lazio 92% e 12,1%; Marche 95% e 12,0%;
  - tra uso della classe P e visite nei tempi: +0,37.
- [Valutazione] Con molte prescrizioni in classe P, una regione può rispettare i tempi sulla carta mentre la persona aspetta mesi. L'indicatore dice se la regione rispetta la classe assegnata, non se il cittadino viene curato quando ne ha bisogno. Lo osserva anche l'Osservatorio sui conti pubblici italiani: https://osservatoriocpi.unicatt.it/pubblicazioni/2026/liste-d-attesa-perche-i-nuovi-dati-rischiano-di-sovrastimare-la-qualita-del-servizio.html (non letto per intero).

## 6. Intramoenia: la via veloce a pagamento

Fonte: Ministero della salute, *Relazione sullo stato di attuazione dell'attività libero-professionale intramuraria, anno 2023* (trasmessa a luglio 2025), https://www.camera.it/temiap/2025/07/14/OCD177-8245.pdf (serie `06c_alpi`)

- [Fatto] Le aziende sanitarie hanno incassato dall'intramoenia **1.286 milioni** nel 2023 (817 nel 2020), quasi 22 euro per abitante. La esercita il 37,9% dei medici del SSN.
- [Fatto] Per le 36 prestazioni monitorate:
  - in intramoenia **7,29 milioni** nel 2023, contro 4,77 milioni nel 2019 (**+53%**);
  - in attività istituzionale 60,5 milioni, contro 59,0 nel 2019 (+2,5%; comprende privati accreditati e controlli).
  Il rapporto tra intramoenia e attività istituzionale è del 16% per le visite (37% per la visita ginecologica) e dell'8% per gli esami. In alcune aziende supera il 100% per singole prestazioni.
- [Fatto] In intramoenia il 53% delle prenotazioni ha un'attesa sotto i 10 giorni e solo il 16% oltre 30-60 giorni.
- [Valutazione] Il canale a pagamento cresce venti volte più in fretta di quello pubblico. Il tetto di legge (l'intramoenia non deve superare i volumi istituzionali) è controllato per azienda, non per prestazione. Chi può pagare compra la stessa visita, dallo stesso medico, in tempi molto più brevi.

## 7. Agevolazioni fiscali: chi ne beneficia

- [Fatto] Rapporto MEF sulle spese fiscali 2025, misure 231-233 e 409 (serie `06c_spese_fiscali_salute`; copia in `dati/raw/01_mef_rapporto_spese_fiscali_2025.pdf`):
  - **detrazione del 19%** delle spese sanitarie oltre 129,11 euro: **4.873,9 milioni** l'anno, 22,8 milioni di beneficiari, 213 euro a testa;
  - deduzione dei contributi ai **fondi sanitari integrativi** (fino a 3.615,20 euro): **838,3 milioni**, 9,97 milioni di beneficiari, 84 euro a testa;
  - deduzione delle spese mediche per invalidità grave: 435,9 milioni;
  - esclusione dal reddito dei rimborsi aziendali delle spese sanitarie (art. 51, c. 2, lett. h): **«non quantificabile»** per il MEF.
- [Fatto] Dichiarazioni 2025, anno d'imposta 2024 (Dipartimento delle finanze, open data per ventili e per classi di reddito complessivo, https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?opendata=yes): 23,8 milioni di contribuenti dichiarano **28,3 miliardi** di spese sanitarie. Le dichiara il 6-31% dei contribuenti nei cinque ventili più bassi (reddito fino a 9.895 euro) e l'84-85% nei tre più alti.
- [Stima] Detrazione per fascia di reddito, calcolata come 19% della spesa oltre la franchigia (totale 4,79 miliardi, contro 4,87 del Rapporto spese fiscali; serie `06c_detrazione_sanitaria_fasce` e `_ventili`):

| Reddito complessivo | Quota dei contribuenti | Quota della detrazione | Detrazione media per contribuente |
|---|---|---|---|
| fino a 15.000 € | 34,2% | **11,3%** | **38 €** |
| 15.000-29.000 € | 34,8% | 34,9% | 115 € |
| 29.000-50.000 € | 23,2% | 35,5% | 176 € |
| 50.000-120.000 € | 6,7% | 14,7% | 253 € |
| oltre 120.000 € | 1,2% | 3,6% | **348 €** |

  Il 25% dei contribuenti con i redditi più bassi riceve il 4,3% della detrazione; il 10% con i redditi più alti ne riceve il 22,8%. La detrazione rimborsa una parte della spesa privata, e la spesa privata cresce con il reddito.
- [Stima] Verifica della copertura **SF-SAN1** del programma (detrazione decrescente tra 50.000 e 120.000 euro, che finanzia anche 06-C1): con un calo lineare tra 50.000 e 120.000 euro e nessuna detrazione oltre, il gettito massimo è di circa **0,40 miliardi**, di cui 0,23 tra 50.000 e 120.000 euro e 0,17 oltre. È prima di escludere disabilità e malattie croniche, come la misura prevede. La forchetta del menu (0,4-0,7 miliardi) è quindi **ottimistica**: realisticamente vale 0,3-0,4 miliardi.
- [Fatto] Fondi integrativi (OMS 2025, che riprende Giannetti et al. 2024 e Del Vecchio et al. 2023, fonti non primarie): circa 16 milioni di iscritti nel 2023 (27% della popolazione, 7 milioni nel 2013) e 3,2 miliardi di risorse. Gli iscritti sono il 30% dei contribuenti nel Nord-Est e meno del 15% nel Sud. I fondi devono destinare solo il 20% delle prestazioni a cure non coperte dal SSN (dentista, lungo periodo); il dato «30%» citato dall'OMS va verificato sul DM 27/10/2009.
- [Valutazione] Lo Stato spende circa **5,7 miliardi l'anno** in agevolazioni per la spesa sanitaria privata (detrazione più fondi), più dell'intero ticket incassato (3,2 miliardi). Queste agevolazioni premiano chi già riesce a pagare e chi ha un contratto con un fondo, cioè lavoratori dipendenti stabili del Centro-Nord. Non arrivano a chi rinuncia.

## 8. Che cosa i dati non dicono

- **Rinuncia per reddito e regione insieme.** Eurostat dà i quinti di reddito ma non le regioni; l'ISTAT dà le regioni e i motivi ma, nel BES, non il reddito. Le rinunce per regione e per motivo (attesa o costo) ci sono solo a livello di ripartizione, dal testo.
- **Ticket per reddito.** Non esiste un dato pubblico su quanto ticket paga ciascun quinto di reddito, né su quante persone in età da lavoro con redditi bassi pagano. I microdati del Sistema TS lo permetterebbero. Le stime di costo qui sotto sono quindi ordini di grandezza.
- **Incapienti.** Le tavole fiscali non mostrano quanta detrazione si perde per incapienza: non si vede chi non presenta la dichiarazione né quanto spende. La spesa dichiarata dai redditi bassi è un minimo.
- **Dentista.** Nessuna fonte ufficiale separa la spesa per il dentista nei conti SHA. Il Sistema TS conta 5,9 miliardi agli odontoiatri, ma le catene dentali sono tra le «strutture autorizzate». [Stima] Con la quota OMS (22% della spesa di tasca propria) la spesa per il dentista è di circa **9 miliardi**: la forchetta realistica è 6-9 miliardi.
- **Attese vere.** La Piattaforma misura le prenotazioni fatte nel CUP della propria ASL con la classe assegnata. Non conta chi non riesce a prenotare (agende chiuse), chi va in intramoenia o nel privato puro, né i controlli. Le tabelle regionali Agenas sono immagini, trascritte a mano.
- **Intramoenia per reddito.** Non c'è un dato su chi usa l'intramoenia per fascia di reddito. Il confronto dei tempi tra intramoenia e canale pubblico non usa le stesse settimane né le stesse classi.
- **Fondi integrativi.** Il MEF non stima l'esclusione dei rimborsi aziendali (art. 51). Il Dipartimento delle finanze non pubblica la distribuzione per reddito della deduzione, perché passa quasi tutta dalla busta paga. Gli iscritti per regione vengono da studi accademici, non da un dato ufficiale.
- Il dato OMS sulla spesa catastrofica è del 2022, prima dell'inflazione 2022-2023 sui consumi delle famiglie e del salto delle rinunce per costo nel 2025.

## 9. Azioni candidate (ordini di grandezza)

**1. Esenzione dal ticket per tutte le persone con redditi bassi, a qualsiasi età, e un tetto annuo per famiglia.**
- Oggi conta l'età, non il reddito. La proposta: esenzione per ISEE sotto circa 12.000 euro e tetto annuo ai ticket, per esempio 150 euro, per le famiglie con ISEE sotto 25.000 euro, gestito dal Sistema TS come le esenzioni attuali.
- In più, nessuna differenza di prezzo da pagare sul farmaco di marca per chi è esente, e obbligo per il farmacista di proporre l'equivalente.
- [Stima] Su 3,2 miliardi di ticket, il costo è di **0,25-0,5 miliardi l'anno**. La versione con la sola specialistica costa 0,15-0,25 miliardi. Il costo è molto incerto, perché non si sa quanta parte del ticket pagano oggi le famiglie con ISEE basso.
- [Valutazione] Completa 06-C1: oggi l'alternativa garantita costa «il solo ticket», che per un lavoratore povero può essere proprio la barriera. Non tocca 01-P8.

**2. Dentista di base per chi ha redditi bassi.**
- Per gli adulti con ISEE sotto 15.000 euro, i LEA comprendono visita, igiene, otturazioni, estrazioni e protesi rimovibili a tariffa nazionale. Si erogano anche tramite studi convenzionati, perché il SSN ha pochi dentisti.
- [Stima] Se ne usufruisce il 25-35% degli aventi diritto, con 200-300 euro a testa l'anno, il costo è di **0,4-1,0 miliardi**. La versione ESSENZIALE (solo protesi per chi ha più di 65 anni e cure per ISEE sotto 10.000 euro) costa 0,2-0,3 miliardi.
- [Valutazione] Il dentista è la prima causa di spesa catastrofica (40%) e ha il divario per reddito più ampio (8,6 volte). Nessuna scheda del programma ne parla. Si può finanziare in parte con l'azione 5.

**3. Detrazione del 19% più giusta, con una copertura realistica.**
- (a) Correggere SF-SAN1: vale circa 0,3-0,4 miliardi, non 0,4-0,7. Le coperture di 06-C1 (SPESE_FISCALI 0,3-0,5) e di 06-C2 vanno ricontrollate.
- (b) Per chi ha redditi bassi, trasformare la detrazione in un rimborso pagato anche agli incapienti, con la precompilata o insieme all'Assegno unico, eliminando la franchigia di 129 euro sotto i 15.000 euro di reddito.
- [Stima] Il punto (b) costa **0,1-0,3 miliardi**; la base è poco osservabile.
- [Valutazione] Si lega a 01-P8, che lascia intatta la detrazione sanitaria e punta sul conto automatico (01-P7): il rimborso automatico agli incapienti è lo stesso meccanismo. Non va duplicato con 01-P8, ma aggiunto lì o in 06-C1.

**4. Misurare le attese come le vive la persona (correzione di 06-C1, costo quasi nullo).**
- Gli indicatori di 06-C1 aggiungono:
  - la rinuncia ISTAT per regione e per motivo, con il campione regionale rafforzato;
  - i tempi misurati dalla prescrizione, non dalla classe assegnata;
  - la quota di classe P per regione, con soglia di verifica, per esempio oltre il 50%.
- Il rapporto tra intramoenia e attività istituzionale si controlla e si pubblica per prestazione e per azienda. La sospensione dell'intramoenia scatta anche quando quel rapporto supera una soglia nelle prestazioni fuori tempo.
- [Stima] Costo **inferiore a 5 milioni** l'anno (ISTAT e Agenas).
- [Valutazione] Senza questa correzione 06-C1 rischia di premiare le regioni che classificano in P. Va aggiornato anche il dato di 06-C1 («circa 2,8 milioni fuori soglia nel I semestre 2026, da verificare»): il Bollettino Agenas dà **3,2 milioni fuori dai tempi in nove mesi**.

**5. Agevolazioni ai fondi integrativi solo se coprono ciò che il SSN non copre.**
- La deduzione (0,84 miliardi) e l'esclusione dei rimborsi aziendali restano solo per i fondi che destinano almeno il 50% delle prestazioni a dentista e lungo periodo (oggi il 20%) e che non rimborsano l'intramoenia per saltare la coda.
- Il MEF deve stimare l'art. 51 e pubblicare la distribuzione per reddito.
- [Stima] Da neutra, se i fondi si adeguano, a un risparmio di **0,2-0,4 miliardi**, se si somma al tetto SF-SAN2.
- [Valutazione] Si sovrappone a SF-SAN2, che però guarda solo al reddito di chi ne beneficia e non a che cosa il fondo paga. Spostare i fondi verso il dentista aiuta l'azione 2.

**Da non duplicare.** 06-C1 copre già l'alternativa al prezzo del ticket e la sospensione dell'intramoenia. 01-P8 riordina le detrazioni del 19% non sanitarie. SF-SAN1 e SF-SAN2 sono nel menu delle coperture. Le azioni 1, 2 e 3(b) sono nuove; le azioni 3(a), 4 e 5 correggono misure esistenti.
