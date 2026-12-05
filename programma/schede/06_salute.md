# Schede pronte — Area 06 Salute

*Agente ministeriale Salute di GovernAI, 7 novembre 2026. Fonti: dossier `ministeri/06_salute.md`, verifica `dati/verifiche/06_salute.md`, serie `dati/serie/06_*.csv`, registro `registro/fondi.csv`, giudizio del panel `motore/esito.md`. Varianti e coperture: `programma/varianti/06_salute.csv`. La scheda C7 (fine vita) è valoriale e resta fuori dal programma finanziato.*

## Premessa: il vincolo che guida tutte le schede

- **Il FSN non basta.** Il DDL di bilancio 2027 porta il FSN a 146,3 mld nel 2027 (+3,4 mld), poi la crescita scende sotto 1 mld l'anno (147,2 nel 2028; serie `06_fsn_pil.csv`). Quell'incremento è già destinato (tariffe, liste d'attesa 300 mln, indennità PS 380 mln, tetti farmaceutici). La capienza nuova del FSN è 0–0,5 mld (`registro/fondi.csv`), cioè **0 nello scenario prudente**.
- **Di conseguenza** le varianti ESSENZIALE e PILOTA usano solo fondi generali (spese fiscali, accise salute, riallocazione, riordino bonus) o la coesione 2021-27 per le sperimentazioni temporanee. Il FSN compare solo nelle varianti PIENE, per piccole quote (0,5 mld in tutto), e solo se il menu attiva la misura **FSN-INT** generata da C6.
- **Nessun risparmio atteso è usato come copertura**: ricoveri evitati, appropriatezza ed emersione del lavoro di cura si contano solo ex post.
- **Priorità dell'area** (giudizio del panel): con la Carta 1 C2 personale e C3 Case della Comunità erano nel nucleo robusto. Con la Carta 2.0 (8 novembre 2026) sono «dipendenti dai valori»: C3 restava nella prima metà della classifica nel 74% delle combinazioni di pesi, appena sotto la soglia del nucleo (75%), C2 nel 55%. *Aggiornamento del 12 novembre 2026: con l'ultimo ricalcolo del motore C3 è all'81% ed è di nuovo nel nucleo robusto (`motore/esito.md`). Aggiornamento del 13 novembre 2026: C2 era entrata nel programma intermedio come PILOTA (0,35 mld), ma è uscita la sera stessa, quando la verifica delle coperture sul rendiconto dello Stato ha tolto circa 0,75 mld di risorse; è la prima misura da reinserire se una copertura viene certificata più alta.* C6 è a costo quasi zero ed entra sempre. Pacchetto minimo consigliato: **C6 ZERO o PIENA + C2 ESSENZIALE + C3 ESSENZIALE + C1 ZERO**, circa 2,2–2,5 mld a regime.

### Misure di copertura che l'agente coperture dovrebbe inserire nel menu

| Codice | Misura | Fondo | Gettito (stima GovernAI) | Chi paga |
|---|---|---|---|---|
| SF-SAN1 | Detrazione IRPEF 19% delle spese sanitarie decrescente tra 50.000 e 120.000 € di reddito; salve le spese per disabilità e patologie croniche gravi | SPESE_FISCALI | 0,4–0,7 mld (da verificare sul Rapporto spese fiscali 2025) | redditi alti |
| SF-SAN2 | Tetto alla deducibilità dei contributi ai fondi sanitari integrativi (oggi 3.615,20 €) e all'esenzione dei piani sanitari aziendali oltre 75.000 € di reddito | SPESE_FISCALI | 0,2–0,4 mld (da verificare) | redditi alti, fondi integrativi |
| SF-SAN3 | Riassorbimento nel budget di cura (C4) delle agevolazioni per assistenti familiari e assistenza personale oltre una soglia di reddito | SPESE_FISCALI | da quantificare | famiglie con redditi alti |
| AS-SAN1 | Allineamento graduale delle accise su sigarette, trinciato e tabacco riscaldato verso i paesi UE con accisa più alta, oltre i 112 mln del DDL 2027 (art. 33) | ACCISE_SALUTE | 0,5–1,0 mld, decrescente | fumatori, filiera del tabacco |
| AS-SAN2 | Accisa sui superalcolici +20% | ACCISE_SALUTE | 0,1–0,2 mld | chi consuma superalcolici |
| R-SAN1 | Abrogazione della riduzione del payback per le aziende che investono (DDL 2027, art. 71) | RIALLOCAZIONE | 0,16 mld | industria farmaceutica |
| R-SAN2 | Riduzione per legge del tetto di spesa per beni e servizi non sanitari degli enti SSN, con gare centralizzate | RIALLOCAZIONE | 0,3–0,5 mld | fornitori SSN |
| RB-SAN1 | Fusione nel budget di cura di trasferimenti permanenti frammentati per persone anziane e caregiver | RIORDINO_BONUS | da quantificare con l'area 02 | nessuno perde a parità di bisogno |
| FSN-INT | Riallocazione interna al FSN da budget unico del farmaco, biosimilari e gare centralizzate, certificata con la riduzione per legge del tetto corrispondente | FSN | 0,2–0,5 mld | fornitori e industria |

Il gettito della sugar tax (circa 0,34 mld/anno dal 1/7/2027) è già nei saldi del DDL 2027 e non è conteggiato come risorsa nuova.

---

## 06-C1 — Tempo garantito o rimborso

### Problema in un dato
Il 2,5% delle persone di 16 anni e più ha rinunciato a cure mediche necessarie per costi, distanza o attese nel 2025, contro l'1,9% del 2024 e il 2,4% della media UE; la sola attesa pesa per lo 0,9% (Eurostat, EU-SILC hlth_silc_08, 2025; serie `06_bisogni_non_soddisfatti.csv`). Le famiglie pagano di tasca propria 42,4 mld, il 22,3% della spesa sanitaria corrente (ISTAT-SHA via Eurostat hlth_sha11_hf, 2025; serie `06_spesa_sanitaria_finanziamento.csv`).

### Soluzione
Se il CUP non colloca una prestazione nei tempi della classe di priorità, il sistema offre in automatico un'alternativa (altra struttura pubblica, intramoenia, privato accreditato) al costo del solo ticket. La differenza la paga l'ASL inadempiente; dopo due trimestri di ritardo si sospende l'intramoenia nelle specialità critiche. Agenda unica CUP, richiamo attivo e criteri RAO vincolanti governano l'appropriatezza.

| Variante | Contenuto | Costo a regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Tutte le classi U, B, D, P | 1,0 mld (2029) | 1,0 | SPESE_FISCALI 0,5; RIALLOCAZIONE 0,4; FSN 0,1 |
| ESSENZIALE | Garanzia automatica per le classi B e D | 0,5 mld (2028) | 0,6 | SPESE_FISCALI 0,3; RIALLOCAZIONE 0,2 |
| ZERO | Solo agenda unica, richiamo attivo, RAO, audit, sospensione intramoenia | 0 | 0,25 | — |

### Articolato normativo essenziale
**Art. 1 (Finalità).** Al fine di rendere esigibile il diritto ai tempi massimi di attesa previsti dal Piano nazionale di governo delle liste d'attesa, il presente articolo disciplina la garanzia automatica di erogazione delle prestazioni specialistiche ambulatoriali.

**Art. 2 (Garanzia automatica).** 1. Quando il sistema di prenotazione non è in grado di assicurare la prestazione entro il tempo massimo previsto per le classi di priorità B e D [PIENA: U, B, D e P], l'azienda sanitaria propone d'ufficio, entro 48 ore, la prestazione presso altra struttura pubblica, in regime di libera professione intramuraria o presso una struttura privata accreditata, nei tempi previsti. 2. All'assistito è richiesta la sola quota di partecipazione alla spesa, se dovuta. 3. La differenza di costo è posta a carico del bilancio dell'azienda sanitaria inadempiente.

**Art. 3 (Agenda unica e appropriatezza).** 1. Entro sei mesi dall'entrata in vigore, le Regioni e le Province autonome assicurano che tutte le agende delle strutture pubbliche e private accreditate siano gestite dal CUP regionale; sono vietate le agende chiuse. 2. Le prescrizioni con classe di priorità applicano i criteri dei raggruppamenti di attesa omogenei definiti con decreto del Ministro della salute, previa intesa in Conferenza Stato-Regioni. 3. L'Agenas effettua audit sui prescrittori con quote di priorità B superiori di oltre il 50% alla media regionale.

**Art. 4 (Sanzioni organizzative).** Nelle aziende che superano le soglie di ritardo per due trimestri consecutivi, o nelle quali, per una prestazione erogata fuori dai tempi massimi, il rapporto tra prestazioni in libera professione intramuraria e prestazioni istituzionali supera la soglia fissata con il decreto dell'articolo 3, comma 2, è sospesa l'attività libero-professionale intramuraria per quella prestazione, fino al rientro nei tempi o sotto la soglia. La sospensione è disposta dal direttore generale con provvedimento motivato, comunicato ai dirigenti interessati, e fa salve le prestazioni già prenotate. Il Ministero della salute può esercitare i poteri sostitutivi previsti dall'articolo 120 della Costituzione.

**Art. 5 (Monitoraggio e revisione).** L'Agenas monitora l'attuazione tramite la Piattaforma nazionale delle liste d'attesa. Dopo 24 mesi Agenas e Ufficio parlamentare di bilancio valutano la misura; se la spesa per prestazioni alternative supera del 30% le previsioni senza riduzione dei tempi, il Ministro propone la revisione del meccanismo.

**Art. 6 (Copertura finanziaria).** Agli oneri, pari a 300 mln nel 2027 e 500 mln annui dal 2028 [PIENA: 500 mln nel 2027, 900 mln nel 2028 e 1.000 mln dal 2029], si provvede mediante le maggiori entrate derivanti dalla rimodulazione della detrazione per spese sanitarie di cui all'articolo 15, comma 1, lettera c), del TUIR per i redditi superiori a 50.000 euro, e mediante le minori spese derivanti dalla riduzione del limite di spesa per beni e servizi non sanitari degli enti del SSN. Le somme sono ripartite tra le Regioni in proporzione alle prestazioni fuori soglia rilevate dalla Piattaforma.

### Cronoprogramma
| Fase | Ministero della Salute | Regioni | AGENAS | ASL |
|---|---|---|---|---|
| Primi 100 giorni | Norma in legge di bilancio; schema di DM sulla garanzia e sui RAO; intesa sul Piano nazionale 2026-28 | Censimento delle agende chiuse | Estende la Piattaforma a tutte le prestazioni del nuovo Piano | Nominano il responsabile unico dell'accesso |
| 12 mesi | Adozione del DM; primo riparto delle risorse | Agenda unica CUP con il privato accreditato in tutte le Regioni | Primo rapporto trimestrale per ASL; avvio audit sui prescrittori | Garanzia automatica attiva per B e D; richiamo attivo |
| Fine legislatura | Valutazione a 24 mesi e revisione; eventuale estensione a P | Premialità legata ai tempi nella verifica LEA | Valutazione con UPB | ≥ 90% di prestazioni B e D nei tempi |

### Indicatori
| KPI | Base | Obiettivo 3 anni | Obiettivo 5 anni |
|---|---|---|---|
| Persone con bisogni di cure non soddisfatti per costo, distanza o attesa | 2,5% (2025, Eurostat hlth_silc_08) | ≤ 1,9% | ≤ 1,5% |
| Bisogni non soddisfatti per sola attesa | 0,9% (2025, Eurostat hlth_silc_08) | ≤ 0,6% | ≤ 0,4% |
| Prestazioni B e D erogate nei tempi | 3,2 mln prenotazioni fuori dai tempi nei primi nove mesi del 2026 (Agenas, Bollettino liste d'attesa n. 1, dati al 30/9/2026); prime visite nei tempi: B 80,6%, D 73,4% | 80% nei tempi | ≥ 90% nei tempi |
| Rinuncia a visite ed esami per regione (ISTAT, BES) | 9,6% (2025), da 5,3% a 19,5% | ≤ 8% e nessuna regione oltre 12% | ≤ 6% |
| Prescrizioni in classe P (programmabile) | 34,9% (2026), fino all'85,4% in Basilicata | verifica obbligatoria sopra il 50% | nessuna regione sopra il 50% |
| Rapporto tra intramoenia e attività pubblica, per prestazione e azienda | 16% per le visite (2023), oltre il 100% in alcune aziende | pubblicato per tutte le aziende | ≤ 15% nelle prestazioni fuori tempo |

**Come si misura (aggiunta del 29 novembre 2026).** L'indicatore ufficiale dice se la Regione rispetta la classe assegnata, non se la persona è curata quando ne ha bisogno: tra le Regioni la quota di prenotazioni nei tempi non ha legami con la rinuncia alle cure (correlazione di rango +0,21), e chi prescrive molto in classe P risulta puntuale sulla carta (`benchmark/sanita_accesso.md`). Per questo si misurano anche i tempi dalla prescrizione, la rinuncia ISTAT per regione, la quota di classe P con verifica sopra il 50% e il rapporto tra intramoenia e attività pubblica per prestazione; la sospensione dell'intramoenia scatta anche quando questo rapporto supera la soglia nelle prestazioni fuori tempo.

### Rischi e mitigazione
- **Domanda inappropriata indotta**: RAO vincolanti, audit sui prescrittori, allarme di spesa per ASL.
- **Spostamento verso il privato**: la sospensione dell'intramoenia e l'agenda unica spingono il pubblico a riorganizzarsi; revisione triennale delle quote.
- **Resistenza delle Regioni**: misura agganciata alla verifica LEA e alla premialità; poteri sostitutivi come ultima istanza.
- **Costo sottostimato** (non c'è una stima ufficiale): clausola di revisione al 30% di scostamento.

---

## 06-C2 — Patto per il personale infermieristico e la medicina generale

### Problema in un dato
L'Italia ha 6,9 infermiere e infermieri in attività ogni 1.000 abitanti (2024: 407.750 persone) contro 9,2 della media OCSE, mentre il personale medico è a 5,75 ogni 1.000, sopra la media OCSE di 3,9: il rapporto tra personale infermieristico e medico è 1,2 (Eurostat hlth_rs_prs2, 2024, serie `06_personale_sanitario.csv`; OCSE, *Health at a Glance 2025*). Il problema è il mix professionale e la distribuzione, non la quantità complessiva di personale medico.

### Soluzione
Più personale infermieristico formato e trattenuto dove serve (borse con vincolo SSN, indennità di area disagiata, carriera di pratica avanzata con prescrizione limitata), e una medicina di famiglia che lavora in squadra nelle Case della Comunità. Il task shifting regolato libera tempo medico per i casi complessi. È la condizione perché C3 funzioni.

| Variante | Contenuto | Costo a regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Pacchetto completo, inclusa la doppia opzione MMG (dipendenza o convenzione con ore in CdC) e la specializzazione universitaria in medicina generale | 2,5 mld (2030) | 1,0 | SPESE_FISCALI 1,0; ACCISE_SALUTE 0,8; RIALLOCAZIONE 0,55; FSN 0,15 |
| ESSENZIALE | Indennità mirata (100.000 unità di personale infermieristico), borse, monte ore MMG in CdC in convenzione, pratica avanzata | 1,4 mld (2029) | 0,6 | SPESE_FISCALI 0,6; ACCISE_SALUTE 0,5; RIALLOCAZIONE 0,3 |
| PILOTA | 4 Regioni e aree interne, 5.000 borse, pratica avanzata in 50 CdC | 0,35 mld (2029) | 0,2 | SPESE_FISCALI 0,2; ACCISE_SALUTE 0,15 |

### Articolato normativo essenziale
**Art. 1 (Finalità).** Al fine di colmare il divario nella dotazione di personale infermieristico e di rafforzare l'assistenza primaria, la presente legge reca misure per la formazione, la permanenza nel Servizio sanitario nazionale e l'organizzazione del lavoro delle professioni sanitarie del territorio.

**Art. 2 (Borse di studio con impegno di servizio).** 1. È istituito presso il Ministero della salute un fondo per borse di studio destinate a studentesse e studenti dei corsi di laurea in infermieristica, di importo pari a 5.000 euro annui. 2. Chi riceve la borsa si impegna a prestare servizio nel SSN per almeno tre anni dopo il conseguimento del titolo, con priorità nelle aziende con carenza certificata; in caso di inadempimento restituisce le somme percepite.

**Art. 3 (Indennità di area disagiata).** Al personale dipendente del SSN appartenente al profilo infermieristico in servizio nelle aree interne e nelle aziende con rapporto tra personale infermieristico e popolazione inferiore alla soglia fissata con decreto del Ministro della salute, d'intesa con la Conferenza Stato-Regioni, è riconosciuta un'indennità annua lorda fino a 3.000 euro, legata alla permanenza in servizio. L'indennità non è cumulabile con l'indennità di pronto soccorso.

**Art. 4 (Infermiere di pratica avanzata).** Il Governo è delegato ad adottare, entro dodici mesi, uno o più decreti legislativi per istituire la laurea magistrale a indirizzo clinico e il profilo dell'infermiere di pratica avanzata, con facoltà di prescrizione limitata di presidi e farmaci per la cronicità secondo protocolli nazionali, definendo la responsabilità professionale.

**Art. 5 (Medicina generale nelle Case della Comunità).** 1. L'accordo collettivo nazionale della medicina generale prevede un monte ore settimanale obbligatorio presso le Case della Comunità e l'esercizio in forma aggregata. 2. [PIENA] Il medico può optare per il rapporto di lavoro dipendente presso le Case della Comunità; il corso di formazione specifica in medicina generale è trasformato in scuola di specializzazione universitaria.

**Art. 6 (Copertura finanziaria).** Agli oneri, pari a 400 mln nel 2027, 900 mln nel 2028 e 1.400 mln annui dal 2029 [PIENA: 600, 1.200, 1.800 mln e 2.500 dal 2030], si provvede mediante le maggiori entrate derivanti dalla rimodulazione delle agevolazioni fiscali sulle spese sanitarie e sui contributi ai fondi sanitari integrativi per i redditi elevati, dall'aumento delle aliquote di accisa sui tabacchi lavorati e dalla riduzione del limite di spesa per beni e servizi non sanitari degli enti del SSN.

### Cronoprogramma
| Fase | Ministero della Salute | Regioni | AGENAS | ASL |
|---|---|---|---|---|
| Primi 100 giorni | DDL delega in CdM; fondo borse in legge di bilancio; DM sulle soglie di carenza; atto di indirizzo SISAC per l'ACN | Mappa delle aree disagiate | Metodo di calcolo del fabbisogno di personale per ASL | Ricognizione dei posti vacanti |
| 12 mesi | Delega approvata; primi bandi borse (a.a. 2027/28) con il MUR | Programmazione posti nei corsi di laurea in aumento | Prima rilevazione di permanenza e dimissioni | Indennità erogata; ore MMG in CdC nei contratti |
| Fine legislatura | Decreti legislativi su pratica avanzata e (PIENA) specializzazione MMG; valutazione a 5 anni | Infermieri di pratica avanzata nelle CdC | Valutazione dell'effetto sulle iscrizioni | Organici territoriali allo standard DM 77 |

### Indicatori
| KPI | Base | Obiettivo 3 anni | Obiettivo 5 anni |
|---|---|---|---|
| Personale infermieristico in attività per 1.000 abitanti | 6,92 (2024, Eurostat hlth_rs_prs2) | 7,3 | 7,7 (8 entro il 2035) |
| Rapporto tra personale infermieristico e medico | 1,2 (2024, Eurostat hlth_rs_prs2) | 1,3 | 1,4 |
| Posti di medicina generale scoperti | oltre 5.500 (Gimbe 2025, da verificare su dati SISAC) | -25% | -50% |

### Rischi e mitigazione
- **Conflitto con gli ordini medici sul task shifting**: protocolli nazionali condivisi, responsabilità chiarita per legge, sperimentazione valutata.
- **Incentivi che spostano personale senza aumentarlo**: indennità legate alla permanenza e ai nuovi posti; borse con vincolo SSN.
- **Effetti lenti** (3–5 anni per le prime lauree): la PILOTA misura presto l'effetto dell'indennità; clausola di revisione se le iscrizioni non crescono del 30%.
- **Reclutamento estero non etico**: rispetto del Codice OMS.

---

## 06-C3 — Case della Comunità vive

### Problema in un dato
Al 31/12/2025 solo 66 Case della Comunità su 1.715 programmate erano pienamente operative (3,9%); 781 (45,5%) avevano almeno un servizio attivo; gli Ospedali di Comunità con almeno un servizio erano 163 su 594 (Agenas, Report nazionale DM 77, II semestre 2025; verificato in `dati/verifiche/06_salute.md`). Il target PNRR è chiuso al 30/6/2026: senza fondi di gestione restano muri senza servizi.

### Soluzione
Un "contratto di prossimità" triennale per ogni CdC: fondo nazionale vincolato con quota base e quota a risultato (ore di apertura medica e infermieristica, persone con malattie croniche prese in carico, ADI). Ogni hub garantisce MMG h12 (dal C2), infermiere di famiglia, prelievi e diagnostica di base, sportello sociale unico con il Comune. I costi di personale MMG e infermieristico stanno in C2 e non si contano due volte.

| Variante | Contenuto | Costo a regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Tutte le 1.715 CdC e i 594 OdC | 1,5 mld (2030) | 1,0 | SPESE_FISCALI 0,5; RIALLOCAZIONE 0,45; ACCISE_SALUTE 0,4; FSN 0,15 |
| ESSENZIALE | Le 1.038 CdC hub del target PNRR, con perequazione per le Regioni in ritardo | 0,8 mld (2029) | 0,6 | SPESE_FISCALI 0,3; RIALLOCAZIONE 0,3; ACCISE_SALUTE 0,2 |
| PILOTA | 150 CdC hub in 5 Regioni del Mezzogiorno per 3 anni | 0,15 mld (2029) | 0,15 | COESIONE_2127 0,15 (FESR/FSE+, temporaneo) |

### Articolato normativo essenziale
**Art. 1 (Finalità).** Al fine di garantire il pieno funzionamento delle Case della Comunità e degli Ospedali di Comunità realizzati con la Missione 6 del PNRR, secondo gli standard del decreto ministeriale 23 maggio 2022, n. 77, è istituito il Fondo per i contratti di prossimità.

**Art. 2 (Fondo per i contratti di prossimità).** 1. Il Fondo, con dotazione di 300 mln nel 2027, 600 mln nel 2028 e 800 mln annui dal 2029 [PIENA: 400, 900, 1.300 mln e 1.500 dal 2030], è vincolato alle spese di gestione delle Case della Comunità hub, all'assistenza domiciliare integrata e all'integrazione socio-sanitaria. 2. Il Fondo è ripartito per il 60% come quota base, in proporzione alla popolazione servita con una quota di perequazione per le Regioni con minori strutture operative, e per il 40% come quota a risultato.

**Art. 3 (Contratto di prossimità).** 1. Per ogni Casa della Comunità hub l'azienda sanitaria, il Comune o l'ambito territoriale sociale e il personale medico dell'aggregazione funzionale stipulano un contratto triennale che fissa: orari di apertura medica e infermieristica, servizi minimi, numero di persone con malattie croniche in carico, obiettivi di assistenza domiciliare. 2. La quota a risultato è erogata in base agli indicatori rilevati da Agenas.

**Art. 4 (Assistenza domiciliare).** Le Regioni assicurano l'assistenza domiciliare integrata ad almeno il 10% della popolazione di 65 anni e più, con un'intensità minima di accessi definita con decreto del Ministro della salute.

**Art. 5 (Poteri sostitutivi).** Se entro diciotto mesi dall'assegnazione una Regione non attiva i servizi minimi in almeno il 50% delle Case della Comunità hub, il Ministro della salute, previa diffida, dispone l'affiancamento di Agenas e, in caso di persistente inadempienza, esercita i poteri sostitutivi. A tre anni le strutture sotto la soglia minima di attività sono riconvertite.

**Art. 6 (Copertura finanziaria).** Agli oneri si provvede mediante le maggiori entrate derivanti dalla rimodulazione delle agevolazioni fiscali sanitarie per i redditi elevati, dall'aumento delle accise sui tabacchi lavorati e dalla riduzione del limite di spesa per beni e servizi non sanitari degli enti del SSN. [PILOTA: a valere sui programmi regionali FESR e FSE+ 2021-2027, previa riprogrammazione.]

### Cronoprogramma
| Fase | Ministero della Salute | Regioni | AGENAS | ASL |
|---|---|---|---|---|
| Primi 100 giorni | Fondo in legge di bilancio; schema di decreto interministeriale Salute-MEF su riparto e indicatori | Elenco delle CdC hub e dei Comuni partner | Indicatori della quota a risultato; aggiornamento del monitoraggio DM 77 | Progetto di servizi per ogni hub |
| 12 mesi | Decreto adottato, primo riparto | Contratti di prossimità firmati in tutte le hub | Primo rapporto semestrale con la quota a risultato | Apertura h12 con MMG (C2); sportello sociale unico |
| Fine legislatura | Verifica a 18 mesi, poteri sostitutivi dove serve; riconversione a 3 anni | ADI al 10% delle persone over 65 | Valutazione su ricoveri evitabili (PNE) | 80% delle hub pienamente operative |

### Indicatori
| KPI | Base | Obiettivo 3 anni | Obiettivo 5 anni |
|---|---|---|---|
| CdC pienamente operative | 66 su 1.715, 3,9% (II sem. 2025, Agenas) | 50% delle hub (ESSENZIALE) | 80% delle hub; 60% di tutte (PIENA) |
| OdC con almeno un servizio | 163 su 594, 27,4% (II sem. 2025, Agenas) | 60% | 85% |
| Over 65 in ADI | livello attuale da verificare; target PNRR 10% (M6C1) | 10% | 10% mantenuto, con intensità minima |

### Rischi e mitigazione
- **Strutture senza personale**: quota a risultato legata alle ore effettive; sinergia obbligata con C2 (se C2 non entra, la ESSENZIALE di C3 perde efficacia).
- **Duplicazione con gli studi dei MMG**: modello hub-spoke, con gli studi periferici collegati.
- **Divari Nord-Sud**: quota di perequazione; la PILOTA parte dal Mezzogiorno.
- **Doppio conteggio con C2**: i costi di MMG e personale infermieristico sono solo in C2.

---

## 06-C4 — Budget di cura per la non autosufficienza

### Problema in un dato
La Prestazione universale per le persone anziane non autosufficienti (D.Lgs. 29/2024) resta sperimentale: 500 mln per il 2025-2026, prorogata solo al 31/12/2027 con soglia ISEE a 12.000 € (DDL bilancio 2027, art. 53 c. 3). Le famiglie pagano di tasca propria il 22,3% della spesa sanitaria corrente, 42,4 mld nel 2025 (ISTAT-SHA via Eurostat, serie `06_spesa_sanitaria_finanziamento.csv`). Circa 243.000 persone sono in lista d'attesa per una RSA (Quotidiano Sanità 2026, da verificare).

### Soluzione
Valutazione unica del bisogno (INPS + ASL + Comune) in un solo punto di accesso nella Casa della Comunità; budget di cura graduato per intensità del bisogno, con una maggiorazione se è usato per lavoro di cura regolare o servizi accreditati. Chi oggi riceve l'indennità di accompagnamento non perde nulla dell'importo. La Prestazione universale diventa il primo livello stabile del budget.

| Variante | Contenuto | Costo a regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Budget su 4 livelli per tutti i nuovi accessi, maggiorazione 40%, standard RSA | 3,0 mld (2030) | 1,0 | RIORDINO_BONUS 1,0; SPESE_FISCALI 1,0; ACCISE_SALUTE 0,5; RIALLOCAZIONE 0,5 |
| ESSENZIALE | Valutazione unica per tutti; budget solo per i bisogni gravi e gravissimi, maggiorazione 30% | 1,2 mld (2029) | 0,5 | RIORDINO_BONUS 0,5; SPESE_FISCALI 0,4; ACCISE_SALUTE 0,3 |
| PILOTA | 20 ambiti territoriali sociali per 3 anni, con valutazione dell'emersione | 0,1 mld (2028) | 0,1 | COESIONE_2127 0,1 (FSE+, temporaneo) |

### Articolato normativo essenziale
**Art. 1 (Finalità).** In attuazione della legge 23 marzo 2023, n. 33, il presente decreto legislativo istituisce il budget di cura per le persone anziane non autosufficienti, graduato secondo l'intensità del bisogno assistenziale, e il punto unico di accesso alla valutazione.

**Art. 2 (Valutazione multidimensionale unica).** 1. La valutazione del bisogno è effettuata da un'unità composta da personale dell'INPS, dell'azienda sanitaria e dell'ambito territoriale sociale, presso il punto unico di accesso della Casa della Comunità, con uno strumento nazionale unico adottato con decreto del Ministro della salute e del Ministro del lavoro. 2. L'INPS effettua audit a campione sulle valutazioni.

**Art. 3 (Budget di cura).** 1. Il budget di cura è articolato in livelli di intensità [ESSENZIALE: riservato ai nuovi accessi con bisogno grave e gravissimo; PIENA: quattro livelli per tutti i nuovi accessi]. 2. L'importo è maggiorato del 30% [PIENA: 40%] se il budget è utilizzato per lavoro di cura regolarmente contrattualizzato o per servizi accreditati. 3. La Prestazione universale di cui al D.Lgs. 29/2024 confluisce nel primo livello del budget.

**Art. 4 (Salvaguardia).** Chi è titolare dell'indennità di accompagnamento alla data di entrata in vigore conserva l'importo in godimento. Il budget di cura si applica alle domande presentate dal 1° gennaio 2029.

**Art. 5 (Monitoraggio e revisione).** INPS e Ufficio parlamentare di bilancio valutano la misura dopo tre anni. Se la spesa supera le previsioni del 20%, i livelli sono corretti con decreto.

**Art. 6 (Copertura finanziaria).** Agli oneri, pari a 200 mln nel 2027, 700 mln nel 2028 e 1.200 mln annui dal 2029 [PIENA: 500, 1.500, 2.200 mln e 3.000 dal 2030], si provvede mediante il riordino dei trasferimenti monetari per persone anziane e caregiver che confluiscono nel budget, le maggiori entrate dalla rimodulazione delle agevolazioni fiscali per l'assistenza personale e le spese sanitarie per i redditi elevati e l'aumento delle accise sui tabacchi lavorati. Le maggiori entrate dall'emersione del lavoro di cura sono accertate ex post e destinate alla riduzione dell'onere.

### Cronoprogramma
| Fase | Ministero della Salute | Regioni | AGENAS | ASL |
|---|---|---|---|---|
| Primi 100 giorni | Schema di decreto legislativo con Lavoro e INPS; strumento nazionale di valutazione | Individuazione dei punti unici di accesso nelle CdC | Standard minimi di personale RSA | Équipe di valutazione con INPS e Comuni |
| 12 mesi | Decreto legislativo approvato; avvio PILOTA in 20 ambiti | Integrazione con i servizi sociali comunali | Monitoraggio delle valutazioni | Prime valutazioni uniche |
| Fine legislatura | Budget per le nuove domande dal 2029; valutazione a 3 anni con INPS e UPB | Standard RSA applicati | Valutazione delle liste d'attesa RSA | Valutazione unica per tutti i nuovi casi |

### Indicatori
| KPI | Base | Obiettivo 3 anni | Obiettivo 5 anni |
|---|---|---|---|
| Nuovi accessi con valutazione multidimensionale unica | 0 (nessuna valutazione unica nel 2026) | 50% | 100% |
| Quota del budget usata per lavoro regolare o servizi accreditati | da rilevare (non esiste oggi) | 40% | 60% |
| Persone in lista d'attesa per RSA | circa 243.000 (Quotidiano Sanità 2026, da verificare) | -10% | -25% |

### Rischi e mitigazione
- **Percezione di "taglio all'accompagnamento"**: salvaguardia dei diritti acquisiti per legge, avvio solo per le nuove domande.
- **Valutazioni disomogenee**: strumento nazionale unico, audit INPS.
- **Emersione inferiore alle attese**: non è usata come copertura; la PILOTA la misura prima.
- **Competenze frammentate (INPS, Comuni, SSN)**: punto unico di accesso nella CdC (sinergia con C3); regia con l'area 02.

---

## 06-C5 — Salute mentale: percorso verso il 5% del FSN

### Problema in un dato
La spesa per la salute mentale è il 2,7–3% del FSN (2024; Ministero della Salute, fonti secondarie tra 2,5% e 3,5%, da verificare sul Rapporto SISM) contro l'obiettivo del 5% fissato in Conferenza Stato-Regioni. Arrivare al 5% sul FSN 2027 di 146,3 mld costa 2,9–3,4 mld/anno (verifica `dati/verifiche/06_salute.md`; serie `06_fsn_pil.csv`).

### Soluzione
Una quota del FSN vincolata alla salute mentale e crescente ogni anno, condizionata a standard di personale. Priorità ai giovani: servizi per la transizione 14-25 anni, psicologo di base nelle Case della Comunità, organici minimi dei Dipartimenti. Poiché il FSN cresce meno di 1 mld l'anno dopo il 2027, l'incremento va coperto con risorse nuove, non solo con il vincolo di destinazione.

| Variante | Contenuto | Costo a regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | 5% del FSN nel 2031 (+0,4 punti l'anno) | 3,4 mld (2031) | 1,0 | ACCISE_SALUTE 1,0; SPESE_FISCALI 1,0; RIALLOCAZIONE 0,8; RIORDINO_BONUS 0,5; FSN 0,1 |
| ESSENZIALE | 4% del FSN nel 2030, priorità all'età evolutiva e ai 14-25 anni | 1,7 mld (2030) | 0,6 | ACCISE_SALUTE 0,6; SPESE_FISCALI 0,6; RIALLOCAZIONE 0,5 |
| PILOTA | Psicologo di base e servizi 14-25 in 200 CdC e nelle università di 6 Regioni | 0,3 mld (2029) | 0,15 | ACCISE_SALUTE 0,3 |

### Articolato normativo essenziale
**Art. 1 (Finalità).** Al fine di assicurare i livelli essenziali di assistenza per la salute mentale, con priorità per l'età evolutiva e la transizione all'età adulta, è fissata una quota minima del finanziamento del SSN destinata alla salute mentale.

**Art. 2 (Quota vincolata).** 1. A decorrere dal 2027, una quota del fabbisogno sanitario nazionale standard è vincolata alla salute mentale, in misura crescente di 0,3 punti percentuali annui fino al 4% nel 2030 [PIENA: 0,4 punti annui fino al 5% nel 2031]. 2. L'erogazione della quota è condizionata al rispetto degli standard di personale dei Dipartimenti di salute mentale ed è oggetto della verifica degli adempimenti LEA.

**Art. 3 (Servizi per i giovani).** 1. Ogni azienda sanitaria istituisce un servizio per la transizione tra 14 e 25 anni, integrato tra neuropsichiatria dell'infanzia e dell'adolescenza e psichiatria adulti. 2. Nelle Case della Comunità hub è assicurata la funzione di psicologia di base in rete con la medicina generale. 3. I programmi di prevenzione nelle scuole e nelle università sono definiti con il Ministero dell'istruzione e del merito e con il MUR, sulla base di evidenze.

**Art. 4 (Personale).** Le Regioni adottano un piano di assunzioni per raggiungere gli organici minimi dei Dipartimenti; è incrementato il numero dei contratti di formazione specialistica in psichiatria e neuropsichiatria infantile. Le Regioni promuovono il superamento della contenzione meccanica.

**Art. 5 (Monitoraggio).** Il Sistema informativo salute mentale (SISM) rileva semestralmente spesa, personale e tempi di presa in carico. Ogni due anni il Ministero riferisce al Parlamento; se le risorse non sono spese per mancanza di personale, sono riorientate alla formazione.

**Art. 6 (Copertura finanziaria).** Agli oneri derivanti dall'incremento della quota, pari a 400 mln nel 2027, 900 mln nel 2028, 1.300 mln nel 2029 e 1.700 mln annui dal 2030 [PIENA: fino a 3.400 mln dal 2031], si provvede con l'incremento del FSN corrispondente, finanziato dalle maggiori entrate derivanti dall'aumento delle accise sui tabacchi lavorati e sui superalcolici, dalla rimodulazione delle agevolazioni fiscali sanitarie per i redditi elevati e dalla riduzione del limite di spesa per beni e servizi non sanitari degli enti del SSN.

### Cronoprogramma
| Fase | Ministero della Salute | Regioni | AGENAS | ASL |
|---|---|---|---|---|
| Primi 100 giorni | Norma in legge di bilancio; DM sugli standard di personale DSM; pubblicazione del Rapporto SISM | Censimento degli organici e dei servizi 14-25 | Indicatori di presa in carico | Mappatura dei percorsi età evolutiva |
| 12 mesi | Primo riparto vincolato; più contratti di specializzazione con il MUR | Piani di assunzione | Primo monitoraggio | Servizio 14-25 in ogni ASL; psicologo nelle CdC hub |
| Fine legislatura | 4% (ESSENZIALE) o 5% (PIENA) del FSN; relazione biennale al Parlamento | Organici minimi raggiunti | Valutazione sugli accessi in PS | Tempo di prima presa in carico entro 30 giorni |

### Indicatori
| KPI | Base | Obiettivo 3 anni | Obiettivo 5 anni |
|---|---|---|---|
| Quota del FSN destinata alla salute mentale | 2,7–3% (2024, Ministero della Salute, da verificare su SISM) | 3,6% (ESSENZIALE) / 4,1% (PIENA) | 4% / 5% |
| Personale dei DSM | 30.101 unità (2022, Ministero della Salute, da verificare) | +4.000 | +8.000 (PIENA: +14.000) |
| Accessi in PS per crisi psichiatriche di under 25 | da rilevare su flusso EMUR (base 2026) | -10% | -20% |

### Rischi e mitigazione
- **Risorse vincolate ma non spese per mancanza di personale**: piano di formazione; riorientamento automatico delle quote non spese.
- **Medicalizzazione del disagio**: priorità agli interventi psicosociali e comunitari.
- **Concorrenza con gli altri capitoli del FSN**: il vincolo è finanziato con risorse aggiuntive, non sottratte; trade-off esplicito in Conferenza Stato-Regioni.
- **Copertura da accise decrescente**: le accise calano se calano i consumi; serve una base minima garantita dal bilancio.

---

## 06-C6 — Dividendo della prevenzione e budget unico del farmaco

### Problema in un dato
La prevenzione vale il 4,5% della spesa sanitaria corrente, 8,56 mld nel 2025 (ISTAT-SHA via Eurostat hlth_sha11_hc, serie `06_spesa_sanitaria_funzioni.csv`). Gli acquisti diretti di farmaci hanno sforato il tetto dell'8,3% del FSN di 4,77 mld nel 2025 (incidenza 11,8%), con un payback a carico delle aziende di 2,38 mld, mentre la convenzionata chiude in avanzo di 0,51 mld (AIFA, consuntivo 2025; serie `06_aifa_spesa_farmaceutica_2025.csv`).

### Soluzione
Un budget unico del farmaco al posto dei tetti separati, con contratti basati sugli esiti per i farmaci ad alto costo, uso pieno dell'HTA europea e spinta su biosimilari e generici. Una quota di 1–1,5 mld del FSN si sposta verso la prevenzione a saldo invariato. Le accise salute sono una copertura del menu; un piccolo fondo aggiuntivo per screening e vaccinazioni ne usa una parte.

| Variante | Contenuto | Costo a regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Governance del farmaco + riallocazione interna + fondo prevenzione aggiuntivo da 0,3 mld | 0,3 mld (2028) | 1,0 | ACCISE_SALUTE 0,3 |
| ZERO | Solo governance del farmaco e riallocazione interna al FSN | 0 | 0,7 | — |

La proposta genera inoltre la misura di copertura **FSN-INT** (0,2–0,5 mld), che rende finanziabili le quote FSN delle varianti PIENE di C1, C2, C3 e C5.

### Articolato normativo essenziale
**Art. 1 (Finalità).** Al fine di governare la spesa farmaceutica in base ai bisogni di salute, di ridurre il contenzioso e di rafforzare la prevenzione primaria e secondaria, il presente articolo riforma i tetti della spesa farmaceutica e istituisce il vincolo di destinazione per la prevenzione.

**Art. 2 (Budget unico del farmaco).** 1. A decorrere dal 2028 i tetti della spesa farmaceutica convenzionata e per acquisti diretti sono sostituiti da un tetto unico, determinato annualmente dall'AIFA in rapporto al FSN sulla base dei fabbisogni e delle terapie innovative attese. 2. Il ripiano dell'eventuale superamento è regolato da accordi negoziali pluriennali che tengono conto dei volumi e degli esiti.

**Art. 3 (Rimborso basato sugli esiti e HTA).** L'AIFA conclude accordi di rimborso condizionati agli esiti per i farmaci ad alto costo, utilizzando i registri di monitoraggio, e applica le valutazioni cliniche congiunte del regolamento (UE) 2021/2282. Le Regioni promuovono l'uso dei biosimilari con obiettivi minimi di prescrizione.

**Art. 4 (Prevenzione).** 1. Una quota non inferiore al 5% del fabbisogno sanitario nazionale standard è vincolata alla prevenzione collettiva e sanità pubblica, raggiunta gradualmente entro il 2030. 2. [PIENA] È istituito il Fondo per la prevenzione oncologica e vaccinale, con dotazione di 300 mln annui dal 2028, ripartito tra le Regioni con coperture degli screening e delle vaccinazioni inferiori alle soglie LEA.

**Art. 5 (Riallocazione interna).** I risparmi derivanti dalle gare centralizzate e dall'uso dei biosimilari sono accertati annualmente dall'AIFA e dal MEF e, nei limiti accertati, il corrispondente limite di spesa è ridotto e le risorse sono destinate alle finalità della presente legge.

**Art. 6 (Copertura finanziaria).** Agli oneri dell'articolo 4, comma 2, pari a 100 mln nel 2027 e 300 mln annui dal 2028, si provvede con quota delle maggiori entrate derivanti dall'aumento delle accise sui tabacchi lavorati. Le restanti disposizioni non comportano nuovi o maggiori oneri per la finanza pubblica.

### Cronoprogramma
| Fase | Ministero della Salute | Regioni | AGENAS | ASL |
|---|---|---|---|---|
| Primi 100 giorni | DDL governance del farmaco in CdM; fondo prevenzione in legge di bilancio; tavolo con AIFA e industria | Obiettivi di biosimilari | Indicatori di copertura screening per ASL | Piani di recupero degli screening |
| 12 mesi | Approvazione del DDL; AIFA calcola il primo tetto unico per il 2028 | Gare centralizzate regionali | Monitoraggio LEA prevenzione | Inviti attivi agli screening |
| Fine legislatura | Prevenzione al 5% della spesa; valutazione a 3 anni su consumi e spesa | Coperture screening sopra soglia LEA | Valutazione esiti | Coperture vaccinali sopra soglia |

### Indicatori
| KPI | Base | Obiettivo 3 anni | Obiettivo 5 anni |
|---|---|---|---|
| Spesa per prevenzione sulla spesa sanitaria corrente | 4,5%, 8,56 mld (2025, ISTAT-SHA via Eurostat hlth_sha11_hc) | 5,0% | 5,5% |
| Scostamento della spesa farmaceutica dal tetto | +4,77 mld sugli acquisti diretti (2025, AIFA) | scostamento dal tetto unico ≤ 1 mld | ≤ 0,5 mld, contenzioso dimezzato |
| Prevalenza di fumatori adulti | da PASSI (ISS), ultimo anno disponibile, da verificare | -2 punti | -4 punti |

### Rischi e mitigazione
- **Ricorsi delle aziende farmaceutiche**: transizione concordata, regole pluriennali stabili; coordinamento con l'area Imprese.
- **Regressività delle accise**: compensare con il fondo prevenzione nelle aree svantaggiate.
- **Gettito che cala se i consumi scendono**: è l'effetto voluto; il vincolo di destinazione ha una base minima.
- **Riallocazione che toglie risorse ad altri capitoli del FSN**: trade-off esplicitato in Conferenza Stato-Regioni.

---


**Equità degli screening (aggiunta del 29 novembre 2026).** Il fondo aggiuntivo per la prevenzione si ripartisce in base al divario: riceve di più chi è più lontano dagli obiettivi, a condizione di invitare tutta la popolazione bersaglio per lettera o SMS, con il Fascicolo sanitario e il CUP, e di richiamare chi non risponde. Obiettivo: mammografia nel programma pubblico almeno al 50% entro il 2029 in Campania, Calabria, Sicilia, Sardegna e Molise, dove oggi va dal 15% al 33% (Nuovo sistema di garanzia 2024; `benchmark/sanita_territori.md`), e divario dimezzato tra il quinto più povero e il più ricco (oggi 60% contro 80%, EHIS 2019).
## 06-C8 — Squadre infermieristiche autonome di quartiere per l'assistenza domiciliare

*Proposta nata dal confronto con il Nord Europa (`benchmark/proposte_nord_europa.md`, codice provvisorio NE-4; analisi in `benchmark/nord_europa_scuola_welfare_cultura.md`, par. 3.2). Inserita l'8 novembre 2026. I giudizi sui valori spettano al panel indipendente.*

**Problema in un dato.** Nel 2023 l'assistenza domiciliare integrata (ADI) ha dato in media **14 ore l'anno per caso trattato**, contro 16 nel 2021. L'ADI è spesso appaltata e pagata ad accesso: vince chi fa più visite brevi, non chi rende la persona più autonoma (CERGAS Bocconi, *Rapporto OASI 2025*).

**Soluzione.** Le ASL possono organizzare l'ADI in **squadre di quartiere** di 10-12 infermieri di famiglia e comunità (DM 77/2022), con autonomia su presa in carico, orari e piano di cura, in rete con la medicina di famiglia e la Casa della Comunità. È il modello olandese Buurtzorg. Cambia il **modo di pagare**: tariffa a **ora di cura**, compreso il tempo per coordinarsi con famiglia, medico e assistente sociale, e non più ad accesso; vale anche per i soggetti accreditati. Ogni squadra ha un coach esterno, un sistema informatico semplice collegato al fascicolo sanitario e obiettivi pubblici. Si parte a scaglioni tra distretti, con gruppo di controllo, e si estende solo con esiti positivi. **Non è una misura di risparmio**: in Olanda il costo totale per paziente è nella media (KPMG 2015); il guadagno è di qualità e di lavoro.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | 1.500 squadre in tutte le Regioni; fondo per le ore aggiuntive di cura | 0,03 / 0,12 / 0,20 → **0,25** (2030) | 1,0 | ACCISE_SALUTE 0,10; RIALLOCAZIONE 0,10; SPESE_FISCALI 0,05 |
| ESSENZIALE | 500 squadre nelle Regioni con meno ore ADI per assistito | 0,02 / 0,06 / 0,10 → **0,10** (2029) | 0,4 | ACCISE_SALUTE 0,05; RIALLOCAZIONE 0,05 |
| PILOTA | 60 squadre in 10 distretti, inserimento a scaglioni e valutazione | 0,01 / 0,02 / 0,02 → 0,02 (2028) | 0,1 | COESIONE_2127 0,02 (FSE+, temporaneo) |

*Come è costruito il costo (stima GovernAI)*: circa 70.000 € l'anno per squadra tra coach, formazione, sistema informatico e tempo di coordinamento riconosciuto (1.500 × 70.000 € = 0,105), più un fondo per ore di cura aggiuntive (0,15). Totale circa 0,25. ESSENZIALE: 500 × 70.000 € = 0,035 + ore aggiuntive 0,065 = 0,10. Gli stipendi del personale infermieristico sono già in 06-C2 e nel DM 77 e non si contano due volte. **Rispetto alla proposta d'origine** i costi restano uguali; nella PIENA il profilo annuo è corretto (0,20 nel 2029, regime nel 2030) e cambiano le coperture: tolto il FSN (le quote FSN delle PIENE dell'area valgono già 0,5 mld, il massimo della misura FSN-INT) e tolta la coesione dalla variante stabile, sostituite da RIALLOCAZIONE e SPESE_FISCALI.

**Articolato normativo essenziale**

**Art. 1 (Finalità).** Al fine di aumentare la quantità e la qualità dell'assistenza domiciliare integrata e l'autonomia delle persone assistite, il presente articolo disciplina le squadre infermieristiche di quartiere e la remunerazione a tempo di cura.

**Art. 2 (Squadre di quartiere).** 1. Le aziende sanitarie possono organizzare l'assistenza domiciliare in squadre di infermieri di famiglia e comunità, di norma non più di dodici, responsabili di un territorio definito. 2. La squadra decide la presa in carico, l'organizzazione dei turni e il piano di cura, in accordo con il medico di medicina generale e con la Casa della Comunità di riferimento.

**Art. 3 (Remunerazione a ora di cura).** Con intesa in Conferenza Stato-Regioni è definito lo standard della tariffa dell'assistenza domiciliare per ora di cura, comprensiva del tempo di coordinamento con la rete familiare e i servizi. La tariffa si applica anche agli erogatori accreditati che adottano il modello.

**Art. 4 (Sperimentazione e valutazione).** 1. Il modello è avviato con inserimento a scaglioni tra distretti, in modo da consentire il confronto con distretti di controllo. 2. L'Agenas valuta ore di cura per persona assistita, ricoveri evitabili, soddisfazione delle persone assistite e turnover del personale, e verifica il rispetto degli standard di autonomia delle squadre.

**Art. 5 (Fondo).** È istituito il Fondo per le squadre di quartiere, con dotazione di 20 mln nel 2027, 60 mln nel 2028 e 100 mln annui dal 2029 [PIENA: 30, 120, 200 mln e 250 dal 2030], per formazione, coaching, sistemi informativi e ore di cura aggiuntive. Il Fondo è ripartito tra le Regioni con priorità per quelle con meno ore di assistenza domiciliare per assistito.

**Art. 6 (Copertura finanziaria).** Agli oneri si provvede mediante quota delle maggiori entrate derivanti dall'aumento delle accise sui tabacchi lavorati e mediante la riduzione del limite di spesa per beni e servizi non sanitari degli enti del SSN [PIENA: anche mediante la rimodulazione delle agevolazioni fiscali sanitarie per i redditi elevati]. [PILOTA: a valere sui programmi FSE+ 2021-2027, previa riprogrammazione.]

**Cronoprogramma**

| Fase | Ministero della Salute | Regioni | AGENAS | ASL |
|---|---|---|---|---|
| Primi 100 giorni | Norma in legge di bilancio; proposta di intesa sulla tariffa a ora di cura | Individuano i distretti del primo scaglione | Disegno della valutazione con distretti di controllo | Selezione delle prime squadre e dei coach |
| 12 mesi | Intesa sulla tariffa; primo riparto del Fondo | Adeguano i contratti con gli erogatori accreditati | Standard di autonomia delle squadre; prima rilevazione | Prime squadre attive; sistema informatico collegato al fascicolo |
| Fine legislatura | Estensione solo con esiti positivi | Squadre in tutte le Regioni (PIENA) o in quelle in ritardo (ESSENZIALE) | Valutazione a 3 anni pubblica | Ore per assistito in crescita, turnover sotto la media |

**Indicatori**

| KPI | Base | Obiettivo 3 anni | Obiettivo 5 anni |
|---|---|---|---|
| Ore ADI per caso trattato | 14 (2023, CERGAS Bocconi, OASI 2025) | 16 (insieme a 06-C3) | 18 |
| Ricoveri evitabili delle persone over 75 seguiti dalle squadre, rispetto ai distretti di controllo | n.d. | −5% | −10% |
| Turnover del personale infermieristico nelle squadre rispetto alla media regionale | n.d. (rilevazione annua pubblica) | rilevazione pubblica | sotto la media regionale |

Gli obiettivi sulle ore sono più prudenti di quelli della proposta d'origine (18 e 22): un fondo da 0,15 mld per ore aggiuntive non basta da solo a portare la media nazionale a 22.

**Rischi e mitigazione**
- **Attese di risparmio**: dichiarate nulle; la misura si giudica su ore e qualità.
- **Carenza di personale infermieristico**: autonomia e meno burocrazia come leva per attrarre; collegamento con 06-C2.
- **Resistenza delle cooperative appaltatrici**: possono diventare squadre accreditate se accettano il modello.
- **Squadre autonome solo sulla carta**: standard di autonomia verificati da Agenas.
- **Coperture**: le accise calano se calano i consumi; la riduzione del limite di spesa per beni e servizi va certificata.

**Fonti.** CERGAS Bocconi, *Rapporto OASI 2025*, cap. B2, https://cergas.unibocconi.eu/sites/default/files/media/attach/05_Fosti_et_al_B2_OASI25.pdf; KPMG-Plexus 2015, in Kamerstuk 31 765 n. 114, https://zoek.officielebekendmakingen.nl/kst-31765-114.pdf; Commonwealth Fund 2015, https://www.commonwealthfund.org/publications/case-study/2015/may/home-care-self-governing-nursing-teams-netherlands-buurtzorg-model; DM 23 maggio 2022, n. 77.

---

## 06-C9 — Équipe di benessere scolastico in rete con la Casa della Comunità

*Proposta nata dal confronto con il Nord Europa (`benchmark/proposte_nord_europa.md`, codice provvisorio NE-2; analisi in `benchmark/nord_europa_scuola_welfare_cultura.md`, par. 2.5). Inserita l'8 novembre 2026. I giudizi sui valori spettano al panel indipendente.*

**Problema in un dato.** La spesa per la salute mentale è il **2,7-3% del FSN** contro l'obiettivo del 5%. Nelle scuole lo psicologo è finanziato a progetto o a bando annuale: non esiste un servizio stabile né un dato nazionale su quante scuole ne hanno uno. Al 31/12/2025 solo il **3,9%** delle Case della Comunità era pienamente operativo (Ministero della Salute, in 06-C5, da verificare sul Rapporto SISM; Agenas, Report DM 77, II semestre 2025, in 06-C3).

**Soluzione.** Ogni rete di scuole ha un'**équipe di benessere** collegata alla Casa della Comunità del distretto: una figura di psicologia, ore programmate di infermiere di famiglia e comunità, il servizio sociale del Comune come referente. È il modello svedese dell'*elevhälsa*, ma organizzato come accordo di rete tra scuola e sanità, non come nuovo ruolo dentro la scuola. Compiti: prevenzione (salute, sonno, schermi, dipendenze), ascolto, invio rapido ai servizi, sostegno al personale docente nei casi difficili. Un accordo-quadro Stato-Regioni-ANCI fissa standard minimi (ore per mille tra studentesse e studenti) e un protocollo sulla privacy. L'équipe **non fa diagnosi a scuola** e non usa sistemi automatici di "rischio". Priorità alle secondarie e alle scuole dell'indice di fragilità.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Tutte le secondarie: 1 figura di psicologia ogni 1.500 tra studentesse e studenti (circa 2.800), più ore infermieristiche e di servizio sociale | 0,04 / 0,12 / 0,20 → **0,20** (2029) | 1,0 | ACCISE_SALUTE 0,10; RIALLOCAZIONE 0,10 |
| ESSENZIALE | Solo le scuole del quintile fragile (le stesse di 05-C1), tutti i gradi | 0,02 / 0,06 / 0,08 → **0,08** (2029) | 0,45 | RIALLOCAZIONE 0,05; ACCISE_SALUTE 0,03 |
| PILOTA | 100 reti di scuole in 4 Regioni, con valutazione controfattuale | 0,01 / 0,03 / 0,03 → 0,03 (2028) | 0,15 | COESIONE_2127 0,03 (FSE+, temporaneo) |

*Come è costruito il costo (stima GovernAI)*: circa 4,2 milioni tra studentesse e studenti delle secondarie statali (da verificare su MIM) / 1.500 = circa 2.800 posti di psicologia × 55.000 € lordi = 0,15; ore di raccordo infermieristico e sociale, formazione e protocolli 0,05. Totale 0,20. ESSENZIALE: circa 1,4 milioni di alunne e alunni del quintile fragile / 1.500 = circa 930 posti di psicologia × 55.000 € = 0,05, più 0,03 di raccordo. Totale 0,08. Le ore di infermiere vengono in gran parte dal personale già previsto per le Case della Comunità (06-C2, 06-C3) e non si contano due volte. **Se 06-C5 è adottata**, i servizi di psicologia di base per i 14-25 anni possono lavorare nelle équipe e il costo aggiuntivo della PIENA scende a circa 0,10. **Rispetto alla proposta d'origine** i costi restano uguali; nella ESSENZIALE la coesione (0,03 fino al 2029) è sostituita da ACCISE_SALUTE, perché si tratta di personale stabile.

**Articolato normativo essenziale**

**Art. 1 (Finalità).** Al fine di promuovere la salute e il benessere psicologico di studentesse e studenti e di prevenire il disagio e l'abbandono scolastico, il presente articolo istituisce le équipe di benessere scolastico in rete tra istituzioni scolastiche, aziende sanitarie e Comuni.

**Art. 2 (Équipe di benessere).** 1. Le aziende sanitarie assicurano a ogni rete di istituzioni scolastiche secondarie [ESSENZIALE: alle istituzioni del quintile più fragile dell'indice di fragilità] un'équipe composta da personale di psicologia, da ore programmate di infermiere di famiglia e comunità e da personale del servizio sociale del Comune o dell'Ambito territoriale con funzione di referente. 2. L'équipe opera presso la Casa della Comunità del distretto e nelle scuole.

**Art. 3 (Standard e compiti).** 1. Con accordo in Conferenza unificata sono fissati gli standard minimi di ore per mille tra studentesse e studenti e i compiti dell'équipe: prevenzione, ascolto, invio ai servizi, sostegno al personale docente. 2. L'équipe non effettua diagnosi a scuola e non utilizza sistemi automatizzati di valutazione del rischio individuale.

**Art. 4 (Protezione dei dati).** Il protocollo sul trattamento dei dati è adottato sentito il Garante per la protezione dei dati personali. I dati sanitari sono conservati solo nel fascicolo sanitario elettronico; per i minori si applicano le regole sul consenso dei genitori.

**Art. 5 (Valutazione).** Il Ministero della salute e il Ministero dell'istruzione e del merito, con l'ISS, valutano l'effetto delle équipe su tempi di presa in carico, benessere e abbandono, confrontando le reti avviate prima e dopo. L'estensione oltre la variante adottata è subordinata a esiti positivi.

**Art. 6 (Copertura finanziaria).** Agli oneri, pari a 20 mln nel 2027, 60 mln nel 2028 e 80 mln annui dal 2029 [PIENA: 40, 120 e 200 mln], si provvede mediante la riduzione del limite di spesa per beni e servizi non sanitari degli enti del SSN e mediante quota delle maggiori entrate derivanti dall'aumento delle accise sui tabacchi lavorati. [PILOTA: a valere sui programmi FSE+ 2021-2027, previa riprogrammazione.]

**Cronoprogramma**

| Fase | Ministero della Salute | Regioni | AGENAS | ASL |
|---|---|---|---|---|
| Primi 100 giorni | Norma in legge di bilancio; bozza di accordo-quadro con MIM e ANCI; protocollo con il Garante | Mappano reti di scuole e Case della Comunità | Disegno della rilevazione nazionale delle équipe | Censiscono psicologi e ore infermieristiche disponibili |
| 12 mesi | Accordo-quadro in Conferenza unificata; primo riparto | Avvio nelle scuole del quintile fragile o nelle reti pilota | Prima rilevazione di copertura e tempi | Équipe attive; protocolli di invio con i servizi |
| Fine legislatura | Valutazione pubblica; estensione solo con esiti positivi | Copertura di tutte le secondarie (PIENA) | Monitoraggio annuale | Tempi di primo colloquio entro 15 giorni |

**Indicatori**

| KPI | Base | Obiettivo 3 anni | Obiettivo 5 anni |
|---|---|---|---|
| Studenti delle secondarie coperti da un'équipe con almeno gli standard minimi | n.d. (rilevazione dal primo anno) | 50% | 90% (PIENA) |
| Tempo tra segnalazione e primo colloquio con lo psicologo | n.d. | ≤ 15 giorni | ≤ 10 giorni |
| ELET 18-24 maschi | 10,1% (2025, Eurostat edat_lfse_14) | 8,8% (insieme a 05-C1 e 05-C7) | 7,5% |

**Rischi e mitigazione**
- **Prove deboli sull'effetto**: partire dalla PILOTA con gruppo di controllo; passare alla PIENA solo con esiti positivi.
- **Medicalizzazione del disagio**: mandato preventivo e di rete, niente diagnosi in classe.
- **Privacy dei minori**: protocollo con il Garante, consenso dei genitori, dati sanitari solo nel fascicolo.
- **Mancano psicologi al Sud e nelle aree interne**: équipe di rete tra più scuole, indennità di sede di 04-P6.
- **Doppio conteggio con 06-C5**: se 06-C5 è adottata, gli psicologi di base si impiegano nelle équipe e il costo scende.

**Fonti.** Svezia, Dir. 2024:30 *En förbättrad elevhälsa*, https://www.regeringen.se/contentassets/39b4dab4d3e54fbcac52d87ab94825c4/en-forbattrad-elevhalsa-dir.-202430.pdf; Agenas, Report nazionale DM 77, II semestre 2025 (in 06-C3 e `dati/verifiche/06_salute.md`); Ministero della Salute, spesa per la salute mentale (in 06-C5, da verificare sul Rapporto SISM); Eurostat edat_lfse_14 (`dati/serie/05_elet_18_24_sesso.csv`). Numero di studentesse e studenti delle secondarie: MIM, da verificare.

---

## 06-C10 — Meno burocrazia, più cura: automazione degli uffici sanitari e riqualificazione del personale amministrativo

*Proposta nata il 12 novembre 2026 da una richiesta di chi guida il progetto: finanziare la sanità anche con progetti di innovazione che riducono nel tempo il costo del personale amministrativo e spostano le persone verso attività più utili. Confronto con i Paesi nordici in `benchmark/nord_europa_efficienza_spesa.md`. Si accompagna alla copertura RP08 (`programma/coperture_menu.csv`), che estende al Servizio sanitario il ricambio selettivo che RP01 applica ai ministeri. I giudizi sui valori spettano al panel.*

**Problema in un dato.** Nel 2023 il Servizio sanitario nazionale aveva **701.170** dipendenti, di cui **277.138** infermieri (Agenas, *Il personale del SSN, dati 2023*, settembre 2025, tabella 2). Il personale del ruolo amministrativo era il **9,7%** nel 2022, circa **60.000 persone** (Ministero della Salute, Annuario statistico del SSN, ripreso dalla stampa specializzata; da verificare sul primario). Intanto le Case della Comunità mancano di personale di accoglienza e di segreteria: al 31/12/2025 solo **66 su 1.715** erano pienamente operative (Agenas, Report DM 77, II semestre 2025). Nelle aziende sanitarie molto lavoro d'ufficio è ripetitivo: prenotazioni e disdette, fatturazione e ticket, codifica delle schede di dimissione, protocollo.

**Soluzione.** Tre parti, con una regola: **nessun licenziamento e nessuno spostamento senza consenso**.

1. **Automazione degli uffici sanitari.** Un programma nazionale, guidato da Agenas con il Dipartimento per la trasformazione digitale, porta nelle aziende sanitarie strumenti già provati per prenotazioni, fatturazione, ticket, codifica e protocollo. Usa le regole e l'assistente condiviso di 09-C5 e il metodo di 09-C7. Le ore liberate sono misurate e pubblicate.
2. **Ricambio selettivo per legge (copertura RP08).** Per quattro anni (2028-2031) le aziende sanitarie sostituiscono l'80% dei pensionamenti nei profili amministrativi generici invece del 100% (le stime di RP08 provano una quota tra il 75% e l'85%). Lo stanziamento corrispondente del Fondo sanitario è ridotto per legge, d'intesa con le Regioni, e la legge di bilancio lo destina a personale infermieristico e Case della Comunità (06-C2, 06-C3). Restano esclusi i profili tecnici, informatici e gli sportelli di prenotazione. Clausola di salvaguardia: se i tempi dei servizi amministrativi peggiorano oltre una soglia, l'azienda torna al 100%.
3. **Riqualificazione volontaria.** Chi lo desidera passa, nella stessa provincia e con formazione pagata, a ruoli non clinici dove c'è carenza: accoglienza e prenotazioni nelle Case della Comunità, coordinamento amministrativo dei percorsi di cura nelle Case della Comunità, dove lavorano anche i medici di famiglia (che così hanno più tempo per i pazienti), oppure il percorso da operatore socio-sanitario. **Un amministrativo non può diventare infermiere senza la laurea**: chi vuole farlo ha la priorità nelle borse di 06-C2.

**Non è una misura di grande risparmio.** I Paesi nordici spendono per il personale sanitario pubblico più dell'Italia (4,1% del PIL in Danimarca contro 2,0%: Eurostat, COFOG 2023). Le stime di risparmio della digitalizzazione si sono realizzate solo in parte (Rigsrevisionen 2016). Il guadagno principale è spostare lavoro dalla carta e dallo sportello alla cura e all'accoglienza.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Automazione in tutte le aziende sanitarie; riqualificazione volontaria con formazione pagata; registro pubblico delle ore liberate | 0,03 / 0,08 / 0,10 → **0,04** (2030) | 1,0 | 2027-2029: COESIONE_2127 0,06 (investimento e formazione); a regime: RIALLOCAZIONE 0,04 |
| ESSENZIALE | Stesso programma nelle aziende delle 8 Regioni con più personale amministrativo per abitante o con più Case della Comunità ferme | 0,02 / 0,04 / 0,05 → **0,02** (2030) | 0,5 | 2027-2029: COESIONE_2127 0,03; a regime: RIALLOCAZIONE 0,02 |
| PILOTA | 10 aziende sanitarie in 4 Regioni, con valutazione delle ore liberate e delle persone ricollocate | 0,01 / 0,015 / 0,015 → 0,015 (2028) | 0,15 | COESIONE_2127 0,015 (FSE+ e FESR, temporaneo) |

*Come è costruito il costo (stima GovernAI).* Le aziende sanitarie (ASL e aziende ospedaliere) sono circa 110. PIENA:
- investimento in automazione e integrazione con il fascicolo sanitario, circa 0,5 mln per azienda in tre anni (0,055 in tutto);
- formazione e accompagnamento per circa 3.000 persone in quattro anni, 5.000 € a persona (0,015 l'anno);
- gestione, manutenzione e registro delle ore liberate, 0,03 l'anno, permanente.

ESSENZIALE: circa metà delle aziende. La coesione copre solo investimenti e formazione una tantum, con spese entro il 31/12/2029, mai personale stabile: dal 2030 resta solo la parte permanente (0,04 nella PIENA, 0,02 nella ESSENZIALE), coperta da tagli indicati capitolo per capitolo.

**Il risparmio non è qui**: sta nella copertura RP08, che taglia per legge le facoltà assunzionali e vale 0,05-0,13 mld l'anno a regime (2031). I risparmi dell'automazione oltre RP08 si contano solo dopo la certificazione ex post (art. 17 L. 196/2009).

*Come è stimata RP08 (stima GovernAI).*
- Circa 60.000 amministrativi, di cui il 70% in profili generici: circa 42.000 persone.
- Uscite del 5-7% l'anno, con una quota non sostituita del 15-25% per 4 anni: 1.260-2.950 posti.
- Costo di 40.000-45.000 € l'anno per posto, oneri compresi.
- Risultato: 0,05-0,13 mld l'anno a regime. Da verificare sul Conto annuale RGS per profilo e azienda.

**Articolato normativo essenziale**

*Rivisto il 12 novembre 2026 dopo il controllo giuridico preventivo (`giuridico/conformita_SAN_PA.csv`: esito condizionato).*

**Art. 1 (Finalità).** Al fine di ridurre il lavoro amministrativo ripetitivo negli enti del Servizio sanitario nazionale e di destinare risorse e personale all'assistenza, il presente articolo disciplina un programma di automazione degli uffici sanitari, una riduzione transitoria del limite di spesa per il personale amministrativo e la riqualificazione volontaria.

**Art. 2 (Programma di automazione).** 1. L'Agenas, d'intesa con il Dipartimento per la trasformazione digitale e sentito il Garante per la protezione dei dati personali, adotta entro sei mesi un programma per l'automazione delle attività amministrative ripetitive degli enti del SSN (prenotazione e disdetta, fatturazione, ticket, supporto alla codifica, protocollo) [ESSENZIALE: negli enti delle Regioni individuate secondo i criteri del comma 4; PILOTA: in dieci enti di quattro Regioni]. 2. Il trattamento dei dati relativi alla salute avviene sulla base dell'articolo 2-sexies del decreto legislativo 30 giugno 2003, n. 196, previa valutazione d'impatto ai sensi dell'articolo 35 del regolamento (UE) 2016/679. Ogni strumento è classificato ai sensi del regolamento (UE) 2024/1689; per gli usi ad alto rischio è svolta la valutazione d'impatto sui diritti fondamentali di cui all'articolo 27. 3. Nessuna decisione su priorità di accesso, esenzioni o codifica delle schede di dimissione è adottata in modo automatico: la validazione resta a personale identificato. 4. Le Regioni della variante ESSENZIALE sono individuate con decreto del Ministro della salute, previa intesa in Conferenza Stato-Regioni, in base al personale amministrativo per abitante e alla quota di Case della Comunità non operative rilevate da Agenas. 5. Gli enti pubblicano ogni anno le ore di lavoro liberate e il loro nuovo impiego.

**Art. 3 (Riduzione transitoria del limite di spesa per il personale amministrativo).** 1. Per gli anni dal 2028 al 2031 il limite di spesa per il personale degli enti del SSN di cui all'articolo 11 del decreto-legge 30 aprile 2019, n. 35, è ridotto degli importi indicati nella tabella allegata, per la componente relativa all'area e ai profili amministrativi individuati dal contratto collettivo nazionale del comparto Sanità. La stima di riferimento è la sostituzione dell'80% delle cessazioni dell'anno precedente. Restano esclusi i profili tecnici e informatici e il personale addetto agli sportelli di prenotazione. Il mancato rimpiazzo non costituisce eccedenza ai sensi degli articoli 33 e 34 del decreto legislativo 30 marzo 2001, n. 165. 2. Il livello del finanziamento del Servizio sanitario nazionale è ridotto per legge degli stessi importi, previa intesa in Conferenza Stato-Regioni sul riparto. Nello stesso atto le corrispondenti risorse sono destinate al personale infermieristico e alle Case della Comunità, in modo che la misura sia neutra per il finanziamento complessivo dell'assistenza. 3. Se i tempi dei servizi amministrativi di un ente peggiorano oltre la soglia fissata con decreto del Ministro della salute, previa intesa, secondo criteri di durata e accessibilità definiti dalla presente legge, la riduzione non si applica a quell'ente e la relativa quota è reintegrata a consuntivo. 4. Le Regioni a statuto speciale e le Province autonome concorrono secondo i rispettivi statuti e le norme di attuazione.

**Art. 4 (Riqualificazione volontaria).** 1. In deroga all'articolo 30, comma 2, del decreto legislativo n. 165 del 2001, il personale amministrativo degli enti del SSN interessato dal programma non può essere trasferito senza il suo consenso. 2. Il personale può chiedere di essere assegnato, nella stessa provincia, a funzioni di accoglienza, prenotazione e coordinamento amministrativo dei percorsi di cura nelle Case della Comunità e nelle altre sedi del SSN. In alternativa può frequentare, con mantenimento della retribuzione, il corso di operatore socio-sanitario, secondo la disciplina regionale del titolo e con le procedure dell'articolo 52, comma 1-bis, del decreto legislativo n. 165 del 2001 e del contratto collettivo. 3. Con accordo in Conferenza Stato-Regioni sono definiti i corsi e i relativi posti.

**Art. 5 (Valutazione).** L'Agenas, con l'Ufficio parlamentare di bilancio, valuta dopo 24 mesi le ore liberate, le persone riqualificate, i tempi dei servizi e i risparmi certificati. I risparmi ulteriori rispetto all'articolo 3 sono destinati all'assistenza solo dopo la certificazione.

**Art. 6 (Copertura finanziaria).** 1. Agli oneri per investimenti e formazione, pari a 30 mln nel 2027, 80 mln nel 2028 e 100 mln nel 2029 [ESSENZIALE: 20, 40 e 50 mln; PILOTA: 10, 15 e 15 mln], si provvede a valere sul Programma nazionale Equità nella salute 2021-2027, per le Regioni in cui opera, e sui programmi regionali FESR e FSE+ 2021-2027, con spese ammissibili entro il 31 dicembre 2029. 2. Agli oneri permanenti, pari a 40 mln annui dal 2030 [ESSENZIALE: 20 mln], si provvede mediante corrispondente riduzione delle autorizzazioni di spesa per consumi intermedi dei ministeri indicate nell'allegato, verificata dalla Ragioneria generale dello Stato.

**Cronoprogramma**

| Fase | Ministero della Salute | Regioni | AGENAS | Aziende sanitarie |
|---|---|---|---|---|
| Primi 100 giorni | Norma in legge di bilancio; proposta di intesa sul ricambio selettivo e sulla riduzione del finanziamento | Mappano il personale amministrativo per profilo ed età | Censimento delle attività amministrative ripetitive | Nominano il responsabile del programma |
| 12 mesi | Intesa approvata; decreto sulle soglie di salvaguardia | Accordi con i sindacati sui percorsi di riqualificazione | Programma di automazione e registro delle ore liberate | Prime automazioni attive; primi bandi di riqualificazione volontaria |
| Fine legislatura | Valutazione pubblica a 24 mesi; risorse destinate a 06-C2 e 06-C3 | Personale riqualificato nelle Case della Comunità | Valutazione con l'UPB | Tempi amministrativi stabili o migliori |

**Indicatori**

| KPI | Base | Obiettivo 3 anni | Obiettivo 5 anni |
|---|---|---|---|
| Persone del ruolo amministrativo riqualificate in accoglienza, prenotazione e coordinamento nelle Case della Comunità o come OSS | 0 (nuovo programma) | 1.000 | 3.000 |
| Ore di lavoro amministrativo liberate, pubblicate nel registro | n.d. (rilevazione dal primo anno) | rilevazione pubblica in tutti gli enti del programma | in crescita, certificate |
| Risorse destinate a personale infermieristico e Case della Comunità dal ricambio selettivo | 0 | 0,03-0,07 mld | 0,05-0,13 mld |

**Rischi e mitigazione**
- **Uffici sguarniti**: clausola di salvaguardia sui tempi dei servizi; esclusi sportelli e profili tecnici.
- **Riqualificazione solo sulla carta**: è volontaria e misurata; registro pubblico delle persone ricollocate.
- **Risparmi gonfiati**: RP08 è un taglio di legge sulle facoltà assunzionali, non un risparmio sperato; gli altri risparmi si contano solo dopo la certificazione.
- **Resistenza delle Regioni**: la riduzione del finanziamento richiede l'intesa; le risorse restano alla sanità.
- **Sovrapposizione con 09-C7 e 09-C9**: stesse regole e stesso metodo; qui si lavora negli enti del SSN, che RP01 esclude.
- **Personale già invecchiato**: dopo anni di blocco del turnover il margine è minore di quanto sembri; la quota non sostituita è prudente e temporanea.

**Fonti.** Agenas, *Il personale del Servizio sanitario nazionale, dati 2023*, settembre 2025, https://www.agenas.gov.it/images/2025/personale_ssn/Rapporto_personale_ssn_2025.pdf (tabella 2); Ministero della Salute, Annuario statistico del SSN, quota del ruolo amministrativo, ripresa da Quotidiano Sanità, https://www.quotidianosanita.it/governo-e-parlamento/personale-ssn-tutti-i-numeri-struttura-per-struttura-l-annuario-del-ministero-della-salute/ (da verificare sul primario); Agenas, Report nazionale DM 77, II semestre 2025 (in 06-C3); Eurostat gov_10a_exp, COFOG 2023; Rigsrevisionen, *Digital Post*, 2016, https://uk.rigsrevisionen.dk/audits-reports-archive/2016/jan/report-on-the-savings-potential-of-approx-dkk-1-billion-annually-associated-with-the-transition-to-the-mandatory-public-digital-mailbox-digital-post; RGS, Conto annuale (base da verificare per profilo).

---

## 06-C11 — Sanità alla pari: dentista di base e ticket giusti per chi ha meno, e il servizio va a cercare chi non viene

*Aggiunta il 29 novembre 2026 dopo la ricerca sull'equità della sanità (`benchmark/sanita_equita.md`, con `benchmark/sanita_accesso.md` e `benchmark/sanita_gruppi.md`; dati `dati/serie/06c_*`, `06d_*`). Scelte politiche di chi guida il progetto: cure dentistiche di base per chi ha ISEE basso; esenzione dal ticket in base all'ISEE, a ogni età, con un tetto annuo per famiglia.*

**Problema in un dato.** Nel 2025 rinuncia a cure mediche il **4,4%** del quinto più povero e lo **0,8%** del più ricco: 5,5 volte, contro 2,6 nella media UE; per il dentista 8,6 volte (Eurostat, EU-SILC hlth_silc_08 e 09; `06c_rinuncia_quintili.csv`). Ha spese sanitarie «catastrofiche» il **27,5%** delle famiglie più povere, e la prima causa è il dentista (OMS Europa, 2025, dati 2022). Il ticket vale 3,2 miliardi, non ha un tetto annuo e l'esenzione per reddito vale solo sotto i 6 e sopra i 65 anni (RGS, rapporto n. 11). Il quinto più povero fa la mammografia nel 60% dei casi, il più ricco nell'80% (EHIS 2019); una madre straniera su dieci fa il primo controllo dopo il terzo mese, contro meno di 2 su 100 delle italiane (CeDAP 2024); chi ha una disabilità grave rinuncia alle cure 6 volte più spesso (EU-SILC).

**Soluzione.** Cinque interventi. 1) **Dentista di base per chi ha poco**: per gli adulti con ISEE sotto 15.000 euro i LEA comprendono visita, igiene, otturazioni, estrazioni e protesi rimovibili, anche negli studi convenzionati. 2) **Ticket giusti**: esenzione per ISEE basso a ogni età, tetto annuo dei ticket per famiglia legato all'ISEE, nessuna differenza di prezzo sul farmaco di marca per chi è esente e obbligo di proporre l'equivalente. 3) **Chi non viene va cercato**: l'infermiere di famiglia chiama le persone con malattie croniche senza controlli da oltre 12 mesi, con priorità a chi vive solo o ha poca istruzione; secondo invito e telefonata a chi non risponde agli screening. 4) **Madri straniere**: mediatori linguistico-culturali nei punti nascita e nei consultori con molte madri straniere, contatto attivo dal primo test di gravidanza. 5) **Persone con disabilità**: in ogni azienda sanitaria un percorso ospedaliero dedicato, con esami concentrati in un giorno e attrezzature accessibili, e un piano di salute annuale nel progetto di vita (02-C5).

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Dentista di base per ISEE sotto 15.000 euro + esenzione ISEE e tetto annuo dei ticket + chiamata attiva + mediatori + percorsi per la disabilità | 0,30 / 0,80 / 1,15 → 1,15 (2029) | 1 | ACCISE_SALUTE 0,50; SPESE_FISCALI 0,65 |
| ESSENZIALE | Dentista solo per prevenzione, igiene e urgenze (ISEE sotto 15.000) + solo tetto annuo dei ticket + chiamata attiva | 0,15 / 0,35 / 0,50 → 0,50 (2029) | 0,5 | ACCISE_SALUTE 0,25; SPESE_FISCALI 0,25 |
| PILOTA | Dentista di base e tetto dei ticket in tre Regioni (Nord, Centro, Sud) con valutazione indipendente + chiamata attiva nei distretti più svantaggiati | 0,05 / 0,10 / 0,10 → 0,10 (2028) | 0,15 | SPESE_FISCALI 0,10 |

Costi stimati da GovernAI: dentista 0,4-1,0 miliardi (se ne usa il 25-35% degli aventi diritto, 200-300 euro a testa), ticket 0,25-0,5, chiamata attiva 0,02-0,04 per sistemi e analisi (il personale è in 06-C2 e 06-C3), mediatori 0,04, percorsi per la disabilità 0,03-0,04 più 0,05 una tantum. Il costo del ticket è incerto: non esiste un dato pubblico su quanto ticket paga oggi chi ha ISEE basso.

**Articolato normativo essenziale** (disegno di legge collegato alla manovra e aggiornamento dei LEA)

> **Art. 1 (Finalità).** In attuazione degli articoli 3 e 32 della Costituzione, la presente legge riduce le barriere economiche e organizzative che impediscono alle persone con redditi bassi, con disabilità o di origine straniera di accedere alle cure.
>
> **Art. 2 (Assistenza odontoiatrica di base).** 1. Entro dodici mesi, con la procedura dell'articolo 1, comma 554, della legge 208/2015, l'allegato 4C del DPCM 12 gennaio 2017 è modificato in modo che l'assistenza odontoiatrica per le persone adulte di nuclei con ISEE inferiore a 15.000 euro comprenda [visita, igiene, otturazioni, estrazioni e protesi rimovibili / visita, igiene e urgenze]. 2. Le prestazioni sono erogate dalle strutture pubbliche e dagli studi odontoiatrici accreditati con cui le Regioni stipulano accordi contrattuali (articoli 8-quater e 8-quinquies del d.lgs. 502/1992), entro le tariffe massime nazionali. 3. Il finanziamento del Servizio sanitario nazionale è aumentato degli oneri del presente articolo.
>
> **Art. 3 (Ticket).** 1. In sostituzione dell'esenzione per reddito dell'articolo 8, comma 16, della legge 537/1993, e in attuazione dell'articolo 4 del d.lgs. 124/1998, sono esenti dalla partecipazione alla spesa per la specialistica le persone di nuclei con ISEE ordinario inferiore a [12.000] euro, a ogni età; restano le esenzioni per patologia, invalidità e gravidanza. Il minor gettito delle Regioni è compensato con un aumento del finanziamento del Servizio sanitario nazionale. 2. Per i nuclei con ISEE inferiore a [25.000] euro la partecipazione annua alla spesa non supera [150] euro, calcolata in automatico dal Sistema Tessera Sanitaria, che riceve dall'INPS la sola fascia di ISEE e la usa solo per il tetto, con modalità stabilite con decreto sentito il Garante per la protezione dei dati personali; nelle Regioni in piano di rientro il tetto comprende le quote regionali aggiuntive. 3. Alle persone esenti il farmacista consegna il medicinale equivalente al prezzo di riferimento; se il medico indica la non sostituibilità per motivi clinici, la differenza è a carico del Servizio sanitario nazionale.
>
> **Art. 4 (Medicina d'iniziativa).** Le aziende sanitarie individuano, con i dati del Fascicolo sanitario e delle esenzioni, le persone con malattie croniche senza controlli da oltre dodici mesi e quelle che non rispondono agli inviti degli screening, e le contattano attivamente tramite l'infermiere di famiglia e comunità, con priorità ai distretti più svantaggiati. Il trattamento dei dati è svolto per finalità di prevenzione ai sensi dell'articolo 2-sexies del d.lgs. 196/2003 e dell'articolo 12 del d.l. 179/2012, con dati, criteri e misure di sicurezza fissati con decreto del Ministro della salute d'intesa con le Regioni, sentito il Garante e dopo una valutazione d'impatto. La selezione non ha conseguenze diverse dall'invito e la persona può chiedere di non essere più contattata; dati su istruzione o condizione familiare si usano solo in forma aggregata per area.
>
> **Art. 5 (Nascita e disabilità).** 1. Con la procedura dell'articolo 2 sono inseriti nei livelli essenziali: a) la mediazione linguistico-culturale, anche a distanza, nei punti nascita e nei consultori in cui le madri straniere superano il 20%, con contatto attivo al primo accesso in gravidanza; b) un percorso ospedaliero accessibile per le persone con disabilità grave in ogni azienda sanitaria. 2. Su richiesta della persona, il progetto di vita del d.lgs. 62/2024 comprende un piano di salute annuale.
>
> **Art. 6 (Copertura finanziaria).** Agli oneri, pari a [300 / 150 / 50] milioni per il 2027, [800 / 350 / 100] milioni per il 2028 e [1.150 / 500 / 100] milioni annui dal 2029, si provvede mediante corrispondente riduzione dell'accantonamento relativo al Ministero della salute del fondo speciale di parte corrente, alimentato in legge di bilancio con le accise sui prodotti dannosi per la salute e il riordino delle spese fiscali, indicati e quantificati. Gli oneri sono valutati e monitorati ai sensi dell'articolo 17, commi 12 e seguenti, della legge 196/2009; le risorse aumentano il finanziamento del Servizio sanitario nazionale e sono ripartite tra le Regioni d'intesa. Le Regioni a statuto speciale e le Province autonome che finanziano da sé il servizio sanitario applicano le disposizioni compatibilmente con i propri statuti. La variante pilota si attua come sperimentazione triennale in tre Regioni, individuate con decreto d'intesa con le Regioni interessate, con valutazione indipendente.

**Cronoprogramma**

| Fase | Ministero della Salute | Regioni | INPS e Sistema TS | Aziende sanitarie |
|---|---|---|---|---|
| Primi 100 giorni | Ddl collegato; proposta di aggiornamento dei LEA odontoiatrici | Censimento degli studi convenzionabili | Specifiche per esenzione ISEE e tetto annuo | Liste dei cronici senza controlli |
| 12 mesi | LEA aggiornati; esenzione e tetto in vigore | Convenzioni con gli studi dentistici | Calcolo automatico del tetto | Chiamata attiva avviata; mediatori in servizio |
| Fine legislatura | Valutazione degli effetti per quinto di reddito | Percorsi per la disabilità in tutte le aziende | Relazione annuale | Divari di screening dimezzati |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Rinuncia a cure mediche, quinto più povero / più ricco | 5,5 volte (2025, Eurostat) | ≤ 4 | ≤ 3 (media UE 2,6) |
| Rinuncia al dentista per costo, quinto più povero | 5,9% (2025, Eurostat) | ≤ 4% | ≤ 3% |
| Famiglie del quinto più povero con spesa sanitaria catastrofica | 27,5% (2022, OMS) | ≤ 22% | ≤ 18% |
| Madri straniere con primo controllo dopo il primo trimestre | 9,8% (2024, CeDAP) | ≤ 6% | ≤ 4% |

**Rischi e mitigazione.** Pochi dentisti nel servizio pubblico: convenzioni con gli studi a tariffa nazionale. Domanda più alta del previsto: verifica dopo due anni e graduazione per fasce di ISEE. Dichiarazioni ISEE false: controlli dell'INPS e dell'Agenzia delle entrate. Le liste della chiamata attiva usano dati sanitari: base di legge specifica, valutazione d'impatto, parere del Garante e diritto di non essere più contattati. *Controllo giuridico del 29 novembre 2026: serve l'intesa con le Regioni per aggiornare i livelli essenziali (COS «richiede intesa»), FIS e UE condizionati; le correzioni indispensabili sono recepite.*

---

## 06-C12 — Carta della qualità della sanità: livelli essenziali garantiti in ogni Regione, tumori operati dove si fa bene, cure semplici vicino a casa

*Aggiunta il 29 novembre 2026 dopo la ricerca sull'equità della sanità (`benchmark/sanita_equita.md`, con `benchmark/sanita_territori.md`; dati `dati/serie/06b_*`). Scelte politiche di chi guida il progetto: soglie di volume vincolanti per la chirurgia dei tumori, con viaggio rimborsato; accordi tra Regioni per riportare nel territorio le cure di bassa e media complessità.*

**Problema in un dato.** Nel 2024 la mammografia nel programma pubblico raggiunge il **15,2%** delle donne in Calabria e il **73,9%** in Emilia-Romagna, e nessuna Regione del Mezzogiorno arriva al 60%; solo 5 Regioni su 21 superano 80 punti in tutte le aree dei LEA, nessuna al Sud (Ministero della salute, Nuovo sistema di garanzia 2024; `06b_nsg_punteggi_regioni.csv`). Ogni anno circa **30.000 pazienti** sono operati di tumore in ospedali sotto le soglie di volume: 109 reparti fanno 5 o meno interventi al seno l'anno, solo 17 ospedali su 214 superano 50 interventi sul pancreas, 3 al Sud (Agenas, Programma nazionale esiti 2025). Il Mezzogiorno paga **982 milioni netti** l'anno ad altre Regioni per curarsi, e 942 milioni di ricoveri fuori Regione sono di bassa e media complessità (Agenas, mobilità 2025, da sintesi pubblicata, da riscontrare sul portale). Chi vive in Calabria ha 52,6 anni attesi in buona salute, a Bolzano 67,9 (ISTAT, BES 2026).

**Soluzione.** Cinque regole. 1) **Piano di recupero sui LEA, non solo sui conti**: una Regione sotto 60 punti in un'area per due anni, o sotto 70 per tre, adotta un piano con obiettivi annuali e l'affiancamento di Agenas; se il piano fallisce, lo Stato si sostituisce solo nella funzione che non va (per esempio gli inviti agli screening), non in tutta la Regione. 2) **Tumori operati dove si fa bene**: soglie di volume vincolanti per pancreas, retto, polmone, colon, esofago, stomaco e seno; il servizio sanitario paga questi interventi solo negli ospedali della rete sopra soglia; gli altri fanno diagnosi e controlli; viaggio e alloggio di paziente e accompagnatore rimborsati; almeno un centro di riferimento per macroarea del Sud. 3) **Cure semplici vicino a casa**: ogni Regione con un saldo di mobilità peggiore di 40 euro per abitante concorda con le Regioni che la attraggono un piano di rientro per i ricoveri di bassa e media complessità, con gemellaggi tra équipe e più offerta nel territorio; se l'accordo non arriva, si applicano tariffe ridotte ai ricoveri a rischio di inappropriatezza. La scelta del luogo di cura resta sempre libera: gli accordi agiscono su tariffe e offerta, non sui pazienti. 4) **Ogni ospedale in chiaro**: esiti pubblicati ospedale per ospedale in formato aperto e un semaforo sugli esiti al momento della prenotazione. 5) **Disuguaglianze misurate**: rapporto annuale per Regione e azienda sanitaria con i dati sanitari collegati in forma anonima a istruzione e fascia di ISEE, e 3-4 indicatori di equità nei LEA.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Piani di recupero LEA con potere sostitutivo sulla funzione + soglie di volume vincolanti e viaggio rimborsato + accordi di rientro della mobilità + ospedali in chiaro + misura delle disuguaglianze | 0,02 / 0,05 / 0,05 → 0,05 (2028) | 1 | RIALLOCAZIONE 0,05 |
| ESSENZIALE | Piani di recupero LEA + soglie di volume vincolanti e viaggio rimborsato + ospedali in chiaro | 0,015 / 0,035 / 0,035 → 0,035 (2028) | 0,6 | RIALLOCAZIONE 0,035 |
| PILOTA | Ospedali in chiaro e misura delle disuguaglianze in tutta Italia; soglie di volume vincolanti per pancreas e retto | 0,005 / 0,015 / 0,015 → 0,015 (2028) | 0,2 | RIALLOCAZIONE 0,015 |

Costi stimati da GovernAI: squadre Agenas per i piani di recupero 0,01-0,02; rimborso del viaggio per 20.000-30.000 casi l'anno a 500-1.000 euro, 0,01-0,03; ospedali in chiaro 0,001-0,003; rapporto sulle disuguaglianze 0,003-0,005. Gli accordi di mobilità sono un trasferimento tra Regioni: se la fuga per cure semplici cala del 20-30%, restano ai servizi del Sud 0,1-0,25 miliardi l'anno, e le Regioni che oggi attraggono incassano altrettanto meno. **Nessun risparmio è contato.**

**Articolato normativo essenziale** (disegno di legge collegato alla manovra, intesa in Conferenza Stato-Regioni per la revisione degli standard ospedalieri)

> **Art. 1 (Finalità).** In attuazione degli articoli 3, 32, 117, secondo comma, lettera m), e 120, secondo comma, della Costituzione, la presente legge garantisce livelli essenziali e qualità delle cure uniformi su tutto il territorio.
>
> **Art. 2 (Piani di recupero dei livelli essenziali).** 1. La Regione con un punteggio inferiore a 60 in una macro-area del Nuovo sistema di garanzia (DM 12 marzo 2019) per due anni consecutivi, o inferiore a 70 per tre anni, adotta entro sei mesi un piano di recupero con obiettivi annuali, con l'affiancamento dell'Agenas. 2. Se dopo due anni gli obiettivi non sono raggiunti per cause imputabili alla Regione, il Consiglio dei ministri, con la procedura dell'articolo 8 della legge 131/2003, previa diffida con un termine congruo e con la partecipazione del Presidente della Regione, esercita il potere sostitutivo limitatamente alla funzione inadempiente, con un commissario per quella funzione per non più di tre anni. 3. Per le Regioni in piano di rientro o commissariate, il piano fa parte del programma operativo e il potere sostitutivo si esercita nella procedura in corso. 4. Il mancato raggiungimento degli obiettivi conta anche per l'accesso alla quota premiale del finanziamento.
>
> **Art. 3 (Soglie di volume).** 1. Con la revisione del regolamento sugli standard ospedalieri, d'intesa con la Conferenza Stato-Regioni, sono fissate soglie minime annue di interventi per la chirurgia oncologica di pancreas, retto, polmone, colon, esofago, stomaco e mammella. 2. Dopo diciotto mesi dalla revisione, il Servizio sanitario nazionale remunera gli interventi programmati solo negli stabilimenti della rete regionale o interregionale che hanno raggiunto la soglia nell'anno precedente; gli altri assicurano diagnosi, preparazione e controlli in rete con il centro di riferimento. Sono salvi gli interventi in urgenza e quelli negli stabilimenti delle isole minori e delle aree in cui la distanza dal centro più vicino supera una soglia fissata d'intesa. Le strutture private accreditate hanno le stesse soglie, che diventano requisito di accreditamento. 3. Sono rimborsate le spese di viaggio e di alloggio del paziente e di un accompagnatore, a carico dell'azienda sanitaria di residenza, con criteri e limiti fissati d'intesa in Conferenza Stato-Regioni. 4. La revisione individua le reti interregionali che assicurano, in ogni macroarea del Mezzogiorno, almeno un centro di riferimento per ciascuna chirurgia ad alta complessità; le Regioni le attuano con accordi.
>
> **Art. 4 (Mobilità).** 1. Ogni Regione con un saldo di mobilità passiva superiore a 40 euro per abitante concorda con le Regioni di destinazione un accordo triennale per riportare nel territorio di residenza i ricoveri e le prestazioni di bassa e media complessità, con volumi di rientro graduali, gemellaggi tra équipe e programmi per aumentare l'offerta. 2. Se l'accordo non è concluso entro dodici mesi, nella compensazione tra Regioni si applicano tariffe ridotte, stabilite nell'accordo interregionale sulla mobilità approvato in Conferenza Stato-Regioni, ai ricoveri ad alto rischio di inappropriatezza degli allegati 6A e 6B del DPCM 12 gennaio 2017. 3. Gli accordi non limitano il diritto di scegliere il luogo di cura tra le strutture accreditate, né l'accesso in urgenza; le persone sono informate dell'offerta disponibile nella Regione di residenza.
>
> **Art. 5 (Trasparenza ed equità).** 1. L'Agenas pubblica in formato aperto gli esiti del Programma nazionale esiti per ospedale, indicatore e anno; i sistemi di prenotazione e il Fascicolo sanitario mostrano un indicatore sintetico degli esiti della struttura, calcolato con misure corrette per la gravità dei casi e con metodo pubblico; prima della pubblicazione le strutture possono presentare osservazioni. 2. Il Ministero della salute, con l'ISTAT e l'INPS, pubblica ogni anno un rapporto sulle disuguaglianze di accesso ed esito per Regione e azienda sanitaria. Il collegamento dei flussi sanitari al titolo di studio e alla fascia di ISEE è fatto dall'ISTAT nel Programma statistico nazionale, con codici pseudonimi e senza dati identificativi al Ministero; si pubblicano solo dati aggregati, senza valori riferiti a meno di dieci persone; dati, operazioni e misure di sicurezza sono fissati con regolamento ai sensi dell'articolo 2-sexies del d.lgs. 196/2003, sentito il Garante e dopo una valutazione d'impatto. 3. Nel Nuovo sistema di garanzia sono inseriti indicatori di equità sugli screening, sulla presa in carico domiciliare e sul percorso nascita, con decreto del Ministro della salute d'intesa con la Conferenza Stato-Regioni.
>
> **Art. 6 (Copertura finanziaria).** Agli oneri, pari a [20 / 15 / 5] milioni per il 2027 e a [50 / 35 / 15] milioni annui dal 2028, si provvede a valere sulle risorse vincolate agli obiettivi di piano (articolo 1, commi 34 e 34-bis, della legge 662/1996), nei limiti degli importi indicati, accantonati in sede di intesa sul riparto; le risorse per l'Agenas le sono trasferite, quelle per il viaggio sono ripartite tra le Regioni in proporzione ai casi. Le Regioni a statuto speciale e le Province autonome che finanziano da sé il servizio sanitario applicano le disposizioni compatibilmente con i propri statuti.

