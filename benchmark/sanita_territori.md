# Una sanità più equa: dove abiti e in quale ospedale finisci

*Ricerca del 29 novembre 2026 per l'area 06 Salute. Bozza scritta da un agente AI, non rivista da una persona. Calcoli: `dati/script/06b_sanita_territori.py`; dati: `dati/serie/06b_*.csv`, registro `_registro_06b.csv`. Legenda: [Fatto] con fonte; [Stima] calcolo GovernAI; [Valutazione] giudizio.*

## In breve

1. **I LEA migliorano, ma la soglia è bassa.** Nel 2024 18 regioni su 21 superano la sufficienza (60 su 100) in tutte e tre le aree: nel 2022 e nel 2023 erano 13. Restano sotto la Calabria nell'assistenza distrettuale (52), la Sicilia (49) e Bolzano (59) nella prevenzione. Però solo 5 regioni, con il 46% della popolazione, superano 80 in tutte e tre le aree, e nessuna è nel Mezzogiorno. [Fatto; Stima per il conteggio a 80]
2. **La prevenzione oncologica è il divario più grande.** In Calabria fa la mammografia dentro il programma pubblico il 15,2% delle donne invitabili; in Emilia-Romagna il 73,9%. Per il colon-retto la Calabria è al 4,5%, Trento al 56,2%. Nessuna regione del Mezzogiorno raggiunge il 60% nella mammografia. [Fatto]
3. **Chi abita al Sud vive meno anni in buona salute.** In Calabria si contano 52,6 anni in buona salute, a Bolzano 67,9: 15 anni di differenza. Tra Mezzogiorno e Nord sono 3,6 anni. La mortalità evitabile prima dei 75 anni è 20,6 ogni 10.000 abitanti in Campania e 13,2 a Trento. Se il Mezzogiorno avesse il tasso del Nord, morirebbero circa 5.500-6.000 persone in meno ogni anno. [Fatto; Stima per i decessi]
4. **Il Sud paga il Nord per curarsi.** Nel 2025 la mobilità tra regioni vale 3,62 miliardi: 671.000 ricoveri e 19 milioni di prestazioni ambulatoriali. Le regioni del Mezzogiorno in passivo pagano 1,02 miliardi netti alle altre: 50 euro per abitante, 129 in Calabria. Lombardia, Emilia-Romagna e Veneto incassano 1,07 miliardi netti. I ricoveri ad alta complessità sono il 17% dei casi ma il 44% della spesa, e salgono dal 12,8% del 2019. [Fatto, dati Agenas da fonte secondaria; Stima per le somme]
5. **Gli ospedali troppo piccoli operano ancora molti tumori.** Nel 2024 solo 17 ospedali su 214 superano 50 interventi l'anno sul pancreas. Per il retto sono 16 su 527. Nel Sud solo 3 ospedali superano la soglia per il pancreas. Ogni anno circa 10.000 donne sono operate al seno in reparti sotto la soglia di legge di 150 interventi, e 109 strutture ne fanno 5 o meno. [Fatto; Stima per il numero di pazienti]

## 1. I livelli essenziali di assistenza (Nuovo Sistema di Garanzia)

Fonte: Ministero della Salute, *Monitoraggio dei LEA attraverso il Nuovo Sistema di Garanzia, Relazione 2024*, pubblicata il 28/10/2026. Il PDF del Ministero è ripreso su https://storagehub.homnya.net/cmsimage/2026/11/monitoraggio-nsg_2024.pdf (link da Quotidiano Sanità, https://www.quotidianosanita.it/?p=155037). Le tabelle sono immagini: i valori sono trascritti a mano nello script (serie `06b_nsg_punteggi_regioni`, `06b_regioni_equita`).

