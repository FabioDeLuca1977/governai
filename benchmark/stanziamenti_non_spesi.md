# Soldi stanziati e non spesi: c'è un tesoro nascosto nel bilancio dello Stato?

*Ricerca del 29 novembre 2026, chiesta da chi guida il progetto (terzo metodo per trovare le inefficienze: «soldi stanziati e non spesi»). Bozza scritta da un agente AI, non rivista da una persona. Calcolo: `dati/script/09e_stanziamenti_non_spesi.py`; dati: `dati/serie/09e_stanziamenti_non_spesi_*.csv`. Legenda: [Fatto] con fonte; [Stima] GovernAI; [Valutazione].*

## In breve

- **La risposta è no.** Ogni anno lo Stato lascia senza impegno tra 32 e 40 miliardi di stanziamenti (economie di competenza, titoli I e II: 39,9 mld nel 2023, 31,9 nel 2024, 38,6 nel 2025). Ma quasi tutto è **margine voluto**, non spreco. [Fatto: OpenBDAP-RGS, Rendiconto per capitolo]
- **I capitoli che non spendono da tre anni** (almeno metà dello stanziamento inutilizzata nel 2023, 2024 e 2025, con almeno 5 milioni l'anno) sono 53, con 10,7 miliardi l'anno di economie:
  - **8,2 mld** sono fondi tecnici e di riserva: il fondo di riserva, la scorta per gli interessi sul debito, le anticipazioni di tesoreria all'INPS, i fondi da ripartire. Servono proprio a non essere spesi tutti;
  - **2,4 mld** sono diritti e spese su domanda: cassa integrazione, indennizzi, rimborsi. Se le domande sono meno del previsto il denaro resta, ma lo stanziamento deve coprire anche gli anni peggiori;
  - **0,1 mld** sono programmi e interventi veri e propri (0,5 mld se si abbassa la soglia al 30%). [Fatto per i numeri; Valutazione per i gruppi, assegnati in base al nome del capitolo]
- **Non migliora il deficit.** Le economie sono soldi già non spesi: tagliarli libera spazio nel bilancio per spendere altrove, ma il deficit migliora solo per la parte che le previsioni contavano come spesa. Il progetto lo aveva già scritto nella revisione delle coperture (`dati/script/00b_bilancio.py`). [Valutazione]
- **Dove i soldi restano fermi, spesso il problema è non riuscire a spendere.** Tra i programmi che non spendono ci sono il fondo per le donne vittime di violenza, quello per i lavoratori esposti all'amianto e l'assistenza tecnica PNRR ai piccoli Comuni. Lì la soluzione non è tagliare ma far arrivare il denaro a chi ne ha diritto. [Valutazione]

## Il vero problema: gli investimenti che non partono

A fine 2025 i residui in conto capitale, cioè soldi per investimenti stanziati negli anni passati e non ancora pagati, erano **135,4 miliardi**. Nel 2025 lo Stato ne ha pagati solo **28,2**, circa un quinto di quelli che aveva all'inizio dell'anno (137,9). [Fatto: OpenBDAP-RGS, Rendiconto 2025]

Non è un risparmio possibile, perché sono investimenti già decisi che arrivano in ritardo. È un costo nascosto: scuole, strade e ospedali che arrivano anni dopo. Il programma lo affronta con le squadre tecniche per i piccoli enti (09-C3), con l'istruttoria assistita dei bandi (09-C10) e con la regola sugli incentivi che non spendono (copertura RA20). [Fatto: schede del programma]

## Che cosa si può fare, in concreto [Valutazione]

1. **Previsioni più realistiche per le spese su domanda.** Stanziare quanto serve davvero, con un fondo comune di riserva per gli anni peggiori invece di tanti margini sparsi nei singoli capitoli. È trasparenza, non risparmio.
2. **Per i programmi che non spendono da tre anni**, una scelta esplicita in legge di bilancio: chiudere il programma se non serve più, oppure cambiare il modo di erogarlo se serve ma i soldi non arrivano. È la stessa logica della copertura RA20 (incentivi che pagano meno del 20% per due anni), da estendere a tutti i programmi. Vale poco (0,1-0,5 mld), ma rende il bilancio più onesto.
3. **Il risparmio vero si cerca altrove:** negli enti che spendono più dei simili (09-C13), nelle gare senza concorrenza (08-P7), nelle funzioni che non servono più (09-C12) e negli sconti fiscali senza effetto.

## Fonti

- OpenBDAP-RGS, «Rendiconto Pubblicato Elaborabile Spese Capitolo», esercizi 2023, 2024 e 2025 (dati aperti della Ragioneria generale dello Stato), https://bdap-opendata.rgs.mef.gov.it
- Camera dei deputati, Dossier BI0295 sul Rendiconto 2025 (residui passivi totali 197,2 mld, di cui 113,6 di stanziamento), già nel progetto (`dati/script/00b_bilancio.py`).
