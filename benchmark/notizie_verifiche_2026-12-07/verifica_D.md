# Verifica D: sanità, tasse, Superbonus, evasione (7 dicembre 2026)

Metodo: documenti scaricati dai siti delle istituzioni e letti direttamente (testo estratto dai PDF, file Excel, API di Eurostat e OCSE). Dove la fonte primaria non era raggiungibile lo scrivo. Le citazioni sono brevi; per le tabelle indico il numero.

---

## Scheda «Il governo ha tagliato la sanità»

### 1. Spesa sanitaria pubblica 2019-2023: CORRETTO (valori vicini, ma diversi da quelli attesi)

Fonte: RGS, *Il monitoraggio della spesa sanitaria*, Rapporto n. 13 (2026), Tab. 1.1 e Tab. 1.2 (dati ISTAT, aprile 2026; PIL ISTAT, marzo 2026).
PDF: https://www.rgs.mef.gov.it/_Documenti/VERSIONE-I/Attivit--i/Spesa-soci/Attivit-monitoraggio-RGS/2026/IMDSS-RS2026.pdf

| Anno | Spesa sanitaria corrente di CN (milioni €) | % del PIL | Valore atteso | Esito |
|---|---|---|---|---|
| 2019 | 114.936 | 6,4 | ~116 (115,7) | corretto: **114,9** |
| 2020 | 122.469 | 7,3 | ~123 (122,7), 7,4% | corretto: **122,5; 7,3%** |
| 2021 | 128.393 | 7,0 | ~127, 7,1-7,2% | corretto: **128,4; 7,0%** |
| 2022 | 131.260 | 6,6 | ~131, 6,7% | **131,3** (euro ok); % corretto: **6,6%** |
| 2023 | 131.854 | 6,2 | ~131, 6,3% | **131,9**; % corretto: **6,2%** |
| 2024 | 138.061 | 6,3 | 138,3 | confermato in sostanza (138,1) |
| 2025 | 141.539 | 6,3 | 141,5 | confermato |

