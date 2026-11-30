# Una casa più equa: quanto costa abitare dipende da dove vivi

*Ricerca del 30 novembre 2026 per l'area 04 (casa). Bozza scritta da un agente AI, non rivista da una persona. Calcoli: `dati/script/04b_casa_territori.py`; dati: `dati/serie/04b_*.csv`, registro `_registro_04b.csv`. Legenda: [Fatto] con fonte; [Stima] calcolo GovernAI; [Valutazione] giudizio.*

**Perimetro.** Questa nota non ripete ciò che il programma già copre: recupero degli alloggi ERP vuoti e agenzie sociali per l'affitto (04-P2), Housing First (02-C7), imposta di soggiorno e dati CIN sugli affitti brevi (01-P6), residenze universitarie (05-C4), catasto e IMU (nota `fisco_territori.md`, SF13), cedolare secca e agevolazioni (SF01, SF09, SF11, SF12, FN03). Misura cinque cose che dipendono dal luogo: **accessibilità** di affitti e prezzi rispetto ai redditi, **case non occupate**, **affitti brevi**, **edilizia pubblica**, **studenti e lavoratori** che devono spostarsi.

**Come si legge l'indicatore principale.** «Affitto di 60 m² su reddito» = canone annuo medio al m² dei nuovi contratti registrati (OMI) × 60, diviso per il reddito complessivo lordo per contribuente dichiarato all'IRPEF nel Comune o nella Regione (MEF-DF). Il reddito mediano è stimato interpolando le classi di reddito del file MEF. È un reddito **individuale e lordo**: misura la fatica di chi vive con un solo stipendio. È lo stesso criterio usato da MEF e OMI in *Gli immobili in Italia 2026*, cap. 6.

## In breve

1. **Nelle quattro città più care l'affitto di un bilocale supera il 30% del reddito mediano.** Nel 2025 un appartamento di 60 m² con un contratto ordinario costa in media 1.030 euro al mese a Milano, 835 a Firenze, 811 a Roma e 782 a Bologna. Rispetto al reddito lordo mediano per contribuente del Comune (2024) vale il 47,7% a Milano, il 41,4% a Firenze, il 40,4% a Roma e il 36,5% a Bologna. A Napoli (29,4%) e Torino (28,7%) è poco sotto la soglia, a Genova (22,9%) e Palermo (21,0%) è lontano. Le 19 regioni restano tutte sotto il 30%: la media regionale nasconde le città. Superano il 25% Lazio (29,7%), Lombardia (27,8%) e Toscana (25,4%). [Fatto OMI e MEF; Stima per i rapporti]
2. **Gli affitti dei nuovi contratti sono cresciuti più del doppio dei redditi.** Tra il 2016 e il 2025 il canone medio dei contratti ordinari di lungo periodo è salito del 54% a Firenze, del 51% a Bologna, del 48% a Milano, del 46% a Torino e del 40% a Roma. Napoli e Palermo sono a +29-30%. Nello stesso periodo (2016-2024) il reddito mediano per contribuente di queste città è cresciuto del 18-23%. A Milano l'affitto di 60 m² è passato dal 39% al 48% del reddito mediano. [Fatto OMI; Stima]
3. **Il problema è concentrato, non diffuso.** MEF e OMI contano nel 2023 **697 Comuni** in cui l'affitto di una casa di 100 m² supera il 30% del reddito medio dei residenti. Sono soprattutto località turistiche costiere e alcuni poli urbani (San Teodoro, Forte dei Marmi, Arzachena, Monte Argentario, Finale Ligure). Altri 4.138 Comuni sono a «bassa sostenibilità», 657 ad alta; per 2.415 il dato manca. Nel complesso il peso del canone sul reddito è sceso leggermente tra il 2018 e il 2023 (da 0,95 a 0,92), ma è peggiorato di oltre il 10% in 752 Comuni. [Fatto]
4. **Le case vuote sono dove la domanda non c'è.** Il 26,8% delle abitazioni non è occupato da residenti (9,56 milioni nel 2023). La quota è del 16% nei capoluoghi di provincia, del 52% nei Comuni con meno di 1.000 famiglie e del 56% dove il centro del Comune è sopra i 600 metri. A Roma, Milano, Bologna e Firenze le abitazioni non occupate da residenti sono solo il 10-13% dello stock. Le case vuote dell'Appennino e delle Alpi non abbassano gli affitti di Milano. [Fatto ISTAT; Stima]
5. **Gli affitti brevi pesano molto nei centri storici, poco sul totale delle città.** Nel settembre 2026 le case intere affittate su Airbnb e attive nell'ultimo anno sono 4,4 ogni 100 abitazioni a Firenze, 3,9 a Venezia, 2,0 a Milano e 1,5 a Roma. Sono concentrate nei centri: il 77% di quelle di Firenze è nel Centro storico, il 76% di quelle di Venezia è nelle isole, il 53% di quelle di Roma nel Municipio I. A Firenze equivalgono a più di un terzo (35%) delle abitazioni non occupate da residenti. Più della metà (53-66%) appartiene a chi gestisce almeno due annunci. [Stima su Inside Airbnb, fonte non ufficiale]
6. **L'edilizia pubblica è piccola, ferma e senza statistica regionale.** Gli enti Federcasa gestiscono 797.034 alloggi ERP, 3,0 ogni 100 famiglie e il 2,2% delle abitazioni. L'OCSE colloca l'Italia tra i Paesi con l'edilizia sociale in affitto tra il 2% e il 10% dello stock, contro una media UE dell'8% e oltre il 20% in Austria, Danimarca e Paesi Bassi. In graduatoria ci sono oltre 650.000 famiglie, 82 domande ogni 100 alloggi esistenti, mentre circa 60.000 alloggi sono vuoti per mancata manutenzione: il 69% di questi è al Nord. [Fatto; Stima per i rapporti]
7. **Gli studenti fuori sede sono 874.000, i posti letto pubblici una frazione.** Nell'a.a. 2025/26 il 51% degli iscritti studia in una provincia diversa da quella di residenza (399.000 fuori regione). Milano ne attira 120.000, Roma 74.000, Torino 53.000, Bologna e Padova 46.000 ciascuna. Il Piano housing del MUR dichiara 63.200 posti letto «attivati», di cui circa 33.000 realizzati: 3,8 posti realizzati ogni 100 fuori sede. [Fatto MUR; Stima]

