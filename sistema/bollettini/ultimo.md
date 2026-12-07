# Bollettino GovernAI — 2026-12-07

*Generato automaticamente da `sistema/pipeline.py` alle 19:15. Fonti: Eurostat, ISTAT, MEF/RGS, Banca d'Italia e documenti ufficiali osservati.*

## 1. Cosa è cambiato nelle fonti

- Modalità di aggiornamento: **mirato**
- Dataset Eurostat aggiornati: nama_10_a10, nama_10_a10_e, nama_10_fcs, nama_10_gdp, nama_10_lp_ulc, namq_10_gdp
- File ufficiali aggiornati: 5
- Serie cambiate e archiviate in `dati/storico/`: 00c_pil_trimestrale, 01_produttivita_ora_i15, 03j_dipendenti_ore, 03j_redditi_lavoro_dipendente, 06e_oop_consumi, bm_01_produttivita_ora, pil_mld_eur
- Documenti nuovi sulle pagine osservate: 4
  - Gazzetta Ufficiale: http://www.gazzettaufficiale.it/eli/gu/2026/12/04/283/sg/html
  - Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/contratti/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-07&numeroGazzetta=140
  - Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/serie_generale/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-07&numeroGazzetta=285
  - Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/unione_europea/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-07&numeroGazzetta=96

## 2. Cruscotto

| | Indicatore | Periodo | Valore | Var. | Var. 12 periodi |
|---|---|---|---|---|---|
| ⚪ | Inflazione (HICP, % annua) | 2026-11 *(provv.)* | 5,60 % | +0,00 | +4,50 |
| 🔴 | Disoccupazione (%) | 2026-10 | 6,50 % | +0,10 | +0,80 |
| 🔴 | Disoccupazione under 25 (%) | 2026-10 | 21,80 % | +0,80 | +2,70 |
| 🔴 | Rendimento titoli decennali IT (%) | 2026-10 | 4,68 % | +0,32 | +1,24 |
| 🔴 | Spread IT-DE (punti base) | 2026-10 | 126,40 pb | +37,50 | +43,90 |
| 🔴 | PIL reale (% sul trimestre prec.) | 2026-Q3 | 0,10 % | -0,10 | -0,10 |
| 🔴 | Debito pubblico (% PIL, trimestrale) | 2026-Q2 *(provv.)* | 139,90 % PIL | +1,30 | +2,30 |
| 🟢 | Produzione industriale (2021=100) | 2026-09 | 94,10 indice | +1,10 | -0,10 |
| 🔴 | Fiducia dei consumatori (saldo) | 2026-11 | -24,90 saldo | -1,70 | -8,30 |
| 🔴 | Debito pubblico (% PIL, annuo) | 2025 | 136,70 % PIL | +2,40 | — |
| 🟢 | Saldo di bilancio (% PIL) | 2025 | -3,10 % PIL | +0,30 | — |
| 🟢 | Spesa per interessi (% PIL) | 2025 | 3,80 % PIL | -0,10 | — |
| 🟢 | NEET 15-29 (%) | 2025 | 13,30 % | -1,90 | — |
| 🔴 | Fecondità (figli per donna) | 2024 | 1,18  | -0,03 | — |

🟢 = variazione favorevole, 🔴 = sfavorevole rispetto all'osservazione precedente.

## 3. Allerte attive

- **inflazione_alta**: Inflazione sopra il 3%: i redditi reali scendono e i costi delle misure in euro nominali salgono. (valore 5,60 %, 2026-11)
  - Azione: Rivalutare le varianti a sostegno dei redditi (salario minimo, inclusione, casa, trasporti) e indicizzare i costi del programma.
  - Priorità: 02-C1, 02-C4, 04-P2, 04-P3; sospese: —
- **inflazione_in_salita**: Inflazione in forte aumento sull'anno precedente. (valore 5,60 %, 2026-11)
  - Azione: Verificare l'origine (energia, alimentari) e le misure su prezzo dell'energia.
  - Priorità: 02-C1, 03-P2, 01-P5; sospese: —
