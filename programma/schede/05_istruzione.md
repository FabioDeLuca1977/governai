# Schede pronte — Area 05: Istruzione, Università e Ricerca, Cultura, Sport e Giovani

*Agente ministeriale GovernAI, 7 novembre 2026. Fonti: dossier `ministeri/05_istruzione_ricerca_cultura.md`, verifica `dati/verifiche/05_istruzione.md`, serie `dati/serie/05_*.csv` e `02_demografia_nati_decessi_pop.csv`. Varianti e coperture: `programma/varianti/05_istruzione.csv`. Importi in mld €/anno, salvo diversa indicazione. "Stima GovernAI" = stima propria da verificare.*

## Premessa: il dividendo demografico, unica risorsa interna dell'area

- **Dato**: i nati in Italia passano da **485.780 (2015) a 355.435 (2025)**, -26,8% (Eurostat/ISTAT, `02_demografia_nati_decessi_pop.csv`). Chi entra in prima primaria dal 2031 è una coorte con circa 130 mila bambine e bambini in meno rispetto a quella entrata nel 2021.
- **Cosa è già speso**: la L. 207/2024 (c. 828) ha già tagliato 5.660 posti comuni dall'a.s. 2025/26, e la nota MIM 10164/2026 toglie altri 1.407 posti di potenziamento nel 2026/27 (fonti di stampa specializzata). Questi risparmi sono **già nei tendenziali**: non li usiamo come copertura.
- **Cosa usiamo**: una **misura di copertura nuova (RIALLOCAZIONE)**, cioè un ulteriore adeguamento dei posti comuni al calo della popolazione scolastica, **solo tramite turnover** (nessun licenziamento), per circa 6.700 posti a regime × 45 mila € = **0,30 mld/anno**. Il ricavato viene reinvestito per intero nella scuola: 0,17 in 05-C1 (squadre anti-dispersione) e 0,13 in 05-C4 (ITS). L'adeguamento è una quota piccola del calo atteso della popolazione scolastica. La RGS deve certificare che conta solo la parte non già scontata nei tendenziali.
- **Altre coperture nuove proposte al menu**: Carta Valore resa selettiva con ISEE (RIORDINO_BONUS, 0,09); una quota della Carta del docente vincolata alla formazione su AI (RIORDINO_BONUS, 0,08-0,12); la trasformazione della detrazione per le spese sportive di ragazze e ragazzi (SPESE_FISCALI, 0,10, da verificare); la confluenza del Fondo Nuove Competenze e della quota 0,30% non optata nel Conto competenze (RIALLOCAZIONE, 0,3-0,5, da certificare).

---

## 05-C1 — "Nessuna esclusione": squadre di prossimità contro la dispersione

**Problema in un dato.** L'abbandono precoce (ELET 18-24) è all'8,2% in Italia, ma al **13,7% nelle Isole** e al **10,1% tra i maschi** nel 2025 (Eurostat edat_lfse_16 ed edat_lfse_14; `05_elet_18_24_nuts1.csv`, `05_elet_18_24_sesso.csv`). Arriva al 44,1% tra le persone straniere arrivate in Italia a 16-24 anni (ISTAT 2026).

**Soluzione.** Un indice di fragilità di istituto individua le scuole a più alto rischio. In ciascuna lavora una squadra stabile: docente tutor (dal personale liberato dal dividendo demografico), personale educativo e mediazione culturale in rete. Si aggiungono il tutoraggio intensivo di matematica alla primaria, un percorso ponte con i CPIA per chi è arrivato da poco in Italia tra i 16 e i 24 anni e un sistema di allerta precoce che segnala ma non decide. Una valutazione controfattuale al terzo anno condiziona il rifinanziamento.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | ~1.500 scuole (quintile più fragile) | 0,03 / 0,15 / 0,25 → **0,25** (2029) | 1 | RIALLOCAZIONE 0,17 (dividendo demografico), COESIONE_2127 0,08 (FSE+) |
| ESSENZIALE | ~750 scuole (decile più fragile) | 0,02 / 0,08 / 0,13 → **0,13** | 0,6 | RIALLOCAZIONE 0,10, COESIONE_2127 0,03 |
| PILOTA | 150 scuole randomizzate in 3 Regioni | 0,01 / 0,03 / 0,03 → 0,03 | 0,1 | COESIONE_2127 0,03 |

*Costo ricalibrato, come chiesto dalla verifica (0,2-0,3)*: personale educativo 0,06; mediazione 0,02; ponte CPIA 0,03; allerta e valutazione 0,01; esoneri per la funzione di tutor e tutoraggio di matematica 0,13 (stima GovernAI).

**Articolato normativo essenziale** (da inserire nella legge di bilancio, capo "Istruzione")

> **Art. 1 (Finalità).** Al fine di ridurre l'abbandono scolastico precoce e la dispersione implicita nei contesti a più alta concentrazione di svantaggio, in attuazione degli articoli 3 e 34 della Costituzione, è istituito il programma nazionale "Nessuna esclusione".
>
> **Art. 2 (Indice di fragilità).** 1. Con decreto del Ministro dell'istruzione e del merito, sentito l'INVALSI e acquisito il parere del Garante per la protezione dei dati personali, da adottare entro novanta giorni dall'entrata in vigore della presente legge, è definito l'indice di fragilità delle istituzioni scolastiche, basato almeno sull'indice ESCS medio, sulla quota di alunne e alunni con background migratorio di recente arrivo e sui tassi di ripetenza e abbandono. 2. L'indice è usato esclusivamente per la ripartizione delle risorse e non è pubblicato in forma nominativa.
>
> **Art. 3 (Squadre di prossimità).** 1. Alle istituzioni scolastiche del quintile più fragile è assegnata una squadra composta da personale docente con funzione di tutor ed esonero parziale, da personale educativo professionale e da una quota di mediazione linguistico-culturale organizzata in rete. 2. Il personale docente con funzione di tutor è individuato prioritariamente tra il personale docente in esubero o in soprannumero per effetto della riduzione della popolazione scolastica. 3. Le squadre attuano interventi di tutoraggio intensivo in matematica nella scuola primaria.
>
> **Art. 4 (Percorsi ponte e allerta precoce).** 1. Con accordo in Conferenza Stato-Regioni sono istituiti percorsi ponte biennali tra CPIA e istruzione e formazione professionale per le persone di 16-24 anni di recente arrivo. 2. I sistemi di segnalazione precoce del rischio di abbandono sono conformi al regolamento (UE) 2024/1689. Sono preceduti da una valutazione d'impatto sui diritti fondamentali. Non possono essere usati per decisioni di valutazione, sanzione o orientamento, che restano in capo al personale scolastico. I dati non sono conservati oltre il ciclo di studi.
>
> **Art. 5 (Valutazione).** L'INVALSI, con una o più università selezionate con procedura pubblica, effettua una valutazione controfattuale al terzo anno di attuazione. Il rifinanziamento oltre il 2030 è subordinato a un effetto statisticamente significativo sull'abbandono o sulla dispersione implicita.
>
> **Art. 6 (Copertura finanziaria).** 1. Agli oneri, pari a 30 milioni di euro per il 2027, 150 milioni per il 2028 e 250 milioni annui dal 2029, si provvede: a) per 170 milioni annui dal 2029, mediante corrispondente adeguamento della consistenza dell'organico dell'autonomia per i posti comuni al calo della popolazione scolastica, realizzato esclusivamente attraverso il mancato reintegro delle cessazioni dal servizio; b) per la quota restante e fino al 2029, a valere sulle risorse del FSE+ 2021-2027 dei programmi nazionali e regionali, previa riprogrammazione. 2. Il Ministro dell'economia e delle finanze monitora gli oneri ai sensi dell'articolo 17 della legge 31 dicembre 2009, n. 196.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Norma in legge di bilancio; bozza del DM sull'indice di fragilità; parere del Garante; riprogrammazione FSE+ con la Commissione | MIM, MEF-RGS, Dipartimento coesione, Garante |
| 12 mesi | DM indice adottato; avvio in 150 scuole pilota e nelle scuole già PNRR "divari" (a.s. 2027/28); accordo Stato-Regioni sui percorsi ponte; disegno della valutazione con gruppo di controllo | MIM, USR, Regioni, CPIA, INVALSI |
| Fine legislatura | 1.500 scuole a regime dal 2028/29; valutazione al 3° anno (2030); rifinanziamento condizionato | MIM, INVALSI, università |

**Indicatori**

| KPI | Base | Obiettivo a 3 anni (dato 2029) | Obiettivo a 5 anni (dato 2031) |
|---|---|---|---|
| ELET 18-24 Isole | 13,7% (2025, Eurostat edat_lfse_16) | 11,5% | 9,5% |
| ELET 18-24 maschi | 10,1% (2025, Eurostat edat_lfse_14) | 8,8% | 7,5% |
| Alunni di V primaria almeno al livello base in matematica | 63% (2026, INVALSI) | 66% (divario scuole target/media dimezzato) | 68% |

**Rischi e mitigazione.** *Stigma* delle scuole fragili → indice non pubblico. *Profilazione* di studentesse e studenti → allerta solo interna, FRIA, audit annuale, nessuna conservazione dei dati. *Resistenza sindacale all'adeguamento degli organici* → solo turnover, risorse reinvestite nella scuola, priorità al personale in soprannumero come tutor. *Turnover del personale educativo* → contratti triennali e indennità per le sedi disagiate. *Fine del FSE+ nel 2029* → subentro del FSE+ 2028-34 o aumento della quota demografica (clausola già nella norma).

---

## 05-C2 — Conto personale di competenze (priorità competenze di base e AI)

**Problema in un dato.** Solo il **10,8%** delle persone adulte di 25-64 anni ha fatto formazione nelle ultime 4 settimane nel 2025, contro il 13,7% UE; nelle aree rurali il 9,4% (Eurostat trng_lfse_01 e trng_lfs_14; `05_formazione_adulti_25_64.csv`, `05_formazione_adulti_degurba.csv`). Il 35% delle persone adulte è al livello 1 o inferiore in literacy (OCSE PIAAC 2023).

**Soluzione.** Un conto individuale portabile su app IO con una dote annua: base, oppure maggiorata per chi non ha il diploma, per chi è NEET oltre i 25 anni e per chi lavora in mestieri esposti alla sostituzione da AI. La dote è spendibile solo presso enti accreditati con certificazione delle competenze, e una parte del pagamento è legata al completamento. I CPIA diventano centri serali di literacy, numeracy e uso critico dell'AI.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Dote base 300 € + maggiorata 900 €, congedo 40 ore | 0,10 / 0,50 / 0,90 → **1,20** (2030) | 1 | RIALLOCAZIONE 0,50, SPESE_FISCALI 0,40, COESIONE_2127 0,30 |
| ESSENZIALE | Solo dote maggiorata per i gruppi target + CPIA serali | 0,05 / 0,25 / 0,45 → **0,45** (2029) | 0,45 | RIALLOCAZIONE 0,30, COESIONE_2127 0,15 |
| PILOTA | 3 Regioni, persone adulte senza diploma | 0,02 / 0,05 / 0,05 → 0,05 | 0,05 | COESIONE_2127 0,05 |

*La copertura RIALLOCAZIONE va certificata*: confluenza del Fondo Nuove Competenze e della quota del contributo 0,30% (art. 25 L. 845/1978) non destinata ai fondi interprofessionali. La base è il dato ✅ della verifica, n. 35. Gli importi sono da certificare con INPS e Ministero del Lavoro.

**Articolato normativo essenziale** (disegno di legge delega)

> **Art. 1 (Finalità).** Al fine di garantire a ogni persona adulta il diritto all'apprendimento permanente e di ridurre il divario di competenze di base e digitali, con priorità per chi ha bassi livelli di istruzione, è istituito il Conto personale di competenze.
>
> **Art. 2 (Delega).** Il Governo è delegato ad adottare, entro dodici mesi, uno o più decreti legislativi nel rispetto dei seguenti principi: a) titolarità individuale e portabilità del conto, gestito dall'INPS e accessibile tramite il punto di accesso telematico di cui all'art. 64-bis del d.lgs. 82/2005; b) dote annua base e dote maggiorata almeno tripla per le persone adulte prive di diploma, per le persone NEET oltre i 25 anni e per chi lavora nelle professioni ad alta esposizione alla sostituzione da sistemi di intelligenza artificiale, individuate ogni due anni da INAPP e Banca d'Italia; c) spendibilità esclusiva presso enti accreditati che rilasciano micro-credenziali conformi alla raccomandazione UE 2022 e pubblicano gli esiti occupazionali; d) pagamento dell'ente legato per una quota al completamento e alla certificazione.
>
> **Art. 3 (Competenze di base).** I CPIA organizzano percorsi serali e a distanza di literacy, numeracy e alfabetizzazione critica all'intelligenza artificiale. Al personale dipendente privo di diploma spetta un congedo formativo retribuito di 40 ore annue, a carico del Conto.
>
> **Art. 4 (Raccordo).** Le risorse del Fondo Nuove Competenze e la quota del contributo di cui all'art. 25 della legge 845/1978 non destinata ai fondi interprofessionali confluiscono nel Conto. L'accreditamento degli enti è disciplinato d'intesa con le Regioni in Conferenza Stato-Regioni.
>
> **Art. 5 (Valutazione e copertura).** 1. L'INAPP valuta al terzo anno gli esiti occupazionali e salariali a dodici mesi; i corsi con esiti nulli sono esclusi. 2. Agli oneri, nel limite di 100 milioni di euro per il 2027, 500 milioni per il 2028, 900 milioni per il 2029 e 1.200 milioni annui dal 2030, si provvede con le risorse di cui all'art. 4, con quota del FSE+ 2021-2027 fino al 2029 e con le maggiori entrate derivanti dal riordino delle spese fiscali disposto dalla legge di bilancio. La dote è riconosciuta nel limite delle risorse; un meccanismo di monitoraggio adegua l'importo della dote base.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | DDL delega in Consiglio dei ministri; tavolo con le parti sociali sui fondi interprofessionali; avvio dei piloti FSE+ in 3 Regioni | MIM, Ministero del Lavoro, INPS, Regioni |
| 12 mesi | Legge delega approvata; piattaforma su app IO; standard di accreditamento e micro-credenziali; CPIA serali avviati | Lavoro, MIM, INPS, PagoPA, INAPP |
| Fine legislatura | Conto a regime (2030); valutazione INAPP (2030); PIAAC ciclo 3 come verifica | INAPP, Regioni |

**Indicatori**

| KPI | Base | 3 anni (2029) | 5 anni (2031) |
|---|---|---|---|
| Adulti 25-64 in formazione (4 settimane) | 10,8% (2025, Eurostat trng_lfse_01) | 13,7% (media UE 2025) | 16% (verso il 18% nel 2032) |
| Idem, aree rurali | 9,4% (2025, Eurostat trng_lfs_14) | 12% | 14% |
| Quota di titolari della dote maggiorata tra le persone che usano il conto | n.d. (rilevata dal primo anno) | ≥40% | ≥45% |

**Rischi e mitigazione.** *Frodi e corsi inutili*, come per il CPF francese → accreditamento stretto, pagamento legato agli esiti, controlli a campione. *Effetto San Matteo* → la dote maggiorata e l'orientamento attivo via CPI, sindacati e terzo settore. *Opposizione delle parti sociali sui fondi interprofessionali* → gestione cogestita e confluenza solo della quota non optata. *Copertura FSE+ in scadenza nel 2029* → dote base indicizzata alle risorse disponibili.

---

## 05-C3 — Carriere della ricerca: legge di programmazione decennale

**Problema in un dato.** La R&S finanziata dalla PA vale lo **0,54% del PIL** nel 2024, contro lo 0,68% UE (2023). La spesa totale in R&S è all'1,41% (UE 2,26%) e scende all'1,37% nel 2025, dato preliminare (Eurostat rd_e_gerdfund e rd_e_gerdtot; `05_rs_gerd_finanziata_pa.csv`). Gli stanziamenti di bilancio (GBARD) calano dallo 0,61% (2024) allo 0,58% (2025, provvisorio) (`05_rs_gbard.csv`).

**Soluzione.** Una legge di programmazione blinda un sentiero di +0,3 mld l'anno fino a +3,2 mld nel 2035 (0,68% del PIL). Un'Agenzia nazionale della ricerca indipendente gestisce i bandi con peer review internazionale e calendario fisso. Un tenure track unico prevede un ponte selettivo per chi ha un contratto di ricerca PNRR. Il pacchetto rientri è legato alla permanenza. Il sentiero prosegue solo se migliorano almeno 2 indicatori su 4.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Sentiero allo 0,68% PIL nel 2035 | 0,30 / 0,60 / 0,90 → **3,20** (2035) | 1 | SPESE_FISCALI 2,20, SAD 1,00 (ricerca su clima ed energia) |
| ESSENZIALE | Riforme + ponte per ~2.000 contratti di ricerca PNRR + sentiero dimezzato | 0,20 / 0,40 / 0,60 → **1,50** (2032) | 0,5 | SPESE_FISCALI 1,00, SAD 0,50 |
| ZERO | Solo Agenzia, tenure track e calendario, con fondi PRIN/FIS esistenti | 0 → 0 | 0,15 | — |

