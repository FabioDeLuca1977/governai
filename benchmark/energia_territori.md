# Energia più equa: quanto conta dove abiti

*Ricerca del 1° dicembre 2026 per l'area 03 (energia). Bozza scritta da un agente AI, non rivista da una persona. Calcoli: `dati/script/03b_energia_territori.py`; dati: `dati/serie/03b_*.csv`, registro `_registro_03b.csv`. File scaricati in `dati/raw/03b_*`. Legenda: [Fatto] con fonte; [Stima] calcolo GovernAI; [Valutazione] giudizio. Le tabelle tratte da PDF sono lette in automatico (pdfplumber) o trascritte e controllate sul testo del PDF. Prima di entrare in una scheda vanno riscontrate sul documento.*

**Fonti lette.** Eurostat (EU-SILC `ilc_mdes01`, `ilc_mdes07`; prezzi `nrg_pc_204`, `nrg_pc_202`, `nrg_pc_204_c`; gradi giorno `nrg_chddr2_a`; popolazione `demo_r_d2jan`). OIPE, *La povertà energetica in Italia nel 2024*, tramite la tabella regionale della nota CGIA dell'11/4/2026. Banca d'Italia, QEF 1083/2026 (*Povertà energetica e statistica ufficiale*). ARERA: rapporto 413/2026/I/com sui bonus sociali 2025; continuità del servizio elettrico 2024 per ambiti. GSE, *Rapporto statistico solare fotovoltaico 2025*. Legambiente, *Energia condivisa* (marzo 2026, dati GSE sulle CER). ENEA, bollettino Superbonus al 31/10/2026; ENEA-CTI, RACEE 2025. ISTAT, Indagine sui consumi energetici delle famiglie (2013). GME, sintesi mensili. MASE, Catalogo SAD/SAF VIII ed.

**Perimetro.** La nota non ripete ciò che il programma già copre:
- 03-P1 (dividendo climatico e riforma SAD) e 03-P2 (CfD e pool rinnovabile). Nel programma intermedio sono nella variante ZERO.
- 01-P5 (PPA per le PMI).
- La povertà energetica nazionale (`benchmark/casa_redditi.md`, par. 1.4).
- SF28 (bonus edilizi in base al reddito), SAD10 (gasolio e GPL da riscaldamento nelle zone svantaggiate) e SAD12 (IVA sul gas).

Qui si misura solo ciò che cambia con il luogo: clima, povertà energetica, bonus, qualità della rete, accesso al gas, sole sui tetti, comunità energetiche, Superbonus ed edifici.

## In breve

