# Agricoltura e cibo più equi: quanto guadagni (chi produce e chi mangia)

*Nota di ricerca del 5 dicembre 2026 per l'area 03 (ambiente e agricoltura). Bozza scritta da un agente AI, non rivista da una persona. Non rifà 03-P5 «Contratto agro-climatico» (pagamenti per risultati, fondo mutualistico, biometano), 03-P1 e le coperture già nel menu sul gasolio agricolo (SAD02, SAD13), sui fertilizzanti (SAD07), sulle società agricole sopra 1 mln di ricavi (SF25) e sull'IVA ridotta (SF15). Per le mense rimanda a 05-C12 (mensa gratuita sotto ISEE 15.000). Dove le azioni si sovrappongono lo dico.*

Script nuovo: `dati/script/03i_agricoltura_redditi.py` (gira in circa un minuto; registro `dati/serie/_registro_03i.csv`). Serie in `dati/serie/`:
- lette dal PDF della Commissione europea sui pagamenti diretti (esercizio 2023): `03i_pac_classi_importo` (Italia, Francia, Spagna, Germania, UE 27; solo classi, nessun nome) e `03i_pac_concentrazione` (calcolata);
- scaricate da Eurostat: `03i_reddito_agricolo_vs_salari` (aact_eaa01, aact_ali01, nama_10_fte), `03i_reddito_agricolo_reale_ula` (sdg_02_20), `03i_pasto_proteico` (ilc_mdes03), `03i_inflazione_alimentare` (prc_hicp_aind), `03i_livello_prezzi_alimentari` (prc_ppp_ind), `03i_spesa_alimentare_quinti_ue` (hbs_str_t223);
- scaricate dalla banca dati ONU degli indicatori SDG: `03i_insicurezza_alimentare_fies` (stime FAO, indicatore 2.1.2);
- trascritte da documenti: `03i_cifre_trascritte` (50 cifre con fonte e URL).

Legenda: **[Fatto]** dato ufficiale, testo normativo o risultato pubblicato; **[Stima]** calcolo GovernAI con ipotesi dichiarate; **[Valutazione]** giudizio.

Fonti lette in testo integrale: Commissione europea, *Distribution of direct aid to farmers - indicative figures, financial year 2023* (luglio 2025); ISTAT, *Spese per consumi delle famiglie 2025* (8/10/2026); ISTAT, *Prezzi al consumo, dicembre 2022* (12/1/2023), parte sulle classi di spesa; ICQRF, *Relazione sull'attività di contrasto alle pratiche commerciali sleali 2024*; MEF, *Rapporto annuale sulle spese fiscali 2025* (giugno 2026), Missione 9 e tributi locali; CREA, *Factsheet RICA 2022* (2023); Piano strategico PAC Italia, schede degli interventi sui pagamenti diretti (BISS, CRISS). Lette solo nella sintesi web o in fonti secondarie: ISMEA, *Rapporto agroalimentare 2024* (catena del valore, via Il Sole 24 Ore e Cuneodice); decreto MASAF del giugno 2026 sulla Carta «Dedicata a te» (via stampa specializzata); AGEA sul Fondo nazionale indigenti e sul FSE+; ICQRF, attività 2025 (via Vinetur); Cittadinanzattiva, IX indagine sulle mense.

---

## In breve

1. **[Fatto] Pochi prendono quasi tutta la PAC.** Nel 2023 i pagamenti diretti in Italia sono **3,55 mld** a **724.800** beneficiari. L'**80%** riceve meno di 5.000 euro e incassa insieme il **22,5%**. Il **10%** che riceve di più incassa il **61,9%**; l'1% (circa 7.250) il **21,6%**. In Francia il 10% più alto prende il 32,9% (Commissione europea; serie `03i_pac_concentrazione`).
2. **[Stima] Un tetto vero libererebbe poco, ma sarebbe un segnale.** I **2.297** beneficiari sopra 100.000 euro ricevono **431 mln**. Un tetto a 100.000 euro toglierebbe al massimo **0,20 mld** l'anno, prima di dedurre il costo del lavoro come prevede il regolamento UE. Con un taglio del 25% tra 50.000 e 100.000 euro si aggiungono circa **0,06 mld**.
3. **[Fatto] In media il reddito agricolo ha raggiunto i salari, ma la media nasconde i piccoli.** Il reddito d'impresa per unità di lavoro familiare è passato dal **70%** del salario medio (2019) al **109%** (2025, dato provvisorio; Eurostat). Ma nel 2022 la RICA stimava circa **24.000 euro** per unità di lavoro, contro 26.660 negli altri settori. Il divario è maggiore nelle aziende piccole e al Sud. Nell'olivicoltura gli aiuti valevano il **101%** del reddito operativo (CREA).
4. **[Fatto] Il valore resta a valle.** Su 100 euro spesi per prodotti alimentari trasformati, all'agricoltore restano **1,5 euro** di margine netto. Al commercio, alla distribuzione e ai trasporti ne restano 13,1. Sui prodotti freschi l'agricoltore tiene circa **7 euro** (ISMEA, Rapporto 2024).
5. **[Fatto] La legge sulle pratiche sleali c'è, ma morde poco.** Nel 2024 l'ICQRF ha fatto **809** controlli e **564** contestazioni. Solo **una** riguardava i prezzi imposti sotto i costi di produzione. Le denunce sono state **25**. Le sanzioni irrogate nell'anno valgono circa **0,66 mln** di euro, contro un massimo di legge del 10% del fatturato. Nel 2025 i controlli salgono a 3.536 (fonte secondaria).
6. **[Fatto] Chi ha poco paga di più l'inflazione del cibo.** Nel 2022 l'inflazione è stata del **12,1%** per le famiglie che spendono meno e del **7,2%** per quelle che spendono di più (ISTAT). Per le prime gli alimentari pesano il **33%** del paniere, per le seconde il **16,5%**. Tra il 2021 e il 2024 i prezzi degli alimentari sono saliti del **23,5%**, l'indice generale del 16,5% (Eurostat).
7. **[Fatto] Un italiano su undici non può permettersi un pasto proteico ogni due giorni.** Nel 2025 è il **9,3%** (UE 8,5%). Tra chi è sotto la soglia di povertà è il **18,4%**; nelle coppie povere con tre o più figli il **27,9%**; tra gli anziani soli il **13,2%** (Eurostat). Nel 2025 il **29,4%** delle famiglie ha ridotto quantità o qualità del cibo; al Sud il cibo assorbe il **25,4%** della spesa (ISTAT).
8. **[Fatto] Gli aiuti alimentari sono piccoli e una tantum.** La Carta «Dedicata a te» dà **500 euro l'anno** a circa **1,18 milioni** di famiglie (591 mln nel 2026). Del 2025 sono rimasti **91 mln** non usati, circa il 18%. Il Fondo nazionale indigenti vale 55 mln l'anno. Le famiglie in povertà assoluta sono **2,1 milioni** (ISTAT, 2025).

