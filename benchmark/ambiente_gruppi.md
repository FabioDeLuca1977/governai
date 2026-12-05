# Un ambiente più equo: chi sei conta (bambini e scuole, gravidanza, chi lavora all'aperto, chi vive vicino agli impianti, rom, agricoltori, generazioni future, chi partecipa)

*Nota di ricerca GovernAI, area 03 (Ambiente), 4 dicembre 2026. Bozza scritta da un agente AI, non rivista da una persona. Script: `dati/script/03g_ambiente_gruppi.py` (da `dati/script`: `PYTHONIOENCODING=utf-8 python 03g_ambiente_gruppi.py`). Serie: `dati/serie/03g_*.csv` (12 file), registro `_registro_03g.csv`. PDF letti in `dati/raw/03g_*`.*
*Etichette: **[Fatto]** = numero letto da una fonte ufficiale o da uno studio; **[Stima]** = calcolo GovernAI sui dati; **[Valutazione]** = giudizio.*
*Non ripete: mortalità da caldo degli anziani, anagrafe dei fragili e piano caldo (`benchmark/energia_gruppi.md`, 03-P6); efficienza delle case popolari (03-P7); strade scolastiche e 30 all'ora (04-P13, `benchmark/trasporti_gruppi.md`); uscita dai campi rom e ghetti dei braccianti (04-P11, `benchmark/casa_gruppi.md`); patente a crediti, ispezioni e infortuni per origine (02-C13); valutazione d'impatto generazionale dei conti pubblici (02-C6).*

**Fonti lette.**
- *Eurostat:* inquinamento e rumore percepiti per tipo di famiglia, povertà e urbanizzazione (`ilc_mddw01`, `ilc_mddw02`, `ilc_mddw05`, modulo 2023); morti premature da PM2,5 (`sdg_11_52`, stime AEA, fino al 2023); asma per reddito e istruzione (`hlth_ehis_cd1i`, `hlth_ehis_cd1e`, EHIS 2019); vendite di fitosanitari (`aei_fm_salpest09`, fino al 2024); cittadinanza attiva per reddito (`ilc_scp20`, modulo 2022).
- *Siti contaminati:* Sesto Rapporto SENTIERI (ISS, Epidemiologia & Prevenzione 2023); studio SENTIERI-AIRTUM sui tumori dei giovani (2018); ISPRA, Annuario 2024, siti contaminati; Bressan e altri (2022) e Pasetto e altri (2017) sulla giustizia ambientale nei SIN.
- *Taranto:* ISS, Ambiente e salute a Taranto (2012); AReSS e ARPA Puglia, Bisceglia e Nocioni (2019), VIIAS.
- *Caldo e lavoro:* INAIL, Marinaccio, presentazione del 24/3/2026 (studi Worklimate); Worklimate, report caldo e lavoro estate 2025 e al 12/7/2026; INPS, messaggio 2418/2026; d.l. 92/2025 art. 10-bis; d.l. 107/2026 (cifre da stampa specializzata).
- *Bambini:* AEA, Air pollution and children's health (2023); Boniardi, Ancona, Nobile, Environmental Research 2025 (NO2 davanti a 2.000 scuole a Milano e Roma).
- *Pesticidi:* ISPRA, pesticidi nelle acque (dati 2017-2018 e 2021); Fondo francese per le vittime dei pesticidi.
- *Norme e sentenze:* Corte costituzionale 105/2024; CGUE C-626/22 (Ilva), C-644/18 e C-573/19 (aria); Corte EDU Cannavacciuolo (Terra dei fuochi, 2025), Cordella (Taranto, 2019), KlimaSeniorinnen (2024); Cassazione SU 20381/2025; Comitato europeo dei diritti sociali, Giugliano (2025); Camera, dossier sulla direttiva aria (UE) 2024/2881 e AG 435; Ecoscienza 2/2026 sul dibattito pubblico.

## In breve

