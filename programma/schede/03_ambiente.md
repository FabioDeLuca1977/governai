# GovernAI — Schede pronte, area 03: Ambiente, Energia, Agricoltura, Protezione civile

*Agente ministeriale 03, 7 novembre 2026. Varianti e coperture in `programma/varianti/03_ambiente.csv`. Dati da `dati/serie/03_*.csv` e `dati/verifiche/03_ambiente.md`. Importi in mld €/anno a regime. Le stime senza fonte ufficiale sono indicate come "stima GovernAI".*

**Regole di copertura applicate.** Nessuna proposta usa più i proventi ETS1: sono già destinati per legge (d.lgs. 47/2020, art. 23) e il fondo è esaurito. Non si usano DEFICIT, RISPARMI_ATTESI, IVA_EVASIONE o ALTRO. Le fonti sono quattro:
- **SAD**: gettito della riforma dei sussidi dannosi, attivata dal menu coperture;
- **RIALLOCAZIONE**: tagli di spesa nei bilanci MASE, MASAF e Protezione civile;
- **COESIONE_2127**: solo per opere una tantum 2027-29;
- **TARIFFE**: fuori bilancio, con l'effetto distributivo dichiarato.

## Il nodo politico dell'area: a che cosa serve il gettito dei SAD

La riforma dei sussidi ambientalmente dannosi è nel menu coperture. Il suo gettito ha tre usi possibili, e **tutti e tre sono legittimi**:

| Variante 03-P1 | Restituzione | Costo (fondo SAD) | Intensità | Cosa resta del gettito SAD (se il menu attiva circa 5-6 mld) | Chi ne beneficia |
|---|---|---|---|---|---|
| **PIENA** | Tutto il gettito: bollette più leggere (2,5), bonus clima (1,5), conversione flotte (1,0) | 5,0 (2031) | 1,0 | quasi nulla: 03-P4 e 03-P5 vanno coperti con altre fonti, e le altre aree non usano il SAD | Tutte le utenze elettriche; massima visibilità e consenso |
| **ESSENZIALE** | Solo compensazione: bonus clima per ISEE ≤ 15.000 € e aree interne (0,8), compensazione settoriale decrescente (0,4) | 1,2 (2030) | 0,5 | circa 3,5-4 mld per prevenzione (03-P4), agricoltura (03-P5) e servizi di altre aree | Primi due decili e settori esposti; il resto va a servizi pubblici |
| **ZERO** | Nessuna restituzione; resta la governance (calendario, clausola di sospensione, valutazione UPB) | 0 | 0,2 | tutto | Chi riceve i servizi finanziati; rischio di regressività e di rivolta di categoria |

**Raccomandazione dell'agente (non vincolante): ESSENZIALE.** È la sola variante che rispetta insieme due condizioni della Carta:
- **RIS e BEN**: nessun peggioramento per i redditi bassi;
- **FUT**: il gettito serve anche all'adattamento.

La PIENA ha più consenso e spinge l'elettrificazione, ma assorbe tutto il gettito per restituirlo a tutti, anche a chi non ne ha bisogno. La ZERO massimizza le risorse per i servizi, ma ripete l'errore della Francia nel 2018: un aumento dei prezzi senza una restituzione visibile.

---

## 03-P1 — Dividendo climatico

**Problema in un dato.** Nel 2025 lo Stato ha speso **22,38 mld €** in sussidi ambientalmente dannosi, di cui **20,63 mld** alle fonti fossili. Fonte: MASE, Catalogo SAD/SAF VIII ed., 2026, serie `03_sad_catalogo_mase`. Intanto le emissioni dei trasporti, **113,3 Mt CO₂eq nel 2024**, sono sopra il livello del 1990 (102,2 Mt): Eurostat env_air_gge, serie `03_ghg_settori`.

**Soluzione.** Una legge delega fissa un calendario quinquennale e pubblico di riforma dei SAD riformabili a livello nazionale: in tutto 17,1 mld, di cui una parte da scegliere nel menu coperture. Una parte del maggior gettito *accertato* torna alla cittadinanza attraverso un Fondo per il dividendo climatico. L'importo e i canali della restituzione dipendono dalla variante. I pagamenti partono solo dopo l'incasso, quindi la misura non crea deficit.

**Varianti.** PIENA 5,0 mld (int. 1,0) · ESSENZIALE 1,2 mld (int. 0,5) · ZERO 0 (int. 0,2). Vedi la tabella sopra. Le coperture sono tutte sul fondo SAD.

### Articolato normativo essenziale (DDL "Transizione fiscale verde e dividendo climatico")

**Art. 1 (Finalità).** 1. La presente legge riduce progressivamente i sussidi ambientalmente dannosi censiti nel Catalogo di cui all'articolo 68 della legge 28 dicembre 2015, n. 221. Lo fa in coerenza con gli obiettivi del Regolamento (UE) 2018/842 e con il Piano sociale per il clima, garantendo che la transizione non peggiori la condizione delle famiglie a basso reddito.

**Art. 2 (Delega al Governo).** 1. Il Governo è delegato ad adottare, entro dodici mesi dall'entrata in vigore della presente legge, uno o più decreti legislativi per la riforma dei sussidi ambientalmente dannosi riformabili a livello nazionale, secondo i seguenti principi e criteri direttivi:
- a) calendario quinquennale pubblicato con almeno dodici mesi di anticipo su ogni scaglione;
- b) priorità alle misure con minore impatto sociale e maggiore effetto ambientale;
- c) compensazioni settoriali solo temporanee, decrescenti e legate a investimenti di conversione;
- d) esclusione delle misure già riformate dalla legge 30 dicembre 2025, n. 199.

**Art. 3 (Fondo per il dividendo climatico).** 1. Nello stato di previsione del Ministero dell'economia e delle finanze è istituito il Fondo per il dividendo climatico. Il Fondo è alimentato, nei limiti del maggior gettito accertato derivante dai decreti di cui all'articolo 2, in misura pari a:
- [PIENA] il 100 per cento di tale gettito;
- [ESSENZIALE] 1,2 miliardi di euro annui a regime.

2. Il Fondo finanzia:
- a) [PIENA] la riduzione degli oneri generali di sistema gravanti sulle bollette elettriche, che sono posti a carico della fiscalità generale;
- b) un bonus clima annuale per i nuclei con ISEE non superiore a 15.000 euro e per le persone residenti nei comuni delle aree interne privi di servizio di trasporto pubblico di linea;
- c) contributi temporanei e decrescenti alla conversione delle flotte dell'autotrasporto, della pesca e dell'agricoltura.

3. [ZERO] Il maggior gettito affluisce all'entrata del bilancio dello Stato. La relazione di cui all'articolo 5 ne indica la destinazione.

**Art. 4 (Clausola di salvaguardia).** 1. Se il prezzo medio mensile al consumo del gasolio supera per due mesi consecutivi la soglia fissata con decreto del Ministro dell'economia e delle finanze, sentita l'ARERA, l'applicazione dello scaglione successivo è sospesa fino al rientro sotto la soglia.

**Art. 5 (Valutazione e revisione).** 1. Entro il 30 giugno del terzo anno l'Ufficio parlamentare di bilancio trasmette alle Camere una valutazione degli effetti per decile di reddito equivalente e per territorio. 2. Gli scaglioni successivi si applicano solo se la valutazione non rileva un peggioramento del reddito disponibile reale dei primi due decili attribuibile alla riforma.

**Art. 6 (Copertura finanziaria).** 1. Agli oneri derivanti dall'articolo 3 si provvede esclusivamente nei limiti del maggior gettito accertato derivante dai decreti di cui all'articolo 2, ai sensi dell'articolo 17 della legge 31 dicembre 2009, n. 196. 2. I trasferimenti del Fondo sono erogati nell'anno successivo all'accertamento. Dall'attuazione della presente legge non derivano nuovi o maggiori oneri per la finanza pubblica.

### Cronoprogramma

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | DDL delega in Consiglio dei ministri; mandato a UPB e ISTAT per il modello di micro-simulazione per decile; scelta della variante dopo l'ottimizzazione | MEF, MASE, Agenzia Dogane, UPB |
| 12 mesi | Delega approvata; primo decreto legislativo con il calendario quinquennale; piattaforma del bonus clima su ISEE (INPS) | Governo, Parlamento, INPS |
| Fine legislatura | Tre scaglioni applicati (dal 2028, insieme a ETS2); valutazione UPB al 3° anno; dividendo a regime nel 2030-31 | MEF, MASE, ARERA, UPB |

### Indicatori

| KPI | Base | Obiettivo a 3 anni (2029) | Obiettivo a 5 anni (2031) |
|---|---|---|---|
| SAD alle fonti fossili | 20,63 mld € (2025, MASE Catalogo) | ≤ 18 mld | ≤ 15,5 mld |
| Emissioni dei trasporti | 113,3 Mt CO₂eq (2024, Eurostat env_air_gge) | ≤ 109 Mt | ≤ 103 Mt (sotto il 1990) |
| Reddito disponibile reale dei primi due decili, effetto della riforma | da costruire con la micro-simulazione UPB entro 100 giorni | variazione ≥ 0 | variazione ≥ 0 |

### Rischi e mitigazione

| Rischio | Mitigazione |
|---|---|
| Protesta di categoria (autotrasporto, pesca, agricoltura) | Calendario noto con 12 mesi di anticipo; compensazioni decrescenti legate a investimenti |
| Dividendo percepito come invisibile | Voce "dividendo climatico" in bolletta o pagamento annuale esplicito |
| Gettito inferiore al previsto (i valori del Catalogo sono teorici) | Il dividendo si eroga solo sul gettito accertato (art. 6) |
| Shock esogeno sui prezzi | Clausola di sospensione (art. 4) |
| Doppio conteggio con ETS2 e Fondo sociale per il clima | Il FSC resta separato e il bonus clima si coordina con il Piano sociale per il clima |

---

## 03-P2 — Elettricità rinnovabile a prezzo rinnovabile

**Problema in un dato.** Il prezzo unico nazionale dell'elettricità è stato di **115,32 €/MWh nel 2025**, +6,3% sul 2024, perché lo fissa il gas (GME, serie `03_pun_gme`). Le rinnovabili coprono il **41,1% della domanda** e nel 2025 si sono installati **7,19 GW** nuovi, contro circa 9 GW/anno necessari (Terna, serie `03_terna_2025`).

**Soluzione.**
- Tutta la nuova capacità rinnovabile incentivata va in aste GSE con contratti per differenza (CfD) a due vie: gli extra-ricavi tornano in bolletta.
- Un pool rinnovabile rivende a prezzo di costo una quota di questa energia a famiglie vulnerabili, PMI e comunità energetiche.
- Le autorizzazioni si accelerano con aree idonee definitive, silenzio-assenso effettivo e una squadra tecnica statale.

Il costo per il bilancio riguarda solo la squadra tecnica. I CfD sono finanziati in bolletta.

**Varianti.**

| Variante | Costo | Intensità | Fondi |
|---|---|---|---|
| PIENA (squadra tecnica di circa 150 persone, pool anche per le PMI) | 0,15 | 1,0 | RIALLOCAZIONE 0,10 + TARIFFE 0,05 (corrispettivi GSE) |
| ESSENZIALE (squadra tecnica di circa 60 persone, pool solo per famiglie vulnerabili) | 0,07 | 0,7 | RIALLOCAZIONE 0,05 + TARIFFE 0,02 |
| ZERO (solo CfD e aree idonee) | 0 | 0,45 | — |

### Articolato normativo essenziale (decreto legislativo in attuazione del Reg. (UE) 2024/1747)

**Art. 1 (Finalità).** 1. Il presente decreto allinea il prezzo dell'energia elettrica da fonti rinnovabili ai suoi costi di produzione, ne stabilizza il prezzo per i clienti finali e accelera l'installazione della capacità necessaria agli obiettivi del PNIEC.

**Art. 2 (Contratti per differenza a due vie).** 1. A decorrere dal 1° gennaio 2028 il sostegno pubblico alla nuova capacità di produzione da fonti rinnovabili è riconosciuto esclusivamente mediante contratti per differenza a due vie, assegnati dal GSE con procedure competitive tecnologicamente neutrali. 2. Le somme dovute dai produttori quando il prezzo di mercato supera il prezzo di esercizio sono destinate dall'ARERA alla riduzione degli oneri generali di sistema.

**Art. 3 (Pool rinnovabile).** 1. Il GSE cede a prezzo pari al costo medio ponderato dei contratti di cui all'articolo 2 una quota dell'energia contrattualizzata, fissata annualmente dall'ARERA, ai clienti titolari del bonus sociale elettrico, alle comunità energetiche rinnovabili e [PIENA] alle piccole e medie imprese.

**Art. 4 (Aree idonee e procedure).** 1. Entro sei mesi le Regioni completano l'individuazione delle aree idonee d'intesa in Conferenza unificata; in mancanza provvede lo Stato in via sostitutiva. 2. Nelle aree idonee il silenzio dell'amministrazione competente, decorsi i termini, equivale ad assenso, anche per gli atti di assenso paesaggistico.

**Art. 5 (Squadra tecnica nazionale).** 1. Presso il MASE, avvalendosi del GSE, è costituita una squadra tecnica di [PIENA: 150; ESSENZIALE: 60] unità a supporto delle Soprintendenze e dei Comuni con meno di 15.000 abitanti per l'istruttoria dei procedimenti autorizzativi.

**Art. 6 (Copertura finanziaria).** 1. Agli oneri dell'articolo 5, pari a [PIENA: 0,15; ESSENZIALE: 0,07] miliardi di euro annui dal 2028, si provvede:
- a) per [0,10; 0,05] miliardi mediante corrispondente riduzione degli stanziamenti del MASE per assistenza tecnica esterna;
- b) per la quota restante a valere sui corrispettivi riconosciuti al GSE ai sensi dell'articolo 25 del decreto-legge 24 giugno 2014, n. 91.

2. Gli articoli 2, 3 e 4 non comportano nuovi o maggiori oneri per la finanza pubblica.

### Cronoprogramma

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Schema di decreto legislativo; consultazione ARERA sul pool; ricognizione delle istanze pendenti per regione | MASE, ARERA, GSE |
| 12 mesi | Decreto in vigore; aree idonee definitive (o potere sostitutivo); squadra tecnica operativa; regole delle aste CfD | MASE, Regioni, Conferenza unificata, GSE |
| Fine legislatura | Prime aste CfD entro 18 mesi; ≥ 9 GW/anno installati; aste MACSE a regime | GSE, Terna, ARERA |

### Indicatori

| KPI | Base | 3 anni (2029) | 5 anni (2031) |
|---|---|---|---|
| Quota rinnovabili sulla domanda elettrica | 41,1% (2025, Terna) | ≥ 52% | ≥ 62% (traiettoria PNIEC al 2030, da verificare sul testo) |
| Nuova capacità rinnovabile installata | 7,19 GW (2025, Terna) | ≥ 9 GW/anno | ≥ 10 GW/anno |
| Tempo medio di autorizzazione degli impianti in area idonea | da rilevare entro 100 giorni (GSE/MASE) | −40% | −60% |

### Rischi e mitigazione

| Rischio | Mitigazione |
|---|---|
| Conflitti paesaggistici locali | Priorità alle superfici già compromesse; dibattito pubblico per i grandi impianti; compensazioni trasparenti ai comuni ospitanti |
| Saturazione della rete al Sud | Aste coordinate con il piano di sviluppo Terna |
| Prezzi di esercizio troppo alti | Aste competitive e neutrali rispetto alla tecnologia |
| Spesa GSE riclassificata nel conto della PA | Quota TARIFFE piccola (0,05); in alternativa tutto su riallocazione |

---

## 03-P3 — Ogni goccia conta: reti idriche e riuso *(dipende dai valori; nel nucleo robusto con la Carta 1)*

**Problema in un dato.** Nel 2022 si è perso il **42,4% dell'acqua immessa nelle reti comunali**, cioè **3,39 mld m³** (era il 42,2% nel 2020). Basilicata è al 65,5%, Abruzzo al 62,5%, Molise al 53,9%, Sardegna al 52,8%, Sicilia al 51,6% e Campania al 49,9%. Fonte: ISTAT, Censimento delle acque per uso civile, serie `03_acqua_perdite`.