*Ritmo delle coperture nella PIENA*: SPESE_FISCALI 0,2 / 0,4 / 0,6 e SAD 0,1 / 0,2 / 0,3 nel 2027-29. Il prelievo cresce con il sentiero, quindi nel triennio la pressione sui fondi resta sotto 1 mld.

**Articolato normativo essenziale** (legge di programmazione)

> **Art. 1 (Finalità e sentiero).** 1. In attuazione dell'art. 9 e dell'art. 33 della Costituzione, la presente legge programma per il periodo 2027-2035 le risorse pubbliche per la ricerca. L'obiettivo è portare la spesa in ricerca e sviluppo finanziata dalle amministrazioni pubbliche dallo 0,54 per cento del PIL del 2024 allo 0,68 per cento nel 2035. 2. Gli stanziamenti aggiuntivi sono fissati nella tabella A, con un incremento annuo non inferiore a 300 milioni di euro a prezzi 2024.
>
> **Art. 2 (Agenzia nazionale della ricerca).** È istituita l'Agenzia nazionale della ricerca, dotata di autonomia scientifica, organizzativa e contabile. È governata da un consiglio scientifico in maggioranza composto da studiosi in servizio all'estero, a rotazione. L'Agenzia gestisce i programmi PRIN e FIS e i bandi sulle priorità strategiche con peer review internazionale e calendario annuale fisso. Almeno un terzo delle risorse aggiuntive è destinato a ricerca su clima, energia e adattamento.
>
> **Art. 3 (Tenure track unico).** 1. Il reclutamento universitario e degli enti di ricerca avviene mediante un contratto di ricercatore in tenure track di durata massima di sei anni, con valutazione per il passaggio a professore associato o primo ricercatore. 2. Per il biennio 2027-2028 è riservata una quota dei posti a chi è titolare di contratti finanziati dal PNRR che hanno avuto una valutazione positiva.
>
> **Art. 4 (Rientri).** Il regime fiscale agevolato per il personale di ricerca e docente che rientra in Italia è subordinato alla permanenza per almeno sei anni. A chi vince grant ERC e MSCA e sceglie un ente italiano è riconosciuto un contributo di avvio laboratorio.
>
> **Art. 5 (Clausola di revisione).** Ogni tre anni l'ANVUR e l'Agenzia trasmettono alle Camere un rapporto sugli indicatori di cui all'allegato B. L'incremento previsto dalla tabella A per il triennio successivo si applica solo se almeno due indicatori su quattro sono migliorati.
>
> **Art. 6 (Copertura finanziaria).** Agli oneri, pari a 300 milioni di euro per il 2027, 600 milioni per il 2028, 900 milioni per il 2029 e crescenti fino a 3.200 milioni annui dal 2035, si provvede: a) per due terzi, mediante le maggiori entrate derivanti dal riordino delle spese fiscali disposto annualmente con la legge di bilancio, ai sensi dell'art. 21, comma 11-bis, della legge 196/2009; b) per un terzo, mediante quota delle maggiori entrate derivanti dalla rimodulazione dei sussidi ambientalmente dannosi, vincolata alle finalità di cui all'art. 2, ultimo periodo.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ponte per il personale di ricerca PNRR in legge di bilancio; DDL di programmazione in CdM; censimento dei contratti PNRR in scadenza (oggi nessun dato ufficiale) | MUR, MEF, CRUI, EPR |
| 12 mesi | Legge approvata; statuto e consiglio dell'Agenzia; primo bando con calendario fisso; decreto sul tenure track | MUR, Agenzia, ANVUR |
| Fine legislatura | Sentiero a +1,5 mld (2032); primo rapporto triennale (2030) e decisione sul triennio successivo | Agenzia, ANVUR, Parlamento |

**Indicatori**

| KPI | Base | 3 anni (2029) | 5 anni (2031) |
|---|---|---|---|
| R&S finanziata dalla PA, % PIL | 0,54% (2024, Eurostat rd_e_gerdfund) | 0,58% | 0,61% |
| Spesa totale in R&S, % PIL | 1,41% (2024; 1,37% nel 2025, preliminare; Eurostat rd_e_gerdtot) | 1,50% | 1,60% |
| Saldo migratorio delle persone laureate italiane di 25-34 anni | -78.000 nel 2019-2024, cioè -13.000/anno (ISTAT, ago. 2026) | -9.000/anno | -6.000/anno |

**Rischi e mitigazione.** *Spesa che non diventa ricerca* → quota minima per progetti e infrastrutture. *Cattura accademica dell'Agenzia* → consiglio internazionale a rotazione. *Divario Nord-Sud* → bandi di capacità per gli atenei del Mezzogiorno, con valutazione separata. *Taglio nelle leggi di bilancio future* (breve negativo, ⚠️) → legge pluriennale con tabella vincolante. *Coperture incerte* (spese fiscali e SAD sono misure del menu) → clausola di revisione triennale e variante ESSENZIALE già pronta come ripiego.

---

## 05-C4 — Più persone con laurea o diploma terziario: borse, ITS Academy, residenze

**Problema in un dato.** Le persone laureate tra 25 e 34 anni sono il **31,1%** nel 2025, contro il 44,8% UE e il target UE del 45% al 2030 (Eurostat edat_lfse_03; `05_laureati_25_34.csv`).

**Soluzione.** Una borsa di studio garantita a tutte le persone idonee con un LEP nazionale, perché alla fine del PNRR (150 mln sui 708 mln delle borse 2025/26, fonte stampa, da verificare) tornerebbero le persone idonee senza borsa. Le iscrizioni agli ITS Academy si triplicano, con passerelle verso la laurea. Le residenze pubbliche a canone legato all'ISEE nascono su immobili pubblici dismessi, con una quota riservata al Mezzogiorno.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Borse + ITS ×3 (~100.000 iscrizioni) + residenze per 2,4 mld in 8 anni | 0,45 / 0,60 / 0,75 → **0,85** (2030) | 1 | SPESE_FISCALI 0,42, COESIONE_2127 0,30 (residenze), RIALLOCAZIONE 0,13 (dividendo demografico) |
| ESSENZIALE | Borse + ITS ×2 + residenze per 1 mld in 10 anni | 0,30 / 0,40 / 0,45 → **0,45** (2029) | 0,55 | SPESE_FISCALI 0,22, RIALLOCAZIONE 0,13, COESIONE_2127 0,10 |
| PILOTA | Solo tenuta delle borse + residenze pilota in 3 città del Sud | 0,20 → **0,20** | 0,25 | RIALLOCAZIONE 0,10, SPESE_FISCALI 0,05, COESIONE_2127 0,05 |

**Articolato normativo essenziale**

> **Art. 1 (Finalità).** Al fine di elevare la quota di giovani con titolo terziario e di rimuovere gli ostacoli economici al diritto allo studio, ai sensi dell'art. 34, terzo comma, della Costituzione, la presente legge garantisce la borsa di studio a tutta la popolazione studentesca idonea e potenzia l'istruzione terziaria professionalizzante.
>
> **Art. 2 (LEP del diritto allo studio).** 1. La borsa di studio a tutte le persone iscritte in possesso dei requisiti costituisce livello essenziale delle prestazioni ai sensi dell'art. 117, secondo comma, lettera m), della Costituzione. 2. Il Fondo integrativo statale per la concessione delle borse di studio è incrementato in misura tale da assicurare la copertura integrale delle persone idonee. Il riparto premia le Regioni che cofinanziano oltre il minimo.
>
> **Art. 3 (ITS Academy).** 1. Il Fondo per l'istruzione tecnologica superiore è incrementato con l'obiettivo di triplicare le iscrizioni entro il 2032. Una quota del 30% è ripartita in base agli esiti occupazionali a un anno rilevati dal monitoraggio INDIRE. 2. Sono garantite passerelle verso le lauree professionalizzanti, con riconoscimento dei crediti. 3. L'orientamento agli ITS è obbligatorio negli ultimi due anni della scuola secondaria di secondo grado.
>
> **Art. 4 (Residenze pubbliche).** L'Agenzia del demanio, d'intesa con il MUR e con gli enti regionali per il diritto allo studio, individua entro sei mesi immobili pubblici dismessi da destinare a residenze universitarie a canone commisurato all'ISEE, ristrutturate secondo standard di alta efficienza energetica. Almeno il 40% dei posti è riservato agli atenei del Mezzogiorno.
>
> **Art. 5 (Copertura finanziaria).** Agli oneri, pari a 450 milioni di euro per il 2027, 600 milioni per il 2028, 750 milioni per il 2029 e 850 milioni annui dal 2030, si provvede: a) per 300 milioni annui, relativi agli investimenti per le residenze, a valere sulle risorse della politica di coesione 2021-2027 e, dal 2030, del ciclo 2028-2034; b) per 130 milioni annui, mediante adeguamento dell'organico dei posti comuni al calo della popolazione scolastica, attraverso il mancato reintegro delle cessazioni; c) per la quota restante, mediante le maggiori entrate derivanti dal riordino delle spese fiscali.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Copertura delle borse 2027/28 al posto del PNRR (evita il ritorno delle persone idonee senza borsa); mappatura degli immobili del Demanio | MUR, MEF, Agenzia del demanio, Regioni |
| 12 mesi | Decreto LEP DSU; riparto premiale del fondo ITS; primi 3 cantieri di residenze; campagna di orientamento ITS nelle superiori | MUR, MIM, Regioni, enti DSU, ITS Academy |
| Fine legislatura | Nessuna persona idonea senza borsa ogni anno; ITS a ~66-100 mila iscrizioni; 8-10 mila nuovi posti letto pubblici (stima GovernAI) | MUR, MIM, Regioni |

**Indicatori**

| KPI | Base | 3 anni (2029) | 5 anni (2031) |
|---|---|---|---|
| Persone di 25-34 anni con titolo terziario | 31,1% (2025, Eurostat edat_lfse_03) | 33% | 35% (verso il 40% nel 2035) |
| Iscritti ITS Academy | ~33.400 (1/2/2026, stampa, da confermare con MIM/INDIRE) | 55.000 | 85.000 |
| Persone idonee alla borsa ma senza borsa | copertura 99,8% nel 2024/25, con fondi PNRR (Avvenire, da verificare) | 0 | 0 |

**Rischi e mitigazione.** *ITS di qualità disomogenea* → riparto premiale sugli esiti. *Più persone laureate che poi emigrano* → combinare con 05-C3 e con le politiche salariali (area 02). *Ritardi edilizi* → procedure standard e commissario unico. *Fondi di coesione dopo il 2029* → BEI come ripiego, sapendo che i prestiti sono debito. *Conflitto con le dismissioni del Demanio a fini di riduzione del debito* → priorità agli immobili con valore di mercato basso.

---

## 05-C5 — Scuole aperte come presidi di comunità

**Problema in un dato.** Il **30,8%** della popolazione da 3 anni in su non pratica né sport né attività fisica (ISTAT, *Fattori di rischio per la salute*, 2025). Le persone NEET di 15-29 anni sono il 13,3% nel 2025, quartultimo valore UE (Eurostat edat_lfse_20; `05_neet_15_29.csv`).

**Soluzione.** Una norma quadro rende standard l'apertura extra-orario delle scuole con patti di comunità tra dirigente, Comune e ASD o associazioni, e risolve il nodo dell'assicurazione e della responsabilità a livello nazionale. Le attività sono gratuite per gli under 18 a basso ISEE. Ragazze e ragazzi NEET del Servizio civile animano le attività. Le risorse si spostano dai voucher individuali all'offerta di prossimità.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | ~3.000 plessi | 0,15 / 0,30 / 0,40 → **0,40** (2029) | 1 | ACCISE_SALUTE 0,15, SPESE_FISCALI 0,10 (detrazione sport di ragazze e ragazzi), RIORDINO_BONUS 0,09 (Carta Valore con ISEE), RIALLOCAZIONE 0,06 (Fondo sport e periferie) |
| ESSENZIALE | ~1.500 scuole fragili (le stesse di 05-C1) | 0,10 / 0,20 / 0,20 → **0,20** (2028) | 0,5 | RIORDINO_BONUS 0,09, ACCISE_SALUTE 0,08, RIALLOCAZIONE 0,03 |
| PILOTA | 300 scuole in 10 città e aree interne | 0,02 / 0,04 / 0,04 → 0,04 | 0,1 | COESIONE_2127 0,04 |

**Articolato normativo essenziale**

> **Art. 1 (Finalità).** Al fine di promuovere l'attività fisica, la partecipazione culturale e la coesione sociale dei minori e dei giovani, gli edifici scolastici statali sono aperti oltre l'orario delle lezioni come presidi di comunità.
>
> **Art. 2 (Patti di comunità).** Il dirigente scolastico, il Comune e gli enti del Terzo settore e le associazioni sportive dilettantistiche iscritte ai rispettivi registri stipulano patti di comunità secondo lo schema tipo adottato con decreto del Ministro dell'istruzione e del merito, di concerto con il Ministro per lo sport e i giovani e con il Ministro della cultura, sentita l'ANCI. Gli enti sono selezionati con avviso pubblico.
>
> **Art. 3 (Responsabilità e assicurazione).** Durante le attività svolte in base ai patti, la custodia e la responsabilità per i danni sono in capo all'ente gestore. La copertura assicurativa è garantita da una polizza nazionale stipulata da Sport e Salute S.p.A. Il personale ATA impiegato oltre l'orario è retribuito a carico del fondo di cui all'art. 4.
>
> **Art. 4 (Fondo "Scuole aperte").** È istituito presso Sport e Salute S.p.A. il Fondo "Scuole aperte", ripartito con priorità secondo l'indice di fragilità di cui alla legge istitutiva del programma "Nessuna esclusione". Le attività sono gratuite per i minori appartenenti a nuclei con ISEE fino a 25.000 euro. Gli operatori volontari del Servizio civile universale possono svolgere attività di animazione, con attestazione delle competenze.
>
> **Art. 5 (Copertura finanziaria).** Agli oneri, pari a 150 milioni di euro per il 2027, 300 milioni per il 2028 e 400 milioni annui dal 2029, si provvede: a) per 90 milioni, mediante riduzione dell'autorizzazione di spesa della Carta Valore di cui alla legge 199/2025, la cui erogazione è subordinata a un ISEE non superiore a 35.000 euro; b) per 100 milioni, mediante soppressione della detrazione per le spese di attività sportive di ragazze e ragazzi; c) per 150 milioni, mediante quota delle maggiori entrate da accisa sui tabacchi lavorati; d) per 60 milioni, mediante corrispondente riduzione del Fondo sport e periferie.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Norma quadro (responsabilità e assicurazione) nel primo veicolo utile; schema tipo dei patti con ANCI | MIM, Ministro Sport e Giovani, MiC, ANCI |
| 12 mesi | Fondo operativo; 1.500 scuole fragili aperte per l'estate e per l'a.s. 2028/29; Servizio civile con progetti dedicati | Sport e Salute, USR, Comuni, Dipartimento politiche giovanili |
| Fine legislatura | 3.000 plessi; valutazione partecipata dopo 2 anni; risorse spostate dove gli spazi restano vuoti | Sport e Salute, Comuni, ISTAT |

**Indicatori**

| KPI | Base | 3 anni (2029) | 5 anni (2031) |
|---|---|---|---|
| Sedentarietà (3 anni e più) | 30,8% (2025, ISTAT) | 29% | 27,5% (con obiettivo specifico per 6-17 anni da fissare sulla rilevazione ISTAT per età) |
| NEET 15-29 | 13,3% (2025, Eurostat edat_lfse_20) | 12,0% (insieme a 05-C1, C2 e C4) | 11,0% (media UE 2025) |
| Ore di apertura extra-curricolare per plesso e partecipanti under 18 con ISEE basso | n.d. (rilevazione dal primo anno) | ≥300 ore/anno nei plessi aderenti | ≥400 ore/anno |

**Rischi e mitigazione.** *Carico sulle scuole* → la gestione spetta all'ente terzo e l'ATA è pagato a parte. *Edifici inadeguati* → priorità a quelli già messi a norma con il PNRR. *Clientelismo* → avvisi pubblici e valutazione partecipata. *Impopolarità del taglio della Carta Valore e della detrazione* → gradualità e prova di efficacia; la Carta resta per l'ISEE medio-basso. *Consumi energetici* → aperture concentrate negli edifici efficienti.

---

## 05-C6 — AI a scuola: alfabetizzazione critica, strumenti per chi insegna, regole chiare

**Problema in un dato.** Usa l'AI il **16,4%** delle imprese italiane con almeno 10 addetti nel 2025, il doppio del 2024 (UE 20,0%) (Eurostat isoc_eb_ai; `05_imprese_ai.csv`): lavoro e scuola cambiano in fretta. Intanto alla primaria cala la matematica: il 63% di alunne e alunni di V raggiunge il livello base nel 2026, contro il 66% del 2025 (INVALSI 2026). Il rischio è che una delega non guidata all'AI peggiori gli apprendimenti di base (Bastani et al., 2024).