- **spread_in_salita**: Spread in aumento di oltre 30 punti base in un mese. (valore 126,40 pb, 2026-10)
  - Azione: Monitoraggio rafforzato; nessuna nuova spesa permanente finché non rientra.
  - Priorità: —; sospese: —
- **debito_in_salita**: Debito/PIL in aumento di oltre 1 punto in un trimestre. (valore 139,90 % PIL, 2026-Q2)
  - Azione: Applicare la regola FUT: nessuna variante finanziata a debito; rivedere la traiettoria della Difesa.
  - Priorità: —; sospese: 07-C5
- **disoccupazione_giovani_alta**: Disoccupazione giovanile sopra il 20%. (valore 21,80 %, 2026-10)
  - Azione: Dare priorità alle varianti piene su ITS, competenze e dispersione.
  - Priorità: 05-C4, 05-C2, 05-C1; sospese: —
- **fiducia_in_calo**: Fiducia dei consumatori in netto calo sull'anno. (valore -24,90 saldo, 2026-11)
  - Azione: Segnale di rischio per i consumi; valutare la tempistica delle coperture che pesano sui consumatori (IVA, accise).
  - Priorità: —; sospese: —

## 4. Programma del momento

Il programma di riferimento (tutte le coperture, nucleo robusto prima) costa **16,34 mld/anno**; il programma adattato al momento costa **16,63 mld/anno**. Entrambi sono finanziati senza deficit.

**Differenze rispetto al riferimento** (effetto delle allerte):

- 01-P14: PILOTA → esclusa
- 01-P28: PIENA → ZERO
- 01-P5: ESSENZIALE → PIENA
- 03-P2: ESSENZIALE → PIENA
- 03-P3: esclusa → ESSENZIALE
- 06-C4: PILOTA → esclusa
- 09-C2: PIENA → ZERO

**Cambiamenti rispetto al bollettino precedente:**

- 01-P28: PIENA → ZERO
- 01-P3: ESSENZIALE → PIENA
- 04-P14: esclusa → ZERO
- 07-C6: esclusa → PILOTA

Dettaglio: `programma/selezione_momento.md`.

## 5. Revisione AI richiesta

**4 compiti** per il livello AI (`sistema/stato/revisione_ai.json`):
- [documento_nuovo] Gazzetta Ufficiale: http://www.gazzettaufficiale.it/eli/gu/2026/12/04/283/sg/html → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/contratti/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-07&numeroGazzetta=140 → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/serie_generale/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-07&numeroGazzetta=285 → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/unione_europea/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-07&numeroGazzetta=96 → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.

## Registro tecnico

- sentinella: sentinella: mirato; Eurostat aggiornati 6, file 5, documenti nuovi 4, serie cambiate 7, errori 0
- doppio controllo: {'confermato': 7}; revisioni registrate: 54
- apprendimento: 193 KPI, stati {'manuale': 147, 'in osservazione': 46}, aree calibrate 0
- legislazione: archivio GU: 1166 atti, 1166 con testo; nuovi 27; testi scaricati 27; richieste 114; errori 0
- europa: europa: 1114 atti GU L in archivio, 341 negli ultimi 30 giorni; 146 direttive con termine (24 critiche, 10 alte); 85 infrazioni aperte; semestre: procedura per disavanzo eccessivo sospesa (raccomandazione del Consiglio del 10/07/2026); richieste 26
- giurisprudenza: pronunce citate: 81; verificate: 81; da controllare: []
- costituzione: 1 atti con forza di legge esaminati; con segnali alti 0
- consiglio: 139 previsioni, 0 verificate oggi, 24 verificate in totale
- verifica sedute: 3 attive, 1 confermate, 2 da riesaminare
- controlla.py: avvisi: 0  ->  bilancio.md
- decidi.py: -> esito.md, esito_proposte.csv
- ottimizza.py (riferimento): spesa 16.34  coperture 14.14  proposte 113/127  -> selezione_riferimento.md
- ottimizza.py (momento): spesa 16.63  coperture 14.16  proposte 112/127  -> selezione_momento.md

## 6. Nota del livello AI

Livello AI non eseguito: credenziali dell'API di Claude assenti (impostare la variabile d'ambiente ANTHROPIC_API_KEY).