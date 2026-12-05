# Sanità più equa, secondo giro: quanto guadagni. Spesa privata e farmaci

*Ricerca del 5 dicembre 2026. Bozza scritta da un agente AI, non rivista da una persona. Completa `benchmark/sanita_accesso.md` (primo giro: rinunce per quinto, ticket, detrazione per reddito, intramoenia) e non ne ripete i numeri, salvo quando servono per il confronto.*

Dati: `dati/script/06e_sanita_spesa_privata.py` → `dati/serie/06e_*.csv` (registro `_registro_06e.csv`); copie dei file in `dati/raw/06e_*`. Le tabelle AIFA sono trascritte dal PDF; le cifre lette nei documenti sono in `06e_cifre_trascritte`, le stime delle azioni in `06e_stime_azioni`.
Etichette: [Fatto] dato ufficiale riportato com'è; [Stima] calcolo nostro sui dati ufficiali; [Valutazione] giudizio.

## Fonti lette

- Eurostat, conti della sanità per regime di finanziamento (hlth_sha11_hf), 2015-2025, Italia e 8 confronti.
- Eurostat, consumi finali delle famiglie (nama_10_fcs), per ricalcolare l'indicatore OCSE «spesa di tasca propria in % dei consumi».
- Eurostat, EHIS 2019, rinuncia per motivi economici per tipo di cura e quinto (hlth_ehis_un2i).
- Eurostat, EU-SILC, rinuncia per costo per regione (hlth_silc_08_r), 2021-2025.
- ISTAT, *Spese per consumi delle famiglie, anno 2025* (ottobre 2026), report e tavole allegate.
- AIFA, *L'uso dei farmaci in Italia. Rapporto OsMed 2025* (luglio 2026): tab. 1.3.1, 1.3.3, par. 1.8, 2.1, 6.3.
- OMS Europa, *Can people afford to pay for health care? New evidence on financial protection in Italy* (2025), cap. 6 e raccomandazioni; brief OMS di dicembre 2025 su tetti legati al reddito, prezzo di riferimento, Estonia, Finlandia.
- Corte dei conti, audizione sul DPFP 2026 (ottobre 2026), parte sulla sanità integrativa.
- Osservatorio conti pubblici italiani (Geraci, Turati), *Il ruolo dei fondi sanitari integrativi* (febbraio 2025), su dati del Ministero della salute. Fonte secondaria.
- MEF, Rapporto sulle spese fiscali 2025 (già nella serie `06c_spese_fiscali_salute`).
- Non letti per intero: OCSE *Health at a Glance 2025* (sito non raggiungibile; dato letto da una sintesi secondaria), Rapporto OASI Bocconi e Crea Sanità (non usati).

## In breve