**Soluzione.** L'alfabetizzazione critica all'AI entra nel curricolo di educazione civica e tecnologia dalla secondaria di primo grado. La formazione docenti diventa obbligatoria: 20 ore per triennio, pagate con una quota vincolata della Carta del docente. Gli strumenti pubblici sono conformi all'AI Act e al GDPR. Regola di base: l'AI non decide voti, ammissioni, orientamento o sanzioni; le prove si riformano con più scritto in classe e più orali.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Curricolo + formazione + piattaforma pubblica + referenti | 0,08 / 0,18 / 0,22 → **0,22** (2029) | 1 | RIORDINO_BONUS 0,12 (Carta del docente), RIALLOCAZIONE 0,05, COESIONE_2127 0,05 (piattaforma) |
| ESSENZIALE | Curricolo + formazione + regole, strumenti tramite accordi quadro Consip | 0,04 / 0,08 / 0,08 → **0,08** (2028) | 0,45 | RIORDINO_BONUS 0,08 |
| ZERO | Solo regole e curricolo | 0 → 0 | 0,2 | — |

**Articolato normativo essenziale**

> **Art. 1 (Finalità).** Al fine di sviluppare in studentesse e studenti una comprensione critica dei sistemi di intelligenza artificiale e di garantirne un uso conforme al regolamento (UE) 2024/1689 e al regolamento (UE) 2016/679, la presente legge disciplina l'insegnamento e l'uso dell'intelligenza artificiale nelle istituzioni scolastiche.
>
> **Art. 2 (Curricolo).** Con decreto del Ministro dell'istruzione e del merito, le linee guida per l'insegnamento dell'educazione civica e della tecnologia sono integrate, dalla scuola secondaria di primo grado, con competenze su funzionamento, limiti, verifica delle fonti, bias e tutela dei dati nei sistemi di intelligenza artificiale, in coerenza con il quadro europeo DigComp.
>
> **Art. 3 (Garanzia della decisione umana).** Nessuna decisione relativa a valutazione, ammissione, orientamento o provvedimenti disciplinari può essere adottata da un sistema di intelligenza artificiale. Questi sistemi possono solo fornire suggerimenti, e il personale docente ne documenta l'uso e la decisione. Nella scuola primaria l'uso degli strumenti generativi da parte di alunne e alunni è escluso, salvo attività guidate.
>
> **Art. 4 (Formazione e strumenti).** 1. La formazione del personale docente in servizio sull'intelligenza artificiale è obbligatoria, per almeno 20 ore nel triennio. Una quota della Carta elettronica del docente, fissata con decreto, è vincolata a questa formazione. 2. Il Ministero rende disponibili strumenti selezionati con procedure che richiedono conformità al regolamento (UE) 2024/1689, trattamento dei dati nell'Unione e divieto di usare i dati di studentesse e studenti per l'addestramento commerciale.
>
> **Art. 5 (Valutazione e copertura).** 1. L'INVALSI valuta al secondo anno gli effetti sugli apprendimenti di base con un disegno controllato; gli strumenti che hanno effetti negativi sono sospesi. 2. Agli oneri, pari a 80 milioni di euro per il 2027, 180 milioni per il 2028 e 220 milioni annui dal 2029, si provvede: per 120 milioni mediante vincolo di destinazione di quota della Carta elettronica del docente; per 50 milioni mediante riorientamento delle risorse per la formazione in servizio; per 50 milioni, fino al 2029, a valere sulla programmazione FESR 2021-2027.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | DM sulla garanzia della decisione umana (variante ZERO subito operativa); linee guida del curricolo in consultazione | MIM, Garante, autorità nazionali AI (AgID/ACN) |
| 12 mesi | Curricolo in vigore dall'a.s. 2028/29; formazione avviata; gara per gli strumenti conformi all'AI Act | MIM, INDIRE, Consip |
| Fine legislatura | 100% del personale docente formato; valutazione INVALSI al 2° anno; PISA 2029 come verifica | INVALSI, INDIRE |

**Indicatori**

| KPI | Base | 3 anni (2029) | 5 anni (2031) |
|---|---|---|---|
| Docenti con formazione AI certificata | n.d. (2026; rilevazione INDIRE dal primo anno) | 60% | 100% |
| PISA matematica | 468 (2025, OCSE, da ricontrollare sulla nota OCSE) | non inferiore a 468 (PISA 2029) | ≥ media OCSE |
| Alunni di V primaria almeno al livello base in matematica (vincolo di "non danno") | 63% (2026, INVALSI) | ≥66% | ≥68% |

**Rischi e mitigazione.** *Calo delle competenze di base per delega all'AI* → niente strumenti generativi alla primaria e prove senza AI. *Lock-in tecnologico* → standard aperti e più fornitori. *Privacy* → valutazione d'impatto e Garante. *Resistenza del personale docente al vincolo sulla Carta* → la quota resta nella disponibilità del docente, solo vincolata a un fine. *Timori delle famiglie* → trasparenza e opt-out per gli strumenti non essenziali.

---

## Riepilogo dell'area

| Proposta | PIENA (regime) | ESSENZIALE | PILOTA/ZERO |
|---|---|---|---|
| 05-C1 Nessuna esclusione | 0,25 | 0,13 (int. 0,6) | 0,03 (0,1) |
| 05-C2 Conto competenze | 1,20 | 0,45 (0,45) | 0,05 (0,05) |
| 05-C3 Carriere della ricerca | 3,20 al 2035 (0,9 nel 2029) | 1,50 al 2032 (0,5) | ZERO 0 (0,15) |
| 05-C4 Terziario | 0,85 | 0,45 (0,55) | 0,20 (0,25) |
| 05-C5 Scuole aperte | 0,40 | 0,20 (0,5) | 0,04 (0,1) |
| 05-C6 AI a scuola | 0,22 | 0,08 (0,45) | ZERO 0 (0,2) |
| **Totale** | **6,12** | **2,81** | 0,32 |

Prelievo a regime per fondo nella combinazione tutta PIENA: SPESE_FISCALI 3,12; SAD 1,00; RIALLOCAZIONE 0,91; COESIONE_2127 0,73; RIORDINO_BONUS 0,21; ACCISE_SALUTE 0,15. Nessun prelievo da DEFICIT, RISPARMI_ATTESI, IVA_EVASIONE, ETS o ALTRO.

**Segnalazioni al coordinatore e all'agente coperture.**
1. Misure nuove da inserire nel menu: adeguamento dell'organico al calo demografico via turnover (RIALLOCAZIONE, 0,30); Carta Valore con ISEE (RIORDINO_BONUS, 0,09); quota vincolata della Carta del docente (RIORDINO_BONUS, 0,08-0,12); detrazione per lo sport di ragazze e ragazzi (SPESE_FISCALI, 0,10, da verificare); Fondo Nuove Competenze e quota 0,30% non optata (RIALLOCAZIONE, 0,3-0,5, da certificare).
2. SPESE_FISCALI è il fondo più usato per via di 05-C3. Senza misure del menu che lo alimentino, la scelta ragionevole per 05-C3 è la ESSENZIALE o una PIENA che nel triennio 2027-29 pesa solo 0,9.
3. COESIONE_2127 copre solo avvio e investimenti fino al 2029, mai personale stabile. Dal 2030 le note indicano chi subentra.

---

## 05-C7 — Quota svantaggio nel finanziamento delle scuole, con menu di interventi provati

*Proposta nata dal confronto con il Nord Europa (`benchmark/proposte_nord_europa.md`, codice provvisorio NE-1; analisi in `benchmark/nord_europa_scuola_welfare_cultura.md`, par. 2.1-2.2). Inserita l'8 novembre 2026. I giudizi sui valori spettano al panel indipendente.*

**Problema in un dato.** Nel 2026 solo il **63%** di alunne e alunni di V primaria raggiunge almeno il livello base in matematica, contro il 66% del 2025. L'abbandono precoce è al **13,7% nelle Isole** contro l'8,2% nazionale. L'Italia non ha una regola stabile che dia più risorse alle scuole con più popolazione scolastica in condizioni di svantaggio: i fondi arrivano a bandi temporanei (PNRR "divari", Agenda Sud, FSE+) (INVALSI 2026; Eurostat edat_lfse_16, 2025, `05_elet_18_24_nuts1.csv`).

**Soluzione.** Ogni anno le scuole statali del 20% più svantaggiato ricevono una **quota fissa in euro pro capite**, senza bando e senza domanda. L'indice lo calcola l'INVALSI (lo stesso indice di fragilità di 05-C1) e non si pubblica per nome. Almeno il **70%** della quota va a interventi di un **menu nazionale** con prove di efficacia, curato da INVALSI e INDIRE: tutoraggio in piccoli gruppi in italiano e matematica, formazione al feedback e osservazione tra colleghi, programmi strutturati di lettura. Ogni scuola rendiconta in dati aperti che cosa ha comprato e con quali esiti. La valutazione è già nel disegno: si confrontano le scuole appena sopra e appena sotto la soglia dell'indice. La lezione olandese è che i soldi senza vincolo d'uso non bastano (CPB 2017): per questo il menu è obbligatorio. **Nessun taglio all'organico**: la quota è una risorsa aggiuntiva e non usa il calo della popolazione scolastica né come copertura né per spostare posti.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | 300 € pro capite nelle scuole del 20% più svantaggiato (circa 1,4 milioni di alunne e alunni) | 0,05 / 0,25 / 0,43 → **0,43** (2029) | 1 | SPESE_FISCALI 0,33; RIALLOCAZIONE 0,10 |
| ESSENZIALE | 250 € pro capite nelle scuole del 10% più svantaggiato (circa 0,7 milioni di alunne e alunni) | 0,03 / 0,12 / 0,19 → **0,19** (2029) | 0,55 | SPESE_FISCALI 0,14; RIALLOCAZIONE 0,05 |
| PILOTA | 3 Regioni (almeno 2 del Mezzogiorno), con valutazione a soglia | 0,01 / 0,03 / 0,03 → 0,03 (2028) | 0,1 | COESIONE_2127 0,03 (FSE+, temporaneo) |

*Come è costruito il costo (stima GovernAI)*: popolazione scolastica delle scuole statali circa 7 milioni (MIM, da verificare), il 20% è circa 1,4 milioni × 300 € = 0,42; menu, dati aperti e valutazione INVALSI-INDIRE 0,01. Totale 0,43. ESSENZIALE: 0,7 milioni × 250 € = 0,175 + 0,01 = 0,19. **Rispetto alla proposta d'origine** il costo sale da 0,40 a 0,43 (PIENA) e da 0,18 a 0,19 (ESSENZIALE), perché il conto pro capite dà 0,42 più i costi di gestione. Le coperture cambiano: tolta la "seconda quota del dividendo demografico" (scelta di chi guida il progetto: nessun taglio all'organico) e tolta la coesione dalle varianti stabili, perché i fondi UE 2021-27 finiscono nel 2029 e la quota è spesa permanente.

**Articolato normativo essenziale** (da inserire nella legge di bilancio, capo "Istruzione")

> **Art. 1 (Finalità).** Al fine di ridurre i divari negli apprendimenti di base legati alle condizioni sociali ed economiche, in attuazione degli articoli 3 e 34 della Costituzione, è istituita la quota per lo svantaggio nel finanziamento delle istituzioni scolastiche statali.
>
> **Art. 2 (Quota per lo svantaggio).** 1. A decorrere dall'anno scolastico 2027/2028 alle istituzioni scolastiche statali collocate nel quintile più svantaggiato [ESSENZIALE: nel decile] dell'indice di cui al comma 2 è assegnata ogni anno una quota pari a 300 euro [ESSENZIALE: 250 euro] pro capite. 2. L'indice è calcolato dall'INVALSI sulla base almeno dell'indice ESCS medio, della quota di alunne e alunni di recente arrivo e dei tassi di ripetenza. Coincide con l'indice di fragilità, se istituito. È usato solo per il riparto e non è pubblicato in forma nominativa. 3. La quota è assegnata d'ufficio, senza domanda. Le risorse non concorrono alla determinazione delle dotazioni organiche e non ne riducono la consistenza.
>
> **Art. 3 (Menu degli interventi).** 1. Con decreto del Ministro dell'istruzione e del merito, su proposta di INVALSI e INDIRE, è adottato il menu nazionale degli interventi con le relative schede di efficacia, aggiornato ogni due anni. 2. Almeno il 70 per cento della quota è destinato a interventi del menu. La parte restante è spesa con delibera motivata del collegio dei docenti.
>
> **Art. 4 (Trasparenza).** Ogni istituzione scolastica pubblica ogni anno, in formato aperto, gli interventi finanziati, la spesa e gli esiti rilevati. Il Ministero pubblica il quadro nazionale.
>
> **Art. 5 (Valutazione).** L'INVALSI valuta l'effetto della quota al terzo anno confrontando le istituzioni prossime alla soglia dell'indice. Se l'effetto non è significativo, il Ministro propone la revisione del menu e dei criteri di riparto.
>
> **Art. 6 (Copertura finanziaria).** Agli oneri, pari a 50 milioni di euro per il 2027, 250 milioni per il 2028 e 430 milioni annui dal 2029 [ESSENZIALE: 30, 120 e 190 milioni], si provvede: a) per 330 milioni annui dal 2029 [ESSENZIALE: 140] mediante il riordino delle agevolazioni fiscali individuate nell'allegato; b) per la parte restante mediante corrispondente riduzione delle autorizzazioni di spesa del Ministero dell'istruzione e del merito diverse da quelle per il personale. È esclusa ogni riduzione delle dotazioni organiche.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Norma in legge di bilancio; mandato a INVALSI per l'indice e a INDIRE per il menu; parere del Garante sull'uso dei dati | MIM, MEF-RGS, INVALSI, INDIRE, Garante |
| 12 mesi | Indice e menu adottati; prima assegnazione per l'a.s. 2027/28; piattaforma di rendicontazione in dati aperti | MIM, INVALSI, INDIRE, scuole |
| Fine legislatura | Quota a regime dal 2029; prima valutazione a soglia (2030); revisione del menu | MIM, INVALSI, università |

**Indicatori**

| KPI | Base | Obiettivo a 3 anni (dato 2029) | Obiettivo a 5 anni (dato 2031) |
|---|---|---|---|
| Divario tra scuole beneficiarie e media nazionale nella quota di alunne e alunni di V primaria almeno al livello base in matematica | da calcolare su INVALSI 2026 (media nazionale 63%) | divario −20% | divario −35% |
| ELET 18-24 Isole | 13,7% (2025, Eurostat edat_lfse_16) | 11,5% (insieme a 05-C1) | 9,5% |
| Quota della spesa delle scuole beneficiarie su interventi del menu, in dati aperti | n.d. (misura nuova) | ≥70% | ≥80% |

**Rischi e mitigazione.** *Effetto nullo come nei Paesi Bassi* (CPB 2017) → vincolo del 70% al menu e valutazione a soglia già prevista; senza effetto si cambia il menu. *Soldi spesi in contratti precari* (il caso del programma olandese NPO) → quota pluriennale e stabile, che permette di programmare. *Stigma delle scuole* → indice non pubblico, quota automatica. *Doppio conteggio con 05-C1* → le squadre di 05-C1 restano finanziate da 05-C1; questa proposta aggiunge il canale ordinario e il menu. *Coperture incerte* → le spese fiscali e la revisione della spesa MIM vanno individuate dall'agente coperture; senza di esse resta la ESSENZIALE o la PILOTA.

**Fonti.** INVALSI, Rapporto 2026 (citato in 05-C1 e 05-C6); Eurostat edat_lfse_16 (`dati/serie/05_elet_18_24_nuts1.csv`); CPB, *Empirische evaluatie onderwijsachterstandenbeleid*, 21/4/2017, https://www.cpb.nl/sites/default/files/omnidownload/CPB-Notitie-21apr2017-Empirische-evaluatie-onderwijsachterstandenbeleid.pdf; CBS, indicatore di svantaggio 2019, https://www.cbs.nl/-/media/_pdf/2019/45/de-nieuwe-onderwijsachterstandenindicator-primair-onderwijs.pdf; EEF Teaching and Learning Toolkit (tutoraggio in piccoli gruppi circa +4 mesi, feedback circa +6 mesi; da ricontrollare sulle singole schede), https://educationendowmentfoundation.org.uk/education-evidence/teaching-learning-toolkit. Numero di alunne e alunni: MIM, da verificare.

---

## 05-C8 — Biblioteche di comunità: servizio minimo, biblioteca a scuola, orari estesi

*Proposta nata dal confronto con il Nord Europa (`benchmark/proposte_nord_europa.md`, codice provvisorio NE-5; analisi in `benchmark/nord_europa_scuola_welfare_cultura.md`, par. 4.1 e 4.6). Inserita l'8 novembre 2026. I giudizi sui valori spettano al panel indipendente.*

**Problema in un dato.** Nel 2022 le biblioteche di pubblica lettura hanno servito **4,9 milioni** di persone, circa l'8% della popolazione residente. La spesa pubblica per "ricreazione, cultura e religione" è lo **0,9% del PIL** contro l'1,2% UE. Nessuna regola nazionale dice quante ore deve aprire una biblioteca (ISTAT, *Focus biblioteche di pubblica lettura*, 2024; Eurostat gov_10a_exp, 2024, in `dati/verifiche/05_istruzione.md`).

