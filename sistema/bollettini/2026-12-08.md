# Bollettino GovernAI — 2026-12-08

*Generato automaticamente da `sistema/pipeline.py` alle 18:19. Fonti: Eurostat, ISTAT, MEF/RGS, Banca d'Italia e documenti ufficiali osservati.*

## 1. Cosa è cambiato nelle fonti

- Modalità di aggiornamento: **mirato**
- Dataset Eurostat aggiornati: irt_lt_mcby_m, rail_pa_total, rd_e_gerdfund, rd_e_gerdtot, sts_inpr_m
- File ufficiali aggiornati: 5
- Serie cambiate e archiviate in `dati/storico/`: 00c_debito_trimestrale, 00c_disoccupazione_mensile, 00c_fiducia_consumatori, 00c_inflazione_annua, 00c_pil_trimestrale, 00c_produzione_industriale, 04c_tassi_mutui, 04h_cifre_trascritte, 04h_incrocio_puntualita, 04h_investimenti_ferrovia_strada_it, 04h_investimenti_trasporti_ue, 04h_passeggeri_treno_ue, 04h_ponte_spostamento_fondi, 04h_puntualita_rfi, 05_controllo_documenti, 05_riepilogo_verifiche, 05_rs_gerd_finanziata_pa, 05_rs_gerd_settore, 10e_addizionali_capoluoghi, 10e_assegno_unico_2026, 10e_costo_rifiuti_capoluoghi, 10e_imu_capoluoghi, 10e_irap_regioni_2026, 10e_ocse_taxing_wages, 10e_premio_rcauto_province, 10e_rcauto_province
- Documenti nuovi sulle pagine osservate: 0

## 2. Cruscotto

| | Indicatore | Periodo | Valore | Var. | Var. su un anno prima |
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
| 🔴 | Debito pubblico (% PIL, annuo) | 2025 | 136,70 % PIL | +2,40 | +2,40 |
| 🟢 | Saldo di bilancio (% PIL) | 2025 | -3,10 % PIL | +0,30 | +0,30 |
| 🟢 | Spesa per interessi (% PIL) | 2025 | 3,80 % PIL | -0,10 | -0,10 |
| 🟢 | NEET 15-29 (%) | 2025 | 13,30 % | -1,90 | -1,90 |
| 🔴 | Fecondità (figli per donna) | 2024 | 1,18  | -0,03 | -0,03 |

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

- nessuno

Dettaglio: `programma/selezione_momento.md`.

## 5. Revisione AI richiesta

Nessuna revisione necessaria.

## Registro tecnico

- sentinella: sentinella: mirato; Eurostat aggiornati 5, file 5, documenti nuovi 0, serie cambiate 26, errori 0
- doppio controllo: {'confermato': 6, 'non_raggiungibile': 1}; revisioni registrate: 54
- apprendimento: 193 KPI, stati {'manuale': 147, 'in osservazione': 46}, aree calibrate 0
- legislazione: archivio GU: 1166 atti, 1166 con testo; nuovi 0; testi scaricati 0; richieste 2; errori 0
- europa: europa: 1122 atti GU L in archivio, 349 negli ultimi 30 giorni; 148 direttive con termine (24 critiche, 10 alte); 85 infrazioni aperte; semestre: procedura per disavanzo eccessivo sospesa (raccomandazione del Consiglio del 10/07/2026); richieste 26
- costituzione: 0 atti con forza di legge esaminati; con segnali alti 0
- consiglio: 178 previsioni, 0 verificate oggi, 24 verificate in totale
- verifica sedute: 4 attive, 0 confermate, 4 da riesaminare; riesame accodato: 2026-12-08-riesame-2026-11-08-2-servizi-che-rendono.md
- controlla.py: avvisi: 0  ->  bilancio.md
- decidi.py: -> esito.md, esito_proposte.csv
- ottimizza.py (riferimento): spesa 16.34  coperture 14.14  proposte 113/127  -> selezione_riferimento.md
- ottimizza.py (momento): spesa 16.63  coperture 14.16  proposte 112/127  -> selezione_momento.md