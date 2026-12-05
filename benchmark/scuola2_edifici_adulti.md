# Istruzione più equa, secondo giro: edifici scolastici e adulti che imparano

*Nota di ricerca GovernAI, area 05 (Istruzione), 5 dicembre 2026. Bozza scritta da un agente AI, non rivista da una persona.*
*Script: `dati/script/05g_edifici_adulti.py` (da `dati/script`: `PYTHONIOENCODING=utf-8 python 05g_edifici_adulti.py`). Serie: `dati/serie/05g_*.csv` (14 file), registro `_registro_05g.csv`. Grezzi: `dati/raw/05g_*`.*
*Etichette: **[Fatto]** = numero letto da una fonte; **[Stima]** = calcolo GovernAI; **[Valutazione]** = giudizio.*
*Non ripete: 05-C2 (conto personale di competenze, CPIA serali, congedo di 40 ore, confluenza dell'inoptato 0,30% e del Fondo Nuove Competenze), 05-C5 (scuole aperte), 05-C12 (mense per il tempo pieno), 02-C9 (nucleo di GOL), 03-P9 (aria nelle scuole, cortili verdi), 03-P4 (prevenzione del dissesto). Aggiorna e sostituisce l'azione 4 di `benchmark/scuola_territori.md` («Ogni scuola in chiaro») e i dati sugli edifici del 2018/19.*

## Fonti lette

- **MIM, Anagrafe dell'edilizia scolastica**, open data 2024/25 (agosto 2025): sette file per edificio (anagrafica, età, certificazioni, vincoli e zona sismica, unità strutturali, ambienti, barriere). 39.351 edifici attivi, statali e della Valle d'Aosta; mancano Trento e Bolzano. I dati li inseriscono Comuni e Province.
- **Eurostat**: titolo di studio per regione (`edat_lfse_04`); formazione degli adulti per titolo, condizione e regione (`trng_lfse_02/03/04`); indagine sull'educazione degli adulti AES 2022 (`trng_aes_102/103/104`); formazione nelle imprese CVTS 2020 (`trng_cvt_01s`, `trng_cvt_12s`).
- **OCSE**, PIAAC 2023, nota Paese Italia; **INAPP**, Short report PIAAC ciclo 2 (dati per macroarea e condizione).
- **INAPP**, XXV Rapporto sulla formazione continua 2024-2025 (trasmesso alla Camera il 26/6/2026).
- **Ministero del lavoro**, report di monitoraggio GOL, ottobre 2026 (dati al 31/8/2026).
- **MIM-INDIRE**, primo rapporto nazionale sull'istruzione degli adulti (giugno 2026), letto solo nella sintesi di ItaliaOggi; dati MIM 2025/26 nella sintesi del Sole 24 Ore.
- **Fondazione Agnelli**, Il PNRR per l'istruzione (giugno 2026, dati Italia Domani al 26/2/2026).
- **Cittadinanzattiva**, XXIV Rapporto sulla sicurezza delle scuole (settembre 2026). Fonte secondaria: usa l'Anagrafe MIM, INAIL, Italia Domani al 13/6/2026, la relazione della Corte dei conti sul Rendiconto 2025 e la stampa locale per i crolli.
- **Banca mondiale / MEXT** per il programma antisismico delle scuole giapponesi.

Legambiente (Ecosistema scuola) non è stata usata: i dati di base sono gli stessi dell'Anagrafe.

## In breve

1. **Quattro scuole su dieci sono in zona sismica alta, e tre su quattro di queste non sono a norma antisismica.** In zona 1 o 2 ci sono **17.408 edifici** scolastici (44%). Solo il **23,7%** è progettato con norme antisismiche o adeguato. Per il **39%** lo stato sismico è «non definito». In tutto **12.787 edifici** in zona alta non risultano né progettati, né adeguati, né migliorati: **7.895 sono nel Mezzogiorno**, 1.190 nella sola provincia di Napoli. [Fatto; Stima per i conteggi]
2. **Sei edifici su dieci non hanno l'agibilità o il certificato antincendio.** Ha l'agibilità il **37%** degli edifici e il certificato o la SCIA antincendio il **39%**. Nel Lazio l'agibilità c'è nel **12%** degli edifici, a Roma nell'11%, a Trieste nel 5%. In Valle d'Aosta nell'88%. [Fatto; Stima per le quote]
3. **Le scuole sono vecchie, soprattutto al Nord.** Il **57%** degli edifici con anno noto è stato costruito prima del 1976, cioè prima delle norme antisismiche moderne. L'età media è di **58 anni**: 79 in Liguria, 52 nel Mezzogiorno. Per il 15% degli edifici l'anno non è noto (23% al Sud). [Fatto; Stima]
4. **Mensa e palestra mancano dove servono di più.** Ha una mensa il **55%** dei plessi di primaria: il **22%** in Sicilia, il **3%** a Ragusa, il 12% a Napoli e Catania, contro il 98% di Prato. Ha una palestra il 50%: il **26%** in Calabria. Ogni anno la stampa conta circa **70 crolli** di soffitti e intonaci (68 nell'ultimo anno, 12 feriti). [Fatto]
5. **Il PNRR ha aiutato, ma ha corso di più dove c'era già capacità.** A giugno 2026 erano conclusi o in collaudo il **77%** degli interventi di messa in sicurezza, il **58%** delle mense e solo il **40%** delle 206 nuove scuole. Per i nidi, a febbraio 2026, il Lazio era al 17% e la Sicilia al 21% dei fondi su progetti conclusi, il Trentino-Alto Adige al 77%. Dopo il PNRR il fondo ordinario resta di **1,24 miliardi** l'anno, con circa **2,3 miliardi** non spesi. [Fatto]
6. **Un adulto su tre ha al massimo la licenza media.** Tra i 25 e i 64 anni è il **33,0%** (UE 18,8%): circa **10 milioni** di persone [Stima]. In Sicilia il 43%, in Puglia e Sardegna il 43%, in Campania il 41%; a Trento il 22%. In Sardegna lo è il **49%** degli uomini. Le donne stanno meglio degli uomini (30% contro 36%). Dieci anni fa era il 40%. [Fatto]
7. **Le competenze sono basse e peggiorano al Sud.** In PIAAC 2023 il **35%** degli adulti è al livello 1 o sotto in lettura (OCSE 26%). Al Sud il **49%**, nelle Isole il **53%**, al Nord-est il 21%. Dal 2012 i lettori deboli sono cresciuti di **14 punti al Sud e 19 nelle Isole**; al Nord sono stabili. [Fatto]
8. **La formazione va a chi ne ha meno bisogno.** Nelle ultime 4 settimane si è formato il **4,4%** degli adulti con licenza media, contro il **20,2%** dei laureati (2025). In un anno (AES 2022) il 15,9% contro il 66,7%; tra chi fa lavori elementari il 24%. Nelle imprese con 10-49 addetti un'impresa su tre non fa formazione. I Fondi interprofessionali ricevono in pratica lo **0,21%** del monte salari, non lo 0,30%: lo Stato ne trattiene 120 milioni l'anno e il 20% non è assegnato. [Fatto]

---

## 1. Edifici scolastici

Fonte per tutto il capitolo, salvo indicazione: MIM, Anagrafe edilizia scolastica 2024/25, elaborazione GovernAI (serie `05g_edifici_regioni`, `05g_edifici_province`, `05g_zona_stato_sismico`, `05g_primaria_mensa_palestra`). Un edificio conta «sì» se almeno uno dei suoi punti di erogazione del servizio dice sì. I nostri totali coincidono con quelli di Cittadinanzattiva (39.351 edifici, 17.408 in zona 1-2, agibilità al 37%).

### Rischio sismico

- **[Fatto] Zona sismica e stato degli edifici** (numero di edifici):

  | Zona sismica del comune | Progettato o adeguato | Solo migliorato | Nessun intervento registrato | Stato non definito | Totale |
  |---|---|---|---|---|---|
  | 1 (più alta) | 797 | 51 | 798 | 1.189 | 2.835 |
  | 2 | 3.335 | 438 | 5.146 | 5.654 | 14.573 |
  | 3 | 2.275 | 434 | 8.737 | 4.435 | 15.881 |
  | 4 | 426 | 115 | 4.004 | 1.517 | 6.062 |
  | Totale | 6.833 | 1.038 | 18.685 | 12.795 | 39.351 |

- **[Stima] Dove sono i 12.787 edifici in zona 1-2 senza interventi registrati.** Campania 2.712, Sicilia 2.326, Calabria 1.576, Lazio 1.233, Veneto 1.049. Per provincia: Napoli 1.190, Cosenza 595, Salerno 555, Catania 554, Palermo 538, Caserta 532, Roma 500.
- **[Stima] Quanto è sicuro chi è in zona alta.** In zona 1-2 è progettato o adeguato il 24% degli edifici: il 51% in Friuli-Venezia Giulia, il 46% nelle Marche e in Molise (regioni colpite da terremoti), il 15% in Campania, il 13% nel Lazio, l'11% a Napoli e a Salerno. Lo stato «non definito» è il 62% in Abruzzo, il 60% in Campania, il 64% a Napoli.
- **[Fatto] Il PNRR ha finanziato 864 interventi** di adeguamento o miglioramento sismico (Cittadinanzattiva). Con questi gli edifici adeguati o migliorati salgono da 6.371 a 7.235, cioè meno di uno su cinque.
- **[Fatto] L'obbligo di verifica c'è da vent'anni.** L'ordinanza 3274/2003 della Protezione civile chiedeva di verificare la vulnerabilità sismica degli edifici «rilevanti», scuole comprese; il termine è stato più volte prorogato (da verificare sul testo vigente). [Valutazione] Un «non definito» su quattro edifici in zona alta vuol dire che la verifica in molti casi non è stata fatta, o non è stata caricata.

### Certificati e sicurezza interna

- **[Fatto] Certificati per edificio, 2024/25:** agibilità 37,2% (Mezzogiorno 26,6%, Centro-Nord 43,7%); antincendio, cioè certificato di prevenzione incendi o SCIA, 38,6% (27,8% e 45,1%); collaudo statico di tutte le unità strutturali 52%; piano di evacuazione 83%.
- **[Fatto] Le regioni peggiori per l'agibilità:** Lazio 12,3%, Sardegna 14,3%, Sicilia 21,4%. Per l'antincendio: Lazio 14,5%, Calabria 20,8%, Sardegna 24,2%, Campania 27%. Province con meno agibilità: Trieste 5%, Cagliari 10%, Latina 10%, Roma 11%, Rieti 11%.
- **[Valutazione] Il dato misura anche la burocrazia.** Il Lazio ha più tempo pieno d'Italia e il 12% di edifici agibili: in parte sono certificati non caricati. La Corte dei conti (Rendiconto 2025) scrive che l'Anagrafe è incompleta e che i piccoli enti non hanno tecnici per aggiornarla.
- **[Fatto] Crolli e infortuni** (Cittadinanzattiva). Tra settembre 2025 e agosto 2026: **68 crolli** di intonaci, controsoffitti e solai, 12 feriti; l'anno prima 71. Lombardia 13, Sicilia 10, Liguria 7, Lazio 6. Il conteggio viene dalla stampa locale: non esiste un registro ufficiale. Gli infortuni di studenti denunciati all'INAIL sono stati **80.871** nel 2025 (+3,8%).
- **[Fatto] Altri rischi** (Cittadinanzattiva, incrocio con le mappe ISPRA). 7.543 edifici (19%) sono in aree a pericolosità idraulica, 1.253 nella più alta; 842 in aree a frana elevata o molto elevata. L'INAIL stima oltre 14.000 edifici scolastici con possibile amianto. Solo il 7,4% delle scuole ha raffrescamento o ventilazione (tema di 03-P9).

### Età, mensa, palestra, barriere

- **[Fatto] Età.** Costruito prima del 1976: 57% degli edifici con anno noto (Piemonte 65%, Liguria 74%; Mezzogiorno 51%). Costruito dal 2009: 4,8%. Anno non noto: 15% (Campania 30%, Napoli 47%).
- **[Fatto] Mensa nei plessi di primaria, 2024/25:** 54,6% in Italia. Sicilia 22,5%, Calabria 31%, Campania 27%, Molise 38%, Abruzzo 40%, Lazio 42%; Toscana 87%, Liguria 83%, Piemonte 82%. Sotto il 30% ci sono 13 province su 104: Ragusa 3%, Napoli 12,5%, Catania 12,6%, Agrigento e Palermo 18%, Latina 19%. Il dato non si confronta con il 37,6% del 2018/19 di `scuola_territori.md`: il file è cambiato.
- **[Fatto] Palestra nei plessi di primaria:** 49,6%. Calabria 26%, Sicilia 29%, Campania 33%, Umbria 35%. Sugli edifici di ogni ordine: 38%.
- **[Fatto] Barriere.** L'83% degli edifici dichiara «accorgimenti» contro le barriere, ma solo il 32% ha un ascensore per persone con disabilità (Mezzogiorno 24%). Il dato ISTAT sull'accessibilità vera (40% delle scuole) è in `scuola_gruppi.md`.

### PNRR e fondi ordinari

- **[Fatto] Stato degli interventi al 13 giugno 2026** (Cittadinanzattiva su Italia Domani):

  | Linea | Interventi | Fondi PNRR | Conclusi o in collaudo |
  |---|---|---|---|
  | Nuove scuole (sostituzione di edifici) | 206 | 1,15 mld | 40% |
  | Nidi e infanzia | 3.841 | 4,38 mld | 50% |
  | Mense | 1.993 | 0,95 mld | 58% |
  | Messa in sicurezza | 3.079 | 4,87 mld | 77% (Sicilia 52%, Veneto 90%) |
  | Palestre | 408 | 0,31 mld | 69% (Marche 45%, Lazio 55%, Campania 57%) |

- **[Fatto] Spesa al 26 febbraio 2026** (Fondazione Agnelli, tab. 1): messa in sicurezza 58% del finanziamento PNRR, sport 55%, nidi 48%, nuove scuole 48%, mense 40%. Le nuove mense costruite sono 935, di cui 520 al Sud.
- **[Fatto] Nidi per regione** (fondi su progetti conclusi o in fase conclusiva, febbraio 2026): Trentino-Alto Adige 77%, Friuli-Venezia Giulia 68%, Veneto 58%; Puglia e Calabria 23%, Sicilia 21%, Lazio 17%. Solo il 15% dei Comuni sotto i 1.000 abitanti ha avuto un progetto (media 35%).
- **[Fatto] Palestre: la domanda era otto volte l'offerta.** Al primo avviso gli enti hanno presentato 2.555 progetti per oltre 2 miliardi; ne sono stati finanziati 408.
- **[Fatto] Fondi ordinari** (Corte dei conti, citata da Cittadinanzattiva). Nel 2025 gli investimenti per l'edilizia scolastica sono stati tagliati di 307 milioni (−20%). Lo stanziamento definitivo del Fondo unico è di 1,24 miliardi, ma il Ministero ha speso il 26% e ha circa 2,3 miliardi di residui. L'8 per mille dello Stato scelto per l'edilizia scolastica vale 70 milioni (2025). Il MIM contesta i dati della Corte.
- **[Valutazione] Il problema non sono solo i soldi.** Il PNRR è andato più veloce al Nord e nei Comuni grandi. I fondi ordinari restano non spesi. I Comuni piccoli e molte Province non hanno tecnici per progettare. Senza capacità tecnica, più fondi diventano più residui.

## 2. Adulti con poche competenze

### Quanti sono e dove

- **[Fatto] Adulti 25-64 con al più la licenza media, 2025** (Eurostat `edat_lfse_04`; `05g_adulti_licenza_media_regioni.csv`):

  | | Totale | Donne | Uomini |
  |---|---|---|---|
  | Italia | **33,0** | 30,4 | 35,7 |
  | UE | 18,8 | 17,6 | 20,0 |
  | Sicilia | 43,4 | 42,0 | 44,8 |
  | Sardegna | 42,8 | 37,1 | **48,5** |
  | Puglia | 42,6 | 41,6 | 43,5 |
  | Campania | 41,2 | 39,8 | 42,7 |
  | Calabria | 39,0 | 37,6 | 40,5 |
  | Valle d'Aosta | 36,4 | 32,4 | 40,4 |
  | Lombardia | 30,2 | 26,8 | 33,6 |
  | Trento | 22,1 | 18,5 | 25,6 |

  La quota scende di circa 0,7 punti l'anno (40,1% nel 2015), soprattutto perché escono le generazioni anziane. [Stima] A questo ritmo l'Italia arriverebbe alla media UE di oggi verso il 2045.
- **[Fatto] Competenze (PIAAC 2023, 16-65 anni).** Lettura: 245 punti (OCSE 260); numeri 244. Al livello 1 o sotto: 35% in lettura, 35% in matematica, 46% nel problem solving (OCSE 26%, 25%, 29%). Il 26% è debole in tutti e tre i campi (OCSE 18%).
- **[Fatto] Per territorio** (INAPP): lettura 262 punti al Nord-est, 255 al Nord-ovest, 253 al Centro, **225 al Sud e 223 nelle Isole**. Lettori deboli: 21% Nord-est, 30% Nord-ovest, 28% Centro, **49% Sud, 53% Isole**. Nel 2012 in Italia erano il 27,7%, nel 2023 il 34,6%.
- **[Fatto] Per gruppo.** Tra diplomati e non diplomati ci sono 35 punti di differenza in lettura (OCSE 43): chi ha poco titolo in Italia sa relativamente di più che altrove, ma chi ha molto titolo sa meno. Tra stranieri nati all'estero e italiani: 30 punti, 13 a parità di età, istruzione e altro. Uomini e donne: pari in lettura, 7 punti a favore degli uomini in matematica. Chi aveva 44-54 anni nel 2012 ha perso 18 punti in undici anni: le competenze che non si usano si perdono.
- **[Fatto] Lavoro e competenze** (INAPP, 25-65 anni): lettura 251 tra gli occupati, 228 tra i disoccupati, 223 tra gli inattivi. Al Sud 235, 210 e 207: i disoccupati del Sud sono 36 punti sotto la media OCSE dei disoccupati.

### Chi si forma

- **[Fatto] Ultime 4 settimane, 25-64 anni, 2025** (`trng_lfse_03`, `trng_lfse_02`, `trng_lfse_04`): licenza media **4,4%** (UE 5,9%), diploma 10,8%, laurea 20,2%. Occupati 10,5% (UE 14,3%), disoccupati **10,1%** (UE 15,9%), inattivi 11,8% (UE 10,2%). Per regione: Sicilia 7,2%, Puglia 8,2%, Campania 8,6%, Trento 14,9%, Friuli-Venezia Giulia 13,7%. Nel 2024 il dato sui meno istruiti era 2,9%: è una serie che oscilla.
- **[Fatto] Dodici mesi, AES 2022** (`trng_aes_102/103/104`): con licenza media **15,9%** (UE 25,1%; era 21,2% nel 2016), con laurea 66,7% (UE 65,7%). Il divario è tutto in basso: i laureati italiani si formano come quelli europei. Disoccupati 19,0% (UE 29,2%), inattivi 17,3% (UE 24,4%). Per professione: lavori elementari **24,4%**, operai e artigiani 28,6%, professioni alte 63,1%.
- **[Fatto] Imprese (CVTS 2020).** Non fa formazione il 33,9% delle imprese con 10-49 addetti, il 4,5% di quelle con 250 e più. Partecipa ai corsi il 30,4% degli addetti nelle piccole e il 58% nelle grandi. Secondo l'INAPP investe in formazione circa il 70% delle grandi imprese e meno di un terzo delle micro. Le imprese sotto i 10 addetti non sono nell'indagine europea.
- **[Fatto] Fondi interprofessionali** (INAPP, XXV Rapporto). Il contributo dello 0,30% sul monte salari ha superato **1,2 miliardi** nel 2024. Circa il 20% è «inoptato» (le imprese non scelgono un Fondo e i soldi non vanno ai Fondi). Lo Stato trattiene 120 milioni l'anno dall'optato dal 2015 (legge 190/2014). Ai Fondi arriva così l'equivalente dello **0,21%**. I Fondi coprono 761.629 imprese e 10,3 milioni di lavoratori; l'impresa media aderente ha 13,5 dipendenti. Hanno coinvolto oltre 1,7 milioni di lavoratori nel 2024.
- **[Fatto] Chi formano i Fondi.** Non esiste un dato pubblico completo per qualifica e titolo. In un campione di piani conclusi a maggio 2025 (219.828 lavoratori) il 57% era impiegato, il 37% operaio; il 25% laureato e solo un quarto senza diploma. In un'altra misura per lavoratori in cassa integrazione (14.670 lavoratori) gli operai erano il 63%. Nel 2024 i Fondi hanno speso 328 milioni con avvisi pubblici, contro circa 600 nel 2023.
- **[Fatto] GOL e la formazione dei disoccupati** (report di ottobre 2026, dati al 31/8/2026). Presi in carico 5,19 milioni; beneficiari 3,88 milioni; formati **1,06 milioni**, di cui il 69% in competenze digitali. Il 40% dei formati è nel percorso 1, il più vicino al lavoro; solo il **4,7%** nel percorso 4, per chi è più lontano. Si forma il 28% dei presi in carico in Veneto, il 13% in Sicilia, il 10% in Molise e Sardegna. [Valutazione] Il report non dice il titolo di studio dei formati: non sappiamo se GOL ha raggiunto chi ha solo la licenza media.
- **[Fatto] CPIA e istruzione degli adulti** (MIM-INDIRE, giugno 2026, nella sintesi di ItaliaOggi; anno non indicato, probabilmente 2024/25). Oltre 524.000 adulti in formazione, più del 75% stranieri. 130 CPIA con 936 sedi. Iscritti: **178.637** all'italiano per stranieri, **64.312** al primo livello (licenza media), **83.695** al secondo livello (diploma serale). Il 64% degli iscritti è a rischio di abbandono. 16.678 detenuti studiano. Per il 2025/26 il MIM dà 337.045 iscritti e 184.946 nei corsi di italiano: i due perimetri non coincidono. I posti per alfabetizzazione e primo livello sono passati da 5.193 a 5.687 in quattro anni.
- **[Stima] Il primo livello raggiunge pochissimi italiani.** 64.000 iscritti al primo livello e 84.000 al serale, in gran parte stranieri, contro circa 10 milioni di adulti con al più la licenza media: circa l'1,5% l'anno.

---

## Cosa funziona altrove

- **[Fatto] Giappone: un programma nazionale e una scadenza.** Le scuole pubbliche antisismiche erano il 44,5% nel 2002. Con diagnosi obbligatoria, contributo dello Stato maggiorato per gli edifici più a rischio e pubblicazione dei dati per comune, elementari e medie sono arrivate al **98% nel 2016**, il 99% nel 2018 (MEXT; Banca mondiale, GPSS: https://www.preventionweb.net/files/61551_csspolicycasestudyjapanguidinglocal.pdf; https://www.nippon.com/en/japan-data/h01098). [Valutazione] La differenza con l'Italia non è la tecnica: è la diagnosi obbligatoria con dati pubblici, e un fondo statale pluriennale legato a quella diagnosi.
- **[Fatto, da verificare sul testo] Edifici e apprendimenti in Italia.** Uno studio sulle scuole ricostruite o rinnovate dopo il terremoto emiliano del 2012 trova un effetto positivo della spesa in infrastrutture sui punteggi INVALSI (Belmonte, Bove, D'Inverno e Modica, *Economics of Education Review*, 2020). Negli Stati Uniti la costruzione di nuove scuole a New Haven ha migliorato i punteggi in lettura (Neilson e Zimmerman, *Journal of Public Economics*, 2014). Le stime per altri contesti sono più incerte.
- **[Fatto] Il caldo riduce l'apprendimento.** Negli Stati Uniti ogni grado Fahrenheit in più di media nell'anno scolastico riduce l'apprendimento di circa l'1%; l'aria condizionata annulla quasi tutto l'effetto (Park, Goodman, Hurwitz e Smith, *AEJ: Economic Policy*, 2020). Tema già in 03-P9.
- **[Fatto] UE: il 3% l'anno degli edifici pubblici va rinnovato.** La direttiva (UE) 2023/1791 sull'efficienza energetica (art. 6) chiede di ristrutturare ogni anno almeno il 3% della superficie degli edifici di tutti gli enti pubblici, Comuni e Province compresi, fino a edifici a energia quasi zero. [Valutazione] Unire rinnovo energetico e sismico nelle scuole risponde a un obbligo europeo che c'è già.
- **[Fatto] Portogallo: riconoscere ciò che gli adulti sanno.** Con i centri «Novas Oportunidades» (2005-2012) oltre un milione di adulti si è iscritto a percorsi per ottenere la licenza o il diploma, molti tramite il riconoscimento delle competenze acquisite al lavoro (RVCC). Gli effetti sui salari misurati sono piccoli; quelli sul titolo e sulla partecipazione grandi. Il programma è ripreso con «Qualifica» (OCSE, *Skills Strategy Portugal*, 2018; cifre da verificare).
- **[Fatto] Norvegia e Danimarca: portare la formazione nel posto di lavoro.** La Norvegia finanzia corsi di lettura, numeri e digitale fatti in azienda, in orario di lavoro, per i lavoratori con poche competenze (programma SkillsPlus, oggi «Kompetanseprogrammet»). La Danimarca paga un'indennità al posto del salario a chi ha poco titolo e segue corsi professionali (VEU-godtgørelse). (OCSE, *Getting Skills Right*; da verificare le valutazioni d'impatto.)
- **[Fatto, da verificare] Austria: i congedi formativi generici vanno a chi ha già titolo.** Nel 2025 l'Austria ha abolito il sostegno al congedo formativo (Weiterbildungsgeld): era usato soprattutto da persone istruite, spesso dopo la maternità, con molto «effetto peso morto». Lo ha sostituito nel 2026 con uno strumento più mirato. [Valutazione] Conferma la scelta di 05-C2 di dare di più a chi ha meno titolo.
- **[Fatto] Regno Unito: i rappresentanti sindacali per l'apprendimento.** Il Union Learning Fund (1998-2021) finanziava delegati che portavano i colleghi meno istruiti ai corsi; le valutazioni indicavano più partecipazione dei lavoratori poco qualificati. È stato chiuso nel 2021. [Valutazione] In Italia i Fondi interprofessionali sono già bilaterali: possono fare la stessa cosa.

## Azioni candidate

Le azioni 1-4 riguardano gli edifici, le 5-7 gli adulti. Gli importi sono stime GovernAI [Stima], in miliardi di euro l'anno.

**Vincoli comuni.** *Costituzione*: gli edifici scolastici sono di proprietà e a carico dei Comuni (infanzia, primaria, media) e delle Province e Città metropolitane (superiori) per la legge 23/1996. Lo Stato può: fissare norme tecniche di sicurezza (testo unico dell'edilizia, norme tecniche per le costruzioni), finanziare, fissare livelli essenziali (art. 117, c. 2, lett. m e n), legare i fondi a condizioni, e usare i poteri sostitutivi se l'ente non agisce (art. 120). Protezione civile e governo del territorio sono materie concorrenti: serve l'intesa in Conferenza unificata. Un nuovo obbligo per gli enti va finanziato (art. 119), altrimenti resta sulla carta nei Comuni più poveri. La formazione professionale è delle Regioni (art. 117, c. 4); l'istruzione degli adulti nei CPIA è statale. *UE*: i lavori sulle scuole pubbliche non sono aiuti di Stato; la formazione pagata alle imprese sì, ma rientra nel regolamento generale di esenzione (GBER, art. 31). La politica di coesione 2021-27 e 2028-34 può finanziare prevenzione sismica, efficienza energetica e infrastrutture educative.

| # | Azione | Che cosa cambia | Costo (mld €/anno) | Chi paga | Copertura | Strumento | Sovrapposizioni |
|---|---|---|---|---|---|---|---|
| 1 | **Ogni scuola in regola e in chiaro** | (a) In tre anni ogni edificio in zona 1-2 con stato sismico «non definito» o senza interventi (12.787) ha una verifica di vulnerabilità con un indice di rischio. (b) Un fascicolo pubblico per edificio, in dati aperti: zona, indice di rischio, agibilità, antincendio, collaudo, amianto, mensa, palestra, barriere, data dell'ultimo controllo dei solai. (c) Chi non carica i dati perde la priorità nei fondi; dopo una diffida, il Ministero nomina un commissario. (d) Un registro ufficiale dei crolli e dei distacchi, al posto della rassegna stampa. | 0,07-0,13 per tre anni: 12.800 verifiche × 15.000-30.000 € = 0,19-0,38 una tantum; anagrafe e registro 0,01 | Stato (verifiche), enti proprietari (dati) | Residui del Fondo unico per l'edilizia scolastica (circa 2,3 mld non spesi) e quota dell'8 per mille statale per l'edilizia scolastica (70 milioni) | Legge + decreto MIM d'intesa in Conferenza unificata; poteri sostitutivi art. 120 | Sostituisce l'azione 4 di `scuola_territori.md`. Coordinarsi con 03-P4 (mappa dei rischi) e 03-P9 (scuole esposte all'inquinamento) |
| 2 | **Piano scuole sicure 2028-2040, sul modello giapponese** | Un fondo pluriennale per adeguare o sostituire gli edifici in zona 1-2 con indice di rischio alto, nell'ordine dell'indice. Contributo statale più alto (fino al 90-100%) per i Comuni piccoli e del Sud; ogni intervento unisce sicurezza sismica, antincendio, barriere ed efficienza energetica (direttiva 2023/1791). Dove gli alunni calano, si sostituiscono due edifici vecchi con uno nuovo invece di ripararli entrambi. Obiettivo: in zona 1-2 dal 24% di edifici sicuri al 60% nel 2032 e al 95% nel 2040. | 0,4-0,6 in più del Fondo unico attuale: circa 6.000-8.000 edifici × 0,8-1,2 mln € in 13 anni [stima con ipotesi da verificare sulle verifiche dell'azione 1] | Stato e UE; cofinanziamento degli enti solo dove possono | Politica di coesione 2028-34 (prevenzione ed efficienza); prestiti BEI (sono debito); un fondo strutturale nella legge di bilancio. Da individuare con l'agente coperture: oggi non c'è una copertura libera nel menu | Legge pluriennale + programmazione triennale (legge 23/1996, art. 4) | Si coordina con 03-P4 (fondo nazionale per la prevenzione): stessa logica, edifici diversi. Le mense nuove restano in 05-C12 |
| 3 | **Agibilità e antincendio in cinque anni** | Ogni edificio scolastico ha agibilità e antincendio entro il 2032, oppure un piano dei lavori con date certe e pubblico. Prima le province sotto il 20% (Roma, Latina, Rieti, Trieste, Cagliari, Messina, Frosinone). Basta proroghe generali: le deroghe si danno edificio per edificio. | 0,15-0,30 per cinque anni: circa la metà dei 24.000 edifici senza certificato ha bisogno di lavori, a 60.000-120.000 € [Stima molto incerta] | Stato, enti proprietari | Come l'azione 2; in parte residui del Fondo unico | Legge (fine delle proroghe generali) + decreto attuativo con Interno (Vigili del fuoco) | Nessuna scheda esistente |
| 4 | **Tecnici per i Comuni che non li hanno** | Una struttura nazionale (o regionale, dove la Regione la vuole) progetta, appalta e segue i lavori per conto dei Comuni sotto i 5.000 abitanti e delle Province che lo chiedono. Bandi a graduatoria sul rischio e sul bisogno, non a sportello. | 0,03-0,05 (300-500 tecnici) | Stato | Riordino delle risorse per la progettazione degli enti locali già in bilancio (da verificare) | Legge; convenzioni con gli enti | Si appoggia alle strutture di 09-C15 (PA alla pari) se prevedono un supporto tecnico |
| 5 | **Una palestra per ogni istituto** | Le scuole primarie e medie senza palestra, a partire dalle province sotto il 35% (Calabria, Sicilia, Campania), ottengono una palestra nuova o condivisa con il Comune, aperta al quartiere il pomeriggio. Si finanziano i progetti già presentati e non finanziati al primo avviso PNRR (2.555 richieste, 408 finanziate). | 0,10-0,15 per dieci anni: circa 1.000-1.500 palestre × 1 mln € | Stato, Comuni | Politica di coesione 2028-34; Sport e salute (da verificare) | Avviso nazionale con graduatoria sul bisogno | Si integra con 05-C5 (scuole aperte) e con SF08 (sport a scuola al posto della detrazione) |
| 6 | **La seconda occasione per il titolo di studio** | (a) Ogni adulto senza diploma può ottenere licenza o diploma con percorsi brevi e a moduli, anche a distanza e la sera, con il riconoscimento di ciò che ha imparato lavorando (come il RVCC portoghese), certificato dai CPIA e dagli istituti serali. (b) 1.500 posti in più nei CPIA, prima al Sud, per il primo livello e il secondo livello. (c) Chi ha al più la licenza media e si rivolge a un Centro per l'impiego, all'INPS o al patronato riceve una proposta concreta (orario, sede, durata). Obiettivo: 150.000 adulti in più l'anno con un titolo o un certificato di competenze. | 0,08-0,12: posti 1.500 × 40.000 € = 0,06; riconoscimento e orientamento 0,02-0,04; materiali a distanza 0,01 | Stato | Organico liberato dal calo degli alunni (RA60), se non già tutto usato da 05-C11 e 05-C12; fondi europei FSE+ fino al 2029 | Legge (modifica del DPR 263/2012 sui CPIA) + decreto sul riconoscimento delle competenze (d.lgs. 13/2013) | 05-C2 paga la «dote» e i corsi serali di lettura e numeri: qui si aggiunge il titolo di studio e il riconoscimento. Non contare due volte i posti CPIA |
| 7 | **La formazione arriva a chi ha meno** | (a) Nei Fondi interprofessionali una quota minima delle risorse (per esempio il 25% degli avvisi) va a lavoratori senza diploma, operai e micro imprese; ogni Fondo pubblica ogni anno chi ha formato, per qualifica, titolo, età, sesso, territorio e dimensione d'impresa. (b) Nel nucleo di GOL (02-C9) chi non ha il diploma fa una prova delle competenze di base e, se serve, un modulo certificato; GOL pubblica i formati per titolo di studio. (c) Variante: lo Stato rinuncia ai 120 milioni l'anno che trattiene dai Fondi, a condizione che vadano alla quota per chi ha meno. | (a) e (b) meno di 0,01; (c) 0,12 di minori entrate | Imprese (già pagano lo 0,30%); Stato per la variante | (a) e (b) a costo zero; (c) da coprire con l'agente coperture | Legge (modifica dell'art. 118 della legge 388/2000 e della legge 190/2014) + linee guida del Ministero del lavoro | 05-C2 sposta l'inoptato verso il Conto: qui si regola l'optato, che resta ai Fondi. 02-C9 per GOL |

**Ordine di grandezza complessivo** [Stima]: **0,9-1,4 miliardi l'anno** nei primi anni (azioni 1-7, con la variante 7c), di cui 0,6-0,9 per le azioni 2 e 3, a tempo. La proposta di Cittadinanzattiva è di 1 miliardo l'anno in più per l'edilizia scolastica. Le azioni 1, 4 e 7(a-b) costano poco e sono la base di tutte le altre: senza dati e senza tecnici, i soldi delle azioni 2 e 3 non si spendono.

**Una variante leggera** [Stima]: azioni 1, 4, 6 e 7 senza variante (c), con l'azione 2 limitata agli edifici in zona 1 e ai Comuni sotto i 5.000 abitanti: circa **0,3-0,4 miliardi l'anno**.

## Scelte politiche aperte [Valutazione]

1. **Chi decide sugli edifici.** Lo Stato può prendere in mano progettazione e priorità (più veloce, più uguale) oppure lasciarle a Comuni e Province (più vicino, ma lento dove mancano tecnici). Una via di mezzo: lo Stato decide l'ordine con un indice di rischio pubblico e interviene solo dove l'ente non agisce.
2. **Riparare tutto o ricostruire meno.** Con il calo degli alunni, sostituire due edifici vecchi con uno nuovo costa meno e rende di più. Ma chiudere la scuola di un paese o di un quartiere ha un costo sociale, soprattutto nelle aree interne.
3. **Obbligare o invitare gli adulti.** Chi riceve NASpI o Assegno di inclusione senza diploma potrebbe dover fare un percorso di competenze di base. Funziona di più, ma può diventare una sanzione per chi ha già poco. La proposta oggi è un invito attivo.
4. **Quanto vincolare i Fondi interprofessionali.** Sono soldi delle imprese gestiti dalle parti sociali. Una quota per chi ha meno titolo è giusta, ma riduce la libertà delle imprese; in cambio lo Stato potrebbe restituire i 120 milioni che trattiene.

## Dati mancanti

- **Indice di rischio sismico per edificio.** L'Anagrafe dice se un edificio è adeguato, non quanto è vulnerabile. Le verifiche fatte non sono pubbliche.
- **Completezza dell'Anagrafe.** Età ignota per il 15% degli edifici (47% a Napoli); stato sismico non definito per il 39% in zona alta. Un «no» può essere «non caricato».
- **Crolli e incidenti.** Non c'è un registro ufficiale: si usa la rassegna stampa di Cittadinanzattiva.
- **PNRR per regione e provincia** su mense, palestre e messa in sicurezza: c'è in Italia Domani, ma non lo abbiamo scaricato (file molto grande). Il dato per regione qui è parziale e di fonte secondaria.
- **CPIA.** Nessun open data per regione su iscritti, titoli rilasciati e cittadinanza; il rapporto MIM-INDIRE non è stato letto per intero.
- **Fondi interprofessionali.** Nessun dato pubblico e completo su chi viene formato per qualifica, titolo e dimensione d'impresa.
- **GOL.** Il monitoraggio non dà i formati per titolo di studio né gli esiti per gruppo.
- **PIAAC per regione.** Solo per cinque macroaree; il prossimo ciclo può avere un campione regionale se l'Italia lo paga.
- **Micro imprese.** L'indagine europea CVTS non copre le imprese sotto i 10 addetti, dove lavora quasi metà degli occupati privati.

## Fonti con URL

- MIM, Anagrafe dell'edilizia scolastica, open data: https://dati.istruzione.it/opendata/opendata/catalogo/elements1/?area=Edilizia%20Scolastica (file `EDIANAGRAFESTA`, `EDIETAORIGINESTA`, `EDICONSICUREZZASTA`, `EDIVINCOLISTA`, `EDIAMBFUNZSTA`, `EDISUPBARARCSTA` 2024/25 e `EDIUNITASTRUTSTA20242520250806`)
- Eurostat, API: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/ (`edat_lfse_04`, `trng_lfse_02`, `trng_lfse_03`, `trng_lfse_04`, `trng_aes_102`, `trng_aes_103`, `trng_aes_104`, `trng_cvt_01s`, `trng_cvt_12s`)
- OCSE, Survey of Adult Skills 2023, Country note Italy: https://inapp.gov.it/wp-content/uploads/Non-organizzati/PIAAC_IIc_Country-note_EN.pdf
- INAPP, Short report PIAAC ciclo 2: https://www.inapp.gov.it/wp-content/uploads/Non-organizzati/INAPP-PIAAC-Short-report.pdf
- INAPP, XXV Rapporto sulla formazione continua 2024-2025: https://www.camera.it/temiap/2026/07/06/OCD177-9107.pdf
- Teleborsa, sintesi del XXV Rapporto INAPP (8/7/2026): https://www.teleborsa.it/AMP/News/2026/07/08/inapp-formazione-continua-tornata-ai-livelli-pre-covid-coinvolti-oltre-1-7-milioni-di-lavoratori-83.html
- Ministero del lavoro, report di monitoraggio GOL, ottobre 2026: https://www.lavoro.gov.it/strumenti-e-servizi/report-monitoraggio-programma-gol-ottobre-2026
- ItaliaOggi, sintesi del rapporto MIM-INDIRE sull'istruzione degli adulti (9/6/2026): https://www.italiaoggi.it/settori/scuola/istruzione-adulti-oltre-mezzo-milione-in-formazione-irywcavd
- Il Sole 24 Ore, dati MIM sui CPIA 2025/26: https://en.ilsole24ore.com/art/almost-185000-foreign-nationals-have-attended-literacy-and-italian-language-courses-AJ0O7CUB
- Cittadinanzattiva, XXIV Rapporto sulla sicurezza delle scuole, abstract: https://certifico.com/component/attachments/download/63808 ; rapporto completo: https://certifico.com/component/attachments/download/63807 ; pagina: https://certifico.com/news/xxiv-rapporto-sulla-sicurezza-delle-scuole-2026
- Corte dei conti, Relazione sul Rendiconto generale dello Stato 2025, vol. II, tomo I, pp. 343-345 (citata da Cittadinanzattiva): https://www.corteconti.it/Download?id=b3432906-346e-4e22-9749-b2c5704e00dc
- Fondazione Agnelli, Il PNRR per l'istruzione (giugno 2026): https://www.fondazioneagnelli.it/wp-content/uploads/2026/06/PNRR_istruzione_2026.pdf ; comunicato: https://www.fondazioneagnelli.it/wp-content/uploads/2026/06/CS-FONDAZIONE-AGNELLI-PNRR-ISTRUZIONE-FINALE-23062026.pdf
- Banca mondiale GPSS / PreventionWeb, Giappone: https://www.preventionweb.net/files/61551_csspolicycasestudyjapanguidinglocal.pdf ; Nippon.com: https://www.nippon.com/en/japan-data/h01098
- Direttiva (UE) 2023/1791 sull'efficienza energetica: https://eur-lex.europa.eu/eli/dir/2023/1791/oj
- Studi citati (non letti in questa sessione, da verificare sul testo): Belmonte, Bove, D'Inverno e Modica, *Economics of Education Review* (2020); Neilson e Zimmerman, *Journal of Public Economics* (2014); Park, Goodman, Hurwitz e Smith, *American Economic Journal: Economic Policy* (2020); OCSE, *Skills Strategy Portugal* (2018) e *Getting Skills Right*.
