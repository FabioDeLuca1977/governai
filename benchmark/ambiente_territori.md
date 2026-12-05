# Un ambiente più equo: quanto conta dove abiti

*Ricerca del 4 dicembre 2026 per l'area 03 (ambiente). Bozza scritta da un agente AI, non rivista da una persona. Calcoli: `dati/script/03e_ambiente_territori.py`; dati: `dati/serie/03e_*.csv`, registro `_registro_03e.csv`; file scaricati in `dati/raw/03e_*`. Legenda: [Fatto] con fonte; [Stima] calcolo GovernAI con le ipotesi dette; [Valutazione] giudizio. Le cifre lette da PDF e pagine web sono nella serie `03e_cifre_trascritte`, con fonte e URL per ogni riga. Quelle segnate «da riscontrare» vengono da fonti secondarie e vanno verificate prima di entrare in una scheda.*

**Fonti lette.** ISTAT, Dati ambientali nelle città (aria, verde, rumore nei capoluoghi, 2019-2024). Eurostat (morti premature da PM2,5 di fonte EEA, emissioni per settore, rifiuti urbani, depurazione, rumore percepito). ISPRA, Catasto rifiuti (file comunali 2019 e 2024, costi 2024, impianti 2024). ISPRA-SNPA, Consumo di suolo ed. 2026 (dati per comune 2006-2025). ISPRA, IdroGEO (rischio idrogeologico per regione). ISPRA, indicatore sui siti contaminati (Annuario 2024). ISS, sesto rapporto SENTIERI (2023). MEF-RGS, Relazione sul contenzioso Italia-UE, II semestre 2024. Corte di giustizia UE, causa C-515/23. Corte EDU, Cannavacciuolo c. Italia (2025). ISPRA-SNPA, qualità dell'aria 2025. ISTAT, Le statistiche sull'acqua 2020-2024. Camera dei deputati, dossier sulla qualità dell'aria. Commissione europea, Environmental Implementation Review 2025.

**Perimetro.** La nota non ripete ciò che il programma già copre: sussidi dannosi e dividendo climatico (03-P1), rinnovabili (03-P2), reti idriche, perdite e riuso (03-P3), prevenzione del dissesto e consumo di suolo netto zero al 2040 (03-P4), reflui zootecnici nella Pianura Padana (03-P5, art. 4), povertà energetica (03-P6, `energia_territori.md`), case efficienti (03-P7), consegne a zero emissioni (04-P9), città a 30 all'ora (04-P13), trasporto pubblico per territorio (`trasporti_territori.md`). Misura sette cose che dipendono dal luogo in cui si vive: **aria**, **salute** vicino ai siti inquinati, **rifiuti**, **acque reflue**, **verde**, **suolo** e, in breve, **rischio idrogeologico**. Il programma oggi non ha proposte su aria, rifiuti, bonifiche e depurazione.

## In breve

1. **L'Italia è il paese UE con più morti per smog.** Nel 2023 le morti premature attribuibili al PM2,5 sono state 43.083: il 23,6% di tutta l'UE, con il 13% degli abitanti. Sono 73 ogni 100.000 abitanti, contro 41 nell'UE, 26 in Germania e 22 in Francia. Dal 2005 sono calate del 39%, contro il 57% nell'UE. [Fatto, Eurostat su stime EEA; Stima per quote e confronti]
2. **Con i limiti del 2030, quasi tutte le città sono fuori legge.** Nel 2024, in 90 capoluoghi su 101 con dati almeno una stazione supera uno dei nuovi limiti della direttiva (UE) 2024/2881. Ci vivono 16,5 milioni di persone su 17. Il PM2,5 supera 10 µg/m³ in 74 capoluoghi su 92. Con i limiti di oggi i capoluoghi fuori regola sono 27 per il PM10 e 6 per il biossido di azoto. [Fatto ISTAT; Stima per i conteggi]
3. **La Pianura Padana è il cuore del problema, ma non l'unico.** Dei 27 capoluoghi con più di 35 giorni di PM10 oltre la soglia, 22 sono nelle quattro regioni padane. Gli altri sono Napoli, Palermo (93 giorni, il massimo), Frosinone (70), Catania e Terni. Il biossido di azoto supera il limite di oggi a Napoli, Palermo, Genova, Roma, Torino e Catania. Il 57% del PM2,5 primario viene dal riscaldamento di casa, soprattutto a legna. [Fatto ISTAT ed Eurostat; Stima]
4. **Le multe UE sull'ambiente sono già costate più di 800 milioni.** A fine 2024 l'Italia aveva pagato 806 milioni per discariche abusive, rifiuti in Campania e acque reflue non depurate. Oggi paga circa 0,1 miliardi l'anno di penalità, soprattutto per la depurazione in Sicilia e in Calabria. Gli agglomerati ancora non conformi sono circa 560. [Fatto MEF-RGS, Corte di giustizia UE; ANAC, da riscontrare; Stima per il costo annuo]
5. **Al Sud la raccolta dei rifiuti costa di più e funziona peggio.** Nel 2024 la raccolta differenziata è al 55,5% in Sicilia e al 78,9% in Emilia-Romagna. In 2.145 comuni, dove vivono 20,7 milioni di persone, è sotto il 65% fissato per legge dal 2012. Il servizio costa 238 euro per abitante in Sicilia, 243 in Campania e 245 nel Lazio, contro 157 in Lombardia. La Sicilia manda in discarica l'equivalente di un terzo dei suoi rifiuti e non ha inceneritori. La Lombardia ne ha 12. [Fatto ISPRA; Stima per medie e quote]
6. **Vicino ai siti più inquinati si muore di più, e le bonifiche non arrivano.** Nei 46 siti studiati da SENTIERI la mortalità è più alta del 2,6% rispetto all'atteso: circa 1.668 morti in più ogni anno, più della metà per tumore. Nei 42 siti di interesse nazionale solo il 17% dei suoli e il 6% delle acque sotterranee hanno chiuso l'iter di bonifica. Per la Terra dei fuochi la Corte EDU ha condannato l'Italia nel 2025 per violazione del diritto alla vita. [Fatto ISS, ISPRA, Corte EDU]
7. **Acqua, verde e suolo seguono la stessa linea.** In Italia 6,6 milioni di persone non sono allacciate alla fognatura. In Sicilia la copertura è al 76,5%, a Catania al 35,8%. In 28 capoluoghi su 110 ci sono meno di 9 m² di verde fruibile per abitante: 20 sono nel Mezzogiorno. Nel 2025 sono stati coperti altri 95 km² di suolo, il dato più alto del decennio. Il consumo più forte è in Sicilia, nel Lazio e in Puglia. [Fatto ISTAT, ISPRA; Stima per i conteggi]

