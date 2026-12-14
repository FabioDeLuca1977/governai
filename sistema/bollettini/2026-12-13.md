# Bollettino GovernAI — 2026-12-13

*Generato automaticamente da `sistema/pipeline.py` alle 21:33. Fonti: Eurostat, ISTAT, MEF/RGS, Banca d'Italia e documenti ufficiali osservati.*

## 1. Cosa è cambiato nelle fonti

- Modalità di aggiornamento: **mirato**
- Dataset Eurostat aggiornati: nessuno
- File ufficiali aggiornati: 3
- Serie cambiate e archiviate in `dati/storico/`: 12_voti_camera, 12_voti_camera_buchi, 12_voti_camera_gruppi, 12_voti_camera_tipi
- Documenti nuovi sulle pagine osservate: 1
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

**1 compiti** per il livello AI (`sistema/stato/revisione_ai.json`):
- [documento_nuovo] EUR-Lex - Gazzetta ufficiale UE: https://eur-lex.europa.eu/statistics/statistics.html → Leggere il documento; se cambia dati, stime o coperture usate dai dossier, aggiornare verifiche, registro/fondi.csv, programma/varianti o coperture_menu.

## Registro tecnico

- sentinella: sentinella: mirato; Eurostat aggiornati 0, file 3, documenti nuovi 1, serie cambiate 4, errori 0
- doppio controllo: {'confermato': 7}; revisioni registrate: 69
- apprendimento: 193 KPI, stati {'manuale': 147, 'in osservazione': 46}, aree calibrate 0
- legislazione: archivio GU: 1234 atti, 1234 con testo; nuovi 0; testi scaricati 0; richieste 2; errori 0
- europa: europa: 1164 atti GU L in archivio, 338 negli ultimi 30 giorni; 146 direttive con termine (25 critiche, 10 alte); 85 infrazioni aperte; semestre: procedura per disavanzo eccessivo sospesa (raccomandazione del Consiglio del 10/07/2026); richieste 25
- costituzione: 0 atti con forza di legge esaminati; con segnali alti 0
- consiglio: 432 previsioni, 0 verificate oggi, 42 verificate in totale
- verifica sedute: 5 attive, 2 confermate, 3 da riesaminare
- controlla.py: avvisi: 0  ->  bilancio.md
- decidi.py: -> esito.md, esito_proposte.csv
- ottimizza.py (riferimento): spesa 16.34  coperture 14.14  proposte 113/127  -> selezione_riferimento.md
- ottimizza.py (momento): spesa 16.63  coperture 14.16  proposte 112/127  -> selezione_momento.md

## 6. Nota del livello AI (lunedì 14 dicembre 2026)

*Scritta dall'attività quotidiana di Claude, senza chiave API, sul bollettino più recente disponibile (13 dicembre): quello del 14 non era ancora stato generato.*

**Cosa è successo**

- Le cinque allerte sono le stesse della settimana scorsa: inflazione al 5,6% (novembre, provvisorio), debito al 139,9% del PIL (+1,3 nel trimestre), disoccupazione giovanile al 21,8%, fiducia a -24,9. L'allerta sullo spread è rientrata (120,4 punti base, -6,0 sul mese), ma il livello resta 40 punti sopra un anno fa.
- Unico «documento nuovo»: la pagina delle statistiche di EUR-Lex. Non è un atto e non cambia dati, fondi o coperture: nessuna modifica.
- Europa: la direttiva (UE) 2024/2881 sulla qualità dell'aria è scaduta l'11 dicembre senza misure italiane notificate (collegata a 03-P8). La 2024/1260 sulla confisca risulta ancora senza notifica.
- Doppio controllo indipendente (4 indicatori). Rendimento decennale: concorda (asta del 27/11 al 4,33%, contro 4,49% a ottobre e 3,44% un anno prima). Inflazione: concorda nella direzione, ma l'indagine della Banca d'Italia si ferma a settembre e le imprese si aspettano il 2,6% a dodici mesi, molto sotto il 5,6% misurato: il dato di novembre va ricontrollato alla fonte. Disoccupazione, totale e giovanile: non disponibile, il report INPS si ferma a giugno e non ha tavole per età.
- Il Consiglio ha riesaminato la seduta «Idee dagli altri programmi»: impianto confermato, nessuna variante più costosa.

**Opzioni sostenibili per il momento** (senza deficit, dal programma del momento)

1. Tenere 02-C1 e 03-P2 nelle varianti indicate dalle allerte sui prezzi: proteggono i redditi reali con regole più che con spesa.
2. Dare precedenza a 05-C4, 05-C2 e 05-C1 (ITS, competenze, dispersione) finché la disoccupazione giovanile resta sopra il 20%.
3. Non salire di variante per il solo rientro dello spread: con il debito in aumento vale la regola FUT, e 07-C5 resta sospesa.
4. Chiudere a costo zero gli obblighi europei scaduti: notifica delle misure sulla confisca e avvio del recepimento sulla qualità dell'aria.

**Decisioni che spettano alle persone**

- Approvare o respingere le 21 bozze di verifica delle notizie in attesa, comprese le due di oggi.
- Decidere se il controllo indipendente sui giovani debba usare un'altra fonte, visto che il report INPS non ha il dettaglio per età.
- Decidere se togliere la pagina delle statistiche di EUR-Lex dalle pagine osservate.
- Valutare le due regole nuove adottate dal Consiglio (un mandato nuovo solo chiudendone uno; doppia cifra per le coperture non certificate).