## 1. Affitti, prezzi e redditi nelle grandi città

Fonti: OMI-Agenzia delle entrate, *Rapporto immobiliare residenziale 2026* (dati 2025), tab. 39, 54 e 57, https://www.agenziaentrate.gov.it/portale/documents/20143/263076/RI2026_Residenziale20260521.pdf/892125df-86a3-c21a-f8a1-86323f45ae93; *Rapporto immobiliare 2017* (dati 2016), tab. 30 e 40, https://www.agenziaentrate.gov.it/portale/documents/20143/263178/rapporto+immobiliare2017_RI_2017_QuadroGenerale_15052017.pdf/a5d10a1d-b106-4f0b-44d2-8010c5c40a13; MEF-DF, open data IRPEF su base comunale 2016 e 2024, https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?opendata=yes. Serie `04b_citta_affitto_reddito`, `04b_soglie_accessibilita`.

| Città | Canone €/m² anno 2025 (var. dal 2016) | Affitto 60 m² al mese | Reddito mediano 2024 (var. dal 2016) | Affitto 60 m² / reddito mediano | Prezzo medio di una casa venduta / reddito mediano |
|---|---|---|---|---|---|
| Milano | 206 (+48%) | 1.030 | 25.919 (+21%) | **47,7%** | 17,0 (14,9 nel 2016) |
| Firenze | 167 (+54%) | 835 | 24.212 (+20%) | **41,4%** | 11,7 |
| Roma | 162 (+40%) | 811 | 24.108 (+22%) | **40,4%** | 11,2 |
| Bologna | 156 (+51%) | 782 | 25.724 (+22%) | **36,5%** | 10,4 |
| Napoli | 92 (+30%) | 459 | 18.751 (+19%) | 29,4% | 10,7 |
| Torino | 113 (+46%) | 566 | 23.679 (+20%) | 28,7% | 7,8 |
| Genova | 87 (+34%) | 436 | 22.860 (+18%) | 22,9% | 7,9 |
| Palermo | 69 (+29%) | 342 | 19.552 (+23%) | 21,0% | 6,8 |

[Fatto per canoni, prezzi e redditi medi; Stima per mediani e rapporti]

