# Energia più equa: quanto pesa l'energia secondo quanto guadagni

*Nota di ricerca del 1° dicembre 2026 per l'area 03 (energia). È una bozza scritta da un agente AI e non è stata rivista da una persona.*

La nota non rifà tre lavori già presenti:
- 03-P1 «Dividendo climatico» (SAD, bonus clima per ISEE ≤ 15.000);
- 03-P2 (CfD e pool rinnovabile per i vulnerabili);
- 01-P5 (PPA per le PMI).

Non ripete nemmeno la sezione 1.4 di `benchmark/casa_redditi.md`, né le coperture SF28, SAD10, SAD12 e SAD22. Dove le azioni candidate si sovrappongono, lo dico.

**Possibile doppione.** Le serie `03b_ue_prezzi_famiglie` e `03b_ue_componenti_prezzo_elettrico` (script 03b, lavoro parallelo sui territori) possono coincidere con le mie `03c_prezzi_fasce_consumo` e `03c_componenti_prezzo_elettrico`: vanno confrontate.

**Script.** Lo script nuovo è `dati/script/03c_energia_redditi.py`. Gira in meno di un minuto e scrive il registro `dati/serie/_registro_03c.csv`. Le serie sono in `dati/serie/`:
- **ISTAT, spese delle famiglie (Coicop 2018), quinti di spesa, 2022-2025:** `03c_spesa_energia_quinti_istat`.
- **Microdati Banca d'Italia, IBF 2022, per decile o quinto di reddito equivalente:**
  - `03c_ibf_energia_decili`: spesa per luce e gas, quota sul reddito, mercato tutelato o libero, arretrati, investimenti;
  - `03c_ibf_reazioni_rincari`: come le famiglie hanno reagito ai rincari del 2022;
  - `03c_ibf_bonus_casa_quinti`: chi ha usato Superbonus, ecobonus e gli altri bonus edilizi nel 2022.
- **Eurostat:**
  - `03c_prezzi_fasce_consumo` (nrg_pc_204 e nrg_pc_202);
  - `03c_componenti_prezzo_elettrico` (nrg_pc_204_c);
  - `03c_eurostat_poverta_energetica` (ilc_mdes01 e ilc_mdes07).
- **Banca d'Italia, QEF 738, trascritta con il calcolo del tasso di compensazione:** `03c_caro_energia_quinti`.
- **Stima GovernAI:** `03c_ets2_costo_quinti`.
- **Cifre trascritte:** `03c_cifre_trascritte`, 65 cifre con fonte e URL.

**Legenda.**
- **[Fatto]**: dato ufficiale o risultato pubblicato, con la fonte.
- **[Stima]**: calcolo di GovernAI, con le ipotesi dichiarate.
- **[Valutazione]**: un giudizio.

**Fonti lette in testo integrale:**
- Banca d'Italia: questionario e fascicolo IBF 2022; QEF 738/2022 (Curci, Savegnago, Zevi, Zizza), tavola 2; QEF 1083/2026 (povertà energetica e statistica ufficiale).
- OIPE, *La povertà energetica in Italia nel 2024* (17/12/2025).
- ARERA:
  - comunicati sulla Relazione annuale 2025 (1/7/2026) e sul Rapporto bonus sociali 2025 (17/11/2026);
  - Monitoraggio retail 2025 (rapporto 354/2026);
  - delibera 588/2025 con le tabelle degli importi dei bonus;
  - comunicati sull'aggiornamento dei prezzi per i vulnerabili (IV trimestre 2026 e settembre 2026).
- Camera-RGS, dossier DFP 8 (misure del 2022).
- Commissione UE, orientamenti C/2025/1597 sul Fondo sociale per il clima.