1. **Gli italiani pagano di tasca propria più degli altri grandi paesi.** Nel 2025 sono 42,4 miliardi, il 22,3% della spesa sanitaria. Nella UE la quota è 15,1%, in Francia 10,3%, in Germania 10,8%. Per abitante: 726 euro contro 614 nella UE (2024). In rapporto ai consumi delle famiglie è il 3,2% (UE 2,9%, Francia 2,2%). [Fatto; Stima per la quota sui consumi]
2. **Le assicurazioni e i fondi crescono, ma restano piccoli.** I regimi volontari pagano 7,0 miliardi (+10% in un anno), il 3,7% della spesa. Nella UE il 4,6%, in Francia il 6,5%. [Fatto]
3. **I farmaci pagati dai cittadini crescono più di quelli pagati dal servizio pubblico.** Nel 2025 i cittadini spendono 10,7 miliardi in farmaci (+21,5% dal 2019); la spesa pubblica territoriale cresce del 16,4%. Corrono la fascia C con ricetta (3,9 miliardi, +28%) e l'automedicazione (3,2 miliardi, +33%). Le confezioni di fascia C sono stabili: sale il prezzo, non la quantità. [Fatto]
4. **Il marchio costa di più a chi ha meno.** Chi sceglie il farmaco di marca invece del generico paga la differenza: 1,04 miliardi l'anno. Al Sud sono 22,35 euro a testa, al Nord 13,73. Campania 24,42, Bolzano 12,32. Il Sud usa la metà dei generici del Nord (23% contro 41% della spesa). Per l'AIFA, le regioni più povere pagano di più. [Fatto]
5. **Ticket fisso sui farmaci: 481 milioni, +9% nel 2025.** Lo applicano 12-13 regioni su 21; l'Emilia-Romagna lo introduce nel 2025. Contando ticket e marchio, un abitante della Campania paga 37 euro l'anno, uno di Trento o del Piemonte 13. [Fatto; Stima per abitante]
6. **Chi ha poco rinuncia anche ai farmaci.** Nel quinto più povero rinuncia ai farmaci prescritti per motivi economici il 9,5% di chi ne ha bisogno, nel più ricco il 3,6% (UE: 8,1% e 2,1%). Per le visite il quinto più povero rinuncia nel 16,6% dei casi, contro il 10,1% della UE (EHIS 2019). [Fatto]
7. **Dove si spende meno, si rinuncia di più.** Una famiglia pugliese spende per la salute 70 euro al mese, una laziale 148. In Puglia rinuncia per costo il 2,9% delle persone, a Bolzano lo 0,15% (media 2024-2025). Tra le regioni, più spesa privata va con meno rinuncia (correlazione di rango −0,41). [Fatto; Stima per la correlazione]
8. **Lo Stato aiuta la spesa privata soprattutto di chi già paga.** Detrazione del 19% (4,9 miliardi) e deduzione dei fondi (0,84 miliardi): 5,7 miliardi l'anno. La detrazione rimborsa anche il sovrapprezzo del marchio e i farmaci da banco. I fondi coprono 16,2 milioni di persone, soprattutto lavoratori dipendenti del Centro-Nord. Solo un terzo di quello che pagano non è già garantito dal servizio pubblico. [Fatto; Valutazione]

## Approfondimenti

### 1. Quanto si paga di tasca propria, in Europa

Fonte: Eurostat hlth_sha11_hf e nama_10_fcs; serie `06e_oop_paesi`, `06e_oop_consumi`.

- [Fatto] Spesa di tasca propria (HF3), Italia: 42,5 miliardi nel 2023, 42,8 nel 2024, 42,4 nel 2025 (provvisorio). Quota sulla spesa corrente: 23,7%, 23,0%, 22,3%.
- [Fatto] Confronto 2024, quota sulla spesa corrente: Grecia 34,2%, Portogallo 28,7%, **Italia 23,0%**, Belgio 21,8%, Spagna 21,5%, Austria 16,7%, **UE 15,1%**, Germania 11,1%, Francia 10,2%.
- [Stima] In % dei consumi delle famiglie: Italia 3,49% nel 2022, **3,20% nel 2025**; UE 2,93% (2024); Germania 2,6%; Francia 2,2%; Portogallo 4,3%; Belgio 5,0%. L'OCSE, in *Health at a Glance 2025*, dà per l'Italia 3,5% nel 2023 e 3,2% di media OCSE (letto da una sintesi secondaria).
- [Valutazione] Il peso cala un poco dal 2022 perché i consumi sono cresciuti con l'inflazione più della spesa sanitaria privata. Non vuol dire che si paghi meno: nel 2025 sale la rinuncia per costo (vedi `sanita_accesso.md`).
- [Fatto] Regimi volontari (HF2): 5,9 miliardi nel 2023, 6,3 nel 2024, **7,0 nel 2025** (3,7% della spesa). Di questi, le assicurazioni e i fondi (HF21) sono il 2,8%, le imprese (HF23) lo 0,5%. Lo conferma la Corte dei conti (audizione sul DPFP 2026).
- [Fatto] Nota sulle cifre: un articolo di stampa sulla Corte dei conti riporta 41,3 miliardi di spesa di tasca propria nel 2024. Eurostat, dopo la revisione, dà 42,8. Qui si usa Eurostat.

### 2. Per reddito: che cosa si rinuncia e che cosa pesa

Fonte: Eurostat hlth_ehis_un2i (EHIS 2019); serie `06e_rinuncia_tipo_quintili`. È l'unica fonte che misura la rinuncia ai farmaci per reddito. È del 2019.