- **Rispetto al reddito medio** (più alto del mediano perché include i redditi elevati) l'affitto di 60 m² vale il 31,4% a Firenze, il 29,9% a Roma e il 29,5% a Milano. Rispetto al reddito medio da lavoro dipendente del Comune vale il 36,8% a Firenze, il 33,0% a Roma, il 32,4% a Bologna e il 31,9% a Milano. [Stima]
- **I contratti transitori** (fino a 18 mesi, tipici di studenti e lavoratori in arrivo) costano meno al m² dei contratti lunghi nelle stesse città (Milano 167, Roma 133, Firenze 121 €/m²), ma riguardano case più piccole. [Fatto]
- **Il prezzo medio di una casa venduta** è sceso a Roma, Firenze, Genova, Napoli e Palermo tra il 2016 e il 2025; a Milano è salito da 318.300 a 439.700 euro (+38%). Il dato è il valore medio delle compravendite, non un indice a qualità costante: riflette anche il tipo di case vendute. [Fatto]
- **Chi compra e chi affitta.** A Milano chi acquista dichiara un reddito molto superiore a quello medio dei residenti; a Firenze e Bologna il rapporto è stabilmente tra 1,45 e 1,55. Chi affitta, invece, dichiara meno del residente medio (0,65-0,95), tranne a Napoli (1,04-1,13). I nuovi locatari nel 2023 sono 1.486.143, per il 54% sotto i 36 anni, con un reddito medio di 25.080 euro (18.541 gli under 36). (*Gli immobili in Italia 2026*, cap. 6, https://www.agenziaentrate.gov.it/portale/gli-immobili-in-italia-2026) [Fatto]

## 2. Regioni e capoluoghi

Fonti: RI 2026, tab. 31 e 53; *Gli immobili in Italia 2026*, cap. 6, tab. A6.5 e A6.8; MEF-DF IRPEF 2018, 2023, 2024. Serie `04b_regioni_affitto_reddito`, `04b_capoluoghi_locazione_gii2026`, `04b_gii2026_accesso_locazione`.

- **Affitto di 60 m² sul reddito mediano, 2025:**
  - *sopra il 25%:* Lazio 29,7%, Lombardia 27,8%, Toscana 25,4%;
  - *tra il 20% e il 25%:* Emilia-Romagna 23,5%, Liguria 22,2%, Sardegna 21,8%;
  - *sotto il 15%:* Molise 13,9%.

  L'Italia nel complesso è al 23,0%. [Stima]
- **Prezzo medio di una casa venduta / reddito mediano:** da 4,8-5,0 anni di reddito in Molise, Basilicata e Calabria a 9,4 nel Lazio e 8,9 in Toscana e Liguria. [Stima]
- **Affitti e redditi 2018-2023 (stesso periodo, fonti ufficiali).**
  - *Media nazionale:* il canone medio al m² pagato dai locatari è cresciuto del 10%, il reddito medio per contribuente del 12,3%.
  - *Dove i canoni sono cresciuti più dei redditi:* Valle d'Aosta (+26% contro +12%), Lombardia (+19% contro +10,5%), Liguria (+16% contro +11%), Friuli-Venezia Giulia (+16% contro +12,6%), Toscana e Basilicata (di poco).
  - *Dove i redditi sono cresciuti più dei canoni:* nel Mezzogiorno. [Fatto per i canoni; Stima per i redditi]
- **Capoluoghi (solo i 20 pubblicati).** Nel 2023 il canone di 100 m² pesa più del 30% del reddito medio dei residenti a Massa (1,47 volte la soglia), Como, Barletta, Ravenna, Milano, Prato, Grosseto, Venezia, Roma e Verbania. Pesa circa metà della soglia a Enna, Cagliari, Campobasso, Caltanissetta, Teramo e Lecce. Questi canoni sono la media di tutti i contratti, concordati compresi, e sono più bassi di quelli dei soli contratti ordinari (Milano 140 €/m² contro 206). [Fatto]

### Quanti territori superano una soglia candidata

| Soglia: affitto di 60 m² oltre il… | Città su 8 (reddito mediano) | Città su 8 (reddito medio) | Regioni su 19 (reddito mediano) |
|---|---|---|---|
| 25% | 6 (tutte tranne Genova e Palermo) | 4 | 3 (Lazio, Lombardia, Toscana) |
| 30% | **4 (Milano, Firenze, Roma, Bologna)** | 1 (Firenze) | 0 |
| 35% | 4 | 0 | 0 |
| 40% | 3 (Milano, Firenze, Roma) | 0 | 0 |

[Stima]

**Per confronto:** il criterio MEF-OMI (canone di 100 m² oltre il 30% del reddito medio) equivale a un affitto di 60 m² oltre il 18% del reddito medio. Con questo criterio i Comuni sopra soglia sono 697. Il numero cambia molto con la definizione: per decidere una soglia serve la tabella per Comune, che MEF e OMI hanno ma non pubblicano (vedi «Che cosa i dati non dicono»). [Valutazione]

## 3. Case non occupate

Fonte: ISTAT, Censimento permanente della popolazione e delle abitazioni, «Abitazioni occupate e non occupate - comuni» (2019, 2021, 2023), https://esploradati.istat.it (flusso DF_DCSS_ABITAZIONI_TV_1); ISTAT, corone urbane e altimetria dei Comuni. Serie `04b_abitazioni_non_occupate_regioni`, `_tipi_comune`, `_province`. «Non occupata» vuol dire non occupata da persone residenti: comprende seconde case, case per turisti, studenti e lavoratori non residenti, e case davvero sfitte.

- **Italia:** 35,6 milioni di abitazioni, 9,56 milioni non occupate (26,8%) nel 2023, in calo dal 28,0% del 2019. [Fatto]
- **Per tipo di Comune (2023):**
  - capoluoghi di provincia: 16,0%;
  - prima e seconda corona delle grandi città: 22,2%;
  - Comuni con più di 4.000 famiglie: 25,6%;
  - Comuni con 1.000-4.000 famiglie: 33,8%;
  - Comuni con meno di 1.000 famiglie: 51,7%;
  - centro comunale sopra i 600 m: 56,0%. [Fatto; Stima per le classi]

  In 2.182 Comuni più della metà delle abitazioni non è occupata da residenti: sono 2,8 milioni di case. [Stima]
- **Per regione:**
  - *più alte:* Valle d'Aosta 56,1%, Molise 44,2%, Calabria 42,2%, Abruzzo 38,7%, Liguria 36,5%, Sicilia 36,1%;
  - *più basse:* Lazio 19,0%, Lombardia 20,6%, Emilia-Romagna 21,3%, Veneto 21,8%. [Fatto]
- **Per provincia:**
  - *più basse:* Prato 7,0%, Cagliari 11,1%, Milano 11,8%, Roma 14,1%, Firenze 14,3%;
  - *più alte:* Sondrio 56,1%, L'Aquila 53,3%, Imperia 50,6%, Savona 49,9%, Belluno e Agrigento 48%.

  Le province con più case vuote sono di due tipi: turistiche (Liguria, Alpi) e in spopolamento (Appennino, Sicilia interna). [Fatto; Valutazione]
- **Nelle città con affitti alti le case non occupate sono poche:** Roma 152.900 (10,5%), Milano 105.400 (12,7%), Napoli 69.700 (15,8%), Venezia 26.500 (17,8%), Firenze 25.400 (12,3%), Bologna 24.800 (10,8%). [Stima su ISTAT 2023]
- **I dati fiscali danno lo stesso quadro** (*Gli immobili in Italia 2026*, cap. 1, tab. 1.6):
  - *nei 788 Comuni ad alta tensione abitativa* (più di metà della popolazione), le case dichiarate «a disposizione» sono l'11,5% contro il 21,4% degli altri Comuni, e quelle affittate il 13,6% contro il 7,7%;
  - *abitazioni non usate da famiglie residenti:* 3,0 milioni nei Comuni ad alta tensione e 6,0 milioni negli altri. [Fatto]

## 4. Affitti brevi

Fonte: Inside Airbnb, file `listings.csv` di settembre 2026, licenza CC BY 4.0, https://insideairbnb.com/get-the-data/. **Non è una fonte ufficiale:** copre una sola piattaforma e ricostruisce gli annunci dal sito. Serie `04b_affitti_brevi_citta`. «Attive» = almeno una recensione negli ultimi 12 mesi.

| Città | Case intere attive | Ogni 100 abitazioni del Comune | Quota nella zona centrale | Su 100 abitazioni non occupate da residenti | Di host con 2+ annunci |
|---|---|---|---|---|---|
| Firenze | 9.005 | 4,35 | 77% (Centro storico) | 35 | 66% |
| Venezia | 5.782 | 3,87 | 76% (isole del centro storico) | 22 | 64% |
| Milano | 16.177 | 1,95 | 23% (Duomo, Brera e quartieri vicini) | 15 | 65% |
| Bologna | 3.167 | 1,38 | 72% (Santo Stefano, Porto-Saragozza) | 13 | 66% |
| Roma | 21.981 | 1,51 | 53% (Municipio I) | 14 | 54% |
| Napoli | 4.792 | 1,09 | 74% (centro storico e Chiaia) | 7 | 54% |

[Stima; la zona centrale è definita da GovernAI con i quartieri di Inside Airbnb]

- **Il codice identificativo nazionale (CIN) o una licenza compare nel 95-98% degli annunci attivi.** Il dato del Ministero del turismo per Comune non è pubblico: esiste un cruscotto riservato agli operatori comunali, e 01-P6 propone di renderlo pubblico. A giugno 2026 la banca dati nazionale (BDSR) conta 726.970 strutture, l'89% con CIN (MiTur, infografica giugno 2026). [Fatto; Stima]
- **Effetti sugli affitti.** Non ho trovato una stima causale della Banca d'Italia sull'effetto degli affitti brevi sui canoni in Italia. Un lavoro della Banca d'Italia (Temi di discussione n. 1379) studia l'effetto della pandemia sugli affitti brevi, non i canoni. Uno studio accademico su sei città italiane (Congiu, Pino e Rondi, Politecnico di Torino, 2021, dati AirDNA e Idealista) stima che un punto percentuale in più di densità Airbnb aumenti i canoni dello 0,37% e i prezzi dello 0,38%, con effetti maggiori nei centri. Un'analisi IRPET su Firenze (nota 38/2024) conclude che l'effetto è forte dove l'offerta è rigida. Gli studi commissionati da Airbnb (Nomisma) trovano effetti marginali sul totale nazionale. [Fatto; Valutazione: l'effetto è probabilmente piccolo sulla media della città e grande in alcuni quartieri]

