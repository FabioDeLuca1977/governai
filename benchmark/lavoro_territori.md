# Un lavoro più equo: quanto conta dove abiti

*Ricerca del 30 novembre 2026 per l'area 02 (lavoro). Bozza scritta da un agente AI, non rivista da una persona. Calcoli: `dati/script/02e_lavoro_territori.py`; dati: `dati/serie/02e_*.csv`, registro `_registro_02e.csv`. Legenda: [Fatto] con fonte; [Stima] calcolo GovernAI; [Valutazione] giudizio. Le tabelle tratte da PDF sono trascritte o lette in automatico (pdfplumber) e vanno riscontrate sul documento prima di entrare in una scheda.*

**Perimetro.** La nota non ripete ciò che il programma già copre: salario minimo contrattuale e 750-1.500 ispettori in più (02-C1), nidi e congedi (02-C2), politiche attive e centri per l'impiego (02-C9), giovani e NEET (02-C10, 02-C11, `benchmark/giovani_*.md`), sommerso per regione (`benchmark/fisco_territori.md`, par. 6). Misura cinque cose che dipendono dal luogo: **occupazione** (soprattutto delle donne e dei 55-64enni), **salari**, **controlli**, **infortuni** e, in breve, **pendolarismo**.

## In breve

1. **Le quattro regioni d'Europa dove lavorano meno donne sono italiane.** Nel 2025 lavora il 36,8% delle donne di 20-64 anni in Campania, il 37,5% in Sicilia, il 37,7% in Calabria e il 40,9% in Puglia. La media UE è il 71,3%. Su 244 regioni UE, fa peggio solo Mayotte (27,8%). Il divario con l'Europa non si chiude: in Campania era di 33,4 punti nel 2015 ed è di 34,5 nel 2025. [Fatto, Eurostat; Stima per il confronto]
2. **In 27 province su 107 lavora meno di una donna su due.** Tutte sono nel Mezzogiorno, tranne Latina. In 15 province lavorano meno di 4 donne su 10: a Taranto il 21,8%, a Barletta-Andria-Trani il 28,9%, a Napoli il 32,8%. A Bologna il 75,4%. Tra i 55 e i 64 anni, in 12 province lavora meno di una persona su due. [Fatto ISTAT; Stima per i conteggi]
3. **Lo stipendio medio di un dipendente va da 17.000 a 33.000 euro a seconda della provincia.** Nel 2024 il reddito da lavoro dipendente medio è di 16.880 euro a Vibo Valentia e di 32.997 a Milano: quasi il doppio. In 17 province è sotto l'80% della media italiana (24.412 euro); vi lavorano 2,8 milioni di dipendenti. Tra il 2019 e il 2024 il potere d'acquisto è sceso del 2,8% in media. È sceso di più al Nord (Lombardia −3,3%, Piemonte −3,7%) che al Sud (Calabria −0,1%, Puglia −0,3%). [Fatto MEF; Stima per la variazione reale]
4. **Al Sud ci sono più controlli in proporzione, al Nord molti meno.** Nel 2024 l'INL ha fatto 137 ispezioni ogni 10.000 dipendenti nel Mezzogiorno continentale e in Sardegna e 56 nel Centro-Nord. Il minimo è in Lombardia con 35, il massimo in Basilicata con 224. Gli ispettori sono 4.366, 219 in meno del 2024. Circa 900 ispettori ordinari fanno in tutto o in parte lavoro d'ufficio. **L'INL non pubblica quanti ispettori ha in ogni regione.** [Fatto Corte dei conti e INL; Stima per i tassi]
5. **Al Sud si muore di più sul lavoro e si denunciano meno infortuni.** Tra il 2021 e il 2025 le denunce di infortunio mortale sono state 6,7 ogni 100.000 occupati nel Mezzogiorno e 5,0 nel Centro-Nord. Il massimo è in Basilicata (9,2) e in Molise (8,4), il minimo in Lombardia (4,5). Le denunce di tutti gli infortuni vanno invece nel senso opposto: in Campania 12 ogni 1.000 occupati, in Emilia-Romagna 37. In Campania c'è un morto ogni 196 denunce, in Emilia-Romagna uno ogni 714. La spiegazione più probabile è che al Sud molti infortuni non mortali non vengano denunciati. [Fatto INAIL; Stima per i tassi; Valutazione per la causa]

