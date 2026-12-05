# Un'agricoltura più equa: quanto conta dove abiti

*Ricerca del 5 dicembre 2026 per l'area 03 (ambiente, energia, agricoltura). Bozza scritta da un agente AI, non rivista da una persona. Calcoli: `dati/script/03h_agricoltura_territori.py`; dati: `dati/serie/03h_*.csv`, registro `_registro_03h.csv`. Legenda: [Fatto] con fonte; [Stima] calcolo GovernAI con ipotesi dichiarate; [Valutazione] giudizio. Le tabelle tratte da PDF sono lette in automatico (pdfplumber) e controllate sui totali, ma vanno riscontrate sul documento prima di entrare in una scheda. Le righe «fonte secondaria» di `03h_cifre_trascritte` vengono da articoli di stampa che riprendono ISMEA: vanno verificate sul rapporto originale.*

**Fonti lette.**
- *Eurostat:* conti economici dell'agricoltura per regione (`aact_eaa01_r`) e lavoro agricolo (`aact_ali01_r`); conti regionali per provincia (`nama_10r_3gva`, `nama_10r_3empers`); struttura delle aziende 2010-2023 (`ef_m_farmleg`, `ef_m_farmang`, `ef_m_irri`); prezzi e affitti dei terreni (`apri_lprc`, `apri_lrnt`).
- *ISTAT:* 7° Censimento dell'agricoltura 2020 (report del 28/6/2022 e flusso SDMX per zona altimetrica); Focus «Struttura produttiva, pratiche gestionali e forza lavoro delle aziende agricole, anno 2023» (luglio 2026).
- *Commissione europea:* distribuzione dei pagamenti diretti per classe di importo, esercizio 2023 (DG AGRI); pagamenti FEASR 2014-2022 per programma (Cohesion Open Data).
- *ISMEA:* Rapporto sulla gestione del rischio in agricoltura 2023; Rapporto agroalimentare 2024 e 2025.
- *CREA:* RICA, prime stime dei risultati economici 2022.
- *Confronti esteri:* ENESA-Agroseguro (Spagna), ICHN (Francia), proposta di PAC 2028-2034.

**Perimetro.** La nota non ripete ciò che il programma già copre:
- pagamenti per risultati, fondo mutualistico contro siccità e grandine, biometano e consulenza (03-P5);
- prevenzione del dissesto e schema catastrofale per le case (03-P4);
- reti idriche e riuso (03-P3);
- pesticidi e caldo al lavoro (03-P9);
- gasolio agricolo (SAD02, SAD13);
- servizi nelle aree interne (04-P6).

Altri due lavori paralleli dell'area 03 (`03i_*` sui redditi, `03j_*` sui gruppi) trattano la concentrazione dei pagamenti PAC e il reddito agricolo nel tempo. Questa nota misura cinque cose che dipendono dal **luogo**: reddito, aziende, acqua, rischio e uso dei fondi PAC.

## In breve

1. **Il reddito di chi lavora in agricoltura cambia di tre volte e mezzo tra le regioni.**
   - *Le regioni.* Nel 2022-2024 il reddito dei fattori, cioè ciò che resta per lavoro, terra e capitale, è di 14.452 euro per unità di lavoro annua (ULA) in Calabria e di 17.185 in Puglia. È di 53.089 in Veneto e di 52.922 in Lombardia. La media italiana è 29.572 euro, quella UE 25.850.
   - *Le macroaree.* Nel Mezzogiorno il reddito per ULA è di 22.295 euro, nel Centro-Nord di 37.154: il 40% in meno.
   - *Il confronto europeo.* La Calabria è al 45° posto su 216 regioni UE, contando dal basso.

   [Fatto Eurostat; Stima per i rapporti e la media UE]
2. **Al Sud lavora più della metà degli agricoltori, ma arriva solo il 41% dei sussidi.** Il Mezzogiorno ha il 51% delle ULA e il 48% della superficie agricola. Riceve il 41% dei sussidi alla produzione. Per ULA sono 4.683 euro, contro 7.005 nel Centro-Nord. Per ettaro sono 446 euro, contro 584. Eppure al Sud i sussidi pesano di più sul reddito: nel 2023 sono il 51% dei ricavi delle aziende del Sud, contro il 13-15% al Nord. [Fatto Eurostat e ISTAT; Stima]
3. **I pagamenti diretti PAC vanno per un quarto all'1% dei beneficiari.** Nel 2023 i beneficiari in Italia sono 725.595 e ricevono 3,55 miliardi.
   - *I piccoli.* Il 62% riceve meno di 2.000 euro e insieme prende l'11% del totale.
   - *I grandi.* L'1,2% riceve più di 50.000 euro e prende il 24,8%.
   - *I più grandi.* 2.297 beneficiari sopra i 100.000 euro ricevono 432 milioni.

   La concentrazione è più bassa della media UE (30,5% oltre i 50.000 euro), ma le briciole ai piccoli sono di più. [Fatto Commissione europea; Stima]
4. **In dieci anni è sparita un'azienda su tre, al Sud un po' di più.**
   - *Il calo.* Tra il 2010 e il 2020 le aziende sono passate da 1,62 a 1,13 milioni (−30%). Nel Mezzogiorno il calo è del 33%, nel Centro-Nord del 26%; in Campania è del 42%. Dal 1982 la superficie agricola utilizzata (SAU) è scesa del 21% (−3,3 milioni di ettari).
   - *I capi azienda.* Hanno 65 anni o più nel 45% dei casi, contro il 32% nell'UE; in Puglia nel 53%. Quelli sotto i 40 anni sono il 7,9%, contro l'11,8% UE; in Puglia il 4,6%.

   [Fatto ISTAT ed Eurostat; Stima]
5. **Al Sud le aziende di pianura sono minuscole.** Nel 2020 la SAU media di un'azienda di pianura è di 6,7 ettari nel Mezzogiorno e di 17,6 nel Centro-Nord. In montagna ci sono 196.000 aziende e il 21% della SAU. Il 38% di queste aziende ha meno di 2 ettari. [Fatto ISTAT, censimento 2020; Stima]
6. **L'acqua irrigua arretra proprio dove serve di più.**
   - *La superficie irrigata.* Tra il 2010 e il 2023 la SAU irrigata è scesa del 23% al Sud (da 472.000 a 362.000 ettari) e del 18% nelle Isole. Al Nord-est è salita.
   - *La quota irrigata.* In Lombardia è irrigato il 58% della SAU, in Sicilia l'8%, in Campania il 9%.
   - *Chi si arrangia da solo.* Al Centro e al Sud gran parte dell'acqua viene da pozzi e prese aziendali (autoapprovvigionamento), non da reti consortili.

   [Fatto ISTAT ed Eurostat]
