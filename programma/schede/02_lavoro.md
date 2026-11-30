# Schede pronte — Area 02 Lavoro, Welfare, Famiglia, Disabilità

*Agente ministeriale area 02, 7 novembre 2026. Fonti: dossier `ministeri/02_lavoro_welfare_famiglia.md`, verifica `dati/verifiche/02_lavoro.md`, serie `dati/serie/02_*.csv`, registro `registro/fondi.csv`, esito del panel `motore/esito.md`. Varianti in `programma/varianti/02_lavoro.csv`.*

Importi in mld €/anno. Tutti i costi sono **stime GovernAI**: non esistono stime UPB, RGS o INPS sul disegno proposto, salvo dove è indicato. Le coperture usano solo fondi ammessi per la spesa permanente: SPESE_FISCALI, RIORDINO_BONUS, SAD, ACCISE_SALUTE, RIALLOCAZIONE e PENSIONI. Nessuna variante usa DEFICIT, RISPARMI_ATTESI, IVA_EVASIONE, ETS o ALTRO. Rispetto al registro sono cambiate due coperture:
- l'aumento contributivo CUAF (02-C2) non è più usato, perché il suo avanzo non è documentato;
- le sanzioni del collocamento mirato e i risparmi da minore istituzionalizzazione (02-C5) non contano più come copertura, perché sono incerti.

## Quadro delle varianti

| Proposta | Giudizio del panel (Carta 2.0) | PIENA | ESSENZIALE | PILOTA / ZERO | Raccomandazione dell'agente |
|---|---|---|---|---|---|
| 02-C1 Soglia di dignità | dipende dai valori | 0,35 (i=1) | 0,20 (i=0,65) | ZERO 0 (i=0,35) | ESSENZIALE |
| 02-C2 Nido + congedo paterno | **nucleo robusto** | 4,50 (i=1) | **2,00 (i=0,6)** | PILOTA 0,40 (i=0,2) | ESSENZIALE |
| 02-C3 Patto previdenziale | dipende dai valori; **linea rossa** | 0,60 dal 2036 (i=1) | 0,35 dal 2036 (i=0,75) | ZERO 0 (i=0,45) | PIENA riformata o ESSENZIALE |
| 02-C4 Reddito di inclusione | dipende dai valori | 3,00 (i=1) | 1,50 (i=0,55) | PILOTA 0,10 (i=0,05) | ESSENZIALE |
| 02-C5 Progetto di vita | **nucleo robusto** | 1,50 (i=1) | 0,80 (i=0,6) | PILOTA 0,15 (i=0,35); ZERO 0 (i=0,25) | ESSENZIALE (nell'intermedio PILOTA, per eccezione dichiarata) |
| 02-C6 Bilancio generazionale | in coda | 0,40 (i=1) | 0,10 (i=0,5) | ZERO 0 (i=0,3) | ESSENZIALE |

Il pacchetto con tutte le ESSENZIALI costa **4,6 mld/anno a regime** (2030), contro i 10,4 mld delle versioni piene. A questi si aggiungono 0,35 mld dal 2036 per la pensione di garanzia.

---

## 02-C1 — Soglia di dignità: salario minimo contrattuale garantito

*Aggiornata il 30 novembre 2026: il decreto-legge 62/2026 («Primo Maggio», convertito a giugno 2026) ha già reso legge una parte di questa proposta. Nel settore privato il trattamento economico complessivo del contratto più rappresentativo è il minimo (art. 7). Gli incentivi alle assunzioni spettano solo a chi lo paga. Il codice del contratto va in busta paga (art. 11). CNEL, INPS, ISTAT, INAPP e INL costruiscono indicatori sull'adeguatezza delle paghe (artt. 8-9). C'è un anticipo per i contratti scaduti (art. 10). La scheda ora completa quella legge invece di ripeterla (`benchmark/lavoro_salari.md`). L'anticipo per i contratti già scaduti è in 02-C12. Gli ispettori spostati dagli uffici sono in 02-C13. I riferimenti al DL 62/2026 vanno verificati sul testo coordinato in Gazzetta Ufficiale.*

**Problema in un dato.** Il **10,2%** delle persone occupate con 18 anni e più è a rischio di povertà nel 2025, contro l'8,3% nella UE (Eurostat, EU-SILC `ilc_iw01`, serie `02_working_poor`). Le retribuzioni contrattuali orarie reali sono **−10,2%** a settembre 2026 rispetto a gennaio 2021 (elaborazione GovernAI su ISTAT, *Retribuzioni contrattuali* 30/10/2026, ed Eurostat HICP; serie `02_retribuzioni_contrattuali_reali`).

**Soluzione.** Quattro interventi per completare la legge «Primo Maggio».
- **Rappresentatività misurata.** Si stabiliscono per legge i criteri per dire quale contratto è il più rappresentativo: iscritti, voti nelle elezioni delle RSU, lavoratori a cui si applica. Il DL 62/2026 non li fissa. Oggi il 60% dei 1.038 contratti depositati al CNEL copre lo 0,4% dei dipendenti, e i contratti con minimi bassi riguardano circa 160.000 persone.
- **Soglia di garanzia.** Una Commissione indipendente propone ogni anno una soglia oraria, con i criteri della direttiva 2022/2041. La soglia vale dove manca un contratto di riferimento o dove anche quel contratto paga sotto la soglia: è il caso della vigilanza privata, su cui la Cassazione si è pronunciata nel 2023.
- **Appalti e subappalti.** Si dice in modo esplicito che il minimo del contratto di riferimento vale anche negli appalti e nei subappalti privati.
- **Più ispettori**, così che il minimo valga davvero.

**Varianti**

| Variante | Contenuto | Costo 2027 / 2028 / 2029 / regime | Intensità | Copertura |
|---|---|---|---|---|
| PIENA | Criteri di rappresentatività + soglia vincolante + appalti e subappalti + 1.500 ispettori + sgravio temporaneo per le micro-imprese 2028-30 | 0,15 / 0,35 / 0,50 / **0,35** (2031) | 1 | RIALLOCAZIONE 0,15 + SPESE_FISCALI 0,20 |
| **ESSENZIALE** | Criteri di rappresentatività + soglia dove manca un CCNL rappresentativo o dove il suo minimo è sotto soglia + appalti e subappalti + 750 ispettori | 0,10 / 0,18 / 0,20 / **0,20** (2029) | 0,65 | RIALLOCAZIONE 0,10 + SPESE_FISCALI 0,10 |
| ZERO | Solo criteri di rappresentatività, estensione esplicita ad appalti e subappalti e Commissione consultiva senza oneri | 0 | 0,35 | invarianza |

**Articolato normativo essenziale (variante ESSENZIALE)**

> **Art. 1 (Finalità).** 1. In attuazione degli articoli 36 e 39 della Costituzione e della direttiva (UE) 2022/2041, e a completamento del decreto-legge n. 62 del 2026, la presente legge assicura a ogni persona con rapporto di lavoro subordinato una retribuzione proporzionata e sufficiente e contrasta l'applicazione di contratti collettivi stipulati da soggetti privi di effettiva rappresentatività.
>
> **Art. 2 (Appalti e subappalti).** 1. Il trattamento economico complessivo minimo di cui all'articolo 7 del decreto-legge n. 62 del 2026 [verificare la numerazione nel testo coordinato] è dovuto anche al personale impiegato negli appalti e nei subappalti privati di opere e servizi; il committente è obbligato in solido ai sensi dell'articolo 29, comma 2, del decreto legislativo 10 settembre 2003, n. 276. 2. Per gli appalti pubblici resta fermo l'articolo 11 del codice dei contratti pubblici.
>
> **Art. 3 (Misurazione della rappresentatività).** 1. Ai fini dell'articolo 7 del decreto-legge n. 62 del 2026, il CNEL e l'INPS certificano ogni anno la rappresentatività delle organizzazioni sindacali e datoriali, sulla base dei dati sulle iscrizioni, sui voti nelle elezioni delle RSU e sul numero di lavoratrici e lavoratori a cui si applica ciascun contratto, e pubblicano l'elenco dei contratti di riferimento per codice ATECO. 2. Le modalità sono definite con decreto del Ministro del lavoro, sentite le parti sociali, entro 120 giorni.
>
> **Art. 4 (Commissione per la soglia di garanzia).** 1. È istituita presso il CNEL la Commissione per la retribuzione di garanzia, composta da tre rappresentanti delle lavoratrici e dei lavoratori, tre delle parti datoriali e tre componenti indipendenti di comprovata competenza nominati d'intesa dai Presidenti delle Camere. 2. Entro il 30 giugno di ogni anno la Commissione propone una soglia oraria lorda di garanzia, motivata sulla base degli indicatori dell'articolo 5 della direttiva (UE) 2022/2041. 3. Entro il 30 settembre di ogni anno la soglia è adottata con decreto del Presidente del Consiglio dei ministri, su proposta del Ministro del lavoro e delle politiche sociali, e si applica, dal 1° gennaio successivo, ai rapporti di lavoro dei settori privi di un contratto di riferimento e a quelli in cui il TEC del contratto di riferimento è inferiore alla soglia. 4. Il Governo può discostarsi dalla proposta della Commissione solo con una relazione motivata trasmessa alle Camere insieme al decreto.
>
> **Art. 5 (Controlli).** 1. La dotazione organica dell'Ispettorato nazionale del lavoro è aumentata di [1.500 / 750 / 0] unità di personale ispettivo, da assumere mediante concorso pubblico nel [triennio 2027-2029 / biennio 2027-2028], nei limiti delle risorse di cui all'articolo 6. 2. L'INPS e l'Agenzia delle entrate trasmettono all'INL, attraverso la piattaforma nazionale dati, le anomalie retributive individuate con controlli incrociati, utilizzando anche il codice del contratto applicato di cui all'articolo 11 del decreto-legge n. 62 del 2026.
>
> **Art. 6 (Copertura finanziaria).** 1. Agli oneri, pari a 0,10 mld nel 2027, 0,18 mld nel 2028 e 0,20 mld annui dal 2029, si provvede per 0,10 mld annui mediante corrispondente riduzione delle autorizzazioni di spesa per incentivi all'assunzione indicate, per capitolo e per anno, nell'allegato e per la parte restante mediante corrispondente riduzione dell'accantonamento del fondo speciale di parte corrente dello stato di previsione del Ministero dell'economia e delle finanze, alimentato in legge di bilancio con misure di riordino delle spese fiscali indicate e quantificate.

**Cronoprogramma**
- **Primi 100 giorni.** Il Consiglio dei ministri approva il ddl. Il Ministero del lavoro (MLPS) convoca le parti sociali sul metodo di misurazione. CNEL e INPS avviano l'incrocio delle banche dati sui contratti, oltre 1.000 CCNL depositati.
- **Entro 12 mesi.** Il Parlamento approva la legge. Il MLPS adotta il DM sulla rappresentatività e nomina la Commissione. L'INL bandisce il concorso per 750 ispettori. Il CNEL pubblica il primo elenco dei contratti di riferimento.
- **Entro fine legislatura.** La Commissione propone tre soglie annuali. Gli ispettori sono tutti in servizio. Dopo 36 mesi UPB e INAPP fanno una valutazione controfattuale su salari e occupazione delle micro-imprese, e il Parlamento decide se passare alla variante PIENA.

**Indicatori**

| KPI | Base | Obiettivo a 3 anni (2029) | Obiettivo a 5 anni (2031) |
|---|---|---|---|
| Occupati 18+ a rischio di povertà | 10,2%, 2025 (Eurostat `ilc_iw01`) | 9,5% | 8,5% (media UE 2025: 8,3%) |
| Retribuzioni contrattuali orarie reali rispetto a gen. 2021 | −10,2%, set. 2026 (ISTAT + HICP, elaborazione GovernAI) | −6% | −3% |
| Dipendenti pagati sotto il contratto di riferimento o la soglia | base dal rapporto previsto dall'articolo 9 del DL 62/2026 | −50% rispetto alla base | sotto il 2% |

**Rischi di attuazione e mitigazione**
- *Art. 39 Cost.*: un'estensione erga omnes «diretta» dei contratti è a rischio. Il DL 62/2026 usa il TEC come parametro dell'art. 36, la strada seguita dalla giurisprudenza di legittimità, e questa scheda ne misura soltanto la rappresentatività. I criteri devono restare oggettivi e verificabili.
- *Sommerso nelle micro-imprese del Sud*: soglia applicata solo dove serve, più controlli incrociati INPS-Entrate. Lo sgravio della PIENA resta come opzione dopo la valutazione.
- *Opposizione di parte delle parti sociali*: la soglia è un pavimento e non sostituisce il contratto. La Commissione ha composizione paritetica.
- *Misurazione contestata*: dati e metodo sono pubblici, con ricorso al giudice amministrativo sull'elenco.

---

## 02-C2 — Tempo e servizi per chi ha figli: nido esigibile e congedo paterno vero

**Problema in un dato.** Nel 2023/24 i posti nei nidi sono **31,6 ogni 100 bambine e bambini** di 0-2 anni, ma solo **19,0 al Sud** e 19,5 nelle Isole (ISTAT, *Offerta di nidi*, 2/2/2026). Il 59,5% dei nidi ha liste d'attesa. La fecondità è a **1,14** figli per donna nel 2025 (ISTAT, *Natalità e fecondità 2025*). L'occupazione femminile 20-64 è al **58,0%** nel 2025 (Eurostat `lfsi_emp_a`).

**Soluzione.**
- Il LEP del 33% previsto dalla L. 234/2021 diventa reale dove manca: un fondo finanzia la spesa corrente, cioè il personale educativo e non solo gli edifici, negli ambiti sotto soglia, con nido gratuito per le famiglie a basso ISEE.
- Il congedo di paternità sale da 10 giorni a 2 mesi all'80%, non trasferibili.
- Il bonus nido si converte gradualmente in offerta di posti.

**Varianti**

| Variante | Contenuto | Costo 2027 / 2028 / 2029 / regime | Intensità | Copertura |
|---|---|---|---|---|
| PIENA | 33% ovunque e 45% nazionale al 2032; gratuità per ISEE fino a 30.000 €; congedo paterno di 3 mesi all'80% | 1,0 / 2,0 / 3,0 / **4,5** (2031) | 1 | RIORDINO_BONUS 1,5 + SPESE_FISCALI 2,0 + SAD 1,0 |
| **ESSENZIALE** | Spesa corrente solo negli ambiti sotto il 33% (circa 65 mila posti); gratuità per ISEE fino a 25.000 € in quegli ambiti; congedo paterno di 1 mese dal 2028 e 2 mesi dal 2030 | 0,4 / 0,9 / 1,4 / **2,0** (2030) | 0,6 | RIORDINO_BONUS 1,0 + SPESE_FISCALI 1,0 |
| PILOTA | Nidi gratuiti in 30 ambiti sotto il 20%, con valutazione; paternità da 10 a 20 giorni | 0,15 / 0,35 / 0,40 / **0,40** | 0,2 | RIORDINO_BONUS 0,4 |

Come è costruita l'ESSENZIALE (stima GovernAI):
- **Nidi, 0,8 mld.** Servono circa 65 mila posti, a 9 mila € l'uno al netto delle rette. Il conto parte dagli 1,1 mld del Fondo di solidarietà comunale già destinati al LEP dal 2027, non da zero.
- **Congedo, 1,2 mld.** Sono 2/3 della stima di 1,5-2 mld per 3 mesi, riproporzionata dalla relazione tecnica RGS sul congedo paritario. È una stima prudente, perché il ddl bilancio 2027 riserva già al padre un mese di congedo parentale all'80%.
- **CUAF.** L'aumento contributivo **non è usato**: l'avanzo della CUAF non è documentato. Se l'INPS lo certifica, l'agente coperture lo potrà inserire nel menu come nuova misura di entrata.
- **Formazione del personale educativo 2027-29.** Va sul FSE+ (COESIONE_2127): è spesa una tantum e non è conteggiata nel costo a regime.

**Articolato normativo essenziale (variante ESSENZIALE)**

> **Art. 1 (Finalità).** 1. Al fine di garantire il diritto di bambine e bambini all'educazione nella prima infanzia, sostenere l'occupazione dei genitori e la condivisione delle responsabilità di cura, la presente legge rende esigibile il livello essenziale delle prestazioni per i servizi educativi 0-2 anni di cui all'articolo 1, comma 172, della legge 30 dicembre 2021, n. 234, e rafforza il congedo di paternità.
>
> **Art. 2 (Fondo per la gestione dei nidi negli ambiti sotto soglia).** 1. È istituito presso il Ministero dell'economia e delle finanze, per il successivo trasferimento ai Comuni, il Fondo per la gestione dei servizi educativi 0-2, con una dotazione di 0,4 mld nel 2027, 0,5 mld nel 2028 e 0,8 mld annui dal 2029. Gli oneri del congedo di cui all'articolo 4 sono valutati in 0,4 mld nel 2028, 0,6 mld nel 2029 e 1,2 mld annui dal 2030. 2. Il Fondo finanzia esclusivamente la spesa corrente, compresa quella di personale, dei Comuni, singoli o associati, il cui bacino ha una copertura inferiore al 33%, in proporzione ai posti aggiuntivi effettivamente attivati. 3. Il riparto è disposto con decreto del Ministro dell'economia, di concerto con i Ministri dell'istruzione e dell'interno, previa intesa in Conferenza unificata. 4. Nei Comuni beneficiari l'accesso è gratuito per i nuclei con ISEE fino a 25.000 euro. Per questi nuclei il contributo di cui all'articolo 1, comma 355, della legge 11 dicembre 2016, n. 232, è sostituito dalla gratuità.
>
> **Art. 3 (Supporto alla gestione).** 1. I Comuni sotto i 5.000 abitanti possono affidare la gestione all'unione di Comuni o all'ambito territoriale sociale. Il supporto tecnico è assicurato dalla struttura di progettazione nazionale per i piccoli enti, prevista dalla proposta 09-C3.
>
> **Art. 4 (Congedo di paternità).** 1. All'articolo 27-bis del decreto legislativo 26 marzo 2001, n. 151, le parole «dieci giorni lavorativi» sono sostituite, dal 1° gennaio 2028, dalle parole «un mese» e, dal 1° gennaio 2030, dalle parole «due mesi». 2. Per il periodo eccedente i dieci giorni l'indennità è pari all'80% della retribuzione. Il congedo non è trasferibile e si perde se non fruito entro i dodici mesi dalla nascita. 3. Il congedo è esteso, con indennità commisurata al reddito, a chi lavora in forma autonoma e a chi è iscritto alla Gestione separata. 4. Per le imprese con meno di 15 dipendenti che assumono un sostituto è riconosciuto l'esonero contributivo previsto dall'articolo 4 del medesimo decreto.
>
> **Art. 5 (Monitoraggio).** 1. ISTAT e INPS pubblicano ogni anno la copertura per ambito e la quota di padri che fruiscono del congedo. La relazione al Parlamento del 2029 valuta il passaggio al 45% nazionale e ai tre mesi di congedo.
>
> **Art. 6 (Copertura finanziaria).** 1. Agli oneri, pari a 0,4 mld nel 2027, 0,9 mld nel 2028, 1,4 mld nel 2029 e 2,0 mld annui dal 2030, si provvede:
> - a) per 1,0 mld annui a regime, con la soppressione delle misure di sostegno monetario alla natalità a carattere frammentario individuate nell'allegato (tra cui la decontribuzione per le lavoratrici madri e il contributo per il nido nei Comuni beneficiari), le cui risorse confluiscono nel Fondo di cui all'articolo 2;
> - b) per 1,0 mld annui a regime, con le maggiori entrate derivanti dal riordino delle spese fiscali disposto dalla legge di bilancio.

