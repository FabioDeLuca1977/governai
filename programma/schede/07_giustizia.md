# Schede pronte — Area 07: Giustizia, Interno, Difesa

*Agente ministeriale GovernAI, 7 novembre 2026. Varianti in `programma/varianti/07_giustizia.csv`. Dati da `dati/serie/07_*.csv` e `dati/verifiche/07_giustizia.md`. Importi in mld €/anno; i costi sono stime GovernAI, non quantificazioni RGS.*

**Regole rispettate.** Nessuna variante usa DEFICIT, RISPARMI_ATTESI, IVA_EVASIONE, ETS o ALTRO. I risparmi attesi (minori presenze in carcere, minori indennizzi Pinto, minori costi di accoglienza) sono indicati ma **non contati**: si certificano ex post e riducono il prelievo. Coesione e AMIF finanziano solo costi una tantum 2027-29, mai personale stabile.

**Nuova copertura segnalata all'agente coperture.** Contributo unificato maggiorato per le parti che promuovono cause in serie (oltre 500 cause l'anno): 0,10-0,15 mld/anno, DRM. Nel CSV è imputata a RIALLOCAZIONE (bilancio Giustizia) in attesa di un fondo dedicato.

| Proposta | PIENA | ESSENZIALE | PILOTA / ZERO |
|---|---|---|---|
| 07-C1 Giustizia a regime | 0,55 (int. 1) | 0,32 (0,7) | PILOTA 0,10 (0,15) |
| 07-C2 Pena utile | 0,45 (1) | 0,25 (0,6) | PILOTA 0,06 (0,15) |
| 07-C3 Flussi migratori | 0,55 (1) | 0,25 (0,55) | PILOTA 0,04 (0,15) |
| 07-C4 Beni confiscati | 0,15 (1) | 0,07 (0,6) | PILOTA 0,02 (0,2) |
| 07-C5 Difesa | +32,0 al 2035 (1) | +9,1 al 2034 (0,35) | ZERO 0 (0,1) |
| 07-C6 Scudo cyber | 0,35 (1) | 0,18 (0,6) | PILOTA 0,03 (0,2) |
| **Totale senza Difesa** | **2,05** | **1,07** | **0,25** |

---

## 07-C1 — Giustizia a regime: Ufficio per il processo e triage digitale

**Problema in un dato.** Disposition time civile (tre gradi): **2.512 giorni nel 2019, 1.789 nel 2025 (−28,8%), 1.251 nel I semestre 2026 (−50,2%)**. Il target PNRR è raggiunto, ma con circa 10.000 unità di personale finanziate dal PNRR fino al 30/6/2026 (Ministero della Giustizia, *Continuous Monitoring PNRR 2025* e *Relazione PNRR* agosto 2026; `07_disposition_time_pnrr.csv`). Senza quel personale i tempi rischiano di risalire dal 2027.

**Soluzione.** Rendere permanente una quota dell'Ufficio per il processo con un concorso riservato e assegnarla dove ci sono più cause oltre i termini della legge Pinto per abitante: oggi sono 64,7 ogni 10.000 abitanti nel Mezzogiorno e 15,4 nel Centro-Nord, e 35 tribunali su 140 hanno cause civili che durano in media più di 3 anni (`benchmark/giustizia_territori.md`). Così il personale riduce i tempi e anche il divario tra territori. Introdurre nel Processo civile telematico un triage che classifica le cause e propone il calendario; la decisione resta sempre al giudice. Pubblicare ogni trimestre un cruscotto per tribunale.

| Variante | Contenuto | Costo a regime | Intensità | Copertura |
|---|---|---|---|---|
| PIENA | 7.000 UPP + 500 tecnici + triage + cruscotto | 0,55 (dal 2028) | 1 | RIALLOCAZIONE 0,25 (FUG, contributo unificato litiganti seriali); SPESE_FISCALI 0,30 |
| ESSENZIALE | 4.500 UPP nei tribunali con più arretrato Pinto per abitante + triage | 0,32 | 0,7 | RIALLOCAZIONE 0,15; SPESE_FISCALI 0,17 |
| PILOTA | 1.500 UPP in 20 tribunali, valutazione controfattuale | 0,10 | 0,15 | RIALLOCAZIONE 0,10 |

**Articolato normativo essenziale** (legge di bilancio 2027, sezione I)

> **Art. 1 (Finalità).** Al fine di consolidare la riduzione della durata dei procedimenti civili e penali conseguita con il PNRR e di assicurare il rispetto dell'articolo 111 della Costituzione, il presente articolo dispone la stabilizzazione dell'Ufficio per il processo e l'introduzione di strumenti digitali di organizzazione del lavoro giudiziario.
>
> **Art. 2 (Stabilizzazione).** 1. Il Ministero della giustizia è autorizzato a bandire, entro il 30 giugno 2027, procedure concorsuali riservate per l'assunzione a tempo indeterminato di [7.000 / 4.500 / 1.500] unità di personale addetto all'Ufficio per il processo e di [500 / 0 / 0] unità di personale tecnico, tra il personale assunto a tempo determinato con risorse PNRR, ai sensi dell'articolo 22 del decreto-legge 2 marzo 2024, n. 19. 2. Il personale è assegnato con decreto del Ministro, sentito il CSM, in proporzione ai procedimenti pendenti oltre i termini dell'articolo 2 della legge 89/2001 per abitante del circondario, corretti per i carichi di lavoro e i vuoti di organico, con priorità ai tribunali in cui la durata media della causa civile ordinaria supera tre anni; per corti d'appello, Corte di cassazione e uffici penali il criterio sono i pendenti oltre i termini della legge 89/2001 o dell'articolo 344-bis c.p.p. rispetto ai magistrati in servizio. Il bando indica le sedi e consente di sceglierle; restano fermi l'articolo 30, comma 2, del d.lgs. 165/2001 e le tutele della legge 104/1992. Dall'adozione del fabbisogno ponderato previsto dalla Carta dei tempi della giustizia (07-C9), il criterio è quel fabbisogno.
>
> **Art. 3 (Triage digitale).** 1. La DGSIA sviluppa nel Processo civile telematico un modulo di classificazione delle cause per materia e complessità, di proposta di calendario e di individuazione del contenzioso seriale. 2. Il modulo svolge funzioni esclusivamente organizzative; ogni atto incidente sul procedimento è adottato dal giudice, che può disattendere la proposta. Le parti possono contestare la classificazione. 3. Il sistema è iscritto in un registro pubblico degli algoritmi ed è soggetto a valutazione d'impatto ai sensi del regolamento (UE) 2024/1689 e a un audit indipendente biennale.
>
> **Art. 4 (Trasparenza e revisione).** 1. Il Ministero pubblica ogni trimestre, per ciascun ufficio, disposition time, pendenze ultratriennali e indennizzi ex legge 89/2001. 2. Il cruscotto è quello della Carta dei tempi della giustizia (07-C9); dopo ventiquattro mesi le nuove assegnazioni, le sostituzioni del personale cessato e la mobilità volontaria, anche incentivata, seguono i livelli verde, giallo e rosso della Carta; i trasferimenti senza consenso sono ammessi solo nei limiti dell'articolo 30, comma 2, del d.lgs. 165/2001, e restano ferme le tutele della legge 104/1992.
>
> **Art. 5 (Contributo unificato per il contenzioso seriale).** All'articolo 13 del DPR 115/2002 è aggiunto un comma: per le parti che hanno iscritto più di 500 cause nell'anno precedente, il contributo dovuto è maggiorato del 50%. Sono escluse le controversie di lavoro, previdenza, famiglia e consumo promosse da persone fisiche.
>
> **Art. 6 (Copertura finanziaria).** Agli oneri, pari a [450 / 270 / 80] milioni di euro per il 2027 e a [550 / 320 / 100] milioni annui dal 2028, si provvede: a) quanto a [120 / 90 / 0] milioni, con le maggiori entrate di cui all'articolo 5; b) quanto a [130 / 60 / 100] milioni, con la quota del Fondo unico giustizia spettante al Ministero della giustizia e la riduzione di autorizzazioni di spesa del Ministero; c) per la parte restante, con le maggiori entrate derivanti dal riordino delle spese fiscali disposto dalla presente legge.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Norma in legge di bilancio; proroga ponte dei contratti in scadenza; bando di concorso; specifiche del triage | Ministero della Giustizia (DOG, DGSIA), MEF, CSM (parere) |
| 12 mesi | Assunzioni concluse; triage attivo in 20 tribunali; primo cruscotto trimestrale; valutazione d'impatto AI Act | DGSIA, capi degli uffici, Garante privacy |
| Fine legislatura | Triage in tutti i tribunali; revisione a 24 mesi con riassegnazione del personale; audit indipendente | Ministero, CSM, Corte dei conti |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Disposition time civile, tre gradi (annuale) | 1.789 giorni, 2025 (Min. Giustizia) | ≤ 1.550 | ≤ 1.400 |
| Disposition time civile in tribunale | 435 giorni, 2025 (Min. Giustizia) | ≤ 390 | ≤ 360 |
| Disposition time penale, tre gradi | 958 giorni, 2025 (Min. Giustizia) | ≤ 880 | ≤ 830 |

