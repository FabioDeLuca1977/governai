# Una sanità più equa, secondo giro: spesa di tasca propria, prevenzione, salute mentale e cura

*Ricerca del 5 dicembre 2026, chiesta da chi guida il progetto come secondo giro sulla sanità, sui temi che il primo (`benchmark/sanita_equita.md`, 30 novembre) non aveva toccato. Bozza scritta da agenti AI, non rivista da una persona.*

- **Approfondimenti con tutte le fonti:** `benchmark/sanita2_spesa.md`, `benchmark/sanita2_prevenzione.md`, `benchmark/sanita2_cura.md`.
- **Calcoli:** `dati/script/06e_sanita_spesa_privata.py`, `06f_sanita_prevenzione.py`, `06g_sanita_gruppi_cura.py`; dati in `dati/serie/06e_*`, `06f_*`, `06g_*`.
- **Cosa non ripete:** liste d'attesa, ticket e dentista (06-C1, 06-C11), livelli essenziali per Regione (06-C12), salute mentale al 5% (06-C5), budget di cura (06-C4), squadre di quartiere (06-C8).
- **Legenda:** [Fatto] con fonte; [Stima] GovernAI; [Valutazione].

## In breve

1. **Spesa di tasca propria.** [Fatto, ISTAT, Eurostat, AIFA]
   - Nel 2025 sono 42,4 miliardi, il 22,3% della spesa sanitaria (UE 15,1%, Francia 10,3%).
   - I farmaci pagati dai cittadini valgono 10,7 miliardi, +22% dal 2019.
   - Il sovrapprezzo della marca sul generico costa 1,04 miliardi: 22,35 euro a testa al Sud, 13,73 al Nord.
2. **Chi rinuncia.** [Fatto, Eurostat; dato 2019] Rinuncia ai farmaci per motivi economici il 9,5% del quinto più povero e il 3,6% del più ricco.
3. **Prevenzione.** [Fatto, ISS PASSI, ONS, Ministero della salute]
   - In Calabria resta senza test per il colon-retto l'86% delle persone.
   - L'antinfluenzale raggiunge il 52,5% degli over 65, contro un obiettivo del 75%.
   - Tra 30 e 69 anni chi ha poca istruzione muore 1,83 volte più dei laureati.
4. **Ragazzi in crisi.** [Fatto, Ministero della salute, INPS]
   - Gli accessi in pronto soccorso di minori per disturbi psichici sono 74.806 nel 2024 (+20% in due anni).
   - Il bonus psicologo ha coperto meno del 4% delle domande.
5. **Dipendenze e gioco.** [Fatto, Relazione al Parlamento, ADM] È in cura l'8% di chi beve in modo dannoso; i giocatori perdono 21,5 miliardi l'anno e per curare il gioco patologico vanno circa 32 milioni.
6. **Non autosufficienza.** [Fatto, ISTAT, Annuario SSN]
   - Il 51% degli anziani con limitazioni gravi del quinto più povero non ha aiuto sufficiente (più ricchi 38%).
   - I posti residenziali vanno da 42,5 ogni 1.000 over 65 a Bolzano a 1,2 in Sicilia.

## Le scelte di chi guida il progetto e le proposte

**Scelte:**
- la psicoterapia come diritto nei livelli essenziali, al posto del bonus;
- un contributo sulle perdite al gioco e limiti di perdita online;
- il generico come scelta di base e il ticket fisso abolito per chi ha poco;
- una detrazione sanitaria più mirata come copertura.

| Dove | Che cosa | Costo l'anno a regime |
|---|---|---|
| **06-C13 Prevenzione che arriva a casa e farmaci che costano meno** (nuova) | Screening e vaccini con chiamata attiva; colloquio di prevenzione; generico di base con avviso del prezzo; ticket fisso abolito per ISEE sotto 25.000; fascia C essenziale gratuita per cronici poveri; spesa di tasca propria nel fascicolo | 0,60 mld (piena) |
| **06-C14 Mente, dipendenze e cura** (nuova) | Psicoterapia nei livelli essenziali; rete per i ragazzi in crisi; servizi per le dipendenze e limiti di perdita online; visite a casa agli over 75 soli e sollievo per chi assiste; cure in carcere e in strada | 0,80 mld (piena) |
| **SF31** (nuova copertura) | Detrazione sanitaria senza farmaci da banco e senza il sovrapprezzo della marca, salve disabilità e malattie croniche gravi | 0,28-0,42 mld |
| **AS06** (nuova copertura) | Contributo di scopo dell'1,5% sulla raccolta netta dei giochi | 0,25-0,32 mld |

## Che cosa resta da decidere o da verificare [Valutazione]

- **Fondi sanitari integrativi:** integrarli nel servizio pubblico o farli diventare davvero integrativi, visto che due terzi di ciò che pagano è già garantito.
- **Indennità di accompagnamento:** uguale per tutti o graduata per bisogno e reddito.
- **Dati da acquisire:**
  - spesa di tasca propria e rinuncia alle cure per reddito, con dati più recenti del 2019;
  - coperture vaccinali 2024 per regione, oggi prese da notizie di stampa;
  - adesione agli screening della Lombardia, che non partecipa all'indagine PASSI;
  - dati sul carcere, oggi solo da fonti secondarie.