1. **Il Sud è povero di energia il doppio del Centro-Nord.** Nel 2024 è in povertà energetica il 13,4% delle famiglie del Mezzogiorno, contro il 5,6% del Centro e il 7-8% del Nord. I picchi sono in Puglia (18,1%), Calabria (17,4%), Molise (17,0%) e Sardegna (15,3%). Il dato più basso è nel Lazio (5,0%). Fa eccezione al Nord il Trentino-Alto Adige (11,0%), dove pesa il freddo. [Fatto OIPE via CGIA]
2. **I bonus seguono il reddito, non il bisogno di energia.** Nel 2025 il bonus elettrico va a 17 famiglie su 100 nel Mezzogiorno e a meno di 7 nel Centro-Nord. Per ogni famiglia in povertà energetica ci sono 2,6 bonus elettrici in Campania e 1,7 nel Lazio. In Trentino-Alto Adige ce ne sono solo 0,36, in Molise 0,59 e in Piemonte 0,75. Secondo la Banca d'Italia, solo una famiglia povera di energia su cinque riceve il bonus. Nel 2023 i bonus hanno ridotto la povertà energetica di appena 0,5 punti (dal 9,5% al 9,0%). [Fatto ARERA, Banca d'Italia; Stima per i rapporti]
3. **Senza rete del gas non c'è bonus per il riscaldamento.** Nelle Isole ha un contratto gas di rete il 30% delle famiglie (Nord-Est 81%). In Sardegna nel 2025 i bonus gas sono 1.603: 0,2 ogni 100 famiglie, contro 9,7 in Campania. Nel 2013 gasolio e GPL erano il 40% della spesa energetica delle famiglie sarde e il 45% in Valle d'Aosta, contro il 10% in Italia. Lo sconto fiscale sul gasolio e sul GPL nelle zone svantaggiate (120 milioni) non guarda al reddito. [Fatto Banca d'Italia, ARERA, ISTAT, MASE; Stima]
4. **Al Sud la luce manca il doppio delle volte.** Nel 2024 un utente in bassa tensione del Mezzogiorno ha perso in media 60 minuti per interruzioni senza preavviso, con 5,6 interruzioni l'anno. Nel Centro-Nord ha perso 37 minuti, con 2,7 interruzioni. I casi peggiori sono la Campania (67 minuti), la Sardegna (66) e la Sicilia (64). Il Trentino-Alto Adige si ferma a 15. Nei comuni sotto i 5.000 abitanti della Puglia si arriva a 99 minuti. [Fatto ARERA; Stima per le medie]
5. **Il caldo estivo è triplicato, soprattutto dove si è più poveri.** I gradi giorno di raffrescamento sono passati da 113 (media 1981-1990) a 314 (2021-2025) in Italia: 2,8 volte. In Puglia sono 548, in Sicilia 512. In 14 province su 107 superano 500, tutte al Sud o nelle Isole (Crotone 648, Lecce 635, Brindisi 617). Il fabbisogno di riscaldamento è sceso del 20%. Bonus e indicatori guardano ancora quasi solo all'inverno. [Fatto Eurostat; Stima]
6. **Al Sud c'è il sole, ma ci sono meno pannelli sui tetti delle case.** Nel Mezzogiorno ci sono 25 impianti fotovoltaici domestici ogni 1.000 abitanti, nel Centro-Nord 33. In Campania sono 15, in Liguria 13, in Friuli-Venezia Giulia 65 e in Veneto 52. Le comunità energetiche (904 CER a fine 2025) sono 1,4 ogni 100.000 abitanti al Sud e 1,6 al Centro-Nord. In Campania sono 0,6, in Piemonte 2,9. [Fatto GSE, Legambiente; Stima]
7. **Il Superbonus ha dato di più al Centro-Nord e alle zone fredde.** Al 31/10/2026 lo Stato ha maturato detrazioni per 131,6 miliardi: 2.393 euro per abitante nel Centro-Nord e 1.912 nel Mezzogiorno. Si va da 4.684 euro in Valle d'Aosta e 3.944 in Abruzzo a 1.549 in Sicilia e 1.578 in Puglia. Tra le regioni, il Superbonus per abitante non segue la povertà energetica (correlazione −0,13). Segue il freddo (+0,66). Le case in classe F o G sono il 61% degli APE in Campania e il 55% in Puglia, contro il 46% in Italia. [Fatto ENEA, SIAPE via stampa; Stima]
8. **Rispetto all'UE: bollette care, disagio nella media.** Nel 1° semestre 2026 l'elettricità costa alle famiglie italiane 0,314 euro/kWh con le tasse, contro 0,283 nella media UE: è il 5° prezzo più alto su 27. Pesano l'energia (0,180 contro 0,125) e gli oneri per le rinnovabili (0,032 contro 0,007). Le reti costano meno (0,044 contro 0,082). Nel 2025 non riesce a scaldare la casa l'8,6% delle persone (UE 8,8%; 11,1% nel 2019). Gli arretrati sulle bollette salgono dal 4,5% al 5,9%. [Fatto Eurostat]

## 1. Povertà energetica e bonus per regione

Fonti: OIPE 2025 (incidenze regionali con un decimale) riprese nella tab. 1 della nota CGIA, https://www.qualenergia.it/wp-content/uploads/2026/04/Poverta-energetica-Cgia-mestre.pdf; ARERA 413/2026/I/com, figure 7 e 12 e tabelle 2-4, https://www.arera.it/fileadmin/allegati/docs/26/413-2026-I-com.pdf. Serie `03b_poverta_energetica_bonus_regioni`. Tutte le 40 cifre dei bonus e le 20 righe OIPE sono state trovate nel testo dei PDF.

| Regione | Povertà energetica 2024 (% famiglie) | Bonus elettrici ogni 100 famiglie (2025) | Bonus gas ogni 100 famiglie | Bonus elettrici per famiglia povera di energia |
|---|---|---|---|---|
| Puglia | 18,1 | 14,7 | 9,4 | 0,81 |
| Calabria | 17,4 | 19,5 | 6,7 | 1,12 |
| Molise | 17,0 | 10,0 | 7,4 | 0,59 |
| Sardegna | 15,3 | 12,0 | **0,2** | 0,79 |
| Sicilia | 14,4 | 19,5 | 5,5 | 1,35 |
| Basilicata | 14,1 | 11,3 | 7,8 | 0,80 |
| Trentino-Alto Adige | 11,0 | 4,0 | 2,0 | **0,36** |
| Piemonte | 10,1 | 7,6 | 6,1 | 0,75 |
| Campania | 7,8 | 20,2 | 9,7 | **2,60** |
| Lombardia | 7,2 | 6,4 | 5,6 | 0,89 |
| Lazio | 5,0 | 8,7 | 6,1 | 1,74 |
| **Italia** | **9,1** | 10,0 | 6,0 | 1,10 |

[Fatto per incidenze e numero dei bonus; Stima per i rapporti: le famiglie sono ricavate dividendo le famiglie in povertà energetica per l'incidenza]

- **Come si misura.** L'indicatore OIPE somma due gruppi. Il primo sono le famiglie a basso reddito con una spesa per energia più che doppia rispetto alla media: 1,3 milioni nel 2024. Il secondo è la povertà «nascosta»: famiglie sotto la spesa mediana che non spendono nulla per il riscaldamento (1,1 milioni). L'indicatore misura la spesa, non il comfort. In Campania l'incidenza è bassa (7,8%) anche perché d'inverno serve poco riscaldamento. La Banca d'Italia propone l'indicatore m-LIHC come statistica ufficiale. Una definizione nazionale non c'è ancora, anche se la direttiva UE 2023/1791 (EED, art. 2 e 24) la chiede. [Fatto QEF 1083/2026; slide OIPE, ACLI 26/6/2026]
- **Chi riceve il bonus.** Nel 2025 i nuclei con bonus elettrico per disagio economico sono 2,67 milioni (−4,6%), quelli con bonus gas 1,61 milioni (−6,2%). Inoltre 3,4 milioni di nuclei hanno ricevuto il contributo straordinario (683 milioni). Il riconoscimento è automatico: solo lo 0,3% degli aventi diritto con una fornitura resta escluso. Il bonus gas va per il 43% alla zona climatica E e per l'1% alla F. [Fatto ARERA]
- **Perché i bonus non coincidono con la povertà energetica.** Il bonus dipende dall'ISEE, che al Sud è più basso. La povertà energetica dipende anche dal clima, dalla casa e dal combustibile. Il bonus elettrico non cambia con il clima. Il bonus gas cambia con la zona climatica, ma esiste solo per chi ha il gas di rete. [Valutazione]
- **Effetto sulla povertà energetica.** Secondo Istat e Banca d'Italia, la povertà energetica sarebbe stata dell'8,6% senza bonus nel 2022 (7,7% con i bonus). Nel 2023 sarebbe stata del 9,5% (9,0% con i bonus). Nel 2022 il programma è costato 4,4 miliardi, circa 20 volte la media storica. [Fatto QEF 1083/2026, tab. 4.1]

## 2. Accesso al gas e combustibili «fuori rete»

- **Famiglie con un contratto gas di rete (2023).** Sono l'81,1% nel Nord-Est, il 76,6% nel Nord-Ovest, il 73,0% al Centro, il 56,8% al Sud e il 30,2% nelle Isole. Il dato copre solo il mercato libero (74% delle utenze gas): è un indicatore di accesso, non un censimento. [Fatto QEF 1083/2026, tab. 6.1, incrocio HBS-SII]
- **Spesa per fonte (ISTAT 2013, ultimo dato regionale in formato aperto).** La quota di gasolio e GPL sulla spesa energetica delle famiglie è del 45% in Valle d'Aosta, del 40% in Sardegna, del 23% in Trentino-Alto Adige, del 13% in Friuli-Venezia Giulia e del 9,8% in Italia. Le famiglie che usano gasolio spendono in media 1.398 euro l'anno, contro 1.004 per il metano. In Sardegna l'elettricità è il 49% della spesa energetica: lì si cucina e ci si scalda di più con la corrente. Legna e pellet non sono compresi. [Fatto ISTAT, flusso 18_635_DF_DCCV_CENERG_1; Stima per le quote; serie `03b_spesa_energia_fonte_regioni_2013`]
- **Sussidi geografici.** Le agevolazioni sul gasolio (EN.SI.22a, 49,9 milioni) e sul GPL (EN.SI.22b, 70,5 milioni) da riscaldamento nelle zone svantaggiate valgono 120 milioni nel 2025. Vanno a tutti i residenti, senza guardare al reddito. [Fatto MASE, Catalogo SAD/SAF VIII ed.] SAD10 le sostituisce in 4 anni con un contributo per pompe di calore e biomassa, con una salvaguardia per chi ha ISEE fino a 15.000 euro.
- **Comuni non metanizzati.** Non esiste un elenco ufficiale aggiornato e pubblico per regione. In Sardegna nel 2022 avevano una rete in esercizio 117 comuni su 377 (delibera regionale). FIPER stima 458 comuni montani non metanizzati in zona E-F adatti al teleriscaldamento a biomassa. [Fatto di fonte secondaria, da riscontrare]

## 3. Qualità del servizio elettrico

Fonte: ARERA, pubblicazione comparativa 2024 per ambiti ad alta (comuni oltre 50.000 abitanti), media e bassa concentrazione (sotto 5.000), https://www.arera.it/dati-e-statistiche/dettaglio/prestazioni-delle-imprese-distributrici-continuita-del-servizio-23. Sono state lette 91 righe impresa-regione-ambito. Media regionale ponderata per gli utenti. Serie `03b_continuita_elettrica_regioni`.

| Regione | Minuti persi per utente BT (2024) | Interruzioni per utente | Minuti nei comuni sotto 5.000 abitanti |
|---|---|---|---|
| Campania | 67,4 | 5,4 | 85,2 |
| Sardegna | 65,6 | 6,1 | 83,5 |
| Sicilia | 64,2 | 6,8 | 83,8 |
| Calabria | 57,4 | 5,7 | 70,5 |
| Puglia | 53,3 | 5,1 | **99,3** |
| Lazio | 45,4 | 3,2 | 54,6 |
| Lombardia | 34,6 | 2,5 | 40,6 |
| Emilia-Romagna | 31,4 | 2,5 | 58,4 |
| Trentino-Alto Adige | 14,5 | 1,1 | 19,4 |
| **Italia** | 44,5 | 3,7 | 56,7 |

[Fatto ARERA; Stima per le medie ponderate]

- **I piccoli comuni stanno peggio.** In Italia le interruzioni durano 36,8 minuti nei comuni grandi, 43,7 nei medi e 56,7 nei piccoli. [Stima]
- **Lettura.** ARERA premia e penalizza i distributori in base a obiettivi per ambito. I livelli obiettivo 2024-2025 sono 32 minuti (alta concentrazione), 43 (media) e 60 (bassa). La distanza tra Sud e Nord resta però doppia. Le cause probabili sono reti più vecchie e aeree, il caldo estivo, gli incendi e i furti di rame. [Fatto per i livelli obiettivo, delibera 543/2024; Valutazione per le cause]

## 4. Clima: meno freddo, molto più caldo

Fonte: Eurostat `nrg_chddr2_a` (JRC). Serie `03b_gradi_giorno` (NUTS2 e NUTS3).
- **Riscaldamento.** I gradi giorno di riscaldamento vanno da 1.015 in Sicilia a 4.371 in Valle d'Aosta (media 2021-2025). In 40 anni sono scesi del 20% in Italia e del 26% in Puglia e nel Lazio. [Fatto; Stima]
- **Raffrescamento.** I gradi giorno di raffrescamento sono 548 in Puglia, 512 in Sicilia, 462 in Sardegna, 419 in Calabria e 388 in Campania, contro 139 in Piemonte. Nel 1981-1990 la Puglia ne contava 202. Delle 14 province sopra quota 500, nessuna è al Centro-Nord. [Fatto; Stima]
- **Lettura.** Le cinque regioni con più povertà energetica sono tra le più calde d'Italia (correlazione tra povertà energetica e gradi giorno estivi +0,45). Il bonus elettrico però non cambia con il clima, e la Banca d'Italia segnala che la povertà energetica estiva è un fenomeno distinto. [Stima; Valutazione]

## 5. Sole sui tetti e comunità energetiche

Fonti: GSE, Rapporto statistico FV 2025 (dati di sintesi e tab. 24), https://www.gse.it/documenti_site/Documenti%20GSE/Rapporti%20statistici/Solare%20Fotovoltaico%20-%20Rapporto%20Statistico%202025.pdf; Legambiente su dati GSE, dicembre 2025, https://www.legambiente.it/wp-content/uploads/2026/03/CERS_PositionPaper2026_web.pdf. Serie `03b_fotovoltaico_cer_regioni`.

- **Fotovoltaico.** A fine 2025 gli impianti sono 2,09 milioni, per 43,7 GW. Gli impianti domestici sono 1,78 milioni (85% del totale), ma valgono solo il 22% della potenza. Producono energia per un valore stimato dal GSE in 2,06 miliardi l'anno. [Fatto GSE]
- **Impianti domestici ogni 1.000 abitanti.** Liguria 12,9, Campania 14,8, Lazio 23,1, Sicilia 25,5 e Puglia 26,4. Al contrario: Friuli-Venezia Giulia 64,8, Veneto 51,7 e Sardegna 41,7. Per potenza totale (impianti a terra compresi) il Sud è alla pari: 755 watt per abitante, contro 734 nel Centro-Nord. Il Sud ospita i grandi impianti, il Nord ha i tetti. [Fatto; Stima]
- **Lettura.** I pannelli sui tetti seguono la casa di proprietà in una villetta, il reddito e il credito, non il sole. Nei condomini delle città del Sud (Napoli, Palermo, Bari) il tetto è condiviso e conviene meno. [Valutazione]
- **Comunità energetiche.** A dicembre 2025 il GSE conta 1.561 configurazioni di autoconsumo, con 148,5 MW e 13.835 utenze. Di queste, 904 sono CER, con 8.653 utenti. Ci sono 2,9 CER ogni 100.000 abitanti in Piemonte, 4,2 in Trentino-Alto Adige e 3,7 in Friuli-Venezia Giulia. In Campania sono 0,6, nel Lazio 0,5 e in Basilicata 0,75. La Sicilia fa eccezione (2,0). [Fatto Legambiente su dati GSE; Stima]
- **Fondi.** Il contributo PNRR del 40% per le CER, oggi esteso ai comuni fino a 50.000 abitanti, è stato ridotto a 795,5 milioni. Altre fonti indicano 3.630 CER in esercizio al 30/6/2026, con una definizione diversa del GSE. [Fatto di stampa, da riscontrare] Il Reddito energetico nazionale (impianti domestici gratuiti per chi ha ISEE fino a 15.000 euro, riserva per il Mezzogiorno) ha coperto il 2024 e il 2025. Non risulta rifinanziato per il 2026. [Fatto, da riscontrare sul regolamento GSE]

## 6. Edifici e Superbonus

Fonti: ENEA, bollettino SuperEcobonus al 31/10/2026, https://www.efficienzaenergetica.enea.it/images/Report_31_10_2026.pdf (letto per regione); SIAPE via SAIE e Teleborsa (24/9/2026). Serie `03b_superbonus_regioni`.

- **Superbonus per abitante.** Le detrazioni maturate per lavori conclusi sono 131,6 miliardi. Per abitante: Valle d'Aosta 4.684 euro, Abruzzo 3.944 (ricostruzione dopo il sisma), Basilicata 3.330, Molise 3.155 e Trentino-Alto Adige 3.119. In fondo ci sono Sicilia 1.549, Puglia 1.578, Campania 1.736 e Liguria 1.751. Media Centro-Nord 2.393 euro, Mezzogiorno 1.912. [Fatto ENEA; Stima per abitante]
- **APE (2025).** Le case in classe F o G sono il 46% in Italia. Le regioni più alte sono Campania (61%), Lazio e Toscana (59%), Basilicata (57%), Molise (56%), Puglia (55%) e Umbria (54%). Tra le province spiccano Isernia, Rieti ed Enna (70%) e Napoli (65%). Le classi A sono il 20% in Valle d'Aosta e il 18% in Lombardia, contro l'11% in Italia. [Fatto SIAPE via stampa; la tabella completa per regione non è pubblica]
- **Lettura.** La spesa pubblica per le case si è concentrata dove fa più freddo e dove ci sono più proprietari con capienza fiscale. Non è andata dove ci sono più case in classe G e più famiglie povere di energia. Con SF28 i bonus futuri si riducono per i redditi alti. Resta da decidere dove spostare le risorse. [Valutazione]

## 7. Prezzi: uguali per tutti, ma non per costi

- **Prezzo zonale e prezzo unico.** Dal 1° gennaio 2025 gli acquisti all'ingrosso si regolano ai prezzi zonali. Le offerte alle famiglie restano agganciate al PUN Index GME, una media nazionale (115,32 euro/MWh nel 2025) (DM MASE 151/2024). A maggio 2026 i prezzi zonali erano di circa 123 euro/MWh al Nord e al Centro-Nord e di 111-114 euro nelle altre zone. A dicembre 2025 erano quasi uguali (114,7-115,8). [Fatto GME] Chi vive al Sud paga dunque il prezzo medio nazionale anche quando il prezzo della sua zona è più basso. La media annua per zona nel 2025 non è stata estratta (PDF GME con caratteri codificati).
- **Oneri e componenti.** Gli oneri generali sono gli stessi in tutta Italia. Comprendono 0,032 euro/kWh per le rinnovabili, contro 0,007 nell'UE. [Fatto Eurostat `nrg_pc_204_c`, 2025] Pesano di più, in proporzione, dove i consumi elettrici sono rigidi: chi si scalda o si raffresca con la corrente, nelle Isole e al Sud.
- **Shock 2026.** A marzo 2026, con la crisi in Iran, il gas è salito a 53 euro/MWh e l'elettricità a 143. La CGIA stima 5,4 miliardi di spesa in più per le famiglie nel 2026. [Fatto CGIA su GME, stima di parte]

## Cosa funziona altrove [Valutazione; fatti da riscontrare sulle fonti ufficiali]

| Paese | Misura | Cosa insegna | Giudizio |
|---|---|---|---|
| Francia | *Chèque énergie*: buono annuale automatico per reddito. Vale per qualsiasi fonte: luce, gas, gasolio, legna, e anche per lavori. | È neutrale rispetto al combustibile: raggiunge chi non ha il gas di rete. | Da copiare per Sardegna, montagna e isole minori. Rischio: buoni non usati senza invio automatico. |
| Spagna | *Bono social térmico*: pagamento annuale ai beneficiari del bonus elettrico. L'importo cresce con la zona climatica. | Lega il sostegno al clima, non al contratto gas. | Buono, semplice. L'importo medio è basso. |
| Austria | *Sauber heizen für alle*: fino al 100% del costo per sostituire caldaie a gasolio o gas con pompe di calore o teleriscaldamento, per le famiglie a basso reddito. | Elimina il gasolio dove si è poveri, senza anticipare soldi. | Molto efficace per famiglia. Costoso e limitato dalla capacità degli installatori. |
| Irlanda | *Warmer Homes Scheme* (SEAI): lavori gratuiti per chi riceve sussidi, gestiti dall'agenzia pubblica. | Uno sportello pubblico unico fa tutto, dalla diagnosi al cantiere. | Funziona, ma con liste d'attesa lunghe. |
| Regno Unito | *Energy Company Obligation*: obbligo per i fornitori di finanziare lavori nelle case dei poveri di energia. | Sposta il costo in bolletta. | Diversi problemi di qualità e frodi: serve un controllo pubblico forte. |
| Portogallo | *Vale Eficiência*: buono di circa 1.300 euro per piccoli lavori nelle famiglie vulnerabili. | Interventi piccoli, veloci, per molti. | Adatto alle case in affitto e ai climi miti. |

## Azioni candidate

**Vincoli.**
- *Competenze.* L'energia è materia concorrente (art. 117, c. 3 Cost.). Sardegna, Sicilia e Trentino-Alto Adige hanno statuti speciali. L'art. 119, c. 6 riconosce gli svantaggi dell'insularità. ARERA è indipendente: lo Stato può dare indirizzi, non ordini.
- *UE.* I sostegni alle famiglie non sono aiuti di Stato. Gli incentivi alle imprese e alle CER sì (CEEAG, GBER). Il Fondo sociale per il clima (Reg. UE 2023/955) va speso secondo il Piano sociale per il clima (dal 2026; ETS2 dal 2028). La direttiva EED (2023/1791) chiede che una quota dei risparmi energetici obbligatori riguardi i poveri di energia. La direttiva EPBD (2024/1275) chiede un piano di ristrutturazione che parta dagli edifici peggiori e dalle famiglie vulnerabili.
- *Bilancio.* Nel programma intermedio 03-P1 è a zero. Le azioni usano soprattutto fondi UE, coperture SAD già nel menu e tariffe.

| # | Azione | Che cosa cambia | Costo l'anno [Stima] | Chi paga | Strumento | UE e Costituzione | Sovrapposizioni |
|---|---|---|---|---|---|---|---|
| 1 | **Bonus calore per chi non ha il gas** | Un buono annuale automatico (INPS-SII, ISEE del bonus sociale) per chi si scalda con GPL in bombola, gasolio, legna o pellet o con pompa di calore, nei comuni senza rete gas o nelle zone E-F. Importo per zona climatica, come il bonus gas: 100-250 euro. Platea stimata: 150-250.000 nuclei (Sardegna, montagna, isole minori). | 0,03-0,05 mld | Gettito di SAD10 (120 milioni teorici): la sua salvaguardia ISEE diventa questo buono | Legge di bilancio; DPCM sui bonus sociali; delibera ARERA per lo scambio dati | Compatibile (sostegno al consumatore, neutrale rispetto al combustibile); attua l'art. 119, c. 6 | **Ridisegna la compensazione di SAD10**; coerente con 03-P1 ESSENZIALE |
| 2 | **Bonus elettrico estivo** | Una maggiorazione del bonus elettrico da giugno a settembre nelle province con oltre 400 gradi giorno di raffrescamento, per i nuclei con un over 75, un disabile o un bambino sotto i 3 anni. Importo 40-60 euro. | 0,03-0,06 mld | Componente tariffaria del bonus (in bolletta, ARERA) oppure SAD | Delibera ARERA su indirizzo MASE; DM | Compatibile | Allarga 03-P1 ZERO (bonus esistente); collega area 06 (caldo e salute) |
| 3 | **Case calde e fresche per chi è povero di energia** | Una quota del Fondo sociale per il clima va a lavori gratuiti (cappotto leggero, infissi, pompe di calore, schermature) per le famiglie con ISEE fino a 15.000 euro in case F-G. Priorità alle regioni con povertà energetica oltre il 14% e agli alloggi popolari. Uno sportello pubblico per provincia (ENEA, ACER/IACP) gestisce tutto, sul modello irlandese. Obiettivo: 40-60.000 case l'anno. | 0,6-0,9 mld (2027-2032) | Fondo sociale per il clima, quota italiana (circa 7 mld 2026-2032, da verificare) più il 25% di cofinanziamento nazionale (0,15-0,2 mld l'anno) | Piano sociale per il clima; decreto MASE; Conto termico 3.0 per la parte di incentivo | Richiesto da EED e EPBD; nessun problema di aiuti di Stato per le famiglie | Usa le risorse liberate da **SF28**; coordinare con **04-P10, 04-P11** e 03-P1 |
| 4 | **Luce senza buchi al Sud** | Obiettivo di convergenza: entro il 2030 la durata delle interruzioni in ogni regione sotto 1,2 volte la media italiana, e nei piccoli comuni sotto 60 minuti. Indennizzi automatici raddoppiati per le interruzioni lunghe. Piani di resilienza (cavi interrati, reti magliate) prioritari in Campania, Sicilia, Sardegna e Puglia. | 0,10-0,20 mld in tariffa (investimenti remunerati) | Tariffe di distribuzione (tutti gli utenti) | Atto di indirizzo MASE ad ARERA; regolazione della qualità per il periodo successivo al 2027 | Compatibile (direttiva 2019/944) | 03-P4 (prevenzione e resilienza); 03-P2 (reti al Sud) |
| 5 | **Sole sui tetti di chi ha meno** | (a) Rifinanziare il Reddito energetico come misura stabile, con impianti sui tetti degli alloggi popolari e quote di CER ai loro inquilini. (b) Il GSE fa da aggregatore delle CER nei comuni del Sud che non riescono a costituirle. (c) Una CER pubblica in ogni capoluogo con meno di 1 CER ogni 100.000 abitanti. | 0,10-0,15 mld | FESR 2021-2027 e 2028-2034 (COESIONE), poi SAD | DM MASE; regolamento GSE; programmi regionali FESR | Compatibile (impianti a famiglie; CER secondo le regole UE sull'autoconsumo) | **Si aggancia al pool di 03-P2** (energia a costo per le famiglie con bonus e le CER); 01-P5 |
| 6 | **Una misura ufficiale per territorio** | ISTAT adotta l'indicatore m-LIHC come statistica ufficiale, per regione e ogni anno. Lo incrocia con i consumi del SII, gli APE del SIAPE e i bonus. ARERA pubblica ogni anno per provincia bonus, morosità e sospensioni. ENEA pubblica gli APE per regione e provincia in formato aperto. Serve anche a definire la povertà energetica richiesta dalla EED. | 0,003-0,005 mld | Bilanci correnti di ISTAT, ARERA ed ENEA | DPCM o decreto attuativo della EED; Programma statistico nazionale | Richiesto dalla EED (art. 24) | Serve a 1, 2, 3; coerente con la valutazione UPB di 03-P1 |
| 7 | **Spesa per la casa che segue il bisogno** | Le detrazioni energetiche restanti (dopo SF28) diventano più generose dove l'edificio è in classe F-G e la famiglia ha un reddito basso. Possibilità di cedere il credito solo per ISEE fino a 25.000 euro e solo per le classi F-G. Per gli altri, aliquota ordinaria. | Neutrale o risparmio (0-0,1 mld) | Spese fiscali (riallocazione) | Legge di bilancio (art. 14 DL 63/2013) | Compatibile; da verificare con Eurostat la classificazione dei crediti cedibili nel debito | **SF28**, 04-P10, 04-P11 |

**Ordine di grandezza.** Le azioni 1, 2, 4, 5 e 6 costano 0,3-0,5 miliardi l'anno, in gran parte in tariffa, con fondi UE o con il gettito SAD già previsto. L'azione 3 costa 0,6-0,9 miliardi l'anno: è quasi tutta UE, con un cofinanziamento nazionale di 0,15-0,2 miliardi. Nulla entra nel menu coperture finché il panel non lo valuta. [Stima]

## Scelte politiche aperte [Valutazione]

1. **Aiutare per reddito o per bisogno di energia.** Oggi il bonus va a chi ha un ISEE basso. Per questo si concentra in Campania e Sicilia e raggiunge poco le famiglie fredde e fuori rete del Trentino, del Piemonte e della Sardegna. *Opzioni:* (a) lasciare l'ISEE; (b) aggiungere un criterio di clima e combustibile (azioni 1 e 2); (c) passare a un buono unico neutrale rispetto al combustibile, alla francese, che sostituisce bonus luce e gas. La (c) è più giusta, ma sposta risorse dal Sud al Nord-montagna.
2. **Prezzo unico o prezzi zonali per le famiglie.** Il prezzo medio nazionale protegge il Nord, dove l'energia costa di più, e fa pagare al Sud un prezzo più alto del suo. *Opzioni:* (a) tenere il PUN Index per tutti; (b) prezzi zonali anche alle famiglie, che segnalano dove conviene consumare e produrre ma creano bollette diverse per regione; (c) prezzo unico con una «rendita del sole» restituita ai territori che ospitano gli impianti (sconti o fondi locali).
3. **Metanizzare o saltare il gas.** In Sardegna e nei comuni montani senza rete si può finire la rete del gas (dorsale o depositi GNL, poi reti locali) oppure andare subito su pompe di calore, teleriscaldamento a biomassa e fotovoltaico. *Opzioni:* (a) completare le reti già avviate; (b) nessun nuovo sussidio alla metanizzazione domestica, con le risorse spostate su elettrificazione e azione 1; (c) decidere comune per comune con un'analisi costi-benefici pubblica. Il gas oggi costa meno; la rete dura 40 anni e l'ETS2 la renderà più cara.
4. **Dove ristrutturare con i soldi pubblici.** Il Superbonus ha dato 2.393 euro per abitante al Centro-Nord e 1.912 al Sud. *Opzioni:* (a) riservare al Sud e alle case F-G una quota fissa (per esempio il 40%) dei fondi per l'efficienza; (b) assegnare i fondi per bisogno misurato (povertà energetica, classe energetica, caldo e freddo), senza quote geografiche; (c) lasciare il mercato con detrazioni uguali per tutti.

## Dati mancanti

- **Povertà energetica per regione e per provincia nel tempo.** C'è solo l'anno 2024, e da una nota CGIA che riprende l'OIPE. Il rapporto OIPE 2025 non è stato trovato in rete. EU-SILC (case troppo fredde, arretrati) non è pubblicato per regione.
- **Morosità e sospensioni per regione.** ARERA raccoglie i dati sulla morosità (anche gennaio 2026) ma non li pubblica per territorio. Manca anche il numero di sospensioni per morosità delle famiglie nel 2025.
- **Comuni senza rete gas.** Non c'è un elenco ufficiale aggiornato. L'indicatore di accesso della Banca d'Italia copre solo il mercato libero.
- **APE per regione.** La tabella completa SIAPE non è pubblica: si usano cifre di stampa (SAIE). La copertura è disomogenea (la Campania si è collegata al SIAPE solo nel 2025).
- **Pompe di calore ed ecobonus ordinario per regione.** Non sono stati scaricati: servono il Rapporto annuale ENEA sulle detrazioni 2026 e il Conto termico GSE per regione.
- **Spesa per fonte per regione.** L'ultimo dato in formato aperto è del 2013. L'indagine ISTAT 2021 non è in SDMX. Mancano legna e pellet.
- **Prezzi zonali medi annui 2025.** I PDF GME hanno i caratteri codificati: servono i file dati del GME.
- **Isole minori non interconnesse.** Costi (componente UC4), prezzi e qualità delle reti delle isole minori non sono quantificati.
- **Caldo e condizionatori.** Mancano dati regionali su condizionatori e povertà energetica estiva.

## Fonti principali

- Eurostat: `ilc_mdes01`, `ilc_mdes07`, `nrg_pc_204`, `nrg_pc_202`, `nrg_pc_204_c`, `nrg_chddr2_a`, `demo_r_d2jan`, https://ec.europa.eu/eurostat/databrowser/
- CGIA su OIPE, nota dell'11/4/2026: https://www.qualenergia.it/wp-content/uploads/2026/04/Poverta-energetica-Cgia-mestre.pdf
- OIPE, slide Valbonesi (ACLI, 26/6/2026): https://static.acli.it/wp-content/uploads/2026/06/slide-Paola-Valbonesi-poverta-energetica.pdf
- Banca d'Italia, QEF 1083/2026: https://www.bancaditalia.it/pubblicazioni/qef/2026-1083/QEF_1083_26.pdf
- ARERA, bonus sociali 2025 (413/2026/I/com): https://www.arera.it/fileadmin/allegati/docs/26/413-2026-I-com.pdf
- ARERA, continuità del servizio 2024: https://www.arera.it/dati-e-statistiche/dettaglio/prestazioni-delle-imprese-distributrici-continuita-del-servizio-23 (PDF per ambiti: https://www.arera.it/fileadmin/allegati/dati/ele/Ambiti_territoriali_in_Bassa_Concentrazione_2024.pdf e analoghi)
- GSE, Rapporto statistico FV 2025: https://www.gse.it/documenti_site/Documenti%20GSE/Rapporti%20statistici/Solare%20Fotovoltaico%20-%20Rapporto%20Statistico%202025.pdf (copia: https://www.infobuildenergia.it/wp-content/uploads/2026/11/Solare-Fotovoltaico-Rapporto-Statistico-2025.pdf)
- Legambiente, Energia condivisa (marzo 2026): https://www.legambiente.it/wp-content/uploads/2026/03/CERS_PositionPaper2026_web.pdf
- ENEA, SuperEcobonus al 31/10/2026: https://www.efficienzaenergetica.enea.it/images/Report_31_10_2026.pdf
- ENEA-CTI, RACEE 2025: https://italiainclassea.enea.it/filesystemMedia/1/2025/10/2f16ffcb3d0eecb5a29f7c132b1c2856.pdf
- SIAPE 2025 via Teleborsa: https://www.teleborsa.it/DettaglioNews/183_2026-09-24_TLB/Efficienza-energetica-il-46-degli-edifici-certificati-nel-2025-in-classe-F-o-G.html
- ISTAT, consumi energetici delle famiglie: https://esploradati.istat.it (flusso 18_635_DF_DCCV_CENERG_1)
- GME: https://www.mercatoelettrico.org/Portals/0/Documents/it-IT/202512_Dati_di_sintesi_mensile.pdf; newsletter giugno 2026: https://www.mercatoelettrico.org/Portals/0/Documents/Newsletter/20260615Newsletter.pdf
- MASE, Catalogo SAD/SAF VIII ed.: https://www.camera.it/temiap/2026/07/16/OCD177-9133.pdf
- Fondi PNRR per le CER (stampa): https://www.meteoweb.eu/2026/06/comunita-energetiche-associazioni-in-allarme-il-taglio-dei-fondi-frena-la-spinta-dei-territori/1001943528/
- GSE, Regolamento del Fondo nazionale Reddito energetico: https://gse.it/documenti_site/Documenti%20GSE/Servizi%20per%20te/Reddito%20Energetico/Regole%20e%20procedure/Regolamento%20del%20Fondo%20Nazionale%20Reddito%20Energetico.pdf
- Esempi esteri, da riscontrare: https://www.chequeenergie.gouv.fr; https://www.miteco.gob.es; https://www.umweltfoerderung.at; https://www.seai.ie; https://www.ofgem.gov.uk/environmental-and-social-schemes/energy-company-obligation-eco; https://www.fundoambiental.pt