**Soluzione.** La biblioteca diventa un servizio di base dei Comuni, con un **obiettivo di servizio** nel Fondo di solidarietà comunale, come per i nidi: almeno una biblioteca per Comune o per unione di Comuni, con ore minime di apertura con personale e servizi gratuiti (prestito, wifi, aiuto digitale, spazi studio). Un **fondo nazionale** di circa 5 € per abitante va solo ai Comuni che **cofinanziano**: 1 a 1 al Centro-Nord, 1 a 0,3 nel Mezzogiorno e nelle aree interne. La biblioteca civica gestisce con un bibliotecario di rete la **biblioteca delle scuole** primarie e medie, partendo da quelle dell'indice di fragilità. Gli **orari si allungano in autoservizio** (accesso con tessera sanitaria o CIE), ma solo **in aggiunta** alle ore con personale. Il modello viene da Paesi Bassi, Finlandia e Danimarca.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Obiettivo di servizio in tutti i Comuni; fondo di 5 € per abitante; biblioteca a scuola nel 20% più fragile; autoservizio in 1.000 sedi | 0,08 / 0,20 / 0,33 → **0,33** (2029) | 1 | SPESE_FISCALI 0,20; RIALLOCAZIONE 0,13 |
| ESSENZIALE | Fondo solo per i Comuni sotto l'obiettivo di servizio (soprattutto Sud e aree interne); biblioteca a scuola nel 10% più fragile; autoservizio in 300 sedi | 0,03 / 0,09 / 0,14 → **0,14** (2029) | 0,5 | RIALLOCAZIONE 0,07; SPESE_FISCALI 0,07 |
| PILOTA | 3 Regioni; 100 biblioteche con autoservizio; 200 scuole con biblioteca di rete | 0,01 / 0,03 / 0,03 → 0,03 (2028) | 0,1 | COESIONE_2127 0,03 (FESR/FSE+, temporaneo) |

*Come è costruito il costo (stima GovernAI)*: 5 € × circa 59 milioni di persone residenti = 0,295; biblioteca a scuola in circa 1.500 istituzioni (20% di 7.473) con una figura bibliotecaria di rete ogni 4 istituzioni (circa 375 × 40.000 € = 0,015) e 5.000 € di libri per istituzione (0,0075); gestione dell'autoservizio e monitoraggio 0,01. Totale 0,33. ESSENZIALE: circa 25 milioni di abitanti nei Comuni sotto obiettivo (stima, da verificare con il censimento) × 5 € = 0,125; scuole 0,01; gestione 0,005. Totale 0,14. L'impianto per l'autoservizio (circa 50.000 € per sede, 0,05 in tutto nella PIENA) è un investimento una tantum 2027-29 su FESR, fuori dal costo a regime. **La quota dei Comuni non è un costo per lo Stato.** **Rispetto alla proposta d'origine** la PIENA sale da 0,30 a 0,33: il solo fondo per abitante vale già 0,295, e la biblioteca a scuola e la gestione dell'autoservizio vanno aggiunte. La ESSENZIALE scende da 0,15 a 0,14. La coesione resta solo nella PILOTA e per l'investimento iniziale.

**Articolato normativo essenziale**

> **Art. 1 (Finalità).** Al fine di garantire l'accesso alla lettura, alla conoscenza e alle competenze digitali, in attuazione degli articoli 3 e 9 della Costituzione e della legge 13 febbraio 2020, n. 15, la biblioteca di pubblica lettura è riconosciuta come servizio di base dei Comuni.
>
> **Art. 2 (Obiettivo di servizio).** 1. Con decreto del Ministro della cultura, d'intesa in Conferenza unificata, sono fissati gli obiettivi di servizio delle biblioteche di pubblica lettura: almeno una biblioteca per Comune o per unione di Comuni, ore minime di apertura con personale, servizi di base gratuiti. 2. Gli obiettivi sono inseriti tra quelli del Fondo di solidarietà comunale e monitorati con l'ISTAT.
>
> **Art. 3 (Fondo per le biblioteche di comunità).** 1. È istituito presso il Ministero della cultura il Fondo per le biblioteche di comunità, con una dotazione di 80 milioni di euro per il 2027, 200 milioni per il 2028 e 330 milioni annui dal 2029 [ESSENZIALE: 30, 90 e 140 milioni, solo per i Comuni sotto l'obiettivo di servizio]. 2. Il Fondo finanzia solo spesa corrente ed è assegnato ai Comuni che cofinanziano almeno in pari misura, ridotta al 30 per cento nelle Regioni del Mezzogiorno e nelle aree interne. 3. Il Comune che riduce le ore di apertura con personale perde il contributo.
>
> **Art. 4 (Biblioteca a scuola).** Le istituzioni scolastiche del primo ciclo stipulano convenzioni con la biblioteca civica per la gestione della biblioteca scolastica, con priorità per le scuole a più alto indice di fragilità. Le convenzioni sono parte dei Patti locali per la lettura.
>
> **Art. 5 (Orari estesi).** Le biblioteche possono aprire in autoservizio con accesso tramite tessera sanitaria o carta d'identità elettronica, solo in aggiunta alle ore con personale previste dall'obiettivo di servizio.
>
> **Art. 6 (Copertura finanziaria).** Agli oneri si provvede: a) per 200 milioni annui dal 2029 [ESSENZIALE: 70] mediante il riordino delle agevolazioni fiscali individuate nell'allegato; b) per la parte restante mediante corrispondente riduzione delle autorizzazioni di spesa del Ministero della cultura indicate nell'allegato. Gli investimenti per l'autoservizio sono a valere sui programmi FESR 2021-2027, previa riprogrammazione.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Norma in legge di bilancio; censimento ISTAT delle biblioteche rispetto agli standard; avvio dell'intesa in Conferenza unificata | MiC, MEF, ISTAT, ANCI, Regioni |
| 12 mesi | Decreto sugli obiettivi di servizio; primo riparto del fondo; prime convenzioni biblioteca-scuola; bando FESR per l'autoservizio | MiC, MIM, Comuni, sistemi bibliotecari |
| Fine legislatura | Fondo a regime dal 2029; 70% dei Comuni sopra l'obiettivo; rapporto pubblico su uso e ore | MiC, ISTAT, Comuni |

**Indicatori**

| KPI | Base | Obiettivo a 3 anni (dato 2029) | Obiettivo a 5 anni (dato 2031) |
|---|---|---|---|
| Utenti delle biblioteche di pubblica lettura | 4,9 milioni (2022, ISTAT) | 5,8 milioni | 6,5 milioni |
| Comuni (o unioni) che rispettano l'obiettivo di servizio | n.d. (censimento ISTAT al primo anno) | 70% | 90% |
| Persone di 6 anni e più che hanno letto almeno un libro in 12 mesi | 57,1% (2024, ISTAT, *Libri e biblioteche*; definizione da verificare) | +2 punti | +4 punti, con divario Sud-Nord ridotto di un terzo |

**Rischi e mitigazione.** *Comuni con poche risorse che non cofinanziano* → cofinanziamento ridotto al Sud e nelle aree interne, gestione in unione. *Autoservizio usato per tagliare il personale* → il contributo si perde se scendono le ore con personale. *Spesa in edifici invece che in servizi* → il fondo paga solo spesa corrente; gli investimenti vanno su FESR. *Effetto solo su chi già legge* → biblioteca a scuola con priorità alle scuole fragili. *Coperture incerte* → le misure su spese fiscali e bilancio MiC vanno individuate dall'agente coperture.

**Fonti.** ISTAT, *Focus biblioteche di pubblica lettura* (2024), https://www.istat.it/wp-content/uploads/2024/07/Focus_Biblioteche_pubblica_lettura.pdf; ISTAT, *Report biblioteche in Italia* (2021, iscritti al prestito 15,2% nel 2019), https://www.istat.it/it/files/2021/04/REPORT_BIBLIOTECHE-IN-ITALIA.pdf; ISTAT, *Libri e biblioteche, anni 2024-2025*, https://www.istat.it/wp-content/uploads/2026/07/Report_Libri-e-biblioteche_Anni-2024-2025.pdf; Eurostat gov_10a_exp, GF08 (in `dati/verifiche/05_istruzione.md`, che verifica anche le 7.473 istituzioni scolastiche); Finlandia, legge 1492/2016, https://www.finlex.fi/en/laki/kaannokset/2016/en20161492; Paesi Bassi, Kamerstuk 36 902 n. 2 (stato dell'approvazione da verificare); Danimarca, biblioteche aperte, https://slks.dk/fileadmin/publikationer/rapporter_oevrige/AAbne_biblioteker._Rapport.pdf. Popolazione residente circa 59 milioni (ISTAT, da verificare all'ultimo dato).

---

## 05-C9 — Zaino culturale a scuola e tariffa sociale della cultura

*Proposta nata dal confronto con il Nord Europa (`benchmark/proposte_nord_europa.md`, codice provvisorio NE-6; analisi in `benchmark/nord_europa_scuola_welfare_cultura.md`, par. 4.2, 4.4 e 4.5). Inserita l'8 novembre 2026. I giudizi sui valori spettano al panel indipendente.*

**Problema in un dato.** La spesa pubblica per i servizi culturali è di **7,6 mld €** nel 2024 e l'intera funzione cultura e ricreazione vale lo **0,9% del PIL** contro l'1,2% UE. Una parte degli aiuti ai giovani passa per carte individuali per i diciottenni: nel 2025 la Carta cultura giovani e la Carta del merito avevano 180 milioni stanziati e ne sono stati impegnati 140 (Eurostat gov_10a_exp, in `dati/verifiche/05_istruzione.md`; OpenBDAP-RGS, Rendiconto 2025, MiC cap. 1430).

**Soluzione.** Ogni alunna e ogni alunno, ogni anno, vive **almeno due esperienze culturali professionali dentro l'orario scolastico**: teatro, musica, danza, cinema, mostre, archivi, siti del patrimonio. Almeno una riguarda il patrimonio del territorio. I soggetti culturali sono scelti con avviso pubblico regionale e criteri di qualità; i luoghi della cultura statali partecipano gratis. È il modello norvegese dello "zaino culturale". Accanto c'è una **tariffa sociale della cultura** su app IO, sul modello fiammingo: per minori e giovani fino a 25 anni con ISEE fino a 15.000 €, sconto dell'**80%** su biglietti e corsi dei soggetti culturali che aderiscono; lo Stato paga il 60% dello sconto, il soggetto culturale o il Comune il 40%. Il diritto si attiva da solo con l'ISEE. Dopo una valutazione pubblica dell'uso delle carte individuali, il Parlamento può spostarne una parte su zaino e tariffa sociale.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Zaino a 20 € pro capite dalla primaria alle superiori; tariffa sociale nazionale | 0,05 / 0,15 / 0,20 → **0,20** (2029) | 1 | SPESE_FISCALI 0,10; RIALLOCAZIONE 0,10 |
| ESSENZIALE | Zaino a 15 € pro capite in primaria e secondaria di primo grado; tariffa sociale nei Comuni capoluogo e nelle aree interne | 0,03 / 0,08 / 0,10 → **0,10** (2029) | 0,5 | RIALLOCAZIONE 0,05; SPESE_FISCALI 0,05 |
| PILOTA | 3 Regioni, tutti i gradi, con tariffa sociale nei loro capoluoghi | 0,01 / 0,02 / 0,02 → 0,02 (2028) | 0,1 | COESIONE_2127 0,02 (FSE+, temporaneo) |

*Come è costruito il costo (stima GovernAI)*: alunne e alunni dalla primaria alle superiori, statali e paritari, tra 6,5 e 7 milioni (MIM, da verificare) × 20 € = 0,13-0,14; tariffa sociale circa 0,05 (partecipazione del 30% degli aventi diritto, da verificare); coordinamento nazionale e piattaforma 0,01. Totale 0,20, come nella proposta d'origine. ESSENZIALE: circa 4,2 milioni di alunne e alunni del primo ciclo (da verificare) × 15 € = 0,06; tariffa sociale ridotta 0,03; coordinamento 0,01. Totale 0,10. **Rispetto alla proposta d'origine** i costi restano uguali, cambiano le coperture: la quota delle carte culturali individuali (RIORDINO_BONUS 0,06-0,10) **non è usata**. La Carta Valore dal 2027 è già usata da RB01 e da 05-C5, la sua dotazione 2027 (180 milioni) è nota solo da fonti di stampa e manca un dato sull'uso per fascia ISEE. Il dato verificato del 2025 (MiC cap. 1430: 180,3 milioni iniziali, 140,3 definitivi, 132,1 pagati) mostra stanziamenti non spesi, e spendere stanziamenti che non si sarebbero spesi non è una copertura. Se l'agente coperture certifica una misura nuova sulle carte, potrà sostituire una parte di SPESE_FISCALI.

**Articolato normativo essenziale**

> **Art. 1 (Finalità).** Al fine di garantire a tutta la popolazione scolastica l'accesso all'arte, allo spettacolo e al patrimonio culturale, in attuazione degli articoli 3, 9 e 34 della Costituzione, sono istituiti lo zaino culturale scolastico e la tariffa sociale della cultura.
>
> **Art. 2 (Zaino culturale).** 1. A decorrere dall'anno scolastico 2027/2028 ogni alunna e ogni alunno delle scuole primarie e secondarie [ESSENZIALE: del primo ciclo] partecipa ad almeno due esperienze culturali professionali all'anno nell'orario scolastico, di cui almeno una sul patrimonio culturale del territorio. 2. Le Regioni formano il catalogo dei soggetti culturali con avviso pubblico, secondo criteri di qualità fissati con decreto del Ministro della cultura e del Ministro dell'istruzione e del merito. 3. I luoghi della cultura statali accolgono gratuitamente le attività. 4. Le esperienze sono preparate in classe con il personale docente.
>
> **Art. 3 (Tariffa sociale della cultura).** 1. I minori e i giovani fino a 25 anni appartenenti a nuclei con ISEE non superiore a 15.000 euro hanno diritto a uno sconto dell'80 per cento sui titoli di accesso e sui corsi dei soggetti culturali aderenti [ESSENZIALE: nei Comuni capoluogo e nelle aree interne]. 2. Lo Stato rimborsa il 60 per cento dello sconto; il restante 40 per cento è a carico del soggetto culturale o del Comune. 3. Il diritto è riconosciuto d'ufficio tramite l'ISEE e reso disponibile sull'app IO, senza domanda.
>
> **Art. 4 (Valutazione).** Il Ministero della cultura, con l'ISTAT, valuta ogni anno la partecipazione culturale per fascia ISEE e pubblica una valutazione dell'uso delle carte culturali individuali, anche ai fini del loro riordino.
>
> **Art. 5 (Coordinamento).** Presso il Ministero della cultura opera un nucleo di coordinamento con il Ministero dell'istruzione e del merito, senza nuove assunzioni.
>
> **Art. 6 (Copertura finanziaria).** Agli oneri, pari a 50 milioni di euro per il 2027, 150 milioni per il 2028 e 200 milioni annui dal 2029 [ESSENZIALE: 30, 80 e 100 milioni], si provvede per metà mediante il riordino delle agevolazioni fiscali individuate nell'allegato e per metà mediante corrispondente riduzione delle autorizzazioni di spesa dei Ministeri della cultura e dell'istruzione indicate nell'allegato, escluse quelle per il personale scolastico.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Norma in legge di bilancio; decreto sui criteri di qualità; progetto della tariffa sociale su app IO con INPS (ISEE) | MiC, MIM, PagoPA, INPS |
| 12 mesi | Cataloghi regionali; zaino attivo dall'a.s. 2027/28; tariffa sociale attiva; prima rilevazione MIM delle esperienze | Regioni, scuole, soggetti culturali, Comuni |
| Fine legislatura | Regime dal 2029; valutazione pubblica sulla partecipazione per ISEE e sulle carte individuali | MiC, ISTAT, Parlamento |

**Indicatori**

