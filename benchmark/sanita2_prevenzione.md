# Sanità più equa, secondo giro: dove abiti conta anche per la prevenzione

*Nota di ricerca GovernAI, area 06 Salute, 5 dicembre 2026. Bozza scritta da un agente AI, non rivista da una persona. Calcoli: `dati/script/06f_sanita_prevenzione.py` (da `dati/script`: `PYTHONIOENCODING=utf-8 python 06f_sanita_prevenzione.py`). Dati: `dati/serie/06f_*.csv` (13 file), registro `_registro_06f.csv`. PDF in `dati/raw/06f_*`.*
*Etichette: **[Fatto]** = numero letto da una fonte ufficiale; **[Stima]** = calcolo GovernAI; **[Valutazione]** = giudizio.*

## Fonti lette

- **Già nel programma, per non ripetere:** `benchmark/sanita_equita.md`, `sanita_territori.md` (punteggi LEA e screening NSG 2024 per regione), `sanita_gruppi.md` (screening per reddito EHIS 2019, speranza di vita per titolo di studio), `sanita_accesso.md`; schede 06-C1…06-C12 in `programma/schede/06_salute.md`; 03-P11 (obesità infantile e cibo) in `programma/schede/03_ambiente.md`. Qui **non** si rifanno: punteggi NSG, mammografia per quinto di reddito, speranza di vita per istruzione a 30 anni, obesità dei bambini, carta alimentare.
- **Nuove in questo giro:**
  - Rapporto Osservasalute 2025 (Università Cattolica), capitoli «Prevenzione» e «Fattori di rischio»: screening **dentro e fuori** dai programmi per regione 2019-2023 (PASSI-ISS), antinfluenzale over 65 per regione 2014-2024, vaccini a 24 mesi 2023, stili di vita per regione (ISTAT 2023).
  - Osservatorio nazionale screening (ONS), monitoraggio 2025, attraverso la sintesi di Quotidiano Sanità (il rapporto ONS non è scaricabile in automatico).
  - ISTAT: mortalità per titolo di studio e regione 2019-2022 (dati aperti), BES dei territori 2026 per provincia (dati aperti), fumo per regione 2019-2025 (dati aperti), *Fattori di rischio per la salute, anno 2025*.
  - Ministero della salute: coperture HPV al 31/12/2024; coperture 2024 e antinfluenzale 2024/25 (solo estremi, via Quotidiano Sanità: il sito del Ministero blocca i download).
  - ISS PASSI, colon-retto 2023-2024.
  - Eurostat: `hlth_ps_scre` (screening UE), `hlth_ps_immu` (influenza 65+), `hlth_sha11_hc` (spesa per prevenzione), `hlth_ehis_sk1e`, `bm1e`, `pe9e` (stili di vita per istruzione, EHIS 2019), `demo_r_mlifexp` (speranza di vita per regione UE), `demo_r_pjangroup` (popolazione bersaglio).
  - RGS, intervento agli Stati generali della prevenzione (via Quotidiano Sanità, 18/6/2025).

## In breve