**Cronoprogramma**

| Fase | Ministero della Salute | Regioni | Agenas | Ospedali |
|---|---|---|---|---|
| Primi 100 giorni | Ddl collegato; proposta di revisione degli standard ospedalieri | Elenco delle aree LEA sotto soglia | Specifiche dei dati aperti per ospedale | Censimento dei volumi |
| 12 mesi | Intesa sulle soglie di volume; primo rapporto sulle disuguaglianze | Piani di recupero; primi accordi di mobilità | Affiancamento; semaforo sugli esiti nei CUP | Riorganizzazione delle reti oncologiche |
| Fine legislatura | Verifica dei piani; eventuale potere sostitutivo per funzione | Centri di riferimento al Sud attivi | Valutazione degli esiti | Interventi solo sopra soglia |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Regioni con punteggio LEA ≥ 70 in tutte le aree | 12 su 21 (2024, NSG; stima GovernAI) | ≥ 17 | 21 |
| Mammografia nel programma pubblico, Regioni del Mezzogiorno | nessuna sopra il 60% (2024) | tutte sopra il 45% | tutte sopra il 60% |
| Pazienti operati di tumore in ospedali sotto soglia | circa 30.000 l'anno (2024, PNE; stima) | ≤ 15.000 | ≤ 5.000 |
| Saldo di mobilità del Mezzogiorno | −982 milioni (2025, Agenas da sintesi pubblicata) | −800 milioni | −700 milioni |