- **Come si legge.** 27 indicatori «CORE» danno un punteggio da 0 a 100 per area; 60 è la soglia di sufficienza, cioè di adempienza. [Fatto]
- **2024, regioni sotto soglia:** Calabria nell'area distrettuale (52); Sicilia (49) e PA Bolzano (59) nella prevenzione. Molise è esattamente a 60 nell'area ospedaliera. Sotto soglia in almeno un'area c'erano 7 regioni nel 2021, 8 nel 2022, 8 nel 2023 e 3 nel 2024. [Fatto]
- **Il Mezzogiorno resta indietro anche quando è sufficiente.** Il punteggio minimo delle tre aree è sotto 70 in Molise (60), Campania (61), Basilicata (64), Calabria (52), Sicilia (49) e Sardegna (65). Nel Centro-Nord fanno lo stesso solo Valle d'Aosta (63), Bolzano (59) e Marche (65 nella prevenzione). [Fatto]
- **Screening oncologici (P15C, 2024; quota della popolazione bersaglio con un test nel programma organizzato):** in Italia il 51,0% per la cervice, il 50,0% per la mammella e il 33,3% per il colon-retto. In Calabria i valori sono 12,2, 15,2 e 4,5; in Campania 28,7, 29,6 e 14,3; in Sicilia 27,8, 28,9 e 14,6; in Sardegna 35,9, 33,0 e 19,7. A Trento sono 90,3, 74,0 e 56,2; in Emilia-Romagna 74,7, 73,9 e 55,6. Media semplice delle regioni per la mammella: 60,3% al Nord, 37,8% nel Mezzogiorno. [Fatto; Stima per le medie]
- **Rinuncia alle cure (EO01, dato Istat):** è la quota di chi rinuncia a una prestazione per liste d'attesa, distanza o costi. Media italiana 9,8%. È sopra il 10% in tutte le regioni del Centro-Sud e arriva al 16,0% in Sardegna. Nel Nord resta tra 5,3% (Bolzano) e 9,7% (Lombardia). [Fatto]
- **Ospedale:**
  - *Femore operato entro 48 ore negli over 65 (H13C):* Italia 60,5%, da 30,4% in Sardegna e 36,8% in Basilicata a 78,5% in Veneto. Le regioni sotto la soglia di punteggio salgono da 7 nel 2023 a 12 nel 2024, anche perché ora il tempo si conta dall'arrivo in pronto soccorso. [Fatto]
  - *Tagli cesarei primari:* in Italia sono il 21,4% nelle maternità con meno di 1.000 parti e il 22,3% in quelle più grandi, contro tetti del 15% e del 25%. Rispettano entrambi i tetti solo PA Trento e Friuli-Venezia Giulia. Sicilia è al 30,3% e 28,2%, Campania al 26,0% e 30,3%. [Fatto]
  - *Interventi al seno in reparti ad alto volume (H02Z):* Italia 86,6%; Molise 0%, Bolzano 56%, Campania 73,6%. [Fatto]

## 2. La mobilità tra regioni

