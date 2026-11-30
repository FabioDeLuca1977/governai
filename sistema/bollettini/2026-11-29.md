# Bollettino GovernAI — 2026-11-29

*Generato automaticamente da `sistema/pipeline.py` alle 15:30. Fonti: Eurostat, ISTAT, MEF/RGS, Banca d'Italia e documenti ufficiali osservati.*

## 1. Cosa è cambiato nelle fonti

- Modalità di aggiornamento: **mirato**
- Dataset Eurostat aggiornati: demo_r_pjanaggr3, hlth_cd_asdr2, ilc_li01
- File ufficiali aggiornati: 1
- Serie cambiate e archiviate in `dati/storico/`: 07b_distretti, 07b_durata_civile_uffici, 07b_durata_penale_uffici, 07b_pendenze_arretrato_uffici, 07b_pinto_pagamenti, 07b_sintesi_territori, 07c_capitoli_bilancio, 07c_cepej, 07c_contributo_unificato, 07c_contributo_unificato_gettito, 07c_irpef_classi, 07c_mediazione_2025, 07c_patrocinio_civile, 07c_patrocinio_penale, 07c_scoreboard_2026, 07c_soglia_poverta, 07c_spese_difensori, 07d_area_penale_esterna, 07d_costo_carcere_comunita, 07d_disciplinari_ingiusta_detenzione, 07d_esiti_custodia_cautelare, 07d_indicatori_equita, 07d_ingressi_liberta, 07d_misure_cautelari_ingiusta_detenzione, 07d_pena_residua, 07d_popolazione_confronto, 07d_posizione_giuridica_dettaglio, 07d_posizione_giuridica_semestrale, 07d_rendiconto_riparazioni, 07d_space_confronto, 07d_suicidi_decessi, 07d_titolo_studio, 07d_usciti_legge_199, 07e_sla_soglie, 07e_sla_uffici, 09c_comuni_efficienza_classi, 09c_comuni_efficienza_funzioni, 09c_comuni_efficienza_regioni, 09d_appalti_offerta_unica_classi, 09d_appalti_offerta_unica_regioni, 09d_appalti_offerta_unica_totale, 09d_appalti_ribasso_per_offerte, 09e_stanziamenti_non_spesi_anni, 09e_stanziamenti_non_spesi_capitoli, 09e_stanziamenti_non_spesi_gruppi, 09f_opere_costi_varianti, 09f_opere_tempi, 09g_partecipate_tusp
- Documenti nuovi sulle pagine osservate: 0
- Problemi: 07c_giustizia_accesso.py ERRORE: ModuleNotFoundError: No module named 'pymupdf'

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

Il programma di riferimento (tutte le coperture, nucleo robusto prima) costa **14,06 mld/anno**; il programma adattato al momento costa **14,06 mld/anno**. Entrambi sono finanziati senza deficit.

**Differenze rispetto al riferimento** (effetto delle allerte):

- 02-C1: ZERO → PIENA
- 04-P7: PILOTA → esclusa
- 06-C9: PIENA → ESSENZIALE
- 07-C6: PIENA → ESSENZIALE

**Cambiamenti rispetto al bollettino precedente:**

- 01-P14: ESSENZIALE → esclusa
- 01-P6: ESSENZIALE → PIENA
- 04-P7: PILOTA → esclusa
- 06-C9: PIENA → ESSENZIALE
- 07-C8: esclusa → PIENA
- 07-C9: esclusa → PIENA
- 09-C13: esclusa → PIENA

Dettaglio: `programma/selezione_momento.md`.

## 5. Revisione AI richiesta

Nessuna revisione necessaria.

## Registro tecnico

- sentinella: sentinella: mirato; Eurostat aggiornati 3, file 1, documenti nuovi 0, serie cambiate 48, errori 0
- apprendimento: 193 KPI, stati {'manuale': 147, 'in osservazione': 46}, aree calibrate 0
- legislazione: archivio GU: 968 atti, 968 con testo; nuovi 0; testi scaricati 0; richieste 2; errori 0
- ERRORE europa: FileNotFoundError: [Errno 2] No such file or directory: '/home/runner/work/governai/governai/europa/archivio/testi/2026/32026H03925.txt'
- costituzione: 0 atti con forza di legge esaminati; con segnali alti 0
- consiglio: 95 previsioni, 0 verificate oggi, 10 verificate in totale
- verifica sedute: 2 attive, 0 confermate, 2 da riesaminare
- controlla.py: avvisi: 0  ->  bilancio.md
- decidi.py: -> esito.md, esito_proposte.csv
- ottimizza.py (riferimento): spesa 14.06  coperture 11.98  proposte 89/100  -> selezione_riferimento.md
- ottimizza.py (momento): spesa 14.06  coperture 11.98  proposte 88/100  -> selezione_momento.md

## 6. Nota del livello AI

*Revisione del lunedì 30/11/2026, scritta sul bollettino più recente (29/11).*

**Cosa è successo**

- Nessun documento ufficiale nuovo e nessuna revisione richiesta: capienze dei fondi, gettiti delle coperture e conformità giuridica restano invariati.
- Il quadro macro non cambia: inflazione al 5,6%, PIL fermo nel terzo trimestre, spread a 126 punti base (+37,5 in un mese), debito al 139,9% del PIL, fiducia dei consumatori a -24,9. Le cinque allerte durano da almeno quattro settimane.
- Sono state archiviate 48 serie, quasi tutte su giustizia, Comuni, appalti e opere: è lavoro di ricerca, non un cambio del momento. Anche i sette cambi di variante vengono dalle proposte nuove (07-C8, 07-C9, 09-C13), non dai dati.
- Il programma del momento costa 14,06 mld l'anno ed è finanziato senza deficit.
- Due problemi tecnici: lo script 07c non parte (manca il modulo `pymupdf`) e il modulo europa si ferma su un testo mancante, per la seconda settimana.

**Opzioni sostenibili per il momento**

1. Tenere 02-C1 in variante piena, come già fa il programma del momento: protegge i redditi reali senza usare coperture.
2. Non aggiungere spesa permanente finché lo spread non rientra, e tenere sospesa 07-C5.
3. A parità di saldo, far partire per ultime le coperture che pesano sui consumi (IVA, accise): la fiducia è in calo da un anno.
4. Dare precedenza alle misure regolatorie a costo basso, a partire dagli obblighi UE scaduti senza misura italiana (direttiva 2024/869 su piombo e diisocianati: costo da verificare).
5. Tenere il riesame della seduta sui conti dell'8/11, che la verifica quotidiana segnala da rifare.

**Decisioni che spettano alle persone**

- Se e quando convocare il Consiglio: quattro domande e un riesame aspettano dall'8-12/11.
- Se trattare le allerte che durano da un mese come stato stabile, rivedendo le soglie.
- Se collegare una proposta del programma alla direttiva 2024/869.