| Rinuncia per motivi economici, % di chi ha bisogno | Quinto più povero | Quinto più ricco | UE, più povero | UE, più ricco |
|---|---|---|---|---|
| Visite mediche | **16,6** | 4,0 | 10,1 | 2,5 |
| Dentista | 18,0 | 5,8 | 18,3 | 5,2 |
| Farmaci prescritti | **9,5** | 3,6 | 8,1 | 2,1 |
| Salute mentale | 4,8 | 1,6 | 6,4 | 2,1 |

- [Fatto] In Italia si rinuncia più che in Europa a tutti i livelli di reddito per visite e farmaci. Il divario più forte rispetto alla UE è nelle visite del quinto più povero (+6,5 punti).
- [Fatto] Per l'OMS (dati 2022), nel quinto più povero i farmaci sono il 54% della spesa di tasca propria, nel più ricco il 33% (serie `06c_oms_protezione_finanziaria`). Nei due quinti più poveri la spesa catastrofica viene soprattutto dai farmaci.
- [Valutazione] Per chi ha poco, il problema principale non è il dentista ma i farmaci, che si comprano spesso. Per chi ha di più, è il dentista. Le due cose chiedono misure diverse.

### 3. Per regione: spesa e rinuncia

Fonte: ISTAT, Spese per consumi 2025, prospetto 2; Eurostat hlth_silc_08_r; serie `06e_spesa_salute_famiglie_regioni`, `06e_rinuncia_costo_regioni`.

- [Fatto] Spesa media per la salute di una famiglia, 2025: **113 euro al mese** (116 nel 2024), il 4,1% della spesa. Nord-ovest 117, Nord-est 125, Centro 135, **Sud 84**, Isole 99.
- [Fatto] Valori più alti: Valle d'Aosta 156, Lazio 148, Bolzano 138, Friuli-Venezia Giulia 134. Più bassi: **Puglia 70**, Sardegna 77, Calabria 82, Campania 85.
- [Fatto] Rinuncia a visite per costo (EU-SILC, media 2024-2025): Puglia 2,9%, Sardegna 2,65%, Sicilia 1,95%, Campania 1,75%; Bolzano 0,15%, Trento 0,25%, Emilia-Romagna 0,3%. I campioni regionali sono piccoli: ogni anno va letto con cautela (Toscana passa dallo 0,7% al 2,7%).
- [Stima] Correlazione di rango tra spesa per la salute e rinuncia per costo: **−0,41**. Conferma quanto visto con i dati del Sistema TS nel primo giro (−0,33).
- [Fatto] Nel 2025 il 25,4% delle famiglie ha cambiato i propri acquisti per la salute per risparmiare (era il 21,4% nel 2024). Le famiglie di anziani spendono per la salute la quota più alta: 5,8% le coppie, 5,4% chi vive solo.

### 4. Farmaci: chi paga che cosa

Fonte: AIFA, OsMed 2025, tab. 1.3.1; serie `06e_farmaci_spesa_privata`.

| Spesa a carico dei cittadini, milioni | 2019 | 2024 | 2025 | dal 2019 |
|---|---|---|---|---|
| Ticket fisso regionale | 459 | 441 | 481 | +5% |
| Differenza di prezzo rispetto al generico | 1.123 | 1.061 | 1.044 | −7% |
| Farmaci di fascia A comprati senza SSN | 1.544 | 1.486 | **1.727** | +12% |
| Fascia C con ricetta | 3.066 | 3.652 | **3.924** | +28% |
| Automedicazione in farmacia | 2.392 | 2.992 | **3.187** | +33% |
| Parafarmacie e supermercati | 259 | 364 | 384 | +48% |
| **Totale** | 8.843 | 9.996 | **10.747** | +22% |

- [Fatto] I cittadini pagano il 43% della spesa farmaceutica territoriale (10,7 su 25,0 miliardi).
- [Fatto] La fascia C con ricetta (ansiolitici, contraccettivi, molti farmaci per disturbi cronici minori) cresce di prezzo: +7,4% di spesa nel 2025 con confezioni −0,5%. Il prezzo della fascia C lo fissa l'azienda, con aumenti limitati per legge (regola da verificare).
- [Fatto] I farmaci di fascia A comprati senza ricetta del servizio pubblico salgono del 16,2% nel 2025. Per l'OMS il fenomeno può indicare difficoltà a ottenere la ricetta, per esempio per le attese, o un ticket più alto del prezzo.
- [Valutazione] Il dato dice che una parte crescente dei farmaci rimborsabili viene pagata dai cittadini. Non si sa chi lo fa: nessuna fonte divide la spesa per reddito.