1. **Al Sud lo screening pubblico non arriva, e chi può paga da sé.** In Calabria nel 2023 solo l'11% delle donne di 50-69 anni ha fatto la mammografia nel programma pubblico; il 37% l'ha fatta fuori, di solito pagando o con una ricetta. Tre mammografie su quattro, in Calabria, sono fuori dal programma; in Emilia-Romagna una su otto. Tra le regioni, più il programma è debole, più si va da soli (correlazione −0,71). [Fatto PASSI; Stima per le quote e la correlazione]
2. **Metà delle donne del Sud è scoperta.** Senza nessuna mammografia nei tempi giusti resta il 52-53% delle donne in Calabria e Basilicata, il 41% in Sicilia, contro il 10-14% in Friuli-Venezia Giulia, Veneto, Emilia-Romagna e Umbria. Per il colon-retto è scoperto l'86% in Calabria e il 77% in Puglia, contro il 26% in Veneto. [Stima su dati PASSI 2023]
3. **Il colon-retto è il buco più grande.** Nel 2025 ha risposto all'invito il 35,8% delle persone: 47,2% al Nord, 22,1% al Sud, 6,4% in Calabria. Chi non riceve né lettera né consiglio del medico fa il test solo nel 5% dei casi. [Fatto, ONS e PASSI]
4. **Vaccini: gli anziani del Sud e delle isole si proteggono meno, e il calo è recente.** Nel 2024/25 si è vaccinato contro l'influenza il 52,5% degli over 65, contro l'obiettivo del 75%: 64% in Umbria, 38% in Sardegna, 33% a Bolzano. Dal 2019/20 al 2023/24 la Campania è scesa di 17 punti (dal 62% al 45%). Irlanda e Danimarca sono al 75%. Il vaccino HPV completo arriva al 51% delle ragazze di 12 anni e al 45% dei ragazzi; nessuna regione arriva al 95%. Il morbillo a 24 mesi va dall'88% della Sicilia al 98% del Molise; nel 2024 ci sono stati 1.055 casi, l'85% in persone non vaccinate. [Fatto]
5. **Chi ha studiato meno muore di più, ovunque.** Tra i 30 e i 69 anni il tasso di mortalità di chi ha al massimo la licenza media è 1,83 volte quello dei laureati (2022); era 1,61 nel 2019. Per i tumori il rapporto sale da 1,41 a 1,53. Un uomo poco istruito in Campania ha un tasso di 54,8 per 10.000, un laureato del Nord-est 20,2. [Fatto ISTAT; Stima per i rapporti]
6. **Gli stili di vita seguono la stessa mappa.** Non fa né sport né attività fisica il 53% in Campania e Sicilia e il 13% a Bolzano. Tra chi ha al massimo la licenza media è sedentario il 49,8%, tra i laureati il 15,0%. L'eccesso di peso è al 56,4% contro il 35,9%. Il fumo invece è simile tra le regioni (17-23%), ma colpisce di più chi ha studiato meno (27,8% contro 16,9% tra 25 e 64 anni). L'alcol a rischio è più diffuso al Nord. [Fatto ISTAT]
7. **Dove abiti vale tre anni e mezzo di vita.** Nel 2025 a Napoli e Caserta si vive in media 81,9 anni, a Rimini 85,3, a Firenze, Prato, Treviso, Trento e Ancona 85 o più. La mortalità evitabile prima dei 75 anni è 21,7 ogni 10.000 a Napoli e 11,8 a Rimini. Dal 2019 al 2023 il Nord l'ha ridotta (da 15,4 a 14,7), il Mezzogiorno no (da 18,2 a 18,1). [Fatto ISTAT BES dei territori]
8. **Spendiamo per la prevenzione quanto la media UE per abitante, ma lo spendiamo male.** La prevenzione vale il 4,5% della spesa sanitaria corrente (UE 3,3%), ma per abitante sono 141 euro, come la media UE (135), meno della metà dei Paesi Bassi (304). Lo Stato programma per la prevenzione collettiva circa 6 miliardi, il 5% del fabbisogno, e 12 Regioni non spendono tutta la quota. [Fatto Eurostat e RGS]

**Il messaggio.** In media l'Italia va bene: mortalità prevenibile 98 ogni 100.000 contro 151 nell'UE (2023). Il problema è il divario. Nel Sud il servizio pubblico non invita, non richiama e non vaccina abbastanza; chi ha soldi e istruzione compensa da sé, chi non li ha resta scoperto. Chiudere il divario degli screening costa poco: circa 120 milioni l'anno di test in più. [Valutazione; Stima]

## Approfondimenti

### 1. Screening: il programma pubblico e il «fai da te»

Fonte: PASSI (ISS) in Osservasalute 2025, cap. Prevenzione, tabelle 1-2 dei tre screening; serie `06f_screening_passi_regioni`. PASSI chiede alle persone se hanno fatto il test nei tempi raccomandati e se l'hanno fatto nel programma della ASL o «su iniziativa spontanea». La Lombardia non partecipa a PASSI.

**Mammografia, donne 50-69 anni, 2023 (%)**

| Regione | Nel programma | Fuori programma | Senza test [Stima] | Quota fuori sul totale [Stima] |
|---|---|---|---|---|
| Friuli-Venezia Giulia | 69,5 | 20,4 | 10,1 | 23 |
| Emilia-Romagna | 76,0 | 10,5 | 13,5 | 12 |
| Italia (senza Lombardia) | 52,9 | 20,9 | 26,2 | 28 |
| Campania | 28,6 | 36,2 | 35,2 | 56 |
| Sicilia | 45,9 | 13,3 | 40,8 | 22 |
| Abruzzo | 32,5 | 23,8 | 43,7 | 42 |
| Calabria | 11,4 | 36,6 | 52,0 | 76 |
| Basilicata | 34,0 | 12,8 | 53,2 | 27 |