**Cronoprogramma**
- **Primi 100 giorni.** In legge di bilancio entrano il fondo e la norma sul congedo. ISTAT e Dipartimento per le politiche della famiglia pubblicano l'elenco degli ambiti sotto il 33%. Il Ministero dell'università e della ricerca (MUR) e le Regioni programmano le borse per lauree L-19 su FSE+.
- **Entro 12 mesi.** Intesa in Conferenza unificata sul riparto. I Comuni pubblicano i piani di attivazione, collegati agli edifici PNRR completati. L'INPS adegua le procedure: un mese di paternità dal 1/1/2028.
- **Entro fine legislatura.** Almeno 45 mila posti aggiuntivi attivi entro il 2029, poi circa 65 mila. Due mesi di paternità dal 2030. Valutazione nel 2029 per decidere il passaggio alla PIENA (45% nazionale, 3 mesi).

**Indicatori**

| KPI | Base | Obiettivo a 3 anni (2029) | Obiettivo a 5 anni (2031) |
|---|---|---|---|
| Posti nido ogni 100 bambine e bambini di 0-2 anni al Sud | 19,0, a.e. 2023/24 (ISTAT) | 27 | 33 |
| Posti nido ogni 100 bambine e bambini di 0-2 anni, Italia | 31,6, a.e. 2023/24 (ISTAT) | 36 | 40 |
| Tasso di occupazione femminile 20-64 | 58,0%, 2025 (Eurostat `lfsi_emp_a`) | 60,5% | 62,5% |
| Padri che fruiscono del congedo di paternità | base INPS da acquisire (Osservatorio prestazioni a sostegno della famiglia) | 60% | 75% |

**Rischi di attuazione e mitigazione**
- *Manca personale educativo*: borse L-19 vincolate a 3 anni di servizio nei territori sotto soglia, finanziate su FSE+. Il fondo paga solo i posti effettivamente attivati.
- *Comuni senza capacità amministrativa*: gestione associata per ambito e supporto della struttura tecnica nazionale (09-C3).
- *Piccole imprese e assenza dei padri*: esonero contributivo per chi assume un sostituto. Il congedo cresce in due tappe.
- *Aspettative eccessive sulla natalità*: gli obiettivi dichiarati sono la copertura e l'occupazione, non il numero di nascite.
- *Doppio conteggio con il ddl bilancio 2027*: il mese di congedo parentale riservato al padre viene assorbito. La stima va verificata sul testo bollinato.

---

## 02-C3 — Patto previdenziale tra generazioni (ridisegnato per la linea rossa)

**Problema in un dato.** La spesa pensionistica è al **15,2% del PIL** nel 2025 e sale al picco del **17,1%** nel 2041-44 (RGS, *Tendenze di medio-lungo periodo*, aggiornamento 2026). Senza l'aggancio all'aspettativa di vita il picco sarebbe il 18,0%. Il rapporto tra persone con 65 anni e più e persone di 15-64 anni passa dal **39% nel 2025 al 63% nel 2050** (Eurostat, EUROPOP2025 `proj_25ndbi`).

**Soluzione.**
- Si esce prima solo pagando il costo vero della scelta: flessibilità attuariale da 64 anni e aggancio all'aspettativa di vita mantenuto, con tutela dei lavori gravosi.
- I contributivi puri con carriere discontinue hanno una pensione di garanzia.
- Il contributo di equità decennale è **sostituito** da un contributo di solidarietà **triennale** che serve solo ad avviare il fondo. La copertura permanente arriva da una **perequazione differenziata**, già vagliata dalla Corte.

**Come è stata risolta la linea rossa (RIS, valutatore C).** La Corte costituzionale (sent. 234/2020) ha ritenuto legittimo il contributo sulle pensioni elevate della L. 145/2018, ma ne ha dichiarato illegittima la durata quinquennale oltre il triennio. Ha richiesto ragionevolezza, proporzionalità, finalità solidaristica interna al sistema e temporaneità. Il nuovo disegno:
- dura **3 anni (2027-29)**, allineato al bilancio triennale, e non si rinnova automaticamente: una proroga richiede una nuova legge, preceduta da una relazione UPB;
- colpisce **solo la quota di pensione non coperta da contributi**, solo per gli assegni **sopra 10 volte il minimo**, con **aliquote progressive dal 3% al 12%**;
- destina il gettito, stimato in 0,15-0,3 mld/anno, **solo al Fondo per la pensione di garanzia**, cioè a una finalità interna al circuito previdenziale;
- non si somma, negli stessi anni, ad altri tagli sugli stessi assegni;
- non finanzia spesa permanente. La copertura stabile della garanzia viene dalla **perequazione al 50% sulla quota di pensione sopra 6 volte il minimo**, strumento già ritenuto legittimo dalla Corte (sentt. 250/2017 e 234/2020).

La **ESSENZIALE elimina del tutto il contributo**: è la scelta se si vuole azzerare il rischio.

**Varianti**

| Variante | Contenuto | Costo 2027 / 2028 / 2029 / regime | Intensità | Copertura |
|---|---|---|---|---|
| PIENA (riformata) | Flessibilità attuariale; aggancio; contributo triennale verso il Fondo di garanzia; pensione di garanzia a 1,5 volte l'assegno sociale con 20 anni di contributi; adesione automatica alla previdenza complementare | 0,03 / 0,03 / 0,03 / **0,60** (2036) | 1 | PENSIONI 0,60 (perequazione differenziata, nuova misura per il menu) |
| ESSENZIALE | Come la PIENA ma **senza contributo**; garanzia a 1,3 volte l'assegno sociale, con valorizzazione dei periodi di cura | 0,02 / 0,02 / 0,02 / **0,35** (2036) | 0,75 | PENSIONI 0,35 |
| ZERO | Solo regole: flessibilità attuariale, aggancio, gravosi su dati INAIL, adesione automatica, trasparenza UPB; garanzia rinviata | 0 | 0,45 | invarianza |

La flessibilità attuariale anticipa cassa nei primi anni. L'anticipo si finanzia con il fondo flessibilità in uscita del ddl bilancio 2027 (850 mln/anno secondo la stampa, da verificare sul testo), che la nuova norma sostituisce. La chiusura delle «quote» **non** è contata come risparmio, perché il ddl 2027 non le proroga e il risparmio è già nel tendenziale.

**Articolato normativo essenziale (variante PIENA riformata)**

> **Art. 1 (Finalità).** 1. Al fine di assicurare la sostenibilità del sistema pensionistico, l'equità tra generazioni e un trattamento adeguato a chi ha carriere discontinue, ai sensi degli articoli 3, 38 e 81 della Costituzione, la presente legge disciplina l'uscita flessibile, la pensione di garanzia e un contributo temporaneo di solidarietà interno al sistema previdenziale.
>
> **Art. 2 (Uscita flessibile e aggancio all'aspettativa di vita).** 1. Dal 1° gennaio 2028 le lavoratrici e i lavoratori con almeno 64 anni di età e 25 anni di contributi possono accedere alla pensione con calcolo interamente contributivo o con una riduzione attuariale, determinata con decreto del Ministro del lavoro di concerto con il Ministro dell'economia, che rende neutrale per il bilancio pubblico l'anticipo dell'uscita. 2. È confermato l'adeguamento dei requisiti all'aspettativa di vita di cui all'articolo 12 del decreto-legge 31 maggio 2010, n. 78. 3. Per le attività gravose, individuate ogni tre anni con decreto sulla base dei dati INAIL su infortuni e malattie professionali, l'adeguamento è ridotto della metà. 4. Il fondo per la flessibilità in uscita istituito dalla legge di bilancio 2027 è destinato agli oneri di cassa del comma 1.
>
> **Art. 3 (Contributo temporaneo di solidarietà).** 1. Per gli anni 2027, 2028 e 2029 i trattamenti pensionistici diretti di importo complessivo superiore a 10 volte il trattamento minimo INPS sono soggetti a un contributo di solidarietà, calcolato sulla sola quota di trattamento non corrispondente a contributi versati, determinata dall'INPS mediante ricalcolo contributivo o, se mancano dati, con coefficienti forfettari per anno di decorrenza e gestione. 2. Il contributo è pari al 3% per la quota di importo tra 10 e 15 volte il minimo, al 7% tra 15 e 20 volte e al 12% oltre 20 volte. 3. Sono esclusi i trattamenti di invalidità, le pensioni ai superstiti e le pensioni delle vittime del dovere e del terrorismo. 4. Il contributo non è prorogabile se non con una legge, preceduta da una relazione dell'Ufficio parlamentare di bilancio sui suoi effetti. 5. Le somme affluiscono al Fondo dell'articolo 4.
>
> **Art. 4 (Pensione di garanzia).** 1. È istituito presso l'INPS il Fondo per la pensione di garanzia. 2. Dal 1° gennaio 2036 a chi percepisce una pensione con primo accredito contributivo successivo al 31 dicembre 1995 e almeno 20 anni di contributi effettivi o figurativi è riconosciuta un'integrazione fino a 1,5 volte l'importo dell'assegno sociale, ridotta in proporzione al reddito, secondo i criteri dell'assegno sociale. 3. Ai fini del comma 2 sono valorizzati i periodi di cura di figli fino a 6 anni e di familiari non autosufficienti, di disoccupazione indennizzata e di formazione certificata, fino a 5 anni complessivi.
>
> **Art. 5 (Adesione automatica e trasparenza).** 1. Dal 1° luglio 2028 il personale dipendente neoassunto aderisce alla forma di previdenza complementare prevista dal contratto applicato, salvo rinuncia espressa entro sei mesi. 2. Ogni disegno di legge in materia previdenziale è accompagnato da una relazione dell'UPB sul costo per coorte di nascita.
>
> **Art. 6 (Copertura finanziaria).** 1. Agli oneri amministrativi, pari a 0,03 mld annui nel 2027-2029, si provvede con le risorse del Fondo dell'articolo 4. 2. Agli oneri dell'articolo 4, valutati in 0,6 mld annui dal 2036, si provvede con le minori spese derivanti dalla rivalutazione al 50% della quota di trattamento eccedente 6 volte il minimo, disposta dal 2030 con modifica dell'articolo 34 della legge 23 dicembre 1998, n. 448. Le eventuali eccedenze sono accantonate nel Fondo.

**Cronoprogramma**
- **Primi 100 giorni.** Il CdM approva il ddl, collegato alla manovra. L'INPS stima la quota di pensione non coperta da contributi per gli assegni sopra 10 volte il minimo e quantifica il gettito. L'UPB pubblica la prima relazione sul costo per generazione delle misure vigenti.
- **Entro 12 mesi.** Approvazione della legge. DM sui coefficienti attuariali e sull'elenco dei gravosi (INAIL). Il contributo si applica dal primo rateo utile del 2027. COVIP e Ministero del lavoro preparano l'adesione automatica.
- **Entro fine legislatura.** Il contributo si chiude il 31/12/2029, senza rinnovo automatico. La perequazione differenziata parte dal 2030. Alla prima verifica demografica ISTAT si rivede la soglia della garanzia, che entra in funzione nel 2036.

**Indicatori**

| KPI | Base | Obiettivo a 3 anni (2029) | Obiettivo a 5 anni (2031) |
|---|---|---|---|
| Spesa pensionistica / PIL rispetto allo scenario RGS | 15,2%, 2025 (RGS agg. 2026) | non oltre lo scenario RGS base | non oltre lo scenario RGS base, con picco 2041-44 ≤ 17,1% |
| Leggi previdenziali con relazione UPB sul costo per generazione | 0%, 2026 | 100% | 100% |
| Persone neoassunte iscritte alla previdenza complementare | base COVIP da acquisire | +20 punti | +30 punti |

**Rischi di attuazione e mitigazione**
- *Ricorsi sul contributo*: è triennale, progressivo, ha soglia alta e base solo non contributiva, e il gettito resta nel circuito previdenziale. Se la Corte lo sospende, la ESSENZIALE resta in piedi, perché la garanzia è coperta dalla perequazione.
- *Calcolo della quota non coperta da contributi*: ricalcolo INPS dove ci sono i dati, coefficienti forfettari pubblicati altrove.
- *Uscita anticipata più costosa del previsto*: coefficienti attuariali rivisti ogni due anni dalla RGS.
- *Lavori usuranti trascurati*: elenco dei gravosi fondato sulle evidenze INAIL e non sulla contrattazione politica.
- *Consenso*: clausola di trasparenza UPB e comunicazione del costo per generazione.

---

## 02-C4 — Reddito di inclusione universale con «lavoro che conviene»

**Problema in un dato.** Nel 2025 sono in povertà assoluta **5,4 milioni di persone (9,3%)** e **2,1 milioni di famiglie**. I minori in povertà assoluta sono 1,136 milioni (12,5%) (ISTAT, *La povertà in Italia 2025*). L'ADI raggiunge **690 mila nuclei** a giugno 2026 (INPS), circa un terzo delle famiglie in povertà assoluta.

**Soluzione.**
- L'ADI si apre ai nuclei in povertà grave senza requisito categoriale, cioè anche senza figli, persone con disabilità o persone anziane in casa.
- Chi trova lavoro perde solo il 50% del beneficio per ogni euro guadagnato, per 12 mesi.
- La residenza richiesta scende a 2 anni, compatibile con il diritto UE. La scala di equivalenza migliora per le famiglie numerose.

**Varianti**

| Variante | Contenuto | Costo 2027 / 2028 / 2029 / regime | Intensità | Copertura |
|---|---|---|---|---|
| PIENA | Universale sotto le soglie ADI; scala più favorevole ai minori; decalage al 50-60% per 18 mesi | 0,5 / 2,0 / 3,0 / **3,0** (2029) | 1 | RIORDINO_BONUS 1,0 + SPESE_FISCALI 1,0 + SAD 1,0 |
| **ESSENZIALE** | Universale per ISEE fino a 6.000 €, importo ridotto per le persone adulte che vivono sole; decalage al 50% per 12 mesi; residenza 2 anni; scala migliore per nuclei con 3 o più figli | 0,3 / 1,2 / 1,5 / **1,5** (2029) | 0,55 | RIORDINO_BONUS 0,5 + SPESE_FISCALI 0,5 + SAD 0,5 |
| PILOTA | Sperimentazione randomizzata in 12 ambiti | 0,03 / 0,10 / 0,10 / **0,10** | 0,05 | RIORDINO_BONUS 0,1 |

La quota a carico della riforma SAD compensa le famiglie povere per l'aumento dei prezzi energetici che la riforma stessa produce (sinergia con l'area 03). Rispetto al registro non sono più usati come copertura la lotta all'evasione e i risparmi dalle «quote».

**Articolato normativo essenziale (variante ESSENZIALE)**

