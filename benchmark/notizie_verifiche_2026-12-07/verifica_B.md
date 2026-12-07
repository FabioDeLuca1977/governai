# Verifica B: dati «da verificare» (7 dicembre 2026)

Schede: «I giovani sono svogliati, per questo l'Italia va così» (punti 1-7) e «Con l'euro i prezzi sono raddoppiati» (punto 8).
Tutti i calcoli sono rifatti da fonti primarie scaricate oggi via API o file ufficiali. Crescita media annua = (valore finale / valore iniziale)^(1/anni) − 1.

Avvertenza sulle annate dei dati: per l'Italia, AMECO (Commissione europea) usa ancora una versione dei conti nazionali precedente all'ultima revisione ISTAT. Eurostat (aggiornato il 2 dicembre 2026) ha già la revisione. Dove si sovrappongono (dal 1995 in poi) vale Eurostat. Per gli anni prima del 1995 c'è solo AMECO.

---

## 1. PIL reale per abitante, crescita media annua: **corretto** (in parte)

Serie:
- AMECO, variabile `1.1.0.0.RVGDP` (PIL a livelli di riferimento 2020 per abitante), consultata con l'API AMECO: `https://ec.europa.eu/economy_finance/ameco/wq/series?fullVariable=1.1.0.0.RVGDP&countries=ITA,DEU,FRA,ESP,D_W&years=1960,...,2026`. Per la Germania prima del 1991 si usa la Germania Ovest (D_W), collegata alla Germania unita nel 1991.
- Eurostat `nama_10_pc`, unità CLV20_EUR_HAB, voce B1GQ (per l'Italia dal 1995): https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nama_10_pc?geo=IT&geo=DE&geo=FR&geo=ES&unit=CLV20_EUR_HAB&na_item=B1GQ

| Periodo | Italia | Germania | Francia | Spagna | Fonte |
|---|---|---|---|---|---|
| 1970-1980 | **3,0** | 2,7 (Ovest) | 3,0 | 2,5 | AMECO |
| 1980-2000 | **1,9** (scheda: 2,0) | 1,9 (Ovest fino al 1991) | 1,85 (scheda: 1,8) | 2,4 (scheda: 2,5) | AMECO |
| 2000-2008 | **0,35 → 0,4** | 1,4 | 1,1 (scheda: 1,0) | 1,5 | Eurostat (AMECO uguale) |
| 2008-2023 | **0,2** (scheda: 0,0) | 0,8 (scheda: 0,7) | 0,5 (scheda: 0,4) | 0,35 (scheda: 0,2) | Eurostat |
| 2008-2025 | 0,3 | 0,7 | 0,55 | 0,55 | Eurostat |

Dettaglio per l'Italia: 1980-2000 = 1,899% (AMECO); 2000-2008 = 0,35% (Eurostat), 0,36% (AMECO); 2008-2023 = 0,24% (Eurostat), 0,13% (AMECO, annata precedente).
Decenni (AMECO, Italia): 1970-80 3,0; 1980-90 2,2; 1990-2000 1,6; 2000-10 −0,2; 2010-19 0,1; 2019-25 1,3.

Esito: il messaggio regge (fino al 2000 l'Italia cresceva come Germania e Francia, poi si stacca). Vanno corretti due valori: 1980-2000 → **1,9%**, non 2,0. 2008-2023 → **0,2%** con i conti ISTAT rivisti, non 0,0 (con l'annata AMECO 0,1). Si possono aggiungere gli **anni '70: Italia 3,0%, Germania Ovest 2,7, Francia 3,0, Spagna 2,5**.

## 2. Produttività del lavoro (PIL reale per ora lavorata) per decennio: **confermato e completato** (fonte primaria nuova)

Serie: AMECO `1.1.0.0.OVGD` (PIL reale) diviso AMECO `1.0.0.0.NLHT` (ore lavorate totali). Germania Ovest fino al 1991. Controllo dal 1995 con Eurostat `nama_10_lp_ulc`, na_item RLPR_HW (produttività reale per ora lavorata): https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nama_10_lp_ulc?geo=IT&geo=DE&geo=FR&geo=ES&geo=EU27_2020&unit=I15&na_item=RLPR_HW

Crescita media annua (%):

| Periodo | Italia | Germania | Francia | Spagna |
|---|---|---|---|---|
| 1970-1980 | 3,7 | 3,8 (Ovest) | 4,0 | 4,6 |
| 1980-1990 | 1,6 | 2,3 (Ovest) | 3,0 | 2,8 |
| 1990-2000 | 1,6 | 2,2 (Ovest+unita) | 1,9 | 1,0 |
| 2000-2010 | **0,0** | 0,9 | 1,0 | 0,75 |
| 2010-2020 | 0,5 (Eurostat 0,6) | 1,0 (Eurostat 1,1) | 0,8 | 0,8 |
| 2019-2025 | −0,3 (Eurostat −0,1) | 0,3 (Eurostat 0,4) | −0,2 (Eurostat −0,1) | 0,4 (Eurostat 0,3) |

Controllo Eurostat 1995-2024: Italia 0,27%, UE27 1,16%, Germania 1,0%, Francia 0,8%, Spagna 0,6%. Coerente con lo 0,3% dell'ISTAT (valore aggiunto per ora, settore di mercato).
Il dato UE indicato come «1,5 (*)» nella scheda non è confermato su PIL per ora: Eurostat dà **1,2% per l'UE27 nel 1995-2024**. La differenza può venire dalla diversa misura usata dall'ISTAT (valore aggiunto, settore di mercato).
Nella scheda «ordine di grandezza 2-3% l'anno» per gli anni '70-'80 va precisato: Italia **3,7% negli anni '70, 1,6% negli anni '80 e '90**, poi zero dal 2000.

## 3. Interessi, istruzione, pensioni

**3a. Interessi 2025: confermato.** Eurostat `gov_10a_main`, D41PAY, settore S13 (dati notificati dall'ISTAT, aggiornamento del 21 ottobre 2026): Italia **87.158 milioni di euro, 3,8% del PIL** (2024: 85.475 milioni, 3,9%). Area euro 1,9%. È il valore più alto dell'area euro (nell'UE solo l'Ungheria è allo stesso livello, 3,8%). Link: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/gov_10a_main?geo=IT&geo=EA20&sector=S13&na_item=D41PAY&unit=PC_GDP&unit=MIO_EUR

**3b. Istruzione: confermato, da aggiornare al 2024.** Eurostat `gov_10a_exp`, COFOG GF09, settore S13: Italia **4,0% del PIL nel 2024** (3,9% nel 2023), UE27 **4,7%** (in entrambi gli anni). In quota della spesa pubblica totale: Italia **8,0% nel 2024** (7,3% nel 2023), UE27 9,7%. Anche nel 2024 è la quota più bassa dell'UE (Grecia 8,2%). Se la scheda cita il 7,3%, va indicato che è il dato del 2023. Link: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/gov_10a_exp?geo=IT&geo=EU27_2020&cofog99=GF09&unit=PC_GDP&unit=PC_TOT&sector=S13&na_item=TE

**3c. Pensioni 15,4% del PIL: corretto.** L'ultimo Rapporto RGS n. 27 (2026, *Le tendenze di medio-lungo periodo del sistema pensionistico e socio-sanitario*, sintesi pag. 8) dice che alla fine del biennio 2023-2024 la spesa pensionistica sale «portandosi al 15,3 per cento» del PIL. Tabella D (scenario nazionale base): **15,2% nel 2025**, con un picco di 17,1% intorno al 2041. Il 15,4% veniva dal Rapporto precedente (n. 26), prima delle ultime revisioni del PIL. Valore corretto: **15,3% (2024), 15,2% (2025)**. Link: https://www.rgs.mef.gov.it/_Documenti/VERSIONE-I/Attivit--i/Spesa-soci/Attivita_di_previsione_RGS/2026/Rapporto-2026-n.27_Sintesi.pdf (pagina: https://www.rgs.mef.gov.it/VERSIONE-I/attivita_istituzionali/monitoraggio/spesa_pensionistica/).
Nota: la definizione COFOG di Eurostat è più stretta («vecchiaia» GF1002) e dà un altro numero, 13,9% nel 2024 (UE 10,6%). Va citato a parte e non mescolato con il dato RGS.

## 4. Paga netta reale per età, anni '80 → 2022: **confermato** (fonte primaria, calcolo ricostruito esattamente)

Fonte: Banca d'Italia, *Indagine sui bilanci delle famiglie italiane*, **Tavole storiche** (Archivio storico versione 12.2, ottobre 2025): https://www.bancaditalia.it/pubblicazioni/indagine-famiglie/bil-fam2022/tavole_storiche.xlsx (pagina: https://www.bancaditalia.it/pubblicazioni/indagine-famiglie/bil-fam2022/index.html).
Tav. S23 (retribuzioni nette annue medie da lavoro dipendente, per età del percettore), rivalutate con la Tav. S0 (indice del deflatore dei consumi, 2022 = 1).
Metodo dell'Osservatorio CPI, ricostruito: media delle indagini 1980, 1981, 1982, 1983, 1984, 1986, 1987, 1989 contro il 2022 (pesi per il confronto storico), divisa per 13 mensilità.

| Età | Anni '80 (euro 2022 al mese) | 2022 | Variazione |
|---|---|---|---|
| fino a 30 anni | 1.434,9 | 1.183,8 | **−17,5%** |
| 31-40 | 1.751,8 | 1.503,8 | −14,2% |
| 41-50 | 1.845,6 | 1.605,2 | −13,0% |
| 51-65 | 1.817,3 | 1.694,1 | **−6,8%** |
| Totale | 1.692,5 | 1.561,8 | −7,7% |

I valori della scheda (1.435 → 1.184; −17,5%; −14; −13; −7; −8) coincidono. Con i pesi del nuovo disegno 2022 il calo sotto i 30 anni è −18,1%.
Paga oraria (Tav. S24, dal 1987): sotto i 30 anni, da 9,53 euro (1987, a prezzi 2022) a 8,06 (2022), cioè **−15,4%**; −16,1% sulla media 1987-89. Il «−16% dal 1987» regge come ordine di grandezza.
Avvertenza: sono retribuzioni nette dichiarate nell'indagine e comprendono il part-time.

## 5. Dipendenti 15-24 anni a termine: **confermato**

- 2025: Eurostat `lfsi_pt_a`, wstatus EMP_TEMP, unità PC_SAL, età Y15-24: **49,9%** dei dipendenti (467 mila). Picco 61,7% nel 2021; 57,3% nel 2023; 52,6% nel 2024. Link: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/lfsi_pt_a?geo=IT&age=Y15-24&sex=T
- 1983: Eurostat `lfsa_etgaed` (dipendenti a termine, 281,1 mila) diviso `lfsa_eegaed` (dipendenti, 2.388,4 mila), età 15-24, totale istruzione: **11,8%**. Link: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/lfsa_etgaed?geo=IT&age=Y15-24&sex=T&isced11=TOTAL e .../lfsa_eegaed?geo=IT&age=Y15-24&sex=T&isced11=TOTAL
- La tabella `lfsa_etpga` indicata nella richiesta non esiste più (404). Le serie che la sostituiscono sono quelle sopra.
- Avvertenza: nel 1992-93 la rilevazione sulle forze di lavoro cambia metodo (rottura di serie). Il confronto 1983-2025 va indicato come ordine di grandezza («da circa 1 su 8 a 1 su 2»). Nella scheda è utile aggiungere che dal 2021 la quota scende.

## 6. Perdita netta di 87 mila laureati 25-34 anni (2013-2022): **confermato** (ISTAT primaria)

ISTAT, *Migrazioni interne e internazionali della popolazione residente, anni 2022-2023*, comunicato del 28 maggio 2024. Nel periodo 2013-2022, 352 mila espatri di 25-34enni, di cui **oltre 132 mila laureati (37,7%)**; rimpatri circa 104 mila, di cui **oltre 45 mila laureati**. Perdita complessiva di **oltre 87 mila giovani laureati**. Link: https://www.istat.it/it/files/2024/05/Migrazioni-interne-e-internazionali-della-popolazione-residente.pdf
Ripreso nell'audizione ISTAT alla Commissione sulla transizione demografica del 1° aprile 2025: https://www.istat.it/wp-content/uploads/2025/04/Istat-Audizione-Commissione-Transizione-demografica-1-aprile-2025.pdf
Va sostituito il link ad Avvenire con il comunicato ISTAT.

## 7. Ricchezza netta per età del capofamiglia: **corretto** (i numeri Censis −33,7% / +40,6% restano di fonte secondaria; le classi d'età pubblicate dalla Banca d'Italia sono diverse)

Fonte: stesse Tavole storiche Banca d'Italia (link al punto 4). Tav. S40 (ricchezza netta familiare media) e S41 (mediana) per età del capofamiglia (il maggior percettore di reddito), rivalutate con la Tav. S0. Le tavole pubbliche usano le classi «fino a 30 anni» e «oltre 65 anni», non «sotto i 35»: il dato Censis non si può rifare senza microdati.

Valori in migliaia di euro del 2022 (2022 con pesi per il confronto storico):

| | 1991 | 2002 | 2008 | 2016 | 2022 | 1991→2022 | 2002→2022 |
|---|---|---|---|---|---|---|---|
| Media, fino a 30 anni | 162 | 185 | 182 | 103 | 111 | −32% | **−40%** |
| Media, 31-40 | 177 | 201 | 213 | 128 | 161 | −9% | −20% |
| Media, oltre 65 | 149 | 207 | 298 | 260 | 304 | **+104%** | **+47%** |
| Media, totale | 197 | 250 | 297 | 232 | 271 | +37% | +8% |
| Mediana, fino a 30 anni | 101 | 92 | 51 | 14 | 26 | **−75%** | −72% |
| Mediana, oltre 65 | 80 | 114 | 186 | 161 | 163 | **+104%** | +43% |

Lettura proposta: dal 1991 al 2022 la ricchezza netta media reale delle famiglie con capofamiglia fino a 30 anni è scesa di circa un terzo (−32%), quella degli over 65 è più che raddoppiata (+104%). Nel 1991 le famiglie più giovani avevano una ricchezza media superiore a quella degli anziani (162 contro 149 mila). Nel 2022 ne avevano poco più di un terzo (111 contro 304 mila).
Avvertenze: i campioni sotto i 30 anni sono piccoli e i dati oscillano (per esempio 2020 = 228 mila, un valore anomalo). Le mediane dei giovani sono molto basse perché molti non sono proprietari di casa. Va indicata sempre la fonte «Banca d'Italia, Indagine sui bilanci delle famiglie italiane, Archivio storico v. 12.2».

---

## 8. Inflazione percepita e misurata, salari e case: **solo in parte da fonte primaria** (nessuno studio primario recente quantifica quanto del divario spiegano salari e case)

Studi primari sul divario (qualitativi, nessuna scomposizione numerica per salari e case):
- Banca d'Italia, Tema di discussione n. 532 (Del Giovane e Sabbatini, 2004): https://www.bancaditalia.it/pubblicazioni/temi-discussione/2004/2004-0532/index.html
- Banca d'Italia, Tema di discussione n. 655 (Del Giovane, Fabiani e Sabbatini, 2008): https://www.bancaditalia.it/pubblicazioni/temi-discussione/2008/2008-0655/index.html. Su un'indagine di fine 2006, l'inflazione percepita è più alta per donne, disoccupati, persone meno istruite e famiglie in difficoltà economica. Gli autori concludono che per «inflazione» i consumatori intendono anche fenomeni che la statistica dei prezzi non misura.

Due dati solidi da fonte primaria, da usare come contesto (non come quota del divario spiegata):
1. **Salari reali fermi.** Redditi da lavoro per dipendente, deflazionati con il deflatore dei consumi delle famiglie: Italia **−5,2% tra il 2000 e il 2025** (−5,0% dal 2008). Nello stesso periodo Germania +14,5%, Francia +20,1%, Spagna +5,0%. Fonte: Eurostat `nama_10_lp_ulc` (D1_SAL_PER, euro) diviso Eurostat `nama_10_gdp` (P31_S14, PD20_EUR), aggiornamento del 2 dicembre 2026.
2. **Case.** Prezzi delle abitazioni in Italia, OCSE *Analytical house prices indicators* (https://sdmx.oecd.org/public/rest/data/OECD.ECO.MPD,DSD_AN_HOUSE_PRICES@DF_HOUSE_PRICES,1.0/ITA.A..?startPeriod=1998). Tra il 2000 e il 2008: **+76% nominale, +43% in termini reali**, +41% rispetto al reddito disponibile per abitante. Sono proprio gli anni dell'euro, e i prezzi delle case non entrano nell'indice dei prezzi al consumo. Dal 2008 al 2025 i prezzi reali scendono del 29%. Per Eurostat (`prc_hpi_a`) nel 2010-2025 i prezzi nominali sono −1,6% contro un indice dei prezzi al consumo +34%.

Lettura: il «carovita percepito» degli anni 2002-2008 coincide con case quasi raddoppiate di prezzo e salari reali fermi. Oggi invece le case a livello nazionale non spiegano la percezione: restano i salari reali, ancora sotto il livello del 2000. La scheda non deve dire che salari e case «spiegano X punti» del divario: nessuna fonte primaria lo quantifica.