**Rischi e mitigazione.** Distanze più lunghe per chi abita nelle aree interne: viaggio rimborsato, diagnosi e controlli restano vicino a casa, eccezioni per le urgenze, le isole minori e le aree lontane dai centri (articolo 3), 18 mesi di transizione. Tensione con le Regioni: potere sostitutivo solo sulla funzione e solo dopo un piano fallito; soglie fissate d'intesa. Le Regioni che oggi attraggono pazienti perdono entrate: rientro graduale in tre anni e gemellaggi pagati. Dati collegati a istruzione e ISEE: collegamento fatto solo dall'ISTAT con codici pseudonimi, pubblicazione aggregata, regolamento, valutazione d'impatto e parere del Garante. *Controllo giuridico del 29 novembre 2026: serve l'intesa con le Regioni per gli standard ospedalieri e i LEA (COS «richiede intesa»), FIS e UE condizionati (la versione essenziale, senza collegamento di dati, è compatibile con il diritto UE); le correzioni indispensabili sono recepite.*

---

## 06-C13 — Prevenzione che arriva a casa e farmaci che costano meno: screening e vaccini con chiamata attiva, colloquio di prevenzione, generico di base, ticket per reddito

*Aggiunta il 5 dicembre 2026 dopo il secondo giro sull'equità della sanità (`benchmark/sanita2_equita.md`, con `benchmark/sanita2_spesa.md`, `sanita2_prevenzione.md`; dati `dati/serie/06e_*`, `06f_*`). Scelte politiche di chi guida il progetto: il generico diventa la scelta di base e il ticket fisso regionale sui farmaci si abolisce per chi ha un ISEE sotto 25.000 euro, dentro il tetto annuo di 06-C11; la detrazione sanitaria non vale più per i farmaci da banco e per il sovrapprezzo della marca (nuova copertura SF31). Completa 06-C6 «Dividendo della prevenzione», 06-C11 «Sanità alla pari» e 06-C12 «Carta della qualità».*