## 5. Edilizia residenziale pubblica

Fonti: Federcasa, memoria alla Camera, 19.5.2026, https://documenti.camera.it/leg19/documentiAcquisiti/COM08/Audizioni/leg19.com08.Audizioni.Memoria.PUBBLICO.ideGes.90828.19-05-2026-12-28-54.481.pdf; Camera, tema «Politiche abitative» (3.7.2026), https://temi.camera.it/leg19/temi/politiche-abitative.html; OCSE, Affordable Housing Database PH4.2, https://webfs.oecd.org/Els-com/Affordable_Housing_Database/PH4-2-Social-rental-housing-stock.pdf; Il Sole 24 Ore (fonte secondaria su dati Federcasa), https://en.ilsole24ore.com/art/council-houses-lombardy-record-empty-housing-plan-concentrated-north-AIctrpfC. Serie `04b_erp_indicatori`, `04b_affitto_ridotto_o_gratuito_ue`.

- **Stock.** Le fonti non concordano. Federcasa-Nomisma (Osservatorio ERP 2024/25, aprile 2026, citato da fonti secondarie) conta 823.734 alloggi gestiti, di cui 797.034 ERP. SVIMEZ 2025 stima circa 900.000 alloggi, ANCE 980.000. Con il dato Federcasa sono 3,0 alloggi ogni 100 famiglie (3,4 con il dato SVIMEZ) e il 2,2% delle abitazioni. [Fatto; Stima]
- **Bisogno.** Oltre 650.000 famiglie sono in graduatoria (Federcasa), ma un'altra fonte basata sugli stessi dati Federcasa parla di oltre 300.000: il dato non è verificabile. Ogni anno si emettono almeno 40.000 provvedimenti di sfratto (SVIMEZ). Il Fondo nazionale per il sostegno all'affitto (L. 431/1998) non ha più risorse statali dal 2023, dopo 330 milioni nel 2022. Nel 2026 il fondo per la morosità incolpevole ha 20 milioni. [Fatto]
- **Alloggi vuoti.** Gli alloggi ERP non assegnabili per manutenzione sono circa 61.300 (7,7%), più 22.700 occupati abusivamente. Per macroarea, secondo il censimento Federcasa riportato dal Sole 24 Ore, sono 42.378 al Nord (Lombardia 17.352, Veneto 6.474, Emilia-Romagna 5.374), 8.823 al Centro e 10.098 al Sud e nelle Isole. È il punto di partenza di 04-P2. [Fatto, fonte secondaria per la ripartizione]
- **Confronto europeo.**
  - *OCSE:* l'edilizia sociale in affitto vale in media il 7% dello stock nei Paesi OCSE e l'8% nella UE; oltre il 20% in Austria, Danimarca e Paesi Bassi; tra il 2% e il 10% in Italia, dove la quota è calata nell'ultimo decennio. [Fatto]
  - *Eurostat (`ilc_lvho02`):* nel 2025 vive in affitto a canone ridotto o gratuito il 9,3% della popolazione italiana, contro il 10,7% UE, il 22,2% in Francia e il 25,7% nei Paesi Bassi. La voce include le case cedute gratis da familiari, quindi sopravvaluta l'edilizia sociale italiana. [Fatto]