- Riferimento: Tab. 1.1, riga «Spesa sanitaria corrente di CN (b)» e riga «% del PIL».
- Nella stessa tabella il finanziamento ordinario del SSN in % del PIL: 6,3 (2019), 7,2, 6,6, 6,3, 6,0 (2023), 6,1 (2024), 6,0 (2025).
- Nota: i Conti della sanità ISTAT (schema OCSE, perimetro un po' diverso) danno per la spesa pubblica 113,8 (2019) e 140,8 miliardi (2025): ISTAT, audizione alla Commissione Affari sociali, 7 luglio 2026, Tavola 1: https://www.istat.it/wp-content/uploads/2026/07/Istat-Audizione-Commissione-Affari-Sociali_07-luglio-2026.pdf
- Per la scheda conviene usare la serie RGS/ISTAT di contabilità nazionale (114,9 → 141,5). Quindi il 2019 non è «circa 116».

### 2. Calcolo al netto dell'inflazione 2019-2025: FATTO (il risultato cambia rispetto alla bozza)

Dati:
- Spesa nominale (RGS, Tab. 1.1): 2019 = 114.936; 2024 = 138.061; 2025 = 141.539 milioni. Crescita nominale 2019-2025 **+23,15%** (2019-2024 +20,12%).
- IPCA Italia, indice 2015=100 (Eurostat prc_hicp_aind, aggiornamento 6/2/2026): 2019 103,2; 2024 122,3; 2025 124,3. Variazioni annue 2020-2025: -0,1; +1,9; +8,7; +5,9; +1,1; +1,7: **confermate**. https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_aind/default/table
- Deflatore dei consumi finali individuali delle AP (P31_S13, dove sta quasi tutta la sanità) e dei consumi finali delle AP (P3_S13), indice 2015=100 (Eurostat nama_10_gdp, unit PD15_EUR, aggiornamento 2/12/2026): P31_S13 2019 102,951; 2024 116,739; 2025 120,099. P3_S13 2019 104,641; 2025 120,436. https://ec.europa.eu/eurostat/databrowser/view/nama_10_gdp/default/table
- Un deflatore della sola spesa sanitaria pubblica ISTAT non è pubblicato in modo diretto; il più vicino disponibile è P31_S13.

Calcolo (crescita reale = (1 + crescita nominale) / (1 + crescita dei prezzi) - 1):

| Deflatore | Prezzi 2019-2025 | Reale 2019-2025 | Reale 2019-2024 | Spesa 2025 a prezzi 2019 |
|---|---|---|---|---|
| IPCA | +20,45% (124,3/103,2) | 1,2315/1,2045 - 1 = **+2,2%** | +1,4% | 117,5 miliardi |
| Deflatore consumi individuali AP (P31_S13) | +16,66% | 1,2315/1,1666 - 1 = **+5,6%** | +5,9% | 121,3 miliardi |
| Deflatore consumi finali AP (P3_S13) | +15,09% | **+7,0%** | +7,3% | 123,0 miliardi |

Esito: la bozza diceva «circa +1,5% reale» (partendo da 115,7 e con IPCA). Con il dato RGS corretto (114,9) e l'IPCA viene **+2,2%**; con il deflatore dei consumi pubblici, più adatto perché misura i prezzi di ciò che la PA compra davvero (stipendi, beni, servizi), viene **+5,6%**. In tutti i casi la crescita reale in 6 anni resta modesta, ma non «quasi ferma». Per abitante andrebbe un po' meglio (popolazione in calo), non ricalcolato qui.

### 3. OCSE 2025: Italia 6,2% del PIL contro media OCSE 7,1%: CONFERMATO (dato provvisorio)

Fonte: OECD Health Statistics, banca dati SHA (System of Health Accounts), letta via API OCSE (dataflow OECD.ELS.HD DSD_SHA@DF_SHA, misura EXP_HEALTH, unità PT_B1GQ, regimi di finanziamento HF1 «Government/compulsory schemes»).
https://data-explorer.oecd.org/ (dataset «Health expenditure and financing»)
- Italia: **6,235% nel 2025** (stato «P», provvisorio); 6,226% nel 2024; 6,109% nel 2023.
- Media semplice dei 38 Paesi OCSE (nostro calcolo sui valori del dataset; molti 2025 sono stime «E» o provvisori «P»): **7,10% nel 2025** (7,05% nel 2024). Italia 24ª su 38.
- Media dei 22 Paesi UE membri dell'OCSE con dato 2025: **7,1%** (nostro calcolo; per i 27 UE nel 2024: 6,8%).
- G7 2025: Italia ultima (6,2), poi Canada 8,1, Giappone 8,7, Regno Unito 9,2, Francia 9,6, Germania 11,0, Stati Uniti 14,6.
- La differenza con il 6,3% di RGS dipende dal perimetro (schema SHA contro conto della protezione sociale) e dalla revisione dei dati. L'OCSE non pubblica nel dataset una «media OCSE» per HF1: il 7,1% è una media semplice, come quella usata dall'OCSE in *Health at a Glance*.

### 4. Spesa privata delle famiglie 2024 e 2025: CONFERMATO con una precisazione importante

- RGS, Rapporto n. 13, Tab. 4.14 «spesa sanitaria trasmessa al Sistema TS per la dichiarazione dei redditi precompilata» (miliardi): **2024 = 46,41; 2025 = 49,24** (+6,1%). Il testo dice: «continua il trend crescente della rilevazione della spesa sanitaria privata». È la spesa con ricevuta trasmessa per il 730 (ticket compresi). PDF sopra.
- ISTAT, Conti della sanità (audizione 7 luglio 2026, Tavola 1): **spesa diretta delle famiglie (out of pocket) 42,8 miliardi nel 2024 e 42,4 nel 2025** (22,3% della spesa totale); spesa privata totale (famiglie + assicurazioni + imprese + non profit) = 49,1 (2024) e 49,3 (2025). Citazione: «quella a carico diretto dalle famiglie a 42,4 miliardi (22,3% del totale)».
- Quindi «46-49 miliardi» è corretto come **dato RGS/Sistema TS** o come **spesa privata totale ISTAT**; come «out of pocket» in senso stretto (ISTAT/OCSE) il dato è **42-43 miliardi, stabile o in leggero calo nel 2025**. Nella scheda va scritto quale dei due si usa; non è vero che la spesa diretta ISTAT cresca più in fretta di quella pubblica (2019-2025: famiglie +2,2% annuo, pubblica +3,6% annuo, fonte ISTAT stessa audizione).

---

## Scheda «In Italia le tasse sono le più alte d'Europa»

### 5. Aliquota implicita sul lavoro 2024: CONFERMATO

Fonte: Commissione europea, DG TAXUD, *Data on Taxation Trends 2026* (pubblicazione 31 marzo 2026), file «Implicit tax rates», foglio «Table 82: Implicit Tax rate on labour, %» (dati estratti marzo 2026).
https://taxation-customs.ec.europa.eu/taxation/economic-analysis-taxation/data-taxation-trends_en (file: https://taxation-customs.ec.europa.eu/document/download/73ab0a07-7577-415d-87ab-8d18208f7fd5_en)
- Italia 2024: **43,86%** (ranking 2024: **2**). Grecia 44,80% (1ª). Belgio 40,68% (3°), Austria 40,67%. Media UE-27: 37,09%.
- Italia in calo: 47,45% nel 2012, 45,78% nel 2019, 44,24% nel 2023 (differenza 2024-2014: -2,9 punti).

### 6. Effetto contabile sulla pressione fiscale 2025 del bonus cuneo: SOLO FONTE SECONDARIA per la stima; meccanismo confermato da fonte primaria; ordine di grandezza calcolabile (~0,2 punti di PIL)

- Meccanismo, fonte primaria: UPB, audizione sul DPFP 2025 (ottobre 2025), paragrafo sul conto delle AP: bonus «contabilizzato in questa categoria di spesa» (altre prestazioni sociali) «in sostituzione della decontribuzione». https://www.upbilancio.it/wp-content/uploads/2025/10/UPB_Audizione-DPFP-2025.pdf. Anche UPB, audizione DFP 2025 (aprile 2025): la sostituzione fa salire i contributi sociali dal 12,8% del PIL (2024) al 13,4% (2025). https://www.upbilancio.it/wp-content/uploads/2025/04/UPB_Audizione-DFP-2025.pdf
- Importo, fonte primaria: UPB, audizione sul DDL di bilancio 2025 (novembre 2024), Tab. 3.4, riga «Cuneo fiscale - Bonus»: **4.413,6 milioni** l'anno 2025-2027. https://en.upbilancio.it/wp-content/uploads/2024/11/UPB_Audizione-DDL-bilancio-2025.pdf
- Nostro calcolo: 4,41 miliardi / PIL 2025 2.258 miliardi (ISTAT, in RGS Tab. 1.1) = **0,20% del PIL**. Se il bonus fosse una minore imposta, la pressione 2025 sarebbe circa 0,2 punti più bassa (ISTAT, marzo 2026: **43,1%**, da 42,4% nel 2024, +0,7 punti). https://www.istat.it/wp-content/uploads/2026/03/PIL-E-INDEBITAMENTO-AP_Anni-2023-2025.pdf
- La stima «circa 0,2 punti di PIL» è scritta esplicitamente solo da fonte secondaria (AGI, settembre 2025). Non ho trovato una stima ufficiale UPB/ISTAT/MEF espressa in punti di pressione fiscale.
- Attenzione: la sola riclassificazione non spiega i +0,7 punti del 2025. Il passaggio da decontribuzione a bonus + detrazione fa risalire i contributi (circa +0,6 punti secondo UPB), ma la parte «detrazione» riduce l'IRPEF. L'effetto netto sulla pressione equivale alla parte pagata come bonus (~0,2 punti).

---

## Scheda «Superbonus»

### 7. Onere ENEA più recente e quota di lavori conclusi: CORRETTO (dato aggiornato)

Fonte: ENEA, report mensile SuperEcobonus **al 31 ottobre 2026** (il report al 30/11/2026 non è ancora online; quello al 30/6/2026 non esiste all'indirizzo standard).
https://www.efficienzaenergetica.enea.it/images/Report_31_10_2026.pdf
- Detrazioni maturate per i lavori conclusi («Onere a carico dello Stato»): **131.558.224.035,24 €**, cioè **131,56 miliardi**.
- Edifici: 502.427. Investimenti ammessi a detrazione 124,86 miliardi; lavori conclusi ammessi 122,67 miliardi → **98,2%** dei lavori realizzati (in valore).
- Confronto: al 30 aprile 2026 erano 131,97 miliardi; il calo è dovuto alla revisione della banca dati (nota 2 del report: dal bollettino di maggio, attività «per migliorare la coerenza della banca dati»). Esistono anche i report al 31/5, 31/7, 31/8 e 30/9/2026.
- ENEA, Rapporto annuale detrazioni 2026 (dati al 31/3/2026): lavori finiti entro il 31/12/2025 = 126,7 miliardi di detrazioni.

### 8. Frodi sui crediti edilizi: CORRETTO / PRECISATO (cifre ufficiali diverse da quelle della stampa)

- **Corte dei conti**, Relazione sul rendiconto generale dello Stato 2025, Sintesi (24 giugno 2026): Guardia di finanza, «nel periodo 2021-2025, il sequestro di crediti inesistenti per oltre 9,4 miliardi» (frodi su bonus edilizi ed energetici). Nel 2025 Agenzia delle entrate: sequestri bonus edilizi 348 milioni; cessioni non ammesse 851 milioni; crediti sospesi (F24) oltre 4 miliardi. https://www.corteconti.it/Download?id=081b4029-ada4-401b-9464-50718af50cdf
- **Guardia di finanza**, 252° anniversario (bilancio 1/1/2025-31/5/2026): «1 miliardo di euro di crediti d'imposta agevolativi in materia edilizia ed energetica inesistenti» sequestrati; 2,4 miliardi di crediti (di ogni tipo) segnalati per il «blocco». https://www.gdf.gov.it/it/gdf-comunica/notizie-ed-eventi/eventi/anno-2026/252deg-anniversario-della-fondazione-della-guardia-di-finanza/comunicati-stampa/252deg-anniversario-della-fondazione-della-guardia-di-finanza
- **Agenzia delle entrate**, memoria alla Commissione Bilancio della Camera (dati al 10 maggio 2023): crediti irregolari individuati **11,8 miliardi** (7,4 sequestrati, 3,4 sospesi e scartati, 1,0 indagini in corso). Ripartizione: bonus facciate 58%, ecobonus 23%, sismabonus 8%, **Superbonus 5%**, bonus locazioni 5%. https://documenti.camera.it/leg19/documentiAcquisiti/COM05/Audizioni/leg19.com05.Audizioni.Memoria.PUBBLICO.ideGes.29873.15-02-2024-15-00-53.470.pdf
- Il dato «circa 15 miliardi (8,6 sequestrati + 6,3 scartati)», attribuito ad Agenzia delle entrate al Senato (aprile 2024), è **solo fonte secondaria**: il PDF del Senato non è scaricabile in automatico (errore 403).
- Il «5,6 miliardi nella Relazione della Corte dei conti sul 2021» **non è stato trovato** sulla fonte primaria.
- Per la scheda: le frodi riguardano soprattutto bonus diversi dal Superbonus (bonus facciate in testa), almeno fino al 2023.

### 9. Effetto sul deficit 2020-2023 di Superbonus e bonus facciate: SOLO FONTE ISTITUZIONALE SECONDARIA (dossier Camera che riporta la nota ISTAT); cifra precisata

- Camera dei deputati, Osservatorio sulla finanza pubblica, Dossier n. 4 «Superbonus» (23/5/2024), che riporta la nota ISTAT del 26 aprile 2024 al Senato (DL 39/2024): per il solo Superbonus effetti 2020-23 «complessivamente pari, in valore assoluto, a oltre 150 miliardi di euro»; in % del PIL 0,03 (2020), 0,9 (2021), 2,8 (2022), 3,9 (2023). **Superbonus + bonus facciate: «oltre 175 miliardi»**. https://documenti.camera.it/leg19/dossier/testi/Dossier_OFP_04_Superbonus.htm
- Quindi «oltre 150 miliardi» vale per il **solo Superbonus**; con il bonus facciate la cifra è **oltre 175 miliardi**. UPB (audizione DL 39, 18/4/2024): circa 170 miliardi dal conto delle AP del 1° marzo 2024 (prima della revisione di aprile).
- La nota ISTAT originale non l'ho trovata sul sito ISTAT; la copia su lavoripubblici.it non si scarica. La Notifica ISTAT del 22/4/2024 conferma solo la revisione (-0,2 punti di PIL sul deficit): https://www.istat.it/it/files/2024/04/Notifica_22_04_2024_finale.pdf. Le serie ISTAT successive possono aver rivisto di poco questi importi.

### 10. Risparmio energetico ENEA 16,2 TWh/anno: CONFERMATO (il costo per kWh va corretto)

Fonte: ENEA, *Rapporto annuale detrazioni fiscali 2026* (dati al 31 marzo 2026), capitolo SuperEcobonus: «si osserva un risparmio energetico pari a 16,2 TWh/anno, di cui 14,9 TWh/anno» per i lavori finiti entro il 2024. Letto nella copia integrale pubblicata da ANCE (238 pagine): https://ance.it/wp-content/uploads/allegati/report-enea-detrazioni-fiscali-2026.pdf (l'originale è sul sito efficienzaenergetica.enea.it).
- Si riferisce a 481.785 edifici con lavori finiti entro il 31/12/2025; detrazione 126,7 miliardi.
- Costo: 126,7 miliardi / 16,2 TWh/anno = **circa 7,8 euro per ogni kWh risparmiato all'anno** (nostro calcolo), non «circa 7».

---

## Scheda «L'evasione fiscale vale più di 100 miliardi l'anno»

### 11. Relazione MEF evasione 2026: CONFERMATO, con due precisazioni

Fonte: MEF, *Relazione sull'economia non osservata e sull'evasione fiscale e contributiva - anno 2026* (file datato 30/9/2026; art. 10-bis.1 c. 3 L. 196/2009).
Pagina: https://www.mef.gov.it/ministero/commissioni/rel_ev/index.html
PDF: https://www.mef.gov.it/export/sites/MEF/ministero/commissioni/rel_ev/documenti/1_Relazione-evasione-fiscale-e-contributiva-2026_09_30.pdf

| Dato | Bozza | Relazione | Esito |
|---|---|---|---|
| Gap totale 2023 (imposte + contributi) | 107,9-112,8 mld | «compreso fra 107,9 e 112,8 miliardi di euro» (Tab. I.1: 107.921-112.825 milioni) | confermato |
| Solo imposte 2023 | 98,7-100,1 mld | «pari a 98,7-100,1 miliardi» (Tab. I.1) | confermato |
| Contributi 2023 | n.d. | 9,2-12,7 miliardi | dato in più |
| Propensione all'evasione 2023 | 17,2% | «al 17,1-17,3%» (Tab. I.2) | confermato (17,2 = valore medio) |
| 2022 | 17,4% | 17,3-17,5% | confermato |
| «Quasi 20% nel 2018» | | La serie della Relazione 2026 parte dal **2019**: 19,5-19,7% (19,7-20,0% al netto di accise e IMU) | **corretto: anno 2019, non 2018** |
| IRPEF autonomi e imprese | 59,7%; 38,4 mld | 59,7% (Tab. I.2/I.5); gap 38.387 milioni | confermato |
| IRPEF dipendenti (irregolari) | ~2% / 2,3% | 1,6-2,3% (Tab. I.2) | confermato (intervallo) |
| IVA | 34,4 mld; 20,3% | 34.355 milioni; 20,3% | confermato |
| Gap 2022 rivisto | 100,9-105,2 mld | Tab. I.1, 2022: 100.865-105.225 milioni | confermato |

- Dalla stessa Relazione: rispetto al 2019 la propensione è scesa di circa 2,4 punti; obiettivo PNRR (-10% nella media 2022-23 rispetto al 2019) raggiunto con -12%.
- Che sia allegata al DPFP trasmesso il 2 ottobre 2026 non l'ho controllato sul DPFP (documenti.camera.it); la data del file (30/9/2026) è coerente.

---

## Riepilogo

| N. | Esito | Valore |
|---|---|---|
| 1 | corretto | 114,9 / 122,5 / 128,4 / 131,3 / 131,9 mld; 6,4 / 7,3 / 7,0 / 6,6 / 6,2% PIL (RGS Rapp. 13, Tab. 1.1) |
| 2 | calcolato (corregge la bozza) | 2019-2025: +23,2% nominale; reale +2,2% con IPCA, +5,6% con deflatore consumi individuali AP |
| 3 | confermato (dato provvisorio) | Italia 6,2% PIL 2025; media semplice OCSE 7,1%; ultima nel G7 |
| 4 | confermato con precisazione | RGS/Sistema TS 46,4 (2024) e 49,2 (2025); out of pocket ISTAT 42,8 e 42,4 |
| 5 | confermato | Italia 43,9%, 2ª dopo la Grecia (44,8%); UE 37,1% |
| 6 | solo fonte secondaria (meccanismo confermato) | bonus 4,41 mld = ~0,2 punti di PIL; pressione 2025 43,1% |
| 7 | corretto (aggiornato) | 131,56 mld al 31/10/2026; 98,2% lavori conclusi |
| 8 | corretto / precisato | GdF 2021-2025 oltre 9,4 mld sequestrati (Corte dei conti); AdE 11,8 mld al 5/2023, Superbonus 5%; «15 mld» solo stampa |
| 9 | solo fonte istituzionale secondaria | oltre 150 mld solo Superbonus; oltre 175 mld con bonus facciate |
| 10 | confermato | 16,2 TWh/anno; costo ~7,8 €/kWh annuo (non 7) |
| 11 | confermato (anno 2018 → 2019) | 107,9-112,8; 98,7-100,1; 17,1-17,3%; 59,7%; dipendenti 1,6-2,3% |
