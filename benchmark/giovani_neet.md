# Giovani che non studiano e non lavorano: chi sono, dove, perché, e chi li raggiunge

*Nota di ricerca del 30 novembre 2026. Bozza scritta da agenti AI, non rivista da una persona. Calcoli: `dati/script/02b_giovani_neet.py`; dati `dati/serie/02b_*.csv`, registro `_registro_02b.csv`. Legenda: [Fatto] con fonte; [Stima] calcolo GovernAI; [Valutazione] giudizio. Le cifre da PDF sono state trascritte a mano: vanno riscontrate sul documento prima di entrare in una scheda.*

## In breve

Il numero dei NEET è sceso molto in dieci anni: dal 26,2% dei 15-29enni nel 2014 al 13,3% nel 2025. Il divario con l'Unione europea (11,0%) è passato da oltre 10 punti a 2,3. Oggi sono circa 1,2 milioni di giovani tra 15 e 29 anni, e circa 1,9 milioni se si conta fino a 34 anni. [Fatto, Eurostat edat_lfse_20; Stima per i numeri assoluti, su popolazione Eurostat demo_pjangroup al 1/1/2025]

Il problema medio si è ridotto. Restano quattro nodi:

1. **Il divario è tutto dopo i 25 anni.** Tra 15 e 24 anni l'Italia (9,9%) è quasi sulla media UE (9,0%). Tra 25 e 29 anni è al 20,0% contro 14,8%, tra 30 e 34 al 21,9% contro 14,8%. Il blocco è nell'ingresso nel lavoro, non solo nella scuola. [Fatto, Eurostat edat_lfse_20, 2025]
2. **Dove abiti.** I NEET sono il 20,2% nel Mezzogiorno e l'8,7% al Nord. In Sicilia è NEET il 24,7% delle ragazze, nella provincia di Bolzano l'8,2%. Tra i disoccupati giovani, quelli da oltre un anno sono il 14,8% della forza lavoro 15-29 in Sicilia e l'1,8% in Lombardia. [Fatto]
3. **Chi sei: donne, madri, stranieri.** Le donne 15-34 NEET sono il 19,1% (UE 14,2%). Le giovani straniere 15-29 sono NEET nel 34,8% dei casi, e quasi 6 su 10 sono madri che non cercano lavoro per motivi familiari. Un terzo dei NEET (31,7%) non cerca e non è disponibile: in prevalenza donne, oltre la metà madri. [Fatto]
4. **Quanto guadagna la tua famiglia.** Dei NEET che vivono con i genitori, circa la metà ha genitori con al più la licenza media e solo 1 su 10 ha un genitore laureato; quasi 3 su 10 vivono in una famiglia dove nessun genitore lavora. [Fatto, ISTAT, descrizione e non tasso di rischio]

Le politiche raggiungono soprattutto chi è più vicino al lavoro. Garanzia Giovani ha avviato a una misura il 56,5% dei giovani più svantaggiati contro il 66,4% dei meno svantaggiati. A sei mesi dalla fine della misura lavora il 43% dei più svantaggiati contro il 75%, e il 40% al Sud contro il 74% al Nord-Ovest. La strategia nazionale per andare a cercare i NEET (500 milioni nel programma FSE+) non è mai partita ed è stata ridotta a 150 milioni. [Fatto]

## 1. Quanti sono e come sono cambiati [Fatto, salvo dove indicato]

| | 2008 | 2014 | 2019 | 2024 | 2025 | UE 2025 |
|---|---|---|---|---|---|---|
| NEET 15-24 | 16,6 | 22,1 | 18,0 | 12,0 | 9,9 | 9,0 |
| NEET 15-29 | 19,3 | 26,2 | 22,1 | 15,2 | 13,3 | 11,0 |
| NEET 25-29 | 23,8 | 33,8 | 29,6 | 21,5 | 20,0 | 14,8 |
| NEET 15-34 | 20,3 | 27,4 | 23,7 | 17,3 | 15,6 | 12,0 |