1. **L'aria uccide più in Italia che altrove in Europa.** Nel 2023 il PM2,5 ha causato **43.083 morti premature**, **73 ogni 100.000 abitanti**, contro 26 in Germania e 22 in Francia. [Fatto, AEA via Eurostat] [Stima] L'Italia ha 1,8 volte il tasso medio UE. L'Italia è condannata dalla Corte di giustizia per PM10 (2020) e NO2 (2022). [Fatto]
2. **I bambini respirano l'aria peggiore davanti a scuola.** A Milano il NO2 medio davanti a circa 2.000 scuole era **44,4 µg/m³** nel febbraio 2023, più del doppio del limite UE che varrà dal 2030 (20). A Roma 38,7. Le strade scolastiche lo ridurrebbero del 6% in media e fino al 20%. [Fatto] Nei siti contaminati i bambini nel primo anno di vita sono ricoverati l'**8%** in più dell'atteso. [Fatto, SENTIERI]
3. **Un italiano su dieci vive in un comune con un sito contaminato.** Nei 46 siti di SENTIERI vivono circa **6,2 milioni** di persone. Ogni anno muoiono **1.668 persone in più** dell'atteso, circa **27 ogni 100.000** residenti [Stima]. Le bonifiche sono concluse sul **17%** dei suoli e sul **6%** delle falde dei SIN. [Fatto] Nei SIN il rischio pesa di più sui residenti poveri, soprattutto al Sud; l'origine straniera conta poco. [Fatto, studi]
4. **A Taranto l'inquinamento dipende dal quartiere.** Nel 2010 il PM2,5 dell'acciaieria era **7,86 µg/m³** nel quartiere Tamburi, contro 1,90 nella media dell'area: **4 volte tanto**. [Fatto, Stima] Tamburi e Paolo VI sono i quartieri più poveri e quelli con la salute peggiore, anche tenendo conto della povertà. [Fatto, ISS]
5. **Il caldo al lavoro uccide soprattutto chi è all'aperto e chi è straniero.** Ogni anno il caldo causa circa **4.272 infortuni** e **15 morti** sul lavoro. Con il caldo il rischio di morire sul lavoro sale del 61%. In agricoltura è **5,9 volte** più alto, per i lavoratori stranieri **2,2 volte**. [Fatto, INAIL-Worklimate] Le tutele restano temporanee: ordinanze regionali e una cassa integrazione per caldo rinnovata **ogni anno** da luglio a dicembre, con **15 milioni** nel 2026. [Fatto]
6. **Chi è povero ha più asma da anziano.** Tra gli over 65 ha l'asma il **7,3%** del quinto più povero, contro il **4,3%** del più ricco (2019). [Fatto] Per i bambini il dato per reddito non esiste.
7. **Le vendite di pesticidi sono calate del 43%**, da 70 a 40 milioni di kg di sostanza attiva tra 2011 e 2024. Ma i pesticidi erano nel **77%** dei punti di controllo dei fiumi e laghi, e oltre i limiti nel 21% (2017-2018). [Fatto] Il Parkinson da pesticidi non ha una voce propria nelle tabelle italiane delle malattie professionali; in Francia sì, con un fondo d'indennizzo. [Fatto, da verificare sulle tabelle INAIL]
8. **Decide chi ha più tempo e più soldi.** Solo il **2,2%** degli italiani ha partecipato nel 2022 a consultazioni, petizioni o attività civiche (UE 7,2%): l'1,6% nel quinto più povero, il 3,0% nel più ricco. [Fatto] Il codice appalti del 2023 ha soppresso la Commissione nazionale per il dibattito pubblico. [Fatto]

[Valutazione] Il quadro italiano è diverso da quello americano. Il danno ambientale non segue tanto l'origine quanto **il luogo e il lavoro**: la Pianura padana, i quartieri attaccati agli impianti del Sud, i campi e i cantieri d'estate. Le regole europee e le sentenze ci sono già. Manca chi le applica a favore di chi è più esposto.

---

## 1. Bambini, scuole e gravidanza

- **[Fatto] Aria.** L'inquinamento causa ogni anno oltre **1.200 morti** sotto i 18 anni nei 32 Paesi dell'AEA. L'AEA indica l'Italia e l'Europa centro-orientale come le zone con i livelli più alti. Gli effetti sui bambini sono asma, minore funzione polmonare, infezioni respiratorie e basso peso alla nascita (AEA, 2023).
- **[Fatto] Davanti a scuola.** Nel febbraio 2023 i cittadini hanno misurato il NO2 davanti a circa 2.000 scuole di Milano e Roma. La media vicino alle scuole era 44,4 µg/m³ a Milano e 38,7 a Roma. Chiudendo o limitando il traffico intorno alle scuole il NO2 calerebbe del 6% in media e fino al 20% (Boniardi, Ancona, Nobile, 2025).
- **[Fatto] Siti contaminati.** Nei 46 siti di SENTIERI i ricoveri per tutte le cause sono più alti dell'atteso: **+8%** nel primo anno di vita, **+3-5%** tra 0 e 29 anni (2014-2018). Non c'è un eccesso di mortalità sotto i 30 anni. Nei 28 siti con un registro tumori non c'è un eccesso complessivo di tumori tra 0 e 29 anni (SIR 1,03). Ci sono eccessi per alcuni tipi: tumori del sistema nervoso sotto 1 anno (SIR 3,2), sarcomi e leucemia mieloide acuta tra 0 e 14 anni (1,6 e 1,7).
- **[Fatto] Taranto.** Nella coorte di 321.356 residenti, i quartieri Tamburi e Paolo VI hanno la salute peggiore anche dopo aver corretto per la povertà (ISS, 2012). Il piano regionale per l'aria di Tamburi prevede misure nei giorni di vento dall'acciaieria verso la città (wind days). Le regole per le scuole in quei giorni non sono state verificate qui.
- **[Fatto] Aria nelle scuole.** Lo schema di decreto che recepisce la nuova direttiva aria (AG 435) introduce per la prima volta regole sull'aria indoor, anche nelle scuole (artt. 25-26). La direttiva va recepita entro l'**11 dicembre 2026**.
- **[Fatto] Gravidanza.** Gli studi collegano il PM2,5 in gravidanza a un peso più basso alla nascita. L'effetto per singola nascita è piccolo; gli studi italiani sono pochi e non conclusivi. In Francia il fondo per le vittime dei pesticidi ha ricevuto nel 2025 **20 domande** per bambini esposti prima della nascita.
- [Valutazione] Non sappiamo quanti bambini vanno a scuola vicino a una strada trafficata, a un SIN o a un impianto. Senza questa mappa ogni intervento va a caso.
- **Dati mancanti:** asma dei bambini per reddito o quartiere (l'indagine europea parte dai 15 anni); piombo nel sangue dei bambini (non c'è una sorveglianza nazionale).

