# Bollettino GovernAI — 2026-12-28

*Generato automaticamente da `sistema/pipeline.py` alle 09:09. Fonti: Eurostat, ISTAT, MEF/RGS, Banca d'Italia e documenti ufficiali osservati.*

## 1. Cosa è cambiato nelle fonti

- Modalità di aggiornamento: **mirato**
- Dataset Eurostat aggiornati: nessuno
- File ufficiali aggiornati: 9
- Serie cambiate e archiviate in `dati/storico/`: 10h_carburanti_province, 10h_carburanti_regioni, 10h_carburanti_servito
- Documenti nuovi sulle pagine osservate: 1
  - Corte dei conti: https://www.corteconti.it/HOME/StampaMedia/ComunicatiStampa/DettaglioComunicati?Id=00cd186a-ff5a-4e03-8f5e-24ada90e4c26
- Problemi: 03f_ambiente_redditi.py ERRORE: UnicodeEncodeError: 'charmap' codec can't encode character '\u2264' in position 250: character maps to <undefined>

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

**1 compiti** per il livello AI (`sistema/stato/revisione_ai.json`):
- [documento_nuovo] Corte dei conti: https://www.corteconti.it/HOME/StampaMedia/ComunicatiStampa/DettaglioComunicati?Id=00cd186a-ff5a-4e03-8f5e-24ada90e4c26 → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.

## Registro tecnico

- sentinella: sentinella: mirato; Eurostat aggiornati 0, file 9, documenti nuovi 1, serie cambiate 3, errori 0
- doppio controllo: {'confermato': 7}; revisioni registrate: 69
- apprendimento: 193 KPI, stati {'manuale': 147, 'in osservazione': 46}, aree calibrate 0
- legislazione: archivio GU: 1467 atti, 1467 con testo; nuovi 0; testi scaricati 0; richieste 2; errori 0
- europa: europa: 1344 atti GU L in archivio, 311 negli ultimi 30 giorni; 147 direttive con termine (24 critiche, 12 alte); 85 infrazioni aperte; semestre: procedura per disavanzo eccessivo sospesa (raccomandazione del Consiglio del 10/07/2026); richieste 24
- giurisprudenza: pronunce citate: 81; verificate: 81; da controllare: []
- costituzione: 0 atti con forza di legge esaminati; con segnali alti 0
- consiglio: 984 previsioni, 0 verificate oggi, 42 verificate in totale
- verifica sedute: 6 attive, 1 confermate, 5 da riesaminare; riesame accodato: 2026-12-28-riesame-2026-12-23-riesame-2026-12-18-riesame-2026-12-08-riesame-2026-11-08-2-servizi-che-rendono.md
- controlla.py: avvisi: 0  ->  bilancio.md
- decidi.py: -> esito.md, esito_proposte.csv
- ottimizza.py (riferimento): spesa 16.34  coperture 14.14  proposte 113/127  -> selezione_riferimento.md
- ottimizza.py (momento): spesa 16.63  coperture 14.16  proposte 112/127  -> selezione_momento.md
## 6. Nota del livello AI

*Revisione del lunedì 28 dicembre 2026, scritta dal livello AI. È un consiglio: le decisioni spettano alle persone.*

**Cosa è successo**

- Le cinque allerte sono le stesse della settimana scorsa: inflazione al 5,6%, debito trimestrale al 139,9% del PIL, disoccupazione under 25 al 21,8%, fiducia dei consumatori a -24,9. Il programma del momento non è cambiato (16,63 miliardi l'anno, senza deficit).
- Unico documento nuovo: il comunicato n. 55 della Corte dei conti sulla finanza di Comuni, Province e Città metropolitane 2023-2025. Riscossioni da 50,2 a 56 miliardi, Comuni in squilibrio da 551 a 397. Non tocca capienze né gettiti del programma: nessuna modifica.
- Legge di bilancio 2027: non è nell'archivio della Gazzetta, fermo al n. 299 del 24 dicembre. Il voto finale del Senato è «da verificare».
- A tre giorni dal 31 dicembre il registro europeo segna ancora zero notifiche per i decreti su confisca, IVA digitale e qualità dell'aria.
- Controllo indipendente di quattro indicatori annui, mai controllati prima. Debito 2025: concorda (Banca d'Italia, 3.095,5 miliardi contro 2.966,9). Interessi: concorda (UPB 3,9% del PIL, stabile; indicatore 3,8%). Fecondità: concorda (nati CeDAP 370.577 nel 2024 contro 382.621). Deficit 2025: **diverge**. Il fabbisogno di cassa dello Stato è fermo (125,5 miliardi contro 125,1), mentre il deficit migliora di 0,3 punti. Dipende dalle definizioni: cassa e solo Stato contro competenza e tutte le Amministrazioni. Non è un errore del dato, ma il miglioramento del deficit non si vede nella cassa.
- Lo script `03f_ambiente_redditi.py` è in errore per un carattere che la console di Windows non sa scrivere: le serie restano quelle dell'ultimo scarico riuscito.

**Opzioni sostenibili per il momento**

1. Tenere ferme le varianti finché non c'è una copertura certificata: gli esperti confermano che lo spazio di bilancio è nullo.
2. Chiudere prima i mandati che scadono il 31 dicembre, a partire dalla continuità del trasporto locale, invece di aprirne di nuovi.
3. Controllare sul testo pubblicato della manovra 2027 le cifre che oggi vengono dalla stampa, prima di usarle nelle schede.
4. Aggiornare le schede pubbliche che mostrano ancora testi scartati dal Consiglio (01-P2, 02-C3, 03-P2, 04-P3).
5. Per i giovani, dare precedenza alle misure a costo basso già nel programma su ITS e competenze.

**Decisioni che spettano alle persone**

- Approvare o respingere le 26 bozze di verifica delle notizie in attesa: finché restano lì, la coda è ferma.
- Decidere se un riesame causato da una sola riga di configurazione debba convocare tutto il Consiglio.
- Scegliere una fonte indipendente migliore per il deficit, o dichiarare che il confronto con la cassa vale solo come contesto.