> **Art. 1 (Finalità).** 1. Al fine di contrastare la povertà assoluta, in attuazione degli articoli 3 e 38 della Costituzione, l'Assegno di inclusione di cui al decreto-legge 4 maggio 2023, n. 48, è esteso ai nuclei in condizione di grave disagio economico, indipendentemente dalla loro composizione, e reso compatibile con il lavoro.
>
> **Art. 2 (Accesso universale per la povertà grave).** 1. Dal 1° luglio 2027 hanno diritto all'Assegno anche i nuclei privi dei componenti di cui all'articolo 1, comma 1, del decreto-legge n. 48 del 2023, con ISEE non superiore a 6.000 euro e che rispettano i requisiti patrimoniali vigenti. 2. Per i nuclei composti da un solo adulto l'importo base è pari al 75% di quello ordinario.
>
> **Art. 3 (Lavoro che conviene).** 1. Il reddito da lavoro percepito durante la fruizione dell'Assegno riduce il beneficio nella misura del 50%, per i primi dodici mesi dall'avvio del rapporto. 2. La comunicazione obbligatoria di assunzione aggiorna automaticamente il beneficio, senza nuova domanda.
>
> **Art. 4 (Residenza e scala di equivalenza).** 1. All'articolo 2, comma 2, lettera a), del decreto-legge n. 48 del 2023, il requisito di residenza è ridotto a due anni, anche non continuativi, in conformità alla sentenza della Corte di giustizia UE del 29 luglio 2024, cause riunite C-112/22 e C-223/22. 2. Il parametro della scala di equivalenza per il terzo figlio minore e i successivi è aumentato a 0,25.
>
> **Art. 5 (Patto di inclusione e garanzie).** 1. I servizi sociali degli ambiti e i centri per l'impiego assegnano a ciascun nucleo un case manager. 2. Gli strumenti automatizzati di profilazione hanno solo funzione di supporto. Ogni decisione sul beneficio è adottata da un operatore, che la motiva, nel rispetto del regolamento (UE) 2024/1689.
>
> **Art. 6 (Copertura finanziaria).** 1. Agli oneri, pari a 0,3 mld nel 2027, 1,2 mld nel 2028 e 1,5 mld annui dal 2029, si provvede:
> - a) per 0,5 mld con la soppressione delle carte e dei contributi monetari selettivi elencati nell'allegato, le cui risorse confluiscono nell'Assegno;
> - b) per 0,5 mld con il riordino delle spese fiscali;
> - c) per 0,5 mld con quota delle maggiori entrate derivanti dalla riforma dei sussidi ambientalmente dannosi.

**Cronoprogramma**
- **Primi 100 giorni.** La norma entra nella legge di bilancio o in un ddl collegato. L'INPS adegua la piattaforma SIISL. Il Ministero del lavoro definisce con ANCI gli standard dei case manager.
- **Entro 12 mesi.** Avvio dal 1/7/2027. Il decalage diventa automatico grazie alle comunicazioni obbligatorie. Parte la valutazione INAPP-Banca d'Italia con gruppi di confronto.
- **Entro fine legislatura.** Dopo 36 mesi c'è il rapporto di valutazione: povertà, take-up e lavoro dopo 12 mesi. Il Parlamento decide se estendere l'universalità alla soglia piena dell'ADI (variante PIENA).

**Indicatori**

| KPI | Base | Obiettivo a 3 anni (2029) | Obiettivo a 5 anni (2031) |
|---|---|---|---|
| Incidenza della povertà assoluta, individui | 9,3%, 2025 (ISTAT) | 8,6% | 8,0% |
| Incidenza della povertà assoluta, minori | 12,5%, 2025 (ISTAT) | 11,5% | 10,5% |
| Nuclei beneficiari con reddito da lavoro 12 mesi dopo l'ingresso | base INPS-SIISL da acquisire nel 2027 | +10 punti | +15 punti |

**Rischi di attuazione e mitigazione**
- *Frodi*: controlli incrociati INPS, Entrate e catasto prima dell'erogazione.
- *Poco personale nei CPI e nei servizi sociali*: case manager finanziati con la quota servizi del Fondo povertà e con il FSE+ già programmato.
- *Aliquote marginali implicite cumulate con AUU e IRPEF*: simulazione INPS-MEF pubblicata prima dell'avvio.
- *Percezione di assistenzialismo*: dati pubblici sui minori e sul lavoro delle persone beneficiarie.
- *Requisito di residenza*: scelta valoriale, perché dipende dalla politica migratoria. I 2 anni sono il minimo prudente dopo la sentenza CGUE; il Parlamento può fissare un valore diverso entro i limiti UE.

---

## 02-C5 — Progetto di vita esigibile e lavoro per le persone con disabilità

**Problema in un dato.** Nel 2025 il tasso di occupazione delle persone con limitazioni gravi è inferiore di **43,4 punti** a quello delle persone senza limitazioni (Eurostat `tepsr_sp200`, serie `02_divario_occupazione_disabilita`). In ISTAT, l'occupazione 15-64 delle persone con limitazioni gravi è al **32,5%** contro il 58,9% (dato 2021). Le persone con limitazioni gravi sono 2,9 milioni (ISTAT, 2023).

**Soluzione.**
- La riforma del d.lgs. 62/2024 si completa su tutto il territorio dal 2027: valutazione di base, progetto di vita e unità di valutazione dotate di personale.
- Un budget di progetto unico segue la persona.
- Il collocamento mirato diventa effettivo: banca dati delle quote scoperte, sanzioni automatiche, rimborso dell'accomodamento ragionevole.

**Varianti**

| Variante | Contenuto | Costo 2027 / 2028 / 2029 / regime | Intensità | Copertura |
|---|---|---|---|---|
| PIENA | Tutto, compresi il LEP domiciliare e il rafforzamento del «Dopo di noi» | 0,4 / 0,9 / 1,5 / **1,5** (2029) | 1 | RIALLOCAZIONE 0,5 + SPESE_FISCALI 0,5 + ACCISE_SALUTE 0,5 |
| **ESSENZIALE** | Progetto di vita ovunque dal 2027 con circa 3.000 unità di personale per le UVM; budget di progetto; accomodamento ragionevole; LEP domiciliare dal 2030 | 0,3 / 0,6 / 0,8 / **0,8** (2029) | 0,6 | RIALLOCAZIONE 0,4 + ACCISE_SALUTE 0,4 |
| PILOTA | Avvio nazionale dal 2027 come già previsto; personale a tempo determinato fino al 2029 per le UVM (circa 750 unità) e budget di progetto aggiuntivo solo nel quarto degli ambiti con meno servizi; ovunque la riforma del collocamento mirato; valutazione controfattuale nel 2029 | 0,05 / 0,10 / 0,15 / **0,15** (2029) | 0,35 | COESIONE_2127 0,15 (FSE+, fino al 2029) |
| ZERO | Solo riforma del collocamento mirato e fusione amministrativa dei fondi | 0 | 0,25 | invarianza |

**Articolato normativo essenziale (variante ESSENZIALE, decreto legislativo integrativo del d.lgs. 62/2024)**

> **Art. 1 (Finalità).** 1. In attuazione della Convenzione ONU sui diritti delle persone con disabilità e della legge 22 dicembre 2021, n. 227, il presente decreto rende esigibile su tutto il territorio il progetto di vita individuale, personalizzato e partecipato, e rafforza l'inclusione lavorativa.
>
> **Art. 2 (Unità di valutazione multidimensionale).** 1. Dal 1° gennaio 2027 il progetto di vita è garantito in ogni ambito territoriale sociale. 2. Per dotare le unità di valutazione di personale sociale e sanitario dedicato, è assegnato alle Regioni un contributo di 0,2 mld annui, ripartito in base alla popolazione con disabilità certificata, per l'assunzione di circa 3.000 unità di personale.
>
> **Art. 3 (Budget di progetto).** 1. Il budget di progetto riunisce le risorse sanitarie, sociali e previdenziali destinate alla persona. La persona può sceglierne la gestione diretta, con un sostegno alla gestione. 2. È istituito il Fondo per il budget di progetto, con una dotazione di 0,4 mld annui dal 2029, alimentato anche dal riordino del Fondo per le non autosufficienze e del Fondo unico per l'inclusione. 3. L'attivazione del budget non può ridurre le prestazioni già in godimento.
>
> **Art. 4 (Collocamento mirato).** 1. L'INPS e l'INL gestiscono la banca dati nazionale degli obblighi di cui alla legge 12 marzo 1999, n. 68. Le sanzioni per le quote scoperte da oltre dodici mesi sono applicate automaticamente. 2. Ai datori di lavoro è rimborsato fino al 60% dei costi documentati per l'accomodamento ragionevole, nel limite di 0,1 mld annui.
>
> **Art. 5 (Monitoraggio).** 1. L'Osservatorio nazionale sulla condizione delle persone con disabilità pubblica ogni anno, per ambito, il numero di progetti di vita attivi e i tempi di attivazione.
>
> **Art. 6 (Copertura finanziaria).** 1. Agli oneri, pari a 0,3 mld nel 2027, 0,6 mld nel 2028 e 0,8 mld annui dal 2029, si provvede per 0,4 mld con la riduzione di autorizzazioni di spesa del Ministero del lavoro e delle politiche sociali e dell'Autorità politica delegata in materia di disabilità, e per 0,4 mld con quota delle maggiori entrate derivanti dall'aumento delle accise sui prodotti del tabacco.

**Eccezione dichiarata alla regola del nucleo (13 novembre 2026).** 02-C5 è nel nucleo robusto, che il programma finanzia almeno in versione essenziale. La versione essenziale costa però 0,8 mld l'anno di risorse generali, e senza tasse in più non entra: le risorse generali del programma intermedio sono tutte impegnate e il nucleo da solo, in versione essenziale, costerebbe più di quanto rendono. Chi guida il progetto ha quindi scelto la variante **PILOTA**, invece di togliere risorse ad altre misure del nucleo o di aggiungere tasse:

- la riforma parte ovunque dal 2027, come già prevede la legge, e il collocamento mirato diventa effettivo in tutta Italia;
- personale dedicato e budget di progetto aggiuntivo vanno al quarto degli ambiti con meno servizi, dove il divario è più grande;
- è pagata con il Fondo sociale europeo 2021-2027 fino al 2029, d'intesa con le autorità di gestione. Il personale delle unità di valutazione è assunto **a tempo determinato fino al 2029**: il FSE+ può pagarlo a queste condizioni (obiettivo ESO4.11, avviso agli ambiti come l'Avviso 3/2016, costi standard, nessun doppio finanziamento con Fondo non autosufficienze, Fondo povertà o PNRR; il budget di progetto paga servizi, non denaro), mentre il programma non usa fondi europei per personale stabile (`benchmark/fondi_coesione_bandi.md`);
- nel 2029 una valutazione controfattuale confronta gli ambiti pilota con gli altri su progetti attivati, tempi e occupazione; con risultati positivi la misura passa a essenziale nella legge di bilancio 2030, quando i fondi europei finiscono e va comunque deciso come proseguire.

Il prezzo è dichiarato: per tre anni in tre ambiti su quattro il progetto di vita resta un diritto senza personale e risorse aggiuntive.

**Articolato per la variante PILOTA.** Agli articoli 2 e 3 si sostituisce: «Per gli anni 2027-2029 il contributo per il personale delle unità di valutazione e il Fondo per il budget di progetto sono assegnati agli ambiti territoriali sociali del quartile con la minore spesa sociale per persona con disabilità, nel limite di 0,15 mld annui a valere sul Programma nazionale Inclusione e lotta alla povertà 2021-2027 o sui programmi regionali FSE+, d'intesa con le autorità di gestione. Il personale è assunto con contratti a tempo determinato di durata non superiore al 31 dicembre 2029; il Fondo finanzia servizi e non trasferimenti monetari e non si cumula con il Fondo per le non autosufficienze, il Fondo povertà o il PNRR per le stesse spese. Entro il 30 giugno 2029 l'INAPP valuta gli effetti confrontando gli ambiti assegnatari con ambiti analoghi non assegnatari.» L'articolo 6 si adegua di conseguenza.

**Cronoprogramma**
- **Primi 100 giorni.** Schema di decreto legislativo integrativo. Il Ministero per le disabilità e l'INPS consolidano i risultati della sperimentazione nelle province, estesa dal 1/3/2026.
- **Entro 12 mesi.** Avvio nazionale dal 1/1/2027, come previsto dal DL 202/2024. Le Regioni assumono il personale delle UVM. La banca dati L. 68/99 è operativa.
- **Entro fine legislatura.** Il Fondo per il budget di progetto va a regime. Nel 2029 c'è la valutazione e, dal 2030, si decide il LEP domiciliare (variante PIENA).

**Indicatori**

| KPI | Base | Obiettivo a 3 anni (2029) | Obiettivo a 5 anni (2031) |
|---|---|---|---|
| Divario occupazionale per limitazioni gravi (punti) | 43,4, 2025 (Eurostat `tepsr_sp200`) | 40 | 37 |
| Occupazione 15-64 delle persone con limitazioni gravi | 32,5%, 2021 (ISTAT) | 36% | 38% (40% al 2032) |
| Progetti di vita attivi | base INPS-Osservatorio da acquisire (sperimentazione 2025-26) | 150 mila | 300 mila |

**Rischi di attuazione e mitigazione**
- *Divari regionali*: riparto vincolato e monitoraggio pubblico per ambito, con poteri sostitutivi in caso di inerzia.
- *Il budget come taglio mascherato*: la norma vieta di ridurre le prestazioni già in godimento.
- *Scaricabarile tra ASL e Comuni*: UVM integrate e accordo di programma obbligatorio per ambito.
- *Imprese inadempienti*: sanzioni automatiche, ma anche rimborso dell'accomodamento e convenzioni con le cooperative sociali.

---

## 02-C6 — Bilancio generazionale e strategia demografica

**Problema in un dato.** Nel 2025 i nati sono **355.772** (−3,8%) e la fecondità è **1,14** (ISTAT). Il rapporto tra persone con 65 anni e più e persone di 15-64 anni sale dal **39% nel 2025 al 63,1% nel 2050** (Eurostat EUROPOP2025, `proj_25ndbi`). Nessuna legge oggi dichiara quanto costa a ciascuna generazione.

**Soluzione.**
- Le leggi con effetti oltre 0,5 mld hanno una valutazione d'impatto generazionale dell'UPB, unificata con la proposta 01-P1.
- Il Paese adotta una Strategia demografica decennale con obiettivi pubblici: natalità, rientro dei giovani, occupazione.
- Gli ingressi per lavoro si programmano ogni tre anni sui fabbisogni delle imprese. La scelta del livello degli ingressi resta esplicitamente politica.

**Varianti**

| Variante | Contenuto | Costo 2027 / 2028 / 2029 / regime | Intensità | Copertura |
|---|---|---|---|---|
| PIENA | Valutazione generazionale + Strategia + rientro dei giovani con tetto di reddito + formazione pre-partenza e riconoscimento dei titoli | 0,15 / 0,30 / 0,40 / **0,40** (2029) | 1 | RIALLOCAZIONE 0,2 + SPESE_FISCALI 0,2 (tetto al regime impatriati) |
| **ESSENZIALE** | Valutazione generazionale (con 01-P1) + Strategia + programmazione triennale; formazione all'estero solo con fondi AMIF | 0,05 / 0,10 / 0,10 / **0,10** (2028) | 0,5 | RIALLOCAZIONE 0,1 |
| ZERO | Solo Strategia per DPCM | 0 | 0,3 | invarianza |

**Articolato normativo essenziale (variante ESSENZIALE)**