## 1. Occupazione: donne e 55-64enni

Fonti: Eurostat `lfst_r_lfe2emprt` (regioni NUTS2, 2015-2025), https://ec.europa.eu/eurostat/databrowser/view/lfst_r_lfe2emprt/default/table; ISTAT, Rilevazione sulle forze di lavoro, flusso SDMX 150_915 (province, 2018-2025), https://esploradati.istat.it. Serie `02e_occupazione_regioni`, `02e_occupazione_province`, `02e_occupazione_soglie`, `02e_occupazione_ue_ultime20_donne`.

**Regioni, 2025 (tasso di occupazione 20-64, %)** [Fatto]

| | Totale | Donne | Donne nel 2015 | 55-64 | Donne 55-64 | Divario uomini-donne (punti) |
|---|---|---|---|---|---|---|
| UE27 | 76,1 | 71,3 | 63,2 | 66,4 | 60,8 | 9,6 |
| Italia | 67,6 | 58,0 | 50,6 | 61,2 | 51,0 | 19,1 |
| Bolzano | 80,0 | 74,3 | 69,4 | 70,3 | 68,2 | 11,2 |
| Emilia-Romagna | 77,0 | 69,6 | 63,6 | 69,2 | 62,4 | 14,7 |
| Lombardia | 75,1 | 66,9 | 61,2 | 63,9 | 55,8 | 16,2 |
| Lazio | 69,3 | 60,5 | 54,5 | 65,8 | 56,5 | 17,8 |
| Sardegna | 62,3 | 54,7 | 45,2 | 56,9 | 48,9 | 15,1 |
| Puglia | 55,2 | 40,9 | 33,0 | 49,0 | 32,1 | 28,7 |
| Sicilia | 51,4 | 37,5 | 30,5 | 49,5 | 35,9 | 28,1 |
| Campania | 50,8 | 36,8 | 29,8 | 49,6 | 32,0 | 28,2 |
| Calabria | 50,3 | 37,7 | 31,0 | 47,7 | 30,8 | 25,4 |

- **Il divario con l'UE resta uguale.** Dal 2015 al 2025 il tasso 20-64 è salito di 7,1 punti in Italia e di 7,1 nell'UE. Lo scarto resta di 8,5 punti. Per le donne lo scarto passa da 12,6 a 13,3 punti. [Fatto; Stima]
- **Il Sud cresce, ma non recupera sull'Europa.** Dal 2015 l'occupazione delle donne è salita di 7,0 punti in Campania e in Sicilia, di 7,9 in Puglia e di 9,6 in Basilicata, contro 8,1 nell'UE. [Fatto; Stima]
- **Dentro l'Italia qualcosa si muove.** Tra il 2018 e il 2025 il tasso delle donne è salito di 7,3 punti nella provincia mediana del Mezzogiorno e di 4,0 nel Centro-Nord. [Stima su ISTAT]
- **Confronto europeo.** Su 244 regioni UE, quelle con meno della metà delle donne al lavoro sono 9. Cinque sono italiane (Campania, Sicilia, Calabria, Puglia, Basilicata). Le altre sono regioni ultraperiferiche francesi (Mayotte, Guyana) e le città autonome spagnole di Ceuta e Melilla. Per il tasso totale 20-64, la Calabria è la terza regione più bassa d'Europa, Campania e Sicilia la quarta e la quinta. [Fatto; Stima]
- **55-64 anni.** Il tasso è del 61,2% contro il 66,4% dell'UE. Il divario viene dalle donne (51,0% contro 60,8%), soprattutto al Sud: sono occupate il 32% in Campania e in Puglia, il 14,2% a Barletta-Andria-Trani e il 17,9% a Taranto. Gli uomini di 55-64 anni sono già al livello UE (71,8% contro 72,3%). [Fatto]

**Quante province e regioni sono sotto una soglia candidata (2025)** [Stima su ISTAT ed Eurostat; serie `02e_occupazione_soglie`]