### 5. Il costo del marchio e del ticket, regione per regione

Fonte: AIFA, OsMed 2025, tab. 1.3.3 e par. 2.1 e 6.3; popolazione Eurostat; serie `06e_farmaci_compartecipazione_regioni`.

- [Fatto] Come funziona. Per i farmaci a brevetto scaduto il servizio pubblico paga il prezzo più basso tra quelli uguali (prezzo di riferimento). Chi prende il farmaco di marca paga la differenza. Il farmacista deve proporre il generico. Non esiste esenzione: anche chi è esente dal ticket paga la differenza (OMS 2025).
- [Fatto] Nel 2025 la compartecipazione vale **1.524 milioni**: 1.044 di differenza sul marchio (68,5%) e 481 di ticket fisso (31,5%). Nelle regioni con ticket fisso, il 65% della compartecipazione è differenza sul marchio (OMS, da AIFA 2024).
- [Fatto] Differenza sul marchio per abitante: Sud e Isole 22,35 euro, Centro 19,43, Nord 13,73. Le regioni con il reddito più basso (Calabria, Sicilia, Campania) pagano più di 20 euro (AIFA, fig. 2.1.7).
- [Fatto] Uso dei generici sulla spesa per farmaci a brevetto scaduto: Nord 41,2%, Centro 29,4%, Sud 23,3%; Campania, Calabria e Sicilia 19-23%, Trento e Lombardia 45%. Nel confronto con 10 paesi europei l'Italia è quartultima per spesa in generici (47,6% contro 49,9% di media) e penultima per consumi.
- [Stima] Ticket fisso e marchio insieme, per abitante, 2025:

| Più alto | euro | Più basso | euro |
|---|---|---|---|
| Campania | 37,3 | Trento | 13,0 |
| Molise | 33,7 | Piemonte | 13,3 |
| Puglia | 32,8 | Toscana | 13,5 |
| Sicilia | 32,6 | Friuli-Venezia Giulia | 14,6 |
| Calabria | 31,3 | Sardegna | 17,9 |

- [Stima] Correlazione di rango tra differenza sul marchio per abitante e rinuncia per costo: **+0,38**.
- [Valutazione] Il sovrapprezzo del marchio è una tassa sulla poca fiducia nel generico. La pagano di più le regioni più povere, dove medici e pazienti preferiscono il marchio. È evitabile, e i soldi non vanno al servizio pubblico ma alle aziende.
- [Fatto] Nel 2024 l'incentivo ai farmacisti per il generico è stato sostituito da 0,115 euro per ogni confezione delle liste di trasparenza, generico o di marca (OMS 2025). Non premia più il generico.

### 6. Detrazione del 19% e farmaci

- [Fatto] Primo giro: la detrazione vale 4,87 miliardi; chi guadagna meno di 15.000 euro riceve in media 38 euro, chi supera 120.000 euro 348 (serie `06c_detrazione_sanitaria_fasce`).
- [Fatto] La detrazione copre anche i farmaci da banco, purché lo scontrino riporti il codice fiscale, e la differenza sul marchio. Il Sistema TS trasmette alla precompilata il codice del farmaco.
- [Stima] Farmaci da banco portati in detrazione: circa 1,6-2,1 miliardi su 3,6 di spesa, cioè 0,3-0,4 miliardi di detrazione. Differenza sul marchio detratta: 0,5-0,7 miliardi su 1,04, cioè 0,10-0,14 miliardi.
- [Valutazione] Lo Stato rimborsa con la detrazione una parte del sovrapprezzo del marchio, ma solo a chi ha abbastanza imposta. Chi ha poco reddito paga il marchio per intero. La detrazione premia la scelta più cara e la rende più conveniente a chi guadagna di più.

### 7. Fondi sanitari integrativi e welfare aziendale