**Problema in un dato.**
- **Spesa di tasca propria.** Nel 2025 gli italiani hanno pagato di tasca propria 42,4 miliardi, il 22,3% della spesa sanitaria, contro il 15,1% nella UE e il 10,3% in Francia. I farmaci pagati dai cittadini valgono 10,7 miliardi, il 22% in più dal 2019 (ISTAT, Eurostat, AIFA).
- **La marca costa.** Scegliere la marca invece del generico costa alle famiglie 1,04 miliardi l'anno: 22,35 euro a testa al Sud, 13,73 al Nord. Il Sud usa la metà dei generici del Nord. Con la marca, il ticket fisso regionale costa 37 euro l'anno a un abitante della Campania e 13 a uno di Trento (AIFA OsMed).
- **Chi rinuncia.** Rinuncia ai farmaci per motivi economici il 9,5% del quinto più povero e il 3,6% del più ricco (Eurostat, 2019, ultimo dato).
- **Screening.** In Calabria resta senza mammografia nei tempi il 52% delle donne, nelle regioni migliori il 10-14%. Senza test per il tumore del colon-retto resta l'86% delle persone in Calabria e il 77% in Puglia. Chi non riceve né la lettera né il consiglio del medico fa il test solo nel 5% dei casi (ISS PASSI, ONS).
- **Vaccini.** L'antinfluenzale raggiunge il 52,5% degli over 65, contro un obiettivo del 75%. La vaccinazione HPV completa arriva al 51% delle ragazze e al 45% dei ragazzi (Ministero della salute, dati di stampa da verificare).
- **Istruzione e salute.** Tra 30 e 69 anni chi ha al massimo la licenza media muore 1,83 volte più dei laureati, contro 1,61 nel 2019. È sedentario il 49,8% di chi ha poca istruzione e il 15% dei laureati (ISTAT, PASSI).