7. **Le assicurazioni agevolate proteggono il Nord e quasi non arrivano al Sud.** Nel 2022 il Nord aveva il 78,5% dei valori assicurati delle colture e il Mezzogiorno il 12,3%. Eppure il Mezzogiorno produce circa il 44% della produzione vegetale. In Sicilia, Campania e Calabria è assicurato circa il 2% della produzione, in Trentino-Alto Adige il 77% e in Veneto il 43%. Il contributo pubblico ai premi (fino al 70%) segue i valori assicurati, quindi va per circa tre quarti al Nord. [Fatto ISMEA; Stima]
8. **Lo sviluppo rurale si spende lentamente.** A fine 2022 l'Italia aveva ricevuto il 64% dei fondi FEASR 2014-2022. Era quinta più lenta su 26 Stati, contro il 76% della Francia e il 78% dell'Austria. Le regioni più lente erano Marche (52%), Liguria, Basilicata, Abruzzo e Puglia (57%); la più veloce Bolzano (82%). Tra le regioni del Sud la spesa per la gestione del rischio andava dall'89% in Puglia e Campania all'8% in Abruzzo. [Fatto Commissione europea e ISMEA]

## 1. Reddito agricolo per regione

Fonti: Eurostat `aact_eaa01_r`, `aact_ali01_r`, `ef_m_farmleg`; https://ec.europa.eu/eurostat/databrowser/view/aact_eaa01_r/default/table. Serie `03h_reddito_agricolo_regioni`, `03h_reddito_agricolo_macroaree`. Medie 2022-2024 a prezzi correnti.

**Reddito e sussidi per regione, media 2022-2024** [Fatto Eurostat; Stima per i rapporti]

| Regione | Valore aggiunto per ULA (€) | Reddito dei fattori per ULA (€) | Valore aggiunto per ettaro (€) | Sussidi per ettaro (€) | Sussidi per ULA (€) | Sussidi su reddito (%) |
|---|---|---|---|---|---|---|
| Calabria | 17.161 | 14.452 | 2.992 | 557 | 3.192 | 22 |
| Puglia | 20.319 | 17.185 | 2.111 | 387 | 3.725 | 22 |
| Marche | 21.140 | 17.293 | 1.096 | 247 | 4.770 | 28 |
| Sardegna | 22.628 | 18.900 | 863 | 161 | 4.215 | 22 |
| Basilicata | 23.193 | 18.810 | 1.345 | 303 | 5.223 | 28 |
| Sicilia | 31.988 | 27.246 | 3.229 | 556 | 5.508 | 20 |
| Campania | 36.176 | 30.808 | 5.762 | 977 | 6.133 | 20 |
| Emilia-Romagna | 45.500 | 38.553 | 3.259 | 576 | 8.040 | 21 |
| Lombardia | 62.236 | 52.922 | 4.327 | 731 | 10.522 | 20 |
| Veneto | 59.913 | 53.089 | 5.956 | 777 | 7.812 | 15 |
| **Italia** | 34.612 | 29.572 | 3.080 | 518 | 5.820 | 20 |
| **UE27** (209 regioni) | 28.633 | 25.850 | 1.458 | 391 | 7.683 | 30 |
| Mezzogiorno | 26.314 | 22.295 | 2.504 | 446 | 4.683 | 21 |
| Centro-Nord | 43.258 | 37.154 | 3.605 | 584 | 7.005 | 19 |

Note di metodo:
- I *sussidi* sono gli «altri sussidi alla produzione», cioè pagamenti disaccoppiati, agroambiente e indennità compensative, più i sussidi sui prodotti (aiuti accoppiati). Approssimano bene la PAC, ma non distinguono il primo dal secondo pilastro.
- La SAU è quella del censimento 2020 attribuita alla sede dell'azienda. A Bolzano e Trento i pascoli comuni sono attribuiti in modo diverso, quindi i valori per ettaro di queste due province vanno presi con cautela.

**Cosa dicono i numeri.**
- **L'Italia nel suo insieme sta sopra la media UE.** Il reddito per ULA è il 14% più alto. Il valore aggiunto per ettaro è più del doppio, per le colture di pregio. I sussidi pesano meno sul reddito: 20% contro 30%. [Stima]
- **Ma una regione italiana su tre sta sotto la media UE.** Sotto i 25.850 euro per ULA ci sono Calabria, Puglia, Marche, Valle d'Aosta, Basilicata, Sardegna, Umbria, Molise e Lazio. [Stima]
- **Al Sud c'è molto lavoro per poco valore.** Il Mezzogiorno ha 547.000 ULA contro 525.000 nel Centro-Nord, ma produce il 39% del valore aggiunto agricolo. [Stima]
- **La PAC per ettaro premia la terra, non il lavoro.** Per ettaro il divario dei sussidi tra Sud e Centro-Nord è del 24%. Per ULA è del 33%. [Stima] *Lettura:* un sostegno legato agli ettari dà di più dove ci sono più ettari per lavoratore e titoli storici più alti, cioè nella pianura del Nord. La convergenza interna dei titoli in corso fino al 2026 riduce il divario, ma non lo chiude. [Valutazione]

**Le aziende vivono di sussidi più al Sud che al Nord.** Questo dato viene dall'indagine ISTAT SPA 2023, prospetto 9. [Fatto]
- *Quota dei ricavi che viene da sussidi e aiuti pubblici:* Sud 51,1%, Isole 37,9%, Centro 37,8%, Nord-ovest 15,2%, Nord-est 13,3%.
- *Aziende senza ricavi:* sono il 23% al Sud, contro il 9,8% nel Nord-est.

*Lettura:* al Sud molte aziende sono di fatto proprietà fondiarie o attività part-time. Il pagamento PAC è il loro principale ricavo. [Valutazione]

**Ricavi aziendali (RICA).** Nel 2020 un'azienda del campione RICA aveva in media circa 142.000 euro di ricavi nel Nord-ovest e 124.000 nel Nord-est. Al Centro ne aveva circa 80.000, al Sud e nelle Isole poco più di 50.000. Nel 2022 il divario è cresciuto: al Nord oltre 200.000 euro, al Sud poco più di 60.000. [Fatto CREA, RICA, factsheet 2022, p. 25]

## 2. Province: valore aggiunto per occupato

Fonte: Eurostat `nama_10r_3gva`, `nama_10r_3empers` (agricoltura, silvicoltura e pesca, occupati in teste); https://ec.europa.eu/eurostat/databrowser/view/nama_10r_3gva/default/table. Serie `03h_va_agricolo_province`. Medie 2022-2024.