**Soluzione.**
- Obiettivi di riduzione delle perdite vincolanti per ogni ambito, con premi e penalità tariffarie dell'ARERA.
- Aggregazione obbligatoria delle gestioni comunali in economia entro 24 mesi, con gestione pubblica o mista.
- Contributi FESR e fondo di garanzia CDP-BEI per le reti del Mezzogiorno.
- Riuso irriguo obbligatorio nei distretti a stress idrico.
- Bonus idrico sociale potenziato.

Gli investimenti, circa 3-5 mld/anno, poggiano in larga parte su tariffa e prestiti. Il contributo pubblico è una tantum.

**Varianti.**

| Variante | Costo | Intensità | Fondi |
|---|---|---|---|
| PIENA | 1,15 | 1,0 | COESIONE_2127 0,80 (una tantum) + RIALLOCAZIONE 0,05 + TARIFFE 0,30 (bonus idrico e premi) |
| ESSENZIALE (regole intere, investimenti solo per le regioni oltre il 50% di perdite) | 0,60 | 0,6 | COESIONE_2127 0,40 + RIALLOCAZIONE 0,03 + TARIFFE 0,17 |
| PILOTA (3 ambiti: Basilicata, Abruzzo, Sicilia) | 0,12 | 0,15 | COESIONE_2127 0,10 + RIALLOCAZIONE 0,02 |

Nello scenario prudente la parte a carico del bilancio permanente è minima (0,03-0,05 mld). Il resto è coesione una tantum, esclusa dalla spesa netta, oppure tariffa.

### Articolato normativo essenziale (decreto legislativo "Servizio idrico efficiente e riuso")

**Art. 1 (Finalità).** 1. Il presente decreto dimezza in dieci anni le perdite delle reti di distribuzione idrica, completa l'organizzazione industriale del servizio idrico integrato e promuove il riuso delle acque reflue depurate, nel rispetto dell'esito referendario del 2011 sulla remunerazione del capitale.

**Art. 2 (Obiettivi vincolanti di riduzione delle perdite).** 1. L'ARERA fissa per ciascun ambito territoriale ottimale obiettivi annuali di riduzione delle perdite idriche lineari e percentuali, con l'obiettivo nazionale di riportarle sotto il 25 per cento entro il 2036. 2. Il mancato raggiungimento comporta penalità tariffarie a carico del gestore, non trasferibili alle utenze. Il superamento comporta premialità.

**Art. 3 (Aggregazione delle gestioni).** 1. Entro ventiquattro mesi le gestioni in economia non conformi all'articolo 149-bis del decreto legislativo 3 aprile 2006, n. 152, confluiscono nel gestore unico d'ambito. 2. In caso di inerzia il Presidente della Regione, e in via sostitutiva il Governo, nomina un commissario. 3. Resta salva la facoltà dell'ente d'ambito di affidare il servizio a società interamente pubblica.

**Art. 4 (Fondo di garanzia e contributi).** 1. È istituito presso Cassa depositi e prestiti un fondo rotativo di garanzia sui finanziamenti a lungo termine ai gestori, con la partecipazione della BEI. 2. Le amministrazioni titolari dei programmi regionali FESR 2021-2027 riprogrammano, d'intesa con il Dipartimento per le politiche di coesione, risorse non ancora selezionate per [PIENA: 0,8; ESSENZIALE: 0,4] miliardi di euro annui nel triennio 2027-2029. Le risorse sono destinate alla dotazione del fondo e a contributi per distrettualizzazione, sostituzione delle reti e misuratori nelle regioni con perdite superiori al [PIENA: 45; ESSENZIALE: 50] per cento.

**Art. 5 (Riuso e tutela sociale).** 1. Nei distretti idrografici con severità idrica media o alta, i gestori degli impianti di depurazione sopra [PIENA: 10.000; ESSENZIALE: 100.000] abitanti equivalenti predispongono il riuso irriguo ai sensi del Regolamento (UE) 2020/741. 2. L'ARERA adegua il bonus sociale idrico in modo che l'aumento tariffario derivante dal presente decreto non gravi sui nuclei beneficiari.

**Art. 6 (Copertura finanziaria).** 1. Agli oneri dell'articolo 4, comma 2, si provvede a valere sulle risorse dei programmi della politica di coesione 2021-2027 e sul relativo cofinanziamento nazionale. 2. Agli oneri di supporto tecnico, pari a [0,05; 0,03] miliardi annui, si provvede mediante riduzione degli stanziamenti del MASE. 3. Gli oneri dell'articolo 5, comma 2, e le premialità dell'articolo 2 sono coperti dalle componenti tariffarie perequative stabilite dall'ARERA.

### Cronoprogramma

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ricognizione delle gestioni in economia per ambito; accordo con le Regioni del Sud sulla riprogrammazione FESR; consultazione ARERA sugli obiettivi | MASE, ARERA, Dip. Coesione, Regioni |
| 12 mesi | Decreto in vigore; obiettivi per ambito nel metodo tariffario; fondo CDP-BEI operativo; primi bandi per la distrettualizzazione | ARERA, CDP, BEI, enti d'ambito |
| Fine legislatura | Aggregazioni completate (commissari dove serve); spesa FESR entro il 2029-30; riuso operativo nei distretti siccitosi | Gestori, Regioni, Autorità di bacino, Consorzi di bonifica |

### Indicatori

| KPI | Base | 3 anni | 5 anni |
|---|---|---|---|
| Perdite idriche totali in distribuzione | 42,4% (2022, ISTAT; misura annuale ARERA-RQTI M1) | ≤ 38% | ≤ 33% |
| Regioni con perdite oltre il 50% | 5: Basilicata, Abruzzo, Molise, Sardegna, Sicilia (2022, ISTAT) | ≤ 3 | 0 |
| Acqua reflua riutilizzata in agricoltura | da rilevare entro 100 giorni (ISPRA/ISTAT) | base × 2 | base × 4 |

### Rischi e mitigazione

| Rischio | Mitigazione |
|---|---|
| Accusa di "privatizzazione" | Facoltà di gestione interamente pubblica (art. 3, c. 3); dati pubblici per gestore |
| Conflitto con i Comuni | Commissari solo dopo 24 mesi; supporto tecnico gratuito |
| Aumento delle tariffe | Bonus idrico adeguato per legge (art. 5, c. 2); penalità non trasferibili alle utenze |
| Lentezza dei cantieri e scadenza FESR (n+3) | Progetti già in parco progetti PNRR non finanziati; centrale di committenza; rotazione verso il fondo di garanzia |
| Diffidenza sul riuso | Controlli ARPA e garanzie sanitarie del Reg. UE 2020/741 |

---

## 03-P4 — Prevenire costa meno *(nucleo robusto, prima proposta per utilità attesa)*

**Problema in un dato.** Il **94,5% dei comuni** (7.463) è in aree a rischio frane, alluvioni, erosione o valanghe. **1,28 milioni di persone** vivono nelle aree a pericolosità da frana elevata e molto elevata (ISPRA, Rapporto dissesto ed. 2024). A fine aprile 2026 solo il **16%** delle imprese aveva la polizza catastrofale obbligatoria (IVASS). Nel 2025 il consumo di suolo è stato di **+102 km²**, record del decennio (ISPRA-SNPA, 2026).

**Soluzione.**
- Un Fondo nazionale per la prevenzione con dotazione pluriennale certa, assegnato su graduatoria di rischio e non sulle emergenze, con progettazione centralizzata per i piccoli Comuni.
- Uno schema assicurativo misto per le abitazioni, con riassicurazione pubblica oltre soglia e premi calmierati per i redditi bassi.
- Norme a costo zero: divieto di edificare nelle aree P3/P4, nessun indennizzo agli edifici abusivi o condonati, consumo di suolo netto zero al 2040.

**Varianti.**

| Variante | Costo | Intensità | Fondi |
|---|---|---|---|
| PIENA (fondo 1,2 + progettazione + contributo ai premi) | 1,50 | 1,0 | SAD 0,50 + RIALLOCAZIONE 0,40 + COESIONE_2127 0,40 + TARIFFE 0,20 |
| ESSENZIALE (fondo 0,6 sui rischi più alti, schema assicurativo con opt-out) | 0,80 | 0,6 | SAD 0,25 + RIALLOCAZIONE 0,20 + COESIONE_2127 0,25 + TARIFFE 0,10 |
| PILOTA (norme intere + 2 bacini pilota) | 0,20 | 0,25 | COESIONE_2127 0,15 + RIALLOCAZIONE 0,05 |

Dal 2030 la quota di coesione va sostituita con il ciclo 2028-34 o con altro gettito SAD. Altrimenti il fondo della PIENA scende a 0,9 mld.

### Articolato normativo essenziale (legge quadro "Prevenzione dei rischi naturali e territorio sicuro")

**Art. 1 (Finalità).** 1. La presente legge sposta le risorse pubbliche dalla riparazione dei danni alla prevenzione dei rischi idrogeologici, idraulici e costieri. Riduce l'esposizione di persone e beni, arresta il consumo di suolo netto e ripartisce in modo equo il rischio catastrofale tra Stato, assicurazioni e cittadinanza.

**Art. 2 (Fondo nazionale per la prevenzione).** 1. Presso la Presidenza del Consiglio dei ministri, Dipartimento della protezione civile, è istituito il Fondo nazionale per la prevenzione dei rischi naturali, con una dotazione di [PIENA: 1.200; ESSENZIALE: 600] milioni di euro annui dal 2029. 2. Il Fondo è ripartito annualmente su graduatoria nazionale di rischio elaborata dall'ISPRA sulla base della piattaforma IdroGEO e dei piani di gestione del rischio di alluvione. Le richieste conseguenti a eventi emergenziali non costituiscono criterio di priorità. 3. Per i Comuni con meno di 15.000 abitanti la progettazione è svolta da una struttura tecnica nazionale o dalla Regione in qualità di stazione appaltante.

**Art. 3 (Schema assicurativo per le abitazioni).** 1. Le polizze contro l'incendio dei fabbricati a uso abitativo includono, salvo rinuncia espressa [ESSENZIALE] o obbligatoriamente [PIENA], la copertura dei danni da alluvione, frana, inondazione e sisma, con premio determinato secondo criteri fissati con regolamento IVASS. 2. Sui premi di tali polizze si applica una maggiorazione mutualistica uniforme che finanzia la riduzione dei premi per i nuclei con ISEE non superiore a 15.000 euro. 3. La CONSAP riassicura i rischi eccedenti una soglia annua di sinistri, con garanzia dello Stato. La garanzia è iscritta nell'allegato al bilancio relativo alle garanzie prestate.

**Art. 4 (Territorio sicuro).** 1. Nelle aree classificate a pericolosità elevata e molto elevata dai piani di assetto idrogeologico e dai piani di gestione del rischio di alluvione è vietata la realizzazione di nuove costruzioni. 2. Gli immobili realizzati abusivamente, o oggetto di condono, in tali aree non accedono a contributi o indennizzi pubblici per danni da calamità naturali. 3. Lo Stato promuove programmi volontari di delocalizzazione con indennizzo. 4. Il consumo di suolo netto è azzerato entro il 2040, con obbligo di compensazione mediante de-impermeabilizzazione.

**Art. 5 (Valutazione).** 1. Ogni cinque anni la Corte dei conti riferisce alle Camere sul rapporto tra spesa per la prevenzione e spesa per le emergenze, sui tempi di spesa del Fondo e sulle passività potenziali dello schema di riassicurazione.

**Art. 6 (Copertura finanziaria).** 1. Agli oneri dell'articolo 2, pari a [PIENA: 1.300; ESSENZIALE: 700] milioni di euro annui comprensivi della struttura di progettazione, si provvede:
- a) per [500; 250] milioni mediante quota del maggior gettito derivante dalla riforma dei sussidi ambientalmente dannosi;
- b) per [400; 200] milioni mediante corrispondente riduzione delle autorizzazioni di spesa per interventi emergenziali e ristori, sulla base della media certificata dalla Ragioneria generale dello Stato nell'ultimo quinquennio;
- c) per [400; 250] milioni, nel triennio 2027-2029, a valere sui programmi FESR 2021-2027, obiettivo di policy 2.

2. Gli oneri dell'articolo 3, comma 2, sono a carico della maggiorazione mutualistica e non gravano sulla finanza pubblica.

### Cronoprogramma

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | DDL legge quadro; graduatoria di rischio ISPRA aggiornata; censimento della spesa emergenziale dell'ultimo quinquennio (RGS); tavolo IVASS-ANIA-CONSAP sullo schema | Protezione civile, MASE, MEF, ISPRA, IVASS |
| 12 mesi | Legge approvata; primo riparto del Fondo (quota coesione dal 2027); struttura nazionale di progettazione operativa; regolamento IVASS | Governo, Parlamento, Regioni, IVASS |
| Fine legislatura | Fondo a regime dal 2029; schema assicurativo per le abitazioni attivo; prime delocalizzazioni; prima relazione della Corte dei conti | Protezione civile, CONSAP, Autorità di bacino, Comuni |

### Indicatori

| KPI | Base | 3 anni | 5 anni |
|---|---|---|---|
| Imprese con polizza catastrofale | 16% (aprile 2026, IVASS) | ≥ 50% | ≥ 80% |
| Consumo di suolo netto annuo | +102 km² (2025, ISPRA-SNPA) | ≤ 60 km² | ≤ 35 km² |
| Rapporto tra spesa per la prevenzione e spesa per le emergenze | dato pubblico consolidato assente: da costruire con RGS entro 100 giorni | ≥ 1:1 | ≥ 2:1 |

### Rischi e mitigazione

| Rischio | Mitigazione |
|---|---|
| "Tassa sulla casa" percepita | Copertura dentro la polizza incendio; riduzione dei premi per ISEE bassi; opt-out nell'ESSENZIALE |
| Azzardo morale | Franchigie; sconti per chi fa prevenzione; nessun indennizzo agli abusivi |
| Scarsa capacità di spesa dei Comuni | Progettazione nazionale o regionale; graduatoria con progetti esecutivi |
| Riordino della spesa emergenziale non reale | Conta solo il taglio certificato RGS; altrimenti si riduce la dotazione |
| Passività potenziale della riassicurazione | Garanzia esposta in bilancio; relazione della Corte dei conti |
| Uscita dalla coesione dopo il 2029 | Clausola di sostituzione con il ciclo 2028-34 o con gettito SAD |

---

## 03-P5 — Contratto agro-climatico

**Problema in un dato.** Nel 2024 l'agricoltura ha emesso **28,0 Mt CO₂eq**, il **7,7%** del totale nazionale. Il **69%** di queste emissioni viene da fermentazione enterica e deiezioni: 13,5 + 6,0 Mt. Fonte: Eurostat env_air_gge, serie `03_ghg_settori`. Il calo dal 2005 è modesto: da 33,0 a 28,0 Mt.

**Soluzione.**
- Nella PAC si sposta progressivamente il sostegno dai pagamenti per ettaro ai pagamenti per risultati misurati: carbonio nel suolo, acqua, azoto, biodiversità.
- Un fondo mutualistico contro siccità e grandine rafforza AgriCat, con contributo pubblico condizionato all'adattamento.
- Biometano dai reflui zootecnici e consulenza gratuita per le piccole aziende.

Il cofinanziamento nazionale viene dalla riforma dei SAD agricoli.

**Varianti.**

| Variante | Costo | Intensità | Fondi |
|---|---|---|---|
| PIENA | 0,50 | 1,0 | SAD 0,40 (SAD agricoli, menu) + RIALLOCAZIONE 0,10 |
| ESSENZIALE (risultati solo dentro la PAC; consulenza per le aziende sotto i 20 ha) | 0,25 | 0,55 | SAD 0,20 + RIALLOCAZIONE 0,05 |
| PILOTA (3 territori, circa 3.000 aziende) | 0,05 | 0,15 | RIALLOCAZIONE 0,05 |

### Articolato normativo essenziale (decreto legislativo "Contratto agro-climatico")

**Art. 1 (Finalità).** 1. Il presente decreto remunera agricoltrici e agricoltori per risultati ambientali misurati e rafforza la loro protezione dai rischi climatici, per ridurre le emissioni agricole, preservare la fertilità dei suoli e la risorsa idrica e sostenere il reddito delle piccole e medie aziende.

**Art. 2 (Pagamenti per risultati).** 1. Nella modifica del Piano strategico nazionale della PAC e nella programmazione successiva al 2027, il MASAF destina una quota crescente degli interventi per il clima e l'ambiente a pagamenti commisurati a risultati misurati: carbonio organico del suolo, efficienza irrigua, bilancio dell'azoto, elementi del paesaggio. 2. Il CREA definisce entro dodici mesi protocolli semplificati di misurazione basati su dati satellitari e campionamenti.