Fonte: Eurostat `edat_lfse_20`, https://ec.europa.eu/eurostat/databrowser/view/edat_lfse_20/default/table (file `02b_neet_condizione.csv`). Confronti 2025 per i 15-29enni: Spagna 11,5%, Francia 12,9%, Germania 9,5%.

**Disoccupati o inattivi, 15-29 anni, 2025.** Il 4,7% della classe d'età è disoccupato (UE 4,2%). Il 5,0% è inattivo ma vorrebbe lavorare (UE 2,7%). Il 3,6% è inattivo e non vuole lavorare (UE 4,1%). In numeri sono circa 420.000, 450.000 e 320.000 giovani. Il tratto italiano è quindi la grande area grigia di chi vorrebbe lavorare ma non cerca. [Fatto, Eurostat `edat_lfse_20`, voci UNE, WANT e NWANT, dove WANT comprende i disoccupati; Stima per i numeri]

ISTAT conta la stessa cosa in un altro modo, sulla base dei NEET 2025. Il 35,0% dei NEET è disoccupato, e di questi il 40,3% cerca da almeno un anno (48,5% al Sud, 29,0% al Nord). Il 33,3% fa parte delle forze di lavoro potenziali. Il 31,7% non cerca e non è disponibile. Al Sud è interessato a lavorare il 75,5% dei NEET, al Nord il 58,7%. [Fatto, ISTAT, Rapporto annuale 2026, cap. 2, p. 89, https://www.istat.it/wp-content/uploads/2026/05/Capitolo-2.pdf; ISTAT, Livelli di istruzione e ritorni occupazionali 2025, https://www.istat.it/wp-content/uploads/2026/11/Report_LivelliRitorniOccupazionali_Anno-2025.pdf]

**Persistenza.** Il 52,3% di chi era NEET nel 2024 lo era ancora nel 2025, e tra i 20-24enni il 54,6%. È una misura a un anno, non una durata. [Fatto, ISTAT, Rapporto annuale 2026]

## 2. Dove abiti [Fatto]

- **Per regione e sesso, 15-29 anni, 2025.** Le ragazze NEET sono il 24,7% in Sicilia, il 24,6% in Calabria e il 22,3% in Campania, contro l'8,2% a Bolzano e il 10,5% in Emilia-Romagna. In Sardegna (16,9% contro 14,4%) e in Basilicata (15,7% contro 14,1%) i ragazzi superano le ragazze. Fonte: Eurostat `edat_lfse_22`, file `02b_neet_regioni_sesso.csv`. Il totale per regione è già in `02_neet_15_29_regioni.csv`: si va dall'8,5% della Lombardia al 22,8% della Sicilia.
- **Disoccupazione giovanile di lunga durata, 15-29 anni, 2025.** È il 5,9% in Italia contro il 2,2% nell'UE e il 3,1% in Spagna. Per regione va dal 14,8% della Sicilia e 13,7% di Campania e Puglia all'1,8% della Lombardia. Fonte: Eurostat `yth_empl_120` e `yth_empl_130`. Nel 2014 l'Italia era al 18,6%.
- **Città o campagna.** Al contrario della media UE, in Italia i NEET sono più numerosi nelle città (14,2%) che nelle aree rurali (12,9%). Fonte: Eurostat `edat_lfse_29`. [Valutazione: pesano le grandi città del Sud]
- **Andarsene.** Nel 2024 sono emigrati 25.000 laureati italiani di 25-34 anni e ne sono rientrati poco più di 4.000. Tra il 2019 e il 2024 il saldo dei giovani laureati italiani è di -78.000, compensato da +88.000 laureati stranieri. Tra il 2019 e il 2025 il Mezzogiorno ha perso 150.000 giovani laureati: 122.000 verso il Centro-Nord e 28.000 verso l'estero. Fonte: ISTAT, Migrazioni interne e internazionali 2024-2025, https://www.istat.it/wp-content/uploads/2026/08/Statistica-report_Migrazioni-interne-e-internazionali-della-popolazione-residente_ANNI-2024-2025.pdf. Il picco del 2024 risente anche delle nuove sanzioni per chi non si iscrive all'AIRE.

## 3. Chi sei [Fatto]

- **Sesso ed età.** Tra 25 e 29 anni è NEET il 24,9% delle donne contro il 15,5% degli uomini. Per le donne il problema è l'inattività (18,8% contro 13,0% nell'UE). La disoccupazione è quasi uguale alla media UE (6,0% contro 4,9%). Fonte: Eurostat `edat_lfse_20`.
- **Cittadinanza, 15-29 anni.** Sono NEET il 12,2% degli italiani e il 23,8% degli stranieri, il 25,3% di chi viene da fuori dall'UE. Le donne straniere sono al 34,8% e le extra UE al 38,3% (media UE 27,3%). Tra 15 e 34 anni, per regione, gli stranieri NEET sono il 42,6% in Campania e il 42,3% in Puglia, contro il 18,9% a Trento. Fonte: Eurostat `edat_lfse_23` e `edat_lfse_38`; in alcune regioni mancano i dati.
- **Titolo di studio, 25-34 anni.** È NEET il 41,5% di chi ha al più la licenza media (UE 38,8%), il 19,5% dei diplomati (UE 14,7%) e il 10,7% dei laureati (UE 7,6%). Il divario con l'Europa è più ampio per i diplomati, in particolare per chi ha un diploma generale (liceo): 21,8% contro 17,1%. Fonte: Eurostat `edat_lfse_21`.
- **Madri.** Oltre la metà di chi non cerca e non è disponibile sono madri. Il motivo principale è la cura dei figli o di familiari. Fonte: ISTAT, Rapporto annuale 2026. Gap: nessuna fonte pubblica dà il numero delle madri NEET per regione o il loro accesso al nido.

