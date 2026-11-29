# Giustizia: quanto dura a seconda di dove vivi

*Ricerca del 29 novembre 2026, chiesta da chi guida il progetto (analisi dell'equità della giustizia; sintesi in `benchmark/giustizia_equita.md`). Bozza scritta da un agente AI, non rivista da una persona.*

Nota di ricerca per l'area 07 (equità della giustizia, disuguaglianza territoriale). Novembre 2026.
Script: `dati/script/07b_giustizia_territori.py`. Serie: `dati/serie/07b_*.csv`, registro `dati/serie/_registro_07b.csv`.
Sintesi di tutti gli indicatori in `dati/serie/07b_sintesi_territori.csv`.

Legenda: **[Fatto]** = dato ufficiale o calcolo diretto sui dati ufficiali; **[Stima]** = calcolo con un'ipotesi dichiarata; **[Valutazione]** = giudizio.

## Fonti usate (tutte primarie e scaricabili)

| Sigla | Fonte | URL |
|---|---|---|
| SICID | Ministero della giustizia, DG Statistica: durata media effettiva dei procedimenti civili definiti, per tribunale (140) e corte d'appello (29), 2014-2025 | https://datiestatistiche.giustizia.it/cmsresources/cms/documents/Durata_SICID_20142025.xlsx (pagina: https://datiestatistiche.giustizia.it/page/it/durata-dei-procedimenti-civili) |
| PNRR | Ministero della giustizia, dataset del cruscotto PNRR: definiti, pendenti e «arretrato Pinto» per ufficio, 2019 - I semestre 2026 | https://datiestatistiche.giustizia.it/cmsresources/cms/documents/Monitoraggio_PNRR.xlsx (pagina: https://datiestatistiche.giustizia.it/it/pnrr.page) |
| PEN | Ministero della giustizia: durata media e classi di durata dei procedimenti penali per circondario e sezione, 2014-2025 | https://datiestatistiche.giustizia.it/cmsresources/cms/documents/Durata_penale_20142025.xlsx |
| BDAP | OpenBDAP-RGS, Rendiconto per capitolo 2017-2025 (cap. 1264 Giustizia, 1313 e 1312 MEF) | https://bdap-opendata.rgs.mef.gov.it/SpodCkanApi/api/3/action/package_search?q=rendiconto%20pubblicato%20elaborabile |
| INT | Risposta del Ministro della giustizia all'interrogazione Serracchiani e altri, 16/1/2026 | https://www.giustizia.it/cmsresources/cms/documents/interrogazione_serracchiani_e_altri_risposta_16gen2026.pdf |
| POP | Eurostat demo_r_pjanaggr3, residenti per provincia al 1/1/2025 | https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/demo_r_pjanaggr3 |

Il livello territoriale più fine è il **singolo tribunale (circondario)** per durate, pendenze e arretrato. Per la popolazione il livello più fine è il **distretto di corte d'appello**: il Ministero non pubblica la popolazione per circondario, quindi per i tribunali il peso è il numero di procedimenti.

## Numeri chiave

### Civile: la stessa causa dura fino a 8 volte di più
- **[Fatto]** Nel 2025 una causa civile ordinaria in tribunale (contratti, responsabilità, diritti reali e simili) è durata in media **315 giorni a Ferrara** e **2.542 giorni (quasi 7 anni) a Vallo della Lucania**: **8,1 volte** tanto. Fonte SICID, materia «Civile ordinario», 2025.
- **[Fatto]** Senza i casi estremi: il 10% delle cause chiuse nei tribunali più veloci dura al massimo **547 giorni**, il 10% chiuso nei più lenti almeno **1.452 giorni** (rapporto 2,7; percentili pesati con i procedimenti definiti). Media nazionale **928 giorni**. Fonte SICID.
- **[Fatto]** Grandi città, 2025: Torino 547 giorni, Milano 701, Firenze 701, Palermo 748, Roma 920, Napoli 1.023, Catania 1.226, Bari 1.285, Salerno 1.347, Cagliari 1.463, Messina 1.644. Fonte SICID.
- **[Fatto]** Mezzogiorno contro Centro-Nord (medie pesate dei tribunali): **1.166 contro 730 giorni nel 2025** (rapporto 1,60), **1.101 contro 695 nel 2019** (1,59). Il PNRR ha ridotto il disposition time, ma **non ha ridotto il divario**. Fonte SICID.
- **[Fatto]** **35 tribunali su 140** hanno una durata media del civile ordinario oltre 3 anni, cioè oltre il termine di ragionevole durata della legge Pinto per il primo grado. Fanno il **27% delle cause definite** in Italia e l'**89% di questi tribunali è nel Mezzogiorno**. Fonte SICID.
- **[Stima]** **9,9 milioni di persone (17% della popolazione)** vivono in distretti dove la causa civile ordinaria media in tribunale supera i 3 anni: Bari, Cagliari, Catania, Catanzaro, Messina, Perugia, Potenza e Salerno. Fonti SICID (durata distrettuale) e POP; le province sono attribuite ai distretti, con un errore di pochi decimi di punto sulle quote.
- **[Stima, indicatore grezzo]** Se si sommano le durate medie di tribunale e corte d'appello, 29,9 milioni di persone (51%) vivono in distretti dove i due gradi insieme superano i 5 anni (3 + 2, i termini Pinto). Il numero è gonfiato dalla corte d'appello di Venezia: lì la media è 2.131 giorni perché si stanno chiudendo cause vecchie. Va usato con cautela.
- **[Fatto]** Corti d'appello, civile ordinario 2025: si va da **313 giorni a Trieste** a **2.131 a Venezia**. Fonte SICID.
- **[Fatto]** Disposition time civile per tribunale nel 2025 (pendenti / definiti x 365, tutte le materie): 298 giorni al 10° percentile, 561 al 90°, 435 il valore nazionale. Fonte PNRR, ricalcolato. Il valore nazionale coincide con il dato della scheda 07-C1. L'indicatore sottostima il divario rispetto alla durata effettiva perché include materie rapide.

### Arretrato «Pinto» (pendenti oltre 3 anni in tribunale, oltre 2 anni in appello)
- **[Fatto]** Al 30/6/2026 l'arretrato Pinto civile è di **149.892 procedimenti nei tribunali** e **38.405 nelle corti d'appello**. Fonte PNRR.
- **[Fatto]** Il Mezzogiorno ha il **53% dei pendenti civili dei tribunali**, ma il **69% dell'arretrato Pinto**. Nelle corti d'appello le quote sono 59% e 62%. Fonte PNRR.
- **[Stima]** In proporzione agli abitanti, l'arretrato Pinto è di **64,7 procedimenti ogni 10.000 abitanti nel Mezzogiorno** e **15,4 nel Centro-Nord**, cioè **4,2 volte**. Picchi a Salerno (147), Messina (141), Potenza (123) e Catanzaro (108); minimi a Trento (4,6) e Torino (5,6). Fonti PNRR e POP.
- **[Fatto]** Dal 2019 al I semestre 2026 l'arretrato nei tribunali è sceso del **56%** (da 337.740 a 149.892). Nel Mezzogiorno è calato del 57% e nel Centro-Nord del 51%, ma la quota del Mezzogiorno resta quasi ferma (dal 72% al 69%). Fonte PNRR.
- **[Fatto]** **Dieci tribunali** concentrano il **41% dell'arretrato Pinto nazionale**: Roma, Bari, Cagliari, Messina, Santa Maria Capua Vetere, Vallo della Lucania, Catania, Nocera Inferiore, Salerno e Napoli. Fonte PNRR.
- **[Fatto]** In alcuni tribunali l'arretrato Pinto è una parte enorme di tutto ciò che è pendente: Vallo della Lucania 60%, Lagonegro 48%, Vibo Valentia 43%, Tempio Pausania 42%, Caltagirone 41%, Isernia 39%, Nocera Inferiore 38%. La media nazionale è 14%. Fonte PNRR.

### Penale
- **[Fatto]** Dibattimento monocratico (il processo penale più frequente), 2025: si va da **162 giorni ad Aosta** a **1.726 giorni a Lanusei**. Fonte PEN.
- **[Fatto]** Un processo monocratico su tre (**33%**) si è chiuso dopo oltre 2 anni. La quota è **43% nel Mezzogiorno** e **25% nel Centro-Nord**. Fonte PEN.
- **[Fatto]** In appello penale il **42%** dei processi si è chiuso dopo oltre 2 anni (il termine Pinto per l'appello) e il **30%** dopo oltre 3 anni (44% nel Mezzogiorno, 39% nel Centro-Nord). Nella sezione ordinaria le durate medie vanno da 157 giorni a Bolzano a 1.214 a Napoli. Fonte PEN.
- **[Fatto]** Disposition time penale per tribunale nel 2025: 169 giorni al 10° percentile, 480 al 90°, 312 il valore nazionale. Fonte PNRR, ricalcolato.

### Quanto paga lo Stato per la lentezza (legge Pinto)
- **[Fatto]** Indennizzi Pinto pagati dal Ministero della giustizia (cap. 1264, pagato in competenza più residui): **207,4 milioni nel 2025**, contro una media di **95 milioni l'anno nel 2017-2024**. Fonte BDAP.
- **[Fatto]** Riscontro: secondo il Ministro, nel 2025 il progetto PintoPaga ha liquidato **60.836 istanze arretrate per 121,3 milioni**, più **86,1 milioni di istanze correnti**, per un totale di **207,4 milioni**: lo stesso importo del Rendiconto. Fonte INT.
- **[Stima]** Un'istanza arretrata è costata in media circa **2.000 euro** (121,3 milioni / 60.836), compresi interessi e spese legali. Fonte INT.
- **[Fatto]** Dal 2017 al 2025 lo Stato ha pagato **1,49 miliardi** di indennizzi per la lentezza dei processi (cap. 1264 Giustizia più cap. 1313 MEF), in media 166 milioni l'anno. Il cap. 1313 copre la giustizia amministrativa, contabile e tributaria e anche le condanne della Corte europea dei diritti dell'uomo. Il cap. 1312 (errori giudiziari e ingiusta detenzione) è tenuto fuori perché non riguarda la lentezza. Fonte BDAP.
- **[Valutazione]** Il picco del 2025 non vuol dire che la giustizia sia peggiorata: lo Stato sta pagando debiti vecchi (decreti del 2015-2023). Il costo vero della lentezza di oggi si vedrà sui decreti futuri, e dipende dall'arretrato Pinto ancora pendente, che per il 69% è nel Mezzogiorno.

## Cosa i dati NON dicono
1. **La complessità delle cause.** La durata media non pesa la difficoltà: un tribunale con più cause complesse (societarie, appalti, grandi fallimenti) dura di più anche se lavora bene. Il confronto per materia («Civile ordinario») attenua il problema, ma non lo elimina.
2. **La durata dei definiti non è la durata delle cause in attesa.** Quando un ufficio chiude cause vecchie, la durata media dei definiti sale. Per questo 76 tribunali su 140 mostrano una durata media più alta nel 2025 che nel 2019, anche se il disposition time e l'arretrato sono scesi. Lo stesso effetto spiega la corte d'appello di Venezia. Durata e arretrato vanno letti insieme.
3. **Anomalie di registro.** Il disposition time di alcune sedi è poco credibile. Per esempio il tribunale di Trieste ha 14.173 pendenti per 3.252 definiti, mentre la durata effettiva è di 940 giorni. Per questo nella sintesi si usano i percentili e non i minimi o i massimi.
4. **La popolazione per tribunale.** Non è pubblicata, quindi le quote di popolazione sono a livello di distretto, con le province attribuite ai distretti. Alcuni circondari superano i confini provinciali (es. Lagonegro).
5. **La geografia dei pagamenti Pinto.** Il Ministero non pubblica in open data gli indennizzi per corte d'appello. Inoltre il ricorso Pinto si presenta alla corte d'appello di un distretto vicino (art. 3, l. 89/2001), quindi il luogo del pagamento non coincide con il luogo della lentezza. Il legame tra arretrato e indennizzi si può solo stimare.
6. **Le cause della lentezza.** Qui non ci sono le scoperture di organico di magistrati e personale per ufficio (CSM e Ministero) né il carico per magistrato. Senza questi dati non si può dire se un tribunale è lento perché è sotto organico, perché riceve troppe cause o per come è organizzato.
7. **Il confronto internazionale** (CEPEJ, EU Justice Scoreboard) non è stato rifatto qui: le serie `07c_cepej` e `07c_scoreboard_2026` esistono già nel repository.

## Azioni candidate per rendere la giustizia più uguale tra territori

1. **Assegnare il personale dell'Ufficio per il processo in base all'arretrato Pinto, non alla mediana del disposition time** (variante di 07-C1). La 07-C1 assegna i 4.500 addetti stabilizzati «ai tribunali sopra la mediana». Proposta: assegnare in proporzione all'arretrato Pinto per abitante, con priorità ai 35 tribunali dove la causa civile ordinaria supera i 3 anni e ai 10 tribunali che hanno il 41% dell'arretrato.
   - Costo: nessun costo aggiuntivo rispetto a 07-C1 (circa 70.000 euro l'anno per addetto: 0,32 miliardi / 4.500, dalla scheda) **[Stima]**.
   - Obiettivo misurabile: portare il Mezzogiorno da 64,7 a 30 procedimenti in arretrato ogni 10.000 abitanti entro la legislatura. Servirebbero circa 69.000 procedimenti in meno rispetto ai 127.757 attuali (tribunali più corti d'appello), mentre per arrivare al livello del Centro-Nord ne servirebbero circa 97.000 **[Stima]**.
   - **[Valutazione]** È il modo più diretto di trasformare un costo nazionale (gli indennizzi Pinto) in una spesa dove serve.
2. **Task force di magistrati e applicazioni a distanza sui dieci tribunali con più arretrato**, con obiettivi trimestrali pubblici.
   - Risparmio potenziale: ogni 10.000 procedimenti ultratriennali chiusi prima che maturino un indennizzo evitano fino a circa 20 milioni di euro (10.000 per 2.000 euro, l'importo medio di un'istanza del 2025). L'ipotesi è un'istanza per procedimento: sovrastima se non tutti fanno ricorso, sottostima se le parti sono più di una **[Stima]**.
   - Ordine di grandezza: se tutto l'arretrato attuale (188.000 procedimenti) generasse istanze, il debito potenziale sarebbe di circa 0,4 miliardi **[Stima, tetto massimo]**.
3. **Pagare gli indennizzi Pinto in tempo, per non pagarli due volte.** Il Ministro riconosce che i ritardi di pagamento producono ricorsi in ottemperanza al TAR, commissari ad acta, interessi e spese legali duplicate (fonte INT). Proposta: tempo massimo di pagamento di 6 mesi dal decreto, fondo in competenza adeguato (nel 2025 sono serviti 221 milioni di stanziamento contro 122-145 nel 2021-2024; fonte BDAP) e pagamento telematico generalizzato.
   - Risparmio: una parte degli oneri accessori. Non è quantificabile con i dati pubblici; la Corte dei conti e il Ministero dovrebbero pubblicare la quota di interessi e spese sul cap. 1264 **[Valutazione]**.
4. **Trasparenza per tribunale e revisione mirata della geografia giudiziaria.**
   - Un cruscotto pubblico trimestrale con durata effettiva, arretrato Pinto e organico coperto per ogni tribunale, più gli indennizzi Pinto pagati per corte d'appello. I dati esistono già: il costo è quasi nullo **[Valutazione]**.
   - Valutare l'accorpamento o il rafforzamento dei tribunali piccoli e cronicamente lenti, dove l'arretrato è il 40-60% dei pendenti (Vallo della Lucania, Lagonegro, Vibo Valentia, Tempio Pausania, Caltagirone, Isernia). La scelta tra accorpare (meno sedi, più specializzazione) e rafforzare (prossimità) è politica e va lasciata a una decisione esplicita **[Valutazione]**.