| Soglia | Province su 107 | di cui nel Mezzogiorno | Regioni e PA su 21 |
|---|---|---|---|
| Donne 20-64 occupate sotto il 40% | 15 | 15 | 3 |
| Donne 20-64 occupate sotto il 50% | 27 | 26 (più Latina) | 5 |
| Donne 20-64 occupate sotto il 60% | 41 | 36 | 8 |
| Occupazione 20-64 sotto il 60% | 24 | 24 | 4 |
| Occupazione 20-64 sotto il 73,2% (obiettivo italiano UE 2030) | 61 | 38 | 10 |
| Occupazione 55-64 sotto il 50% | 12 | 12 | 4 |
| Donne 55-64 occupate sotto il 40% | 22 | 21 | 4 |
| Divario uomini-donne 20-64 oltre 20 punti | 41 | 30 | 7 |

Sotto il 78%, la media UE 2025, stanno 101 province su 107.

Le province con meno donne al lavoro sono Taranto (21,8%), Barletta-Andria-Trani (28,9%), Caltanissetta (32,0%), Napoli (32,8%), Crotone (33,1%), Caserta (34,0%), Reggio Calabria (34,2%), Agrigento (34,7%) e Palermo (35,5%). Quelle con più donne al lavoro sono Bologna (75,4%), Firenze (74,6%), Bolzano e Valle d'Aosta (74,3%). Il dato di Taranto è sceso di 6,4 punti dal 2018: è probabile che pesi l'errore campionario delle stime provinciali. [Fatto; Valutazione]

## 2. Salari