- [Fatto] Nel 2023 i fondi sono 324 (276 nel 2013), con **16,2 milioni di iscritti** e **3,2 miliardi** di prestazioni. L'83% degli iscritti sono lavoratori; circa 8 milioni sono dipendenti coperti dal welfare aziendale; i pensionati sono il 3% (OCPI 2025, su dati del Ministero della salute).
- [Fatto] La legge chiede che almeno il 20% delle prestazioni sia fuori dai LEA. In media si arriva al 33%, e due terzi di questa quota sono dentista. **Due terzi delle risorse pagano prestazioni che il servizio pubblico già garantisce** (OCPI 2025).
- [Fatto] Costo per lo Stato: deduzione dei contributi 838 milioni (9,97 milioni di beneficiari, 84 euro a testa); esclusione dal reddito dei rimborsi aziendali «non quantificabile» (MEF).
- [Fatto] Chi è coperto: soprattutto dipendenti di grandi imprese, pubblici e del Centro-Nord. Nei servizi finanzia un fondo il 18,4% delle imprese oltre 250 addetti e il 5,1% di quelle sotto 50 (ISTAT, audizione 2019).
- [Fatto] Il DPFP 2026 annuncia un «cruscotto» per rilevare prestazioni, costi e beneficiari dei fondi (Corte dei conti, ottobre 2026).
- [Valutazione] L'agevolazione va a chi ha un contratto stabile in un'impresa grande. Non va a precari, autonomi, disoccupati, pensionati, cioè a molte persone del quinto più povero. Il sistema paga soprattutto visite ed esami che il servizio pubblico offre, ma più in fretta.

### 8. Intramoenia e tempi (richiamo)

- [Fatto] Primo giro (serie `06c_alpi`): ricavi 1.286 milioni nel 2023; prestazioni in intramoenia +53% dal 2019, istituzionali +2,5%; il 53% delle prenotazioni in intramoenia ha attese sotto i 10 giorni.
- [Fatto] Nel menu delle coperture c'è già SF23 (compensi intramoenia tassati al 100%, 0,10-0,15 miliardi). 06-C1 prevede la sospensione dell'intramoenia quando i tempi pubblici non sono rispettati.
- Nessun dato nuovo: non esiste una fonte su chi usa l'intramoenia per reddito.

## Cosa funziona altrove

- **Tetto annuo ai ticket legato al reddito** (Austria, Belgio, Germania, Spagna). Per l'OMS funziona se vale per tutti e per tutti i ticket, scatta in automatico, conta la famiglia e si calcola su base mensile. In Germania il tetto è il 2% del reddito lordo, l'1% per i malati cronici; in Austria il tetto sui ticket dei farmaci è il 2% del reddito netto. [Fatto; soglie da verificare sulle fonti nazionali]
- **Riduzione automatica con la ricetta elettronica** (Estonia). Oltre una certa spesa annua il ticket sui farmaci si riduce da solo; nel 2018 la soglia è stata abbassata. [Fatto]
- **Ticket evitabili da prezzo di riferimento** (brief OMS 2025). Le leve sono: prescrizione per principio attivo, sostituzione in farmacia, esenzione dei più poveri anche dalla differenza, campagne per i cittadini. [Fatto]
- **Germania**: i farmaci con prezzo molto sotto il prezzo di riferimento sono esenti dal ticket. **Spagna**: il farmacista consegna il farmaco al prezzo più basso del gruppo, salvo indicazione diversa del medico. [Fatto; da verificare sulle fonti nazionali]
- **Francia, «100% Santé»** (dal 2021): protesi dentarie, occhiali e apparecchi acustici di base senza spesa a carico per chi ha una mutua; una mutua gratuita per chi ha redditi bassi (Complémentaire santé solidaire). [Fatto; da verificare]
- **Esempio da evitare, Finlandia 2017**: passare da 4,50 euro fissi a confezione al 35% del prezzo per i farmaci del diabete ha aumentato le difficoltà economiche e ridotto l'uso dei farmaci. [Fatto, OMS 2025]
- **Slovenia 2024 e Portogallo**: hanno tolto la maggior parte dei ticket. [Fatto, OMS 2025]

## Azioni candidate

Ordini di grandezza in `06e_stime_azioni`. Le azioni A4 e A5 sono coperture nuove con gettito.