## 2. Chi lavora all'aperto e il caldo

- **[Fatto] Quanti.** Il caldo causa circa **4.272 infortuni** l'anno, per circa **50 milioni** di euro di costo. Gli infortuni mortali legati al caldo sono circa **15** l'anno (INAIL-Worklimate, 2026). [Stima] Sono circa il 2% dei 890 morti sul lavoro denunciati nel 2025.
- **[Fatto] Chi rischia di più.**
  - Con il caldo il rischio di morire sul lavoro sale del 61%: in agricoltura è 5,9 volte, in edilizia 2,3 volte.
  - Lavoratori non italiani 2,17, italiani 1,57.
  - Per gli infortuni non mortali rischiano di più i giovani (15-34 anni, +25%), le imprese sotto i 10 addetti (+20%, contro +6% oltre i 250), i muratori (+31%) e in agricoltura gli occasionali (+25%, contro +1% dei dipendenti).
  - Con 1 °C in più, nei lavori pesanti la produttività cala del 6,5%.
- **[Fatto] Estate 2025.** La stampa ha riportato 33 malori o morti sul lavoro da caldo, di cui 18 mortali: 17 uomini, 11 italiani, 7 nell'edilizia e 3 in agricoltura. Il Lazio, prima regione con l'ordinanza, ha avuto più morti (Worklimate).
- **[Fatto] Le regole.**
  - Linee di indirizzo delle Regioni (19/6/2025) e Protocollo quadro con le parti sociali (2/7/2025).
  - Nel 2026, 18 Regioni hanno un'ordinanza e il Trentino-Alto Adige ha linee guida. Le ordinanze vietano il lavoro all'aperto dalle 12:30 alle 16 nei giorni a rischio. Valgono per agricoltura ed edilizia, in alcune Regioni anche per cave, logistica e rider.
  - La cassa integrazione per caldo (CIGO per edilizia e cave, CISOA per l'agricoltura, anche per gli stagionali) non consuma i limiti di durata e non costa il contributo addizionale. Vale però **solo dal 1° luglio al 31 dicembre** ed è rinnovata ogni anno: d.l. 92/2025 per il 2025, d.l. 107/2026 per il 2026, con **4,9 milioni** per la CIGO e **10,3 milioni** per la CISOA.
- [Stima] Se tutti i circa 1,2 milioni di lavoratori esposti usassero 6-10 mezze giornate di cassa l'anno, il costo sarebbe **0,37-0,62 mld €**. Gli stanziamenti di 15 milioni indicano che oggi la cassa si usa poco.
- [Valutazione] Le ordinanze aiutano ma non bastano. Molti cantieri e campi non hanno ombra né acqua, e i controlli nei giorni di allerta sono rari. Chi è a giornata o in nero perde la paga se si ferma. Le regioni decidono date e settori in modo diverso.

## 3. Anziani, malati e caldo: dove si cura e dove si abita

- Il caldo e gli anziani soli sono già in `energia_gruppi.md` e nella proposta 03-P6 (anagrafe dei fragili, chiamata attiva). Qui solo ciò che manca.
- **[Fatto] Corte EDU, KlimaSeniorinnen (9/4/2024).** Uno Stato viola il diritto alla vita privata (art. 8) se non protegge dal cambiamento climatico. Il ricorso era di donne anziane, il gruppo che muore di più per il caldo.
- **[Fatto, fonte vecchia e secondaria] Ospedali.** Nel 2015 un esperto dell'associazione dei tecnici del condizionamento (AiCARR) stimava climatizzato l'85% dei reparti di degenza, in parte con condizionatori domestici. Ogni estate la stampa locale riporta reparti senza fresco.
- [Valutazione] Non esiste un censimento pubblico di quanti posti letto in ospedali e RSA hanno una stanza fresca. Le case popolari all'ultimo piano, senza isolamento, sono le più calde: il programma le tratta già in 03-P7 per l'energia, ma non come rischio sanitario.

## 4. Chi vive vicino agli impianti e ai siti contaminati

- **[Fatto] SIN.** I 42 siti di interesse nazionale coprono 148.594 ettari a terra. Le bonifiche sono concluse sul 17% dei suoli e sul 6% delle falde; approvate con decreto sul 13% dei suoli (ISPRA, giugno 2024, sul 65% della superficie con dati).
- **[Fatto] Chi ci vive.** Nei comuni dei SIN il rischio più alto è sostenuto dai residenti più poveri. I più deprivati hanno più mortalità e più tumori. Il legame fra esposizione e povertà è più forte al Sud e nelle isole (Pasetto e altri, 2017, ripreso da Bressan e altri, 2022). Un confronto fra comuni con e senza SIN trova poco peso dell'origine straniera, e invece più occupazione dove gli impianti sono ancora attivi (Gemmiti e Prisco, 2020).
- **[Fatto] Taranto.** Il benzo(a)pirene a Tamburi era 1,8 ng/m³ nel 2010, contro un valore obiettivo UE di 1. Con la produzione calata a 4,7 milioni di tonnellate (2015), il PM2,5 dell'acciaieria a Tamburi è sceso a 1,76 µg/m³. La Corte EDU (Cordella, 2019) ha condannato l'Italia per i residenti. La Corte di giustizia (C-626/22, 25/6/2024) ha stabilito che la valutazione del danno sanitario fa parte dell'autorizzazione e che, con pericoli gravi, l'impianto va sospeso.
- **[Fatto] Priolo e gli impianti strategici.** La Corte costituzionale (105/2024), alla prima applicazione dei nuovi artt. 9 e 41, ha detto che un impianto sequestrato può continuare solo per un tempo limitato, al massimo 36 mesi.
- **[Fatto] Terra dei fuochi.** Circa 90 comuni e quasi 3 milioni di abitanti (fonte di stampa). La Corte EDU (Cannavacciuolo, 30/1/2025) ha riconosciuto la violazione del diritto alla vita. L'Italia deve adottare entro due anni una strategia, un **monitoraggio indipendente** e una **piattaforma unica dei dati**.
- **[Fatto] Rom.** A Giugliano, nella Terra dei fuochi, circa 550 rom (120 famiglie) sono stati sgomberati nel 2025 e si sono spostati su terreni vicini in condizioni peggiori, in parte con amianto. Il Comitato europeo dei diritti sociali ha ordinato misure immediate: alloggi, acqua, servizi igienici, raccolta dei rifiuti (2/7/2025). Nei campi rom vivono circa 10.200 persone, il 70% italiane (`casa_gruppi.md`).
- **[Fatto] Percezione.** Nel 2023 il 9,9% degli italiani dichiara inquinamento nella zona (UE 12,2%). I poveri non lo dichiarano più degli altri (10,2% contro 9,8%), mentre in Francia sì (21,2% contro 15,1%). Nelle città la quota sale al 14,2%.
- [Valutazione] La percezione non misura l'esposizione: chi vive da sempre accanto a un impianto o in Pianura padana può non dichiararla. Serve un dato di esposizione per sezione di censimento incrociato con reddito e cittadinanza, che oggi non c'è.

## 5. Agricoltori e pesticidi

- **[Fatto] Uso.** In Italia si usano circa 116.000 tonnellate l'anno di prodotti fitosanitari, con circa 300 sostanze (ISPRA-SNPA). Le vendite di sostanza attiva sono scese da 70,3 milioni di kg nel 2011 a 40,1 nel 2024 (-43%). In Spagna sono 59,9 e in Francia 69,8.
- **[Fatto] Acque.** Nel 2017-2018 c'erano pesticidi nel 77,3% dei punti di controllo delle acque superficiali e nel 32,2% di quelle sotterranee. Erano sopra i limiti nel 21% dei punti superficiali (ISPRA). Il rapporto con i dati 2021 è uscito nel 2024.
- **[Fatto] Malattie.** In Francia il Parkinson è una malattia professionale per gli agricoltori dal 2012. Dal 2020 un fondo indennizza le vittime dei pesticidi senza dover provare una colpa: 1.044 domande nel 2025. In Italia ogni malattia può essere riconosciuta come professionale, ma senza voce in tabella l'agricoltore deve provare il nesso.
- [Valutazione] Chi è più esposto sono gli addetti ai trattamenti, spesso stagionali e stranieri, e le famiglie che vivono ai bordi dei campi. Il calo delle vendite è una buona notizia, ma non dice chi respira ciò che resta.
- **Dati mancanti:** malattie professionali da pesticidi denunciate e riconosciute dall'INAIL (gli open data INAIL non sono stati letti qui); stato del Piano d'azione nazionale sui fitosanitari e delle fasce di rispetto vicino a case e scuole.

## 6. Generazioni future

- **[Fatto] Costituzione.** Dal 2022 l'art. 9 tutela l'ambiente «anche nell'interesse delle future generazioni» e l'art. 41 vieta all'economia di danneggiare salute e ambiente.
- **[Fatto] Giudici.** La Cassazione (SU 20381/2025) ha detto che una causa sul clima contro un'impresa (Greenpeace e ReCommon contro ENI) si può fare in Italia e non invade il campo della politica. La causa contro lo Stato («Giudizio Universale») è stata respinta in primo grado per difetto di giurisdizione; l'appello è in corso (esito 2026 non verificato).
- **[Fatto] Programma.** La proposta 02-C6 introduce già una valutazione d'impatto generazionale delle leggi, ma guarda solo ai conti pubblici e al debito implicito.
- [Valutazione] Le generazioni future pagano due debiti: quello pubblico e quello climatico (emissioni e danni che non abbiamo evitato). Il programma misura il primo e non il secondo. Un'Italia senza legge quadro sul clima lascia ai giudici scelte che spetterebbero al Parlamento.

## 7. Chi partecipa alle decisioni ambientali

- **[Fatto] Aarhus.** L'Italia ha ratificato la Convenzione di Aarhus nel 2001 (l. 108/2001): diritto all'informazione, alla partecipazione e alla giustizia in materia ambientale.
- **[Fatto] Dibattito pubblico.** Introdotto nel 2018, con una Commissione nazionale indipendente che in un anno ne ha attivati 14 (relazione del 3/1/2023). Il codice appalti del 2023 lo lascia in gran parte alla scelta dell'ente appaltante, esclude singoli cittadini e comitati spontanei e ha soppresso la Commissione (Ecoscienza 2/2026).
- **[Fatto] Chi partecipa.** Nel 2022 il 2,2% delle persone ha fatto attività di cittadinanza attiva (UE 7,2%): 1,6% nel quinto più povero, 3,0% nel più ricco. Nel 2015 era il 6,3%. Il calo in parte dipende dalla pandemia e dal cambio di domanda; il divario di reddito resta. [Stima] I più ricchi partecipano quasi il doppio dei più poveri.
- **[Fatto] Giustizia.** La nuova direttiva aria (UE) 2024/2881 dà diritto al risarcimento dei danni alla salute causati dalla violazione delle regole (art. 28). Lo schema di recepimento (AG 435) è all'esame delle Camere.
- [Valutazione] Le decisioni su discariche, inceneritori e impianti si prendono dove chi è povero, straniero o lavora a turni partecipa meno. Un dibattito pubblico gestito da chi propone l'opera non riequilibra.

---

## Cosa funziona altrove

| Misura | Dove | Che cosa ha fatto | Fonte |
|---|---|---|---|
| Regola nazionale sul caldo | Spagna, Real Decreto-ley 4/2023 | Con allerta arancione o rossa, se le misure non bastano, obbligo di ridurre o spostare l'orario del lavoro all'aperto in tutti i settori | elderecho.com (commento) |
| Regola nazionale sul caldo | Francia, décret 2025-482, dal 1/7/2025 | Obblighi del datore legati ai livelli di allerta: valutazione, orari, pause, acqua, attenzione a lavoratori fragili, anche al chiuso | Conseil d'État |
| Indennizzo senza colpa per i pesticidi | Francia, Parkinson in tabella (2012) e fondo (2020) | 1.044 domande nel 2025, 20 per bambini esposti in gravidanza; non copre i vicini dei campi | AFP |
| Commissario per le generazioni future | Galles, Well-being of Future Generations Act 2015 | Un commissario indipendente e obblighi di valutazione per gli enti pubblici; nessuna valutazione d'impatto rigorosa | futuregenerations.wales |
| Monitoraggio indipendente e dati unici | Imposto dalla Corte EDU per la Terra dei fuochi | Modello di trasparenza applicabile a tutti i SIN | Corte EDU, 2025 |
| Strade scolastiche | Milano e Roma (simulazione) | -6% di NO2 al mese in media, fino a -20% | Boniardi e altri, 2025 |

[Valutazione] Le misure sul caldo in Spagna e Francia sono recenti: non c'è ancora una valutazione dell'effetto sugli infortuni. La forza del modello francese è la regola nazionale legata all'allerta meteo, non la data sul calendario.

## Azioni candidate

Tutti i costi sono [Stima], ordini di grandezza in mld €/anno a regime.

| # | Azione | Che cosa cambia | Costo | Chi paga e copertura | Strumento | UE e Costituzione | Sovrapposizioni |
|---|---|---|---|---|---|---|---|
| 1 | **Caldo: una regola nazionale e una cassa sempre pronta** | Una norma nazionale sostituisce le 18 ordinanze: nei giorni di allerta (bollettino Worklimate-Ministero della salute) stop dalle 12:30 alle 16 per i lavori pesanti all'aperto in tutti i settori, rider e logistica compresi, salvo misure equivalenti scritte nel piano di sicurezza. Acqua, ombra e pause obbligatorie in cantieri e campi. CIGO e CISOA per caldo **permanenti**, tutto l'anno, senza contributo addizionale. Ispezioni INL concentrate nei giorni di allerta | 0,03-0,10 (0,6 se usata da tutti) | INPS (cassa ordinaria pagata dai datori) e Stato per la CISOA; RIALLOCAZIONE; le sanzioni pagano i controlli | Decreto legislativo correttivo del d.lgs. 81/2008 e modifica del d.lgs. 148/2015 | Coerente con la direttiva 89/391; artt. 32, 35, 36 e 41 Cost. Serve l'intesa con le Regioni (tutela della salute è materia concorrente) | 02-C13 (sicurezza, ispettori); 02-C1 (750 ispettori) |
| 2 | **Aria pulita dove studiano i bambini** | Mappa nazionale delle scuole e dei nidi entro 150 metri da strade ad alto traffico, SIN e grandi impianti. Nelle scuole più esposte: misure di NO2 e PM per 2 anni, ventilazione meccanica con filtri, cortili verdi. Nessun nuovo nido o scuola in queste fasce. Recepimento pieno dell'aria indoor (AG 435, artt. 25-26) | 0,05-0,10 (circa 3.000 scuole × 100.000-200.000 € in 6 anni, più il monitoraggio) | Stato ed enti proprietari; COESIONE_2127 e fondi per l'edilizia scolastica | Decreto legislativo di recepimento della direttiva 2024/2881; decreto MIM-MASE | Attua la direttiva 2024/2881; artt. 9, 32, 34 Cost. | 04-P13 (strade scolastiche: qui l'aria, lì il traffico); scheda scuola (edilizia) |
| 3 | **Prima chi vive accanto: SIN, Taranto, Terra dei fuochi** | (a) Sorveglianza sanitaria gratuita per chi vive nei SIN, con priorità a bambini e gravidanze e registro dei tumori infantili in tutti i SIN. (b) La valutazione del danno sanitario entra in ogni autorizzazione degli impianti nei SIN (sentenza C-626/22), con sospensione automatica se il rischio supera la soglia. (c) Piattaforma unica dei dati e comitato di monitoraggio indipendente per tutti i SIN, come chiesto dalla Corte EDU. (d) Calendario pubblico delle bonifiche con priorità alle zone abitate, alle scuole e ai quartieri più poveri (indice di deprivazione). (e) Nessun campo, centro d'accoglienza o insediamento pubblico su terreni contaminati o accanto a discariche | 0,25-0,45 (sorveglianza e dati 0,03-0,05; bonifiche aggiuntive 0,2-0,4) | Chi inquina paga, con recupero dei costi anticipati; COESIONE_2127 e FSC per le bonifiche orfane | Legge «Salute nei siti contaminati» che modifica il d.lgs. 152/2006 (parte IV e titolo III-bis) | Attua la direttiva 2010/75/UE e la sentenza Cannavacciuolo; artt. 9, 32, 41 Cost.; regola dei 36 mesi della Corte cost. 105/2024 | 03-P4 (prevenzione: rischi naturali, non contaminazione); 04-P11 (fine dei campi) |
| 4 | **Pesticidi: chi si ammala viene indennizzato, chi vive accanto è protetto** | Parkinson, linfomi non Hodgkin e mieloma da esposizione professionale entrano nelle tabelle INAIL per agricoltura con presunzione del nesso. Un fondo indennizza anche i figli esposti in gravidanza, come in Francia. Fasce di rispetto senza trattamenti intorno a scuole, ospedali e case. Formazione nella lingua del lavoratore per chi fa i trattamenti | 0,01-0,03 | Contributo sulle vendite di fitosanitari (0,3-0,7 € per kg di sostanza attiva su circa 40 milioni di kg) | DM aggiornamento tabelle (art. 10 d.lgs. 38/2000); legge per il fondo; nuovo Piano d'azione nazionale (d.lgs. 150/2012) | Direttiva 2009/128/CE consente fasce di rispetto; un contributo nazionale sulle vendite è già usato da altri Stati; art. 38 Cost. | 03-P5 (contratto agro-climatico); 02-C13 |
| 5 | **Stanze fresche dove ci si cura e dove si vive** | Censimento dei posti letto di ospedali e RSA con una stanza o zona fresca. Requisito minimo di raffrescamento per l'accreditamento delle RSA entro 5 anni. Nelle case popolari, priorità ai lavori contro il caldo (schermature, isolamento del tetto) negli ultimi piani abitati da over 75 o malati cronici | 0,10-0,20 per 5 anni | Fondo per l'edilizia sanitaria (art. 20 l. 67/1988) per ospedali; Regioni per le RSA; Piano sociale per il clima per l'ERP | Intesa Stato-Regioni sui requisiti di accreditamento; decreto MASE-MIT | Regolamento (UE) 2023/955 (Fondo sociale per il clima); art. 32 Cost. | 03-P6 (anagrafe dei fragili); 03-P7 (ERP) |
| 6 | **Voce a chi vive accanto alle opere** | Torna una Commissione indipendente per il dibattito pubblico, obbligatorio per discariche, inceneritori, impianti a rischio di incidente rilevante e grandi opere sopra soglia. Incontri anche la sera, nelle lingue dei residenti, con un piccolo rimborso per partecipare nei quartieri più poveri. Una via semplice e poco costosa per chiedere il risarcimento dei danni alla salute dall'aria (art. 28 della direttiva 2024/2881) | 0,005-0,01 | Stazioni appaltanti e proponenti (quota del costo dell'opera); RIALLOCAZIONE per la Commissione | Modifica del d.lgs. 36/2023 (art. 40 e all. I.6) e d.lgs. di recepimento della direttiva aria | Convenzione di Aarhus, direttiva 2011/92/UE; artt. 3, 24, 118 Cost. | 04-P4 (grandi opere con prova dei numeri) |
| 7 | **Il clima nella valutazione generazionale** | La valutazione d'impatto generazionale di 02-C6 conta anche le emissioni e i danni climatici attesi per coorte. Un Garante per le generazioni future (presso l'UPB o il CNEL, senza nuova struttura) pubblica un parere sulle leggi che ne hanno più effetto. Legge quadro sul clima con obiettivi e bilanci di carbonio | 0,002-0,005 | RIALLOCAZIONE | Legge ordinaria (con 02-C6) | Art. 9 Cost.; regolamento (UE) 2021/1119 (legge europea sul clima) | 02-C6; 01-P1 |

