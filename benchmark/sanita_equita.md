# Una sanità più equa: dove abiti, quanto guadagni, chi sei

*Ricerca del 29 novembre 2026, chiesta da chi guida il progetto («un giro sulla sanità con lo stesso metodo» usato per la giustizia). Bozza scritta da agenti AI, non rivista da una persona. Tre approfondimenti con tutte le fonti: `benchmark/sanita_territori.md`, `benchmark/sanita_accesso.md`, `benchmark/sanita_gruppi.md`. Calcoli: `dati/script/06b_sanita_territori.py`, `06c_sanita_accesso.py`, `06d_sanita_gruppi.py`; dati `dati/serie/06b_*`, `06c_*`, `06d_*`. Legenda: [Fatto] con fonte; [Stima] GovernAI; [Valutazione].*

## In breve

In media la sanità italiana va bene: la mortalità evitabile è tra le più basse d'Europa (160 ogni 100.000 abitanti contro 238 nell'Unione). Il problema è come è distribuita. Pesano tre disuguaglianze.

1. **Dove abiti e in quale ospedale finisci.** La mammografia nel programma pubblico raggiunge il 15% delle donne in Calabria e il 74% in Emilia-Romagna. Solo 5 Regioni su 21 superano 80 punti in tutte le aree dei livelli essenziali, e nessuna è al Sud. Chi vive in Calabria ha 52,6 anni attesi in buona salute, a Bolzano 67,9. Circa 30.000 pazienti l'anno sono operati di tumore in ospedali sotto le soglie di volume. Il Mezzogiorno paga 982 milioni netti l'anno ad altre Regioni per curarsi. [Fatto; Stima per i pazienti; mobilità da sintesi pubblicata dei dati Agenas, da riscontrare]
2. **Quanto guadagni.** Rinuncia alle cure il 4,4% del quinto più povero e lo 0,8% del più ricco: 5,5 volte, contro 2,6 nella media europea; per il dentista 8,6 volte. Ha spese «catastrofiche» il 27,5% delle famiglie più povere, e la prima causa è il dentista. Il ticket non ha un tetto annuo e l'esenzione per reddito dipende dall'età. La detrazione del 19% (4,9 miliardi) dà in media 38 euro a chi guadagna meno di 15.000 euro e 348 a chi supera 120.000. Le visite private dentro l'ospedale crescono del 53% in quattro anni, quelle pubbliche del 2,5%. [Fatto; Stima per la detrazione per reddito]
3. **Chi sei.** A 30 anni un uomo con la sola licenza media può attendersi 4,2 anni di vita in meno di un laureato. Il quinto più povero fa la mammografia nel 60% dei casi, il più ricco nell'80%. Una madre straniera su dieci fa il primo controllo dopo il terzo mese. Chi ha una disabilità grave rinuncia alle cure sei volte più spesso. Il 37% degli anziani non autosufficienti è aiutato da una badante pagata dalla famiglia, l'11,8% da un operatore pubblico. [Fatto]

## Che cosa fa già il programma, e che cosa cambia

Il programma aveva già nove proposte sulla sanità: tempi garantiti (06-C1), personale (06-C2), Case della Comunità (06-C3), non autosufficienza (06-C4), salute mentale (06-C5), prevenzione e farmaci (06-C6), assistenza domiciliare (06-C8), benessere a scuola (06-C9), burocrazia (06-C10). Mancavano il dentista, il ticket legato al reddito, la chiamata attiva di chi non viene, le soglie di volume degli ospedali, la mobilità e la misura delle disuguaglianze.

Scelte di chi guida il progetto: dentista di base per chi ha ISEE basso; esenzione dal ticket in base all'ISEE con un tetto annuo per famiglia; soglie di volume vincolanti per la chirurgia oncologica con il viaggio rimborsato; accordi tra Regioni per riportare a casa le cure semplici.

| Dove | Che cosa | Costo l'anno a regime |
|---|---|---|
| **06-C11 Sanità alla pari** (nuova) | Dentista di base per ISEE sotto 15.000 euro; esenzione dal ticket per ISEE a ogni età e tetto annuo per famiglia; chiamata attiva di cronici e di chi non fa gli screening; mediatori per le madri straniere; percorsi per le persone con disabilità | 1,15 mld (versione piena) |
| **06-C12 Carta della qualità della sanità** (nuova) | Piani di recupero sui livelli essenziali con potere sostitutivo solo sulla funzione; soglie di volume vincolanti e viaggio rimborsato; accordi per riportare le cure semplici; esiti degli ospedali in chiaro; rapporto annuale sulle disuguaglianze | 0,05 mld |
| **06-C1 Tempo garantito o rimborso** (modifica) | Indicatori che non si aggirano con la classe di priorità P: rinuncia per regione, verifica oltre il 50% di classe P, rapporto tra intramoenia e attività pubblica | quasi nullo |
| **06-C6 Prevenzione** (modifica) | Il fondo per la prevenzione si ripartisce in base al divario negli screening, con inviti a tutti e richiamo | dentro il fondo esistente |
| **Copertura SF06** (correzione) | La detrazione sanitaria decrescente tra 50.000 e 120.000 euro rende 0,28-0,40 mld, non 0,35-0,6 | -0,07 mld al minimo |

## Le scelte che restano aperte [Valutazione]

1. **Quanto pesare lo svantaggio nel riparto del Fondo sanitario.** Oggi lo 0,75% del Fondo (circa 1,1 miliardi) si ripartisce con un indice di deprivazione: alzarlo sposta risorse verso il Sud e le toglie a Lombardia, Veneto ed Emilia-Romagna.
2. **Le cure per le persone straniere senza permesso.** Uniformare le regole al livello delle Regioni più aperte, per esempio con il pediatra per i figli, o lasciare la scelta alle Regioni.
3. **Anziani del Sud: residenze o casa.** Nel Mezzogiorno ci sono tra 2,5 e 9 posti in residenza ogni 1.000 anziani, contro 21,8 di media italiana e 37 in Europa. Costruirne o puntare tutto su assistenza domiciliare e badanti regolari.
4. **Quanto collegare i dati sanitari a istruzione e ISEE.** Serve per misurare le disuguaglianze, ma va bilanciato con la riservatezza.

## Limiti

- I dati ospedale per ospedale del Programma nazionale esiti non si possono scaricare come file: i conteggi usano i totali del rapporto.
- I saldi di mobilità vengono da una sintesi pubblicata dei dati Agenas e vanno riscontrati sul portale.
- Nessun flusso sanitario registra il reddito: le disuguaglianze per reddito vengono da indagini campionarie (EU-SILC, EHIS 2019, PASSI).
- Il costo dell'esenzione dal ticket è incerto, perché non esiste un dato su quanto ticket pagano oggi le famiglie con ISEE basso.
- Una parte dei divari di salute dipende da reddito, istruzione e stili di vita, non dal servizio sanitario.