## 4. Quanto guadagna la tua famiglia

- [Fatto] Dei NEET che vivono con i genitori, circa la metà ha genitori con al più la licenza media e circa 1 su 10 almeno un genitore laureato. In oltre metà dei casi almeno un genitore lavora, ma non in una professione qualificata. Quasi 3 su 10 vivono in famiglie dove nessun genitore lavora. Fonte: ISTAT, Rapporto annuale 2026, cap. 2.
- [Fatto] L'abbandono precoce della scuola (18-24 anni, che non è il tasso NEET) è del 20,7% se i genitori hanno al più la licenza media e dell'1,1% se almeno uno è laureato. Fonte: ISTAT, Livelli di istruzione 2025.
- [Fatto, dato europeo e datato] Nell'UE chi ha genitori con bassa istruzione ha fino a 1,5 volte il rischio di essere NEET rispetto a chi ha genitori diplomati, e fino a 2 volte rispetto a chi li ha laureati. Fonte: Eurofound 2012, https://assets.eurofound.europa.eu/f/279033/9e48d8f2be/ef1254en.pdf.
- Gap: non esiste un tasso NEET ufficiale per istruzione o reddito dei genitori in Italia. ISTAT pubblica la composizione, non il rischio. Le tavole EU-SILC sulla trasmissione tra generazioni (`ilc_igtp*`) riguardano gli adulti di 25-59 anni e non i NEET.

## 5. Dalla scuola al lavoro [Fatto]