---

## 1. Chi riceve la PAC

**Pagamenti diretti per classe di importo, esercizio finanziario 2023** (Commissione europea; serie `03i_pac_classi_importo`).

| Italia | Beneficiari | % beneficiari | Pagamenti (mln €) | % pagamenti | Media (€) |
|---|---|---|---|---|---|
| sotto 1.250 € | 356.760 | 49,2 | 236 | 6,6 | 662 |
| 1.250-5.000 € | 222.995 | 30,7 | 564 | 15,9 | 2.528 |
| 5.000-20.000 € | 109.509 | 15,1 | 1.069 | 30,1 | 9.765 |
| 20.000-50.000 € | 26.641 | 3,7 | 806 | 22,7 | 30.248 |
| 50.000-100.000 € | 6.599 | 0,9 | 448 | 12,6 | 67.896 |
| 100.000-500.000 € | 2.242 | 0,3 | 357 | 10,0 | 159.300 |
| oltre 500.000 € | 55 | 0,01 | 74 | 2,1 | 1.351.564 |
| **Totale** | **724.801** | 100 | **3.554** | 100 | 4.904 |

(Le righe sono somme delle classi del PDF; la classe «sotto zero», 794 recuperi per −0,7 mln, è compresa nel totale.)

- **[Fatto]** L'esercizio 2023 paga le domande 2022: è l'ultimo anno della PAC 2015-2022, **prima** del Piano strategico 2023-2027. Non contiene ancora il pagamento redistributivo. I dati 2024 non sono ancora pubblicati dalla Commissione (pagina «direct aid breakdown», consultata il 5/12/2026).
- **[Fatto] Confronto** (serie `03i_pac_concentrazione`):

| | Italia | Francia | Spagna | Germania | UE 27 |
|---|---|---|---|---|---|
| Beneficiari | 724.801 | 306.295 | 617.060 | 301.094 | 5.830.084 |
| Pagamenti (mln €) | 3.554 | 6.903 | 5.074 | 4.552 | 38.151 |
| Quota al 1% più alto | **21,6%** | 6,9% | 16,2% | 20,1% | 20,9% |
| Quota al 10% più alto | **61,9%** | 32,9% | 56,1% | 50,5% | 62,7% |
| Beneficiari sotto 5.000 € | 80,0% | 26,6% | 66,9% | 46,9% | 74,9% |
| Beneficiari sopra 100.000 € | 2.297 | 2.871 | 3.669 | 5.275 | 29.332 |
| Eccedenza oltre 100.000 € (mln) | **202** | 177 | 288 | 675 | 3.121 |

- **[Stima]** Le quote del 1% e del 10% sono calcolate interpolando dentro la classe: l'errore è di qualche decimo. L'eccedenza oltre 100.000 e 150.000 euro è esatta, perché i tetti coincidono con i bordi delle classi.
- **[Fatto] Cosa cambia dal 2023.** Il Piano strategico italiano ha introdotto il **sostegno redistributivo (CRISS)**: **81,7 euro/ha** sui primi 14 ettari, solo per aziende tra 0,5 e 50 ettari. Vale il **10%** dei pagamenti diretti, il minimo UE. Il Piano stesso scrive che, senza sostegno, le aziende fino a 50 ettari avrebbero un reddito per unità di lavoro sotto il resto dell'economia, con un divario che cala al crescere della dimensione. La dimensione media è di quasi 14 ettari (PSP Italia, schede PD 01 e PD 02).
- **[Fatto, da verificare sul testo del PSP]** L'Italia applica una riduzione dei pagamenti di base sopra 60.000 euro e un tetto a 100.000 euro dopo la deduzione del costo del lavoro. Non sono riuscito a leggere il punto nel testo integrale: va controllato prima di scrivere la proposta.
- **[Fatto, da verificare]** La proposta della Commissione per la PAC dopo il 2027 (luglio 2025) prevede un taglio progressivo sopra 20.000 euro e un tetto di 100.000 euro per beneficiario. Il negoziato è in corso.
- **[Valutazione]** Il problema italiano non è il «grande latifondo» come in Germania o in Spagna: i beneficiari sopra 100.000 euro sono pochi. Il problema è la **coda lunga dei piccolissimi**: 357.000 beneficiari prendono in media 662 euro. Per loro la PAC è quasi irrilevante come reddito e costa in burocrazia. E la quota del 10% più alto resta tra le più alte d'Europa.

## 2. Quanto guadagna chi coltiva

**Reddito agricolo per unità di lavoro rispetto alla retribuzione media per dipendente a tempo pieno** (serie `03i_reddito_agricolo_vs_salari`).