> **Art. 1 (Finalità).** 1. Al fine di tutelare l'interesse delle future generazioni, ai sensi degli articoli 9 e 81 della Costituzione, la presente legge introduce la valutazione d'impatto generazionale e la Strategia demografica nazionale.
>
> **Art. 2 (Valutazione d'impatto generazionale).** 1. I disegni di legge e gli emendamenti del Governo con effetti finanziari superiori a 0,5 mld annui sono accompagnati da una valutazione d'impatto generazionale. La valutazione indica il saldo per coorte di nascita e l'effetto sul debito implicito. 2. L'Ufficio parlamentare di bilancio redige la valutazione o ne verifica la redazione, secondo una metodologia pubblica. La disciplina è coordinata con quella prevista dalla proposta 01-P1.
>
> **Art. 3 (Strategia demografica nazionale).** 1. Entro il 30 giugno 2027 il Governo adotta, con decreto del Presidente del Consiglio dei ministri e previo parere delle Commissioni parlamentari, una Strategia demografica decennale. La Strategia fissa obiettivi quantitativi su natalità, occupazione femminile e giovanile, rientro delle persone emigrate all'estero e integrazione di lavoratrici e lavoratori di cittadinanza straniera, e include scenari alternativi sui flussi migratori. 2. Il Governo riferisce ogni anno al Parlamento sullo stato di attuazione.
>
> **Art. 4 (Programmazione degli ingressi per lavoro).** 1. Il documento di programmazione triennale dei flussi d'ingresso per lavoro si fonda sui fabbisogni rilevati dal sistema informativo Excelsior e dai dati INPS sulle assunzioni non coperte. Il livello complessivo degli ingressi è determinato dal Parlamento con atto d'indirizzo.
>
> **Art. 5 (Copertura finanziaria).** 1. Agli oneri, pari a 0,05 mld nel 2027 e a 0,1 mld annui dal 2028, si provvede con la riduzione delle autorizzazioni di spesa del Ministero del lavoro e delle politiche sociali. All'Ufficio parlamentare di bilancio si applica l'articolo 19 della legge 24 dicembre 2012, n. 243.

**Cronoprogramma**
- **Primi 100 giorni.** Il ddl è presentato insieme a 01-P1. Il Dipartimento per le politiche della famiglia, ISTAT e UPB definiscono la metodologia del costo per coorte.
- **Entro 12 mesi.** Approvazione della legge. DPCM sulla Strategia entro il 30/6/2027. Prima programmazione triennale dei flussi fondata sui fabbisogni (2028-30).
- **Entro fine legislatura.** Tutte le leggi oltre 0,5 mld hanno la valutazione generazionale. Due relazioni annuali sulla Strategia. Revisione degli obiettivi con le nuove previsioni ISTAT.

**Indicatori**

| KPI | Base | Obiettivo a 3 anni (2029) | Obiettivo a 5 anni (2031) |
|---|---|---|---|
| Leggi oltre 0,5 mld con valutazione generazionale | 0%, 2026 | 100% | 100% |
| Tasso di occupazione 20-64 | 67,6%, 2025 (Eurostat `lfsi_emp_a`) | 69,0% | 70,5% |
| NEET 15-29 (obiettivo condiviso con l'area 05) | 13,3%, 2025 (Eurostat `edat_lfse_20`; UE 11,0%) | 12,0% | 11,0% |

**Rischi di attuazione e mitigazione**
- *Valutazione formalistica*: è pubblica, ha un'audizione obbligatoria e un metodo unico UPB.
- *Strumentalizzazione del tema migratorio*: la Strategia presenta scenari alternativi con dati ISTAT e INPS pubblici. Il livello degli ingressi è deciso dal Parlamento, non dagli organi tecnici.
- *Sovrapposizione con 01-P1*: articolato unico. La variante ESSENZIALE costa poco proprio perché usa la stessa struttura UPB.

---

## Note per il coordinatore e per l'agente coperture

1. **Nuove misure da inserire nel menu (fondo PENSIONI):**
   - *perequazione differenziata*: rivalutazione al 50% della quota di pensione sopra 6 volte il minimo, dal 2030. Il gettito è da stimare con l'INPS; serve almeno 0,35-0,6 mld/anno dal 2036;
   - *contributo di solidarietà triennale 2027-29*: 0,15-0,3 mld/anno, solo come dotazione una tantum del Fondo garanzia e **non per spesa permanente**.
2. **CUAF**: il registro la conteggiava come copertura di 02-C2 (fondo ALTRO); l'ho tolta. Se l'INPS documenta l'avanzo della CUAF, l'aumento contributivo dello 0,1-0,2% è una DRM da valutare nel menu.
3. **02-C2 e il calendario LEP**: la variante ESSENZIALE si allinea al LEP del 33% già previsto entro il 2027 dalla L. 234/2021 e lo rende finanziato, perché paga la spesa corrente. La versione piena porta la copertura al 45% entro il 2032.
4. **Sovrapposizioni**:
   - il congedo di 02-C2 assorbe il mese di congedo parentale per il padre previsto dal ddl bilancio 2027;
   - la flessibilità di 02-C3 sostituisce il fondo flessibilità del ddl 2027 (850 mln, da verificare);
   - 02-C6 si fonde con 01-P1.
5. **Coperture tolte dal registro** (registro 02-C1, C2, C4, C5): RISPARMI_ATTESI, IVA_EVASIONE, ALTRO e i risparmi già nel tendenziale dalle «quote». Ora tutte le varianti sono finanziate da fondi generali o da PENSIONI.

---

## 02-C7 — Housing First dopo il PNRR: livello essenziale per la grave marginalità

*Proposta nata dal confronto con il Nord Europa (`benchmark/proposte_nord_europa.md`, codice provvisorio NE-3; analisi in `benchmark/nord_europa_scuola_welfare_cultura.md`, par. 3.1). Inserita l'8 novembre 2026. I giudizi sui valori spettano al panel indipendente.*

**Problema in un dato.** Il censimento ISTAT conta **96.197** persone senza tetto o senza fissa dimora iscritte in anagrafe al 31/12/2021, metà in 6 Comuni. Il PNRR (M5C2 inv. 1.3) ha **450 mln €** per Housing First e stazioni di posta fino al 2026; **dal 2027 non c'è un finanziamento stabile** per le équipe che accompagnano le persone nella casa (fio.PSD, *Country profile Italia*, 2023; Ministero del Lavoro, pagina PNRR M5C2 inv. 1.3).

**Soluzione.**
- Housing First diventa un **livello essenziale delle prestazioni sociali (LEPS)** per le persone senza dimora di lungo periodo, negli Ambiti territoriali con più persone iscritte, a partire dalle grandi città.
- Prima la casa, con **contratto d'affitto proprio**, poi il sostegno: nessuna condizione preliminare (astinenza, terapia).
- Le **équipe** (assistente sociale, educatore, infermiere o tecnico della riabilitazione psichiatrica, in rete con il Dipartimento di salute mentale) hanno un finanziamento stabile, circa 1 operatore ogni 10 persone.
- Gli **alloggi** vengono da fonti già previste: una quota riservata degli alloggi ERP recuperati e delle agenzie sociali per l'affitto di 04-P2, gli alloggi PNRR già acquistati o ristrutturati, contratti con privati con garanzia pubblica.
- I posti di dormitorio di lungo periodo si **riconvertono** gradualmente; restano l'accoglienza d'emergenza e le stazioni di posta.

Il modello viene dalla Finlandia (senza dimora di lungo periodo circa −70% tra 2008 e 2024) ed è provato dall'esperimento randomizzato francese *Un chez-soi d'abord* (85% resta nell'alloggio). La Finlandia mostra anche il limite: dal 2024 i senza dimora risalgono, con i tagli al welfare.

**Varianti**

| Variante | Contenuto | Costo 2027 / 2028 / 2029 / regime | Intensità | Copertura |
|---|---|---|---|---|
| PIENA | 10.000 persone in Housing First stabile entro il 2030 in tutti gli Ambiti sopra soglia | 0,05 / 0,09 / 0,12 / **0,15** (2030) | 1 | SPESE_FISCALI 0,10 + RIALLOCAZIONE 0,05 |
| **ESSENZIALE** | 6.000 persone nelle 14 città metropolitane, consolidando i progetti PNRR | 0,04 / 0,07 / 0,09 / **0,09** (2029) | 0,6 | SPESE_FISCALI 0,05 + RIALLOCAZIONE 0,04 |
| PILOTA | Stabilizzazione dei progetti PNRR in 6 città (circa 2.000 persone) per il 2027-29, con gruppo di confronto | 0,03 / 0,03 / 0,03 / **0,03** | 0,2 | COESIONE_2127 0,03 (PN Inclusione, FSE+) |

*Come è costruito il costo (stima GovernAI)*: circa 14.000 € a persona l'anno tra équipe e contributo all'affitto, in linea con il dato francese. PIENA: 10.000 × 14.000 € = 0,14, più formazione, monitoraggio e valutazione 0,01. Totale 0,15. ESSENZIALE: 6.000 × 14.000 € = 0,084 + 0,006 = 0,09. PILOTA: 2.000 × 14.000 € = 0,03. Il costo degli alloggi ERP e delle agenzie sociali è in 04-P2 e non si conta due volte. **I risparmi sanitari attesi non sono usati come copertura**: le prove sul risparmio sono discordanti. **Rispetto alla proposta d'origine** la PIENA scende da 0,17 a 0,15, perché 10.000 persone a 14.000 € fanno 0,14 più i costi di sistema. La coesione (PN Inclusione) resta solo nella PILOTA: è temporanea e il FSE+ 2028-34 non ha ancora una cifra. Nel 2027-29 il PN Inclusione può alleggerire la spesa nazionale di PIENA ed ESSENZIALE, ma non si conta a regime. La riconversione dei dormitori fa risparmiare soprattutto i Comuni e non è una copertura del bilancio dello Stato; la quota grave marginalità del Fondo povertà (611 mln nel 2025 per l'intero Fondo) resta in aggiunta e non viene contata.

**Articolato normativo essenziale (variante ESSENZIALE)**

> **Art. 1 (Finalità).** 1. Al fine di contrastare la grave marginalità adulta, in attuazione degli articoli 2, 3 e 38 della Costituzione, l'accesso a un alloggio stabile con sostegno a domicilio secondo il modello Housing First è livello essenziale delle prestazioni sociali ai sensi dell'articolo 22 della legge 8 novembre 2000, n. 328.
>
> **Art. 2 (Destinatari e ambito).** 1. Il livello essenziale si applica alle persone senza dimora da almeno dodici mesi, negli Ambiti territoriali sociali delle città metropolitane [PIENA: negli Ambiti con un numero di persone senza dimora iscritte in anagrafe superiore alla soglia fissata con decreto]. 2. L'accesso all'alloggio non è subordinato a condizioni di trattamento o di astinenza.
>
> **Art. 3 (Équipe e alloggi).** 1. Gli Ambiti assicurano un'équipe multiprofessionale, anche tramite enti del terzo settore accreditati, con un rapporto minimo di un operatore ogni dieci persone, in rete con i Dipartimenti di salute mentale e con i servizi per le dipendenze. 2. Gli alloggi sono reperiti con priorità tra quelli di edilizia residenziale pubblica recuperati, quelli acquisiti con la Missione 5 del PNRR e tramite contratti di locazione con garanzia pubblica. La persona è titolare del contratto.
>
> **Art. 4 (Riconversione e monitoraggio).** 1. Gli Ambiti riconvertono gradualmente i posti di accoglienza notturna di lungo periodo in posti Housing First, mantenendo l'accoglienza d'emergenza. 2. Il Ministero del lavoro e delle politiche sociali rileva ogni anno la stabilità abitativa a 12 e 24 mesi e pubblica i risultati per Ambito.
>
> **Art. 5 (Riparto).** Le risorse sono ripartite tra gli Ambiti in base al numero di persone senza dimora iscritte in anagrafe e non alla spesa storica.
>
> **Art. 6 (Copertura finanziaria).** 1. Agli oneri, pari a 40 milioni di euro nel 2027, 70 milioni nel 2028 e 90 milioni annui dal 2029, si provvede:
> - a) per 50 milioni annui con il riordino delle spese fiscali individuate nell'allegato;
> - b) per 40 milioni annui con corrispondente riduzione delle autorizzazioni di spesa del Ministero del lavoro e delle politiche sociali indicate nell'allegato, escluse quelle del Fondo per la lotta alla povertà e all'esclusione sociale.
> 2. Nel triennio 2027-2029 gli oneri possono essere ridotti con le risorse del Programma nazionale Inclusione e lotta alla povertà 2021-2027, previa riprogrammazione.

**Cronoprogramma**
- **Primi 100 giorni.** La norma entra nella legge di bilancio. Il Ministero del lavoro censisce con ANCI e fio.PSD i progetti PNRR attivi e le persone alloggiate. Si chiede la riprogrammazione del PN Inclusione per il ponte 2027.
- **Entro 12 mesi.** Decreto sugli standard delle équipe e sul riparto. Le 14 città metropolitane consolidano i progetti PNRR senza interruzioni. Parte la valutazione con gruppi di confronto.
- **Entro fine legislatura.** 6.000 persone in Housing First stabile (ESSENZIALE) e rapporto pubblico sulla stabilità abitativa. Il Parlamento decide se estendere il livello essenziale agli Ambiti medi (PIENA).

**Indicatori**

| KPI | Base | Obiettivo a 3 anni (2029) | Obiettivo a 5 anni (2031) |
|---|---|---|---|
| Persone in Housing First con contratto proprio | progetti PNRR in corso (dato nazionale n.d.) | 6.000 | 10.000 (PIENA); 6.000 (ESSENZIALE) |
| Persone ancora nell'alloggio a 12 mesi | n.d. | ≥80% | ≥85% (livello francese) |
| Posti di dormitorio di lungo periodo riconvertiti | n.d. (censimento al primo anno) | 20% | 40% |

**Rischi di attuazione e mitigazione**
- *Mancano le case* (il rischio vero, come in Finlandia dal 2024): quota riservata in 04-P2, contratti con garanzia pubblica, uso degli alloggi PNRR.
- *Sindrome del "progetto" a scadenza*: livello essenziale e fondo vincolato, non bando.
- *Effetto calamita sulle grandi città*: riparto sul numero di persone, non sulla spesa storica.
- *Resistenza dei gestori dei dormitori*: riconversione graduale; gli stessi enti accreditati possono gestire le équipe.
- *Coperture incerte*: le misure su spese fiscali e bilancio del Ministero vanno individuate dall'agente coperture; senza di esse resta la PILOTA.

**Fonti.** fio.PSD, *Country profile Italia* (censimento ISTAT al 31/12/2021), https://www.fiopsd.org/wp-content/uploads/2023/03/IT_Country_Profile_IT.pdf; Ministero del Lavoro, PNRR M5C2 inv. 1.3, https://www.lavoro.gov.it/strumenti-e-servizi/Attuazione-Interventi-PNRR/Pagine/M5C2-inv-1-3.aspx; Varke/ARA, *Homeless people 2024*, https://www.varke.fi/en/statistics/homelessness/homeless-people-2024; DIHAL, *Un chez-soi d'abord*, https://www.info.gouv.fr/upload/media/organization/0001/01/sites_default_files_contenu_piece-jointe_2018_05_presentation_ppt_generale_ucsdb.pdf; OpenBDAP-RGS, Rendiconto 2025, Ministero del Lavoro cap. 3550 (Fondo povertà, 611 mln).

---

## 02-C8 — Aggancio protetto e correttore automatico e temporaneo sulla spesa pensionistica

**Tipo.** Due parti.
- **Parte 1, protezione dell'aggancio:** integrazione di **02-C3**. Nuovo art. 2-bis nel testo di 02-C3, che oggi conferma l'aggancio (art. 2, c. 2) ma non lo protegge.
- **Parte 2, correttore:** proposta nuova. Usa lo stesso disegno di **PE04** (rivalutazione ridotta sulla sola quota di pensione oltre 6 volte il minimo), ma lo fa scattare solo se serve. **Non si somma a PE04.** Negli anni in cui PE04 è in vigore (2030-2034, se scelta) il correttore non tocca la stessa quota.

**Problema in un dato.** La spesa pensionistica è al **15,2% del PIL** nel 2025 e sale al picco del **17,1%** nel 2041-44. Senza l'aggancio all'aspettativa di vita il picco sarebbe del **18,0%** (RGS, *Tendenze di medio-lungo periodo*, aggiornamento 2026, da `programma/schede/02_lavoro.md`). L'aggancio è già stato attenuato: per la L. 199/2025 l'aumento è di 1 mese nel 2027 e di 3 mesi in tutto nel 2028 (fonte secondaria in `benchmark/programmi/lavoro_welfare.csv`; costo nella relazione tecnica **da verificare**). Oggi nessuna regola obbliga a coprire queste scelte per tutta la durata dei loro effetti.

**Soluzione.**
- **Aggancio protetto.** Una legge che sospende o riduce l'aggancio, o apre nuove uscite anticipate, deve indicare la copertura **dentro il sistema pensionistico** e **per tutti gli anni** in cui produce effetti, non solo per tre. L'UPB ne stima il costo per generazione.
- **Correttore automatico e temporaneo.** Ogni anno la RGS confronta la spesa pensionistica prevista per i tre anni successivi con uno scenario di riferimento fissato per legge. Se lo scarto supera **0,2 punti di PIL** per due previsioni di fila, e non dipende dal ciclo economico, scatta il correttore:
  - la rivalutazione della sola quota di pensione **oltre 6 volte il minimo** (circa 3.700 € lordi al mese) passa dal 75% al **50%**;
  - mai sotto il 50% e mai un blocco totale; al 75% negli anni con inflazione oltre il 4%;
  - dura al massimo **3 anni** per volta, poi decade da solo;
  - non si somma ad altri raffreddamenti sulla stessa quota: si applica il più favorevole.

**Un limite da dire con chiarezza.** Il correttore **non chiude lo scarto**: è un primo argine e un segnale. Calcolo (stima GovernAI): quota di pensioni oltre 6 volte il minimo 20-24 mld l'anno (nota di PE04, `programma/coperture_menu.csv`); inflazione 1,8-2%; riduzione di 25 punti della rivalutazione. Risparmio: **0,09-0,12 mld il primo anno, 0,27-0,36 mld al terzo anno**. Lo scarto che fa scattare il correttore vale invece 0,2 punti di PIL, circa **4,7 mld** (PIL 2026 di 2.326 mld). Il correttore ne copre il **2-8%**. Il resto deve arrivare da una scelta del Parlamento: per questo la variante ESSENZIALE punta sull'obbligo di proporre una correzione, e il correttore scatta solo se il Parlamento non decide.

**Perché funziona altrove.** Svezia: "freno" automatico se gli impegni del sistema superano le attività, scattato più volte dopo il 2008 (anni **da verificare**). Danimarca: età rivista ogni 5 anni; con la legge del 22/5/2025 arriva a 70 anni dal 2040 (fonte secondaria). La Spagna ha fatto il contrario nel 2021-2023 e l'AIReF ne valuta ora la regola di spesa.

**Varianti**