**Rischi e mitigazione.** Erosione dei guadagni nel 2027 per ritardi nei concorsi: proroga ponte dei contratti finanziata nella stessa norma. Bias di automazione del triage: funzioni solo organizzative, audit, diritto di contestazione. Calo di produttività dopo il "rush" PNRR: cruscotto pubblico e riassegnazione a 24 mesi. Opposizione delle grandi imprese al contributo maggiorato: soglia alta ed esenzioni per le persone fisiche.

---

## 07-C2 — Pena utile: misure di comunità contro il sovraffollamento

**Problema in un dato.** Al 30/9/2026 erano presenti **66.063 persone detenute** per **51.295 posti regolamentari** in 189 istituti: affollamento del **128,8%**; 20.856 persone detenute hanno cittadinanza straniera (DAP; `07_detenuti_dap.csv`). Sui posti effettivamente disponibili Antigone stima il 139,7% (fonte non governativa). Ogni persona detenuta costa circa 178 € al giorno (COFOG carceri 2024 / presenze medie DAP, elaborazione GovernAI).

**Soluzione.** Per chi ha un residuo di pena fino a 2 anni ed è a basso rischio, valutare d'ufficio l'accesso a misure alternative con controllo sul territorio e lavoro. Rafforzare gli UEPE prima di allargare l'accesso. Avviare case di reinserimento per il fine pena e, fuori dal carcere, altrettanti posti di accoglienza per chi ha diritto a un'alternativa ma non ha una casa; recuperare i posti inagibili. Gli stranieri sono il 40,7% degli ingressi in carcere ma solo il 20,9% delle persone che scontano la pena fuori (`benchmark/giustizia_carcere.md`). Introdurre una statistica ufficiale sulla recidiva.

| Variante | Contenuto | Costo a regime | Intensità | Copertura |
|---|---|---|---|---|
| PIENA | Misure alternative ≤2 anni + 1.500 UEPE + 2.000 posti in case di reinserimento + Smuraglia + braccialetti + posti inagibili + recidiva | 0,45 (dal 2029) | 1 | RIALLOCAZIONE 0,15; SAD 0,30; coesione 0,05/anno una tantum 2027-29 |
| ESSENZIALE | Misure alternative + 1.000 UEPE + braccialetti + recidiva | 0,25 | 0,6 | RIALLOCAZIONE 0,10; SAD 0,15 |
| PILOTA | 3 distretti, valutazione a 36 mesi | 0,06 | 0,15 | RIALLOCAZIONE 0,06 |

I risparmi da minori presenze (3.000 persone detenute in meno valgono circa 0,2 mld/anno) **non sono contati**: dopo la certificazione riducono il prelievo dai fondi.

**Articolato normativo essenziale** (legge delega e decreto legislativo)

> **Art. 1 (Finalità).** In attuazione degli articoli 13 e 27 della Costituzione e dell'articolo 3 della CEDU, la presente legge riduce il sovraffollamento penitenziario e la recidiva favorendo l'esecuzione della pena nella comunità per le persone condannate a basso rischio.
>
> **Art. 2 (Valutazione d'ufficio per le misure alternative).** 1. Il Governo è delegato ad adottare, entro dodici mesi, un decreto legislativo che preveda la valutazione d'ufficio, da parte del magistrato di sorveglianza, dell'ammissione a misure alternative delle persone condannate con pena residua non superiore a due anni, esclusi i delitti di cui all'articolo 4-bis della legge 354/1975. 2. La valutazione si fonda su un programma di trattamento predisposto dall'UEPE e su strumenti strutturati di valutazione del rischio; il braccialetto elettronico è disponibile entro 48 ore dal provvedimento.
>
> **Art. 3 (Esecuzione penale esterna e case di reinserimento).** 1. Il Ministero della giustizia è autorizzato ad assumere [1.500 / 1.000 / 250] unità di personale di servizio sociale, psicologia e mediazione per gli UEPE. 2. Sono istituite case di reinserimento a bassa sicurezza per le persone detenute con fine pena entro diciotto mesi, in immobili pubblici dismessi o beni confiscati assegnati ai sensi del d.lgs. 159/2011. Inoltre, un numero di posti almeno pari alla metà è organizzato fuori dal circuito penitenziario, come luogo di accoglienza ai sensi dell'articolo 47-ter, comma 1, della legge 354/1975, coordinato con l'elenco delle strutture di accoglienza previsto dalla legge, e destinato alle persone che hanno i requisiti per una misura alternativa o per l'esecuzione presso il domicilio ma non dispongono di un domicilio idoneo.
>
> **Art. 4 (Lavoro).** Il credito d'imposta di cui alla legge 193/2000 è elevato e esteso ai diciotto mesi successivi alla scarcerazione; le commesse pubbliche possono riservare quote a cooperative che impiegano persone detenute.
>
> **Art. 5 (Recidiva e trasparenza).** L'ISTAT e il DAP pubblicano ogni anno, dal 2028, la recidiva a tre e a cinque anni per tipo di esecuzione della pena. Il DAP pubblica ogni semestre anche quante persone con pena residua entro i limiti di legge e senza preclusioni hanno visto respinta, o non hanno presentato, l'istanza di misura alternativa per mancanza di domicilio, divise per cittadinanza, in forma aggregata per provveditorato regionale e senza valori sotto le dieci persone. Il Ministro riferisce ogni anno alle Camere.
>
> **Art. 6 (Copertura finanziaria).** Agli oneri, pari a [300 / 150 / 40] milioni per il 2027, [450 / 250 / 60] milioni per il 2028 e [450 / 250 / 60] milioni annui dal 2029, si provvede: a) quanto a [150 / 100 / 60] milioni con la riduzione delle autorizzazioni di spesa del DAP per servizi di custodia; b) per la parte restante con le maggiori entrate derivanti dalla riforma dei sussidi ambientalmente dannosi disposta dalla legge di bilancio. Gli interventi edilizi del 2027-29 sono finanziati, nelle regioni ammissibili, con i programmi della politica di coesione 2021-27. I risparmi accertati da minori presenze sono certificati dal MEF-RGS e riducono gli oneri di cui alla lettera b).

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl delega; bando UEPE; gara per i braccialetti elettronici; censimento dei posti inagibili e degli immobili disponibili | Giustizia (DAP, DGEPE), ANBSC, Agenzia del Demanio |
| 12 mesi | Decreto legislativo approvato; UEPE rafforzati; prime case di reinserimento; avvio della rilevazione sulla recidiva | Governo, Parlamento (pareri), magistratura di sorveglianza, ISTAT |
| Fine legislatura | Regime pieno; posti inagibili recuperati; prima statistica sulla recidiva; revisione a 36 mesi | DAP, ISTAT, Garante nazionale dei diritti delle persone private della libertà personale |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Affollamento sui posti regolamentari | 128,8%, 30/9/2026 (DAP) | ≤ 115% | ≤ 105% |
| Persone detenute presenti | 66.063, 30/9/2026 (DAP) | ≤ 60.000 | ≤ 56.000 |
| Recidiva a 3 anni, misure alternative vs carcere | assente; prima rilevazione ISTAT-DAP 2028 | base pubblicata | −10% rispetto alla base |

**Rischi e mitigazione.** Reato grave commesso da un beneficiario, con forte eco mediatica: esclusione dei reati 4-bis, valutazione del rischio strutturata, relazione annuale trasparente. Carenza di UEPE: le assunzioni precedono l'allargamento dell'accesso. Opposizione locale alle case di reinserimento: piccole strutture, accordi con i Comuni. Risparmi inferiori al previsto: non sono usati come copertura.

---

## 07-C3 — Governance dei flussi migratori fondata sui dati

**Problema in un dato.** Nel 2025 l'Italia ha eseguito **4.780 rimpatri** a fronte di **21.295 ordini di allontanamento**: circa il **22%**, contro il 32% della media UE (Eurostat migr_eirtn, migr_eiord; `07_rimpatri_eurostat.csv`, `07_ordini_allontanamento_eurostat.csv`). Prime domande d'asilo: 128.655 nel 2025. Sbarchi: 22.786 a settembre 2026, −55% sul 2025 (Viminale).

**Soluzione.** È una cornice comune, compatibile sia con una linea di contenimento sia con una linea di canali regolari e integrazione. L'intensità delle quote resta una scelta politica. La cornice prevede quote motivate da un Osservatorio indipendente sul fabbisogno, decisione sull'asilo entro 6 mesi con le garanzie del Patto UE, priorità ai rimpatri volontari assistiti e un'integrazione misurabile (lingua, SAI, tutela volontaria dei minori).

