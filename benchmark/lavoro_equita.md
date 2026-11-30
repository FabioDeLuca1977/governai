# Un lavoro più equo: dove abiti, quanto guadagni, chi sei

*Ricerca del 30 novembre 2026, chiesta da chi guida il progetto («un giro sul lavoro con lo stesso metodo» usato per giustizia, sanità, giovani, scuola, fisco e casa). Bozza scritta da agenti AI, non rivista da una persona.*

- **Approfondimenti con tutte le fonti:** `benchmark/lavoro_territori.md`, `benchmark/lavoro_salari.md`, `benchmark/lavoro_gruppi.md`.
- **Calcoli:** `dati/script/02e_lavoro_territori.py`, `02f_lavoro_salari.py`, `02g_lavoro_gruppi.py`; dati in `dati/serie/02e_*`, `02f_*`, `02g_*`.
- **Cosa non ripete:** il salario minimo contrattuale (02-C1), il nido e il congedo dei padri (02-C2), la disabilità (02-C5), le politiche attive (02-C9), i giovani (02-C10 e 02-C11).
- **Legenda:** [Fatto] con fonte; [Stima] GovernAI; [Valutazione].

## In breve

1. **I salari reali sono ancora sotto il 2019.** [Fatto, Eurostat e ISTAT]
   - Nel 2025 il salario reale per dipendente a tempo pieno è al 94,1% del 2019, contro 100 nella UE.
   - A settembre 2026 aspettano il rinnovo 2,5 milioni di dipendenti, in media 20 mesi nel privato. L'86% dei rinnovi 2020-2025 è arrivato in ritardo.
2. **La legge «Primo Maggio» (DL 62/2026) ha già fatto metà della proposta 02-C1.** [Fatto] Ha reso minimo obbligatorio nel privato il trattamento del contratto più rappresentativo e ha introdotto il codice del contratto in busta paga e un anticipo per i contratti scaduti. Mancano ancora:
   - i criteri sulla rappresentatività;
   - una soglia dove anche il contratto principale paga troppo poco;
   - più ispettori;
   - l'estensione esplicita agli appalti.

   02-C1 va aggiornata.
3. **La paga bassa dipende soprattutto dalle ore.** [Fatto]
   - La paga oraria bassa riguarda l'8,8% dei dipendenti (UE 14,7%).
   - Il part-time non è scelto nel 51% dei casi, contro il 18% nella UE.
   - Solo 9,4 dei 21 milioni di dipendenti lavorano tutto l'anno a tempo pieno.
   - È povero il 10,2% di chi lavora, il 16% tra chi è in part-time.
4. **Madri e donne del Sud.** [Fatto, Eurostat, ISTAT, INL]
   - Lavora il 58% delle madri con un figlio sotto i 6 anni, ma solo il 26% di quelle con la licenza media.
   - Nel 2025 si sono dimesse 40.628 madri.
   - In Campania, Sicilia e Calabria lavora meno del 38% delle donne tra 20 e 64 anni (UE 71%). In 27 province su 107 lavora meno della metà.
5. **Sicurezza e controlli.** [Fatto, INAIL, INL, Corte dei conti]
   - I nati all'estero sono il 23% dei morti sul lavoro (15% nel 2021).
   - Al Sud si denunciano più morti e molti meno infortuni lievi: probabilmente molti non vengono denunciati.
   - Le ispezioni trovano irregolarità nel 74% dei casi, ma gli ispettori calano e quasi 900 lavorano almeno in parte in ufficio.
6. **Stranieri.** [Fatto, Eurostat; test nel Veneto]
   - Il 60% dei laureati extra UE fa un lavoro che non richiede la laurea, contro il 19% degli italiani.
   - Il 26% degli stranieri che lavorano è povero.
   - In un test nel Veneto ha ricevuto risposta il 16% dei curriculum con nome italiano e il 5% di quelli con nome nordafricano.

## Le scelte di chi guida il progetto e le proposte

**Scelte:**
- l'anticipo automatico vale anche per i contratti già scaduti;
- gli sgravi sugli aumenti spettano solo a chi rinnova in tempo;
- per i genitori, il diritto a chiedere orari ridotti o flessibili, con rifiuto motivato;
- nelle gare e negli accreditamenti, tariffe che seguono i rinnovi;
- tirocini pagati almeno 500 euro da chi ospita, con limiti nei lavori non qualificati.

| Dove | Che cosa | Costo l'anno a regime |
|---|---|---|
| **02-C12 Contratti in tempo, appalti che pagano il contratto, tirocini che formano** (nuova) | Anticipo esteso ai contratti già scaduti; agevolazioni solo per i rinnovi puntuali; tariffe pubbliche che seguono i rinnovi e pagamento diretto dei lavoratori se la catena non paga; tirocini da 500 euro; mappa pubblica delle paghe | 0,11 mld |
| **02-C13 Lavoro alla pari** (nuova) | Orari per i genitori e conciliazione sulle dimissioni; divari di paga calcolati dall'INPS; controlli mirati più un campione casuale e test di discriminazione; patente a crediti sospesa dopo un infortunio mortale; titoli esteri riconosciuti in 90 giorni | 0,05 mld |
| **SF29** (nuova copertura) | Agevolazioni sugli aumenti dei nuovi rinnovi solo se arrivati entro 9 mesi | 0,02-0,08 mld, molto incerta |

## Che cosa resta da decidere o da verificare [Valutazione]

- **Aggiornare 02-C1 alla legge «Primo Maggio»** e scegliere la soglia oraria di garanzia: 9 euro nominali, oppure 10-10,5 euro, cioè i 9 euro del 2019 aggiornati.
- **Ispezioni in proporzione ai lavoratori o al rischio**, e regole comuni anche per Sicilia, Trento e Bolzano.
- **Paghe diverse per territorio**: oggi la contrattazione è nazionale.
- **Dati da acquisire:**
  - quanti dipendenti sono sotto 9 o 10 euro l'ora oggi;
  - la paga oraria per provincia (il servizio dati ISTAT non rispondeva);
  - gli ispettori per regione;
  - i rider e le finte partite IVA;
  - un test sulla discriminazione delle madri e per età.