**Ordine di grandezza complessivo** [Stima]: **0,45-0,90 mld l'anno**, per quasi due terzi bonifiche e scuole finanziate con fondi di coesione già esistenti. Le azioni 1, 4, 6 e 7 sono quasi solo regole.

## Scelte politiche aperte [Valutazione]

1. **Lavoro o salute vicino agli impianti strategici.** Opzioni: (a) sospendere ogni impianto che supera la soglia di rischio sanitario, come chiede la Corte di giustizia, con ammortizzatori per i lavoratori; (b) consentire la prosecuzione fino a 36 mesi con un piano vincolante e controlli indipendenti; (c) trasferire volontariamente i residenti più esposti (Tamburi) con un fondo. La (a) protegge i vicini ma colpisce redditi e territori già poveri; la (c) sposta le persone invece dell'inquinamento.
2. **Caldo: chi paga le ore perse.** Opzioni: (a) cassa integrazione pagata dal sistema dei datori (assicurazione); (b) dallo Stato, come oggi per la CISOA; (c) orari spostati all'alba senza cassa. E ancora: un divieto rigido nazionale o regole che lasciano margine all'impresa con misure equivalenti.
3. **Pesticidi: chi finanzia l'indennizzo.** Opzioni: (a) contributo sulle vendite, cioè gli agricoltori e i produttori; (b) fiscalità generale; (c) nessun fondo, solo tabelle aggiornate. Va scelto anche se includere i vicini dei campi, che la Francia esclude.
4. **Quanto potere alle generazioni future.** Opzioni: (a) un Garante che dà solo pareri pubblici; (b) un Garante che può chiedere al Parlamento un secondo esame; (c) affidarsi ai giudici, come oggi. Più potere protegge chi non vota ancora, ma sposta decisioni fuori dal Parlamento.