**Soluzione.** Cinque interventi: screening che arriva a casa, vaccini con chiamata attiva, un colloquio di prevenzione nelle età chiave, farmaci che costano meno a chi ha poco, la spesa di tasca propria in chiaro.
1. **Screening che arriva a casa.**
   - Il test per il tumore del colon-retto arriva a casa o in farmacia, con l'invito della Regione e il richiamo del medico di base.
   - Le fasce d'età seguono le raccomandazioni europee: mammografia da 45 a 74 anni, colon-retto da 50 a 74, test HPV per la cervice. Entrano nei livelli essenziali con un decreto d'intesa con le Regioni e con i fondi corrispondenti.
   - I test fatti fuori dal programma pubblico, anche dai privati, entrano nel fascicolo sanitario, così chi è già controllato non riceve inviti inutili e chi non lo è viene cercato. Ognuno può oscurarli.
2. **Vaccini con chiamata attiva.** Medici di base e farmacie chiamano gli over 65 per l'antinfluenzale; il vaccino HPV si offre a scuola a 12 anni.
3. **Un colloquio di prevenzione a 45, 60 e 70 anni.**
   - Nelle Case della Comunità, come in Francia: rischi, screening, vaccini, fumo, alcol, movimento.
   - Chi vuole smettere di fumare riceve un percorso gratuito; l'attività fisica si può prescrivere.