- **Lavoro 1-3 anni dopo il titolo, 20-34 anni, 2025.** Lavora il 62,9% dei diplomati (UE 77,2%) e il 78,7% dei laureati (UE 86,9%). Nel 2019 erano il 52,9% e il 65,0%: il miglioramento è forte, ma il divario resta di 8-14 punti. Fonte: Eurostat `edat_lfse_24`.
- **Contratti a termine.** Ha un contratto a termine il 36,6% dei dipendenti di 15-29 anni (UE 33,4%; Spagna 33,7%, era 55,4% nel 2019). Tra 25 e 34 anni la quota è il 21,8% (UE 16,6%). Il 54,4% dei giovani a termine lo è perché non ha trovato un lavoro stabile (UE 19,2%). Fonte: Eurostat `lfsa_etpgan` e `lfsa_etgar`. [Valutazione: il dato europeo è basso perché in Germania e Francia il contratto a termine è spesso apprendistato o formazione]
- **Part-time involontario.** Il 61,4% dei giovani di 15-29 anni in part-time vorrebbe lavorare a tempo pieno, contro il 18,2% nell'UE e il 42,5% in Spagna. Fonte: Eurostat `yth_empl_080`.
- **Laureati (AlmaLaurea, indagine 2025).** A un anno dal titolo lavora l'80,8% dei laureati magistrali, a cinque anni il 94,4%. Lo stipendio netto è di 1.495 euro a un anno e 1.903 a cinque. Ha un contratto a tempo indeterminato il 28,7% a un anno e il 56,2% a cinque. Fonte: https://www.almalaurea.it/document-download/sintesi-rapporto-almalaurea-2026-sugli-esiti-occupazionali-della-laurea.
- **Uscita di casa.** In media si esce dalla casa dei genitori a 30,2 anni, contro 26,3 nell'UE. Fonte: Eurostat `yth_demo_030`, 2025.
- Gap: ISTAT non pubblica più un tempo medio di ingresso nel primo lavoro né la quota di primi lavori a termine. L'ultimo modulo ad hoc utile è del 2016; quello del 2024 dà solo alcuni incroci. Le serie su contratti a termine e apprendisti sono approfondite anche in `02c_*`: questa nota non le duplica.

## 6. Quanto le politiche li raggiungono [Fatto, salvo dove indicato]

| Misura | Che cosa dice il dato | Fonte |
|---|---|---|
| **Garanzia Giovani** (2014-2023) | 1.746.523 registrati e 1.479.508 presi in carico, di cui il 65,2% avviato a una misura (83,0% Nord-Ovest, 54,7% Sud e Isole; 56,5% per il profilo più svantaggiato). Il 58,6% delle misure concluse sono tirocini [Stima]. A 6 mesi lavora il 56,0%: il 43,0% del profilo più svantaggiato contro il 75,2% del meno svantaggiato, il 40,0% al Sud contro il 74,1% del Nord-Ovest | ANPAL, nota al 31/8/2023, copia: https://www.bollettinoadapt.it/wp-content/uploads/2023/10/S1_Nota-quadrimestrale-GG-dati-al-31agosto23.pdf |
| Garanzia Giovani, effetto | Le stime controfattuali ANPAL danno +12,3 punti di occupazione a 18 mesi, ma solo +3,4 punti di lavoro continuativo al netto delle assunzioni incentivate. Gli incentivi andavano a giovani più occupabili della media | `02d_giovani_valutazioni.csv` (altra ricerca dello stesso giorno); ANPAL Focus 105 |
| Garanzia Giovani, chi resta fuori | Solo il 38% dei NEET era noto ai servizi per l'impiego. Il 28% dei NEET era escluso perché non aveva dichiarato la disponibilità immediata | Corte dei conti europea, relazione 5/2017, https://www.eca.europa.eu/lists/ecadocuments/sr17_5/sr_youth_guarantee_en.pdf |
| **GOL** | I 15-29enni sono 1.241.950 presi in carico, il 30,4% del totale, ma solo il 16,0% del percorso 4 (inclusione, per chi è più lontano). Gli esiti per età non sono pubblicati; in generale lavora il 41,8% | INAPP, nota n. 12 al 30/9/2025, https://oa.inapp.gov.it/server/api/core/bitstreams/6e2f24f5-24f8-4303-b840-e6e532ec6f42/content |
| **Supporto formazione e lavoro** | 84.815 percettori a dicembre 2025, di cui 26.344 under 30 (31,1%). Contro circa 870.000 NEET che vorrebbero lavorare, ne raggiunge circa 1 su 33 [Stima] | INPS, Osservatorio ADI-SFL, gennaio 2026 |
| **Assegno di inclusione** | Non si sa quanti giovani tra 18 e 29 anni vivano in famiglie che lo ricevono: INPS non pubblica tavole per età | stessa fonte |
| **Servizio civile** | 51.450 avviati nel 2025 su 64.451 posti e 147.592 domande; nel bando 2026, 2,39 domande per posto. I giovani con minori opportunità sono 10.264, circa il 20%. Il Fondo vale 604 milioni nel 2025, ma solo 378 nel 2024 e 122 nel 2023 | Relazione al Parlamento 2025, https://www.camera.it/temiap/2026/07/06/OCD177-9108.pdf; bando 2026, https://www.politichegiovanili.gov.it/media/r1ub5niv/report-dol-bando-2026.pdf |
| **Piano NEET Working (2022) e PN Giovani, donne e lavoro** | Nessun rapporto sui risultati. I 500 milioni FSE+ per la strategia di contatto dei NEET non sono partiti; nell'agosto 2025 sono scesi a 150 milioni e il resto è andato a incentivi alle assunzioni | Corte dei conti europea, relazione 15/2026, riquadro 10, https://www.eca.europa.eu/ECAPublications/SR-2026-15/SR-2026-15_EN.pdf |