| KPI | Base | Obiettivo a 3 anni (dato 2029) | Obiettivo a 5 anni (dato 2031) |
|---|---|---|---|
| Alunni con almeno 2 esperienze culturali professionali nell'anno scolastico | n.d. (rilevazione MIM dal primo anno) | 70% | 95% (PIENA) |
| Divario di partecipazione culturale fuori casa dei 6-17 anni tra primo e ultimo quintile ISEE | n.d. (da calcolare sull'indagine ISTAT *Aspetti della vita quotidiana*) | −15% | −30% |
| Aventi diritto che usano la tariffa sociale almeno una volta l'anno | 0 (misura nuova) | 25% | 35% |

**Rischi e mitigazione.** *Spettacoli senza legame con la didattica* (la critica norvegese) → preparazione in classe e criteri di qualità. *Offerta poco controllata* (la critica francese alla parte collettiva del Pass Culture) → avviso pubblico e controllo regionale. *Aree interne senza offerta* → spettacoli itineranti e trasporto pagato dallo zaino. *Operatori che non aderiscono alla tariffa sociale* → rimborso rapido su piattaforma unica. *Conflitto sulle carte individuali* → nessun taglio prima della valutazione pubblica; la proposta non dipende da quel riordino.

**Fonti.** Eurostat gov_10a_exp, GF08/GF0802 (in `dati/verifiche/05_istruzione.md`); OpenBDAP-RGS, Rendiconto 2025 per capitolo, MiC cap. 1430 (`dati/raw/00b_openbdap_rendiconto_2025_spese_capitolo.csv`); Kulturtanken, lettera di assegnazione 2024, https://cms12.regjeringen.no/contentassets/89353a08c9c74f0abad39907ccb24939/kulturtanken-den-kulturelle-skolesekken-norge-tildelingsbrev-2024.pdf; Città di Gand, UiTPAS con statuto di opportunità, https://stad.gent/nl/cultuur-vrije-tijd/uitpas-met-kansenstatuut; Cour des comptes sul Pass Culture (dicembre 2024), sintesi https://www.artcena.fr/fil-vie-pro/pass-culture-un-bilan-severe-dresse-par-la-cour-des-comptes. Numero di alunne e alunni: MIM, da verificare.

---

*Le proposte che seguono nascono dal confronto sulla ricerca e l'innovazione nelle imprese (`benchmark/ricerca_innovazione.md`), 9 novembre 2026.*

## 05-C10 — Rete nazionale per la ricerca applicata: i centri nati con il PNRR lavorano per le imprese, sul modello Fraunhofer

**Problema in un dato.** Con il PNRR sono nati **5 Centri nazionali** (1,6 mld), **11 Ecosistemi dell'innovazione** (1,3 mld) e **14 Partenariati estesi** (1,61 mld): circa **4,5 mld** in tutto, con scadenza nel 2026 e nessuna regola di finanziamento dopo il PNRR (Camera, monitoraggio PNRR M4C2; MUR, DD 475/2026). Le fondazioni che li gestiscono chiedono ora contributi annuali a università ed enti. In Germania la Fraunhofer ha un bilancio di **3,6 mld €** e riceve il finanziamento di base solo fino a **un terzo** del bilancio per la ricerca a contratto; nel 2024 ha incassato **867 milioni** dalle imprese (Fraunhofer, 2024).

**Soluzione.** Una legge crea la **Rete nazionale per la ricerca applicata**. Ne fanno parte da 15 a 20 nodi, scelti con una valutazione internazionale tra i Centri nazionali, gli Ecosistemi, i Partenariati del PNRR, i centri di competenza e gli istituti applicati degli enti pubblici di ricerca. Ogni nodo è una fondazione con imprese nel consiglio.
- **Regola di finanziamento.** Lo Stato paga **un euro di finanziamento di base per ogni euro di contratti con le imprese**, fino a un terzo del bilancio del nodo. Il resto arriva da contratti e da bandi competitivi (Horizon Europe, PRIN, regioni). Chi non trova clienti riceve meno; dopo tre anni sotto soglia esce dalla rete.
- **PMI.** I contratti con le PMI contano il doppio ai fini del finanziamento di base, per un tetto del 30% della base.
- **Dottorati industriali.** I nodi ospitano **1.500 dottorati industriali l'anno**, cofinanziati al 50% dalle imprese, come i dottorati innovativi del PNRR (DM 117/2023), che non hanno più fondi.
- **Regole comuni.** Contratti tipo per la proprietà intellettuale, tariffe pubbliche, bilancio e risultati in dati aperti.

La valutazione può essere affidata all'Agenzia nazionale della ricerca di 05-C3, se istituita. La rete è il luogo dove le imprese spendono il credito di 01-P13 e dove nascono le prove di fattibilità di 01-P15.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | 15-20 nodi; base fino a 0,35 mld legata ai contratti con imprese; 1.500 dottorati industriali l'anno | 0,10 / 0,20 / 0,30 → **0,40** (2031) | 1 | RIALLOCAZIONE 0,10 (quota del FOE); SPESE_FISCALI 0,15; COESIONE_2834 0,10; SAD 0,05 (nodi su energia e clima) |
| ESSENZIALE | 8 nodi; base fino a 0,17 mld; 750 dottorati industriali l'anno | 0,05 / 0,10 / 0,15 → **0,20** (2030) | 0,5 | RIALLOCAZIONE 0,08; SPESE_FISCALI 0,05; COESIONE_2834 0,05; SAD 0,02 |
| PILOTA | Voucher per le PMI che comprano ricerca da 5 centri PNRR (almeno 2 nel Mezzogiorno), 2027-2029 | 0,02 / 0,05 / 0,05 → 0,05 (2028) | 0,12 | COESIONE_2127 0,05 (FESR, temporaneo) |

*Nota del coordinamento (9 novembre 2026): le quote indicate su COESIONE_2834 sono contate come RIALLOCAZIONE, perché nel registro dei fondi COESIONE_2834 ha capienza minima zero e non è una copertura certa. Se i fondi di coesione 2028-34 saranno assegnati, potranno sostituire la riallocazione.*

*Come è costruito il costo (stima GovernAI)*: la Fraunhofer incassa dalle imprese 867 milioni con un PIL tedesco circa doppio di quello italiano; una rete italiana che arrivi a circa 350 milioni di contratti con imprese nel 2031 riceve fino a 0,35 di base. Dottorati: 1.500 l'anno × 10.000 € l'anno di quota pubblica (metà di una borsa di circa 60.000 € in tre anni) × 3 coorti = 0,045. Valutazione internazionale e segreteria 0,005. Totale 0,40. ESSENZIALE: base 0,17 + dottorati 0,0225 + segreteria 0,005 = 0,20. *Ritmo delle coperture nella PIENA*: 2027 COESIONE_2127 0,05 (attrezzature e voucher PMI, non personale) e RIALLOCAZIONE 0,05; 2028 COESIONE_2127 0,10, RIALLOCAZIONE 0,08, SAD 0,02; 2029 COESIONE_2127 0,10, RIALLOCAZIONE 0,10, SAD 0,05, SPESE_FISCALI 0,05; dal 2031 la composizione a regime. La RIALLOCAZIONE è una quota del Fondo ordinario degli enti di ricerca (FOE, 1.686,5 mln nel 2025, OpenBDAP cap. 7236 MUR), circa il 6%: gli istituti degli enti che entrano nella rete la recuperano solo se trovano clienti.

**Articolato normativo essenziale**

> **Art. 1 (Finalità).** Al fine di collegare la ricerca pubblica alle esigenze delle imprese e di rendere stabili le infrastrutture di ricerca realizzate con il Piano nazionale di ripresa e resilienza, in attuazione degli articoli 9 e 33 della Costituzione, è istituita la Rete nazionale per la ricerca applicata.
>
> **Art. 2 (Nodi della rete).** 1. Possono chiedere di far parte della Rete le fondazioni dei Centri nazionali, degli Ecosistemi dell'innovazione e dei Partenariati estesi finanziati dal PNRR, i centri di competenza ad alta specializzazione e gli istituti di ricerca applicata degli enti pubblici di ricerca. 2. I nodi sono selezionati da un comitato di valutazione composto in maggioranza da persone esperte in servizio all'estero, sulla base della qualità scientifica, della domanda delle imprese e di un piano di attività a cinque anni. I nodi sono non più di venti [ESSENZIALE: otto]. 3. Almeno un terzo dei nodi ha sede principale nel Mezzogiorno.
>
> **Art. 3 (Finanziamento di base condizionato).** 1. Ogni nodo riceve ogni anno un finanziamento di base pari ai ricavi da contratti di ricerca con imprese dell'anno precedente, fino a un terzo del proprio bilancio. 2. I ricavi da contratti con micro, piccole e medie imprese sono conteggiati per il doppio, entro il 30 per cento del finanziamento di base. 3. Il nodo che per tre anni consecutivi non raggiunge una soglia minima di ricavi da imprese, fissata con decreto, esce dalla Rete.
>
> **Art. 4 (Dottorati industriali).** Il Ministero dell'università e della ricerca cofinanzia ogni anno fino a 1.500 [ESSENZIALE: 750] borse di dottorato industriale svolte presso i nodi della Rete e presso imprese, a condizione che l'impresa finanzi almeno la metà della borsa.
>
> **Art. 5 (Regole comuni e trasparenza).** 1. Con decreto sono adottati contratti tipo per la proprietà intellettuale e le tariffe di riferimento. 2. Ogni nodo pubblica in formato aperto bilancio, contratti con imprese per classe dimensionale, brevetti, licenze e dottorati. 3. Ogni cinque anni la Rete è valutata da un comitato internazionale; l'esito è trasmesso alle Camere.
>
> **Art. 6 (Copertura finanziaria).** Agli oneri, pari a 100 milioni di euro per il 2027, 200 milioni per il 2028, 300 milioni per il 2029 e crescenti fino a 400 milioni annui dal 2031 [ESSENZIALE: 50, 100, 150 e 200 milioni dal 2030], si provvede: a) nel triennio 2027-2029, per attrezzature e voucher alle imprese, a valere sui programmi FESR 2021-2027 e, dal 2030, sulla programmazione 2028-2034; b) mediante riduzione della quota del Fondo ordinario per gli enti e le istituzioni di ricerca non legata a programmi, per 100 milioni annui a regime; c) per la parte destinata ai nodi su energia, clima ed economia circolare, mediante quota delle maggiori entrate dalla rimodulazione dei sussidi ambientalmente dannosi; d) per la parte restante mediante il riordino delle agevolazioni fiscali individuate nell'allegato.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Norma in legge di bilancio; ponte di 12 mesi per i centri PNRR che presentano un piano di attività con imprese; avvio del comitato di valutazione | MUR, MIMIT, MEF, fondazioni PNRR |
| 12 mesi | Selezione dei nodi; contratti tipo; primo finanziamento di base sui contratti 2027; primo bando dottorati industriali | MUR, comitato internazionale, nodi |
| Fine legislatura | Rete a regime (2031); prima valutazione quinquennale; uscita dei nodi sotto soglia | MUR, Agenzia nazionale della ricerca (05-C3), Parlamento |

**Indicatori**

| KPI | Base | 3 anni (2029) | 5 anni (2031) |
|---|---|---|---|
| Ricavi dei nodi da contratti con imprese | n.d. (rilevazione dal primo anno) | 200 mln | 350 mln |
| Entrate di università ed enti pubblici di ricerca da licenze | 5,87 mln (2023, Netval 2025) | 8 mln | 12 mln |
| Dottorati industriali avviati nell'anno con cofinanziamento d'impresa | dottorati innovativi PNRR esauriti (DM 117/2023; dato annuo da verificare) | 1.000 | 1.500 |

**Rischi e mitigazione.** *Salvare tutto il PNRR per inerzia* → selezione internazionale e numero massimo di nodi; chi non trova clienti esce. *Contratti fittizi o con imprese collegate* → contratti con imprese controllate dai soci del nodo conteggiati al 50%; audit annuale. *Ricerca di base trascurata* → la rete riguarda solo la ricerca applicata; la ricerca di base resta in 05-C3. *Divario Nord-Sud* → un terzo dei nodi nel Mezzogiorno e contratti con PMI conteggiati il doppio. *Opposizione degli enti di ricerca alla quota del FOE* → la quota resta agli istituti che entrano nella rete e trovano clienti. *Coperture incerte* (spese fiscali e SAD sono misure del menu) → variante ESSENZIALE pronta come ripiego.

**Fonti.** Camera dei deputati, monitoraggio PNRR M4C2, https://temi.camera.it/leg19/pnrr/politiche/OCD54-9/universita-e-ricerca.html; MUR, Focus Centri nazionali, Ecosistemi, Partenariati estesi, https://www.mur.gov.it/sites/default/files/2023-12/M4C2_1.4%20Focus%20per%20Centri%20nazionali.pdf; MUR, DD 475 del 23/4/2026, https://www.mur.gov.it/sites/default/files/2026-04/Decreto%20Direttoriale%20n.%20475%20del%2023-04-2026.pdf; Fraunhofer, finanze, https://www.fraunhofer.de/en/about-fraunhofer/profile-structure/facts-and-figures/finances.html; Comin, Licht, Pellens, Schubert, *Do Companies Benefit from Public Research Organizations? The Impact of the Fraunhofer Society in Germany*, ZEW DP 19-006, 2019, https://www.zew.de/PU80724; UK Catapult Network Review 2023, https://assets.publishing.service.gov.uk/media/6503184897d3960014482f14/catapult-network-review-2023-update.pdf; Netval 2025; MUR, DM 117/2023 (dottorati innovativi, borsa circa 60.000 €, 50% impresa), https://www.mur.gov.it/it/pnrr/misure-e-componenti/m4c2/investimento-33-introduzione-di-dott-innovativi-che; OpenBDAP-RGS, Rendiconto 2025, cap. 7236 MUR. Da verificare: numero esatto degli Ecosistemi (11 secondo il MUR, alcune fonti ne citano 12-13); fondi post-PNRR già decisi per i centri; numero di dottorati innovativi attivati per ciclo.

---

## 05-C11 — Sostegno che resta: insegnanti di sostegno stabili e specializzati, lo stesso insegnante ogni anno, assistenti garantiti

*Aggiunta il 30 novembre 2026 dopo la ricerca sull'equità della scuola (`benchmark/scuola_equita.md`, con `benchmark/scuola_gruppi.md` e `scuola_territori.md`; dati `dati/serie/05b_*`, `05d_*`). Scelta politica di chi guida il progetto: sostegno stabile e specializzato, con gli assistenti per l'autonomia e la comunicazione garantiti come livello essenziale; si paga riusando una parte dei posti che il calo degli alunni renderebbe eccedenti (copertura RA60).*

**Problema in un dato.** Gli alunni con disabilità sono **377.000**, il 4,8% degli iscritti, contro il 2,6% di dieci anni fa (ISTAT, *L'inclusione scolastica degli alunni con disabilità*, a.s. 2024/25; `05d_*`). Il **59,4%** degli insegnanti di sostegno ha un contratto a termine (129.298 su 217.796 nel 2022/23; nel 2015/16 il 70,6% era di ruolo), il **22%** non ha la specializzazione (32% al Nord, 11% al Sud) e il **58%** degli alunni cambia insegnante di sostegno da un anno all'altro (MIM; ISTAT). A circa **18.000** alunni manca l'assistente per l'autonomia e la comunicazione di cui hanno bisogno, e gli alunni per assistente vanno da 2,3 a 9,3 tra le Regioni. Solo il 40% delle scuole è accessibile. Il 55% degli alunni con disabilità non ha un progetto di vita.

**Soluzione.** Tre interventi. 1) **Posti stabili**: i posti di sostegno «in deroga» che si ripetono da almeno tre anni diventano posti di organico, coperti da insegnanti specializzati; chi lavora già sul sostegno senza specializzazione la ottiene con un percorso pagato e compatibile con il lavoro. 2) **Lo stesso insegnante**: l'alunno ha diritto alla continuità con lo stesso insegnante di sostegno per tutto il ciclo, salvo motivi documentati; la famiglia può chiederne la conferma. 3) **Assistenti garantiti**: l'assistenza per l'autonomia e la comunicazione diventa un livello essenziale delle prestazioni, con uno standard nazionale di alunni per assistente e un fondo ripartito ai Comuni e alle Regioni secondo il bisogno; si collega al progetto di vita di 02-C5.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Posti in deroga ricorrenti trasformati in organico con specializzazione + continuità garantita + assistenti come livello essenziale | 0,15 / 0,35 / 0,50 → 0,65 (2030) | 1 | RIALLOCAZIONE 0,50 (RA60, dal 2028); SPESE_FISCALI 0,15 (fondo speciale, anche per il 2027) |
| ESSENZIALE | Specializzazione pagata a chi lavora già sul sostegno + continuità su richiesta della famiglia + assistenti come livello essenziale | 0,08 / 0,20 / 0,28 → 0,30 (2030) | 0,5 | RIALLOCAZIONE 0,22 (RA60); SPESE_FISCALI 0,08 (fondo speciale) |
| PILOTA | Continuità e specializzazione in tre Regioni (Nord, Centro, Sud) con valutazione su apprendimenti e benessere degli alunni | 0,02 / 0,05 / 0,05 → 0,05 (2028) | 0,15 | SPESE_FISCALI 0,05 (fondo speciale) |