**A1. Il generico è la scelta predefinita.**
- Strumento: legge (modifica dell'art. 11, c. 9, d.l. 78/2010 e dell'art. 7 d.l. 347/2001) e decreto. Il farmacista consegna il farmaco al prezzo di riferimento, salvo richiesta esplicita della persona o «non sostituibile» motivato dal medico. Lo scontrino e il Fascicolo mostrano quanto si è pagato in più. Incentivo ai farmacisti solo per il generico. Campagne nelle regioni con meno generici. Se il medico indica la non sostituibilità per motivi clinici, la differenza la paga il servizio pubblico.
- [Stima] Le famiglie risparmiano 0,3-0,5 miliardi l'anno, soprattutto al Sud. Costo pubblico 0,01-0,03 miliardi.
- Chi paga: le aziende dei farmaci di marca a brevetto scaduto (meno vendite). Copertura: riallocazione nel Fondo sanitario.
- UE e Costituzione: sostituzione e rimborso sono competenza nazionale (art. 168, par. 7, TFUE); rispetta la direttiva 89/105/CEE. Libertà di scelta salva (art. 32): si può sempre chiedere il marchio pagando. Materia di tutela della salute e coordinamento della finanza pubblica: serve sentire le Regioni.
- Sovrapposizioni: estende a tutti l'art. 3, c. 3 di **06-C11** (oggi solo per gli esenti); coerente con la spinta su generici e biosimilari di **06-C6**.

**A2. Ticket fisso regionale sui farmaci dentro il tetto annuo nazionale.**
- Strumento: legge statale; il ticket fisso regionale (oggi libero, art. 4 l. 405/2001, e obbligatorio per le regioni in disavanzo farmaceutico, d.l. 159/2007) conta nel tetto annuo per famiglia di 06-C11; versione piena: abolizione in tutte le regioni.
- [Stima] Abolizione: 0,48 miliardi l'anno. Solo per ISEE sotto 25.000 euro: 0,12-0,19 miliardi.
- Chi paga: Stato, con aumento del Fondo sanitario a compensazione delle Regioni. Copertura: A4.
- UE e Costituzione: nessun vincolo UE. Il minor gettito regionale va compensato (art. 119); la Corte costituzionale ha riconosciuto allo Stato il potere di fissare la compartecipazione come principio di coordinamento della finanza pubblica (sentenze da verificare). Serve l'intesa Stato-Regioni.
- Sovrapposizioni: **06-C11** (tetto annuo e esenzione ISEE): va chiarito che il tetto comprende i farmaci, non solo la specialistica.

**A3. Fascia C essenziale per chi ha poco.**
- Strumento: AIFA individua una lista breve di farmaci di fascia C a uso cronico senza alternative rimborsate; diventano gratuiti per ISEE sotto 15.000 euro e per alcune patologie. Pubblicazione annuale della spesa privata di fascia A e C per regione e motivo.
- [Stima] 0,08-0,20 miliardi l'anno.
- Chi paga: Stato. Copertura: A4 o A5.
- UE e Costituzione: la classificazione resta dell'AIFA con criteri trasparenti (direttiva 89/105/CEE). Aggiornamento dei LEA d'intesa.
- Sovrapposizioni: nessuna scheda tocca la fascia C.

**A4. Copertura nuova: detrazione del 19% solo per i farmaci con ricetta e al prezzo di riferimento.**
- Strumento: legge di bilancio (art. 15, c. 1, lett. c, TUIR). Niente detrazione per i farmaci da banco e per il sovrapprezzo del marchio, che il Sistema TS già riconosce. Restano detraibili i dispositivi e i farmaci per disabilità e malattie croniche.
- [Stima] Gettito 0,25-0,40 miliardi (automedicazione) più 0,10-0,14 (marchio). Il secondo cala se A1 funziona.
- Chi paga: chi porta in detrazione questi acquisti, in prevalenza redditi medi e alti.
- UE e Costituzione: nessun vincolo UE; scelta ragionevole di politica fiscale (art. 53).
- Sovrapposizioni: **SF06** (detrazione decrescente oltre 50.000 euro, 0,28-0,40): il gettito qui è già al netto del 10-15% di sovrapposizione. Il rimborso agli incapienti (azione 3b del primo giro) resta possibile.