- **Sovraccarico per tipo di territorio (`ilc_lvho07d`, 2025).** Spende oltre il 40% del reddito per la casa il 6,7% della popolazione delle città italiane, contro il 3,7% delle aree rurali (UE: 9,5% e 5,4%). Il dato è su tutta la popolazione, proprietari compresi: tra chi affitta a prezzo di mercato la quota è del 22,3% (04-P2). [Fatto]

## 6. Studenti e lavoratori che devono spostarsi

Fonti: MUR-USTAT, «Iscritti per ateneo, residenza e sede del corso», a.a. 2025/26, https://dati-ustat.mur.gov.it/dataset/iscritti; MUR, comunicato del 2.9.2026, https://www.mur.gov.it/it/news/mercoledi-02092026/universita-housing-mur-superato-il-target-pnrr-oltre-63200-nuovi-posti. Serie `04b_studenti_fuori_sede`, `04b_posti_letto_pnrr`.

- **Fuori sede.** Su 1,70 milioni di iscritti (atenei non telematici), 874.000 studiano fuori dalla provincia di residenza e 399.000 fuori regione. Sono una stima per eccesso dei fuori sede veri, perché includono chi fa il pendolare. [Fatto; Stima]
- **Dove sono.** Le province che ne attirano di più sono Milano (120.300), Roma (74.200), Torino (52.900), Bologna (46.400), Padova (46.100), Firenze (32.600), Pisa (32.300) e Napoli (31.300). In rapporto agli iscritti, il 70-80% degli studenti di Ferrara, Pisa, Venezia, Bologna e Padova viene da fuori provincia. [Fatto]
- **Posti letto.**
  - *Piano housing MUR (PNRR, riforma M4C1 1.7):* 63.200 posti «attivati», di cui circa 33.000 realizzati; per gli altri 30.000 Cassa depositi e prestiti ha firmato gli atti d'obbligo.
  - *Copertura:* 3,8 posti realizzati ogni 100 fuori sede (7,2 contando tutti gli attivati) e 8,3 ogni 100 studenti fuori regione.
  - *Cosa non si sa:* non ho trovato il numero dei posti degli enti per il diritto allo studio per regione, né per quanti anni i posti del PNRR restano vincolati a canone ridotto. [Fatto; Stima]