Costi stimati da GovernAI: trasformazione dei posti ricorrenti e specializzazione 0,35-0,55 miliardi a regime (gran parte della retribuzione di questi posti è già pagata ai supplenti); assistenti come livello essenziale 0,15-0,25. Gli insegnanti di sostegno sono pagati con una parte dei posti che il calo degli alunni renderebbe eccedenti (RA60), senza licenziamenti.

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 3, 34 e 38 della Costituzione e della Convenzione ONU sui diritti delle persone con disabilità, la presente legge assicura agli alunni con disabilità un sostegno stabile, specializzato e continuo e l'assistenza necessaria.
>
> **Art. 2 (Posti stabili).** 1. I posti di sostegno attivati in deroga per almeno tre anni scolastici consecutivi nella stessa provincia confluiscono nell'organico dell'autonomia, nei limiti delle risorse di cui all'articolo 5, e sono coperti con le procedure di reclutamento vigenti da docenti specializzati. 2. Ai docenti che prestano servizio sul sostegno senza specializzazione è riservata una quota dei posti nei percorsi di specializzazione, stabilita con decreto del Ministro dell'università e della ricerca, di concerto con il Ministro dell'istruzione e del merito. I percorsi sono organizzati in forma compatibile con il servizio, con oneri a carico dello Stato, in coordinamento con i percorsi previsti dal decreto-legge 31 maggio 2024, n. 71 [articolo da verificare].
>
> **Art. 3 (Continuità).** 1. L'alunno con disabilità ha diritto alla continuità del docente di sostegno per l'intero ciclo di istruzione. A tal fine il docente di ruolo assegnato al posto di sostegno vi permane per la durata del ciclo; il vincolo non si applica ai docenti che beneficiano dell'articolo 33, commi 5 e 6, della legge 5 febbraio 1992, n. 104, o dell'articolo 42-bis del decreto legislativo 26 marzo 2001, n. 151, né in caso di gravi e documentati motivi personali o di servizio. I contratti collettivi definiscono le modalità nei limiti della presente legge. 2. La disciplina della conferma del docente a tempo determinato su richiesta della famiglia, di cui al decreto-legge 31 maggio 2024, n. 71 [articolo da verificare], si applica per l'intero ciclo, se il posto è disponibile e il docente acconsente.
>
> **Art. 4 (Assistenza per l'autonomia e la comunicazione).** L'assistenza per l'autonomia e la comunicazione costituisce livello essenziale delle prestazioni. Gli standard, il riparto del fondo nazionale agli enti competenti e il raccordo con il progetto di vita sono definiti con intesa in Conferenza unificata.
>
> **Art. 5 (Copertura finanziaria).** Agli oneri, pari a [150 / 80 / 20] milioni per il 2027, [350 / 200 / 50] per il 2028, [500 / 280 / 50] per il 2029 e [650 / 300 / 50] milioni annui dal 2030, si provvede: a) per gli anni dal 2028, mediante le riduzioni dell'organico dei posti comuni e delle relative autorizzazioni di spesa disposte dall'articolo 8 della legge di attuazione di [05-C12], nella quota indicata per ciascun anno nella tabella allegata; b) per l'anno 2027 e per la parte eccedente, mediante riduzione dell'accantonamento relativo al Ministero dell'istruzione e del merito del fondo speciale di parte corrente, alimentato in legge di bilancio con il riordino delle spese fiscali. Gli oneri di cui all'articolo 2 sono modulati in modo da non superare, in ciascun anno, la quota di cui alla lettera a).

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; censimento dei posti in deroga ricorrenti; intesa sugli standard degli assistenti | Ministero dell'istruzione e del merito, MEF, Conferenza unificata |
| 12 mesi | Primi posti trasformati in organico; percorsi di specializzazione per chi già lavora sul sostegno; fondo per gli assistenti ripartito | Uffici scolastici regionali, università, Comuni |
| Fine legislatura | Continuità garantita per tutto il ciclo; valutazione su apprendimenti e benessere | INVALSI, ISTAT, Osservatorio sull'inclusione |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Insegnanti di sostegno senza specializzazione | 22% (2024/25, ISTAT) | 12% | 5% |
| Alunni che cambiano insegnante di sostegno da un anno all'altro | 58% (2024/25, ISTAT) | 40% | 25% |
| Alunni senza l'assistente di cui hanno bisogno | circa 18.000 (2024/25, ISTAT) | 8.000 | 0 |
| Insegnanti di sostegno a tempo determinato | 59,4% (2022/23, MIM) | 45% | 30% |

**Rischi e mitigazione.** Pochi specializzati disponibili, soprattutto al Nord: percorsi per chi già lavora sul sostegno e posti nelle università. Continuità che blocca la mobilità dei docenti: vale solo se il docente acconsente e il posto è disponibile. Copertura legata al calo degli alunni: serve la certificazione della Ragioneria, e se una legge futura taglia quei posti prima, la copertura si riduce. Assistenti che dipendono dalle risorse dei Comuni: fondo nazionale ripartito secondo il bisogno. Il sostegno dovuto agli alunni con disabilità resta garantito anche se la copertura rende meno. *Controllo giuridico del 30 novembre 2026: serve l'intesa con Regioni e Comuni (Costituzione: «serve un passaggio prima»), fisco condizionato; il riuso dei posti va scritto per legge anno per anno e la Ragioneria deve verificare che quei posti non siano già contati nei conti tendenziali; le correzioni indispensabili sono recepite.*

---

## 05-C12 — Scuola alla pari: tempo pieno almeno al 40% ovunque, classi miste, orientamento senza pregiudizi, italiano per chi arriva, libri e mensa per chi ha poco

*Aggiunta il 30 novembre 2026 dopo la ricerca sull'equità della scuola (`benchmark/scuola_equita.md`, con `benchmark/scuola_territori.md`, `scuola_famiglie.md`, `scuola_gruppi.md`; dati `dati/serie/05b_*`, `05c_*`, `05d_*`). Scelte politiche di chi guida il progetto: tempo pieno almeno al 40% delle classi della primaria in ogni provincia; classi miste per regola; orientamento senza pregiudizi; italiano come seconda lingua come diritto; libri in comodato e mensa gratuita per chi ha ISEE basso; si paga riusando i posti che il calo degli alunni renderebbe eccedenti (RA60) e riducendo la detrazione per le spese di istruzione ai redditi alti (SF27).*

**Problema in un dato.** In Italia conta molto la scuola, e al Sud perfino la classe, in cui capiti: a fine scuola media, in matematica, la scuola frequentata vale +10,8 punti e il reddito della famiglia +6,7; nel Mezzogiorno il 41% delle differenze nei risultati dipende da scuola e classe, 26 punti dalla classe dentro la stessa scuola, contro il 2-5% al Centro-Nord (INVALSI, Rapporti 2025 e 2026). In Calabria abbandona la scuola il 6,5% dei ragazzi, sotto l'obiettivo europeo, ma un ragazzo su cinque finisce la scuola media senza le competenze di base. Il tempo pieno alla primaria riguarda il 55% degli alunni al Centro-Nord e il 24% al Sud (Palermo 6,8%, Milano 97%; MIM, open data 2024/25); solo 8 province del Sud su 38 arrivano al 40%. Sceglie il liceo il 73% dei figli di laureati e il 33% dei figli di chi non ha il diploma, e a parità di voti gli insegnanti consigliano meno spesso il liceo ai ragazzi di famiglie modeste. Gli alunni stranieri appena arrivati hanno un insegnante di italiano solo nelle classi in cui sono almeno il 20%: quasi nessuna. I libri costano 560-800 euro al primo anno della media o della superiore.

**Soluzione.** Cinque interventi. 1) **Tempo pieno almeno al 40%**: in ogni provincia almeno il 40% delle classi della primaria a tempo pieno con mensa, partendo dalle province più lontane; gli insegnanti vengono dai posti che il calo degli alunni libera, e le mense si costruiscono con i fondi europei. 2) **Classi miste per regola**: le classi si formano in modo equilibrato per livello, conoscenza dell'italiano, condizione socio-economica e genere, non per gruppi omogenei, e INVALSI pubblica ogni anno quanto variano i risultati tra le classi della stessa scuola. 3) **Orientamento senza pregiudizi**: ogni consiglio di classe riceve, in forma aggregata e mai per giudicare gli insegnanti, i dati su come sono andati gli alunni a cui aveva consigliato una scuola superiore; i ragazzi bravi di famiglie modeste o di origine straniera hanno un tutoraggio e un orientamento negli ultimi due anni della media. 4) **Italiano per chi arriva**: ogni alunno appena arrivato ha diritto a un numero minimo di ore di italiano come seconda lingua, e chi è nato qui ma è indietro ha l'italiano per lo studio. 5) **Libri e mensa per chi ha poco**: per le famiglie con ISEE basso mensa gratuita e, alla secondaria, libri in comodato gratuito (alla primaria i libri sono già gratuiti per tutti).

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Tempo pieno almeno al 40% in ogni provincia + classi miste + orientamento senza pregiudizi + italiano come seconda lingua + libri e mensa per ISEE basso | 0,10 / 0,30 / 0,50 → 0,85 (2031) | 1 | RIALLOCAZIONE 0,70 (RA60, dal 2028); SPESE_FISCALI 0,15 (SF27 e fondo speciale, anche per il 2027); COESIONE_2127 (mense, una tantum 2027-29) |
| ESSENZIALE | Tempo pieno almeno al 40% solo nelle province sotto il 25% + classi miste + orientamento + italiano come seconda lingua + libri in comodato per ISEE basso | 0,06 / 0,20 / 0,35 → 0,50 (2031) | 0,6 | RIALLOCAZIONE 0,38 (RA60); SPESE_FISCALI 0,12 (SF27 e fondo speciale); COESIONE_2127 (mense) |
| PILOTA | Tempo pieno e libri gratuiti in dieci province del Sud, classi miste e orientamento senza pregiudizi in tutte le scuole, con valutazione | 0,02 / 0,06 / 0,06 → 0,06 (2028) | 0,15 | SPESE_FISCALI 0,06 (SF27) |