**A5. Copertura nuova: contributo di solidarietà sui fondi sanitari più alto, e fondi trasparenti.**
- Strumento: legge di bilancio. Il contributo di solidarietà sui contributi dei datori ai fondi sanitari sale dal 10% al 15-20% (il 10% oggi in vigore è da verificare sulla norma); niente esclusione dei rimborsi aziendali (art. 51, c. 2, lett. h, TUIR) se il fondo non trasmette i dati al cruscotto ministeriale; il MEF stima questa voce. Il gettito va al dentista di base di 06-C11.
- [Stima] Gettito 0,10-0,30 miliardi. Il dato sui contributi versati ai fondi non è pubblicato.
- Chi paga: imprese e, in parte, lavoratori iscritti ai fondi.
- UE e Costituzione: nessun aiuto di Stato (misura generale). La contrattazione collettiva (art. 39) resta libera; cambia solo il trattamento fiscale.
- Sovrapposizioni: **SF07** (deduzione decrescente oltre 75.000 euro, 0,08-0,20) e azione 5 del primo giro (agevolazione solo ai fondi che coprono dentista e lungo periodo). Si sommano: SF07 guarda il reddito, A5 il prelievo, la condizione guarda che cosa il fondo paga.

**A6. Il conto della spesa di tasca propria.**
- Strumento: decreto. Ogni persona trova nel Fascicolo sanitario quanto ha pagato in un anno: ticket, marchio, privato. Il Ministero della salute, con ISTAT, INPS (solo la fascia di ISEE) e Sistema TS, pubblica la spesa di tasca propria per decile di ISEE e regione, in forma aggregata.
- [Stima] 0,003-0,008 miliardi l'anno.
- Chi paga: Stato. Copertura: riallocazione.
- UE e Costituzione: dati sanitari, GDPR art. 9; base di legge, valutazione d'impatto, parere del Garante, nessun dato individuale fuori dal Sistema TS.
- Sovrapposizioni: **06-C12** art. 5 (rapporto sulle disuguaglianze): A6 aggiunge la spesa privata e il conto personale.

**Non riproposte qui perché già nel programma o nel primo giro:** esenzione ISEE e tetto della specialistica (06-C11), dentista di base (06-C11), detrazione decrescente (SF06), deduzione dei fondi decrescente (SF07), intramoenia tassata al 100% (SF23) e sospesa se le attese non sono rispettate (06-C1), rimborso agli incapienti (azione 3b di `sanita_accesso.md`).

**Bilancio indicativo.** [Stima] A2 ridotta, A3 e A6 costano 0,2-0,4 miliardi; A4 e A5 rendono 0,45-0,85 miliardi. Il saldo può coprire anche una parte del dentista di base di 06-C11.

## Scelte politiche aperte [Valutazione]

1. **Generico predefinito o libertà del marchio.** Rendere il generico la scelta normale fa risparmiare le famiglie più povere, ma toglie alla persona una scelta comoda e tocca le aziende. Alternativa più morbida: solo informazione sullo scontrino e incentivo ai farmacisti.
2. **Il ticket sui farmaci: alle Regioni o allo Stato.** Abolirlo ovunque rende uguali i cittadini ma toglie alle Regioni in disavanzo uno strumento di bilancio; lasciarlo e metterlo sotto il tetto nazionale è un compromesso.
3. **Togliere la detrazione ai farmaci da banco.** Rende 0,25-0,40 miliardi, ma tocca milioni di persone per pochi euro ciascuna e può sembrare un aumento di imposte. Si può limitare ai redditi sopra una soglia.
4. **Fondi sanitari: integrare o sostituire.** Tassarli di più finanzia il pubblico; orientarli al dentista e al lungo periodo li rende complementari. Spingerli verso chi oggi non li ha (autonomi, piccole imprese, Sud) li allarga, ma rafforza un secondo canale di cura.

## Dati mancanti