Fonte: Agenas, portale statistico, report «Mobilità», dati 2025 (https://stat.agenas.it/web/index.php?r=public%2Findex&report=41). Il report è un cruscotto Power BI e non si può scaricare. Le cifre sono riprese dalla sintesi di Quotidiano Sanità (https://www.quotidianosanita.it/?p=154999), che riporta i dati Agenas. **Vanno riscontrate sul portale prima di pubblicarle.** Serie `06b_regioni_equita` e `06b_mobilita_tipi_2025`.

- **Quanto vale.** 2.954 milioni per i ricoveri (circa 671.000) e 665 milioni per la specialistica ambulatoriale (19,15 milioni di prestazioni): in tutto 3,62 miliardi nel 2025. [Fatto]
- **Che cosa si cura fuori regione.** I ricoveri ad alta complessità sono 114.150 (17% dei ricoveri) e costano 1.305 milioni (44% della spesa). Erano il 12,8% dei ricoveri e il 37,8% della spesa nel 2019, il 16,5% e il 43,1% nel 2024. La media e bassa complessità vale 351.000 ricoveri e 942 milioni. I ricoveri a rischio di inappropriatezza sono 75.740 (145 milioni). La mobilità «casuale», di chi si ammala in vacanza o al lavoro, vale 105.000 ricoveri e 478 milioni. [Fatto]
- **Chi paga e chi incassa (saldo tra ricoveri e specialistica):**
  - *Incassano:* Lombardia +486 milioni, Emilia-Romagna +423, Veneto +166, Toscana +48, Molise +42.
  - *Pagano:* Campania −250, Calabria −237, Sicilia −175, Puglia −151, Liguria −82, Abruzzo −77, Sardegna −68, Basilicata −66.
  - *Per abitante:* Calabria −129 euro, Basilicata −125, Abruzzo −61; Emilia-Romagna +95, Lombardia +48. [Fatto; Stima per i valori per abitante, con la popolazione Eurostat al 1/1/2025]
- **Quanto paga il Sud.** Il saldo del Mezzogiorno è di −982 milioni netti, cioè −50 euro per abitante. Le sole regioni del Sud in passivo pagano 1,02 miliardi; il Nord incassa +953 milioni netti. [Stima] Il dato più alto spesso citato, 5,15 miliardi nel 2023 (GIMBE, su dati del riparto del Fondo sanitario), misura un'altra cosa: comprende tutte le voci e i flussi lordi, non i saldi. Non va confrontato con questi numeri. [Fatto]
- **Legame con i LEA.** Tra le 21 regioni il punteggio NSG minimo e il saldo di mobilità per abitante sono correlati (r = 0,45). Il legame è moderato: c'è, ma non basta da solo a spiegare chi parte. [Stima]
- **Nota tecnica.** Nella sintesi i saldi dei ricoveri sommano a −50 milioni invece che a zero. Verosimilmente la differenza corrisponde agli ospedali fuori dai servizi regionali (Bambino Gesù, ACISMOM). [Valutazione]

## 3. Gli esiti per regione

Fonte: Istat, *Rapporto BES 2026*, cap. 1 Salute, tavola «Indicatori per regione e ripartizione geografica», https://www.istat.it/wp-content/uploads/2026/10/01-Salute.pdf. Eurostat hlth_cd_apr per il confronto europeo (scaricato in diretta).

- **Speranza di vita alla nascita (2025):** Italia 83,7 anni; Campania 82,1, PA Trento 85,0. Il Mezzogiorno (82,8) ha 1,4 anni in meno del Nord (84,2). [Fatto]
- **Speranza di vita in buona salute (2025):** Italia 59,1 anni; Calabria 52,6, Basilicata 54,9, Sicilia 55,9; Bolzano 67,9, Trento 62,7. Il Mezzogiorno (56,7) ha 3,6 anni in meno del Nord (60,3): il divario è due volte e mezzo quello della speranza di vita. [Fatto]
- **Mortalità evitabile tra 0 e 74 anni (2023, tassi standardizzati ogni 10.000 abitanti):** Italia 16,0; Campania 20,6, Calabria 18,7, Molise 18,1; Trento 13,2, Veneto e Bolzano 13,3. Il Mezzogiorno è a 18,1, il Nord a 14,7: +23%. [Fatto] Applicando la differenza a circa 16-17 milioni di residenti del Mezzogiorno sotto i 75 anni si ottengono circa 5.500-6.000 decessi l'anno in più. È un ordine di grandezza: molti di questi decessi dipendono da stili di vita e reddito, non dal servizio sanitario. [Stima]
- **L'Italia nel complesso va bene.** Mortalità evitabile 160 ogni 100.000 contro 238 nella UE (2023); trattabile 62 contro 87. Il problema italiano è la distribuzione, non la media. Eurostat non pubblica questo dato per le regioni italiane. [Fatto]
- **Mortalità infantile (2023, ogni 1.000 nati vivi):** Sicilia 3,7, Campania 3,3, Italia 2,6. [Fatto]

## 4. Le differenze tra ospedali (PNE)

Fonte: Agenas, *Programma Nazionale Esiti, edizione 2025* (dati 2024), PDF da https://certifico.com/component/attachments/download/46442. Il rapporto ufficiale è presentato su https://pne.agenas.it/. Serie `06b_pne_volumi_strutture`.

**Limite importante.** Il PNE mostra i risultati ospedale per ospedale sul suo sito, ma non li pubblica come file scaricabile. Qui si usano i totali e le distribuzioni del rapporto. Non ho calcolato quanti singoli ospedali rispettano lo standard delle 48 ore per il femore o le soglie sui cesarei: per farlo servono i dati per struttura (vedi «Che cosa i dati non dicono»).

| Intervento (soglia annua) | Ospedali sopra soglia 2024 | Quota di casi negli ospedali sopra soglia | Pazienti in ospedali sotto soglia [Stima] |
|---|---|---|---|
| Seno (150, DM 70/2015) | 168 su 415 (123 su 717 nel 2015) | 85% (68% nel 2015) | circa 10.100 |
| Colon (50, letteratura) | 192 su 656 | 68% | circa 8.500 |
| Prostata (50) | 137 su 352 | 82% | circa 3.800 |
| Polmone (96) | 51 su 169 | 75% | circa 3.700 |
| Retto (50) | 16 su 527 (30 su 635 nel 2015) | 22% (30% nel 2015) | circa 5.600 |
| Pancreas (50) | 17 su 214 | 54% | circa 1.800 |
| Bypass coronarico (200, DM 70) | 15 (23 nel 2015) | 29% (41% nel 2015) | n.d. |
| Colecistectomia (100, DM 70) | 436 | 84% | n.d. |

Le cifre della tabella sono [Fatto]; l'ultima colonna è [Stima].

- **Seno.** Nel 2024 ci sono ancora 109 strutture con 5 interventi o meno l'anno (211 nel 2015). La quota di casi in reparti ad alto volume è del 95% al Centro, del 91% al Nord e dell'85% nel Sud e nelle Isole. [Fatto]
- **Pancreas.** 3 pazienti su 10 sono operati in ospedali con meno di 30 interventi l'anno. Dei 17 ospedali sopra soglia, 9 sono al Nord, 5 al Centro e 3 nel Sud e nelle Isole, dove trattano solo il 28% dei casi. [Fatto]
- **Retto.** 4 pazienti su 10 sono operati in ospedali con meno di 20 interventi l'anno, e la situazione peggiora rispetto al 2015. [Fatto]
- **Punti nascita.** Sono 406 (530 nel 2015); il 63% dei parti avviene in centri con almeno 1.000 parti, il 9% in centri sotto 500. Esclusi i centri sotto 500 parti, rispetta il tetto dei cesarei il 70% dei centri sopra 1.000 parti e solo il 14% di quelli tra 500 e 1.000. [Fatto]
- **Interventi tempo-dipendenti.**
  - *Femore:* misurato in ore, l'intervento entro 48 ore è passato da una mediana ospedaliera del 52% (2020) a oltre il 60% (2024). Basilicata e Sardegna restano lontane dallo standard. [Fatto]
  - *Infarto con angioplastica entro 90 minuti:* mediana del 63%; quasi tutte le strutture di Basilicata e Sardegna sono sotto la soglia del 60%. Per i residenti di aree di dieci regioni, quasi tutte del Centro-Sud, la quota scende sotto il 40%. [Fatto]
- **Esiti.** La mortalità a 30 giorni dopo un infarto è in media del 6,8%, con aree più alte sia al Nord sia al Sud. Per l'ictus ischemico la mortalità a 30 giorni supera la soglia NSG del 12,9% in aree di Basilicata, Calabria, Campania, Emilia-Romagna, Lazio, Liguria, Molise e Sicilia. [Fatto]
- **Valutazione complessiva (treemap).** Il PNE ha valutato 871 ospedali su 1.117. Hanno livelli bassi o molto bassi 14 strutture, tutte piccole. Gli ospedali con livelli alti in tutte le aree sono poco più del 10%. L'area con più giudizi bassi è gravidanza e parto (29%). [Fatto]

## 5. Quante regioni rispettano oggi uno standard candidato

Elaborazione GovernAI sulla serie `06b_standard_regioni`, sullo schema del calcolo per tribunale in `07e_giustizia_sla.py`. Le soglie segnate come ipotesi non sono norme.

| Standard | Regioni che lo rispettano | Di cui nel Mezzogiorno (su 8) | Popolazione coperta |
|---|---|---|---|
| LEA ≥ 60 in tutte le aree (norma) | 18/21 | 6 | 88% (Mezzogiorno 66%) |
| LEA ≥ 80 in tutte le aree (ipotesi) | 5/21 | 0 | 46% |
| Mammografia ≥ 60% della popolazione bersaglio (ipotesi) | 6/21 | 0 | 41% |
| Tre screening sopra la media italiana (ipotesi) | 8/21 | 0 | 51% |
| Femore entro 48 ore ≥ 60% (DM 70, applicato alla regione) | 9/21 | 1 (Puglia) | 50% |
| Cesarei entro i tetti del DM 70 | 2/21 | 0 | 3% |
| Seno: ≥ 90% dei casi in reparti con più di 150 interventi (ipotesi) | 8/21 | 2 | 26% |
| Rinuncia alle cure ≤ 9% (ipotesi) | 9/21 | 0 | 36% |
| Saldo di mobilità non peggiore di −20 euro per abitante (ipotesi) | 10/21 | 1 (Molise) | 60% (Mezzogiorno 1,5%) |
| Speranza di vita in buona salute ≥ media italiana (ipotesi) | 13/21 | 1 (Abruzzo) | 61% |

[Stima] **Lettura:** appena si alza l'asticella sopra la sufficienza LEA, il Mezzogiorno scompare. Su screening, cesarei e rinuncia alle cure nessuna regione del Sud raggiunge oggi lo standard. [Valutazione]

## Che cosa i dati non dicono

- **I dati per singolo ospedale non sono scaricabili.** Il sito PNE li mostra e ha un'interfaccia pubblica di interrogazione, che non ho interrogato in modo automatico. Con quei dati si potrebbe contare quanti ospedali (e di quali ASL) rispettano le 48 ore per il femore, i tetti sui cesarei e le soglie di volume, come per i tribunali. Va chiesto ad Agenas un file aperto, oppure va autorizzato lo scaricamento dal sito.
- **Il NSG misura le regioni, non le ASL.** Dentro la stessa regione ci sono aree molto diverse, come il PNE mostra per femore e infarto. La soglia di 60 è stata giudicata bassa da più osservatori.
- **I saldi di mobilità non sono verificati sul primario.** Vengono da una sintesi giornalistica dei dati Agenas e non separano la mobilità «buona» (alta specialità, centri di riferimento) da quella evitabile per singola regione. Non si sa quanto spendono le famiglie per viaggio e alloggio.
- **Copertura degli screening e prevenzione reale non coincidono.** Il NSG conta solo i test fatti dentro il programma pubblico. Chi fa la mammografia privatamente non è contato: nel Sud la copertura reale è un po' più alta di quella misurata (sorveglianza PASSI dell'ISS, non scaricata qui).
- **Volume e qualità non sono la stessa cosa.** La soglia di volume indica dove gli esiti sono mediamente migliori, non che ogni piccolo reparto sia peggiore. Spostare interventi lontano da casa ha costi per i pazienti più fragili.
- **Molti divari non dipendono dalla sanità.** Mortalità evitabile e anni in buona salute dipendono anche da reddito, istruzione, fumo, peso e sedentarietà, più diffusi al Sud secondo il BES. La sanità spiega solo una parte del divario.
- **Le serie non sono del tutto confrontabili.** Il NSG 2024 cambia alcuni indicatori (per esempio il femore conta dall'arrivo in pronto soccorso), quindi il confronto con gli anni precedenti va fatto con cautela.

## Azioni candidate

Il programma già copre i tempi d'attesa (06-C1), il personale (06-C2), le Case della Comunità (06-C3), la non autosufficienza (06-C4), la salute mentale (06-C5), la prevenzione e i farmaci (06-C6), l'assistenza domiciliare (06-C8), le scuole (06-C9) e l'automazione degli uffici (06-C10). Manca un'azione che leghi le risorse ai divari territoriali e alla qualità dei singoli ospedali.

**Vincoli costituzionali.**
- La tutela della salute è materia concorrente (art. 117, c. 3): le Regioni organizzano i servizi.
- La «determinazione dei livelli essenziali delle prestazioni» spetta allo Stato (art. 117, c. 2, lett. m). I LEA sono quindi uno standard nazionale vincolante.
- Il Governo può sostituirsi agli organi regionali per tutelare «i livelli essenziali delle prestazioni» (art. 120, c. 2), nel rispetto della leale collaborazione e con una procedura stabilita dalla legge.
- Gli standard ospedalieri del DM 70/2015 sono un regolamento statale adottato d'intesa con le Regioni.

| # | Azione | Che cosa cambia | Costo o risparmio l'anno | Dove |
|---|---|---|---|---|
| 1 | **Piano di rientro sui LEA, non solo sui conti** | Se una regione resta sotto 60 in un'area per due anni, o sotto 70 per tre, scatta un piano con obiettivi annuali e l'affiancamento di Agenas. Se il piano fallisce, lo Stato esercita il potere sostitutivo sulla singola funzione, per esempio inviti agli screening tramite piattaforma nazionale o rete del femore, non sull'intera regione. Oggi riguarderebbe Calabria, Sicilia e Bolzano, più le 6 regioni con un'area sotto 70. | 10-20 milioni (squadre Agenas e tutoraggio) [Stima] | Nuova proposta; si collega ai poteri sostitutivi di 06-C3 |
| 2 | **Screening che arrivano a tutti** | Il fondo per la prevenzione oncologica di 06-C6 (300 milioni) si ripartisce in base al divario: chi è più indietro riceve di più, a condizione di invitare tutti per lettera o SMS, con il Fascicolo sanitario e il CUP. Obiettivo: mammografia ≥ 50% entro il 2029 in Campania, Calabria, Sicilia, Sardegna e Molise. | 50-100 milioni in più di test in quelle regioni, dentro i 300 milioni di 06-C6 [Stima] | Modifica di 06-C6 |
| 3 | **Reti per la chirurgia complessa, con soglie di volume per legge** | La revisione del DM 70 estende le soglie a pancreas, retto, polmone, colon, esofago e stomaco. Il SSN paga questi interventi solo negli ospedali della rete regionale o interregionale sopra soglia, o legati a un centro di riferimento. Almeno un centro per pancreas e retto in ogni macroarea del Sud, scelto sui dati PNE. Standard vincolanti anche per femore entro 48 ore e infarto entro 90 minuti. | Costo quasi nullo. Rimborso del viaggio a paziente e accompagnatore per circa 20.000-30.000 casi a 500-1.000 euro: 10-30 milioni [Stima]. Il guadagno è in vite: circa 30.000 pazienti l'anno oggi operati sotto soglia (tabella PNE) | Nuova proposta |
| 4 | **Riportare a casa le cure che si possono fare a casa** | Ogni regione con saldo peggiore di −40 euro per abitante concorda con le regioni che la attraggono un piano per i ricoveri di media e bassa complessità e per la specialistica (942 + 665 milioni in tutta Italia). Si fissano volumi da recuperare, gemellaggi tra équipe (medici del Nord che operano al Sud) e tariffe di mobilità ridotte per i casi inappropriati (145 milioni). | Per lo Stato è un trasferimento: 100-250 milioni restano ogni anno ai servizi del Sud se la fuga a bassa complessità cala del 20-30% [Stima, incerta: manca il dettaglio per regione]. Le famiglie risparmiano viaggi | Nuova proposta |
| 5 | **Ogni ospedale in chiaro** | Agenas pubblica il PNE in formato aperto (ospedale, indicatore, anno) e il Ministero il NSG per ASL. Al momento della prenotazione il CUP e il Fascicolo sanitario mostrano un semaforo sugli esiti della struttura. La Corte dei conti verifica ogni anno i progressi del Mezzogiorno. | 1-3 milioni [Stima] | Modifica di 06-C1 e 06-C10 |

**Ordine di grandezza complessivo:** 70-150 milioni l'anno, oltre allo spostamento dentro i 300 milioni di 06-C6. È meno dello 0,1% del Fondo sanitario nazionale. Il risparmio vero è indiretto: meno mobilità pagata dal Sud, meno complicanze dove si opera sotto soglia, meno rinunce alle cure. [Stima]

## Le scelte politiche che i dati non decidono [Valutazione]

1. **Vicinanza o concentrazione.** Chiudere o riconvertire piccoli reparti chirurgici e punti nascita migliora gli esiti medi, ma allunga le distanze nelle aree interne. Serve decidere quali eccezioni ammettere (isole, montagna).
2. **Quanto è forte lo Stato con le Regioni.** Usare il potere sostitutivo su singole funzioni, non solo commissariare i conti, tocca l'autonomia regionale e il dibattito sull'autonomia differenziata.
3. **Chi paga la mobilità.** Lasciare che i soldi seguano il paziente premia chi attrae. Limitare i flussi rischia di togliere cure migliori a chi sceglie di partire. Il punto d'equilibrio è politico.