| Variante | Contenuto | Costo 2027 / 2028 / 2029 / regime | Intensità | Copertura |
|---|---|---|---|---|
| PIENA | Aggancio protetto in L. 243/2012 (legge rinforzata) + correttore automatico come sopra, con validazione UPB dello scarto | 0 / 0 / 0 / **0** | 1 | invarianza (risparmio eventuale 0,1-0,36, **non copertura**) |
| ESSENZIALE | Aggancio protetto in L. 196/2009 + correttore "semi-automatico": se c'è lo scarto, il Governo presenta entro il Documento di finanza pubblica una correzione interna al sistema pensionistico; se il Parlamento non la approva entro la legge di bilancio, si applica il correttore | 0 / 0 / 0 / **0** | 0,6 | invarianza |
| ZERO | Solo aggancio protetto in L. 196/2009 (testo per 02-C3) e confronto annuale pubblico RGS-UPB con lo scenario di riferimento | 0 | 0,3 | invarianza |

I costi amministrativi (calcoli RGS e INPS) rientrano nelle attività ordinarie: stima GovernAI trascurabile.

**Coperture.** Nessuna richiesta. Il risparmio del correttore è **solo eventuale**: scatta solo se c'è lo scarto, quindi **non va nel menu delle coperture** e non finanzia nulla. Se scatta, va al deficit.

**Chi guadagna e chi paga.**
- *Guadagnano* le generazioni giovani e chi entra oggi nel lavoro, che pagherebbero lo scarto con più contributi o più debito. Guadagna chi va in pensione con assegni bassi: il correttore non lo tocca.
- *Pagano*, **solo se il correttore scatta**, le persone con pensioni oltre 6 volte il minimo: circa 1 milione (stima GovernAI in PE04; 477.654 sopra 5.000 € al mese, INPS 2025, fonte secondaria). Perdono al massimo un quarto della rivalutazione sulla sola parte oltre la soglia. Esempio (stima GovernAI): pensione di 5.000 € lordi al mese, quota oltre soglia circa 1.300 €, inflazione 2%: circa 6,5 € lordi al mese in meno il primo anno, che restano negli anni successivi.
- *Pagano* in flessibilità i governi futuri: un allentamento dell'aggancio deve trovare la copertura dentro le pensioni.

**Articolato normativo essenziale** (variante PIENA)

> **Art. 1 (Aggancio protetto; nuovo art. 2-bis di 02-C3).** 1. Le disposizioni che sospendono o riducono l'adeguamento dei requisiti all'aspettativa di vita, di cui all'articolo 12 del decreto-legge 31 maggio 2010, n. 78, o che introducono nuove forme di accesso anticipato al pensionamento, indicano la copertura degli oneri per tutti gli anni in cui producono effetti, mediante minori spese o maggiori entrate del sistema previdenziale obbligatorio. 2. Le disposizioni sono corredate di una valutazione dell'Ufficio parlamentare di bilancio sul costo per coorte di nascita. *(Nella PIENA il comma 1 è inserito nella L. 243/2012.)*
>
> **Art. 2 (Scenario di riferimento).** 1. Lo scenario di riferimento della spesa pensionistica in rapporto al prodotto interno lordo potenziale è quello del rapporto della Ragioneria generale dello Stato sulle tendenze di medio-lungo periodo del 2026, aggiornato solo per gli effetti di leggi coperte ai sensi dell'articolo 1.
>
> **Art. 3 (Correttore temporaneo).** 1. Se per due previsioni annuali consecutive la spesa pensionistica prevista per uno dei tre anni successivi supera lo scenario di riferimento di oltre 0,2 punti di prodotto interno lordo potenziale, e l'Ufficio parlamentare di bilancio conferma che lo scarto non dipende da fattori ciclici, dal 1° gennaio dell'anno successivo la rivalutazione della quota di trattamento eccedente sei volte il trattamento minimo è pari al 50 per cento della variazione dei prezzi. 2. La misura si applica per non più di tre anni e cessa prima se lo scarto si chiude. 3. Negli anni in cui l'inflazione supera il 4 per cento la rivalutazione della stessa quota è pari al 75 per cento. 4. La misura non si cumula con altre riduzioni della rivalutazione sulla stessa quota: si applica la più favorevole. 5. Prima dell'applicazione l'INPS trasmette alle Camere una relazione sulla perdita cumulata di potere d'acquisto per fascia di importo, comprese le riduzioni degli anni precedenti. 6. Le minori spese concorrono al miglioramento dell'indebitamento netto.

**Rischi giuridici**

*Giurisprudenza costituzionale sulla perequazione.* Numeri e contenuti delle sentenze 70/2015, 250/2017, 234/2020, 19/2025 e 52/2026 sono riscontrati nel registro verificato del progetto (`costituzione/giurisprudenza_verificata.json`, con data di deposito e dispositivo). Le altre sono citate in `giuridico/conformita.csv` ma non sono nel registro: vanno ricontrollate.

| Sentenza | Che cosa ha deciso | Che cosa vuol dire per il correttore |
|---|---|---|
| 70/2015 (dep. 30/4/2015) | Illegittimo il blocco biennale 2012-13 della perequazione per le pensioni oltre 3 volte il minimo, senza gradualità né motivazione | Mai blocco totale; soglia alta; motivazione nella legge e nella relazione INPS |
| 250/2017 (dep. 1/12/2017) | Legittimo il DL 65/2015, che restituiva una parte della perequazione bloccata, con un bilanciamento motivato | Il bilanciamento con i conti pubblici è ammesso se esplicito |
| 234/2020 (dep. 9/11/2020) | Legittimo il raffreddamento 2019-21; legittimo il contributo di solidarietà, ma ridotto a 3 anni; avverte che la reiterazione rende il vaglio più stretto | Durata massima 3 anni per volta; conteggio di tutti i raffreddamenti precedenti |
| 19/2025 (dep. 14/2/2025) | Questioni sulla perequazione 2023-24 (L. 197/2022, c. 309) non fondate o inammissibili; secondo l'esame del progetto ammette usi dei risparmi anche fuori dal sistema pensionistico e chiede una disciplina più stabile | Una regola fissata prima e uguale nel tempo è coerente con la richiesta di stabilità |
| 52/2026 (dep. 16/4/2026) | Questioni sulla stessa norma (c. 309) non fondate | Conferma il margine del legislatore sui raffreddamenti graduati |
| 316/2010, 173/2016, 167/2025 | Citate in `giuridico/conformita.csv` (167/2025: il raffreddamento non è un tributo) | **Da verificare**: non sono nel registro verificato |

*Punti delicati.*
- **Reiterazione.** Raffreddamenti nel 2023-24, nel 2027 (art. 55 del ddl di bilancio 2027: 100% fino a 4 volte il minimo, poi a scalare; `costituzione/esami/AC3174_manovra_2027.md`) e, se scelta, PE04 nel 2030-34. Un correttore in più può far apparire la perequazione come "sempre ridotta". Per questo: tetto di 3 anni, nessun cumulo, relazione INPS sulla perdita cumulata. **Scelta politica da fare:** usare 02-C8 *al posto* di PE04 (riduzione solo se serve) oppure *dopo* PE04 (dal 2035).
- **Automatismo.** La Corte chiede che ogni intervento sia motivato e proporzionato. Qui la motivazione sta nella legge (soglia, misura, durata, scopo) e lo scatto dipende da un fatto certificato da RGS e UPB. Il rischio residuo è che la Corte chieda una valutazione caso per caso: la ESSENZIALE lo riduce, perché il Parlamento decide prima.
- **Art. 38, c. 2 Cost.** Adeguatezza non toccata a questi importi (250/2017, 234/2020).
- **Art. 3 Cost.** Colpisce solo la parte alta, con tecnica a scaglioni: più favorevole della tecnica "a blocchi" già ammessa (52/2026).
- **Art. 81 e L. 243/2012.** La protezione dell'aggancio rafforza la copertura (c. 3), ma una legge ordinaria può derogarla. Messa nella L. 243/2012 (PIENA) regge di più. Che rientri nelle materie riservate a quella legge (L. cost. 1/2012, art. 5: sostenibilità del debito) è **da verificare** con il costituzionalista.
- **Regole UE.** Il regolamento (UE) 2024/1263 lega l'estensione del percorso a 7 anni a riforme credibili. Un meccanismo che protegge l'aggancio migliora l'analisi di sostenibilità del debito. I risparmi riducono la spesa netta.

**Altri rischi e mitigazioni**
- *Correttore che scatta in recessione:* scarto misurato sul PIL potenziale e validato dall'UPB.
- *Scenario di riferimento manipolabile:* fissato per legge; si aggiorna solo per leggi coperte.
- *Lavori gravosi:* restano protetti da 02-C3 art. 2 c. 3.
- *Consenso:* il correttore è piccolo per chi lo paga e visibile per tutti; pubblicare ogni anno il confronto con lo scenario.

**Cronoprogramma**
- *Primi 100 giorni:* testo dell'art. 2-bis dentro il ddl di 02-C3; RGS e UPB concordano la misura dello scarto.
- *Entro 12 mesi:* approvazione; primo confronto pubblico con lo scenario.
- *Entro fine legislatura:* due confronti annuali; prima relazione INPS sulla perdita cumulata per fascia.

**Indicatori**

| KPI | Base (dato, anno, fonte) | Obiettivo 3 anni | Obiettivo 5 anni |
|---|---|---|---|
| Spesa pensionistica / PIL rispetto allo scenario RGS | 15,2%, 2025 (RGS agg. 2026) | scarto ≤ 0,2 punti | scarto ≤ 0,2 punti; picco 2041-44 ≤ 17,1% |
| Leggi che allentano l'aggancio con copertura interna per tutta la durata | nessun obbligo, 2026 | 100% | 100% |
| Confronto annuale pubblico RGS-UPB con lo scenario | non previsto, 2026 | pubblicato ogni anno | pubblicato ogni anno |

---

## 02-C9 — Politiche attive dopo il PNRR: un nucleo minimo di GOL

**Tipo.** Proposta nuova. Nessuna misura del programma tratta la fine del programma GOL. È coerente con 02-C4 art. 5 (case manager per chi riceve l'ADI). Si finanzia con la copertura nuova **RA15**.

**Problema in un dato.** Il programma GOL aveva **4,4 mld** del PNRR, aumentati di 1 mld con la revisione del 2023. Al 31/12/2025 il Ministero del lavoro ha rendicontato **3.076.507 beneficiari**, contro un obiettivo di 3 milioni. L'azione PNRR si è chiusa il 30/6/2026 (Ministero del lavoro e INAPP, note di monitoraggio, ricerca del 15/11/2026; cifre da riscontrare sul documento originale). Senza una fonte nuova la presa in carico si ferma. Il tasso di occupazione italiano è il **67,6%** contro il **76,1%** della media UE (`benchmark/confronto.md`).

**Soluzione.**
- **Profilazione entro 30 giorni** per chi riceve la NASpI e per le persone "attivabili" dei nuclei con Assegno di inclusione. Il d.lgs. 150/2015 prevede già profilazione e patto di servizio: il problema è l'attuazione (tempi reali **da verificare** sui dati di monitoraggio).
- **Percorso intensivo solo per chi è più lontano dal lavoro:** orientamento, formazione breve, tirocinio.
- **Valutazione controfattuale INAPP** pubblicata. Se dopo 3 anni non c'è effetto sull'occupazione, il percorso intensivo si rivede.

**Perché funziona altrove.** Danimarca e Paesi Bassi: presa in carico rapida con obblighi chiari. La Spagna ha ridotto il lavoro a termine con le regole sui contratti, non con la spesa (rapporto di benchmark).

**Varianti**

| Variante | Contenuto | Costo 2027 / 2028 / 2029 / regime | Intensità | Copertura |
|---|---|---|---|---|
| PIENA | Profilazione in 30 giorni per NASpI e ADI; percorso intensivo per circa 400.000 persone l'anno; valutazione INAPP; livello essenziale delle prestazioni per i servizi per l'impiego | 0,10 / 0,30 / 0,45 / **0,45** (2030) | 1 | RIALLOCAZIONE 0,30 (RA15) + SPESE_FISCALI 0,15; 2027-29 con FSE+ 2021-27 |
| ESSENZIALE | Profilazione in 30 giorni; percorso intensivo per circa 200.000 persone l'anno, priorità a disoccupati di lunga durata e ADI; valutazione INAPP | 0,05 / 0,15 / 0,20 / **0,20** (2030) | 0,5 | RIALLOCAZIONE 0,20 (RA15); 2027-29 con FSE+ 2021-27 |
| PILOTA | Sperimentazione randomizzata in 10 province per 3 anni, valutazione INAPP-Banca d'Italia | 0,01 / 0,03 / 0,03 / **0,03** (2028) | 0,1 | COESIONE_2127 0,03 (una tantum) |

**Costo: da dove viene (stima GovernAI).**
- Ipotesi del rapporto di benchmark: 1.000 € medi per persona nel percorso intensivo, tra orientamento (300-500 €) e formazione breve (1.500-3.000 €). Va verificato sui costi standard GOL (decreto interministeriale di adozione di GOL, novembre 2021, **da verificare**).
- PIENA: 400.000 × 1.000 € = 0,40, più 0,05 per profilazione rafforzata, sistemi e valutazione.
- ESSENZIALE: 200.000 × 1.000 € = 0,20.
- Il personale dei centri per l'impiego assunto con il Piano di potenziamento è già finanziato: non è contato qui (finanziamento strutturale **da verificare**).
- Se il ddl di bilancio 2027 o il PN Giovani, donne e lavoro finanziano già una prosecuzione di GOL, il costo netto scende: **da verificare**.

**Coperture.**
- 2027-2029: FSE+ 2021-27 (PN Giovani, donne e lavoro e programmi regionali), ammissibile fino al 31/12/2029. È spesa UE, esclusa dalla spesa netta, una tantum.
- Dal 2030: **RA15**, riduzione degli incentivi all'assunzione senza effetto aggiuntivo dimostrato (`benchmark/bozza_coperture_conti_pubblici.csv`, gettito 0,15-0,35). Per la PIENA serve in più 0,15 di SPESE_FISCALI (per esempio la maggiorazione della deduzione del costo del lavoro per le nuove assunzioni, se è strutturale nella legislazione vigente: **da verificare**).
- **Condizione:** RA15 è di livello 2 e il suo perimetro va verificato. Se non regge, 02-C9 resta PILOTA.
- **Non si contano** i minori pagamenti di NASpI e ADI per chi trova lavoro prima.

**Chi guadagna e chi paga.**
- *Guadagnano* chi cerca lavoro, soprattutto chi è più lontano dal lavoro e chi riceve l'ADI; le imprese che cercano personale; i conti pubblici, con meno sussidi lunghi (non contato).
- *Pagano* le imprese che oggi usano incentivi all'assunzione senza effetto aggiuntivo, cioè che avrebbero assunto comunque. Al Sud il peso può essere maggiore: va verificato con i dati per territorio.

**Articolato normativo essenziale** (variante ESSENZIALE; disegno di legge, modifica del d.lgs. 150/2015)

> **Art. 1 (Nucleo minimo delle politiche attive).** 1. I servizi per l'impiego convocano entro trenta giorni dalla domanda le persone che ricevono la NASpI e le persone attivabili dei nuclei beneficiari dell'Assegno di inclusione, per la profilazione e il patto di servizio. 2. Le persone con profilo di maggiore distanza dal lavoro hanno diritto a un percorso intensivo di orientamento, formazione breve o tirocinio. 3. La profilazione e la presa in carico costituiscono livello essenziale delle prestazioni, definito con decreto del Ministro del lavoro previa intesa in Conferenza Stato-Regioni.
>
> **Art. 2 (Valutazione).** 1. L'INAPP valuta con metodo controfattuale gli effetti del percorso intensivo e pubblica i risultati ogni anno. 2. Dopo tre anni, se non si riscontra un effetto significativo sull'occupazione a dodici mesi, il decreto di cui all'articolo 1 rivede il percorso.
>
> **Art. 3 (Copertura).** 1. Agli oneri, pari a 50 milioni per il 2027, 150 milioni per il 2028 e 200 milioni per il 2029, si provvede con le risorse del Fondo sociale europeo Plus 2021-2027, previa riprogrammazione. 2. Agli oneri, pari a 200 milioni annui dal 2030, si provvede con la riduzione delle autorizzazioni di spesa per gli incentivi all'assunzione individuati come privi di effetto aggiuntivo dalla valutazione di cui alla misura RA15, per le sole assunzioni successive all'entrata in vigore.

**Rischi giuridici**
- **Art. 117 Cost.** Le politiche attive sono materia concorrente e i servizi per l'impiego sono regionali. Il livello essenziale è competenza statale (art. 117, c. 2, lett. m), ma standard e riparto richiedono l'intesa: l'esame costituzionale del progetto cita in materia la sent. 182/2026 (non nel registro verificato: **da verificare**).
- **Art. 81 Cost.** Le coperture una tantum (FSE+) non coprono il regime: dal 2030 serve RA15. La riduzione degli incentivi vale solo per le nuove assunzioni, per rispettare l'affidamento di chi li ha già ottenuti: per questo il gettito sale piano.
- **Art. 38 Cost. e condizionalità.** La profilazione è un diritto e una condizione per la prestazione. Le sanzioni restano quelle vigenti; nessun automatismo nuovo.
- **Regole UE.** FSE+ (regolamento (UE) 2021/1057): spesa ammissibile entro il 2029; serve la riprogrammazione con la Commissione. Ridurre incentivi all'assunzione non pone problemi di aiuti di Stato.

**Altri rischi e mitigazioni**
- *Effetti poco misurati in Italia:* valutazione controfattuale e revisione dopo 3 anni.
- *Differenze tra Regioni:* livello essenziale e cruscotto pubblico per Regione.
- *Resistenza di chi usa gli incentivi:* taglio solo sulle linee senza effetto dimostrato, con preavviso.

**Cronoprogramma**
- *Primi 100 giorni:* riprogrammazione FSE+ con le Regioni; bozza del livello essenziale; avvio della valutazione degli incentivi (RA15).
- *Entro 12 mesi:* legge; intesa in Conferenza; avvio della profilazione in 30 giorni.
- *Entro fine legislatura:* prima valutazione INAPP; dal 2030 copertura RA15.

**Indicatori**

| KPI | Base (dato, anno, fonte) | Obiettivo 3 anni | Obiettivo 5 anni |
|---|---|---|---|
| Persone con NASpI profilate entro 30 giorni | base da acquisire (monitoraggio GOL e INAPP) | 70% | 90% |
| Occupazione a 12 mesi di chi fa il percorso intensivo, rispetto al gruppo di confronto | non misurato, 2026 | misurato | +5 punti (se l'effetto non c'è, il percorso si rivede) |
| Tasso di occupazione 20-64 o 15-64 anni (stessa definizione di `confronto.md`) | 67,6%, UE 76,1% | +1 punto | +2 punti (contributo non isolabile) |

---

## 02-C10 — Gavetta garantita: apprendistato vero, primo lavoro con formazione, incentivi solo dove servono

*Aggiunta il 30 novembre 2026 dopo la ricerca sui giovani e il lavoro che cambia (`benchmark/giovani_lavoro.md`, con `benchmark/giovani_neet.md`, `giovani_ingresso_ai.md`, `giovani_cosa_funziona.md`; dati `dati/serie/02b_*`, `02c_*`, `02d_*`). Scelte politiche di chi guida il progetto: apprendistato duale fino a 60.000 contratti l'anno; incentivi all'assunzione dei giovani solo per chi era NEET e con un piano di formazione; primo lavoro con formazione per i NEET; un apprendista nella pubblica amministrazione ogni cinque posti non sostituiti dall'automazione (09-C11).*

**Problema in un dato.** Nel 2022 gli apprendisti erano 569.264, ma il 97,7% con il contratto professionalizzante, che prevede al massimo 120 ore di formazione pubblica, e solo circa uno su cinque l'ha fatta; gli apprendisti duali, che alternano scuola e lavoro, erano **11.775** (INAPP-INPS, XXII rapporto). Per ogni 1.000 dipendenti l'Italia ha **0,7** apprendisti duali, la Germania 26 e la Svizzera 49 (Eurostat e OCSE; sistemi diversi, confronto di ordine di grandezza; `02c_*`). Solo il **7,3%** degli under 25 è assunto a tempo indeterminato (INPS, Osservatorio sul precariato); il 54,4% dei giovani a termine non ha trovato un lavoro stabile, contro il 19,2% nella UE. Le imprese chiedono esperienza nell'**86%** delle assunzioni di laureati e diplomati ITS, ma solo il 16% forma affiancando un collega esperto (Unioncamere, Excelsior 2025). Se l'intelligenza artificiale fa i compiti semplici su cui un principiante impara, per l'impresa formare un giovane conviene ancora meno: negli Stati Uniti i 22-25enni nei lavori più esposti all'AI hanno il 19% di occupati in meno dei coetanei, un dato descrittivo e ancora discusso (Brynjolfsson, Chandar e Chen, 2026; `benchmark/giovani_ingresso_ai.md`).

**Soluzione.** Cinque interventi. 1) **Apprendistato che forma davvero**: l'apprendistato duale sale da 12.000 a **60.000** contratti l'anno, con la formazione pubblica garantita in ogni Regione, un tutor aziendale formato e pagato in parte dallo Stato, e l'aiuto all'impresa versato a rate e soprattutto al completamento del percorso. 2) **Primo lavoro con formazione**: per i NEET, 6-9 mesi di lavoro vero in impresa, ente o terzo settore, pagato in parte dallo Stato, con formazione certificata e una valutazione finale delle competenze; fino a **50.000** giovani l'anno. 3) **Incentivi solo dove servono**: gli sgravi per assumere i giovani valgono solo per chi era NEET da almeno sei mesi o non ha il diploma, e solo con un piano di formazione certificato. 4) **La pubblica amministrazione forma i giovani**: l'apprendistato nella PA diventa stabile, e per ogni cinque posti non sostituiti in base alla regola di 09-C11 si assume un apprendista under 30 con tutor; si paga con il risparmio certificato, prima della quota che va alle tasse. 5) **La gavetta nell'era dell'AI**: ogni trimestre si pubblicano le assunzioni dei giovani per professione ed esposizione all'AI, e un credito d'imposta sperimentale paga le ore che i lavoratori esperti dedicano ai nuovi assunti nelle imprese che introducono l'AI, con valutazione indipendente prima di estenderlo.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Apprendistato duale fino a 60.000 l'anno + primo lavoro con formazione per 50.000 NEET + incentivi mirati + apprendisti nella PA (dal risparmio di 09-C11) + monitoraggio e credito sperimentale per i tutor | 0,20 / 0,45 / 0,65 → 0,75 (2030) | 1 | SPESE_FISCALI 0,75; COESIONE_2127 (una tantum 2027-29) |
| ESSENZIALE | Apprendistato duale fino a 35.000 + primo lavoro per 25.000 NEET + incentivi mirati + apprendisti nella PA + monitoraggio | 0,10 / 0,25 / 0,35 → 0,37 (2030) | 0,5 | SPESE_FISCALI 0,37; COESIONE_2127 (una tantum 2027-29) |
| PILOTA | Apprendistato duale e primo lavoro in cinque Regioni (Nord, Centro, Sud) con valutazione indipendente + incentivi mirati + monitoraggio | 0,03 / 0,08 / 0,08 → 0,08 (2028) | 0,15 | SPESE_FISCALI 0,08 |