| Variante | Contenuto | Costo a regime | Intensità | Copertura |
|---|---|---|---|---|
| PIENA | Osservatorio + asilo in 6 mesi + italiano entro 3 mesi + SAI + rimpatri volontari + tutela MSNA | 0,55 (dal 2029) | 1 | RIALLOCAZIONE 0,20 (da CAS a SAI); SAD 0,35; AMIF 0,05-0,10/anno solo 2027-29 |
| ESSENZIALE | Osservatorio + asilo in 6 mesi + rimpatri volontari + tutela; italiano solo per chi ha protezione o un lavoro | 0,25 | 0,55 | RIALLOCAZIONE 0,10; SAD 0,15 |
| PILOTA | Osservatorio e dati + asilo in 6 mesi in 3 Commissioni | 0,04 | 0,15 | RIALLOCAZIONE 0,04 |

**Articolato normativo essenziale** (disegno di legge)

> **Art. 1 (Finalità).** Nel rispetto degli articoli 10 e 117 della Costituzione, della Convenzione di Ginevra e del diritto dell'Unione, la presente legge fonda la programmazione dei flussi d'ingresso, le procedure di protezione internazionale e i rimpatri su dati pubblici e verificabili.
>
> **Art. 2 (Osservatorio sul fabbisogno).** 1. È istituito presso il CNEL l'Osservatorio indipendente sui flussi e sul fabbisogno di lavoro, composto da ISTAT, INPS, Banca d'Italia, Ministero del lavoro e Conferenza delle Regioni. 2. Entro il 30 giugno di ogni anno l'Osservatorio pubblica il fabbisogno per settore e territorio e il tasso di conversione dei nulla osta in contratti. 3. Il decreto di programmazione dei flussi motiva gli scostamenti dalle stime dell'Osservatorio.
>
> **Art. 3 (Durata delle procedure).** 1. La decisione sulla domanda di protezione internazionale è adottata entro sei mesi dalla presentazione, salvi i termini più brevi delle procedure di frontiera previsti dal regolamento (UE) 2024/1348. 2. Le Commissioni territoriali e le sezioni specializzate sono integrate di [800 / 800 / 60] unità.
>
> **Art. 4 (Integrazione e rimpatri).** 1. Il corso di lingua italiana e di orientamento civico è garantito entro tre mesi dall'ingresso [a ogni persona / alle persone titolari di protezione e a chi ha un nulla osta al lavoro]. 2. L'accoglienza delle persone richiedenti asilo è prioritariamente diffusa nel sistema SAI, con trasferimenti ai Comuni aderenti. 3. Il Ministero dell'interno promuove i rimpatri volontari assistiti e stipula accordi di riammissione collegati a canali di ingresso regolari. 4. Il Garante nazionale monitora i centri e riferisce ogni anno alle Camere. 5. Ai minori stranieri non accompagnati è assegnata una tutrice o un tutore entro trenta giorni.
>
> **Art. 5 (Copertura finanziaria).** Agli oneri, pari a [400 / 200 / 30] milioni per il 2027, [600 / 300 / 40] milioni per il 2028 e il 2029 e [550 / 250 / 40] milioni annui dal 2030, si provvede: a) quanto a [100 milioni per il 2027 e il 2028 e 50 milioni per il 2029 / 50 milioni annui per il 2027-2029 / 0], con le risorse del Fondo Asilo, migrazione e integrazione 2021-27; b) quanto a [200 / 100 / 40] milioni con la riduzione degli stanziamenti per le convenzioni dei centri di accoglienza straordinaria; c) per la parte restante con le maggiori entrate derivanti dalla riforma dei sussidi ambientalmente dannosi.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl; costituzione dell'Osservatorio; pubblicazione dei dati sui nulla osta 2023-26; piano di assunzioni per le Commissioni | Interno (Dip. Libertà civili), Lavoro, CNEL, ISTAT |
| 12 mesi | Primo rapporto sul fabbisogno; durata media dell'asilo pubblicata ogni trimestre; bando per i corsi di lingua; accordi con 2-3 paesi d'origine | Interno, Esteri, Regioni, ANCI |
| Fine legislatura | Asilo in 6 mesi a regime; SAI prevalente sui CAS; valutazione indipendente | Interno, Garante, Corte dei conti |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Rimpatri eseguiti / ordini di allontanamento | 22% (4.780/21.295), 2025, Eurostat | ≥ 30% | ≥ 35% |
| Durata media della procedura d'asilo in prima istanza | non pubblicata; da rilevare nel 2027 | ≤ 9 mesi | ≤ 6 mesi |
| Conversione dei nulla osta in contratti | non pubblicata; da rilevare nel 2027 | ≥ 60% | ≥ 75% |

**Rischi e mitigazione.** Polarizzazione politica: dati pubblici e Osservatorio indipendente, scelte d'intensità lasciate al decisore. Shock esterni (Nord Africa, Sahel): riserva di capacità e solidarietà UE prevista dal Patto. Dipendenza dagli accordi con paesi terzi: rimpatri volontari, meno conflittuali. Abuso dei canali di lavoro: verifica ispettiva dell'assunzione effettiva.

---

## 07-C4 — Dal bene confiscato al bene comune

**Problema in un dato.** Al 31/12/2025 **19.414 immobili** confiscati (41% del totale) erano ancora in gestione ANBSC, e gli enti hanno preso in carico solo il **44,8%** dei beni loro proposti, contro il 67,2% del 2023 (ANBSC, *Relazione performance 2025*; `07_anbsc_beni_confiscati.csv`). Le cause principali sono gli abusi edilizi e la mancanza di fondi per ristrutturare.

**Soluzione.** Rafforzare l'ANBSC sul territorio. Creare un fondo rotativo per ristrutturare gli immobili e garantire la continuità delle aziende confiscate. Introdurre i tutor d'impresa e pubblicare in open data lo stato di ogni bene. La vendita resta l'ultima istanza, con controlli antiriciclaggio.

| Variante | Contenuto | Costo a regime | Intensità | Copertura |
|---|---|---|---|---|
| PIENA | ANBSC +200 unità + fondo rotativo con quota a fondo perduto + tutor + open data | 0,15 (dal 2030) | 1 | RIALLOCAZIONE 0,05 (FUG); SAD 0,10; coesione 0,07-0,10/anno 2027-29 |
| ESSENZIALE | ANBSC + open data + fondo rotativo solo prestiti | 0,07 | 0,6 | RIALLOCAZIONE 0,04; SAD 0,03; coesione 0,05/anno |
| PILOTA | Fondo e tutor in Sicilia e Campania, solo con fondi di coesione | 0,02 | 0,2 | RIALLOCAZIONE 0,02; coesione 0,03/anno |

**Articolato normativo essenziale** (disegno di legge di modifica del d.lgs. 159/2011)

> **Art. 1 (Finalità).** La presente legge accelera la destinazione e il riuso sociale e produttivo dei beni confiscati alla criminalità organizzata, in coerenza con la direttiva (UE) 2024/1260.
>
> **Art. 2 (Rafforzamento dell'ANBSC).** La dotazione organica dell'Agenzia è incrementata di [200 / 200 / 0] unità; sono istituite sedi territoriali presso le Prefetture dei capoluoghi di distretto.
>
> **Art. 3 (Fondo rotativo).** 1. È istituito presso l'ANBSC un fondo rotativo per prestiti a tasso agevolato e garanzie a favore di enti territoriali, enti del terzo settore e aziende confiscate, alimentato da una quota delle disponibilità del Fondo unico giustizia. 2. Per gli immobili assegnati a Comuni con meno di 15.000 abitanti, il fondo può concedere contributi a fondo perduto fino al 50% del costo di ristrutturazione e di sanatoria. 3. I rimborsi ricostituiscono il fondo.
>
> **Art. 4 (Aziende e trasparenza).** 1. È istituito l'albo dei tutor d'impresa per le aziende sequestrate e confiscate. 2. L'ANBSC pubblica in formato aperto e georeferenziato lo stato di ogni bene, con i tempi di ciascuna fase. 3. Il bene non destinato entro tre anni dalla confisca definitiva è proposto in via prioritaria per le finalità di cui all'articolo 3 della legge di attuazione della proposta 07-C2 (case di reinserimento) e per l'edilizia sociale.
>
> **Art. 5 (Copertura finanziaria).** Agli oneri, pari a [150 / 70 / 20] milioni annui dal 2030, si provvede: a) quanto a [50 / 40 / 20] milioni con la quota del Fondo unico giustizia attribuita al Ministero dell'interno; b) per la parte restante con le maggiori entrate derivanti dalla riforma dei sussidi ambientalmente dannosi. Gli interventi di ristrutturazione del 2027-29 sono finanziati, nelle regioni ammissibili, dal PN Sicurezza per la legalità e dai programmi regionali FESR 2021-27.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl; accordo con le Autorità di gestione della coesione; bando di assunzione ANBSC; specifiche della piattaforma open data | Interno, ANBSC, Dip. Coesione, Giustizia (FUG) |
| 12 mesi | Fondo operativo; primi 500 immobili finanziati; piattaforma online; albo dei tutor | ANBSC, Prefetture, ANCI, Libera e terzo settore |
| Fine legislatura | Stock in gestione ridotto; valutazione a 3 anni della sopravvivenza delle aziende | ANBSC, Corte dei conti |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Immobili ancora in gestione ANBSC | 19.414, 31/12/2025 (ANBSC) | ≤ 15.000 | ≤ 11.000 |
| Beni opzionati / beni proposti agli enti | 44,8%, 2025 (ANBSC) | ≥ 60% | ≥ 70% |
| Immobili destinati nell'anno | 3.639, 2025 (ANBSC) | ≥ 4.500 | ≥ 5.000 |

