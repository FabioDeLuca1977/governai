# Bollettino GovernAI — 2026-12-04

*Generato automaticamente da `sistema/pipeline.py` alle 09:25. Fonti: Eurostat, ISTAT, MEF/RGS, Banca d'Italia e documenti ufficiali osservati.*

## 1. Cosa è cambiato nelle fonti

- Modalità di aggiornamento: **mirato**
- Dataset Eurostat aggiornati: irt_lt_mcby_m, namq_10_gdp, sts_inpr_m
- File ufficiali aggiornati: 39
- Serie cambiate e archiviate in `dati/storico/`: 06c_detrazione_sanitaria_fasce, 07d_posizione_giuridica_dettaglio, 07d_usciti_legge_199
- Documenti nuovi sulle pagine osservate: 10
  - UPB - Ufficio parlamentare di bilancio: https://www.upbilancio.it/it/nota-di-lavoro-n-2-2026-le-previsioni-ufficiali-di-finanza-pubblica-in-italia-unanalisi-retrospettiva-degli-errori-di-previsione-2000-2025/
  - Banca d'Italia - Finanza pubblica: https://www.bancaditalia.it/pubblicazioni/finanza-pubblica/index.html
  - ISTAT - Home e comunicati: https://www.istat.it/documenti/infografiche/
  - ISTAT - Home e comunicati: https://www.istat.it/evento/fifth-workshop-on-methodologies-for-official-statistics/
  - Corte dei conti: https://www.corteconti.it/HOME/Documenti/DettaglioDocumenti?Id=2e452966-f67a-4087-809a-486dd278fd55
  - Corte dei conti: https://www.corteconti.it/HOME/Documenti/DettaglioDocumenti?Id=dc3b1b59-f319-4285-88cb-07c892750403
  - Gazzetta Ufficiale: http://www.gazzettaufficiale.it/eli/id/2026/12/02/26G00236/sg
  - Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/parte_seconda/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-03&numeroGazzetta=140
  - Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/serie_generale/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-03&numeroGazzetta=282
  - Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/unione_europea/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-03&numeroGazzetta=95
- Problemi: 07b_giustizia_territori.py ERRORE: requests.exceptions.JSONDecodeError: Expecting value: line 1 column 1 (char 0); 07c_giustizia_accesso.py ERRORE: requests.exceptions.JSONDecodeError: Expecting value: line 1 column 1 (char 0); 07d_giustizia_carcere.py ERRORE: requests.exceptions.JSONDecodeError: Expecting value: line 1 column 1 (char 0); 09b_personale_rgs.py ERRORE: requests.exceptions.JSONDecodeError: Expecting value: line 1 column 1 (char 0); 09e_stanziamenti_non_spesi.py ERRORE: requests.exceptions.JSONDecodeError: Expecting value: line 1 column 1 (char 0)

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

Il programma di riferimento (tutte le coperture, nucleo robusto prima) costa **15,62 mld/anno**; il programma adattato al momento costa **15,71 mld/anno**. Entrambi sono finanziati senza deficit.

**Differenze rispetto al riferimento** (effetto delle allerte):

- 01-P15: PIENA → ZERO
- 01-P5: esclusa → PIENA
- 02-C1: ZERO → PIENA
- 05-C6: PIENA → ZERO
- 06-C8: PILOTA → esclusa
- 09-C5: PIENA → ESSENZIALE
- 09-C7: PIENA → ESSENZIALE

**Cambiamenti rispetto al bollettino precedente:**

- nessuno

Dettaglio: `programma/selezione_momento.md`.

## 5. Revisione AI richiesta

**10 compiti** per il livello AI (`sistema/stato/revisione_ai.json`):
- [documento_nuovo] UPB - Ufficio parlamentare di bilancio: https://www.upbilancio.it/it/nota-di-lavoro-n-2-2026-le-previsioni-ufficiali-di-finanza-pubblica-in-italia-unanalisi-retrospettiva-degli-errori-di-previsione-2000-2025/ → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Banca d'Italia - Finanza pubblica: https://www.bancaditalia.it/pubblicazioni/finanza-pubblica/index.html → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] ISTAT - Home e comunicati: https://www.istat.it/documenti/infografiche/ → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] ISTAT - Home e comunicati: https://www.istat.it/evento/fifth-workshop-on-methodologies-for-official-statistics/ → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Corte dei conti: https://www.corteconti.it/HOME/Documenti/DettaglioDocumenti?Id=2e452966-f67a-4087-809a-486dd278fd55 → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Corte dei conti: https://www.corteconti.it/HOME/Documenti/DettaglioDocumenti?Id=dc3b1b59-f319-4285-88cb-07c892750403 → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Gazzetta Ufficiale: http://www.gazzettaufficiale.it/eli/id/2026/12/02/26G00236/sg → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/parte_seconda/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-03&numeroGazzetta=140 → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/serie_generale/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-03&numeroGazzetta=282 → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/unione_europea/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-03&numeroGazzetta=95 → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.

## Registro tecnico

- sentinella: sentinella: mirato; Eurostat aggiornati 3, file 39, documenti nuovi 10, serie cambiate 3, errori 0
- apprendimento: 193 KPI, stati {'manuale': 147, 'in osservazione': 46}, aree calibrate 0
- legislazione: archivio GU: 1091 atti, 1091 con testo; nuovi 33; testi scaricati 33; richieste 177; errori 0
- europa: europa: 1105 atti GU L in archivio, 361 negli ultimi 30 giorni; 146 direttive con termine (24 critiche, 11 alte); 85 infrazioni aperte; semestre: procedura per disavanzo eccessivo sospesa (raccomandazione del Consiglio del 10/07/2026); richieste 27; ERRORI: cellar_semestre
- costituzione: 0 atti con forza di legge esaminati; con segnali alti 0
- consiglio: 95 previsioni, 0 verificate oggi, 24 verificate in totale
- verifica sedute: 2 attive, 0 confermate, 2 da riesaminare
- controlla.py: avvisi: 0  ->  bilancio.md
- decidi.py: -> esito.md, esito_proposte.csv
- ottimizza.py (riferimento): spesa 15.62  coperture 13.45  proposte 96/114  -> selezione_riferimento.md
- ottimizza.py (momento): spesa 15.71  coperture 13.55  proposte 96/114  -> selezione_momento.md