| % del salario medio | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|
| Italia, reddito d'impresa per unità di lavoro familiare | **69,8** | 69,3 | 67,6 | 84,5 | 76,0 | 97,8 | **108,9** |
| Italia, reddito dei fattori per unità di lavoro totale | 78,8 | 81,9 | 78,5 | 90,2 | 83,8 | 97,7 | 103,5 |
| UE 27, reddito d'impresa per unità di lavoro familiare | 51,3 | 54,2 | 58,0 | 70,4 | 59,5 | 59,2 | 66,5 |
| Francia, idem | 96,0 | 87,7 | 111,3 | 145,8 | 103,4 | 71,2 | 96,4 |

- **[Fatto]** Eurostat, conti economici dell'agricoltura (`aact_eaa01`, `aact_ali01`) e `nama_10_fte`. È lo stesso approccio dell'indicatore PAC «reddito agricolo rispetto al salario medio». In Italia nel 2025 il reddito d'impresa è di **25,4 mld** per **682.500** unità di lavoro non salariate: circa **37.250 euro** ciascuna, contro un salario medio di 34.213 euro. Il 2024 e il 2025 sono stime e possono cambiare.
- **[Fatto]** L'indicatore A di Eurostat (reddito reale dei fattori per unità di lavoro) è a **129,9** nel 2025 (2020 = 100), contro 117,4 nella UE (`sdg_02_20`). Il lavoro agricolo totale resta stabile (1,07 milioni di unità nel 2019 e nel 2025), ma quello familiare cala da 720.000 a 682.500.
- **[Fatto] La media nasconde molto.** Secondo la RICA il reddito operativo per unità di lavoro sfiora i **24.000 euro** nel 2022, contro una retribuzione media di 26.660 euro negli altri settori. Latte bovino, granivori, grandi aziende e Nord sono sopra la media dei salari; olivicoltura, frutta, orto-floricoltura, piccole aziende e Mezzogiorno sono sotto. Nell'olivicoltura gli aiuti pubblici valgono il **101%** del reddito operativo nel 2022: senza aiuti il reddito sarebbe zero (CREA, Factsheet RICA 2022, pp. 35-38).
- **[Fatto] Il peso dei sussidi.** In Italia gli altri sussidi alla produzione (soprattutto PAC) valgono il **16%** del reddito dei fattori nel 2025, contro il 25% nel 2019. Nella UE il 24%.
- **[Valutazione]** Il problema del reddito agricolo in Italia è di **distribuzione e di volatilità**, non di media. Il buon 2024-2025 viene da prezzi alti di alcuni prodotti. Gli anni cattivi (2020-2021, 2023) colpiscono di più i piccoli e il Sud.

## 3. Quanto resta all'agricoltore di 100 euro di spesa

- **[Fatto] Prodotti trasformati** (ISMEA, Rapporto 2024): valore aggiunto dell'agricoltura **4,4 euro**, margine operativo netto **1,5 euro**. Industria alimentare: 9,7 e 2,2. Commercio, distribuzione e trasporti: **30,1** e **13,1**.
- **[Fatto] Prodotti freschi**: all'agricoltore meno di 20 euro di valore aggiunto e circa **7 euro** di margine netto; al commercio e ai trasporti circa 19 (Il Sole 24 Ore, 21/11/2024). Nell'edizione 2018 erano 22 euro di valore aggiunto e 6,3 di margine. Le definizioni cambiano tra le edizioni: non confrontare i numeri alla lettera.
- **[Valutazione]** I numeri sono coerenti tra loro: la quota agricola è bassa e non cresce. Non dicono però che i margini della distribuzione siano «troppo alti»: dentro i 13 euro ci sono anche affitti, energia e perdite. Manca in Italia un osservatorio pubblico che pubblichi ogni anno prezzi e margini per prodotto, come quello francese.

## 4. Pratiche sleali e prezzi sotto i costi

- **[Fatto] La legge.** Il d.lgs. 198/2021 recepisce la direttiva UE 2019/633 e va oltre: vieta di imporre prezzi sotto i costi di produzione e definisce il «costo medio di produzione» da ISMEA. Le sanzioni arrivano fino al **10% del fatturato**, con minimi tra 1.000 e 30.000 euro. Le denunce possono arrivare anche dalle organizzazioni di categoria.
- **[Fatto] I controlli 2024** (ICQRF, tabb. 1-3):
  - 809 controlli (178 ispezioni), 325 operatori, **57 irregolari**, 564 contestazioni;
  - il **70%** delle contestazioni è nel lattiero-caseario (396), poi l'ortofrutta (93);
  - le violazioni: modifica unilaterale del contratto **236**, ritardi di pagamento **164**, nessun contratto scritto **80**, prezzi sotto i costi o condizioni gravose **1**;
  - **25** denunce in tutto l'anno;
  - sanzioni irrogate: 26 ordinanze per circa **0,66 mln** di euro (somma GovernAI), quasi tutte su indagini del 2022-2023. La più alta è di 74.145 euro.
- **[Fatto]** Nel 2025 i controlli sulle pratiche sleali salgono a **3.536** (488 nel 2023), secondo il rapporto di attività ICQRF ripreso dalla stampa.
- **[Valutazione]** La legge è tra le più severe d'Europa sulla carta, ma il divieto di prezzi sotto i costi non viene quasi applicato. Le ragioni probabili: chi vende teme di perdere il cliente e non denuncia; il «costo medio di produzione» ISMEA esiste per poche filiere; le sanzioni sono applicate al minimo. Le sanzioni non sono pubblicate in forma aperta e ricercabile.

## 5. Agevolazioni fiscali agricole: quanto costano e a chi vanno