- **Media italiana:** 41.212 euro di valore aggiunto per occupato. Per macroarea: Mezzogiorno 32.143, Centro 40.352, Nord 56.192. [Stima su Eurostat]
- **In fondo**, tra le province con almeno 5.000 occupati: Cosenza 17.671 euro (43% della media), Bari 17.890, Lecce 18.250, Barletta-Andria-Trani 21.117, Brindisi 21.848, Reggio Calabria 22.658, Taranto 22.766, Ragusa 23.660 e Catanzaro 23.949. [Fatto; Stima]
- **In cima:** Pistoia 126.614 (vivai), Cremona 107.608, Brescia 81.361, Bergamo 77.015, Mantova 76.495 e Parma 76.328. [Fatto]
- **Sotto il 60% della media** ci sono 10 province, 9 nel Mezzogiorno, con 183.000 occupati agricoli. Sotto il 75% ce ne sono 17, 12 nel Mezzogiorno, con 244.000 occupati, cioè il 26% degli occupati agricoli italiani. [Stima]
- **Gli occupati agricoli** sono scesi dell'8% nel Mezzogiorno dal 2015-2017. Sono saliti del 14% al Nord e del 6% al Centro. Cosenza ha perso il 21%, Catanzaro il 22%, Lecce il 18%. [Stima] *Lettura:* al Nord crescono soprattutto i dipendenti, spesso stranieri: sono il 24,5% degli occupati nel Nord-est, contro il 9,7% al Sud (ISTAT SPA 2023). Al Sud escono i coltivatori anziani e non entrano i giovani. [Valutazione]

## 3. Aziende: dimensioni, cessazioni, età

Fonti:
- *ISTAT:* 7° Censimento, primi risultati, https://www.istat.it/it/files/2022/06/REPORT-CENSIAGRI_2021-def.pdf.
- *Eurostat:* `ef_m_farmleg`, `ef_m_farmang`.
- *Serie:* `03h_aziende_regioni`, `03h_cifre_trascritte`.

**Il lungo periodo.** I dati sono quelli del censimento ISTAT, prospetto 1. [Fatto]

| Anno | Aziende | SAU (migliaia di ettari) | SAT (migliaia di ettari) | SAU media per azienda (ettari) |
|---|---|---|---|---|
| 1982 | 3.133.118 | 15.833 | 22.398 | 5,1 |
| 2010 | 1.620.884 | 12.856 | 17.081 | 7,9 |
| 2020 | 1.133.023 | 12.535 | 16.474 | 11,1 |

- *Dal 1982:* le aziende sono scese del 64%, la SAU del 21% (−3,3 milioni di ettari), la superficie agricola totale (SAT) del 26% (−5,9 milioni di ettari).
- *Dal 2010:* le aziende sono scese del 30%, la SAU del 2,5%.

*Lettura:* le aziende chiudono molto più in fretta di quanto si perda terra. La terra delle aziende che chiudono passa in buona parte a quelle che restano. Gli ettari persi dal 1982 sono in parte bosco cresciuto su terreni abbandonati (soprattutto in montagna e collina) e in parte suolo cementificato (vedi `benchmark/ambiente_territori.md`, par. 6). [Valutazione]

**Per regione, 2010-2020 (censimenti)** [Fatto Eurostat; Stima per le variazioni]

| Regione | Aziende, variazione % | SAU, variazione % | SAU media 2020 (ha) | Aziende sotto 5 ha (%) | Capi azienda 65+ nel 2023 (%) | Capi azienda sotto 40 nel 2023 (%) |
|---|---|---|---|---|---|---|
| Campania | −42,2 | −10,8 | 6,2 | 70,6 | 40,3 | 8,4 |
| Sicilia | −35,2 | −4,1 | 9,3 | 64,0 | 47,5 | 7,1 |
| Basilicata | −34,7 | −15,6 | 13,0 | 54,5 | 40,5 | 10,2 |
| Abruzzo | −33,6 | −23,7 | 7,8 | 67,4 | 49,7 | 5,8 |
| Calabria | −30,8 | −6,9 | 5,4 | 79,7 | 45,1 | 8,2 |
| Puglia | −29,6 | −0,4 | 6,7 | 75,5 | 53,1 | 4,6 |
| Veneto | −30,6 | −0,5 | 9,7 | 63,4 | 43,9 | 8,0 |
| Lombardia | −13,9 | −1,4 | 20,8 | 45,5 | 38,7 | 9,8 |
| Bolzano | −3,6 | (−36,9)* | 7,8 | 56,3 | 23,0 | 9,9 |
| **Italia** | −30,3 | −6,3 | 10,7 | 63,1 | 45,1 | 7,9 |
| **UE27** | −24,8 | −2,5 | 17,1 | 62,4 | 32,4 | 11,8 |
| Francia | −23,8 | −1,7 | 69,6 | 18,5 | 11,4 | 20,7 |
| Spagna | −7,6 | +0,7 | 26,1 | 50,7 | 39,4 | 8,0 |

\* A Bolzano e Trento il calo della SAU dipende soprattutto da come sono contati i pascoli comuni, non da abbandono.

Note di lettura:
- I valori del 2023 vengono dall'indagine campionaria e riguardano solo le aziende sopra la soglia statistica.
- La SAU di Eurostat per il 2020 (12,04 milioni di ettari) è più bassa di quella ISTAT (12,54), perché attribuisce la superficie alla sede dell'azienda.

Che cosa ne esce:
- **Abruzzo e Basilicata perdono terra coltivata, non solo aziende.** L'Abruzzo ha perso il 24% della SAU in dieci anni, la Basilicata il 16%, l'Umbria e la Toscana l'11-15%. Sono regioni di collina e montagna interna. È il segnale più netto di **abbandono**. [Stima; Valutazione]
- **L'Italia ha gli agricoltori più anziani d'Europa occidentale.** Ha 45 capi azienda su 100 con 65 anni o più, contro 32 nell'UE e 11 in Francia. In Puglia, Umbria, Marche e Toscana sono la metà o di più. [Fatto]
- **Al Sud l'innovazione è rara.** Tra il 2018 e il 2020 ha fatto almeno un investimento innovativo il 5,4% delle aziende del Sud e il 22,6% di quelle del Nord-est; in Puglia il 4,7% (censimento 2020). Nel 2023 usa macchinari il 60% delle aziende delle Isole, contro l'88% nel Nord-est (SPA 2023). [Fatto ISTAT]

## 4. Montagna, collina, pianura

Fonte: ISTAT, censimento 2020, flusso SDMX `DF_DCAT_CENSAGRIC2020_SAU_AZONE_ALL`, https://esploradati.istat.it. Serie `03h_zone_altimetriche_regioni`, `03h_zone_altimetriche_sintesi`.

**Aziende e superficie per zona, 2020** [Fatto ISTAT; Stima]

| | Aziende | SAU (ha) | SAU media (ha) | Aziende sotto 2 ha (%) |
|---|---|---|---|---|
| Montagna, Italia | 196.459 | 2.609.688 | 13,3 | 37,8 |
| Collina, Italia | 567.441 | 5.508.963 | 9,7 | 40,3 |
| Pianura, Italia | 369.106 | 4.313.156 | 11,7 | 40,0 |
| Pianura, Centro-Nord | 169.584 | 2.981.486 | 17,6 | |
| Pianura, Mezzogiorno | 199.522 | 1.331.672 | 6,7 | |
| Collina, Mezzogiorno | 360.558 | 3.276.838 | 9,1 | |
| Montagna, Mezzogiorno | 102.077 | 1.385.085 | 13,6 | |

