# Bollettino GovernAI — 2026-11-30

*Generato automaticamente da `sistema/pipeline.py` alle 09:37. Fonti: Eurostat, ISTAT, MEF/RGS, Banca d'Italia e documenti ufficiali osservati.*

## 1. Cosa è cambiato nelle fonti

- Modalità di aggiornamento: **mirato**
- Dataset Eurostat aggiornati: demo_pjanbroad, hlth_dh030, hlth_ehis_pa7e, hlth_ehis_un1i, hlth_hlye, hlth_rs_bdltc, hlth_sha11_hchf, hlth_silc_02, hlth_silc_05, hlth_silc_09, hlth_silc_10, hlth_silc_11
- File ufficiali aggiornati: 1
- Serie cambiate e archiviate in `dati/storico/`: 06b_mobilita_tipi_2025, 06b_mortalita_evitabile_it_ue, 06b_nsg_punteggi_regioni, 06b_pne_volumi_strutture, 06b_regioni_equita, 06b_standard_regioni, 06c_alpi, 06c_detrazione_sanitaria_fasce, 06c_detrazione_sanitaria_ventili, 06c_oms_protezione_finanziaria, 06c_oop_funzioni, 06c_regioni_accesso, 06c_rinuncia_ehis_2019, 06c_rinuncia_quintili, 06c_spesa_privata_erogatori, 06c_spese_fiscali_salute, 06c_ticket, 06d_accesso_prevenzione_consultori, 06d_adi_rsa_regioni, 06d_aiuti_anziani_pda, 06d_anni_vita_sana_65, 06d_cronici_istruzione, 06d_cronici_reddito, 06d_multimorbilita_istruzione, 06d_nascita_stranieri, 06d_posti_ltc_65piu, 06d_prevenzione_gruppi, 06d_rinuncia_disabilita, 06d_rinuncia_istat, 06d_rinuncia_reddito, 06d_salute_cattiva_istruzione, 06d_salute_cattiva_reddito, 06d_salute_mentale_quadro, 06d_salute_mentale_regioni, 06d_speranza_vita_istruzione, 06d_spesa_ltc_finanziamento
- Documenti nuovi sulle pagine osservate: 3
  - Corte dei conti: https://www.corteconti.it/HOME/Documenti/DettaglioDocumenti?Id=ce0c7573-2155-4d5a-ad07-1bdad72814dd
  - Gazzetta Ufficiale: http://www.gazzettaufficiale.it/eli/id/2026/11/27/26G00239/sg
  - Gazzetta Ufficiale: http://www.gazzettaufficiale.it/eli/id/2026/11/27/26G00242/sg

## 2. Cruscotto

| | Indicatore | Periodo | Valore | Var. | Var. 12 periodi |
|---|---|---|---|---|---|
| 🔴 | Inflazione (HICP, % annua) | 2026-10 | 5,60 % | +1,40 | +4,30 |
| 🔴 | Disoccupazione (%) | 2026-09 | 6,30 % | +0,10 | +0,40 |
| 🟢 | Disoccupazione under 25 (%) | 2026-09 | 19,90 % | -0,40 | -0,60 |
| 🔴 | Rendimento titoli decennali IT (%) | 2026-10 | 4,68 % | +0,32 | +1,24 |
| 🔴 | Spread IT-DE (punti base) | 2026-10 | 126,40 pb | +37,50 | +43,90 |
| 🔴 | PIL reale (% sul trimestre prec.) | 2026-Q3 | 0,00 % | -0,20 | -0,20 |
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

- **inflazione_alta**: Inflazione sopra il 3%: i redditi reali scendono e i costi delle misure in euro nominali salgono. (valore 5,60 %, 2026-10)
  - Azione: Rivalutare le varianti a sostegno dei redditi (salario minimo, inclusione, casa, trasporti) e indicizzare i costi del programma.
  - Priorità: 02-C1, 02-C4, 04-P2, 04-P3; sospese: —
