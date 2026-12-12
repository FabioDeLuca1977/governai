# Bollettino GovernAI — 2026-12-12

*Generato automaticamente da `sistema/pipeline.py` alle 22:10. Fonti: Eurostat, ISTAT, MEF/RGS, Banca d'Italia e documenti ufficiali osservati.*

## 1. Cosa è cambiato nelle fonti

- Modalità di aggiornamento: **mirato**
- Dataset Eurostat aggiornati: crim_gen_reg, crim_off_cat, tepsr_wc310
- File ufficiali aggiornati: 4
- Serie cambiate e archiviate in `dati/storico/`: 10g_netto_reale_anni, 10g_netto_reale_governi, 10g_pressione_fiscale_voci, 10g_reddito_reale_famiglie, 10h_carburanti_europa, 10h_carburanti_province, 10h_carburanti_regioni, 10h_carburanti_servito, 10h_carburanti_settimane, 10h_prezzi_consumo_mensili, 11_omicidi_dal_1993_it, 11_omicidi_vittime_it, 11_quota_denunce, 11_reati_denunciati_it, 11_reati_europa, 11_reati_province, 11_sicurezza_bes, 12_voti_camera, 12_voti_camera_gruppi, 12_voti_camera_tipi
- Documenti nuovi sulle pagine osservate: 4
  - Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/parte_seconda/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-12&numeroGazzetta=143
  - Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/regioni/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-12&numeroGazzetta=48
  - Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/serie_generale/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-12&numeroGazzetta=289
  - EUR-Lex - Gazzetta ufficiale UE: https://eur-lex.europa.eu/statistics/statistics.html

## 2. Cruscotto

| | Indicatore | Periodo | Valore | Var. | Var. su un anno prima |
|---|---|---|---|---|---|
| ⚪ | Inflazione (HICP, % annua) | 2026-11 *(provv.)* | 5,60 % | +0,00 | +4,50 |
| 🔴 | Disoccupazione (%) | 2026-10 | 6,50 % | +0,10 | +0,80 |
| 🔴 | Disoccupazione under 25 (%) | 2026-10 | 21,80 % | +0,80 | +2,70 |
| 🟢 | Rendimento titoli decennali IT (%) | 2026-11 | 4,50 % | -0,18 | +1,04 |
| 🟢 | Spread IT-DE (punti base) | 2026-11 | 120,40 pb | -6,00 | +40,20 |
| 🔴 | PIL reale (% sul trimestre prec.) | 2026-Q3 | 0,10 % | -0,10 | -0,10 |
| 🔴 | Debito pubblico (% PIL, trimestrale) | 2026-Q2 *(provv.)* | 139,90 % PIL | +1,30 | +2,30 |
| 🟢 | Produzione industriale (2021=100) | 2026-10 | 94,40 indice | +0,20 | +1,00 |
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

**4 compiti** per il livello AI (`sistema/stato/revisione_ai.json`):
- [documento_nuovo] Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/parte_seconda/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-12&numeroGazzetta=143 → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/regioni/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-12&numeroGazzetta=48 → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/serie_generale/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-12&numeroGazzetta=289 → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] EUR-Lex - Gazzetta ufficiale UE: https://eur-lex.europa.eu/statistics/statistics.html → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.

## Registro tecnico

- sentinella: sentinella: mirato; Eurostat aggiornati 3, file 4, documenti nuovi 4, serie cambiate 20, errori 0
- doppio controllo: {'confermato': 7}; revisioni registrate: 69
- apprendimento: 193 KPI, stati {'manuale': 147, 'in osservazione': 46}, aree calibrate 0
- legislazione: archivio GU: 1234 atti, 1234 con testo; nuovi 12; testi scaricati 12; richieste 63; errori 0
- europa: europa: 1164 atti GU L in archivio, 349 negli ultimi 30 giorni; 146 direttive con termine (25 critiche, 9 alte); 85 infrazioni aperte; semestre: procedura per disavanzo eccessivo sospesa (raccomandazione del Consiglio del 10/07/2026); richieste 25
- costituzione: 0 atti con forza di legge esaminati; con segnali alti 0
- consiglio: 393 previsioni, 0 verificate oggi, 42 verificate in totale
- verifica sedute: 5 attive, 1 confermate, 4 da riesaminare; riesame accodato: 2026-12-12-riesame-2026-12-07-riesame-2026-11-08.md
- controlla.py: avvisi: 0  ->  bilancio.md
- decidi.py: -> esito.md, esito_proposte.csv
- ottimizza.py (riferimento): spesa 16.34  coperture 14.14  proposte 113/127  -> selezione_riferimento.md
- ottimizza.py (momento): spesa 16.63  coperture 14.16  proposte 112/127  -> selezione_momento.md

## 6. Nota del livello AI

Livello AI non eseguito: credenziali dell'API di Claude assenti (impostare la variabile d'ambiente ANTHROPIC_API_KEY).