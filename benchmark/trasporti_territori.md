# Trasporti più equi: quanto conta dove abiti

*Ricerca del 4 dicembre 2026 per l'area 04 (trasporti). Bozza scritta da un agente AI, non rivista da una persona. Calcoli: `dati/script/04e_trasporti_territori.py`; dati: `dati/serie/04e_*.csv`, registro `_registro_04e.csv`; file scaricati in `dati/raw/04e_*`. Legenda: [Fatto] con fonte; [Stima] calcolo GovernAI con le ipotesi dichiarate; [Valutazione] giudizio. Le tabelle dei PDF (decreto Fondo TPL, Pendolaria) sono lette in automatico con pdfplumber; le altre cifre sono trascritte in `04e_cifre_trascritte` con fonte e URL. Prima di entrare in una scheda vanno riscontrate sul documento.*

**Fonti lette.** ISTAT: Dati ambientali nelle città (flusso SDMX 609_1_DF_DCCV_URBANENV_13, 112 capoluoghi, 2019-2024) e report *Ambiente urbano 2024* (settembre 2026); *Indicatori del parco veicolare 2024* (febbraio 2026); veicoli PRA per provincia (flusso 41_288) e popolazione (22_289); indicatori degli incidenti stradali per provincia (41_287) e comunicato sui dati provinciali 2024; *La geografia delle aree interne nel 2020* e nota tecnica NUVAP sulla mappa 2020. MIT-MEF, decreto n. 337 del 17/12/2025 (riparto del Fondo TPL 2025). Legambiente, *Pendolaria 2025* (dicembre 2025; fonte di settore). AGCM, indagine conoscitiva IC56 sui prezzi dei voli per Sicilia e Sardegna (rapporto finale, bollettino 1/2026). Corte dei conti, *Relazione sullo stato di attuazione del PNRR* (maggio 2026). Eurostat: `tran_hv_psmod`, `tran_r_acci`, `tran_sf_roadus`, `tran_r_vehst`, `road_eqs_carage`, `tran_r_net`, `urb_ctran`, `demo_r_d2jan`.

**Perimetro.** La nota non ripete ciò che il programma già copre: indicizzazione del Fondo TPL, abbonamento unico e tariffa sociale (04-P3); contratti di area, presidi e trasporto a chiamata nelle aree interne (04-P6); fondo di gestione post-PNRR (04-P1); valutazione delle grandi opere (04-P4); merci, camion e consegne (04-P7/P8/P9); bonus clima per chi vive in aree interne senza trasporto pubblico (03-P1). Il pendolarismo fuori regione è già in `benchmark/lavoro_territori.md` (par. 5, serie `02e_pendolari_regioni`): lavora fuori regione il 2,5% degli occupati, con punte in Molise (9,2%) e Umbria (6,7%). Qui si misura solo ciò che cambia con il luogo.

## In breve

1. **Un abitante di Milano ha 16 volte il trasporto pubblico di uno di Caltanissetta.** Nel 2024 i capoluoghi del Mezzogiorno offrono 2.240 posti-km di bus, tram e metro per abitante. Quelli del Nord ne offrono 5.979: 2,7 volte di più. Milano arriva a 16.374, Napoli a 2.937, Palermo a 1.831, Caltanissetta a 202. In 19 capoluoghi su 112 l'offerta è sotto i 1.000 posti-km: ci vivono 1,1 milioni di persone. Al Sud i passeggeri sono 57 per abitante l'anno, al Nord 238. [Fatto ISTAT; Stima per conteggi e medie]
2. **Il Fondo TPL non penalizza il Sud per abitante, ma i costi standard lo farebbero.** Nel 2025 il Fondo dà 109 euro per abitante alle Regioni ordinarie del Mezzogiorno e 106 al Centro-Nord. Si va da 77 euro nelle Marche a 153 in Basilicata. Se tutto il Fondo fosse ripartito con i costi standard di oggi, il Mezzogiorno perderebbe circa 300 milioni l'anno: Puglia −116, Campania −85, Calabria −65. Ne guadagnerebbero Lazio (+241) e Lombardia (+149). I costi standard pagano i servizi che ci sono già, non quelli che mancano. [Fatto MIT-MEF; Stima per la simulazione]
3. **I treni regionali più vecchi sono in Umbria, Molise e Campania.** L'età media è 20,8 anni in Umbria, 19,3 in Molise e 19,0 in Campania, contro 14,7 in Italia. In Campania il 75% dei treni ha più di 15 anni. I treni dei gestori ex concessi sono i più vecchi: 38 anni ARST in Sardegna, 34 Circumetnea in Sicilia, 24 EAV in Campania. Trenitalia ha rinnovato molto: Puglia 8,4 anni, Marche 8,0. [Fatto Legambiente]
4. **Al Sud e nelle isole mancano i binari, non solo i treni.** Sulla rete RFI la Sardegna non ha un chilometro elettrificato. In Sicilia è elettrificato il 58% della rete e a doppio binario il 17%. In Basilicata il doppio binario è il 5%, in Molise il 9%, contro il 46% dell'Italia e il 71% del Lazio. Il PNRR ha speso il 51% dei fondi per l'alta velocità Salerno-Reggio Calabria, contro un obiettivo del 61%. [Fatto Eurostat, Corte dei conti; Stima per le quote]
5. **L'Italia ha più auto di quasi tutta Europa, e il Sud ne ha più del Nord.** Nel 2024 ci sono 701 auto ogni 1.000 abitanti (UE 578). Tredici regioni italiane sono tra le 20 regioni UE con più auto per abitante, su 219; la mediana UE è 570. Le province del Mezzogiorno hanno 709 auto ogni 1.000 abitanti, il Centro-Nord 693; Genova 510, Catania 822. Un'auto su quattro ha 20 anni o più; al Sud solo il 13% del parco è a basse emissioni (Nord 20%). [Fatto ISTAT, Eurostat; Stima per le medie]
6. **Sulle strade si muore il 16% più della media UE, e il calo si è fermato.** Nel 2024 i morti sono 51 per milione di abitanti (UE 44, Germania 33, Spagna 37): appena −4% sul 2019, mentre l'obiettivo UE è −50% al 2030. I tassi più alti non sono tutti al Sud: Umbria 73, Sardegna 72, Trento 70, Abruzzo 68; Lombardia 38. Al Sud gli incidenti sono però più gravi: in 12 province si muore almeno il doppio per incidente rispetto alla media, 10 sono nel Mezzogiorno (Nuoro, Sud Sardegna, Benevento, Potenza in testa). [Fatto Eurostat, ISTAT-ACI; Stima]
7. **Per le isole il problema sono i picchi di prezzo.** Nel 2023 un volo da o per Sicilia e Sardegna è costato in media circa 70 euro a tratta e l'80% dei passeggeri ha pagato meno di 100 euro. Ma nei giorni prima di Natale più di metà dei passeggeri verso la Sicilia ha pagato oltre 150 euro. In Sardegna, dove ci sono gli oneri di servizio pubblico con tariffe massime, la quota è del 10-15%. [Fatto AGCM]
8. **Nelle aree più lontane vivono 5,4 milioni di persone, ma nessuno misura quanto ci si mette in autobus.** I comuni periferici e ultraperiferici sono a oltre 41 minuti di auto dal centro di servizi più vicino (ospedale con pronto soccorso, scuole superiori, stazione). Matera, Nuoro ed Enna sono «aree interne» perché non hanno una stazione di livello medio. La mappa SNAI misura i tempi in auto, non in trasporto pubblico. [Fatto ISTAT, NUVAP; Valutazione]