| Misura (MEF, Rapporto spese fiscali 2025) | Costo annuo (mln €) | Chi ne beneficia |
|---|---|---|
| Gasolio agricolo al 22% dell'accisa (Tab. A, punto 5 TUA) | **1.107** | proporzionale al gasolio: più alle aziende meccanizzate e grandi |
| IVA: regime speciale con detrazione forfettaria (art. 34 DPR 633/1972) | **500** | produttori in regime speciale; maggiore se le percentuali superano l'IVA pagata davvero |
| IMU: esenzione terreni montani e collinari (circ. 9/1993) | **465** | tutti i proprietari dei terreni in quelle zone |
| IRAP: esclusione dei produttori agricoli (dal 2016) | **226** | 215.000 soggetti, **1.051 euro** in media; cresce con il valore della produzione |
| IMU: esenzione terreni di coltivatori diretti e IAP | **154** | CD e IAP, nei comuni non montani |
| IRPEF: redditi dominicali e agrari di CD e IAP | **130** (2025) | CD e IAP; esenzione totale fino al 2023, parziale nel 2024-2025, prorogata per il 2027 |
| **Missione 9 (agricoltura) in totale, 30 misure** | **2.352** (2026) | |

- **[Fatto]** Il gasolio agricolo è già nel menu delle coperture: SAD02 (dal 22% al 40% dell'accisa in 5 anni, con credito per piccole aziende e montagna) e SAD13 (uscita entro il 2035). SF25 tocca le società agricole sopra 1 mln di ricavi. Non li ripeto.
- **[Fatto] Manca la distribuzione per dimensione.** Né il MEF né il Catalogo SAD pubblicano chi riceve le agevolazioni agricole per classe di reddito o di superficie. Per l'IRAP il MEF dà solo il numero dei beneficiari e la media.
- **[Valutazione]** Le agevolazioni costano più della metà dei pagamenti diretti (2,35 mld contro 3,55). Sono quasi tutte proporzionali alla dimensione: chi produce di più risparmia di più. L'IMU sui terreni di montagna è l'eccezione: aiuta anche chi non coltiva più. L'esenzione IRAP è la più facile da mirare, perché ha già una base imponibile calcolabile.

## 6. Chi mangia: quanto pesa il cibo e chi resta indietro

**Spesa.**
- **[Fatto]** Nel 2025 una famiglia spende in media **552 euro** al mese per alimentari e bevande analcoliche, il **19,8%** della spesa (19,3% nel 2024). Al Sud il **25,4%**, nelle Isole il 24,1%, nel Nord-ovest il 17,7%. Le coppie con tre o più figli spendono per il cibo il 23,8% (864 euro al mese) (ISTAT, Spese per consumi 2025).
- **[Fatto]** Il **29,4%** delle famiglie dice di aver ridotto quantità o qualità del cibo rispetto all'anno prima (31,1% nel 2024).
- **[Fatto]** Tra il 2018 e il 2025 la spesa equivalente reale del primo quinto cala del **6,3%**, quella del secondo dell'8,9%, quella dell'ultimo del 5,1% (ISTAT).
- **[Fatto] Quote per quinto.** L'ISTAT non le pubblica nel comunicato; Eurostat non ha i quinti per l'Italia. Nella UE (2020) il primo quinto spende per il cibo il **18,3%**, l'ultimo il 14,4% (`hbs_str_t223`). Il proxy italiano più vicino sono i pesi del paniere IPCA per classe di spesa: alimentari (con bevande e tabacchi) **33,2%** per le famiglie che spendono meno, **16,5%** per quelle che spendono di più (ISTAT, dicembre 2022, prospetto 3).

**Prezzi** (serie `03i_inflazione_alimentare`, `03i_livello_prezzi_alimentari`).

| Variazione media annua, % | 2021 | 2022 | 2023 | 2024 | 2025 | 2021→2024 cumulata |
|---|---|---|---|---|---|---|
| Italia, alimentari | 0,5 | 9,4 | **10,2** | 2,4 | 2,5 | **+23,5** |
| Italia, indice generale | 1,9 | 8,7 | 5,9 | 1,1 | 1,7 | +16,5 |
| UE 27, alimentari | 1,5 | 12,2 | 12,7 | 2,0 | 2,8 | +29,0 |

- **[Fatto]** Nel 2022 l'inflazione IPCA è del **12,1%** per le famiglie con minore capacità di spesa e del **7,2%** per quelle con maggiore capacità. Nel quarto trimestre 2022 arriva al **18,4%** per le prime. La differenza viene quasi tutta dall'energia, poi dal cibo (ISTAT). Nel 2025 l'inflazione è la stessa per il primo e l'ultimo quinto (+1,7%).
- **[Fatto]** Il livello dei prezzi alimentari italiano scende da **112,5** (2015) a **104,0** (2024) rispetto alla media UE = 100. In Francia è 111,5, in Spagna 94,6.
- **[Valutazione]** Lo shock 2022-2023 è passato, ma i prezzi non tornano indietro. Per chi ha poco il cibo costa un quarto in più del 2021, mentre i redditi bassi sono cresciuti meno.

**Insicurezza alimentare.**

| Non può permettersi un pasto proteico ogni due giorni, % | 2015 | 2019 | 2022 | 2024 | 2025 | UE 2025 |
|---|---|---|---|---|---|---|
| Tutti | 11,8 | 9,9 | **7,5** | 9,9 | **9,3** | 8,5 |
| Sotto la soglia di povertà | 23,4 | 21,9 | 15,5 | 16,8 | **18,4** | 20,3 |
| Sopra la soglia | 8,9 | 6,9 | 5,4 | 8,3 | 7,2 | 6,2 |

- **[Fatto]** Eurostat `ilc_mdes03`. Nel 2025, per tipo di famiglia: coppie con tre o più figli sotto la soglia **27,9%**; genitori soli sotto la soglia 15,1%; anziani soli **13,2%** (11,5% anche sopra la soglia di povertà).
- **[Fatto] FAO.** L'insicurezza alimentare moderata o grave (scala FIES, media triennale) è all'**1,7%** in Italia, circa **979.000** persone (2022-2024). In Francia 9,4%, in Spagna 7,4%, in Germania 4,1% (ONU, banca dati SDG). Per l'Italia la FAO pubblica la grave insicurezza solo come numero aggregato.
- **[Valutazione]** I due indicatori dicono cose diverse. La FIES misura il salto dei pasti per mancanza di soldi; l'indicatore Eurostat la qualità della dieta. Il dato FAO italiano molto più basso degli altri Paesi va preso con cautela: viene da un campione Gallup di circa 1.000 persone. In Italia non esiste una misura ufficiale ISTAT della fame.

## 7. Aiuti alimentari e mense

- **[Fatto] Carta «Dedicata a te».** Nata con la legge di bilancio 2023. Per il 2026 e il 2027 la legge di bilancio 2026 stanzia **500 mln** l'anno; nel 2026 si aggiungono **91 mln** non usati nel 2025 (591 mln). Dà **500 euro** a famiglia con ISEE fino a 15.000 euro, solo per alimentari (esclusi gli alcolici). Le famiglie individuate sono circa **1.177.597**. Le liste le fa l'INPS, le scelte i Comuni; la carta va usata entro una data, se no si perde (decreto MASAF-MEF-Lavoro di giugno 2026, via stampa specializzata). [Da verificare in Gazzetta Ufficiale: le esclusioni per chi riceve ADI o altri sostegni.]
- **[Stima]** I 91 mln avanzati sono circa il **18%** dello stanziamento 2025. 500 euro l'anno sono **42 euro** al mese, circa l'8% della spesa alimentare media.
- **[Fatto] Fondo nazionale indigenti** (DL 83/2012, gestito da AGEA): **54,9 mln** per il programma 2024. **FSE+** (Programma nazionale Inclusione): **690 mln** per gli aiuti alimentari nel 2021-2027, circa 0,1 mld l'anno, distribuiti dalle organizzazioni partner (Banco alimentare, Caritas, Croce rossa e altre). Non ho trovato un dato ufficiale recente su quante persone ricevono pacchi alimentari.
- **[Fatto] Mense scolastiche.** Una famiglia con reddito medio paga **89 euro** al mese per la mensa della primaria nel 2025/26 (4,41 euro a pasto; Cittadinanzattiva). Nel 2024/25 si andava da 64 euro in Sardegna a 108 in Emilia-Romagna. La mensa gratuita per ISEE sotto 15.000 euro è già in 05-C12.
- **[Valutazione]** Gli aiuti alimentari italiani sono tre strumenti separati (Carta, Fondo indigenti, FSE+), senza un registro comune e senza valutazione. La Carta è una tantum, arriva in autunno e lascia fuori molte famiglie in povertà assoluta, che sono 2,1 milioni.

## 8. IVA sugli alimenti

- **[Fatto]** Pane, pasta, latte, formaggi, frutta, verdura, olio e farine pagano l'IVA al **4%**; carne, pesce, uova (in parte) e la maggior parte dei trasformati al **10%**. La direttiva UE 2022/542 consente l'aliquota zero sugli alimenti di base.
- **[Stima grezza]** Togliere del tutto l'IVA del 4% costerebbe circa **2,0-2,5 mld** l'anno. Ipotesi: spesa alimentare delle famiglie circa 170 mld (552 euro × 12 mesi × 26 milioni di famiglie), di cui il 35-40% ad aliquota 4%. Il primo quinto riceverebbe forse il 10-12% del beneficio: circa **60-70 euro** l'anno a famiglia, contro i 500 della Carta.
- **[Valutazione]** Il taglio dell'IVA è visibile ma poco mirato: la maggior parte va a chi spende di più. Nel 2023 Spagna e Portogallo hanno azzerato l'IVA su una lista di alimenti di base; non ho letto valutazioni su quanto il taglio sia passato ai prezzi. È anche in contrasto con SF15 del menu, che vuole alzare l'aliquota ridotta del 10% salvando gli alimenti di base.

---

## Cosa funziona altrove

- **[Fatto] Spagna, Ley de la Cadena Alimentaria (L. 12/2013, riformata nel 2021).** Ogni anello della filiera deve pagare almeno il costo di produzione di chi vende; i contratti scritti vanno in un registro digitale; un'agenzia apposita (AICA) controlla e pubblica le sanzioni. [Valutazione] L'effetto sui prezzi agricoli non è stato valutato in modo controfattuale; il registro dei contratti è la parte più copiabile.
- **[Fatto] Francia, leggi EGalim (2018) ed EGalim 2 (2021).** Contratti scritti pluriennali con indicizzazione automatica sui costi di produzione; la quota di materia prima agricola nel prezzo non è negoziabile; un Osservatorio pubblico sulla formazione dei prezzi e dei margini pubblica ogni anno i margini per filiera. [Valutazione, da verificare] Le valutazioni parlamentari francesi non trovano un effetto chiaro sul reddito agricolo della soglia di rivendita minima («SRP+10»); più utili la trasparenza e i contratti.
- **[Fatto] Brasile, programma per le mense scolastiche (PNAE, legge 11.947/2009).** Almeno il **30%** dei fondi federali per le mense va a acquisti diretti da agricoltori familiari. È un mercato sicuro per i piccoli e cibo fresco per le scuole.
- **[Fatto] Svezia, mensa scolastica gratuita universale.** Uno studio sui bambini esposti all'introduzione graduale negli anni '50 trova circa il **3%** in più di reddito nell'arco della vita, più forte per i figli di famiglie povere (Lundborg, Rooth, Alex-Petersen, *Review of Economic Studies*, 2022).
- **[Fatto] Stati Uniti, SNAP (buoni alimentari).** Studi controfattuali sull'introduzione negli anni '60-'70: l'accesso nell'infanzia migliora salute e autonomia economica da adulti (Hoynes, Schanzenbach, Almond, *American Economic Review*, 2016). È un aiuto **mensile**, non una tantum.
- **[Fatto] PAC: tetti e redistribuzione.** Diversi Stati usano il pagamento redistributivo sopra il minimo: ad esempio la Francia lo ha usato per anni sui primi 52 ettari. [Valutazione] In Francia la concentrazione dei pagamenti è molto più bassa, ma pesa soprattutto la struttura delle aziende.

## Azioni candidate (ordini di grandezza)

Costi annui a regime per la finanza pubblica, **[Stima]** GovernAI da verificare.

**A. «PAC a chi lavora la terra»: più redistributivo, tetto vero, meno carte per i piccolissimi**
- Nel Piano strategico (modifica annuale) e nel negoziato dopo il 2027:
  - il sostegno redistributivo passa dal **10% al 15-20%** dei pagamenti diretti, sempre sui primi ettari;
  - tetto a **100.000 euro** per beneficiario e taglio del 25-50% tra 50.000 e 100.000 euro, con deduzione del costo del lavoro **dichiarato all'INPS** (non forfettario);
  - un pagamento forfettario semplice per chi riceve meno di 1.250 euro (357.000 beneficiari), con un solo controllo;
  - pubblicazione annuale, da AGEA, della distribuzione per classe di importo, superficie e regione.
- Costo per lo Stato: **0**. È una redistribuzione dentro i 3,55 mld della PAC: **0,18-0,35 mld** spostati verso le aziende sotto 50 ettari, più **0,10-0,25 mld** dal tetto e dal taglio progressivo.
- Chi paga: circa 9.000 beneficiari sopra 50.000 euro.
- Strumento: decreto MASAF di modifica del PSP (reg. UE 2021/2115, artt. 17, 29 e 119); posizione italiana nel negoziato sul quadro finanziario 2028-2034.
- UE e Costituzione: compatibile; il regolamento prevede tetti e redistributivo. Art. 44 Cost. (aiuto alla piccola e media proprietà).
- Sovrapposizioni: 03-P5 (pagamenti per risultati: si sommano; il tetto libera risorse per gli ecoschemi a risultato); 08 esteri (negoziato del bilancio UE).

**B. «Prezzo giusto in filiera»: la legge sulle pratiche sleali che si applica**
- Registro digitale dei contratti di cessione nel SIAN, obbligatorio sopra una soglia, come in Spagna.
- Costi medi di produzione ISMEA per almeno 20 filiere, aggiornati ogni trimestre, come riferimento nei contratti.
- Denuncia anonima tramite le organizzazioni di categoria, con un garante che protegge chi denuncia.
- **80 ispettori** in più all'ICQRF per le pratiche sleali; sanzioni pubblicate in formato aperto.
- Osservatorio pubblico ISMEA-ISTAT su prezzi e margini, con un rapporto annuale al Parlamento per filiera.
- Costo: **0,01-0,02 mld** l'anno (ispettori e osservatorio). Copertura: sanzioni riscosse (oggi meno di 1 mln, ma possono salire) e RA20.
- Chi paga: acquirenti che non rispettano la legge, soprattutto grande distribuzione e industria.
- Strumento: modifica del d.lgs. 198/2021 e decreto MASAF.
- UE e Costituzione: la direttiva 2019/633 consente regole nazionali più severe; art. 41 Cost. (l'iniziativa economica non può svolgersi in contrasto con l'utilità sociale).
- Sovrapposizioni: nessuna proposta esistente.

**C. «Agevolazioni agricole a chi ne ha bisogno»**
- **IRAP**: esclusione solo per chi ha un valore della produzione sotto 1 mln di euro (nuova copertura, da chiamare per esempio SF-AG1). Gettito [Stima molto incerta]: **0,03-0,08 mld**, perché manca la distribuzione MEF dei 215.000 beneficiari.
- **IVA regime speciale**: verifica annuale con l'Agenzia delle entrate che le percentuali di compensazione non superino l'IVA pagata davvero sugli acquisti (art. 298 della direttiva IVA). Gettito [Stima]: **0,05-0,15 mld** se la sovracompensazione è del 10-30%.
- **IRPEF di CD e IAP**: nessuna nuova proroga dopo il 2027, con una franchigia per i redditi agrari bassi. Gettito: circa **0,13 mld**, in parte già nel tendenziale (`risparmi_spese_fiscali.md`).
- **IMU dei terreni montani**: esenzione solo per i terreni coltivati o a pascolo; quelli abbandonati pagano una quota ridotta, che va ai Comuni montani. Gettito [Stima]: **0,05-0,10 mld**, ai Comuni.
- Totale gettito: **0,10-0,35 mld**. Va in parte a B e a D e in parte ai piccoli agricoltori tramite A.
- Strumento: legge di bilancio (art. 1 c. 70 L. 208/2015; art. 34 DPR 633/1972; art. 1 c. 758 L. 160/2019).
- UE e Costituzione: compatibile; la differenza per dimensione è ragionevole (art. 53 Cost., capacità contributiva).
- Sovrapposizioni: SF25 (società agricole sopra 1 mln di ricavi): da coordinare per non contare due volte le stesse imprese; SAD02 e SAD13 (gasolio).

**D. «Spesa garantita»: dalla Carta una tantum a un aiuto mensile automatico**
- La Carta «Dedicata a te» diventa un **credito mensile** sulla carta ADI o su una carta dedicata, automatico per le famiglie con ISEE sotto 15.000 euro e minori o anziani soli, senza liste dei Comuni.
- Importo: **40-50 euro** al mese a famiglia, di più con tre o più figli.
- Variante a costo zero: stessi 0,59 mld, stessa platea (1,18 milioni di famiglie), ma 42 euro al mese.
- Variante allargata: tutte le 2,1 milioni di famiglie in povertà assoluta a 40 euro al mese, **1,0 mld**, cioè **+0,4 mld** rispetto a oggi.
- Copertura: fondo attuale (0,5-0,6 mld); per la variante allargata, parte del gettito di C e la riduzione di SF15.
- Strumento: legge di bilancio (modifica dell'art. 1 cc. 450-451 L. 197/2022) e decreto MASAF-MEF-Lavoro.
- UE e Costituzione: compatibile; art. 38 Cost. (assistenza a chi è privo di mezzi).
- Sovrapposizioni: 02-C4 (reddito di inclusione universale: se passa, D diventa una sua quota alimentare); 09-C14 «Lo Stato che arriva da solo» (aiuti proposti in automatico).

**E. «Mense che pagano il giusto»: filiera corta e prezzo minimo nelle mense pubbliche**
- Nelle mense scolastiche e ospedaliere almeno il **30%** degli acquisti alimentari va a piccoli produttori, cooperative o organizzazioni di produttori, con contratti pluriennali a un prezzo non sotto il costo medio ISMEA (modello brasiliano).
- Una tariffa massima nazionale per il pasto della primaria (per esempio 5 euro).
- Costo: **0,03-0,08 mld** l'anno per lo Stato, come contributo ai Comuni per la differenza di prezzo.
- Copertura: RA20 o fondi della coesione per le cucine nel Mezzogiorno.
- Strumento: modifica dei criteri ambientali minimi della ristorazione collettiva (d.lgs. 36/2023, art. 57) e decreto MASAF.
- UE e Costituzione: va scritta come criterio di qualità e di freschezza, non come preferenza territoriale (artt. 34 e 36 TFUE).
- Sovrapposizioni: 05-C12 (mensa gratuita per ISEE sotto 15.000 e tempo pieno); 03-P5.

**F. «Contare chi ha fame»: misure e registro unico degli aiuti alimentari**
- L'ISTAT aggiunge le 8 domande FIES all'indagine EU-SILC e pubblica ogni anno l'insicurezza alimentare per regione, reddito e tipo di famiglia.
- Registro unico INPS-AGEA di chi riceve Carta, Fondo indigenti e aiuti FSE+, con valutazione indipendente ogni due anni.
- Costo: **0,002-0,005 mld** l'anno.
- Strumento: Programma statistico nazionale; decreto MASAF-Lavoro.
- UE e Costituzione: compatibile; dati personali trattati per fini statistici e di controllo (GDPR, art. 89).
- Sovrapposizioni: 09-C14.

**G. «Meno cibo buttato, più cibo a chi serve»** (piccola, facoltativa)
- Credito d'imposta per la logistica delle donazioni di eccedenze (trasporto e catena del freddo) di supermercati e industria agli enti della legge 166/2016.
- Fondo nazionale indigenti da 55 a **80 mln**, con acquisti da filiere a contratto (lega con B).
- Costo: **0,03-0,05 mld**.
- Copertura: gettito di C.
- Strumento: legge di bilancio; modifica della L. 166/2016.
- Sovrapposizioni: 03-P8 (rifiuti).

## Scelte politiche aperte

1. **Aiuto ai piccoli o efficienza della terra?** Il redistributivo e il tetto aiutano le aziende piccole, che hanno redditi più bassi. Ma tengono in vita aziende che, secondo alcuni, dovrebbero unirsi o vendere. Opzioni: (a) redistributivo al 20% e tetto a 100.000 euro; (b) redistributivo al 15% e aiuti all'accorpamento e ai giovani; (c) lasciare il 10% e puntare tutto sui pagamenti per risultati di 03-P5.
2. **Prezzi minimi per legge o trasparenza?** Opzioni: (a) divieto rafforzato di prezzi sotto i costi, con sanzioni vere (rischio: prezzi più alti al consumo e più importazioni); (b) solo trasparenza, registro dei contratti e osservatorio dei margini; (c) entrambe. Il divieto aiuta chi produce ma fa pagare chi mangia, anche chi ha poco.
3. **IVA zero sugli alimenti di base o soldi a chi ha poco?** Con circa 2 mld si può: (a) togliere l'IVA del 4% a tutti (molto visibile, circa 65 euro l'anno al primo quinto); (b) dare 40 euro al mese a 2,1 milioni di famiglie povere per 1,0 mld e usare il resto per altro (molto più mirato, meno visibile). GovernAI quale preferisce?
4. **Agevolazioni fiscali agricole: tagliare o spostare?** Opzioni: (a) usare il gettito di C per abbassare i conti pubblici; (b) restituirlo agli agricoltori piccoli tramite A ed E; (c) spostarlo sugli aiuti alimentari (D). La scelta decide se la riforma è percepita come «contro gli agricoltori».

## Dati mancanti

- **Distribuzione PAC dopo il 2023**: i dati 2024 e 2025 (primi anni con il redistributivo) non sono pubblicati dalla Commissione. Vanno chiesti ad AGEA per classe di importo, superficie e regione. Da verificare anche se e come l'Italia applica tetto e riduzione.
- **Reddito agricolo per dimensione**: la RICA ha i dati per classe economica e regione (banca dati AREA RICA), ma servono serie 2019-2024 confrontabili, anche per unità di lavoro familiare.
- **Chi beneficia delle agevolazioni fiscali**: distribuzione per classe di reddito o di superficie dell'esenzione IRAP, del regime speciale IVA, del gasolio e dell'IMU. Serve una richiesta al Dipartimento delle finanze.
- **Spesa alimentare per quinto in Italia**: le tavole ISTAT delle spese per consumi la contengono, ma non il comunicato; Eurostat non ha i quinti italiani.
- **Inflazione alimentare per quinto 2023-2025**: l'ISTAT pubblica solo l'indice generale per classe; serve il dettaglio per gli alimentari.
- **Quante persone ricevono aiuti alimentari** (FSE+, Fondo indigenti) e quanti beneficiari della Carta non la usano. Nessuna valutazione pubblica della Carta.
- **Prezzi sotto i costi**: costi medi ISMEA disponibili solo per poche filiere; nessun dato sui contratti di cessione.
- **Gettito dell'IVA al 4% sugli alimenti**: la base imponibile per aliquota non è pubblicata; la stima di § 8 è grezza.

## Fonti

- Commissione europea, DG AGRI, *Distribution of direct aid to farmers - indicative figures, financial year 2023*: https://agriculture.ec.europa.eu/document/download/dbffd2f0-a4e0-4ce4-adc0-82c037b01b1c_en?filename=direct-aid-indicative-figures-2023_en.pdf (pagina della serie: https://agriculture.ec.europa.eu/common-agricultural-policy/financing-cap/beneficiaries/direct-aid-breakdown_en)
- Piano strategico PAC Italia, interventi sui pagamenti diretti (copia): https://consulenzaagricola.it/files/file/prassi/pac-psr/pagamenti_diretti.pdf
- Eurostat, conti economici dell'agricoltura: https://ec.europa.eu/eurostat/databrowser/view/aact_eaa01/default/table ; unità di lavoro: https://ec.europa.eu/eurostat/databrowser/view/aact_ali01/default/table ; indicatore A: https://ec.europa.eu/eurostat/databrowser/view/sdg_02_20/default/table ; retribuzioni FTE: https://ec.europa.eu/eurostat/databrowser/view/nama_10_fte/default/table
- Eurostat, pasto proteico: https://ec.europa.eu/eurostat/databrowser/view/ilc_mdes03/default/table ; prezzi: https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_aind/default/table e https://ec.europa.eu/eurostat/databrowser/view/prc_ppp_ind/default/table ; bilanci familiari: https://ec.europa.eu/eurostat/databrowser/view/hbs_str_t223/default/table
- ONU, banca dati SDG, indicatore 2.1.2 (FAO FIES): https://unstats.un.org/sdgapi/v1/sdg/Series/Data?seriesCode=AG_PRD_FIESMS&areaCode=380
- CREA, *Factsheet RICA 2022*: https://zenodo.org/records/7920673/files/Factsheet_RICA_2022_10_05_23.pdf
- ISMEA, *Rapporto agroalimentare 2024*, via Il Sole 24 Ore (21/11/2024): https://en.ilsole24ore.com/art/only-7-euro-profits-farmers-for-every-100-euro-spent-fresh-agricultural-products-AGtGfsJB e Cuneodice (22/11/2024): https://www.cuneodice.it/rubriche/saluzzese/su-100-euro-di-spesa-alimentare-solo-uno-e-50-agli-agricoltori-varrone-cia-scandaloso_94737.html ; edizione 2018 via Pagella politica: https://pagellapolitica.it/fact-checking/bellanova-ha-ragione-agli-agricoltori-rimangono-le-briciole
- ICQRF, *Relazione sulle pratiche commerciali sleali 2024* (copia): https://consulenzaagricola.it/files/file/normativa/varie/relazione_icqrf_attivit___svolta_nel_2024___pratiche_commercial_p33399.pdf ; attività 2025 via Vinetur: https://www.vinetur.com/it/20260716104417/italys-food-fraud-inspectorate-seized-euro478-million-in-goods-in-2025.html
- MEF, *Rapporto annuale sulle spese fiscali 2025*: https://www.mef.gov.it/export/sites/MEF/documenti-allegati/2025/RSF-2025-bis.pdf
- ISTAT, *Spese per consumi delle famiglie 2025*: https://www.istat.it/wp-content/uploads/2026/10/REPORT_Spese-per-consumi-2025.docx.pdf
- ISTAT, *Prezzi al consumo, dicembre 2022*: https://www.istat.it/it/files/2023/01/Prezzi-al-consumo_Def_Dic2022.pdf
- ISTAT, *Povertà 2025* (15/10/2026), come riportato in `benchmark/programmi/lavoro_welfare.md`
- Carta «Dedicata a te» 2026-2027: https://www.mysolution.it/lavoro/informazioni/news/2026/07/02/definiti-dal-masaf-requisiti-importi-e-modalita-per-20262027-della-carta-dedicata-a-te/ ; INPS: https://www.inps.it/it/it/inps-comunica/notizie/dettaglio-news-page.news.2026.09.carta-dedicata-a-te-modalit-operative-per-il-2026-2027.html
- AGEA, Fondo nazionale indigenti e FSE+: https://agea.gov.it/portale-apigw/documents/d/agea/agea-2024-0062936-allegato-io9920240813 ; Camera, temi: https://temi.camera.it/leg19/temi/politiche-a-sostegno-degli-indigenti.html
- Cittadinanzattiva, mense: https://www.tecnicadellascuola.it/mense-scolastiche-quanto-costano-alle-famiglie-lindagine-di-cittadinanzattiva-sullanno-scolastico-2025-26 e https://www.orizzontescuola.it/mense-scolastiche-85-euro-il-costo-medio-piu-di-un-terzo-delle-scuole-ha-un-locale-mensa-i-dati-di-cittadinanzattiva/
- Lundborg, Rooth, Alex-Petersen (2022), «Long-Term Effects of Childhood Nutrition: Evidence from a School Lunch Reform», *Review of Economic Studies* 89(2).
- Hoynes, Schanzenbach, Almond (2016), «Long-Run Impacts of Childhood Access to the Safety Net», *American Economic Review* 106(4).