Costi stimati da GovernAI: apprendistato duale 0,35-0,45 miliardi a regime (formazione pubblica, tutor, aiuto al completamento); primo lavoro 0,30-0,35 (circa 6.000-8.000 euro per giovane, come il Kickstart britannico); monitoraggio 0,003; credito sperimentale per i tutor 0,02. Negli anni 2027-2029 il primo lavoro può usare il Fondo sociale europeo plus come spesa di programma. Gli incentivi mirati non sono contati come copertura nuova: la riduzione degli incentivi senza effetto è già nella copertura RA15, e una parte degli sgravi scade a fine 2027. Gli apprendisti nella PA non costano al bilancio: si pagano con il risparmio certificato di 09-C11, che non è contato come copertura.

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 4, 35 e 37 della Costituzione, la presente legge assicura a ogni giovane un percorso di ingresso nel lavoro che comprenda formazione e apprendimento sul lavoro, anche nei settori in cui l'automazione riduce le mansioni di ingresso.
>
> **Art. 2 (Apprendistato duale).** 1. Lo Stato concorre con le Regioni, previa intesa in Conferenza Stato-Regioni, al finanziamento dell'offerta formativa pubblica dell'apprendistato di primo e terzo livello di cui al decreto legislativo 15 giugno 2015, n. 81, con l'obiettivo di [60.000 / 35.000] nuovi contratti l'anno entro il 2030. 2. Al datore di lavoro che completa un percorso di apprendistato di primo livello è riconosciuto un contributo, erogato per una quota alla conclusione del percorso e per una quota alla conferma in servizio; il tutor aziendale formato ha diritto a ore retribuite dedicate, rimborsate in parte. Il contributo e il rimborso sono riconosciuti nei limiti delle risorse del fondo, con le modalità stabilite con decreto del Ministro del lavoro di concerto con il Ministro dell'economia, nel rispetto della disciplina europea sugli aiuti di Stato. 3. L'offerta formativa pubblica per l'apprendistato professionalizzante costituisce livello essenziale delle prestazioni ed è assicurata in tutte le Regioni, con il concorso del fondo di cui al comma 1 ripartito d'intesa in Conferenza Stato-Regioni.
>
> **Art. 3 (Primo lavoro con formazione).** 1. È istituito un programma per persone tra 18 e 29 anni che non studiano e non lavorano da almeno sei mesi: un contratto di lavoro a tempo determinato di [sei / nove] mesi ai sensi dell'articolo 19 del decreto legislativo 15 giugno 2015, n. 81, presso imprese, enti del terzo settore o, previa selezione pubblica ovvero avviamento ai sensi dell'articolo 16 della legge 28 febbraio 1987, n. 56, enti pubblici, con un piano di formazione certificato e la validazione finale delle competenze. 2. Lo Stato rimborsa al datore una quota del costo del lavoro, nei limiti delle risorse. La quota maggiore nei territori con più giovani che non studiano e non lavorano è concessa ai sensi delle disposizioni del regolamento di esenzione per categoria vigente sugli aiuti all'assunzione di lavoratori svantaggiati, ovvero del regolamento (UE) 2023/2831. 3. Il programma è attuato dai centri per l'impiego, sulla base di un accordo in Conferenza Stato-Regioni, in coordinamento con il programma GOL; la validazione delle competenze avviene ai sensi del decreto legislativo 16 gennaio 2013, n. 13, e valutato con metodo controfattuale.
>
> **Art. 4 (Incentivi mirati).** Gli esoneri contributivi per l'assunzione di giovani di cui all'articolo 1, commi 100 e seguenti, della legge 27 dicembre 2017, n. 205, e alle altre disposizioni indicate nell'allegato [da compilare], per le assunzioni effettuate dopo l'entrata in vigore della presente legge, spettano solo per l'assunzione di persone che non studiavano e non lavoravano da almeno sei mesi o prive di diploma, e solo con un piano di formazione certificato. Restano fermi gli incentivi per le persone con disabilità. Restano fermi i principi generali dell'articolo 31 del d.lgs. 150/2015.
>
> **Art. 5 (Apprendistato nelle pubbliche amministrazioni).** 1. Le pubbliche amministrazioni possono assumere con contratto di apprendistato di cui agli articoli 43, 44 e 45 del decreto legislativo 15 giugno 2015, n. 81, mediante procedure selettive pubbliche ai sensi dell'articolo 35 del decreto legislativo 30 marzo 2001, n. 165. Entro sei mesi è adottato il decreto di cui all'articolo 47, comma 6, del decreto legislativo n. 81 del 2015, che disciplina reclutamento, formazione, tutor e conferma in servizio; i contratti collettivi nazionali del lavoro pubblico ne definiscono gli aspetti di loro competenza. [Coordinare con l'articolo 3-ter del decreto-legge 22 aprile 2023, n. 44, e abrogarne le parti superate.] 2. Le amministrazioni soggette alla regola di non sostituzione di [09-C11] assumono un apprendista di età inferiore a trent'anni ogni cinque cessazioni non sostituite, con un tutor, secondo procedure selettive pubbliche. L'onere è computato nella certificazione del risparmio di [09-C11] prima della destinazione al Fondo per il dividendo dell'automazione. I posti sono previsti nel piano dei fabbisogni in funzioni diverse da quelle certificate come automatizzate, e le assunzioni sono effettuate dopo la certificazione e nei limiti del risparmio certificato.
>
> **Art. 6 (Monitoraggio e sperimentazione).** 1. INPS, ISTAT e Ministero del lavoro pubblicano ogni trimestre le assunzioni dei giovani per professione e per esposizione all'intelligenza artificiale. 2. In via sperimentale per i periodi d'imposta [2028, 2029 e 2030], alle imprese che nel periodo precedente hanno introdotto sistemi di intelligenza artificiale, come definiti dall'articolo 3, punto 1, del regolamento (UE) 2024/1689, è riconosciuto un credito d'imposta pari al [30] per cento del costo delle ore che lavoratori esperti dedicano all'affiancamento formativo, documentato in un piano, dei nuovi assunti sotto i trent'anni. Il limite di spesa è di [20] milioni annui. Il credito è utilizzabile solo in compensazione ed è concesso ai sensi delle disposizioni del regolamento di esenzione vigente sugli aiuti alla formazione o del regolamento (UE) 2023/2831. Con decreto sono stabilite le modalità di domanda e di controllo. La misura è valutata da un soggetto indipendente prima di ogni proroga.
>
> **Art. 7 (Copertura finanziaria).** Agli oneri, pari a [200 / 100 / 30] milioni per il 2027, [450 / 250 / 80] milioni per il 2028, [650 / 350 / 80] milioni per il 2029 e [750 / 370 / 80] milioni annui dal 2030, si provvede mediante corrispondente riduzione dell'accantonamento relativo al Ministero del lavoro del fondo speciale di parte corrente, alimentato in legge di bilancio con il riordino delle spese fiscali; negli anni 2027-2029 il programma dell'articolo 3 può essere cofinanziato dal Fondo sociale europeo plus, previa modifica dei programmi approvata dalla Commissione europea e con spese entro il 31 dicembre 2029; le corrispondenti risorse nazionali non utilizzate concorrono al miglioramento dei saldi. I contributi e i rimborsi di cui agli articoli 2 e 3 sono concessi nei limiti di spesa indicati; il Ministero monitora le domande e, raggiunto il limite, non ne accoglie di nuove.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; intesa con le Regioni sull'offerta formativa; bando per il primo lavoro con il Fondo sociale europeo plus | Ministero del lavoro, Ministero dell'istruzione e del merito, Regioni, INPS |
| 12 mesi | Primi 20.000 contratti di primo lavoro; tutor formati; incentivi mirati in vigore; primo rapporto trimestrale sulle assunzioni e l'AI | Centri per l'impiego, imprese, scuole e ITS |
| Fine legislatura | 60.000 apprendisti duali l'anno; valutazione controfattuale del primo lavoro e del credito per i tutor | INAPP, Banca d'Italia, Ufficio parlamentare di bilancio |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Nuovi contratti di apprendistato duale l'anno | 11.775 (2022, INAPP-INPS) | 35.000 | 60.000 |
| Occupati 1-3 anni dopo il diploma | 62,9% (2025, Eurostat; UE 77,2%) | 67% | 72% |
| Giovani a termine perché non hanno trovato un lavoro stabile | 54,4% (2025, Eurostat; UE 19,2%) | 45% | 35% |
| NEET tra 25 e 29 anni | 20,0% (2025, Eurostat; UE 14,8%) | 17% | 15% |

**Rischi e mitigazione.** Imprese che usano gli aiuti senza formare: aiuto pagato al completamento e alla conferma, controlli sulla formazione. Contratti che ci sarebbero stati comunque, come in Francia dove circa il 40% della spesa era evitabile: aiuto concentrato sull'apprendistato duale e sui NEET, valutazione controfattuale. Regioni senza offerta formativa: fondo nazionale e intesa. Apprendisti nella PA usati per coprire posti stabili: quota legata ai posti non sostituiti, posti fuori dalle funzioni automatizzate e procedure selettive pubbliche. *Controllo giuridico del 30 novembre 2026: serve l'intesa con le Regioni sulla formazione (Costituzione: «serve un passaggio prima»), fisco e diritto europeo condizionati (aiuti di Stato nel regolamento di esenzione o de minimis); le correzioni indispensabili sono recepite.*

---

## 02-C11 — Nessun giovane perso: andare a cercare chi ha smesso, giovani madri, servizio civile

*Aggiunta il 30 novembre 2026 dopo la ricerca sui giovani e il lavoro che cambia (`benchmark/giovani_lavoro.md`, con `benchmark/giovani_neet.md` e `giovani_cosa_funziona.md`). Scelte politiche di chi guida il progetto: ricerca attiva e sportello unico per i giovani, percorso per le giovani madri, servizio civile più grande.*

**Problema in un dato.** I NEET tra 15 e 29 anni sono scesi dal 26,2% del 2014 al **13,3%** del 2025 (UE 11,0%), circa 1,2 milioni di giovani; tra 25 e 29 anni sono il **20,0%** (UE 14,8%), tra le donne della stessa età il **24,9%**, soprattutto perché non cercano lavoro (Eurostat edat_lfse_20; `02b_*`). Il **5,0%** dei giovani non cerca lavoro ma vorrebbe lavorare, circa 450.000 persone (UE 2,7%), e più di uno su due è ancora NEET dopo un anno. Le giovani straniere sono NEET nel 34,8% dei casi, e quasi sei su dieci sono madri (ISTAT). Prima di Garanzia Giovani solo il 38% dei NEET era conosciuto dai servizi per l'impiego (Corte dei conti europea, 2017); a sei mesi lavora il 43% dei giovani più svantaggiati contro il 75% dei meno svantaggiati. La strategia europea da 500 milioni per andare a cercare i NEET non è mai partita ed è scesa a 150 milioni (Corte dei conti europea, relazione 15/2026).

**Soluzione.** Tre interventi. 1) **Andare a cercare chi ha smesso**: con i dati di scuola, INPS e servizi sociali, operatori di strada e dei servizi contattano i giovani che non studiano e non lavorano da più di sei mesi; in ogni città sopra 50.000 abitanti e in ogni ambito sociale c'è uno **sportello unico per i giovani**, sul modello finlandese, dove nello stesso posto ci sono lavoro, studio, salute mentale, casa e servizi sociali; per chi ha problemi di salute mentale c'è l'affiancamento individuale nella ricerca del lavoro, il metodo con le prove migliori. 2) **Giovani madri**: per le madri sotto i 30 anni che non studiano e non lavorano, e per i padri che crescono da soli i figli, priorità al nido, formazione pagata con orari compatibili e un percorso verso il lavoro o il diploma. 3) **Servizio civile più grande**: **20.000** posti in più l'anno, riservati in parte ai NEET, con certificazione delle competenze e aggancio al primo lavoro di 02-C10.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Ricerca attiva e sportelli unici + percorso per le giovani madri + 20.000 posti di servizio civile in più | 0,15 / 0,35 / 0,45 → 0,45 (2029) | 1 | SPESE_FISCALI 0,45; COESIONE_2127 (una tantum 2027-29) |
| ESSENZIALE | Ricerca attiva e sportelli unici nelle Regioni con più NEET + 10.000 posti di servizio civile in più | 0,08 / 0,18 / 0,22 → 0,22 (2029) | 0,5 | SPESE_FISCALI 0,22; COESIONE_2127 (una tantum 2027-29) |
| PILOTA | Sportelli unici in 10 città, con avvio a fasi estratte a sorte per valutarne l'effetto, e percorso per le giovani madri in tre Regioni | 0,02 / 0,05 / 0,05 → 0,05 (2028) | 0,15 | SPESE_FISCALI 0,05 |