- **Metà dei terreni di montagna sta al Sud.** Il Mezzogiorno ha 102.000 aziende di montagna con 1,39 milioni di ettari, più del Centro-Nord (94.000 aziende, 1,22 milioni di ettari). Valle d'Aosta, Trento e Bolzano sono tutte montagna. Abruzzo (53%), Liguria (53%), Molise (42%) e Campania (40%) hanno la quota più alta di SAU in montagna dopo le Alpi. [Fatto; Stima]
- **Il divario vero è in pianura.** Nella pianura del Sud un'azienda ha in media 6,7 ettari, in quella del Centro-Nord 17,6. Tra le aziende di pianura sono sotto i 2 ettari il 58% in Puglia e il 55% in Calabria, ma solo il 17% in Lombardia e in Emilia-Romagna. [Fatto; Stima] *Lettura:* al Sud la terra fertile e irrigabile è divisa in particelle troppo piccole per reggere un'impresa. Lo strumento non è un sussidio in più, ma l'aggregazione: cooperative, affitti lunghi, ricomposizione fondiaria. [Valutazione]
- **I prezzi della terra non premiano il Sud.** Nel 2020 un ettaro di seminativo costava 58.678 euro in Veneto e 47.996 in Lombardia, contro 15.264 in Molise e 15.979 in Sardegna. La media italiana era 35.447 euro. Gli affitti vanno da 1.714 euro per ettaro in Friuli-Venezia Giulia a 216 in Sardegna (Eurostat `apri_lprc`, `apri_lrnt`; Italia solo fino al 2020). [Fatto]

## 5. Acqua e siccità

Fonti:
- *ISTAT:* Focus SPA 2023, prospetti 7 e 8, https://www.istat.it/wp-content/uploads/2026/07/Focus-Struttura-produttiva-pratiche-gestionali-e-forza-lavoro-delle-aziende-agricole_Anno-2023.pdf.
- *Eurostat:* `ef_m_irri`.
- *Serie:* `03h_irrigazione_regioni`, `03h_cifre_trascritte`.

**SAU irrigabile e irrigata per macroarea, 2010 e 2023** [Fatto ISTAT]

| Area | Irrigabile 2023 (ha) | Irrigabile 2010 (ha) | Irrigata su irrigabile 2023 | Irrigata su irrigabile 2010 |
|---|---|---|---|---|
| Nord-ovest | 1.061.841 | 1.160.257 | 79,3% | 83,5% |
| Nord-est | 1.306.726 | 1.151.642 | 52,9% | 54,1% |
| Centro | 306.589 | 328.177 | 40,7% | 44,2% |
| Sud | 596.796 | 749.024 | 60,6% | 63,0% |
| Isole | 303.262 | 360.413 | 57,0% | 58,3% |
| Italia | 3.575.214 | 3.749.514 | 61,3% | 64,5% |

- **Il Sud perde superficie irrigabile.** Ha perso il 20% della SAU irrigabile (−152.000 ettari), le Isole il 16%. Il Nord-est ne ha guadagnati 155.000 (+13%). [Stima su ISTAT]
- **Per regione** (Eurostat, aziende sopra soglia) l'irrigato scende tra il 2010 e il 2023:
  - in Campania da 84.000 a 39.000 ettari;
  - in Sicilia da 146.000 a 110.000;
  - in Calabria da 75.000 a 53.000;
  - in Puglia da 238.000 a 211.000.

  Sale in Veneto (+50.000) e in Friuli-Venezia Giulia (+20.000). [Fatto Eurostat; i confronti tra censimento e indagine vanno presi con cautela]
- **Al Centro e al Sud ci si arrangia da soli.** L'autoapprovvigionamento (pozzi, prese aziendali) copre il 36,4% delle superfici irrigate in Italia e il 69,1% al Centro, contro il 28,9% nel Nord-ovest. [Fatto ISTAT] *Lettura:* dove manca la rete consortile, ogni azienda scava il suo pozzo, spesso senza misuratore. La siccità del 2022-2024 in Sicilia, Puglia e Basilicata ha colpito proprio queste aree. [Valutazione; mancano dati ufficiali sui danni per regione]

**Confronto UE.** L'Italia irriga il 18,7% della SAU. La media UE è 6,6%, la Spagna 11,7%, la Francia 5,6%, la Grecia 29,1% (Eurostat 2023). [Fatto]

## 6. Rischio climatico e assicurazioni

Fonte: ISMEA, *Rapporto sulla gestione del rischio in agricoltura 2023* (dati 2022), tabelle 1.1-1.6 e 3.8-3.12, https://www.efanews.eu/resources/originals/c814b99a34d32d48a6836726ec663085.pdf (copia pubblica; l'originale è sul sito ISMEA). Serie `03h_assicurazioni_regioni`.

**Valori assicurati delle colture con polizza agevolata, 2022** [Fatto ISMEA; Stima per le macroaree]

| Regione | Valore assicurato (milioni di €) | Quota % | Assicurato su produzione 2021 | Superficie assicurata su SAU |
|---|---|---|---|---|
| Veneto | 1.476 | 20,7 | 42,7% | 24,4% |
| Emilia-Romagna | 1.231 | 17,2 | 35,7% | 23,8% |
| Lombardia | 1.042 | 14,6 | 40,3% | 29,9% |
| Trentino-Alto Adige | 740 | 10,4 | 76,9% | 9,1% |
| Puglia | 494 | 6,9 | 11,5% | 4,3% |
| Sicilia | 83 | 1,2 | 2,3% | 0,8% |
| Campania | 58 | 0,8 | 2,2% | 1,4% |
| Calabria | 36 | 0,5 | 2,2% | 1,1% |
| Sardegna | 59 | 0,8 | 7,7% | 0,4% |
| **Italia** | 7.139 | 100 | 21,0% | 9,9% |
| Nord | 5.605 | 78,5 | circa 41% | |
| Centro | 656 | 9,2 | circa 13% | |
| Mezzogiorno | 878 | 12,3 | circa 6% | |

- **Il divario non si chiude.** La copertura del Sud è cresciuta: la Puglia è passata dal 3,8% del 2017 all'11,5% del 2021. Ma in Sicilia, Campania e Calabria resta intorno al 2%. [Fatto]
- **Il contributo pubblico va dove si assicura.** I premi delle polizze agevolate sono finanziati fino al 70% dal pubblico (FEASR più quota nazionale). Nel PSRN 2014-2022 la misura 17.1 aveva 2,16 miliardi programmati, circa 240 milioni l'anno. Se il contributo segue i valori assicurati, circa il 78% va al Nord e il 12% al Mezzogiorno. [Fatto ISMEA; Stima]
- **I PSR regionali avevano 348 milioni per la gestione del rischio** (focus area 3b), il 47% al Sud. A fine 2022 ne avevano speso il 43%: l'89% in Puglia e Campania, il 28% in Sicilia, l'8% in Abruzzo e il 3% nelle Marche. [Fatto ISMEA]
- **Il 2024.** I valori assicurati superano i 9,6 miliardi e il 77% è ancora al Nord. Dal 2025 la nuova polizza «smart» indennizza fino al 90% del danno al Centro-Sud e all'80% al Nord. [Fatto ISMEA, ripreso dalla stampa: fonte secondaria]
- **AgriCat.** Dal 2023 è attivo il Fondo mutualistico nazionale contro le avversità catastrofali (L. 234/2021, art. 1 c. 515). Copre tutte le aziende che ricevono pagamenti diretti, con una trattenuta sui pagamenti stessi. **Non abbiamo trovato dati pubblici per regione sugli indennizzi.** [Fatto; dato mancante]