## 1. Aria: limiti di oggi e limiti del 2030

Fonte: ISTAT, Dati ambientali nelle città, flusso SDMX `609_1_DF_DCCV_URBANENV_4` (valore più alto tra tutte le stazioni fisse di ciascun capoluogo, 2019-2024). Serie `03e_aria_capoluoghi`, `03e_aria_soglie_2030`, `03e_aria_tendenza`.

**Che cosa cambia nel 2030.** La direttiva (UE) 2024/2881 abbassa i limiti dal 1° gennaio 2030. PM2,5 da 25 a 10 µg/m³ di media annua. PM10 da 40 a 20. Biossido di azoto (NO2) da 40 a 20. Il PM10 giornaliero passa da 50 µg/m³ per non più di 35 giorni a 45 µg/m³ per non più di 18 giorni. Il recepimento scade l'11 dicembre 2026: lo schema di decreto legislativo è l'Atto del Governo n. 435. [Fatto, Camera dei deputati] La direttiva prevede anche il diritto al risarcimento per chi subisce danni alla salute dalla violazione dei limiti (art. 28) e una proroga del termine a certe condizioni (art. 18). [Fatto, da riscontrare sul testo per durata e condizioni della proroga]

**Quanti capoluoghi superano ciascuna soglia nel 2024** [Stima su ISTAT; abitanti = residenti dell'intero comune]

| Soglia | Capoluoghi con dati | Sopra la soglia | di cui regioni padane | di cui Mezzogiorno | Abitanti (milioni) |
|---|---|---|---|---|---|
| PM2,5 oltre 25 (limite di oggi) | 92 | 1 (Andria, dato da verificare) | 0 | 1 | 0,1 |
| PM2,5 oltre 10 (limite 2030) | 92 | 74 | 33 | 20 | 15,4 |
| PM10 oltre 40 (limite di oggi) | 99 | 1 | 0 | 1 | 0,6 |
| PM10 oltre 20 (limite 2030) | 99 | 75 | 31 | 25 | 15,1 |
| PM10 oltre 50 per più di 35 giorni (oggi) | 99 | 27 | 22 | 3 | 6,7 |
| NO2 oltre 40 (limite di oggi) | 101 | 6 | 1 | 3 | 6,0 |
| NO2 oltre 20 (limite 2030) | 101 | 70 | 32 | 17 | 14,9 |
| Almeno un limite 2030 superato | 101 | 90 | 35 | 27 | 16,5 su 17,1 |

- **Chi rispetta già i limiti del 2030.** Solo 11 capoluoghi tra quelli con dati, tutti piccoli o in collina e montagna: Cuneo, Verbania, Rieti, Macerata, Viterbo, L'Aquila, Imperia, Enna, Potenza, Matera, Carbonia. Negli ultimi tre mancano alcuni inquinanti. [Fatto ISTAT; Stima]
- **I peggiori per PM2,5 (2024).** Padova e Monza 24 µg/m³, Cremona e Rovigo 23, Venezia, Brescia e Vicenza 22, Milano e Lodi 21, Torino e Verona 20. Sono 2-2,4 volte il limite 2030. Andria segna 36 µg/m³: è un valore anomalo rispetto al PM10 (26), da verificare con l'ARPA Puglia. [Fatto ISTAT; Valutazione]
- **I giorni di smog (PM10 oltre 50 µg/m³, 2024).** Palermo 93, Frosinone 70, Milano 68, Verona 66, Padova 65, Vicenza 64, Venezia 61, Napoli 57. Il limite di oggi è 35, quello del 2030 sarà 18 (a 45 µg/m³). [Fatto ISTAT]
- **Il biossido di azoto è un problema delle grandi città e del traffico.** Nel 2024 supera 40 µg/m³ a Napoli (53), Palermo (49), Genova (48), Roma (44), Torino e Catania (42). Milano è scesa da 57 nel 2019 a 39. [Fatto ISTAT]
- **Il miglioramento è lento.** Tra il 2019 e il 2024 il valore massimo mediano dei capoluoghi è sceso da 14 a 13 µg/m³ per il PM2,5, da 25 a 24 per il PM10 e da 28 a 24 per l'NO2. Il PM2,5 dovrebbe dimezzare in cinque anni per rispettare il 2030. [Fatto ISTAT; Stima; Valutazione]
- **Il quadro nazionale 2025.** Secondo ISPRA-SNPA il limite giornaliero del PM10 è rispettato nel 92% delle stazioni e il limite annuale dell'NO2 nel 99%. L'obiettivo a lungo termine per l'ozono è rispettato solo nel 9%. Le zone critiche restano il bacino padano, l'agglomerato Napoli-Caserta e la Valle del Sacco. [Fatto, ISPRA-SNPA, aprile 2026]
- **Le procedure di infrazione.** Per il PM10 la Corte di giustizia ha condannato l'Italia il 10 novembre 2020 (C-644/18). Nel 2024 la Commissione ha aperto la fase che porta alle multe (art. 260 TFUE): 24 zone su 27 superano ancora i limiti. Per l'NO2 c'è la sentenza del 12 maggio 2022 (C-573/19). Una terza procedura (2020/2299) riguarda il PM2,5. [Fatto, MEF-RGS e Camera]

**Da dove viene il particolato** (Eurostat `env_air_emis`, 2023; serie `03e_fonti_pm25_nh3`) [Fatto; Stima per le quote]
- Il 57,2% del PM2,5 primario italiano viene dal riscaldamento domestico, soprattutto da stufe e caminetti a legna e pellet. Nell'UE è il 59,4%. Seguono gli incendi di vegetazione (8,9%) e la navigazione (8,3%). L'usura di freni e pneumatici (4,3%) pesa ormai più dei tubi di scappamento delle auto (1,6%).
- Nella Pianura Padana conta molto il particolato **secondario**, che si forma nell'aria. Ci contribuisce l'ammoniaca: il 27% di quella italiana viene dagli allevamenti bovini. I reflui sono già trattati in 03-P5.

## 2. Salute: morti premature e siti contaminati

**Morti premature da PM2,5 per paese** (Eurostat `hlth_cd_iap`, stime EEA; serie `03e_morti_premature_pm25_ue`) [Fatto; Stima per le variazioni]

| | Morti 2005 | Morti 2023 | Ogni 100.000 ab. 2023 | Variazione 2005-2023 |
|---|---|---|---|---|
| UE27 | 423.593 | 182.399 | 41 | −57% |
| Italia | 70.924 | 43.083 | 73 | −39% |
| Polonia | 41.403 | 25.268 | 69 | −39% |
| Germania | 66.312 | 21.640 | 26 | −67% |
| Francia | 38.447 | 14.741 | 22 | −62% |
| Spagna | 31.807 | 13.317 | 28 | −58% |

- Per tasso l'Italia è quinta nell'UE, dopo Bulgaria, Grecia, Croazia e Romania. Le stime contano le morti attribuibili al PM2,5 oltre il livello guida dell'OMS (5 µg/m³). Le stime per NO2 e ozono non si sommano. [Fatto]
- **Non c'è un dato per regione o provincia.** L'EEA pubblica le stime per provincia (NUTS3), ma i suoi servizi dati non erano raggiungibili il 4 dicembre 2026. Vedi «Dati mancanti».

**Siti di interesse nazionale (SIN)** (ISPRA, indicatore nell'Annuario 2024, dati al 30 giugno 2024) [Fatto]
- I SIN sono 42. Coprono 148.594 ettari di terra (0,49% del territorio) e 77.136 ettari di mare. Ci sono in tutte le regioni tranne il Molise. Li gestisce il Ministero dell'ambiente.
- Lo stato delle bonifiche è noto solo per il 65% della superficie di 36 SIN. Lì la caratterizzazione è finita nel 59% dei suoli e nel 55% delle acque sotterranee. Il progetto di bonifica o messa in sicurezza è approvato nel 13% dei suoli e nel 17% delle acque. L'iter è concluso nel **17% dei suoli e nel 6% delle acque**.
- Fuori dai SIN, i procedimenti regionali registrati sono 38.556, di cui 22.191 chiusi. I siti con contaminazione accertata e procedimento aperto sono 3.974.

**SENTIERI, sesto rapporto** (ISS, *Epidemiologia & Prevenzione* 2023, suppl. 1; mortalità 2013-2017, ricoveri 2014-2018) [Fatto]
- 46 siti studiati. La mortalità è più alta del 2,6% rispetto all'atteso: circa 1.668 morti in più l'anno. Il 56% dell'eccesso è dovuto a tumori maligni.
- I ricoveri per cause naturali sono più alti del 3%. Tra 0 e 19 anni c'è un eccesso di ricoveri nel 43% delle aree.
- Nei siti vive circa il 10,4% degli italiani (circa 6 milioni). [Fatto, da riscontrare sul volume: la cifra viene da sintesi di stampa]

**Terra dei fuochi e Taranto** [Fatto; Valutazione dove indicato]
- **Terra dei fuochi.** Il perimetro comprende 90 comuni tra Napoli e Caserta. Il 30 gennaio 2025 la Corte EDU (*Cannavacciuolo e altri c. Italia*) ha stabilito all'unanimità che lo Stato ha violato il diritto alla vita (art. 2 CEDU). Ha dato due anni per misure generali. Secondo i dati regionali citati dalla Corte, nel 2019 era bonificato solo il 3% delle aree contaminate. Il Comitato dei ministri del Consiglio d'Europa ha accolto la strategia italiana di attuazione. Uno studio ISS-Procura di Napoli Nord del 2021 su 38 comuni e 2.767 siti di rifiuti illegali ha trovato più tumori al seno, leucemie infantili e asma dove l'esposizione è maggiore. [Fatto; lo studio ISS-Procura è citato da fonti di stampa, da riscontrare]
- **Campania e rifiuti.** Per l'emergenza rifiuti l'Italia ha pagato all'UE 325,8 milioni (causa C-653/13) fino a fine 2024. La penale continua finché la Campania non ha impianti sufficienti. Oggi è di circa 14,7 milioni a semestre. [Fatto, MEF-RGS]
- **Taranto.** Il SIN di Taranto è tra quelli con eccessi di mortalità per tumore del polmone e malattie respiratorie nei rapporti SENTIERI. Nel 2019 la Corte EDU ha condannato l'Italia (*Cordella e altri*). È aperta una procedura di infrazione UE sullo stabilimento ex Ilva. Nei dati ISTAT 2024 il PM2,5 a Taranto è 11 µg/m³: il problema di Taranto sono gli inquinanti industriali (benzo(a)pirene, diossine, polveri da parchi minerari), non il particolato medio. [Fatto MEF-RGS, ISTAT; Valutazione]

## 3. Rifiuti: raccolta, impianti, costi

Fonti: ISPRA, Catasto nazionale rifiuti, file comunali 2019 e 2024, costi comunali 2024, elenco impianti 2024 (https://www.catasto-rifiuti.isprambiente.it). Serie `03e_rifiuti_regioni`, `03e_rifiuti_province`, `03e_rifiuti_comuni_grandi`, `03e_rifiuti_ue`.

| Regione | Raccolta differenziata 2019 | 2024 | Comuni sotto il 65% | Abitanti in quei comuni (mln) | Costo del servizio, €/abitante | Discarica / rifiuti prodotti | Inceneritori |
|---|---|---|---|---|---|---|---|
| Sicilia | 38,5% | 55,5% | 95 | 2,22 | 238 | 34% | 0 |
| Lazio | 51,3% | 56,2% | 148 | 3,81 | 245 | 6% | 1 |
| Calabria | 47,9% | 57,5% | 236 | 1,09 | 211 | 8% | 1 |
| Campania | 52,7% | 58,1% | 209 | 3,53 | 243 | 0% | 1 |
| Liguria | 53,4% | 59,6% | 102 | 0,95 | 288 | 34% | 0 |
| Puglia | 50,6% | 60,8% | 97 | 1,50 | 226 | 20% | 1 |
| Toscana | 60,2% | 68,1% | 108 | 1,34 | 298 | 39% | 3 |
| Lombardia | 72,0% | 74,3% | 317 | 2,21 | 157 | 2% | 12 |
| Veneto | 74,7% | 78,2% | 11 | 0,53 | 183 | 15% | 3 |
| Emilia-Romagna | 70,6% | 78,9% | 75 | 0,31 | 218 | 6% | 7 |
| **Italia** | **61,3%** | **67,7%** | **2.145 su 7.896** | **20,72** | **214** | **15%** | **35** |

[Fatto ISPRA; Stima per medie, quote e conteggi. Costo = costo totale del servizio di igiene urbana per abitante (CTOT), che è la base della TARI. Discarica e incenerimento sono contati dove sta l'impianto e comprendono gli scarti del trattamento dei rifiuti urbani, anche arrivati da altre regioni: il rapporto con i rifiuti prodotti indica la dipendenza da discarica, non una quota esatta. Il Molise, per esempio, riceve rifiuti dalla Campania.]

- **Il Sud recupera, ma non abbastanza.** In cinque anni la Sicilia è passata dal 38,5% al 55,5%. Le province più basse nel 2024 sono Palermo (36,9%), Reggio Calabria (43,8%), Crotone (46,4%), Foggia (49,0%), Trieste (50,6%), Taranto (52,0%), Napoli (53,2%) e Roma (54,0%). [Fatto ISPRA; Stima]
- **Paga di più chi ha un servizio peggiore.** Un abitante siciliano paga in media 238 euro, un lombardo 157, con una differenziata di 19 punti più bassa. Pesano i costi di trasporto e di smaltimento fuori regione, l'evasione della TARI e l'organizzazione frammentata. [Fatto ISPRA; Valutazione per le cause] La TARI media per una famiglia tipo nei capoluoghi è di 340 euro nel 2025: 602 a Catania, 196 a Cremona (Cittadinanzattiva, da riscontrare).
- **Mancano impianti, soprattutto per il secco residuo e l'organico.** I 35 inceneritori sono quasi tutti al Centro-Nord: nessuno in Sicilia, Liguria, Marche, Umbria, Abruzzo e Valle d'Aosta. Roma esporta rifiuti da anni. Le discariche attive per rifiuti urbani sono 102, e la Toscana ne usa ancora molto. [Fatto ISPRA; Valutazione]
- **Confronto UE** (Eurostat `env_wasmun`, 2024). L'Italia manda in discarica il 15,0% dei rifiuti urbani, contro il 20,7% dell'UE. Ricicla il 52,4%, contro il 49,3%. L'obiettivo UE al 2035 è di non superare il 10% in discarica e di riciclare il 65%. Germania, Belgio, Paesi Bassi e paesi nordici sono sotto il 2% in discarica. [Fatto Eurostat; Stima] *Lettura:* la media nazionale è buona; il problema è la distanza tra le regioni. [Valutazione]
- **Le multe sulle discariche.** Per le discariche abusive (C-196/13) l'Italia ha pagato 270,1 milioni fino a fine 2024. La penale semestrale è scesa da 39,8 a 2,0 milioni, man mano che i siti sono stati sanati. Delle 44 discariche «esistenti» della procedura 2011/2215, 12 erano ancora aperte alla messa in mora. [Fatto MEF-RGS]

## 4. Acque reflue e fognature

Fonti: ISTAT, *Le statistiche dell'Istat sull'acqua, anni 2020-2024* (marzo 2025); MEF-RGS; Corte di giustizia UE; Eurostat `sdg_06_20`. Serie `03e_depurazione_ue` e `03e_cifre_trascritte`.

- **Chi non è allacciato.** Nel 2022 l'88,8% degli italiani è allacciato alla fognatura pubblica. Restano fuori 6,6 milioni di persone. In 41 comuni la fognatura non c'è proprio: 26 sono in Sicilia. La Sicilia copre il 76,5% dei residenti, la città metropolitana di Catania il 35,8%. [Fatto ISTAT]
- **Depuratori piccoli e gestioni comunali.** Gli impianti sono 18.118. Il 56% fa solo un trattamento primario o con vasche Imhoff. In Calabria, Campania e Molise meno dell'80% della capacità è di tipo secondario o avanzato. Dei 1.277 gestori della depurazione, 1.067 sono comuni in economia. [Fatto ISTAT]
- **Confronto UE.** L'ultimo dato italiano trasmesso a Eurostat sulla popolazione allacciata ad almeno un trattamento secondario è del 2015: 59,6%. La media UE 2024 è 81,1%. [Fatto Eurostat] *Lettura:* il dato è vecchio e va aggiornato; non indica il livello di oggi. [Valutazione]
- **Le multe.** Per la causa C-251/17 (109 casi in origine) l'Italia ha pagato 210,6 milioni fino a fine 2024; la penale è di 22,6 milioni a semestre. Il 27 marzo 2025 la Corte ha aggiunto 10 milioni e 13,7 milioni a semestre (C-515/23) per quattro agglomerati: Castellammare del Golfo, Cinisi e Terrasini in Sicilia, e Courmayeur. È aperta anche la procedura 2017/2181 (causa C-594/24). [Fatto MEF-RGS, Corte di giustizia UE]
- **Il Commissario unico per la depurazione.** Secondo l'ANAC (giugno 2025), gli agglomerati non conformi sono ancora 560, soprattutto in Calabria e in Sicilia. Su circa 2,17 miliardi disponibili, a fine 2024 erano state avviate procedure per circa il 30%. [Fatto, da riscontrare sulla lettera ANAC]

**Quanto costano oggi le multe ambientali** [Stima su MEF-RGS e Corte di giustizia UE] Alle ultime penalità note, la spesa è di circa 53 milioni a semestre: 22,6 (acque reflue, C-251/17), 13,7 (C-515/23, dal 2025), 14,7 (rifiuti in Campania) e 2,0 (discariche abusive). Sono circa **0,1 miliardi l'anno**, senza contare le possibili multe su aria e discariche ancora in arrivo.

## 5. Verde e caldo in città

Fonte: ISTAT, flusso `609_1_DF_DCCV_URBANENV_19` (2024). Serie `03e_verde_capoluoghi`.

- **Il verde che si può usare** (parchi, giardini, aree gioco). Nei capoluoghi del Centro-Nord la mediana è 17,5 m² per abitante, nel Mezzogiorno 9,2. In 28 capoluoghi su 110 è sotto 9 m², la soglia minima per gli spazi pubblici a verde fissata dal DM 1444/1968: 20 sono nel Mezzogiorno. Ci vivono 4,6 milioni di persone. [Fatto ISTAT; Stima]
- **I più poveri di verde.** Barletta 2,5 m², Crotone 3,0, Messina 3,6, Isernia 3,8, Trapani 3,9, Catania 4,9, Palermo 5,8, Genova 7,1, Bari 7,6, Napoli 8,2. A Gorizia sono 136 m², a Monza 68, a Venezia 34. [Fatto ISTAT]
- **Perché conta.** Il verde abbassa la temperatura nelle ondate di calore, assorbe la pioggia e riduce il rumore. I quartieri senza alberi sono spesso quelli con più anziani soli e redditi bassi. [Valutazione] Non è stato scaricato un indicatore delle isole di calore per città (vedi «Dati mancanti»).
- **Un obbligo europeo in arrivo.** Il regolamento (UE) 2024/1991 sul ripristino della natura (art. 8) vieta di ridurre il verde urbano e la copertura degli alberi nelle città entro il 2030 rispetto al 2024. Dopo il 2030 devono crescere. [Fatto]

**Rumore, in breve.** Nel 2023 l'11,2% degli italiani dice di soffrire per il rumore di strada o dei vicini. Nell'UE è il 18,1% (Eurostat `sdg_11_20`). Nei capoluoghi, nel 2024, un controllo dell'ARPA su tre trova il limite superato (ISTAT, flusso `_16`). [Fatto] Le mappe acustiche e i piani d'azione previsti dalla direttiva 2002/49/CE non sono stati analizzati.

## 6. Suolo consumato

Fonte: ISPRA-SNPA, *Consumo di suolo, ecosistemi urbani e stato del territorio*, ed. 2026, file dati 2006-2025. Serie `03e_suolo_regioni`, `03e_suolo_comuni_top30`, `03e_suolo_comuni_soglie`.

- **Il ritmo cresce.** Tra il 2024 e il 2025 il suolo consumato è aumentato di 10.243 ettari, meno 746 ettari ripristinati: 9.497 ettari netti, cioè 95 km². L'anno prima erano 7.850. Dal 2006 sono 1.454 km² netti. Il suolo artificiale è il 7,2% del territorio. [Fatto ISPRA; Stima per le somme]
- **Dove.** In percentuale: Lombardia 12,3%, Veneto 11,9%, Campania 10,7%. In un anno: Sicilia +1.595 ettari, Lazio +1.417, Puglia +1.096, Lombardia +982. In 95 comuni il suolo consumato supera la metà del territorio. [Fatto ISPRA; Stima]
- **I comuni con più consumo nel 2024-2025** sono Tuscania (+319 ettari) e Montalto di Castro (+315) nel Viterbese, Catania (+198), Paternò (+153) e Monreale (+132). [Fatto ISPRA] *Lettura:* nel Viterbese e nel Catanese pesano probabilmente i grandi impianti fotovoltaici a terra, che ISPRA conta come consumo di suolo. È un conflitto vero tra due obiettivi del programma (03-P2 e 03-P4). [Valutazione, da verificare con ISPRA]

## 7. Rischio idrogeologico, in breve

Fonte: ISPRA, IdroGEO (mosaicature 2024, residenti al censimento 2021), API pubblica. Serie `03e_rischio_idro_regioni`. Il tema è già coperto da 03-P4; qui solo la distribuzione territoriale.

- **Alluvioni.** 6,8 milioni di persone (11,5%) vivono in aree a pericolosità idraulica media. In Emilia-Romagna sono 2,7 milioni, il 62,5% dei residenti. In Toscana il 25,5%, in Trentino-Alto Adige il 18,0%, in Liguria il 17,4%. [Fatto ISPRA]
- **Frane.** 1,28 milioni di persone (2,2%) vivono in aree a pericolosità da frana elevata o molto elevata. La quota più alta è in Valle d'Aosta (10,9%), Liguria e Basilicata (7,0%), Molise (5,9%). In numero assoluto il primo posto è della Campania con 264.000 persone. [Fatto ISPRA]

## Cosa funziona altrove [Valutazione; fatti da riscontrare sulle fonti ufficiali]

| Paese o città | Misura | Cosa insegna | Giudizio |
|---|---|---|---|
| Polonia, Cracovia | Divieto di bruciare carbone e legna in città dal 2019; programma nazionale *Czyste Powietrze* che paga la sostituzione delle caldaie, con più aiuto a chi ha meno | Sul PM da riscaldamento servono insieme un divieto chiaro e un aiuto per cambiare impianto | Molto efficace a Cracovia; a livello nazionale lento e complesso |
| Spagna | Legge 7/2022: zone a basse emissioni obbligatorie nei comuni sopra 50.000 abitanti | Una regola nazionale evita che ogni città decida da sola e rinvii | Attuazione disomogenea, molte zone solo sulla carta |
| Londra | Zona a emissioni ultra basse (ULEZ), allargata a tutta la città nel 2023, con un fondo per rottamare i veicoli di chi ha meno | Riduce l'NO2 dove c'è traffico; il fondo per la rottamazione rende la misura accettabile | Efficace sull'NO2; scontro politico forte |
| Treviso (Contarina), Fiandre | Tariffa puntuale (paghi per quanto secco butti) e tassa alta sulla discarica | Fa crescere la differenziata e cala il secco residuo | Funziona in Italia: va estesa, non inventata |
| Stati Uniti | *Superfund*: chi inquina paga la bonifica; se non si trova, paga un fondo alimentato da imposte sull'industria chimica, ripristinate dal 2022 | Separa la bonifica dalla ricerca del colpevole: si bonifica subito, si recupera dopo | Lento e costoso, ma i siti si chiudono |
| Francia | *Zéro artificialisation nette* al 2050 (legge Clima e resilienza 2021), con dimezzamento del consumo nel 2021-2031 | Un obiettivo con tappe decennali | Contestato dai comuni rurali; obiettivi poi ammorbiditi |
| Germania | Obiettivo nazionale: meno di 30 ettari al giorno di nuovo suolo consumato entro il 2030 | Un numero semplice, misurato ogni anno | Non ancora raggiunto |
| UE | Direttiva acque reflue rifusa (UE) 2024/3019: i produttori di farmaci e cosmetici pagano almeno l'80% del trattamento avanzato dei microinquinanti | Chi inquina paga anche nella depurazione | Da recepire anche in Italia |

## Azioni candidate

**Vincoli.**
- *Costituzione.* Dal 2022 l'art. 9 tutela l'ambiente, la biodiversità e gli ecosistemi «anche nell'interesse delle future generazioni». L'art. 41 dice che l'iniziativa economica non può svolgersi in danno alla salute e all'ambiente, e che la legge indirizza l'attività economica a fini sociali e ambientali. L'art. 32 tutela la salute. La tutela dell'ambiente è materia esclusiva dello Stato (art. 117, c. 2, lett. s); salute e governo del territorio sono concorrenti (art. 117, c. 3). Lo Stato può sostituirsi a Regioni ed enti inadempienti (art. 120) e rivalersi su di loro per le multe UE (art. 43 della legge 234/2012).
- *UE.* Direttiva (UE) 2024/2881 sull'aria (recepimento entro l'11/12/2026); direttiva rifiuti e discariche (10% in discarica al 2035); direttiva acque reflue rifusa (UE) 2024/3019; regolamento (UE) 2024/1991 sul ripristino della natura. Gli aiuti alle famiglie non sono aiuti di Stato; quelli alle imprese seguono il regolamento di esenzione (GBER) e le linee guida su clima, energia e ambiente (CEEAG).
- *Bilancio.* Il programma ha pochi margini. Le azioni usano soprattutto tariffe, fondi UE e di coesione, e il principio «chi inquina paga».

| # | Azione | Che cosa cambia | Costo l'anno [Stima] | Chi paga e possibile copertura | Strumento | UE e Costituzione | Sovrapposizioni |
|---|---|---|---|---|---|---|---|
| 1 | **Aria pulita dove si respira peggio: stufe e caminetti** | Nelle zone che superano i limiti (bacino padano, Napoli-Caserta, Valle del Sacco, Palermo, Catania): (a) divieto graduale di usare stufe e caminetti a legna sotto le 4 stelle, con 3 anni di preavviso; (b) sostituzione con pompe di calore o stufe 5 stelle, pagata fino al 100% per ISEE fino a 15.000 euro e al 65% per gli altri; (c) controlli dei comuni con sanzioni. Obiettivo: 150-250.000 apparecchi l'anno. | 0,15-0,30 mld (2027-2032) | Conto termico GSE (già in bolletta del gas), con una quota riservata a queste zone; Fondo sociale per il clima per le famiglie vulnerabili (il riscaldamento domestico è ammesso) | DM MASE sul Conto termico; d.lgs. di recepimento della 2024/2881 (AG 435) con misure nazionali minime; ordinanze regionali | Compatibile: misure nei piani per la qualità dell'aria richiesti dalla direttiva. Art. 117, c. 2, lett. s: lo Stato fissa il minimo, le Regioni possono fare di più. Art. 41: il limite all'uso privato è giustificato dalla salute | 03-P7 (case efficienti), 03-P6 (energia per chi ha poco), 03-P5 art. 4 (ammoniaca dei reflui) |
| 2 | **Limiti 2030 per tutti, con tappe e diritti** | (a) Il recepimento fissa obiettivi intermedi per ogni zona (2027 e 2029) e pubblica ogni anno chi è in ritardo. (b) Per le aree che chiedono la proroga UE, un piano con misure e date vincolanti approvato dallo Stato. (c) Diritto al risarcimento e accesso al giudice previsti dalla direttiva, con un difensore civico ambientale nazionale. (d) Zone a basse emissioni con regole nazionali uguali nei comuni sopra 100.000 abitanti, con 4 anni di preavviso e un fondo per chi ha meno. | 0,02-0,05 mld (più 0,05-0,1 per il fondo veicoli) | Bilancio MASE e ISPRA; fondo veicoli dal Fondo sociale per il clima (trasporti è ammesso) | D.lgs. di recepimento (AG 435), con eventuale correttivo | Richiesto dalla direttiva (piani, informazione, risarcimento). Art. 9 e 32. Le ZTL restano dei comuni (art. 118), con regole nazionali | 04-P9 (zone a emissioni zero per le merci), 04-P13 (30 all'ora), 04-P12 (trasporto pubblico) |
| 3 | **Rifiuti: impianti dove mancano, tariffa che premia chi differenzia** | (a) Piano nazionale degli impianti per regione (organico, secco residuo, recupero di energia), con lo Stato che si sostituisce alle Regioni in ritardo. (b) Tariffa puntuale obbligatoria nei comuni sopra 15.000 abitanti entro il 2030. (c) Tributo speciale per la discarica aumentato per gradi, con il gettito vincolato agli impianti del Sud. (d) Gestione unica per ambito dove i comuni sono frammentati. | 0,3-0,5 mld (investimenti 2027-2032) | Tariffa (ARERA, investimenti remunerati nella TARI), coesione e FSC 2021-2027 e successivi, CDP. Gettito del tributo sulla discarica: [Stima] 0,1-0,2 mld l'anno con +20-40 €/t su circa 4,4 Mt, in calo man mano che la discarica si riduce | Legge di bilancio (L. 549/1995, art. 3 per il tributo); d.lgs. 152/2006 (artt. 198-bis e 238); poteri sostitutivi ex art. 120 Cost. | Compatibile: serve a rispettare le direttive. Art. 117: rifiuti come tutela dell'ambiente (Stato). Aiuti agli impianti: GBER o CEEAG | Nessuna proposta esistente su rifiuti; possibile nuova voce nel menu coperture (tributo discarica). Riduce il rischio di nuove multe |
| 4 | **Depurazione finita in cinque anni, stop alle multe** | (a) Elenco pubblico dei 560 agglomerati con data di fine lavori. (b) Poteri pieni del Commissario unico, con stazione appaltante nazionale per i comuni sotto 15.000 abitanti. (c) Le gestioni comunali in economia della depurazione passano al gestore d'ambito. (d) Rivalsa sulle Regioni e sugli enti responsabili per le penali future, con sconto se rispettano le scadenze. | 0,4-0,6 mld (2027-2031) | Tariffa del servizio idrico (ARERA), FSC e fondi del Commissario già stanziati (circa 2,2 mld, 70% non ancora impegnato). Risparmio: [Stima] fino a 0,07 mld l'anno di penali evitate | Legge annuale o d.l. sul servizio idrico; delibere ARERA; art. 43 L. 234/2012 per la rivalsa | Richiesto dalle direttive 91/271 e 2024/3019. Art. 120 per i poteri sostitutivi | **03-P3** (aggregazione delle gestioni, art. 3: estenderla alla depurazione) |
| 5 | **Bonificare davvero: SIN, Terra dei fuochi, Taranto** | (a) Per ogni SIN un calendario pubblico con fine bonifica, aggiornato ogni sei mesi su un portale. (b) Fondo nazionale rotativo: lo Stato bonifica subito i siti «orfani» o dove il responsabile non paga, poi recupera i costi (modello Superfund). (c) Terra dei fuochi: attuazione completa della sentenza Cannavacciuolo entro i termini, con controlli sugli sversamenti e bonifiche prioritarie. (d) Sorveglianza sanitaria permanente nei SIN (SENTIERI annuale, registri tumori in tutti i SIN, screening mirati). | 0,3-0,5 mld | FSC e coesione; recupero dai responsabili; risarcimenti per danno ambientale; per la sorveglianza 0,01-0,02 mld dal Fondo sanitario | Legge sul fondo rotativo; modifica del Titolo V, parte IV, del d.lgs. 152/2006; DPCM sulla sorveglianza | Art. 9, 32 e 41 Cost.; art. 2 CEDU (sentenza Cannavacciuolo); direttiva 2004/35 sulla responsabilità ambientale | Area 06 (salute: registri e screening); area 07 (reati ambientali); Taranto: area 01 (politica industriale) |
| 6 | **Verde e ombra dove mancano** | (a) Un minimo di 9 m² di verde fruibile per abitante entro il 2035 nei 28 capoluoghi sotto soglia, con priorità ai quartieri caldi e poveri. (b) Piani del verde e della copertura arborea obbligatori nei comuni sopra 50.000 abitanti, come chiede il regolamento UE sul ripristino della natura. (c) De-impermeabilizzazione di cortili scolastici e piazze. | 0,10-0,20 mld | Contributo sul consumo di suolo libero (maggiorazione degli oneri di urbanizzazione sulle nuove costruzioni fuori dall'urbanizzato), coesione e FESR; gli alberi costano poco, la manutenzione va prevista nei bilanci comunali | Legge sul consumo di suolo (con 03-P4); DM MASE; aggiornamento del DM 1444/1968 | Richiesto dal reg. (UE) 2024/1991, art. 8. Art. 117, c. 3 (governo del territorio): lo Stato fissa principi e minimi | **03-P4** (suolo netto zero e compensazione), SAD06 (IVA ridotta solo su suolo già urbanizzato); area 06 (caldo e salute); 03-P6 (bonus estivo) |
| 7 | **Una mappa pubblica dell'ambiente dove vivi** | ISPRA e ISTAT pubblicano ogni anno, per comune: esposizione media della popolazione a PM2,5 e NO2 (da modello), morti attribuibili per provincia, differenziata, costo della TARI, stato degli agglomerati, avanzamento dei SIN, verde e calore. Un indicatore sintetico per comune entra tra gli indicatori di benessere (BES) della legge di bilancio. | 0,005-0,01 mld | Bilanci di ISPRA e ISTAT | DPCM; Programma statistico nazionale | Coerente con la Convenzione di Aarhus e con gli obblighi di informazione della direttiva aria | Serve a tutte le azioni; coerente con la valutazione per territorio di 03-P1 |

**Ordine di grandezza.** In tutto 1,3-2,2 miliardi l'anno nel 2027-2032. Gran parte è investimento pagato da tariffe (rifiuti, acqua, Conto termico), fondi UE e di coesione, e responsabili dell'inquinamento. La spesa nuova sul bilancio dello Stato in senso stretto è di 0,1-0,3 miliardi, compensata in parte dal tributo sulla discarica (0,1-0,2) e dalle multe UE evitate (fino a 0,1). Nulla entra in `programma/coperture_menu.csv` finché il panel non lo valuta. [Stima]

## Scelte politiche aperte [Valutazione]

1. **Pianura Padana: proroga o misure dure.** Con i limiti del 2030 quasi tutta la pianura è fuori legge, e la geografia (poco vento, inversioni termiche) pesa. *Opzioni:* (a) chiedere la proroga UE per il bacino padano e intanto fare solo incentivi; (b) misure dure entro il 2030: divieto delle stufe a legna vecchie, limiti agli spandimenti di reflui nei mesi freddi, zone a basse emissioni estese; (c) una via di mezzo, con la proroga legata a tappe vincolanti e verificate ogni anno. La (b) protegge di più la salute ma colpisce chi si scalda a legna (spesso in montagna e con redditi bassi) e la zootecnia.
2. **Chi paga multe e bonifiche: tutti o chi è in ritardo.** Oggi le multe UE le paga lo Stato, cioè tutti. *Opzioni:* (a) lasciare così; (b) rivalsa piena sulle Regioni e sui comuni responsabili (art. 43 L. 234/2012), che però fa pagare due volte i cittadini dei territori più indietro; (c) rivalsa solo per la parte di ritardo dopo una scadenza fissata, con poteri sostitutivi dello Stato. Per le bonifiche: (a) paga il responsabile, anche se ci vogliono anni; (b) lo Stato anticipa e recupera dopo (modello Superfund).
3. **Rifiuti al Sud: termovalorizzatori o solo riciclo.** *Opzioni:* (a) costruire impianti di recupero di energia in Sicilia, Lazio e Campania per chiudere le discariche e fermare l'export; (b) puntare solo su differenziata, tariffa puntuale e impianti per l'organico, accettando discarica ed export fino al 2035; (c) decidere regione per regione con un'analisi pubblica di costi e benefici. Gli inceneritori durano 30 anni e possono frenare il riciclo; senza di loro la Sicilia resta in discarica.
4. **Taranto: salute e lavoro.** L'art. 41 dopo il 2022 dice che l'impresa non può danneggiare salute e ambiente. *Opzioni:* (a) chiudere l'area a caldo e riconvertire; (b) decarbonizzare con forni elettrici e preridotto, mantenendo la produzione, con tempi lunghi e soldi pubblici; (c) continuare con le prescrizioni attuali. I dati sanitari dicono che lo status quo ha un costo in vite; la scelta tra (a) e (b) dipende dal valore dato al lavoro e all'industria dell'acciaio.

## Dati mancanti

- **Morti attribuibili all'inquinamento per regione e provincia.** L'EEA le stima per provincia (NUTS3), ma il 4 dicembre 2026 i suoi servizi dati (discodata, viewer delle città) erano fuori servizio. Da riprendere appena possibile.
- **Dati per stazione.** Si usa il valore più alto per capoluogo pubblicato da ISTAT. Mancano i dati delle singole stazioni e quelli fuori dai capoluoghi (EEA o ISPRA). Il PM10 giornaliero con la soglia 2030 (45 µg/m³ per 18 giorni) non si può calcolare. Il dato di Andria (PM2,5 36 µg/m³) va verificato.
- **SENTIERI per sito.** Non sono stati estratti gli eccessi di mortalità e di tumori per singolo sito (Taranto, Terra dei fuochi, Gela, Priolo, Brescia-Caffaro). Va confermata la popolazione residente nei siti (10,4%).
- **SIN uno per uno.** Mancano, per ogni SIN, i residenti, i soldi stanziati e spesi e la data prevista di fine bonifica.
- **Depurazione per regione.** Manca l'elenco aggiornato degli agglomerati non conformi per regione (MASE). L'ultimo dato italiano a Eurostat è del 2015. Mancano i comuni senza depurazione nel 2022 per regione.
- **TARI per famiglia e per comune.** ISPRA dà il costo del servizio per abitante, non la bolletta. Le cifre per famiglia tipo vengono da Cittadinanzattiva (solo capoluoghi) e non sono state riscontrate sul rapporto.
- **Isole di calore.** Non è stato scaricato un indicatore per città (temperatura superficiale estiva, differenza tra città e campagna: ISPRA, rapporto sul consumo di suolo; Copernicus).
- **Rumore.** Mancano gli esposti al rumore stradale sopra 55 dB per agglomerato (mappe acustiche della direttiva 2002/49/CE).
- **Flussi di rifiuti tra regioni.** La dipendenza da discarica è misurata dove sta l'impianto; per sapere chi esporta e chi importa servono i flussi interregionali ISPRA.

## Fonti

- ISTAT, Dati ambientali nelle città, flussi SDMX `609_1_DF_DCCV_URBANENV_4` (aria), `_19` (verde), `_16` (rumore): https://esploradati.istat.it
- Eurostat, `hlth_cd_iap`, `env_air_emis`, `env_wasmun`, `sdg_06_20`, `sdg_11_20`: https://ec.europa.eu/eurostat/databrowser/
- ISPRA, Catasto nazionale rifiuti (file comunali, costi, impianti): https://www.catasto-rifiuti.isprambiente.it
- ISPRA-SNPA, Consumo di suolo ed. 2026, dati principali: https://www.snpambiente.it/wp-content/uploads/2026/10/consumo_suolo_2026_dati_principali-1.xlsx
- ISPRA, IdroGEO: https://idrogeo.isprambiente.it (API `api/pir/regioni/<n>`)
- ISPRA, Annuario Ambiente in Italia 2024, Siti contaminati: https://indicatoriambientali.isprambiente.it/sites/default/files/pdf/Ambiente%20in%20Italia%202024/23%20Siti%20contaminati.pdf
- ISPRA-SNPA, Qualità dell'aria in Italia 2025: https://www.isprambiente.gov.it/it/news/qualita-dell2019aria-in-italia-valori-stabili-nel-2025
- ISS, SENTIERI sesto rapporto: https://epiprev.it/pubblicazioni/sentieri-studio-epidemiologico-nazionale-dei-territori-e-degli-insediamenti-esposti-a-rischio-da-inquinamento-sesto-rapporto
- MEF-RGS, Relazione semestrale sul contenzioso Italia-UE, II semestre 2024 (trasmessa il 30/10/2025): https://www.camera.it/temiap/2025/11/18/OCD177-8602.pdf
- Corte di giustizia UE, comunicato 40/25, causa C-515/23: https://curia.europa.eu/jcms/upload/docs/application/pdf/2025-03/cp250040it.pdf
- Corte EDU, Cannavacciuolo e altri c. Italia, 30/1/2025: https://internazionale.camera.it/sites/internazionale/files/osservatorio_cedu/sentenze/CANNAVACCIUOLOANDOTHERS.pdf
- ISTAT, Le statistiche dell'Istat sull'acqua, anni 2020-2024: https://www.istat.it/wp-content/uploads/2025/03/Report-Statistiche-sullacqua_Anni-2020-2024.pdf
- Camera dei deputati, tema Qualità dell'aria: https://temi.camera.it/leg19/temi/aria.html
- Commissione europea, Environmental Implementation Review 2025, Italia: https://op.europa.eu/webpub/env/eir-country-reports-summaries/en/italy.html
- Il Post, 7/7/2025, sulla lettera ANAC sui depuratori (fonte secondaria): https://www.ilpost.it/2025/07/07/anac-depuratori-ritardi-fondi/
