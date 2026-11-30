# Una scuola più equa: dove abiti e in quale scuola finisci

*Ricerca del 30 novembre 2026 per l'area 05 Istruzione. Bozza scritta da un agente AI, non rivista da una persona. Calcoli: `dati/script/05b_scuola_territori.py`; dati: `dati/serie/05b_*.csv`, registro `_registro_05b.csv`; file grezzi in `dati/raw/05b_*`. Legenda: [Fatto] con fonte; [Stima] calcolo GovernAI; [Valutazione] giudizio.*

## In breve

1. **Restare a scuola non basta più come misura.** L'abbandono precoce è sceso all'8,2% nel 2025, e la Calabria è al 6,5%, sotto la media UE. Ma in Calabria il 19,5% di chi finisce la terza media è a rischio di dispersione implicita: è a scuola ma non ha imparato il minimo. In Sicilia la quota è il 22,6%, in Friuli-Venezia Giulia il 6,3%. Ogni anno sono circa 64.000 ragazze e ragazzi nelle sole scuole statali, e la metà vive nel Mezzogiorno, che ha poco più di un terzo degli alunni. [Fatto; Stima per i conteggi]
2. **Nel Sud conta anche la classe in cui finisci.** Nelle scuole medie del Nord Est e del Centro solo l'8-12% delle differenze di punteggio dipende dalla scuola e dalla classe frequentata. In Sicilia, Sardegna, Calabria e Basilicata, per la matematica, la quota sale al 41%, e 26 punti su 41 dipendono dalla classe dentro la stessa scuola. INVALSI considera accettabile un valore sotto il 15%. Nessun intervento del programma riguarda il modo in cui si formano le classi. [Fatto]
3. **Il tempo pieno segue la geografia dei risultati.** Nel 2024/25 frequenta il tempo pieno il 55% degli alunni della primaria statale nel Centro-Nord e il 24% nel Mezzogiorno. A Palermo la quota è il 6,8%, a Isernia il 2,8%, a Milano il 97%. Il 38% dei plessi di primaria dichiarava una mensa nel 2018/19: il 48% nel Centro-Nord, il 20% nel Mezzogiorno. Solo 8 province del Mezzogiorno su 38 superano il 40% di alunni a tempo pieno. [Fatto; Stima per i conteggi]
4. **I supplenti sono soprattutto al Nord.** Su un posto comune su sei nel Centro-Nord insegna un supplente annuale (15,9%), uno su undici nel Mezzogiorno (9,4%). Sul sostegno i supplenti sono il 56% in Italia e il 72% in Piemonte. Al Nord il 32% degli insegnanti di sostegno non ha la specializzazione, nel Mezzogiorno l'11%. Il 58% degli alunni con disabilità ha cambiato insegnante di sostegno rispetto all'anno prima. Il divario di continuità va dal Sud al Nord, al contrario di quello degli apprendimenti. [Fatto; Stima per le quote per area]
5. **Degli edifici si sa poco.** Nel 2024/25 solo il 17% degli edifici scolastici statali risulta progettato con norme antisismiche o adeguato. Per il 33% lo stato sismico è «non definito»: nel Lazio è il 64%, in Campania il 60%. [Fatto; Stima per le medie]

## 1. Gli apprendimenti per regione (INVALSI 2026, PISA 2022)

Fonte: INVALSI, *Rapporto nazionale prove INVALSI 2026*, https://www.invalsi.it/wp-content/uploads/2026/07/Rapporto-Prove-INVALSI-2026.pdf. Le tabelle per regione sono testo nel PDF e lo script le legge in automatico (serie `05b_invalsi_traguardi_regioni`, 12 tabelle con le serie dal 2018). Le figure sulla dispersione implicita sono immagini: i valori sono trascritti a mano nello script, con il numero della figura.

**Quota di studenti che raggiunge i traguardi nel 2026** (livello 3 o più; la quota sotto il livello base è il complemento):

| | III media Italiano | III media Matematica | Ultimo anno Italiano | Ultimo anno Matematica |
|---|---|---|---|---|
| Italia | 57% | 55% | n.d. | n.d. |
| Migliore | Umbria e Marche 64% | Trento 66% | Veneto e FVG 65% | Veneto 65% |
| Peggiore | Sicilia e Bolzano (scuole in lingua italiana) 46% | Sicilia 38% | Campania 43% | Sardegna 33% |
| Calabria | 49% | 41% | 45% | 43% |
| Campania | 51% | 44% | 43% | 42% |