*Lettura:* al Sud l'agricoltore non si assicura per quattro ragioni. Le colture sono considerate meno a rischio grandine. Le aziende sono piccole. I consorzi di difesa sono deboli. E c'è l'attesa di aiuti dopo il disastro (Fondo di solidarietà nazionale). La spesa pubblica per il rischio finisce così a chi ne ha meno bisogno relativo. [Valutazione]

## 7. PAC: pagamenti diretti e sviluppo rurale

**Pagamenti diretti per classe di importo, esercizio 2023** (Commissione europea, DG AGRI, https://agriculture.ec.europa.eu/document/download/dbffd2f0-a4e0-4ce4-adc0-82c037b01b1c_en?filename=direct-aid-indicative-figures-2023_en.pdf; serie `03h_pagamenti_diretti_classi`, `_sintesi`) [Fatto; Stima]

| | Italia | UE27 | Spagna | Francia | Germania |
|---|---|---|---|---|---|
| Beneficiari | 725.595 | 5.832.229 | 617.368 | 306.914 | 301.118 |
| Totale (milioni di €) | 3.554 | 38.149 | 5.074 | 6.903 | 4.552 |
| Media per beneficiario (€) | 4.898 | 6.541 | 8.218 | 22.490 | 15.118 |
| Beneficiari sotto 2.000 € (%) | 61,7 | 57,6 | 46,2 | 16,5 | 26,8 |
| … e la loro quota dell'importo (%) | 10,7 | 6,9 | 5,3 | 0,7 | 1,8 |
| Beneficiari oltre 50.000 € (%) | 1,23 | 1,94 | 2,48 | 10,08 | 4,87 |
| … e la loro quota dell'importo (%) | 24,8 | 30,5 | 28,3 | 33,1 | 40,3 |
| Beneficiari oltre 100.000 € | 2.297 | 29.332 | 3.669 | 2.871 | 5.275 |
| … e il loro importo (milioni di €) | 432 | 6.054 | 655 | 464 | 1.202 |

- In Italia 55 beneficiari hanno ricevuto più di 500.000 euro, per 74 milioni in tutto. [Fatto]
- *Lettura:* rispetto agli altri grandi paesi, la PAC italiana è meno concentrata in alto. Il problema è in basso: 448.000 beneficiari ricevono meno di 2.000 euro. Per loro il pagamento è un'integrazione di reddito che non cambia le scelte aziendali, ma pesa sui costi amministrativi. [Valutazione]
- *Cosa prevede già il PSP 2023-2027:* destina al sostegno redistributivo il 10% dei pagamenti diretti, circa 352 milioni l'anno, pagati sui primi 14 ettari delle aziende fino a 50 ettari (circa 82 euro per ettaro). Prevede anche il capping a 100.000 euro dopo la deduzione dei costi del lavoro. [Fatto, PSRhub Sicilia e Edagricole: riscontrare sul testo del PSP]
- *La proposta UE per il 2028-2034* (luglio 2025): un fondo unico con piani nazionali e regionali, almeno 300 miliardi riservati al sostegno al reddito, pagamenti per ettaro decrescenti e un tetto di 100.000 euro per beneficiario. [Fatto, Commissione europea e stampa specializzata; scala di riduzione da verificare sul testo]

**Sviluppo rurale 2014-2022: velocità di spesa.** Fonte: Commissione europea, Cohesion Open Data, https://cohesiondata.ec.europa.eu/resource/gayr-92qh.json. Serie `03h_psr_pagamenti_regioni`, `03h_psr_pagamenti_ue`. Sono pagamenti UE cumulati in % della dotazione del programma, esclusa la quota Next Generation EU.

| Programma | 2019 | 2020 | 2022 | 2024 |
|---|---|---|---|---|
| Bolzano | 65,2 | 78,1 | 82,2 | 95,7 |
| Veneto | 55,9 | 67,0 | 72,0 | 89,9 |
| Emilia-Romagna | 45,2 | 62,0 | 71,0 | 86,0 |
| Sardegna | 45,3 | 62,8 | 68,6 | 85,1 |
| Calabria | 48,5 | 61,2 | 68,4 | 80,4 |
| Campania | 34,7 | 50,2 | 64,9 | 83,5 |
| Sicilia | 34,1 | 47,8 | 60,8 | 81,6 |
| Puglia | 25,4 | 38,3 | 57,4 | 78,3 |
| Abruzzo | 25,4 | 40,8 | 56,7 | 78,7 |
| Basilicata | 30,4 | 47,4 | 56,5 | 78,0 |
| Liguria | 28,7 | 45,1 | 54,9 | 74,2 |
| Marche | 25,3 | 37,5 | 52,0 | 79,6 |
| **Italia (tutti i programmi)** | 38,5 | 53,2 | 64,4 | 83,9 |
| Francia | 56,2 | 72,4 | 76,1 | 92,1 |
| Spagna | 41,6 | 56,4 | 66,3 | 86,0 |
| Austria | 61,5 | 76,1 | 78,3 | 95,2 |

- **L'Italia è lenta sia in assoluto sia rispetto all'Europa.** Nel 2022 era quinta più lenta su 26 Stati; peggio solo Malta, Danimarca, Slovacchia e Bulgaria. [Stima]
- **La lentezza non è solo del Sud.** Calabria e Sardegna hanno speso più in fretta di Liguria, Marche e Toscana. Puglia, Abruzzo e Basilicata sono però tra le più lente. [Fatto; Valutazione]
- **Alla fine si è speso quasi tutto.** A fine periodo (2025-2026) quasi tutti i programmi superano il 94-95%, il tetto prima della chiusura. Nessuna regione ha perso fondi in modo rilevante. Ma un euro speso con 3-4 anni di ritardo arriva quando il bisogno è cambiato. [Valutazione]

**Il valore che arriva al campo.** Secondo ISMEA, su 100 euro di spesa per prodotti agricoli freschi l'agricoltore trattiene meno di 20 euro di valore aggiunto e circa 7 euro di utile. Per i prodotti trasformati l'utile scende a circa 1,5 euro. [Fatto ISMEA, Rapporto agroalimentare 2024, ripreso da Il Sole 24 Ore il 21/11/2024: fonte secondaria] Il dato non è disponibile per area geografica. Al Sud, però, le aziende piccole vendono più spesso a intermediari senza organizzazione di produttori. È quindi probabile che la loro quota sia più bassa. [Valutazione; dato mancante]

## Cosa funziona altrove

- **Spagna, assicurazione agraria combinata (ENESA-Agroseguro).** Pool unico di assicuratori, contributo pubblico statale più regionale, tariffe differenziate per rischio e zona.
  - *I numeri 2024:* 374.336 polizze, 18,2 miliardi di capitale assicurato, 6 milioni di ettari. Il contributo è di 367 milioni dallo Stato e 140 dalle comunità autonome. Il costo totale è 1,02 miliardi.
  - *Il confronto con l'Italia:* a parità circa di produzione, la Spagna assicura quasi il doppio, e l'assicurazione è diffusa anche in Andalusia ed Estremadura.
  - *Fonte:* memoria ENESA 2024, https://servicio.mapa.gob.es/ca/enesa/memoria_enesa_2024_definitiva_enlinea_tcm34-709781.pdf. [Fatto; Valutazione per il confronto]
- **Francia, indennità per svantaggi naturali (ICHN).** È un pagamento annuo per ettaro alle aziende attive in montagna e zone svantaggiate. Va da circa 85 euro per ettaro nelle zone semplici a 385 in alta montagna, con un tetto di ettari e una maggiorazione per gli allevatori. Vale circa 1,1 miliardi l'anno per circa 86.000-90.000 beneficiari. È considerata la principale ragione per cui l'allevamento di montagna francese ha retto. [Fatto, Ministero dell'agricoltura francese e Accademia d'agricoltura; cifre 2019-2024 da riscontrare]
- **Spagna, legge sulla filiera** (Ley 12/2013, riformata con Ley 16/2021). Contratti scritti obbligatori, con un prezzo che deve coprire il costo effettivo di produzione. Divieto di «distruzione di valore» lungo la filiera e registro digitale dei contratti. **Francia, leggi EGalim 1-2-3:** costi di produzione come base dei prezzi nei contratti. In Italia esiste il D.Lgs. 198/2021 sulle pratiche sleali, con i costi medi di produzione ISMEA come riferimento. Ma l'applicazione e i controlli sono deboli. [Fatto; Valutazione]
- **Austria e Alto Adige, montagna.** Ci sono pagamenti per i masi di montagna graduati per pendenza e altitudine e premi per l'alpeggio. Bolzano ha la spesa FEASR più rapida d'Italia (82% nel 2022) e il calo di aziende più basso (−3,6% in dieci anni). [Fatto; Valutazione: il nesso causale non è dimostrato]
- **Paesi Bassi e Francia, ricomposizione fondiaria e banche della terra.** Le SAFER francesi hanno diritto di prelazione sulle vendite di terreni agricoli e li riassegnano a giovani e a chi deve ingrandirsi. In Italia esiste la Banca nazionale delle terre agricole ISMEA (L. 154/2016), ma i volumi sono piccoli. [Fatto; Valutazione]

## Azioni candidate

I costi sono a regime, in miliardi di euro l'anno. «PAC» vuol dire fondi UE già assegnati all'Italia: riprogrammarli non pesa sul bilancio dello Stato, ma richiede l'approvazione della Commissione.

**A1. Assicurarsi conviene anche al Sud: polizze collettive e adesione semplificata nel Mezzogiorno.**
- *Che cosa:*
  - polizze collettive di area (per consorzio di difesa, organizzazione di produttori o Regione) e polizze parametriche su indici di siccità e caldo, con il contributo pubblico massimo (70%);
  - un sostegno all'avvio dei consorzi di difesa nelle regioni dove mancano;
  - un obiettivo: portare la quota assicurata della produzione vegetale del Mezzogiorno dal 6% al 15% in 5 anni;
  - un aiuto ex post del Fondo di solidarietà nazionale che si riduce per chi poteva assicurarsi e non l'ha fatto.
- *Costo:* 0,06-0,08 mld. [Stima: 1,4 miliardi di valori in più da assicurare, premi al 6-8%, contributo al 70%]
- *Chi paga:* FEASR e cofinanziamento nazionale (intervento SRF01 del PSP), più una quota nazionale.
- *Copertura:* riprogrammazione del PSP; quota di SAD02 (gasolio agricolo), già vincolata in parte a 03-P5.
- *Strumento:* decreto MASAF sul Piano di gestione dei rischi (PGRA) annuale; modifica del PSP; D.Lgs. 102/2004.
- *UE:* compatibile (Reg. 2021/2115, art. 76, contributo massimo 70%; aiuti di Stato: Reg. 2022/2472).
- *Costituzione:* agricoltura di competenza regionale (art. 117 c. 4). Lo Stato agisce per la parte PAC nazionale e per la «tutela della concorrenza». Serve intesa in Conferenza Stato-Regioni.
- *Sovrapposizioni:* 03-P5, art. 3 (fondo mutualistico) e 03-P4 (catastrofale). A1 ne è la parte territoriale.

**A2. PAC più giusta tra piccoli e grandi, a bilancio invariato.**
- *Che cosa:*
  - alla prima modifica del PSP, alzare il sostegno redistributivo dal 10% al 15% dei pagamenti diretti e concentrarlo sui primi ettari delle aziende attive;
  - riduzione progressiva dei pagamenti di base sopra i 60.000 euro e tetto a 100.000 euro senza dedurre i costi del lavoro;
  - nel negoziato 2028-2034, sostenere tetto e degressività e chiedere che il pagamento a forfait per i piccoli (fino a 3.000 euro) vada solo a chi ha ricavi agricoli.
- *Costo per lo Stato:* 0. [Stima: si spostano fino a circa 0,2 mld l'anno, cioè la parte dei pagamenti oltre i 100.000 euro (432 milioni a 2.297 beneficiari, meno 230 di quota sotto tetto), più la riduzione tra 60.000 e 100.000 euro]
- *Chi paga:* i circa 9.000 beneficiari sopra i 50.000 euro, l'1,2% del totale.
- *Strumento:* modifica del PSP (Reg. 2021/2115, art. 17 e 119); DM MASAF.
- *UE:* compatibile (l'art. 17 lascia agli Stati la scelta di dedurre i salari); da negoziare con la Commissione.
- *Costituzione:* art. 44 (aiuto alla piccola e media proprietà).
- *Sovrapposizioni:* `03i_pac_*` (lavoro parallelo sulla concentrazione), 03-P5.
- *Rischio:* i grandi possono frazionare le aziende. Serve la clausola anti-elusione dell'art. 17.

**A3. Restare in montagna e in collina interna: indennità rafforzata e legata all'attività.**
- *Che cosa:*
  - alzare l'indennità compensativa per le zone con vincoli naturali (intervento SRB01) per le aziende attive nei comuni montani e nelle aree interne, con importi graduati per pendenza e altitudine come in Francia e Austria;
  - una maggiorazione per chi pascola e mantiene prati e terrazzamenti;
  - un tetto per azienda.
- *Costo:* 0,15-0,25 mld. [Stima: +60-100 euro per ettaro su circa 2,5 milioni di ettari di montagna e collina interna attivamente coltivati; l'importo attuale di SRB01 per regione non è stato trovato]
- *Chi paga:* FEASR e cofinanziamento nazionale e regionale.
- *Copertura:* riallocazione nel PSP dagli interventi a basso uso; quota del gettito SAD02 come cofinanziamento nazionale.
- *Strumento:* modifica del PSP e dei Complementi regionali per lo sviluppo rurale (CSR).
- *UE:* compatibile (Reg. 2021/2115, art. 71).
- *Costituzione:* art. 44 c. 2 («la legge dispone provvedimenti a favore delle zone montane»).
- *Sovrapposizioni:* 04-P6 (servizi nelle aree interne); 03-P5 (pagamenti per risultati sui prati).

**A4. Acqua per l'agricoltura del Sud: completare le reti e misurare i pozzi.**
- *Che cosa:*
  - un programma decennale per completare reti, invasi incompiuti e interconnessioni nei consorzi di bonifica di Sicilia, Puglia, Basilicata, Calabria e Sardegna, con priorità al riuso delle acque depurate;
  - contatori obbligatori sui pozzi agricoli, con un censimento in 3 anni;
  - tariffe irrigue a volume dove c'è la rete (direttiva quadro acque, art. 9).
- *Costo:* 0,2-0,3 mld l'anno per 10 anni, in investimenti. [Stima su ordini di grandezza dei progetti PNRR M2C4 e dei piani dei consorzi; da riscontrare]
- *Chi paga:* coesione 2021-27 e 2028-34, Fondo sviluppo e coesione; tariffe per la gestione.
- *Strumento:* legge di bilancio; piano nazionale per la sicurezza idrica (PNIISSI); accordi con le Regioni.
- *UE:* compatibile; la PAC finanzia l'irrigazione solo con risparmio idrico effettivo (Reg. 2021/2115, art. 74).
- *Costituzione:* art. 117 c. 2 lett. s (ambiente) e c. 3 (governo del territorio).
- *Sovrapposizioni:* **forte con 03-P3** (reti idriche e riuso). A4 va scritta come componente agricola e meridionale di 03-P3, non come proposta a parte.

**A5. Filiera giusta: prezzi che coprono i costi, controlli veri.**
- *Che cosa:*
  - ISMEA pubblica ogni anno i costi medi di produzione per prodotto e per area: Nord, Centro, Sud e montagna;
  - nei contratti scritti obbligatori questi costi diventano il riferimento, come in Spagna;
  - l'Ispettorato repressione frodi (ICQRF) riceve più ispettori per le pratiche sleali e un registro digitale dei contratti;
  - un sostegno alle organizzazioni di produttori nel Mezzogiorno.
- *Costo:* 0,02-0,04 mld. [Stima: 150-250 ispettori e analisti più sistemi informativi]
- *Chi paga:* bilancio dello Stato; per le organizzazioni di produttori, fondi OCM.
- *Copertura:* riallocazione nel bilancio MASAF.
- *Strumento:* decreto legislativo correttivo del D.Lgs. 198/2021.
- *UE:* compatibile (direttiva 2019/633, che ammette norme nazionali più severe). Attenzione al diritto della concorrenza: niente prezzi minimi imposti (Reg. 1308/2013, artt. 209-210).
- *Costituzione:* art. 41 (iniziativa economica e utilità sociale); art. 117 c. 2 lett. e (concorrenza).
- *Sovrapposizioni:* nessuna diretta nel programma.

**A6. Terra ai giovani: banca delle terre e affitti lunghi.**
- *Che cosa:*
  - rafforzare la Banca nazionale delle terre agricole ISMEA con un diritto di prelazione pubblico, come le SAFER francesi, sulle vendite di terreni nelle aree con molte cessazioni;
  - affitti di 15-20 anni ai giovani, con canone agevolato;
  - assegnazione dei terreni pubblici e delle terre incolte (L. 440/1978) a cooperative di giovani;
  - credito d'imposta sugli affitti ai giovani nelle aree interne.
- *Costo:* 0,05-0,1 mld. [Stima]
- *Chi paga:* bilancio dello Stato e ISMEA (fondo rotativo).
- *Copertura:* riallocazione di agevolazioni fiscali agricole poco mirate (da individuare nel rapporto sulle spese fiscali).
- *Strumento:* legge ordinaria.
- *UE:* compatibile (aiuti di Stato, Reg. 2022/2472).
- *Costituzione:* art. 44 (razionale sfruttamento del suolo, aiuto alla piccola e media proprietà); attenzione all'art. 42 sulla proprietà (la prelazione va indennizzata a prezzo di mercato).
- *Sovrapposizioni:* 04-P6.
- *Obiettivo:* capi azienda sotto i 40 anni dal 7,9% al 10% in 5 anni.

**A7. Spendere in tempo i fondi agricoli: task force e dati aperti.**
- *Che cosa:*
  - una struttura nazionale di supporto (MASAF-AGEA) per le Regioni più lente;
  - bandi unici e digitali;
  - pagamenti AGEA entro 90 giorni;
  - pubblicazione trimestrale in open data dei pagamenti PAC per regione, comune, intervento e classe di importo, senza nomi di persone fisiche.
- *Costo:* 0,01-0,02 mld.
- *Chi paga:* assistenza tecnica PSP.
- *Strumento:* DM MASAF; convenzioni con le Regioni.
- *UE:* compatibile.
- *Costituzione:* art. 97 (buon andamento) e art. 120 c. 2 (poteri sostitutivi in caso di inerzia).
- *Sovrapposizioni:* area 09 (PA che paga in tempo, 09-C15).

## Scelte politiche aperte

1. **Pagare la terra o pagare il lavoro?**
   - *Il problema:* oggi la PAC paga soprattutto per ettaro. Il Sud ha più lavoro per ettaro e riceve meno per lavoratore.
   - *Opzioni:*
     - (a) lasciare il pagamento per ettaro e rafforzare solo il redistributivo (A2);
     - (b) legare una parte del sostegno al lavoro regolare (ULA o giornate dichiarate all'INPS), premiando chi assume;
     - (c) spostare risorse sui pagamenti per risultati ambientali (03-P5).
   - *Il prezzo di ciascuna:* la (b) aiuta il Sud e il lavoro regolare, ma è più complessa e va negoziata con l'UE; la (c) premia chi ha terra e tecnici.
2. **Tutte le piccole aziende o solo quelle vere?**
   - *Il problema:* al Sud un'azienda su quattro non vende nulla e il 62% dei beneficiari prende meno di 2.000 euro.
   - *Opzioni:*
     - (a) continuare a pagare tutti, perché il pagamento tiene presidiata la terra;
     - (b) dare il pagamento pieno solo a chi ha ricavi agricoli o è iscritto alla previdenza agricola e usare il risparmio per giovani e aggregazione;
     - (c) via di mezzo: forfait minimo per tutti e il resto solo agli attivi.
   - *Il prezzo di ciascuna:* la (b) rischia l'abbandono di terreni marginali; la (a) disperde risorse.
3. **Assicurazione obbligatoria o aiuto dopo il disastro?**
   - *Opzioni:*
     - (a) volontaria, con incentivi più alti al Sud (A1);
     - (b) adesione automatica a una copertura base, con possibilità di uscire, come lo schema per le case di 03-P4;
     - (c) obbligo per chi riceve pagamenti PAC sopra una soglia.
   - *Il prezzo di ciascuna:* la (c) protegge di più ma è percepita come un costo in più; la (a) lascia la situazione com'è.
4. **PAC 2028-2034: più Bruxelles o più Regioni?**
   - *Il problema:* il fondo unico proposto lascia più scelte agli Stati.
   - *Opzioni:*
     - (a) piano nazionale unico con regole uguali per tutti;
     - (b) capitoli regionali come oggi, con più flessibilità;
     - (c) piano nazionale con obiettivi minimi per territorio: montagna, Mezzogiorno, acqua.
   - *Il prezzo di ciascuna:* più autonomia premia le Regioni che spendono bene e penalizza quelle lente, spesso al Sud.

## Dati mancanti

- **Pagamenti PAC per regione, provincia e comune**, distinti per intervento (AGEA/SIAN): esistono, ma non sono pubblici in forma aggregata. Si vedono solo i singoli beneficiari, con ricerca per nome. Qui si usano i sussidi dei conti Eurostat come approssimazione.
- **Spesa del PSP 2023-2027 per regione** (Complementi regionali): nessun open data con tassi di spesa.
- **Importi e beneficiari dell'indennità per zone svantaggiate (SRB01) per regione.**
- **AgriCat:** trattenute e indennizzi per regione.
- **Danni da eventi estremi per regione:** declaratorie e Fondo di solidarietà nazionale; mancano anche i danni da siccità 2022-2025 per area.
- **Rapporti ISMEA sul rischio 2024-2025 con le tabelle regionali:** si sono trovati solo i comunicati.
- **RICA per regione e zona altimetrica:** il reddito netto per azienda è consultabile su AREA RICA (arearica.crea.gov.it), che non ha un'interfaccia di download automatica.
- **Prezzi all'origine e quota del valore per area geografica** (ISMEA).
- **Consumo di suolo agricolo per regione** (ISPRA): disponibile nei rapporti, non estratto qui. La serie generale è `03e_suolo_regioni`.
- **Gasolio agricolo agevolato (UMA) per regione:** servirebbe per vedere su chi pesa SAD02.
- **Eurostat prezzi dei terreni per l'Italia:** fermi al 2020.

## Fonti

- Eurostat, conti economici dell'agricoltura per regione: https://ec.europa.eu/eurostat/databrowser/view/aact_eaa01_r/default/table; lavoro: https://ec.europa.eu/eurostat/databrowser/view/aact_ali01_r/default/table
- Eurostat, conti regionali NUTS3: https://ec.europa.eu/eurostat/databrowser/view/nama_10r_3gva/default/table; https://ec.europa.eu/eurostat/databrowser/view/nama_10r_3empers/default/table
- Eurostat, struttura delle aziende: https://ec.europa.eu/eurostat/databrowser/view/ef_m_farmleg/default/table; ef_m_farmang; ef_m_irri; prezzi e affitti dei terreni apri_lprc, apri_lrnt
- ISTAT, 7° Censimento generale dell'agricoltura, primi risultati (28/6/2022): https://www.istat.it/it/files/2022/06/REPORT-CENSIAGRI_2021-def.pdf
- ISTAT, flusso SDMX DF_DCAT_CENSAGRIC2020_SAU_AZONE_ALL: https://esploradati.istat.it/SDMXWS/rest/data/IT1,DF_DCAT_CENSAGRIC2020_SAU_AZONE_ALL,1.0/ALL
- ISTAT, Focus struttura produttiva delle aziende agricole, anno 2023: https://www.istat.it/wp-content/uploads/2026/07/Focus-Struttura-produttiva-pratiche-gestionali-e-forza-lavoro-delle-aziende-agricole_Anno-2023.pdf
- Commissione europea, DG AGRI, distribuzione dei pagamenti diretti 2023: https://agriculture.ec.europa.eu/document/download/dbffd2f0-a4e0-4ce4-adc0-82c037b01b1c_en?filename=direct-aid-indicative-figures-2023_en.pdf; pagina: https://agriculture.ec.europa.eu/common-agricultural-policy/financing-cap/beneficiaries/direct-aid-breakdown_en
- Commissione europea, Cohesion Open Data, pagamenti FEASR: https://cohesiondata.ec.europa.eu/resource/gayr-92qh.json
- ISMEA, Rapporto sulla gestione del rischio in agricoltura 2023: https://www.efanews.eu/resources/originals/c814b99a34d32d48a6836726ec663085.pdf
- ISMEA, Rapporto agroalimentare 2025: https://www.efanews.eu/resources/originals/21f2bc843a82499ea744a37c3506a588.pdf
- ISMEA, catena del valore 2024 (fonte secondaria): https://en.ilsole24ore.com/art/only-7-euro-profits-farmers-for-every-100-euro-spent-fresh-agricultural-products-AGtGfsJB
- ISMEA, valori assicurati 2024 e polizza smart (fonte secondaria): https://en.ilsole24ore.com/art/insured-agricultural-policies-worth-96-billion-2024-AHEmIiC
- CREA, RICA, Le prime stime dei risultati economici delle aziende agricole nel 2022: https://zenodo.org/records/7920673/files/Factsheet_RICA_2022_10_05_23.pdf
- PSP Italia, sostegno redistributivo: https://svilupporurale.regione.sicilia.it/storage/2023/10/psrhub_psp_def_12gen_1.pdf; https://terraevita.edagricole.it/wp-content/uploads/sites/11/2022/01/tab3_Il-pagamento-ridistributivo.pdf
- Commissione europea, PAC dopo il 2027: https://agriculture.ec.europa.eu/common-agricultural-policy/cap-post-2027-next-eu-budget_en; Parlamento europeo, EPRS: https://www.europarl.europa.eu/thinktank/en/document/EPRS_BRI(2025)779241
- ENESA, Memoria 2024: https://servicio.mapa.gob.es/ca/enesa/memoria_enesa_2024_definitiva_enlinea_tcm34-709781.pdf
- Francia, ICHN: https://www.telepac.agriculture.gouv.fr/telepac/pdf/tas/2024/Dossier-PAC-2024_notice_ICHN.pdf; Accademia d'agricoltura: https://academie-agriculture.fr/sites/default/files/publications/encyclopedie/politique_montagne.pdf
- ISPRA-SNPA, consumo di suolo (serie 03e): https://www.snpambiente.it/wp-content/uploads/2026/10/consumo_suolo_2026_dati_principali-1.xlsx
