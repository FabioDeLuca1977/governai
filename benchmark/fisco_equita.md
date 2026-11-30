# Un fisco più equo: dove abiti, quanto guadagni, chi sei davanti al fisco

*Ricerca del 30 novembre 2026, chiesta da chi guida il progetto («un giro sul fisco con lo stesso metodo» usato per giustizia, sanità, giovani e scuola). Bozza scritta da agenti AI, non rivista da una persona.*

- **Approfondimenti con tutte le fonti:** `benchmark/fisco_territori.md`, `benchmark/fisco_aliquote.md`, `benchmark/fisco_amministrazione.md`.
- **Calcoli:** `dati/script/10b_fisco_territori.py`, `10c_fisco_aliquote.py`, `10d_fisco_amministrazione.py`.
- **Dati:** `dati/serie/10b_*`, `10c_*`, `10d_*`.
- **Perimetro:** non ripete ciò che il programma copre già. Restano fuori l'evasione (01-P3, 01-P10…P12), le detrazioni e la «gobba» tra 32.000 e 50.000 euro (01-P7…P9), il confronto tra fonti di reddito (`analisi/chi_paga/`) e i grandi patrimoni (01-P19…P25).
- **Legenda:** [Fatto] con fonte; [Stima] GovernAI; [Valutazione].

## In breve

1. **Ci sono punti in cui guadagnare di più fa perdere soldi.** [Stima, regole 2026]
   - Il genitore solo che lascia l'Assegno di inclusione per un lavoro tiene 842 euro su 9.500 guadagnati.
   - A 9.365 euro di stipendio le addizionali diventano dovute su tutto il reddito: si perdono 364 euro.
   - Quando il coniuge supera 2.840,51 euro di reddito la coppia perde 685 euro. La soglia è ferma dal 1995 e ha perso il 45% del valore reale.
   - Nelle addizionali comunali molte soglie di esenzione funzionano come scalini: a Milano un euro in più oltre 23.000 costa 184 euro.
2. **Il secondo percettore non è il problema principale.** [Fatto, OCSE 2025] Chi entra al lavoro in coppia paga il 16,8% di ciò che guadagna, contro il 28,4% della media OCSE. Le donne restano fuori dal lavoro per i servizi che mancano, non per le aliquote. Fanno eccezione i lavori molto piccoli e la fascia 35-44 mila euro.
3. **L'inflazione alza le tasse senza un voto.** [Fatto, UPB]
   - Tra il 2014 e il 2024 le riforme hanno tolto ai dipendenti il 3,0% del reddito in IRPEF e il drenaggio fiscale ne ha aggiunto il 3,6%.
   - Ha pagato di più il 4° decile.
   - Ogni 2 punti di inflazione valgono 3,3 miliardi in più.
4. **Le detrazioni non arrivano a chi ha poco.** [Fatto, MEF-DF e UPB]
   - 8,7 milioni di contribuenti hanno imposta zero.
   - Nel 2021 sono andati persi circa 0,5 miliardi di detrazioni del 19%, 0,15 delle quali per spese sanitarie.
5. **Lo stesso stipendio paga addizionali diverse fino a 2,75 volte, e chi abita dove i conti sono andati peggio paga di più.** [Stima su delibere MEF 2026]
   - Con 30.000 euro di stipendio si pagano tra 335 e 922 euro.
   - Molise e Puglia hanno alzato le aliquote per i disavanzi sanitari.
6. **Il catasto è fermo al 1988-89.** [Fatto, *Gli immobili in Italia 2026*]
   - Il valore IMU di una seconda casa è in media la metà del valore di mercato: il 69% in Molise, il 29% in Trentino-Alto Adige.
   - Dentro le città il prezzo tra centro e periferia varia fino a 3 volte.
   - I Comuni incassano il 78% dell'IMU dovuta, il 63% in Calabria.
7. **Davanti al fisco conta chi sei e dove abiti.** [Fatto, Corte dei conti e MEF]
   - **Appelli.** Un appello tributario dura 1.057 giorni nel Mezzogiorno e 798 nel Centro-Nord. Il 34,6% degli appelli è pendente da oltre due anni.
   - **Sospensioni.** Si decidono entro i 30 giorni di legge nel 6,7% dei casi.
   - **Spese di lite.** Quando vince il contribuente l'ufficio paga le spese meno spesso di quanto succede nel caso opposto: 58% contro 63% in primo grado, 42% contro 56% in appello.
   - **Controlli.** Il 36% degli accertamenti chiede meno di 516 euro, e un accertamento su tre verso le piccole imprese si chiude senza risposta.
   - **Debiti non riscossi.** Metà sono di 1,7 milioni di società, da cui lo Stato recupera il 7,6%.

## Le scelte di chi guida il progetto e le proposte

**Scelte:**
- due proposte nuove;
- per il coniuge a carico, un'uscita graduale;
- contro il drenaggio, indicizzare solo le soglie dei redditi bassi, con una tabella pubblica ogni anno;
- per il catasto, correggere subito le rendite più sbagliate, con l'abitazione principale sempre esente, invece di una riforma piena.

| Dove | Che cosa | Costo l'anno a regime |
|---|---|---|
| **01-P27 Fisco senza scalini** (nuova) | Addizionali con entrata graduale; somma esente continua; coniuge con uscita graduale; Assegno di inclusione con lavoro che conviene; detrazioni sanitarie anche per chi non paga IRPEF; tabella del drenaggio ogni anno; regola delle soglie per le nuove prestazioni; nella versione piena, indicizzazione automatica delle soglie dei redditi bassi | 0,45 mld (essenziale); 2,45 mld (piena, con un tetto di 2 mld all'indicizzazione; oltre decide la legge di bilancio) |
| **01-P28 Fisco che risponde, uguale ovunque** (nuova) | Tempi garantiti per rimborsi, sospensioni e appelli, pubblicati per regione; spese di lite alla pari e gratuito patrocinio per le liti piccole; squadre di giudici nelle corti più lente; lettere invece degli accertamenti piccoli e riscossione verso chi può pagare; revisione delle rendite più lontane dal mercato; IMU e TARI riscosse ovunque | 0,11 mld (piena); ai Comuni 0,3-0,8 mld di gettito, non contato |

## Che cosa resta da decidere o da verificare [Valutazione]

- **Chi paga i disavanzi sanitari.** Oggi le maggiorazioni dell'addizionale colpiscono anche i redditi bassi della regione. Si potrebbero limitare ai redditi oltre 28.000 euro, ma resta una scelta politica.
- **Rimborsabilità di tutte le detrazioni del 19%** per chi non paga IRPEF: costa fino a 0,5 miliardi.
- **Riforma piena del catasto a gettito invariato** (SF13): è la misura più equa e la più impopolare.
- **Dati che mancano:**
  - quante persone stanno vicino a ogni scalino (serve la microsimulazione del Dipartimento delle finanze);
  - il rapporto tra valore catastale e di mercato per provincia e zona;
  - gli esiti delle liti per tipo di contribuente;
  - la distribuzione dei tempi dei rimborsi;
  - chi ha aderito alle rottamazioni.
