# Istruzione più equa, secondo giro: dove abiti e gli insegnanti

*Ricerca del 5 dicembre 2026 per l'area 05 Istruzione. Bozza scritta da un agente AI, non rivista da una persona.*

- **Calcoli:** `dati/script/05f_insegnanti_territori.py`.
- **Dati:** `dati/serie/05f_*.csv`, registro `_registro_05f.csv`.
- **File grezzi:** `dati/raw/05f_*`.
- **Legenda:** [Fatto] ha una fonte; [Stima] è un calcolo GovernAI; [Valutazione] è un giudizio.
- **Cifre di stampa:** sono segnate come tali nella tabella `05f_cifre_trascritte` e vanno verificate sulla fonte ufficiale prima di entrare in una scheda.

## Fonti lette prima di scrivere (per non ripetere)

**File del progetto letti:**
- `benchmark/scuola_territori.md`, `scuola_gruppi.md`, `scuola_equita.md`;
- `programma/schede/05_istruzione.md`, in particolare la premessa sul dividendo demografico e le schede 05-C7 (quota svantaggio), 05-C11 (sostegno) e 05-C12 (tempo pieno);
- `programma/coperture_menu.csv`, riga RA60;
- `programma/schede/12_pa_produttiva.md`, scheda 09-C6;
- `programma/schede/04_infrastrutture.md`, scheda 04-P6 (indennità di sede nelle aree interne);
- come modello, `dati/script/02e_lavoro_territori.py` e `05b_scuola_territori.py`.

**Che cosa c'è già:**
- **Primo giro.** Ha misurato i supplenti per provincia nel 2024/25: 13,4% sui posti comuni e 56% sul sostegno.
- **Azione candidata 3b di `scuola_territori.md`.** Propone un contributo di 2.000 € per l'alloggio nelle province con più del 15% di supplenti, ma non è entrata in nessuna scheda.
- **Copertura RA60.** È già tutta impegnata: 0,5 miliardi per 05-C11 e 0,7 per 05-C12. **Qui non la si usa.**

**Fonti esterne nuove:**
- OCSE, Education at a Glance, letta tramite l'interfaccia dati (API SDMX) e la nota Italia 2026;
- OCSE TALIS 2024, nota paese tradotta da INVALSI;
- Eurostat, educ_uoe_perp01;
- MIM, open data DOCTIT, DOCSUP e ATA, anni 2016/17 e 2024/25;
- Agenzia delle entrate (OMI), Rapporto immobiliare 2026 residenziale;
- ARAN, CCNL Istruzione e ricerca 2025-27;
- decreti MIM sulle assunzioni, letti tramite la stampa specializzata;
- studi italiani ed esteri citati in fondo.

## In breve

1. **Un docente italiano guadagna circa due terzi di un altro laureato.**
   - Nel 2022 il rapporto è 0,65 alla primaria e 0,74 alle superiori. Nella UE è 0,86-0,94 [Fatto, OCSE].
   - All'ingresso lo stipendio tabellare è vicino alla media UE: -6% alla primaria, in potere d'acquisto.
   - Il divario cresce con la carriera: -16% dopo 15 anni, -18% al massimo [Fatto, OCSE 2022].
   - In termini reali lo stipendio della primaria nel 2022 era il 6% sotto il 2015 [Fatto, OCSE].
2. **Lo stesso stipendio vale molto meno al Nord.**
   - Un docente di primaria al primo gradino guadagnerà dal 2027 circa 28.250 € lordi, cioè circa 1.835 € netti al mese su 12 mesi [Stima].
   - Un bilocale di 60 m² ai canoni medi dei nuovi contratti 2025 costa il 56% di quel netto a Milano, il 44-46% a Roma e Firenze, il 19% a Palermo.
   - Per regione: il 30% in Lombardia e il 10% in Calabria [Stima su dati OMI].
3. **I precari sono quasi raddoppiati in otto anni.**
   - I supplenti annuali e fino al termine passano da 125.000 nel 2016/17 a 237.000 nel 2024/25, dal 14,6% al 24,3% dei docenti statali.
   - Nel Mezzogiorno la quota è più che raddoppiata, dall'8,6% al 19,2%.
   - Nel Centro-Nord sale dal 18,4% al 27,5%. In Lombardia è al 29,3% [Fatto, MIM; Stima per le quote].
4. **Al Nord si assume, ma non si riesce a coprire i posti.**
   - Nel 2025/26 erano autorizzate 48.504 assunzioni in ruolo; al 24 settembre ne erano state fatte 29.685.
   - In Lombardia 7.826 su 12.129 [Fatto, dati MIM riportati dalla stampa].
   - Nel 2026/27 si sono persi circa 9.400 posti per mancanza di candidati [stampa].
   - Al concorso PNRR la Lombardia aveva 6.552 posti per 11.280 candidati, la Campania 338 posti per 21.080 [stampa].
5. **Il Sud ha i docenti più anziani, il Nord i più giovani e più precari.**
   - Tra i docenti di ruolo ha più di 54 anni il 51% in Campania, Calabria e Basilicata e il 35-36% in Emilia-Romagna e Lombardia.
   - Ha meno di 35 anni il 9,2% in Lombardia e il 2,2% in Sicilia [Fatto, MIM 2024/25].
   - In Italia ha 50 anni o più il 54% dei docenti dalla primaria alle superiori (UE 40%) e 60 anni o più il 19% (UE 11%) [Fatto, Eurostat 2024].
   - Il docente fa carriera al Nord e torna al Sud: un terzo dei trasferimenti accolti nel 2023 va da Nord a Sud [stampa su esiti MIM].