**Rischi e mitigazione.** Intimidazioni contro chi riceve i beni: protezione e rete con le Prefetture. Piccoli Comuni senza capacità tecnica: assegnazione a reti intercomunali, accompagnamento tecnico (sinergia con 09-C3). Riacquisto tramite prestanome in caso di vendita: vendita solo come ultima istanza, con verifiche antimafia rafforzate. Mancati rimborsi del fondo: rating dei progetti e garanzie parziali.

---

## 07-C5 — Difesa: spendere meglio prima di spendere di più ⚠️

**Problema in un dato.** La spesa per la difesa "core" in senso NATO era l'**1,52% del PIL nel 2024**, il **2,09% (47,2 mld) nel 2025** e il **2,10% (48,3 mld) nel 2026**. L'impegno dell'Aia prevede il **3,5% entro il 2035**, più l'1,5% per sicurezza e resilienza (NATO, *Defence Investment of NATO Countries 2014-2026*, luglio 2026; `07_nato_spesa_difesa_italia.csv`). Il debito è al 136,7% del PIL (2025) e il margine di bilancio del programma è nullo (`dati/verifiche/00_vincolo_bilancio.md`).

**Soluzione.** Una legge di programmazione decennale approvata dal Parlamento fissa la traiettoria, e ogni aumento deve avere una copertura vera. La spesa nuova va prioritariamente in acquisti comuni europei, difesa aerea, munizioni e cyber. Una relazione annuale pubblica, verificata dalla Corte dei conti, rende conto di costi e capacità. **In tutte e tre le varianti non c'è deficit**: si risponde così alla linea rossa sull'articolo 81 segnalata dal panel.

**La scelta è politica, non tecnica: più sicurezza oggi oppure più spazio per le altre politiche e meno debito domani.** L'agente presenta le tre opzioni senza raccomandarne una.

| Variante | Traiettoria | Costo aggiuntivo vs 2,1% | Intensità | Copertura (senza deficit) | Cosa comporta |
|---|---|---|---|---|---|
| **PIENA** | Lineare fino al 3,5% nel 2035 (+0,16 pp/anno) | 3,5 (2027), 7,0 (2028), 10,6 (2029), **32,0 nel 2035**; circa 160 cumulati | 1 | SAD 8,0 · SPESE_FISCALI 11,0 · RIALLOCAZIONE 9,0 · RIORDINO_BONUS 1,5 · ACCISE_SALUTE 1,5 · PENSIONI 1,0 | **Le coperture non bastano**: 32 mld superano la capienza massima permanente di tutti i fondi (circa 18) e assorbirebbero l'intero programma. Richiede tagli rilevanti ad altre spese o nuove imposte, oppure il deficit, che il programma esclude |
| **ESSENZIALE** | Legata al debito: +0,1 pp ogni 2 anni dal 2028 (2,5% nel 2034), solo se il debito/PIL scende secondo il percorso UE e la quota di acquisti comuni UE sale (≥25% nel 2028, ≥40% dal 2032) | 0 (2027), 2,3 (2028-29), 4,6 (2030-31), **9,1 nel 2034** | 0,35 | SAD 3,5 · SPESE_FISCALI 2,5 · RIALLOCAZIONE 1,5 (razionalizzazione interna Difesa) · RIORDINO_BONUS 0,8 · ACCISE_SALUTE 0,8 | Sostenibile fino al 2029; a regime supera la capienza prudente (3,7 mld) e compete con le altre proposte. Non raggiunge l'obiettivo dell'Aia |
| **ZERO** | Stabilizzazione al ~2,1% con efficienza: acquisti comuni, revisione dei programmi duplicati, nuove capacità solo da risparmi interni | **0** | 0,1 | nessuna | Rispetto al programmatico del Governo (NEC per la difesa nel 2027-28, in deficit) riduce il deficit ma non libera spazio sul tetto. Dal 2029 evita circa 7,6 mld/anno da assorbire. Non rispetta l'impegno NATO: costo di credibilità verso gli alleati |

Note: importi a PIL 2025 costante (2.265 mld); in termini nominali sono più alti. I prestiti SAFE (circa 8 mld) sono debito: non sono contati come copertura, ma possono finanziare gli acquisti comuni a tassi più bassi dei BTP se la spesa è già coperta. La clausola nazionale (NEC) resta giuridicamente disponibile al decisore: il programma GovernAI non la usa.

**Articolato normativo essenziale** (legge di programmazione pluriennale della difesa)

> **Art. 1 (Finalità).** In attuazione degli articoli 11, 52 e 81 della Costituzione, la presente legge definisce la traiettoria decennale della spesa per la difesa, ne subordina la crescita alla sostenibilità del debito e alla qualità della spesa e ne assicura il controllo parlamentare.
>
> **Art. 2 (Traiettoria).** 1. La spesa per la difesa, nella definizione NATO, è fissata per il periodo 2027-2036 secondo la traiettoria [lineare fino al 3,5% del PIL nel 2035 / incremento di 0,1 punti di PIL ogni due anni a decorrere dal 2028 / pari al 2,1% del PIL]. 2. [Solo ESSENZIALE] Ogni incremento è sospeso se nel biennio precedente il rapporto debito/PIL si è discostato dal percorso concordato in sede europea o se la quota di investimenti in acquisti congiunti europei è inferiore al 25% nel 2028 e al 40% dal 2032.
>
> **Art. 3 (Qualità della spesa).** 1. Gli investimenti sono destinati in via prioritaria a programmi congiunti con altri Stati membri dell'Unione (SAFE, EDIP), difesa aerea, munizioni, mobilità militare, spazio e cyber. 2. I nuovi programmi nazionali che duplicano capacità disponibili in programmi europei richiedono un parere motivato delle Commissioni parlamentari competenti.
>
> **Art. 4 (Efficienza).** Il Ministero della difesa adotta un piano triennale di razionalizzazione delle infrastrutture e dei programmi, con obiettivi di risparmio vincolati al finanziamento di nuove capacità. I risparmi sono certificati dal MEF-RGS.
>
> **Art. 5 (Trasparenza).** Il Governo presenta ogni anno alle Camere una relazione su costo per capacità, ritardi, quota europea e ricadute industriali, verificata dalla Corte dei conti. Ogni due anni le Camere possono rallentare la traiettoria con una risoluzione.
>
> **Art. 6 (Copertura finanziaria).** Gli incrementi di cui all'articolo 2 sono coperti ai sensi dell'articolo 17 della legge 196/2009, esclusivamente con riduzioni di spesa o maggiori entrate disposte in legge di bilancio. È esclusa la copertura mediante maggior indebitamento, compreso il ricorso alla clausola nazionale di salvaguardia. Se la copertura non è disposta, l'incremento dell'anno è sospeso.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Decisione politica sulla variante (dibattito e voto in Parlamento); ddl di programmazione; mappatura dei programmi duplicati e delle infrastrutture dismissibili | Consiglio dei ministri, Difesa, MEF, Commissioni Difesa e Bilancio |
| 12 mesi | Legge approvata; piano di razionalizzazione; prima relazione annuale; adesione ai programmi SAFE/EDIP | Difesa (Segretariato generale, DNA), MEF, Corte dei conti |
| Fine legislatura | Prima revisione biennale; verifica della quota europea e del debito; eventuale rallentamento o accelerazione | Parlamento, Governo, Corte dei conti, UPB |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Spesa difesa core, % del PIL | 2,10%, 2026 (NATO) | PIENA 2,57% · ESSENZIALE 2,2% · ZERO 2,1% | PIENA 2,88% · ESSENZIALE 2,3% · ZERO 2,1% |
| Quota degli investimenti in acquisti congiunti UE | non pubblicata; prima relazione 2027 | ≥ 25% | ≥ 40% |
| Debito/PIL rispetto al percorso UE | 136,7%, 2025 (Eurostat); 136,6% programmatico 2029 (DPB 2027) | ≤ percorso programmatico | in calo |

