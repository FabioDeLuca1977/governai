# Quanto resta di un euro guadagnato in più: aliquote marginali effettive, scalini, drenaggio fiscale e chi il sistema dimentica

*Nota di ricerca del 30 novembre 2026 per l'area 10 (fisco). Bozza scritta da un agente AI, non rivista da una persona. Non rifà il confronto tra fonti di reddito di `analisi/chi_paga/` (calcolatore, popolazione) né le proposte 01-P7 (conto fiscale automatico), 01-P8 (detrazioni del 19%), 01-P9 (una sola detrazione per il lavoro), 01-P18 (registro mensile dei redditi), 01-P23 (statistica delle aliquote effettive) e 02-C4 (Assegno di inclusione con «lavoro che conviene»). Dove le azioni candidate si sovrappongono lo dico.*

Script nuovo: `dati/script/10c_fisco_aliquote.py`. Calcola le aliquote marginali effettive (AME) con le regole 2026 del progetto (`analisi/chi_paga/parametri.yaml` e `programma/busta_paga.yaml`, più i parametri di Assegno unico, ISEE, Assegno di inclusione e bonus madri scritti nello script con la fonte). Scarica i prezzi Eurostat (prc_hicp_aind) e i dati OCSE del modello TaxBEN (Data Explorer, SDMX), poi registra a mano le cifre trascritte dai PDF. Serie in `dati/serie/`:
- calcolate: `10c_ame_famiglie_tipo`, `10c_scalini`, `10c_zone_ame_alte`, `10c_partecipazione`, `10c_drenaggio_regole_2026`, `10c_soglie_reali`;
- scaricate: `10c_ocse_partecipazione_2025`, `10c_ocse_partecipazione_nido`, `10c_ocse_ame_ore_italia`;
- trascritte: `10c_cifre_trascritte`.

Registro: `_registro_10c.csv`. Lo script gira in pochi secondi.

Legenda: **[Fatto]** dato ufficiale, testo normativo o risultato pubblicato; **[Stima]** calcolo GovernAI con ipotesi dichiarate; **[Valutazione]** giudizio.