**Fonti lette solo in sintesi o attraverso la stampa:**
- UPB, Flash 2/2022 e audizione sui bonus edilizi del 16/3/2023 (il sito UPB rifiutava l'accesso automatico).
- Bruegel, misure nazionali.
- Piano sociale per il clima italiano (QualEnergia, Renewable Matter).
- ENEA sul costo del Superbonus (Avvenire).
- T&E e Università della Tuscia sulla povertà da trasporto (Teleborsa).

---

## In breve

1. **[Fatto] L'energia di casa pesa più del doppio per chi ha meno.**
   - Nel 2025 il quinto delle famiglie che spendono meno destina all'energia domestica l'**8,2%** della spesa; il quinto che spende di più il **3,6%** (ISTAT).
   - Nel 2022, anno dei rincari, per il **decimo più povero** luce e gas valevano il **14,7% del reddito**; per il decimo più ricco il **2,9%**.
   - Nel decimo più povero il **63%** delle famiglie ha speso per luce e gas più del 10% del reddito (IBF, elaborazione GovernAI).
2. **[Fatto] I carburanti, invece, pesano poco di più sul ceto medio.** Valgono circa il **5%** della spesa nei quinti dal secondo al quarto, il 4,6% nel primo e il 3,8% nel quinto (ISTAT 2025). Il problema dei carburanti riguarda soprattutto il territorio, cioè chi non ha alternative all'auto, più che il reddito.
3. **[Fatto] Gli aiuti del 2022 sono andati a tutti, e di più a chi aveva di più.**
   - Su circa **60 miliardi** di misure del 2022, la parte non mirata è la più grande: oneri azzerati 12,4 miliardi, accise sui carburanti 6,0, IVA sul gas al 5% 2,5, crediti alle imprese 20,3. Il bonus sociale vale **2,8 miliardi** (Camera-RGS).
   - Per la Banca d'Italia le misure non mirate hanno dato **811 euro** a una famiglia del quinto più ricco e **468** a una del quinto più povero.
   - Il tasso di compensazione della perdita è stato del **57%** nel primo quinto e del **26%** nel quinto più ricco. A fare la differenza è stato quasi solo il bonus sociale.
4. **[Stima] Con aiuti mirati, nel 2022 si potevano risparmiare circa 11 miliardi.**
   - Le misure non mirate per le famiglie (oneri, accise, IVA) valgono circa **16,6 miliardi**. Due terzi sono andati al 60% più ricco.
   - Dare al 40% più povero la stessa somma costava circa **5,4 miliardi**.
5. **[Fatto] Il bonus sociale automatico funziona, ma è stretto.**
   - Con la soglia ISEE a 15.000 euro (2023) le famiglie con il bonus elettrico erano **4,6 milioni**.
   - Con la soglia tornata a 9.530 euro sono scese a **2,7 milioni** nel 2025.
   - Per l'OIPE meno di **una famiglia su cinque** in povertà energetica riceve il bonus elettrico.
   - Il bonus 2026 vale **146-204 euro l'anno** per la luce e **39-157 euro** per il gas.
6. **[Fatto] La povertà energetica è al massimo storico.**
   - Nel 2024 sono **2,4 milioni di famiglie (9,1%)** secondo l'indicatore italiano (OIPE, m-LIHC). Si va dal 18,1% in Puglia al 5,0% nel Lazio.
   - Con l'indicatore Eurostat l'**8,6%** delle persone non riesce a scaldare la casa (UE 8,8%). Tra chi è sotto la soglia di povertà la quota sale al **20,9%** (UE 19,6%). Gli arretrati sulle bollette salgono al **5,9%** (era il 4,1% nel 2023).
7. **[Fatto] Chi consuma poco paga l'elettricità quasi il doppio al kWh.**
   - Sotto i 1.000 kWh l'anno il prezzo è **0,64 euro/kWh**, contro 0,31-0,36 delle fasce medie (Eurostat, I semestre 2026).
   - Gli oneri per le rinnovabili valgono **9,2 centesimi** al kWh per chi consuma poco e **3,6** nella fascia tipica (Eurostat 2025).
   - I vulnerabili rimasti in maggior tutela pagavano a gennaio 2026 **27,97 c/kWh**, contro **25,3** del servizio a tutele graduali (STG) assegnato con gara.
8. **[Stima] L'ETS2 (dal 2028) costerà circa 5 miliardi l'anno alle famiglie, a 45 euro per tonnellata.**
   - Il costo è di circa **113 euro l'anno** per il quinto con meno spesa e **262** per quello con più spesa. In quota della spesa è un po' regressivo: 0,65% contro 0,45%.
   - Il Fondo sociale per il clima dà all'Italia circa **7 miliardi in sette anni**: circa 1 miliardo l'anno, un quinto del costo.

---

## 1. Quanto pesa l'energia per livello di reddito

### 1.1 ISTAT: quota della spesa per quinto di spesa equivalente

**[Fatto]** Serie `03c_spesa_energia_quinti_istat`. I quinti sono di **spesa**, non di reddito: chi ha poco reddito ma risparmi può stare in un quinto più alto.

Energia della casa (elettricità, gas, altri combustibili), in % della spesa totale:

| Quinto di spesa | 2022 | 2023 | 2024 | 2025 | € al mese 2025 |
|---|---|---|---|---|---|
| 1° (spende meno) | 8,9 | 7,9 | 8,1 | **8,2** | 119 |
| 2° | 7,4 | 6,8 | 6,7 | 7,3 | 144 |
| 3° | 6,7 | 5,9 | 5,8 | 5,9 | 150 |
| 4° | 5,5 | 4,8 | 4,7 | 5,1 | 160 |
| 5° | 3,9 | 3,3 | 3,2 | **3,6** | 171 |
| Totale | 5,7 | 5,1 | 5,0 | 5,4 | 149 |

Carburanti e lubrificanti per i veicoli privati, in % della spesa totale:

| Quinto di spesa | 2022 | 2025 | € al mese 2025 |
|---|---|---|---|
| 1° | 4,8 | 4,6 | 67 |
| 2° | 5,4 | 5,0 | 98 |
| 3° | 5,2 | 5,1 | 128 |
| 4° | 5,1 | 4,7 | 147 |
| 5° | 4,1 | 3,8 | 185 |

**Lettura.**
- In euro la differenza è piccola: il quinto più ricco spende per l'energia di casa solo il 44% in più del quinto più povero (171 euro contro 119). Le bollette sono quasi un costo fisso.
- Per i carburanti la differenza in euro è grande (2,8 volte), quindi la quota sulla spesa è piatta. Una tassa sui carburanti pesa in modo quasi proporzionale sui redditi, ma molto diverso tra territori (vedi la sezione 6).

### 1.2 Banca d'Italia, IBF 2022: luce e gas sul reddito, per decile

**[Stima]** Serie `03c_ibf_energia_decili`. È un'elaborazione GovernAI sui microdati: 9.641 famiglie, domande E11 ed E19-E25 del questionario.
- Il gas comprende il riscaldamento autonomo e quello condominiale.
- Sono esclusi gasolio, GPL e legna, che nel questionario finiscono in «altre spese».
- Il reddito è il reddito netto senza l'affitto figurativo della casa in cui si vive. Il 2022 è l'anno del picco dei prezzi.

| Decile di reddito | Reddito netto medio | Luce + gas, € l'anno | Quota sul reddito (aggregata) | Famiglie oltre il 10% del reddito | Arretrati ≥ 90 giorni sulle bollette |
|---|---|---|---|---|---|
| 1° | 8.347 | 1.226 | **14,7%** | **63,2%** | **19,4%** |
| 2° | 14.018 | 1.425 | 10,2% | 47,6% | 12,1% |
| 3° | 18.381 | 1.660 | 9,0% | 39,1% | 5,8% |
| 5° | 24.059 | 1.772 | 7,4% | 23,7% | 4,1% |
| 7° | 32.521 | 1.971 | 6,1% | 13,5% | 0,8% |
| 10° | 82.025 | 2.352 | **2,9%** | 1,6% | 0,5% |
| Totale | 30.740 | 1.801 | 5,9% | 25,1% | 5,3% |

**[Fatto] Una famiglia su cinque del decimo più povero ha avuto arretrati di almeno 90 giorni sulle bollette nel 2022.** Nel decimo più ricco è una su duecento.

### 1.3 Come le famiglie hanno reagito ai rincari del 2022 (IBF, domanda E22)

**[Stima]** Serie `03c_ibf_reazioni_rincari`, in % delle famiglie (fino a 4 risposte per famiglia):

| Reazione | 1° quinto | 2° | 3° | 4° | 5° quinto |
|---|---|---|---|---|---|
| Ha ridotto i consumi di energia | 77,2 | 77,2 | 67,6 | 63,4 | 48,9 |
| Ha ridotto altre spese (cibo, vestiti...) | **50,4** | 38,5 | 36,3 | 26,6 | 15,7 |
| Ha ricevuto aiuti pubblici (es. bonus sociale) | **11,4** | 4,9 | 2,2 | 0,5 | 0,4 |
| Ha ritardato il pagamento di bollette | **8,2** | 2,8 | 2,2 | 0,9 | 0,9 |
| Aiuto da familiari o amici | 6,4 | 2,6 | 1,4 | 0,6 | 0,3 |
| Ha investito in risparmio energetico | 0,3 | 1,0 | 1,2 | 2,2 | 2,5 |
| Nessun cambiamento | 7,5 | 13,1 | 18,7 | 28,6 | **44,0** |

**[Valutazione]**
- Metà delle famiglie del quinto più povero ha tagliato altre spese, spesso il cibo.
- Solo l'11% dice di aver ricevuto un aiuto pubblico, anche se il bonus sociale nel 2022 arrivava a 3,8 milioni di famiglie. Molte probabilmente non sapevano di averlo, perché lo sconto è automatico e sta dentro la bolletta. Un aiuto invisibile protegge, ma non si vede.
- Chi può investire in efficienza sta nel quinto più ricco: 2,5% contro 0,3%. Vale anche per le intenzioni di investire nei prossimi tre anni: 23% nel decimo più ricco, 3% nel più povero.

---

## 2. Povertà energetica: due misure

- **[Fatto] Indicatore italiano (PNIEC/OIPE, m-LIHC).** Una famiglia è in povertà energetica in uno di due casi. Primo: ha una spesa energetica alta (oltre il doppio della quota media) e una spesa per il resto sotto la soglia di povertà. Secondo: non ha alcuna spesa per riscaldamento e ha una spesa bassa.
  - Nel 2024 le famiglie sono **2,4 milioni (9,1%)**: 1,3 milioni per il primo motivo, 1,1 milioni per il secondo («povertà nascosta»).
  - Tra le famiglie con minori la quota è dell'**11,4%**: 1,1 milioni di minori.
  - Le famiglie straniere hanno un'incidenza 2,5-2,8 volte quella media.
  - In ERP circa una famiglia su cinque è in povertà energetica.
  - Fonte: OIPE, dicembre 2025. I dati 2025 non sono ancora pubblicati.
- **[Fatto] Indicatori Eurostat (EU-SILC), serie `03c_eurostat_poverta_energetica`:**

| % persone | IT 2023 | IT 2025 | UE 2025 |
|---|---|---|---|
| Non riesce a scaldare la casa, tutti | 9,5 | 8,6 | 8,8 |
| Non riesce a scaldare la casa, sotto la soglia di povertà | 21,6 | **20,9** | 19,6 |
| Arretrati sulle bollette, tutti | 4,1 | **5,9** | 7,0 |
| Arretrati sulle bollette, sotto la soglia di povertà | — | **12,0** | 16,8 |

- **[Fatto] Manca una statistica ufficiale.** Il PNIEC 2020 fissava l'obiettivo del 7-8% al 2030. L'aggiornamento 2024 non fissa obiettivi e usa in via provvisoria l'indicatore soggettivo. La Banca d'Italia e l'ISTAT (QEF 1083/2026) propongono di adottare l'm-LIHC nella statistica ufficiale ISTAT, unito ai dati amministrativi dei bonus.
- **[Fatto]** L'Osservatorio nazionale della povertà energetica (MASE, DM 131/2022) esiste sulla carta. Il recepimento della direttiva sull'efficienza energetica (UE) 2023/1791, che definisce la povertà energetica, non era completo a novembre 2026.

---

## 3. Bonus sociale elettrico e gas

**[Fatto]** Fonti ARERA: serie `03c_cifre_trascritte`.

| Anno | Soglia ISEE | Bonus elettrici | Bonus gas | Costo |
|---|---|---|---|---|
| 2021 | 8.265, da verificare (20.000 con 4+ figli) | 2,5 mln | 1,5 mln | — |
| 2022 | 12.000 | 3,8 mln | 2,4 mln | 2,8 mld dal bilancio (DFP 8) |
| 2023 | 15.000 | 4,6 mln | 3,0 mln | oltre 2,4 mld |
| 2024 | 9.530 | 2,8 mln | 1,7 mln | 0,45 mld (OIPE) |
| 2025 | 9.530 | 2,7 mln | 1,6 mln | circa 1,3 mld secondo il Rapporto ARERA; la Relazione annuale riporta altre cifre |
| 2026 | 9.796 | — | — | — |

- **Contributo straordinario del 2025.** È di 200 euro, previsto dal DL 19/2025 per chi ha ISEE fino a 25.000 euro: **3,4 milioni di famiglie, 683 milioni**.
- **Importi 2026** (delibera ARERA 588/2025):
  - luce: 146 euro (1-2 persone), 186 euro (3-4), 204 euro (oltre 4);
  - gas: 39 euro senza riscaldamento, fino a 157 euro in zona climatica E.
  - Lo sconto vale circa il **30%** della spesa elettrica e il **15%** di quella per il gas.
- **[Fatto] L'automatismo ha funzionato.** Fino al 2020, quando il bonus si chiedeva, lo riceveva circa un terzo degli aventi diritto. Nel 2021, primo anno automatico, oltre 3 milioni di famiglie: due terzi non avevano mai fatto domanda (ARERA). Nel 2025 oltre 4 milioni di famiglie sotto soglia sono entrate nella procedura.
- **[Valutazione] Tre difetti.**
  1. **È uno scalino.** A 9.796 euro di ISEE si prendono 146-204 euro; a 9.800 nulla.
  2. **Cambia ogni anno per decreto.** Soglia a 12.000, poi 15.000, poi di nuovo 9.530, più un bonus a 25.000: le famiglie non sanno su cosa contare.
  3. **Il costo ordinario sta in bolletta.** È pagato con gli oneri di sistema da tutti i clienti, in proporzione ai kWh. In pratica è una tassa sui consumi che finanzia un trasferimento sociale. La sua progressività dipende da quanto consumano i ricchi, non dal loro reddito.

---

## 4. Gli aiuti contro il caro energia 2022-2023: chi ha ricevuto che cosa

- **[Fatto] Quanto.** Bruegel conta **92,7 miliardi** stanziati dall'Italia tra settembre 2021 e gennaio 2023. Il dossier Camera-RGS conta **60,5 miliardi** di effetti nel solo 2022.
- **[Fatto] Distribuzione (Banca d'Italia, QEF 738, 2022, euro per famiglia).** Serie `03c_caro_energia_quinti`:

| Quinto di reddito | Perdita senza misure | Aiuti totali | di cui oneri, accise, IVA | di cui bonus sociale | di cui 200/150 euro | Compensazione |
|---|---|---|---|---|---|---|
| 1° | 2.305 | 1.307 | 468 | 365 | 392 | **57%** |
| 2° | 2.675 | 1.356 | 567 | 206 | 441 | 51% |
| 3° | 3.160 | 1.205 | 642 | 27 | 374 | 38% |
| 4° | 3.497 | 1.224 | 685 | 3 | 341 | 35% |
| 5° | 4.292 | 1.115 | **811** | 0 | 189 | 26% |

- **[Fatto]**
  - Le misure hanno neutralizzato circa il **70%** dell'aumento della disuguaglianza (indice di Gini da 34,7 a 36,7 senza misure).
  - Per la Banca d'Italia il bonus sociale è stato la misura più efficace; i tagli di IVA e accise le meno efficaci.
  - Secondo l'UPB (Flash 2/2022, letto via stampa) il taglio delle accise ha dato al decimo più ricco **6,5 volte** il beneficio del decimo più povero.
- **[Stima]**
  - Le misure non mirate per le famiglie valgono circa **16,6 miliardi**: 26,15 milioni di famiglie per la media della colonna oneri, accise e IVA. Circa due terzi (11,2 miliardi) sono andati ai tre quinti più alti.
  - Dare ai due quinti più bassi lo stesso importo con un trasferimento mirato costava circa **5,4 miliardi**.
  - **[Valutazione]** In una crisi come quella del 2022 un canale mirato già pronto vale circa **10 miliardi di risparmio l'anno**, a parità di protezione per chi ha meno.

---

## 5. La bolletta: chi paga oneri e imposte

- **[Fatto] Elettricità, cliente vulnerabile tipo, IV trimestre 2026** (ARERA): 43,43 c/kWh, il 37% in più del trimestre prima.

| Voce | Quota |
|---|---|
| Materia energia | 68,6% |
| Rete | 14,2% |
| Oneri di sistema | 7,6% |
| Imposte | 9,6% |

  Spesa annua 2026: **665 euro**.
- **[Fatto] Gas, settembre 2026, cliente vulnerabile tipo (1.100 m³):** imposte **24,4%**, oneri 3,1%, rete 14,9%. L'IVA è al 10% fino a 480 m³ e al 22% oltre (al 5% dal IV trimestre 2021 a tutto il 2023). Le accise crescono per scaglioni di consumo.
- **[Fatto] Prezzo per fascia di consumo** (Eurostat nrg_pc_204, I semestre 2026, euro/kWh tutto compreso):

| Consumo annuo | IT | UE |
|---|---|---|
| Sotto 1.000 kWh | **0,640** | 0,497 |
| 1.000-2.499 kWh | 0,360 | 0,328 |
| 2.500-4.999 kWh | 0,314 | 0,283 |
| 5.000-14.999 kWh | 0,298 | 0,254 |

  Oneri per le rinnovabili (Eurostat nrg_pc_204_c, 2025): **9,2 c/kWh** sotto 1.000 kWh contro 3,6 nella fascia 1.000-2.499 kWh. Rete, oneri e imposte valgono il **47%** del prezzo per chi consuma poco e il **35%** per la fascia tipica.
- **[Valutazione]**
  - La fascia sotto 1.000 kWh comprende molte seconde case. Per i non residenti una parte degli oneri è fissa per punto di prelievo, quindi questo dato non misura da solo la regressività verso le famiglie povere.
  - Resta vero che oneri e accise si pagano a kWh o a punto di prelievo, non secondo il reddito. Finanziano incentivi alle rinnovabili decisi anni fa e il bonus sociale stesso.
  - Spostare una parte degli oneri sulla fiscalità generale è progressivo, ma costa. Per la parte rinnovabili pagata dalle famiglie (circa 3,6-3,9 c/kWh su circa 60 TWh domestici) l'ordine di grandezza è **2-2,5 miliardi l'anno** [Stima]. È la voce «bollette più leggere» di 03-P1 PIENA.
- **[Fatto] Fine della tutela.** Dati ARERA:
  - 2025, punti di prelievo domestici: **3,2 milioni** di vulnerabili in maggior tutela, **3,0 milioni** nello STG, 24,3 milioni nel mercato libero;
  - i vulnerabili sono il **36%** dei punti domestici (dicembre 2025), ma due su tre stanno nel libero;
  - prezzi a gennaio 2026 per 2.000 kWh: maggior tutela 27,97 c/kWh, STG 25,3 c/kWh;
  - nel 2025 il mercato libero è più caro della maggior tutela per tutte le classi di consumo;
  - gas 2025: libero 112,4 c/m³, servizio per i vulnerabili 93,5 c/m³;
  - con la migliore offerta del Portale si risparmiavano 114 euro l'anno sulla luce e 195 sul gas;
  - richieste di sospensione per morosità: 3,3% dei punti nel libero, 2,6% in maggior tutela; gas 2,0%.
  - Dal 1/4/2027 lo STG resta solo per chi non ha un venditore, e i vulnerabili nello STG tornano in maggior tutela (da verificare sulla pagina ARERA).
- **[Stima]**
  - Se i vulnerabili in maggior tutela pagassero il prezzo dello STG, che è stato assegnato con gara, risparmierebbero circa **53 euro l'anno** ciascuno: circa **0,17 miliardi** in tutto.
  - Un vulnerabile del gas che sta nel libero paga circa il **20%** in più del servizio per i vulnerabili.

---

## 6. Trasporti e carburanti

- **[Fatto]** I carburanti valgono il 4,5% della spesa delle famiglie, con poca differenza per quinto (sezione 1.1).
- **[Fatto] Aree interne** (ISTAT): 13,4 milioni di residenti (22,7%). Circa 5,3 milioni vivono in comuni periferici e ultraperiferici.
- **[Fatto] Uso dell'auto.** Nel 2019 andavano al lavoro solo in auto o moto 16,5 milioni di occupati; con i mezzi pubblici 2 milioni.
- **[Fatto, stampa: T&E e Università della Tuscia, ottobre 2026]**
  - 4,9 milioni di famiglie (18,5%) spendono per la mobilità almeno il doppio della mediana.
  - In **766 comuni** le alternative all'auto sono scarse.
  - **643.000** famiglie dei primi tre decimi sono vulnerabili ai rincari dei carburanti.
  - Nei comuni sotto 50.000 abitanti anche il decimo più povero ha in media 0,9 auto per famiglia.
- **[Valutazione]** Sul gasolio e sulla benzina il criterio giusto non è solo il reddito. Conta il reddito insieme al luogo, cioè avere o no alternative all'auto. Un bonus solo per ISEE copre male chi lavora con un reddito medio-basso in un comune senza treni né autobus.

---

## 7. Superbonus ed ecobonus: chi ha incassato

- **[Fatto] Costo.** Il Superbonus costa allo Stato circa **124 miliardi** (ENEA a fine 2025, via stampa). Le irregolarità accertate valgono circa 15 miliardi (Banca d'Italia, 2024).
- **[Fatto] Distribuzione.** Per l'UPB (audizione 16/3/2023, letta via sintesi) **metà** delle detrazioni edilizie 2008-2019 è andata al 10% più ricco dei contribuenti. Il Superbonus sarebbe «meno regressivo» grazie a cessione e sconto in fattura. Oltre il 60% è andato al Nord.
- **[Stima] Chi ha usato i bonus nel 2022** (IBF, domanda D26). Serie `03c_ibf_bonus_casa_quinti`, che conta le famiglie e non gli importi.

| Bonus | Famiglie che lo usano | quota al 1° quinto | quota al 5° quinto |
|---|---|---|---|
| Superbonus 110% | circa 490.000 | 15,5% | **40,5%** |
| Ecobonus 50-65% | circa 440.000 | 5,2% | **43,1%** |
| Bonus ristrutturazioni 50% | circa 1.010.000 | 4,9% | 39,3% |
| Bonus facciate | circa 440.000 | 0,8% | 51,0% |

  - Il 15% del Superbonus al primo quinto si spiega probabilmente con i condomini, dove partecipano anche famiglie povere. Il campione è piccolo: 19 casi nel primo quinto.
  - Gli importi, non pubblicati, sono quasi certamente più concentrati del numero di famiglie.
- **[Valutazione]** La spesa pubblica per l'efficienza delle case è andata per circa il 40% al quinto più ricco. Le famiglie povere hanno avuto il bonus in bolletta, che non riduce i consumi futuri. Questo è il nodo che SF28 e l'azione 2 di `casa_redditi.md` già affrontano.

---

## 8. ETS2 e Fondo sociale per il clima

- **[Fatto] ETS2.** Il sistema per edifici e trasporto stradale parte nel **2028** (rinviato dal 2027). A giugno 2026 Consiglio e Parlamento hanno concordato più quote di riserva quando il prezzo supera 45 euro per tonnellata: 40 milioni secondo Eunews, fino a 80 milioni secondo Euronews. Il testo ufficiale non l'ho trovato.
- **[Fatto] Fondo sociale per il clima.**
  - La dotazione UE è di 65 miliardi per il 2026-2032; scende a 54,6 se l'ETS2 parte nel 2028.
  - Per l'Italia sono circa **7,0 miliardi** (10,81%), più il 25% di cofinanziamento nazionale.
  - Il **Piano sociale per il clima** italiano (approvato dal Consiglio dei ministri il 4/8/2026, in valutazione a Bruxelles; dati di stampa) vale circa **9,3 miliardi**:
    - edifici 3,3 miliardi, soprattutto ERP in classe F e G;
    - trasporti 4,6 miliardi, di cui «Il mio conto mobilità» 1,74 miliardi, con voucher da 100-400 euro;
    - sostegno al reddito circa 1,34 miliardi: un «bonus sociale plus» fino a 400 euro l'anno per circa 4,7 milioni di famiglie con ISEE fino a 25.000 euro.
- **[Stima] Costo diretto dell'ETS2 per le famiglie** (serie `03c_ets2_costo_quinti`). Ipotesi:
  - 45 euro per tonnellata trasferiti per intero, pari a circa **+8%** sul prezzo di gas, gasolio da riscaldamento e carburanti;
  - nessuna riduzione dei consumi;
  - nessun effetto indiretto sui prezzi.

| Quinto di spesa | € l'anno | di cui carburanti | % della spesa | A 100 €/t |
|---|---|---|---|---|
| 1° | 113 | 64 | 0,65 | 251 |
| 2° | 161 | 94 | 0,68 | 358 |
| 3° | 195 | 123 | 0,64 | 433 |
| 4° | 219 | 141 | 0,58 | 487 |
| 5° | 262 | 177 | 0,45 | 582 |
| **Totale famiglie** | **190** | 120 | 0,57 | 422 |

  In tutto fanno circa **5,0 miliardi l'anno** a 45 euro per tonnellata e circa 11 miliardi a 100.
- **[Valutazione]**
  - Il Fondo sociale (circa 1 miliardo l'anno) copre circa un quinto del costo. Per compensare il 40% più povero (circa 1,4 miliardi l'anno a 45 euro) bastano Fondo sociale e una piccola parte delle aste nazionali ETS2. Le aste nazionali restano allo Stato e la direttiva ne vincola l'uso al clima e al sociale.
  - Il gettito delle aste ETS2 italiane non è stimato ufficialmente. Se l'ETS2 copre anche le imprese, è probabilmente superiore ai 5 miliardi pagati dalle famiglie.
  - Il problema politico vero è l'**autotrasporto e chi usa l'auto per forza**, più dei decili.

---

## 9. Che cosa i dati non dicono

- **Bonus pagati e bolletta.** L'IBF registra la spesa per luce e gas al netto del bonus sociale, quindi la quota sul reddito del primo decile è già «dopo il bonus».
- **Gasolio, GPL e legna** per il riscaldamento non sono separati nell'IBF. La povertà energetica nelle zone montane e nelle isole è quindi sottostimata.
- **Il 2022 è un anno eccezionale.** L'IBF 2024 (che uscirà nel 2026-27) dirà se la distribuzione è tornata normale.
- **I quinti ISTAT sono di spesa e non di reddito.** Non sono confrontabili uno a uno con i decili IBF.
- **L'automatismo del bonus fa uscire dalla povertà energetica una famiglia su otto** (OIPE, Tanda e Segre 2025): il bonus è piccolo rispetto alla spesa.

---

## Cosa funziona altrove

- **[Fatto] Francia, chèque énergie.**
  - Assegno di 48-277 euro l'anno, inviato in automatico secondo il reddito fiscale a circa **5,6 milioni** di famiglie (900 milioni nel 2024).
  - Nel 2025 il passaggio parziale alla domanda ha ridotto gli invii automatici a 3,8 milioni (−30%).
  - Si usa per qualunque energia, anche legna e lavori.
  - **Lezione**: l'automatismo pesa più dell'importo.
- **[Fatto] Francia, leasing sociale.**
  - Un'auto elettrica a circa **100 euro al mese** per chi ha reddito basso e fa più di 15 km per andare al lavoro: 50.000 auto nel 2024 e altre 50.000 nel 2025.
  - Il 45% dei beneficiari 2025 sta nei primi tre decimi di reddito; il 55% degli ordini viene da aree rurali.
  - Costa circa **7.000-13.000 euro per auto**. Nel 2025 è finanziato con i certificati di risparmio energetico, cioè fuori bilancio.
- **[Fatto] Austria, Klimabonus.**
  - Restituzione uguale a tutti, con una parte maggiore per chi vive dove i trasporti pubblici sono scarsi: 145-290 euro nel 2024. Costava circa 2 miliardi l'anno ed era pagato in automatico.
  - Abolito nel 2025 per risanare il bilancio. Il Budgetdienst del Parlamento ha giudicato regressiva l'abolizione.
  - **Lezione**: un dividendo universale costa molto ed è il primo a essere tagliato.
- **[Fatto] Portogallo, tarifa social.** Sconto del 33,8%, attribuito **in automatico** incrociando i dati della sicurezza sociale: circa 750.000 famiglie (7,5% della popolazione).
- **[Fatto] Spagna, bono social.** Sconto del 42,5% (57,5% per i casi gravi), ma **a domanda**: 1,8 milioni di forniture, costo circa 437 milioni, pagato dalle imprese elettriche.
- **[Fatto] Belgio, tarif social.** Ai beneficiari si applica in automatico il **prezzo più basso del mercato**, ricalcolato ogni trimestre dal regolatore (CREG): circa 500.000 forniture elettriche. Il servizio non dà uno sconto fisso: dà il miglior prezzo.
- **[Fatto] Regno Unito, Warm Home Discount.** 150 sterline a 5,5 milioni di famiglie (18,6%), abbinate in automatico con i dati della sicurezza sociale.
- **[Fatto] Germania, Deutschlandticket.** Abbonamento nazionale ai mezzi pubblici: 58 euro nel 2025, 63 euro nel 2026, circa 14,5 milioni di abbonati. Con il passaggio a 58 euro si è perso circa un milione di abbonati.

---

## Azioni candidate

Costi annui a regime per la finanza pubblica, **[Stima]** GovernAI da verificare.

**1. «Bonus energia senza scalini»: bonus sociale automatico e graduale fino a ISEE 15.000 euro**
- **Cosa.**
  - Sotto la soglia attuale (9.796 euro) il bonus resta pieno.
  - Tra la soglia e 15.000 euro scende in modo lineare fino a zero.
  - Soglia e importi sono fissati per legge per tre anni, indicizzati ai prezzi, senza decreti annuali.
  - Il «bonus sociale plus» del Piano sociale per il clima (fino a 400 euro, ISEE fino a 25.000) passa dallo stesso canale e alla stessa curva.
- **Costo.** Circa **0,2-0,25 miliardi l'anno** in più: circa 1,9 milioni di famiglie in più per la luce e 1,4 milioni per il gas, a metà importo in media. Con l'importo pieno fino a 15.000 euro (come nel 2023): 0,45.
- **Chi paga.** Oggi gli oneri in bolletta. Proposta: la quota nuova va sulla fiscalità generale.
- **Copertura.**
  - Fondo sociale per il clima, quota del sostegno al reddito: circa 0,2 miliardi l'anno nel 2026-2032;
  - poi il bonus clima di 03-P1 ESSENZIALE (fondo SAD), che può usare questo canale invece di crearne uno nuovo.
- **Strumento.** Legge di bilancio (art. 1 c. 375 L. 266/2005 e DL 185/2008) e delibera ARERA.
- **UE.** Compatibile. Il Fondo ammette il sostegno diretto al reddito fino al 37,5% del Piano (Reg. 2023/955, art. 6 c. 4: da verificare). La direttiva 2019/944, art. 28, chiede di proteggere i clienti vulnerabili.
- **Costituzione.** Artt. 3 c. 2 e 38. Nessun problema.
- **Sovrapposizioni.** 03-P1, bonus clima per ISEE ≤ 15.000: **da unire**, perché è lo stesso canale. SAD12 (bonus gas rafforzato) usa lo stesso meccanismo.

**2. «Prezzo migliore per i vulnerabili»: gara anche per la maggior tutela e passaggio automatico al servizio più economico**
- **Cosa.**
  - I 3,2 milioni di vulnerabili in maggior tutela ricevono il prezzo del servizio a tutele graduali, assegnato con gara.
  - Ogni anno chi ha il bonus ed è nel libero riceve dal SII il confronto con il servizio per i vulnerabili e un passaggio con un clic.
  - Modello belga: il miglior prezzo in automatico ai beneficiari.
- **Costo.** **≈ 0** per il bilancio. Le famiglie vulnerabili risparmiano circa **0,15-0,2 miliardi l'anno**: 53 euro a famiglia per la luce, fino al 20% per chi ha il gas nel libero.
- **Chi paga.** I margini dei venditori, attraverso la concorrenza in gara.
- **Copertura.** Nessuna necessaria.
- **Strumento.** Modifica dell'art. 11 del d.lgs. 210/2021 e dell'art. 22 del d.lgs. 164/2000 (servizio per i vulnerabili del gas); delibera ARERA prima del 1/4/2027.
- **UE.** Compatibile. La direttiva 2019/944 (art. 5, come modificato dalla dir. 2024/1711) consente prezzi regolati per i vulnerabili.
- **Costituzione.** Art. 41: limite proporzionato alla libertà d'impresa per un'utilità sociale.
- **Sovrapposizioni.** 03-P2 (pool rinnovabile per i titolari di bonus): complementare. Il pool dà energia a costo, questa azione il prezzo di gara su tutto il resto.

**3. «Crisi energetica, aiuti mirati»: un protocollo di legge per la prossima crisi**
- **Cosa.**
  - Quando i prezzi all'ingrosso (PUN o PSV) superano per due mesi una soglia, scatta da sola un'estensione temporanea del canale dell'azione 1, fino a ISEE 25.000-30.000 euro, a scalini decrescenti.
  - Sono **vietati per legge** i tagli generalizzati di accise, IVA e oneri, salvo deroga motivata votata dalle Camere.
  - Per i carburanti c'è un contributo per chi ha reddito basso e vive in comuni senza alternativa all'auto.
- **Costo.** **0** negli anni normali. In una crisi come quella del 2022 la protezione dei due quinti più bassi costa circa 5-6 miliardi invece dei 16-17 di misure non mirate: **circa 10 miliardi risparmiati** per anno di crisi.
- **Chi paga.** Il bilancio, solo in caso di crisi.
- **Copertura.** Un fondo di riserva per la crisi energetica, alimentato in deficit autorizzato o con la clausola di salvaguardia europea. Va deciso.
- **Strumento.** Legge ordinaria, che vincola anche i decreti-legge futuri solo politicamente: una legge non può vincolarne un'altra.
- **UE.** Compatibile e coerente con le raccomandazioni della Commissione e del Consiglio del 2022-23 (misure «temporanee e mirate»).
- **Costituzione.** Art. 81: rende più prevedibile la spesa delle crisi.
- **Sovrapposizioni.** 03-P1, art. 4 (clausola di sospensione dei SAD): complementare.

**4. «Le bollette non finanziano il welfare»: costo del bonus sociale fuori dagli oneri**
- **Cosa.** Il costo ordinario dei bonus sociali (circa 1,0-1,3 miliardi) passa dalla componente degli oneri in bolletta alla fiscalità generale, in tre anni. Gli oneri si riducono di conseguenza.
- **Costo.** **1,0-1,3 miliardi l'anno** a regime, oppure 0,35-0,45 l'anno se si sposta solo un terzo.
- **Chi paga.** Oggi tutti i clienti elettrici e del gas in proporzione ai consumi. Dopo, i contribuenti secondo il reddito: una redistribuzione progressiva.
- **Copertura.** Fondo SAD. È una versione mirata e meno costosa delle «bollette più leggere» di 03-P1 PIENA, che vale 2,5 miliardi.
- **Strumento.** Legge di bilancio e delibera ARERA.
- **UE.** Nessun problema. L'Italia lo ha già fatto nel 2022-23.
- **Costituzione.** Art. 53: un trasferimento sociale si finanzia meglio con la capacità contributiva che con i consumi.
- **Sovrapposizioni.** 03-P1 PIENA: alternativa. Va scelta solo se 03-P1 resta ESSENZIALE o ZERO.

**5. «Auto pulita a rate sociali»: leasing sociale per chi non ha alternative**
- **Cosa.**
  - Un leasing di auto elettriche piccole a circa 100 euro al mese per 4 anni, per chi ha ISEE fino a 20.000 euro, va al lavoro in auto per più di 15 km e vive in un comune periferico o ultraperiferico o senza servizio pubblico regolare.
  - Si parte con **20.000 auto l'anno**.
- **Costo.** Circa **0,14-0,2 miliardi l'anno**, con un aiuto di 7.000-10.000 euro per auto.
- **Chi paga.** Il Fondo sociale per il clima (ammissibile: Reg. 2023/955, art. 8, lett. e-f) oppure i certificati bianchi, come in Francia, a carico dei venditori di energia e quindi delle tariffe.
- **Copertura.** Riprogrammare una parte di «Il mio conto mobilità» (1,74 miliardi in sette anni) nel Piano sociale per il clima.
- **Strumento.** Decreto MASE-MIT dentro il Piano sociale per il clima; per i certificati bianchi, un DM MASE.
- **UE.** Compatibile. Serve la modifica del Piano già inviato a Bruxelles.
- **Costituzione.** Nessun problema.
- **Sovrapposizioni.** 03-P1, bonus clima per le aree interne senza trasporto pubblico: complementare. 04-P3 (treni per chi viaggia ogni giorno) dove le alternative esistono.

**6. «Efficienza prima a chi ha meno»: contributo diretto per le famiglie ISEE ≤ 20.000 e per l'ERP**
- **Cosa.** Per le famiglie a basso ISEE e i condomini con molti incapienti l'ecobonus diventa un contributo diretto, anticipato e gestito da un'unica agenzia (ENEA o GSE), con priorità alle classi F e G. Usa la quota edifici del Piano sociale per il clima (3,3 miliardi) e i risparmi di SF28.
- **Costo.** **0,3-0,5 miliardi l'anno**.
- **Chi paga.** Il Fondo sociale per il clima e il risparmio sui bonus dei redditi alti.
- **Copertura.** SF28 (0,6-0,9 miliardi a regime) e le risorse SAD22 vincolate all'efficienza delle case.
- **Strumento.** Legge di bilancio e decreto MASE.
- **UE.** Compatibile (direttiva EPBD 2024/1275, art. 17; Fondo sociale).
- **Costituzione.** Nessun problema.
- **Sovrapposizioni.** `casa_redditi.md`, azione 2 «Bonus casa a misura di reddito», e SF28: **è lo stesso disegno**. Qui ne propongo solo la quota energetica: vanno unite in un'unica scheda.

**7. «Niente buio d'inverno»: morosità senza distacco per chi ha il bonus**
- **Cosa.**
  - Per chi ha il bonus sociale o è vulnerabile, da novembre a marzo niente sospensione per morosità, ma una riduzione di potenza e un piano di rientro obbligatorio in 12 rate.
  - Il venditore segnala la morosità al Comune o all'ADI per un intervento sociale.
- **Costo.** **0,01-0,03 miliardi l'anno**, per crediti non riscossi in più: a carico del sistema attraverso il meccanismo ARERA per la morosità.
- **Chi paga.** Tutti i clienti, con pochi centesimi in bolletta.
- **Copertura.** Tariffe.
- **Strumento.** Delibera ARERA (TIMOE) e una norma breve.
- **UE.** Compatibile. La direttiva 2019/944, art. 28 c. 2, chiede misure per evitare i distacchi dei vulnerabili.
- **Costituzione.** Artt. 2 e 32.
- **Sovrapposizioni.** Nessuna nel programma.

**8. «Povertà energetica misurata»: statistica ufficiale e valutazione per decile**
- **Cosa.**
  - L'ISTAT pubblica ogni anno l'indicatore m-LIHC, come proposto nel QEF 1083.
  - Si incrociano i dati dei bonus (SII e INPS) con quelli ISEE per misurare chi resta fuori.
  - L'UPB valuta per decile ogni misura energetica sopra i 500 milioni.
  - Si fissa per legge l'obiettivo del 7% al 2030.
- **Costo.** **< 0,005 miliardi**.
- **Chi paga.** Il bilancio.
- **Copertura.** Riallocazione.
- **Strumento.** Recepimento della direttiva 2023/1791 (in ritardo) e programma statistico nazionale.
- **UE.** Necessaria: l'Italia è in ritardo sul recepimento.
- **Costituzione.** Nessun problema.
- **Sovrapposizioni.** `casa_redditi.md`, azione 5, e 01-P23: si possono unire.

---

## Scelte politiche aperte

1. **A chi restituire il costo del clima.** Tre opzioni:
   - (a) a tutti, uguale per tutti: dividendo austriaco, molto visibile ma costoso (2,5-5 miliardi) e facile da tagliare;
   - (b) solo ai redditi bassi, attraverso il bonus sociale: costa poco (0,2-1,4 miliardi), ma chi è appena sopra la soglia paga senza ricevere;
   - (c) per luogo oltre che per reddito: aree interne e pendolari obbligati, più giusto sui carburanti ma più complesso.

   Il programma intermedio ha 03-P1 in ZERO: oggi GovernAI non restituisce nulla dei SAD e dell'ETS2 oltre al Fondo UE.
2. **Il bonus deve stare in bolletta o in busta?**
   - Lo sconto in bolletta è automatico e non si spende in altro, ma è invisibile: solo l'11% del primo quinto dice di aver ricevuto aiuti.
   - Un assegno come lo chèque énergie è visibile e si può usare anche per legna, gasolio e lavori, ma serve un pagamento.
   - Una terza via: sconto in bolletta più un avviso annuale «hai ricevuto X euro».
3. **Proteggere il prezzo o il reddito nella prossima crisi?** Tagliare accise e oneri è rapido e popolare, ma due terzi vanno ai tre quinti più ricchi. I trasferimenti mirati costano un terzo, ma lasciano scoperto chi sta sopra le soglie. GovernAI vuole legarsi le mani per legge (azione 3) o lasciare libero il governo della crisi?
4. **Mercato o prezzo regolato per i vulnerabili?** Dal 2027 la legge spinge i vulnerabili verso il libero, dove pagano di più. Mantenere un prezzo regolato (o di gara) protegge, ma riduce la concorrenza e va contro la linea UE di superare i prezzi regolati.

---

## Dati mancanti

- **Distribuzione per decile degli importi** (non del numero di famiglie) di Superbonus ed ecobonus, crediti ceduti compresi: Dipartimento delle finanze ed ENEA.
- **Gettito annuo degli oneri generali di sistema** (ASOS, ARIM) e quota pagata dalle famiglie: ARERA non lo pubblica in testo leggibile.
- **Numeri assoluti di sospensioni e distacchi** per morosità e il loro legame con il bonus o il reddito: ARERA, open data del monitoraggio retail.
- **Platea esatta degli aventi diritto** al bonus e tasso di adesione (SII e INPS), in particolare per il gas.
- **Stima ufficiale dell'ETS2 per decile in Italia** (UPB, Banca d'Italia, MEF) e gettito atteso dalle aste ETS2.
- **Testo ufficiale del Piano sociale per il clima italiano** e delle misure (letto solo via stampa).
- **Costo per il bilancio dei bonus 2022-2023** e importi 2025. Le cifre ARERA sul 2025 non sono coerenti tra loro.
- **IBF 2024**, per sapere se la distribuzione del 2022 era eccezionale.
- **Testo del Flash UPB 2/2022**: le cifre per decile sono state lette solo via stampa.

---

## Fonti

**ISTAT**
- Spese delle famiglie, SDMX 31_740_DF_DCCV_SPEMEFAM_COICOP_2018_7: https://esploradati.istat.it/SDMXWS/rest/data/IT1,31_740_DF_DCCV_SPEMEFAM_COICOP_2018_7,1.0/ALL?startPeriod=2022
- Focus aree interne 2022: https://www.istat.it/it/files/2022/07/FOCUS-AREE-INTERNE-2021.pdf
- Spostamenti 2019: https://www.istat.it/it/files/2020/05/spostamenti-sul-territorio_2019.pdf

**Banca d'Italia**
- IBF 2022, microdati: https://www.bancaditalia.it/statistiche/tematiche/indagini-famiglie-imprese/bilanci-famiglie/distribuzione-microdati/documenti/ind22_ascii.zip
- IBF 2022, questionario: https://www.bancaditalia.it/statistiche/tematiche/indagini-famiglie-imprese/bilanci-famiglie/documentazione/documenti/2022/Questionario_2022.pdf
- IBF 2022, fascicolo: https://www.bancaditalia.it/pubblicazioni/indagine-famiglie/bil-fam2022/Fascicolo_IBF_2022.pdf
- QEF 738/2022: https://www.bancaditalia.it/pubblicazioni/qef/2022-0738/QEF_738_22.pdf
- QEF 1083/2026: https://www.bancaditalia.it/pubblicazioni/qef/2026-1083/QEF_1083_26.pdf

**Eurostat**
- nrg_pc_204, nrg_pc_202, nrg_pc_204_c, ilc_mdes01, ilc_mdes07 (API): https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/

**OIPE**
- *La povertà energetica in Italia nel 2024*: https://oipeosservatorio.it/wp-content/uploads/2025/12/2025_PE_ITA_2024.pdf

**ARERA**
- I numeri della Relazione annuale 2025: https://www.arera.it/fileadmin/allegati/com_stampa/26/Comunicato_stampa_ARERA__I_numeri_della_Relazione_Annuale_2025.pdf
- Rapporto bonus sociali 2025: https://www.arera.it/fileadmin/allegati/com_stampa/26/26.11.16_Comunicato_ARERA_Rapporto_Bonus_sociali_energia_2025.pdf
- Bonus 2023: https://www.arera.it/comunicati-stampa/dettaglio/energia-nel-2023-oltre-75-milioni-di-bonus-sociali-24
- Soglia ISEE 2026: https://www.arera.it/comunicati-stampa/dettaglio/bonus-sociali-arera-alza-a-9796-euro-la-soglia-isee-per-laccesso-alle-agevolazioni-per-acqua-luce-gas-e-rifiuti
- Tabelle della delibera 588/2025: https://www.arera.it/fileadmin/allegati/docs/25/588-2025-R-com-TABELLE.xlsx
- Monitoraggio retail 2025 (rapporto 354/2026): https://www.arera.it/fileadmin/allegati/docs/26/354-2026-I-com.pdf
- Elettricità, IV trimestre 2026: https://www.arera.it/comunicati-stampa/dettaglio/elettricita-maggior-tutela-373-nel-iv-trimestre-2026-per-i-clienti-vulnerabili
- Gas, settembre 2026: https://www.arera.it/fileadmin/allegati/com_stampa/26/Nota_stampa_aggiornamento_mensile_vulnerabili_gas_SETTEMBRE_2026.pdf
- Comunicato del 2021 sul bonus automatico: https://www.arera.it/fileadmin/EN/PRESS/2021/210630eng.pdf

**Misure del 2022, UPB, Bruegel**
- Camera-RGS, dossier DFP 8: https://documenti.camera.it/leg19/dossier/testi/DFP008.htm
- UPB, Flash 2/2022: https://www.upbilancio.it/wp-content/uploads/2022/10/Sintesi-Flash-2_2022.pdf
- UPB, audizione del 16/3/2023: https://www.upbilancio.it/wp-content/uploads/2023/03/Sintesi-Audizione-incentivi-fisc_edil.pdf
- Pagella Politica sulle accise: https://pagellapolitica.it/articoli/costo-taglio-accise-carburanti
- Bruegel: https://www.bruegel.org/blog-post/fiscal-side-europes-energy-crisis-facts-problems-and-prospects

**Unione europea e Piano sociale per il clima**
- Commissione UE, orientamenti C/2025/1597: https://eur-lex.europa.eu/eli/C/2025/1597/oj/eng
- Reg. (UE) 2023/955: https://eur-lex.europa.eu/eli/reg/2023/955
- Raccomandazione (UE) 2023/2407: https://eur-lex.europa.eu/eli/reco/2023/2407/oj
- Piano sociale per il clima (stampa): https://www.qualenergia.it/articoli/piano-sociale-per-clima-93-miliardi-pronto-invio-bruxelles/ e https://www.renewablematter.eu/piano-sociale-per-il-clima-9-miliardi-in-cerca-di-una-direzione
- ETS2, riserva di stabilità (stampa): https://www.eunews.it/2026/06/11/scudo-ue-contro-il-caro-co2-per-stabilizzare-le-bollette-del-domani-consiglio-e-parlamento-trovano-laccordo/

**Superbonus e trasporti (stampa)**
- Superbonus, ENEA via Avvenire: https://www.avvenire.it/rubriche/zerovirgola/il-superbonus-ci-e-costato-come-sei-finanziarie-pero_103976
- Povertà da trasporto, T&E: https://www.teleborsa.it/DettaglioNews/99_2026-10-13_TLB/Transport-poverty-quasi-una-famiglia-italiana-su-cinque-fatica-a-sostenere-il-costo-della-mobilit.html

**Modelli esteri**
- Francia, chèque énergie: https://www.economie.gouv.fr/actualites/cheque-energie-envoi-des-cheques-partir-du-3-nombre-2025
- Francia, leasing sociale 2025: https://www.ecologie.gouv.fr/presse/50-000-vehicules-attribues-deuxieme-edition-du-leasing-social-plebiscitee-symbole-dune
- Francia, leasing sociale 2024: https://www.banquedesterritoires.fr/voitures-electriques-objectif-atteint-de-50000-vehicules-subventionnes-au-titre-du-leasing-social
- Austria, Klimabonus: https://www.parlament.gv.at/aktuelles/pk/jahr_2025/pk0509
- Portogallo, tarifa social: https://dgeg.gov.pt/pt/destaques/boletim-trimestral-da-tarifa-social-de-energia-outubro-a-dezembro-de-2025/
- Spagna, bono social: https://www.miteco.gob.es/va/energia/pobreza-energetica/pe-001/preguntas-frecuentes-bono-social.html
- Belgio, tarif social (stampa sindacale): https://www.lacsc.be/page-dactualites/2025/04/30/tarif-social-energie-pourquoi-reformer-un-systeme-qui-fonctionne
- Regno Unito, Warm Home Discount: https://www.gov.uk/government/statistics/warm-home-discount-statistics-2025-to-2026/warm-home-discount-statistics-2025-to-2026
- Germania, Deutschlandticket: https://www.bundesregierung.de/breg-de/aktuelles/deutschlandticket-2134074