- [Fatto] Per macroarea (2022-2023): nel programma il 67% al Nord, il 56% al Centro, il 37% al Sud e nelle Isole; in tutto l'83% al Nord e il 60% al Sud.
- [Fatto] Il «fai da te» cresce dove il programma cala. Dal 2019 al 2023 la mammografia nel programma è scesa dal 34% all'11% in Calabria e dal 75% al 34% in Basilicata. In Calabria quella fuori programma è salita dal 23% al 37%.
- [Stima] Tra le 20 regioni con dati, la correlazione tra test nel programma e test fuori è −0,71. Chi non trova il servizio pubblico paga, se può. Chi non può resta senza test: in Calabria e Basilicata più di una donna su due.
- [Fatto] **Cervice, donne 25-64, 2023:** nel programma il 45,9% in Italia, il 14,5% in Calabria, il 20,5% in Campania. Fuori programma il 31,2% in Italia, il 49% in Lazio e Campania. Senza test il 46% in Basilicata e il 43% in Calabria [Stima].
- [Fatto] **Colon-retto, 50-69, 2023:** nel programma il 38,7% in Italia, il 2,3% in Calabria, il 16,2% in Campania, il 18,1% in Puglia, il 68,0% in Veneto. Qui il «fai da te» compensa poco (7,9% in Italia): senza test resta l'86% in Calabria, il 77% in Puglia, il 72% in Campania e Sicilia [Stima].
- [Fatto] **ONS 2025 (inviti e adesioni):** 17,7 milioni di inviti e 7,5 milioni di persone esaminate. Mammografia: gli inviti coprono il 96% delle donne, ma solo l'85,6% al Sud e il 33,1% in Calabria; risponde il 58,4% (Nord 66%, Sud 47,9%, Calabria 39,4%, Trento 78,7%). Cervice: risponde il 43,5% (Calabria 16,7%, Friuli-Venezia Giulia 72%). Colon-retto: 35,8% (Calabria 6,4%, Veneto 65,3%). In Campania lo screening del colon-retto tra 70 e 74 anni è di fatto interrotto.
- [Fatto] **Il richiamo funziona.** Il 67% delle persone di 50-69 anni ha ricevuto almeno un invito o consiglio a fare il test del colon-retto. Tra chi non ne ha ricevuto nessuno lo fa solo il 5%; l'adesione cresce con il numero di contatti (PASSI 2023-2024). Osservasalute indica come più efficaci la lettera della ASL insieme al consiglio del medico.
- **Il confronto UE** [Fatto, Eurostat hlth_ps_scre, dati dei programmi, 2019]: mammografia nel programma 60,7% in Italia, 76% nei Paesi Bassi, 82% in Finlandia, 84% in Danimarca (2020). Cervice nel programma 38,5% in Italia, 80% in Svezia, 79% in Irlanda. La serie si ferma al 2020.

### 2. Vaccinazioni

Fonti: Osservasalute 2025 (Ministero della salute), serie `06f_antinfluenzale_65_regioni`, `06f_vaccini_24mesi_regioni`; Eurostat `06f_antinfluenzale_65_ue`; cifre 2024 in `06f_cifre_trascritte`.

- [Fatto] **Influenza, over 65.** Italia 53,3% nel 2023/24 e 52,5% nel 2024/25; 49,8% nel 2025/26 secondo una prima stima di stampa. Dopo il picco del 2020/21 (65,3%) la copertura è tornata sotto i livelli del 2019/20 (54,6%). Le regioni più basse nel 2023/24: Sardegna 35,7%, Bolzano 39,9%, Valle d'Aosta 44,3%, Campania 45,0%. Le cadute più forti tra 2019/20 e 2023/24: Campania −17,1 punti, Sardegna −10,5, Calabria −6,9, Abruzzo −6,8. Nel 2024/25: Umbria 64,1%, Calabria 44,3%, Sardegna 37,6%, Bolzano 33,4%.
- [Fatto] **Confronto UE (Eurostat, ultimo anno):** Danimarca 75,6% (2024), Irlanda 74,7% (2025), Portogallo 67,5% (2024), Spagna 59,7% (2025), Italia 52,5% (2025), media UE 45,5% (2024), Germania 34,5% (2025). L'Italia sta sopra la media UE ma lontana dai Paesi che usano chiamata attiva e farmacie.
- [Fatto] **HPV, al 31/12/2024.** Ciclo completo: ragazze di 12 anni (nate nel 2012) 51,2%, di 13 anni 64,1%, di 15 anni 70,6%; ragazzi di 12 anni 44,7%, di 13 anni 55,8%. Nessuna regione raggiunge il 95% in nessuna età. Il dato regionale c'è nella pubblicazione del Ministero, ma il sito blocca il download (vedi «Dati mancanti»).
- [Fatto] **Bambini, 24 mesi.** Nel 2023 il morbillo (prima dose) è al 94,6% in Italia, all'83,8% a Bolzano, al 90% circa in Sicilia e Puglia. Nel 2024: Italia 94,8%, Sicilia 88,0% (minimo), Molise 98,1%; la polio in Sicilia è all'85,1%. La seconda dose del morbillo è all'84,8% (2023): nessuna regione arriva al 95%, 14 stanno sotto il 90%.
- [Fatto] **Morbillo 2024:** 1.055 casi (16,5 per milione), il 70% in Lombardia, Emilia-Romagna, Lazio, Campania e Sicilia. L'85,2% non era vaccinato e più di metà aveva 30 anni o più.