[Fatto] Il dato nazionale viene dal comunicato INVALSI, i valori regionali dalle figure 4.1.2.2, 4.2.2.2, 6.1.2.3 e 6.2.2.3.

- **Il calo riguarda anche il Nord.** In III media la quota in linea con i traguardi in Italiano scende dal 2018 al 2026 in tutte le regioni: in Lombardia dal 73% al 61%, in Piemonte dal 70% al 58%, in Sicilia dal 53% al 46%. Il divario Nord-Sud si stringe in parte perché il Nord peggiora. [Fatto]
- **Inglese.** In V primaria il listening A1 va dal 72% della Sardegna al 95% di Bolzano. All'ultimo anno il listening B2 va dal 25% della Calabria al 67% di Valle d'Aosta, Friuli-Venezia Giulia e Bolzano. [Fatto]
- **Dispersione implicita (figure 8.2.2 e 8.2.6, serie `05b_invalsi_dispersione_implicita_regioni`):**
  - *Rischio in III media:* Italia 12,3%. Sicilia 22,6%, Sardegna 20,2%, Calabria 19,5%, Campania 18,0%; Friuli-Venezia Giulia 6,3%, Veneto 6,9%, Trento 7,2%.
  - *Ultimo anno delle superiori:* Italia 6,3% (8,7% nel 2025). Campania 12,6%, Sardegna 11,9%; Trento 1,3%, FVG 1,7%. [Fatto]