Costi stimati da GovernAI: tempo pieno 0,36-0,46 miliardi a regime per circa 187.000 alunni in più, cioè circa 10.000 classi, più 0,3-0,6 una tantum per le mense; libri in comodato e mensa per ISEE basso circa 0,3; italiano come seconda lingua 0,08-0,12; orientamento e tutoraggio 0,03-0,05; classi miste e dati per gli insegnanti meno di 0,01.

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 3 e 34 della Costituzione, la presente legge riduce le differenze di opportunità tra alunni dovute al territorio, alla scuola o alla classe frequentata, alla condizione economica della famiglia e all'origine.
>
> **Art. 2 (Tempo pieno).** 1. L'offerta del tempo pieno nella scuola primaria, con il servizio di mensa, costituisce livello essenziale delle prestazioni da assicurare, su richiesta delle famiglie, ad almeno il [40] per cento delle classi in ciascuna provincia entro l'anno scolastico 2031/32, con priorità alle province con la quota più bassa. Gli standard e il riparto ai Comuni delle risorse per i costi di gestione della mensa sono definiti con intesa in Conferenza unificata. 2. Il fabbisogno di docenti è coperto con i posti resi disponibili dal calo della popolazione scolastica di cui all'articolo 7. 3. La realizzazione delle mense è finanziata con il fondo per l'edilizia scolastica e, negli anni 2027-2029, con i programmi della politica di coesione, previa modifica dei programmi e con spese entro il 31 dicembre 2029, d'intesa con gli enti proprietari.
>
> **Art. 3 (Formazione delle classi).** Il consiglio di istituto, nel definire i criteri generali per la formazione delle classi, assicura l'eterogeneità per livello di apprendimento, competenza nella lingua italiana, condizione socio-economica e genere, secondo i principi stabiliti con decreto del Ministro, nel rispetto dell'autonomia delle istituzioni scolastiche. Non sono raccolti né utilizzati dati sull'origine etnica degli alunni. L'INVALSI pubblica ogni anno, per regione, la quota della variabilità dei risultati dovuta alle differenze tra classi della stessa scuola.
>
> **Art. 4 (Orientamento).** 1. Ogni anno ciascuna istituzione scolastica secondaria di primo grado riceve dall'anagrafe nazionale degli studenti, per ciascun consiglio di classe e per tipo di consiglio orientativo, i dati aggregati sul percorso successivo degli alunni, solo se riferiti ad almeno [dieci] alunni; altrimenti i dati sono aggregati a livello di scuola. I dati servono al miglioramento dell'orientamento e non sono utilizzati per la valutazione dei docenti. Le modalità sono stabilite con decreto del Ministro, sentito il Garante per la protezione dei dati personali, previa valutazione d'impatto. 2. Agli alunni con risultati elevati e condizione socio-economica svantaggiata, secondo l'indicatore INVALSI, o nati all'estero o con cittadinanza non italiana, è assicurato, negli ultimi due anni della scuola secondaria di primo grado, un percorso di tutoraggio e orientamento.
>
> **Art. 5 (Italiano come seconda lingua).** Gli alunni neo arrivati in Italia hanno diritto a un numero minimo di ore di insegnamento dell'italiano come seconda lingua, indipendentemente dalla loro quota nella classe; gli alunni con background migratorio con ritardo nella lingua per lo studio hanno diritto a un percorso dedicato.
>
> **Art. 6 (Libri e mensa).** 1. Per gli alunni appartenenti a nuclei con ISEE inferiore a [15.000] euro, la mensa scolastica è gratuita e, nella scuola secondaria, i libri di testo sono forniti in comodato gratuito; ciò costituisce livello essenziale delle prestazioni. 2. Lo Stato rimborsa per intero agli enti locali e alle istituzioni scolastiche il costo, secondo il riparto definito con intesa in Conferenza unificata. Le risorse si aggiungono a quelle di cui all'articolo 27 della legge 23 dicembre 1998, n. 448. 3. L'onere è valutato e soggetto al monitoraggio di cui all'articolo 17, commi 12 e seguenti, della legge 31 dicembre 2009, n. 196.
>
> **Art. 7 (Copertura finanziaria).** Agli oneri, pari a [100 / 60 / 20] milioni per il 2027, [300 / 200 / 60] per il 2028, [500 / 350 / 60] per il 2029 e [850 / 500 / 60] milioni annui dal 2031, si provvede: a) con le risorse derivanti dall'adeguamento dell'organico dei posti comuni al calo della popolazione scolastica oltre quello già disposto dalla legislazione vigente, attuato solo tramite le cessazioni dal servizio e certificato dalla Ragioneria generale dello Stato (misura RA60); b) quanto a 70 milioni annui dal 2028, con le maggiori entrate derivanti dall'articolo 9 della presente legge; c) per l'anno 2027, e per gli anni in cui la quota di cui alla lettera a) non è sufficiente, mediante riduzione dell'accantonamento relativo al Ministero dell'istruzione e del merito del fondo speciale di parte corrente, alimentato in legge di bilancio con il riordino delle spese fiscali.
> 
> **Art. 8 (Adeguamento dell'organico al calo della popolazione scolastica).** 1. In aggiunta alle riduzioni disposte dalla legislazione vigente, la dotazione organica dei posti comuni del personale docente è ridotta di [x] posti nell'anno scolastico 2028/29, di [y] nel 2029/30 e [così via fino al 2033/34], come indicato nella tabella allegata. 2. Le riduzioni sono attuate esclusivamente non coprendo i posti che si rendono vacanti per cessazione dal servizio; il personale in soprannumero è utilizzato o trasferito secondo le regole della mobilità, senza esuberi. Restano fermi i parametri per la formazione delle classi. 3. Le autorizzazioni di spesa per il personale docente sono ridotte degli importi corrispondenti, indicati nella tabella, e le risorse sono destinate agli interventi della presente legge. 4. La Ragioneria generale dello Stato verifica ogni anno l'effettività delle riduzioni; se sono inferiori, gli interventi sono ridotti in proporzione, fermo il sostegno dovuto agli alunni con disabilità.
>
> **Art. 9 (Detrazione per le spese di istruzione).** 1. All'articolo 15 del testo unico delle imposte sui redditi, approvato con decreto del Presidente della Repubblica 22 dicembre 1986, n. 917, dopo il comma 3-bis è inserito il seguente: "3-ter. In deroga al comma 3-bis, la detrazione per gli oneri di cui al comma 1, lettere e) ed e-bis), spetta per intero se il reddito complessivo non supera 50.000 euro; per la parte eccedente, spetta per la parte corrispondente al rapporto tra l'importo di 120.000 euro, diminuito del reddito complessivo, e 70.000 euro. Il limite di 50.000 euro è aumentato di [5.000] euro per ciascun figlio a carico." 2. Le disposizioni del comma 1 si applicano a decorrere dal periodo d'imposta successivo a quello in corso alla data di entrata in vigore della presente legge.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; mappa delle classi a tempo pieno per provincia; decreto sui criteri di formazione delle classi; programma delle mense con i fondi europei | Ministero dell'istruzione e del merito, Regioni, Comuni |
| 12 mesi | Primo aumento del tempo pieno nelle province più lontane; libri in comodato per ISEE basso; primi dati sui consigli orientativi agli insegnanti | Scuole, Uffici scolastici regionali, INVALSI |
| Fine legislatura | Tempo pieno almeno al 40% in tutte le province; valutazione su apprendimenti e lavoro delle madri | INVALSI, ISTAT, valutatore indipendente |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Province del Mezzogiorno con tempo pieno almeno al 40% | 8 su 38 (2024/25, MIM) | 20 | 38 |
| Variabilità dei risultati tra classi della stessa scuola, Mezzogiorno, matematica a fine media | 26 punti (INVALSI) | 18 | 12 |
| Figli di genitori senza diploma che scelgono il liceo, a parità di voti | divario di 6 punti nei consigli (Carlana e altri, 2026) | 3 | 0 |
| Alunni in ritardo nella lingua alla fine della media, seconda generazione | circa un anno (INVALSI 2026) | 8 mesi | 6 mesi |

**Rischi e mitigazione.** Mense che mancano al Sud: programma con i fondi europei prima dell'aumento del tempo pieno. Classi miste percepite come un limite all'autonomia delle scuole: criteri generali, scelta delle modalità alla scuola. Dati sugli insegnanti usati per giudicarli: dati riservati, solo al docente, mai pubblicati per persona. Copertura legata al calo degli alunni: la riduzione è scritta per legge anno per anno (articolo 8) e gli interventi si riducono in proporzione se rende meno; se una legge futura taglia quei posti prima, la copertura si riduce. *Controllo giuridico del 30 novembre 2026: serve l'intesa con Regioni e Comuni (Costituzione: «serve un passaggio prima»), fisco condizionato; il riuso dei posti va scritto per legge anno per anno e la Ragioneria deve verificare che quei posti non siano già contati nei conti tendenziali; le correzioni indispensabili sono recepite.*

---

## 05-C13 — Insegnanti dove servono: un'indennità nelle scuole difficili, aiuto per la casa a chi insegna lontano, posti vacanti coperti dal ruolo, un mentore per chi comincia

*Aggiunta il 5 dicembre 2026 dopo il secondo giro sull'equità della scuola (`benchmark/scuola2_equita.md`, con `benchmark/scuola2_insegnanti.md`; dati `dati/serie/05f_*`). Scelta politica di chi guida il progetto: i soldi vanno dove servono, con un'indennità nelle scuole più svantaggiate anche per i supplenti e un aiuto per l'affitto a chi insegna lontano da casa, senza stipendi diversi per territorio e lasciando uguale per tutti la tabella nazionale. Nuova copertura RA61 (riorientamento della «formazione incentivata»). Completa 05-C7 «Quota svantaggio», 05-C11 «Sostegno che resta» e 05-C12 «Scuola alla pari», senza ripeterle: qui si parla di chi insegna e di chi tiene in piedi le segreterie.*

**Problema in un dato.**
- **Stipendi.** Un docente italiano guadagna 0,65 di un altro laureato alla primaria e 0,74 alle superiori; nella UE il rapporto è 0,86-0,94. All'ingresso lo stipendio è vicino alla media europea, dopo 15 anni è il 16% sotto (OCSE, dati 2022).
- **Stesso stipendio, affitti diversi.** Un docente di primaria al primo gradino prenderà dal 2027 circa 1.835 euro netti al mese su 12 mesi (stima GovernAI). Un bilocale ai canoni dei nuovi contratti costa il 56% di quel netto a Milano, il 44% a Roma, il 19% a Palermo (Agenzia delle entrate, OMI 2025).
- **Precari.** I supplenti sono passati da 125.000 (14,6%) nel 2016/17 a 237.000 (24,3%) nel 2024/25; in Lombardia sono il 29,3%. Nel 2025/26 sono state fatte 29.685 assunzioni in ruolo sulle 48.504 autorizzate (dati MIM riportati dalla stampa).
- **Scuole difficili.** Un insegnante non di ruolo abbassa i risultati INVALSI dei suoi alunni di circa 0,21 deviazioni standard, e i trasferimenti in uscita si concentrano nelle scuole più difficili, che restano ai docenti meno esperti (studi italiani su dati INVALSI e MIM).
- **Chi comincia e chi regge la scuola.** Ha un mentore il 16% dei nuovi docenti (OCSE 26%). Tra il personale ATA i supplenti sono il 24% e 663 posti di direttore amministrativo sono senza titolare; 439 scuole sono in reggenza (TALIS 2024; dati MIM riportati dalla stampa).

**Soluzione.** Cinque interventi: un'indennità per le scuole difficili, aiuto per la casa a chi insegna lontano, posti vacanti coperti dal ruolo, un mentore per chi comincia, segreterie che reggono. Tutto con dati pubblici.
1. **Un'indennità per le scuole difficili.**
   - Nelle scuole più svantaggiate secondo un indice pubblico basato sui dati INVALSI sulle famiglie degli studenti e sugli abbandoni (il 20% nella versione piena, il 10% nella essenziale), docenti e personale ATA ricevono 2.500 euro lordi l'anno. L'indennità resta anche dopo i rinnovi del contratto, che possono cambiarne la misura.
   - L'indennità spetta anche ai supplenti, in proporzione al servizio.
   - Dal quarto anno nella stessa scuola sale a 3.500 euro; chi resta tre anni ha punti in più nella mobilità. Nessun vincolo nuovo a restare: conviene, non è un obbligo.
   - Sono comprese le scuole delle periferie del Nord e quelle del Sud.
2. **Aiuto per la casa a chi insegna lontano.**
   - Docenti e ATA neoassunti o con supplenza annuale, con sede a più di 100 km dalla residenza, anche se vivono in un altro paese europeo, e in una provincia con affitti alti, ricevono 250 euro al mese per tre anni, senza tasse nei limiti già previsti per chi si trasferisce per un nuovo lavoro.
   - Una quota degli alloggi pubblici e demaniali vuoti diventa residenza per il personale della scuola, d'intesa con Regioni e Comuni.
3. **Posti vacanti coperti dal ruolo.**
   - Ogni posto vacante e disponibile per due anni di fila va al ruolo. Concorsi ogni anno, con graduatorie che restano valide tre anni.
   - Le assunzioni non fatte entro il 31 agosto si recuperano entro dicembre: nessun posto si perde per i tempi stretti.
   - Per i supplenti con almeno tre anni di servizio c'è un percorso abilitante con una prova finale selettiva; per matematica e scienze, dove mancano più docenti, il percorso è gratuito e in orario. Per entrare in ruolo resta il concorso pubblico.
4. **Un mentore per chi comincia.**
   - Ogni docente nei primi due anni ha un mentore della stessa scuola, con 1.200 euro l'anno o due ore di lezione in meno. Si parte dalle scuole dell'intervento 1.
   - Il fondo della «formazione incentivata» va a mentori e formazione in orario nelle scuole difficili; chi ha già iniziato il percorso conserva il premio.
5. **Segreterie che reggono, dati in chiaro.**
   - Concorsi regolari per dirigenti e direttori amministrativi, finché le reggenze non spariscono; in ogni provincia una segreteria di rete per stipendi, contratti e gare delle scuole piccole che aderiscono, senza togliere poteri ai loro dirigenti.
   - Ogni anno il Ministero pubblica in dati aperti, per provincia e materia, posti vacanti, assunzioni, posti scoperti al 1° settembre, supplenze, domande di trasferimento e quanto cambiano i docenti in ogni scuola, sempre in forma aggregata.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Tutti e cinque gli interventi; indennità nel 20% delle scuole più svantaggiate | 0,10 / 0,60 / 1,00 → 1,20 (2030) | 1 | RIALLOCAZIONE 0,13 (RA61); SPESE_FISCALI 1,07 |
| ESSENZIALE | Indennità nel 10% delle scuole più svantaggiate; casa, mentori e segreterie come la piena; posti vacanti al ruolo solo per le materie e le province con più posti scoperti | 0,08 / 0,40 / 0,60 → 0,70 (2030) | 0,6 | RIALLOCAZIONE 0,13 (RA61); SPESE_FISCALI 0,57 |
| ZERO | Solo regole: posti vacanti da due anni al ruolo con recupero delle assunzioni entro dicembre, concorsi annuali, fondo della formazione incentivata spostato su mentori e scuole difficili, dati aperti sui docenti | 0,01 / 0,01 / 0,01 → 0,01 | 0,3 | RIALLOCAZIONE 0,01 |

**Costi stimati da GovernAI** (lo Stato paga anche contributi e IRAP, circa un terzo in più del lordo):
- indennità nelle scuole difficili: 0,32-0,38 miliardi nel 10% delle scuole, 0,65-0,75 nel 20%;
- casa per chi insegna lontano: 0,09-0,15 miliardi, per 30.000-50.000 persone;
- posti vacanti al ruolo: 0,10-0,25 miliardi in più, soprattutto per pagare l'estate a chi oggi è pagato fino al 30 giugno, meno i risarcimenti ai precari evitati;
- mentori: circa 0,05 miliardi; percorsi abilitanti gratuiti in matematica e scienze: circa 0,02;
- dirigenti, direttori amministrativi e segreterie di rete: circa 0,11 miliardi;
- dati aperti: meno di 0,005 miliardi.

Per confronto, un aumento dell'1% a tutti i docenti costa circa 0,4 miliardi l'anno: con la stessa cifra della versione piena si darebbe a tutti circa il 3%.

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 3, 34 e 97 della Costituzione, la presente legge assicura personale stabile ed esperto nelle scuole dove le difficoltà sono maggiori e riduce il ricorso ai contratti a termine.
>
> **Art. 2 (Indennità per le scuole ad alta complessità).** 1. Al personale docente e ATA in servizio nelle istituzioni scolastiche individuate ogni tre anni con decreto del Ministro dell'istruzione e del merito come ad alta complessità, pari al [20] per cento [ESSENZIALE: 10 per cento] delle istituzioni, sulla base dell'indicatore dello status socio-economico e culturale degli studenti rilevato dall'INVALSI e del tasso di abbandono, è destinata un'indennità annua lorda di [2.500] euro, elevata a [3.500] euro dal quarto anno di servizio continuativo nella stessa istituzione. In deroga all'articolo 2, comma 3, del decreto legislativo 30 marzo 2001, n. 165, l'indennità resta dovuta anche dopo i rinnovi contrattuali, che possono rideterminarne la misura nei limiti delle risorse di cui all'articolo 7. 2. L'indennità spetta al personale a tempo determinato in proporzione al servizio prestato. 3. I criteri di attribuzione sono definiti dal contratto collettivo nazionale nei limiti delle risorse di cui all'articolo 7, che sono vincolate a tale finalità. 4. Il servizio di almeno tre anni nelle istituzioni di cui al comma 1 dà luogo a un punteggio aggiuntivo nella mobilità.
>
> **Art. 3 (Contributo per l'alloggio).** Al personale docente e ATA assunto a tempo indeterminato o con supplenza annuale in una provincia in cui il canone medio rilevato dall'Osservatorio del mercato immobiliare supera la soglia fissata con decreto, con sede di servizio distante più di [100] chilometri dalla residenza, anche se situata in un altro Stato membro dell'Unione europea, spetta per tre anni, in deroga all'articolo 2, comma 3, del decreto legislativo 30 marzo 2001, n. 165, un contributo di [250] euro mensili per il canone di un contratto di locazione registrato. Il contributo non concorre a formare il reddito di lavoro dipendente nei limiti e alle condizioni dell'articolo 1, commi 386 e seguenti, della legge 30 dicembre 2024, n. 207, esteso agli anni di erogazione del contributo. Il Ministero, d'intesa con le Regioni, i Comuni e l'Agenzia del demanio, individua immobili pubblici non utilizzati da destinare a residenze per il personale scolastico.
>
> **Art. 4 (Copertura dei posti vacanti).** 1. I posti vacanti e disponibili per due anni scolastici consecutivi sono destinati alle immissioni in ruolo. I concorsi sono banditi ogni anno su base regionale e le graduatorie restano valide per tre anni. 2. Le immissioni in ruolo autorizzate e non effettuate entro il 31 agosto sono effettuate entro il 31 dicembre dello stesso anno scolastico, con decorrenza giuridica dal 1° settembre. 3. All'articolo 2-ter del decreto legislativo 13 aprile 2017, n. 59, i percorsi abilitanti per i docenti con almeno tre anni di servizio si concludono con prova finale selettiva; per le classi di concorso con carenza di candidati sono gratuiti e compatibili con il servizio. Resta fermo l'accesso ai ruoli mediante concorso pubblico.
>
> **Art. 5 (Tutor dei docenti neoassunti).** Ogni docente nei primi due anni di servizio è affiancato da un docente tutor della stessa istituzione, al quale spetta un compenso di [1.200] euro annui o una riduzione dell'orario di insegnamento. Le risorse per la formazione in servizio incentivata di cui all'articolo 16-ter del decreto legislativo 13 aprile 2017, n. 59 [verificare la collocazione], al netto di quelle necessarie a riconoscere il premio ai docenti che alla data di entrata in vigore della presente legge hanno già iniziato il percorso triennale, sono destinate in via prioritaria ai tutor e alla formazione in orario nelle istituzioni di cui all'articolo 2.
>
> **Art. 6 (Dirigenza, segreterie e dati).** 1. I concorsi per dirigente scolastico e per direttore dei servizi generali e amministrativi sono banditi con cadenza regolare fino alla copertura dei posti vacanti. 2. In ogni provincia è istituita, nell'ambito delle reti di scuole di cui all'articolo 7 del decreto del Presidente della Repubblica 8 marzo 1999, n. 275, una segreteria di rete che fornisce servizi amministrativi alle istituzioni scolastiche di minori dimensioni che vi aderiscono, con personale assunto sui posti vacanti; restano ferme le competenze del dirigente scolastico e del direttore dei servizi generali e amministrativi di ciascuna istituzione. 3. Il Ministero pubblica ogni anno in formato aperto, per provincia e classe di concorso, i posti vacanti, le immissioni in ruolo, i posti non coperti, le supplenze, le domande di mobilità e la stabilità del personale per istituzione, in forma aggregata.
>
> **Art. 7 (Copertura finanziaria).** Agli oneri, pari a [PIENA: 0,10 miliardi per il 2027, 0,60 per il 2028, 1,00 per il 2029 e 1,20 miliardi annui dal 2030], si provvede: a) quanto a 0,13 miliardi annui, nei soli anni per i quali sono stanziate, con le risorse di cui all'articolo 16-ter del decreto legislativo n. 59 del 2017 (misura RA61), al netto di quelle di cui all'articolo 5; negli anni successivi, con la riduzione dell'accantonamento di cui alla lettera b); b) per la quota restante, mediante riduzione dell'accantonamento relativo al Ministero dell'istruzione e del merito del fondo speciale di parte corrente, alimentato in legge di bilancio con il riordino delle spese fiscali.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; elenco delle scuole ad alta complessità; atto di indirizzo per il contratto; primo pacchetto di dati aperti sui posti scoperti | Ministero dell'istruzione e del merito, ARAN, INVALSI |
| 12 mesi | Prima indennità nelle scuole difficili; contributo per la casa; recupero delle assunzioni entro dicembre; tutor per i neoassunti | Uffici scolastici regionali, scuole, sindacati |
| Fine legislatura | Valutazione con un confronto tra scuole appena sopra e appena sotto la soglia dell'indice: stabilità dei docenti, risultati INVALSI, posti scoperti | INVALSI, valutatore indipendente |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Supplenti sul totale dei docenti statali | 24,3% (2024/25, MIM) | 19% | 15% |
| Assunzioni in ruolo fatte su quelle autorizzate | 61% (2025/26, dati MIM riportati dalla stampa) | 85% | 95% |
| Nuovi docenti con un mentore | 16% (TALIS 2024) | 40% | 60% |
| Scuole in reggenza | 439 (2025/26, stampa) | 200 | 50 |

**Rischi e mitigazione.**
- **L'indennità divide i colleghi tra scuole:** dipende dalla scuola e non dalla persona, con un indice pubblico rivisto ogni tre anni; chi entra in una scuola difficile la riceve subito.
- **Effetto incerto in Italia:** non esistono valutazioni italiane di incentivi di sede; l'indice permette un confronto tra scuole appena sopra e appena sotto la soglia, e la misura si corregge dopo tre anni.
- **Il contributo per la casa fa salire gli affitti:** è piccolo rispetto al mercato, vale solo con contratto registrato e si affianca agli alloggi pubblici.
- **Mancano candidati per i posti di ruolo:** concorsi annuali, percorsi abilitanti in orario e graduatorie che restano valide tre anni.
*Controllo giuridico del 5 dicembre 2026: compatibile con condizioni. Indennità e contributo per la casa derogano per legge alla regola per cui la paga dei dipendenti pubblici la fissa il contratto, che può comunque cambiarne la misura; l'indennità va anche ai supplenti, come chiede il diritto europeo sul lavoro a termine. Le scuole difficili si scelgono con un criterio scritto nella legge. Il percorso abilitante non sostituisce il concorso. Chi ha già iniziato la formazione incentivata conserva il premio; resta da verificare con la Ragioneria se quelle risorse durano oltre il 2029: se no, la copertura RA61 vale zero dal 2030 e la quota passa al fondo speciale. Le correzioni sono recepite.*

---

## 05-C14 — Studiare sicuri a ogni età: scuole a prova di terremoto, una casa per i borsisti fuori sede, una seconda occasione per gli adulti

*Aggiunta il 5 dicembre 2026 dopo il secondo giro sull'equità della scuola (`benchmark/scuola2_equita.md`, con `benchmark/scuola2_edifici_adulti.md` e `benchmark/scuola2_universita.md`; dati `dati/serie/05e_*`, `05g_*`). Scelte politiche di chi guida il progetto: per gli edifici lo Stato fissa l'ordine dei lavori con un indice di rischio pubblico, dà tecnici ai Comuni piccoli e interviene solo se l'ente non agisce; per l'università la precedenza va alla casa dei borsisti fuori sede, non all'allargamento della soglia; per gli adulti un invito attivo, non un obbligo, e una quota dei Fondi interprofessionali per chi ha meno titolo di studio. Nuova copertura SF32 (detrazione per gli affitti dei fuori sede decrescente per i redditi alti). Completa 05-C2 «Conto personale di competenze», 05-C4 «Più persone con laurea» e 05-C5 «Scuole aperte», senza ripeterle.*

**Problema in un dato.**
- **Edifici a rischio.** In zona sismica 1 o 2 ci sono 17.408 edifici scolastici: solo il 23,7% è progettato o adeguato contro i terremoti e per il 39% lo stato è «non definito». In tutto 12.787 edifici in zona alta non risultano né progettati, né adeguati, né migliorati: 7.895 sono nel Mezzogiorno, 1.190 nella sola provincia di Napoli (MIM, Anagrafe dell'edilizia scolastica; stime GovernAI per i conteggi).
- **Certificati.** Ha l'agibilità il 37% degli edifici e il certificato antincendio il 39%; a Roma l'agibilità c'è nell'11% (MIM). Il fondo ordinario per l'edilizia scolastica ha circa 2,3 miliardi non spesi, e i Comuni piccoli non hanno tecnici per progettare (Corte dei conti).
- **Casa per chi studia.** Nel 2024/25 le domande di posto alloggio agli enti per il diritto allo studio sono 101.866, i posti assegnati 37.592. Le borse a studenti fuori sede sono 131.070, i posti degli enti 46.453, i contributi per l'affitto 8.418. A Milano un fuori sede spende circa 14.500 euro l'anno: anche con la borsa minima ne mancano circa 6.300 (MUR, stime GovernAI).
- **Chi resta indietro.** Tra i 25-34enni è laureato il 66,8% dei figli di laureati e il 12,9% dei figli di chi ha la licenza media (ISTAT 2025). Le università telematiche hanno il 43% delle matricole dal Sud e un abbandono al primo anno del 18,8%, contro il 13,3% degli atenei statali (SVIMEZ, ANVUR 2026).
- **Adulti.** Un terzo degli adulti tra 25 e 64 anni ha al massimo la licenza media (UE 18,8%), circa 10 milioni di persone; il 35% fatica a leggere un testo, il 49% al Sud (Eurostat 2025, OCSE PIAAC 2023). Si forma il 4,4% di chi ha la licenza media e il 20,2% dei laureati. I Fondi interprofessionali ricevono più di 1,2 miliardi l'anno, ma non dicono chi formano per titolo di studio (Eurostat, INAPP).

**Soluzione.** Quattro interventi: ogni scuola in chiaro e in ordine di rischio, un piano per le scuole sicure, una casa per i borsisti fuori sede, una seconda occasione per gli adulti.
1. **Ogni scuola in chiaro.**
   - In tre anni ogni edificio in zona sismica 1 o 2 senza progetto o adeguamento antisismico ha una verifica con un indice di rischio.
   - Ogni edificio ha un fascicolo pubblico in dati aperti: zona sismica, indice di rischio, agibilità, antincendio, amianto, mensa, palestra, barriere, data dell'ultimo controllo dei soffitti. Nasce un registro ufficiale dei crolli.
   - Chi non carica i dati perde la priorità nei fondi; se l'ente non agisce entro novanta giorni da una diffida, lo Stato nomina un commissario.
   - Una struttura tecnica nazionale, o regionale dove la Regione la vuole, progetta e segue i lavori per i Comuni sotto i 5.000 abitanti e per le Province che lo chiedono.
2. **Un piano per le scuole sicure.**
   - Un fondo pluriennale adegua o sostituisce gli edifici in zona 1 e 2 nell'ordine dell'indice di rischio, con un contributo statale più alto per i Comuni piccoli e del Sud.
   - Ogni intervento unisce sicurezza sismica, antincendio, barriere ed efficienza energetica.
   - Dove gli alunni calano si possono unire due edifici vecchi in uno nuovo, ma non si chiude l'unica scuola di un paese: se l'edificio non è sicuro, la scuola si sposta per un periodo in altri locali dello stesso Comune finché non è pronta la nuova sede.
   - Agibilità e antincendio per ogni edificio entro il 2032, oppure un piano dei lavori pubblico con date certe. Finiscono le proroghe generali: le deroghe si danno edificio per edificio.
3. **Una casa per i borsisti fuori sede.**
   - Ogni borsista fuori sede senza posto in residenza riceve un contributo per l'affitto di 150 euro al mese per dieci mesi, 200 nelle città con affitti più alti, con contratto registrato. Diventa parte del livello essenziale della borsa, pagato dallo Stato con il fondo per le borse e ripartito d'intesa con le Regioni.
   - La prima rata della borsa si paga entro il 31 ottobre, poi ogni mese.
   - Per i borsisti al primo anno che non raggiungono i crediti la borsa non si restituisce per intero, si riduce, e c'è un tutor.
   - Le università telematiche pubblicano abbandoni, tempi di laurea ed esiti come gli altri atenei, con lo stesso rapporto minimo tra docenti e studenti e gli esami in presenza, con fino a tre anni per adeguare i corsi già accreditati.
   - Ogni anno il Ministero pubblica iscritti, borsisti, abbandoni e lauree per fascia ISEE e regione, e l'Italia torna nell'indagine europea sulle condizioni degli studenti.
4. **Una seconda occasione per gli adulti.**
   - Ogni adulto senza diploma può prendere la licenza o il diploma con percorsi brevi, a moduli, anche la sera e a distanza, con il riconoscimento di ciò che ha imparato lavorando.
   - 1.500 posti in più nei centri per l'istruzione degli adulti, prima al Sud.
   - Chi ha al massimo la licenza media e si rivolge a un Centro per l'impiego, all'INPS o a un patronato riceve una proposta concreta, con orario, sede e durata. È un invito, non un obbligo. Per i Centri per l'impiego serve un accordo con le Regioni.
   - Nei Fondi interprofessionali almeno il 25% degli avvisi va a lavoratori senza diploma, operai e micro imprese; ogni Fondo pubblica ogni anno chi ha formato per qualifica, titolo di studio, età, sesso, territorio e dimensione d'impresa.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Tutti e quattro gli interventi; piano per le scuole sicure in zona 1 e 2 | 0,15 / 0,75 / 1,10 → 1,10 (2029) | 1 | SPESE_FISCALI 1,10 (di cui SF32 0,03) |
| ESSENZIALE | Scuole in chiaro e tecnici come la piena; piano per le scuole sicure solo in zona 1 e nei Comuni sotto i 5.000 abitanti; casa per i borsisti e seconda occasione come la piena | 0,10 / 0,45 / 0,60 → 0,60 (2029) | 0,55 | SPESE_FISCALI 0,60 (di cui SF32 0,03) |
| ZERO | Solo regole: fascicolo pubblico per edificio e registro dei crolli, fine delle proroghe generali, borsa pagata in tempo e ogni mese, regole uguali per le telematiche, dati sul diritto allo studio, invito attivo per gli adulti e quota del 25% nei Fondi interprofessionali | 0,01 / 0,01 / 0,01 → 0,01 | 0,3 | RIALLOCAZIONE 0,01 |

*Nota del 5 dicembre 2026: la copertura SF32 non è più vincolata al contributo affitto dei borsisti. Il suo gettito va alle risorse generali del programma, perché nel programma intermedio 05-C14 resta «solo regole». Se 05-C14 entra in versione piena o essenziale, il contributo si paga con le spese fiscali come le altre parti della misura. Scelta di chi guida il progetto dopo l'avviso del Tavolo delle decisioni.*

**Costi stimati da GovernAI:**
- verifiche sismiche: 0,19-0,38 miliardi in tutto, in tre anni; fascicolo, registro e struttura tecnica: 0,04-0,06 l'anno;
- piano per le scuole sicure: 0,40-0,60 miliardi l'anno in più del fondo ordinario, per circa 6.000-8.000 edifici in 13 anni; agibilità e antincendio 0,15-0,30 l'anno per cinque anni (stima molto incerta, in parte con i fondi non spesi);
- casa per i borsisti fuori sede: 0,13-0,18 miliardi per circa 85.000-90.000 studenti; borsa al primo anno e tutor: 0,05-0,08;
- seconda occasione per gli adulti: 0,08-0,12 miliardi; quota nei Fondi e dati: costo pubblico quasi nullo.

Le spese per gli edifici calano dopo il 2032, quando finiscono verifiche e certificati. Le mense nuove restano in 05-C12 e le palestre in 05-C5.

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 3, 32, 34 e 117 della Costituzione, la presente legge garantisce la sicurezza degli edifici scolastici, il diritto allo studio degli studenti universitari capaci e meritevoli privi di mezzi che studiano lontano da casa e l'istruzione degli adulti con basso titolo di studio.
>
> **Art. 2 (Fascicolo dell'edificio scolastico).** 1. Gli enti proprietari completano entro tre anni, per ogni edificio scolastico situato nelle zone sismiche 1 e 2 privo di progettazione o adeguamento antisismico, la verifica di vulnerabilità sismica con il relativo indice di rischio, con oneri a carico dello Stato. 2. L'Anagrafe nazionale dell'edilizia scolastica pubblica per ogni edificio, in formato aperto, la zona sismica, l'indice di rischio, le certificazioni di agibilità e prevenzione incendi e gli altri dati indicati con decreto. È istituito il registro dei crolli e dei distacchi negli edifici scolastici. 3. L'ente che non trasmette i dati non accede in via prioritaria ai finanziamenti statali; in caso di inerzia, il Governo esercita il potere sostitutivo ai sensi dell'articolo 120 della Costituzione, secondo la procedura dell'articolo 8 della legge 5 giugno 2003, n. 131, previa diffida con un termine di novanta giorni.
>
> **Art. 3 (Piano per le scuole sicure).** 1. È istituito il Piano nazionale per la sicurezza degli edifici scolastici 2028-2040, adottato d'intesa in Conferenza unificata, che finanzia l'adeguamento o la sostituzione degli edifici nelle zone sismiche 1 e 2 [ESSENZIALE: nella zona sismica 1 e nei Comuni con meno di 5.000 abitanti] secondo l'ordine dell'indice di rischio, con un contributo statale maggiorato per i Comuni con meno di 5.000 abitanti e per quelli delle regioni meno sviluppate. 2. Una struttura tecnica dello Stato, o della Regione che lo chiede, assiste nella progettazione e negli appalti i Comuni con meno di 5.000 abitanti e le Province che ne fanno richiesta. 3. Entro il 31 dicembre 2032 ogni edificio scolastico è dotato del certificato di agibilità e di quello di prevenzione incendi, oppure di un programma pubblico dei lavori con termini certi; le proroghe sono concesse per singolo edificio. 4. Nella programmazione della rete scolastica le Regioni assicurano che l'accorpamento di edifici non comporti la soppressione dell'unica sede scolastica di un Comune o di una frazione; se l'edificio non è sicuro e non può essere adeguato, l'attività è trasferita in via provvisoria in altri locali dello stesso Comune fino alla realizzazione della nuova sede.
>
> **Art. 4 (Diritto allo studio).** All'articolo 7 del decreto legislativo 29 marzo 2012, n. 68, sono apportate le seguenti modificazioni: a) agli studenti fuori sede beneficiari di borsa che non ottengono un posto alloggio spetta un contributo per il canone di locazione registrato di [150] euro mensili per dieci mesi, elevato a [200] euro nei Comuni ad alta tensione abitativa, che costituisce livello essenziale delle prestazioni ed è finanziato con un incremento del Fondo integrativo statale di cui all'articolo 18, ripartito d'intesa in Conferenza Stato-Regioni e trasferito alle Regioni entro il 30 settembre di ogni anno; b) la prima rata della borsa è erogata entro il 31 ottobre e le successive con cadenza mensile; c) per gli studenti al primo anno che non conseguono i crediti richiesti la borsa è ridotta e non revocata per intero. Il Ministero dell'università pubblica ogni anno i dati sul diritto allo studio per fascia ISEE e regione. Le università telematiche sono soggette agli stessi obblighi di trasparenza e requisiti di accreditamento delle altre università, con le modalità e il periodo transitorio, non superiore a tre anni accademici per i corsi già accreditati, stabiliti con decreto del Ministro dell'università e della ricerca, sentita l'ANVUR.
>
> **Art. 5 (Istruzione degli adulti).** 1. I centri provinciali per l'istruzione degli adulti organizzano percorsi brevi e modulari per il conseguimento dei titoli di studio, anche a distanza, con il riconoscimento delle competenze acquisite ai sensi del decreto legislativo 16 gennaio 2013, n. 13. L'organico è incrementato di [1.500] posti, con priorità alle regioni con la quota più alta di adulti senza diploma. 2. I Centri per l'impiego, sulla base di un accordo in Conferenza Stato-Regioni, l'INPS e i patronati offrono alle persone con al più la licenza media un percorso con sede, orario e durata. 3. I fondi paritetici interprofessionali di cui all'articolo 118 della legge 23 dicembre 2000, n. 388, destinano almeno il [25] per cento delle risorse degli avvisi a lavoratori senza diploma, operai e micro imprese e pubblicano ogni anno i dati aggregati sui lavoratori formati.
>
> **Art. 6 (Detrazione per i canoni degli studenti fuori sede).** All'articolo 15 del testo unico delle imposte sui redditi, approvato con decreto del Presidente della Repubblica 22 dicembre 1986, n. 917, nel comma che in deroga al comma 3-bis gradua per reddito le detrazioni di cui al comma 1, lettere e) ed e-bis), introdotto dalla misura SF27, sono aggiunte le parole: "e i-sexies)". La disposizione si applica dal periodo d'imposta successivo all'entrata in vigore della presente legge (misura SF32).
>
> **Art. 7 (Copertura finanziaria).** 1. Agli oneri, pari a [PIENA: 0,15 miliardi per il 2027, 0,75 per il 2028 e 1,10 miliardi annui dal 2029], si provvede mediante riduzione dell'accantonamento del fondo speciale di parte corrente, alimentato in legge di bilancio con il riordino delle spese fiscali, e, per gli investimenti, con i programmi della politica di coesione dove ammissibili. 2. Le maggiori entrate derivanti dall'articolo 6 affluiscono al bilancio dello Stato senza vincolo di destinazione.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; elenco degli edifici da verificare; decreto sul fascicolo dell'edificio; contributo per la casa nei bandi per le borse 2027/28 | Ministero dell'istruzione e del merito, Ministero dell'università, Regioni, enti per il diritto allo studio |
| 12 mesi | Prime verifiche sismiche; struttura tecnica operativa; borse pagate ogni mese; percorsi brevi nei centri per gli adulti; quota nei Fondi interprofessionali | Comuni, Province, CPIA, Centri per l'impiego, Fondi interprofessionali |
| Fine legislatura | Tutti gli edifici verificati; primi cantieri del piano in ordine di rischio; valutazione su abbandoni dei borsisti e titoli presi dagli adulti | MIM, MUR, INVALSI, ISTAT, valutatore indipendente |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Edifici in zona sismica 1-2 senza verifica o adeguamento | 12.787 (MIM, stima GovernAI) | 6.000 | 0 |
| Edifici scolastici con agibilità | 37% (MIM) | 50% | 70% |
| Borsisti fuori sede senza posto letto né contributo per l'affitto | circa 88.000 (2024/25, stima GovernAI su dati MUR) | 20.000 | 0 |
| Adulti con al più la licenza media che si sono formati nelle ultime 4 settimane | 4,4% (2025, Eurostat) | 6% | 8% |

**Rischi e mitigazione.**
- **Più fondi diventano più residui:** prima la struttura tecnica e le verifiche, poi i soldi, a graduatoria sul rischio e non a sportello.
- **Accorpamenti che svuotano i paesi:** la legge vieta di sopprimere l'unica scuola di un Comune o di una frazione.
- **Il contributo per l'affitto fa salire i canoni:** vale solo con contratto registrato ed è piccolo rispetto al mercato; si affianca alle residenze di 05-C4.
- **Gli adulti non rispondono all'invito:** percorsi brevi, la sera e a distanza, con il riconoscimento di ciò che sanno già; si misura chi risponde e si corregge.
- **La quota nei Fondi riduce la libertà delle imprese:** riguarda solo gli avvisi e lascia ai Fondi la scelta dei corsi.
*Controllo giuridico del 5 dicembre 2026: compatibile con condizioni; servono l'intesa con Regioni ed enti locali per il piano delle scuole sicure e per il contributo dei borsisti, che come livello essenziale è finanziato dallo Stato. Il commissario segue la procedura di legge, con una diffida di novanta giorni. Il divieto di chiudere l'unica scuola di un paese ha un'eccezione per la sicurezza, con trasferimento provvisorio nello stesso Comune. Le telematiche hanno fino a tre anni per adeguarsi. La quota del 25% nei Fondi interprofessionali è proporzionata perché gestiscono un contributo obbligatorio. La detrazione per gli affitti dei fuori sede segue le stesse regole di SF27, con 5.000 euro in più di soglia per figlio. Le correzioni sono recepite.*
