# Bollettino GovernAI — 2026-12-17

*Generato automaticamente da `sistema/pipeline.py` alle 09:57. Fonti: Eurostat, ISTAT, MEF/RGS, Banca d'Italia e documenti ufficiali osservati.*

## 1. Cosa è cambiato nelle fonti

- Modalità di aggiornamento: **mirato**
- Dataset Eurostat aggiornati: aact_ali01, aact_eaa01, aact_eaa06, hlth_dh030, hlth_dhc140, hlth_dm050, hlth_dm110, hlth_dpe010, hlth_silc_02, hlth_silc_05, hlth_silc_08, hlth_silc_09, hlth_silc_10, hlth_silc_11, ilc_atst01, ilc_atst02, ilc_atst03, ilc_atst04, ilc_atst06, ilc_lvhe11, ilc_lvhe12, ilc_lvhe13, ilc_lvhe15, ilc_lvho02, ilc_lvps08, ilc_lvps09, ilc_lvps15, ilc_mddu05a, ilc_mddu05b, ilc_mddw01, ilc_mddw02, ilc_mddw04, ilc_mddw05, ilc_mded01, ilc_mded02, ilc_mdes01, ilc_mdes03, ilc_mdes06, ilc_mdes07, ilc_peps13n, ilc_scp20, nama_10_a10, nama_10_a10_e, nama_10_fcs, nama_10_gdp, nama_10_lp_ulc, namq_10_gdp, sdg_02_20, sts_inpr_m, tepsr_sp200
- File ufficiali aggiornati: 5
- Serie cambiate e archiviate in `dati/storico/`: 03f_inquinamento_rumore_poverta, 03f_inquinamento_rumore_urbanizzazione, 03g_inquinamento_zona_famiglie, 03g_inquinamento_zona_urbanizzazione, 03g_rumore_famiglie, 03i_reddito_agricolo_reale_ula, 03i_reddito_agricolo_vs_salari, 03j_reddito_agricolo_per_unita_lavoro, 03j_unita_lavoro_agricole, 06c_detrazione_sanitaria_fasce, 10h_carburanti_europa, 10h_carburanti_province, 10h_carburanti_regioni, 10h_carburanti_servito, 10h_carburanti_settimane, bm_01_produttivita_ora, bm_06_bisogni_cure_insoddisfatti
- Documenti nuovi sulle pagine osservate: 13
  - ISTAT - Home e comunicati: https://www.istat.it/comunicato-stampa/commercio-con-lestero-e-prezzi-allimport-ottobre-2026/
  - ISTAT - Home e comunicati: https://www.istat.it/comunicato-stampa/prezzi-al-consumo-novembre-2026/
  - ISTAT - Home e comunicati: https://www.istat.it/documenti/infografiche/
  - Corte dei conti: https://www.corteconti.it/HOME/Documenti/DettaglioDocumenti?Id=10e53327-7c8e-4a18-89c2-6bd924dbfbad
  - Corte dei conti: https://www.corteconti.it/HOME/Documenti/DettaglioDocumenti?Id=cb0bde76-f635-486c-82e5-7647963b68ea
  - Corte dei conti: https://www.corteconti.it/HOME/Documenti/DettaglioDocumenti?Id=f9f3acc7-5407-4a6e-bd84-73743254ea3c
  - Corte dei conti: https://www.corteconti.it/HOME/Documenti/DettaglioDocumenti?Id=fe9f5d46-7c58-40c7-8732-084d237fdff5
  - Gazzetta Ufficiale: http://www.gazzettaufficiale.it/eli/gu/2026/12/15/96/s4/html
  - Gazzetta Ufficiale: http://www.gazzettaufficiale.it/eli/id/2026/12/15/26G00248/sg
  - Gazzetta Ufficiale: http://www.gazzettaufficiale.it/eli/id/2026/12/15/26G00251/sg
  - Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/contratti/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-16&numeroGazzetta=144
  - Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/corte_costituzionale/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-16&numeroGazzetta=50
  - Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/serie_generale/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-16&numeroGazzetta=292
- Problemi: 03f_ambiente_redditi.py ERRORE: UnicodeEncodeError: 'charmap' codec can't encode character '\u2264' in position 250: character maps to <undefined>; 03i_agricoltura_redditi.py ERRORE: UnicodeEncodeError: 'charmap' codec can't encode character '\u2265' in position 229: character maps to <undefined>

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

**13 compiti** per il livello AI (`sistema/stato/revisione_ai.json`):
- [documento_nuovo] ISTAT - Home e comunicati: https://www.istat.it/comunicato-stampa/commercio-con-lestero-e-prezzi-allimport-ottobre-2026/ → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] ISTAT - Home e comunicati: https://www.istat.it/comunicato-stampa/prezzi-al-consumo-novembre-2026/ → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] ISTAT - Home e comunicati: https://www.istat.it/documenti/infografiche/ → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Corte dei conti: https://www.corteconti.it/HOME/Documenti/DettaglioDocumenti?Id=10e53327-7c8e-4a18-89c2-6bd924dbfbad → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Corte dei conti: https://www.corteconti.it/HOME/Documenti/DettaglioDocumenti?Id=cb0bde76-f635-486c-82e5-7647963b68ea → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Corte dei conti: https://www.corteconti.it/HOME/Documenti/DettaglioDocumenti?Id=f9f3acc7-5407-4a6e-bd84-73743254ea3c → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Corte dei conti: https://www.corteconti.it/HOME/Documenti/DettaglioDocumenti?Id=fe9f5d46-7c58-40c7-8732-084d237fdff5 → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Gazzetta Ufficiale: http://www.gazzettaufficiale.it/eli/gu/2026/12/15/96/s4/html → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Gazzetta Ufficiale: http://www.gazzettaufficiale.it/eli/id/2026/12/15/26G00248/sg → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Gazzetta Ufficiale: http://www.gazzettaufficiale.it/eli/id/2026/12/15/26G00251/sg → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/contratti/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-16&numeroGazzetta=144 → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/corte_costituzionale/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-16&numeroGazzetta=50 → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Gazzetta Ufficiale: https://www.gazzettaufficiale.it/gazzetta/serie_generale/caricaDettaglio/home?dataPubblicazioneGazzetta=2026-12-16&numeroGazzetta=292 → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.

## Registro tecnico

- sentinella: sentinella: mirato; Eurostat aggiornati 50, file 5, documenti nuovi 13, serie cambiate 17, errori 0
- doppio controllo: {'confermato': 7}; revisioni registrate: 69
- apprendimento: 193 KPI, stati {'manuale': 147, 'in osservazione': 46}, aree calibrate 0
- legislazione: archivio GU: 1302 atti, 1302 con testo; nuovi 26; testi scaricati 26; richieste 132; errori 0
- europa: europa: 1259 atti GU L in archivio, 381 negli ultimi 30 giorni; 149 direttive con termine (25 critiche, 11 alte); 85 infrazioni aperte; semestre: procedura per disavanzo eccessivo sospesa (raccomandazione del Consiglio del 10/07/2026); richieste 25
- costituzione: 0 atti con forza di legge esaminati; con segnali alti 0
- consiglio: 597 previsioni, 0 verificate oggi, 42 verificate in totale
- verifica sedute: 5 attive, 5 confermate, 0 da riesaminare
- controlla.py: avvisi: 0  ->  bilancio.md
- decidi.py: -> esito.md, esito_proposte.csv
- ottimizza.py (riferimento): spesa 16.34  coperture 14.14  proposte 113/127  -> selezione_riferimento.md
- ottimizza.py (momento): spesa 16.63  coperture 14.16  proposte 112/127  -> selezione_momento.md