- **Il calo al Sud è reale ma oscilla.** All'ultimo anno la dispersione implicita del «Sud» INVALSI (Abruzzo, Molise, Campania, Puglia) passa dal 17,7% del 2021 al 10,2% del 2026, con una risalita al 14,1% nel 2025. Per il «Sud e Isole» (Basilicata, Calabria, Sicilia, Sardegna) i valori sono 17,5%, 9,5% e 12,5% (figura 8.2.5). INVALSI stesso invita a verificare nei prossimi anni se il calo del 2026 si consolida. [Fatto]
- **Quanti sono.** Nelle scuole medie statali la terza classe conta 508.000 alunni (MIM 2024/25). Applicando i tassi regionali di rischio, sono circa 63.700 a rischio di dispersione implicita, di cui 33.200 nel Mezzogiorno (52%, con il 36% degli alunni). Con il tasso del Centro-Nord (9,3%), nel Mezzogiorno sarebbero circa 16.000 in meno per ogni leva. [Stima]
- **Abbandono e dispersione implicita non coincidono** (Eurostat edat_lfse_16, NUTS2, 2025, serie `05b_elet_regioni`). La Calabria ha il 6,5% di abbandono precoce e il 19,5% di rischio implicito. Sicilia (13,7%) e Sardegna (13,6%) restano sopra il 9% UE su entrambi i fronti. Nel Centro-Nord superano il 9% nell'abbandono anche Liguria (9,3%) e Toscana (9,8%), che hanno un rischio di dispersione implicita vicino o sopra la media (12,8% e 10,6%). [Fatto]
- **PISA 2022 per macro-area** (15enni; INVALSI, *Sintesi dei risultati PISA 2022*, tabella 5, https://www.invalsi.it/wp-content/uploads/2025/05/Sintesi_Risultati_PISA2022.pdf, trascritta a mano). Matematica: Nord Ovest 500, Nord Est 496, Centro 472, Sud 434, Sud e Isole 441; media OCSE 472. Lettura: 503, 505, 485, 449, 456. Al Sud circa il 55% dei 15enni raggiunge il livello minimo in matematica, al Nord oltre l'80%. Tra il Sud e il Nord Ovest ci sono 66 punti in matematica. La distanza tra il 10% migliore e il 10% peggiore (214-230 punti) è simile in tutte le aree: il Sud non è più diseguale al suo interno, è spostato tutto più in basso. [Fatto]

## 2. Dipende dalla scuola e dalla classe in cui finisci

Fonte: INVALSI, *Rapporto nazionale 2025*, cap. 5.2, figure 5.2.1, 5.2.2 e 5.2.4, https://www.invalsi.it/wp-content/uploads/2025/10/Rapporto-prove-INVALSI-2025.pdf. Sono grafici-immagine trascritti a mano (serie `05b_invalsi_varianza_scuole_classi`). Il Rapporto 2026 non ripete l'analisi. INVALSI la fa solo per il primo ciclo, perché alle superiori la scelta dell'indirizzo crea differenze tra scuole per costruzione.

**Quota della variabilità dei punteggi dovuta alla scuola e alla classe frequentata** (tra scuole + tra classi della stessa scuola), 2025:

| | II primaria Ita | II primaria Mat | V primaria Ita | V primaria Mat | III media Ita | III media Mat |
|---|---|---|---|---|---|---|
| Nord Ovest | 20 | 26 | 20 | 22 | 15 | 16 |
| Nord Est | 15 | 19 | 16 | 18 | 10 | 10 |
| Centro | 19 | 23 | 17 | 24 | 8 | 12 |
| Sud | 25 | 30 | 26 | 34 | 24 | 28 |
| Sud e Isole | 31 | 39 | 31 | 39 | 34 | **41** (15 tra scuole, 26 tra classi) |
| Italia | 21 | 27 | 21 | 27 | 17 | 20 |

[Fatto]

- **Come si legge.** INVALSI considera «accettabile» un valore sotto il 15%; tra 21% e 25% la disuguaglianza è «rilevante», sopra il 30% «molto alta». In Italia il valore non è mai nella soglia. Nel 2025 i valori nazionali erano più alti che nel 2023 e nel 2024. [Fatto]
- **La differenza tra classi è la parte su cui si può agire.** La differenza tra scuole riflette anche il quartiere. Quella tra classi della stessa scuola dipende in buona parte da come le classi vengono formate, come osserva lo stesso INVALSI. In III media di matematica è il 2-5% nel Centro-Nord e il 26% nel Sud e Isole. [Fatto; Valutazione]
- **Valore aggiunto.** INVALSI calcola un «effetto scuola» al netto del contesto, ma lo restituisce solo alle singole scuole e non lo pubblica. Non è stato possibile usarlo. [Fatto]

## 3. Tempo pieno, mensa, palestra, classi

Fonte: MIM, open data (https://dati.istruzione.it/opendata/), scuole statali, a.s. 2024/25: «Studenti per tempo scuola» (ALUTEMPOSCUOLASTA), «Studenti per anno di corso e classe» (ALUCORSOINDCLASTA), anagrafe scuole. Anagrafe edilizia: «macro ambiti funzionali» ed «età degli edifici» 2018/19 (ultimo anno con questi campi in open data), «unità strutturali» 2024/25. I dati non coprono Valle d'Aosta, Trento e Bolzano. Serie `05b_tempo_pieno_regioni`, `05b_tempo_pieno_province`, `05b_classi_regioni`, `05b_edifici_regioni`.

- **Tempo pieno, alunni della primaria statale (2024/25):** Italia 44,0% (952.600 su 2,17 milioni). Lazio 64,1%, Toscana 60,3%, Lombardia 57,2%; Molise 12,0%, Sicilia 14,1%, Puglia 22,7%, Campania 23,9%, Abruzzo 26,9%, Calabria 28,2%. Nel Mezzogiorno fanno eccezione Basilicata (56,1%) e Sardegna (44,4%). Nel Centro-Nord sono sotto la media Umbria (33,9%), Marche (37,0%) e Veneto (45,5%). [Fatto]
- **Per provincia:** da Milano (97,1%), Monza (93,3%) e Prato (90,3%) a Isernia (2,8%), Palermo (6,8%), Siracusa (12,5%) e Catania (12,9%). Sotto il 20% ci sono anche Rovigo (17,1%), Latina (18,1%) e Bergamo (19,6%). [Fatto]
- **Plessi senza tempo pieno:** 7.169 plessi di primaria su 14.447 (50%) non hanno nemmeno una classe a tempo pieno. Sono l'81% in Molise e il 66% in Sicilia. [Fatto]
- **Le famiglie scelgono ciò che trovano.** Alle iscrizioni in prima primaria per il 2025/26 ha chiesto il tempo pieno il 51,2% delle famiglie: il 70,8% nel Lazio, il 20,7% in Sicilia e il 25,0% in Molise (MIM, *Dati iscrizioni online 2025/26*, https://mim.gov.it/documents/20182/8885683/Allegato+1+-+Dati+iscrizioni+online+2025-2026.pdf; serie `05b_iscrizioni_tempo_scuola_2025_26`). Per il 2026/27 la stampa riporta il 52,9% (Lazio 72,5%, Sicilia 22,2%), ma il file ufficiale non è stato verificato. La domanda bassa del Sud riflette anche l'offerta, la mensa e il lavoro delle madri: non è una preferenza «pura». [Fatto; Valutazione]
- **Tempo pieno e risultati:** tra le 18 regioni la quota di tempo pieno è correlata con il rischio di dispersione implicita in III media (r = −0,47) e con i traguardi in matematica (r = +0,44). Una correlazione tra regioni non prova un effetto: il tempo pieno è più diffuso dove c'è più lavoro femminile e più reddito. [Stima; Valutazione]
- **Mensa e palestra (2018/19, plessi di primaria):** ha una mensa il 37,6% dei plessi, il 48,4% nel Centro-Nord e il 20,4% nel Mezzogiorno. Si va dall'86% della Toscana e dall'84% del Friuli-Venezia Giulia al 12% della Sicilia e al 14% della Campania. La palestra è nel 54,7% dei plessi, nel 25% in Calabria e nel 33% in Campania. Il dato è del 2018/19 e dichiarato dagli enti proprietari: nel Lazio solo il 31% dei plessi risulta con mensa, nonostante il 64% di tempo pieno. Probabilmente molti refettori non sono censiti come «ambito». [Fatto; Valutazione]
- **Edifici vecchi (2018/19):** è costruito prima del 1976 il 61% dei 35.800 edifici con anno noto. In Piemonte l'84%, in Liguria il 77%. Il problema dell'età riguarda soprattutto il Nord. [Fatto]
- **Classi:** gli alunni per classe nella primaria statale sono 19,7 in Emilia-Romagna e 19,3 in Lombardia, 14,9 in Calabria e 14,1 in Molise. Il Sud ha classi più piccole, quindi la dimensione delle classi non spiega i divari. Le pluriclassi riguardano il 4% degli alunni della primaria in Calabria, Molise e Piemonte e meno dell'1% nelle grandi regioni. [Fatto]

## 4. Insegnanti: precari al Nord, specializzazione al Sud

Fonte: MIM, open data, «Docenti supplenti» (DOCSUPXXV) e «Docenti a tempo indeterminato» (DOCTIT), a.s. 2024/25, per provincia. Si contano le supplenze annuali e quelle fino al termine delle attività, non le supplenze brevi. Serie `05b_supplenti_regioni`, `05b_supplenti_province`.

- **Posti comuni:** i supplenti sono il 13,4% dei docenti (97.100 su 726.700): il 15,9% nel Centro-Nord e il 9,4% nel Mezzogiorno. Si va dal 5,9% di Caserta e dal 6,5% di Lecce al 21,9% di Lodi, al 21,3% del Verbano-Cusio-Ossola e al 21,3% di Belluno. [Fatto; Stima per le quote per area]
- **Sostegno:** i supplenti sono 139.700 contro 110.000 docenti di ruolo, cioè il 56% (47% nel Mezzogiorno, 62% nel Centro-Nord). La quota arriva al 77% a Lodi e al 76% ad Alessandria ed è sotto il 25% solo a Caserta, Benevento, Agrigento ed Enna. Il MIM conta 79.083 posti di sostegno «in deroga» su 205.253 (*Focus avvio a.s. 2024/25*, già in `dati/raw/05_mim_focus_avvio_as2024-25.txt`). [Fatto]
- **Specializzazione e ritardi** (ISTAT, *L'inclusione scolastica degli alunni con disabilità, a.s. 2024/25*, https://www.istat.it/wp-content/uploads/2026/05/Statistica-Report_Alunni-con-disabilita_AS-24-25.pdf):
  - il 22% degli insegnanti di sostegno (57.000) non è specializzato: il 32% al Nord, l'11% nel Mezzogiorno;
  - a inizio anno il 22,3% dei docenti di sostegno non era ancora assegnato, al Nord il 25,8%;
  - il 58% degli alunni con disabilità ha cambiato insegnante di sostegno rispetto all'anno prima, il 9,4% durante l'anno. [Fatto]
- **Lettura.** La continuità didattica è un problema del Nord, dove mancano insegnanti e le persone vincitrici di concorso spesso provengono dal Sud e chiedono il trasferimento. Gli apprendimenti sono un problema del Sud. Tra le regioni la quota di supplenti è correlata *positivamente* con il tempo pieno (r = +0,81): dove c'è più offerta si fatica di più a coprire i posti. [Stima; Valutazione]

## 5. Edifici: sicurezza sismica

Fonte: MIM, open data, «Unità strutturali» dell'anagrafe edilizia, a.s. 2024/25 (EDIUNITASTRUTSTA), 39.212 edifici statali. Serie `05b_edifici_regioni`.

- **Edifici progettati con norme antisismiche o adeguati:** 17,3% in Italia. Marche 45%, Molise 41%, Friuli-Venezia Giulia 41% (regioni colpite da terremoti); Lazio 7,9%, Puglia 9,9%, Lombardia 11,3%, Campania 14,2%. Un altro 4% ha un «miglioramento» sismico. [Fatto; Stima per la media]
- **Stato sismico «non definito»:** 32,6% degli edifici; Lazio 64%, Campania 60%, Calabria 54%, Abruzzo 52%. Sono regioni in buona parte ad alta pericolosità sismica. [Fatto]
- **Limite.** Il file non riporta la zona sismica dell'edificio. In Sardegna (1,6% adeguati) il rischio è basso e l'adeguamento non è richiesto. Per un indicatore serio va incrociato con la classificazione sismica dei Comuni (Protezione civile), che qui non è stata scaricata. [Valutazione]

## 6. Quante regioni e province rispettano oggi uno standard candidato

Elaborazione GovernAI, serie `05b_standard_regioni`, sullo schema di `07e_giustizia_sla.py`. Le soglie sono ipotesi di lavoro, non norme. Mezzogiorno: 8 regioni, 38 province.

| Standard (ipotesi) | Rispettano | Di cui nel Mezzogiorno | Alunni coperti |
|---|---|---|---|
| Tempo pieno ≥ 40% degli alunni della primaria, per regione | 10/18 | 2 (Basilicata, Sardegna) | 63% |
| Tempo pieno ≥ 50%, per regione | 7/18 | 1 (Basilicata) | 51% |
| Tempo pieno ≥ 40%, per provincia | 45/104 | 8 su 38 | 47% |
| Tempo pieno ≥ 25%, per provincia | 74/104 | 16 su 38 | 67% |
| Rischio di dispersione implicita in III media ≤ 10% | 9/21 | 0 | – |
| Rischio di dispersione implicita in III media ≤ 15% | 16/21 | 3 (Abruzzo, Molise, Puglia) | – |
| Dispersione implicita all'ultimo anno ≤ 5% | 10/21 | 0 | – |
| III media: sotto i traguardi ≤ 40% in Italiano e in Matematica | 7/21 | 0 | – |
| Ultimo anno: sotto i traguardi ≤ 50% in Matematica | 13/21 | 2 (Abruzzo, Puglia) | – |
| Abbandono precoce ≤ 9% (obiettivo UE 2030) | 14/19 | 4 (Abruzzo, Basilicata, Calabria, Puglia) | – |
| Supplenti su posti comuni ≤ 10%, per provincia | 21/104 | 20 | – |
| Supplenti sul sostegno ≤ 40%, per provincia | 10/104 | 10 | – |
| Mensa in almeno metà dei plessi di primaria (2018/19) | 3/18 | 0 | 15% |

[Stima]

- **Per raggiungere il 40% di tempo pieno in ogni provincia** servirebbero circa 187.000 alunni in più a tempo pieno, di cui 133.000 nel Mezzogiorno, in 59 province. È la somma provincia per provincia della differenza tra il 40% degli alunni e quelli già a tempo pieno. Equivale a circa 10.000 classi da 18-19 alunni. [Stima]
- **Lettura.** Sugli apprendimenti e sui servizi il Mezzogiorno non rispetta quasi nessuna soglia, salvo l'abbandono esplicito. Sulla stabilità degli insegnanti accade il contrario: nessuna provincia del Centro-Nord tiene i supplenti del sostegno sotto il 40%. Servono due politiche diverse, non una. [Valutazione]

## Che cosa i dati non dicono

- **Non ci sono dati per scuola.** INVALSI pubblica regioni, macro-aree e una mappa per provincia (figure 8.2.3 e 8.2.7, immagini non trascritte). Dati per scuola o per classe, valore aggiunto ed «effetto scuola» restano riservati. Non si può quindi contare quante *scuole* rispettano una soglia di risultato, come si è fatto per i tribunali: solo regioni e province. I microdati INVALSI sono disponibili ai ricercatori su richiesta (Servizio statistico), con una procedura che qui non è stata attivata.
- **La varianza tra classi del Sud va letta con cautela.** Una parte storica dell'alta varianza tra classi nel Mezzogiorno era legata a comportamenti opportunistici durante le prove (cheating), che INVALSI corregge e che si sono ridotti con le prove al computer alle medie. Il dato 2025 si riferisce al primo ciclo, con le prove alla primaria ancora su carta. Prima di farne una norma serve un'analisi di INVALSI per regione e per tipo di prova.
- **I dati sugli edifici sono vecchi o incompleti.** Mensa, palestra ed età sono del 2018/19; l'anagrafe 2020-2025 è in open data solo per le unità strutturali. Un terzo dello stato sismico è «non definito» e manca la zona sismica.
- **Tempo pieno non vuol dire qualità.** Il dato MIM conta gli alunni in classi a 40 ore, non che cosa si fa nel pomeriggio. La relazione con i risultati qui è una correlazione tra regioni, non un effetto causale. Le valutazioni italiane disponibili vanno raccolte e verificate prima di promettere effetti.
- **Mancano le scuole paritarie e le province autonome.** Le paritarie sono una quota piccola della primaria ma più alta nell'infanzia. Valle d'Aosta, Trento e Bolzano gestiscono le proprie scuole e non sono nei file MIM.
- **I supplenti contati sono una parte.** Mancano le supplenze brevi e la rotazione dei docenti di ruolo (trasferimenti, assegnazioni provvisorie), che pesa sulla continuità quanto il precariato. Il MIM non pubblica in open data la quota di cattedre che cambiano docente da un anno all'altro.
- **Le prove INVALSI misurano poco del non cognitivo.** Le prove coprono italiano, matematica, inglese e, dal 2026, le competenze digitali. Non misurano benessere, relazioni, partecipazione.

## Azioni candidate

Il programma copre già:
- la dispersione con squadre nel quintile più fragile (05-C1);
- il finanziamento aggiuntivo alle scuole più svantaggiate con un menu di interventi provati (05-C7);
- le scuole aperte il pomeriggio (05-C5), l'AI (05-C6), la cultura (05-C9), le biblioteche (05-C8), il terziario (05-C4), il nido (02-C2);
- il benessere psicologico (06-C9) e l'indennità di sede nelle aree interne (04-P6).

Mancano:
- il **tempo scuola** come livello essenziale;
- la **formazione delle classi**;
- la **stabilità degli insegnanti**, in particolare sul sostegno;
- la **trasparenza sugli edifici**.

**Vincoli.** Le «norme generali sull'istruzione» e i livelli essenziali spettano allo Stato (art. 117, c. 2, lett. n e m). L'istruzione è materia concorrente (c. 3). L'edilizia e la mensa sono di Comuni e Province: se lo Stato fissa un nuovo livello di servizio, deve finanziarlo (art. 119), altrimenti resta sulla carta nei Comuni più poveri. L'organico dipende dalle regole di bilancio: il «dividendo demografico» è già usato come copertura in 05-C1 e 05-C4 (circa 6.700 posti, RIALLOCAZIONE) e non va contato due volte.

| # | Azione | Che cosa cambia | Costo l'anno (ordine di grandezza) | Rapporto con le schede |
|---|---|---|---|---|
| 1 | **Tempo pieno come livello essenziale, a partire dal Sud** | Entro il 2031 ogni provincia offre il tempo pieno ad almeno il 40% degli alunni della primaria, e ogni istituto comprensivo ad almeno una sezione per plesso dove le famiglie lo chiedono. La mensa è gratuita per ISEE bassi. La precedenza va alle scuole del quintile fragile di 05-C7. Riguarda circa 187.000 alunni e 10.000 classi in 59 province, 133.000 alunni nel Mezzogiorno. I posti in più vengono dal calo degli alunni della primaria nel Mezzogiorno: invece di tagliare l'organico, lo si converte in tempo pieno. | Organico: circa 0,6-0,7 posti in più per classe × 10.000 classi × 45.000 € = **0,28-0,33 mld**. Mensa: 187.000 alunni × 170 giorni × 2,5-4 € di quota pubblica = **0,08-0,13 mld**. Mense mancanti, una tantum: **0,3-0,6 mld**, molto incerto [Stima] | Nuova proposta; si integra con 02-C2 (lavoro delle madri) e 05-C5 (pomeriggio). Attenzione a non sovrapporsi alla RIALLOCAZIONE già usata |
| 2 | **Classi eterogenee per regola, con controllo INVALSI** | Criteri nazionali di formazione delle classi prime: eterogenee per livello di partenza e per contesto, niente «sezioni buone». INVALSI restituisce a ogni istituto la sua quota di varianza tra classi e la segnala all'Ufficio scolastico regionale se supera il 15% per due anni. Interviene il nucleo di valutazione esterna. | **2-5 milioni** (restituzione dei dati, ispezioni) [Stima] | Nuova proposta; usa i dati dell'indice di 05-C7 |
| 3 | **Insegnanti stabili dove mancano** | a) Sostegno: i posti in deroga che si ripetono da almeno tre anni (una parte dei 79.000) passano gradualmente all'organico di diritto. I posti di specializzazione (TFA) si distribuiscono per provincia in base alla carenza: più posti al Nord, dove il 32% non è specializzato. La continuità dell'insegnante resta su richiesta della famiglia. b) Posti comuni: nelle province con oltre il 15% di supplenti, un contributo per l'alloggio o un'indennità con permanenza di tre anni. | a) Circa 40.000-50.000 posti stabilizzati in tre anni: due mensilità in più rispetto alla supplenza al 30 giugno, al lordo dell'indennità di disoccupazione risparmiata. **0,2-0,4 mld** lordi, meno al netto. b) 2.000 € × 50.000-60.000 docenti = **0,10-0,12 mld** [Stima] | Nuova proposta; il punto b si coordina con 04-P6 (indennità di sede); risponde al rischio «contratti precari» di 05-C7 |
| 4 | **Ogni scuola in chiaro: sicurezza e servizi** | In due anni l'anagrafe edilizia si completa con un fascicolo per edificio in dati aperti: stato sismico, zona sismica, mensa, palestra, certificati. Gli edifici «non definiti» (circa 12.800) hanno una verifica di vulnerabilità. I fondi per l'edilizia scolastica vanno prima agli edifici non adeguati in zona 1-2 e ai plessi senza mensa dove si attiva il tempo pieno (azione 1). | Verifiche: circa 12.800 × 5.000-10.000 € = **0,06-0,13 mld una tantum**. Gli interventi strutturali valgono miliardi e vanno programmati con i fondi esistenti (FSC, PNRR residuo) [Stima] | Nuova proposta; si collega all'area 04 (LEP e infrastrutture) |
| 5 | **Cruscotto territoriale dell'equità scolastica** | Ogni anno MIM e INVALSI pubblicano per provincia: dispersione implicita, varianza tra classi, tempo pieno, mensa, supplenti, sostegno non specializzato. Il cruscotto orienta il riparto di 05-C1 e 05-C7. Apertura dei microdati INVALSI per scuola, anonimizzati, ai ricercatori. | **1-2 milioni** [Stima] | Modifica di 05-C7 (riparto) e di 05-C1 (indice) |

**Ordine di grandezza complessivo:** 0,7-1,0 miliardi l'anno a regime, più 0,4-0,7 miliardi una tantum. La spesa pubblica per l'istruzione è di 89,2 miliardi nel 2024 (Eurostat COFOG GF09, `05_cofog_istruzione_cultura.csv`): l'aggiunta vale circa l'1%. La voce principale è il tempo pieno (azione 1); le azioni 2 e 5 costano quasi nulla. [Stima]

## Le scelte politiche che i dati non decidono [Valutazione]

1. **Uniformità o libertà di scelta.** Un livello essenziale di tempo pieno vincola Comuni e scuole e cambia l'orario delle famiglie. Lasciare la scelta alle famiglie riproduce l'offerta esistente, che al Sud è scarsa.
2. **Classi miste o classi per livello.** Classi eterogenee riducono le disuguaglianze secondo la letteratura, ma una parte delle famiglie e dei docenti preferisce le sezioni omogenee. Regolarle per legge tocca l'autonomia scolastica.
3. **Stabilità o mobilità dei docenti.** Trattenere i docenti al Nord con vincoli di permanenza o incentivi limita il diritto al trasferimento verso casa, in gran parte verso il Sud. Pagare un'indennità solo in alcune province crea disparità tra colleghi.
4. **Dove spendere il calo degli alunni.** Il «dividendo demografico» può ridurre la spesa, finanziare il tempo pieno al Sud o finanziare 05-C1 e 05-C4. Non si può fare tutto con gli stessi posti.