4. **Farmaci che costano meno a chi ha poco.**
   - Il farmacista consegna il generico, salvo richiesta contraria del paziente o motivazione del medico, come la legge già prevede, e avvisa per iscritto di quanto costa in più la marca.
   - Il ticket fisso regionale sui farmaci si abolisce per chi ha un ISEE sotto i 25.000 euro; lo Stato compensa le Regioni per il ticket che non incassano.
   - I farmaci di fascia C essenziali per i malati cronici, scelti dall'AIFA con criteri pubblici, diventano gratuiti per chi ha un ISEE basso.
5. **La spesa di tasca propria in chiaro.**
   - Nel fascicolo sanitario ognuno vede quanto ha speso di tasca propria nell'anno; chi non vuole può opporsi.
   - Ogni Regione pubblica la sua spesa per la prevenzione, che deve arrivare al 5% previsto dai livelli essenziali.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Tutti e cinque gli interventi | 0,05 / 0,45 / 0,60 → 0,60 (2029) | 1 | SPESE_FISCALI 0,28 (SF31); RIALLOCAZIONE 0,32 |
| ESSENZIALE | Screening, vaccini, generico di base e spesa in chiaro come la piena; ticket fisso abolito solo per ISEE sotto 15.000 euro; senza colloquio di prevenzione e senza fascia C gratuita | 0,03 / 0,20 / 0,25 → 0,25 (2029) | 0,55 | SPESE_FISCALI 0,20 (SF31); RIALLOCAZIONE 0,05 |
| **ZERO** | Solo regole: generico di base, fasce d'età europee e registro dei test fuori programma, spesa per prevenzione pubblicata e vincolata, spesa di tasca propria nel fascicolo | 0,01 / 0,01 / 0,01 → 0,01 | 0,3 | RIALLOCAZIONE 0,01 |