## 1. Quanto trasporto pubblico c'è nelle città

Fonte: ISTAT, Dati ambientali nelle città, flusso 609_1_DF_DCCV_URBANENV_13 (https://esploradati.istat.it); report *Ambiente urbano 2024*, https://www.istat.it/wp-content/uploads/2026/09/Report_Ambiente-urbano_Anno-2024.pdf. Serie `04e_tpl_capoluoghi`, `_aggregati`, `_regioni`, `_soglie`. Il posto-km è un posto offerto su un mezzo per un chilometro: misura l'offerta, non la qualità.

**Offerta di TPL nei capoluoghi, posti-km per abitante** [Fatto ISTAT]

| | 2019 | 2024 | Autobus ogni 100.000 abitanti (2024) |
|---|---|---|---|
| Italia (tutti i capoluoghi) | 4.626 | 4.699 | 80,5 |
| Nord-ovest | 7.929 | 7.677 | 92,2 |
| Nord-est | 3.848 | 3.666 | 94,2 |
| Centro | 5.006 | 5.263 | 80,7 |
| Sud | 1.885 | 2.262 | 54,5 |
| Isole | 2.044 | 2.203 | 73,1 |
| Capoluoghi metropolitani | 6.721 | 6.820 | 86,8 |
| Capoluoghi di provincia | 2.281 | 2.340 | 73,4 |

- **Le città metropolitane del Sud restano indietro.** Milano 16.374, Roma 7.293, Firenze 7.072, Torino 4.887, Bologna 3.912. Napoli 2.937 (con 33 autobus ogni 100.000 abitanti, Bologna 117), Catania 2.758, Bari 2.749, Messina 2.338, Palermo 1.831, Reggio Calabria 1.638. Fa eccezione Cagliari con 5.133. [Fatto]
- **Il Sud recupera un po'.** Dal 2022 al 2024 l'offerta nei capoluoghi del Mezzogiorno è cresciuta del 13,2%; nel Centro-Nord è scesa. Napoli è passata da 1.982 (2019) a 2.937, Messina da 1.443 a 2.338. Il divario resta di 2,7 volte. [Fatto]
- **Per regione** (media dei capoluoghi ponderata con la popolazione, 2024): Molise 1.007, Valle d'Aosta 1.080, Basilicata 1.217, Calabria 1.662, Umbria 1.852, Sicilia 1.888, Marche 1.943; Lazio 6.708, Lombardia 11.123. [Stima su ISTAT]
- **Quanti capoluoghi sono sotto una soglia** [Stima]

| Soglia (2024) | Capoluoghi | di cui Mezzogiorno | Residenti |
|---|---|---|---|
| sotto 1.000 posti-km per abitante | 19 | 9 | 1,1 milioni |
| sotto 1.500 | 46 | 19 | 3,4 milioni |
| sotto 2.000 | 55 | 24 | 4,5 milioni |
| sotto 2.340 (media dei capoluoghi di provincia) | 67 | 30 | 5,9 milioni |

  Sotto i 1.000: Carbonia (171), Caltanissetta (202), Sondrio (263), Ragusa (309), Vibo Valentia (328), Biella, Vercelli, Barletta, Isernia, Pesaro, Latina, Trani, Cremona, Andria, Viterbo, Imperia, Lodi, Fermo, Agrigento. Il problema delle città medie non è solo del Sud. [Fatto]
- **Le flotte invece si sono rinnovate ovunque.** Nel 2024 il 61% degli autobus urbani è Euro 6 o a emissioni zero (+29 punti dal 2019). La quota mediana è simile al Sud (63%) e al Centro-Nord (60%). Al Sud mancano i mezzi, non i mezzi nuovi. [Fatto; Stima per le mediane]
- **Fuori dai capoluoghi non c'è un dato.** ISTAT misura l'offerta solo nei 112 capoluoghi, dove vive circa un terzo degli italiani. Per gli altri 7.800 comuni non esiste un indicatore pubblico di offerta. [Valutazione]

## 2. Il Fondo nazionale TPL: chi riceve quanto

Fonte: decreto MIT-MEF n. 337 del 17/12/2025, tabelle 1-7, https://mit.gov.it/nfsmitgov/files/media/normativa/2026-07/m_inf.A866FAA.REG_DECRETI_R_.0000337.17-12-2025.pdf; popolazione Eurostat al 1/1/2025. Serie `04e_fondo_tpl_regioni`.

**Come funziona oggi.** Il Fondo 2025 vale 5,342 miliardi per le 15 Regioni a statuto ordinario. Sicilia, Sardegna, Valle d'Aosta, Friuli-Venezia Giulia e le Province autonome pagano il TPL con le risorse dei loro statuti. Il 91% del Fondo (4,873 miliardi) è ripartito con le **percentuali storiche del 2020**. Solo 347 milioni seguono i costi standard; altri 120 milioni vanno alle Regioni che i costi standard favorirebbero. Il decreto sugli indicatori dei «livelli adeguati di servizio», previsto dal 2017 (art. 27, c. 6, DL 50/2017), non è ancora adottato. [Fatto]

**Fondo TPL 2025 per abitante (Regioni ordinarie)** [Fatto per gli importi; Stima per i rapporti]

| Regione | Fondo 2025 (mln €) | € per abitante | Quota storica | Quota a costi standard | Se tutto a costi standard (mln €) |
|---|---|---|---|---|---|
| Marche | 113,6 | 77 | 2,17% | 1,89% | −12,8 |
| Emilia-Romagna | 410,8 | 92 | 7,38% | 7,71% | +0,8 |
| Lombardia | 953,8 | 95 | 17,36% | 20,64% | +148,9 |
| Campania | 561,1 | 101 | 11,07% | 8,91% | −85,2 |
| Puglia | 415,8 | 107 | 8,09% | 5,62% | −115,6 |
| Lazio | 655,0 | 115 | 11,67% | 16,77% | +241,1 |
| Piemonte | 508,8 | 120 | 9,83% | 8,21% | −70,5 |
| Calabria | 220,0 | 120 | 4,28% | 2,89% | −65,4 |
| Molise | 38,2 | 133 | 0,71% | 0,53% | −9,8 |
| Liguria | 220,9 | 146 | 4,08% | 4,39% | +13,4 |
| Basilicata | 80,8 | 153 | 1,55% | 1,38% | −7,3 |
| **Totale RSO** | **5.341,6** | **106** | | | 0 |

- **Lettura.** I costi standard premiano chi ha già molto servizio (metro, tram, ferrovie regionali con alti costi di infrastruttura): Lazio e Lombardia. Al Mezzogiorno ordinario andrebbero circa 300 milioni in meno l'anno, al Centro-Nord 300 in più. [Stima: simulazione che applica a tutto il Fondo le percentuali della tabella 3 del decreto]
- **Attenzione a 04-P3.** L'art. 2 di 04-P3 ripartisce fino al 50% del Fondo su posti-km, puntualità e riempimento. Con i dati di oggi, questo sposterebbe risorse verso le Regioni che offrono già di più: il contrario dell'«offerta con priorità al Sud» dello stesso 04-P3. Serve una formula che pesi anche il bisogno (popolazione, offerta mancante, aree interne). [Valutazione]
- **Il Fondo perde valore.** Secondo Legambiente il Fondo 2025 (5,345 miliardi) è il 15% in meno del 2009 in euro correnti e circa il 35% in meno in termini reali; per tornare ai livelli reali del 2009 servirebbero circa 8 miliardi. Le Regioni aggiungono poco: in media lo 0,59% dei loro bilanci per le ferrovie regionali nel 2024, con Puglia 0,03%, Sardegna e Marche 0,01%, Umbria e Molise zero. [Fatto Legambiente, fonte di settore]

## 3. Treni regionali e binari

Fonti: Legambiente, *Pendolaria 2025*, tabella a p. 36, https://www.legambiente.it/wp-content/uploads/2025/12/Rapporto-Pendolaria-20esima-edizione-1.pdf; Eurostat `tran_r_net` (rete RFI per regione, 2024). Serie `04e_treni_regionali_eta`, `04e_rete_ferroviaria_regioni`, `04e_rete_ferroviaria_ue`.

**Età dei treni regionali, 2024** [Fatto Legambiente; fonte di settore su dati di Regioni e gestori]

| Regione | Età media (anni) | Treni | Treni con più di 15 anni |
|---|---|---|---|
| Umbria | 20,8 | 57 | 91% |
| Molise | 19,3 | 14 | 79% |
| Campania | 19,0 | 226 | 75% |
| Abruzzo | 17,7 | 64 | 56% |
| Calabria | 17,7 | 90 | 62% |
| Friuli-Venezia Giulia | 17,3 | 65 | 43% |
| Trento | 16,8 | 53 | 72% |
| **Italia** | **14,7** | **2.605** | **39%** |
| Lombardia | 13,0 | 467 | 24% |
| Sicilia (solo Trenitalia) | 11,0 | 115 | 60% |
| Sardegna (solo Trenitalia) | 9,0 | 85 | 45% |
| Puglia | 8,4 | 148 | 16% |
| Marche | 8,0 | 42 | 24% |

- **Il problema sono le ferrovie ex concesse.** ARST in Sardegna 38 anni, Circumetnea 34,1, EAV in Campania 23,9, Cotral nel Lazio 22. Trenitalia ha in esercizio 931 treni nuovi e ne avrà 1.061 nel 2027, con oltre 7 miliardi di contratti di servizio 2018-2027. [Fatto Legambiente]
- **Pochi treni per abitante al Sud.** Ci sono 2,4 treni regionali ogni 100.000 abitanti in Sicilia (solo Trenitalia), 2,8 nelle Marche, 3,8 in Puglia e 4,0 in Campania; 9,7 a Trento. [Stima su Legambiente ed Eurostat]
- **Viaggiatori.** Sono 2,54 milioni al giorno nel 2024: ancora sotto il 2019 (2,87 milioni). [Fatto Legambiente]

**Rete RFI per regione, 2024** [Fatto Eurostat; Stima per le quote]

| Regione | Km di linee | Elettrificata | A doppio binario |
|---|---|---|---|
| Valle d'Aosta | 81 | 0% (lavori in corso) | 0% |
| Sardegna | 427 | 0% | 12% |
| Molise | 265 | 29% | 9% |
| Basilicata | 347 | 61% | 5% |
| Sicilia | 1.370 | 58% | 17% |
| Abruzzo | 522 | 60% | 23% |
| Calabria | 852 | 57% | 33% |
| **Italia** | **16.879** | **73%** | **46%** |
| Campania | 1.089 | 80% | 59% |
| Lazio | 1.216 | 92% | 71% |
| Liguria | 488 | 97% | 68% |

Il dato Eurostat copre solo la rete RFI. Non comprende le ferrovie regionali in concessione (ARST, Ferrovie della Calabria, FAL, Circumetnea, EAV), che sono quasi tutte a binario unico. [Fatto; Valutazione]

- **Metro e tram.** L'Italia ha 271,7 km di metropolitane (Germania 657, Spagna 620), 404 km di tram (Germania 2.044) e 722 km di ferrovie suburbane (Germania 2.041). Negli ultimi 10 anni si sono aperti in media 2,85 km di metro e 1,28 km di tram all'anno. Le leggi di bilancio 2024 e 2025 non hanno messo nuovi fondi per il trasporto rapido di massa. [Fatto Legambiente]

## 4. Auto: quante e quanto vecchie

Fonti: ISTAT, *Indicatori del parco veicolare 2024*, https://www.istat.it/wp-content/uploads/2026/02/Statistica-Today_Indicatori-del-parco-veicolare_Anno-2024.pdf; ISTAT, veicoli PRA (flusso 41_288) e popolazione (22_289); Eurostat `tran_r_vehst`, `road_eqs_carage`. Serie `04e_auto_province`, `04e_auto_regioni_ue`, `04e_eta_auto_ue`.

- **Italia prima nell'UE.** 701 auto ogni 1.000 abitanti nel 2024 (UE 578, Germania 590, Francia 579, Spagna 544), +4,5% dal 2020. Negli altri grandi Paesi il dato è fermo. [Fatto ISTAT su Eurostat]
- **Le regioni italiane in cima all'Europa.** Su 219 regioni UE con dato, 13 delle 21 regioni italiane sono tra le prime 20 per auto per abitante: Umbria 774 (6ª), Molise 767 (7ª), Calabria 750 (10ª), Toscana 744, Basilicata 738, Sicilia 733, Abruzzo 728, Piemonte 723, Sardegna 719. Solo la Liguria (563) è sotto la mediana UE (570). Valle d'Aosta e Trento sono prime per le immatricolazioni delle società di noleggio. [Fatto Eurostat; Stima per i conteggi]
- **Per provincia (fine 2025).** Le province del Mezzogiorno hanno 709 auto ogni 1.000 abitanti, il Centro-Nord 693 (esclusi Aosta, Trento e Bolzano). Il minimo è a Genova (510), Milano (576), Trieste (582) e Venezia (597): dove c'è più trasporto pubblico. I massimi veri sono a Isernia (856), Catania (822), Frosinone (812) e Perugia (792). Firenze (897) è gonfiata dal noleggio. In quasi tutte le province il tasso cresce dal 2019 (Bari da 585 a 621, Foggia da 572 a 633). [Fatto ISTAT-PRA; Stima]
- **Nei capoluoghi.** 723 auto ogni 1.000 abitanti nei capoluoghi delle Isole, 594 in quelli del Nord-ovest. Catania 824, Reggio Calabria 725, Cagliari 709; Venezia 460. [Fatto ISTAT]
- **Auto vecchie.** Il 24,3% delle auto ha 20 anni o più (Germania 10%, Francia 12,5%, Spagna 25,6%). Le auto a basse emissioni sono il 13,1% nel Mezzogiorno, il 20,8% al Centro e il 19,6% al Nord. Le auto con più di 10 anni sono il 59,5% in Italia, il 44% in Germania, il 52,5% in Francia (2024-2025). [Fatto ISTAT, Eurostat; Stima per le quote]
- **Lettura.** Dove manca il trasporto pubblico si compra l'auto, spesso usata e vecchia. Per una famiglia a basso reddito del Sud l'auto è una spesa obbligata, non una scelta. Ogni misura che rende l'auto più cara (accise, ETS2 dal 2027-2028, zone a basse emissioni) pesa di più dove non c'è alternativa. [Valutazione]

## 5. Sicurezza stradale

Fonti: Eurostat `tran_r_acci`, `tran_sf_roadus`, `urb_ctran`; ISTAT-ACI, indicatori per provincia (flusso 41_287) e comunicato del 14/10/2025, https://www.istat.it/wp-content/uploads/2025/10/CS_Incidenti-stradali_provinciali_Anno-2024.pdf. Serie `04e_morti_strada_regioni`, `04e_morti_strada_ue`, `04e_mortalita_incidenti_province`, `04e_citta_urban_audit_*`.

- **Italia sopra la media UE.** 51 morti per milione di abitanti nel 2024 (UE 44, Francia 46, Spagna 37, Germania 33). Nel 2019 erano 53: il calo è del 4%, contro l'obiettivo UE di dimezzare i morti entro il 2030. Nel 2024 i morti sono 3.030; in 44 province su 107 sono più del 2019. [Fatto]
- **Per regione non c'è un divario Nord-Sud.** La mediana è 56 morti per milione sia al Sud sia al Centro-Nord. I tassi più alti: Umbria 73, Sardegna 72 (+64% sul 2019), Trento 70, Abruzzo 68, Puglia 62. I più bassi: Lombardia 38, Piemonte 40, Liguria 41, Molise 42. Su 231 regioni UE la mediana è 46: l'Umbria è 24ª, la Lombardia 154ª. [Fatto Eurostat; Stima]
- **Al Sud gli incidenti sono più gravi.** Nel 2025 in Italia muoiono 1,62 persone ogni 100 incidenti con feriti (1,84 nel 2019). In 12 province l'indice è almeno doppio: Nuoro 5,3, Sud Sardegna 5,2, Benevento 5,0, Potenza 4,6, Caserta 4,1, Rieti 3,7, Campobasso 3,7, L'Aquila 3,4, Catanzaro 3,4, Siracusa 3,3, Frosinone 3,3, Oristano 3,3. Dieci sono nel Mezzogiorno. A Milano l'indice è 0,53. La mediana delle province è 2,2 al Sud e 1,75 al Centro-Nord. [Fatto ISTAT-ACI; Stima] *Lettura:* pesano le strade extraurbane, la velocità e i tempi dei soccorsi; al Sud si registrano anche meno incidenti lievi. [Valutazione]
- **Nelle città.** Nelle 90 città italiane dell'Urban Audit la mediana è 0,40 morti ogni 10.000 abitanti, contro 0,19 nelle altre città UE. Le auto sono 657 ogni 1.000 abitanti contro 465. [Stima su Eurostat]

## 6. Come ci si muove e quanto tempo ci vuole

Fonti: Eurostat `tran_hv_psmod`, `urb_ctran`; serie `04e_ripartizione_modale_ue`.

- **Il treno pesa poco.** Nel 2024 il treno fa il 7,0% dei passeggeri-km su terra in Italia (UE 8,9%, Francia 11,6%, Germania 10,6%, Austria 13,7%). Autobus e pullman fanno il 9,7% (UE 8,6%), l'auto l'83,3% (UE 82,5%). Dal 2015 la quota del treno in Italia è salita di 0,7 punti, nell'UE di 1,3. [Fatto Eurostat]
- **Km in treno per abitante.** 911 in Italia nel 2023, contro una media europea di 962, 1.254 in Germania, 1.542 in Francia, 1.597 in Austria e 2.487 in Svizzera. [Fatto Legambiente su IRG-Rail]
- **Tempi casa-lavoro: il dato italiano non c'è.** Eurostat pubblica per le città il tempo medio casa-lavoro (mediana UE 23,5 minuti), la quota di chi va in auto (63%) e il costo dell'abbonamento mensile (mediana 45 euro). Per le città italiane questi campi sono vuoti. [Fatto Eurostat]

## 7. Sud, isole e collegamenti lunghi

Fonti: AGCM, indagine IC56, rapporto finale, https://www.agcm.it/dotcmsdoc/bollettini/2026/1-26_all2.pdf; Corte dei conti, Relazione PNRR maggio 2026 (Doc. XIII-bis n. 7).

- **Voli per le isole.** Prezzo medio 2023 circa 70 euro a tratta; l'80% dei passeggeri paga meno di 100 euro. I picchi: a inizio agosto circa il 30% dei passeggeri verso le isole paga oltre 150 euro; nei giorni prima di Natale verso la Sicilia oltre il 50%, spesso più di 200 euro. In Sardegna, con gli oneri di servizio pubblico (OSP) e tariffe massime per i residenti, la quota è del 10-15%. L'AGCM non ha trovato accordi tra le compagnie: i prezzi salgono perché la domanda si concentra in pochi giorni e la capacità non si adatta. [Fatto AGCM]
- **Cosa c'è oggi.** La Sardegna ha gli OSP sulle rotte principali (nuovo regime con DM MIT n. 213 del 9/9/2025, con tariffe calmierate anche per chi ha legami familiari con l'isola). La Sicilia ha un aiuto sociale regionale del 25% sul biglietto per i residenti (più 25% per alcune categorie) e, sulle rotte nazionali principali, OSP solo da Comiso verso Milano Linate e Roma Fiumicino (dal 1/11/2025, tariffe tra 56 e 72 euro a tratta secondo la stampa). Gli OSP su Trapani, avviati nel 2020, sono decaduti dopo un contenzioso. Gli aiuti sociali attuano il «Fondo insularità». [Fatto AGCM; stampa per le tariffe di Comiso]
- **PNRR trasporti.** Al 28/2/2026 la Missione 3 ha speso 16,5 miliardi (66% delle risorse), quasi tutti sulla rete ferroviaria. La Napoli-Bari e la Palermo-Catania hanno raggiunto i loro obiettivi intermedi. La Salerno-Reggio Calabria è al 51% della spesa PNRR contro un obiettivo del 61%, per ritardi di cantiere. ReGiS non pubblica la spesa dei trasporti per regione in forma aperta. [Fatto Corte dei conti; Valutazione]
- **Aree interne.** Il PNRR e la coesione hanno destinato 16,9 miliardi alle aree interne del Mezzogiorno (54% del totale), cioè 2.024 euro per abitante, contro 1.669 al Nord e 711 al Centro. Il dato comprende tutte le missioni, non solo i trasporti. [Fatto Corte dei conti]