**Rischi e mitigazione.** PIENA: spiazzamento di sanità, scuola e clima e rischio art. 81, cioè il ⚠️ breve +1 / lungo −1 del panel; mitigazione: freno automatico, sospensione senza copertura. ESSENZIALE: credibilità parziale verso gli alleati; mitigazione: quota europea alta e contributo cyber e resilienza (07-C6) nell'1,5%. ZERO: costo diplomatico e di deterrenza, possibili pressioni NATO e USA; mitigazione: efficienza documentata e leadership nei programmi comuni. Per tutte: spesa "di bandiera" inefficiente (verifica della Corte dei conti) e dipendenza da fornitori extra-UE (preferenza europea).

---

## 07-C6 — Scudo cyber territoriale

**Problema in un dato.** Nel 2025 CSIRT Italia ha gestito **2.729 eventi cyber** (1.979 nel 2024) e **615 incidenti con impatto** (573), di cui 103 ransomware, il tipo più dannoso (ACN, *Relazione annuale al Parlamento 2025*; verifica n. 36). Comuni piccoli e aziende sanitarie hanno risorse e competenze limitate (valutazione qualitativa, dato non verificato).

**Soluzione.** Creare centri di sicurezza condivisi (SOC) regionali con ACN, che offrono monitoraggio, backup sicuri e risposta agli incidenti ai Comuni sotto i 50.000 abitanti e alle aziende sanitarie. Istituire una riserva cyber civile-militare. Garantire formazione di base a tutto il personale pubblico e requisiti minimi nei capitolati. La spesa è contabilizzabile nell'1,5% NATO di resilienza.

| Variante | Contenuto | Costo a regime | Intensità | Copertura |
|---|---|---|---|---|
| PIENA | SOC per Comuni sotto 50k e tutta la sanità + riserva cyber + formazione + esercitazioni | 0,35 (dal 2030) | 1 | RIALLOCAZIONE 0,10; SPESE_FISCALI 0,25; coesione 0,15/anno 2027-29 per l'infrastruttura |
| ESSENZIALE | SOC in 10 macro-aree per sanità e Comuni tra 5k e 50k; formazione | 0,18 | 0,6 | RIALLOCAZIONE 0,06; SPESE_FISCALI 0,12; coesione 0,08/anno |
| PILOTA | SOC in 3 Regioni, valutazione a 36 mesi | 0,03 | 0,2 | RIALLOCAZIONE 0,03; coesione 0,04/anno |

**Articolato normativo essenziale** (legge di bilancio + accordo Stato-Regioni)

> **Art. 1 (Finalità).** Al fine di garantire la continuità dei servizi pubblici essenziali e in attuazione del d.lgs. 138/2024 (NIS2), è istituita la rete nazionale dei centri territoriali di sicurezza informatica.
>
> **Art. 2 (SOC territoriali).** 1. L'ACN, d'intesa con la Conferenza Stato-Regioni, istituisce [un SOC per Regione / dieci SOC di macro-area / tre SOC sperimentali] che forniscono monitoraggio, backup protetti e risposta agli incidenti ai Comuni con popolazione inferiore a 50.000 abitanti e agli enti del Servizio sanitario nazionale. 2. L'adesione è gratuita; gli enti aderenti adottano le misure minime definite dall'ACN.
>
> **Art. 3 (Riserva cyber).** È istituita presso l'ACN, in raccordo con il Ministero della difesa, una riserva di persone formate, professioniste o ancora in corso di studi, attivabile in caso di crisi con decreto del Presidente del Consiglio dei ministri.
>
> **Art. 4 (Formazione e capitolati).** 1. Tutto il personale delle pubbliche amministrazioni svolge entro ventiquattro mesi un modulo di formazione di base sulla sicurezza informatica. 2. I capitolati per software e servizi digitali pubblici includono i requisiti minimi di sicurezza definiti dall'ACN. 3. Ogni anno si tiene un'esercitazione congiunta Difesa, Interno e ACN.
>
> **Art. 5 (Copertura finanziaria).** Agli oneri di gestione, pari a [100 / 40 / 10] milioni per il 2027, [250 / 120 / 30] milioni per il 2028 e [350 / 180 / 30] milioni annui dal 2029, si provvede: a) quanto a [100 / 60 / 30] milioni con la riduzione delle autorizzazioni di spesa per la sicurezza informatica dei Ministeri dell'interno e della difesa e dell'ACN; b) per la parte restante con le maggiori entrate derivanti dal riordino delle spese fiscali. Gli investimenti infrastrutturali del 2027-29 sono finanziati con i programmi regionali FESR 2021-27 (obiettivo di policy 1).

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Norma; accordo Stato-Regioni; riprogrammazione FESR; censimento degli enti e del loro livello di maturità | ACN, Conferenza Stato-Regioni, Dip. Coesione, ANCI |
| 12 mesi | Primi SOC operativi (sanità prima); avvio della formazione; costituzione della riserva | ACN, Regioni, aziende sanitarie, Difesa |
| Fine legislatura | Copertura di tutti gli enti target; prima esercitazione nazionale; valutazione a 3 anni | ACN, Corte dei conti |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Comuni sotto 50k e aziende sanitarie coperti da un SOC | 0%, 2026 (nessuna rete) | ≥ 60% | 100% |
| Incidenti con impatto in enti locali e sanità | sottoinsieme dei 615 del 2025 (ACN), da rilevare | −20% | −35% |
| Tempo medio di ripristino dopo un ransomware | da rilevare (ACN, 2027) | −30% | −50% |

**Rischi e mitigazione.** Carenza di personale specializzato: borse con vincolo di servizio e retribuzioni competitive. Sovrapposizioni Stato-Regioni: coordinamento ACN e standard unici. Dipendenza dai fondi di coesione per l'avvio: la gestione stabile è coperta da fondi nazionali dal 2027. Adesione solo formale degli enti: servizio gratuito e misure minime obbligatorie.

---

## 07-C8 — Giustizia alla pari: aiuto legale per famiglie e ceto medio, tempi uguali tra territori, carcere solo quando serve

*Aggiunta il 29 novembre 2026 dopo la ricerca sull'equità della giustizia (`benchmark/giustizia_equita.md`, con i tre approfondimenti `benchmark/giustizia_territori.md`, `giustizia_accesso.md`, `giustizia_carcere.md`; dati `dati/serie/07b_*`, `07c_*`, `07d_*`). Scelte politiche di chi guida il progetto: aiuto parziale nel civile e nel penale; per i tribunali piccoli e lenti una regola che renda le strutture snelle senza aumentare troppo i costi e che acceleri le cause.*

**Problema in un dato.** La stessa causa civile dura **315 giorni a Ferrara e 2.542 a Vallo della Lucania**; nel Mezzogiorno dura il 60% in più che nel Centro-Nord, come nel 2019, e le cause oltre i termini Pinto sono **64,7 ogni 10.000 abitanti contro 15,4** (Ministero della giustizia, durata SICID 2025 e monitoraggio PNRR al 30/6/2026; `07b_sintesi_territori.csv`). Lo Stato ha pagato **207 milioni di indennizzi Pinto nel 2025** (Rendiconto, cap. 1264). L'avvocato pagato dallo Stato spetta sotto **13.659,64 euro** di reddito familiare, appena il 3% sopra la soglia di povertà di una persona sola, e nel civile la soglia non cresce con i familiari; non esiste un aiuto parziale (DM 22/4/2025; Eurostat ilc_li01; EU Justice Scoreboard 2026; `07c_*`). Gli avvocati del patrocinio aspettano da 1 a 4 anni (Corte EDU, sentenza Diaco e Lenchi contro Italia, 11/12/2025). Il **17,8%** delle custodie in carcere chiuse nel 2024 finisce con assoluzione o pena sospesa, e in Italia chi è detenuto senza condanna definitiva aspetta in media 6 mesi contro 4,2 in Europa (Relazione L. 47/2015; SPACE I 2025; `07d_*`).