- **Lavoratori dei servizi essenziali.** Non esiste un dato ufficiale sugli stipendi per città. Il reddito medio da lavoro dipendente dichiarato nel Comune è già un'indicazione: l'affitto di 60 m² ne assorbe il 37% a Firenze, il 33% a Roma, il 32% a Bologna e Milano. [Stima]

  Per un insegnante o un infermiere neoassunto con circa 1.750 euro netti al mese (ipotesi GovernAI da verificare sulle tabelle dei contratti ARAN) l'affitto di 60 m² vale:
  - il 59% dello stipendio netto a Milano;
  - il 48% a Firenze;
  - il 46% a Roma;
  - il 45% a Bologna;
  - il 32% a Torino;
  - il 26% a Napoli;
  - il 20% a Palermo. [Stima]

  È il meccanismo dietro le carenze di personale nelle città del Nord e dietro le richieste di trasferimento verso Sud. Non ho dati sulle domande di mobilità per città. [Valutazione]

## Che cosa i dati non dicono

- **Canoni per Comune e provincia non pubblici.** L'OMI pubblica i canoni dei contratti registrati solo per regione e per le 8 grandi città. *Gli immobili in Italia 2026* pubblica solo i 10 capoluoghi più cari e i 10 meno cari. Per questo non ho potuto contare quante province o capoluoghi superano la soglia candidata. Il MEF ha la tabella per Comune (ha contato i 697 Comuni): va chiesta, insieme al rapporto canone/reddito per zona OMI. Le quotazioni OMI per zona si scaricano solo con registrazione e non sono state usate.
- **Reddito individuale e lordo.** Il rapporto usa il reddito per contribuente, non per famiglia, e lordo, non netto. Sopravvaluta il peso dell'affitto per le coppie con due redditi e lo sottovaluta per chi ha imposte alte. Non tiene conto di risparmi e aiuti dei genitori, decisivi per i giovani. Il mediano è interpolato tra classi di reddito larghe (15.000-26.000 e 26.000-55.000 euro): l'errore può essere di qualche centinaio di euro.
- **Nuovi contratti, non tutti gli affitti.** I canoni OMI sono quelli dei contratti registrati nell'anno: chi ha un contratto vecchio paga meno. I contratti in nero non ci sono. Il confronto 2016-2025 risente del cambiamento delle case affittate, e i redditi si fermano al 2024 mentre i canoni arrivano al 2025.
- **«Non occupata» non vuol dire «sfitta».** Il censimento non distingue seconde case, case per turisti, alloggi di studenti e lavoratori non residenti e case davvero vuote o inagibili. Le dichiarazioni dei redditi distinguono solo «a disposizione». Non esiste una stima ufficiale delle case vuote e abitabili nelle città.
- **Affitti brevi.** Inside Airbnb copre una piattaforma, non Booking o altre, e non è una fonte ufficiale. I dati CIN per Comune o sezione di censimento esistono (banca dati BDSR) ma non sono pubblici. Mancano le abitazioni per sezione di censimento: non ho potuto calcolare la quota di case in affitto breve nei centri storici, solo la quota degli annunci che vi si trova. Una stima causale italiana dell'effetto sugli affitti da fonte ufficiale non l'ho trovata.
- **ERP.** Non esiste una serie ufficiale per regione su alloggi, graduatorie, sfitti e canoni. I totali nazionali variano da 797.000 a 980.000 alloggi; le famiglie in graduatoria da 300.000 a 650.000. La rilevazione nazionale annuale prevista da 04-P2 (art. 5) è la condizione per misurare il problema.
- **Studenti.** «Fuori provincia» include i pendolari. Il numero di posti letto pubblici per regione e la durata dei vincoli sui posti del PNRR non sono stati trovati.
- **Lavoratori essenziali.** Non c'è un dato sugli stipendi netti per città, né sulle rinunce alle assunzioni o sulle richieste di trasferimento causate dal costo della casa.

