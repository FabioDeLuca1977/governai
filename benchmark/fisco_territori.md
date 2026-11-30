# Un fisco più equo: quanto paghi dipende da dove abiti

*Ricerca del 30 novembre 2026 per l'area 01 (fisco). Bozza scritta da un agente AI, non rivista da una persona. Calcoli: `dati/script/10b_fisco_territori.py`; dati: `dati/serie/10b_*.csv`, registro `_registro_10b.csv`. Legenda: [Fatto] con fonte; [Stima] calcolo GovernAI; [Valutazione] giudizio.*

**Perimetro.** Questa nota non ripete ciò che il programma già copre: evasione di autonomi e IVA (01-P3, 01-P10..P12), riforma del catasto con IMU sulla prima casa oltre una franchigia (SF13), detrazioni e scalini dell'IRPEF nazionale (01-P7..P9), grandi patrimoni (01-P19..P25). Misura tre cose che dipendono dal luogo: le **addizionali IRPEF**, l'**IMU con un catasto vecchio** e, in breve, la **TARI** e il **sommerso** per regione.

## In breve

1. **Lo stesso stipendio paga addizionali diverse fino a 2,75 volte.** Un lavoratore dipendente con 30.000 euro lordi l'anno (27.243 di imponibile) paga nel 2026 tra 335 euro (Comuni senza addizionale in regioni all'1,23%) e 922 euro (Salerno, Napoli, Avellino). La mediana pesata sui contribuenti è 596 euro. Fanno eccezione Trento e Bolzano, dove paga quasi zero. A 100.000 euro il divario va da 1.230 a 4.113 euro. [Stima su regole MEF 2026]
2. **Paga di più chi abita dove i conti pubblici sono andati peggio.** Le aliquote più alte sono nelle regioni con un piano di rientro sanitario e nei Comuni con un debito da ripianare. Il Molise applica il 3,63%, sopra il tetto ordinario del 3,33%, per la maggiorazione automatica legata al disavanzo sanitario. In Puglia, a maggio 2026, il commissario ad acta ha alzato le aliquote per coprire il disavanzo sanitario 2025: circa 0,18-0,25 miliardi in più l'anno a carico dei residenti. I 12 Comuni sopra lo 0,8% sono quasi tutti capoluoghi con accordi di risanamento o deroghe di legge (Torino, Genova, Napoli, Palermo, Roma e altri). [Fatto; Stima per la Puglia]
3. **Molte addizionali comunali hanno uno «scalino».** Il 61% dei contribuenti vive in un Comune con una soglia di esenzione. Chi supera la soglia anche di un euro paga su tutto il reddito: a Milano, passando da 23.000 a 23.001 euro di imponibile, si pagano 184 euro in più. Il 31,5% dei contribuenti vive in un Comune con un'aliquota unica senza soglia. Nel complesso le addizionali sono poco progressive: aliquota media effettiva dell'1,7% a 10.000 euro e del 3,0% a 100.000. [Stima su elenchi MEF]
4. **Il catasto fa pagare di più le case che valgono meno.** In media il valore imponibile IMU di una seconda casa è la metà del valore di mercato (rapporto 2,00). Il rapporto va però da 1,44 in Molise a 2,29 in Lombardia e 3,49 in Trentino-Alto Adige. Per lo stesso valore di mercato, una seconda casa di un proprietario molisano ha una base IMU più alta del 59% rispetto a quella di un proprietario lombardo. Se la base fosse il valore di mercato, a parità di gettito nazionale, l'IMU sulle seconde case scenderebbe in media del 28% per i proprietari del Molise e del 17-22% in Puglia, Abruzzo e Umbria. Salirebbe del 15% in Lombardia e dell'11% in Campania. [Fatto MEF-OMI; Stima per l'effetto]
5. **Al Sud l'IMU si incassa meno.** Nel 2023 i Comuni hanno incassato il 78% dell'IMU teorica: l'89% in Valle d'Aosta, il 63% in Calabria e il 66% in Campania. Il tax gap IMU è di 4,9 miliardi (20,8%). Per la TARI, a fronte di 9,5 miliardi attesi, i Comuni hanno riscosso spontaneamente 6,4 miliardi (67%). [Fatto]

## 1. Addizionale regionale all'IRPEF

Fonte: MEF, Dipartimento delle finanze, elenco generale delle delibere 2026, CSV (https://www1.finanze.gov.it/finanze2/dipartimentopolitichefiscali/fiscalitalocale/addregirpef/download/download.php?tipo=reg&anno=2026). Serie `10b_addizionale_regionale_2026`. Contribuente senza figli né disabilità. Le regole speciali di sei territori sono trascritte dal testo delle delibere.

- **Le regole.** L'aliquota base è l'1,23%. Le Regioni possono aumentarla fino a 2,1 punti, cioè fino al 3,33%, per scaglioni di reddito. Valle d'Aosta, Veneto, Sicilia, Sardegna e Basilicata applicano l'1,23% unico; la Calabria applica l'1,73% unico. Le altre regioni usano gli scaglioni (15.000, 28.000, 50.000 euro). [Fatto]
- **Quanto paga un reddito imponibile di 27.243 euro (RAL 30.000):**
  - 0 euro a Trento e Bolzano (deduzione o detrazione provinciale);
  - 335 euro dove l'aliquota è all'1,23% (anche Friuli-Venezia Giulia, Liguria e Umbria, che a questo reddito restano all'1,23%);
  - 471 euro in Lazio e Calabria, 455-460 euro in Abruzzo e Puglia;
  - 571 euro in Piemonte, 578 in Molise, 622 in Campania. [Stima]
- **Quanto paga un reddito di 100.000 euro:** 1.230 euro all'1,23% contro 3.208 in Molise, 3.090 in Lazio, 3.013 in Campania e 3.004 in Umbria. [Stima]
- **Disavanzi sanitari.**
  - *Molise:* la delibera di giugno 2026 porta le aliquote a 2,03 / 2,23 / 3,63 / 3,63%. È lo 0,30 in più della maggiorazione automatica prevista per le regioni che non coprono il disavanzo sanitario. [Fatto]
  - *Puglia:* a gennaio 2026 aveva 1,33 / 1,43 / 1,63 / 1,85%. A maggio 2026 il Presidente, come commissario ad acta (art. 1, c. 174, L. 311/2004), ha portato le aliquote a 1,33 / 2,13 / 3,23 / 3,33% per coprire il disavanzo sanitario del 2025. [Fatto]
  - *Costo per i residenti:* applicando le due tabelle alla distribuzione dei redditi pugliesi del 2024, l'aumento vale circa 0,18-0,25 miliardi l'anno. Il calcolo riproduce il gettito effettivo 2024 (674 milioni) con un errore del 2%. Per un reddito di 50.000 euro l'aumento è di 443 euro l'anno. In Molise vale circa 11 milioni l'anno. [Stima]
  - *Regioni in piano di rientro:* Abruzzo, Calabria, Campania, Lazio, Molise, Puglia e Sicilia. L'elenco va riscontrato sul sito del Ministero della Salute. Nel 2024 le aliquote medie effettive più alte sono in tre di queste regioni: Lazio 2,46%, Molise 2,36%, Campania 2,34%. Segue il Piemonte (2,09%), che non è in piano di rientro. Sicilia (1,23%) e Puglia (1,42% prima del rincaro) erano basse. [Fatto per l'elenco, da riscontrare; Stima per le aliquote]
- **Gettito effettivo (dichiarazioni, anno d'imposta 2024; serie `10b_gettito_addizionali_regioni_2024`).** Addizionale regionale dovuta 16,17 miliardi, comunale 6,76 miliardi, in media 535 euro per contribuente. L'aliquota effettiva regionale va dallo 0,31% di Bolzano al 2,46% del Lazio, al 2,36% del Molise e al 2,34% della Campania. Campania e Molise hanno redditi medi di circa 20.000 euro contro i 29.000 della Lombardia (1,47%): **le aliquote più alte cadono su redditi più bassi**. [Fatto; Stima per le aliquote effettive]

## 2. Addizionale comunale all'IRPEF

Fonte: MEF-DF, elenchi generali delle delibere 2026 e 2025, CSV (https://www1.finanze.gov.it/finanze2/dipartimentopolitichefiscali/fiscalitalocale/nuova_addcomirpef/download/download.php?anno=2026). Pesi: MEF-DF, open data IRPEF su base comunale, anno d'imposta 2024 (https://www1.finanze.gov.it/finanze/analisi_stat/public/v_4_0_0/contenuti/Redditi_e_principali_variabili_IRPEF_su_base_comunale_CSV_2024.zip). Per i 2.870 Comuni che a fine novembre non hanno ancora una delibera 2026 si usano le regole 2025, come fa il MEF dopo il 20 dicembre. Serie `10b_addizionali_comuni_2026`, `10b_addizionali_sintesi`, `10b_addizionale_comunale_progressivita`.

| Regola del Comune | Comuni | Contribuenti |
|---|---|---|
| Nessuna addizionale | 883 | 3,1% |
| Aliquota unica | 3.851 | 31,5% |
| Aliquota unica con soglia di esenzione | 2.000 | 45,1% |
| Aliquote per scaglioni | 323 | 4,4% |
| Scaglioni con soglia di esenzione | 840 | 15,8% |

[Stima su dati MEF]

- **Il tetto è la regola.** 4.381 Comuni, con il 68,8% dei contribuenti, applicano l'aliquota massima ordinaria dello 0,8%. [Stima]
- **Sopra il tetto ci sono 12 Comuni, quasi tutti capoluoghi con deroghe di legge o accordi per ripianare il debito:** Alessandria, Brindisi, Lecce, Genova, Vibo Valentia e Torino all'1,2%; Salerno all'1,1%; Palermo all'1,03%; Avellino, Potenza e Napoli all'1%; Roma allo 0,9%. Ci vivono 4,4 milioni di contribuenti. Montelibretti risulta allo 0,801%, verosimilmente un errore del dato. [Fatto per le aliquote; Valutazione sulle cause, da riscontrare caso per caso]
- **La soglia non è una franchigia.** La legge consente di esentare i redditi fino a una soglia (art. 1, c. 3-bis, d.lgs. 360/1998). Sopra la soglia si paga su tutto il reddito. La soglia mediana è 10.000 euro; Milano 23.000, Firenze 25.000 (con aliquota 0,2%), Bologna 15.000, Roma e Genova 14.000, Napoli 12.000. Chi supera la soglia di un euro paga subito tutta l'imposta: a Milano 184 euro, a Roma 126. [Fatto; Stima per gli importi]
- **Progressività scarsa.** L'aliquota media effettiva dell'addizionale comunale, pesata sui contribuenti, è:
  - *nei Comuni con aliquota unica senza soglia:* 0,74% a ogni livello di reddito;
  - *nei Comuni con soglia:* 0,15% a 10.000 euro, poi 0,79% da 27.000 euro in su;
  - *nei Comuni con scaglioni:* dallo 0,62% allo 0,75% tra 10.000 e 100.000 euro.

  Sommando le due addizionali, l'aliquota media è dell'1,70% a 10.000 euro, del 2,25% a 27.243, del 2,69% a 50.000 e del 2,96% a 100.000. Cresce soprattutto per gli scaglioni regionali. [Stima]

## 3. Lo stesso reddito, e la stessa casa, in città diverse

Serie `10b_addizionali_distribuzione_27243` e `10b_famiglia_riferimento_citta`. Famiglia di riferimento: lavoro dipendente con RAL 30.000 (imponibile 27.243), senza familiari a carico, e una seconda casa sfitta che vale 150.000 euro sul mercato. Le aliquote IMU degli «altri fabbricati» sono lette dai prospetti ufficiali 2025/2026 pubblicati dal MEF. La base IMU è stimata dividendo i 150.000 euro per il rapporto VSM/VIP della regione. È un'approssimazione: il rapporto varia molto dentro la regione e dentro la città.

- **Le addizionali per lo stesso stipendio, Trentino-Alto Adige escluso:** minimo 335 euro, 5° percentile 471, mediana 596, 95° percentile 840, massimo 922. Per regione, la media pesata va da 382 euro in Valle d'Aosta e 474 in Sardegna a 757 in Molise, 763 in Piemonte e 837 in Campania. [Stima]

| Città | Addizionali (RAL 30.000) | Aliquota IMU altri fabbricati | IMU stimata su una seconda casa da 150.000 € | Totale |
|---|---|---|---|---|
| Torino | 789 | 1,06% | 903 | 1.692 |
| Roma | 716 | 1,14% | 961 | 1.677 |
| Lecce | 678 | 1,10% | 988 | 1.666 |
| Bari | 678 | 1,06% | 952 | 1.630 |
| Napoli | 894 | 1,06% | 716 | 1.611 |
| Reggio Calabria | 689 | 1,06% | 841 | 1.531 |
| Palermo | 616 | 1,06% | 864 | 1.480 |
| Bologna | 654 | 1,06% | 824 | 1.478 |
| Genova | 608 | 1,06% | 837 | 1.444 |
| Verona | 553 | 1,14% | 872 | 1.425 |
| Milano | 596 | 1,14% | 747 | 1.343 |
| Cagliari | 522 | 1,06% | 743 | 1.265 |
| Firenze | 443 | 1,06% | 772 | 1.214 |

[Fatto per le aliquote; Stima per gli importi]

**Lettura.** Le aliquote IMU delle grandi città sono quasi tutte al massimo (1,06%) o sopra, fino all'1,14% con l'ex maggiorazione TASI. Le differenze di IMU per una casa dello stesso valore vengono quindi soprattutto dal catasto, non dalle scelte dei Comuni. In rapporto al valore di mercato, l'IMU va dallo 0,48% stimato a Napoli e dallo 0,50% a Milano allo 0,64% di Roma e allo 0,66% di Lecce. [Stima]

## 4. Catasto e IMU

Fonte: MEF-DF e Agenzia delle entrate-OMI, *Gli immobili in Italia 2026* (ottobre 2026), https://www.agenziaentrate.gov.it/portale/gli-immobili-in-italia-2026, cap. 2, 3, 4 e 5. Le tabelle sono trascritte nello script. Serie `10b_catasto_mercato_regioni`, `10b_catasto_soglie`, `10b_imu_regioni`, `10b_prelievo_immobili`.

- **Valore di mercato e valore catastale (tab. 3.7 e 3.7A, regione di residenza del proprietario).**
  - *Rapporto nazionale tra valore di mercato (VSM) e valore imponibile IMU (VIP, rendita × 1,05 × 160):* 1,93 per le abitazioni principali e 2,00 per le altre abitazioni (2,08 e 2,14 nel 2014). Il valore imponibile è quindi circa la metà di quello di mercato. [Fatto]
  - *Seconde case per regione:* Trentino-Alto Adige 3,49; Lombardia 2,29; Campania 2,22; Valle d'Aosta 2,20; Sardegna 2,14; Toscana 2,06; Marche 2,05. All'altro estremo Molise 1,44, Umbria 1,56, Abruzzo 1,63, Puglia 1,67, Basilicata 1,71 e Friuli-Venezia Giulia 1,72. [Fatto]
  - *Dinamica 2014-2023:* il rapporto scende quasi ovunque perché i prezzi di mercato sono calati (Umbria −0,35, Toscana e Liguria −0,32). Sale solo in Lombardia e Trentino-Alto Adige, dove i prezzi crescono. **Il divario tra territori si allarga:** dove il mercato cresce, la rendita ferma vale sempre meno del mercato. [Fatto; Valutazione]
- **Quante regioni sono sotto una soglia candidata (su 20, seconde case, `10b_catasto_soglie`):**

| Valore imponibile IMU sotto il… del valore di mercato | Regioni (seconde case) | Regioni (prime case) |
|---|---|---|
| 66,7% (rapporto > 1,5) | 19 (tutte tranne il Molise) | 19 |
| 55,6% (rapporto > 1,8) | 12 | 11 |
| 50% (rapporto > 2,0) | 7: Valle d'Aosta, Lombardia, Trentino-Alto Adige, Toscana, Marche, Campania, Sardegna | 7 |
| 45,5% (rapporto > 2,2) | 3: Lombardia, Trentino-Alto Adige, Campania | 2 |

[Stima]

- **Il divario dentro le città è più grande di quello tra regioni.** A Roma il valore di mercato è di 5.629 €/m² nel Centro storico e di 1.808 €/m² fuori dal Raccordo anulare a est (3,1 volte). A Napoli è di 4.226 €/m² nella zona pregiata e di 1.453 €/m² nei sobborghi orientali (2,9 volte) (tab. 2.17 e 2.19). Le rendite risalgono all'epoca censuaria 1988-89: lo scrive la nota metodologica OMI (*Gli immobili in Italia 2023*, cap. 7). [Fatto] Il volume non pubblica il valore catastale per zona: non si può dire quanto la rendita segua questa differenza (vedi «Che cosa i dati non dicono»).
- **Aliquote IMU (tab. 5.4, prospetti 2025).** Su 7.314 Comuni, 6.001 applicano agli «altri fabbricati» un'aliquota tra l'8,6‰ e il 10,6‰ e 164 vanno oltre, fino all'11,4‰. Sopra lo standard sono l'84%. Restano sotto lo standard soprattutto Sardegna (190 Comuni) e Valle d'Aosta (62). [Fatto] Lo spazio fiscale residuo è di 1,02 miliardi (6,3% del gettito), 5 euro per abitante nel Lazio (tab. 5.11). [Fatto]
- **Gettito (tab. 4.4 e 5.11).** L'IMU vale 20,98 miliardi nel 2024: 16,97 ai Comuni, 3,93 allo Stato (immobili D), 0,08 dalle abitazioni principali di lusso. Il prelievo complessivo sugli immobili è di 44,6 miliardi. L'IMU per abitante nel 2023 è di 631 euro in Valle d'Aosta, 518 in Liguria e 350 nel Lazio, contro 171 in Calabria e 174 in Basilicata. [Fatto]
- **Compliance (figura 4.16) e tax gap.**
  - *Riscossione per regione:* l'IMU incassata sul teorico 2023 è del 78% in Italia, dell'89% in Valle d'Aosta, dell'88% in Liguria e dell'87% in Emilia-Romagna, contro il 63% in Calabria, il 66% in Campania, il 68% in Sicilia, il 69% in Basilicata e il 72% nel Lazio. [Fatto]
  - *Tax gap:* 4,9 miliardi nel 2023, il 20,8% del teorico (5,4 miliardi e 22,8% nel 2018) (MEF, *Relazione evasione 2026*, tab. III.1.9.2). [Fatto]
  - *Le cause:* uno studio del Dipartimento delle finanze su 6.266 Comuni (cap. V.3) trova che il gap persiste nel tempo, si trasmette ai Comuni vicini e cala dove i controlli sono più probabili. [Fatto]
- **Riforme tentate.**
  - *Legge delega 23/2014 (art. 2):* prevedeva la revisione degli estimi con valori e rendite di mercato. È stata attuata solo per le commissioni censuarie (d.lgs. 198/2014); il decreto sugli estimi non è stato adottato e la delega è scaduta nel 2015. [Fatto, da riscontrare sul testo]
  - *Disegno di legge delega fiscale del 2021 (AC 3343):* prevedeva di affiancare dal 2026 un valore patrimoniale e una rendita attualizzata alle rendite, senza usarli per le imposte. Il testo è decaduto con la fine della legislatura nel 2022. [Fatto, da riscontrare]
  - *Delega fiscale L. 111/2023:* non prevede la revisione degli estimi. [Valutazione, da riscontrare]
  - *Legge di bilancio 2024 (L. 213/2023, art. 1, c. 86-87):* chiede di verificare l'aggiornamento catastale degli immobili ristrutturati con il Superbonus. [Fatto, da riscontrare]
  - *Revisione per microzone (art. 1, c. 335, L. 311/2004):* i Comuni possono già chiederla dove il rapporto tra valore di mercato e catastale si discosta di oltre il 35% dalla media comunale. [Fatto, da riscontrare]
  - *Raccomandazioni del Consiglio UE all'Italia:* hanno chiesto più volte di aggiornare i valori catastali. [Fatto, testo da riscontrare]

## 5. TARI (in breve)

- **Costo del servizio rifiuti (ISPRA, Rapporto rifiuti urbani 2025, dati 2024, https://www.isprambiente.gov.it/it/istituto-informa/comunicati-stampa/anno-2025/rifiuti-urbani-nel-2024).** In media 214,4 euro per abitante (197 nel 2023): 187,2 al Nord, 256,6 al Centro, 229,2 al Sud. Il Sud spende più del Nord per un servizio con meno raccolta differenziata. È il costo del servizio, non la bolletta delle famiglie. [Fatto]
- **Riscossione** (*Gli immobili in Italia 2026*, par. 4.3). Nel 2023, su 9,5 miliardi attesi, i pagamenti spontanei sono stati 6,4 miliardi (67%). I valori più bassi sono in Calabria, Sicilia e Campania. Chi paga copre anche chi non paga, perché la tariffa deve coprire tutto il costo. [Fatto; Valutazione] La tabella regionale è un'immagine e non è trascritta. ARERA non è stata consultata.

## 6. Contesto: sommerso e gettito per territorio

Fonte: MEF, *Relazione sull'economia non osservata e sull'evasione fiscale e contributiva 2026*, par. II.2.3 (testo in `dati/raw/01_mef_relazione_evasione_2026.txt`). Serie `10b_economia_non_osservata_regioni`.

- **Peso del sommerso.** L'economia non osservata pesa il 19,0% del valore aggiunto in Calabria e il 7,4% a Bolzano (Italia circa 11,3%). Per area: 16,5% nel Mezzogiorno, 11,8% al Centro, 9,3% nel Nord-est, 8,9% nel Nord-ovest. [Fatto]
- **Componenti.** Il lavoro irregolare pesa l'8,3% in Calabria, il 7,0% in Campania e il 2,8% in Lombardia. La sotto-dichiarazione pesa l'8,3% in Puglia e il 2,9% a Bolzano. [Fatto]
- **Distribuzione del sommerso nazionale.** In valore assoluto il sommerso è per il 32,4% nel Mezzogiorno e per il 16,5% in Lombardia. [Fatto]
- **Imposte per regione.** La Relazione non stima il tax gap IRPEF o IVA per regione. Stima solo la mappa del gap delle addizionali per le partite IVA (media 2019-2023): in valore assoluto il gap più alto è nel Lazio, in Campania e in Lombardia; in percentuale è più alto al Sud. È un'immagine, non trascritta. [Fatto]
- **IRPEF netta per contribuente (2024, solo contesto).** Da 2.962 euro in Calabria e 3.189 in Puglia a 5.911 in Lombardia e 5.738 a Bolzano. Il divario riflette i redditi, non regole diverse. [Fatto]

## Che cosa i dati non dicono

- **Il rapporto tra valore di mercato e valore catastale non è pubblico per provincia, Comune, zona o epoca di costruzione.** *Gli immobili in Italia* lo dà solo per regione e per regione di residenza del proprietario, non di ubicazione della casa. Per questo non si può contare quante province sono sotto una soglia: ho contato le regioni. Il dato esiste negli archivi integrati DF-OMI per singolo immobile. Va chiesta una tavola per provincia, macroarea urbana, categoria ed epoca di costruzione. Senza questa tavola non si può provare con i numeri chi guadagna di più dal catasto vecchio: centri storici e periferie, edifici vecchi e nuovi. L'ipotesi corrente è che guadagnino le case vecchie nelle zone centrali rivalutate dopo il 1989 e che perdano le case nuove, accatastate con la procedura DOCFA a valori più recenti. Resta un'ipotesi. [Valutazione]
- **Le addizionali sono calcolate per un contribuente tipo.** Non tengono conto delle detrazioni regionali per figli e disabilità né delle esenzioni comunali per pensionati o singole categorie (FLAG 5 e 6 del MEF, 50-90 Comuni secondo l'anno). Tre Comuni hanno errori evidenti nel file del MEF. Le regole 2026 di 2.870 Comuni non sono ancora pubblicate: si usano quelle del 2025.
- **L'IMU della famiglia di riferimento è indicativa.** Usa il rapporto medio della regione per una casa che, in città, può valere molto più o molto meno. Non considera le aliquote ridotte per gli affitti a canone concordato né l'IRPEF sulla seconda casa sfitta nello stesso Comune (50% della rendita).
- **Piani di rientro sanitari.** L'elenco delle regioni va riscontrato sul sito del Ministero della Salute. Il rincaro pugliese è stimato con redditi medi per classe, quindi è un ordine di grandezza.
- **Tax gap per regione.** Esiste solo per il sommerso nel suo insieme e, come mappa, per le addizionali delle partite IVA. Non c'è una stima ufficiale del gap IVA o IRPEF per regione: va chiesta al Dipartimento delle finanze.
- **TARI.** Le tariffe per famiglia tipo per Comune (dati ARERA, PEF) non sono state scaricate. Il confronto tra Nord e Sud qui riguarda il costo del servizio e la riscossione, non la bolletta.

## Azioni candidate

**Vincoli costituzionali.**
- Il «sistema tributario» statale e la perequazione spettano allo Stato (art. 117, c. 2, lett. e).
- Il coordinamento della finanza pubblica e del sistema tributario è materia concorrente (art. 117, c. 3).
- Regioni e Comuni hanno autonomia di entrata e di spesa (art. 119). Lo Stato può fissare tetti, forme e principi delle addizionali, non le singole aliquote.
- Ogni prestazione tributaria va fissata per legge (art. 23). Il sistema tributario deve essere progressivo nel suo complesso (art. 53).

| # | Azione | Che cosa cambia | Effetto l'anno | Sovrapposizioni |
|---|---|---|---|---|
| 1 | **Addizionali senza scalini** | La legge statale trasforma la soglia di esenzione comunale (e le esenzioni regionali come quella valdostana) in una franchigia con uscita graduale: sopra la soglia si paga solo sulla parte eccedente, fino a raggiungere l'aliquota piena entro una fascia (per esempio 5.000 euro). I Comuni scelgono soglia e aliquota. | Per i Comuni 0,05-0,15 miliardi in meno se non adeguano le aliquote; si recuperano con circa +0,02-0,03 punti di aliquota. Per lo Stato zero [Stima] | Estende 01-P9 («senza scalini») alle imposte locali; con 01-P7 la precompilata calcola tutto |
| 2 | **Il disavanzo sanitario non si paga con i redditi bassi** | Le maggiorazioni automatiche e commissariali dell'addizionale (art. 1, c. 174, L. 311/2004; art. 2, c. 86, L. 191/2009) colpiscono solo i redditi oltre 28.000 euro. Durano quanto il piano, poi decadono. Sono indicate in busta paga come «quota disavanzo sanitario». Scattano insieme ai poteri sostitutivi sulla spesa, non al posto loro. | Proteggere i redditi fino a 28.000 euro in Puglia e Molise vale circa 0,05-0,1 miliardi l'anno. Lo pagano i redditi più alti della stessa regione, entro il tetto del 3,33%, o un'anticipazione statale da restituire [Stima, incerta] | Si lega all'azione 1 della nota sanità («piano di rientro sui LEA») e a 06-C3 |
| 3 | **Catasto: subito le rendite più sbagliate** | In attesa della revisione degli estimi di SF13 (3-4 anni), la revisione per microzone (c. 335, L. 311/2004) diventa obbligatoria dove i dati OMI mostrano lo scarto maggiore. L'Agenzia aggiorna d'ufficio le rendite degli immobili ristrutturati con Superbonus e bonus edilizi e iscrive gli immobili fantasma. Il Comune può abbassare l'aliquota per lasciare invariato il gettito. Il DF pubblica il rapporto tra valore di mercato e catastale per provincia, zona OMI ed epoca di costruzione. | 0,1-0,4 miliardi di IMU in più ai Comuni sulle seconde case e sugli immobili non abitativi, se non restituiti con aliquote più basse; costo per l'Agenzia 10-20 milioni [Stima, incerta] | Primo passo di SF13; usa i dati di 01-P10 PIENA (immobili fantasma); complementare a SAD20 |
| 4 | **L'IMU si incassa anche al Sud** | Per i Comuni con compliance IMU o riscossione TARI sotto il 70% (Calabria, Campania, Sicilia, Basilicata, Sardegna, parte del Lazio): IMU precompilata con F24 inviato a casa, che il Comune adotta su richiesta; servizio nazionale di accertamento e riscossione (Agenzia delle entrate-Riscossione, PagoPA, ANPR, catasto); premi nel fondo di solidarietà comunale per chi recupera. | +5 punti di compliance in quelle regioni valgono circa 0,2-0,4 miliardi di IMU (gap 4,9 miliardi), più la TARI recuperata. Costo 20-40 milioni [Stima] | Estende 01-P12 (riscossione) e 01-P7 (precompilata) ai tributi locali |
| 5 | **Il conto del fisco locale in chiaro** | La precompilata mostra addizionali, IMU e TARI dovute e il confronto con la media nazionale per lo stesso reddito. Il MEF pubblica ogni anno il calcolo per ogni Comune, come lo script `10b`, e la statistica ufficiale del prelievo locale per decile. | 1-3 milioni [Stima] | Con 01-P7 e 01-P23 |

**Ordine di grandezza complessivo:** costi pubblici di 30-60 milioni l'anno. Le azioni 3 e 4 portano 0,3-0,8 miliardi ai Comuni; le azioni 1 e 2 spostano 0,1-0,25 miliardi tra contribuenti dello stesso territorio. Nulla di questo entra in `programma/coperture_menu.csv` finché il panel non lo valuta: è gettito degli enti locali, non dello Stato. [Stima]

## Le scelte politiche che i dati non decidono [Valutazione]

1. **Autonomia o uniformità.** Più regole statali sulle addizionali (franchigie, tetti per i redditi bassi) riducono le differenze, ma limitano l'autonomia di Regioni e Comuni e la loro responsabilità verso gli elettori.
2. **Chi paga i disavanzi.** Oggi pagano i residenti della regione o del Comune che ha sbagliato. In alternativa pagherebbe la fiscalità generale, con il rischio di premiare chi spende male.
3. **Il catasto a valori di mercato.** È la misura più equa e la più impopolare. La base IMU salirebbe dove i prezzi sono cresciuti (città del Nord, località turistiche, centri storici) e scenderebbe dove sono calati. Bisogna decidere se restituire il maggior gettito con aliquote più basse (gettito invariato) o usarlo.

## Fonti principali

- MEF-DF, addizionale regionale, elenchi 2025-2026: https://www1.finanze.gov.it/finanze2/dipartimentopolitichefiscali/fiscalitalocale/addregirpef/download/tabella.htm
- MEF-DF, addizionale comunale, elenchi 2025-2026: https://www1.finanze.gov.it/finanze2/dipartimentopolitichefiscali/fiscalitalocale/nuova_addcomirpef/download/tabella.htm
- MEF-DF, open data IRPEF comunale 2024: https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?opendata=yes
- MEF-DF, prospetti delle aliquote IMU: https://www1.finanze.gov.it/finanze2/dipartimentopolitichefiscali/fiscalitalocale/nuova_imu/risultato.htm?anno=2026&cc=F205 (esempio Milano)
- MEF-DF e Agenzia delle entrate-OMI, *Gli immobili in Italia 2026*: https://www.agenziaentrate.gov.it/portale/gli-immobili-in-italia-2026 (capitoli 2, 3, 4 e 5); 2023, cap. 7, nota metodologica
- MEF, *Relazione sull'economia non osservata e sull'evasione fiscale e contributiva 2026*: https://www.mef.gov.it/documenti-pubblicazioni/rapporti-relazioni/
- ISPRA, *Rapporto rifiuti urbani 2025*: https://www.isprambiente.gov.it/it/istituto-informa/comunicati-stampa/anno-2025/rifiuti-urbani-nel-2024