**Soluzione.** Sei interventi che costano poco e rendono la giustizia più uguale. 1) **Aiuto parziale**: tra 1 e 1,5 volte la soglia lo Stato paga metà dell'avvocato, nel civile e nel penale, a tariffe ridotte. 2) **Soglia che conta la famiglia**: nel civile cresce con i familiari come nel penale e si aggiorna ogni anno. 3) **Avvocati pagati in tempo**: entro 60 giorni dalla fattura che segue il decreto di liquidazione, come chiede la direttiva europea sui ritardi di pagamento, con un capitolo di bilancio separato e uno stanziamento iniziale pari alla spesa vera. 4) **Aiuto in mediazione più semplice**: chi è già ammesso lo conserva, vale anche l'aiuto parziale e la domanda si può presentare all'organismo di mediazione. 5) **Carcere prima del processo solo quando serve**: entro 30 giorni il giudice verifica d'ufficio se la pena prevedibile è sospendibile o sostituibile e, salvo le eccezioni di legge e se le esigenze cautelari lo permettono, sostituisce il carcere con una misura meno grave, anche con il braccialetto; per gli appelli di chi è detenuto l'udienza si fissa entro sei mesi. 6) **Tribunali in rete**: dove l'arretrato supera il 20% delle cause pendenti per due anni, la stessa soglia «rossa» della Carta dei tempi (07-C9), il tribunale piccolo entra in gestione associata con il tribunale vicino. Il Ministro unifica la dirigenza amministrativa, il personale di cancelleria e i servizi; il CSM, che è competente sui magistrati, affida il coordinamento a uno dei due presidenti e dispone co-assegnazioni e applicazioni con criteri predeterminati. La sede resta aperta per udienze e sportello, circondario e competenza non cambiano, le udienze civili si possono fare anche a distanza. Il CSM può applicare con priorità magistrati, anche a distanza, ai dieci tribunali con più arretrato. Tutto si misura in pubblico, tribunale per tribunale.

| Variante | Contenuto | Costo a regime | Intensità | Copertura |
|---|---|---|---|---|
| PIENA | Aiuto parziale fino a 1,5 volte la soglia (civile e penale) + soglia per famiglia + pagamento in tempo + mediazione + custodia e appelli + tribunali in rete e applicazioni + trasparenza | 0,14 (dal 2028) | 1 | SPESE_FISCALI 0,14 (fondo speciale) |
| ESSENZIALE | Aiuto parziale fino a 1,25 volte la soglia + soglia per famiglia + pagamento in tempo + custodia e appelli + tribunali in rete | 0,08 | 0,6 | SPESE_FISCALI 0,08 (fondo speciale) |
| PILOTA | Soglia per famiglia + pagamento in tempo + verifica a 30 giorni sulla custodia + tribunali in rete in due distretti, con valutazione | 0,03 | 0,15 | SPESE_FISCALI 0,03 (fondo speciale) |

I risparmi attesi (indennizzi Pinto evitati: fino a 20 milioni ogni 10.000 cause chiuse in tempo; giornate di carcere in meno: 14-75 milioni a costo pieno; interessi e condanne evitati sui pagamenti tardivi) **non sono contati**: si certificano dopo e riducono il prelievo. Il pagamento degli arretrati agli avvocati (fino a circa 0,27 mld, già impegnati) è un anticipo di cassa una tantum, non un costo nuovo. *Controllo giuridico del 29 novembre 2026: COS, FIS e UE condizionati; l'articolato qui sotto recepisce le correzioni indispensabili (CSM competente sui magistrati, verifica della custodia senza automatismi, deroga al divieto di compensi, copertura sul fondo speciale) e gran parte di quelle consigliate.*

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 3, 13, 24, 27 e 111 della Costituzione degli articoli 5 e 6 della CEDU, dell'articolo 47 della Carta dei diritti fondamentali dell'Unione europea e delle direttive 2003/8/CE e (UE) 2016/1919, la presente legge rende l'accesso alla giustizia e la sua durata indipendenti dal reddito e dal luogo di residenza.
>
> **Art. 2 (Patrocinio parziale e soglia familiare).** 1. Al d.P.R. 115/2002 sono apportate le seguenti modificazioni: a) dopo l'articolo 76 è inserito l'articolo 76-bis (Patrocinio parziale): nei procedimenti di cui all'articolo 74, chi ha un reddito superiore al limite dell'articolo 76, come elevato ai sensi dell'articolo 92, e non superiore a [1,5 / 1,25 / –] volte lo stesso è ammesso al patrocinio parziale; lo Stato paga il 50% del compenso e delle spese del difensore, liquidati ai sensi degli articoli 82, 106-bis e 130; in deroga all'articolo 85, il difensore può chiedere all'assistito solo il restante 50% dell'importo liquidato; il contributo unificato e le spese dell'articolo 131 sono prenotati a debito per il 50%; si applicano le regole su revoca e controlli; b) la maggiorazione di 1.032,91 euro per ogni familiare convivente dell'articolo 92 si applica in tutti i procedimenti di cui all'articolo 74; c) all'articolo 77 l'adeguamento diventa annuale ed è pari alla variazione più favorevole tra l'indice dei prezzi al consumo e la soglia di rischio di povertà per una persona sola rilevata dall'ISTAT. 2. Al d.lgs. 28/2010: il patrocinio degli articoli 15-bis e seguenti spetta anche nella forma parziale; chi è già ammesso per la stessa controversia lo conserva di diritto nella mediazione; la domanda può essere presentata anche all'organismo di mediazione, che la trasmette entro cinque giorni al Consiglio dell'ordine. 3. Le disposizioni si applicano anche alle controversie transfrontaliere del d.lgs. 116/2005. Il patrocinio parziale non si applica agli imputati minorenni, per i quali resta fermo il regime vigente.
>
> **Art. 3 (Pagamento dei difensori).** 1. Nello stato di previsione del Ministero della giustizia è istituito un capitolo dedicato alle spese per il patrocinio a spese dello Stato e per i difensori d'ufficio, con stanziamento iniziale pari alla spesa media dell'ultimo triennio, determinato in legge di bilancio anche riducendo il fondo per le spese obbligatorie e d'ordine (articolo 26 della legge 196/2009). Entro sei mesi il Ministero, d'intesa con il MEF, adotta un piano di pagamento dei compensi già liquidati e non pagati. 2. Il decreto di liquidazione è trasmesso all'ufficio pagatore entro trenta giorni; il pagamento avviene entro trenta giorni dal ricevimento della fattura elettronica emessa dopo il decreto, e comunque entro sessanta giorni. Il Ministero pubblica ogni semestre i tempi medi per distretto.
>
> **Art. 4 (Custodia cautelare e appelli).** 1. All'articolo 299 c.p.p., dopo il comma 2, è inserito il comma 2-ter: quando è applicata la custodia cautelare in carcere, il giudice che procede, entro trenta giorni dall'esecuzione, verifica d'ufficio, con provvedimento motivato, se possa essere concessa la sospensione condizionale della pena o se la pena prevedibile possa essere sostituita ai sensi dell'articolo 20-bis del codice penale; in caso positivo, salvo i casi dell'articolo 275, commi 2-bis e 3, in cui la custodia resta consentita, sostituisce la custodia con una misura meno grave idonea a soddisfare le esigenze cautelari, anche con le procedure di controllo dell'articolo 275-bis; si applicano i commi 2-bis, 3 e 3-bis dell'articolo 299. 2. All'articolo 132-bis delle disposizioni di attuazione del codice di procedura penale è aggiunto un comma: nei giudizi di impugnazione con imputato detenuto l'udienza è fissata entro sei mesi dalla ricezione degli atti, compatibilmente con le altre priorità e con i termini dell'articolo 344-bis del codice. Il Ministero assegna personale dell'Ufficio per il processo alle corti d'appello per questo scopo e pubblica i tempi di consegna dei braccialetti elettronici.
>
> **Art. 5 (Tribunali in rete).** 1. Quando, in un tribunale, i procedimenti civili pendenti oltre i termini dell'articolo 2 della legge 89/2001 superano il 20% dei pendenti per quattro semestri consecutivi dall'inizio delle misure di sostegno della Carta dei tempi della giustizia, il Ministro, sulla base dei dati della Carta, lo accerta con decreto motivato, comunicato al CSM per i provvedimenti di sua competenza, e il tribunale è posto in gestione associata con il tribunale più vicino dello stesso distretto che non sia in rosso; in mancanza, con quello indicato d'intesa dal CSM e dal Ministro. 2. Nella gestione associata: a) il Ministro della giustizia, sentiti il CSM e i presidenti dei due tribunali, dispone l'unificazione della dirigenza amministrativa, la condivisione del personale amministrativo e dei servizi di cancelleria e le dotazioni per le udienze da remoto; b) il CSM, nell'esercizio delle competenze dell'articolo 105 della Costituzione, affida il coordinamento al presidente di uno dei due tribunali e dispone co-assegnazioni e applicazioni dei magistrati con criteri tabellari predeterminati. 3. Restano invariati il circondario, la competenza territoriale e gli incarichi direttivi; la sede resta aperta per le udienze e il servizio al pubblico. Nei procedimenti civili le udienze possono svolgersi da remoto ai sensi dell'articolo 127-bis c.p.c. 4. Dopo tre anni, se la quota non è scesa sotto il 10%, il Governo presenta alle Camere, con i dati dell'articolo 6 e il parere del CSM, una proposta motivata di revisione della circoscrizione. 5. Ai dieci tribunali con l'arretrato più alto il CSM può disporre applicazioni di magistrati, anche da remoto, con priorità sulle altre applicazioni e con obiettivi trimestrali pubblici; ai magistrati applicati spetta l'indennità prevista dalla legge, nei limiti delle risorse dell'articolo 7.
>
> **Art. 6 (Trasparenza).** Il Ministero pubblica ogni trimestre, per ciascun tribunale, durata effettiva, arretrato, organico coperto e indennizzi Pinto pagati per corte d'appello. La relazione della legge 47/2015 riporta anche l'esito di tutte le custodie cautelari, i motivi di rigetto delle domande di riparazione e i dati per cittadinanza, pubblicati in forma aggregata per distretto e senza valori riferiti a meno di dieci persone.
>
> **Art. 7 (Copertura finanziaria).** Agli oneri, pari a [80 / 50 / 20] milioni per il 2027 e a [140 / 80 / 30] milioni annui dal 2028, si provvede mediante corrispondente riduzione dell'accantonamento relativo al Ministero della giustizia del fondo speciale di parte corrente (articolo 18 della legge 196/2009), alimentato in legge di bilancio con il riordino delle spese fiscali. 2. Gli oneri dell'articolo 2 sono valutati; il Ministero della giustizia monitora domande e spesa e, in caso di scostamenti, si applica l'articolo 17, commi 12 e seguenti, della legge 196/2009. 3. I risparmi accertati su indennizzi e presenze in carcere sono certificati dalla Ragioneria generale dello Stato e possono ridurre, con successivo provvedimento, le coperture del comma 1.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; nuovo capitolo per il patrocinio e accantonamento nel fondo speciale in legge di bilancio; piano di pagamento degli arretrati; elenco dei tribunali con arretrato oltre il 20% | Ministero della giustizia, MEF, CSM |
| 12 mesi | Patrocinio parziale e soglia familiare in vigore; prime gestioni associate e applicazioni di magistrati decise dal CSM; verifica a 30 giorni sulla custodia; primo cruscotto | Ministero, Consigli dell'ordine, CSM, uffici giudiziari |
| Fine legislatura | Pagamenti entro 60 giorni dalla fattura a regime; verifica a tre anni dei tribunali in rete; relazione sugli effetti per fascia di reddito e territorio | Ministero, Corte dei conti, Garante dei detenuti, Parlamento |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Cause civili oltre i termini Pinto ogni 10.000 abitanti, Mezzogiorno | 64,7, 30/6/2026 (Min. Giustizia, stima GovernAI) | ≤ 45 | ≤ 30 |
| Durata civile ordinaria in tribunale, Mezzogiorno / Centro-Nord | 1,60, 2025 (SICID) | ≤ 1,40 | ≤ 1,25 |
| Tempo medio dal decreto di liquidazione al pagamento dei difensori | non pubblicato; da 1 a 4 anni nei casi esaminati dalla Corte EDU | ≤ 6 mesi | ≤ 3 mesi |
| Custodie in carcere seguite da pena sospesa | 8,2% dei procedimenti chiusi nel 2024 (Relazione L. 47/2015) | ≤ 5% | ≤ 3% |