## Azioni candidate

**Vincoli.**
- Il governo del territorio e l'edilizia residenziale pubblica sono materia concorrente o regionale (art. 117, c. 3 e 4); lo Stato fissa i livelli essenziali (art. 117, c. 2, lett. m) e finanzia.
- Limiti agli affitti brevi toccano la proprietà e l'iniziativa economica (art. 41 e 42): devono essere motivati, proporzionati e basati su dati.
- Il regolamento UE 2024/1028 obbliga dal maggio 2026 le piattaforme a condividere i dati con le autorità.

| # | Azione | Che cosa cambia | Costo l'anno | Sovrapposizioni |
|---|---|---|---|---|
| 1 | **Mappa ufficiale della casa accessibile** | MEF-OMI e ISTAT pubblicano ogni anno, per Comune e zona OMI, il rapporto tra canone e reddito, il prezzo e le case non occupate. L'elenco dei Comuni ad alta tensione abitativa (delibera CIPE 87/2003, 788 Comuni) è sostituito da un elenco aggiornato ogni tre anni con una soglia. Le agevolazioni del canone concordato e le misure dell'azione 2 valgono solo sopra soglia. | 1-3 milioni [Stima] | Completa l'art. 5 di 04-P2 (graduatorie e sfitti ERP) e l'art. 4 di 01-P6 (dati CIN) |
| 2 | **Contributo all'affitto dove l'affitto supera la soglia** | Si ripristina il Fondo affitti, a zero dal 2023, solo nei Comuni sopra soglia. Va alle famiglie con ISEE basso e affitto oltre il 30% del reddito, solo con contratti registrati e preferibilmente concordati, per limitare il trasferimento sui canoni. | ESSENZIALE: 0,25 miliardi (circa 200.000 famiglie × 1.200 €); PIENA: 0,5-0,6 miliardi [Stima] | Si può coprire con SF01 (cedolare libera al 23%, 0,15-0,25) e in parte SF11; si integra con le agenzie sociali di 04-P2 |
| 3 | **Affitti brevi con una soglia per quartiere** | Dove le case intere in affitto breve superano una quota delle abitazioni della zona (per esempio il 5% della zona OMI, dati CIN), il Comune può richiedere un'autorizzazione per le case intere non di residenza o fissare un tetto di notti. Sotto la soglia non cambia nulla. Oggi la soglia sarebbe superata nei centri di Firenze e Venezia e in parte di Roma, Napoli e Bologna. | Stato circa 0; controlli comunali 2-5 milioni, pagati con l'imposta di soggiorno [Stima] | Rende operativo l'art. 4 di 01-P6; non tocca la cedolare (SF01, SF11) |
| 4 | **Casa per chi lavora e studia in città** | Nelle città sopra soglia (oggi Milano, Firenze, Roma, Bologna) una quota del 15-20% dei contratti delle agenzie sociali (04-P2) e degli alloggi ERP recuperati va per 3-5 anni ai nuovi assunti in scuola, sanità e sicurezza, con canone al 25% dello stipendio. I posti letto del PNRR restano vincolati a canone ridotto per almeno 15 anni, con priorità alle province con più fuori sede (Milano, Bologna, Padova, Pisa, Ferrara, Firenze, Torino, Roma). | 10.000-15.000 alloggi × 3.000 € di differenza di canone = 30-45 milioni; i posti letto nei 300 milioni di 05-C4 [Stima] | Usa gli alloggi di 04-P2 e i fondi di 05-C4; aiuta le carenze di personale (aree 05, 06, 09) |
| 5 | **Case vuote dove servono servizi, non dove servono case** | Nelle aree interne (oltre il 50% di case non occupate in 2.182 Comuni) il Comune prende in affitto, con la garanzia delle agenzie sociali, case vuote per medici, insegnanti, operatori sanitari e comunità abitative per anziani. Nelle città la leva resta il recupero ERP (04-P2), non le case private vuote, che sono poche. | 10-30 milioni [Stima] | Con la Strategia aree interne, 04-P2 e la proposta CA-1 (comunità abitative per anziani) |