**Costi stimati da GovernAI:**
- screening che arriva a casa e fasce d'età europee: circa 0,12 miliardi l'anno, due terzi nel Mezzogiorno;
- vaccini con chiamata attiva: 0,04-0,06 miliardi;
- colloquio di prevenzione e percorsi per smettere di fumare: 0,10-0,15 miliardi;
- ticket fisso abolito per ISEE sotto 25.000 euro: 0,12-0,19 miliardi (abolirlo per tutti costerebbe 0,48);
- fascia C essenziale gratuita: 0,08-0,20 miliardi;
- generico di base: nessun costo pubblico; le famiglie risparmiano 0,3-0,5 miliardi l'anno.

Una parte degli interventi di prevenzione si coordina con il fondo di 06-C6, se adottato, senza contarla due volte.

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 3, secondo comma, e 32 della Costituzione, la presente legge riduce le differenze territoriali e sociali nella prevenzione e la spesa sanitaria di tasca propria delle famiglie con meno risorse.
>
> **Art. 2 (Screening).** 1. Con decreto del Presidente del Consiglio dei ministri di aggiornamento dei livelli essenziali di assistenza, adottato ai sensi dell'articolo 1, comma 554, della legge 28 dicembre 2015, n. 208, previa intesa in Conferenza Stato-Regioni, i programmi di screening oncologico organizzato inclusi nei livelli essenziali di assistenza sono adeguati alle fasce di età raccomandate dal Consiglio dell'Unione europea; il livello del finanziamento del Servizio sanitario nazionale è incrementato dei relativi oneri. 2. Le Regioni assicurano l'invito attivo, la consegna del test per lo screening del colon-retto a domicilio o tramite le farmacie e il richiamo da parte del medico di medicina generale. 3. Le strutture sanitarie, anche private non accreditate, trasmettono al fascicolo sanitario elettronico di cui all'articolo 12 del decreto-legge 18 ottobre 2012, n. 179, gli esiti dei test di screening eseguiti al di fuori dei programmi organizzati, che sono utilizzati ai fini della chiamata; resta fermo il diritto dell'assistito all'oscuramento dei dati.
>
> **Art. 3 (Vaccinazioni e prevenzione).** 1. Le Regioni organizzano la chiamata attiva degli assistiti con più di 65 anni per la vaccinazione antinfluenzale, anche attraverso i medici di medicina generale e le farmacie, e l'offerta della vaccinazione contro l'HPV nelle scuole. 2. [PIENA] Nelle Case della Comunità è offerto un colloquio di prevenzione a 45, 60 e 70 anni, con l'accesso gratuito ai percorsi per smettere di fumare e la prescrizione dell'attività fisica.
>
> **Art. 4 (Farmaci).** 1. All'articolo 11, comma 12, del decreto-legge 24 gennaio 2012, n. 1, è aggiunto il seguente periodo: "Il farmacista, prima di dispensare un medicinale di prezzo superiore a quello dell'equivalente di prezzo più basso richiesto dall'assistito, lo informa per iscritto della differenza di prezzo a suo carico." 2. Per gli assistiti con ISEE non superiore a [PIENA: 25.000; ESSENZIALE: 15.000] euro non si applicano le quote fisse di compartecipazione sui medicinali disposte dalle Regioni ai sensi dell'articolo 4 del decreto-legge 18 settembre 2001, n. 347. Il minor gettito è compensato alle Regioni con una quota del finanziamento del Servizio sanitario nazionale ripartita d'intesa in Conferenza Stato-Regioni; per le Regioni in piano di rientro la compensazione sostituisce le misure corrispondenti del piano. 3. [PIENA] Sono a carico del Servizio sanitario nazionale, per gli assistiti con patologie croniche e ISEE basso, i medicinali di fascia C individuati come essenziali dall'AIFA.
>
> **Art. 5 (Trasparenza).** 1. Il fascicolo sanitario elettronico riporta ogni anno all'assistito, in forma aggregata per tipo di prestazione, la spesa sanitaria sostenuta di tasca propria risultante dal Sistema tessera sanitaria, salvo che l'assistito si sia opposto alla trasmissione dei dati di spesa; le modalità sono stabilite con decreto del Ministro dell'economia e delle finanze, di concerto con il Ministro della salute, sentito il Garante per la protezione dei dati personali. 2. Le Regioni pubblicano ogni anno la spesa per la prevenzione collettiva e la sua quota sul finanziamento, che non può essere inferiore a quella prevista dai livelli essenziali.
>
> **Art. 6 (Copertura finanziaria).** Agli oneri, pari a [PIENA: 0,05 miliardi per il 2027, 0,45 miliardi per il 2028 e 0,60 miliardi annui dal 2029] si provvede per 0,28 miliardi annui con le maggiori entrate derivanti dalla modifica dell'articolo 15, comma 1, lettera c), del testo unico delle imposte sui redditi disposta dall'articolo 7 della presente legge (misura SF31) e per la quota restante mediante riduzione delle autorizzazioni di spesa indicate, per capitolo e per anno, nell'allegato.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; intesa sulle fasce d'età degli screening; piano di consegna dei test con le farmacie; regola del generico di base | Ministero della salute, AIFA, Regioni, farmacie |
| 12 mesi | Inviti e test a domicilio nelle regioni con l'adesione più bassa; chiamata attiva per l'antinfluenzale; ticket fisso abolito per ISEE basso; spesa di tasca propria nel fascicolo | Regioni, ASL, medici di base, Sistema tessera sanitaria |
| Fine legislatura | Valutazione: adesione agli screening per regione e istruzione, coperture vaccinali, spesa di tasca propria per farmaci, divario di mortalità per istruzione | ISS, ISTAT, AIFA, valutatore indipendente |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Persone senza test per il colon-retto in Calabria | 86% (PASSI 2019-2023) | 70% | 55% |
| Antinfluenzale negli over 65 | 52,5% (2024/25) | 62% | 75% |
| Quota di generici sulla spesa farmaceutica al Sud | 23% (2025) | 32% | 40% |
| Rinuncia ai farmaci per motivi economici nel quinto più povero | 9,5% (2019) | 7% | 5% |