6. **Il ricambio costa apprendimenti.**
   - Un insegnante non di ruolo abbassa i risultati INVALSI di circa 0,21 deviazioni standard, per la minore esperienza (Aparicio Fenoll e Quaranta 2023).
   - I trasferimenti in uscita si concentrano nelle scuole difficili, che restano ai docenti meno esperti (Barbieri, Rossetti, Sestito 2011) [Fatto].
7. **Le segreterie sono il punto debole, soprattutto al Nord.**
   - Nel personale ATA i supplenti sono il 24% (Emilia-Romagna 34%, Piemonte 33%, Calabria 9,5%).
   - Il 67% del personale ATA di ruolo ha più di 54 anni [Fatto, MIM 2024/25].
   - Nel 2026/27 sono autorizzate 12.300 assunzioni ATA su circa 34.000 posti vacanti, e 663 posti di direttore amministrativo restano senza titolare [stampa].
   - Il 56% dei docenti indica il lavoro amministrativo come prima fonte di stress (TALIS 2024).
8. **Pochi mentori, formazione senza tempo.**
   - Ha un mentore il 16% dei nuovi docenti, contro il 26% nell'OCSE.
   - Il 61-63% dice di non fare formazione per mancanza di tempo o di incentivi.
   - Si sente apprezzato dalla società il 14% dei docenti, contro il 22% nell'OCSE [Fatto, TALIS 2024].
   - Le reggenze dei dirigenti scolastici sono scese a 439, il 5,9% delle scuole [stampa].

## Approfondimenti

### 1. Stipendi: rispetto ai laureati e all'UE