- **Spesa di tasca propria per quinto di reddito.** L'ISTAT pubblica la spesa per la salute per regione e tipo di famiglia, non per quinto, nelle tavole del 2025. I microdati lo permettono; l'ultimo dato per quinto è dell'OMS sui dati 2022.
- **Farmaci per reddito.** Nessuna fonte dice chi paga la differenza sul marchio o la fascia C per fascia di reddito. Il Sistema TS ha i dati per persona.
- **Detrazione per tipo di spesa.** Il Dipartimento delle finanze non separa farmaci, visite, dentista: le stime di A4 sono ordini di grandezza.
- **Fondi sanitari.** Nessun dato ufficiale per reddito o regione degli iscritti; non pubblicati i contributi versati né il costo dell'esenzione dei rimborsi aziendali. L'Anagrafe dei fondi non è aperta; il terzo rapporto ministeriale (luglio 2024) non è stato scaricato (il link non restituisce il PDF).
- **Rinuncia ai farmaci**: solo EHIS 2019. Il nuovo EHIS (2025) non è ancora su Eurostat.
- **Tabella regionale AIFA 2.1.4** (differenza sul marchio per abitante) è un'immagine: i valori per regione sono ricalcolati sulla popolazione Eurostat e differiscono di poco da quelli AIFA (Campania 22,86 contro 24,42 AIFA: AIFA usa la popolazione pesata o ISTAT).
- **OCSE**: il sito di *Health at a Glance 2025* rifiuta l'accesso automatico; il 3,5% è letto da una sintesi secondaria.

## Fonti

- Eurostat, hlth_sha11_hf: https://ec.europa.eu/eurostat/databrowser/view/hlth_sha11_hf/default/table
- Eurostat, nama_10_fcs: https://ec.europa.eu/eurostat/databrowser/view/nama_10_fcs/default/table
- Eurostat, hlth_ehis_un2i: https://ec.europa.eu/eurostat/databrowser/view/hlth_ehis_un2i/default/table
- Eurostat, hlth_silc_08_r: https://ec.europa.eu/eurostat/databrowser/view/hlth_silc_08_r/default/table
- ISTAT, Spese per consumi delle famiglie 2025, report: https://www.istat.it/wp-content/uploads/2026/10/REPORT_Spese-per-consumi-2025.docx.pdf ; tavole: https://www.istat.it/wp-content/uploads/2026/10/SR-Spese-2025_Tavole-allegate.xlsx
- AIFA, Rapporto OsMed 2025: https://www.aifa.gov.it/documents/20142/3941839/AIFA_Rapporto_OsMed_2025.pdf
- OMS Europa, Financial protection in Italy (2025): https://iris.who.int/server/api/core/bitstreams/66f86dc3-7d83-4745-ace0-c1aacfec6a26/content
- OMS Europa, brief di dicembre 2025: https://www.who.int/italy/news/item/18-12-2025-new-who-europe-briefs-show-how-countries-are-improving-affordable-access-to-health-care ; tetti legati al reddito: https://www.who.int/europe/publications/i/item/9789289061858 ; prezzo di riferimento: https://www.who.int/europe/publications/i/item/9789289062367 ; Estonia: https://www.who.int/europe/publications/i/item/9789289061780 ; Finlandia: https://www.who.int/europe/publications/i/item/9789289061971
- Corte dei conti, audizione DPFP 2026 (ottobre 2026): https://documenti.camera.it/leg19/documentiAcquisiti/COM05/Audizioni/leg19.com05.Audizioni.Memoria.PUBBLICO.ideGes.102541.14-10-2026-10-37-55.681.pdf
- OCPI, Il ruolo dei fondi sanitari integrativi (febbraio 2025): https://osservatoriocpi.unicatt.it/pubblicazioni/2025/il-ruolo-dei-fondi-sanitari-integrativi-nel-sistema-sanitario-italiano.html
- ISTAT, audizione sui fondi sanitari integrativi (2019): https://www.istat.it/it/files/2019/04/Istat-Audizione-fondi-sanitari-integrativi_Relazione.pdf (non letta per intero; cifra dalla ricerca)
- MEF, Rapporto spese fiscali 2025: https://www.mef.gov.it/ministero/commissioni/red_spe_fis/
- OCSE, Health at a Glance 2025 (non raggiungibile), sintesi: https://healthsystemsfacts.org/italy/italy-health-system-expenditures/
- Primo giro: `benchmark/sanita_accesso.md`, serie `dati/serie/06c_*`.
