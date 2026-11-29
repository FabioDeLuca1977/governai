# Equità del carcere: custodia cautelare, ingiusta detenzione, chi finisce dentro

*Ricerca del 29 novembre 2026, chiesta da chi guida il progetto (analisi dell'equità della giustizia; sintesi in `benchmark/giustizia_equita.md`). Bozza scritta da un agente AI, non rivista da una persona.*

Nota di ricerca GovernAI, area 07 (Giustizia). 29/11/2026.
Script: `dati/script/07d_giustizia_carcere.py` (da `dati/script`: `python 07d_giustizia_carcere.py`). Serie: `dati/serie/07d_*.csv`, registro `_registro_07d.csv`.
Etichette: **[Fatto]** = numero letto da una fonte ufficiale; **[Stima]** = calcolo GovernAI sui dati; **[Valutazione]** = giudizio.

---

## 1. Custodia cautelare: quanti sono senza condanna definitiva

- **[Fatto]** Al 31/10/2026 i detenuti presenti sono 66.285. Senza condanna definitiva: **16.113 (24,3%)**. Di questi, 10.116 aspettano il primo giudizio (15,3% dei presenti) e 5.997 sono condannati non definitivi (3.607 appellanti, 1.661 ricorrenti in Cassazione, 729 misti). DAP, *Detenuti presenti - aggiornamento al 31 ottobre 2026*, https://www.giustizia.it/giustizia/it/mg_1_14_1.page?contentId=SST1527188 (`07d_posizione_giuridica_dettaglio.csv`).
- **[Fatto]** Tra gli stranieri la quota senza condanna definitiva è il **29,2%**, tra gli italiani il **22,1%**. In attesa di primo giudizio: 18,6% contro 13,7% (stessa fonte; italiani = totale meno stranieri).
- **[Fatto]** La quota di «imputati» è scesa nel tempo: in media 44,7% tra il 1991 e il 2013, 42,4% a fine 2010, 36,6% a fine 2013, 31,1% a fine 2019, **23,2% al 30/6/2026**. DAP, serie semestrale 1991-2026, https://www.giustizia.it/giustizia/it/mg_1_14_1.page?contentId=SST165666 (`07d_posizione_giuridica_semestrale.csv`).
- **[Fatto] Confronto europeo** (Consiglio d'Europa, SPACE I 2025, dati al 31/1/2025 e anno 2024, https://wp.unil.ch/space/files/2026/06/260626_rapport-space-i-2025.pdf; `07d_space_confronto.csv`):
  - senza condanna definitiva: Italia **24,7%**, mediana europea **26,0%**. Su questo indicatore l'Italia è nella media;
  - ma il 38,1% dei non definitivi italiani è già condannato e ha fatto appello, contro una mediana del **12,9%**. Chi aspetta il primo giudizio è il 61,4% dei non definitivi (mediana 79,2%);
  - durata media della custodia senza condanna definitiva: **6,0 mesi** contro una mediana di **4,2**. Durata media della detenzione: **17,0 mesi** contro 7,7;
  - stranieri: 31,7% dei detenuti contro una mediana del 17,0%. Densità: 120,7 detenuti per 100 posti contro 94,5.
- **[Stima]** Nel 2024 i detenuti non definitivi hanno passato in carcere 5,76 milioni di giornate (SPACE I, tab. 33). Al costo medio di 149 € al giorno sono circa **0,86 miliardi l'anno**.
- **[Valutazione]** Il problema italiano non è tanto il numero di custodie cautelari, quanto la loro durata: pesano soprattutto i gradi d'appello lenti. Non a caso il PNRR misura il disposition time penale.

### Misure cautelari ed esiti
- **[Fatto]** Misure cautelari coercitive emesse: 94.168 nel 2024 (82.035 nel 2023). Custodia in carcere: 27.261 (24.746 nel 2023). Arresti domiciliari con braccialetto: 6.182 nel 2024 contro 2.840 nel 2018. Ministero della Giustizia, *Relazione al Parlamento ex L. 47/2015, misure cautelari emesse nel 2024* (gennaio 2025), schema 1, https://www.giustizia.it/cmsresources/cms/documents/misure_cautelari_personali_2024_aggiornamento_gennaio2025.pdf (`07d_misure_cautelari_ingiusta_detenzione.csv`). Gli uffici che hanno risposto sono l'84%; per gli altri i dati sono in parte stimati dal Ministero.
- **[Fatto]** Nel 2024 si sono chiusi nello stesso anno procedimenti con **10.533 custodie in carcere**. Di queste, 863 (**8,2%**) sono finite con una condanna a pena sospesa, anche se l'art. 275, comma 2-bis c.p.p. esclude il carcere quando si prevede la sospensione. Altre 1.016 (**9,6%**) sono finite con assoluzione o altra sentenza non di condanna (schema 9; `07d_esiti_custodia_cautelare.csv`). In tutto il **17,8%** delle custodie in carcere non è seguito da una pena da scontare in carcere.
- **[Stima]** Applicato alle 27.261 custodie in carcere dell'anno, il 17,8% dà un ordine di grandezza di **circa 4.800 persone l'anno**. Il dato va preso con cautela: il campione comprende solo i procedimenti chiusi entro l'anno, cioè i più rapidi.

## 2. Ingiusta detenzione ed errori giudiziari

- **[Fatto]** Domande di riparazione alle Corti d'appello: tra 1.108 e 1.326 l'anno (1.154 nel 2024). Procedimenti definiti nel 2024: 1.293, di cui **589 accolti (45,6%)**, 643 rigettati e 61 inammissibili (Relazione L. 47/2015, schemi 1-3).
- **[Fatto]** Circa 3 accoglimenti su 4 (77,4% nel 2024) riguardano persone risultate estranee ai fatti. Gli altri riguardano misure illegittime (schema 5-bis).
- **[Fatto]** Ordinanze di pagamento arrivate al MEF: 895 nel 2018, 1.000 nel 2019, 750, 565, 539, 619 e **552 nel 2024**. Importi pagati: 33,4 mln nel 2018, 43,5 nel 2019, 37,0 nel 2020, 24,5 nel 2021, 27,4 nel 2022, 27,8 nel 2023, **26,9 mln nel 2024**. La media 2018-2024 è di **31,5 mln l'anno**, circa 48.700 € per ordinanza nel 2024 (schemi 6-7, dati MEF; lo script ricava la somma dei distretti e la controlla con i totali del testo). Reggio Calabria, Catanzaro, Palermo e Roma da soli valgono circa metà degli importi.
- **[Fatto]** Rendiconto dello Stato, MEF cap. 1312 («equa riparazione ... ingiusta detenzione ... errori giudiziari», un solo capitolo per le due voci). Impegni: 47,2 mln nel 2018, 48,8 nel 2019, 25,8 nel 2021, 26,1 nel 2024, **26,6 mln nel 2025**, su uno stanziamento di 50 mln. Le spese di giudizio stanno sul cap. 1254 (0,6 mln nel 2025). OpenBDAP-RGS, Rendiconto per capitolo 2011-2025 (`07d_rendiconto_riparazioni.csv`).
- **[Fatto]** Azioni disciplinari per ingiuste detenzioni (art. 2, lett. gg, d.lgs. 109/2006): **89 tra il 2017 e il 2024**. Gli esiti sono 8 censure, 1 ammonimento, 28 assoluzioni e 44 «non doversi procedere»; 8 sono ancora in corso (schema 9; `07d_disciplinari_ingiusta_detenzione.csv`).
- **[Valutazione]** Il costo per lo Stato è piccolo (circa 0,03 miliardi l'anno). Il costo umano no: ogni anno circa 550-600 persone ottengono la riparazione, e quasi la metà delle domande viene respinta. Spesso il motivo è il dolo o la colpa grave del richiedente, per esempio non aver risposto all'interrogatorio. La Relazione non dà il dettaglio per motivo di rigetto.

## 3. Chi è in carcere

- **[Fatto] Stranieri.** Sono il **31,4%** dei detenuti (30/6/2026, DAP) e il **9,1%** dei residenti (1/1/2025, Eurostat migr_pop1ctz, `07_residenti_per_cittadinanza.csv`). Fanno il **40,7% degli ingressi** dalla libertà nel 2025: 17.113 su 42.005 (DAP SST165653, `07d_ingressi_liberta.csv`). Tra le persone seguite fuori dal carcere dagli UEPE sono solo il **20,9%**: 29.192 su 139.587 al 31/12/2025 (DGMC, https://www.giustizia.it/cmsresources/cms/documents/Adulti_in_area_penale_esterna_31.12.2025Dati_convalidatiG.pdf, `07d_area_penale_esterna.csv`). Fra i 39.782 usciti con la L. 199/2010 (pena fino a 18 mesi scontata a domicilio) sono il 33,9%.
- **[Valutazione]** Gli stranieri sono sovrarappresentati all'ingresso e nella custodia cautelare, ma sottorappresentati nelle misure di comunità. È coerente con l'ipotesi che la mancanza di domicilio, di lavoro regolare e di reti limiti l'accesso alle alternative. Il DAP però non pubblica il motivo del mancato accesso, quindi è un'ipotesi e non un fatto.
- **[Fatto] Istruzione.** A fine 2025 il **76,5%** dei detenuti con titolo rilevato ha al massimo la licenza media e il 2,0% è laureato. Nella popolazione di 25-64 anni la quota con al massimo la licenza media è il **33,0%** (Eurostat edat_lfse_03, 2025). Il titolo non è rilevato per il **51,8%** dei detenuti: 32.886 su 63.499 (DAP SST613897, `07d_titolo_studio.csv`).
- **[Fatto] Pene brevi.** Al 31/12/2025 i condannati definitivi erano 47.857. Avevano un residuo di pena fino a 1 anno 7.790 (16,3%), fino a 2 anni **16.605** (34,7%), fino a 3 anni **24.348** (50,9%) e fino a 4 anni **30.128**, la soglia generale dell'affidamento in prova (DAP SST674047, `07d_pena_residua.csv`). Il numero dei residui brevi cresce: chi ha fino a 2 anni era 13.686 nel 2020.
- **[Fatto] Misure alternative in corso** al 31/12/2025: 48.854 persone (affidamento 33.681, detenzione domiciliare 13.766, semilibertà 1.407), più 26.268 in messa alla prova e 8.340 con pene sostitutive. Tra i detenuti domiciliari, solo 1.687 hanno avuto la misura ex L. 199/2010 (DGMC, tab. 1a e 2).
- **[Stima]** Al netto degli esclusi per legge (reati dell'art. 4-bis, revoche, recidiva), i detenuti con residuo fino a 3-4 anni sono in teoria ammissibili ad alternative: tra **24.000 e 30.000 persone**. Il DAP non pubblica quanti sono gli esclusi.
- **[Fatto] Suicidi e decessi.** Suicidi in carcere: 84 nel 2022 (record, 15,2 ogni 10.000 detenuti), 66 nel 2023, 83 nel 2024 e **74 nel 2025 (11,8 ogni 10.000)**. Decessi per cause naturali: 108 nel 2025 (DAP, *Eventi critici*, SST241783, `07d_suicidi_decessi.csv`). Nella popolazione il tasso standardizzato di suicidio è 5,8 ogni 100.000 abitanti, cioè 0,58 ogni 10.000 (Eurostat hlth_cd_asdr2, 2023). SPACE I 2024: Italia 13,4 suicidi ogni 10.000 detenuti, mediana europea 6,9.
- **[Stima]** In carcere il rischio di suicidio è circa **20 volte** quello della popolazione. Il confronto è grezzo: in carcere ci sono più uomini e più giovani, e il tasso Eurostat è standardizzato per età.

## 4. Recidiva

- **[Fatto, studio datato]** F. Leonardi (Osservatorio misure alternative, DAP), *Rassegna penitenziaria e criminologica*, 2007, n. 2, https://rassegnapenitenziaria.giustizia.it/raspenitenziaria/cmsresources/cms/documents/20072.pdf. Tra le 8.817 persone uscite dall'affidamento in prova nel 1998 e seguite fino a settembre 2005 con il Casellario, il **19%** ha avuto una nuova condanna definitiva. Fra i 5.772 condannati scarcerati nel 1998, il **68,45%** è rientrato in carcere (rilevazione DAP).
- **[Valutazione]** I due gruppi non sono confrontabili 1 a 1: chi va in affidamento è selezionato e la definizione di recidiva cambia. Il divario resta però molto ampio. La letteratura econometrica italiana trova effetti nella stessa direzione per le condizioni di detenzione aperte (Mastrobuoni e Terlizzese, *AEJ: Applied*, 2022) e per l'indulto 2006 (Drago, Galbiati e Vertova, *JPE*, 2009); non li ho verificati in questa sessione. **Non esiste una statistica ufficiale e periodica sulla recidiva**, come già nota 07-C2.

## 5. Costo: carcere e comunità

- **[Fatto]** Gli impegni del programma «Amministrazione penitenziaria» sono 3.572 mln nel 2025. Divisi per la presenza media di 62.841 detenuti fanno **155,7 € al giorno**. Il valore era 136 € nel 2018 e 166 € nel 2022 (OpenBDAP e DAP; `07d_costo_carcere_comunita.csv`). SPACE I 2024: 149,15 € (mediana europea 119 €). La scheda 07-C2 usa 178 € (COFOG): l'ordine di grandezza è lo stesso.
- **[Stima]** Quota variabile: le azioni «accoglienza, trattamento e reinserimento» (330,9 mln) e «servizi tecnici e logistici della custodia» (310,9 mln) valgono circa **28 € al giorno** per detenuto. Il personale di polizia penitenziaria (2.320 mln) è quasi fisso nel breve periodo.
- **[Stima]** Comunità: l'intero programma «Giustizia minorile e di comunità» (398 mln nel 2025) diviso per le 139.587 persone in carico agli UEPE dà al massimo **circa 8 € al giorno** per persona. È un tetto, perché il programma comprende anche gli istituti per minori.
- **[Stima]** Ogni **1.000 detenuti** in meno valgono circa **57 mln l'anno** a costo pieno (156 € × 365), ma solo circa **10 mln** nel breve periodo a costo variabile, a cui vanno tolti circa 3 mln di costo UEPE. Il risparmio pieno arriva solo se si evitano nuovi posti o si riduce l'organico in modo programmato.

## 6. Cosa i dati NON dicono

- Quanti detenuti con residuo breve **sono esclusi per legge** (4-bis, recidiva) e quanti **non hanno chiesto** o si sono visti **negare** una misura per mancanza di domicilio, di lavoro o di difesa. Non esiste una tabella DAP per motivo.
- La pena residua per nazionalità: il DAP la pubblica solo in totale.
- Quanti detenuti sono senza fissa dimora, e se hanno un difensore di fiducia o d'ufficio. Le pubblicazioni sul patrocinio a spese dello Stato non le ho elaborate.
- Gli esiti di **tutte** le custodie cautelari: la Relazione segue solo i procedimenti chiusi nello stesso anno.
- Il motivo dei rigetti delle domande di riparazione. Per gli errori giudiziari in senso stretto (revisione, art. 643 c.p.p.) non c'è un conteggio separato: il capitolo 1312 li unisce all'ingiusta detenzione.
- La Relazione L. 47/2015 sul 2025, che sul sito non c'è ancora (ultima: gennaio 2025, dati 2024).
- Il Garante nazionale tiene un conteggio dei suicidi che può differire da quello DAP: qui uso solo il DAP.
- Le serie «costo medio giornaliero» del DAP si fermano al 2013: il costo dopo il 2013 è calcolato da GovernAI.
- Una misura recente e ufficiale della recidiva.

## 7. Azioni candidate per un sistema più equo

**A. Domicilio sociale per chi ha diritto a un'alternativa ma non ha una casa**
Una rete di posti abitativi accreditati (housing sociale, comunità, beni confiscati) per detenuti con residuo fino a 18-24 mesi, ammissibili alla L. 199/2010 o alla detenzione domiciliare ma senza domicilio idoneo. Priorità a stranieri regolarizzabili e persone senza fissa dimora.
- **[Stima]** 3.000 posti a circa 50-60 € al giorno costano **55-65 mln l'anno**. Il risparmio sul carcere è di circa 170 mln a costo pieno e circa 30 mln a costo variabile: si va da un risparmio netto di circa 0,1 miliardi a un costo netto di circa 0,03 miliardi, a seconda che i posti liberati evitino nuova edilizia carceraria (181 mln impegnati nel 2025).
- **Rapporto con 07-C2:** 07-C2 prevede già 2.000 posti in «case di reinserimento» per il fine pena (18 mesi) e la valutazione d'ufficio sotto i 2 anni. Le manca il criterio di **equità**: posti riservati a chi non ha domicilio, e un indicatore pubblico su quanti ammissibili restano in carcere per mancanza di casa, divisi per cittadinanza. Si può proporre come emendamento a 07-C2, più che come proposta nuova.

**B. Tempi massimi e priorità per i giudizi d'appello dei detenuti**
Corsia prioritaria e termine di fase più breve per gli appelli di imputati detenuti. Verifica obbligatoria della misura dopo la sentenza di primo grado se la pena inflitta rientra nella sospensione o nelle pene sostitutive.
- **[Stima]** Gli appellanti e i ricorrenti detenuti sono circa 5.300. Ridurre di un quarto il tempo in custodia d'appello vale circa 1.300 detenuti in meno: **circa 75 mln l'anno** a costo pieno, 13 mln a costo variabile. Il costo organizzativo (UPP dedicati in Corte d'appello) è nell'ordine di 10-20 mln.
- **Rapporto con 07-C1/07-C2:** non coperto. 07-C1 parla di disposition time civile e penale in generale, non della custodia.

**C. Applicare davvero il divieto di carcere quando si prevede la sospensione della pena, e usare di più il braccialetto**
Motivazione rafforzata e controllo a 30 giorni quando la pena prevedibile è sospendibile. Braccialetti disponibili subito (già in crescita: 6.182 nel 2024). Monitoraggio pubblico, tribunale per tribunale, della quota di custodie seguite da pena sospesa o da assoluzione, per cittadinanza.
- **[Stima]** Le custodie seguite da pena sospesa sono circa l'8% (oltre 2.000 l'anno su 27.000). Spostarne metà sui domiciliari con braccialetto, per circa 3 mesi medi di custodia, vale circa 250 detenuti medi in meno: **circa 14 mln a costo pieno**. Il costo dei dispositivi è nell'ordine di pochi milioni. Il guadagno principale è di equità e di rischio di ingiusta detenzione, non di bilancio.
- **Rapporto con 07-C2:** 07-C2 prevede i braccialetti entro 48 ore, ma per l'esecuzione della pena, non per le misure cautelari.

**D. Trasparenza sull'ingiusta detenzione e sulla custodia degli stranieri**
Aggiungere alla Relazione L. 47/2015: esito di tutte le custodie (coorte, non solo i procedimenti chiusi nell'anno), motivi di rigetto delle riparazioni, ripartizione per cittadinanza, tempi medi di pagamento. Pubblicare insieme la statistica sulla recidiva già prevista da 07-C2.
- **[Stima]** Costo trascurabile, nell'ordine di 1-2 mln (DG Statistica, interoperabilità SICP-SIAP).
- **Rapporto con 07-C2:** 07-C2 copre la recidiva (art. 5), ma non la custodia cautelare né la riparazione.

**[Valutazione]** Restano scelte politiche, da non decidere con i dati: quanto restringere la custodia cautelare per reati di media gravità, e se trattare in modo diverso chi è irregolare sul territorio. I dati dicono solo che oggi gli stranieri sono più spesso in custodia senza condanna definitiva e meno presenti nelle misure di comunità; non dicono quanto pesino reati, recidiva o mancanza di domicilio.