### 3. Mortalità, speranza di vita e titolo di studio

Fonti: ISTAT, flusso 39_1 (mortalità per titolo di studio), serie `06f_mortalita_istruzione_regioni`; ISTAT BES dei territori 2026, serie `06f_bes_province`; Eurostat `06f_speranza_vita_nuts2_ue`.

- [Fatto] **Mortalità 30-69 anni per 10.000, Italia, 2022.** Fino alla licenza media 34,8; diploma 25,5; laurea 19,0. Tumori: 14,6 contro 9,6. Sistema circolatorio: 6,3 contro 3,3.
- [Stima] Il rapporto tra poco istruiti e laureati sale da 1,61 nel 2019 a 1,83 nel 2022 (tutte le cause), da 1,41 a 1,53 per i tumori, da 1,74 a 1,91 per il cuore e i vasi. Il Covid spiega una parte del salto del 2020-2021, ma nel 2022 il divario non torna indietro. [Valutazione: da verificare con gli anni successivi]
- [Fatto] **Uomini, 2022:** il tasso dei poco istruiti è 54,8 in Campania, 53,6 in Basilicata, 51,8 in Molise; quello dei laureati 15,4 a Trento e 15,7 in Valle d'Aosta. In Basilicata un uomo poco istruito ha un tasso 3,2 volte quello di un laureato (piccoli numeri: stima instabile). Il divario per istruzione è grande anche al Nord (Friuli-Venezia Giulia 2,16, Piemonte 2,01).
- [Fatto] **Province, 2025:** speranza di vita da 81,9 anni (Napoli, Caserta) a 85,3 (Rimini). Sotto 82,5 anche Isernia, Messina, Siracusa, Vercelli, Caltanissetta. **Mortalità evitabile 0-74 anni, 2023:** Napoli 21,7, Caserta 21,4, Crotone 21,1, Cosenza 19,8; Rimini 11,8, Prato 12,1, Padova 12,4.
- [Fatto] Tra 2019 e 2023 la mortalità evitabile scende al Nord (15,4 → 14,7) e al Centro (16,1 → 15,4); resta ferma nel Mezzogiorno (18,2 → 18,1) e sale in Campania (20,2 → 20,6), Molise e Abruzzo. Il divario si allarga.
- [Fatto] **In Europa:** su 267 regioni le due Province di Trento e Bolzano (85,0 anni nel 2024) sono tra le prime cinque; la Campania (82,0) è sulla mediana europea (81,9). L'Italia nel complesso ha una mortalità prevenibile di 98 ogni 100.000 contro 151 nell'UE, e trattabile di 62 contro 87 (2023, `06b_mortalita_evitabile_it_ue`). Eurostat non distingue la mortalità prevenibile da quella trattabile per regione italiana.

### 4. Stili di vita per territorio e istruzione

Fonti: ISTAT *Fattori di rischio 2025*; Osservasalute 2025 su ISTAT 2023 (`06f_stili_vita_regioni`, con il fumo 2019-2025 scaricato da ISTAT); Eurostat EHIS 2019 (`06f_stili_vita_istruzione_ue`). Per i bambini vedi 03-P11, qui non ripetuto.