- **inflazione_in_salita**: Inflazione in forte aumento sull'anno precedente. (valore 5,60 %, 2026-10)
  - Azione: Verificare l'origine (energia, alimentari) e le misure su prezzo dell'energia.
  - Priorità: 02-C1, 03-P2, 01-P5; sospese: —
- **spread_in_salita**: Spread in aumento di oltre 30 punti base in un mese. (valore 126,40 pb, 2026-10)
  - Azione: Monitoraggio rafforzato; nessuna nuova spesa permanente finché non rientra.
  - Priorità: —; sospese: —
- **debito_in_salita**: Debito/PIL in aumento di oltre 1 punto in un trimestre. (valore 139,90 % PIL, 2026-Q2)
  - Azione: Applicare la regola FUT: nessuna variante finanziata a debito; rivedere la traiettoria della Difesa.
  - Priorità: —; sospese: 07-C5
- **fiducia_in_calo**: Fiducia dei consumatori in netto calo sull'anno. (valore -24,90 saldo, 2026-11)
  - Azione: Segnale di rischio per i consumi; valutare la tempistica delle coperture che pesano sui consumatori (IVA, accise).
  - Priorità: —; sospese: —

## 4. Programma del momento

Il programma di riferimento (tutte le coperture, nucleo robusto prima) costa **14,00 mld/anno**; il programma adattato al momento costa **13,99 mld/anno**. Entrambi sono finanziati senza deficit.

**Differenze rispetto al riferimento** (effetto delle allerte):

- 02-C1: ZERO → PIENA
- 05-C5: PIENA → ESSENZIALE
- 05-C6: ESSENZIALE → ZERO
- 06-C9: ESSENZIALE → esclusa

**Cambiamenti rispetto al bollettino precedente:**

- 01-P6: PIENA → ESSENZIALE
- 02-C10: esclusa → ESSENZIALE
- 02-C11: esclusa → ESSENZIALE
- 03-P5: ESSENZIALE → esclusa
- 05-C5: PIENA → ESSENZIALE
- 05-C6: ESSENZIALE → ZERO
- 06-C12: esclusa → PIENA
- 06-C9: ESSENZIALE → esclusa

Dettaglio: `programma/selezione_momento.md`.

## 5. Revisione AI richiesta

**3 compiti** per il livello AI (`sistema/stato/revisione_ai.json`):
- [documento_nuovo] Corte dei conti: https://www.corteconti.it/HOME/Documenti/DettaglioDocumenti?Id=ce0c7573-2155-4d5a-ad07-1bdad72814dd → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Gazzetta Ufficiale: http://www.gazzettaufficiale.it/eli/id/2026/11/27/26G00239/sg → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Gazzetta Ufficiale: http://www.gazzettaufficiale.it/eli/id/2026/11/27/26G00242/sg → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.

## Registro tecnico

- sentinella: sentinella: mirato; Eurostat aggiornati 12, file 1, documenti nuovi 3, serie cambiate 36, errori 0
- apprendimento: 193 KPI, stati {'manuale': 147, 'in osservazione': 46}, aree calibrate 0
- legislazione: archivio GU: 968 atti, 968 con testo; nuovi 0; testi scaricati 0; richieste 2; errori 0
- europa: europa: 1033 atti GU L in archivio, 305 negli ultimi 30 giorni; 147 direttive con termine (24 critiche, 9 alte); 85 infrazioni aperte; semestre: procedura per disavanzo eccessivo sospesa (raccomandazione del Consiglio del 10/07/2026); richieste 24
- giurisprudenza: pronunce citate: 81; verificate: 81; da controllare: []
- costituzione: 0 atti con forza di legge esaminati; con segnali alti 0
- consiglio: 95 previsioni, 0 verificate oggi, 10 verificate in totale
- verifica sedute: 2 attive, 0 confermate, 2 da riesaminare
- controlla.py: avvisi: 0  ->  bilancio.md
- decidi.py: -> esito.md, esito_proposte.csv
- ottimizza.py (riferimento): spesa 14.00  coperture 11.91  proposte 90/104  -> selezione_riferimento.md
- ottimizza.py (momento): spesa 13.99  coperture 11.91  proposte 89/104  -> selezione_momento.md