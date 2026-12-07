# Bollettino GovernAI — 2026-12-07

*Generato automaticamente da `sistema/pipeline.py` alle 09:06. Fonti: Eurostat, ISTAT, MEF/RGS, Banca d'Italia e documenti ufficiali osservati.*

## 1. Cosa è cambiato nelle fonti

- Modalità di aggiornamento: **mirato**
- Dataset Eurostat aggiornati: nessuno
- File ufficiali aggiornati: 8
- Serie cambiate e archiviate in `dati/storico/`: nessuna
- Documenti nuovi sulle pagine osservate: 0
- Problemi: 07c_giustizia_accesso.py ERRORE: requests.exceptions.JSONDecodeError: Expecting value: line 1 column 1 (char 0)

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

Non ricalcolato: nessun dato nuovo e nessuna nuova allerta.

## 5. Revisione AI richiesta

Nessuna revisione necessaria.

## Registro tecnico

- sentinella: sentinella: mirato; Eurostat aggiornati 0, file 8, documenti nuovi 0, serie cambiate 0, errori 0
- apprendimento: 193 KPI, stati {'manuale': 147, 'in osservazione': 46}, aree calibrate 0
- legislazione: archivio GU: 1139 atti, 1139 con testo; nuovi 0; testi scaricati 0; richieste 2; errori 0
- europa: europa: 1105 atti GU L in archivio, 332 negli ultimi 30 giorni; 145 direttive con termine (24 critiche, 10 alte); 85 infrazioni aperte; semestre: procedura per disavanzo eccessivo sospesa (raccomandazione del Consiglio del 10/07/2026); richieste 24
- giurisprudenza: pronunce citate: 81; verificate: 81; da controllare: []
- costituzione: 0 atti con forza di legge esaminati; con segnali alti 0
- consiglio: 95 previsioni, 0 verificate oggi, 24 verificate in totale
- verifica sedute: 2 attive, 0 confermate, 2 da riesaminare
- modelli non ricalcolati: nessun dato nuovo e nessuna nuova allerta
## 6. Nota del livello AI

**Cosa è successo.** Nessun documento ufficiale nuovo e nessun dato Eurostat aggiornato: non c'è alcuna modifica a fondi, coperture o conformità. Rispetto a lunedì scorso le allerte sono sei, non più cinque: si è aggiunta la disoccupazione giovanile sopra il 20% (21,8% a ottobre, +0,8 sul mese). Restano inflazione al 5,6%, spread in salita (126,4 punti base), debito al 139,9% del PIL e fiducia dei consumatori in calo; il PIL del terzo trimestre è a +0,1%. Sul fronte europeo, la direttiva (UE) 2024/1260 su recupero e confisca dei beni ha il termine scaduto il 23/11/2026 senza misure italiane notificate; la 2024/869 (piombo e diisocianati) resta in messa in mora con zero misure. Oggi il Consiglio ha tenuto la seduta a richiesta «Servizi che rendono»; in coda restano due domande e un riesame.

**Opzioni sostenibili per il momento.**
1. Giovani: dare priorità, dentro le coperture già individuate, alle varianti piene su ITS, competenze e dispersione (05-C4, 05-C2, 05-C1), come indica l'allerta nuova.
2. Redditi reali: preferire le misure regolatorie a costo zero (02-C1 e 03-P2 nella variante ZERO), che non consumano coperture con inflazione alta.
3. Conti: nessuna nuova spesa permanente finché lo spread non rientra; 07-C5 resta sospesa per la regola sul debito.
4. Obblighi UE: collegare il recepimento della direttiva 2024/1260 alle proposte 07-C2 e 07-C4 e dare una misura alla 2024/869: costo basso, sanzioni evitate.

**Decisioni che spettano alle persone.**
- Se trattare le allerte che durano da un mese come uno stato stabile, da rivedere nel riesame della seduta sui conti.
- Se dedicare una sessione alla coda del Consiglio, che l'attività quotidiana smaltisce una domanda al giorno.
- Se correggere lo script `07c_giustizia_accesso.py`, in errore da più di una settimana (oggi la fonte risponde con dati non leggibili).