**Reddito da lavoro dipendente per contribuente (MEF-DF, open data IRPEF su base comunale, anni d'imposta 2019 e 2024).** Fonte: https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?opendata=yes. Il deflatore è l'HICP Italia (Eurostat `prc_hicp_aind`): 2024/2019 = 1,185. Serie `02e_redditi_dipendenti_province`, `_regioni`, `_soglie`.

- **Media italiana.** Da 21.190 a 24.412 euro: +15,2% nominale, −2,8% in termini reali. [Fatto; Stima]
- **Per regione nel 2024.**
  - *In fondo:* Calabria 17.793 euro (73% della media), Puglia 19.417, Campania 19.491, Sicilia 19.641.
  - *In cima:* Lombardia 28.976 (119%), Emilia-Romagna 25.895, Bolzano 25.844, Piemonte e Lazio 25.8xx. [Fatto; Stima]
- **Per provincia nel 2024.**
  - *In fondo:* Vibo Valentia 16.880, Crotone 16.978, Ragusa 17.084, Cosenza 17.397, Foggia 17.708, Barletta-Andria-Trani 17.975 e Reggio Calabria 18.001 euro.
  - *In cima:* Milano 32.997, Monza 29.975, Lecco 28.653. [Fatto]
- **Variazione reale 2019-2024.** È più negativa al Nord: Reggio Emilia −6,2%, Milano −3,5%, Lombardia −3,3%. È quasi nulla al Sud: Crotone +2,0%, Barletta-Andria-Trani +1,0%, Calabria −0,1%. Il reddito medio reale è sceso in 95 province su 106. [Stima] *Lettura:* non c'è un recupero dei salari del Sud. Al Nord i rinnovi contrattuali sono arrivati in ritardo rispetto all'inflazione, mentre al Sud pesano di più gli statali e le pensioni minime contrattuali; contano anche l'aumento del lavoro part-time e la composizione. Nel periodo c'è anche il taglio dei contributi a carico del lavoratore (2023-2024), che fa crescere un po' il reddito imponibile. [Valutazione]

**Quante province sotto una soglia candidata (2024, 106 province del file MEF)** [Stima]

| Reddito da lavoro dipendente medio | Province | Dipendenti coinvolti |
|---|---|---|
| sotto il 70% della media italiana | 2 (VV, KR) | 0,11 milioni |
| sotto il 75% | 7 | 0,99 milioni |
| sotto l'80% | 17 | 2,79 milioni |
| sotto il 90% | 42 | 6,61 milioni |

- **Ore pagate e salari orari (contesto).** Secondo ISTAT, *La struttura delle retribuzioni in Italia, anno 2022* (20 gennaio 2025), i dipendenti sono pagati per 1.595 ore l'anno al Sud e 1.581 nelle Isole, contro 1.732 nel Nord-est. Il salario orario medio è il più basso al Sud (15,7 euro, contro 16,4 in Italia). Il 10,7% dei dipendenti è a bassa retribuzione oraria. **Questa quota non è pubblicata per regione.** [Fatto; URL da riscontrare] *Lettura:* buona parte del divario annuo viene da meno ore e meno settimane pagate (part-time, lavoro stagionale, contratti brevi), non solo dalla paga oraria. [Valutazione]
- **Salario orario per provincia (ISTAT RACLI, flusso 533_957, 2014-2023).** Lo script lo scarica, ma oggi il servizio ISTAT non rispondeva (connessione scaduta), quindi la serie `02e_retribuzioni_orarie_province` non è stata prodotta. Da una prova precedente sulla sola provincia di Napoli, la retribuzione oraria media nel privato nel 2023 è di 13,84 euro per gli uomini (13,19 nel 2019) e di 12,80 per le donne (12,17 nel 2019). [Fatto; da completare con la prossima esecuzione]

## 3. Vigilanza: ispettori e ispezioni

Fonti:
- *Ispezioni per regione:* Corte dei conti, Sezione centrale di controllo, deliberazione 44/2025/G, *L'attività di vigilanza infortunistica dell'INL* (11 giugno 2025), tabelle 14-35 (elaborazione Cdc su dati INL). Copia consultata: https://www.fpcgil.it/wp-content/uploads/2025/06/delibera_44_2025_ammstato.pdf; l'originale è sul sito della Corte dei conti.
- *Dati nazionali 2025:* INL, Rapporto annuale vigilanza 2025, https://www.ispettorato.gov.it/files/2026/04/Rapporto-annuale-Vigilanza-2025.pdf, e Riepilogo dati vigilanza 2025, https://www.ispettorato.gov.it/files/2026/04/Riepilogo-dati-vigilanza1gennaio-31dicembre-2025.pdf.
- *Dipendenti:* Eurostat `lfst_r_lfe2estat`.
- *Serie:* `02e_vigilanza_regioni`, `02e_vigilanza_nazionale_2025`.

**Il quadro nazionale 2025.** [Fatto]
- *Ispettori:* 4.366 al 31/12/2025 (4.585 un anno prima). Sono 2.969 civili dell'INL, di cui 949 tecnici, 730 dell'INPS, 175 dell'INAIL e 492 Carabinieri.
- *Ispezioni:* 130.579 avviate dall'INL, Carabinieri compresi; 157.381 accessi con INPS e INAIL.
- *Irregolarità:* il 74% delle ispezioni definite trova irregolarità (72% nella vigilanza sul lavoro). Sono irregolari 328.524 lavoratori, di cui 22.503 completamente in nero; 895 sono vittime di caporalato o sfruttamento (art. 603-bis c.p.).
- *Recuperi:* 1,29 miliardi di contributi e premi.

**Ispettori che non ispezionano.** Secondo la Corte dei conti, circa 900 ispettori ordinari lavorano in tutto o in parte in compiti amministrativi, perché negli anni sono stati assunti pochi funzionari amministrativi. L'INL ha detto alla Corte di non poter ricostruire il numero di ispettori per regione prima del 2024. [Fatto]

**Ispezioni ogni 10.000 dipendenti, 2024** [Fatto per le ispezioni; Stima per i tassi]

| Regione | Ispezioni 2024 | Ogni 10.000 dipendenti | Di cui salute e sicurezza | Variazione 2022-2024 |
|---|---|---|---|---|
| Sicilia (solo contingente INL) | 2.256 | 19 | 5 | nuovo dal 2023 |
| Lombardia | 13.133 | 35 | 12 | +106% |
| Valle d'Aosta | 190 | 43 | 9 | +17% |
| Veneto | 8.948 | 50 | 21 | +146% |
| Piemonte | 8.344 | 58 | 20 | +103% |
| Emilia-Romagna | 10.108 | 63 | 20 | +90% |
| Lazio | 12.677 | 66 | 29 | +126% |
| Toscana | 8.530 | 66 | 24 | +77% |
| Friuli-Venezia Giulia | 2.901 | 68 | 25 | +71% |
| Liguria | 3.341 | 70 | 26 | +86% |
| Umbria | 2.648 | 91 | 24 | +50% |
| Marche | 4.526 | 91 | 33 | +62% |
| Abruzzo | 4.758 | 122 | 48 | +66% |
| Puglia | 12.246 | 125 | 50 | +93% |
| Campania | 16.996 | 130 | 49 | +204% |
| Sardegna | 6.476 | 146 | 35 | +111% |
| Calabria | 6.468 | 156 | 51 | +58% |
| Molise | 1.330 | 174 | 83 | +20% |
| Basilicata | 3.334 | 224 | 84 | +39% |

- **Controllo di coerenza.** La somma delle regioni nel 2024 (129.210) coincide con il totale nazionale INL (129.188). La crescita 2022-2024 è in buona parte vera: le ispezioni di vigilanza tecnica salgono da 20.755 nel 2023 a 46.993 nel 2024, con i nuovi ispettori tecnici e il nuovo assetto regionale da luglio 2024. La Corte segnala però che le tabelle regionali dell'INL contengono numeri decimali, e quindi errori di calcolo. [Fatto; Valutazione]
- **Soglia candidata «sotto la mediana».** La mediana delle 18 regioni coperte dall'INL è di 66 ispezioni ogni 10.000 dipendenti. Sotto la mediana ci sono 9 regioni, tutte del Centro-Nord, più il contingente siciliano. La classifica è rovesciata rispetto a una lettura «per territorio»: l'INL concentra i controlli dove il lavoro irregolare è più diffuso. Il lavoro irregolare pesa l'8,3% del valore aggiunto in Calabria e il 2,8% in Lombardia (`fisco_territori.md`). Ne segue che un dipendente lombardo ha un terzo delle probabilità di un dipendente calabrese di vedere un ispettore. [Stima; Valutazione]
- **Sicilia, Trento e Bolzano.** La vigilanza sul lavoro spetta alla Regione Siciliana e alle Province autonome. L'INL opera in Sicilia solo con un contingente di 59-69 ispettori (dal 2023), che nel 2024 ha fatto 19 ispezioni ogni 10.000 dipendenti. L'attività degli ispettorati regionali e provinciali non entra nei rapporti nazionali. [Fatto; Valutazione]
- **Irregolarità per regione.** L'INL non la pubblica. Ci sono solo dati riportati dalla stampa o dai sindacati: Lazio 87,7% nella vigilanza INAIL (CGIL Lazio, maggio 2026), Lombardia 68% (Il Giorno). Sono fonti secondarie, da non usare in una scheda. [Fatto di stampa]

## 4. Infortuni e morti sul lavoro

Fonte: INAIL, open data, tabelle nazionali con cadenza semestrale, tab. B1.2, B2.2 e B4.2 (dati al 30/4/2026, 2025 provvisorio), https://dati.inail.it/opendata_files/downloads/daticoncadenzasemestraleinfortuni/Tabelle_nazionali_cadenza_semestrale.pdf. Occupati: Eurostat `lfst_r_lfe2emp`. Serie `02e_infortuni_regioni`.

- **Il totale nazionale.** Le denunce di infortunio con esito mortale sono 1.474 nel 2021, 1.306 nel 2022, 1.212 nel 2023, 1.239 nel 2024 e 1.198 nel 2025. Comprendono gli infortuni in itinere e quelli stradali. Delle 1.198 del 2025, 564 sono già riconosciute, 574 respinte e 60 ancora in istruttoria. [Fatto]

| Regione | Mortali ogni 100.000 occupati (media 2021-2025) | Denunce ogni 1.000 occupati (2025) | Mortali ogni 1.000 denunce |
|---|---|---|---|
| Basilicata | 9,2 | 19,5 | 4,4 |
| Molise | 8,4 | 16,8 | 4,6 |
| Valle d'Aosta | 7,5 | 25,3 | 2,9 |
| Campania | 7,2 | 12,1 | 5,1 |
| Abruzzo | 7,0 | 23,6 | 2,8 |
| Puglia | 6,8 | 21,6 | 3,1 |
| Bolzano | 6,7 | 60,8 | 1,2 |
| Sicilia | 6,3 | 18,5 | 3,2 |
| Calabria | 6,0 | 16,0 | 3,6 |
| Italia | 5,5 | 25,6 | 2,1 |
| Emilia-Romagna | 5,4 | 37,2 | 1,4 |
| Veneto | 5,3 | 32,8 | 1,6 |
| Lazio | 5,0 | 18,4 | 2,7 |
| Lombardia | 4,5 | 24,4 | 1,8 |

[Fatto INAIL; Stima per i tassi]

- **Soglie candidate.**
  - *Mortalità sopra la media italiana (5,5 ogni 100.000):* 11 regioni su 21. Ci sono tutto il Mezzogiorno, Umbria, Valle d'Aosta e Bolzano. Nelle regioni piccole i numeri sono instabili da un anno all'altro.
  - *Più di 3 mortali ogni 1.000 denunce:* 6 regioni, tutte nel Mezzogiorno (Campania, Molise, Basilicata, Calabria, Sicilia, Puglia).

  [Stima]
- **Gli infortuni non denunciati.** Al Sud le denunce sono 18,5 ogni 1.000 occupati, contro 28,2 nel Centro-Nord. Le morti, però, sono di più. Le morti sul lavoro sono difficili da nascondere, gli infortuni lievi no. Il rapporto molto alto tra morti e denunce in Campania (5,1 per mille, contro l'1,4 dell'Emilia-Romagna) è quindi un indizio forte di infortuni non denunciati, legati al lavoro irregolare. Pesano anche i settori: al Sud ci sono più edilizia e agricoltura e meno manifattura, dove le denunce sono più frequenti. [Valutazione]

## 5. Pendolari e chi se ne va (in breve)

- **Pendolari.** Nel 2025 lavora fuori dalla propria regione il 2,5% degli occupati di 15-64 anni (572.000 persone). La quota è più alta in Molise (9,2%), Umbria (6,7%), Basilicata (5,9%) e Trento (4,7%). In Campania è del 3,3%, in Sicilia del 2,6%, in Calabria del 4,0% (era 3,1% nel 2015). Fonte: Eurostat `lfst_r_lfe2ecomm`, serie `02e_pendolari_regioni`. [Fatto] Il dato conta chi vive ancora nella regione d'origine. Chi si trasferisce non è un pendolare, ma un migrante interno.
- **Migrazioni interne.** Già in `giovani_neet.md`: tra il 2019 e il 2025 il Mezzogiorno ha perso 150.000 giovani laureati, 122.000 dei quali verso il Centro-Nord (ISTAT). [Fatto]
- **Centri per l'impiego.** Il personale per disoccupato e per regione non è misurato qui: rientra nel monitoraggio di 02-C9.

## Che cosa i dati non dicono

- **Ispettori per regione.** L'INL non li pubblica e alla Corte dei conti ha detto di non poterli ricostruire prima del 2024. Non si può quindi calcolare «ispettori ogni 10.000 dipendenti». Si usano le ispezioni ogni 10.000 dipendenti (2024), che misurano l'attività e non la dotazione. Mancano anche:
  - il tasso di irregolarità per regione;
  - i casi di caporalato per regione (solo il dato nazionale: 895 lavoratori nel 2025);
  - la vigilanza degli ispettorati della Sicilia, di Trento e di Bolzano.
- **Gli infortuni sono denunce, non infortuni.** Le denunce comprendono quelle in itinere e quelle poi respinte (metà dei casi mortali 2025). Si contano per regione dove l'infortunio accade, non per regione di residenza. Al denominatore ci sono tutti gli occupati, anche quelli non assicurati INAIL. Il 2025 è provvisorio. Il tasso per settore e per regione insieme non è stato calcolato: per farlo servono i dati per singolo caso (open data semestrali INAIL per regione).
- **I salari MEF non sono salari orari.** Il reddito per contribuente dipende dalle ore e dalle settimane lavorate e comprende i dipendenti pubblici. Il salario orario per provincia (ISTAT RACLI) non è stato scaricato perché il servizio ISTAT non rispondeva. La quota di dipendenti a bassa retribuzione non esiste per regione. Non esiste un indice dei prezzi per provincia: il calcolo reale usa l'inflazione nazionale, e quindi sovrastima la perdita dove i prezzi crescono meno (spesso al Sud) e la sottostima dove crescono di più.
- **Le stime provinciali delle forze di lavoro hanno un errore di 1-3 punti**, di più nelle province piccole. Il dato di Taranto va letto con cautela.
- **Nessun dato dice perché le donne del Sud lavorano poco.** Pesano insieme la domanda di lavoro, i servizi per l'infanzia e gli anziani, le norme sociali e il lavoro irregolare, che la Rilevazione forze di lavoro cattura solo in parte. Non si può dire quanto conti ciascun fattore.

## Azioni candidate

**Vincoli.**
- *Competenze:* la vigilanza sul lavoro è statale (INL), ma in Sicilia e nelle Province autonome spetta alla Regione e alle Province. La tutela e sicurezza del lavoro è materia concorrente (art. 117, c. 3 Cost.).
- *Aiuti di Stato:* gli incentivi territoriali devono rispettare le regole UE (regolamento generale di esenzione e regole sugli aiuti a finalità regionale).
- *Bilancio:* il programma non ha quasi più margini, quindi le azioni sono soprattutto regole, dati e riallocazioni.

| # | Azione | Che cosa cambia | Costo l'anno | Da dove vengono i soldi | Sovrapposizioni |
|---|---|---|---|---|---|
| 1 | **Ispettori che ispezionano, dove serve** | (a) Circa 600 assistenti amministrativi spostati all'INL dai ministeri, liberando parte dei 900 ispettori oggi in ufficio. (b) I 750 ispettori di 02-C1 sono ripartiti con una formula pubblica di rischio: dipendenti, lavoro irregolare, rapporto tra morti e denunce, settori a rischio. (c) Ogni anno l'INL pubblica, per regione e provincia, ispettori, ispezioni, irregolarità e caporalato. (d) Accordo con la Regione Siciliana e le Province autonome per inserire i loro dati nel rapporto nazionale e rafforzare il contingente INL in Sicilia. | 0-25 milioni [Stima] | Con la mobilità il costo è zero. Si usano i profili generici in eccesso di RP01, che riduce il turnover amministrativo nei ministeri; con nuove assunzioni il costo arriva a circa 25 milioni | Completa 02-C1 art. 5; usa RP01; 09 (PA) |
| 2 | **Infortuni che non si nascondono** | (a) Incrocio obbligatorio, attraverso la piattaforma nazionale dati (PDND), tra gli accessi al pronto soccorso e i ricoveri per causa di lavoro e le denunce INAIL. Gli scarti fanno partire controlli INL e ASL. (b) Un indicatore pubblico per provincia: denunce ogni 1.000 occupati e morti ogni 1.000 denunce. (c) Dopo una valutazione, si estende la patente a crediti (oggi nei cantieri) ad agricoltura e logistica in appalto. | 5-15 milioni una tantum per i sistemi, poi 1-3 milioni [Stima] | Bilancio INAIL (avanzi di gestione, fuori dal bilancio dello Stato in senso stretto: da verificare) | 02-C3 (lavori gravosi su dati INAIL); area 06 (dati sanitari) |
| 3 | **Il lavoro delle donne dove manca** | (a) Le 27 province con meno del 50% di donne occupate hanno la priorità nel livello essenziale dei nidi di 02-C2 e nei servizi per gli anziani. (b) Gli incentivi alle assunzioni di donne e nel Mezzogiorno (bonus donne, decontribuzione e bonus Sud, ZES unica) si valutano con RA15. Si tengono solo quelli con effetto, concentrati nelle province sotto soglia. (c) Ogni provincia ha un obiettivo pubblico di occupazione femminile, misurato ogni anno. | 0 di nuova spesa [Stima] | Riallocazione dentro 02-C2 e RA15: cambia l'ordine e la destinazione, non l'importo | 02-C2, RA15, 02-C9, 02-C11 (giovani madri) |
| 4 | **Una mappa pubblica dei salari** | (a) INPS, ISTAT e CNEL pubblicano ogni anno, per provincia e settore, il salario orario e la quota di dipendenti sotto il contratto di riferimento o la soglia di 02-C1. (b) Le anomalie (contratti pirata, part-time fittizi, salari sotto il contratto) diventano liste di controllo per l'INL. Non introduce salari diversi per territorio. | 1-2 milioni [Stima] | Bilanci correnti di INPS e ISTAT | Attua 02-C1 art. 3 e 5 |
| 5 | **Contare chi lavora fino a 64 anni** | Nei 12 territori dove meno della metà dei 55-64enni lavora, la profilazione di 02-C9 dà priorità ai disoccupati di lunga durata sopra i 55 anni e alle donne che rientrano dopo anni di cura. Con 02-C3 le uscite anticipate restano attuariali, quindi non si incentiva l'uscita. | 0 di nuova spesa [Stima] | Dentro 02-C9 | 02-C3, 02-C9 |

**Ordine di grandezza complessivo:** 10-45 milioni l'anno, più 5-15 milioni una tantum. Si paga soprattutto con mobilità del personale e riallocazioni. Nulla entra in `programma/coperture_menu.csv` finché il panel non lo valuta. [Stima]

## Le scelte politiche che i dati non decidono [Valutazione]

1. **Controlli uguali per tutti o dove c'è più rischio.** Oggi un dipendente lombardo ha un terzo delle probabilità di un dipendente calabrese di vedere un ispettore. È efficiente se si guarda all'irregolarità. È iniquo se si guarda alla tutela del singolo lavoratore, per esempio nella logistica in appalto del Nord. Va deciso quanto pesa ciascun criterio nella formula di riparto.
2. **Incentivi territoriali o universali.** Concentrare risorse nelle 27 province dove le donne lavorano meno aumenta l'effetto per euro speso. Crea però differenze di trattamento e rischi di aiuti di Stato, e le prove sull'efficacia della decontribuzione Sud sono discordanti.
3. **Salari uguali in tutta Italia o legati al costo della vita.** Il divario dei redditi da lavoro dipendente (quasi 2 a 1 tra Milano e Vibo Valentia) dipende in gran parte dalle ore lavorate e dalla struttura produttiva. Il potere d'acquisto è sceso di più al Nord. I dati non dicono se servano contratti più differenziati per territorio (le «gabbie salariali») o una contrattazione aziendale più diffusa: è una scelta politica e sindacale.
4. **Autonomia speciale o regole comuni.** In Sicilia e nelle Province autonome la vigilanza è locale. Chiedere dati e standard comuni tocca gli statuti.

## Fonti principali

- Eurostat, `lfst_r_lfe2emprt`, `lfst_r_lfe2estat`, `lfst_r_lfe2emp`, `lfst_r_lfe2ecomm`, `prc_hicp_aind`: https://ec.europa.eu/eurostat/databrowser/
- ISTAT, Rilevazione sulle forze di lavoro, flusso 150_915 (tasso di occupazione per provincia); RACLI, flusso 533_957: https://esploradati.istat.it
- ISTAT, *La struttura delle retribuzioni in Italia, anno 2022* (20 gennaio 2025)
- MEF-DF, open data IRPEF su base comunale 2019 e 2024: https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?opendata=yes
- INL, Rapporto annuale vigilanza 2025: https://www.ispettorato.gov.it/files/2026/04/Rapporto-annuale-Vigilanza-2025.pdf; Riepilogo dati 2025: https://www.ispettorato.gov.it/files/2026/04/Riepilogo-dati-vigilanza1gennaio-31dicembre-2025.pdf; Irregolarità per settore 2025: https://www.ispettorato.gov.it/files/2026/04/Irregolarita-accertate-Anno-2025ItaliaSettori.pdf; Documento di programmazione 2025: https://www.ispettorato.gov.it/files/2025/09/INL-Documento-di-programmazione-vigilanza-2025.pdf
- Corte dei conti, delib. 44/2025/G (copia: https://www.fpcgil.it/wp-content/uploads/2025/06/delibera_44_2025_ammstato.pdf)
- INAIL, open data, tabelle semestrali: https://dati.inail.it/portale/it/tabelle/tabelle-infortuni-sul-lavoro-con-cadenza-semestrale.html