Costi stimati da GovernAI: ricerca attiva e sportelli 0,15-0,20 miliardi; giovani madri 0,10-0,20 (il nido è in 02-C2); servizio civile circa 7.500 euro per posto, 0,15 per 20.000 posti. Negli anni 2027-2029 la ricerca attiva può usare i 150 milioni del Fondo sociale europeo plus rimasti per i NEET.

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 3, 4, 31 e 37 della Costituzione, la presente legge assicura che nessun giovane che non studia e non lavora resti senza un contatto e un'offerta dei servizi pubblici.
>
> **Art. 2 (Ricerca attiva e sportelli unici).** 1. La ricerca attiva dei giovani tra 15 e 29 anni che non studiano e non lavorano da più di sei mesi e un punto di accesso unico per i giovani in ogni ambito territoriale sociale, con servizi per il lavoro, l'istruzione, la salute mentale, la casa e i servizi sociali, costituiscono livello essenziale delle prestazioni sociali. Gli standard, il riparto delle risorse e il cronoprogramma sono definiti con intesa in Conferenza unificata; le Regioni e i Comuni scelgono il modello organizzativo. 2. Per individuare i giovani da contattare, l'anagrafe nazionale degli studenti, il sistema delle comunicazioni obbligatorie e il Sistema informativo unitario dei servizi sociali forniscono ai soggetti di cui al comma 1 esclusivamente l'indicazione che la persona non risulta in istruzione, formazione o lavoro da più di sei mesi e i suoi recapiti. Non sono comunicati dati relativi alla salute, alla disabilità o al tipo di prestazione ricevuta. I dati sono conservati per non più di dodici mesi e non producono conseguenze diverse dall'offerta di servizi; la persona può chiedere di non essere più contattata. Per i minorenni il contatto avviene tramite la scuola e la famiglia, in coordinamento con gli obblighi del decreto legislativo 15 aprile 2005, n. 76. Le modalità sono stabilite con decreto del Ministro del lavoro e delle politiche sociali, di concerto con il Ministro dell'istruzione e del merito, previa valutazione d'impatto e sentito il Garante per la protezione dei dati personali. Non sono utilizzati sistemi di intelligenza artificiale per selezionare le persone da contattare. 3. Per i giovani con disturbi psichici è assicurato l'affiancamento individuale nell'inserimento lavorativo, in collegamento con i dipartimenti di salute mentale, con l'adesione della persona.
>
> **Art. 3 (Giovani madri).** 1. Le madri, e i padri che hanno da soli la cura dei figli, di età inferiore a trent'anni che non studiano e non lavorano hanno diritto a un percorso di formazione o di istruzione con orari compatibili, sostenuto da un'indennità di frequenza nella misura e nei limiti stabiliti con decreto. 2. La priorità dei loro figli nell'accesso ai servizi educativi per l'infanzia costituisce criterio di riparto del fondo per il sistema integrato di educazione e istruzione di cui al decreto legislativo 13 aprile 2017, n. 65, ed è attuata dai Comuni secondo i propri regolamenti. 3. Il percorso è aperto alle persone straniere regolarmente soggiornanti alle stesse condizioni.
>
> **Art. 4 (Servizio civile).** La dotazione del Fondo nazionale per il servizio civile di cui all'articolo 19 della legge 8 luglio 1998, n. 230, è incrementata per finanziare [20.000 / 10.000] posti in più l'anno nella programmazione del servizio civile universale; una quota è riservata a giovani che non studiano e non lavorano, nell'ambito delle riserve per i giovani con minori opportunità; le competenze acquisite sono certificate e danno priorità nel programma di primo lavoro con formazione.
>
> **Art. 5 (Valutazione).** Gli sportelli unici sono avviati per fasi, in ordine estratto a sorte tra i territori ammissibili, per consentire una valutazione controfattuale indipendente dopo tre anni. L'estrazione è pubblica e stratificata per Regione; l'ultimo territorio è avviato entro trentasei mesi dal primo.
>
> **Art. 6 (Copertura finanziaria).** Agli oneri, pari a [150 / 80 / 20] milioni per il 2027, [350 / 180 / 50] milioni per il 2028 e [450 / 220 / 50] milioni annui dal 2029, si provvede mediante corrispondente riduzione dell'accantonamento del fondo speciale di parte corrente, alimentato in legge di bilancio con il riordino delle spese fiscali; negli anni 2027-2029 la ricerca attiva può essere cofinanziata dal Fondo sociale europeo plus, previo adeguamento del programma che ne contiene le risorse e con spese entro il 31 dicembre 2029. Gli oneri dell'indennità di cui all'articolo 3 sono valutati e sono soggetti al monitoraggio di cui all'articolo 17, commi 12 e seguenti, della legge 31 dicembre 2009, n. 196.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; intesa con Regioni e Comuni; estrazione dell'ordine di avvio degli sportelli | Ministero del lavoro, Dipartimento per le politiche giovanili, Regioni |
| 12 mesi | Primi sportelli unici e squadre di ricerca attiva; bando del servizio civile con i posti in più; percorsi per le giovani madri | Comuni, centri per l'impiego, servizi sociali e sanitari |
| Fine legislatura | Sportelli in tutti gli ambiti; valutazione controfattuale | INAPP, ISTAT, valutatore indipendente |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| NEET tra 15 e 29 anni | 13,3% (2025, Eurostat; UE 11,0%) | 12,0% | 11,0% |
| Giovani che non cercano lavoro ma vorrebbero lavorare | 5,0% (2025, Eurostat; UE 2,7%) | 4,0% | 3,0% |
| Giovani donne NEET tra 25 e 29 anni | 24,9% (2025, Eurostat) | 21% | 18% |
| NEET ancora NEET dopo un anno | 52,3% (2024-2025, ISTAT) | 45% | 40% |

**Rischi e mitigazione.** Contatti percepiti come controllo: offerta volontaria, nessuna conseguenza sui sussidi, dati usati solo per offrire servizi. Sportelli che si aggiungono ai servizi esistenti senza coordinarli: un solo punto di accesso con operatori dei servizi già esistenti. Servizio civile usato come lavoro a basso costo: progetti con formazione certificata e controlli. Prove deboli sugli inattivi: avvio a fasi e valutazione controfattuale prima di estendere. Dati personali: solo l'indicazione «fermo da sei mesi» e i recapiti, conservati al massimo dodici mesi, nessun dato su salute o prestazioni, nessuna AI per scegliere chi contattare. *Controllo giuridico del 30 novembre 2026: servono le intese con Regioni e Comuni (Costituzione: «serve un passaggio prima»), fisco e diritto europeo condizionati; le correzioni indispensabili sono recepite.*

---

## 02-C12 — Contratti in tempo, appalti che pagano il contratto, tirocini che formano

*Aggiunta il 30 novembre 2026 dopo la ricerca sull'equità del lavoro (`benchmark/lavoro_equita.md`, con `benchmark/lavoro_salari.md`, `lavoro_territori.md`, `lavoro_gruppi.md`; dati `dati/serie/02e_*`, `02f_*`, `02g_*`). Scelte politiche di chi guida il progetto: estendere l'anticipo automatico anche ai contratti già scaduti e dare gli sgravi fiscali sugli aumenti solo a chi rinnova in tempo; nelle gare e negli accreditamenti pubblici, tariffe che seguono i rinnovi del contratto principale; tirocini pagati almeno 500 euro da chi ospita, con limiti nei lavori non qualificati. Completa la legge «Primo Maggio» (DL 62/2026), che ha già reso minimo obbligatorio nel privato il trattamento del contratto più rappresentativo, e la proposta 02-C1, che va aggiornata per non ripetere ciò che è già legge.*

**Problema in un dato.**
- **Salari reali.** Nel 2025 il salario reale per dipendente a tempo pieno è al 94,1% del 2019, contro 100 nella media UE e 102,7 in Spagna (Eurostat).
- **Rinnovi in ritardo.** A settembre 2026 aspettano il rinnovo del contratto 2,5 milioni di dipendenti, in media 20,4 mesi nel privato e 23,7 nei servizi. L'86% dei rinnovi 2020-2025 è arrivato almeno tre mesi dopo la scadenza (ISTAT).
- **Appalti pubblici.** Il contratto delle cooperative sociali, pagate in gran parte da Comuni e ASL, è scaduto a dicembre 2025. Nelle gare la revisione dei prezzi segue indici generali, non i rinnovi dei contratti.
- **Tirocini.** Nel 2023 sono stati avviati 281.000 tirocini extracurricolari. In quelli per i lavori non qualificati solo il 31% porta a un lavoro entro sei mesi, e l'indennità minima regionale è ancora di 300 euro (ANPAL-INAPP).

**Soluzione.** Quattro interventi: contratti rinnovati in tempo, appalti pubblici che pagano il contratto, tirocini che formano e una mappa pubblica delle paghe.
1. **Contratti rinnovati in tempo.** L'anticipo automatico previsto dal DL 62/2026 per i contratti scaduti vale, da quando entra in vigore la nuova legge e senza arretrati, anche per quelli che erano già scaduti; si ripete ogni 12 mesi di attesa, per al massimo due volte, e viene assorbito dal rinnovo; le parti possono decidere regole diverse. Le agevolazioni fiscali sugli aumenti dei contratti nazionali firmati dopo la legge valgono solo per i rinnovi arrivati entro 9 mesi dalla scadenza.
2. **Appalti che pagano il contratto.** Negli appalti e negli accreditamenti di servizi con molto lavoro (pulizie, vigilanza, mense, servizi sociali e di cura), la parte di costo del lavoro della tariffa si aggiorna da sola con gli aumenti del contratto principale. Se un appaltatore o un subappaltatore non paga il contratto, la stazione appaltante trattiene i pagamenti e paga direttamente i lavoratori. Le stazioni appaltanti pubblicano il contratto applicato da appaltatori e subappaltatori.
3. **Tirocini che formano.** Indennità minima nazionale di 500 euro al mese, pagata da chi ospita. Nei lavori non qualificati il tirocinio è ammesso solo per persone svantaggiate o con un progetto certificato. C'è un tetto di tirocinanti per dipendente, e nessun tirocinio dopo un lavoro nella stessa mansione.
4. **Mappa pubblica delle paghe.** INPS, ISTAT e CNEL pubblicano ogni anno la paga oraria e la quota di dipendenti pagati sotto il contratto principale, per provincia e settore. Le anomalie diventano liste di controllo per l'Ispettorato.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Tutti e quattro gli interventi | 0,005 / 0,06 / 0,11 → 0,11 (2029) | 1 | RIALLOCAZIONE 0,06; SPESE_FISCALI 0,05 |
| ESSENZIALE | Tariffe che seguono i rinnovi solo per i servizi sociali e di cura accreditati; il resto invariato | 0,005 / 0,04 / 0,07 → 0,07 (2029) | 0,7 | RIALLOCAZIONE 0,04; SPESE_FISCALI 0,03 |
| ZERO | Anticipo esteso, agevolazioni solo per i rinnovi puntuali, responsabilità solidale, tirocini, mappa; tariffe invariate | 0,002 / 0,002 / 0,002 → 0,002 | 0,4 | RIALLOCAZIONE 0,002 |

**Costi stimati da GovernAI.**
- **Tariffe che seguono i rinnovi:** circa 0,1 miliardi l'anno a regime per Comuni, ASL e Stato. Il calcolo è grezzo: un rinnovo del 5% sui due terzi pagati dal pubblico di un monte salari delle cooperative sociali di 8-9 miliardi. Per pulizie e vigilanza manca il dato. Non è un costo nuovo: è il costo dei rinnovi che oggi ricade su chi lavora.
- **Tirocini:** costo pubblico quasi nullo, salvo quelli pagati con i fondi europei per le politiche attive.
- **Mappa pubblica delle paghe:** 1-2 milioni.
- **Agevolazioni solo per chi rinnova in tempo:** fanno risparmiare 0-0,1 miliardi, una stima molto incerta (copertura SF29).

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 3, 36 e 39 della Costituzione, la presente legge favorisce il rinnovo tempestivo dei contratti collettivi, assicura che la spesa pubblica per servizi riconosca i trattamenti dei contratti di riferimento e garantisce che il tirocinio sia formazione e non lavoro sottopagato.
>
> **Art. 2 (Contratti rinnovati in tempo).** 1. All'articolo 10 del decreto-legge [data] 2026, n. 62, convertito, con modificazioni, dalla legge [data] 2026, n. 112, sono apportate le seguenti modificazioni: a) l'anticipo spetta, per i periodi di paga successivi alla data di entrata in vigore della presente legge, anche ai lavoratori ai quali si applicano contratti collettivi scaduti prima della data di entrata in vigore del decreto-legge [se non già previsto, da verificare]; b) l'anticipo è riconosciuto per ogni periodo di dodici mesi di vacanza contrattuale, fino a un massimo di [due] periodi, ed è assorbito dagli aumenti del rinnovo; c) le parti firmatarie possono stabilire con accordo una diversa disciplina dell'anticipo. 2. I regimi di imposizione sostitutiva sugli incrementi retributivi previsti dai rinnovi dei contratti collettivi nazionali sottoscritti dopo la data di entrata in vigore della presente legge si applicano ai contratti rinnovati entro nove mesi dalla scadenza della parte economica; per i rinnovi successivi si applicano dal periodo di paga successivo al nono mese dal rinnovo. Il CNEL pubblica l'elenco dei contratti rinnovati entro il termine. Restano fermi i regimi sui premi di risultato di cui all'articolo 1, commi 182 e seguenti, della legge 28 dicembre 2015, n. 208.
>
> **Art. 3 (Appalti e accreditamenti).** 1. All'articolo 60 del codice dei contratti pubblici di cui al decreto legislativo 31 marzo 2023, n. 36, è aggiunto il seguente comma: "Nei contratti di servizi ad alta intensità di manodopera, i documenti di gara delle procedure avviate dopo la data di entrata in vigore della presente disposizione prevedono una clausola di revisione per cui la quota del corrispettivo riferita al costo del lavoro, determinata sulla base delle tabelle di cui all'articolo 41, comma 13, è adeguata agli incrementi del contratto collettivo di cui all'articolo 11 dalla data di decorrenza degli stessi." 1-bis. Per gli accordi di accreditamento dei servizi sociali e sociosanitari, i criteri di adeguamento delle tariffe agli incrementi contrattuali e il riparto delle relative risorse sono definiti con intesa in Conferenza unificata. 2. All'articolo 11, comma 6, del codice dei contratti pubblici, l'intervento sostitutivo della stazione appaltante si applica anche alle differenze retributive accertate dall'Ispettorato del lavoro rispetto al contratto collettivo indicato negli atti di gara, per i dipendenti dell'appaltatore e dei subappaltatori [verificare la formulazione vigente]. 3. Le stazioni appaltanti pubblicano nella Banca dati nazionale dei contratti pubblici il contratto collettivo e il relativo codice applicati da appaltatori e subappaltatori.
>
> **Art. 4 (Tirocini).** All'articolo 1, comma 721, della legge 30 dicembre 2021, n. 234 [verificare il comma], le linee guida da adottare con accordo in Conferenza Stato-Regioni prevedono altresì: un'indennità minima di [500] euro mensili a carico del soggetto ospitante; il divieto di tirocini extracurricolari nelle professioni non qualificate, salvo per persone svantaggiate o con progetto formativo certificato; un limite al numero di tirocinanti in rapporto ai dipendenti; il divieto di tirocinio per mansioni già svolte con un rapporto di lavoro con lo stesso soggetto.
>
> **Art. 5 (Mappa delle retribuzioni).** L'INPS, l'ISTAT e il CNEL, nell'ambito delle attività dell'articolo 9 del decreto-legge n. 62 del 2026, pubblicano ogni anno per provincia e settore la retribuzione oraria e la quota di dipendenti con trattamento inferiore a quello del contratto di riferimento; l'Ispettorato nazionale del lavoro ne tiene conto nella programmazione della vigilanza.
>
> **Art. 6 (Copertura finanziaria).** Agli oneri dell'articolo 3, pari a [60] milioni per il 2028 e [110] milioni annui dal 2029, si provvede mediante corrispondente riduzione dell'accantonamento del fondo speciale di parte corrente dello stato di previsione del Ministero dell'economia e delle finanze, alimentato in legge di bilancio con misure indicate e quantificate; le risorse destinate agli enti territoriali sono ripartite con l'intesa di cui all'articolo 3, comma 1-bis. Le maggiori entrate eventualmente derivanti dall'articolo 2, comma 2, accertate a consuntivo, riducono l'accantonamento negli anni successivi. Gli oneri sono soggetti al monitoraggio di cui all'articolo 17, commi 12 e seguenti, della legge 31 dicembre 2009, n. 196.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; norma sull'anticipo; avvio dell'intesa sui tirocini | Ministero del lavoro, MEF, Conferenza Stato-Regioni |
| 12 mesi | Tariffe agganciate ai rinnovi nelle nuove gare e negli accreditamenti; prima mappa delle retribuzioni | ANAC, Regioni, Comuni, INPS, ISTAT, CNEL |
| Fine legislatura | Valutazione: tempi di rinnovo, retribuzioni negli appalti, esiti dei tirocini | INAPP, Banca d'Italia, valutatore indipendente |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Attesa media del rinnovo nel settore privato | 20,4 mesi (settembre 2026) | 12 mesi | 9 mesi |
| Rinnovi arrivati almeno tre mesi dopo la scadenza | 86% (2020-2025) | 60% | 40% |
| Tirocini nelle professioni non qualificate che portano a un lavoro entro sei mesi | 30,9% (2023) | 40% | 50% |
| Salario reale per dipendente rispetto al 2019 | 94,1 (2025) | 97 | 100 |