**Art. 3 (Fondo mutualistico nazionale).** 1. Il contributo pubblico al fondo mutualistico nazionale per i danni da siccità, gelo e grandine è integrato con risorse nazionali, in misura decrescente nel quinquennio. È riconosciuto alle aziende che adottano le pratiche di adattamento definite con decreto del MASAF.

**Art. 4 (Reflui e consulenza).** 1. Gli allevamenti nelle zone vulnerabili ai nitrati della Pianura Padana hanno priorità nell'accesso agli incentivi esistenti per il biometano da reflui zootecnici. 2. Alle aziende con superficie agricola utilizzata inferiore a [PIENA: 50; ESSENZIALE: 20] ettari è assicurata consulenza tecnica gratuita tramite i servizi regionali e il CREA.

**Art. 5 (Copertura finanziaria).** 1. Agli oneri degli articoli 3 e 4, pari a [PIENA: 500; ESSENZIALE: 250] milioni di euro annui a regime, si provvede:
- a) per [400; 200] milioni mediante quota del maggior gettito derivante dalla revisione dei sussidi ambientalmente dannosi nel settore agricolo;
- b) per [100; 50] milioni mediante corrispondente riduzione degli stanziamenti del MASAF.

2. L'articolo 2 si attua con le risorse della PAC.

### Cronoprogramma

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Tavolo con le organizzazioni agricole; proposta italiana per il negoziato PAC post-2027; mandato al CREA sui protocolli | MASAF, CREA, Regioni |
| 12 mesi | Protocolli di misurazione; modifica del Piano strategico (ecoschemi a risultato con adesione volontaria); integrazione nazionale di AgriCat | MASAF, AGEA, ISMEA |
| Fine legislatura | Pagamenti per risultati su almeno il 10% della SAU; revisione al 4° anno; regole nella PAC 2028-34 | MASAF, Commissione UE, Regioni |

### Indicatori

| KPI | Base | 3 anni | 5 anni |
|---|---|---|---|
| Emissioni agricole | 28,0 Mt CO₂eq (2024, Eurostat env_air_gge) | ≤ 27,0 Mt | ≤ 26,0 Mt |
| SAU sotto contratti a risultato | 0% (2026) | ≥ 5% | ≥ 15% |
| Aziende sotto i 20 ha aderenti, sul totale degli aderenti | da rilevare (AGEA) | ≥ 40% | ≥ 50% |

### Rischi e mitigazione

| Rischio | Mitigazione |
|---|---|
| Proteste agricole (come nel 2024) | Adesione volontaria iniziale; costruzione con le organizzazioni; riforma del gasolio agricolo graduale e compensata dal fondo mutualistico |
| Costi e incertezza della misurazione | Protocolli semplificati e dati satellitari pubblici; verifica a campione |
| Vincoli UE sulla PAC | Pilota come prova d'efficacia per il negoziato post-2027 |
| Gettito SAD conteso con 03-P1 | Con il dividendo PIENO, P5 scende a PILOTA o va coperta con altra riallocazione |

---

## Quadro di sintesi delle varianti (mld €/anno a regime)

| Proposta | PIENA | ESSENZIALE | PILOTA / ZERO | Fondi in bilancio permanenti | Una tantum / fuori bilancio |
|---|---|---|---|---|---|
| 03-P1 Dividendo climatico | 5,0 (1,0) | 1,2 (0,5) | ZERO 0 (0,2) | SAD | — |
| 03-P2 Rinnovabili a prezzo rinnovabile | 0,15 (1,0) | 0,07 (0,7) | ZERO 0 (0,45) | RIALLOCAZIONE | TARIFFE |
| 03-P3 Reti idriche e riuso | 1,15 (1,0) | 0,60 (0,6) | PILOTA 0,12 (0,15) | RIALLOCAZIONE (0,02-0,05) | COESIONE_2127, TARIFFE |
| 03-P4 Prevenzione e assicurazione | 1,50 (1,0) | 0,80 (0,6) | PILOTA 0,20 (0,25) | SAD, RIALLOCAZIONE | COESIONE_2127, TARIFFE |
| 03-P5 Contratto agro-climatico | 0,50 (1,0) | 0,25 (0,55) | PILOTA 0,05 (0,15) | SAD, RIALLOCAZIONE | — |

*Tra parentesi l'intensità.*

**Combinazione suggerita all'ottimizzatore:** P1 ESSENZIALE + P2 PIENA + P3 PIENA + P4 PIENA + P5 ESSENZIALE.
- Il prelievo SAD dell'area è di 1,2 + 0,5 + 0,2 = **1,9 mld**, sotto la capienza minima del registro (2,0).
- La quota coesione è di 1,2 mld una tantum.
- La riallocazione è di 0,6 mld.

Con P1 PIENA il prelievo SAD dell'area sale a 5,7 mld. Lo sostiene solo un menu SAD vicino al massimo, a spese di P4 e P5 o di altre aree.

---

## 03-P6 — Energia che si può pagare: un buono unico che segue il freddo e il caldo, aiuti mirati nelle crisi, niente buio d'inverno

*Aggiunta il 1° dicembre 2026 dopo la ricerca sull'equità dell'energia (`benchmark/energia_equita.md`, con `benchmark/energia_territori.md`, `energia_redditi.md`, `energia_gruppi.md`; dati `dati/serie/03b_*`, `03c_*`, `03d_*`). Scelte politiche di chi guida il progetto: un buono unico per tutti i combustibili, che sale con il freddo e il caldo del luogo e scende senza scalini; una legge che fissa in anticipo aiuti mirati per la prossima crisi energetica. Non rifà il dividendo climatico (03-P1), di cui può essere il canale di pagamento, né il pool di energia rinnovabile a prezzo di costo (03-P2).*

