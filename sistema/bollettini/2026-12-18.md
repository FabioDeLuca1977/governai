# Bollettino GovernAI — 2026-12-18

*Generato automaticamente da `sistema/pipeline.py` alle 12:43. Fonti: Eurostat, ISTAT, MEF/RGS, Banca d'Italia e documenti ufficiali osservati.*

## 1. Cosa è cambiato nelle fonti

- Modalità di aggiornamento: **mirato**
- Dataset Eurostat aggiornati: nama_10_a10, nama_10_a10_e, nama_10_fcs, nama_10_gdp, nama_10_lp_ulc, namq_10_gdp, nrg_ind_ren
- File ufficiali aggiornati: 3
- Serie cambiate e archiviate in `dati/storico/`: 03_quota_rinnovabili_red, bm_01_produttivita_ora, bm_03_rinnovabili_quota
- Documenti nuovi sulle pagine osservate: 7
  - ISTAT - Home e comunicati: https://www.istat.it/comunicato-stampa/dati-meteoclimatici-nelle-citta-anni-1971-2024/
  - ISTAT - Home e comunicati: https://www.istat.it/comunicato-stampa/fatturato-dellindustria-e-dei-servizi-ottobre-2026/
  - ISTAT - Home e comunicati: https://www.istat.it/comunicato-stampa/produzione-nelle-costruzioni-ottobre-2026/
  - ISTAT - Home e comunicati: https://www.istat.it/documenti/tavole-di-dati/
  - Corte dei conti: https://www.corteconti.it/HOME/Documenti/DettaglioDocumenti?Id=0f8b065e-7777-4d57-ace3-c1b7edb2adb3
  - Corte dei conti: https://www.corteconti.it/HOME/Documenti/DettaglioDocumenti?Id=da8b8221-0a69-4d17-bea4-0186f81d082d
  - Corte dei conti: https://www.corteconti.it/HOME/Documenti/DettaglioDocumenti?Id=e2548add-1251-451d-aac2-20e6946dea4f

## 2. Cruscotto

| | Indicatore | Periodo | Valore | Var. | Var. su un anno prima |
|---|---|---|---|---|---|
| ⚪ | Inflazione (HICP, % annua) | 2026-11 | 5,60 % | +0,00 | +4,50 |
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

**7 compiti** per il livello AI (`sistema/stato/revisione_ai.json`):
- [documento_nuovo] ISTAT - Home e comunicati: https://www.istat.it/comunicato-stampa/dati-meteoclimatici-nelle-citta-anni-1971-2024/ → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] ISTAT - Home e comunicati: https://www.istat.it/comunicato-stampa/fatturato-dellindustria-e-dei-servizi-ottobre-2026/ → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] ISTAT - Home e comunicati: https://www.istat.it/comunicato-stampa/produzione-nelle-costruzioni-ottobre-2026/ → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] ISTAT - Home e comunicati: https://www.istat.it/documenti/tavole-di-dati/ → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Corte dei conti: https://www.corteconti.it/HOME/Documenti/DettaglioDocumenti?Id=0f8b065e-7777-4d57-ace3-c1b7edb2adb3 → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Corte dei conti: https://www.corteconti.it/HOME/Documenti/DettaglioDocumenti?Id=da8b8221-0a69-4d17-bea4-0186f81d082d → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.
- [documento_nuovo] Corte dei conti: https://www.corteconti.it/HOME/Documenti/DettaglioDocumenti?Id=e2548add-1251-451d-aac2-20e6946dea4f → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.

## Registro tecnico