**Rischi e mitigazione.**
- **Autonomia delle parti sociali:** l'anticipo è un acconto assorbito dal rinnovo e le agevolazioni sono un incentivo, non un obbligo.
- **Tariffe più alte con meno servizi a parità di spesa:** priorità nei riparti dei fondi sociali e sanitari e monitoraggio.
- **Meno tirocini:** è l'obiettivo nei lavori non qualificati; chi è lontano dal lavoro ha il primo lavoro con formazione di 02-C10.
*Controllo giuridico del 30 novembre 2026: serve un passaggio prima (intesa con le Regioni sulle tariffe dei servizi accreditati e sui tirocini), fisco e diritto UE con condizioni. L'anticipo vale senza arretrati, con un tetto e la possibilità per le parti di decidere diversamente; lo sconto fiscale legato ai rinnovi in tempo vale solo per i rinnovi firmati dopo la legge e non tocca i premi di produttività aziendali; l'aggancio delle tariffe vale solo per le gare nuove; la copertura è il fondo speciale. Le leggi del 2026 citate vanno verificate sul testo ufficiale. Le correzioni sono recepite.*

---

## 02-C13 — Lavoro alla pari: madri che non devono lasciare, controlli dove serve, sicurezza che morde, stranieri al loro livello

*Aggiunta il 30 novembre 2026 dopo la ricerca sull'equità del lavoro (`benchmark/lavoro_equita.md`, con `benchmark/lavoro_gruppi.md`, `lavoro_territori.md`, `lavoro_salari.md`; dati `dati/serie/02e_*`, `02f_*`, `02g_*`). Scelte politiche di chi guida il progetto: per i genitori, un diritto a chiedere orari ridotti o flessibili con rifiuto motivato e la convocazione del datore quando una dimissione cita un rifiuto; priorità sulle ore aggiuntive per chi è in part-time non scelto. Le altre misure sono regole e uso migliore del personale esistente, con costi bassi. Non rifà il nido e il congedo dei padri (02-C2), la disabilità (02-C5), le politiche attive (02-C9) e i giovani (02-C10, 02-C11).*

**Problema in un dato.**
- **Madri.** Lavora il 57,8% delle madri tra 25 e 49 anni con un figlio sotto i 6 anni, contro il 92,7% dei padri. Tra le madri con al massimo la licenza media lavora solo il 26,1%. Nel 2025 si sono dimesse 40.628 madri: il 46% indica la mancanza di servizi, e circa 1.700 dicono che il datore ha rifiutato il part-time o il cambio di orario. Il 46,6% del part-time femminile non è scelto, contro il 16,9% nella UE (INL, Eurostat).
- **Dove abiti.** In Campania, Sicilia e Calabria lavora meno del 38% delle donne tra 20 e 64 anni, contro il 71,3% nella UE: sono tra le ultime regioni d'Europa. In 27 province su 107 lavora meno della metà delle donne (Eurostat, ISTAT).
- **Sicurezza.** I lavoratori nati all'estero sono il 22,9% dei morti sul lavoro, contro il 15% del 2021. Al Sud gli infortuni mortali denunciati sono 6,7 ogni 100.000 occupati, contro 5,0 al Centro-Nord, ma gli infortuni non mortali denunciati sono molto meno: segno che molti non vengono denunciati. Nel primo anno la patente a crediti nei cantieri è stata sospesa 6 volte, in un anno con 175 morti nell'edilizia (INAIL, INL).
- **Ispezioni.** Le ispezioni trovano irregolarità nel 74% dei casi, ma gli ispettori sono 4.366, 219 meno di un anno prima, e circa 900 lavorano almeno in parte in ufficio. In Lombardia ci sono 35 ispezioni ogni 10.000 dipendenti, in Basilicata 224 (Corte dei conti, INL).
- **Stranieri.** Il 59,5% dei laureati extra UE fa un lavoro che non richiede la laurea, contro il 19,3% degli italiani. Il 25,9% degli stranieri che lavorano è povero. In un test nel Veneto il 16% dei curriculum con nome italiano ha ricevuto risposta, il 5% di quelli con nome nordafricano (Eurostat, studi italiani).

**Soluzione.** Cinque interventi: madri che non devono lasciare il lavoro, divari di paga visibili, controlli dove servono, sicurezza che morde e lavoratori stranieri al loro livello.
1. **Madri che non devono lasciare.**
   - I genitori di figli fino a 12 anni hanno diritto a chiedere un orario ridotto o flessibile, e il datore risponde per iscritto entro 30 giorni motivando un eventuale rifiuto.
   - Se nella convalida delle dimissioni la madre o il padre indica un rifiuto di part-time o di orario, l'Ispettorato convoca il datore per una conciliazione prima che la dimissione diventi definitiva.
   - Chi è in part-time non scelto ha la precedenza sulle ore aggiuntive e sui posti a tempo pieno.
2. **Divari di paga visibili.** L'INPS calcola ogni anno, con i dati che ha già, il divario di paga tra donne e uomini di ogni impresa con almeno 50 dipendenti e lo comunica all'impresa, per attuare la direttiva europea sulla trasparenza delle retribuzioni (d.lgs. 96/2026). Lo sgravio per la certificazione di parità resta solo dove il divario si riduce davvero.
3. **Controlli dove serve.**
   - Circa 600 amministrativi passano all'Ispettorato da altri ministeri, così gli ispettori che oggi lavorano in ufficio tornano a ispezionare.
   - I nuovi ispettori vengono distribuiti con una formula pubblica di rischio.
   - Le ispezioni sono per il 90% mirate sul rischio e per il 10% a campione casuale, per misurare l'irregolarità vera.
   - Ogni anno si fanno test di discriminazione nelle assunzioni per origine, maternità ed età, con i risultati pubblici.
4. **Sicurezza che morde.**
   - Dopo un infortunio mortale con violazioni accertate, la patente a crediti è sospesa subito.
   - La responsabilità solidale sulla sicurezza si estende ai subappalti della logistica, delle pulizie e della manifattura.
   - L'INAIL confronta i certificati medici di infortunio con le denunce dei datori: dove la denuncia manca, scatta un controllo.
   - L'INAIL pubblica i morti ogni 100.000 occupati per paese di nascita, età e provincia.
5. **Stranieri al loro livello.**
   - I titoli di studio esteri vengono riconosciuti entro 90 giorni.
   - Si pubblicano i dati su quante quote del decreto flussi diventano davvero contratti, con una corsia veloce per i datori in regola.
   - Chi fa da intermediario per il lavoro stagionale deve essere autorizzato come le agenzie per il lavoro, con costi a suo carico.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Tutti e cinque gli interventi | 0,02 / 0,05 / 0,05 → 0,05 (2028) | 1 | RIALLOCAZIONE 0,05 |
| ESSENZIALE | Madri, divari di paga, controlli dove serve, sicurezza; senza controllo dei certificati di infortunio e senza nuove regole per gli intermediari | 0,01 / 0,03 / 0,03 → 0,03 (2028) | 0,7 | RIALLOCAZIONE 0,03 |
| ZERO | Diritto a chiedere orari con rifiuto motivato, conciliazione sulle dimissioni, precedenza sulle ore, sospensione della patente dopo un infortunio mortale, dati pubblici su infortuni e decreto flussi | 0,003 / 0,003 / 0,003 → 0,003 | 0,35 | RIALLOCAZIONE 0,003 |

**Costi stimati da GovernAI:**
- trasferimento di amministrativi all'Ispettorato: 0-25 milioni, con profili liberati da altre amministrazioni;
- divari di paga calcolati dall'INPS: 2-3 milioni;
- test di discriminazione: 3-6 milioni;
- confronto tra certificati di infortunio e denunce: 5-15 milioni una tantum, poi 1-3 l'anno;
- riconoscimento dei titoli: 5-10 milioni;
- autorizzazione degli intermediari: pagata da chi la chiede.

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 3, 4, 35, 37 e 41 della Costituzione, la presente legge riduce le disuguaglianze nell'accesso e nella permanenza al lavoro legate al genere, alla genitorialità, all'origine e al territorio, e rafforza la tutela della salute e sicurezza.
>
> **Art. 2 (Orari per i genitori).** 1. All'articolo 8 del decreto legislativo 15 giugno 2015, n. 81, dopo il comma 5 è inserito il seguente: "5-bis. I lavoratori genitori di figli fino a dodici anni hanno diritto di chiedere la trasformazione del rapporto a tempo parziale o forme di orario flessibile, compreso il lavoro agile di cui all'articolo 18 della legge 22 maggio 2017, n. 81. Il datore di lavoro risponde per iscritto entro trenta giorni; l'eventuale rifiuto è motivato con riferimento a esigenze organizzative specifiche. Alla scadenza dell'accordo il lavoratore ha diritto di tornare all'orario precedente. La richiesta non può essere causa di trattamenti sfavorevoli né di licenziamento." 2. Quando nella convalida delle dimissioni il lavoratore genitore indica tra le cause il rifiuto di una richiesta di cui al comma 1, l'Ispettorato territoriale, con il consenso del lavoratore, convoca le parti per un tentativo di conciliazione entro quindici giorni; in tal caso l'efficacia della convalida di cui all'articolo 55, comma 4, del decreto legislativo 26 marzo 2001, n. 151, è sospesa e il lavoratore può revocare le dimissioni fino alla conclusione del tentativo. 3. All'articolo 8, comma 6, del decreto legislativo 15 giugno 2015, n. 81, il diritto di precedenza nelle assunzioni a tempo pieno per mansioni equivalenti è esteso a tutti i lavoratori a tempo parziale, anche nell'assegnazione di ore supplementari, fermo l'articolo 10 del decreto legislativo 27 giugno 2022, n. 104.
>
> **Art. 3 (Divari di retribuzione).** Ai fini del decreto legislativo n. 96 del 2026, l'INPS calcola ogni anno, sulla base dei flussi retributivi, il divario retributivo di genere di ciascun datore di lavoro con almeno cinquanta dipendenti e lo comunica al datore e alle rappresentanze. L'esonero contributivo per la certificazione della parità di genere spetta se il divario non aumenta.
>
> **Art. 4 (Vigilanza).** 1. L'Ispettorato nazionale del lavoro programma la vigilanza con una quota non superiore al 90 per cento di accessi selezionati in base al rischio e una quota di almeno il 10 per cento estratta a campione, e pubblica ogni anno i risultati per regione. 2. Al personale ispettivo è assegnato personale amministrativo proveniente da altre amministrazioni mediante mobilità, nei limiti delle facoltà assunzionali esistenti. 3. L'Ispettorato e l'Ufficio nazionale antidiscriminazioni razziali svolgono ogni anno test di discriminazione nelle procedure di selezione.
>
> **Art. 5 (Sicurezza).** 1. All'articolo 27, comma 8, del decreto legislativo 9 aprile 2008, n. 81, la facoltà di sospensione cautelare della patente in caso di infortunio mortale è sostituita da un obbligo, salvo che l'Ispettorato, sentita l'impresa, motivi l'assenza di rischio per la prosecuzione dell'attività; contro il provvedimento è ammesso ricorso [verificare la formulazione vigente del comma 8]. 2. All'articolo 26, comma 4, del decreto legislativo n. 81 del 2008, la responsabilità solidale del committente si estende espressamente ai subappalti nei settori della logistica, dei servizi di pulizia e della manifattura. 3. L'INAIL confronta i certificati medici di infortunio ricevuti ai sensi dell'articolo 53 del decreto del Presidente della Repubblica 30 giugno 1965, n. 1124, con le denunce dei datori di lavoro e segnala all'Ispettorato i casi di mancata denuncia. L'eventuale uso dei dati dei pronto soccorso regionali è disciplinato con regolamento adottato ai sensi dell'articolo 2-sexies del decreto legislativo 30 giugno 2003, n. 196, sentito il Garante per la protezione dei dati personali e previa valutazione d'impatto. L'INAIL pubblica ogni anno gli infortuni ogni 100.000 occupati per paese di nascita, età e provincia.
>
> **Art. 6 (Lavoratori stranieri).** 1. I procedimenti di riconoscimento dei titoli professionali conseguiti all'estero di cui al decreto legislativo 9 novembre 2007, n. 206, e al decreto del Presidente della Repubblica 31 agosto 1999, n. 394, e i procedimenti di riconoscimento dei titoli di studio ai sensi della legge 11 luglio 2002, n. 148, si concludono entro novanta giorni dalla presentazione della domanda completa, fermi i termini più brevi previsti dal diritto dell'Unione europea. 2. Il Ministero del lavoro pubblica ogni anno, per provincia e settore, il numero di nulla osta e di contratti di soggiorno effettivamente stipulati rispetto alle quote del decreto flussi. 3. Agli articoli 4 e 5 del decreto legislativo 10 settembre 2003, n. 276, sono aggiunti requisiti specifici per i soggetti che svolgono attività di ricerca, selezione e intermediazione di lavoratori stagionali, anche reclutati all'estero, con criteri non discriminatori e proporzionati e senza obbligo di sede in Italia per gli operatori stabiliti in un altro Stato membro. Gli oneri del procedimento sono a carico dei richiedenti e non possono essere posti a carico dei lavoratori, ai sensi dell'articolo 11 del medesimo decreto.
>
> **Art. 7 (Copertura finanziaria).** Agli oneri, pari a [20] milioni per il 2027 e [50] milioni annui dal 2028, si provvede mediante corrispondente riduzione delle autorizzazioni di spesa per il funzionamento delle amministrazioni centrali indicate, per capitolo e per anno, nell'allegato.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; piano di mobilità verso l'Ispettorato; formula di rischio per la vigilanza | Ministero del lavoro, INL, Funzione pubblica |
| 12 mesi | Primi divari di paga calcolati dall'INPS; prime conciliazioni sulle dimissioni; primo confronto tra certificati di infortunio e denunce | INPS, INL, INAIL, Regioni |
| Fine legislatura | Valutazione: dimissioni delle madri, divari di paga, infortuni nascosti, tempi del riconoscimento dei titoli | INAPP, ISTAT, valutatore indipendente |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Dimissioni convalidate di madri | 40.628 (2025) | 34.000 | 28.000 |
| Part-time femminile non scelto | 46,6% (2025) | 40% | 33% |
| Province con occupazione femminile 20-64 sotto il 50% | 27 su 107 (2025) | 22 | 15 |
| Morti sul lavoro dei nati all'estero ogni 100.000 occupati | circa 6,3 (stima GovernAI, 2025) | 5,0 | 4,0 |
| Laureati extra UE in lavori che non richiedono la laurea | 59,5% (2025) | 50% | 40% |

**Rischi e mitigazione.**
- **Imprese piccole che non riescono a concedere orari ridotti:** basta un rifiuto motivato, senza obbligo di accettare.
- **Ispettori che controllano a caso invece di colpire i peggiori:** il campione casuale è solo il 10% e serve a misurare.
- **Autorizzazione degli intermediari usata come barriera:** procedura semplice, costi proporzionati e nessun obbligo di sede in Italia per le imprese europee.
- **Dati personali:** si usano i certificati che l'INAIL riceve già per legge; l'uso di dati sanitari regionali richiede una valutazione d'impatto e il parere del Garante.
*Controllo giuridico del 30 novembre 2026: compatibile con condizioni (Costituzione, fisco e diritto UE). Il diritto a chiedere orari diversi si scrive nel decreto sul part-time, con il diritto di tornare all'orario di prima e la protezione da ritorsioni, come chiede la direttiva europea; l'Ispettorato convoca il datore solo con il consenso di chi si dimette; la sospensione della patente è motivata e ricorribile. Le correzioni sono recepite.*
