# Treni, Ponte sullo Stretto e controllo dei ponti: fonti e controlli incrociati

*Nota dell'8 dicembre 2026. Script: `dati/script/04h_ferrovie_ponti_opere.py`. Serie: `dati/serie/04h_*`.*

Ogni argomento della politica deve poggiare su dati scaricati, anche una singola opera. Per ogni fonte diciamo **chi la produce**, perché chi governa non deve essere l'unico a dare i numeri su se stesso:
- **G**: chi governa, o un'azienda che lo Stato controlla;
- **P**: il Parlamento;
- **I**: un ente pubblico indipendente;
- **X**: un ente internazionale o un soggetto terzo.

## Che cosa scarichiamo

| Serie | Fonte | Chi | Che cosa misura |
|---|---|---|---|
| 04h_investimenti_trasporti_ue | OCSE-ITF, Transport infrastructure investment and maintenance | X (numeri comunicati dai governi) | Investimenti e manutenzione di ferrovie e strade dal 2010: Italia, Francia, Germania, Spagna. Manutenzione solo per Italia e Francia |
| 04h_investimenti_ferrovia_strada_it | stessa fonte | X | L'Italia anno per anno e la quota della ferrovia sugli investimenti |
| 04h_passeggeri_treno_ue | Eurostat rail_pa_total | X | Passeggeri-km in treno dal 2004, quattro Paesi |
| 04h_puntualita_rfi | RFI (gruppo FS), consuntivo dell'anno passato | G | Treni in orario mese per mese, con due misure (vedi sotto) |
| 04h_ponte_spostamento_fondi | Normattiva, DL 32/2026 (art. 1, commi 8 e 17) | P | I fondi per il Ponte spostati dal 2026-2029 al 2030-2034 |
| 04h_cifre_trascritte | CIPESS, MIT, Corte dei conti, DL 32/2026, ANSFISA | G, P, I | Costo del Ponte, CUP, esito della Corte dei conti, ponti e viadotti contati da ANSFISA |

Cifre controllate a mano sull'originale l'8 dicembre 2026:
- costo del Ponte, 13,532 miliardi (esito CIPESS del 6 agosto 2025, p. 1);
- fondi spostati, 938, 718, 632 e 499 milioni dal 2026 al 2029, poi 26, 407, 857, 293 e 1.204 milioni dal 2030 al 2034 (Normattiva, DL 32/2026);
- debito RFI, 1.800 milioni nel 2026 e 1.000 nel 2027 (stesso decreto, comma 9);
- ponti e viadotti contati da ANSFISA, 8.199 sulle autostrade in concessione, 12.873 sulle strade ANAS e 21.072 in tutto, per 2.829 km (tabella 22, p. 89);
- tutti i dati RFI 2025 nelle tabelle.

## Controlli incrociati

| Che cosa | Chi governa | Chi controlla | Stato |
|---|---|---|---|
| Puntualità dei treni | RFI, «Puntualità RFI»: conta solo i ritardi causati dal gestore dei binari (G) | RFI, «Nessuna esclusione»: conta tutti i treni (G); ART, relazione annuale (I) | **Attivo**: 04h_incrocio_puntualita. Nel 2025 i treni a mercato sono all'80% con il primo metro e al 64,5% con il secondo; la sola alta velocità al 78,4% e al 63,3%. ART dà solo un grafico per i contratti regionali, da trascrivere |
| Fondi per il Ponte, anno per anno | Ragioneria, OpenBDAP, MIT capitolo 7190 (G) | Testo di legge su Normattiva e dossier della Camera n. 656/2 (P) | **Metà**: il testo di legge è scaricato. OpenBDAP è in manutenzione straordinaria (8 dic 2026), da collegare quando torna |
| Soldi davvero pagati per il Ponte | Rendiconto dello Stato, OpenBDAP (G) | Corte dei conti, Relazione sul rendiconto generale (I) | Da fare |
| Investimenti nelle ferrovie | Bilanci del gruppo FS (G) | OCSE-ITF (X) | Da fare: i perimetri sono diversi, e l'Italia ha una rottura di serie nel 2023 |
| Ponti e viadotti censiti | AINOP del MIT (G) | ANSFISA, relazione annuale (I) | **Metà**: ANSFISA è scaricato. AINOP e dati.mit.gov.it danno errore 503 (8 dic 2026) |

## Che cosa dicono già i dati (senza giudizio)

- **Ponte.**
  - Il CIPESS ha approvato il progetto il 6 agosto 2025.
  - La Corte dei conti ha ricusato il visto il 29 ottobre 2025.
  - Il DL 32/2026 rifà la procedura e sposta 2.787 milioni dal 2026-2029 al 2030-2034, senza cambiare il totale.
  - All'8 dicembre 2026 la società Stretto di Messina non annuncia una nuova delibera, la registrazione o l'avvio dei lavori. Le notizie di stampa più recenti restano «da verificare».
- **Puntualità.** La distanza tra le due misure di RFI è di 15,5 punti per l'alta velocità e di 30,6 per le merci. Gli obiettivi 2026 di RFI (77,3% per l'alta velocità) sono più bassi del risultato 2025 (80,05%).
- **Ponti.** ANSFISA scrive che non esiste una banca dati centralizzata delle opere. Le sue cifre coprono circa il 4% della rete stradale; il resto è di Comuni, Province e Regioni, che caricano AINOP solo in parte.

## Fonti non raggiungibili l'8 dicembre 2026

- **Catalogo OpenBDAP.** Risponde con una pagina di manutenzione invece del CSV. Riguarda anche gli script 00b, 07b, 07c, 07d e 09f, che devono controllare di aver ricevuto un CSV prima di leggerlo.
- **AINOP e dati.mit.gov.it.** Errore 503.
- **OpenCUP.** Il dettaglio dei progetti non è disponibile.