Fonti lette in testo integrale:
- UPB, *Rapporto sulla politica di bilancio*, cap. 4 (estratto pubblicato a giugno 2024);
- UPB, presentazione Marino del 29/1/2026 (sintesi dell'audizione sul ddl di bilancio 2026);
- UPB, *Focus tematico* 4/2024 sulle detrazioni;
- Banca d'Italia, QEF 748 (2023) e audizione Brandolini del 12/11/2026 sulla manovra 2027-29;
- MEF-DF, *Analisi dei dati IRPEF, a.i. 2024*;
- INPS, Osservatorio ADI-SFL (report del 3/2/2026).

Ho letto solo nella sintesi web: OCPI (Galli e Ferraro, ottobre 2025) e la notizia Teleborsa sul Rapporto UPB del giugno 2025. Non sono riuscito ad aprire *La giungla dell'IRPEF* dell'OCPI: il PDF non si scarica. Non ho trovato il MEF «Rapporto sulle tasse» indicato nel mandato: non so se esista con questo titolo.

---

## In breve

1. **[Stima] Le trappole più dure non sono nell'IRPEF ma nei sussidi.** Pensiamo a un genitore solo con due figli che riceve l'Assegno di inclusione e trova lavoro. Tra 3.000 e 12.500 euro lordi l'anno trattiene **842 euro su 9.500** in più: un'aliquota media del **91%**. A 12.310 euro c'è anche uno scalino che toglie 476 euro.
2. **[Stima] Il lavoro dipendente senza figli ha tre scalini piccoli e una fascia alta.** Tra 35.000 e 43.000 euro di RAL, contando contributi e addizionali, si paga il **61% su ogni euro in più** (il 54% della scheda 01-P9 non conta INPS e addizionali). Con il secondo percettore di una coppia con figli si arriva al **63-72%**, perché si somma il calo dell'Assegno unico.
3. **[Stima] Il coniuge «a carico» è uno scalino da 685 euro.** Se il coniuge senza lavoro supera 2.840,51 euro di reddito, che corrispondono a circa 3.130 euro lordi, la famiglia perde la detrazione: servono **720 euro lordi in più** solo per tornare al punto di partenza. La soglia è ferma dal 1995 e ha perso il **45%** del suo valore reale.
4. **[Fatto] Il secondo percettore, se trova un lavoro a stipendio medio-basso, in Italia è tassato poco nel confronto internazionale.** Per l'OCSE l'aliquota da partecipazione è del **16,8%**, contro il 28,4% della media OCSE e il 44,4% della Germania. Il motivo sono la tassazione individuale e la maggiorazione dell'Assegno unico quando lavorano entrambi i genitori. Il problema delle donne che restano fuori dal lavoro non nasce quindi dalle aliquote, salvo i lavori molto piccoli e la fascia 35-44 mila euro.
5. **[Fatto] Il drenaggio fiscale è il «taglio delle tasse» che nessuno vota.** Tra il 2014 e il 2024 le riforme hanno ridotto l'IRPEF dei dipendenti del 3,0% del reddito, ma il drenaggio fiscale l'ha alzata del 3,6% (UPB). Con le regole 2025, ogni 2 punti di inflazione valgono **3,3 miliardi** di gettito in più. A ottobre 2026 l'inflazione è al **5,6%**.
6. **[Fatto] Gli incapienti sono 8,7 milioni** con imposta zero, 11,3 milioni contando chi riceve il trattamento integrativo. Le detrazioni del 19% non sono rimborsabili: nel 2021 se ne sono perse circa **0,5 miliardi** per incapienza (UPB). Nel 2024 **2,3 milioni di dipendenti hanno dovuto restituire** il trattamento integrativo, per 1,0 miliardi.

---

## 1. Le aliquote marginali effettive di tre famiglie tipo (regole 2026)

**Metodo [Stima].** L'aliquota marginale effettiva (AME) è la quota di 1.000 euro lordi in più (RAL) che la famiglia perde. La perdita somma:
- contributi INPS del lavoratore (9,19%);
- IRPEF con detrazione da lavoro, somma esente e ulteriore detrazione della L. 207/2024, trattamento integrativo e detrazione per il coniuge a carico;
- addizionali, con l'ipotesi del progetto: 2,53% senza soglie di esenzione, dovute solo se l'IRPEF netta è positiva (art. 50 d.lgs. 446/1997);
- Assegno unico, calcolato sull'ISEE senza patrimonio, con la scala 2026 (+0,10 per due figli; L. 199/2025, c. 208; messaggio INPS 799/2026);
- Assegno di inclusione e bonus madri.

Il calcolo è statico e «a regime», cioè suppone che l'ISEE rifletta già il reddito dell'anno. Il contributo del datore di lavoro non è contato.

| RAL | Persona sola | Coppia con 2 figli: il secondo percettore (l'altro ha 28.000) | Genitore solo con 2 figli, da ADI |
|---|---|---|---|
| 0-2.500 | 3% | **−153%** (con il primo lavoro arrivano la maggiorazione AUU e il bonus madri) | −69% (bonus madri, somma esente) |
| 2.500-3.250 | 3% | **72%** (scalino del coniuge a carico) | 48% |
| 3.000-8.250 | 3% | 3% | **94%** (l'ADI cala di 1 euro per euro) |
| 8.500-12.500 | 28% (62% allo scalino di 9.365) | 28% | **118-152%** (fine dell'ADI e inizio dell'IRPEF) |
| 12.500-15.000 | 28% | 28% | 28% |
| 17.500-20.000 | 36% | 36% | 36% |
| 22.500-25.000 | 41% | 41% | 41% |
| 30.000-32.500 | 42-49% | 42-54% | 42-49% |
| **35.000-43.000** | **58-61%** (picco 67% allo scalino di 38.545) | **63-72%** | 58-61% |
| 45.000-55.000 | 49% | n.c. | n.c. |
| oltre 57.000 | 51% | n.c. | n.c. |

Serie: `10c_ame_famiglie_tipo.csv` (passo 250 euro), `10c_zone_ame_alte.csv`.

**Che cosa si vede.**
- **[Stima]** Sotto 8.500 euro di reddito il sistema **sussidia** il lavoro dipendente: la somma esente del 7,1% quasi annulla i contributi. È un'imposta negativa sul lavoro povero che pochi conoscono.
- **[Stima]** La fascia più tassata del lavoro dipendente è **35-43 mila euro di RAL** (32-40 mila di reddito). Lì operano insieme l'aliquota del 33%, il calo della detrazione da lavoro (8,7 punti) e quello dell'ulteriore detrazione (12,5 punti), più addizionali e INPS. Oltre i 55.000 euro si paga meno: **51%**. È la «gobba» che 01-P9 vuole togliere.
- **[Stima] Per una coppia con figli la gobba è più alta**, perché a quel reddito familiare l'ISEE supera 17.468 euro e l'Assegno unico comincia a calare di circa 4 punti. Con chi lavora già a 45.000 euro l'Assegno unico cala dai primi euro, e il secondo percettore paga il 31-47% già tra 15.000 e 30.000 euro.
- **[Fatto] Confronto con la Banca d'Italia.** Prima della riforma del 2022 l'AME media tra 35 e 40 mila euro di imponibile era il **66,5%** e riguardava circa un milione di contribuenti. La riforma l'ha abbassata di 14 punti. L'AME media dei dipendenti è scesa dal 42,5% al 41,4% (QEF 748, 2023). https://www.bancaditalia.it/pubblicazioni/qef/2023-0748/QEF_748_23.pdf
- **[Fatto] Il caso storico.** La decontribuzione del 2023-24 aveva creato AME **oltre il 100%** a 25.000 e 35.000 euro: superata la seconda soglia si perdevano circa 1.100 euro e servivano circa 2.000 euro di aumento per recuperarli (UPB, cap. 4, par. 4.2.1). La L. 207/2024 l'ha trasformata in somma esente e ulteriore detrazione. Lo scalino è sparito, ma la gobba 32-40 mila è rimasta. https://www.upbilancio.it/wp-content/uploads/2024/06/Estrai-cap.-4.pdf

## 2. Gli scalini: dove un euro in più fa perdere soldi

Cercati con una scansione a passi di 5 euro (serie `10c_scalini.csv`). Gli importi valgono per una sola persona o famiglia; la RAL è quella dell'anno.

| Soglia (RAL) | Chi | Perdita netta | Aumento lordo per recuperare | Causa |
|---|---|---|---|---|
| **3.130** | coppia: il coniuge supera 2.840,51 euro di reddito | **685 euro** | 720 euro | detrazione per il coniuge a carico (art. 12 TUIR), soglia ferma dal 1995 |
| **9.365** | tutti i dipendenti | **364 euro** | 520 euro | addizionali dovute su tutto il reddito appena l'IRPEF netta supera zero, e somma esente dal 7,1% al 5,3% |
| **12.310** | genitore solo con ADI | **476 euro** | 660 euro | importo minimo dell'ADI (480 euro l'anno) che sparisce di colpo |
| 16.520 | tutti i dipendenti | 127 euro | 200 euro | trattamento integrativo e somma esente a 15.000 euro di reddito (in parte compensati dal salto della detrazione) |
| 38.545 | tutti i dipendenti | 63 euro | 180-200 euro | fine della maggiorazione di 65 euro della detrazione a 35.000 euro di reddito |
| **44.050** | madre lavoratrice con 2 figli | **718 euro** | 1.420-1.580 euro | bonus madri (60 euro al mese nel 2026, reddito da lavoro fino a 40.000; **da verificare** sul testo della L. 199/2025). Con 100 euro al mese dal 2027 (ddl di bilancio) lo scalino sale a **1.200 euro** |

- **[Fatto]** La Banca d'Italia descrive lo stesso meccanismo intorno a 15.000 euro di reddito: alcune decine di migliaia di dipendenti hanno AME molto alte o **negative**, per l'incrocio tra il salto della detrazione, le addizionali e la clausola di salvaguardia del trattamento integrativo (QEF 748, appendice).
- **[Fatto]** Nel 2024 **2,3 milioni di contribuenti** hanno restituito in tutto o in parte il trattamento integrativo ricevuto in busta paga, per 1,0 miliardi. A 1,8 milioni sono state rimborsate ritenute non dovute, per 1,5 miliardi (MEF-DF, *Analisi dei dati IRPEF a.i. 2024*, par. 1.9). È il segno che soglie nette e redditi discontinui producono conguagli che le famiglie non prevedono. https://www1.finanze.gov.it/finanze/analisi_stat/public/v_4_0_0/contenuti/analisi_dati_2024_irpef.pdf
- **[Valutazione]** Tre degli scalini più grandi (coniuge, addizionali, ADI minimo) **non costano quasi nulla da togliere**: basta un'uscita graduale al posto di un taglio netto. Il quarto, il bonus madri, è appena nato e sta per raddoppiare.
- **Nuovi scalini in arrivo con la manovra 2027 [Fatto].** La Banca d'Italia segnala nell'audizione del 12/11/2026:
  - l'imposta del 5% sugli aumenti contrattuali vale per chi ha avuto nel 2026 un reddito sotto 33.000 euro;
  - l'imposta dell'1% per i giovani sotto i 30 anni vale per chi ha nel 2027 un reddito sotto 28.000 euro.

  Una soglia riferita allo stesso anno «potrebbe incidere sugli incentivi all'offerta di lavoro, soprattutto sul margine intensivo». https://www.bancaditalia.it/pubblicazioni/interventi-vari/int-var-2026/Brandolini_audizione_12.11.2026.pdf

## 3. Il secondo percettore (quasi sempre una donna)

- **[Stima] Coppia con due figli, chi lavora già ha 28.000 euro.** L'aliquota da partecipazione è la quota del primo stipendio lordo che la famiglia perde (serie `10c_partecipazione.csv`):

  | RAL del nuovo lavoro | Aliquota da partecipazione |
  |---|---|
  | 6.000 | −12% |
  | 10.000 | −13% |
  | 15.000 | 1% |
  | 20.000 | 10% |
  | 25.000 | 15% |
  | 30.000 | 19% |

  Ai salari bassi è **negativa**, cioè entrare conviene più del salario: la maggiorazione dell'Assegno unico (circa 35 euro al mese per figlio) e il bonus madri valgono più dei 685 euro del coniuge a carico persi. Se chi lavora già ha 45.000 euro, l'aliquota sale di circa 2 punti a 25-30 mila euro (17-22%) per il calo dell'Assegno unico.
- **[Stima] Il ritardo dell'ISEE attenua la perdita.** L'ISEE usa i redditi di due anni prima, quindi per due anni l'Assegno unico non scende. Nell'esempio a 45.000 euro l'aliquota da partecipazione a 30.000 euro passa dal 21,8% (a regime) al 19,3% nei primi due anni. Il ritardo funziona come un incentivo temporaneo, ma crea un conguaglio differito che le famiglie non vedono arrivare.
- **[Fatto] OCSE (TaxBEN 2025, nuovo lavoro al 67% del salario medio, coniuge al salario medio, due figli).** L'aliquota da partecipazione del secondo percettore è **16,8%** in Italia: 20,2% in Svezia, 22,6% in Spagna, 33,8% in Francia, 44,4% in Germania, 28,4% la media OCSE. Nel 2015 l'Italia era al 29,6%. Se si conta anche il nido (TaxBEN 2023, rette e contributi per il nido), l'Italia è al **21%**, contro il 45% della Germania, il 52% della Francia e il 47% della media OCSE. Il modello OCSE suppone però che il bonus nido copra quasi tutta la retta e che si trovi un posto. Serie `10c_ocse_partecipazione_2025.csv` e `10c_ocse_partecipazione_nido.csv`. https://sdmx.oecd.org/public/rest/data/OECD.ELS.JAI,DSD_TAXBEN_PTR@DF_PTRSA,1.0/..............?startPeriod=2025&endPeriod=2025&format=csvfilewithlabels
- **[Fatto] OCSE, margine intensivo.** Per chi ha un salario pieno pari al 67% del salario medio, passare dal 67% al 100% delle ore costa il **44-46%** del guadagno in più (2025). Passare dal 33% al 67% costa solo il 3%, grazie alla somma esente sui redditi bassi (serie `10c_ocse_ame_ore_italia.csv`).
- **[Fatto] Banca d'Italia (QEF 748).** Le riforme del 2022 hanno ridotto di 2 punti l'aliquota effettiva da partecipazione di disoccupati e inattivi (dal 22,9% al 20,9%). La parte dovuta all'Assegno unico «è completamente attribuibile» alla maggiorazione per genitori entrambi lavoratori.
- **[Valutazione]** Il fisco italiano non penalizza molto il secondo percettore che entra con un lavoro medio. Penalizza invece:
  1. **i lavori molto piccoli**, per lo scalino del coniuge a carico;
  2. **la crescita da part-time a tempo pieno** nella fascia 35-44 mila euro;
  3. **i servizi**: nido e tempo pieno mancano, e questo è il tema di 02-C2 e dell'area 05.

  Il dato OCSE va usato contro la tesi «le donne non lavorano per colpa delle tasse»: è vera solo ai margini.

## 4. Chi passa dal sussidio al lavoro

- **[Stima] Genitore solo con due figli di 4 e 6 anni che riceve l'ADI** (scala ADI 1,30, cioè 8.450 euro l'anno, nessun affitto; il reddito da lavoro conta oltre la franchigia di 3.000 euro lordi annui del DL 48/2023, art. 3):
  - tra 3.000 e 12.300 euro lordi l'ADI cala di circa 91 centesimi per ogni euro lordo. Con i contributi l'AME è del **94%**, e va oltre il 100% dove iniziano IRPEF e addizionali e dove sparisce l'importo minimo;
  - con 12.500 euro lordi il reddito disponibile è di **17.821 euro**, contro 13.341 senza lavorare e 16.979 con 3.000 euro;
  - l'aliquota da partecipazione è del 52% a 10.000 euro e del 58% a 15.000.
- **[Fatto]** L'OCSE trova lo stesso ordine di grandezza: per un genitore solo con due figli che lascia il reddito minimo per un lavoro al 67% del salario medio l'aliquota è il **51,2%** (media OCSE 50,6%; Spagna 72%; Germania 44%; Svezia 39%). Per la coppia con due figli e un solo percettore è il 50,4%. Per la persona sola è solo il **18,5%**, perché dal 2024 non riceve l'ADI: era il 46,7% nel 2023 con il Reddito di cittadinanza.
- **[Fatto]** A dicembre 2025 i nuclei pagati con l'ADI erano **647 mila**, con un importo medio di 697 euro al mese. I beneficiari dell'SFL erano 84.815 (INPS, Osservatorio ADI-SFL, report del 3/2/2026). La scala ADI dà 0,15 per ciascuno dei primi due minori. L'importo minimo è di 480 euro l'anno. https://www.inps.it/content/dam/inps-site/pdf/dati-analisi-bilanci/osservatori-statistici/osservatorio-adi-sfl/Report%20ADI_SFL_2026_01.pdf
- **[Valutazione]** Qui l'AME del 90-100% è un dato di disegno, non un'anomalia: l'ADI integra il reddito fino a una soglia. 02-C4 (art. 3, ritiro del 50% per 12 mesi) è la risposta giusta. Non è però nel programma intermedio, quindi oggi GovernAI lascia questa trappola com'è.

## 5. Drenaggio fiscale

- **[Fatto] UPB 2014-2024 (dipendenti senza carichi di famiglia, microsimulazione).**
  - Le riforme hanno ridotto l'IRPEF del 3,0% del reddito imponibile, ma il drenaggio fiscale l'ha alzata del **3,6%**: il saldo è **−0,6 punti**.
  - Per i pensionati il saldo è di circa −1 punto. Il drenaggio pesa per il 4,0% sugli operai e per il 3,7% sugli impiegati.
  - Per decile di reddito equivalente il saldo è positivo solo nei primi due decili. È −1,07% nel 4°, −0,86% nel 5°, −0,78% nel 10°, −0,72% in media.
  - A 25.000 euro di reddito si perdono 351 euro rispetto al 2014 a parità di potere d'acquisto; a 100.000 euro poco più di 1.000.

  UPB, cap. 4, figg. 4.11-4.14. https://www.upbilancio.it/wp-content/uploads/2024/06/Estrai-cap.-4.pdf
- **[Fatto] UPB 2021-2026.** Rispetto al sistema 2021 indicizzato ai prezzi, i dipendenti tra 10.000 e 32.000 euro pagano oggi un'aliquota media **più bassa di 2-3 punti**: le riforme sono state più generose dell'indicizzazione. Tra 32.000 e 45.000 euro accade il contrario. Pensionati e autonomi pagano di più per quasi tutta la distribuzione fino a 40.000 euro (presentazione Marino, 29/1/2026). https://www.upbilancio.it/wp-content/uploads/2026/01/Presentazione-Marino_29_01_2026.pdf
- **[Fatto] La riforma rende l'IRPEF più sensibile all'inflazione.** Con 2 punti di inflazione il drenaggio vale 3.262 milioni con le regole 2025, contro 2.892 con quelle 2022 (+13%). La sensibilità sale soprattutto sugli operai (UPB, Rapporto sulla politica di bilancio dell'11/6/2025, via Teleborsa). https://www.teleborsa.it/News/2025/06/12/fisco-con-la-nuova-irpef-aumenta-il-fiscal-drag-21.html
- **[Fatto] Stime diverse.** Per il 2019-2023 l'OCPI stima un drenaggio su dipendenti e pensionati di **12,2 miliardi** se si deflaziona con i salari e di **18,5** se si deflaziona con i prezzi. La CGIL e Leonardi-Rizzo arrivano a circa 25 miliardi, ma con un perimetro più ampio. Le cifre non sono confrontabili tra loro. https://osservatoriocpi.unicatt.it/pubblicazioni/2025/fiscal-drag-facciamo-chiarezza-sui-numeri-12-miliardi-o-25.html
- **[Stima] Con le regole 2026 ferme** (persona sola, RAL che cresce come i prezzi; serie `10c_drenaggio_regole_2026.csv`), un anno di inflazione al 2% costa:

  | RAL | Imposta in più | Punti di aliquota media |
  |---|---|---|
  | 15.000 | 63 euro | 0,41 |
  | 25.000 | 109 euro | 0,43 |
  | 35.000 | **217 euro** | 0,61 |
  | 40.000 | 243 euro | 0,60 |
  | 60.000 | 162 euro | 0,26 |
  | 100.000 | 162 euro | 0,16 |

  Con un'inflazione al 5,6% (IPCA di ottobre 2026, audizione Banca d'Italia) le cifre quasi triplicano: **655 euro a 35.000** e 1,1-1,8 punti di aliquota media tra 10.000 e 40.000 euro. Il drenaggio pesa di più proprio dove l'AME è più alta.
- **[Stima] Soglie ferme in euro** (indice IPCA Eurostat, perdita reale al 2025; serie `10c_soglie_reali.csv`):

  | Soglia | Ferma dal | Perdita reale |
  |---|---|---|
  | 28.000 euro tra l'aliquota bassa e quella media | 2007 | **30%** |
  | 50.000 euro per il 43% | 2022 | 8% |
  | 15.000 euro del trattamento integrativo | 2022 | 8% |
  | 690 euro di detrazione per il coniuge | 2007 | 30% |
  | 2.840,51 euro del coniuge a carico | 1995 | **45%** |

  Per contro, gli importi e le soglie dell'Assegno unico **si rivalutano ogni anno** (+1,4% nel 2026, circolare INPS 7/2026). L'Assegno unico è il modello da copiare.

## 6. Incapienti: chi non può usare le detrazioni

- **[Fatto]**
  - **8,7 milioni** di contribuenti hanno imposta netta zero, **11,3 milioni** contando chi ha l'imposta interamente compensata dal trattamento integrativo.
  - Per 4,1 milioni di dipendenti e pensionati l'imposta è azzerata dalle sole detrazioni da lavoro e pensione; per 1,2 milioni da quelle per familiari e oneri.
  - Il trattamento integrativo va a 4,8 milioni di persone, per 4,1 miliardi. Per 2,6 milioni supera l'imposta: la parte che è un vero trasferimento vale 1,3 miliardi.

  MEF-DF, a.i. 2024, par. 1.8, 1.9 e 3.2.
- **[Fatto] Quanto si perde.** Nel 2021 le detrazioni per oneri «teoriche» valevano 6.313 milioni e quelle fruite 5.819: **circa 0,49 miliardi persi per incapienza**, l'8%. Le spese sanitarie detraibili dichiarate erano 21,3 miliardi, di cui 20,5 utilizzabili: 0,8 miliardi di spesa non detraibile per incapienza. L'UPB osserva che l'aumento dei minimi imponibili allarga il numero degli incapienti «non raggiunti dalle agevolazioni». Suggerisce di trasformare alcune agevolazioni in trasferimenti monetari, superando il reddito individuale (UPB, *Focus* 4/2024). https://www.upbilancio.it/wp-content/uploads/2024/04/Sintesi-Focus-4_2024_Detrazioni.pdf
- **[Fatto] Il precedente.** Fino al 2021 l'incapienza escludeva dalle detrazioni per figli le famiglie più povere. Con l'Assegno unico una famiglia monoreddito con 10.000 euro guadagna 741 euro l'anno per figlio, perché il sostegno arriva anche agli incapienti (UPB, cap. 4, fig. 4.20). Trasformare una detrazione in un assegno è la strada provata.
- **Stime più vecchie [Fatto, datato].** La Fondazione nazionale dei commercialisti stimava circa 7,5 miliardi di detrazioni perse per incapienza su dati 2016. Il perimetro però è diverso (comprende le detrazioni per familiari, oggi in gran parte nell'Assegno unico), quindi **non è un dato attuale**.

## 7. Regimi sostitutivi (solo un rimando)

Il confronto tra la stessa cifra guadagnata da dipendente, in forfettario, in cedolare, in SRL o in holding è già in `analisi/chi_paga/calcolatore.md` e `popolazione.md`. Due cose nuove:
- **[Fatto]** La manovra 2027 porta il forfettario a 100.000 euro di ricavi (0,3 miliardi l'anno). Per la Banca d'Italia, con un'inflazione relativamente alta il drenaggio fiscale colpisce chi paga l'IRPEF progressiva ma non i forfettari, quindi **la differenza di trattamento si allarga**.
- **[Fatto]** L'imposta del 5% sugli aumenti contrattuali secondo l'UPB è «solo un differimento temporale». Riproposta, «comprometterebbe il principio di trasparenza» e l'equità orizzontale (presentazione Marino 2026). Ogni regime sostitutivo con una soglia di reddito aggiunge uno scalino.

## 8. Che cosa i dati non dicono

- **Non è una microsimulazione.** Le AME sono calcolate su famiglie tipo. Non so quante persone stanno vicino a ciascuno scalino. Per saperlo servono i microdati MEF-DF o i modelli UPB, BIMic della Banca d'Italia ed EUROMOD. Lo chiede già il cronoprogramma di 01-P9.
- **Addizionali stilizzate.** Uso il 2,53% senza esenzioni. Molti Comuni e alcune Regioni hanno fasce di esenzione e aliquote per scaglioni, quindi esistono altri scalini locali. Il valore dello scalino a 9.365 euro cambia da città a città.
- **ISEE semplificato.** Patrimonio supposto nullo. La maggiorazione di 0,2 per entrambi i genitori al lavoro scatta, per ipotesi, sopra 5.000 euro di RAL (la norma chiede sei mesi di lavoro). La maggiorazione AUU per il secondo percettore nel 2026 (34,94 euro) è **ricostruita** rivalutando i 30 euro del 2022: l'importo vero è nell'allegato della circolare INPS 7/2026, che non ho letto.
- **ADI semplificato.** Il reddito familiare ADI è approssimato con il reddito imponibile. Non ho verificato se l'Assegno unico viene sottratto. Ho usato la franchigia di 3.000 euro, ma il comma esatto del DL 48/2023 è **da verificare**. La dinamica mensile (comunicazione del nuovo lavoro, mesi di sospensione) non è modellata.
- **Bonus madri.** Importo 2026 di 60 euro al mese e soglia sul reddito da lavoro: **da verificare** sul testo della L. 199/2025. Ho supposto che chi entra al lavoro sia la madre.
- **OCSE.** TaxBEN usa la famiglia tipo e le regole dichiarate, suppone il pieno ricorso alle prestazioni (take-up) e, per l'Italia, prende i dati di Taxing Wages con un anno di ritardo. Le cifre sul nido suppongono un posto disponibile.
- **Drenaggio per decile.** Ho trovato solo la serie UPB 2014-2024 per decile. Per il 2021-2025 per decile c'è solo la figura per livelli di reddito (UPB 2026), senza numeri per decile. Non ho trovato stime della Banca d'Italia o dell'OCSE specifiche per l'Italia sul periodo 2021-2025.
- **Incapienza.** L'ultima stima ufficiale delle detrazioni perse è del 2021 (UPB) e riguarda solo gli oneri. Mancano le detrazioni edilizie perse dagli incapienti, che probabilmente valgono di più. Manca anche il numero di contribuenti con il coniuge a carico e il costo di quella detrazione: le tavole MEF-DF lo hanno, ma non le ho scaricate.
- **Comportamenti.** Le AME dicono quanto conviene lavorare, non quanto le persone reagiscono. Per le madri italiane le stime di elasticità sono più alte sul margine «entrare o no» che sulle ore (letteratura citata in QEF 748). Non le ho verificate per questa nota.

## 9. Azioni candidate (ordini di grandezza)

Costi lordi annui a regime, **[Stima]** GovernAI da verificare con la microsimulazione MEF-DF o UPB.

**A. «Nessun euro che fa perdere soldi»: via gli scalini sotto i 20.000 euro e quello del coniuge** (estensione di 01-P9 alla parte bassa)
- Addizionali regionali e comunali: non possono superare l'IRPEF netta erariale dell'anno, oppure entrano gradualmente. Lo scalino di 364 euro sparisce. **0,05-0,15 miliardi**, da compensare a Regioni e Comuni.
- Somma esente: una formula continua al posto delle tre aliquote 7,1-5,3-4,8%, a parità di spesa media. Circa **0**.
- ADI: tolto l'importo minimo di 480 euro, oppure diventa graduale. Circa **0**.
- Coniuge a carico: la detrazione cala gradualmente tra 2.840 e 8.000 euro di reddito del coniuge invece di sparire. **0,05-0,15 miliardi**: la platea non è verificata.
- Sovrapposizioni: 01-P9 ZERO unifica gli strumenti «a parità di importi e di scalini», quindi oggi lascia gli scalini. Questa azione ne è il complemento a costo basso. Si potrebbe scrivere come variante «ZERO+» di 01-P9.
- **Scelta politica da chiedere**: per il coniuge a carico, tenere la detrazione con un'uscita graduale (sostegno alle famiglie monoreddito) oppure spostarla nel tempo verso la maggiorazione AUU per il secondo percettore (incentivo al lavoro delle donne)?

**B. «Lavoro che conviene» anche nell'intermedio**: anticipare l'art. 3 di 02-C4 come misura a sé
- Chi riceve l'ADI e trova lavoro perde 50 centesimi per euro (non 91) per 12-18 mesi, con aggiornamento automatico dalle comunicazioni obbligatorie. L'AME del genitore solo scende da circa 94% a circa 50-60%.
- Costo: **0,05-0,15 miliardi**. Ipotesi: 50-100 mila nuclei l'anno che avviano un lavoro, per 1.000-1.500 euro medi in più.
- Sovrapposizioni: è l'art. 3 di 02-C4, senza l'estensione universale. Si appoggia su 01-P18 PILOTA (UniEmens mensile per l'ADI).

**C. Detrazioni che arrivano anche a chi non paga IRPEF**, a partire dalle spese sanitarie
- Per chi è incapiente la detrazione del 19% sulle spese sanitarie diventa un credito pagato con il conto fiscale di 01-P7 («solo a credito»). Stesso metodo per nido e affitto dei giovani se restano detrazioni.
- Costo: **0,15 miliardi** per le sole spese sanitarie (19% di 0,8 miliardi), fino a **0,5 miliardi** per tutti gli oneri (perdita 2021, UPB).
- Sovrapposizioni: 01-P7 paga oggi solo ciò che spetta a chi è capiente; questa azione aggiunge la rimborsabilità. 01-P8 riduce le voci, quindi il costo cala se 01-P8 è attiva. Il modello è quello del trattamento integrativo e dell'Assegno unico.

**D. Drenaggio fiscale sotto controllo**
- Ogni anno il DPB pubblica, con il metodo UPB, quanto vale il drenaggio per decile (costo **≈0**; sovrapposizione con 01-P23 e 01-P1).
- Indicizzazione automatica delle soglie della parte bassa quando l'inflazione cumulata supera il 2%: no tax area, detrazione da lavoro, somma esente, trattamento integrativo, coniuge a carico. Costo: circa **1 miliardo per ogni 2 punti di inflazione**, contro i 3,3 dell'indicizzazione piena (UPB). Stima grezza: un terzo del drenaggio si forma sotto i 28.000 euro, da verificare.
- Sovrapposizioni: 09-C11, perché il dividendo dell'automazione va alla detrazione da lavoro e può finanziare la prima indicizzazione. 01-P9, perché la soglia di uscita va indicizzata.
- **Scelta politica da chiedere**: indicizzazione automatica (meno margine per le leggi di bilancio, più certezza per chi lavora) oppure solo trasparenza e restituzione decisa ogni anno?

**E. Un solo «regolo» per le soglie delle prestazioni**
- Ogni nuova prestazione con soglia (bonus madri, bonus nido, regimi agevolati sui giovani o sugli aumenti) deve avere un'uscita graduale. Va dichiarata nella relazione tecnica l'AME massima che produce: se supera il 70%, serve una motivazione.
- Costo **≈0**.
- Sovrapposizioni: 01-P1 (bilancio generazionale) e 01-P23 (statistica delle aliquote effettive). È un vincolo di metodo, non una spesa.

**Nota per 01-P9.** La base dell'indicatore («circa 54%») esclude contributi e addizionali: compresi questi, la stessa fascia è al **61%** (63-72% per una coppia con figli). Conviene correggere la tabella KPI o dichiarare la definizione.

## 10. Fonti principali

- UPB, *Rapporto sulla politica di bilancio*, cap. 4 «L'evoluzione della tassazione su famiglie e imprese nell'ultimo decennio» (estratto giugno 2024): https://www.upbilancio.it/wp-content/uploads/2024/06/Estrai-cap.-4.pdf
- UPB, M.R. Marino, *Le misure riguardanti l'IRPEF e gli incentivi alle imprese*, 29/1/2026: https://www.upbilancio.it/wp-content/uploads/2026/01/Presentazione-Marino_29_01_2026.pdf
- UPB, *Focus tematico* n. 4/2024, «Detrazioni e agevolazioni fiscali», 11/4/2024: https://www.upbilancio.it/wp-content/uploads/2024/04/Sintesi-Focus-4_2024_Detrazioni.pdf (testo integrale letto da copia della Regione Emilia-Romagna)
- Banca d'Italia, Dicarlo, Recchia e Tomasi, *Le modifiche al sistema fiscale e di welfare italiano attuate nel 2022*, QEF 748, marzo 2023: https://www.bancaditalia.it/pubblicazioni/qef/2023-0748/QEF_748_23.pdf
- Banca d'Italia, audizione di A. Brandolini sulla manovra 2027-29, 12/11/2026: https://www.bancaditalia.it/pubblicazioni/interventi-vari/int-var-2026/Brandolini_audizione_12.11.2026.pdf
- MEF-DF, *Analisi dei dati IRPEF, a.i. 2024*: https://www1.finanze.gov.it/finanze/analisi_stat/public/v_4_0_0/contenuti/analisi_dati_2024_irpef.pdf
- INPS, *Osservatorio ADI e SFL*, report del 3/2/2026: https://www.inps.it/content/dam/inps-site/pdf/dati-analisi-bilanci/osservatori-statistici/osservatorio-adi-sfl/Report%20ADI_SFL_2026_01.pdf
- INPS, circolare 7 del 30/1/2026 (Assegno unico 2026), importi letti da https://www.informazionefiscale.it/assegno-unico-inps-tabella-isee-2026-importo-calcolo-aumento ; messaggio INPS 799 del 6/3/2026 e Ministero del lavoro sul nuovo ISEE: https://lavoro.gov.it/adi/comunicazione/news/nuovo-isee-specifiche-prestazioni-familiari-e-linclusione
- OCSE, modello TaxBEN, OECD Data Explorer, dataflow `OECD.ELS.JAI:DSD_TAXBEN_PTR@DF_PTRSA`, `DF_PTRCCSA` e `DSD_TAXBEN_METR@DF_METR` (URL SDMX nel registro `_registro_10c.csv`)
- Eurostat, prc_hicp_aind (IPCA Italia)
- OCPI, Galli e Ferraro, *Fiscal drag, facciamo chiarezza sui numeri: 12 miliardi o 25?*, 31/10/2025: https://osservatoriocpi.unicatt.it/pubblicazioni/2025/fiscal-drag-facciamo-chiarezza-sui-numeri-12-miliardi-o-25.html
- Teleborsa, 12/6/2025, sul Rapporto UPB del giugno 2025: https://www.teleborsa.it/News/2025/06/12/fisco-con-la-nuova-irpef-aumenta-il-fiscal-drag-21.html