- [Fatto] **Sedentari (3 anni e più, 2025):** Nord 20,3%, Centro 26,0%, Mezzogiorno 41,2%; Calabria 46%, Sicilia 45,7%, Campania 44,8%. Nel 2023 la quota di chi non fa né sport né attività fisica era 53,1% in Campania, 54,2% in Basilicata, 12,8% a Bolzano.
- [Fatto] **Eccesso di peso, adulti, 2025:** 46,4% in Italia, 49,3% nel Mezzogiorno, 51,5% in Campania. Obesi: 11,6% in Italia (erano 9,8% nel 2015); 15,0% in Puglia e 14,9% in Molise nel 2023.
- [Fatto] **Per titolo di studio (2025):** sedentari 49,8% con al massimo la licenza media e 15,0% con la laurea (tra i 25-44enni 44,8% contro 12,6%); eccesso di peso 56,4% contro 35,9%; fumatori tra 25 e 64 anni 27,8% contro 16,9%.
- [Fatto] **Fumo per regione (14 anni e più, 2025):** dal 14,3% di Trento al 22,7% di Umbria e Sicilia; Italia 19,2%. Le differenze tra regioni sono piccole; quelle per istruzione grandi.
- [Fatto] **Alcol a rischio (2025):** più al Nord (Nord-est 17,9%) che nelle Isole (12,1%). Il consumo abituale eccessivo è più frequente tra i poco istruiti (6,2% contro 3,7%), le ubriacature tra i laureati.
- [Fatto] **Confronto UE (EHIS 2019, 15-64 anni):** l'Italia ha meno obesi (10,0% contro 14,8%) e meno fumatori quotidiani (20,1% contro 22,5%), ma è ultima tra i Paesi confrontati per attività fisica: fa l'attività aerobica raccomandata il 22,9% (UE 34,0%, Paesi Bassi 63,4%). Tra chi ha al massimo la licenza media solo il 17,2% (UE 23,7%).

### 5. Quanto si spende per la prevenzione

- [Fatto] **Conti sanitari (SHA, Eurostat).** La spesa per prevenzione (HC.6) è stata di 8,56 miliardi nel 2025, il 4,5% della spesa sanitaria corrente; nell'UE il 3,3% (2024). Per abitante sono 141 euro in Italia, 135 nell'UE, 243 in Germania e 304 nei Paesi Bassi (2024). La quota italiana è «alta» anche perché la spesa sanitaria totale è bassa.
- [Fatto] **LEA.** La macroarea «prevenzione collettiva e sanità pubblica» deve ricevere il 5% del fabbisogno: circa 6 miliardi programmati. Secondo la RGS 12 Regioni non spendono tutta la quota: Piemonte, Trento, Veneto, Friuli-Venezia Giulia, Liguria, Toscana, Marche, Lazio, Abruzzo, Puglia, Basilicata e Calabria (intervento agli Stati generali della prevenzione, giugno 2025). Non è pubblicata una serie regionale della quota effettiva.
- [Valutazione] Il problema non è soprattutto quanto si stanzia, ma che cosa si compra: la quota del 5% comprende anche veterinaria, sicurezza alimentare e luoghi di lavoro, e non è legata ai risultati (inviti, adesioni, coperture). 06-C6 già vincola il 5% e crea un fondo di 0,3 miliardi ripartito sul divario.

## Cosa funziona altrove

- **Lettera con appuntamento già fissato e richiamo** [Fatto per l'Italia, PASSI; Valutazione per l'estero]. Nei programmi del Nord-Europa con le adesioni più alte (Paesi Bassi, Finlandia, Danimarca: mammografia nel programma 76-84%) l'invito arriva con data e luogo e c'è un sollecito. In Italia chi riceve lettera e consiglio del medico fa il test molto più spesso di chi non riceve nulla (5%).
- **Test del colon-retto spedito a casa o ritirato in farmacia.** In Inghilterra il kit arriva per posta a tutti tra 50 e 74 anni; in Veneto, Emilia-Romagna e Lombardia si ritira in farmacia. Sono le regioni italiane con l'adesione più alta (Veneto 65,3%). [Valutazione sul nesso]
- **Autoprelievo HPV per chi non risponde.** Una meta-analisi (Arbyn e altri, *BMJ* 2018) trova che offrire il kit per l'autoprelievo aumenta la partecipazione rispetto a un nuovo invito. A Bologna (2021-2022) il 37% delle donne che hanno fatto l'autoprelievo non aveva mai partecipato allo screening. L'Australia lo offre a tutte dal 2022. [Fatto]
- **Vaccino in farmacia e chiamata attiva degli anziani.** Danimarca e Irlanda arrivano al 75% di over 65 vaccinati; l'Umbria, con chiamata attiva e medici di base coinvolti, al 64-66%. In Italia la farmacia può vaccinare dal 2021, ma in modo diverso da Regione a Regione. [Fatto Eurostat; Valutazione sul nesso]
- **HPV a scuola.** Nei Paesi con le coperture più alte (Regno Unito, Australia, Paesi nordici) il vaccino si fa a scuola con il consenso dei genitori, non su prenotazione dell'ambulatorio. In Italia si fa quasi sempre negli ambulatori ASL. [Valutazione]
- **Visita di prevenzione alle età chiave (Francia).** Dal 2024 «Mon bilan prévention» offre gratis un colloquio di prevenzione a 18-25, 45-50, 60-65 e 70-75 anni, da medico, infermiere, ostetrica o farmacista, pagato 30 euro. In circa due anni sono stati fatti circa 690.000 colloqui; sei farmacisti su dieci li offrono, tre medici di base su dieci (stampa di settore). [Fatto, da verificare sul dato ufficiale]
- **Raccomandazioni UE.** La raccomandazione del Consiglio sugli screening (2022) chiede mammografia 45-74 anni, HPV 30-65, colon-retto 50-74 e valuta polmone, prostata e stomaco. Quella sui tumori prevenibili con vaccino (2024) chiede il 90% delle ragazze vaccinate contro l'HPV e più ragazzi. Per l'influenza l'obiettivo UE è il 75% degli anziani (2009). [Fatto]