Serie `05f_ocse_stipendi_relativi_laureati`, `05f_ocse_stipendi_tabellari_ppa`, `05f_ocse_stipendi_trend_reale` (OCSE, API SDMX; l'ultimo anno disponibile è il 2022).

**Stipendio effettivo dei docenti rispetto ai laureati che lavorano a tempo pieno (25-64 anni), 2022:**

| | Italia | UE (25 Paesi) | OCSE |
|---|---|---|---|
| Infanzia | 0,65 | 0,79 | 0,81 |
| Primaria | 0,65 | 0,86 | 0,87 |
| Secondaria I grado | 0,69 | 0,89 | 0,90 |
| Secondaria II grado | 0,74 | 0,94 | 0,95 |

[Fatto]

- **Il confronto più recente è uguale.** La nota Italia di EAG 2026 indica -33% (secondaria I grado) e -36% (infanzia) rispetto agli altri laureati. Secondo EAG 2025, dal 2015 al 2024 lo stipendio reale della primaria è sceso del 4,4% in Italia ed è salito del 14,6% nella media OCSE [Fatto, stampa su OCSE].
- **Stipendio tabellare in dollari a parità di potere d'acquisto, primaria, 2022:**
  - Italia: 32.981 all'ingresso, 39.584 dopo 15 anni, 48.015 al massimo.
  - UE: 35.175, 47.279 e 58.624.
  - Il problema è la carriera piatta più che l'ingresso: si arriva al massimo dopo 35 anni [Fatto].
- **Eurydice 2024/25.**
  - Lordo tabellare: 25.200 € all'ingresso alla primaria, 42.100 € al massimo alle superiori.
  - Il potere d'acquisto è sceso dell'1,6% in un anno, il terzo calo peggiore nella UE [stampa su Eurydice].
  - La pagina Italia di Eurydice non menziona indennità per sedi disagiate.
- **Contratto 2025-27** (firmato l'1/7/2026). L'aumento medio dei docenti a regime è di 143 € lordi al mese. Lordi annui dal 2027, tabellare con tredicesima più retribuzione professionale docenti (serie `05f_stipendi_ccnl_2027`):
  - primaria: 28.246 € all'ingresso, 33.934 € a 15-20 anni, 41.170 € a 35 anni;
  - superiori: 30.366 € all'ingresso, 47.226 € a 35 anni [Fatto].
  - Netto stimato all'ingresso: 1.694 € al mese su 13 mensilità [Stima, regole IRPEF 2026 semplificate]. È coerente con i circa 1.700 € citati da sindacati e governo.
- **Retribuzione media del comparto.** Circa 33.100 € nel 2023, secondo il Conto annuale RGS riportato dalla stampa. Il portale non è stato consultato direttamente [stampa].

### 2. Stesso stipendio, affitti diversi

Serie `05f_affitti_stipendio_regioni` e `05f_affitti_stipendio_citta`. Il canone medio annuo per m² è quello dei nuovi contratti ordinari di lungo periodo registrati nel 2025 (OMI, tab. 53 e 54, lette dal PDF). È più basso dei prezzi degli annunci: con Idealista Milano sarebbe circa 1.350 € al mese invece di 1.030.

| Dove | Canone €/m² all'anno | Affitto di 60 m² al mese | Quota del netto d'ingresso (1.835 €) | Resta dopo l'affitto |
|---|---|---|---|---|
| Milano | 206 | 1.030 € | 56% | 805 € |
| Firenze | 167 | 835 € | 45% | 1.000 € |
| Roma | 162 | 811 € | 44% | 1.024 € |
| Bologna | 156 | 782 € | 43% | 1.054 € |
| Torino | 113 | 567 € | 31% | 1.269 € |
| Napoli | 92 | 459 € | 25% | 1.376 € |
| Palermo | 69 | 343 € | 19% | 1.493 € |
| Lombardia (regione) | 111 | 556 € | 30% | 1.280 € |
| Lazio | 108 | 538 € | 29% | 1.297 € |
| Calabria | 37 | 187 € | 10% | 1.649 € |
| Italia | 82 | 408 € | 22% | 1.428 € |

[Fatto per i canoni; Stima per il resto]

- **A Palermo, dopo l'affitto, resta l'85% in più che a Milano.** L'Osservatorio CPI stima che il livello dei prezzi a Milano sia del 50% più alto che a Napoli [Fatto, studio].
- **Le province autonome fanno già da sé.** Bolzano paga ai docenti fino a 7.500 € lordi l'anno in più [stampa]. Trento ha stipendi provinciali propri. Il resto d'Italia ha una sola tabella nazionale.
- **Il Piano casa nazionale** (DL 66/2026, L. 116/2026) mette i docenti e il personale ATA fuori sede tra le priorità per l'affitto calmierato, con un fondo di 100 milioni. A dicembre 2026 non risulta ancora un bando [stampa].
- **Lettura [Valutazione].** Al Nord il problema non è solo «quanto» si guadagna, ma che un neoassunto venuto da lontano spende metà del netto per l'affitto. Si spiegano così le rinunce ai ruoli, le domande di trasferimento appena possibile e i 4.300 posti non coperti in Lombardia nel 2025/26.

### 3. Precari e posti non coperti

Serie `05f_supplenti_trend_regioni`: supplenti annuali e fino al termine, senza le supplenze brevi.

| | 2016/17 | 2024/25 |
|---|---|---|
| Supplenti su posti comuni, Italia | 73.300 (10,2%) | 97.100 (13,4%) |
| Supplenti sul sostegno, Italia | 51.900 (37,2%) | 139.700 (55,9%) |
| Totale supplenti, quota | 14,6% | 24,3% |
| Centro-Nord, quota | 18,4% | 27,5% |
| Mezzogiorno, quota | 8,6% | 19,2% |
| Lombardia, quota | 20,8% | 29,3% |
| Campania, quota | 7,8% | 16,1% |

[Fatto; Stima per le aggregazioni]

- **Quattro quinti della crescita (88.000 su 112.000) sono sul sostegno**, già trattato in 05-C11. Anche sui posti comuni però i supplenti crescono di 24.000, mentre i docenti di ruolo calano di 13.000 [Fatto].
- **Assunzioni in ruolo 2025/26.** Autorizzate 48.504 (DM 137/2025), fatte 29.685 al 24/9. Al 24/9 c'erano 182.641 supplenze annuali, di cui 76.100 sul sostegno [dati MIM riportati da Tecnica della Scuola]. Lombardia: 7.826 assunti su 12.129 posti; Veneto: 3.831 su 5.094 [stampa].
- **Assunzioni in ruolo 2026/27.**
  - Autorizzate 46.642 (DM 136/2026), con circa 46.800 posti vacanti dopo la mobilità.
  - Per il ministro le assunzioni coprono circa l'80% dei posti.
  - Circa 9.400 posti sono andati persi per mancanza di candidati nelle graduatorie [stampa].
- **Matematica e scienze.** Non esiste un dato pubblico sui posti scoperti per classe di concorso: A026 matematica, A027 matematica e fisica, A028 matematica e scienze, A020 fisica. La stampa segnala graduatorie STEM esaurite e, in Lombardia, per A028 nel 2026/27 «0 posti da graduatorie a esaurimento e 8 da concorso». Mancano i numeri: vedi *Dati mancanti*.

### 4. Mobilità ed età

Serie `05f_eta_docenti_regioni` (MIM 2024/25) e `05f_eta_docenti_ue` (Eurostat).

- **Età per regione, docenti di ruolo:**
  - più di 54 anni: Italia 42,9%; Basilicata 51,5%, Campania 51,3%, Calabria 50,8%, Sicilia 50,2%; Emilia-Romagna 34,8%, Lombardia 35,8%.
  - meno di 35 anni: Italia 5,6%; Lombardia 9,2%, Emilia-Romagna 8,2%; Sicilia 2,2%, Campania e Basilicata 2,8%.
  - Tra i supplenti ha meno di 35 anni il 30% (Lombardia 42%, Sardegna 16%) [Fatto; Stima per le quote].
- **Confronto UE (ISCED 1-3, 2024):**
  - 50 anni e più: Italia 54,3%, UE 40,4%;
  - 60 anni e più: Italia 19,1%, UE 11,3%;
  - sotto i 30 anni: Italia 4,9%, UE 8,0%.
  - La quota di giovani sale dal 2021 con le assunzioni PNRR [Fatto].
- **Mobilità.**
  - 2025/26: 50.338 domande soddisfatte, di cui 14.081 tra province.
  - 2026/27: 59.536 movimenti, di cui 10.963 tra province.
  - Nel 2023 un terzo dei trasferimenti accolti andava da Nord a Sud [stampa su esiti MIM].
  - Il vincolo di tre anni per i neoassunti (art. 13 d.lgs. 59/2017, modificato dal DL 36/2022) è stato reso più flessibile dal contratto sulla mobilità 2025-28 [stampa].
  - Non è pubblico il numero delle domande presentate né l'origine dei neoassunti.
- **Ricambio nella stessa scuola.**
  - Nel 2017/18 restava nella stessa scuola l'anno dopo il 67% dei docenti delle medie, l'83% della primaria e il 75% delle superiori (Fondazione Agnelli, riportato dalla stampa).
  - Non esiste un dato recente per Nord e Sud né per scuola [Fatto].
- **Lettura [Valutazione].** Il territorio crea due problemi opposti:
  - al Nord mancano docenti, i precari sono tanti e il ricambio è alto;
  - al Sud i docenti sono stabili ma anziani, e i giovani bravi non trovano posto.
  - Le scuole difficili del Sud e delle periferie soffrono un terzo problema: sono il primo posto da cui si chiede di andare via (Barbieri e altri 2011).

### 5. Dirigenti, segreterie, formazione

- **Dirigenti scolastici.**
  - Scuole in reggenza: circa 450 nel 2025/26 e 439 nel 2026/27 (5,9%).
  - Assunzioni autorizzate nel 2026/27: 365, molte al Nord.
  - Secondo l'associazione Dirigentiscuola le scuole vacanti sono più di 700 [stampa].
  - Il dimensionamento della L. 197/2022 riduce le istituzioni da 7.473 (2024/25) a circa 7.390 (2026/27) [Fatto e stampa].
- **Personale ATA** (serie `05f_ata_regioni`, MIM 2024/25).
  - 179.300 di ruolo e 56.500 supplenti (23,9%).
  - Centro-Nord 28,7%, Mezzogiorno 16,4%.
  - Ha più di 54 anni il 67% del personale di ruolo (Sardegna 86%, Lombardia 57%). Nei prossimi dieci anni andrà in pensione la maggioranza delle segreterie [Fatto; Valutazione].
  - Nel 2026/27 sono autorizzate 12.284 assunzioni ATA su circa 34.000 posti vacanti; 663 posti da direttore amministrativo restano senza titolare [stampa].
- **Formazione** (OCSE TALIS 2024, secondaria I grado).
  - L'83% giudica utile la formazione fatta (OCSE 55%).
  - Il 63% non ne fa di più per mancanza di incentivi, il 61% per mancanza di tempo.
  - Ha un mentore il 16% dei nuovi docenti.
  - La «formazione incentivata» del DL 36/2022 (520 milioni per il 2026-2029, circa 6.000 € lordi l'anno a chi viene premiato) non ha dati pubblici di adesione [Fatto; stampa].

### 6. Gli studi italiani sulla stabilità dei docenti

- **Barbieri, Rossetti, Sestito**, *Economics of Education Review* 2011.
  - Con il trasferimento a sola anzianità, i docenti chiedono di lasciare le scuole con alunni più difficili e di avvicinarsi a casa.
  - Le scuole svantaggiate restano ai docenti meno esperti, in attesa di partire.
  - In un lavoro successivo, una quota più alta di docenti che chiedono di andarsene si accompagna a punteggi INVALSI più bassi, soprattutto nelle scuole svantaggiate [Fatto].
- **Aparicio Fenoll e Quaranta**, IZA DP 16380, 2023, su dati INVALSI 2012-2022.
  - Il docente non di ruolo abbassa i risultati di 0,21 deviazioni standard, effetto spiegato dalla minore esperienza.
  - I contratti di meno di un anno costano circa 0,1 deviazioni standard in più [Fatto].
- **Altri studi.** Altri lavori su dati INVALSI (Antonini e altri 2025; volume INVALSI 2025) trovano effetti diversi per grado e materia e più forti sugli alunni svantaggiati. Il presidente INVALSI ha dichiarato che i supplenti non pesano: è una dichiarazione, non uno studio [Fatto].

## Cosa funziona altrove

Serie `05f_incentivi_sedi_difficili_estero`.

- **Francia, REP e REP+.**
  - Indennità di 1.734 € l'anno nelle scuole REP e fino a circa 5.100 € nelle REP+, più punti per la mobilità.
  - L'aumento dell'indennità REP+ tra il 2017 e il 2019 ha alzato di 3,1 punti la quota di docenti che chiedono una REP+ come prima scelta, circa 1,4 punti ogni 1.000 € (Insee 2023). Attira soprattutto i giovani.
  - La Corte dei conti francese (2018) trova che i docenti di quelle scuole restano i meno esperti, se la gestione del personale resta rigida.
  - [Fatto] **Lezione [Valutazione]:** i soldi aiutano, ma solo insieme a regole di assegnazione che non mandino lì solo i neoassunti.
- **Portogallo.**
  - Contributo all'affitto fino a 200 € al mese per chi insegna a più di 70 km da casa (dal 2023, prima Lisbona e Algarve).
  - Dal 2024 contributo allo spostamento di 150-450 € al mese, nel 2025/26 per tutti oltre 70 km, maggiorato nelle zone carenti.
  - Nel 2024/25 ne hanno beneficiato 2.807 docenti in 234 scuole; costo 2025/26 circa 25 milioni.
  - Non è stato valutato [Fatto].
- **Inghilterra.**
  - Premio di 3.000-6.000 £ netti l'anno ai docenti di matematica, fisica, chimica e informatica nei primi anni di carriera, nelle scuole svantaggiate (ex «levelling up premium»).
  - Nel pilota 2018-20 un premio di 2.000 £ (circa l'8% dello stipendio) ha aumentato del 23% la probabilità di restare dopo due anni.
  - Costo: circa 63.000 £ per docente trattenuto, contro 92.000 £ per formarne uno nuovo (Sims e Benhenda 2022) [Fatto].
- **Stati Uniti.**
  - Carolina del Nord: 1.800 $ l'anno in matematica, scienze e sostegno nelle scuole povere ridussero il turnover del 12% (Clotfelter e altri 2008).
  - Florida: il bonus nelle materie carenti ha ridotto gli abbandoni fino al 32% (Feng e Sass 2018).
  - Talent Transfer Initiative: 20.000 $ per spostare docenti bravi in scuole deboli. Ha coperto l'88% dei posti e migliorato la primaria di 4-10 percentili, ma quando il premio finisce la permanenza torna come prima (Glazerman e altri 2013) [Fatto].
- **Italia, un precedente fuori dalla scuola.** La L. 133/1998 prevede incentivi economici e di carriera per i magistrati nelle sedi disagiate [Fatto]. È la prova che il pubblico impiego italiano conosce già l'indennità di sede.
- **Che cosa non è dimostrato.** Non ci sono valutazioni serie degli alloggi per docenti (Stati Uniti, Portogallo). Nessuno studio ha trovato che il premio funzioni senza una regola di permanenza o di carriera [Valutazione].

## Azioni candidate

**Premessa sui costi.** Lo Stato paga sopra il lordo i contributi a suo carico e l'IRAP, circa +32,7% (24,2% + 8,5%). Le stime lo includono. Docenti statali 2024/25: circa 976.000, di cui 237.000 supplenti.

| # | Azione | Che cosa cambia | Costo (mld €/anno, a regime) | Chi paga e copertura | Strumento | UE e Costituzione | Sovrapposizioni |
|---|---|---|---|---|---|---|---|
| 1 | **Indennità per le scuole difficili, con permanenza** | Nelle scuole del 10% (o 20%) più svantaggiato secondo l'indice INVALSI di 05-C7, tutti i docenti e il personale ATA, di ruolo e supplenti in proporzione al servizio, ricevono 2.500 € lordi l'anno. Dal quarto anno di permanenza nella stessa scuola la cifra sale a 3.500 €. Chi resta 3 anni ha punti in più nella mobilità. Sono incluse le scuole delle periferie del Nord e del Sud. | Decile: circa 98.000 docenti × 2.500 € × 1,327 = **0,32** (0,38 con la maggiorazione). Quintile: **0,65-0,75** [Stima] | Stato. Riorientamento del fondo per la «formazione incentivata» del DL 36/2022 (circa 0,13 l'anno, RIALLOCAZIONE), più fondo speciale alimentato da spese fiscali | Legge di bilancio per le risorse aggiuntive vincolate; contratto collettivo per i criteri (sostituisce e allarga il piccolo fondo contrattuale per le «aree a rischio») | Art. 3 e 36 Cost.: la differenza è ragionevole se legata alla sede, non alla persona (precedente L. 133/1998). Clausola 4 dell'accordo UE sul lavoro a termine (Direttiva 1999/70; causa C-450/21 sulla Carta del docente): l'indennità va anche ai supplenti, altrimenti è discriminatoria | Usa l'indice di 05-C7 senza toccare la quota per le scuole; si somma all'indennità di sede delle aree interne (04-P6), da non cumulare oltre un tetto |
| 2 | **Casa per chi insegna lontano da casa** | Contributo all'affitto di 250 € al mese per 3 anni ai docenti e al personale ATA neoassunti o supplenti annuali con sede a più di 100 km dalla residenza, nelle province dove il canone medio OMI supera 90 €/m² l'anno (oggi Lombardia, Lazio, Toscana, Emilia-Romagna, più le città sopra la soglia). Una quota del fondo del Piano casa (L. 116/2026) e degli alloggi pubblici e demaniali vuoti va a residenze per il personale della scuola. | 30.000-50.000 persone × 3.000 € = **0,09-0,15**, più il costo fiscale se il contributo è esentasse [Stima] | Stato. Fondo speciale; per gli alloggi, il fondo esistente del Piano casa e il FESR 2021-27 fino al 2029 | Legge (contributo come welfare non retributivo, d.lgs. 165/2001 e TUIR); accordi con Regioni e Comuni per gli alloggi | Criterio di distanza, non di origine: compatibile con la libera circolazione (art. 45 TFUE). Supplenti inclusi (clausola 4). Le Regioni possono aggiungere aiuti per la casa ma non toccare lo stipendio (art. 117, c. 2, lett. l) | Sostituisce l'azione 3b di `scuola_territori.md`; si coordina con il Piano casa e con le politiche abitative dell'area 04 |
| 3 | **Matematica e scienze dove mancano** | Premio di 3.000 € lordi l'anno per i primi 5 anni ai docenti di matematica, fisica e scienze (A020, A026, A027, A028 e affini) che prendono servizio nelle province con posti scoperti in quelle classi; percorsi abilitanti da 60 CFU gratuiti e in orario per i supplenti di queste materie. Il MIM pubblica ogni anno i posti scoperti per classe di concorso e provincia. | 10.000-15.000 docenti × 3.000 € × 1,327 = **0,04-0,06**; percorsi 0,02 [Stima] | Stato. Fondo speciale; FSE+ per i percorsi fino al 2029 | Contratto collettivo su legge di finanziamento; decreto MUR-MIM per i percorsi | Come l'azione 1: premio legato alla sede e alla materia, con criterio pubblico (art. 3 e 97 Cost.) | Rafforza 05-C4 (lauree STEM) e il divario di genere in matematica di 05-C12 |
| 4 | **Posti vacanti coperti dal ruolo, non dai supplenti** | Ogni posto vacante e disponibile per due anni di fila va al ruolo. Concorsi regionali ogni anno, con graduatorie che scorrono per tre anni. Percorso abilitante riservato e selettivo per chi ha almeno tre anni di servizio, con prova finale. Le assunzioni non fatte entro il 31 agosto si recuperano entro dicembre. Nessun posto si perde per «tempi stretti». | Le retribuzioni sono già pagate ai supplenti. Aggiuntivi: estate per chi oggi è pagato fino al 30 giugno, e carriera. **0,10-0,25** [Stima], meno le condanne evitate (risarcimenti da 4 a 24 mesi, DL 131/2024) | Stato. RIALLOCAZIONE dentro la spesa per supplenze; fondo speciale per il resto | Legge (reclutamento, d.lgs. 59/2017) | Art. 97, c. 4 Cost.: il concorso resta la regola; le riserve vanno bene se c'è una vera selezione (Corte cost. 187/2016 dopo Mascolo). UE: risponde alla causa Mascolo (C-22/13, 2014), alla condanna sull'ATA (C-155/25, 13/5/2026) e alla procedura d'infrazione 2014/4231 sui docenti, ancora aperta | Per il sostegno c'è già 05-C11: qui solo i posti comuni e l'ATA |
| 5 | **Mentore per ogni nuovo docente, formazione in orario** | Ogni docente nei primi due anni ha un mentore della stessa scuola, con 2 ore di cattedra in meno o 1.200 € l'anno. Si parte dalle scuole delle azioni 1 e 3. Una parte delle ore di programmazione diventa formazione in orario, scelta dal menu di 05-C7 (feedback, osservazione tra colleghi). | 30.000 mentori × 1.200 € × 1,327 = **0,05** [Stima] | Stato. Stessa RIALLOCAZIONE del DL 36/2022 dell'azione 1 (senza contarla due volte: in tutto 0,13) | Contratto collettivo (orario e funzioni) con norma di legge sull'anno di prova | Nessun problema | Completa 05-C7 (menu) e 05-C6 (formazione sull'AI) |
| 6 | **Segreterie che reggono e scuole con un dirigente** | Le scuole in reggenza scendono a zero con concorsi regolari per dirigenti scolastici. Ogni posto da direttore amministrativo vacante si copre entro un anno. In ogni provincia nasce una segreteria di rete per stipendi, contratti e gare, a servizio delle scuole piccole, con 1.500 assistenti amministrativi in più assunti sui posti vacanti. | 439 dirigenti (al netto dell'indennità di reggenza) e 663 direttori: circa **0,05**. 1.500 assistenti × 32.000 € × 1,327 = **0,06**. Totale **circa 0,11** [Stima] | Stato. Fondo speciale; i posti vacanti ATA sono in buona parte già in organico | Legge e decreto MIM; contratto collettivo per le funzioni | Art. 97 Cost.: concorsi | Si collega a 09-C6 (lavoro pubblico misurato) e a 09-C14 (Stato che arriva da solo) |
| 7 | **I dati sui docenti in chiaro** | Ogni anno il MIM pubblica in dati aperti, per provincia e classe di concorso: posti vacanti, assunzioni, posti scoperti al 1° settembre e al 31 ottobre, supplenze, domande di mobilità, ricambio dei docenti per scuola (in forma aggregata, mai per nome), reggenze e posti ATA. | **meno di 0,005** [Stima] | Stato | Decreto MIM | Privacy: solo dati aggregati | Alimenta il cruscotto dell'azione 5 di `scuola_territori.md` e l'indice di 05-C7 |

**Ordine di grandezza complessivo.**
- Versione essenziale (azione 1 al decile e azioni 2-7): circa **0,7-1,0 miliardi** l'anno.
- Versione piena (azione 1 al quintile): circa **1,1-1,4 miliardi**.
- La copertura interna certa è piccola: la formazione incentivata vale circa 0,13. Il resto richiede spese fiscali o il fondo speciale. Il «dividendo demografico» (RA60) è già usato per 05-C11 e 05-C12 e non va contato due volte [Stima; Valutazione].
- Per confronto, ogni 1% di aumento generale a tutti i docenti costa circa 0,4 miliardi [Stima su un monte salari docenti di circa 40 miliardi, da verificare con la RGS].

## Scelte politiche aperte [Valutazione]

1. **Aumento per tutti o soldi dove servono.** Con la stessa cifra si può alzare di circa il 2-3% lo stipendio di tutti, avvicinando la carriera alla media UE, oppure pagare molto di più chi insegna nelle scuole difficili e nelle materie carenti. La prima scelta è più giusta verso la categoria, la seconda più efficace sui divari.
2. **Indennità per la sede o stipendi diversi per territorio.** Uno stipendio legato al costo della vita (le vecchie «gabbie salariali», proposte di recente) aiuta il Nord ma riduce il reddito reale di chi insegna al Sud. Indennità di sede e aiuti per la casa raggiungono lo scopo senza toccare la tabella nazionale.
3. **Restare o tornare a casa.** Vincoli di permanenza più lunghi stabilizzano le scuole del Nord e quelle difficili, ma limitano il diritto, molto sentito, di tornare vicino alla famiglia. Il premio rende la permanenza conveniente senza imporla.
4. **Premiare una materia o una sede.** Pagare di più matematica e scienze, come in Inghilterra, crea differenze tra colleghi della stessa scuola. Va deciso se è accettabile.

## Dati mancanti

- **Posti scoperti per classe di concorso e provincia** (matematica, scienze, inglese, sostegno), al 1° settembre e dopo: il MIM li ha (SIDI) ma non li pubblica.
- **Ricambio dei docenti per scuola** (quota che cambia scuola ogni anno) e collegamento con i risultati INVALSI per scuola. Serve una richiesta dei microdati al Servizio statistico INVALSI e al MIM.
- **Domande di mobilità** presentate, per provincia di origine e di destinazione, e assegnazioni provvisorie.
- **Reggenze dei dirigenti per regione** (ci sono solo le note dei singoli Uffici scolastici regionali) e numero dei direttori amministrativi «facenti funzione».
- **Conto annuale RGS 2023-2024** per categoria (docenti, ATA, dirigenti) e per regione: la retribuzione media qui viene dalla stampa.
- **Eurydice 2024/25 in potere d'acquisto** e dati OCSE oltre il 2022 nell'interfaccia dati (sono nelle note paese, ma non in tabella).
- **Netto ufficiale:** il netto qui è una stima GovernAI con regole IRPEF semplificate (serie `05f_stipendi_ccnl_2027`).
- **Canoni per provincia:** OMI pubblica solo regioni e otto grandi città. Le quotazioni per zona OMI si scaricano con registrazione e non sono state usate.
- **Adesione alla formazione incentivata** (DL 36/2022) e partecipazione alla formazione in servizio per regione.
- **Valutazioni italiane** di incentivi di sede: non ne esistono. L'azione 1 dovrebbe partire con un confronto a soglia sull'indice di 05-C7.

## Fonti

**Dati scaricati dallo script**
- OCSE, Education at a Glance, API SDMX: https://sdmx.oecd.org/public/rest/data/OECD.EDU.IMEP,DSD_EAG_SAL_ACT@DF_EAG_SAL_ACT_TCH_REL,/all?format=csvfile ; DSD_EAG_SAL_STA@DF_EAG_SAL_STA_TCH ; DSD_EAG_SAL_TREND@DF_EAG_SAL_TREND_ACT
- Eurostat educ_uoe_perp01: https://ec.europa.eu/eurostat/databrowser/view/educ_uoe_perp01/default/table
- MIM, open data personale scuola (DOCTIT, DOCSUP, DOCSUPXXV, ATATIT, ATASUP, 2016/17 e 2024/25): https://dati.istruzione.it/opendata/opendata/catalogo/elements1/
- Agenzia delle entrate, OMI, *Rapporto immobiliare 2026 – Il settore residenziale*, tab. 53-54 (copia usata): https://inumeridibolognametropolitana.it/sites/inumeridibolognametropolitana.it/files/altri_enti/omi/ri2026_residenziale20260521.pdf ; pagina ufficiale: https://www.agenziaentrate.gov.it/portale/schede/fabbricatiterreni/omi/pubblicazioni/rapporti-immobiliari-residenziali

**Cifre trascritte (tutte in `05f_cifre_trascritte` con fonte e URL)**
- ARAN, CCNL Istruzione e ricerca 2025-27, tab. A1, A2, A5: https://lentepubblica.it/wp-content/uploads/2026/07/2026_07_01_CCNL_C_IR_2025-2027-completo.pdf
- OCSE, EAG 2026, nota Italia: https://www.oecd.org/en/publications/education-at-a-glance-2026_c0e523a9-en/italy_da0c3097-en.html
- OCSE TALIS 2024, nota paese (INVALSI): https://invalsi-areaprove.cineca.it/docs/2025/Indagini_Internazionali/RAPPORTI/TALIS_Nota_Paese_OCSE.pdf
- Eurydice, stipendi 2024/25: https://eurydice.eacea.ec.europa.eu/data-and-visuals/teachers-salaries
- MIM, DM 136/2026 assunzioni: https://lentepubblica.it/wp-content/uploads/2026/08/Decreto-Ministeriale-136.10-07-2026.pdf ; DPCM 7/10/2025: https://funzionepubblica.gov.it/media/cxehn5nf/dpcm_07_10_25_autorizzazione_mim_posti_as_2025_26.pdf
- Tecnica della Scuola (dati MIM 2025/26): https://www.tecnicadellascuola.it/docenti-immissioni-in-ruolo-precari-e-idonei-2025-26-quasi-20mila-posti-non-assegnati-e-i-precari-aumentano-gia-180mila-contratti-annuali ; mobilità: https://www.tecnicadellascuola.it/mobilita-docenti-2025-2026-dati ; https://www.tecnicadellascuola.it/esiti-mobilita-docenti-2026-posti-e-bollettini-59-536-movimenti-totali-i-dati-cisl-scuola
- Orizzonte Scuola: https://www.orizzontescuola.it/assunzioni-docenti-oltre-7mila-posti-non-coperti-lombardia-oltre-un-terzo-veneto-e-liguria-tra-le-regioni-con-le-maggiori-scoperture-tutti-i-dati/ ; https://www.orizzontescuola.it/immissioni-in-ruolo-docenti-2026-27-bruciati-piu-di-9-000-posti-mancanza-di-aspiranti-nelle-graduatorie-o-tempi-troppo-stretti/ ; https://www.orizzontescuola.it/mobilita-2023-il-33-delle-domande-accolte-ha-trasferito-docenti-da-nord-a-sud-la-percentuale-maggiore-di-trasferimenti-e-intraregionale/ ; Piano casa: https://www.orizzontescuola.it/piano-casa-in-gazzetta-ufficiale-legge-116-2026-agevolazioni-per-docenti-fuori-sede-fondi-universitari-e-sconti-affitti/ ; Bolzano: https://www.orizzontescuola.it/stipendi-docenti-in-alto-adige-fino-a-7-500-euro-lordi-in-piu-allanno-in-busta-paga-per-10mila-docenti/
- Il Sole 24 Ore: https://en.ilsole24ore.com/art/profs-the-september-case-59000-transfers-AILLHRMD ; https://en.ilsole24ore.com/art/schools-with-at-least-ten-years-standing-have-been-assigned-an-acting-headteacher-AJoWgIAB ; https://en.ilsole24ore.com/art/oecse-italy-only-21-per-cent-of-students-obtain-a-stem-degree-AHU4OrWC
- Euronews su Eurydice: https://it.euronews.com/my-europe/2026/09/03/ritorno-a-scuola-quali-paesi-ue-pagano-di-piu-gli-insegnanti
- Osservatorio CPI, *Le vere gabbie salariali*: https://osservatoriocpi.unicatt.it/pubblicazioni/2025/le-vere-gabbie-salariali.html

**Studi**
- Barbieri, Rossetti, Sestito (2011): https://ideas.repec.org/a/eee/ecoedu/v30y2011i6p1430-1444.html ; *Teacher motivation and student learning* (2017): https://ideas.repec.org/a/mul/je8794/doi10.1429-86376y2017i1p59-72.html
- Aparicio Fenoll, Quaranta (2023), IZA DP 16380: https://docs.iza.org/dp16380.pdf
- Fondazione Agnelli, mobilità dei docenti: https://www.fondazioneagnelli.it/wp-content/uploads/2017/10/Fondazione_Agnelli_-_Mobilita_docenti_-_testo.pdf
- Antonini e altri (2025), *Scuola democratica*: https://boa.unimib.it/retrieve/c473b7e1-dd85-4e2c-8cd8-93d747dd0f2d/Antonini%20et%20al-2025-Scuola%20democratica-VoR.pdf
- Insee Analyses n. 87 (2023), REP+: https://www.insee.fr/fr/statistiques/7658358 ; Cour des comptes (2018): https://www.vie-publique.fr/sites/default/files/rapport/pdf/184000681.pdf ; ministero francese: https://www.education.gouv.fr/la-remuneration-des-enseignants-7565
- Portogallo: https://eportugal.gov.pt/noticias/professores-deslocados-em-lisboa-e-no-algarve-vao-ter-renda-apoiada ; https://portugal.gov.pt/gc25/comunicacao/noticias/apoio-a-deslocacao-alargado-a-todos-os-professores-e-reforcado-nas-zonas-com-carencia-de-docentes
- Inghilterra: https://www.gov.uk/guidance/levelling-up-premium-payments-for-teachers ; Sims, Benhenda (2022): https://repec-cepeo.ucl.ac.uk/cepeow/cepeowp22-04.pdf
- Stati Uniti: Clotfelter e altri: https://www.nber.org/papers/w12285 ; Feng, Sass: https://econpapers.repec.org/RePEc:wly:jpamgt:v:37:y:2018:i:1:p:112-135 ; Glazerman e altri: https://ies.ed.gov/ncee/pubs/20144003/

**Diritto**
- Corte di giustizia UE, Mascolo (C-22/13, 26/11/2014); UC (C-450/21, ordinanza 18/5/2022, Carta del docente ai supplenti); Commissione c. Italia (C-155/25, sentenza 13/5/2026, ATA): https://infocuriaws.curia.europa.eu/blob/download-file-html/C/2025/C_0155_25_00000000RD_01_P_01/298155-EN-1.html
- Commissione europea, deferimento dell'Italia, procedura 2014/4231 (3/10/2024): https://ec.europa.eu/commission/presscorner/api/files/document/print/it/ip_24_4882/IP_24_4882_IT.pdf
- DL 131/2024, art. 12 (risarcimento da 4 a 24 mesi per abuso dei contratti a termine nella PA); Corte costituzionale 187/2016 (piano di assunzioni come rimedio dopo Mascolo); Corte costituzionale 121/2025 (Carta del docente); L. 133/1998 (incentivi ai magistrati nelle sedi disagiate). *Numeri e contenuti da ricontrollare sui testi ufficiali prima della verifica giuridica.*