[Valutazione] Le politiche ci sono, ma funzionano come uno sportello. Raggiungono chi si iscrive, cioè i giovani già vicini al lavoro, del Nord e con un titolo. Manca il pezzo che va a cercare gli altri: inattivi che vorrebbero lavorare, madri, stranieri, giovani del Sud. Gli incentivi alle assunzioni pagano in parte assunzioni che ci sarebbero state comunque.

## Che cosa i dati non dicono

- **Il rischio per reddito o istruzione dei genitori.** Non esiste un tasso NEET ufficiale per reddito familiare o istruzione dei genitori. ISTAT dà solo la composizione dei NEET che vivono in famiglia.
- **La durata.** Non c'è una misura di quanti siano NEET da più di uno o due anni. Abbiamo la persistenza a un anno (52,3%) e la disoccupazione di lunga durata. Collegare l'anagrafe degli studenti, le comunicazioni obbligatorie e l'INPS lo permetterebbe.
- **Gli scoraggiati.** La tavola Eurostat sui motivi dell'inattività (`lfsa_igar`) classifica quasi metà dei giovani in «altri motivi» e solo l'1,3% come «pensa che non ci sia lavoro». ISTAT di solito conta molti più scoraggiati: le due definizioni non coincidono e qui non le abbiamo riconciliate.
- **Le madri NEET.** Mancano il numero per regione e la loro distanza da un nido.
- **Garanzia Giovani.** Non c'è un monitoraggio nazionale dopo il 31/8/2023. La quota di contratti stabili della nota 2023 è solo in un grafico, non leggibile dal testo. Il rapporto INAPP n. 58 (giugno 2025) sulla Garanzia rafforzata non si è potuto scaricare.
- **GOL.** Mancano gli esiti per età. Il Ministero dà solo gli intervalli regionali degli under 30 (24,0-35,9%).
- **L'Assegno di inclusione.** Non c'è un dato sui componenti di 18-29 anni.
- **Il costo dei NEET.** L'ultima stima Eurofound è del 2011: 32,6 miliardi, oltre il 2% del PIL. Con i NEET dimezzati non vale più, e non va citata come attuale.
- **Le cifre da PDF.** Sono trascrizioni da riscontrare. In particolare la tabella regionale della Garanzia Giovani era impaginata male nel testo estratto.

## Azioni candidate [Valutazione; costi in ordine di grandezza, Stima]