- sentinella: sentinella: mirato; Eurostat aggiornati 7, file 3, documenti nuovi 7, serie cambiate 3, errori 0
- doppio controllo: {'confermato': 7}; revisioni registrate: 69
- apprendimento: 193 KPI, stati {'manuale': 147, 'in osservazione': 46}, aree calibrate 0
- legislazione: archivio GU: 1332 atti, 1332 con testo; nuovi 0; testi scaricati 0; richieste 2; errori 0
- europa: europa: 1292 atti GU L in archivio, 404 negli ultimi 30 giorni; 148 direttive con termine (24 critiche, 11 alte); 85 infrazioni aperte; semestre: procedura per disavanzo eccessivo sospesa (raccomandazione del Consiglio del 10/07/2026); richieste 25
- costituzione: 0 atti con forza di legge esaminati; con segnali alti 0
- consiglio: 597 previsioni, 0 verificate oggi, 42 verificate in totale
- verifica sedute: 5 attive, 0 confermate, 5 da riesaminare; riesame accodato: 2026-12-18-riesame-2026-12-09-riesame-2026-11-08-3-sprechi-che-non-tornano.md
- controlla.py: avvisi: 0  ->  bilancio.md
- decidi.py: -> esito.md, esito_proposte.csv
- ottimizza.py (riferimento): spesa 16.34  coperture 14.14  proposte 113/127  -> selezione_riferimento.md
- ottimizza.py (momento): spesa 16.63  coperture 14.16  proposte 112/127  -> selezione_momento.md

## 6. Nota del livello AI (lunedì 21 dicembre 2026)

*Scritta dall'attività quotidiana di Claude, senza chiave API, sul bollettino più recente disponibile (18 dicembre): quello del 21 non era ancora stato generato.*

**Cosa è successo**

- Le cinque allerte sono le stesse del 18 dicembre: inflazione al 5,6%, debito al 139,9% del PIL, disoccupazione giovanile al 21,8%, fiducia dei consumatori a -24,9. Nessun ingresso e nessuna uscita.
- I sette documenti nuovi non cambiano fondi né coperture: tre comunicati Istat (clima nelle città, fatturato, costruzioni), una pagina indice, un controllo della Corte dei conti sul Programma Scuola e competenze 2021-27 (avvisi per 3,12 miliardi su 3,78 di dotazione) e due pronunce su piccoli Comuni umbri. Nessuna modifica registrata.
- Doppio controllo indipendente, quattro indicatori mai controllati prima, tutti concordi nella direzione. Spread: asta BTP a 10 anni al 4,33% (4,49% a ottobre, 3,44% un anno fa). PIL: per la Banca d'Italia l'attività estiva «avrebbe lievemente decelerato». Debito: 3.207 miliardi a giugno (+49 sul trimestre), 3.253 a ottobre. Produzione industriale: consumi elettrici industriali +0,3% sull'anno e -0,2% sul mese contro +1,0 e +0,2 dell'indicatore; sul mese il segno è opposto, ma entrambi sono vicini a zero e misurano cose diverse. Nessun controllo «diverso» sulla fonte originale.
- Seduta d'ufficio del Consiglio: 36 decisioni, 30 adottate e 6 rinviate, nessuna variante sale. Cinque mandati chiusi e cinque nuovi.

**Opzioni sostenibili per il momento**

1. Confermare le varianti in vigore: nessuna copertura è certificata e il margine di spesa è nullo.
2. Mettere al sicuro le tre norme che scadono il 31 dicembre (inversione contabile IVA, 1.350 contratti dell'Ufficio per il processo, continuità del trasporto locale), con un testo di riserva entro l'8 gennaio.
3. Ricalcolare coperture e costi sul testo approvato della legge di bilancio 2027, usando l'inflazione media attesa e non il 5,6% di novembre.
4. Sostegni ai redditi mirati e a termine, dentro le varianti già adottate e senza nuova spesa permanente.
5. Dare un mandato alle due procedure d'infrazione nuove (2026_2273 e 2026_2270), che oggi non ne hanno.

**Decisioni che spettano alle persone**

- Se adeguare ai prezzi l'Assegno di inclusione: è una scelta di valori, oggi senza proposta né copertura.
- Se seguire il motore, che con le allerte indica varianti più alte, o il Consiglio, che per la seconda settimana le tiene ferme.
- Approvare o respingere le 23 bozze di verifica delle notizie in attesa: sei schede restano «da riverificare» finché le bozze non sono decise.