## Azioni candidate

Le cifre sono a regime, in miliardi di euro l'anno. Totale se si fanno tutte: circa 0,45-0,65 mld, in buona parte dentro il fondo di 0,3 mld già previsto da 06-C6 e la chiamata attiva di 06-C11. **Non vanno sommate** a quei costi senza togliere le sovrapposizioni.

| # | Azione | Costo | Chi paga | Copertura | Strumento | UE e Costituzione | Sovrapposizioni |
|---|---|---|---|---|---|---|---|
| 1 | **Screening che arriva a casa.** Nelle Regioni sotto obiettivo: lettera con appuntamento fissato e SMS; secondo invito e telefonata a chi non risponde; kit del colon-retto per posta e in farmacia; autoprelievo HPV per chi non risponde; unità mobili nelle aree interne. Obiettivo 2029: mammella 60%, colon-retto 50%, cervice 50% della fascia nel programma, in ogni Regione. | 0,15-0,20 (di cui circa 0,12 di test in più: 535.000 mammografie, 1,46 milioni di test del colon-retto, 230.000 test HPV; due terzi nel Mezzogiorno) [Stima, `06f_stima_screening_divario`] | Stato (fondo vincolato) alle Regioni sotto obiettivo | Dentro il fondo prevenzione 0,3 di 06-C6 (ACCISE_SALUTE) | Legge di bilancio; accordo Stato-Regioni; indicatori NSG | Compatibile con la raccomandazione UE 2022. Salute è materia concorrente (art. 117 c. 3), ma i livelli essenziali sono dello Stato (art. 117 c. 2 lett. m); potere sostitutivo sulla sola funzione (art. 120), già in 06-C12 | Rende operativo 06-C6 (fondo sul divario) e 06-C11 (chiamata attiva); usa il potere sostitutivo di 06-C12 |
| 2 | **Fasce d'età europee.** Nei LEA: mammografia 45-74 anni, colon-retto fino a 74, HPV 30-65 ovunque. Studio pilota sul polmone per fumatori forti. | 0,10-0,17 lordi; circa 0,10 in più rispetto a oggi, perché metà delle Regioni ha già esteso le fasce [Stima: 2,1 milioni di donne 45-49 e 1,7 milioni 70-74; 3,3 milioni di persone 70-74 per il colon] | FSN | ACCISE_SALUTE (AS01, AS05) | DPCM di aggiornamento dei LEA | Allinea alla raccomandazione UE 2022. Competenza statale sui LEA | Nuova; il fabbisogno passa dal Fondo sanitario (06-C6 FSN-INT) |
| 3 | **Vaccini con chiamata attiva e vicino a casa.** Over 65: invito personale, vaccino in farmacia e dal medico in tutte le Regioni, somministrazione insieme ad altri vaccini; obiettivo 75%. HPV: giornate di vaccinazione a scuola per la prima media, con il consenso dei genitori, e recupero fino a 26 anni; obiettivo 90% delle ragazze e 80% dei ragazzi entro il 2030. Richiamo di chi non ha la seconda dose del morbillo. | 0,08-0,12 [Stima: 3,3 milioni di dosi antinfluenzali in più a 20 euro; circa 230.000 dodicenni in più con 2 dosi HPV a 50 euro] | FSN (vaccini) e Regioni (organizzazione) | ACCISE_SALUTE o fondo 06-C6 | Piano nazionale prevenzione vaccinale; accordo con le farmacie (DM) | Raccomandazione UE 2024 sui tumori prevenibili con vaccino e 2009 sull'influenza. Vaccini offerti, non obbligatori: nessuna riserva di legge dell'art. 32 da attivare | 06-C9 (équipe di benessere a scuola per l'HPV); 06-C11 (chiamata attiva) |
| 4 | **Prevenzione alle età chiave.** Un colloquio gratuito a 45, 60 e 70 anni con medico, infermiere di famiglia o farmacista: pressione, peso, fumo, alcol, movimento, screening e vaccini mancanti, con prenotazione immediata. Priorità a chi ha poca istruzione o un ISEE basso. | 0,05-0,10 [Stima: 2,4 milioni di persone l'anno, metà aderisce, 40 euro, più esami di controllo] | FSN | ACCISE_SALUTE | Accordo collettivo nazionale dei medici di base; DM farmacia dei servizi | Compatibile; organizzazione regionale | 06-C3 (Case della Comunità come sede); 06-C11 (chiamata attiva dei cronici) |
| 5 | **Muoversi e smettere di fumare come cura.** Nelle Case della Comunità: ambulatorio per smettere di fumare con farmaci gratuiti per chi ha ISEE basso; «prescrizione di attività fisica» con gruppi di cammino e palestre convenzionate; il medico di base registra il consiglio dato. | 0,05-0,10 [Stima] | FSN e Comuni | ACCISE_SALUTE (AS01-AS05: chi paga l'accisa sul tabacco finanzia l'aiuto a smettere) | DM; Piano nazionale della prevenzione 2026-2030 | Compatibile; materia concorrente | 06-C3; 03-P11 per il cibo (non duplicare); SF08 sport a scuola (area 05) |
| 6 | **Quota del 5% che si vede e si spende.** Ogni Regione pubblica ogni anno quanto spende davvero per la prevenzione (modello LA) e per che cosa; la quota non spesa per due anni va al fondo screening e vaccini della stessa Regione, con obiettivi. Nel Nuovo sistema di garanzia entrano inviti e adesioni, non solo i test fatti. | circa 0 | — | — | Legge (modifica della norma sul 5%); decreto NSG | Compatibile; coordinamento della finanza pubblica (art. 117 c. 3) | Completa l'art. 4 di 06-C6 |
| 7 | **Misurare chi resta fuori.** Lombardia dentro PASSI (oggi assente); dati PASSI e NSG per titolo di studio e cittadinanza per ogni Regione; screening fatti fuori programma contati a parte; coperture vaccinali regionali in formato aperto. | 0,005 [Stima] | Stato e Regioni | — | Accordo Stato-Regioni; Programma statistico nazionale | GDPR art. 9 e art. 2-sexies d.lgs. 196/2003: solo dati aggregati | 06-C12 art. 5 (rapporto sulle disuguaglianze) |

## Scelte politiche aperte

1. **Quanto centralizzare gli inviti.** Una piattaforma nazionale che invia lettere e SMS al posto delle Regioni sotto obiettivo è rapida, ma tocca l'organizzazione regionale. In alternativa lo Stato si limita ad affiancare e a pagare a risultato.
2. **Che cosa fare dei test fuori programma.** In Calabria e Campania molte donne fanno la mammografia fuori dal programma. Si possono contare e richiamare dentro il programma (più costoso e meno controllato), oppure spostare le risorse verso gli inviti e smettere di pagare con il Servizio sanitario i test di routine prescritti fuori dai programmi.
3. **Allargare le fasce d'età o prima chiudere il divario.** Estendere subito mammografia e colon-retto fino a 74 anni, come chiede l'UE, oppure prima portare il Sud agli obiettivi attuali. I soldi e il personale dei centri sono gli stessi.
4. **Vaccini: offerta o obbligo per chi cura.** Restare sulla sola offerta attiva, oppure rendere obbligatorio il vaccino antinfluenzale per il personale sanitario e delle RSA, come chiedono alcune società scientifiche. L'obbligo richiede una legge (art. 32) e tocca il rapporto di lavoro.

## Dati mancanti

- **Spesa reale per la prevenzione per Regione:** i modelli LA regionali non sono pubblicati in serie; il dato RGS su 12 Regioni viene da un intervento, non da una tabella.
- **HPV, influenza 2024/25 e vaccini 2024 per Regione:** le tabelle del Ministero esistono, ma il sito blocca i download automatici; qui ci sono solo gli estremi citati dalla stampa. Da scaricare a mano: https://www.salute.gov.it/new/it/banche-dati/vaccinazione-contro-il-papilloma-virus-hpv-coperture-vaccinali/
- **ONS per Regione:** la tabella completa di estensione e adesione 2025 non è scaricabile; si usano gli estremi pubblicati.
- **Screening per istruzione e reddito per Regione:** PASSI ha i dati, ma li pubblica solo in rapporti regionali non confrontabili; l'ultimo dato europeo (EHIS) è del 2019. L'indagine EHIS 2025 uscirà nel 2026-2027.
- **Lombardia:** non partecipa a PASSI dal 2017, quindi manca il dato sul «fai da te».
- **Mortalità prevenibile e trattabile per Regione:** Eurostat le distingue solo a livello nazionale; ISTAT pubblica solo la mortalità evitabile totale.
- **Speranza di vita per istruzione e provincia insieme:** non esiste; la mortalità per istruzione esiste solo per Regione e si ferma al 2022.
- **Costi unitari degli screening:** le stime usano costi medi indicativi (80 euro a mammografia, 45 a test del colon-retto, 50 a test HPV, compresi inviti e secondo livello), da verificare con le tariffe regionali e i dati ONS.

## Fonti con URL

- Osservasalute 2025, cap. Prevenzione: https://osservatoriosullasalute.it/wp-content/uploads/2025/12/ro-2025-prevenzione.pdf
- Osservasalute 2025, cap. Fattori di rischio: https://osservatoriosullasalute.it/wp-content/uploads/2025/12/ro-2025-fattori-di-rischio.pdf
- ONS, monitoraggio 2025 (sintesi Quotidiano Sanità, 24/7/2026): https://www.quotidianosanita.it/studi-e-analisi/screening-oncologici-2025-pi-di-un-italiano-su-2-non-aderisce-migliora-la-mammografia-e-frena-lo-screening-cervicale-resta-il-divario-nord-sud/
- ISS PASSI, screening colorettale: https://www.epicentro.iss.it/passi/dati/ScreeningColorettale
- Ministero della salute, commento tecnico HPV al 31/12/2024: https://www.epicentro.iss.it/Hpv/pdf/commento_tecnico_cv_hpv_2024%20rev18_09.pdf
- Coperture antinfluenzali 2024/25 (Quotidiano Sanità, 8/9/2025): https://www.quotidianosanita.it/studi-e-analisi/influenza-anziani-sempre-pi-scettici-sui-vaccini-ma-crescono-le-coperture-nella-popolazione-generale-mentre-permangono-ampie-differenze-regionali-ecco-i-nuovi-dati/
- Coperture vaccinali 2024 (Quotidiano Sanità, 23/12/2025): https://www.quotidianosanita.it/?p=148022
- ISTAT, Fattori di rischio per la salute, anno 2025: https://www.istat.it/wp-content/uploads/2026/04/Report_Fattori-di-rischio-per-la-salute-peso-sedentarieta-fumo-e-alcol_Anno-2025.pdf
- ISTAT, mortalità per titolo di studio (flusso 39_1_DF_DCIS_IND_MORT_EDU_1), BES dei territori (DF_BES_TERRIT_1), fumo (83_63_DF_DCCV_AVQ_PERSONE_204): https://esploradati.istat.it/
- RGS agli Stati generali della prevenzione (Quotidiano Sanità, 18/6/2025): https://www.quotidianosanita.it/?p=143752
- Eurostat: hlth_ps_scre, hlth_ps_immu, hlth_sha11_hc, hlth_ehis_sk1e, hlth_ehis_bm1e, hlth_ehis_pe9e, demo_r_mlifexp, demo_r_pjangroup (URL nel registro `_registro_06f.csv`)
- Arbyn M. e altri, autoprelievo HPV, *BMJ* 2018: https://www.bmj.com/content/363/bmj.k4823
- Autoprelievo a Bologna (Regione Emilia-Romagna, 2022): https://salute.regione.emilia-romagna.it/screening/documentazione/atti-relativi-a-convegni-e-seminari-regionali/gli-screening-oncologici-in-emilia-romagna-dalla-ripartenza-alle-novita-12-maggio-2022/diapo-relazione-bazzani-bo-12-05-22-1.pdf/@@download/file/diapo%20relazione%20Bazzani%20BO%2012.05.22.pdf
- Francia, Mon bilan prévention: https://www.santepubliquefrance.fr/la-sante-a-tout-age/les-bilans-de-prevention-aux-ages-cles-de-la-vie ; dato sui colloqui: https://www.lequotidiendumedecin.fr/liberal-soins-de-ville/mon-bilan-prevention-3-generalistes-sur-10-le-realisent-contre-pres-de-6-pharmaciens-sur-10
- Raccomandazione del Consiglio UE sugli screening dei tumori (2022/C 473/01): https://eur-lex.europa.eu/legal-content/IT/TXT/?uri=CELEX:32022H1214(01)