1. **Andare a cercare i NEET («aggancio attivo»).** Ogni anno si incrociano l'anagrafe degli studenti, le comunicazioni obbligatorie e l'INPS per avere l'elenco dei 18-29enni che non studiano e non lavorano. I Comuni del Sud e i servizi per l'impiego li contattano con operatori di strada e del terzo settore. Obiettivo: 150-200.000 contatti l'anno, priorità agli inattivi che vorrebbero lavorare. Costo: 1.000-1.500 operatori, quindi **0,08-0,15 mld l'anno**. Si finanzia ripristinando i 350 milioni tolti dalla strategia FSE+. *Sovrapposizioni:* 05-C1 (squadre di prossimità, ma per chi è ancora in età scolare) e 02-C9 (nucleo GOL, che però parte da chi si iscrive). È l'anello che manca tra le due.
2. **Garanzia Giovani pagata sui risultati per i più lontani.** Il tempo di 4 mesi parte dall'iscrizione e non dalla profilazione. Gli enti sono pagati di più per l'esito dei profili più svantaggiati e del Sud. I tirocini hanno un tetto e un'indennità minima pagata entro 30 giorni. Gli incentivi alle assunzioni vanno solo ai profili alti, per ridurre le assunzioni che ci sarebbero state comunque. Costo: **0,2-0,4 mld l'anno**, dentro FSE+ e il PN Giovani, donne e lavoro: è una riallocazione, non spesa nuova. *Sovrapposizioni:* 02-C9 (percorso intensivo, valutazione INAPP) da estendere ai 18-29enni con un obiettivo dedicato, e 02-C6 come cornice.
3. **Un percorso per le giovani madri NEET.** Posto al nido garantito per le madri di 18-34 anni che entrano in formazione o in un percorso GOL, più una dote di conciliazione legata al percorso (per esempio 300 euro al mese per 6 mesi). Mediatrici per le madri straniere. Per 30-50.000 madri l'anno il costo è di **0,1-0,2 mld l'anno**, nido escluso. *Sovrapposizioni:* 02-C2 (nido esigibile: qui serve solo la priorità) e 05-C2 (la dote maggiorata può valere anche per la formazione delle madri).
4. **Servizio civile come ponte.** Altri 20.000 posti l'anno, riservati per almeno il 35% ai giovani con minori opportunità e ai NEET da oltre un anno. Alla fine competenze certificate e passaggio automatico a GOL. Costo: circa 7.500-8.000 euro a volontario, quindi **0,15-0,16 mld l'anno**. Serve anche un Fondo stabile: oggi oscilla tra 122 e 604 milioni l'anno. La domanda c'è: 2,4 domande per posto. *Sovrapposizioni:* 05-C5 parla di Servizio civile solo per le scuole aperte. Non c'è una proposta dedicata.
5. **Misurare chi non viene raggiunto.** INPS pubblica i dati dell'Assegno di inclusione e del Supporto formazione e lavoro per età. GOL e Garanzia Giovani pubblicano gli esiti per età, profilo e regione. Ogni anno esce un rapporto sui NEET di lunga durata basato sui dati collegati. Costo **sotto 0,01 mld**. *Sovrapposizioni:* 02-C9 (valutazione INAPP) e l'indicatore NEET già usato in 02-C6 e nelle schede 05.

## Limiti

- Le serie Eurostat sono campionarie. Per molte regioni i dati su stranieri e disoccupazione di lunga durata hanno flag «u» (bassa affidabilità) o mancano.
- I numeri assoluti dei NEET sono stime GovernAI: tasso per popolazione.
- La Garanzia Giovani è letta da una copia della nota ANPAL, perché il sito ANPAL è stato soppresso.
- La parte sulle valutazioni d'effetto delle politiche è in `02d_giovani_valutazioni.csv`; quella su contratti a termine, apprendistato e salari d'ingresso in `02c_*`. Questa nota non le duplica.