## Dati mancanti

- **Esposizione per gruppo:** non c'è una stima nazionale dell'esposizione a PM2,5 e NO2 per sezione di censimento incrociata con reddito, cittadinanza ed età. Le morti da PM2,5 non sono divise per età o reddito.
- **Bambini:** asma sotto i 15 anni per reddito e quartiere; numero di scuole vicino a strade trafficate, SIN o impianti; piombo nel sangue (nessuna sorveglianza nazionale).
- **Caldo e lavoro:** l'INAIL non codifica il caldo come causa dell'infortunio; le cifre sono stime epidemiologiche. Non sono pubblicate le ore di cassa integrazione per caldo autorizzate e usate, né i controlli sulle ordinanze.
- **Ospedali, RSA e case popolari:** nessun censimento dei posti letto con raffrescamento (l'ultimo dato è una stima del 2015); nessun dato sul caldo negli alloggi ERP.
- **SIN:** la popolazione dentro il perimetro dei SIN per reddito e cittadinanza è stimata solo da studi locali; il Sesto Rapporto SENTIERI è letto dalle sintesi, non dal volume completo; gli eccessi non separano inquinamento, lavoro e povertà.
- **Rom e insediamenti:** non c'è un censimento di quanti vivono vicino a discariche o terreni contaminati.
- **Pesticidi:** malattie professionali da pesticidi denunciate e riconosciute; verifica delle voci delle tabelle INAIL; dati 2021 sulle acque letti solo dall'introduzione.
- **Partecipazione:** numero di dibattiti pubblici dopo il 2023; chi presenta osservazioni nelle procedure di VIA.
- **Da verificare sui testi ufficiali:** importi del d.l. 107/2026 (letti su stampa specializzata); esito dell'appello «Giudizio Universale»; stato dell'AG 435 al 4/12/2026.

## Fonti

**Eurostat**
- Inquinamento percepito per famiglia e povertà: https://ec.europa.eu/eurostat/databrowser/view/ilc_mddw02/default/table
- Per urbanizzazione: https://ec.europa.eu/eurostat/databrowser/view/ilc_mddw05/default/table ; rumore: https://ec.europa.eu/eurostat/databrowser/view/ilc_mddw01/default/table
- Morti premature da PM2,5: https://ec.europa.eu/eurostat/databrowser/view/sdg_11_52/default/table
- Asma per reddito e istruzione: https://ec.europa.eu/eurostat/databrowser/view/hlth_ehis_cd1i/default/table ; https://ec.europa.eu/eurostat/databrowser/view/hlth_ehis_cd1e/default/table
- Vendite di fitosanitari: https://ec.europa.eu/eurostat/databrowser/view/aei_fm_salpest09/default/table
- Cittadinanza attiva per reddito: https://ec.europa.eu/eurostat/databrowser/view/ilc_scp20/default/table

**Siti contaminati e Taranto**
- SENTIERI, stime globali: https://epiprev.it/articoli_scientifici/stime-globali-della-mortalita-e-ospedalizzazione-nei-siti-contaminati-italiani-inclusi-nel-progetto-sentieri
- SENTIERI, residenti (stampa): https://www.rinnovabili.it/clima-e-ambiente/inquinamento/si-continua-a-morire-di-contaminazione-presentato-il-sesto-rapporto-sentieri/
- Tumori dei giovani nei SIN: https://epiprev.it/4189
- ISPRA, siti contaminati 2024: https://indicatoriambientali.isprambiente.it/sites/default/files/pdf/Ambiente%20in%20Italia%202024/23%20Siti%20contaminati.pdf
- Bressan e altri, 2022: https://usiena-air.unisi.it/retrieve/8e9ca696-fecf-4f30-97fc-e9566eed146a/Bressan_Connecting-the-plots_2022.pdf.pdf
- ISS, Ambiente e salute a Taranto, 2012: https://www.camera.it/temiap/temi16/Rapporto_Ambiente_e_Salute_Taranto2012.pdf
- Bisceglia e Nocioni, 2019: https://www.snpambiente.it/wp-content/uploads/2019/10/Bisceglia-Inquinamento-atmosferico-di-origine-industriale-e-impatto-sulla-salute-il-caso-Taranto.pdf

**Caldo e lavoro**
- INAIL, Marinaccio, 24/3/2026: https://www.worklimate.it/wp-content/uploads/2026/03/Marinaccio.pdf
- Worklimate, estate 2025: https://www.worklimate.it/wp-content/uploads/2025/09/REPORT-CALDO-E-LAVORO-finale_compressed.pdf
- Worklimate, al 12/7/2026: https://www.worklimate.it/wp-content/uploads/2026/07/report-caldo-e-lavoro-07.12_compressed.pdf
- INPS, tutele per il caldo 2026: https://www.inps.it/it/it/inps-comunica/notizie/dettaglio-news-page.news.2026.07.cassa-integrazione-tutele-rafforzate-per-il-caldo-estremo.html
- Stanziamenti d.l. 107/2026: https://www.informazionefiscale.it/cassa-integrazione-cig-caldo-estremo-2026-inps-istruzioni
- Art. 10-bis d.l. 92/2025 (ANCE): https://enna.ance.it/2025/08/07/ammortizzatori-sociali-tutele-per-emergenze-climatiche-conversione-in-legge-del-dl-n-92-2025/
- Ospedali (AiCARR, 2015): https://www.focus.it/scienza/salute/indagine-l-85percent-dei-reparti-in-ospedale-e-al-fresco-ma-non-tutti-hanno-climatizzazione-ad-hoc

**Bambini e aria**
- AEA, Air pollution and children's health: https://www.eea.europa.eu/en/analysis/publications/air-pollution-and-childrens-health
- Strade scolastiche Milano e Roma: https://www.unimi.it/sites/default/files/comunicati_stampa/images/CS%20strade%20scolastiche.pdf
- Camera, tema aria (infrazioni, AG 435): https://temi.camera.it/leg19/temi/aria.html

**Pesticidi**
- ISPRA, pesticidi nelle acque 2017-2018: https://www.isprambiente.gov.it/it/archivio/notizie-e-novita-normative/notizie-ispra/2020/12/su-426-sostanze-inquinanti-cercate-nelle-acque-trovate-299-insetticidi-quelle-piu-diffuse
- ISPRA-SNPA, dati 2021: https://certifico.com/ambiente/documenti-ambiente/documenti-ambiente-ispra/rapporto-nazionale-pesticidi-nelle-acque-dati-2021
- Fondo francese per le vittime dei pesticidi: https://www.techniques-ingenieur.fr/actualite/breves-afp/fonds-dindemnisation-des-victimes-de-pesticides-plus-de-1-000-demandes-en-2025-une-premiere-163271/

**Norme, sentenze, partecipazione**
- L. cost. 1/2022: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge.costituzionale:2022-02-11;1
- Corte costituzionale 105/2024: https://www.cortecostituzionale.it/scheda-pronuncia/2024/105
- CGUE C-626/22: https://curia.europa.eu/jcms/jcms/p1_4443799
- Corte EDU, Cannavacciuolo: https://www.commissariobonificadiscariche.governo.it/media/4lqp0y5l/cedu_judgment-cannavacciuolo-v-italy_30012025.pdf
- Terra dei fuochi (Il Post): https://www.ilpost.it/2025/03/19/terra-dei-fuochi-area-vasta-bonifiche/
- Corte EDU, KlimaSeniorinnen (HUDOC, collegamento da verificare): https://hudoc.echr.coe.int/eng?i=001-233206
- Cassazione SU 20381/2025: https://diritti-cedu.unipg.it/wp-content/uploads/2025/10/Cass.-Civ.-Ord.-Ss.-Uu.-21-luglio-2025-n.-20381.pdf
- CEDS, Giugliano (ERRC): https://www.errc.org/press-releases/european-committee-orders-italy-to-take-immediate-measures-to-protect-evicted-romani-families-in-giugliano-campania
- Relazione CNDP 2023: https://www.camera.it/temiap/2023/03/08/OCD177-6193.pdf
- Ecoscienza 2/2026, dibattito pubblico: https://www.arpae.it/it/ecoscienza/numeri-ecoscienza/anno-2026/numero-2-anno-2026/attualita/17-martello-ecos-02-2026.pdf
- L. 108/2001 (Aarhus): https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2001-03-16;108
- Spagna, RDL 4/2023: https://elderecho.com/impacto-prohibicion-trabajar-al-aire-libre-con-condiciones-meteorologicas-extremas
- Francia, décret 2025-482: https://conseil-etat.fr/avis-consultatifs/analyses-des-sections-consultatives/eclairage-decret-n-2025-482-du-27-mai-2025-proteger-la-sante-des-travailleurs-lors-des-episodes-de-canicule-des-mesures-renforcees-en-droit
- Galles, Future Generations Act: https://www.futuregenerations.wales/about-us/future-generations-act/