**Ordine di grandezza complessivo.** Le azioni 1, 3, 4 e 5 costano circa 0,05-0,1 miliardi l'anno. L'azione 2 costa 0,25-0,6 miliardi ed è la sola che sposta risorse in modo significativo: va confrontata con l'offerta di 04-P2 (0,48-0,95 miliardi a regime). Nulla entra in `programma/coperture_menu.csv` finché il panel non lo valuta. [Stima]

## Le scelte politiche che i dati non decidono [Valutazione]

1. **Aiutare chi affitta o costruire case.** Il contributo all'affitto aiuta subito, ma dove l'offerta è rigida una parte finisce nei canoni. Recuperare e costruire alloggi pubblici è lento ma abbassa i canoni nel tempo. I dati dicono dove il problema è acuto, non quale strada scegliere.
2. **Quanto limitare gli affitti brevi.** I dati mostrano una forte concentrazione nei centri storici e un peso piccolo sul totale delle città. Limitarli protegge la residenza nei centri, ma riduce il reddito dei proprietari e l'offerta turistica. Chi decide la soglia, Stato o Comune, è una scelta politica.
3. **Chi ha la precedenza.** Riservare case ai lavoratori essenziali significa toglierle, almeno in parte, a famiglie in graduatoria per bisogno. Bisogna decidere se il criterio è il bisogno o l'utilità del lavoro per la città.
4. **Incentivi o penalità per le case vuote.** Si può premiare chi affitta a canone concordato (IMU ridotta, garanzie) o penalizzare chi tiene la casa vuota (IMU maggiorata). Nelle città le case vuote sono poche, quindi l'effetto di entrambe è limitato.
5. **Quale soglia e quale reddito.** Con il reddito mediano individuale le città sopra il 30% sono 4 su 8; con il reddito medio una sola; con il criterio MEF-OMI i Comuni sopra soglia sono 697. La soglia decide chi riceve aiuti: va scelta prima di guardare i nomi.

## Fonti principali

- OMI-Agenzia delle entrate, *Rapporto immobiliare residenziale 2026* e *2017*: https://www.agenziaentrate.gov.it/portale/schede/fabbricatiterreni/omi/pubblicazioni/rapporti-immobiliari-residenziali
- MEF-DF e Agenzia delle entrate-OMI, *Gli immobili in Italia 2026*, cap. 1 e 6: https://www.agenziaentrate.gov.it/portale/gli-immobili-in-italia-2026
- MEF-DF, open data IRPEF su base comunale 2016, 2018, 2023, 2024: https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?opendata=yes
- ISTAT, Censimento permanente, abitazioni occupate e non occupate per Comune: https://esploradati.istat.it/SDMXWS/rest/data/IT1,DF_DCSS_ABITAZIONI_TV_1,1.0/ALL; corone urbane e altimetria: https://www.istat.it/classificazione/principali-statistiche-geografiche-sui-comuni/
- Eurostat `ilc_lvho02`, `ilc_lvho07d`
- MUR-USTAT, iscritti per residenza e sede: https://dati-ustat.mur.gov.it/dataset/iscritti; MUR, Piano housing: https://www.mur.gov.it/it/housing-universitario
- Federcasa, memoria Camera 19.5.2026; Camera, tema «Politiche abitative»; OCSE PH4.2 (URL nelle sezioni)
- Inside Airbnb (CC BY 4.0): https://insideairbnb.com/get-the-data/
- MiTur, infografica BDSR giugno 2026: https://www.ministeroturismo.gov.it/wp-content/uploads/2026/07/Infografica-Giugno26.pdf
- Congiu, Pino, Rondi (2021), studio su sei città italiane: https://iris.polito.it/retrieve/10fdb5e2-09d7-4969-aeed-12c1b468e146/Congiu_Pino_Rondi_SIE_2021%20%281%29.pdf; IRPET, nota di lavoro 38/2024: https://www.irpet.it/wp-content/uploads/2024/11/Nota-di-lavoro-38.2024.pdf
