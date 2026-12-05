# Ambiente più equo: quanto pesano inquinamento e politiche ambientali secondo quanto guadagni

*Nota di ricerca del 4 dicembre 2026 per l'area 03 (ambiente). È una bozza scritta da un agente AI e non è stata rivista da una persona.*

La nota non rifà lavori già presenti:
- 03-P1 «Dividendo climatico» (riforma dei SAD, bonus clima, valutazione UPB per decile all'art. 5);
- 03-P6 (buono energia, caldo) e 03-P7 (case efficienti);
- `benchmark/energia_redditi.md` (bollette, oneri, Superbonus ed ecobonus per quinto, ETS2, leasing sociale) e `benchmark/trasporti_redditi.md` (carburanti, accise, auto aziendali);
- le coperture SAD01-SAD22, in particolare SAD03 (cherosene dei voli nazionali) e SAD11 (contributo sui biglietti aerei, con «aliquota alta per l'aviazione privata» nella scheda 08).

Dove le azioni candidate si sovrappongono, lo dico.

**Script.** Lo script nuovo è `dati/script/03f_ambiente_redditi.py`. Gira in 2-4 minuti (l'ISTAT è lento) e scrive il registro `dati/serie/_registro_03f.csv`. Copie dei documenti principali in `dati/raw/03f_*` (cartella ignorata da git). Serie in `dati/serie/`:
- **Eurostat:**
  - `03f_inquinamento_rumore_poverta` (ilc_mddw02, ilc_mddw01): inquinamento e rumore dichiarati nella zona, per condizione di povertà;
  - `03f_inquinamento_rumore_urbanizzazione` (ilc_mddw05, ilc_mddw04);
  - `03f_morti_pm25` (sdg_11_52, dati EEA);
  - `03f_respiratorie_quinti` (hlth_ehis_cd1i, EHIS 2019): asma e broncopneumopatie per quinto di reddito;
  - `03f_imposte_ambientali_chi_paga` (env_ac_taxind2): famiglie contro imprese;
  - `03f_rifiuti_urbani_pro_capite` (env_wasmun).
- **ISTAT, spese delle famiglie (Coicop 2018):** `03f_tari_acqua_quinti_istat`, TARI e acqua per quinto di spesa, 2022-2025.
- **Stime GovernAI:** `03f_stima_bonus_rifiuti`, `03f_stima_ur3_quinti`, `03f_emissioni_gruppi_reddito`, `03f_stima_aviazione_privata`.
- **Cifre trascritte:** `03f_cifre_trascritte`, 49 cifre con fonte e URL.

**Legenda.**
- **[Fatto]**: dato ufficiale o risultato pubblicato, con la fonte.
- **[Stima]**: calcolo di GovernAI, con le ipotesi dichiarate.
- **[Valutazione]**: un giudizio.

**Fonti lette in testo integrale:**
- ARERA, comunicato del 31/7/2025 sul bonus sociale rifiuti (delibera 355/2025/R/rif) e pagina per i consumatori.
- EEA, indicatore *Income-related environmental inequalities associated with air pollution* (12/11/2026).
- World Inequality Lab, *World Inequality Report 2022*, scheda Italia (tabella 2, impronta di gas serra per gruppo).
- ISTAT, comunicato *Ambiente urbano 2024* (settembre 2026).
- Costantino e altri, *Toxics* 2025 (coorti EPIC di Torino e Varese: posizione sociale ed esposizione).
- Governo francese, notice del «tarif de solidarité» 2026 (testo; la tabella degli importi è un'immagine e non l'ho letta).

**Fonti lette solo in sintesi o attraverso la stampa:**
- Cittadinanzattiva, Osservatorio prezzi e tariffe, TARI 2025 (Teleborsa, QuiFinanza).
- ISPRA, Rapporto rifiuti urbani 2025 (comunicato); IFEL, webinar 2023 sulla tariffa puntuale.
- EEA, *Burden of disease 2025* (via Eunews); CE Delft per EPHA, costi sanitari dell'aria nelle città (2020).
- ISS, Sesto rapporto SENTIERI sui siti contaminati (sintesi).
- Il Fatto Quotidiano (2/9/2024) sulle multe UE pagate dall'Italia, con dati della Corte dei conti.
- Legambiente, Ecomafia 2025 e 2026 (AGI, Renewable Matter).
- Greenpeace su dati CE Delft, jet privati 2022.
- Paesi Bassi (rijksoverheid.nl) e Francia (service-public.gouv.fr) su tassa sui jet privati e malus auto.
- Nature Communications 2026 sul verde urbano (greenMe) e sull'ombra nelle strade (Focus).

---

## In breve

1. **[Fatto] In Italia l'inquinamento fa più morti che nel resto d'Europa, ma colpisce soprattutto dove si vive in città, non solo dove si guadagna poco.**
   - Nel 2023 il PM2,5 ha causato **43.083 morti premature**: 73 ogni 100.000 abitanti, contro 41 nella UE. L'Italia ha il 13% della popolazione UE e il **24%** di queste morti (Eurostat, dati EEA).
   - Chi vive sotto la soglia di povertà dichiara problemi di inquinamento nella zona quasi come gli altri: **10,2% contro 9,8%** (2023). In Francia 21,2% contro 15,1%; nella UE 14,0% contro 11,8%.
   - La differenza vera è tra città (**14,2%**) e zone rurali (**4,7%**). Molte famiglie povere vivono al Sud e nei piccoli comuni, dove l'aria è migliore della Pianura Padana.
2. **[Fatto] Il danno pesa di più su chi ha meno, anche quando l'esposizione è simile.** Tra chi ha 65 anni e più, ha una broncopneumopatia cronica il **14,4%** del quinto più povero e l'**8,6%** del più ricco; l'asma il 7,3% contro il 4,3% (EHIS 2019). Il fumo e il lavoro contano quanto l'aria: il dato non dimostra la causa. I 46 siti contaminati studiati dall'ISS hanno circa **1.700 morti in eccesso l'anno** e popolazioni spesso più deprivate.
3. **[Fatto] Nell'Europa intera le regioni più povere respirano un terzo di PM2,5 in più, e il divario non si chiude.** Nel 2007 il PM2,5 era 19,5 µg/m³ nel quinto di regioni più povero e 15 nel più ricco. Dal 2007 al 2023 entrambi calano di circa il 2,9% l'anno: il rapporto resta fermo (EEA).
4. **[Fatto] La TARI pesa tre volte di più su chi spende meno.** Nel 2025 il quinto di famiglie che spende meno paga per i rifiuti **229 euro l'anno**, l'**1,31%** della spesa. Il quinto che spende di più paga **264 euro**, lo **0,46%**. L'acqua segue lo stesso schema: 1,11% contro 0,36% (ISTAT). La TARI dipende dai metri quadri e dal numero di persone, non dal reddito né dai rifiuti prodotti.
5. **[Fatto] Il bonus sociale rifiuti è appena partito.** Dal 2026 lo sconto è del 25% della TARI per circa **4 milioni** di famiglie con ISEE fino a 9.796 euro (20.000 con almeno 4 figli). Lo paga una componente fissa di **6 euro** l'anno su ogni utenza (UR3), uguale per tutti (ARERA). **[Stima]** Il bonus costa 0,21-0,34 miliardi; la UR3 raccoglie 0,18-0,22 miliardi.
6. **[Fatto] Le famiglie pagano più della metà delle imposte ambientali, più che nella media UE.** Nel 2024 il **52,1%** dei 60,6 miliardi di imposte ambientali italiane viene dalle famiglie (UE 47,5%). Sulle imposte legate ai trasporti la quota sale al **74,5%** (Eurostat). Gli aiuti all'acquisto di auto elettriche del 2025 (597 milioni) sono finiti in circa 24 ore e valevano solo in città (aree urbane funzionali).
7. **[Fatto] Chi guadagna di più inquina molto di più.** In Italia il 10% più ricco ha un'impronta di **23,8 tonnellate** di CO₂ equivalente a testa, il 50% più povero **5,2**: 4,6 volte. L'1% più ricco arriva a **63 tonnellate**, 12 volte (WIL, dato 2019 che comprende gli investimenti). Un solo volo di jet privato partito dall'Italia emette in media **4,8 tonnellate** di CO₂, quasi quanto una persona del 50% più povero in un anno (Greenpeace su CE Delft, 2022).
8. **[Stima] Tassare i lussi inquinanti rende poco, ma è giusto e visibile.** Un contributo sui voli privati come in Francia e nei Paesi Bassi darebbe **0,02-0,07 miliardi** l'anno. Un malus più forte sulle auto nuove più inquinanti, come in Francia (fino a 70.000 euro), darebbe circa **0,08-0,2 miliardi**, con molta incertezza.

---

## 1. Aria: chi respira peggio e chi si ammala di più

### 1.1 Inquinamento e rumore dichiarati, per povertà (Eurostat, EU-SILC)

| % di persone che dichiarano il problema nella zona, 2023 | Italia | UE | Francia | Germania | Spagna |
|---|---|---|---|---|---|
| Inquinamento, sotto la soglia di povertà | 10,2 | 14,0 | **21,2** | 16,5 | 12,6 |
| Inquinamento, sopra la soglia | 9,8 | 11,8 | 15,1 | 16,9 | 10,2 |
| Rumore, sotto la soglia di povertà | 12,3 | 20,9 | 27,0 | 26,7 | 26,2 |
| Rumore, sopra la soglia | 10,9 | 17,6 | 20,0 | 24,9 | 23,0 |

- **[Fatto]** Nel 2019 in Italia i poveri dichiaravano **meno** inquinamento degli altri (11,1% contro 12,7%). Serie `03f_inquinamento_rumore_poverta`.
- **[Fatto] Per urbanizzazione (Italia, 2023).** Inquinamento: città 14,2%, piccole città 8,6%, zone rurali 4,7%. Nelle città i poveri ne dichiarano meno (11,6%) dei non poveri (14,8%); nelle piccole città e nelle zone rurali di più (10,9% contro 8,1%; 5,5% contro 4,6%). Serie `03f_inquinamento_rumore_urbanizzazione`.
- **[Fatto] Limiti del dato.** È una percezione, non una misura. Eurostat non pubblica più queste voci per quinto di reddito: solo sopra o sotto la soglia di povertà. Gli anni disponibili sono pochi (2019, 2020, 2023).
- **[Fatto] Torino e Varese.** Nelle coorti EPIC (esposizione 2008-2011) chi ha meno istruzione respira un po' **meno** NO₂: a Torino 53,5 µg/m³ contro 55,6. Sul PM2,5 nessuna differenza chiara (30,1 contro 30,2). Gli autori notano che una minore esposizione non significa un minore rischio, perché chi ha meno è più fragile (Costantino e altri, *Toxics* 2025). Il centro delle città, più ricco, ha più traffico.
- **[Valutazione]** In Italia la disuguaglianza ambientale da reddito non segue lo schema francese o inglese (poveri vicino a strade e fabbriche). Pesano di più tre cose:
  - **il luogo**: Pianura Padana contro Sud e aree interne;
  - **la fragilità**: chi ha meno si ammala di più a parità di aria;
  - **i punti caldi**: siti contaminati come Taranto e la Terra dei fuochi, dove si sommano povertà e inquinamento.
  Gli studi per piccola area (sezione di censimento) in tutta Italia non esistono: è il primo dato mancante.

### 1.2 Morti e malattie

- **[Fatto] Morti premature da PM2,5** (Eurostat sdg_11_52, serie `03f_morti_pm25`).

| | 2019 | 2021 | 2022 | 2023 | per 100.000 ab., 2023 |
|---|---|---|---|---|---|
| Italia | 42.107 | 43.543 | 51.000 | **43.083** | **73** |
| UE 27 | 228.193 | 250.220 | 238.390 | 182.399 | 41 |
| Germania | 34.235 | 32.035 | 32.339 | 21.640 | 26 |
| Francia | 18.421 | 19.472 | 20.286 | 14.741 | 22 |

- **[Fatto]** Nel 2023 l'Italia è prima nella UE per morti attribuite al biossido di azoto (**9.064**) e seconda per l'ozono (**11.230**) (EEA, via Eunews).
- **[Fatto] Città.** Nel 2024 superano il valore intermedio dell'OMS per il PM2,5 (10 µg/m³) **74 capoluoghi su 88**. Tutti i capoluoghi metropolitani sono oltre. I casi peggiori sono Monza, Brescia, Lodi, Cremona, Verona, Vicenza, Padova e Rovigo (ISTAT, *Ambiente urbano 2024*).
- **[Fatto] Malattie respiratorie per quinto di reddito, Italia 2019** (EHIS, serie `03f_respiratorie_quinti`).

| % di persone | 1° quinto | 2° | 3° | 4° | 5° quinto |
|---|---|---|---|---|---|
| Broncopneumopatia cronica, 65 anni e più | **14,4** | 13,2 | 11,1 | 9,9 | **8,6** |
| Asma, 65 anni e più | 7,3 | 6,9 | 5,6 | 5,4 | 4,3 |
| Broncopneumopatia cronica, 15-64 anni | 2,6 | 1,9 | 2,0 | 1,6 | 1,4 |

  - Nella UE il gradiente è simile ma meno ripido (65 anni e più: 10,5% contro 6,9%).
- **[Fatto] Siti contaminati.** Nei 46 siti studiati dall'ISS la mortalità è del 2% più alta dell'atteso: circa **1.668 morti in eccesso l'anno** nel 2013-2017. Le popolazioni di questi siti vivono spesso in condizioni di maggiore svantaggio (ISS, SENTIERI, 6° rapporto, 2023).
- **[Fatto] Costo sociale.** CE Delft stima per il 2018 una perdita di benessere di **2.843 euro** a testa a Milano e **2.455** a Padova; la media delle città italiane è di 1.535 euro, contro 1.276 nella media delle città europee. Il calcolo dà un valore in denaro alle morti premature: **non è spesa delle famiglie**.
- **[Valutazione]** Quanto spendono di tasca propria le famiglie per le malattie legate all'aria (farmaci, visite, giornate di lavoro perse) non è misurato in Italia.

### 1.3 Caldo e verde

- **[Fatto] Caldo.** Già in `benchmark/energia_gruppi.md` e 03-P6: circa 19.000 morti attribuite al caldo nell'estate 2024; nel 2012 non riusciva a tenere fresca la casa d'estate il 36,9% del quinto più povero e il 21,4% del quarto (serie `03d_estate_non_fresca_quintili`). Non lo ripeto.
- **[Fatto] Verde urbano.** Nel 2024 i capoluoghi hanno **33,7 m²** di verde pubblico per abitante, il 3% del territorio comunale (+5% dal 2015). Si va da oltre 100 m² a Trento, Bolzano, Sondrio a pochi metri quadri in molti capoluoghi del Sud (ISTAT).
- **[Fatto] Verde e reddito.** In 862 città europee meno del **15%** delle persone ha l'accesso al verde indicato dalla regola «3-30-300»: tre alberi visibili da casa, 30% di copertura arborea nel quartiere, un parco entro 300 metri. Le città del Nord-Ovest europeo rispettano la regola circa il doppio di quelle del Sud. Le zone più verdi coincidono con quelle più ricche (Commissione europea e Università di Copenaghen, *Nature Communications* 2026, via stampa).
- **[Fatto] Milano** è una delle due eccezioni, con Barcellona, in uno studio su nove città: alcuni quartieri a basso reddito hanno marciapiedi ben ombreggiati (*Nature Communications* 2026, via Focus).
- **[Fatto] Rumore.** Nel 2022 il 22% di chi vive negli agglomerati urbani è esposto di notte a più di 55 dB (28% nel 2017). In alcune aree urbane più della metà della popolazione supera i 65 dB durante il giorno (ISPRA).

---

## 2. Rifiuti: chi paga la TARI

### 2.1 Peso della TARI per quinto di spesa (ISTAT)

| 2025 | 1° quinto (spesa più bassa) | 2° | 3° | 4° | 5° quinto |
|---|---|---|---|---|---|
| Rifiuti (TARI o tariffa), euro l'anno | **229** | 251 | 253 | 251 | **264** |
| Quota della spesa totale | **1,31%** | 1,06% | 0,83% | 0,67% | **0,46%** |
| Acqua, euro l'anno | 194 | 218 | 219 | 213 | 209 |
| Quota della spesa totale | 1,11% | 0,92% | 0,72% | 0,56% | 0,36% |

- **[Fatto]** Serie `03f_tari_acqua_quinti_istat`, voce Coicop 04.4.2. Il quadro è stabile dal 2022. Il quinto più ricco paga il **15%** in più del più povero, ma spende **3,3 volte** di più.
- **[Fatto] Come si calcola.** La TARI copre per intero il costo del servizio. Si divide tra una parte fissa (per metro quadro) e una variabile (per numero di persone), secondo il metodo del DPR 158/1999. I Comuni possono fare riduzioni sociali pagate con il bilancio comunale (art. 1 c. 660 L. 147/2013).
- **[Fatto] Dove abiti.** Nel 2025 una famiglia di tre persone in 100 m² paga in media **340 euro** (+3,3%). Al Nord 290, al Centro 364, al Sud 385, con una raccolta differenziata del 73% al Nord e del 59% al Sud. Il massimo è Catania (**602 euro**), il minimo Cremona (196) (Cittadinanzattiva). Il costo di gestione è di 214 euro per abitante, con il Centro a 257 e il Nord a 187 (ISPRA, dati 2024).
- **[Valutazione]** La TARI è regressiva due volte: rispetto al reddito, perché la casa di chi ha poco non è molto più piccola, e rispetto al territorio, perché al Sud si paga di più per un servizio peggiore. Per le famiglie povere del Sud i due effetti si sommano.

### 2.2 Bonus sociale rifiuti

- **[Fatto] Regole.** Dal 2026 lo sconto è del **25%** della TARI, automatico, per chi ha ISEE fino a **9.796 euro** (20.000 con almeno 4 figli). Lo applica il gestore sull'avviso dell'anno dopo l'ISEE. Il gestore può compensarlo con la TARI arretrata non pagata, dopo un sollecito. ARERA stima circa **4 milioni** di nuclei (comunicato 31/7/2025, delibera 355/2025/R/rif; pagina consumatori).
- **[Fatto] Chi lo paga.** Una componente perequativa **UR3 di 6 euro l'anno** su ogni utenza, domestica e non domestica, anche di chi riceve il bonus (delibera 133/2025/R/rif).
- **[Stima]** Serie `03f_stima_bonus_rifiuti` e `03f_stima_ur3_quinti`.
  - Costo del bonus: **0,21-0,34 miliardi** l'anno (4 milioni × 25% di una TARI tra 206 e 340 euro).
  - Gettito UR3: **0,18-0,22 miliardi** (30-36 milioni di utenze; numero da verificare).
  - Per una famiglia del quinto più povero il bonus vale circa **57 euro** l'anno e porta la TARI dall'1,31% a circa lo 0,98% della spesa.
  - La UR3 pesa lo 0,34 per mille della spesa del quinto più povero e lo 0,10 per mille del più ricco. È poco, ma è un contributo uguale per tutti che finanzia un aiuto sociale.
- **[Valutazione]** Il bonus è disegnato bene (automatico, senza domanda), ma ha due difetti:
  - **lo scalino**: a 9.796 euro di ISEE lo sconto passa da 25% a zero, come nel bonus energia che 03-P6 rende graduale;
  - **la soglia bassa**: lo stesso problema del bonus elettrico, sceso da 4,6 a 2,7 milioni di famiglie quando la soglia è tornata da 15.000 a circa 9.500 euro (`energia_redditi.md`).

### 2.3 Tariffa puntuale

- **[Fatto] Diffusione.** Nel 2022 applicano la tariffa puntuale **1.072 comuni** con circa **7,7 milioni** di abitanti (ISPRA; IFEL conta 1.117 comuni e 8,1 milioni). Nel Nord-Est sono 687 comuni, il 49% del totale e il 45% della popolazione. Al Sud sono pochissimi (IFEL, dati preliminari).
- **[Fatto] Effetti.** Secondo ISPRA, ripresa da IFEL e ASTRID, la tariffa puntuale porta a un netto aumento della raccolta differenziata. ASTRID avverte che, se si misura solo il secco indifferenziato, può peggiorare la qualità della carta. Un dato di stampa (-18% di indifferenziato in tre anni) non ha una fonte primaria verificabile.
- **[Valutazione] Effetti per reddito.** La tariffa puntuale fa pagare chi butta di più. Le famiglie numerose, con bambini piccoli o con persone non autosufficienti (pannolini e pannoloni) rischiano di pagare di più. I comuni che la applicano bene prevedono sconti per questi casi: serve una regola nazionale. Nessuno studio italiano ne misura gli effetti per reddito.

---

## 3. Chi paga e chi riceve le politiche ambientali

- **[Fatto] Imposte ambientali, 2024** (Eurostat env_ac_taxind2, serie `03f_imposte_ambientali_chi_paga`).

| Quota pagata dalle famiglie | Italia | UE |
|---|---|---|
| Tutte le imposte ambientali | **52,1%** (31,6 mld su 60,6) | 47,5% |
| Energia | 46,4% | 43,3% |
| Trasporti (bollo, immatricolazione) | **74,5%** | 66,6% |
| Inquinamento e risorse | 60% | 44-47% |

  - In Italia la quota delle famiglie è stabile (52-54% dal 2015); nella UE scende (da 52,5% a 47,5%). La parte legata alla CO₂ (aste ETS, 3,6 miliardi) oggi la pagano solo le imprese. Dal 2028 l'ETS2 la porterà anche sulle famiglie (stime in `energia_redditi.md`).
- **[Fatto] Incentivi auto.** Nel 2025 i 597 milioni per le auto elettriche (11.000 euro con ISEE fino a 30.000, 9.000 fino a 40.000) sono finiti in circa 24 ore. Valevano solo per chi vive in un'area urbana funzionale e rottamava un'auto vecchia. Il MASE non ha pubblicato la distribuzione per ISEE e per territorio. Il dato sui voucher (55.680) è già in `03d_cifre_trascritte`.
- **[Fatto] Ecobonus e Superbonus** per quinto: già in `energia_redditi.md` (40-43% al quinto più ricco). Non lo ripeto.
- **[Fatto] Auto di lusso.** Oggi esistono due prelievi:
  - **ecotassa**, una tantum all'acquisto: 1.100 euro tra 161 e 175 g/km di CO₂, fino a 2.500 euro oltre 250 g/km (L. 145/2018);
  - **superbollo**, ogni anno: 20 euro per ogni kW oltre 185, ridotto con l'età dell'auto. Il gettito dichiarato dal Ministro dei trasporti è di circa 250 milioni (17/9/2026, non verificato; altre stime 100-200). Il Governo valuta di alzare la soglia.
  - In Francia dal 1° marzo 2025 il malus parte da 113 g/km e arriva a **70.000 euro**, con un malus aggiuntivo sul peso.
- **[Valutazione]** L'ecotassa italiana è 28 volte più bassa del malus francese massimo. Sulle auto più inquinanti, comprate quasi solo da chi ha redditi alti, l'Italia chiede poco all'acquisto e molto meno della Francia.

---

## 4. Emissioni per reddito e consumi di lusso

- **[Fatto] Impronta di gas serra, Italia 2019** (WIL, serie `03f_emissioni_gruppi_reddito`).

| | t CO₂e a testa | volte il 50% più povero | quota delle emissioni [Stima] |
|---|---|---|---|
| 50% più povero | 5,2 | 1,0 | 29% |
| 40% centrale | 10,3 | 2,0 | 45% |
| 10% più ricco | 23,8 | 4,6 | 26% |
| 1% più ricco | 63,0 | 12,1 | — |
| Media | 9,1 | 1,7 | 100% |

  - **Cautela.** Il dato attribuisce ai più ricchi anche le emissioni delle imprese che possiedono (investimenti), non solo i consumi. Con i soli consumi il divario è più piccolo. Oxfam usa gli stessi modelli (SEI): vale la stessa cautela. Per l'Italia non ho trovato una stima ufficiale delle emissioni dei consumi per decile (né ISTAT né Banca d'Italia).
- **[Fatto] Jet privati.** Nel 2022 sono partiti dall'Italia **55.624** voli di jet privati, +61% sul 2021: quarto paese in Europa. Hanno emesso **266.100 tonnellate** di CO₂. Gli aeroporti più usati sono Linate (8.397 partenze), Ciampino (6.835) e Olbia (4.933) (Greenpeace su dati CE Delft: organizzazione che chiede il divieto).
- **[Fatto] Tasse sui voli privati oggi in Italia.** L'imposta erariale sui passeggeri degli aerotaxi vale **10 euro** fino a 100 km, poi 100 euro fino a 1.500 km e 200 oltre (art. 16 c. 10-bis DL 201/2011; importi oltre i 100 km da verificare sul testo vigente). C'è anche un'imposta annuale sugli aerei privati in base al peso. Il gettito non è pubblicato. A Bologna è emersa un'evasione da parte di compagnie estere.
- **[Fatto] All'estero.**
  - Francia: dal 1° marzo 2025 una tariffa di solidarietà specifica per l'aviazione d'affari (aerei fino a 19 posti), distinta tra turboelica e jet, molto più alta di quella per la classe economica (art. 30 legge di finanze 2025). Gli importi della tabella ufficiale non li ho potuti leggere: per i jet in Europa gli emendamenti parlano di 420 euro (da verificare).
  - Paesi Bassi: dal 1° gennaio 2030 **420 euro** a passeggero sotto 2.000 km, **1.015** per tratte medie, **2.100** oltre 5.500 km, per aerei fino a 19 posti.
- **[Stima] Gettito di un contributo italiano sul modello francese** (serie `03f_stima_aviazione_privata`): 55.624 partenze × 2-3 passeggeri × 250-450 euro netti (oltre l'imposta attuale) × calo dei voli del 10-20% = **0,02-0,07 miliardi** l'anno.

---

## 5. Sanzioni ambientali: chi paga quando lo Stato non rispetta le regole

- **[Fatto] Multe UE.** Per le sole procedure ambientali l'Italia ha pagato circa **726 milioni**:
  - discariche abusive: 261,8 milioni al 2022, più 10,2 per il 2023 e il primo semestre 2024;
  - rifiuti in Campania: 311 milioni al 2022;
  - acque reflue: 142,8 milioni fino al 2021.
  Tra il 2015 e il 2022, con le procedure non ambientali, il totale è di 952 milioni (Corte dei conti, via Il Fatto Quotidiano). A gennaio 2026 c'è stata una nuova sentenza sui rifiuti in Campania (Il Post): importo non verificato.
- **[Valutazione]** Queste multe le pagano tutti i contribuenti, attraverso il bilancio dello Stato. Chi vive vicino alla discarica o al depuratore che non funziona paga due volte: con la salute e con le tasse. La legge prevede che lo Stato si rivalga sulle Regioni e sui Comuni responsabili (art. 43 L. 234/2012), ma non ho trovato dati su quanto sia stato recuperato.
- **[Fatto] Reati.** Nel 2025 i reati ambientali accertati sono **35.735** (-12%) e gli illeciti amministrativi **77.895** (+11,4%). Il giro d'affari dell'illegalità ambientale è stimato in 11,5 miliardi (Legambiente, Ecomafia 2026). Nel 2024 la Campania aveva il 15% dei reati.

---

## Cosa funziona altrove

- **Francia: aviazione privata e auto di lusso.** Dal 2025 l'aviazione d'affari ha una tariffa di solidarietà propria. Il malus sulle auto nuove va da 113 g/km fino a 70.000 euro, più un malus sul peso. Sono misure mirate a consumi quasi solo dei più ricchi. **[Valutazione]** Il gettito della tariffa sui voli è modesto, ma il segnale politico è forte.
- **Paesi Bassi: tassa sui jet privati** dal 2030, da 420 a 2.100 euro a passeggero, approvata dal Senato nel dicembre 2025.
- **California: quote garantite per le comunità svantaggiate.** Dal 2012 una parte fissa dei proventi del sistema di scambio delle emissioni va alle comunità più colpite, individuate con una mappa pubblica che incrocia inquinamento e condizioni sociali (CalEnviroScreen). **[Valutazione]** È il modello per una mappa italiana delle disuguaglianze ambientali (quote e anni da verificare sulle leggi SB 535 e AB 1550).
- **Tariffa puntuale nel Nord-Est italiano.** Quasi metà dei comuni del Nord-Est la applica; è anche l'area con la raccolta differenziata più alta e la TARI più bassa (Trentino-Alto Adige 224 euro, Veneto 290). **[Valutazione]** La correlazione non dimostra la causa: conta anche l'organizzazione dei gestori.
- **Parigi: cortili scolastici «oasi».** Le scuole tolgono l'asfalto e piantano alberi, e d'estate il cortile si apre al quartiere. **[Valutazione]** È un modo economico di portare ombra dove mancano parchi; i dati sull'effetto vanno verificati.
- **Regola europea sul verde urbano.** Il regolamento UE sul ripristino della natura (2024/1991, art. 8) vieta di ridurre il verde urbano e la copertura arborea entro il 2030 rispetto al 2024 e poi chiede di aumentarli. L'Italia deve scrivere il proprio piano nazionale: è l'occasione per dare la precedenza ai quartieri poveri.

---

## Azioni candidate

Costi annui a regime per la finanza pubblica, **[Stima]** GovernAI da verificare.

**1. «TARI giusta per chi ha poco»: bonus rifiuti senza scalino e pagato in proporzione**
- **Cosa.**
  - Il bonus resta pieno (25%) fino alla soglia attuale e poi scende in modo lineare fino a zero a 15.000 euro di ISEE, con la stessa curva del buono energia di 03-P6.
  - La componente UR3 non è più di 6 euro fissi: diventa una percentuale della TARI. Chi paga di più (case grandi, utenze non domestiche) contribuisce di più.
  - Il gestore non può compensare il bonus con arretrati più vecchi di due anni.
  - Ogni anno la famiglia riceve, con l'avviso, l'informazione «hai ricevuto X euro di bonus».
- **Costo.** **0,04-0,07 miliardi** in più (1,5-2 milioni di nuclei a metà sconto). Con il finanziamento in tariffa: **0** per il bilancio.
- **Chi paga.** Tutti gli utenti TARI, in proporzione alla loro tariffa. In alternativa la fiscalità generale.
- **Copertura.** Componente tariffaria perequativa (TARIFFE). Se si sceglie la fiscalità generale, una quota della copertura nuova dell'azione 4.
- **Strumento.** Modifica della norma istitutiva del bonus (art. 57-bis DL 124/2019 e DPCM attuativo del 2025: da verificare) e delibera ARERA che modifica la 133/2025 e la 355/2025.
- **UE.** Compatibile. La direttiva rifiuti (2008/98/CE, art. 14) chiede che i costi siano coperti da chi produce i rifiuti, ma non vieta riduzioni sociali dentro la tariffa.
- **Costituzione.** Artt. 3 c. 2 e 53. La TARI è un tributo comunale (art. 119), ma le regole tariffarie nazionali spettano all'ARERA (L. 205/2017, art. 1 c. 527): nessun problema.
- **Sovrapposizioni.** 03-P6 (stesso canale e stessa curva: si possono unire nel «buono» unico). La scheda 11 (TARI riscossa ovunque) è complementare: chi non paga non riceve neanche il bonus.

**2. «Paghi quello che butti, con le tutele»: tariffa puntuale in tutta Italia entro il 2032**
- **Cosa.**
  - Obbligo di tariffa puntuale, cioè una parte variabile legata ai rifiuti misurati, per i bacini di affidamento sopra 50.000 abitanti dal 2030 e per tutti dal 2032.
  - Tutele nazionali: niente quota variabile sui pannolini dei bambini sotto i 3 anni e sui presidi per l'incontinenza; correzione per le famiglie numerose; la quota variabile pesa al massimo il 40% della tariffa nei primi tre anni.
  - Controlli contro l'abbandono dei rifiuti, con le telecamere e le sanzioni già previste.
- **Costo.** Per il bilancio **0** a regime. Avvio: misuratori e sacchi identificati, circa 15-25 euro per utenza una volta sola, per circa 10-12 milioni di utenze non ancora servite: **0,15-0,3 miliardi** in tutto, in 4-5 anni.
- **Chi paga.** La tariffa (i costi sono riconosciuti dall'ARERA). Al Sud, dove i comuni sono in difficoltà, i fondi europei.
- **Copertura.** Programmi regionali FESR 2021-2027 e 2028-2034 (obiettivo economia circolare) per l'avvio nel Mezzogiorno. Poi TARIFFE.
- **Strumento.** Modifica dell'art. 1 c. 668 L. 147/2013 (oggi la tariffa puntuale è facoltativa) e del DM 20/4/2017 sui criteri di misurazione; delibera ARERA nel metodo tariffario.
- **UE.** Compatibile e coerente: la direttiva 2008/98/CE (allegato IV-bis) cita i sistemi «paghi quanto butti» tra gli strumenti economici.
- **Costituzione.** Art. 117 c. 2 lett. s (ambiente, competenza statale). L'obbligo per i comuni è proporzionato se c'è un periodo transitorio.
- **Sovrapposizioni.** Scheda 12 (spesa standard dei comuni, rifiuti 0,52 miliardi di eccesso): la tariffa puntuale aiuta anche a ridurre i costi. Nessuna scheda la prevede oggi.

**3. «Chi vola privato paga di più»: contributo di solidarietà sull'aviazione d'affari**
- **Cosa.**
  - L'imposta erariale sugli aerotaxi diventa un contributo per ogni passeggero degli aerei fino a 19 posti, commerciali o privati, in partenza dall'Italia: circa 400 euro sotto 2.000 km, 1.000 euro tra 2.000 e 5.500 km, 2.000 euro oltre (modello olandese e francese).
  - Esenti: voli sanitari, di Stato, di protezione civile, scuole di volo, continuità territoriale con le isole minori.
  - Il gestore aeroportuale comunica all'Agenzia delle entrate partenze e passeggeri, per fermare l'evasione delle compagnie estere.
- **Gettito.** **0,02-0,07 miliardi** l'anno [Stima].
- **Chi paga.** Chi usa jet privati e voli d'affari: quasi solo l'1% più ricco e le grandi imprese.
- **Copertura.** È una **copertura nuova** (proposta SAD-AP, «aviazione privata»), da usare per l'azione 5.
- **Strumento.** Legge di bilancio: modifica dell'art. 16 c. 10-bis e c. 11 DL 201/2011.
- **UE.** Compatibile: è un'imposta sui passeggeri, non sul carburante (la Convenzione di Chicago e gli accordi bilaterali limitano solo la seconda). Francia e Paesi Bassi la applicano. Rischio: voli spostati a Lugano o Nizza per chi parte dal confine.
- **Costituzione.** Art. 53: tassa un consumo che mostra capacità contributiva elevata. Nessun problema.
- **Sovrapposizioni.** **SAD11** (contributo sui biglietti aerei, scheda 08) già prevede «un'aliquota alta per l'aviazione privata» senza fissarla: questa azione ne è la parte specifica. Va scelta una sola delle due versioni per non contare due volte il gettito. SAD03 riguarda il cherosene dei voli di linea nazionali: nessun doppione.

**4. «Auto di lusso: un malus vero»: ecotassa sul modello francese**
- **Cosa.**
  - L'ecotassa all'acquisto parte da 140 g/km invece di 161 e sale fino a 15.000-20.000 euro oltre 225 g/km, in tre anni.
  - Un malus sul peso per le auto nuove a combustione o ibride sopra 2.000 kg.
  - Esenti: auto per persone con disabilità, famiglie con almeno 4 figli fino a un tetto, veicoli da lavoro.
  - Il superbollo resta (vedi le scelte politiche).
- **Gettito.** **0,08-0,2 miliardi** l'anno [Stima molto incerta]: circa 45.000-75.000 auto nuove l'anno sopra la nuova soglia, con 2.000-3.500 euro in più in media, meno il passaggio ad auto meno inquinanti. Manca la distribuzione delle immatricolazioni per CO₂ (UNRAE, Motorizzazione).
- **Chi paga.** Chi compra auto nuove grandi e potenti: soprattutto il quinto più ricco e le società.
- **Copertura.** È una **copertura nuova** (proposta SAD-AL, «auto di lusso»). Il gettito va per metà al leasing sociale delle auto elettriche per chi ha ISEE sotto 30.000 euro e vive fuori dalle città (dove il bonus 2025 non valeva).
- **Strumento.** Legge di bilancio: modifica dell'art. 1 c. 1042 L. 145/2018.
- **UE.** Compatibile se il criterio è la CO₂ e il peso e non favorisce le auto prodotte in Italia (art. 110 TFUE).
- **Costituzione.** Art. 53. Nessun problema.
- **Sovrapposizioni.** Leasing sociale in `energia_redditi.md` (azione 5): questa azione può finanziarlo. SAD05 (auto aziendali) riguarda un'altra cosa (il fringe benefit). Nessuna scheda tocca ecotassa e superbollo.

**5. «Verde e ombra prima dove manca»**
- **Cosa.**
  - Il piano nazionale di ripristino della natura (Reg. UE 2024/1991, art. 8) dà la precedenza alle sezioni di censimento con reddito basso, poco verde e molto caldo.
  - Obiettivo «3-30-300» entro il 2035 nei quartieri più svantaggiati dei capoluoghi.
  - Un programma «cortili scuola verdi»: togliere l'asfalto, piantare alberi, aprire il cortile al quartiere d'estate.
- **Costo.** **0,15-0,3 miliardi** l'anno per dieci anni (circa 100 città per 1,5-3 milioni l'anno).
- **Chi paga.** Fondi europei e cofinanziamento nazionale; i Comuni per la manutenzione.
- **Copertura.** FESR 2021-2027 e 2028-2034 (adattamento al clima, infrastrutture verdi), più metà del gettito delle azioni 3 e 4 (0,05-0,13 miliardi).
- **Strumento.** Piano nazionale di ripristino (da inviare alla Commissione) e decreto MASE-MIT sui criteri di riparto.
- **UE.** Richiesto dal regolamento 2024/1991. Compatibile con le regole FESR.
- **Costituzione.** Art. 9 (tutela dell'ambiente anche per le future generazioni, dopo la L. cost. 1/2022) e art. 117 (governo del territorio concorrente): serve l'intesa con le Regioni.
- **Sovrapposizioni.** 03-P4 (consumo di suolo zero e de-impermeabilizzazione): complementare. 03-P6 (sorveglianza del caldo): complementare. 04-P13 (strade a 30 all'ora): stessi quartieri, si possono progettare insieme.

**6. «Mappa delle disuguaglianze ambientali»: sapere chi respira che cosa**
- **Cosa.**
  - ISTAT, ISPRA e ISS pubblicano ogni anno un indice per sezione di censimento che incrocia PM2,5, NO₂, rumore, caldo, verde, vicinanza a siti contaminati e reddito (dati fiscali aggregati, senza dati personali).
  - L'indice diventa criterio obbligatorio di riparto per i fondi ambientali (FESR, bonifiche, verde, aria), come in California.
  - L'UPB valuta ogni anno chi paga e chi riceve per decile le imposte ambientali, la TARI e gli incentivi (auto, casa, energia), allargando la valutazione già prevista per i SAD.
- **Costo.** **0,005-0,01 miliardi** l'anno.
- **Chi paga.** Bilancio dello Stato.
- **Copertura.** RIALLOCAZIONE dagli stanziamenti MASE.
- **Strumento.** Legge ordinaria o collegato ambientale; programma statistico nazionale.
- **UE.** Compatibile; aiuta a rispettare il regolamento 2024/1991 e il Fondo sociale per il clima. GDPR: dati aggregati, soglie minime di frequenza come in 11.
- **Costituzione.** Nessun problema.
- **Sovrapposizioni.** 03-P1, art. 5 (valutazione UPB per decile dei SAD): questa azione la estende. 03-P6 (misura ufficiale della povertà energetica): stesso approccio. Scheda 11 (statistica delle aliquote effettive): stesso modello di garanzie sui dati.

**7. «Chi inquina paga, non il contribuente»: multe UE e sanzioni**
- **Cosa.**
  - Le multe UE per discariche, rifiuti e depuratori sono addebitate per legge alla Regione o al Comune responsabile, con un piano di rientro, salvo che lo Stato non abbia fatto la sua parte. Relazione annuale alle Camere su quanto recuperato.
  - Le sanzioni amministrative ambientali per le imprese (d.lgs. 152/2006) sono legate al fatturato, con un minimo e un massimo, come in materia di concorrenza.
  - Il gettito delle sanzioni va alle bonifiche e alla sorveglianza sanitaria dei siti contaminati (SENTIERI diventa permanente).
- **Costo.** **0**. Risparmio e gettito: **0,01-0,05 miliardi** l'anno [Stima grezza, dipende dalle procedure aperte].
- **Chi paga.** Enti inadempienti e imprese che violano le regole.
- **Copertura.** Non è una copertura per altre aree: va per legge alle bonifiche.
- **Strumento.** Modifica dell'art. 43 L. 234/2012 e della parte sesta del d.lgs. 152/2006.
- **UE.** Compatibile; la direttiva 2024/1203 sulla tutela penale dell'ambiente chiede già sanzioni legate al fatturato per le imprese.
- **Costituzione.** Art. 119 e 120 (poteri sostitutivi e responsabilità degli enti): la rivalsa è già legittima; va garantito il contraddittorio.
- **Sovrapposizioni.** 03-P4 (prevenzione): diversa. Scheda 07 (giustizia) se tocca i reati ambientali: da verificare.

**Riepilogo.** Le azioni 1, 2, 6 e 7 costano poco o nulla al bilancio. Le azioni 3 e 4 sono coperture nuove per **0,1-0,27 miliardi** l'anno, pagate quasi solo dal 10% più ricco. L'azione 5 costa 0,15-0,3 miliardi, coperti da fondi europei e da metà del gettito di 3 e 4.

---

## Scelte politiche aperte

1. **La TARI deve seguire il reddito o i rifiuti?**
   - (a) Più bonus legati all'ISEE: aiuta chi ha poco ma non premia chi ricicla.
   - (b) Tariffa puntuale per tutti: premia chi produce meno rifiuti ma rischia di pesare sulle famiglie numerose.
   - (c) Tutte e due, con le tutele dell'azione 2: più complicata da spiegare.
2. **Lussi inquinanti: tassare o vietare?**
   - (a) Tassare (azioni 3 e 4): porta gettito, ma chi è molto ricco continua a volare e a comprare.
   - (b) Vietare i voli privati sulle tratte coperte da un treno in meno di 2 ore e mezza, come la Francia ha fatto per i voli di linea: effetto ambientale più forte, nessun gettito, rischio giuridico (libertà d'impresa e regole UE sul trasporto aereo).
   - (c) Solo trasparenza: pubblicare le emissioni dei voli privati per aeroporto.
3. **Superbollo: tenerlo, abolirlo o trasformarlo?**
   - (a) Tenerlo: circa 100-250 milioni l'anno, pagati da chi ha auto potenti.
   - (b) Abolirlo, come chiede il Governo: costa gettito e premia i più ricchi.
   - (c) Trasformarlo in un malus all'acquisto legato a CO₂ e peso (azione 4): colpisce le auto nuove, non chi ha un'auto vecchia potente.
4. **Zone a basse emissioni nelle città: esenzioni per chi ha poco?**
   - (a) Nessuna esenzione, con aiuti per cambiare auto: più efficace per l'aria, ma pesa su chi ha un'auto vecchia e poco reddito.
   - (b) Esenzioni temporanee per ISEE basso: più equa, ma l'aria migliora più lentamente proprio dove abitano molte famiglie povere.

---

## Dati mancanti

- **Esposizione per reddito su piccola area.** Nessuno studio nazionale incrocia PM2,5, NO₂, rumore e caldo con il reddito per sezione di censimento. Esistono solo studi su singole città (Torino, Roma) e i dati EEA per provincia.
- **Eurostat per quinto.** Le voci su inquinamento e rumore non sono più pubblicate per quinto di reddito, solo per condizione di povertà.
- **Verde per quartiere e reddito.** L'ISTAT pubblica il verde per capoluogo, non per quartiere.
- **TARI per decile di reddito.** L'ISTAT la dà per quinto di spesa; manca per reddito e per territorio insieme. Non si conosce il numero di utenze TARI (base della UR3).
- **Bonus rifiuti 2026.** Non ci sono ancora dati su quante famiglie l'hanno ricevuto e per quale importo.
- **Tariffa puntuale.** Il censimento ISPRA più recente che ho trovato è del 2022. Nessuno studio misura gli effetti per reddito e per numero di componenti.
- **Gettito** di ecotassa, superbollo e imposta sugli aerotaxi: non pubblicato in modo verificabile. Le immatricolazioni per classe di CO₂ e peso servono per stimare l'azione 4.
- **Voli privati 2023-2025** e passeggeri per volo: servono i dati Eurocontrol o ENAC.
- **Incentivi auto 2025** per ISEE e per territorio: il MASE non li ha pubblicati.
- **Spesa delle famiglie** per le malattie legate all'inquinamento: non misurata.
- **Tabella francese** degli importi per l'aviazione d'affari (immagine nella notice ufficiale): da trascrivere.
- **Multe UE dopo il 2022** e somme recuperate da Regioni e Comuni con la rivalsa.

---

## Fonti

- ARERA, comunicato «Rifiuti: bonus sociale», 31/7/2025: https://www.arera.it/fileadmin/allegati/com_stampa/25/Comunicato_ARERA_-_Nuovo_bonus_rifiuti.pdf
- ARERA, pagina consumatori sul bonus sociale rifiuti: https://www.arera.it/consumatori/bonus-sociale/bonus-sociale-per-disagio-economico/bonus-sociale-rifiuti-2-1
- EEA, indicatore income-related environmental inequalities: https://www.eea.europa.eu/en/analysis/indicators/income-related-environmental-inequalities-associated
- EEA, Harm to human health from air pollution 2025: https://www.eea.europa.eu/en/analysis/publications/harm-to-human-health-from-air-pollution-burden-of-disease-status-2025
- Eunews, morti da inquinamento 2023: https://www.eunews.it/en/2025/12/01/deaths-from-air-pollution-decrease-in-the-eu-italy-still-ranks-last/
- Eurostat, dataset ilc_mddw01, ilc_mddw02, ilc_mddw04, ilc_mddw05, sdg_11_52, hlth_ehis_cd1i, env_ac_taxind2, env_wasmun: https://ec.europa.eu/eurostat/databrowser/
- ISTAT, Indagine sulle spese delle famiglie, flusso 31_740_DF_DCCV_SPEMEFAM_COICOP_2018_7: https://esploradati.istat.it/
- ISTAT, Ambiente urbano 2024: https://www.istat.it/comunicato-stampa/ambiente-urbano-anno-2024/
- ISPRA, Rifiuti urbani nel 2024: https://www.isprambiente.gov.it/it/istituto-informa/comunicati-stampa/anno-2025/rifiuti-urbani-nel-2024
- ISPRA, popolazione esposta al rumore: https://indicatoriambientali.isprambiente.it/en/node/4950
- IFEL, tariffa puntuale (webinar 2023): https://fondazioneifel.it/component/k2/item/download/5968_2c327982013e07550d07f9a9586042d9
- Cittadinanzattiva, TARI 2025 (via Teleborsa): https://www.teleborsa.it/News/2025/11/26/tari-sempre-piu-cara-in-testa-catania-con-602-euro-la-media-e-di-340-59.html
- World Inequality Report 2022, schede paese: https://wir2022.wid.world/www-site/uploads/2021/12/CountrySheets_WorldInequalityReport2022_-WorldInequalityLab_7Dec.pdf
- Costantino e altri, Toxics 2025: https://pmc.ncbi.nlm.nih.gov/articles/PMC12473610
- Nature Communications 2026, verde urbano in 862 città: https://www.nature.com/articles/s41467-026-71523-8
- Focus, ombra e reddito in nove città: https://www.focus.it/ambiente/ecologia/i-quartieri-piu-ricchi-hanno-piu-alberi
- CE Delft per EPHA, Health costs of air pollution in European cities (2020): https://cedelft.eu/publications/health-costs-of-air-pollution-in-european-cities-and-the-linkage-with-transport/
- ANSA, città italiane e costi dell'inquinamento: https://ansa.it/english/news/2020/10/21/5-italian-cities-in-eu-top-ten-for-air-pollution-costs_c02e1641-7da9-46f8-b0d9-421b70ad0ab0.html
- ISS, SENTIERI 6° rapporto, Epidemiologia & Prevenzione 2023: https://epiprev.it/newsletter/epidemiologia-prevenzione-2023-47-1-2-gennaio-aprile-suppl-1
- Rinnovabili, sintesi SENTIERI: https://www.rinnovabili.it/clima-e-ambiente/inquinamento/si-continua-a-morire-di-contaminazione-presentato-il-sesto-rapporto-sentieri/
- Il Fatto Quotidiano, multe UE 2015-2022: https://www.ilfattoquotidiano.it/2024/09/02/come-buttare-un-miliardo-in-dieci-anni-dai-rifiuti-campani-agli-hotel-sardi-ecco-quanto-ha-pagato-litalia-per-non-aver-rispettato-direttive-ue/7673875/
- Il Post, multa sui rifiuti in Campania (gennaio 2026): https://www.ilpost.it/2026/01/15/multa-rifiuti-unione-europea-campania/
- Legambiente, Ecomafia 2026 (via AGI): https://www.agi.it/cronaca/news/2026-10-02/reati-ambientali-ecomafie-39346652/
- Legambiente, Ecomafia 2025 (via Renewable Matter): https://www.renewablematter.eu/rapporto-ecomafia-2025-reati-ambientali-in-crescita
- Greenpeace, jet privati in Italia (2023, dati 2022): https://www.greenpeace.org/italy/rapporto/17362/le-emissioni-dei-jet-privati-in-italia-e-in-europa/
- Agenzia delle entrate, risposta 393/2023 sull'imposta aerotaxi: https://agenziaentrate.gov.it/portale/documents/20143/5409668/Risposta+n.+393_2023.pdf/5e7e677d-6f0e-df2f-0ab4-53839be9359d
- Ministère de la Transition écologique, notice tarif de solidarité 2026: https://www.ecologie.gouv.fr/sites/default/files/documents/ts_notice_fr_2026.pdf
- Governo olandese, tasse sul trasporto aereo: https://www.rijksoverheid.nl/onderwerpen/luchtvaart/belasting-op-luchtvaart
- Service-public.fr, malus 2025: https://www.service-public.gouv.fr/particuliers/actualites/A17079?lang=fr
- Studio Cataldi, ecotassa: https://www.studiocataldi.it/guide_legali/fisco/ecotassa.asp
- QuiFinanza, superbollo (17/9/2026): https://quifinanza.it/fisco-tasse/superbollo-governo-salvini-2026/1015856/
- Motor1, incentivi auto elettriche 2025 finiti: https://it.motor1.com/news/776808/incentivi-auto-elettriche-2025-finiti/