**Problema in un dato.**
- **Il bonus non arriva a chi ha freddo.** Le famiglie in povertà energetica sono 2,4 milioni (9,1%, OIPE 2024), il valore più alto di sempre. Meno di una su cinque riceve il bonus sociale elettrico. Le famiglie con il bonus sono scese da 4,6 milioni nel 2023 a 2,7 milioni nel 2025, quando la soglia ISEE è tornata a 9.796 euro. Nel 2023 i bonus hanno ridotto la povertà energetica di appena 0,5 punti (Banca d'Italia).
- **Dove abiti.** La povertà energetica riguarda il 13,4% delle famiglie del Mezzogiorno e il 5,6% del Centro; in Puglia il 18,1%. Nelle Isole solo il 30% delle famiglie ha il gas di rete: chi si scalda con gasolio, GPL o legna non ha il bonus gas. In Sardegna i bonus gas sono 0,2 ogni 100 famiglie. Per ogni famiglia in povertà energetica ci sono 2,6 bonus elettrici in Campania e 0,36 in Trentino-Alto Adige (ARERA, OIPE).
- **Caldo.** I gradi giorno di raffrescamento sono 2,8 volte quelli del 1981-1990. Nel 2024 i morti attribuibili al caldo sono stati circa 19.000. La sorveglianza attiva delle persone fragili c'è solo in 22 città. Il 27,1% delle persone sole sopra i 65 anni vive in una casa non abbastanza calda d'inverno (UE 20,6%).
- **Quanto guadagni.** Nel 2022 luce e gas pesavano il 14,7% del reddito del decimo più povero e il 2,9% del più ricco. Gli aiuti generali contro il caro energia hanno dato 811 euro al quinto più ricco e 468 al più povero (Banca d'Italia, QEF 738).
- **Prezzi.** Chi consuma meno di 1.000 kWh l'anno paga l'elettricità 0,64 euro/kWh (UE 0,50). I clienti vulnerabili rimasti in maggior tutela pagano circa il 10% in più del servizio assegnato con gara agli altri clienti. Nel 2025 le sanzioni per il telemarketing scorretto di energia e telefonia sono state 520.000 euro in tutto (Eurostat, ARERA, AGCM).

**Soluzione.** Cinque interventi: un buono unico al posto dei bonus luce e gas, aiuti mirati scritti in legge per la prossima crisi, il prezzo migliore per i vulnerabili, nessuno al buio o al freddo, e una misura ufficiale della povertà energetica.
1. **Un buono energia unico.**
   - Sostituisce il bonus sociale elettrico e il bonus gas. Spetta in automatico, sulla base dell'ISEE, senza domanda.
   - L'importo dipende dal numero di persone, dalla zona climatica del comune (freddo d'inverno) e dai gradi giorno di raffrescamento della provincia (caldo d'estate). Una famiglia con una persona sopra i 75 anni, una persona con disabilità o un bambino sotto i 3 anni riceve una maggiorazione estiva.
   - Vale per tutti i combustibili. Chi ha luce e gas di rete lo riceve come sconto in bolletta. Chi si scalda con gasolio, GPL, legna, pellet o teleriscaldamento lo riceve come accredito dall'INPS, come in Francia. Si può usare anche per piccoli lavori di efficienza.
   - Senza scalini: pieno fino alla soglia attuale e poi decrescente fino a zero a 15.000 euro di ISEE. Soglie e importi sono fissati per legge per tre anni e aggiornati con i prezzi.
   - Ogni anno la famiglia riceve un avviso: «Hai ricevuto X euro di buono energia».
   - Se è attivo il dividendo climatico (03-P1), il suo bonus clima passa dallo stesso buono, senza un canale nuovo.
2. **Aiuti mirati per la prossima crisi.**
   - Se il prezzo all'ingrosso dell'elettricità o del gas supera per due mesi una soglia fissata dal Ministero, il buono si estende in automatico fino a 30.000 euro di ISEE, con importi decrescenti, finché il prezzo non torna sotto la soglia.
   - L'estensione è pagata da un Fondo per le crisi energetiche; oltre il fondo serve una legge che indichi la copertura.
   - I tagli generalizzati di accise, IVA e oneri, se decisi, durano al massimo sei mesi e arrivano alle Camere con una valutazione di chi ne beneficia per decile di reddito.
   - Per i carburanti, un contributo per chi ha reddito basso e vive in un comune senza alternativa all'auto.
3. **Il prezzo migliore per i vulnerabili.**
   - I clienti vulnerabili ancora in maggior tutela pagano il prezzo del servizio assegnato con gara, se è più basso.
   - Ogni anno chi ha il buono ed è nel mercato libero riceve dal Sistema informativo integrato il confronto con il servizio per i vulnerabili e può passare con un solo atto.
   - La conferma scritta di un contratto di energia proposto al telefono, già obbligatoria, vale solo se arriva dopo la scheda di confronto con il servizio per i vulnerabili.
4. **Nessuno al buio o al freddo.**
   - Da novembre a marzo chi ha il buono non può avere la fornitura sospesa per morosità: la potenza si riduce e c'è un piano di rientro in 12 rate. Il venditore avvisa i servizi sociali del Comune.
   - Il bonus per chi usa apparecchi elettromedicali salvavita diventa automatico: su richiesta della persona, l'ASL comunica solo l'uso dell'apparecchio e il suo consumo, senza la diagnosi.
   - In ogni Comune sopra i 50.000 abitanti c'è un elenco delle persone fragili, con una chiamata attiva nei giorni di allerta per il caldo e un piano freddo d'inverno.
5. **Una misura ufficiale.** L'ISTAT pubblica ogni anno la povertà energetica per regione, come chiede la direttiva europea sull'efficienza energetica. ARERA pubblica per provincia buoni, morosità e sospensioni. Il Governo manda alle Camere e all'UPB la valutazione per decile di reddito di ogni misura energetica sopra i 500 milioni.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Tutti e cinque gli interventi; buono decrescente fino a 15.000 euro di ISEE, con maggiorazione estiva | 0,01 / 0,25 / 0,33 → 0,33 (2029) | 1 | SAD 0,25; RIALLOCAZIONE 0,04; TARIFFE 0,04 |
| **ESSENZIALE** | Buono unico per tutti i combustibili, automatico, decrescente fino a 12.000 euro; maggiorazione estiva solo per le famiglie con una persona sopra i 75 anni, una persona con disabilità o un bambino sotto i 3 anni; elenco dei fragili solo nei Comuni sopra i 100.000 abitanti; il resto come la piena | 0,01 / 0,13 / 0,17 → 0,17 (2029) | 0,6 | SAD 0,12; RIALLOCAZIONE 0,02; TARIFFE 0,03 |
| ZERO | Solo regole: aiuti mirati per la crisi, prezzo migliore per i vulnerabili, conferma scritta dei contratti al telefono, bonus salvavita automatico, niente sospensioni d'inverno, misura ufficiale; i bonus luce e gas restano come oggi | 0,005 / 0,045 / 0,045 → 0,045 (2028) | 0,35 | RIALLOCAZIONE 0,005; TARIFFE 0,04 |

**Costi stimati da GovernAI:**
- buono decrescente fino a 15.000 euro: 0,2-0,25 miliardi in più rispetto ai bonus di oggi (circa 1,9 milioni di famiglie in più per la luce e 1,4 milioni per il gas, a metà importo in media);
- accredito a chi si scalda senza rete: 0,03-0,05 miliardi, in parte con il gettito di SAD10, che sostituisce la vecchia agevolazione per il gasolio e il GPL nelle zone svantaggiate;
- maggiorazione estiva: 0,03-0,06 miliardi;
- elenco dei fragili e piano freddo: 0,03-0,06 miliardi;
- bonus salvavita automatico e niente sospensioni d'inverno: 0,02-0,06 miliardi in bolletta;
- misura ufficiale, avvisi e vigilanza: meno di 0,01 miliardi.

Il costo dei bonus di oggi, circa 1,0-1,3 miliardi l'anno, resta dove è: negli oneri della bolletta. Gli aiuti di crisi non costano nulla negli anni normali. In una crisi come quella del 2022 proteggere i due quinti più poveri costa circa 5-6 miliardi l'anno, contro 16-17 di misure generali: circa 10 miliardi risparmiati per ogni anno di crisi [Stima].

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 2, 3, secondo comma, 32 e 38 della Costituzione e dell'articolo 28 della direttiva (UE) 2019/944, la presente legge assicura alle famiglie in condizione di disagio economico o fisico l'accesso all'energia necessaria per riscaldare e raffrescare l'abitazione, qualunque sia la fonte usata.
>
> **Art. 2 (Buono energia).** 1. A decorrere dal 1° gennaio 2028 il bonus sociale per la fornitura di energia elettrica e il bonus sociale per la fornitura di gas naturale sono sostituiti dal buono energia, riconosciuto in modo automatico ai nuclei familiari con ISEE non superiore a [PIENA: 15.000; ESSENZIALE: 12.000] euro. 2. L'importo è pieno fino alla soglia ISEE vigente per i bonus sociali e decresce in modo lineare fino ad annullarsi alla soglia del comma 1. È determinato in base alla numerosità del nucleo, alla zona climatica del comune di residenza, ai gradi giorno di raffrescamento della provincia e alla presenza nel nucleo di persone con più di 75 anni, di persone con disabilità o di bambini sotto i 3 anni. 3. Per le forniture di energia elettrica e di gas naturale il buono è riconosciuto come sconto in bolletta secondo le modalità stabilite dall'ARERA. Per i nuclei che non hanno una fornitura di gas naturale è erogato dall'INPS come accredito annuale, utilizzabile per l'acquisto di qualsiasi combustibile o servizio di riscaldamento e per piccoli interventi di efficienza energetica. 4. Le soglie e gli importi sono stabiliti con decreto del Ministro dell'ambiente e della sicurezza energetica, di concerto con il Ministro dell'economia e delle finanze, sentita l'ARERA, per periodi di tre anni, e sono aggiornati ogni anno in base all'indice dei prezzi al consumo per l'energia. 5. Restano a carico delle componenti tariffarie gli oneri dello sconto in bolletta di cui al comma 3, primo periodo, nei limiti della spesa per i bonus sociali sostenuta nell'anno precedente all'entrata in vigore della presente legge; la spesa ulteriore e l'accredito di cui al comma 3, secondo periodo, sono a carico del bilancio dello Stato. L'aggiornamento di cui al comma 4 è disposto nei limiti delle risorse stanziate; l'onere è valutato e soggetto al monitoraggio di cui all'articolo 17, commi 12 e seguenti, della legge 31 dicembre 2009, n. 196.
>
> **Art. 3 (Crisi energetiche).** 1. Quando la media mensile del prezzo all'ingrosso dell'energia elettrica o del gas naturale supera per due mesi consecutivi la soglia stabilita con decreto del Ministro dell'economia e delle finanze, sentita l'ARERA, la soglia ISEE dell'articolo 2 è elevata a 30.000 euro con importi decrescenti, fino al mese successivo al rientro del prezzo sotto la soglia. 2. Le disposizioni che introducono riduzioni generalizzate delle accise, dell'imposta sul valore aggiunto o degli oneri generali di sistema indicano un termine di efficacia non superiore a sei mesi e sono accompagnate da una valutazione dei loro effetti per decile di reddito, trasmessa alle Camere. 3. L'elevazione di cui al comma 1 opera nei limiti del Fondo per le crisi energetiche, istituito nello stato di previsione del Ministero dell'economia e delle finanze con la dotazione stabilita ogni anno dalla legge di bilancio; oltre tale limite è disposta con provvedimento legislativo che ne indica la copertura.
>
> **Art. 4 (Clienti vulnerabili).** 1. Ai clienti vulnerabili serviti in maggior tutela si applica, se più basso, il prezzo del servizio a tutele graduali assegnato con procedure concorsuali. 2. Ogni anno il gestore del Sistema informativo integrato invia ai titolari del buono serviti nel mercato libero il confronto con il servizio per i clienti vulnerabili. 3. All'articolo 51, comma 6, del Codice del consumo, di cui al decreto legislativo 6 settembre 2005, n. 206, è aggiunto il seguente periodo: "Per i contratti di fornitura di energia elettrica e di gas naturale, la conferma scritta è valida solo se successiva alla consegna della scheda di confronto prevista dall'ARERA."
>
> **Art. 5 (Tutele d'inverno e salvavita).** 1. Dal 1° novembre al 31 marzo la fornitura dei titolari del buono non può essere sospesa per morosità; è ammessa la sola riduzione della potenza, con un piano di rientro in dodici rate; il venditore ne informa i servizi sociali del Comune. 2. Su richiesta dell'interessato, le aziende sanitarie comunicano al Sistema informativo integrato esclusivamente l'uso di apparecchiature elettromedicali salvavita e il relativo fabbisogno di energia, senza dati sulla diagnosi, per riconoscere in modo automatico il bonus per disagio fisico. Le modalità sono stabilite con decreto del Ministro della salute, di concerto con il Ministro dell'ambiente e della sicurezza energetica, ai sensi dell'articolo 2-sexies del decreto legislativo 30 giugno 2003, n. 196, sentito il Garante per la protezione dei dati personali e previa valutazione d'impatto. 3. I Comuni con più di [PIENA: 50.000; ESSENZIALE: 100.000] abitanti tengono, con le aziende sanitarie, un elenco delle persone fragili esposte al caldo e al freddo e organizzano chiamate attive nei giorni di allerta.
>
> **Art. 6 (Misura e valutazione).** L'ISTAT pubblica ogni anno l'indicatore della povertà energetica per regione, in attuazione dell'articolo 24 della direttiva (UE) 2023/1791. L'ARERA pubblica ogni anno per provincia i buoni, le morosità e le sospensioni. Il Governo trasmette alle Camere e all'Ufficio parlamentare di bilancio la valutazione per decile di reddito delle misure energetiche di importo superiore a 500 milioni di euro; l'Ufficio può esaminarla nell'ambito delle funzioni di cui all'articolo 18 della legge 24 dicembre 2012, n. 243.
>
> **Art. 7 (Copertura finanziaria).** Agli oneri a carico del bilancio dello Stato, pari a [PIENA: 10 milioni per il 2027, 0,25 miliardi per il 2028 e 0,29 miliardi annui dal 2029] si provvede, per [0,25] miliardi annui, mediante corrispondente riduzione dell'accantonamento del fondo speciale di parte corrente dello stato di previsione del Ministero dell'economia e delle finanze, alimentato in legge di bilancio con le misure di riforma dei sussidi ambientalmente dannosi indicate e quantificate, e per la quota restante mediante riduzione delle autorizzazioni di spesa indicate, per capitolo e per anno, nell'allegato. Gli oneri degli articoli 4 e 5, commi 1 e 2, sono a carico delle componenti tariffarie.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; scambio di dati INPS-SII-ASL; tabelle di zona climatica e di caldo per provincia | MASE, MEF, INPS, ARERA, Garante privacy |
| 12 mesi | Buono attivo dal 2028; primi accrediti a chi si scalda senza rete; elenchi dei fragili nelle città; prima misura ISTAT | INPS, ARERA, Comuni, ASL, ISTAT |
| Fine legislatura | Valutazione: famiglie raggiunte, povertà energetica per regione, sospensioni d'inverno, costo per famiglia aiutata | UPB, ISTAT, valutatore indipendente |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Famiglie in povertà energetica | 9,1% (OIPE, 2024) | 8,0% | 7,0% |
| Famiglie in povertà energetica raggiunte dal buono | meno di 1 su 5 (2024) | 1 su 2 | 2 su 3 |
| Divario di povertà energetica Mezzogiorno-Centro | 13,4% contro 5,6% (2024) | 11% contro 5% | 9% contro 5% |
| Famiglie con il bonus per disagio fisico | 86.010 (2025) | 120.000 | tutte quelle con apparecchi salvavita |

**Rischi e mitigazione.**
- **Il buono per tutti i combustibili sposta risorse:** chi ha freddo in montagna e nelle Isole senza metano riceve di più. L'importo pieno resta a chi ha l'ISEE più basso, quindi il Sud non perde nulla rispetto a oggi.
- **Accredito usato per altro:** è vincolato a combustibili, servizi di riscaldamento e lavori, con controlli a campione; un uso diverso porta alla restituzione.
- **La legge sulla crisi non vincola le leggi future:** non lo può fare. Ma un taglio generale deve avere una scadenza e arrivare alle Camere con i suoi effetti per reddito, così il costo si vede prima.
- **Dati sanitari:** solo su richiesta della persona, solo l'uso dell'apparecchio e non la diagnosi, con un decreto, la valutazione d'impatto e il parere del Garante.
*Controllo giuridico del 1° dicembre 2026: compatibile con condizioni (Costituzione, fisco e diritto UE). La bolletta paga solo lo sconto in bolletta; l'accredito per gli altri combustibili è a carico del bilancio. L'estensione del buono nelle crisi ha un fondo con la sua dotazione; una legge non può vincolare le leggi future, quindi i tagli generali hanno solo un termine massimo e una valutazione per decile. La conferma scritta dei contratti al telefono esiste già e si aggiunge la scheda di confronto; l'ASL comunica solo l'uso dell'apparecchio salvavita, con un decreto e il parere del Garante. La copertura usa un fondo speciale alimentato da misure indicate in legge di bilancio, non il gettito accertato dopo. Le correzioni sono recepite.*

---

## 03-P7 — Case che consumano meno, bollette giuste: lavori gratuiti per chi ha poco, case popolari con il sole sul tetto, affitti efficienti, sconti all'industria solo a chi investe

*Aggiunta il 1° dicembre 2026 dopo la ricerca sull'equità dell'energia (`benchmark/energia_equita.md`, con `benchmark/energia_gruppi.md`, `energia_territori.md`, `energia_redditi.md`; dati `dati/serie/03b_*`, `03c_*`, `03d_*`). Scelte politiche di chi guida il progetto: classe energetica minima per affittare solo per i grandi proprietari, con aiuti per i piccoli; sconto pieno sulla bolletta alle imprese energivore solo per chi investe, con il risparmio restituito a famiglie e piccole imprese. Usa la quota per gli edifici del Piano sociale per il clima e risorse nazionali diverse da quelle già destinate all'affitto. Non rifà il recupero delle case popolari vuote (04-P2) né il contributo all'affitto (04-P10).*

**Problema in un dato.**
- **Chi affitta non decide i lavori.** Negli ultimi cinque anni ha fatto lavori di efficienza energetica il 16,7% dei proprietari, l'8,8% degli inquilini e il 5,8% degli inquilini poveri (Eurostat, 2023).
- **I soldi pubblici sono andati a chi ha di più.** Tra il 40% e il 43% delle famiglie che hanno usato Superbonus ed ecobonus sta nel quinto più ricco (Banca d'Italia). Il Superbonus ha dato 2.393 euro per abitante al Centro-Nord e 1.912 al Mezzogiorno: è andato dove fa più freddo, non dove c'è più povertà energetica (ENEA, OIPE).
- **Case popolari.** Circa 300.000 alloggi popolari sono nelle classi energetiche peggiori, F e G (Federcasa-Nomisma, dato di stampa da verificare). Chi ci abita ha spesso il reddito più basso e la bolletta più alta per metro quadro.
- **Bollette.** Le agevolazioni alle imprese energivore valgono circa 2 miliardi l'anno, per 5.381 imprese, il 79% al Nord. Gli altri clienti le pagano con circa 1,47 miliardi, e il 62% di questa cifra viene da famiglie e piccole imprese. Una piccola impresa paga l'elettricità 0,389 euro/kWh: il 36% sopra la media UE e 2,9 volte la grande impresa (ARERA, CSEA, Eurostat).
- **Dove abiti.** Al Sud ogni cliente ha perso 60 minuti di corrente nel 2024, con 5,6 interruzioni, contro 37 minuti e 2,7 interruzioni al Centro-Nord; nei piccoli comuni della Puglia si arriva a 99 minuti (ARERA). Al Sud ci sono 25 impianti fotovoltaici domestici ogni 1.000 abitanti, al Centro-Nord 33.
- **Comunità energetiche.** A fine 2025 le comunità energetiche rinnovabili operative avevano circa 18.000 membri (dato GSE riportato dalla stampa): poche, e quasi mai con chi non ha un tetto.

**Soluzione.** Cinque interventi: lavori gratuiti per chi ha poco, case popolari efficienti, affitti efficienti senza togliere case dal mercato, sconti all'industria legati agli investimenti, reti e comunità energetiche che arrivano anche al Sud e a chi è in affitto.
1. **Lavori gratuiti per chi ha poco.**
   - Le famiglie con ISEE fino a 15.000 euro che vivono in case di classe F o G ricevono i lavori gratis: isolamento leggero, infissi, pompe di calore, schermature contro il caldo.
   - Uno sportello pubblico per provincia, con ENEA e gli enti delle case popolari, fa la diagnosi, sceglie l'impresa con gara e segue i lavori, come in Irlanda.
   - Priorità alle regioni con povertà energetica sopra il 12% e alle zone più calde.
   - Si usa la quota per gli edifici del Piano sociale per il clima, spostata verso le case peggiori e le famiglie più povere, più un cofinanziamento nazionale.
2. **Case popolari efficienti, con il sole sul tetto.**
   - Piano decennale per gli alloggi popolari abitati in classe F e G: isolamento, pompe di calore, fotovoltaico sul tetto e una comunità energetica per ogni caseggiato.
   - I lavori si fanno con contratti di rendimento energetico: l'impresa è pagata con i risparmi. L'ente gestore tiene una parte dei risparmi per la manutenzione.
   - Gli inquilini non possono pagare di più in totale, tra canone e bolletta.
3. **Affitti efficienti.**
   - Per le società e per chi possiede più di quattro abitazioni: nessun nuovo contratto di affitto per le case in classe G dal 2030 e in classe F dal 2034, con un attestato energetico valido e verificato a campione. Il rinnovo tacito non conta come contratto nuovo.
   - Chi viola la regola non rende nullo il contratto, che resta valido per l'inquilino: paga una sanzione, deve fare i lavori entro due anni e nel frattempo il canone scende del 10%.
   - Esenzioni per gli edifici vincolati e quando i lavori costano troppo rispetto al valore della casa.
   - I piccoli proprietari non hanno obblighi: se affittano a canone concordato ricevono un contributo maggiorato per i lavori.
   - Dal 2028, quando parte il prezzo europeo della CO₂ sul riscaldamento, il costo si divide tra proprietario e inquilino secondo la classe energetica, come in Germania: il proprietario paga il 10% in classe A e il 90% in classe G.
4. **Sconti all'industria solo a chi investe.**
   - Le agevolazioni in bolletta alle imprese energivore restano nei limiti europei, ma sono piene solo per chi realizza le misure della diagnosi energetica o copre almeno metà dei consumi con contratti di energia rinnovabile. Per le altre scendono nella misura richiesta dalle regole europee.
   - Il risparmio, circa 0,3 miliardi l'anno, riduce la parte degli oneri che oggi pagano famiglie e piccole imprese.
   - Le nuove regole si notificano alla Commissione europea e valgono dopo la sua autorizzazione, con un periodo transitorio per chi ha già investito contando sulle regole di oggi.
5. **Reti e comunità energetiche per tutti.**
   - Il Ministro indica all'ARERA, che resta indipendente, l'obiettivo di portare entro il 2030 la durata delle interruzioni in ogni regione sotto 1,2 volte la media italiana e di rafforzare gli indennizzi automatici per le interruzioni lunghe.
   - Le comunità energetiche finanziate con fondi pubblici offrono almeno il 20% dei posti alle famiglie con il buono energia (03-P6) e agli inquilini delle case popolari, senza costi di ingresso; i posti non richiesti in sei mesi tornano liberi. L'incentivo più alto per l'energia condivisa con loro parte dopo l'autorizzazione europea.
   - Il GSE pubblica ogni anno chi fa parte delle comunità energetiche, per Comune.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Tutti e cinque gli interventi; circa 40.000 case l'anno con lavori gratuiti e 30.000 alloggi popolari l'anno | 0,05 / 0,30 / 0,45 → 0,50 (2030) | 1 | SPESE_FISCALI 0,35; TARIFFE 0,15 |
| ESSENZIALE | Lavori gratuiti e case popolari dimezzati (circa 20.000 e 15.000 l'anno), solo con la quota del Piano sociale per il clima e un cofinanziamento ridotto; obiettivo di qualità delle reti senza indennizzi raddoppiati; il resto come la piena | 0,02 / 0,12 / 0,18 → 0,20 (2030) | 0,55 | SPESE_FISCALI 0,15; TARIFFE 0,05 |
| **ZERO** | Solo regole: sconti all'industria legati agli investimenti, classe minima per i grandi proprietari, 20% dei posti nelle comunità energetiche, Piano sociale per il clima spostato verso le case F e G, obiettivo di qualità delle reti, dati pubblici | 0,005 / 0,005 / 0,005 → 0,005 | 0,35 | RIALLOCAZIONE 0,005 |

**Costi stimati da GovernAI:**
- lavori gratuiti: circa 0,6-0,9 miliardi l'anno nella piena, in gran parte dalla quota per gli edifici del Piano sociale per il clima (già programmata, quindi spostata senza costi nuovi), con un cofinanziamento nazionale di 0,15 miliardi;
- case popolari: 0,12 miliardi l'anno di parte pubblica, il resto pagato con i risparmi e con gli incentivi già esistenti (conto termico, comunità energetiche);
- contributo ai piccoli proprietari che affittano a canone concordato e sportelli: 0,08 miliardi;
- qualità delle reti e comunità energetiche: 0,15 miliardi in bolletta, come investimenti remunerati dalle tariffe di distribuzione;
- sconti all'industria: nessun costo per il bilancio; fino a circa 0,3 miliardi possono spostarsi in bolletta dagli energivori che non investono a famiglie e piccole imprese, secondo quanto consentono le regole europee.

La parte nazionale si paga con risorse generali del bilancio diverse da quelle già destinate all'affitto (04-P10, 04-P11).

**Articolato normativo essenziale** (disegno di legge collegato alla manovra e decreto legislativo di recepimento della direttiva (UE) 2024/1275)

> **Art. 1 (Finalità).** In attuazione degli articoli 3, secondo comma, 41, 42 e 117 della Costituzione, delle direttive (UE) 2024/1275 e 2023/1791 e del regolamento (UE) 2023/955, la presente legge orienta la spesa pubblica per l'efficienza energetica degli edifici verso le abitazioni peggiori e le famiglie con meno risorse, e distribuisce in modo più equo i costi del sistema elettrico.
>
> **Art. 2 (Lavori gratuiti per le famiglie a basso reddito).** 1. Le famiglie con ISEE non superiore a 15.000 euro che abitano in edifici di classe energetica F o G possono ottenere gratuitamente interventi di efficienza energetica e di protezione dal caldo, nei limiti delle risorse del Piano sociale per il clima destinate agli edifici e del fondo di cui al comma 3. 2. In ogni provincia uno sportello unico, costituito dall'ENEA con gli enti gestori dell'edilizia residenziale pubblica, esegue la diagnosi, affida i lavori con procedure di evidenza pubblica e ne verifica i risultati. 3. È istituito presso il Ministero dell'ambiente e della sicurezza energetica il Fondo per il cofinanziamento nazionale, con una dotazione di [PIENA: 0,15; ESSENZIALE: 0,08] miliardi di euro annui dal 2028. Il Governo propone alla Commissione europea la modifica del Piano sociale per il clima necessaria. 4. Le risorse sono assegnate con criteri di bisogno: povertà energetica, classe energetica, gradi giorno di riscaldamento e di raffrescamento.
>
> **Art. 3 (Edilizia residenziale pubblica).** 1. Le Regioni e gli enti gestori adottano, d'intesa con lo Stato, piani decennali di riqualificazione energetica degli alloggi di edilizia residenziale pubblica abitati in classe F o G, anche mediante contratti di rendimento energetico ai sensi del decreto legislativo 4 luglio 2014, n. 102, e la costituzione di comunità energetiche rinnovabili. 2. La somma del canone e della spesa energetica dell'inquilino non può aumentare per effetto degli interventi. 3. Una quota dei risparmi, stabilita dal contratto, è destinata alla manutenzione degli alloggi.
>
> **Art. 4 (Prestazione minima degli alloggi in locazione).** 1. Dal 1° gennaio 2030 le persone giuridiche e le persone fisiche proprietarie di più di quattro unità abitative non possono stipulare nuovi contratti di locazione abitativa per unità in classe energetica G, e dal 1° gennaio 2034 in classe F. 2. Il divieto non si applica agli edifici vincolati e quando il costo degli interventi necessari supera la soglia stabilita con decreto in rapporto al valore dell'immobile. La classe energetica è accertata con attestato di prestazione energetica in corso di validità. Il rinnovo tacito di un contratto in corso non costituisce nuovo contratto. 2-bis. In caso di violazione il contratto resta valido; al locatore si applica una sanzione amministrativa da 1.000 a 10.000 euro e l'obbligo di eseguire gli interventi entro due anni, durante i quali il canone è ridotto del 10 per cento. 3. Ai proprietari di non più di quattro unità che le locano a canone concordato ai sensi dell'articolo 2, comma 3, della legge 9 dicembre 1998, n. 431, spetta un contributo maggiorato per gli interventi di efficienza. 4. Dall'avvio del sistema di scambio di quote di emissione per gli edifici, il costo del carbonio sulla spesa per il riscaldamento, calcolato in modo forfettario sulla base dei consumi e del prezzo medio delle quote, è a carico del proprietario per una quota crescente con il peggioramento della classe energetica, dal 10 per cento per la classe A al 90 per cento per la classe G; il conduttore la detrae dal canone o dalle spese. Le modalità di calcolo sono stabilite con decreto.
>
> **Art. 5 (Agevolazioni alle imprese a forte consumo di energia).** 1. Le agevolazioni sulle componenti degli oneri generali per le imprese a forte consumo di energia elettrica, nei limiti previsti dalla disciplina europea sugli aiuti di Stato per il clima, l'ambiente e l'energia, spettano in misura piena alle imprese che attuano le misure indicate nella diagnosi energetica o che coprono almeno il 50 per cento dei consumi con contratti di acquisto di energia da fonti rinnovabili; per le altre imprese sono ridotte nella misura necessaria a rispettare le condizioni previste dalla disciplina europea. 2. Le minori agevolazioni riducono la componente tariffaria a carico dei clienti domestici e delle piccole imprese in bassa tensione. 3. La disposizione si applica dal secondo anno successivo all'entrata in vigore della presente legge. Le modifiche sono notificate alla Commissione europea ai sensi dell'articolo 108, paragrafo 3, del Trattato sul funzionamento dell'Unione europea e si applicano dalla data dell'autorizzazione.
>
> **Art. 6 (Reti e comunità energetiche).** 1. Il Ministro dell'ambiente e della sicurezza energetica, con l'atto di indirizzo di cui all'articolo 2, comma 21, della legge 14 novembre 1995, n. 481, indica all'ARERA, per il periodo regolatorio successivo al 2027, l'obiettivo di ridurre i divari regionali nella continuità del servizio elettrico, proponendo come riferimento una durata delle interruzioni non superiore a 1,2 volte la media nazionale entro il 2030 [PIENA: e il rafforzamento degli indennizzi automatici per le interruzioni prolungate]; l'ARERA ne tiene conto nell'esercizio delle proprie competenze. 2. Le comunità energetiche rinnovabili che ricevono contributi pubblici offrono almeno il 20 per cento dei posti ai titolari del buono energia e agli inquilini di edilizia residenziale pubblica, senza oneri di ingresso; i posti non richiesti entro sei mesi tornano liberi. Per l'energia condivisa con questi membri l'incentivo è maggiorato secondo le modalità stabilite con decreto del Ministro, previa autorizzazione della Commissione europea della modifica del regime di aiuti. 3. Il GSE pubblica ogni anno, per Comune, i membri delle comunità energetiche per categoria.
>
> **Art. 7 (Copertura finanziaria).** Agli oneri a carico del bilancio dello Stato, pari a [PIENA: 50 milioni per il 2027, 0,20 miliardi per il 2028, 0,30 miliardi per il 2029 e 0,35 miliardi annui dal 2030] si provvede mediante corrispondente riduzione dell'accantonamento del fondo speciale di parte corrente dello stato di previsione del Ministero dell'economia e delle finanze, alimentato in legge di bilancio con misure indicate e quantificate diverse da quelle destinate al sostegno all'affitto. Gli oneri dell'articolo 6 sono a carico delle componenti tariffarie.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato e schema di decreto di recepimento della direttiva sugli edifici; proposta di modifica del Piano sociale per il clima; ricognizione degli alloggi popolari F e G | MASE, MIT, MEF, Regioni, Federcasa |
| 12 mesi | Sportelli attivi in ogni provincia; primi contratti di rendimento nelle case popolari; atto di indirizzo all'ARERA; nuove regole sugli energivori notificate | ENEA, enti gestori, ARERA, GSE |
| Fine legislatura | Valutazione: case riqualificate per reddito e regione, bollette degli inquilini, interruzioni per regione, membri delle comunità energetiche | ENEA, ISTAT, UPB, valutatore indipendente |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Case di famiglie con ISEE fino a 15.000 euro riqualificate | da rilevare (2026) | 80.000 | 200.000 |
| Alloggi popolari in classe F o G | circa 300.000 (stampa, da verificare) | 240.000 | 150.000 |
| Durata delle interruzioni elettriche al Sud | 60 minuti contro 37 al Centro-Nord (2024) | 50 minuti | 45 minuti |
| Membri delle comunità energetiche con il buono energia o in case popolari | da rilevare (2026) | 20.000 | 60.000 |

**Rischi e mitigazione.**
- **Grandi proprietari che vendono invece di ristrutturare:** l'obbligo riguarda solo i nuovi contratti, con un calendario noto da anni e le esenzioni per costi sproporzionati; i piccoli proprietari, che sono la maggior parte, non hanno obblighi.
- **Imprese energivore che spostano la produzione all'estero:** lo sconto resta nei limiti europei, e chi investe lo mantiene pieno; la riduzione riguarda solo chi non fa nemmeno le misure della propria diagnosi.
- **Lavori gratuiti fatti male o pagati troppo:** gara dello sportello pubblico, verifica a lavori finiti e pagamento legato al risultato.
- **Fondo sociale per il clima in ritardo:** se il prezzo europeo della CO₂ sul riscaldamento slitta, slitta anche la quota UE; il cofinanziamento nazionale parte comunque, con meno case l'anno.
*Controllo giuridico del 1° dicembre 2026: compatibile con condizioni; servono l'intesa con le Regioni per le case popolari, l'approvazione europea della modifica del Piano sociale per il clima e la notifica delle nuove regole su energivori e comunità energetiche. Il divieto di affittare case G e F ha una sanzione senza nullità del contratto, esclude i rinnovi taciti e richiede un attestato valido; la ripartizione del costo della CO₂ è scritta in legge. Gli sconti agli energivori si riducono solo nella misura consentita dalle regole europee; all'ARERA, che è indipendente, si danno indirizzi e non obiettivi vincolanti; i posti nelle comunità energetiche sono offerti, non imposti. La copertura non usa SF28, già destinata all'affitto. Le correzioni sono recepite.*

---

## 03-P8 — Aria, rifiuti e terre pulite dove si vive: stufe sostituite, riciclo prima, depuratori finiti, bonifiche pagate da chi ha inquinato, salute prima negli impianti

*Aggiunta il 5 dicembre 2026 dopo la ricerca sull'equità dell'ambiente (`benchmark/ambiente_equita.md`, con `benchmark/ambiente_territori.md`, `ambiente_redditi.md`, `ambiente_gruppi.md`; dati `dati/serie/03e_*`, `03f_*`, `03g_*`). Scelte politiche di chi guida il progetto: per i rifiuti, prima il riciclo e pochi termovalorizzatori, solo per il residuo che non si ricicla e per chiudere le discariche; per i grandi impianti nei siti inquinati, una valutazione sanitaria indipendente e vincolante, con riduzione della produzione se il rischio supera la soglia e tutela dei lavoratori. Non rifà le reti idriche (03-P3), la prevenzione del rischio idrogeologico (03-P4) né l'energia nelle case (03-P6, 03-P7).*

**Problema in un dato.**
- **Aria.** Nel 2023 il PM2,5 ha causato in Italia 43.083 morti premature: 73 ogni 100.000 abitanti, contro 41 nella UE. L'Italia ha il 13% della popolazione europea e il 24% di queste morti. Nel 2024, 90 capoluoghi su 101, dove vivono 16,5 milioni di persone, superano almeno uno dei limiti europei che varranno dal 2030 (EEA, Eurostat, ISTAT). Il 57% del PM2,5 emesso direttamente viene dal riscaldamento domestico, soprattutto stufe e camini a legna (ISPRA).
- **Rifiuti.** Nel 2024 la raccolta differenziata è al 55,5% in Sicilia e al 78,9% in Emilia-Romagna. In 2.145 comuni, dove vivono 20,7 milioni di persone, è sotto il 65% fissato per legge dal 2012. Il servizio costa 238 euro per abitante in Sicilia e 157 in Lombardia (ISPRA). Per il quinto di famiglie che spende meno la tassa sui rifiuti pesa l'1,31% della spesa, per il quinto che spende di più lo 0,46% (ISTAT).
- **Multe europee.** A fine 2024 l'Italia aveva pagato 806 milioni di multe UE per discariche, rifiuti in Campania e depuratori; costano ancora circa 0,1 miliardi l'anno (MEF-RGS).
- **Siti inquinati.** Nei comuni dei siti inquinati di interesse nazionale studiati dall'Istituto superiore di sanità muoiono circa 1.668 persone in più dell'atteso ogni anno; nel primo anno di vita i bambini sono ricoverati l'8% in più. Le bonifiche sono concluse sul 17% dei suoli e sul 6% delle falde (ISS SENTIERI, ISPRA). La Corte europea dei diritti dell'uomo ha condannato l'Italia per la Terra dei fuochi.

**Soluzione.** Cinque interventi: aria pulita entro il 2030, rifiuti con il riciclo prima, depuratori finiti, bonifiche pagate da chi ha inquinato con la salute prima negli impianti, una mappa delle disuguaglianze ambientali.
1. **Aria pulita entro il 2030.**
   - La direttiva europea sull'aria si recepisce con tappe intermedie per ogni zona e un piano nazionale per la Pianura Padana, le valli e le grandi città del Sud.
   - Nelle zone dove l'aria è peggiore, chi ha una stufa o un camino vecchio riceve un contributo per sostituirlo con un apparecchio pulito o una pompa di calore; il contributo è più alto per chi ha un ISEE basso e non si somma al Conto termico o alle detrazioni per la stessa spesa.
   - Chi subisce un danno alla salute per il mancato rispetto dei limiti può chiedere il risarcimento, come prevede la direttiva, con regole chiare su chi risponde, su come si prova il danno e sui tempi.
2. **Rifiuti: riciclo prima.**
   - La tariffa puntuale (si paga per quanto rifiuto indifferenziato si produce) diventa obbligatoria entro il 2032, salvo dove misurare è tecnicamente impossibile, con tutele per pannolini, incontinenza e famiglie numerose pagate dalle altre utenze.
   - Un piano nazionale degli impianti per regione: prima riciclo e compostaggio. I termovalorizzatori sono pochi, per il solo residuo che non si ricicla, nel numero minimo che serve a chiudere le discariche.
   - I limiti del tributo regionale sui rifiuti in discarica raddoppiano dal 2028 e triplicano dal 2030, per rendere conveniente il riciclo; le Regioni fissano l'importo.
   - Il bonus sociale sui rifiuti scende senza scalini fino a 15.000 euro di ISEE, come il buono energia di 03-P6; la quota in bolletta che lo paga diventa una percentuale e non una cifra fissa uguale per tutti.
3. **Depuratori finiti.** Gli agglomerati ancora fuori norma completano la depurazione entro cinque anni. Le multe europee si addebitano agli enti responsabili del ritardo e non finiscono in tariffa.
4. **Bonifiche e salute prima negli impianti.**
   - Un fondo rotativo anticipa le bonifiche nei siti inquinati, cominciando dalle aree dove si abita, e si rivale su chi ha inquinato, come il «Superfund» degli Stati Uniti. Il proprietario che non ha colpa paga al massimo il valore del terreno dopo la bonifica.
   - Sorveglianza sanitaria stabile per chi vive nei siti inquinati.
   - Ogni autorizzazione di un grande impianto in un sito inquinato richiede una valutazione del danno sanitario fatta dall'Istituto superiore di sanità, con criteri scritti nella legge. Se il rischio supera la soglia, la produzione si riduce in modo proporzionato e temporaneo finché non rientra, anche negli stabilimenti di interesse strategico come l'ex Ilva di Taranto, con cassa integrazione e un piano di riconversione per i lavoratori.
5. **Una mappa delle disuguaglianze ambientali.** ISTAT, ISPRA e Istituto superiore di sanità pubblicano ogni anno, per comune e per sezione di censimento, aria, verde, rumore, siti inquinati e reddito; la mappa serve a ripartire i fondi.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Tutti e cinque gli interventi | 0,30 / 0,80 / 1,00 → 0,90 (2030) | 1 | RIALLOCAZIONE 0,50; TARIFFE 0,40; coesione 2021-2027 per gli impianti di riciclo e compostaggio nel 2027-2029 |
| ESSENZIALE | Contributo per le stufe solo nelle zone più inquinate e per ISEE fino a 25.000 euro; fondo per le bonifiche ridotto; il resto come la piena | 0,20 / 0,50 / 0,65 → 0,55 (2030) | 0,6 | RIALLOCAZIONE 0,25; TARIFFE 0,30 |
| **ZERO** | Solo regole: recepimento con tappe e diritto al risarcimento, tariffa puntuale obbligatoria, piano degli impianti, multe addebitate agli enti in ritardo, valutazione sanitaria vincolante, bonus rifiuti senza scalini, mappa | 0,04 / 0,04 / 0,04 → 0,04 | 0,35 | RIALLOCAZIONE 0,01; TARIFFE 0,03 |

**Costi stimati da GovernAI:**
- contributo per stufe e camini: 0,15-0,3 miliardi l'anno nella piena, circa 0,1 nella essenziale;
- impianti di riciclo e compostaggio al Sud: 0,3-0,5 miliardi una tantum nel 2027-2029 dai fondi di coesione; poi pagati dalla tariffa;
- depurazione: 0,4-0,6 miliardi l'anno, in gran parte dalla tariffa dell'acqua; le multe evitate valgono circa 0,1 miliardi l'anno;
- fondo per le bonifiche e sorveglianza sanitaria: 0,3-0,5 miliardi l'anno, in parte recuperati da chi ha inquinato;
- bonus rifiuti senza scalini: 0-0,07 miliardi in tariffa;
- mappa: meno di 0,01 miliardi.

**Articolato normativo essenziale** (disegno di legge collegato alla manovra e decreto legislativo di recepimento della direttiva (UE) 2024/2881)

> **Art. 1 (Finalità).** In attuazione degli articoli 9, 32, 41 e 117, secondo comma, lettera s), della Costituzione, la presente legge riduce l'esposizione delle persone all'inquinamento dell'aria, dei suoli e delle acque, a partire dai territori e dalle persone più esposti.
>
> **Art. 2 (Qualità dell'aria).** 1. Il Governo è delegato ad adottare, entro sei mesi, il decreto legislativo di recepimento della direttiva (UE) 2024/2881, che stabilisce per ciascuna zona tappe intermedie di riduzione delle concentrazioni fino ai valori limite del 2030 e disciplina, ai sensi dell'articolo 28 della direttiva, il diritto al risarcimento del danno alla salute derivante dalla violazione delle norme sulla qualità dell'aria, individuando le amministrazioni responsabili, i criteri di prova del nesso causale e il termine per agire. 2. Nelle zone che superano i valori limite, è riconosciuto un contributo per la sostituzione di stufe e camini con apparecchi a basse emissioni o pompe di calore, maggiorato per i nuclei con ISEE non superiore a 25.000 euro [ESSENZIALE: e limitato alle zone con i superamenti più gravi], nel limite delle risorse stanziate e senza cumulo, per la stessa spesa, con gli incentivi del Conto termico e con le detrazioni fiscali.
>
> **Art. 3 (Rifiuti).** 1. I comuni applicano la tariffa puntuale di cui all'articolo 1, commi 667 e 668, della legge 27 dicembre 2013, n. 147, entro il 31 dicembre 2032, salvo deliberazione motivata sull'impossibilità tecnica della misurazione, comunicata all'ARERA, con riduzioni per i rifiuti sanitari, per i prodotti per l'infanzia e per le famiglie numerose, il cui costo è ripartito sulle altre utenze. 2. Il Ministero dell'ambiente adotta, d'intesa con le Regioni, il programma nazionale degli impianti per regione, che privilegia il riciclo e il compostaggio e prevede il recupero di energia per i soli rifiuti residui non riciclabili, nel fabbisogno minimo necessario a ridurre lo smaltimento in discarica entro gli obiettivi europei. 3. All'articolo 3, comma 29, della legge 28 dicembre 1995, n. 549, gli importi minimo e massimo del tributo speciale per il deposito in discarica dei rifiuti urbani sono raddoppiati dal 1° gennaio 2028 e triplicati dal 1° gennaio 2030 rispetto a quelli vigenti; le Regioni ne determinano l'importo con legge entro i nuovi limiti. 4. Il bonus sociale per il servizio rifiuti decresce in modo lineare fino ad annullarsi a 15.000 euro di ISEE; la componente tariffaria che lo finanzia è commisurata all'importo della tariffa.
>
> **Art. 4 (Depurazione).** Gli agglomerati non conformi alla disciplina europea sul trattamento delle acque reflue completano gli interventi entro cinque anni. Gli oneri delle sanzioni pecuniarie irrogate dalla Corte di giustizia dell'Unione europea sono addebitati alle amministrazioni responsabili ai sensi dell'articolo 43 della legge 24 dicembre 2012, n. 234.
>
> **Art. 5 (Bonifiche e salute).** 1. È istituito un fondo rotativo per anticipare gli interventi di bonifica nei siti di interesse nazionale, con priorità alle aree residenziali e scolastiche; lo Stato esercita l'azione di rivalsa nei confronti dei responsabili e, ai sensi dell'articolo 253 del decreto legislativo 3 aprile 2006, n. 152, nei confronti del proprietario non responsabile nei soli limiti del valore di mercato del sito dopo la bonifica. 2. L'Istituto superiore di sanità assicura la sorveglianza epidemiologica permanente delle popolazioni residenti nei siti. 3. Il rilascio e il riesame delle autorizzazioni degli impianti soggetti ad autorizzazione integrata ambientale situati nei siti di interesse nazionale sono subordinati a una valutazione del danno sanitario indipendente; la valutazione è svolta dall'Istituto superiore di sanità secondo le linee guida dell'Istituto, considerando il rischio cancerogeno aggiuntivo e il rischio per le patologie non cancerogene; se il rischio stimato supera la soglia stabilita con decreto del Ministro della salute, di concerto con il Ministro dell'ambiente, sulla base di questi criteri, l'autorità competente, sentito il gestore, prescrive una riduzione della produzione proporzionata e temporanea fino al rientro, con accesso dei lavoratori agli ammortizzatori sociali e un piano di riconversione. La disposizione si applica anche agli stabilimenti di interesse strategico nazionale, in deroga alle disposizioni speciali che li riguardano.
>
> **Art. 6 (Mappa delle disuguaglianze ambientali).** L'ISTAT, l'ISPRA e l'Istituto superiore di sanità pubblicano ogni anno, per comune e per sezione di censimento, gli indicatori di esposizione ambientale e di reddito, utilizzati per la ripartizione dei fondi statali per l'ambiente.
>
> **Art. 7 (Copertura finanziaria).** Agli oneri a carico del bilancio dello Stato, pari a [PIENA: 0,50 miliardi annui a regime] si provvede mediante riduzione delle autorizzazioni di spesa indicate nell'allegato; agli interventi sugli impianti di riciclo e di compostaggio nel triennio 2027-2029 si provvede con le risorse dei programmi della politica di coesione 2021-2027, previa modifica dei programmi. Gli oneri dell'articolo 3, comma 4, e gli investimenti dell'articolo 4 sono a carico delle tariffe dei servizi; gli oneri delle sanzioni di cui all'articolo 4 restano a carico delle amministrazioni responsabili e non sono posti in tariffa.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Decreto di recepimento della direttiva aria; bando per stufe e camini nelle zone critiche; ricognizione dei depuratori fuori norma e degli impianti mancanti | MASE, Regioni, ISPRA |
| 12 mesi | Programma nazionale degli impianti; fondo per le bonifiche operativo; prime valutazioni del danno sanitario nei siti; prima mappa delle disuguaglianze | MASE, Ministero della salute, ISS, ISTAT |
| Fine legislatura | Valutazione: superamenti dei limiti, differenziata per regione, discarica, bonifiche concluse, salute nei siti | ISPRA, ISS, valutatore indipendente |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Morti premature da PM2,5 ogni 100.000 abitanti | 73 (2023) | 60 | 50 |
| Comuni con raccolta differenziata sotto il 65% | 2.145 (2024) | 1.400 | 700 |
| Agglomerati non conformi sulla depurazione | circa 560 (stampa, da verificare) | 300 | 100 |
| Suoli dei siti inquinati con bonifica conclusa | 17% (2025) | 25% | 35% |

**Rischi e mitigazione.**
- **Termovalorizzatori contestati:** sono pochi, solo per il residuo non riciclabile, decisi con un piano pubblico per regione e con la valutazione sanitaria.
- **Tariffa puntuale e abbandono dei rifiuti:** controlli e sanzioni, e tutele per chi produce più rifiuti per motivi di salute o di famiglia.
- **Impianti strategici e lavoro:** la produzione si riduce solo sopra la soglia di rischio, con cassa integrazione e riconversione già pronte.
- **Chi ha inquinato non paga:** il fondo anticipa le bonifiche e lo Stato si rivale; i cittadini non aspettano la fine delle cause.
*Controllo giuridico del 5 dicembre 2026: compatibile con condizioni; servono la delega per recepire la direttiva sull'aria entro i termini e l'intesa con le Regioni sul programma degli impianti. Il tributo sulla discarica è regionale: lo Stato ne alza i limiti per legge e le Regioni fissano l'importo. I fondi di coesione pagano solo impianti di riciclo e compostaggio. Le multe europee restano a carico degli enti responsabili e non vanno in tariffa. Il proprietario senza colpa paga la bonifica solo fino al valore del sito. La valutazione sanitaria ha criteri scritti nella legge, una riduzione proporzionata e temporanea e vale anche per gli stabilimenti strategici, come la Corte costituzionale ha chiesto nei casi Ilva. Le correzioni sono recepite.*

---

## 03-P9 — Proteggere chi è più esposto: caldo al lavoro, bambini, stanze fresche, verde e ombra pagati dai lussi che inquinano

*Aggiunta il 5 dicembre 2026 dopo la ricerca sull'equità dell'ambiente (`benchmark/ambiente_equita.md`, con `benchmark/ambiente_gruppi.md`, `ambiente_redditi.md`, `ambiente_territori.md`; dati `dati/serie/03e_*`, `03f_*`, `03g_*`). Scelte politiche di chi guida il progetto: una cassa integrazione per il caldo permanente, pagata dallo Stato senza consumare quella ordinaria delle imprese; un contributo sui voli privati e un'ecotassa più forte sulle auto molto inquinanti e pesanti, con il gettito per verde e ombra nei quartieri poveri. Non rifà il piano caldo per gli anziani soli (03-P6) né le strade scolastiche (04-P13).*

**Problema in un dato.**
- **Caldo al lavoro.** Il caldo causa circa 4.272 infortuni e 15 morti sul lavoro ogni anno. Quando fa molto caldo il rischio di morire sul lavoro è 5,9 volte più alto in agricoltura e 2,2 volte per i lavoratori stranieri. Le regole cambiano da regione a regione e la cassa integrazione per il caldo è temporanea: vale da luglio a dicembre e si rinnova ogni anno, con 15 milioni nel 2026 (INAIL, studi italiani, decreto-legge 107/2026 da verificare sul testo).
- **Bambini.** Davanti a circa 2.000 scuole il biossido di azoto medio era 44,4 µg/m³ a Milano e 38,7 a Roma, il doppio del limite europeo di 20 che varrà dal 2030 (studi su Milano e Roma). Tra gli over 65 ha l'asma il 7,3% del quinto più povero e il 4,3% del più ricco (ISTAT).
- **Verde.** In 28 capoluoghi su 110, di cui 20 nel Mezzogiorno, il verde fruibile è sotto 9 m² per abitante (ISTAT).
- **Pesticidi.** Le vendite sono calate del 43% dal 2011, ma nel 2017-2018 c'erano pesticidi nel 77% dei punti di controllo di fiumi e laghi. In Italia il Parkinson da pesticidi non è nelle tabelle delle malattie professionali; in Francia sì (ISPRA, da verificare sulle tabelle INAIL).
- **Chi inquina di più.** Il 10% più ricco emette circa 4,6 volte quanto la metà più povera. Un volo in jet privato emette in media 4,8 tonnellate di CO₂, quanto un anno di una persona della metà più povera; nel 2022 i voli privati partiti dall'Italia sono stati 55.624 (World Inequality Lab, Transport & Environment: stime da usare con cautela).
- **Partecipazione.** Nel 2022 ha fatto attività civiche il 2,2% degli italiani, contro il 7,2% nella UE. Il codice appalti del 2023 ha soppresso la Commissione per il dibattito pubblico (Eurostat).

**Soluzione.** Cinque interventi: una regola nazionale e una cassa permanente per il caldo al lavoro, aria pulita nelle scuole, stanze fresche dove si cura e si abita con poco, verde e ombra nei quartieri poveri pagati dai lussi che inquinano, tutela da pesticidi e voce nelle decisioni.
1. **Caldo al lavoro.**
   - Una regola nazionale, decisa d'intesa con le Regioni, che possono fare di più: sopra una soglia di stress da calore, nelle ore più calde il lavoro all'aperto pesante si ferma o si sposta, in edilizia, agricoltura, logistica e consegne.
   - Una cassa integrazione per il caldo permanente, a carico dell'INPS e del bilancio dello Stato, che non consuma le settimane della cassa ordinaria delle imprese; vale anche per gli operai agricoli e per chi è coperto dai fondi di solidarietà.
2. **Aria pulita nelle scuole.** Una mappa delle scuole più esposte al traffico; ventilazione con filtri dove l'aria è peggiore; cortili scolastici verdi, senza asfalto, aperti al quartiere d'estate.
3. **Stanze fresche.** In ospedali, residenze per anziani e case popolari almeno una stanza fresca per reparto o caseggiato, con priorità alle zone più calde e con standard concordati con le Regioni.
4. **Verde e ombra pagati dai lussi che inquinano.**
   - Un contributo per ogni passeggero dei voli privati e degli aerotaxi in partenza dall'Italia: circa 400 euro sotto i 2.000 km, 1.000 euro fino a 5.500 km, 2.000 euro oltre, come in Francia e nei Paesi Bassi. Sono esenti i voli sanitari, di Stato, di protezione civile e di continuità con le isole minori. Lo paga chi opera il volo e non si somma al contributo sui biglietti dei voli di linea.
   - L'ecotassa sulle auto nuove parte da 140 grammi di CO₂ per km e cresce in modo continuo fino a 20.000 euro per le auto più inquinanti; per le auto a combustione o ibride c'è un malus di 10 euro per ogni chilo oltre i 1.800 kg, senza salti; per le auto usate importate il malus si riduce con l'età. Sono esenti le auto per persone con disabilità e i veicoli da lavoro.
   - Il gettito aiuta a pagare, e nel bilancio se ne conta solo una parte per prudenza, verde e ombra nei quartieri con reddito basso, poco verde e molto caldo, verso almeno 9 m² di verde per abitante in ogni capoluogo, e a un'auto pulita a noleggio sociale per chi vive fuori città.
5. **Pesticidi e voce nelle decisioni.**
   - Il Parkinson e le altre malattie legate ai pesticidi entrano nelle tabelle delle malattie professionali; un fondo INAIL per le vittime è finanziato da un contributo dell'1% sul prezzo di vendita, pagato da chi mette in commercio i prodotti.
   - Torna una Commissione indipendente per il dibattito pubblico sulle grandi opere e i grandi impianti.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Tutti e cinque gli interventi | 0,05 / 0,35 / 0,45 → 0,45 (2029) | 1 | RIALLOCAZIONE 0,35; SAD 0,10 (SAD23 e SAD24) |
| ESSENZIALE | Caldo al lavoro come la piena; scuole solo nelle 20 città più esposte; stanze fresche solo in ospedali e residenze per anziani; verde solo nei 28 capoluoghi sotto soglia; pesticidi e dibattito pubblico come la piena | 0,03 / 0,20 / 0,25 → 0,25 (2029) | 0,6 | RIALLOCAZIONE 0,20; SAD 0,05 (SAD23 e SAD24) |
| **ZERO** | Solo regole: regola nazionale sul caldo, pesticidi nelle tabelle delle malattie professionali con fondo pagato dalle vendite, mappa delle scuole esposte, Commissione per il dibattito pubblico | 0,01 / 0,01 / 0,01 → 0,01 | 0,3 | RIALLOCAZIONE 0,01 |

**Costi stimati da GovernAI:**
- cassa integrazione permanente per il caldo: 0,03-0,10 miliardi l'anno (fino a 0,6 se la usassero tutti gli esposti, cosa improbabile);
- scuole: 0,05-0,10 miliardi;
- stanze fresche: 0,10-0,20 miliardi;
- verde e ombra: 0,10-0,20 miliardi, pagati in parte dal contributo sui voli privati (0,02-0,07) e dall'ecotassa più forte (0,08-0,20), di cui nel bilancio si contano solo 0,10 per prudenza;
- fondo per le vittime dei pesticidi: 0,01-0,03 miliardi, pagati dal contributo sulle vendite;
- dibattito pubblico: meno di 0,01 miliardi.

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 9, 32, 35 e 41 della Costituzione, la presente legge protegge dagli effetti del caldo e dell'inquinamento le persone più esposte per lavoro, età e condizioni economiche.
>
> **Art. 2 (Caldo e lavoro).** 1. Con decreto del Ministro del lavoro e delle politiche sociali, di concerto con il Ministro della salute, sentite le parti sociali e previa intesa in Conferenza Stato-Regioni, è stabilita, ai fini della valutazione dei rischi di cui al decreto legislativo 9 aprile 2008, n. 81, e salve le misure regionali più protettive, una soglia nazionale di stress da calore oltre la quale, nelle ore più calde, le attività all'aperto fisicamente gravose nei settori dell'edilizia, dell'agricoltura, della logistica e delle consegne sono sospese o riorganizzate. 2. Per le sospensioni dovute a temperature eccessive è riconosciuto in via permanente un trattamento di integrazione salariale, anche per gli operai agricoli e per i lavoratori dei settori coperti dai fondi di solidarietà, a carico del bilancio dello Stato, non computato nei limiti di durata dei trattamenti ordinari. L'onere è valutato e soggetto al monitoraggio di cui all'articolo 17, commi 12 e seguenti, della legge 31 dicembre 2009, n. 196.
>
> **Art. 3 (Scuole e strutture fresche).** 1. Le Regioni individuano le scuole esposte a concentrazioni elevate di inquinanti; per esse sono finanziati sistemi di ventilazione con filtrazione e la trasformazione dei cortili in aree verdi. 2. [PIENA: Negli ospedali, nelle residenze per anziani e negli alloggi di edilizia residenziale pubblica; ESSENZIALE: Negli ospedali e nelle residenze per anziani] è assicurata almeno una stanza climatizzata per reparto o per edificio, con priorità alle zone più calde, secondo standard e riparto delle risorse definiti con intesa in Conferenza unificata.
>
> **Art. 4 (Verde e ombra).** Il piano nazionale di ripristino di cui al regolamento (UE) 2024/1991 dà priorità alle aree urbane con reddito basso, poca copertura arborea e temperature elevate, con l'obiettivo di almeno nove metri quadrati di verde fruibile per abitante in ogni capoluogo entro il 2035.
>
> **Art. 5 (Contributi sui consumi più inquinanti).** 1. All'articolo 16 del decreto-legge 6 dicembre 2011, n. 201, l'imposta sui voli di aerotaxi è sostituita da un contributo per passeggero sui voli di aviazione generale e d'affari in partenza dal territorio nazionale, pari a 400, 1.000 o 2.000 euro secondo la distanza; sono esenti i voli sanitari, di Stato, di protezione civile e di continuità territoriale. 2. All'articolo 1, comma 1042, della legge 30 dicembre 2018, n. 145, l'imposta sull'acquisto dei veicoli più inquinanti si applica da 140 grammi di CO₂ per chilometro, con importi crescenti in modo continuo fino a 20.000 euro e una maggiorazione per i veicoli a combustione o ibridi, pari a 10 euro per ogni chilogrammo di massa oltre 1.800 kg; per i veicoli usati immatricolati per la prima volta in Italia gli importi sono ridotti in proporzione all'età del veicolo; sono esenti i veicoli destinati a persone con disabilità e i veicoli strumentali. 3. Il contributo di cui al comma 1 è versato dall'esercente il volo all'Agenzia delle dogane e dei monopoli, con le modalità e i controlli stabiliti con provvedimento del direttore dell'Agenzia, e non si cumula con il contributo sui biglietti dei voli di linea. Il gettito dei commi 1 e 2 concorre alla copertura degli oneri della presente legge ai sensi dell'articolo 7.
>
> **Art. 6 (Pesticidi e partecipazione).** 1. Le tabelle delle malattie professionali sono aggiornate con le patologie per cui è dimostrato il nesso con l'esposizione ai prodotti fitosanitari; è istituito presso l'INAIL un fondo per le vittime, finanziato da un contributo pari all'1 per cento del prezzo di vendita dei prodotti fitosanitari al netto dell'imposta sul valore aggiunto, dovuto dai titolari dell'autorizzazione all'immissione in commercio e dagli importatori, versato annualmente secondo le modalità stabilite con decreto del Ministro dell'economia e delle finanze, in coordinamento con il contributo di cui all'articolo 59 della legge 23 dicembre 1999, n. 488. 2. È ricostituita, presso la Presidenza del Consiglio, una Commissione indipendente per il dibattito pubblico sulle grandi opere e sui grandi impianti.
>
> **Art. 7 (Copertura finanziaria).** Agli oneri, pari a [PIENA: 0,05 miliardi per il 2027, 0,35 miliardi per il 2028 e 0,45 miliardi annui dal 2029] si provvede per 0,10 miliardi annui con il gettito dell'articolo 5 e per la quota restante mediante riduzione delle autorizzazioni di spesa indicate, per capitolo e per anno, nell'allegato. Il Ministero dell'economia e delle finanze monitora il gettito dell'articolo 5 e, se inferiore alle previsioni, si applica l'articolo 17, comma 12, della legge 31 dicembre 2009, n. 196.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; decreto sulla soglia di caldo con le parti sociali; mappa delle scuole esposte; aggiornamento delle tabelle INAIL avviato | Ministero del lavoro, MASE, Ministero della salute, INAIL |
| 12 mesi | Cassa integrazione per il caldo permanente; nuovi contributi su voli privati e auto inquinanti; primo bando per verde e ombra; Commissione per il dibattito pubblico | INPS, Agenzia delle entrate, Regioni, comuni |
| Fine legislatura | Valutazione: infortuni da calore, aria nelle scuole, verde per abitante nei quartieri poveri, malattie da pesticidi riconosciute | INAIL, ISTAT, ISPRA, valutatore indipendente |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Infortuni sul lavoro dovuti al caldo | circa 4.272 l'anno (stima) | 3.200 | 2.500 |
| Capoluoghi con meno di 9 m² di verde fruibile per abitante | 28 su 110 (ISTAT) | 20 | 12 |
| Scuole esposte con ventilazione filtrata | da rilevare (2026) | 50% | 100% |
| Ospedali e residenze per anziani con stanze fresche | da rilevare (2026) | 70% | 100% |

**Rischi e mitigazione.**
- **Voli privati spostati all'estero:** il contributo si paga alla partenza dall'Italia e i gestori degli aeroporti comunicano i dati; parte del traffico può spostarsi a Lugano o Nizza, e il gettito è stimato con prudenza.
- **Ecotassa e famiglie numerose:** il malus colpisce solo le auto nuove più inquinanti e pesanti; si possono esentare le famiglie con molti figli fino a un tetto.
- **Cassa per il caldo usata male:** vale solo sopra la soglia nazionale e nelle ore più calde, con controlli dell'Ispettorato.
- **Fondo per i pesticidi e agricoltura:** il contributo è piccolo e proporzionato alle vendite; il riconoscimento della malattia segue le prove scientifiche.
*Controllo giuridico del 5 dicembre 2026: compatibile con condizioni; la soglia sul caldo e le stanze fresche si decidono d'intesa con le Regioni, che possono fare di più. La cassa per il caldo vale anche per i fondi di solidarietà ed è un costo permanente stimato e monitorato. Il contributo sui pesticidi ha misura, chi paga e riscossione scritti nella legge. Il malus sul peso cresce senza salti e si riduce per le auto usate importate, come chiede il diritto europeo; il contributo sui voli privati lo paga chi opera il volo e non si somma a SAD11. Il gettito di SAD23 e SAD24 è incerto, quindi nel bilancio se ne contano solo 0,10 miliardi, con una clausola di salvaguardia. Le correzioni sono recepite.*

---

## 03-P10 — Terra giusta: aiuti europei a chi lavora davvero, lavoro pulito, un prezzo che copre i costi, terra ai giovani, assicurazioni anche al Sud

*Aggiunta il 5 dicembre 2026 dopo la ricerca sull'equità in agricoltura (`benchmark/agricoltura_equita.md`, con `benchmark/agricoltura_territori.md`, `agricoltura_redditi.md`, `agricoltura_gruppi.md`; dati `dati/serie/03h_*`, `03i_*`, `03j_*`). Scelte politiche di chi guida il progetto:*
- *nel piano nazionale della PAC, pagamento redistributivo più alto e tetto a 100.000 euro per azienda, da cui si sottrae il costo del lavoro regolare;*
- *congruità della manodopera per tutte le aziende e aiuti solo a chi è in regola;*
- *sconti fiscali agricoli mirati ai piccoli, con la nuova copertura SF30.*

*Completa 03-P5 «Contratto agro-climatico» (pagamenti per risultati ambientali) e 02-C13 (intermediari del lavoro stagionale); non rifà il caldo e i pesticidi di 03-P9.*

**Problema in un dato.**
- **Aiuti europei concentrati.** Nel 2023 i pagamenti diretti della PAC sono stati 3,55 miliardi a circa 725.000 beneficiari. Il 10% che riceve di più prende il 62%, contro il 33% in Francia. Il 62% dei beneficiari riceve meno di 2.000 euro e prende insieme il 10,7% (Commissione europea).
- **Il Sud lavora di più e riceve meno.** Il Mezzogiorno ha il 51% del lavoro agricolo e il 41% dei sussidi: 4.683 euro per lavoratore contro 7.005 al Centro-Nord. Il reddito per lavoratore a tempo pieno è di 14.452 euro in Calabria e 53.089 in Veneto (Eurostat, 2022-2024).
- **Lavoro.**
  - Gli operai agricoli sono 1,02 milioni, il 42% stranieri.
  - In media hanno 22 settimane pagate l'anno, contro 42 degli altri dipendenti privati, per circa 9.800 euro l'anno.
  - Il lavoro irregolare è al 20,8%, il doppio della media.
  - Le ispezioni trovano irregolarità nel 74% dei casi.
  - Le regole che tolgono gli aiuti PAC a chi sfrutta il lavoro hanno sanzionato 26 aziende nel 2023 (INPS, ISTAT, INL, AGEA).
- **Prezzo.** Su 100 euro spesi in cibo trasformato all'agricoltore restano 1,5 euro di margine netto, al commercio e ai trasporti 13,1. La legge sulle pratiche sleali ha portato a una sola contestazione per prezzi sotto i costi nel 2024 (ISMEA, ICQRF).
- **Giovani e rischi.**
  - Ogni capo azienda sotto i 40 anni ha accanto 5,7 capi azienda over 65, contro 2,8 nella UE (Eurostat).
  - Al Sud è assicurato circa il 6% della produzione agricola, al Nord circa il 41% (ISMEA).
- **Sconti fiscali.** Le agevolazioni fiscali agricole valgono 2,35 miliardi l'anno; nessuno pubblica come si dividono tra aziende piccole e grandi (MEF).

**Soluzione.** Cinque interventi: aiuti europei a chi lavora davvero, aiuti pubblici solo a chi rispetta il lavoro, un prezzo che copre i costi, terra ai giovani, assicurazioni e montagna.
1. **Aiuti europei a chi lavora davvero.**
   - Nel piano nazionale della PAC il pagamento redistributivo sui primi ettari sale dal 10% al 15-20%.
   - I pagamenti diretti hanno un tetto di 100.000 euro per azienda, con una riduzione progressiva sopra 60.000 euro, come permettono le regole europee. Dal calcolo si sottrae il costo del lavoro regolare, così chi dà lavoro pulito non perde.
   - Le piccolissime aziende ricevono un pagamento forfettario semplice.
   - Le risorse liberate restano all'agricoltura. Le modifiche si fanno d'intesa con le Regioni e con l'approvazione della Commissione europea; per il periodo dopo il 2027 sono la linea dell'Italia nel negoziato.
2. **Aiuti solo a chi rispetta il lavoro.**
   - Ogni azienda deve dichiarare una quantità minima di lavoro per ettaro e per coltura, come già avviene in edilizia.
   - Chi non la raggiunge riceve un controllo prioritario dell'Ispettorato, ma non perde nulla se dimostra di usare in regola macchine o contoterzisti. Aiuti nazionali e punteggi dello sviluppo rurale vanno solo a chi non ha violazioni gravi accertate in via definitiva.
   - I dati dell'Ispettorato arrivano ad AGEA entro 30 giorni per sospendere i fondi europei a chi sfrutta il lavoro.
   - Le aziende in regola entrano da sole nella Rete del lavoro agricolo di qualità.
   - Si adotta il nuovo Piano triennale contro lo sfruttamento 2027-2029.
3. **Un prezzo che copre i costi.**
   - Nei contratti scritti di cessione dei prodotti agricoli i costi medi di produzione pubblicati da ISMEA diventano un riferimento non vincolante per valutare le pratiche sleali, come in Spagna. Non sono un prezzo minimo.
   - Un registro digitale dei contratti, segnalazioni anonime e 80 ispettori in più nell'Ispettorato antifrodi.
   - Un osservatorio pubblico dei margini lungo la filiera.
4. **Terra ai giovani.**
   - La banca delle terre che esiste già può comprare per prima, dopo gli agricoltori che hanno già questo diritto, i terreni non coltivati da oltre tre anni, e li affitta a lungo a chi ha meno di 41 anni.
   - Il proprietario che affitta un terreno per almeno dieci anni a un giovane non paga le tasse sul reddito del terreno, e il contratto paga un'imposta di registro fissa.
   - Garanzia ISMEA all'80% sui prestiti per l'avvio.
   - Un piccolo aumento di pensione per gli agricoltori anziani che cedono l'azienda a un giovane.
5. **Assicurazioni e montagna.**
   - Polizze collettive e polizze legate agli indici meteo, con un contributo pubblico più alto al Sud, fino al 70% del premio come permettono le regole europee, per portare la produzione assicurata nel Mezzogiorno dal 6% al 15%.
   - Un pagamento più forte per le aziende attive in montagna e nella collina interna.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Tutti e cinque gli interventi | 0,02 / 0,30 / 0,40 → 0,40 (2029) | 1 | SPESE_FISCALI 0,05 (SF30); RIALLOCAZIONE 0,35 |
| **ESSENZIALE** | Senza pagamento più forte per la montagna; contributo alle assicurazioni e misure per i giovani ridotte; il resto come la piena | 0,01 / 0,10 / 0,12 → 0,12 (2029) | 0,6 | SPESE_FISCALI 0,05 (SF30); RIALLOCAZIONE 0,07 |
| ZERO | Solo regole: redistribuzione e tetto nel piano della PAC, quantità minima di lavoro e aiuti solo a chi la rispetta, costi di produzione come riferimento nei contratti, registro dei contratti, Piano triennale | 0,01 / 0,01 / 0,01 → 0,01 | 0,4 | RIALLOCAZIONE 0,01 |

**Costi stimati da GovernAI:**
- PAC più giusta: nessun costo per il bilancio dello Stato; si spostano 0,2-0,4 miliardi l'anno di fondi europei dalle aziende più grandi ai piccoli e medi produttori;
- lavoro pulito: 0,005-0,015 miliardi l'anno;
- prezzo giusto: 0,02-0,04 miliardi l'anno;
- terra ai giovani: 0,05-0,10 miliardi l'anno;
- assicurazioni al Sud: 0,06-0,08 miliardi l'anno;
- pagamento per la montagna: 0,15-0,25 miliardi l'anno, come cofinanziamento nazionale dello sviluppo rurale.

La parte nazionale si paga in parte con la revisione dei rimborsi IVA troppo alti del regime agricolo (SF30) e per il resto con tagli di spesa. Gli sconti IRAP e IMU mirati ai piccoli restano a Regioni e Comuni.

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 3, 36, 41, 44 e 47 della Costituzione, la presente legge orienta il sostegno pubblico all'agricoltura verso le aziende che producono e danno lavoro regolare, i piccoli produttori, i giovani e i territori più deboli.
>
> **Art. 2 (Piano strategico della PAC).** Il Ministro dell'agricoltura, previa intesa in Conferenza Stato-Regioni, propone alla Commissione europea la modifica del piano strategico nazionale della politica agricola comune ai sensi dell'articolo 119 del regolamento (UE) 2021/2115 e sostiene, nella definizione delle regole e del piano per il periodo successivo al 2027, contenuti volti a: a) portare il sostegno redistributivo al reddito al [PIENA: 20; ESSENZIALE: 15] per cento dei pagamenti diretti; b) applicare, ai sensi dell'articolo 17 del regolamento (UE) 2021/2115, una riduzione progressiva dei pagamenti diretti oltre 60.000 euro e un tetto di 100.000 euro per beneficiario, dedotti i costi del lavoro regolarmente dichiarato; c) prevedere un regime semplificato per i piccoli agricoltori. Le risorse liberate restano destinate al settore agricolo.
>
> **Art. 3 (Lavoro regolare).** 1. Con decreto del Ministro del lavoro, di concerto con il Ministro dell'agricoltura e sentite le parti sociali, sono stabiliti gli indici minimi di manodopera per ettaro e per coltura. 2. Gli aiuti nazionali e i criteri di priorità dei programmi di sviluppo rurale sono riservati alle aziende che non hanno violazioni gravi accertate in via definitiva in materia di lavoro. Il mancato raggiungimento degli indici determina un controllo prioritario dell'Ispettorato e non esclude l'azienda che dimostri il ricorso a mezzi meccanici, a servizi di contoterzisti o ad altre forme regolari di lavoro. 3. L'Ispettorato nazionale del lavoro trasmette all'AGEA, entro trenta giorni dall'accertamento definitivo, le violazioni rilevanti ai fini della condizionalità sociale. 4. Le aziende in regola sono iscritte d'ufficio alla Rete del lavoro agricolo di qualità. 5. Il Piano triennale contro lo sfruttamento lavorativo in agricoltura 2027-2029 è adottato entro sei mesi.
>
> **Art. 4 (Filiera).** All'articolo 3 del decreto legislativo 8 novembre 2021, n. 198, è aggiunto il seguente comma: "Nella valutazione delle pratiche commerciali sleali relative ai contratti di cessione dei prodotti agricoli, i costi medi di produzione pubblicati periodicamente dall'ISMEA costituiscono parametro di riferimento non vincolante; essi non costituiscono prezzo minimo." È istituito il registro digitale dei contratti di cessione; l'Ispettorato centrale della tutela della qualità e della repressione frodi è autorizzato ad assumere ottanta ispettori e riceve segnalazioni anche in forma anonima.
>
> **Art. 5 (Giovani).** 1. All'articolo 16 della legge 28 luglio 2016, n. 154, è attribuito all'ISMEA, per la Banca delle terre agricole, il diritto di prelazione nella vendita dei terreni non coltivati da oltre tre anni, come accertati dalla Regione secondo criteri stabiliti con decreto, dopo i titolari della prelazione agraria di cui all'articolo 8 della legge 26 maggio 1965, n. 590, e all'articolo 7 della legge 14 agosto 1971, n. 817; i terreni acquisiti sono concessi in affitto di lunga durata a chi ha meno di quarantuno anni. 2. Per i terreni concessi in affitto, con contratto di durata almeno decennale, a imprenditori agricoli con meno di quarantuno anni, il reddito dominicale non concorre alla formazione del reddito del proprietario per la durata del contratto e l'imposta di registro sul contratto è dovuta in misura fissa; l'agevolazione è concessa ai sensi del regolamento (UE) n. 1408/2013 o del regolamento (UE) 2022/2472. 3. La garanzia ISMEA sui finanziamenti per l'avvio è elevata all'80 per cento. 4. [PIENA] Agli imprenditori agricoli che cedono l'azienda a un imprenditore con meno di quarantuno anni spetta una maggiorazione della pensione, nei limiti delle risorse stanziate.
>
> **Art. 6 (Assicurazioni e montagna).** 1. Il contributo pubblico alle polizze agricole agevolate è maggiorato nelle Regioni del Mezzogiorno e per le polizze collettive e parametriche, entro il 70 per cento del premio ammissibile previsto dalla disciplina europea. 2. [PIENA] Nei programmi di sviluppo rurale il pagamento per le zone di montagna e di collina interna è incrementato con un finanziamento nazionale integrativo inserito nel piano strategico ai sensi dell'articolo 146 del regolamento (UE) 2021/2115.
>
> **Art. 7 (Copertura finanziaria).** Agli oneri, pari a [PIENA: 0,02 miliardi per il 2027, 0,30 miliardi per il 2028 e 0,40 miliardi annui dal 2029] si provvede con le maggiori entrate erariali derivanti dalla revisione delle percentuali di compensazione del regime speciale dell'imposta sul valore aggiunto per i produttori agricoli di cui alla misura SF30, nella misura accertata dalla Ragioneria generale dello Stato, e per la quota restante mediante riduzione delle autorizzazioni di spesa indicate, per capitolo e per anno, nell'allegato.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; proposta di modifica del piano PAC; decreto sugli indici di manodopera con le parti sociali; convenzione INL-AGEA rafforzata | MASAF, Ministero del lavoro, AGEA, INL |
| 12 mesi | Primo anno di redistribuzione e tetto; registro dei contratti attivo; banca delle terre operativa; Piano triennale adottato | AGEA, ICQRF, ISMEA, Regioni |
| Fine legislatura | Valutazione: concentrazione degli aiuti, lavoro irregolare, prezzi pagati agli agricoltori, giovani insediati, produzione assicurata al Sud | CREA, ISTAT, valutatore indipendente |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Quota dei pagamenti diretti al 10% dei beneficiari più grandi | 62% (2023) | 52% | 45% |
| Lavoro irregolare in agricoltura | 20,8% (2023) | 17% | 13% |
| Capi azienda over 65 per ogni capo azienda sotto i 40 anni | 5,7 (2023) | 4,5 | 3,5 |
| Produzione agricola assicurata nel Mezzogiorno | circa 6% (2022) | 10% | 15% |

**Rischi e mitigazione.**
- **La PAC si decide anche a Bruxelles:** le modifiche vanno proposte e approvate nel piano nazionale; per il periodo dopo il 2027 entrano nel negoziato.
- **Grandi aziende che si dividono per evitare il tetto:** le norme europee vietano le divisioni create solo per avere più aiuti, e AGEA le controlla.
- **Indici di manodopera troppo rigidi:** si fissano per coltura e zona con le parti sociali e si aggiornano ogni anno.
- **Prezzo di riferimento e concorrenza:** i costi ISMEA servono a valutare le pratiche sleali, non sono un prezzo fisso.
*Controllo giuridico del 5 dicembre 2026: compatibile con condizioni; servono l'intesa con le Regioni e l'approvazione della Commissione per cambiare il piano della PAC, e la notifica degli aiuti. La riduzione dei pagamenti parte da 60.000 euro, come permette il regolamento europeo; dopo il 2027 il testo indica la linea dell'Italia nel negoziato. Chi non raggiunge gli indici di manodopera riceve un controllo, non un'esclusione automatica. I costi ISMEA sono un riferimento non vincolante, mai un prezzo minimo. La banca delle terre esiste già e la sua prelazione viene dopo quella degli agricoltori; l'imposta sugli affitti diventa un'esenzione del reddito del terreno. Della copertura SF30 conta solo la revisione dei rimborsi IVA, perché IRAP e IMU sono di Regioni e Comuni. Le correzioni sono recepite.*

---

## 03-P11 — Cibo buono per chi ha poco: una carta ogni mese con più frutta e verdura, mense con i piccoli produttori, fame misurata, eccedenze recuperate

*Aggiunta il 5 dicembre 2026 dopo la ricerca sull'equità in agricoltura e cibo (`benchmark/agricoltura_equita.md`, con `benchmark/agricoltura_redditi.md`, `agricoltura_gruppi.md`; dati `dati/serie/03i_*`, `03j_*`). Scelta politica di chi guida il progetto: la carta «Dedicata a te» diventa una ricarica mensile automatica, con un 30% in più per frutta, verdura e legumi, e le mense scolastiche si aprono ai piccoli produttori. Completa 09-C14 (aiuti proposti in automatico) e 05-C12 (scuola alla pari).*

**Problema in un dato.**
- **Chi non mangia abbastanza.** Il 9,3% degli italiani non può permettersi un pasto proteico ogni due giorni: il 18,4% dei poveri e il 27,9% delle famiglie povere con tre figli o più. Nel 2025 il 29,4% delle famiglie ha ridotto la spesa per il cibo (Eurostat, ISTAT).
- **Prezzi.** Dal 2021 al 2024 i prezzi del cibo sono saliti del 23,5%. Nel 2022 l'inflazione è stata del 12,1% per le famiglie che spendono meno e del 7,2% per quelle che spendono di più, perché il cibo pesa per un terzo della loro spesa (ISTAT).
- **La carta.** La carta «Dedicata a te» dà 500 euro una volta l'anno a 1,18 milioni di famiglie, per 591 milioni nel 2026. Nel 2025 sono rimasti inutilizzati 91 milioni. Le famiglie in povertà assoluta sono 2,1 milioni (INPS, ISTAT).
- **Obesità infantile.** È al 9,8% in media, al 18,6% in Campania e al 3,3% a Bolzano. Riguarda il 15,8% dei figli di chi ha al massimo la licenza media e il 5,9% dei figli di laureati (ISS, OKkio alla salute).
- **Misurare la fame.** L'Italia non ha una misura ufficiale annuale dell'insicurezza alimentare: la stima FAO (1,7%) è fragile.

**Soluzione.** Cinque interventi: una carta mensile automatica, più frutta e verdura per chi ha poco, mense scolastiche con i piccoli produttori e a tariffa sostenibile, la fame misurata ogni anno, le eccedenze recuperate.
1. **Una carta ogni mese.**
   - La carta «Dedicata a te» diventa una ricarica mensile automatica sulla stessa carta, senza domanda, per le famiglie con ISEE basso individuate dall'INPS.
   - Si estende a tutte le famiglie in povertà assoluta che non ricevono l'Assegno di inclusione, compresi gli stranieri regolari, e si usa in tutti i negozi che aderiscono alle stesse condizioni.
   - Le somme non spese restano sulla carta per un anno.
2. **Più frutta e verdura.** Per frutta, verdura fresca e legumi la carta vale il 30% in più, a partire dalle regioni con più obesità infantile (Campania, Molise, Calabria).
3. **Mense scolastiche con i piccoli produttori.**
   - Nelle gare delle mense almeno il 30% del cibo viene da piccoli produttori di qualsiasi Paese europeo, senza preferenze di territorio, con un prezzo che copre i costi.
   - Una tariffa massima per le famiglie con ISEE basso, decisa d'intesa con i Comuni, che vengono compensati; resta la mensa gratuita se passa 05-C12.
4. **La fame misurata.**
   - L'ISTAT inserisce ogni anno le domande sull'insicurezza alimentare nelle sue indagini.
   - Una sezione del sistema informativo dei servizi sociali raccoglie gli aiuti alimentari pubblici e del terzo settore, con i soli dati necessari, per evitare doppioni e buchi. Non è una condizione per ricevere aiuto dai volontari.
5. **Eccedenze recuperate.** Un fondo nazionale aiuta banchi alimentari e Comuni a raccogliere e distribuire le eccedenze di supermercati e mense, soprattutto il fresco.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Tutti e cinque gli interventi, carta estesa a tutte le famiglie in povertà assoluta senza Assegno di inclusione | 0,05 / 0,45 / 0,55 → 0,55 (2029) | 1 | RIALLOCAZIONE 0,55 |
| ESSENZIALE | Carta mensile con lo stesso numero di famiglie di oggi e il 30% in più su frutta e verdura; mense con i piccoli produttori solo come pilota; fame misurata; eccedenze | 0,02 / 0,12 / 0,15 → 0,15 (2029) | 0,5 | RIALLOCAZIONE 0,15 |
| **ZERO** | Solo regole: carta mensile automatica con la stessa spesa di oggi, somme non spese che restano sulla carta, fame misurata, registro unico degli aiuti alimentari | 0,005 / 0,005 / 0,005 → 0,005 | 0,3 | RIALLOCAZIONE 0,005 |

**Costi stimati da GovernAI:**
- carta mensile con la spesa di oggi (591 milioni, circa 42 euro al mese): nessun costo in più;
- estensione a tutte le famiglie in povertà assoluta senza Assegno di inclusione: circa 0,35-0,40 miliardi;
- 30% in più su frutta, verdura e legumi: 0,06-0,08 miliardi;
- mense con i piccoli produttori e tariffa massima: 0,03-0,08 miliardi;
- eccedenze: 0,03-0,05 miliardi;
- misura della fame e registro: circa 0,005 miliardi.

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 3, secondo comma, 31, 32 e 38 della Costituzione, la presente legge assicura alle famiglie con meno risorse l'accesso continuo a un'alimentazione adeguata e sana.
>
> **Art. 2 (Carta alimentare mensile).** 1. Il contributo erogato con la carta di cui all'articolo 1, comma 450, della legge 29 dicembre 2022, n. 197, è corrisposto con ricariche mensili automatiche ai nuclei individuati dall'INPS in base all'ISEE, senza domanda. Le somme non utilizzate restano disponibili per dodici mesi. 2. [PIENA] Il beneficio è esteso ai nuclei in condizione di povertà assoluta che non percepiscono l'assegno di inclusione, individuati sulla base dell'ISEE e della composizione del nucleo. 3. [PIENA, ESSENZIALE] Per l'acquisto di frutta, verdura fresca e legumi il valore della carta è maggiorato del 30 per cento, con priorità alle Regioni con la più alta prevalenza di obesità infantile rilevata dal sistema di sorveglianza dell'Istituto superiore di sanità. 4. La carta spetta ai nuclei residenti, compresi gli stranieri regolarmente soggiornanti, ed è spendibile in tutti gli esercizi che aderiscono alle stesse condizioni.
>
> **Art. 3 (Mense scolastiche).** Nei criteri ambientali minimi per la ristorazione scolastica di cui all'articolo 57 del decreto legislativo 31 marzo 2023, n. 36, è prevista come condizione di esecuzione che almeno il 30 per cento del valore delle forniture alimentari provenga da piccoli produttori agricoli stabiliti in qualunque Stato membro dell'Unione europea, con un prezzo non inferiore ai costi medi di produzione pubblicati dall'ISMEA [ESSENZIALE: in via sperimentale nelle Regioni che vi aderiscono]. I Comuni applicano una tariffa massima per i nuclei con ISEE basso, stabilita con decreto adottato previa intesa in Conferenza unificata, che individua le risorse per compensare i Comuni; resta ferma la gratuità prevista dalla proposta 05-C12, se adottata.
>
> **Art. 4 (Misura dell'insicurezza alimentare e registro).** L'ISTAT rileva ogni anno l'insicurezza alimentare secondo la scala FIES. Nel Sistema informativo unitario dei servizi sociali di cui all'articolo 24 del decreto legislativo 15 settembre 2017, n. 147, è istituita una sezione sugli aiuti alimentari erogati da amministrazioni pubbliche ed enti del terzo settore che ricevono contributi pubblici, contenente i soli dati necessari a evitare duplicazioni e a misurare la copertura. I dati, i tempi di conservazione e le misure di sicurezza sono stabiliti con decreto del Ministro del lavoro e delle politiche sociali, sentito il Garante per la protezione dei dati personali e previa valutazione d'impatto. L'iscrizione non è condizione per ricevere aiuti dagli enti del terzo settore.
>
> **Art. 5 (Eccedenze).** Il fondo per la distribuzione delle derrate alimentari alle persone indigenti è integrato per finanziare il recupero e la distribuzione delle eccedenze alimentari fresche, ai sensi della legge 19 agosto 2016, n. 166.
>
> **Art. 6 (Copertura finanziaria).** Agli oneri, pari a [PIENA: 0,05 miliardi per il 2027, 0,45 miliardi per il 2028 e 0,55 miliardi annui dal 2029] si provvede mediante riduzione delle autorizzazioni di spesa indicate, per capitolo e per anno, nell'allegato; negli anni 2027-2029 una quota degli interventi può essere finanziata con le risorse del Fondo sociale europeo Plus destinate alla deprivazione materiale, e le corrispondenti risorse nazionali non utilizzate concorrono al miglioramento dei saldi. L'onere dell'articolo 2 è valutato e soggetto al monitoraggio di cui all'articolo 17, commi 12 e seguenti, della legge 31 dicembre 2009, n. 196.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; ricariche mensili sulle carte esistenti; domande FIES inserite nell'indagine ISTAT | MASAF, Ministero del lavoro, INPS, ISTAT |
| 12 mesi | Carta estesa alle famiglie in povertà assoluta; bonus frutta e verdura nelle prime regioni; nuove regole per le gare delle mense | INPS, Comuni, Regioni |
| Fine legislatura | Valutazione: famiglie che non possono permettersi un pasto proteico, obesità infantile, somme non spese, acquisti di frutta e verdura | ISTAT, ISS, valutatore indipendente |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Persone povere che non possono permettersi un pasto proteico ogni due giorni | 18,4% (2024) | 14% | 10% |
| Obesità infantile in Campania | 18,6% (2023) | 16% | 13% |
| Somme della carta non spese | 91 milioni (2025) | 30 milioni | 10 milioni |
| Comuni con tariffa massima nelle mense per ISEE basso | da rilevare (2026) | 50% | 100% |

**Rischi e mitigazione.**
- **Carta usata per altro:** vale solo per alimenti, come oggi; il bonus vale solo per frutta, verdura e legumi.
- **Doppioni con l'Assegno di inclusione:** l'estensione riguarda solo chi non lo riceve; il registro unico evita doppioni.
- **Mense più care:** il prezzo minimo ai piccoli produttori si compensa con meno spreco e con la tariffa massima a carico dei Comuni nei limiti del fondo.
- **Paternalismo sul cibo:** la carta resta libera per tutti gli alimenti; il 30% in più premia la scelta sana senza vietare il resto.
*Controllo giuridico del 5 dicembre 2026: compatibile con condizioni. La carta vale anche per gli stranieri regolari e in tutti i negozi che aderiscono; la priorità alle regioni usa i dati di sorveglianza dell'Istituto superiore di sanità. Nelle mense la quota per i piccoli produttori è aperta a quelli di tutta l'Unione, senza preferenze di territorio; la tariffa massima si decide d'intesa con i Comuni, che vengono compensati. Il registro degli aiuti alimentari usa i soli dati necessari, con il parere del Garante. Il Fondo sociale europeo copre solo il 2027-2029; poi serve una copertura nazionale. Le correzioni sono recepite.*