## 8. Aree interne: distanze dai servizi

Fonti: ISTAT, *La geografia delle aree interne nel 2020*, https://www.istat.it/it/files/2022/07/FOCUS-AREE-INTERNE-2021.pdf; NUVAP, nota tecnica mappa AI 2020, https://politichecoesione.governo.it/media/2831/20220214-mappa-ai-2020-nota-tecnica-nuvap_rev.pdf.

- **Chi è lontano.** I comuni «polo» hanno insieme un ospedale con DEA, un liceo e un istituto tecnico o professionale e una stazione almeno Silver. I comuni intermedi sono a 27,7-40,9 minuti di auto dal polo più vicino, i periferici a 40,9-66,9, gli ultraperiferici oltre 66,9 (tempi nell'ora di punta, ottobre 2019). [Fatto]
- **Quanti sono.** Aree interne: 3.834 comuni e 13,4 milioni di abitanti (22,7%). Periferici 1.524 comuni con 4,65 milioni; ultraperiferici 382 con 0,72 milioni. Il 60% degli ultraperiferici è nel Mezzogiorno (Basilicata 34% dei comuni, Sardegna 13,5%); al Nord spicca Bolzano (28 comuni su 116). [Fatto]
- **La stazione decide.** Matera, Nuoro ed Enna sono aree interne perché manca una stazione almeno Silver; Gela (72.000 abitanti) è «periferico» per lo stesso motivo. [Fatto]
- **Il limite.** Le distanze sono calcolate in auto. Chi non ha l'auto (anziani, giovani, chi ha un reddito basso) può metterci molto di più, o non arrivare affatto. Un indicatore dei tempi in trasporto pubblico non esiste. [Valutazione]

## Cosa funziona altrove

| Paese | Cosa fa | Perché conta per l'Italia | Limiti |
|---|---|---|---|
| Germania | *Deutschlandticket*: abbonamento nazionale a tutto il trasporto locale e regionale, 63 euro al mese dal 2026 (era 49 nel 2023). Stato e Länder mettono 1,5 + 1,5 miliardi l'anno fino al 2030. | Mostra il costo di una tariffa unica nazionale: 3 miliardi l'anno per un Paese di 84 milioni di abitanti. | Il prezzo sale ogni anno; aiuta soprattutto chi ha già un servizio buono. |
| Spagna | *Abono Único* (2026): 60 euro al mese per treni regionali, Cercanías e bus interregionali, 30 euro sotto i 26 anni. Costo con la proroga degli sconti: 1,37 miliardi nel 2026. Per i voli con Canarie e Baleari i residenti hanno uno sconto del 75% (dal 2018). | Lo sconto ai residenti delle isole è il modello opposto agli OSP sardi: semplice e per tutti i residenti, ma costoso e può far salire i prezzi per gli altri. | Da riscontrare: lo sconto spagnolo del 75% va verificato sulla legge di bilancio 2018 (Ley 6/2018). |
| Francia | La legge sulla mobilità (LOM, 2019) obbliga a coprire tutto il territorio con un'autorità che organizza la mobilità, anche nelle zone rurali (trasporto a chiamata, car pooling). Il TPL è finanziato in parte da un contributo delle imprese (*versement mobilité*). | Nessun comune resta senza qualcuno responsabile di farlo muovere: è ciò che manca nelle aree interne italiane. | Nelle zone rurali molte autorità offrono servizi minimi. |
| Svizzera | Classi di qualità del servizio pubblico per ogni fermata (frequenza e tipo di mezzo), usate per pianificare case e servizi. 2.487 km in treno per abitante l'anno. | Uno standard misurabile di «quanto servizio ha un luogo»: ciò che manca alla mappa SNAI. | Rete e risorse non paragonabili. |
| Alto Adige e Firenze | Carta unica con sconto che cresce con l'uso; a Firenze da 5 a 20 euro al mese per chi fa più di 20 corse, con ISEE sotto 36.000 euro. | Tariffa mirata e progressiva, meno costosa di un abbonamento gratuito per tutti. | Funziona dove il servizio c'è già. |

[Fatto Legambiente, ZDF, Governo spagnolo; Valutazione per la colonna «Perché conta». Fonti in fondo.]

## Azioni candidate

Il pacchetto è pensato come **versione più economica e mirata di 04-P3**, che oggi è nel nucleo robusto ma fuori dal programma intermedio (ESSENZIALE 1,17 mld/anno). Le azioni 1, 2, 3 e 8 costano poco o nulla in spesa corrente; 2 e 3 usano fondi di coesione e contratti già esistenti.

| # | Azione | Costo stimato (mld €/anno) | Chi paga / possibile copertura | Strumento | UE e Costituzione | Sovrapposizioni |
|---|---|---|---|---|---|---|
| 1 | **Fondo TPL ripartito anche sul bisogno.** Il 50% «livelli adeguati» (art. 27, c. 2, lett. b, DL 50/2017) si ripartisce con indicatori di bisogno: popolazione, offerta per abitante sotto la media, quota di residenti in aree interne, auto per abitante. Clausola: nessuna Regione perde più del 2% l'anno. Pubblicazione annuale dei dati dell'Osservatorio TPL per Regione. | 0 [Stima: è un riparto] | Nessun costo nuovo; perdono quota le Regioni con più servizio storico | Decreto MIT-MEF sugli indicatori (art. 27, c. 6, DL 50/2017), atteso dal 2017; intesa in Conferenza unificata | Compatibile (art. 117, 119 c. 5 Cost.: perequazione); nessun aiuto di Stato | **Corregge 04-P3 art. 2**: un riparto solo su posti-km e puntualità sposterebbe fondi al Centro-Nord |
| 2 | **Treni nuovi sulle linee più vecchie.** Programma quinquennale per 150 treni sulle ferrovie ex concesse e nelle regioni con più del 55% di treni oltre 15 anni (Umbria, Molise, Campania-EAV, Calabria-FdC, Sicilia-Circumetnea, Sardegna-ARST, Lazio-Cotral, Abruzzo). Acquisto centralizzato. | 0,20 per 5 anni [Stima: 150 treni × 6,6 mln, costo medio dei treni regionali Trenitalia 2018-2027 secondo Pendolaria] | COESIONE (FESR e FSC 2021-27, poi 2028-34): solo investimento, una tantum | Delibera CIPESS FSC; accordi di coesione con le Regioni; centrale d'acquisto (Consip o RFI) | Compatibile (FESR ammette materiale rotabile pulito per il TPL; Reg. 1370/2007 per i contratti) | **Versione mirata dell'art. 3 di 04-P3** (rotabile): può entrare nel programma intermedio senza spesa corrente; da coordinare con 04-P1 |
| 3 | **Prima i binari che mancano.** Nel contratto di programma RFI, priorità a elettrificazione e raddoppi dove la rete è peggiore: Sardegna, Sicilia, Molise, Basilicata, Calabria jonica. Ogni opera oltre 500 mln passa la prova dei numeri di 04-P4 contro queste alternative. | 0 nuovo; 0,3-0,5 riallocati nel contratto di programma [Stima, da verificare con RFI] | Contratto di programma RFI (investimenti già a bilancio); FSC | Aggiornamento del CdP-I RFI; parere delle Commissioni parlamentari | Compatibile (regolamento TEN-T 2024/1679 sulle linee della rete centrale) | Si appoggia a **04-P4**; tocca il nodo del Ponte sullo Stretto (vedi scelte aperte) |
| 4 | **Un servizio minimo garantito in ogni comune periferico.** In 1.906 comuni periferici e ultraperiferici (5,4 milioni di persone): almeno un collegamento al giorno feriale, andata e ritorno, verso il polo (ospedale, scuola, stazione), di linea o a chiamata. | 0,10-0,15 [Stima: 1.906 comuni × 50-80.000 euro di servizio a chiamata l'anno] | ETS2_FSC (povertà da trasporto, ammissibile al Fondo sociale per il clima) o SAD | Obiettivo di servizio nei contratti di area di 04-P6; contratti di servizio regionali | Compatibile (Reg. UE 2023/955 sul Fondo sociale per il clima; art. 117 c. 2 lett. m: livello essenziale) | **È la parte trasporti di 04-P6**: la PIENA già prevede il trasporto a chiamata, la ESSENZIALE no. Alternativa al bonus clima per le aree interne di **03-P1**: dove arriva il servizio, il bonus non serve |
| 5 | **Isole: tetto ai prezzi nei giorni di picco anche per la Sicilia.** OSP sulle rotte principali Catania e Palermo con Roma e Milano, con tariffa massima per residenti, studenti e lavoratori nei periodi di Natale, Pasqua e agosto; poi valutazione. | 0,05-0,10 [Stima molto incerta: il costo dipende dalle gare; manca un dato pubblico sui costi degli OSP sardi] | Fondo insularità e fondo per la continuità territoriale già esistenti, più quota regionale | Decreto MIT ai sensi dell'art. 16 del Reg. CE 1008/2008, d'intesa con la Regione Siciliana | Compatibile se l'OSP è proporzionato (Reg. 1008/2008; aiuti sociali art. 51 Reg. 651/2014); attua l'art. 119 c. 6 Cost. (insularità) | Nessuna proposta esistente |
| 6 | **Strade extraurbane più sicure dove si muore di più.** Piano triennale per le 12 province con indice di mortalità almeno doppio e le 5 regioni con più morti per abitante: messa in sicurezza dei tratti con più morti, controlli di velocità, tempi dei soccorsi. Obiettivo provinciale pubblico, legato al −50% UE al 2030. | 0,05-0,10 [Stima] | Riallocazione dei proventi delle multe già vincolati (artt. 142 e 208 Codice della strada) e del contratto di programma ANAS | DM MIT di aggiornamento del Piano nazionale sicurezza stradale 2030 | Compatibile (direttiva 2019/1936 sulla sicurezza delle infrastrutture) | Nessuna proposta esistente |
| 7 | **Prima l'offerta, poi la tariffa: tariffa sociale solo dove c'è servizio.** Sconto del 50% sull'abbonamento per under 26 e famiglie con ISEE sotto 15.000 euro, solo nei bacini sopra una soglia di offerta; nel resto, prima il servizio (azioni 1, 2, 4). | 0,15-0,30 [Stima: 1-1,5 milioni di abbonati × 150-200 euro] | SAD o ETS2_FSC | Legge di bilancio; DM con soglia ISEE | Compatibile | **Versione ridotta della tariffa sociale di 04-P3** (ESSENZIALE: ISEE sotto 20.000 euro); senza abbonamento unico |
| 8 | **Misurare i tempi veri.** ISTAT e MIT calcolano ogni anno, per ogni comune, il tempo in trasporto pubblico verso pronto soccorso, scuola superiore, stazione e capoluogo, con gli orari GTFS che le aziende già devono pubblicare. L'Osservatorio TPL pubblica i dati per Regione e per azienda. | 0,005 [Stima] | RIALLOCAZIONE | Programma statistico nazionale; obbligo di dati aperti nei contratti di servizio (Reg. UE 2017/1926) | Compatibile | Dà a **04-P6** l'indicatore che oggi manca (tempi di accesso) |

**Costo del pacchetto mirato** [Stima]: circa 0,3-0,6 mld/anno di spesa corrente (azioni 4-8), più 0,2 mld/anno di investimento dalla coesione (azione 2). È meno della metà della ESSENZIALE di 04-P3 (1,17) e lascia fuori l'indicizzazione del Fondo e l'abbonamento unico.

## Scelte politiche aperte

1. **Premiare chi offre di più o chi ha di meno?** *Opzione A*: riparto del Fondo su costi standard e risultati (posti-km, puntualità), come in 04-P3: premia l'efficienza ma sposta circa 300 milioni l'anno dal Mezzogiorno al Centro-Nord. *Opzione B*: riparto anche sul bisogno (azione 1): aiuta chi ha meno servizio ma rischia di finanziare aziende inefficienti. *Opzione C*: bisogno con condizioni (i soldi in più solo per servizi nuovi misurati dall'Osservatorio).
2. **Prezzo o servizio?** *Opzione A*: abbonamento unico e tariffa sociale per tutti (04-P3 PIENA): visibile, ma aiuta soprattutto dove il servizio c'è già (Nord e grandi città). *Opzione B*: prima più corse e treni nuovi dove mancano, tariffa sociale solo dopo (azioni 2, 4, 7). *Opzione C*: un sostegno in denaro a chi deve usare l'auto (bonus clima di 03-P1), senza toccare l'offerta.
3. **Isole: sconto a tutti i residenti o tetto ai prezzi nei picchi?** *Opzione A*: sconto percentuale a tutti i residenti (modello spagnolo, ora Sicilia al 25%): semplice, costoso, può far salire i prezzi per gli altri. *Opzione B*: OSP con tariffa massima (modello sardo, azione 5): più mirato, ma limita la concorrenza e richiede gare. *Opzione C*: nessun intervento sui prezzi, più collegamenti via terra e mare. Collegata: i fondi del Ponte sullo Stretto vanno alle ferrovie siciliane e calabresi o restano sul Ponte?
4. **Aree interne: servizio ovunque o sostegno all'auto?** *Opzione A*: un servizio minimo garantito in ogni comune periferico (azione 4), anche con poche persone a bordo. *Opzione B*: bonus o auto elettriche condivise per chi vive lontano, e servizio solo dove c'è domanda. La scelta dice se la mobilità è un livello essenziale o un sostegno al reddito.

## Dati mancanti

- **Tempi di accesso in trasporto pubblico** verso ospedale, scuola superiore, stazione e lavoro, per comune. La mappa SNAI misura solo i tempi in auto (2019).
- **Offerta di TPL fuori dai capoluoghi**: nessun indicatore pubblico per gli altri 7.800 comuni. I dati dell'Osservatorio TPL (MIT) e quelli raccolti dall'ART non sono pubblicati per Regione e per azienda in formato aperto.
- **Puntualità e soppressioni dei treni regionali per linea e Regione**: ci sono solo dati sparsi nei contratti di servizio e nelle carte dei servizi.
- **Treni-km regionali per Regione**: Pendolaria li mostra solo in un grafico senza valori.
- **Età degli autobus extraurbani per Regione**: ISTAT copre solo i bus urbani dei capoluoghi.
- **Spesa PNRR e coesione nei trasporti per Regione e per anno**: ReGiS non è aperto in una forma utilizzabile; OpenCoesione copre solo in parte il PNRR.
- **Morti stradali per provincia rapportati agli abitanti**: il flusso ISTAT 41_270 non ha risposto (timeout); qui c'è l'indice per incidente (41_287).
- **Età delle auto per provincia**: l'«Autoritratto» ACI non è stato trovato in formato leggibile.
- **Tempi casa-lavoro nelle città italiane**: assenti nell'Urban Audit di Eurostat; il censimento 2021 non li ha ancora pubblicati per comune.
- **Costo pubblico degli OSP aerei in Sardegna e delle compensazioni in Sicilia**, e prezzi dei traghetti per le isole minori.
- **Spesa regionale per le ferrovie** in Calabria, Lazio, Toscana e Trento (non hanno risposto al questionario di Legambiente).

## Fonti

- ISTAT, Dati ambientali nelle città, flusso 609_1_DF_DCCV_URBANENV_13: https://esploradati.istat.it/SDMXWS/rest/data/IT1,609_1_DF_DCCV_URBANENV_13,1.0/ALL
- ISTAT, Ambiente urbano, anno 2024 (9/9/2026): https://www.istat.it/wp-content/uploads/2026/09/Report_Ambiente-urbano_Anno-2024.pdf
- ISTAT, Indicatori del parco veicolare, anno 2024 (19/2/2026): https://www.istat.it/wp-content/uploads/2026/02/Statistica-Today_Indicatori-del-parco-veicolare_Anno-2024.pdf
- ISTAT, veicoli PRA (41_288), popolazione (22_289), indicatori incidenti (41_287): https://esploradati.istat.it
- ISTAT, Incidenti stradali, aggiornamento dati provinciali 2024 (14/10/2025): https://www.istat.it/wp-content/uploads/2025/10/CS_Incidenti-stradali_provinciali_Anno-2024.pdf
- ISTAT, La geografia delle aree interne nel 2020 (20/7/2022): https://www.istat.it/it/files/2022/07/FOCUS-AREE-INTERNE-2021.pdf
- NUVAP, Mappa aree interne 2020, nota tecnica: https://politichecoesione.governo.it/media/2831/20220214-mappa-ai-2020-nota-tecnica-nuvap_rev.pdf
- MIT-MEF, decreto n. 337 del 17/12/2025, riparto Fondo TPL 2025: https://mit.gov.it/nfsmitgov/files/media/normativa/2026-07/m_inf.A866FAA.REG_DECRETI_R_.0000337.17-12-2025.pdf
- Legambiente, Rapporto Pendolaria 2025: https://www.legambiente.it/wp-content/uploads/2025/12/Rapporto-Pendolaria-20esima-edizione-1.pdf
- AGCM, indagine conoscitiva IC56 sui prezzi dei voli da e per Sicilia e Sardegna, rapporto finale: https://www.agcm.it/dotcmsdoc/bollettini/2026/1-26_all2.pdf
- Corte dei conti, Relazione sullo stato di attuazione del PNRR, maggio 2026: https://documenti.camera.it/_dati/leg19/lavori/documentiparlamentari/indiceetesti/013bis/007_RS/INTERO_COM.pdf
- Eurostat: tran_hv_psmod, tran_r_acci, tran_sf_roadus, tran_r_vehst, road_eqs_carage, tran_r_net, urb_ctran, demo_r_d2jan: https://ec.europa.eu/eurostat/databrowser/view/<codice>/default/table
- ZDF, Deutschlandticket 63 euro dal 2026 e finanziamento fino al 2030: https://www.zdfheute.de/politik/deutschlandticket-dticket-verkehr-nahverkehr-preis-erhoehung-100.html; https://www.zdfheute.de/politik/deutschland/deutschlandticket-bund-finanzierung-2030-100.html
- Governo spagnolo, Abono Único: https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/transportes-movilidad-sostenible/Paginas/2026/240826-balance-abono-unico.aspx; costo 2026: https://valenciaplaza.com/valenciaplaza/nacional/el-gobierno-cifra-en-1371-millones-el-coste-del-abono-unico-y-la-prorroga-de-los-descuentos-en-2026 (stampa)