**Rischi e mitigazione.** Più domande di patrocinio del previsto: il parziale paga solo metà e con tariffe ridotte, verifica dei costi dopo due anni. Opposizione locale alla gestione associata: la sede resta aperta e la competenza non cambia, la revisione della circoscrizione resta una scelta del Parlamento. Rischio che la sostituzione della custodia riguardi casi pericolosi: la verifica a 30 giorni non è automatica, valuta le esigenze cautelari e mantiene le eccezioni di legge; decide sempre il giudice con provvedimento motivato. Equilibrio tra Ministro e CSM: sui magistrati decide solo il CSM. Arretrati di pagamento più alti del previsto: piano di rientro pubblico e capitolo dedicato.

---

## 07-C9 — Carta dei tempi della giustizia: tempi garantiti per ogni tribunale, aiuto automatico a chi resta indietro, decisioni più prevedibili

*Aggiunta il 29 novembre 2026 dopo la ricerca su regole e metodi per una giustizia più veloce, più uguale e più prevedibile (`benchmark/giustizia_sla.md`; calcolo `dati/script/07e_giustizia_sla.py`, dati `dati/serie/07e_*`). Scelte politiche di chi guida il progetto: tempi garantiti (SLA) per ufficio; un tribunale è «in rosso» quando le cause oltre i termini della legge Pinto superano il 20% dei pendenti; entro il 2031 nessun tribunale più del 50% sopra la durata mediana nazionale della materia.*

**Problema in un dato.** Nel 2025 **35 tribunali su 140** superano in media i 3 anni per una causa civile ordinaria, il termine della legge Pinto: erano 33 nel 2019, quindi gli obiettivi nazionali del PNRR, raggiunti, non hanno cambiato la coda. Rispettano insieme i 3 anni e un arretrato sotto il 20% dei pendenti **103 tribunali**: dei 37 che non ci riescono, **32 sono nel Mezzogiorno**, chiudono il 27% delle cause e hanno il **59% dell'arretrato** (Ministero della giustizia, durata SICID 2025 e monitoraggio PNRR al 30/6/2026; `07e_sla_soglie.csv`). Oggi ogni ufficio fissa da sé i propri obiettivi nel programma di gestione (art. 37 d.l. 98/2011), mancarli non fa scattare nulla, le risorse non seguono il bisogno e il Ministero pubblica solo durate medie, non la quota di cause chiuse entro un termine. Gli esiti cambiano molto da un ufficio all'altro: nei ricorsi sull'asilo, per esempio, l'accoglimento andava dal 77-80% di Firenze e Genova a meno del 20% in undici distretti (dati 2016-2020).

**Soluzione.** Cinque regole. 1) **Tempi garantiti per ufficio, non per giudice**: una legge fissa indicatori e livelli verde, giallo e rosso; ogni tre anni il CSM, d'intesa con il Ministro, fissa le soglie per materia; i capi degli uffici le inseriscono nei programmi di gestione; tutto è pubblicato ogni semestre. 2) **Se un tribunale resta indietro riceve aiuto, non sanzioni**: dopo un semestre in giallo fa un piano di recupero; dopo due semestri in rosso scattano in automatico la precedenza nel personale e nell'Ufficio per il processo, le applicazioni di magistrati decise dal CSM e l'affiancamento di un tribunale che funziona; dopo due anni, i tribunali in rete di 07-C8. Nessuna conseguenza per il singolo giudice. 3) **Personale assegnato in base al lavoro vero**: una rilevazione dei tempi di lavoro per tipo di causa, come in Germania, dice dove mancano persone. 4) **Metodi che funzionano**: prima le cause più vecchie, meno cause in parallelo per giudice, calendario del processo, prima udienza che fissa i tempi; e la parte di una causa fuori tempo può chiedere che l'udienza o la decisione sia fissata entro 90 giorni. 5) **Decisioni più prevedibili**: banca dati delle sentenze aperta con i provvedimenti resi anonimi, statistiche sugli esiti per tribunale, tabelle orientative nazionali dove oggi ci sono prassi locali, corsia rapida per le questioni nuove in Cassazione.

| Variante | Contenuto | Costo a regime | Intensità | Copertura |
|---|---|---|---|---|
| PIENA | Tempi garantiti e aiuto automatico + modello di carico ponderato + metodi di gestione + richiesta di accelerazione + prevedibilità | 0,012 (dal 2029; 0,016 nel 2028, 0,003 nel 2027, anno di avvio) | 1 | RIALLOCAZIONE 0,012 |
| ESSENZIALE | Tempi garantiti e aiuto automatico + metodi di gestione + richiesta di accelerazione | 0,005 | 0,6 | RIALLOCAZIONE 0,005 |
| PILOTA | Per decreto: rilevazione e pubblicazione dei dati per ufficio, rilevazione del carico di lavoro e un protocollo con il CSM per provare i tempi garantiti in tre distretti (Nord, Centro, Sud), con valutazione indipendente; la richiesta di accelerazione e gli obblighi per gli uffici richiedono la legge | 0,004 | 0,15 | RIALLOCAZIONE 0,004 |