**Rischi e mitigazione.**
- **Pazienti abituati alla marca:** possono chiederla e pagare la differenza, come oggi; il medico può motivare la marca per ragioni cliniche.
- **Inviti a chi è già controllato:** i test fatti fuori programma entrano nel registro.
- **Regioni che non spendono per la prevenzione:** la spesa si pubblica ed è vincolata alla quota dei livelli essenziali.
- **Meno detrazioni:** si tolgono solo per i farmaci da banco e per il sovrapprezzo della marca; restano per tutte le altre spese sanitarie.
*Controllo giuridico del 5 dicembre 2026: compatibile con condizioni; servono l'intesa con le Regioni e un decreto sui livelli essenziali finanziato per le nuove fasce degli screening. I test dei privati entrano nel fascicolo con il diritto di oscurarli. Il generico di base esiste già per legge: si aggiunge l'avviso scritto sul prezzo. Lo Stato compensa le Regioni per i ticket aboliti; la spesa di tasca propria nel fascicolo richiede una base di legge, il diritto di opporsi e il parere del Garante. La copertura SF31 conta 0,28 miliardi, perché le persone con disabilità e i malati cronici gravi conservano la detrazione. Le correzioni sono recepite.*

---

## 06-C14 — Mente, dipendenze e cura: la psicoterapia come diritto, una rete per i ragazzi in crisi, il gioco che paga le cure, sollievo per chi assiste

*Aggiunta il 5 dicembre 2026 dopo il secondo giro sull'equità della sanità (`benchmark/sanita2_equita.md`, con `benchmark/sanita2_cura.md`; dati `dati/serie/06g_*`). Scelte politiche di chi guida il progetto: la psicoterapia breve entra nei livelli essenziali al posto del bonus psicologo; un contributo di scopo dell'1,5% sulle perdite al gioco (nuova copertura AS06) e limiti di perdita obbligatori online. Completa 06-C4 «Budget di cura per la non autosufficienza», 06-C5 «Salute mentale al 5%» e 06-C9 (equipe nelle scuole), senza ripeterle.*

**Problema in un dato.**
- **Ragazzi in crisi.** Gli accessi in pronto soccorso di minori per disturbi psichici sono passati da 62.174 nel 2022 a 74.806 nel 2024 (+20%); i giovani tra 18 e 24 anni sono altri 66.120. I posti di neuropsichiatria infantile sono 403 e non esiste un flusso nazionale di dati (Ministero della salute, SINPIA).
- **Bonus psicologo.** Nel 2024 i fondi bastavano per meno del 4% delle 400.505 domande. Al Sud passava solo chi aveva un ISEE sotto i 2.000 euro, a Bolzano fino a 14.871. Dal 2028 il fondo è di 8 milioni l'anno (INPS).
- **Dipendenze.** I servizi per le dipendenze seguono 131.000 persone per droghe e 65.000 per alcol, con 6.198 addetti; è in cura solo l'8% di chi beve in modo dannoso. I giocatori perdono 21,5 miliardi l'anno, lo Stato ne incassa 11,6 e per curare il gioco patologico vanno circa 32 milioni (Relazione al Parlamento, ADM, ISS).
- **Non autosufficienza.** Tra gli anziani con limitazioni gravi non ha aiuto sufficiente il 51% del quinto più povero e il 38% del più ricco. I posti residenziali vanno da 42,5 ogni 1.000 over 65 a Bolzano a 1,2 in Sicilia. Circa 4 milioni di persone assistono un familiare per almeno 20 ore a settimana (ISTAT, Annuario SSN).
- **Margini.** Un detenuto su tre è tossicodipendente e 872 persone aspettano un posto nelle residenze per le misure di sicurezza (dato di fonte secondaria); il 26% delle persone senza dimora non ha né tessera sanitaria né codice per gli stranieri irregolari (ISTAT).

**Soluzione.** Cinque interventi: la psicoterapia come diritto, una rete per i ragazzi in crisi, il gioco che paga le cure, sollievo e visite a casa per gli anziani e chi li assiste, cura in carcere e in strada.
1. **La psicoterapia come diritto.**
   - La psicoterapia breve entra nei livelli essenziali: si prenota con la richiesta del medico di base o del pediatra, come una visita, con il ticket per reddito.
   - Gli psicologi lavorano nelle Case della Comunità; il bonus psicologo in denaro viene assorbito.
2. **Una rete per i ragazzi in crisi.**
   - In ogni Regione un'équipe per le crisi dei minori, centri diurni e più posti di neuropsichiatria infantile, almeno 1 ogni 50.000 minori.
   - Un flusso nazionale di dati sulla salute mentale dei minori.
3. **Il gioco che paga le cure.**
   - Un contributo di scopo dell'1,5% sulle perdite dei giocatori, pagato dai concessionari dall'anno successivo insieme alle altre imposte sul gioco, finanzia i servizi per le dipendenze.
   - I conti di gioco online hanno un limite di perdita mensile obbligatorio, che il giocatore sceglie all'apertura e può abbassare in ogni momento. La regola si notifica prima alla Commissione europea.
   - Più personale nei servizi per le dipendenze, anche per alcol e gioco.
4. **Sollievo e visite a casa.**
   - Una visita preventiva a casa per gli over 75 che vivono soli, fatta dalle squadre infermieristiche di quartiere (06-C8).
   - Tre settimane di sollievo l'anno per chi assiste un familiare non autosufficiente, con un posto temporaneo in struttura o un aiuto a casa, come livello essenziale finanziato e deciso d'intesa con le Regioni.
5. **Cura in carcere e in strada.**
   - Cure per le dipendenze dentro il carcere e subito dopo l'uscita; un piano con il Ministero della giustizia e le Regioni per svuotare le liste di attesa delle residenze per le misure di sicurezza con servizi sul territorio, e una riforma per legge entro un anno, come chiede la Corte costituzionale.
   - Medico e ambulatori di strada per le persone senza dimora, anche per gli stranieri senza permesso, come la legge già prevede.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Tutti e cinque gli interventi | 0,05 / 0,60 / 0,80 → 0,80 (2029) | 1 | ACCISE_SALUTE 0,25 (AS06); RIALLOCAZIONE 0,55 |
| **ESSENZIALE** | Psicoterapia come diritto solo per chi ha meno di 25 anni e per ISEE basso; rete per i ragazzi in crisi; gioco e dipendenze come la piena; sollievo dentro i fondi già previsti per i caregiver; carcere e strada ridotti | 0,03 / 0,35 / 0,45 → 0,45 (2029) | 0,6 | ACCISE_SALUTE 0,25 (AS06); RIALLOCAZIONE 0,20 |
| ZERO | Solo regole: limiti di perdita obbligatori sui conti di gioco online, flusso nazionale sulla salute mentale dei minori, sollievo per chi assiste dentro i fondi già previsti, misura di chi resta senza cure | 0,01 / 0,01 / 0,01 → 0,01 | 0,3 | RIALLOCAZIONE 0,01 |

**Costi stimati da GovernAI:**
- psicoterapia nei livelli essenziali: 0,15-0,30 miliardi l'anno nella piena, circa 0,10 nella essenziale;
- rete per i ragazzi in crisi: 0,13-0,16 miliardi;
- servizi per le dipendenze: 0,12-0,15 miliardi, pagati dal contributo sul gioco (0,25-0,32);
- visite a casa per gli over 75 soli: 0,06-0,12 miliardi;
- sollievo per chi assiste: 0,15-0,30 miliardi, in parte con i 207 milioni già previsti per i caregiver;
- carcere e strada: 0,08-0,13 miliardi.

Una parte degli interventi sulla salute mentale si finanzia dentro 06-C5, se adottata, senza contarla due volte.

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 3, 32 e 38 della Costituzione, la presente legge garantisce l'accesso alle cure per la salute mentale e le dipendenze e il sostegno alle persone non autosufficienti e a chi le assiste, a partire da chi ha meno risorse.
>
> **Art. 2 (Psicoterapia).** Con decreto del Presidente del Consiglio dei ministri di aggiornamento dei livelli essenziali di assistenza, previa intesa in Conferenza Stato-Regioni, la psicoterapia breve [ESSENZIALE: per le persone con meno di venticinque anni e per gli assistiti con ISEE basso] è inclusa tra le prestazioni erogate su prescrizione del medico di medicina generale o del pediatra di libera scelta, con la compartecipazione prevista per le prestazioni specialistiche. Il contributo per le sessioni di psicoterapia di cui all'articolo 1-quater del decreto-legge 30 dicembre 2021, n. 228, è assorbito.
>
> **Art. 3 (Minori in crisi).** Le Regioni assicurano un'équipe per le urgenze psichiatriche dei minori, centri diurni e posti di neuropsichiatria infantile secondo lo standard stabilito con decreto del Ministro della salute, previa intesa in Conferenza Stato-Regioni. Il Ministero istituisce un flusso informativo nazionale sulla salute mentale dei minori, con regolamento adottato ai sensi dell'articolo 2-sexies del decreto legislativo 30 giugno 2003, n. 196, sentito il Garante per la protezione dei dati personali.
>
> **Art. 4 (Gioco e dipendenze).** 1. Dal primo anno successivo all'entrata in vigore della presente legge è istituito un contributo di scopo pari all'1,5 per cento della raccolta al netto delle vincite dei giochi pubblici, dovuto dai concessionari in aggiunta al prelievo erariale unico e all'imposta unica, versato e accertato con le stesse modalità, e destinato al finanziamento dei servizi per le dipendenze. 2. Al decreto legislativo 25 marzo 2024, n. 41, è previsto che per i conti di gioco a distanza sia obbligatorio un limite di perdita mensile scelto dal giocatore all'apertura, modificabile in diminuzione in ogni momento e in aumento con efficacia differita di sette giorni. La disposizione si applica dopo la procedura di informazione prevista dalla direttiva (UE) 2015/1535.
>
> **Art. 5 (Non autosufficienza e caregiver).** 1. Le squadre infermieristiche di comunità offrono una visita preventiva a domicilio alle persone con più di 75 anni che vivono sole. 2. Alle persone che assistono un familiare non autosufficiente spettano fino a tre settimane l'anno di sollievo, con ricovero temporaneo o assistenza domiciliare, come livello essenziale delle prestazioni definito con intesa in Conferenza unificata e finanziato con le risorse dell'articolo 7 e con quelle del fondo di cui all'articolo 1, comma 254, della legge 27 dicembre 2017, n. 205, in coordinamento con il decreto legislativo 15 marzo 2024, n. 29.
>
> **Art. 6 (Carcere e strada).** Le aziende sanitarie assicurano la presa in carico delle dipendenze negli istituti penitenziari e la continuità delle cure dopo la scarcerazione, e organizzano ambulatori di strada per le persone senza dimora, aperti anche agli stranieri di cui all'articolo 35 del decreto legislativo 25 luglio 1998, n. 286. Il Ministero della salute e il Ministero della giustizia, d'intesa con la Conferenza Stato-Regioni, adottano un piano per ridurre le liste di attesa nelle residenze per l'esecuzione delle misure di sicurezza con servizi territoriali, e il Governo presenta entro un anno un disegno di legge di riforma della disciplina delle residenze, secondo quanto indicato dalla Corte costituzionale nella sentenza n. 22 del 2022.
>
> **Art. 7 (Copertura finanziaria).** Agli oneri, pari a [PIENA: 0,05 miliardi per il 2027, 0,60 miliardi per il 2028 e 0,80 miliardi annui dal 2029] si provvede per 0,25 miliardi annui con il contributo dell'articolo 4 e per la quota restante mediante riduzione delle autorizzazioni di spesa indicate, per capitolo e per anno, nell'allegato. Il Ministero dell'economia e delle finanze monitora il gettito del contributo; se è inferiore alle previsioni, si applica l'articolo 17, comma 12, della legge 31 dicembre 2009, n. 196.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; aggiornamento dei livelli essenziali avviato; limiti di perdita online; standard per la neuropsichiatria infantile | Ministero della salute, ADM, Regioni |
| 12 mesi | Prime prescrizioni di psicoterapia; équipe per i minori in crisi; contributo sul gioco attivo; visite a casa agli over 75 soli | Regioni, ASL, Case della Comunità, concessionari |
| Fine legislatura | Valutazione: accessi in pronto soccorso dei minori, persone in cura per dipendenze, anziani senza aiuto per reddito, lista di attesa delle residenze per le misure di sicurezza | ISS, ISTAT, valutatore indipendente |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Accessi in pronto soccorso di minori per disturbi psichici | 74.806 (2024) | 68.000 | 60.000 |
| Persone che bevono in modo dannoso in cura | 8% (2024) | 12% | 16% |
| Anziani con limitazioni gravi senza aiuto sufficiente nel quinto più povero | 51% (2019) | 42% | 35% |
| Persone in attesa di un posto nelle residenze per le misure di sicurezza | 872 (fonte secondaria) | 400 | 100 |

**Rischi e mitigazione.**
- **Domanda di psicoterapia superiore all'offerta:** la prescrizione passa dal medico, con priorità ai giovani e ai casi più gravi; gli psicologi si assumono a tappe.
- **Il contributo sul gioco ricade sui giocatori:** i concessionari possono ridurre le vincite; ma il contributo è piccolo rispetto alle perdite e finanzia proprio le cure.
- **Limiti di perdita aggirati con più conti:** il limite è legato al codice fiscale su tutti i concessionari.
- **Sollievo che non trova posti:** si usa anche l'assistenza a casa, non solo il ricovero temporaneo.
*Controllo giuridico del 5 dicembre 2026: compatibile con condizioni; servono l'intesa con le Regioni per psicoterapia, neuropsichiatria e sollievo, e la notifica alla Commissione europea del limite di perdita online. Il contributo sul gioco è legittimo anche per le concessioni in corso e si riscuote con le altre imposte sul gioco. Per le residenze per le misure di sicurezza la Corte costituzionale chiede una riforma per legge con il Ministero della giustizia. Le correzioni sono recepite.*
