# Trasporti più equi: dove abiti, quanto guadagni, chi sei

*Ricerca del 4 dicembre 2026, chiesta da chi guida il progetto («un giro sui trasporti con lo stesso metodo» usato per giustizia, sanità, giovani, scuola, fisco, casa, lavoro ed energia). Bozza scritta da agenti AI, non rivista da una persona.*

- **Approfondimenti con tutte le fonti:** `benchmark/trasporti_territori.md`, `benchmark/trasporti_redditi.md`, `benchmark/trasporti_gruppi.md`.
- **Calcoli:** `dati/script/04e_trasporti_territori.py`, `04f_trasporti_redditi.py`, `04g_trasporti_gruppi.py`; dati in `dati/serie/04e_*`, `04f_*`, `04g_*`.
- **Cosa non ripete:** il Fondo e l'abbonamento unico di 04-P3, le aree interne di 04-P6, le merci (04-P7, 04-P8, 04-P9), il leasing sociale dell'auto (`benchmark/energia_redditi.md`).
- **Legenda:** [Fatto] con fonte; [Stima] GovernAI; [Valutazione].

## In breve

1. **Il problema è il servizio, non il prezzo.** [Fatto, Eurostat, ISTAT]
   - Chi non usa il trasporto pubblico indica il costo solo nell'1,6% dei casi (UE 3,4%), gli orari nel 14,6%.
   - Nei capoluoghi del Mezzogiorno l'offerta è di 2.240 posti-km per abitante, al Nord di 5.979; in 19 capoluoghi è sotto 1.000.
   - Il 65% dei giovani a rischio di povertà arriva a scuola o al lavoro in meno di un'ora senza auto, contro l'81% nella UE.
2. **Auto obbligata.** [Fatto, Eurostat, Banca d'Italia, IVASS]
   - 701 auto ogni 1.000 abitanti (UE 578); il 24% ha almeno 20 anni.
   - Tra le famiglie più povere è senza auto il 39% al Nord e il 30% al Sud.
   - L'assicurazione dell'auto pesa il 2,8% del reddito a Napoli e l'1,2% a Milano.
3. **Treni e Fondo.** [Fatto, Legambiente, MIT-MEF, RFI]
   - Le ferrovie ex concesse hanno treni di 24-38 anni; in Sardegna la rete RFI non è elettrificata.
   - Il Fondo per bus e treni locali vale 5,34 miliardi, circa il 35% in meno in termini reali rispetto al 2009, e si ripartisce ancora per spesa storica. I costi standard da soli toglierebbero circa 300 milioni l'anno al Sud.
4. **Strade.** [Fatto, ISTAT-ACI, Eurostat]
   - 2.868 morti nel 2025; l'Italia è ventesima su 27 nella UE. Pedoni, ciclisti e due ruote sono più della metà dei morti.
   - Il 61% dei pedoni morti ha più di 65 anni.
5. **Chi resta a casa.** [Fatto, ISTAT, Eurostat, RFI]
   - Il 9,8% degli over 65 non riesce a uscire di casa (UE 4,4%).
   - L'80% delle persone con limitazioni non usa mai il trasporto pubblico; solo 457 stazioni si usano in autonomia.
   - Il 19,5% delle donne non esce di sera per paura.
6. **Soldi pubblici al contrario.** [Fatto, MASE, MEF] Le agevolazioni sulle auto aziendali valgono circa 1,6 miliardi l'anno, quelle per gli abbonamenti al trasporto pubblico circa 50 milioni.

## Le scelte di chi guida il progetto e le proposte

**Scelte:**
- prima il servizio, poi lo sconto;
- il Fondo ripartito per metà con i costi standard e per metà secondo il bisogno, con una perdita massima del 2% l'anno per regione;
- 30 all'ora come regola sulle strade locali dei centri abitati;
- multe legate al reddito solo per le infrazioni gravi, a parità di incassi totali;
- nello scenario intermedio, per mancanza di spazio, solo le regole di entrambe le proposte.

| Dove | Che cosa | Costo l'anno a regime |
|---|---|---|
| **04-P12 Trasporto che arriva** (nuova) | Servizio minimo nei 1.906 comuni lontani; 150 treni nuovi con i fondi europei; Fondo ripartito anche sul bisogno; metà abbonamento per ISEE fino a 20.000 dove il servizio c'è; tempi di accesso misurati | 0,45 mld (piena); nell'intermedio solo le regole |
| **04-P13 Strade che non uccidono e mezzi per tutti** (nuova) | 30 all'ora dove si vive; multe in quote legate al reddito per le infrazioni gravi; autovelox dove si muore; assistenza in stazione con 12 ore di preavviso; taxi sociale per anziani e disabilità grave; sera sicura; navette per i braccianti | 0,40 mld (piena); nell'intermedio solo le regole |

## Che cosa resta da decidere o da verificare [Valutazione]

- **Isole:** tariffe massime sui voli per la Sicilia o contributo ai residenti; nodo dei fondi per il collegamento stabile sullo Stretto.
- **Datori di lavoro:** obbligo o incentivo a pagare metà dell'abbonamento ai dipendenti, come in Francia.
- **Anziani al volante:** controlli di idoneità più frequenti o solo incentivi a lasciare la patente.
- **Dati da acquisire:**
  - tempi di accesso ai servizi con il trasporto pubblico, comune per comune;
  - spesa PNRR dei trasporti per regione;
  - autobus con pedana e contrassegni attivi;
  - il dato di Bologna sui 30 all'ora e quello sugli autovelox omologati, oggi solo dalla stampa.