Il personale e i magistrati spostati verso i tribunali in rosso sono già contati in 07-C1 e 07-C8: qui si paga solo ciò che serve per misurare, formare e rendere pubbliche le informazioni. Il risparmio atteso (fino a circa 43 milioni di indennizzi Pinto evitati portando tutti i tribunali sotto il 20% di arretrato, circa 21.600 cause ultratriennali chiuse in più) **non è contato**.

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 3, 24 e 111 della Costituzione, la presente legge garantisce tempi ragionevoli e uniformi della giustizia su tutto il territorio, nel rispetto dell'indipendenza della magistratura e delle competenze del Consiglio superiore della magistratura.
>
> **Art. 2 (Carta dei tempi).** 1. Per ciascun ufficio giudiziario e per ciascuna materia sono rilevati ogni semestre e pubblicati in formato aperto: la quota di procedimenti definiti entro il termine; la quota di pendenti oltre i termini dell'articolo 2 della legge 89/2001; il rapporto tra definiti e sopravvenuti; lo scarto dalla durata mediana nazionale della materia. 2. Ogni tre anni il Consiglio superiore della magistratura, d'intesa con il Ministro della giustizia, delibera le soglie per materia e i livelli verde, giallo e rosso; se l'intesa non è raggiunta entro novanta giorni dalla proposta, il Consiglio delibera sentito il Ministro. È comunque in rosso l'ufficio in cui i pendenti oltre i termini della legge 89/2001 superano il 20% dei pendenti. Entro il 2031 la durata media di ciascun ufficio non supera di oltre il 50% la mediana nazionale della materia. 3. All'articolo 37, comma 1, del d.l. 98/2011, gli obiettivi di riduzione della durata sono fissati nel rispetto delle soglie della Carta dei tempi della giustizia; per i procedimenti penali le soglie sono recepite negli strumenti di programmazione previsti dall'ordinamento giudiziario. 4. Gli indicatori riguardano l'ufficio e non incidono sulle valutazioni di professionalità dei singoli magistrati oltre quanto già previsto dal Consiglio superiore della magistratura, che può considerarli nella valutazione della capacità organizzativa di chi dirige gli uffici. Gli indicatori per materia sono pubblicati solo se la materia è trattata da almeno tre magistrati; altrimenti sono pubblicati insieme ad altre materie.
>
> **Art. 3 (Sostegno agli uffici).** 1. L'ufficio in giallo per un semestre adotta un piano di recupero scegliendo tra misure di provata efficacia: priorità ai procedimenti più risalenti, limite ai procedimenti in istruttoria in parallelo, calendario del processo, sezioni dedicate all'arretrato. Il piano è adottato con il programma di gestione e, per le misure che modificano l'organizzazione del lavoro dei magistrati, con variazione tabellare secondo le procedure del Consiglio superiore della magistratura. 2. L'ufficio in rosso per due semestri consecutivi riceve con precedenza: a) personale amministrativo e dell'Ufficio per il processo, con decreto del Ministro; b) priorità nelle applicazioni di magistrati, anche da remoto, disposte ai sensi dell'articolo 110 dell'ordinamento giudiziario dal Consiglio superiore della magistratura o dai capi delle corti, con criteri predeterminati; c) l'affiancamento organizzativo di un ufficio di dimensioni simili in verde. 3. Se l'ufficio resta in rosso per quattro semestri consecutivi dall'inizio delle misure del comma 2, si applica la gestione associata prevista per i tribunali in rete (07-C8). 4. Le misure non spostano i procedimenti già assegnati e non toccano la competenza.
>
> **Art. 4 (Carico di lavoro).** Ogni cinque anni il Ministero della giustizia e il Consiglio superiore della magistratura, con la validazione di un ente indipendente, rilevano i tempi di lavoro per tipo di procedimento. La rilevazione è svolta su campioni, in forma aggregata e per un periodo limitato; per i magistrati secondo le modalità stabilite dal Consiglio superiore della magistratura, per il personale amministrativo previa informazione alle organizzazioni sindacali. I dati non sono usati per valutazioni individuali. Il fabbisogno ponderato che ne risulta è il criterio per le piante organiche del personale amministrativo e per l'Ufficio per il processo; il Ministro ne tiene conto nel determinare le piante organiche dei magistrati, sentito il Consiglio superiore della magistratura, e il Consiglio ne tiene conto nell'individuare le sedi da coprire.
>
> **Art. 5 (Richiesta di accelerazione).** 1. Quando un procedimento supera la soglia della Carta o i termini della legge 89/2001, la parte può chiedere al giudice assegnatario, e per conoscenza al presidente della sezione, di fissare l'udienza o la decisione entro novanta giorni, o di indicare con provvedimento motivato perché non è possibile. 2. Se entro trenta giorni non è fissata l'udienza o la decisione nel termine, o non è adottato il provvedimento motivato, il presidente della sezione ne informa il capo dell'ufficio, che dispone la priorità del procedimento nel programma di gestione. 3. Nei procedimenti civili la richiesta sostituisce i rimedi preventivi dell'articolo 1-ter, comma 1, della legge 89/2001; negli altri procedimenti restano i rimedi vigenti. Il mancato deposito della richiesta non esclude l'indennizzo: il giudice dell'equa riparazione può tenerne conto nel determinarne la misura. 4. Richieste e risposte sono registrate e rientrano negli indicatori dell'articolo 2.
>
> **Art. 6 (Prevedibilità).** 1. La banca dati della giurisprudenza di merito è estesa ai provvedimenti dei giudici di pace e ai provvedimenti penali definitivi. Senza autenticazione sono consultabili i provvedimenti resi anonimi; la versione pseudonimizzata resta accessibile con autenticazione. Sono esclusi famiglia, minori, stato delle persone, reati contro la libertà sessuale e provvedimenti con dati sulla salute, salvo anonimizzazione rafforzata; resta fermo l'articolo 52 del d.lgs. 196/2003. È vietato reidentificare le persone o usare i dati per valutare o prevedere le decisioni dei singoli magistrati. Le modalità sono stabilite con decreto del Ministro, sentiti il Consiglio superiore della magistratura e il Garante per la protezione dei dati personali, dopo una valutazione d'impatto. 2. Il Ministero e il Consiglio superiore della magistratura pubblicano ogni anno, per materia e ufficio, i tassi di accoglimento e di riforma in appello, con le soglie minime di aggregazione dell'articolo 2, comma 4. 3. Il Consiglio superiore della magistratura, anche con gli osservatori sulla giustizia, promuove tabelle orientative nazionali, non vincolanti, nelle materie in cui oggi esistono prassi locali diverse. 4. Al Massimario della Corte di cassazione sono assegnate risorse per trattare con priorità i rinvii pregiudiziali dell'articolo 363-bis c.p.c. nel contenzioso seriale. 5. Gli strumenti di ricerca della banca dati che usano sistemi di intelligenza artificiale per assistere i magistrati sono classificati ai sensi del regolamento (UE) 2024/1689 e, se ad alto rischio, ne rispettano gli obblighi.
>
> **Art. 7 (Copertura finanziaria).** Agli oneri, pari a [3 / 2 / 2] milioni per il 2027, a [16 / 6 / 4] milioni per il 2028 e a [12 / 5 / 4] milioni annui dal 2029, si provvede mediante corrispondente riduzione delle autorizzazioni di spesa del Ministero della giustizia per beni e servizi informatici indicate, per capitolo e per anno, in un allegato. Le riduzioni non riguardano risorse già impegnate con contratti pluriennali né quelle necessarie agli sviluppi degli articoli 2, 5 e 6.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; specifiche dei dati per ufficio e materia; avvio della rilevazione del carico di lavoro | Ministero della giustizia (DGSTAT, DGSIA), CSM |
| 12 mesi | Prima delibera sulle soglie; primo rapporto semestrale con verde, giallo e rosso; richiesta di accelerazione nel Processo telematico; banca dati aperta | CSM e Ministro, capi degli uffici |
| Fine legislatura | Primi uffici in rosso sostenuti per due anni; nuovo fabbisogno ponderato; prima relazione sugli esiti per tribunale; tabelle orientative | Ministero, CSM, osservatori sulla giustizia, Parlamento |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Tribunali con causa civile ordinaria entro 3 anni e arretrato ≤ 20% | 103 su 140 (2025-2026; stima GovernAI su dati del Ministero) | ≥ 120 | ≥ 135 |
| Tribunali con durata civile oltre il 50% sopra la mediana nazionale | da calcolare con la prima rilevazione | dimezzati | nessuno |
| Tribunali con processi penali monocratici chiusi dopo oltre 2 anni ≤ 20% | 43 su 140 (2025) | ≥ 70 | ≥ 100 |

**Rischi e mitigazione.** Indicatori che spingono a chiudere le cause facili e lasciare le vecchie: si misura la coda (cause oltre termine), non solo la media. Uffici che ritoccano i dati: dati presi dai registri, controlli a campione di DGSTAT. Tensione tra Ministro e CSM: le soglie si fissano d'intesa e sui magistrati decide solo il CSM. Richieste di accelerazione presentate in automatico: valgono solo oltre la soglia e, nel civile, sostituiscono un rimedio attuale; non tolgono mai il diritto all'indennizzo. Banca dati e privacy: aperti solo i provvedimenti anonimi, divieto di profilare i giudici, parere del Garante. *Controllo giuridico del 29 novembre 2026: COS e FIS condizionati, UE condizionato per la PIENA; le correzioni indispensabili sono recepite.*
