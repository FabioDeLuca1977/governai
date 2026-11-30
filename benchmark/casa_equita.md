# Una casa più equa: dove abiti, quanto guadagni, chi sei

*Ricerca del 30 novembre 2026, chiesta da chi guida il progetto («un giro sulla casa con lo stesso metodo» usato per giustizia, sanità, giovani, scuola e fisco). Bozza scritta da agenti AI, non rivista da una persona.*

- **Approfondimenti con tutte le fonti:** `benchmark/casa_territori.md`, `benchmark/casa_redditi.md`, `benchmark/casa_gruppi.md`.
- **Calcoli:** `dati/script/04b_casa_territori.py`, `04c_casa_redditi.py`, `04d_casa_gruppi.py`; dati `dati/serie/04b_*`, `04c_*`, `04d_*`.
- **Cosa non ripete:** il recupero degli alloggi popolari vuoti e le agenzie sociali per l'affitto (04-P2), Housing First (02-C7), le comunità abitative per anziani, il catasto (`fisco_territori.md`).
- **Legenda:** [Fatto] con fonte; [Stima] GovernAI; [Valutazione].

## In breve

1. **I soldi pubblici per la casa vanno a chi ha di più.** [Stima su Rapporto spese fiscali 2025 e dichiarazioni 2024]
   - Le agevolazioni fiscali per la casa valgono circa 55 miliardi l'anno: il 60% va al 20% più ricco dei contribuenti, l'8% al 40% più povero.
   - Anche senza i bonus edilizi la metà va al quinto più ricco.
   - La cedolare secca va per l'87% al quinto più ricco.
   - Il fondo per l'affitto aveva 330 milioni nel 2022 ed è a zero dal 2023.
2. **Chi è povero e in affitto non ce la fa.** [Fatto, Eurostat; Stima, Banca d'Italia]
   - Il 20,6% delle famiglie del quinto più povero spende oltre il 40% del reddito per la casa; negli altri quinti è al massimo il 3%.
   - Circa 527.000 famiglie povere in affitto pagano di solo canone più del 40% del reddito.
   - Nel 2025 gli sfratti emessi sono stati 37.122, il 72% per morosità.
3. **Nelle grandi città l'affitto è scappato dai redditi.** [Stima su OMI e MEF]
   - Un appartamento di 60 m² costa il 48% del reddito mediano a Milano, il 41% a Firenze, il 40% a Roma e il 37% a Bologna.
   - Dal 2016 gli affitti sono saliti del 29-54%, i redditi del 18-23%.
   - Per un insegnante o un infermiere neoassunto, a Milano l'affitto vale il 59% dello stipendio.
4. **Le case vuote sono dove la domanda non c'è.** [Fatto, ISTAT]
   - Il 26,8% delle abitazioni non è occupato da residenti: il 52% nei Comuni più piccoli, il 10-13% a Roma, Milano, Bologna e Firenze.
   - Nelle città la leva è il recupero delle case popolari, non le case private vuote.
5. **Gli affitti brevi pesano nei centri storici.** [Inside Airbnb, fonte non ufficiale]
   - Le case intere sono 4,4 ogni 100 abitazioni a Firenze e 3,9 a Venezia.
   - Nei centri storici si trova il 53-77% degli annunci delle loro città.
   - Più della metà è di chi ha più di un annuncio.
6. **I giovani restano a casa, gli studenti non trovano posto.** [Fatto, Eurostat e MUR]
   - Il 51% dei 25-34enni vive con i genitori (UE 30%), anche se più della metà lavora a tempo pieno.
   - Si esce di casa a 30 anni (UE 26).
   - I posti letto pubblici coprono meno dell'8% degli 830.000 fuori sede.
7. **Porte chiuse per chi sei.** [Fatto]
   - **Stranieri.** Negli annunci di affitto un nome arabo riceve risposta nel 44% dei casi, un nome italiano nel 62% (2011). Il 43% degli stranieri vive in case sovraffollate.
   - **Case rifugio.** Al Centro e al Sud ce ne sono 0,10 ogni 10.000 donne.
   - **Braccianti.** Almeno 10.000 vivono in 150 ghetti.
   - **Anziani.** 2,1 milioni di famiglie di soli anziani vivono ai piani alti senza ascensore.

## Le scelte di chi guida il progetto e le proposte

**Le scelte:**
- un contributo nazionale all'affitto pagato dall'INPS, mirato a chi ha meno;
- pagarlo con i bonus edilizi più bassi per i redditi alti;
- limiti comunali agli affitti brevi sopra una soglia nel quartiere;
- per i giovani, puntare sull'affitto.

| Dove | Che cosa | Costo l'anno a regime |
|---|---|---|
| **04-P10 Affitto che si può pagare** (nuova) | Contributo INPS a chi ha ISEE basso e paga oltre il 35% del reddito (fino a 2.400 euro, pieno con canone concordato); garanzia pubblica sull'affitto per giovani, studenti, precari e chi si è trasferito senza un garante; fondo morosità a 100 milioni; limiti agli affitti brevi sopra il 5% della zona; mappa ufficiale | 1,45 mld (piena); 1,05 (essenziale) |
| **04-P11 Casa alla pari** (nuova) | Test contro la discriminazione; dalla casa rifugio alla casa propria; fine dei ghetti e dei campi; contributo ISEE per ascensori; alloggi per chi lavora e studia in città; case vuote delle aree interne per medici e insegnanti | 0,25 mld, più 0,15-0,25 una tantum dalla coesione |
| **SF28** (nuova copertura) | Detrazioni edilizie per i lavori dal 2028 più basse oltre 50.000 e 75.000 euro di reddito | 0,6-0,9 mld al 2033, poi fino a 1-1,5 |

## Che cosa resta da decidere o da verificare [Valutazione]

- **Chi ha la precedenza nelle case popolari**, che sono poche: per bisogno, per anzianità di residenza (con i limiti della Corte costituzionale) o per i lavoratori essenziali.
- **Quanto controllare i proprietari privati**: oltre gli affitti brevi, ci sono il canone concordato obbligatorio dove l'affitto è più teso e il controllo degli aumenti.
- **Chi paga le case dei braccianti**: le imprese agricole, lo Stato o le Regioni.
- **Dati da acquisire:**
  - affitti e redditi per provincia e Comune (la tavola esiste al Dipartimento delle finanze);
  - una statistica regionale delle case popolari;
  - un test sulla discriminazione recente;
  - quante famiglie ricevono la quota affitto dell'Assegno di inclusione;
  - la distribuzione per famiglia, non per contribuente, della spesa per la casa.
