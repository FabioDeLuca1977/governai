# Schede pronte — Area 04: Infrastrutture, Trasporti, Casa, Regioni, Sud, Coesione, PNRR

*Agente ministeriale 04, 7 novembre 2026. Varianti e coperture in `programma/varianti/04_infrastrutture.csv`. Importi in mld €/anno; "stima GovernAI" quando non esiste una quantificazione ufficiale (nessuna delle sei proposte ne ha una: vedi `dati/verifiche/04_infrastrutture.md`). Il cronoprogramma decorre dall'insediamento del Governo (T0).*

## Regole seguite per le coperture

- Solo fondi con capienza: **SAD, SPESE_FISCALI, RIALLOCAZIONE** (risorse generali, attivate dal menu coperture), **COESIONE_2127** (solo investimenti una tantum 2027-29, mai personale), **ETS2_FSC** (solo nelle varianti PIENA di 04-P2 e 04-P3, per misure ammissibili al Fondo sociale per il clima; tutte le ESSENZIALI ne fanno a meno, perché nello scenario prudente la sua capienza è 0).
- Nessuna riga su DEFICIT, RISPARMI_ATTESI, IVA_EVASIONE, ETS o ALTRO. Le righe ALTRO e RISPARMI_ATTESI del registro (04-P1, 04-P4, 04-P5, 04-P6) sono sostituite.
- Prelievo su COESIONE_2127 se si scelgono tutte le ESSENZIALI: 0,95 mld/anno, cioè circa metà della capienza prudente di tutto il programma (2,0). Con tutte le PIENE: 1,40. **Il coordinatore deve verificare il conflitto con le altre aree.**
- Sovrapposizioni dichiarate: asili nido (02-C2) e case di comunità (06-C3) sono esclusi da 04-P1; il supporto tecnico ai piccoli Comuni è in 09-C3; il gettito SAD usato da 04-P3 è in conflitto con il dividendo climatico 03-P1.

## Quadro delle varianti

| Proposta | PIENA (costo 2029 / intensità) | ESSENZIALE | PILOTA / ZERO |
|---|---|---|---|
| 04-P1 Continuità post-PNRR | 0,73 / 1 (picco 1,21 nel 2027, zero dal 2031) | 0,28 / 0,6 | PILOTA 0,09 / 0,25 |
| 04-P2 Casa a canone giusto | 0,95 / 1 | 0,48 / 0,6 | PILOTA 0,14 / 0,15 |
| 04-P3 Prima il treno di chi viaggia ogni giorno | 2,32 / 1 | 1,17 / 0,6 | PILOTA 0,62 / 0,3 |
| 04-P4 Prova dei numeri | 0,025 / 1 | 0,012 / 0,7 | ZERO 0 / 0,35 |
| 04-P5 LEP prima | 1,0 / 1 | 0,5 / 0,7 | ZERO 0 / 0,45 |
| 04-P6 Restare è possibile | 0,80 / 1 | 0,42 / 0,6 | PILOTA 0,10 / 0,15 |
| **Totale** | **5,83** | **2,86** | **0,95** |

**Raccomandazione dell'agente**: le ESSENZIALI di P2, P3 e P6, la PIENA di P4, la ZERO di P5 e la PILOTA di P1 (2,2 mld a regime, di cui 0,85 una tantum dalla coesione). P5 PIENA ed ESSENZIALE solo se il menu coperture lascia margine dopo il nucleo robusto.

---

## 04-P1 — Patto di continuità post-PNRR

**Problema in un dato.** Le amministrazioni stimano **24,2 mld € di spesa PNRR da sostenere oltre il 2026, su 66 misure** (Corte dei conti, Relazione PNRR, Doc. XIII-bis n. 7, maggio 2026; serie `04_pnrr_corte_conti_mag2026`). Molte opere apriranno dopo la fine del Piano, senza fondi per la gestione.

**Soluzione.** Un fondo temporaneo e decrescente (80-60-40-20-0%) copre una parte dei costi di gestione delle opere PNRR degli enti locali, a condizione che siano utilizzate secondo dati amministrativi. Le opere a basso utilizzo si riconvertono con fondi di coesione. Un censimento obbligatorio impedisce nuove opere senza piano di gestione.

| Variante | Contenuto | 2027 | 2028 | 2029 | Intensità | Fondi a regime |
|---|---|---|---|---|---|---|
| PIENA | Tutti gli enti locali, 80-60-40-20-0% | 1,21 | 0,97 | 0,73 | 1 | RIALLOCAZIONE 0,24; SPESE_FISCALI 0,24; COESIONE 0,25 |
| ESSENZIALE | Comuni sotto 15.000 ab., Mezzogiorno, aree interne, 60-40-20-0% | 0,54 | 0,41 | 0,28 | 0,6 | RIALLOCAZIONE 0,13; COESIONE 0,15 |
| PILOTA | Censimento + regola del piano di gestione + fondo per Comuni sotto 5.000 ab. | 0,15 | 0,12 | 0,09 | 0,25 | RIALLOCAZIONE 0,04; COESIONE 0,05 |

**Articolato normativo essenziale** (legge di bilancio)

> **Art. 1 (Finalità).** Al fine di assicurare l'effettivo esercizio dei servizi connessi agli investimenti finanziati dal Piano nazionale di ripresa e resilienza e di evitare il sottoutilizzo delle opere realizzate, è istituito presso il Ministero dell'economia e delle finanze il Fondo di continuità dei servizi post-PNRR, di durata quinquennale.
>
> **Art. 2 (Censimento).** Entro sei mesi dall'entrata in vigore della presente legge, il Dipartimento per le politiche di coesione e per il Sud, sulla base del sistema ReGiS, pubblica il censimento delle opere realizzate dagli enti locali con il PNRR che comportano costi di gestione ricorrenti, con indicazione del costo annuo stimato e dell'utilizzo previsto. Sono esclusi gli asili nido e le case della comunità, finanziati con le risorse dedicate.
>
> **Art. 3 (Contributo decrescente e condizionato).** Il Fondo concorre ai costi di gestione delle opere censite nella misura dell'80, 60, 40 e 20 per cento rispettivamente nel primo, secondo, terzo e quarto anno, e cessa dal quinto. L'erogazione è subordinata al raggiungimento di soglie di utilizzo rilevate da fonti amministrative e definite con decreto del Ministro dell'economia e delle finanze, d'intesa con la Conferenza Stato-città ed autonomie locali.
>
> **Art. 4 (Riconversione).** Le opere con utilizzo inferiore alla soglia per due anni consecutivi sono oggetto di un piano di riconversione o di gestione associata, finanziabile con le risorse dei programmi della politica di coesione 2021-2027 nel rispetto dei regolamenti europei.
>
> **Art. 5 (Nuovi investimenti).** Dal 1° gennaio del secondo anno successivo all'entrata in vigore, nessun investimento pubblico locale superiore a 1 milione di euro è finanziato con risorse statali senza un piano di gestione che indichi costi e copertura per i primi dieci anni.
>
> **Art. 6 (Copertura finanziaria).** Agli oneri, pari a 0,96 miliardi nel 2027, 0,72 nel 2028, 0,48 nel 2029 e 0,24 nel 2030, si provvede mediante corrispondente riduzione delle spese fiscali di cui all'allegato X e delle dotazioni dei capitoli di cui all'allegato Y. La decrescenza degli oneri non può essere modificata se non con la legge di bilancio e con contestuale copertura.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| 100 giorni | Norma in legge di bilancio; avvio del censimento su ReGiS; criteri di utilizzo | MEF-RGS, Dipartimento coesione, ANCI-UPI |
| 12 mesi | Censimento pubblicato; prima erogazione all'80% in base agli indicatori; elenco delle opere da riconvertire; riprogrammazione FESR per la riconversione | Dipartimento coesione, Regioni (autorità di gestione), Comuni |
| Fine legislatura | Fondo azzerato; opere attive a carico ordinario; relazione finale della Corte dei conti e dell'UPB | Corte dei conti, UPB |

**Indicatori**

| KPI | Base | Obiettivo a 3 anni | a 5 anni |
|---|---|---|---|
| Opere PNRR locali censite con servizio in esercizio | da censimento (mese 6); oggi non misurato | ≥ 85% | ≥ 90% |
| Spesa PNRR prevista oltre il 2026 effettivamente sostenuta | 0 su 24,2 mld (Corte dei conti, 2026) | ≥ 70% | 100% |
| Quota dei costi di gestione a carico ordinario degli enti | 20% nel primo anno (da norma) | 80% | 100% |

**Rischi e mitigazioni.** *Pressione per rendere il fondo permanente* → decrescenza scritta in legge, modificabile solo con nuova copertura. *Indicatori aggirabili* → solo dati amministrativi (ReGiS, flussi SSN, anagrafe scolastica). *Doppio finanziamento con 02-C2 e 06-C3* → esclusione esplicita all'art. 2. *Picco nel 2027 quando le coperture sono ancora in fase di avvio* → se il menu non basta, si sceglie la ESSENZIALE.

---

## 04-P2 — Casa a canone giusto

**Problema in un dato.** Nel 2025 il **22,3% di chi è in affitto a prezzo di mercato** spende oltre il 40% del reddito per la casa, contro il 18,5% della media UE e il 19,4% del 2024 (Eurostat `ilc_lvho07c`; serie `04_sovraccarico_costo_abitativo_per_titolo`). Nel 2010-2024 gli affitti sono cresciuti del 13,9% mentre i prezzi delle case scendevano del 5,4% (serie `04_affitti_hicp_indice`, `04_prezzi_abitazioni_indice`). Circa 60.000 alloggi ERP sono vuoti per mancata manutenzione (Federcasa, memoria Camera, 19.5.2026).

**Soluzione.** Contratti quadro regionali per recuperare "a pacchetti" gli alloggi ERP vuoti, con fondi di coesione e Piano Casa. Agenzie sociali per l'affitto (ASA) che garantiscono canone e manutenzione alla proprietà e sublocano a canone concordato a famiglie in graduatoria o nella fascia grigia. La copertura viene dalle detrazioni edilizie non selettive.

| Variante | Contenuto | 2027 | 2028 | 2029 | Intensità | Fondi a regime |
|---|---|---|---|---|---|---|
| PIENA | 60.000 alloggi ERP recuperati entro il 2030; 100.000 contratti ASA | 0,45 | 0,75 | 0,95 | 1 | COESIONE 0,40; SPESE_FISCALI 0,45; ETS2_FSC 0,10 |
| ESSENZIALE | 30.000 alloggi recuperati; 50.000 contratti ASA nelle città ad alta tensione abitativa | 0,25 | 0,38 | 0,48 | 0,6 | COESIONE 0,30; SPESE_FISCALI 0,18 |
| PILOTA | ASA in 10 città (10.000 contratti); ERP in 5 Regioni | 0,08 | 0,12 | 0,14 | 0,15 | COESIONE 0,10; SPESE_FISCALI 0,04 |

**Articolato normativo essenziale** (legge di bilancio e decreto MIT attuativo del Piano Casa)

> **Art. 1 (Finalità).** Al fine di aumentare l'offerta di abitazioni a canone sostenibile e di ridurre l'incidenza del costo dell'abitazione sul reddito delle famiglie in locazione, la presente legge disciplina il recupero accelerato degli alloggi di edilizia residenziale pubblica non assegnabili e istituisce le Agenzie sociali per l'affitto.
>
> **Art. 2 (Recupero ERP a pacchetti).** Le Regioni, d'intesa con gli enti gestori, stipulano entro dodici mesi contratti quadro pluriennali di manutenzione straordinaria per lotti di alloggi non assegnabili, con obbligo di riassegnazione entro dodici mesi dalla fine dei lavori. Le risorse di cui all'articolo 2 del decreto-legge n. 66 del 2026 e quelle dei programmi della politica di coesione 2021-2027 sono assegnate in proporzione agli alloggi effettivamente riassegnati.
>
> **Art. 3 (Agenzie sociali per l'affitto).** Gli enti gestori ERP e i Comuni capoluogo possono costituire Agenzie sociali per l'affitto, che prendono in locazione alloggi privati a canone concordato ai sensi dell'articolo 2, comma 3, della legge n. 431 del 1998 e li sublocano a nuclei con ISEE entro le soglie definite con decreto. L'Agenzia garantisce al proprietario il pagamento del canone e la riconsegna dell'alloggio nello stato originario.
>
> **Art. 4 (Fondo di garanzia e incentivi).** È istituito presso il Ministero delle infrastrutture e dei trasporti il Fondo di garanzia per l'affitto sociale, che copre morosità, piccola manutenzione e un'integrazione del canone per i nuclei a basso ISEE. Per i contratti stipulati con le Agenzie per almeno otto anni, l'aliquota della cedolare secca è ridotta al 5 per cento.
>
> **Art. 5 (Monitoraggio).** Il Ministero delle infrastrutture e dei trasporti, d'intesa con l'ISTAT, istituisce la rilevazione nazionale annuale delle graduatorie ERP, degli alloggi sfitti e dei contratti delle Agenzie, i cui dati sono pubblicati in formato aperto.
>
> **Art. 6 (Copertura finanziaria).** Agli oneri di cui all'articolo 4, pari a 0,10 miliardi nel 2027, 0,25 nel 2028 e 0,45 dal 2029, si provvede mediante la riduzione delle detrazioni per interventi edilizi su unità immobiliari diverse dall'abitazione principale, non locate a canone concordato, di cui all'allegato X. Agli oneri di cui all'articolo 2 si provvede nei limiti delle risorse dei programmi della politica di coesione 2021-2027 riprogrammate nell'obiettivo di policy 4.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| 100 giorni | Norma in legge di bilancio; decreto MIT su ASA e Fondo di garanzia; richiesta alla Commissione di riprogrammare il FESR (OP4) | MIT, MEF, Dipartimento coesione |
| 12 mesi | Prime 20 ASA operative; contratti quadro in tutte le Regioni; primi 10.000 alloggi in cantiere; prima rilevazione ufficiale delle graduatorie | Regioni, enti gestori (ex IACP), Comuni capoluogo, ISTAT |
| Fine legislatura | 60.000 alloggi ERP riassegnati; 100.000 contratti ASA; valutazione indipendente dell'effetto sui canoni | MIT, UPB, università (valutazione) |

**Indicatori**

| KPI | Base | Obiettivo a 3 anni | a 5 anni |
|---|---|---|---|
| Inquilini a prezzo di mercato con costo abitativo oltre il 40% del reddito | 22,3% (2025, Eurostat `ilc_lvho07c`) | ≤ 19,5% | ≤ 17,5% (sotto la media UE) |
| Alloggi ERP non assegnabili recuperati e riassegnati | 0 su circa 60.000 (Federcasa, 2026) | 35.000 | 60.000 |
| Contratti ASA attivi | 0 (2026) | 60.000 | 100.000 |

**Rischi e mitigazioni.** *Proprietari poco fiduciosi* → garanzia pubblica e pagamenti puntuali, con tempi pubblicati. *Integrazione del canone assorbita dagli aumenti* → solo canone concordato, con tetto per zona OMI. *Imprese edili che perdono le detrazioni* → il riorientamento premia la manutenzione di alloggi messi in affitto sociale. *Sgomberi del DL 66/2026* → protocollo "da casa a casa" per le famiglie fragili, con le ASA come prima offerta. *Lentezza dei cantieri ERP* → assegnazione delle risorse in base agli alloggi riassegnati, non ai lavori avviati.

---

## 04-P3 — Prima il treno di chi viaggia ogni giorno

**Problema in un dato.** L'Italia ha **709 auto ogni 1.000 abitanti (2025), prima nell'UE, contro 584 della media UE27**, e il dato cresce ancora (Eurostat `road_eqs_carhab`; serie `04_auto_per_1000_abitanti`). Le emissioni del trasporto stradale sono **105,0 Mt CO2eq nel 2024, +11,7% sul 1990**, mentre il totale nazionale è sceso del 30% (Eurostat `env_air_gge`; serie `04_emissioni_gas_serra_trasporti`).

**Soluzione.** Prima l'offerta, poi la tariffa. Il Fondo TPL (5,30 mld nel 2026) viene indicizzato all'inflazione e ripartito su posti-km e puntualità, e non più sulla spesa storica. Si finanziano servizi aggiuntivi e treni nuovi con priorità al Sud. Poi si introducono un abbonamento unico regionale ferro-gomma e una tariffa sociale per under 26 e famiglie a basso ISEE.

| Variante | Contenuto | 2027 | 2028 | 2029 | Intensità | Fondi a regime |
|---|---|---|---|---|---|---|
| PIENA | Indicizzazione + 0,5 mld di servizi + abbonamento unico a 39 €/mese con tariffa sociale + rotabile | 1,11 | 1,71 | 2,32 | 1 | SAD 1,42; ETS2_FSC 0,30; COESIONE 0,40; RIALLOCAZIONE 0,20 |
| ESSENZIALE | Indicizzazione + 0,2 mld di servizi al Sud + tariffa sociale (under 26, ISEE sotto 20.000 €) + rotabile in 4 regioni | 0,56 | 0,88 | 1,17 | 0,6 | SAD 0,87; COESIONE 0,30 |
| PILOTA | Indicizzazione + abbonamento unico sperimentale in 3 Regioni + rotabile mirato | 0,36 | 0,51 | 0,62 | 0,3 | SAD 0,42; COESIONE 0,20 |

**Articolato normativo essenziale** (legge di bilancio)

> **Art. 1 (Finalità).** Al fine di aumentare l'offerta di trasporto pubblico locale e regionale, ridurre le emissioni del trasporto stradale e garantire il diritto alla mobilità in tutto il territorio nazionale, la presente legge dispone l'adeguamento del Fondo nazionale per il concorso finanziario dello Stato agli oneri del trasporto pubblico locale e istituisce la tariffa sociale nazionale.
>
> **Art. 2 (Indicizzazione e riparto).** Dal 2027 la dotazione del Fondo è rivalutata annualmente in base all'indice armonizzato dei prezzi al consumo. A decorrere dallo stesso anno, una quota crescente fino al 50 per cento è ripartita tra le Regioni in base ai posti-chilometro offerti, alla puntualità e al riempimento rilevati dall'Osservatorio nazionale TPL, e non in base alla spesa storica.
>
> **Art. 3 (Servizi aggiuntivi e materiale rotabile).** È istituita una sezione del Fondo destinata ai servizi aggiuntivi nelle Regioni con offerta per abitante inferiore alla media nazionale. Il Ministero delle infrastrutture e dei trasporti adotta un programma triennale di acquisto centralizzato di treni regionali e autobus a zero emissioni, prioritariamente per Sicilia, Calabria, Campania, Sardegna e aree interne, finanziato anche con le risorse dei programmi della politica di coesione.
>
> **Art. 4 (Abbonamento unico e tariffa sociale).** Entro tre anni ogni Regione istituisce un abbonamento unico integrato valido su tutti i servizi di trasporto regionale e locale, al prezzo massimo stabilito con decreto. È istituita la tariffa sociale nazionale per le persone residenti di età inferiore a 26 anni e per i nuclei con ISEE inferiore a una soglia stabilita con decreto. Lo Stato compensa le minori entrate tariffarie solo nelle Regioni che hanno raggiunto gli obiettivi di offerta di cui all'articolo 3.
>
> **Art. 5 (Copertura finanziaria).** Agli oneri, pari a 1,11 miliardi nel 2027, 1,71 nel 2028 e 2,32 dal 2029, si provvede: a) mediante la progressiva riduzione dei sussidi ambientalmente dannosi di cui al Catalogo del Ministero dell'ambiente e della sicurezza energetica indicati nell'allegato X; b) nei limiti delle risorse del Fondo sociale per il clima destinate alle famiglie in condizione di povertà dei trasporti; c) nei limiti delle risorse dei programmi della politica di coesione 2021-2027, per il materiale rotabile; d) mediante riduzione delle autorizzazioni di spesa per opere stradali di cui all'allegato Y.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| 100 giorni | Indicizzazione e nuovo riparto in legge di bilancio; avvio della gara centralizzata per i treni regionali; decreto sulla soglia ISEE della tariffa sociale | MIT, MEF, Consip/RFI, Conferenza delle Regioni |
| 12 mesi | Prime gare aggiudicate; servizi aggiuntivi nei contratti di servizio del Sud; tariffa sociale attiva; abbonamento unico in almeno 5 Regioni | MIT, Regioni, aziende TPL e Trenitalia regionale |
| Fine legislatura | Primi 100 treni nuovi in servizio; abbonamento unico in tutte le Regioni; valutazione dello spostamento modale | MIT, ISTAT, Osservatorio TPL, UPB |

**Indicatori**

| KPI | Base | Obiettivo a 3 anni | a 5 anni |
|---|---|---|---|
| Passeggeri giornalieri su treni regionali | 2,54 mln (2024, Legambiente Pendolaria 2025: fonte di settore) | 2,9 mln | 3,2 mln (3,5 entro il 2032) |
| Emissioni del trasporto stradale | 105,0 Mt CO2eq (2024, Eurostat `env_air_gge`) | ≤ 102 Mt | ≤ 97 Mt |
| Auto ogni 1.000 abitanti | 709 (2025, Eurostat `road_eqs_carhab`) | ≤ 712 (crescita fermata) | ≤ 700 |

**Rischi e mitigazioni.** *Domanda senza offerta, con treni sovraffollati* → la compensazione tariffaria scatta solo dove sono raggiunti gli obiettivi di offerta (art. 4). *Opposizione alla riforma dei SAD (autotrasporto, agricoltura)* → gradualità in 5 anni e compensazioni mirate per il rinnovo delle flotte. *Conflitto con il dividendo climatico 03-P1 sugli stessi SAD* → decisione esplicita del coordinatore. *Tempi di consegna dei treni (2-4 anni)* → gara centralizzata subito e noleggio ponte. *Fondo sociale per il clima non disponibile* → la ESSENZIALE non lo usa.

---

## 04-P4 — Nessuna grande opera senza prova dei numeri

**Problema in un dato.** Quasi tutta la Missione 3 Infrastrutture del PNRR rientra nei **24,2 mld di spesa che slittano oltre il 2026** (Corte dei conti, maggio 2026; serie `04_pnrr_corte_conti_mag2026`). Per le opere oltre 500 mln non esiste oggi un'analisi costi-benefici indipendente, pubblica e confrontata con alternative. Il caso del Ponte sullo Stretto (delibera CIPESS senza visto della Corte dei conti, novembre 2025) lo mostra.

**Soluzione.** Un Ufficio valutazione investimenti presso l'UPB, indipendente, esamina ogni opera oltre 500 mln con scenari demografici ISTAT e climatici, confrontandola con le alternative, e pubblica modelli e dati. Il Governo decide comunque, ma se l'esito è negativo deve motivare la scelta in pubblico (comply or explain). La valutazione ha un termine massimo di 6 mesi.

| Variante | Contenuto | 2027 | 2028 | 2029 | Intensità | Fondi a regime |
|---|---|---|---|---|---|---|
| PIENA | Ufficio presso UPB; soglia 500 mln; anche opere in istruttoria | 0,015 | 0,025 | 0,025 | 1 | RIALLOCAZIONE 0,025 |
| ESSENZIALE | Soglia 1 mld; solo nuove opere e lotti non aggiudicati | 0,008 | 0,012 | 0,012 | 0,7 | RIALLOCAZIONE 0,012 |
| ZERO | Obbligo di pubblicare ACB e dati con le strutture esistenti (CSLP, nuclei di valutazione) | 0 | 0 | 0 | 0,35 | — |

**Articolato normativo essenziale** (legge ordinaria)

> **Art. 1 (Finalità).** Al fine di migliorare la selezione degli investimenti pubblici e di garantire alla cittadinanza e al Parlamento un'informazione completa sui costi, sui benefici e sulle alternative, è istituito presso l'Ufficio parlamentare di bilancio l'Ufficio per la valutazione degli investimenti pubblici.
>
> **Art. 2 (Ambito).** Sono sottoposte a valutazione le opere pubbliche, comprese quelle in concessione, di costo complessivo superiore a 500 milioni di euro, prima dell'approvazione del progetto di fattibilità o, per quelle in corso di istruttoria, prima della deliberazione del CIPESS. La valutazione non sospende i procedimenti già autorizzati.
>
> **Art. 3 (Contenuto e termini).** La valutazione comprende l'analisi costi-benefici, il confronto con almeno due alternative, l'analisi di resilienza agli scenari demografici dell'ISTAT e agli scenari climatici, e i costi di gestione per trent'anni. È resa entro sei mesi dalla richiesta ed è pubblicata insieme ai modelli e ai dati in formato aperto.
>
> **Art. 4 (Decisione motivata).** L'amministrazione può procedere anche in caso di valutazione negativa, previa deliberazione motivata del Consiglio dei ministri trasmessa alle Camere, che indica le ragioni della scelta e il costo-opportunità.
>
> **Art. 5 (Indipendenza).** Il responsabile dell'Ufficio è nominato dai Presidenti delle Camere, d'intesa, su proposta del Consiglio dell'UPB, con il parere favorevole delle Commissioni competenti a maggioranza dei due terzi.
>
> **Art. 6 (Copertura finanziaria).** Agli oneri, pari a 15 milioni di euro nel 2027 e a 25 milioni annui dal 2028, si provvede mediante corrispondente riduzione delle autorizzazioni di spesa per studi, consulenze e progettazione dello stato di previsione del Ministero delle infrastrutture e dei trasporti.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| 100 giorni | Disegno di legge approvato dal CdM; elenco pubblico delle opere oltre 500 mln in istruttoria | MIT, MEF, Presidenza del Consiglio |
| 12 mesi | Legge approvata; Ufficio operativo; prime 3 valutazioni, compreso il Ponte sullo Stretto se ancora in istruttoria | Parlamento, UPB |
| Fine legislatura | Tutte le opere sopra soglia valutate; primo rapporto sugli scostamenti di costi e tempi | UPB, ANAC, Corte dei conti |

**Indicatori**

| KPI | Base | Obiettivo a 3 anni | a 5 anni |
|---|---|---|---|
| Nuove opere oltre 500 mln con valutazione indipendente pubblica | 0% (nessun obbligo, 2026) | 100% | 100% |
| Scostamento medio dei costi finali dalle previsioni (opere oltre 500 mln) | da misurare (banca dati ANAC/BDAP, primo rapporto a 12 mesi) | −20% rispetto alla base | −33% |
| Decisioni del CdM motivate pubblicamente dopo una valutazione negativa | non applicabile | 100% | 100% |

**Rischi e mitigazioni.** *Un nuovo veto burocratico* → termine massimo di 6 mesi; la decisione finale resta politica. *Indipendenza* → nomina parlamentare a maggioranza qualificata. *Penali sui contratti in corso* → la valutazione stima anche il costo di recesso. *Percezione di un attacco al Sud (Ponte)* → le alternative valutate includono sempre opere nello stesso territorio (ferrovie siciliane e calabresi, traghettamento).

---

## 04-P5 — LEP prima: autonomia differenziata reversibile

**Problema in un dato.** Il costo del finanziamento integrale dei LEP **non ha una quantificazione ufficiale** (nessuna stima RGS, UPB o CTFS: verifica 04, novembre 2026). Le stime pubbliche vanno **da 17 a 100 mld €/anno**, secondo l'intervallo riportato dal Ministro per gli Affari regionali in risposta a un'interrogazione; SVIMEZ indica 80 mld. Intanto le aree interne del Mezzogiorno passerebbero da **7,1 a 6,0 milioni di abitanti nel 2050** (ISTAT, previsioni agosto 2026; serie `04_istat_previsioni_aree_interne`).

**Ordine di grandezza (stima GovernAI).** Il costo dipende dal perimetro. Le stime più alte includono sanità e istruzione per intero, che hanno già standard nazionali (LEA, organici). Per i LEP non sanitari con il divario più grande (servizi sociali comunali, tempo pieno nella primaria al Sud, trasporto e assistenza scolastica per alunne e alunni con disabilità) la stima è **3-8 mld/anno a regime**, da raggiungere in un percorso di convergenza decennale. Il primo prodotto della riforma è proprio la cifra ufficiale.

**Soluzione.** Nessuna intesa su materie LEP prima che i LEP siano quantificati con i fabbisogni standard e finanziati su tutto il territorio. Le intese su materie non-LEP durano 10 anni, hanno una valutazione quinquennale e una clausola di rientro. Il voto del Parlamento sulle intese diventa vincolante. Un Fondo di convergenza avvia il percorso.

| Variante | Contenuto | 2027 | 2028 | 2029 | Intensità | Fondi a regime |
|---|---|---|---|---|---|---|
| PIENA | Metodo + Fondo di convergenza LEP fino a 1 mld nel 2029 | 0,005 | 0,5 | 1,0 | 1 | SPESE_FISCALI 0,6; RIALLOCAZIONE 0,4 |
| ESSENZIALE | Metodo + Fondo 0,5 mld su 2 ambiti già definiti | 0,005 | 0,25 | 0,5 | 0,7 | SPESE_FISCALI 0,3; RIALLOCAZIONE 0,2 |
| ZERO | Solo metodo: quantificazione, LEP prima, reversibilità, voto vincolante | 0 | 0 | 0 | 0,45 | — |

**Articolato normativo essenziale** (disegno di legge di modifica della L. 86/2024 e decreto legislativo sui LEP)

> **Art. 1 (Finalità).** In attuazione degli articoli 3, 5, 116, terzo comma, 117, secondo comma, lettera m), e 119 della Costituzione, e in conformità alla sentenza della Corte costituzionale n. 192 del 2024, la presente legge subordina l'attribuzione di ulteriori forme di autonomia alla previa determinazione, quantificazione e copertura dei livelli essenziali delle prestazioni su tutto il territorio nazionale.
>
> **Art. 2 (Quantificazione).** Entro dodici mesi, con decreto legislativo, sono determinati per ciascuna materia i LEP, i relativi costi e fabbisogni standard e il fabbisogno finanziario aggiuntivo per Regione, sulla base dell'istruttoria della Commissione tecnica per i fabbisogni standard, validata dall'Ufficio parlamentare di bilancio. La quantificazione è pubblicata con i dati e i modelli.
>
> **Art. 3 (Clausola LEP prima).** Nessuna intesa ai sensi dell'articolo 116, terzo comma, della Costituzione può riguardare materie o funzioni riferibili ai LEP prima che la legge di bilancio abbia assicurato il loro finanziamento integrale o un percorso di convergenza pluriennale coperto.
>
> **Art. 4 (Durata, valutazione e rientro).** Le intese hanno durata massima di dieci anni. Ogni cinque anni un osservatorio indipendente presso la CTFS valuta, materia per materia, gli indicatori di qualità dei servizi. Se gli indicatori peggiorano rispetto alla media nazionale per due rilevazioni consecutive, si attiva la procedura di rientro della funzione allo Stato.
>
> **Art. 5 (Ruolo del Parlamento).** Lo schema di intesa è approvato dalle Camere con legge, a maggioranza assoluta dei componenti, previa relazione tecnica che dimostri per ciascuna funzione l'adeguatezza e l'assenza di effetti negativi sulla perequazione.
>
> **Art. 6 (Fondo di convergenza e copertura).** È istituito il Fondo per la convergenza dei LEP, con una dotazione di 0,5 miliardi nel 2028 e di 1 miliardo dal 2029, ripartito in base al divario dai fabbisogni standard (variante ESSENZIALE: 0,25 e 0,5 miliardi). Agli oneri si provvede mediante riduzione delle spese fiscali di cui all'allegato X e delle autorizzazioni di spesa di cui all'allegato Y. Nella variante ZERO la legge non comporta nuovi o maggiori oneri: le amministrazioni provvedono con le risorse umane, strumentali e finanziarie disponibili.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| 100 giorni | Disegno di legge approvato dal CdM; sospensione dell'esame delle intese sulle materie LEP; mandato alla CTFS per la quantificazione | Ministro Affari regionali, MEF, CTFS, Conferenza Stato-Regioni |
| 12 mesi | Decreto legislativo con la quantificazione ufficiale; intese non-LEP (Liguria, Lombardia, Piemonte, Veneto) riesaminate con clausola decennale e relazione per materia | Governo, Parlamento, UPB, CTFS |
| Fine legislatura | Fondo di convergenza a regime; prima valutazione delle intese; percorso decennale coperto nella programmazione di bilancio | Osservatorio LEP, Corte dei conti |

**Indicatori**

| KPI | Base | Obiettivo a 3 anni | a 5 anni |
|---|---|---|---|
| Materie LEP con costo quantificato e pubblicato | 0 (nessuna quantificazione ufficiale, 2026) | 100% delle materie | 100%, aggiornate |
| Intese con relazione tecnica per materia e clausola di rientro | 0 su 4 schemi (CdM 18.2.2026) | 100% | 100% |
| Quota del fabbisogno LEP aggiuntivo finanziata | 0% | 15-30% dei LEP non sanitari (PIENA) | 30-40% |

**Rischi e mitigazioni.** *Percezione di un "blocco" dell'autonomia* → le materie non-LEP procedono con un calendario chiaro. *LEP definiti al ribasso per contenere i costi* → validazione dell'UPB e parere della Corte dei conti. *Costo che supera le coperture disponibili* → percorso di convergenza decennale e scelta esplicita ogni anno in legge di bilancio. *Contenzioso costituzionale* → la relazione per materia applica la sentenza 192/2024.

---

## 04-P6 — Restare è possibile: servizi essenziali nelle aree interne

**Problema in un dato.** La popolazione delle aree interne scenderebbe da **13,3 milioni nel 2025 a 11,8 nel 2050**. Nel Mezzogiorno il calo è da 7,1 a 6,0 milioni, mentre nel Nord è di 122.000 (ISTAT, previsioni base 1.1.2025, agosto 2026; serie `04_istat_previsioni_aree_interne`).

**Soluzione.** Contratti di area tra Stato, Regione e unione di Comuni con obiettivi di servizio misurati: tempi di accesso a pronto soccorso, scuola secondaria e stazione. Presidi multiservizio sul modello France Services (quasi 2.900 strutture in Francia), indennità di sede disagiata per chi resta almeno 5 anni, trasporto a chiamata, scuole in rete e telemedicina. Gestione associata obbligatoria per i Comuni sotto i 3.000 abitanti.

| Variante | Contenuto | 2027 | 2028 | 2029 | Intensità | Fondi a regime |
|---|---|---|---|---|---|---|
| PIENA | 1.000 presidi; indennità per circa 70.000 persone tra personale medico, infermieristico e docente; trasporto a chiamata; gestione associata obbligatoria | 0,40 | 0,65 | 0,80 | 1 | COESIONE 0,35; RIALLOCAZIONE 0,20; SPESE_FISCALI 0,17; SAD 0,08 |
| ESSENZIALE | 72 aree progetto SNAI; 500 presidi; indennità per circa 35.000 persone nei comuni periferici e ultraperiferici | 0,20 | 0,33 | 0,42 | 0,6 | COESIONE 0,20; RIALLOCAZIONE 0,12; SPESE_FISCALI 0,06; SAD 0,04 |
| PILOTA | 10 contratti di area (almeno 6 al Sud) con valutazione a 3 anni | 0,05 | 0,08 | 0,10 | 0,15 | COESIONE 0,06; RIALLOCAZIONE 0,04 |

**Articolato normativo essenziale** (legge di bilancio e accordo Stato-Regioni)

> **Art. 1 (Finalità).** Al fine di garantire alla popolazione delle aree interne l'accesso ai servizi essenziali di istruzione, salute, mobilità e connettività, la Strategia nazionale per le aree interne è dotata di risorse pluriennali ed è attuata mediante contratti di area con obiettivi di servizio misurabili.
>
> **Art. 2 (Contratti di area).** Lo Stato, la Regione e l'unione o associazione dei Comuni di ciascuna area stipulano un contratto di area che fissa, per un periodo di cinque anni, gli obiettivi relativi ai tempi di accesso ai servizi, le azioni, le risorse e gli indicatori. L'erogazione delle quote successive alla prima è subordinata al raggiungimento degli obiettivi intermedi.
>
> **Art. 3 (Presidi multiservizio).** Nei Comuni polo di area sono istituiti presidi multiservizio che offrono in un unico punto i servizi delle amministrazioni statali, dell'INPS, dell'Agenzia delle entrate e dei servizi postali e digitali, con personale formato e collegamenti in telemedicina con il distretto sanitario.
>
> **Art. 4 (Personale).** Al personale del Servizio sanitario nazionale, della scuola e delle amministrazioni statali che presta servizio continuativo per almeno cinque anni nei comuni classificati periferici e ultraperiferici è riconosciuta un'indennità di sede disagiata, definita in sede di contrattazione collettiva entro il limite di spesa di cui all'articolo 6, e un punteggio aggiuntivo nelle procedure di mobilità e di carriera.
>
> **Art. 5 (Gestione associata).** I Comuni con popolazione inferiore a 3.000 abitanti esercitano in forma associata le funzioni fondamentali entro tre anni. Ai Comuni che si fondono è riconosciuto un contributo straordinario decennale.
>
> **Art. 6 (Copertura finanziaria).** Agli oneri di parte corrente, pari a 0,45 miliardi annui a regime (variante ESSENZIALE: 0,22), si provvede mediante riduzione delle autorizzazioni di spesa di cui all'allegato Y, delle spese fiscali di cui all'allegato X e dei sussidi ambientalmente dannosi di cui all'allegato Z. Agli investimenti si provvede nei limiti delle risorse dei programmi della politica di coesione 2021-2027 destinate alle strategie territoriali.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| 100 giorni | Norma in legge di bilancio; accordo Stato-Regioni sullo schema di contratto di area; rilevazione di base dei tempi di accesso | Dipartimento coesione, Ministro Affari regionali, Conferenza Stato-Regioni, ISTAT |
| 12 mesi | Primi 30 contratti firmati; 200 presidi aperti; indennità in vigore nei contratti collettivi | Regioni, unioni di Comuni, Salute, Istruzione, Funzione pubblica, ARAN |
| Fine legislatura | Tutti i contratti di area attivi; 1.000 presidi (PIENA); fusioni e gestioni associate completate; valutazione controfattuale | Comitato tecnico aree interne, ISTAT, UPB |

**Indicatori**

| KPI | Base | Obiettivo a 3 anni | a 5 anni |
|---|---|---|---|
| Presidi multiservizio attivi | 0 (2026) | 600 | 1.000 |
| Tempo medio di accesso al pronto soccorso e alla scuola secondaria nei comuni periferici e ultraperiferici | rilevazione di base ISTAT/SNAI entro 100 giorni | −15% | −25% |
| Popolazione delle aree interne del Mezzogiorno rispetto alla previsione ISTAT | previsione mediana: da 7,1 mln (2025) a 6,0 mln (2050) | sopra la traiettoria mediana | sopra la traiettoria mediana di almeno 0,5 punti |

**Rischi e mitigazioni.** *Dispersione delle risorse* → concentrazione sui Comuni polo e quote erogate per obiettivi. *Personale che non accetta gli incarichi* → indennità, punteggio e alloggi di servizio dalle ASA (sinergia con 04-P2). *Resistenza alla gestione associata* → contributo alle fusioni e tempi di tre anni. *Aspettative di inversione demografica* → obiettivi espressi in qualità dei servizi; la popolazione è solo un indicatore di contesto. *Fine della coesione 2021-27 nel 2029* → gli investimenti successivi passano al ciclo 2028-34 (COESIONE_2834).

---

### Fonti dei dati usati

Serie in `dati/serie/04_*.csv` (Eurostat `ilc_lvho07c`, `road_eqs_carhab`, `env_air_gge`, `prc_hicp_aind`, `prc_hpi_a`; Corte dei conti Doc. XIII-bis n. 7; ISTAT previsioni agosto 2026; Cohesion Open Data), verifica in `dati/verifiche/04_infrastrutture.md`. Intervallo delle stime sul costo dei LEP: [Il Post, 7.12.2024](https://www.ilpost.it/2024/12/07/autonomia-differenziata-lep-risorse-coperture-corte-costituzionale-sentenza/); [Il Post, 19.11.2023](https://www.ilpost.it/2023/11/19/autonomia-differenziata-regioni-calderoli-lep-giorgetti/); [UPB, Audizione LEP 22.1.2026](https://www.upbilancio.it/wp-content/uploads/2026/01/CS_Audizione-LEP_22_01_2026.pdf). Sono fonti secondarie da verificare sull'atto parlamentare originale.

---

## Logistica green: regole delle coperture e quadro delle varianti

*Le proposte 04-P7, 04-P8 e 04-P9 nascono dal confronto sulla logistica delle merci (`benchmark/logistica_green.md`), 9 novembre 2026.*

- **Nessun deficit, nessuna nuova tassa** su casa, eredità, affitti, IVA, lavoro o pensioni.
- **Quota vincolata di SAD01.** La misura SAD01 del menu coperture (rimborso accise gasolio dell'autotrasporto) destina già il 25% del gettito lordo (0,10-0,15 mld a regime) a rinnovo flotte e intermodalità. Il gettito netto di SAD01 nel menu (0,30-0,50) è **già al netto** di questa quota. Le schede 04-P7 e 04-P8 ne sono la destinazione esplicita: 0,05 ciascuna, cioè 0,10 in tutto, il minimo della forchetta. Questa quota **non riduce** il gettito netto di SAD01 disponibile per altre proposte, e non va contata una seconda volta.
- **Altre coperture**: SAD generale (solo in 04-P7, con il conflitto dichiarato con il dividendo climatico 03-P1), RIALLOCAZIONE (risorse dell'autotrasporto riorientate dentro lo stesso settore, capitoli MIT per la digitalizzazione), COESIONE_2127 (solo investimenti una tantum 2027-29), ETS2_FSC (solo nella PIENA di 04-P9, per microimprese ammissibili al Fondo sociale per il clima).
- **Non usati**: ETS (esaurito), RISPARMI_ATTESI, DEFICIT, ALTRO. I fondi UE a gestione diretta (CEF Trasporti e AFIF, BEI, Innovation Fund) sono una **leva in più**, non contata come copertura: vanno alle imprese per bando e non sono programmabili.
- **Pedaggi con componente CO2 (Eurovignetta, dir. 2022/362).** È una **tariffa**, non un'entrata del bilancio statale per le autostrade in concessione. La offriamo solo come **opzione** in 04-P8 (fondo TARIFFE, con l'effetto distributivo dichiarato), non come base di copertura.
- **Coerenza con 04-P4.** Nessuna delle tre schede finanzia grandi opere nuove. 04-P7 finanzia solo piccoli interventi (raccordi, binari di terminal, manovre) e dà priorità ad adeguamenti già finanziati. Ogni intervento sopra 500 mln resta soggetto alla prova dei numeri di 04-P4.

| Proposta | PIENA (costo 2029 / intensità) | ESSENZIALE | PILOTA / ZERO |
|---|---|---|---|
| 04-P7 Dal porto al treno | 0,27 / 1 | 0,16 / 0,6 | PILOTA 0,06 / 0,3 |
| 04-P8 Camion a zero emissioni | 0,15 / 1 | 0,08 / 0,55 | ZERO 0 / 0,25 |
| 04-P9 Consegne pulite in città | 0,07 / 1 | 0,04 / 0,6 | ZERO 0 / 0,45 |
| **Totale** | **0,49** | **0,28** | **0,06** |

**Raccomandazione dell'agente**: la PIENA di 04-P8 e di 04-P9, perché costano poco per tonnellata di CO2 evitata e le regole fanno gran parte del lavoro. Per 04-P7 la ESSENZIALE: il ferro merci serve, ma il costo per tonnellata di CO2 è alto se si guarda solo al clima (vedi benchmark). Totale 0,38 mld a regime, di cui 0,09 una tantum dalla coesione.

---

## 04-P7 — Dal porto al treno: più merci sul ferro

**Problema in un dato.** Nel 2024 il treno ha portato l'**11,6% delle tonnellate-km di merci** su terra in Italia, contro il 16,6% della media UE, il 20,3% della Germania e il 30,3% dell'Austria (Eurostat `tran_hv_frmod`, 2024). E il dato peggiora: i treni-km merci sono scesi da 51,2 milioni nel 2024 a 49,4 nel 2025 (−3,5%) e di un altro 8,1% nel primo semestre 2026 (Fermerci su dati RFI, fonte di settore). Gli incentivi sono annuali e incerti: per il 2027 risultano circa 10 mln, contro 32 previsti per il 2026 (fonte di stampa, da verificare).

**Soluzione.** Tre azioni sullo stesso percorso della merce, dal porto al treno.
- Un **Fondo merci su ferro** decennale riunisce Sconto traccia (la cosiddetta "norma merci"), Ferrobonus e Ferrobonus portuale. Le regole restano stabili per 10 anni. Il contributo si paga per treno-km effettuato e cresce per il traffico **in più** rispetto all'anno base; dopo 5 anni scende gradualmente.
- **Ultimo miglio**: raccordi, binari nei porti e negli interporti, terminal adatti ai treni da 750 metri. Sono piccoli interventi, finanziati con la coesione e i bandi CEF. Gli adeguamenti già finanziati sui corridoi TEN-T (moduli da 750 m, sagoma P400 per i semirimorchi) hanno priorità nel contratto di programma RFI.
- **Porti puliti e veloci**: le banchine elettrificate con il PNRR (cold ironing) devono entrare in servizio. Le navi in sosta dove la presa c'è e non la usano pagano tasse portuali più alte, a gettito invariato per l'Autorità portuale. Si completano lo sportello unico doganale e dei controlli e l'interoperabilità dei Port Community System con la Piattaforma logistica nazionale e i documenti di trasporto digitali (e-CMR, regolamento eFTI).

| Variante | Contenuto | 2027 | 2028 | 2029 | Intensità | Fondi a regime |
|---|---|---|---|---|---|---|
| PIENA | Fondo decennale 0,15 mld/anno + ultimo miglio 0,10 mld/anno (2027-29) + porti e digitale | 0,22 | 0,26 | 0,27 | 1 | SAD 0,15 (di cui 0,05 quota vincolata SAD01); COESIONE 0,10; RIALLOCAZIONE 0,02 |
| ESSENZIALE | Fondo 0,10 mld/anno per 5 anni + ultimo miglio nei porti e interporti del Mezzogiorno + porti e digitale | 0,14 | 0,16 | 0,16 | 0,6 | SAD 0,10 (di cui 0,05 quota vincolata SAD01); COESIONE 0,05; RIALLOCAZIONE 0,01 |
| PILOTA | Fondo stabilizzato a 0,05 mld/anno solo con la quota vincolata SAD01 + regole su cold ironing e sportello unico | 0,06 | 0,06 | 0,06 | 0,3 | SAD 0,05 (quota vincolata SAD01); RIALLOCAZIONE 0,01 |

**Articolato normativo essenziale** (legge di bilancio)

> **Art. 1 (Finalità).** Al fine di aumentare la quota del trasporto ferroviario delle merci, ridurre le emissioni e l'incidentalità del trasporto stradale e rendere più efficiente il passaggio delle merci dai porti alla rete ferroviaria, la presente legge istituisce il Fondo per il trasporto merci su ferro e reca disposizioni sull'ultimo miglio ferroviario, sull'elettrificazione delle banchine e sulla digitalizzazione dei documenti di trasporto.
>
> **Art. 2 (Fondo per il trasporto merci su ferro).** È istituito presso il Ministero delle infrastrutture e dei trasporti il Fondo per il trasporto merci su ferro, di durata decennale, nel quale confluiscono le risorse per i servizi di trasporto ferroviario merci, per il Ferrobonus e per le manovre ferroviarie nei porti. Il Fondo eroga contributi per treno-chilometro effettuato, maggiorati per il traffico eccedente quello dell'anno base. I criteri restano invariati per cinque anni; dal sesto anno il contributo unitario si riduce in misura non superiore al 10 per cento annuo. Gli aiuti sono concessi nel rispetto della disciplina europea sugli aiuti di Stato.
>
> **Art. 3 (Ultimo miglio).** Il Ministero delle infrastrutture e dei trasporti adotta entro sei mesi un programma triennale di interventi di importo unitario non superiore a 50 milioni di euro per raccordi ferroviari, binari portuali e interportuali e adeguamento dei terminal ai treni di 750 metri. Il contratto di programma con il gestore dell'infrastruttura dà priorità agli adeguamenti a modulo 750 metri e a sagoma P400 già finanziati sui corridoi della rete TEN-T. Gli interventi di costo superiore a 500 milioni di euro restano soggetti alla valutazione di cui alla legge istitutiva dell'Ufficio per la valutazione degli investimenti pubblici.
>
> **Art. 4 (Banchine elettrificate).** Le Autorità di sistema portuale mettono in esercizio le infrastrutture di fornitura di energia elettrica da terra realizzate con risorse pubbliche entro dodici mesi dal collaudo, secondo le linee guida nazionali per le concessioni del servizio. Le Autorità modulano le tasse portuali in modo da rendere più onerosa la sosta delle navi che, potendo, non si collegano, a gettito complessivo invariato.
>
> **Art. 5 (Porti digitali).** Entro diciotto mesi lo sportello unico doganale e dei controlli è operativo in tutti i porti di sistema e i Port Community System sono interoperabili con la Piattaforma logistica nazionale. Le amministrazioni accettano in formato elettronico la lettera di vettura e-CMR e le informazioni sul trasporto merci di cui al regolamento (UE) 2020/1056.
>
> **Art. 6 (Copertura finanziaria).** Agli oneri di cui all'articolo 2, pari a 0,10 miliardi nel 2027, 0,14 nel 2028 e 0,15 dal 2029, si provvede mediante la quota del maggior gettito derivante dalla revisione del rimborso dell'accisa sul gasolio per autotrazione destinata all'intermodalità e mediante la riduzione dei sussidi ambientalmente dannosi di cui all'allegato X. Agli oneri di cui all'articolo 3 si provvede nei limiti delle risorse dei programmi della politica di coesione 2021-2027. Agli oneri di cui all'articolo 5 si provvede mediante riduzione delle autorizzazioni di spesa di cui all'allegato Y.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| 100 giorni | Norma in legge di bilancio; notifica del Fondo alla Commissione UE (aiuti di Stato); elenco dei raccordi e dei terminal da adeguare | MIT, MEF, RFI, Fermerci, Assoporti |
| 12 mesi | Primo bando del Fondo con regole decennali; programma ultimo miglio approvato; prime banchine elettrificate in esercizio; tasse portuali modulate | MIT, RFI, Autorità di sistema portuale, ART |
| Fine legislatura | Quota ferroviaria in risalita; sportello unico in tutti i porti di sistema; valutazione controfattuale del Fondo pubblicata | MIT, ISTAT, UPB, università (valutazione) |

**Indicatori**

| KPI | Base | Obiettivo a 3 anni | a 5 anni |
|---|---|---|---|
| Quota del treno sulle tonnellate-km di merci su terra | 11,6% (2024, Eurostat `tran_hv_frmod`) | 12,5% | 14% (PIENA); 13% (ESSENZIALE) |
| Treni-km merci sulla rete RFI | 49,4 mln (2025, Fermerci/RFI, fonte di settore) | 52 mln | 56 mln (PIENA) |
| Banchine elettrificate con fondi pubblici effettivamente in esercizio | da censire entro 100 giorni (circa 50 interventi finanziati, fonte di settore) | 70% | 100% |

**Rischi e mitigazioni.** *Contributo che paga traffico che ci sarebbe comunque* → la maggiorazione premia solo il traffico in più rispetto all'anno base; valutazione controfattuale a 3 anni. *Calo dovuto ai cantieri sulla rete, non ai prezzi* → RFI pubblica in anticipo il piano delle interruzioni e garantisce itinerari alternativi per le merci. *Costo per tonnellata di CO2 alto se si conta solo il clima* → il Fondo è giustificato anche da meno incidenti, meno congestione e meno usura delle strade; se la valutazione non lo conferma, il Fondo scende alla ESSENZIALE. *Conflitto con il dividendo climatico 03-P1 sulla quota SAD generale* → la ESSENZIALE ne usa metà, la PILOTA nessuna. *Gettito SAD01 graduale (regime 2031)* → nel 2027-28 la quota vincolata è piccola; il Fondo cresce con il gettito accertato. *Banchine elettrificate inutilizzate* → obbligo di messa in esercizio e tasse portuali modulate.

---

## 04-P8 — Camion a zero emissioni: un patto per la transizione dell'autotrasporto

**Problema in un dato.** I veicoli commerciali producono **circa il 32% delle emissioni di gas serra del trasporto su strada** (ISPRA, Emissioni del settore trasporti, 2024). Nel 2025 in Italia sono stati immatricolati **80 camion pesanti a zero emissioni, lo 0,3% del segmento**, contro l'1,9% della media UE (analisi su dati ICCT, 2025). Nel primo semestre 2026 i camion elettrici sono calati del 48,9%, mentre in Europa crescevano del 47,7% (UNRAE). Intanto lo Stato spende **228 mln l'anno per l'autotrasporto**, di cui 140 per ridurre i pedaggi, anche ai camion Euro V (decreto MIT 30 maggio 2025).

**Soluzione.** Un patto con le imprese di autotrasporto: le risorse restano al settore, ma premiano chi passa a mezzi puliti.
- **Le risorse esistenti cambiano obiettivo.** Dal 2028 la riduzione dei pedaggi vale solo per Euro VI e mezzi a zero emissioni, con lo sconto più alto ai secondi. È coerente con SAD01, che dal 2028 toglie il rimborso del gasolio agli Euro 5. Una parte del capitolo autotrasporto passa al rinnovo della flotta.
- **Contributo per i camion a zero emissioni.** Copre parte della differenza di prezzo con il diesel. È assegnato con **aste**: vince chi chiede meno euro per tonnellata di CO2 evitata (come i bandi tedeschi KsNI). Le piccole imprese hanno una riserva e un contributo per la ricarica in deposito, che oggi non ha incentivi.
- **Ricarica pesante sulla rete TEN-T.** Il regolamento AFIR chiede stazioni per camion ogni 60 km sulla rete centrale entro il 2030. Lo Stato mette a gara i tratti dove il mercato non arriva (soprattutto al Sud), con un contributo solo per la parte non redditizia. Le connessioni alla rete elettrica hanno uno sportello unico con Terna e i distributori.
- **Transizione giusta.** Formazione di autisti e meccanici sui mezzi elettrici; priorità ai padroncini con un solo veicolo; calendario noto con 12 mesi di anticipo. Dopo il 2030 il percorso prosegue con le compensazioni previste da SAD13, se scelta.
- **Opzione T: pedaggi con componente CO2 (Eurovignetta).** L'Italia è in ritardo nel recepire la direttiva 2022/362 ed è stata deferita alla Corte di giustizia UE. Il recepimento con classi CO2 renderebbe i camion elettrici più convenienti. **È una tariffa** pagata dalle imprese di autotrasporto (fondo TARIFFE), con effetto sui prezzi dei trasporti. Non è nella base di copertura: si sceglie a parte.

| Variante | Contenuto | 2027 | 2028 | 2029 | Intensità | Fondi a regime |
|---|---|---|---|---|---|---|
| PIENA | Circa 1.000 camion a zero emissioni l'anno con aste + ricarica in deposito per PMI + gare per la ricarica TEN-T (2027-29) + riorientamento pedaggi | 0,08 | 0,13 | 0,15 | 1 | SAD 0,05 (quota vincolata SAD01); RIALLOCAZIONE 0,06; COESIONE 0,04 |
| ESSENZIALE | Circa 600 camion l'anno con aste + gare per la ricarica solo nel Mezzogiorno + riorientamento pedaggi | 0,04 | 0,07 | 0,08 | 0,55 | SAD 0,05 (quota vincolata SAD01); COESIONE 0,02; RIALLOCAZIONE 0,01 |
| ZERO | Solo regole: pedaggi ridotti solo per Euro VI e zero emissioni a spesa invariata, piano nazionale della ricarica pesante, sportello unico per le connessioni | 0 | 0 | 0 | 0,25 | — |

**Articolato normativo essenziale** (legge di bilancio e decreto MIT-MASE)

> **Art. 1 (Finalità).** Al fine di ridurre le emissioni del trasporto merci su strada e di accompagnare le imprese di autotrasporto nella transizione verso veicoli a zero emissioni, la presente legge riorienta le risorse destinate al settore e istituisce il Programma per i veicoli pesanti a zero emissioni.
>
> **Art. 2 (Riorientamento delle risorse per l'autotrasporto).** Dal 1° gennaio 2028 la riduzione compensata dei pedaggi autostradali spetta solo per i transiti di veicoli di classe Euro VI o a zero emissioni, con percentuali maggiorate per questi ultimi. Le risorse destinate all'autotrasporto sono ridotte di 60 milioni di euro annui, che sono destinati al Programma di cui all'articolo 3.
>
> **Art. 3 (Programma per i veicoli pesanti a zero emissioni).** Il Ministero delle infrastrutture e dei trasporti assegna contributi per l'acquisto di veicoli pesanti a zero emissioni e per le infrastrutture di ricarica in deposito mediante procedure competitive, in base al contributo richiesto per tonnellata di anidride carbonica evitata. Una quota non inferiore al 30 per cento è riservata alle imprese con meno di dieci veicoli. Il contributo è revocato in caso di cessione del veicolo all'estero entro cinque anni.
>
> **Art. 4 (Ricarica dei veicoli pesanti).** Entro sei mesi il Ministero dell'ambiente e della sicurezza energetica, d'intesa con il Ministero delle infrastrutture e dei trasporti, adotta il piano nazionale della ricarica dei veicoli pesanti sulla rete TEN-T in attuazione del regolamento (UE) 2023/1804. Per le tratte in cui nessun operatore si candida, sono bandite gare per contributi a copertura della sola quota non remunerativa dell'investimento. Il gestore della rete di trasmissione e i distributori istituiscono uno sportello unico per le connessioni delle stazioni di ricarica, con tempi massimi pubblicati.
>
> **Art. 5 (Transizione giusta).** Nell'ambito delle risorse per la formazione nel settore dell'autotrasporto, una quota è riservata alla formazione di conducenti e manutentori di veicoli a zero emissioni. Il calendario delle modifiche ai benefici del settore è pubblicato con almeno dodici mesi di anticipo.
>
> **Art. 6 (Copertura finanziaria).** Agli oneri, pari a 0,08 miliardi nel 2027, 0,13 nel 2028 e 0,15 dal 2029, si provvede: a) mediante la quota del maggior gettito derivante dalla revisione del rimborso dell'accisa sul gasolio per autotrazione destinata al rinnovo delle flotte; b) mediante le risorse di cui all'articolo 2; c) nei limiti delle risorse dei programmi della politica di coesione 2021-2027, per l'articolo 4.
>
> *Opzione T, articolo aggiuntivo (solo se scelta): recepimento della direttiva (UE) 2022/362 con variazione dei pedaggi dei veicoli pesanti per classe di emissione di CO2, anche sulle autostrade in concessione alla scadenza o revisione dei piani economico-finanziari; i maggiori introiti sono destinati al Programma di cui all'articolo 3.*

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| 100 giorni | Norma in legge di bilancio; accordo con le associazioni dell'autotrasporto sul calendario; notifica del regime di aiuti alla Commissione UE | MIT, MASE, Albo autotrasportatori, associazioni di categoria |
| 12 mesi | Prima asta per i camion a zero emissioni; piano nazionale della ricarica pesante; prime gare sulle tratte scoperte; sportello unico per le connessioni | MIT, MASE, Terna, distributori, concessionari autostradali |
| Fine legislatura | Ricarica pesante su tutta la rete centrale TEN-T; quota di camion a zero emissioni vicina alla media UE; valutazione del costo per tonnellata di CO2 evitata | MIT, MASE, ISPRA, UPB |

**Indicatori**

| KPI | Base | Obiettivo a 3 anni | a 5 anni |
|---|---|---|---|
| Quota di camion pesanti a zero emissioni sulle immatricolazioni | 0,3% (2025, dati ICCT) | 3% | 8% (PIENA); 5% (ESSENZIALE) |
| Rete centrale TEN-T coperta da stazioni per camion conformi AFIR | da misurare (piano nazionale, mese 6) | 50% | 100% (obbligo AFIR al 2030) |
| Costo pubblico per tonnellata di CO2 evitata nelle aste | non misurato (2026) | ≤ 200 € | ≤ 150 € |

**Rischi e mitigazioni.** *Protesta di categoria per la riduzione dei pedaggi agli Euro V* → le risorse restano al settore; calendario noto con 12 mesi di anticipo; riserva per le piccole imprese. *Camion comprati con il contributo e poi venduti all'estero* → revoca entro 5 anni. *Costruttori che alzano i prezzi assorbendo il contributo* → aste in euro per tonnellata di CO2, con tetto. *Ricarica che non arriva in tempo* → gare sulle tratte scoperte e sportello unico per le connessioni. *Doppio finanziamento con gli incentivi MASE ai veicoli commerciali* → questi riguardano i mezzi leggeri; la scheda solo i pesanti. *Opzione T percepita come nuova tassa* → resta separata; se scelta, il gettito torna al settore.

---

## 04-P9 — Consegne pulite in città: zone a emissioni zero per le merci

**Problema in un dato.** Nel 2025 solo il **4,4% dei furgoni nuovi venduti in Italia era elettrico** (UNRAE, 189.050 veicoli commerciali leggeri immatricolati). Nei Paesi Bassi, dove dal 2025 molte città hanno zone a emissioni zero per le merci, nel primo semestre 2025 la quota è stata del **78,4%** (Clean Cities Campaign, fonte di settore). In Italia ogni Comune ha regole diverse per le consegne (ZTL, orari, classi), e chi consegna in più città non può programmare il cambio dei mezzi.

**Soluzione.** Regole comuni e prevedibili, poi un aiuto mirato a chi è piccolo.
- **Legge quadro sulle zone a emissioni zero per le merci.** Nei centri delle 14 città metropolitane le consegne con furgoni e camion diventano a emissioni zero dal 2030, con un preavviso di almeno 4 anni e deroghe per i mezzi già circolanti fino al 2033. Gli altri capoluoghi possono adottare la stessa regola. Le classi dei veicoli, i permessi e la segnaletica sono **uguali in tutta Italia**.
- **Micro-hub e piazzole digitali.** I Comuni mettono a disposizione spazi pubblici inutilizzati (ex mercati, parcheggi) per piccoli depositi di quartiere. Da lì partono cargo bike e furgoni elettrici. Le piazzole di carico e scarico si prenotano da app, con dati aperti.
- **Piani della logistica urbana.** Le città metropolitane li inseriscono nei Piani urbani della mobilità sostenibile (PUMS).
- **Aiuto ai piccoli.** Le microimprese di consegna e le cooperative di ciclologistica ricevono un contributo per le cargo bike e per la ricarica, con risorse del Fondo sociale per il clima (solo PIENA). Gli incentivi ai furgoni elettrici restano quelli MASE già esistenti, senza duplicazioni.

| Variante | Contenuto | 2027 | 2028 | 2029 | Intensità | Fondi a regime |
|---|---|---|---|---|---|---|
| PIENA | Legge quadro + micro-hub e piazzole digitali nelle 14 città metropolitane + contributi cargo bike per microimprese | 0,03 | 0,07 | 0,07 | 1 | COESIONE 0,04; ETS2_FSC 0,02; RIALLOCAZIONE 0,01 |
| ESSENZIALE | Legge quadro + micro-hub e piazzole digitali, senza contributi del Fondo sociale per il clima | 0,02 | 0,04 | 0,04 | 0,6 | COESIONE 0,03; RIALLOCAZIONE 0,01 |
| ZERO | Solo la legge quadro: zone a emissioni zero per le merci con regole nazionali uniche e preavviso di 4 anni | 0 | 0 | 0 | 0,45 | — |

*Nota del coordinamento (9 novembre 2026): le quote indicate su ETS2_FSC sono contate come RIALLOCAZIONE, perché nel registro dei fondi ETS2_FSC ha capienza minima zero e non è una copertura certa. Se i Fondo sociale per il clima saranno assegnati, potranno sostituire la riallocazione.*

**Articolato normativo essenziale** (legge ordinaria e modifica del Codice della strada)

> **Art. 1 (Finalità).** Al fine di ridurre le emissioni, l'inquinamento dell'aria e il rumore nei centri urbani e di dare alle imprese regole uniformi e prevedibili, la presente legge disciplina le zone a emissioni zero per la distribuzione urbana delle merci.
>
> **Art. 2 (Zone a emissioni zero per le merci).** I Comuni capoluogo delle città metropolitane istituiscono, entro il 1° gennaio 2030, zone nelle quali la circolazione dei veicoli destinati al trasporto di merci è consentita solo ai veicoli a emissioni zero. Gli altri Comuni capoluogo possono istituirle. La deliberazione è adottata almeno quattro anni prima dell'entrata in vigore. I veicoli immatricolati prima della deliberazione possono accedere fino al 31 dicembre 2033.
>
> **Art. 3 (Regole uniche).** Con decreto del Ministro delle infrastrutture e dei trasporti, sentita la Conferenza unificata, sono definiti in modo uniforme per tutto il territorio nazionale le categorie di veicoli, la segnaletica, le deroghe, i permessi e il sistema di controllo delle zone di cui all'articolo 2.
>
> **Art. 4 (Micro-hub e piazzole).** I Comuni possono concedere, anche a titolo gratuito e con procedura a evidenza pubblica, aree e immobili pubblici inutilizzati per l'insediamento di centri di distribuzione urbana di prossimità. Le piazzole di carico e scarico sono prenotabili con sistemi digitali i cui dati sono pubblicati in formato aperto.
>
> **Art. 5 (Piani della logistica urbana).** Le città metropolitane integrano nei Piani urbani della mobilità sostenibile un piano della logistica urbana sostenibile entro due anni.
>
> **Art. 6 (Copertura finanziaria).** Agli oneri per gli investimenti di cui all'articolo 4 si provvede nei limiti delle risorse dei programmi della politica di coesione 2021-2027 destinate alla mobilità urbana sostenibile. Ai contributi per le microimprese si provvede nei limiti delle risorse del Fondo sociale per il clima. Agli oneri di cui all'articolo 3 si provvede mediante riduzione delle autorizzazioni di spesa di cui all'allegato Y. Nella variante ZERO la legge non comporta nuovi o maggiori oneri.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| 100 giorni | Disegno di legge approvato dal CdM; decreto sulle regole uniche in consultazione con Comuni e operatori | MIT, MASE, ANCI, associazioni della logistica e del commercio |
| 12 mesi | Legge approvata; prime 5 città metropolitane con la delibera e il calendario; primi micro-hub in gara | Città metropolitane, Comuni capoluogo, Regioni (FESR) |
| Fine legislatura | Delibere in tutte le 14 città metropolitane; micro-hub attivi; quota di furgoni elettrici in forte crescita | MIT, ISTAT, UNRAE/ACI (dati), UPB |

**Indicatori**

| KPI | Base | Obiettivo a 3 anni | a 5 anni |
|---|---|---|---|
| Città metropolitane con zona a emissioni zero per le merci deliberata | 0 su 14 (2026) | 8 | 14 |
| Quota di furgoni elettrici sulle nuove immatricolazioni | 4,4% (2025, UNRAE) | 15% | 30% |
| Micro-hub urbani pubblici o in concessione attivi | da censire (mese 6) | 40 | 100 (PIENA) |

**Rischi e mitigazioni.** *Costi per le piccole attività commerciali e artigiane* → preavviso di 4 anni, deroghe fino al 2033, contributi alle microimprese nella PIENA. *Regole diverse da città a città* → decreto nazionale unico (art. 3). *Spostamento delle consegne fuori dalla zona* → micro-hub ai margini e piazzole prenotabili. *Offerta di furgoni elettrici insufficiente* → gli standard UE sulle emissioni dei nuovi furgoni spingono l'offerta; la scadenza del 2030 coincide. *Città che non deliberano* → la quota di coesione per i micro-hub va solo alle città con la delibera adottata.

---

### Fonti dei dati usati

Vedi `benchmark/logistica_green.md` per l'elenco completo con link. Principali: Eurostat `tran_hv_frmod` (2024); ISPRA, *Le emissioni nazionali di gas serra – Settore Trasporti 2024* (2026); Fermerci/RFI via Shipping Italy e Teleborsa (2026, fonte di settore); decreto MIT 30 maggio 2025 (risorse autotrasporto); ICCT e UNRAE (immatricolazioni 2025-26); Clean Cities Campaign (Paesi Bassi, 2025); regolamento (UE) 2023/1804 (AFIR); direttiva (UE) 2022/362 (Eurovignetta).

---

## 04-P10 — Affitto che si può pagare: un contributo vero a chi è in affitto e ha poco, garanzia pubblica per chi non ha garanti, affitti brevi con un limite dove svuotano i quartieri

*Aggiunta il 30 novembre 2026 dopo la ricerca sull'equità della casa (`benchmark/casa_equita.md`, con `benchmark/casa_territori.md`, `casa_redditi.md`, `casa_gruppi.md`; dati `dati/serie/04b_*`, `04c_*`, `04d_*`). Scelte politiche di chi guida il progetto: aiutare chi è in affitto con un contributo nazionale pagato dall'INPS, mirato a chi ha meno; pagarlo rendendo i bonus edilizi più bassi per i redditi alti (copertura SF28); permettere ai Comuni di limitare gli affitti brevi dove superano una soglia nel quartiere; per i giovani puntare sull'affitto. Complementare a 04-P2, che aumenta l'offerta di case a canone sociale, e a 02-C7, che risponde alla grave marginalità.*

**Problema in un dato.**
- **A chi vanno i soldi pubblici per la casa.** Lo Stato spende per la casa circa 55 miliardi l'anno in agevolazioni fiscali: il 60% va al 20% più ricco dei contribuenti, l'8% al 40% più povero (stima GovernAI sul Rapporto spese fiscali 2025 e sulle dichiarazioni 2024). Agli inquilini con poco va quasi nulla: il fondo per l'affitto (L. 431/1998, art. 11) aveva 330 milioni nel 2022 ed è a zero dal 2023.
- **Chi non ce la fa.** Circa 527.000 famiglie del quinto più povero pagano di solo affitto più del 40% del reddito (Banca d'Italia, indagine sui bilanci delle famiglie 2022). Nel 2025 gli sfratti emessi sono stati 37.122, il 72% per morosità.
- **Le città.** Un appartamento di 60 m² costa il 48% del reddito mediano a Milano, il 41% a Firenze, il 40% a Roma, il 37% a Bologna (OMI e MEF, 2025). Dal 2016 gli affitti sono saliti del 29-54% nelle grandi città, i redditi del 18-23%.
- **Affitti brevi.** Nei centri di Firenze e Venezia le case intere in affitto breve sono il 76-77% degli annunci della città (Inside Airbnb, fonte non ufficiale).
- **Chi non ha garanti.** Il 51% dei 25-34enni vive con i genitori (UE 30%). Chi non ha una famiglia che garantisce spesso non trova casa: il deposito di più mensilità e la fideiussione lo escludono.

**Soluzione.** Cinque interventi: un contributo nazionale all'affitto per chi ha poco, una garanzia pubblica per chi non ha garanti, un fondo stabile contro gli sfratti, limiti agli affitti brevi dove svuotano i quartieri e una mappa ufficiale di quanto costa abitare.
1. **Contributo all'affitto nazionale.** Le famiglie in affitto con ISEE basso ricevono dall'INPS, senza bandi comunali, un contributo che paga la parte del canone oltre il 35% del reddito, fino a 2.400 euro l'anno. Vale solo per contratti registrati. Il contributo è pieno con il canone concordato o sotto un tetto per zona OMI, ridotto negli altri casi, così che non faccia solo salire gli affitti: in Francia ogni euro di aiuto ha alzato gli affitti di circa 78 centesimi (Fack, 2006). Dal contributo si toglie la quota affitto già pagata con l'Assegno di inclusione.
2. **Garanzia pubblica sull'affitto.** Per under 35, studenti fuori sede, lavoratori a termine o stagionali e chi si è appena trasferito senza un garante, lo Stato garantisce gratuitamente il proprietario per 12 mesi di canone e i danni, al posto della fideiussione e dei depositi di più mensilità. Il modello è Visale in Francia.
3. **Prima della porta.** Il fondo per la morosità incolpevole diventa stabile a 100 milioni l'anno. La prefettura segnala ai servizi sociali ogni sfratto per morosità prima dell'esecuzione, per cercare una casa prima dello sgombero.
4. **Affitti brevi con un limite dove svuotano i quartieri.** Dove le case intere in affitto breve superano il 5% delle abitazioni della zona OMI, con i dati del codice identificativo nazionale, il Comune può chiedere un'autorizzazione per le case intere che non sono la residenza del proprietario o fissare un tetto di notti. Sotto la soglia non cambia nulla.
5. **Mappa ufficiale della casa accessibile.** Ogni anno MEF-OMI e ISTAT pubblicano, per Comune e zona OMI, il rapporto tra canone e reddito. Ogni tre anni l'elenco dei Comuni ad alta tensione abitativa, fermo al 2003, viene rifatto con una soglia basata sui dati.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Contributo all'affitto oltre il 35% del reddito per i due quinti più poveri + garanzia pubblica + fondo morosità a 100 milioni + affitti brevi con soglia + mappa | 0,05 / 0,70 / 1,45 → 1,45 (2029) | 1 | SPESE_FISCALI 1,45 |
| ESSENZIALE | Contributo che cresce con la copertura: prima per chi paga oltre il 50% del reddito, poi oltre il 40% entro il 2033 + garanzia pubblica + fondo morosità + affitti brevi con soglia + mappa | 0,03 / 0,20 / 0,40 → 1,05 (2033) | 0,7 | SPESE_FISCALI 1,05 |
| PILOTA | Contributo in 10 città sopra soglia con valutazione + garanzia pubblica + affitti brevi con soglia + mappa | 0,03 / 0,15 / 0,20 → 0,20 (2028) | 0,2 | SPESE_FISCALI 0,20 |
| ZERO | Affitti brevi con soglia, mappa ufficiale e nuovo elenco dei Comuni ad alta tensione abitativa, segnalazione degli sfratti ai servizi sociali | 0,003 / 0,003 / 0,003 → 0,003 | 0,15 | RIALLOCAZIONE 0,003 |

**Costi stimati da GovernAI:**
- contributo all'affitto 1,1-1,3 miliardi, per circa 770.000 famiglie con 1.400 euro medi, sui microdati della Banca d'Italia; 0,85-1,0 con la soglia del 40%;
- garanzia pubblica 0,03-0,06 miliardi, per 100.000 garanzie con il 5-8% di sinistri;
- fondo morosità 0,08 miliardi in più dei 22 milioni attuali;
- mappa e controlli 2-5 milioni.

Il contributo costa meno se si toglie per intero la quota affitto dell'Assegno di inclusione e se è attiva 04-P2, che dà un'integrazione del canone a chi è nelle agenzie sociali.

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 2, 3 e 47 della Costituzione, la presente legge sostiene l'accesso all'abitazione in locazione delle famiglie con redditi bassi e di chi non dispone di garanzie familiari, e consente ai Comuni di governare la diffusione delle locazioni brevi dove riduce l'offerta per i residenti.
>
> **Art. 2 (Contributo nazionale all'affitto).** 1. Ai nuclei familiari residenti in un'abitazione principale condotta in locazione con contratto registrato, con ISEE non superiore a [18.000] euro, è riconosciuto un contributo pari alla parte del canone annuo che eccede il [35] per cento del reddito familiare, entro il limite di [2.400] euro annui. 2. Il contributo è pieno per i contratti a canone concordato di cui all'articolo 2, comma 3, della legge 9 dicembre 1998, n. 431, e per i canoni non superiori al limite per zona fissato con decreto sulla base dei valori dell'Osservatorio del mercato immobiliare; negli altri casi è ridotto al [50] per cento. 3. Il contributo è erogato dall'INPS, su domanda, con le modalità dell'assegno unico universale, ed è ridotto della componente per la locazione dell'Assegno di inclusione eventualmente percepita. 4. Il contributo è ridotto delle integrazioni del canone pagate con fondi regionali o comunali per lo stesso periodo. 5. Il contributo spetta ai cittadini italiani, ai cittadini dell'Unione europea e agli stranieri regolarmente soggiornanti, senza requisiti di durata della residenza. 6. L'onere è valutato e soggetto al monitoraggio di cui all'articolo 17, commi 12 e seguenti, della legge 31 dicembre 2009, n. 196. 7. Il fondo di cui all'articolo 11 della legge 9 dicembre 1998, n. 431, è destinato agli interventi regionali complementari al contributo.
>
> **Art. 2-bis (Gradualità).** [Solo nella versione essenziale] Fino al 2032 la soglia di cui all'articolo 2, comma 1, è fissata al [50] per cento e si riduce ogni anno, fino al [40] per cento dal 2033, con decreto del Ministro dell'economia e delle finanze, in misura corrispondente alle maggiori entrate accertate della rimodulazione delle detrazioni per interventi edilizi (misura SF28).
>
> **Art. 3 (Garanzia pubblica sull'affitto).** È istituita presso il Ministero delle infrastrutture e dei trasporti, con gestione affidata a Consap, una garanzia gratuita a favore del locatore, fino a dodici mensilità di canone e ai danni all'immobile, per i contratti registrati stipulati da persone di età inferiore a 35 anni, studenti fuori sede, lavoratori con contratto a termine o stagionale e persone che hanno trasferito la residenza nel Comune nei dodici mesi precedenti, prive di un garante, con canone non superiore al limite di cui all'articolo 2, comma 2. In deroga all'articolo 11 della legge 27 luglio 1978, n. 392, il deposito cauzionale per tali contratti non può superare una mensilità. Per le perdite attese è istituito un fondo con dotazione di [x] milioni annui; l'importo complessivo garantito non supera [y] milioni ed è iscritto nell'elenco delle garanzie di cui all'articolo 31 della legge 31 dicembre 2009, n. 196.
>
> **Art. 4 (Prevenzione degli sfratti).** 1. Il fondo per gli inquilini morosi incolpevoli è determinato in [100] milioni di euro annui. 2. La cancelleria del giudice comunica ai servizi sociali del Comune di residenza dell'intimato ogni provvedimento di convalida di sfratto per morosità entro cinque giorni dalla sua adozione; il prefetto informa gli stessi servizi della data fissata per l'esecuzione con la forza pubblica. Sono comunicati solo i dati necessari al contatto, con le modalità stabilite con decreto del Ministro della giustizia, sentito il Garante per la protezione dei dati personali. 3. Il fondo di cui al comma 1 è quello previsto dall'articolo 6, comma 5, del decreto-legge 31 agosto 2013, n. 102.
>
> **Art. 5 (Locazioni brevi).** 1. Nelle zone in cui le unità immobiliari intere destinate a locazione breve, rilevate con il codice identificativo nazionale, superano il [5] per cento delle abitazioni della zona dell'Osservatorio del mercato immobiliare, il Comune può subordinare a autorizzazione le nuove locazioni brevi di unità intere diverse dall'abitazione di residenza del locatore, o fissare un numero massimo di notti all'anno. 2. Le misure sono motivate con i dati della zona, sono proporzionate, valgono per non più di cinque anni rinnovabili e non si applicano sotto la soglia. I criteri per il rilascio delle autorizzazioni sono chiari, oggettivi, resi pubblici in anticipo e non discriminatori; se il numero delle autorizzazioni è limitato, sono assegnate con procedura imparziale e per una durata limitata. Le autorizzazioni e le locazioni in corso alla data della delibera restano valide fino alla loro scadenza. 2-bis. Le unità sono individuate con il codice identificativo nazionale di cui all'articolo 13-ter del decreto-legge 18 ottobre 2023, n. 145. Sono fatte salve le leggi regionali e le disposizioni statali speciali che prevedono misure analoghe. 3. I dati sono acquisiti dalle piattaforme ai sensi del regolamento (UE) 2024/1028.
>
> **Art. 6 (Mappa della casa accessibile).** Il Dipartimento delle finanze e l'Agenzia delle entrate, d'intesa con l'ISTAT, pubblicano ogni anno, per Comune e zona dell'Osservatorio del mercato immobiliare, il rapporto tra canone e reddito. L'elenco dei Comuni ad alta tensione abitativa, adottato con la delibera CIPE 13 novembre 2003, n. 87, è aggiornato ogni tre anni sulla base di questi dati, con soglia definita con decreto del Ministro delle infrastrutture e dei trasporti, sentita la Conferenza unificata.
>
> **Art. 7 (Copertura finanziaria).** Agli oneri, pari a [50] milioni per il 2027, [700] per il 2028 e [1.450] milioni annui dal 2029, si provvede: a) quanto a [x] milioni per il 2028, [y] per il 2029 e [z] annui dal [anno], con le maggiori entrate derivanti dall'articolo [SF28] della presente legge; b) per la parte restante di ciascun anno, mediante corrispondente riduzione dell'accantonamento del fondo speciale di parte corrente dello stato di previsione del Ministero dell'economia e delle finanze, alimentato in legge di bilancio con le misure di riordino delle spese fiscali indicate e quantificate.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; decreto sui limiti di canone per zona; prima mappa della casa accessibile; convenzione con Consap | Ministero delle infrastrutture e dei trasporti, Ministero del lavoro, INPS, Dipartimento delle finanze |
| 12 mesi | Garanzia pubblica operativa; prime domande del contributo all'affitto; Comuni sopra soglia con le prime regole sugli affitti brevi | INPS, Consap, Comuni |
| Fine legislatura | Valutazione: famiglie aiutate, effetto sui canoni, sfratti evitati | UPB, Banca d'Italia, valutatore indipendente |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Famiglie del quinto più povero con costo della casa oltre il 40% del reddito | 20,6% (2025, Eurostat) | 15% | 10% |
| Sfratti per morosità eseguiti con la forza pubblica | 18.292 (2025) | 14.000 | 10.000 |
| Garanzie pubbliche sull'affitto attive | 0 | 50.000 | 100.000 |
| Quota della spesa pubblica per la casa che va al 40% più povero | circa 8% (2026, stima GovernAI) | 11% | 14% |

**Rischi e mitigazione.**
- **Contributo che fa salire gli affitti:** contributo pieno solo con canone concordato o sotto il tetto per zona, e valutazione sull'effetto sui canoni.
- **Sovrapposizione con l'Assegno di inclusione:** la quota affitto già pagata si sottrae.
- **Affitti brevi e diritto di proprietà:** limite solo sopra soglia, motivato con i dati, a tempo.
- **Garanzia che premia gli inquilini che non pagano:** recupero del credito da parte di Consap e tetto di canone.
- **Copertura che cresce piano:** i bonus edilizi si pagano in dieci rate, quindi il risparmio arriva un decimo l'anno; nei primi anni serve il fondo speciale.
*Controllo giuridico del 30 novembre 2026: compatibile con condizioni (Costituzione, fisco e diritto UE). Il contributo è un livello essenziale uguale in tutta Italia e non può chiedere cittadinanza o anni di residenza; la garanzia pubblica va a chi non ha un garante, non per nazionalità, ed è iscritta tra le garanzie dello Stato; i limiti agli affitti brevi seguono criteri chiari, pubblici e proporzionati, come chiede la Corte di giustizia UE, con regole transitorie; la quota del fondo speciale va fissata anno per anno finché SF28 non rende. Le correzioni sono recepite.*

---

## 04-P11 — Casa alla pari: niente porte chiuse per l'origine, dalla casa rifugio a una casa propria, fine dei ghetti, case accessibili e alloggi per chi lavora e studia in città

*Aggiunta il 30 novembre 2026 dopo la ricerca sull'equità della casa (`benchmark/casa_equita.md`, con `benchmark/casa_gruppi.md`, `casa_territori.md`, `casa_redditi.md`; dati `dati/serie/04b_*`, `04c_*`, `04d_*`). Raccoglie le misure per i gruppi che trovano porte chiuse anche quando possono pagare. Le scelte politiche sono quelle di 04-P10: aiutare chi è in affitto e, per i giovani, puntare sull'affitto. Non rifà Housing First (02-C7) né le comunità abitative per anziani (`benchmark/comunita_abitative_anziani.md`).*

**Problema in un dato.**
- **Origine.** Nell'unico test italiano con richieste per lettera a proprietari reali, gli annunci di affitto rispondevano al 62% dei nomi italiani, al 50% dei nomi dell'Est Europa e al 44% dei nomi arabi (Baldini e Federici, 2011, 41 città). Il 42,6% degli stranieri adulti vive in una casa sovraffollata, contro il 20,3% degli italiani (Eurostat, 2025).
- **Violenza.** Le case rifugio sono 0,17 ogni 10.000 donne, 0,10 al Centro e al Sud. Il 10% delle donne che ne escono torna dal maltrattante (ISTAT, 2024).
- **Ghetti e campi.** Almeno 10.000 braccianti vivono in 150 insediamenti informali (Ministero del lavoro e ANCI, 2022). Dei 200 milioni del PNRR per superarli ne sono stati spesi circa 25.
- **Anziani.** Il 30% delle famiglie di soli anziani vive dal secondo piano in su senza ascensore: circa 2,1 milioni di famiglie (stima GovernAI su Eurostat). Le persone con limitazioni gravi sono in ritardo con affitto, mutuo o bollette nel 17% dei casi, contro il 7% degli altri.
- **Chi lavora e studia in città.** Per un insegnante o un infermiere neoassunto, 60 m² costano circa il 59% dello stipendio netto a Milano e il 46% a Roma (stima GovernAI). I posti letto pubblici per studenti coprono meno dell'8% degli 830.000 fuori sede.

**Soluzione.** Sei interventi: test contro la discriminazione negli affitti, una casa per chi esce dalla violenza, fine dei ghetti e dei campi, ascensori per chi ha poco, alloggi per chi lavora e studia nelle città care e case vuote delle aree interne per medici e insegnanti.
1. **Test contro la discriminazione.** Ogni anno UNAR e università fanno test per corrispondenza sugli annunci di affitto in 20 città, con nomi stranieri, persone con disabilità e madri sole, e pubblicano i risultati per città e piattaforma. Gli annunci con esclusioni esplicite vengono rimossi e le agenzie recidive sanzionate.
2. **Dalla casa rifugio alla casa propria.** Le donne che escono dalle case rifugio e le madri sole sotto sfratto hanno una quota riservata negli alloggi popolari recuperati e nelle agenzie sociali per l'affitto. Per 12-24 mesi hanno un contributo all'affitto e l'accompagnamento del centro antiviolenza. Le case rifugio crescono fino ad almeno 0,25 ogni 10.000 donne in ogni regione.
3. **Fine dei ghetti e dei campi.** Con i fondi PNRR non spesi e la coesione:
   - foresterie diffuse e alloggi in affitto per circa 10.000 braccianti, con un contributo delle imprese agricole che assumono stagionali;
   - uscita dai campi rom verso case ordinarie in cinque anni, con accompagnamento, con un'alternativa offerta prima di ogni sgombero a chi è più fragile.
4. **Case accessibili.** Per le famiglie con persone oltre i 75 anni o con limitazioni gravi che vivono ai piani alti senza ascensore: contributo legato all'ISEE per ascensori, servoscala e adattamenti, dal 50 al 70% del costo. Sostituisce il bonus per le barriere architettoniche, che oggi va a tutti senza distinzioni. Si censiscono gli alloggi popolari accessibili.
5. **Alloggi per chi lavora e studia in città.** Nelle città dove l'affitto supera la soglia di 04-P10:
   - i nuovi assunti nella scuola, nella sanità e nella sicurezza hanno per 3-5 anni un alloggio con canone al 25% dello stipendio, con contratti delle agenzie sociali o con alloggi pubblici;
   - i posti letto per studenti costruiti con il PNRR restano a canone ridotto per almeno 15 anni.
6. **Case vuote dove servono servizi.** Nelle aree interne, dove in 2.182 Comuni più di metà delle case non è abitata da residenti, il Comune prende in affitto con garanzia pubblica case vuote per medici, insegnanti e comunità abitative per anziani.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Tutti e sei gli interventi | 0,05 / 0,15 / 0,25 → 0,25 (2029) | 1 | SPESE_FISCALI 0,20; RIALLOCAZIONE 0,05; COESIONE_2127 (ghetti e campi, una tantum 2027-29) |
| ESSENZIALE | Test contro la discriminazione, dalla casa rifugio alla casa propria, fine dei ghetti, alloggi per chi lavora e studia in città; contributo per gli adattamenti solo agli over 75 con ISEE sotto 25.000 euro | 0,03 / 0,09 / 0,15 → 0,15 (2029) | 0,6 | SPESE_FISCALI 0,10; RIALLOCAZIONE 0,05; COESIONE_2127 (una tantum) |
| ZERO | Test contro la discriminazione, rimozione degli annunci con esclusioni esplicite, censimento degli alloggi popolari accessibili, posti letto PNRR vincolati a canone ridotto | 0,005 / 0,005 / 0,005 → 0,005 | 0,2 | RIALLOCAZIONE 0,005 |

**Costi stimati da GovernAI, a regime ogni anno:**
- test contro la discriminazione: 3-6 milioni;
- casa rifugio e contributo: 0,03-0,04 miliardi;
- accompagnamento fuori da ghetti e campi: 0,02-0,03 miliardi;
- contributo per l'accessibilità: 0,10-0,15 miliardi, al netto del bonus barriere che sostituisce;
- alloggi per chi lavora in città: 0,03-0,045 miliardi;
- case vuote nelle aree interne: 0,01-0,03 miliardi.

In più, una tantum dalla coesione per i ghetti e i campi: 0,15-0,25 miliardi in tre anni. Le quote riservate negli alloggi popolari e nelle agenzie sociali funzionano pienamente solo se è attiva 04-P2. Senza 04-P2 valgono per le graduatorie ERP esistenti.

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 2, 3 e 47 della Costituzione, del decreto legislativo 9 luglio 2003, n. 215, degli articoli 43 e 44 del decreto legislativo 25 luglio 1998, n. 286, della legge 1° marzo 2006, n. 67, e del decreto legislativo 11 aprile 2006, n. 198, la presente legge rimuove gli ostacoli all'accesso all'abitazione per motivi di origine, disabilità, età, genere o condizione lavorativa.
>
> **Art. 2 (Test contro la discriminazione).** L'Ufficio nazionale antidiscriminazioni razziali, con università selezionate con procedura pubblica, svolge ogni anno test per corrispondenza sugli annunci di locazione in almeno venti città e ne pubblica i risultati aggregati per città e piattaforma. Gli esiti possono essere utilizzati come elementi di fatto, anche di carattere statistico, ai sensi dell'articolo 28, comma 4, del decreto legislativo 1° settembre 2011, n. 150. Gli annunci di locazione che contengono esclusioni basate sull'origine, sulla nazionalità, sulla disabilità o sul genere costituiscono contenuti illeciti; le piattaforme li rimuovono su segnalazione o su ordine dell'autorità, ai sensi del regolamento (UE) 2022/2065. I dati raccolti nei test sono trattati per finalità di ricerca con le garanzie dell'articolo 89 del regolamento (UE) 2016/679 e pubblicati solo in forma aggregata.
>
> **Art. 3 (Dalla casa rifugio alla casa propria).** 1. Con intesa in Conferenza unificata è definita, come condizione per l'accesso ai fondi statali per l'edilizia residenziale pubblica e per le agenzie sociali per l'affitto, una quota non inferiore al [10] per cento delle assegnazioni e dei contratti riservata alle donne in uscita dalle case rifugio e ai nuclei monogenitoriali sottoposti a sfratto. Per le donne in uscita dalle case rifugio non si applicano requisiti di durata della residenza nel Comune o nella Regione. 2. Alle donne in uscita dalle case rifugio è riconosciuto per dodici mesi, rinnovabili una volta, un contributo all'affitto. 3. Il riparto del fondo per le case rifugio assicura almeno [0,25] posti ogni 10.000 donne in ogni regione entro il 2031.
>
> **Art. 4 (Insediamenti informali e campi).** Con le risorse dei programmi della politica di coesione 2021-2027, previa modifica approvata dalla Commissione europea e con spese entro il 31 dicembre 2029, e del Fondo sviluppo e coesione, sono finanziati foresterie e alloggi diffusi a gestione pubblica, aperti ai lavoratori agricoli della zona, con un corrispettivo a carico dei datori di lavoro che vi alloggiano i propri dipendenti, e l'uscita dai campi rom verso abitazioni ordinarie entro cinque anni. Gli sgomberi di insediamenti abitati sono preceduti, salvo urgenza per la sicurezza delle persone, dall'offerta di una sistemazione alternativa alle persone vulnerabili, ai sensi dell'articolo 11 del decreto-legge 20 febbraio 2017, n. 14.
>
> **Art. 5 (Casa accessibile).** Ai nuclei con un componente di età superiore a 75 anni o con limitazioni gravi, residenti ai piani superiori al primo senza ascensore, è riconosciuto un contributo per l'installazione di ascensori, servoscala e adattamenti, pari a una quota dal 50 al 70 per cento della spesa decrescente con l'ISEE. Il contributo è erogato attraverso il fondo di cui agli articoli 9 e 10 della legge 9 gennaio 1989, n. 13, ripartito tra le Regioni d'intesa in Conferenza unificata. Per la stessa spesa la detrazione di cui all'articolo 16-bis del testo unico delle imposte sui redditi spetta solo sulla parte rimasta a carico. [Se l'articolo 119-ter del decreto-legge 19 maggio 2020, n. 34, è ancora vigente: Dalla stessa data l'articolo 119-ter è abrogato.]
>
> **Art. 6 (Alloggi per chi lavora e studia).** 1. Nei Comuni ad alta tensione abitativa individuati ai sensi dell'articolo [6 di 04-P10], una quota degli alloggi pubblici non destinati all'edilizia residenziale pubblica e dei contratti delle agenzie sociali è destinata per non più di cinque anni al personale neoassunto della scuola, del servizio sanitario, anche delle strutture accreditate, e delle forze di polizia, con canone non superiore al 25 per cento della retribuzione netta, secondo criteri pubblici. 2. I posti letto per studenti finanziati dopo la data di entrata in vigore della presente legge con risorse pubbliche restano destinati a canone ridotto per almeno quindici anni; per quelli già finanziati con il PNRR il vincolo può essere esteso mediante accordo con il gestore, con eventuale compensazione.
>
> **Art. 7 (Case vuote nelle aree interne).** I Comuni delle aree interne possono prendere in locazione abitazioni non occupate da destinare a personale sanitario, insegnanti e comunità abitative per anziani, con il concorso di un fondo per i canoni di [x] milioni annui ripartito con intesa in Conferenza unificata.
>
> **Art. 8 (Copertura finanziaria).** Agli oneri, pari a [50] milioni per il 2027, [150] per il 2028 e [250] milioni annui dal 2029, si provvede, quanto a [x] milioni annui, con la quota delle maggiori entrate dell'articolo [SF28] non destinata all'articolo [7 di 04-P10] e, per la parte restante, mediante riduzione delle autorizzazioni di spesa per il funzionamento dei ministeri indicate, per capitolo e per anno, nell'allegato; agli interventi una tantum dell'articolo 4 si provvede nei limiti delle risorse della politica di coesione 2021-2027 riprogrammate.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; bando per i test contro la discriminazione; riprogrammazione dei fondi per i ghetti; censimento degli alloggi popolari accessibili | UNAR, Ministero del lavoro, Ministero delle infrastrutture, Regioni |
| 12 mesi | Primo rapporto dei test; prime donne con contributo in uscita dalle case rifugio; primi cantieri delle foresterie; primi contributi per gli ascensori | UNAR, università, centri antiviolenza, Comuni, INPS |
| Fine legislatura | Ghetti principali chiusi; case rifugio almeno a 0,25 ogni 10.000 donne in ogni regione; valutazione | Ministero del lavoro, Dipartimento pari opportunità, ISTAT |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Divario di risposte agli annunci tra nomi italiani e stranieri | 13-18 punti (2011) | primo test nel 2028 | dimezzato rispetto al primo test |
| Case rifugio ogni 10.000 donne, Centro e Sud | 0,10 (2024) | 0,18 | 0,25 |
| Braccianti negli insediamenti informali | almeno 10.000 (2022) | 5.000 | meno di 1.000 |
| Famiglie di soli anziani ai piani alti senza ascensore | 30,2% (2025) | 27% | 24% |

**Rischi e mitigazione.**
- **Test contro la discriminazione visti come una schedatura dei proprietari:** si pubblicano solo risultati aggregati e la sanzione va alle agenzie recidive.
- **Foresterie che restano vuote:** si costruiscono vicino ai luoghi di lavoro, con il contributo delle imprese e i trasporti.
- **Contributo per gli ascensori che va ai condomini ricchi:** è legato all'ISEE di chi ci vive.
- **Quote riservate che tolgono posti ad altri in graduatoria:** sono quote piccole e funzionano meglio se aumenta l'offerta con 04-P2.
*Controllo giuridico del 30 novembre 2026: serve un passaggio prima (intesa con le Regioni per le quote nelle case popolari), fisco e diritto UE con condizioni. La prova della discriminazione segue il d.lgs. 150/2011; le piattaforme rimuovono gli annunci su segnalazione; dal 2027 per ghetti e campi ci sono solo i fondi di coesione, gli alloggi per i braccianti sono pubblici e aperti a tutti i lavoratori della zona, e prima di ogni sgombero si offre un'alternativa a chi è più fragile; il contributo per gli ascensori passa dal fondo della legge 13/1989. Le correzioni sono recepite.*

---

## 04-P12 — Trasporto che arriva: un servizio minimo in ogni comune lontano, treni nuovi dove sono più vecchi, il Fondo dove serve, lo sconto dove il servizio c'è

*Aggiunta il 4 dicembre 2026 dopo la ricerca sull'equità dei trasporti (`benchmark/trasporti_equita.md`, con `benchmark/trasporti_territori.md`, `trasporti_redditi.md`, `trasporti_gruppi.md`; dati `dati/serie/04e_*`, `04f_*`, `04g_*`). Scelte politiche di chi guida il progetto: prima il servizio, poi lo sconto; il Fondo per il trasporto pubblico locale ripartito in parte con i costi standard e in parte secondo il bisogno, senza che una regione perda più del 2% l'anno. È una versione più mirata e meno costosa di 04-P3 «Prima il treno di chi viaggia ogni giorno», che resta fuori dal programma intermedio perché costa troppo. Completa la parte trasporti di 04-P6 (aree interne).*

**Problema in un dato.**
- **Il servizio non c'è.** Nei capoluoghi del Mezzogiorno l'offerta di trasporto pubblico è di 2.240 posti-km per abitante, al Nord di 5.979. In 19 capoluoghi, dove vivono 1,1 milioni di persone, è sotto 1.000. Nei 1.906 comuni periferici e ultraperiferici vivono 5,4 milioni di persone (ISTAT).
- **Il motivo è il servizio, non il prezzo.** Chi non usa il trasporto pubblico indica il costo solo nell'1,6% dei casi (UE 3,4%); gli orari e la frequenza nel 14,6% (Eurostat). Il 65% dei giovani a rischio di povertà raggiunge scuola o lavoro in meno di un'ora senza auto, contro l'81% nella UE.
- **Auto obbligata.** In Italia ci sono 701 auto ogni 1.000 abitanti (UE 578). Tra le famiglie più povere non ha l'auto il 39% al Nord e solo il 30% al Sud: dove il servizio manca, l'auto diventa obbligata anche per chi ha poco (Banca d'Italia). Per il quinto di famiglie che spende meno, il trasporto pubblico vale 5,7 euro al mese su 84 di spesa per i trasporti; il resto è carburante (ISTAT).
- **Treni vecchi dove si viaggia peggio.** Le flotte più vecchie sono quelle delle ferrovie ex concesse: ARST in Sardegna 38 anni, Circumetnea 34, EAV in Campania 24. In Sardegna non c'è un chilometro di rete RFI elettrificato; in Sicilia il doppio binario è il 17% della rete (Italia 46%).
- **Il Fondo.** Il Fondo per il trasporto pubblico locale vale 5,34 miliardi nel 2025 per le 15 Regioni ordinarie, circa il 35% in meno in termini reali rispetto al 2009. Il 91% si ripartisce ancora sulla spesa storica. Ripartirlo tutto con i costi standard toglierebbe circa 300 milioni l'anno al Mezzogiorno (decreto MIT-MEF 337/2025, Legambiente).

**Soluzione.** Cinque interventi: un servizio minimo garantito nei comuni lontani, treni nuovi sulle linee peggiori, un Fondo ripartito anche secondo il bisogno, uno sconto per chi ha poco dove il servizio c'è, e la misura dei tempi per arrivare ai servizi.
1. **Un servizio minimo in ogni comune lontano.**
   - Nei 1.906 comuni periferici e ultraperiferici c'è almeno un collegamento al giorno feriale, andata e ritorno, verso il polo più vicino: ospedale, scuola superiore, stazione. Può essere una corsa di linea o un servizio a chiamata.
   - Il servizio minimo diventa un livello essenziale della mobilità, con un costo standard. Lo paga lo Stato con un fondo ripartito d'intesa con le Regioni; se il fondo non basta, si parte dai comuni più isolati.
   - Nelle 72 aree interne della strategia nazionale si coordina con i contratti di area di 04-P6.
2. **Treni nuovi dove sono più vecchi.**
   - Circa 150 treni nuovi sulle linee delle ferrovie ex concesse con i treni più vecchi, con i fondi europei di coesione 2021-2027 (spesa entro il 2029).
   - Nel contratto di programma di RFI, priorità a elettrificazione e raddoppi in Sardegna, Sicilia, Calabria e Basilicata, con i fondi già previsti.
3. **Il Fondo dove serve.**
   - Il Fondo si ripartisce, d'intesa con le Regioni, per metà con i costi standard, che premiano chi spende bene, e per metà secondo il bisogno: comuni senza servizio, famiglie senza auto, reddito, territorio.
   - Nessuna regione perde più del 2% l'anno rispetto all'anno prima.
   - Ogni regione pubblica ogni anno quante corse e quanti posti offre per abitante, comune per comune.
4. **Lo sconto dove il servizio c'è.**
   - Chi ha un ISEE fino a 20.000 euro paga metà dell'abbonamento annuale, in automatico, nei comuni dove il servizio supera una soglia minima di frequenza. L'altra metà la paga lo Stato alle aziende di trasporto.
   - Chi non paga abbastanza IRPEF per usare la detrazione per l'abbonamento riceve la differenza con la dichiarazione dei redditi o dall'INPS.
   - Nei giorni di picco, tariffe massime sui voli da e per la Sicilia sulle rotte dove servono davvero, come già in Sardegna; in alternativa, un contributo sul biglietto per chi risiede in Sicilia, autorizzato dalla Commissione europea.
5. **Tempi misurati.** ISTAT e MIT pubblicano ogni anno, comune per comune, quanto tempo serve con il trasporto pubblico per arrivare all'ospedale, alla scuola superiore e alla stazione.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Tutti e cinque gli interventi | 0,25 / 0,60 / 0,65 → 0,45 (2030) | 1 | RIALLOCAZIONE 0,45; coesione 2021-2027 per i treni nel 2027-2029 |
| ESSENZIALE | Servizio minimo solo nei comuni ultraperiferici; sconto metà abbonamento fino a 12.000 euro di ISEE; senza tariffe massime per i voli; treni, Fondo e tempi come la piena | 0,22 / 0,32 / 0,38 → 0,18 (2030) | 0,55 | RIALLOCAZIONE 0,18; coesione 2021-2027 per i treni nel 2027-2029 |
| **ZERO** | Solo regole: Fondo ripartito anche secondo il bisogno, priorità a elettrificazione e raddoppi nel contratto di programma RFI, dati pubblici sull'offerta e sui tempi | 0,005 / 0,005 / 0,005 → 0,005 | 0,3 | RIALLOCAZIONE 0,005 |

**Costi stimati da GovernAI:**
- servizio minimo: 0,10-0,15 miliardi l'anno nella piena (1.906 comuni per 50.000-80.000 euro di servizio a chiamata), circa 0,06 nella essenziale (solo i comuni ultraperiferici);
- sconto sull'abbonamento: 0,15-0,25 miliardi nella piena, circa 0,10 nella essenziale; la parte del «conto mobilità» già prevista dal Piano sociale per il clima si usa per lo stesso fine e non si conta due volte;
- rimborso della detrazione a chi non la può usare: 0,015-0,03 miliardi;
- tariffe massime sui voli per la Sicilia: 0,05-0,10 miliardi, stima molto incerta;
- treni nuovi: circa 0,20 miliardi l'anno nel 2027-2029 dalla coesione;
- tempi misurati e dati sull'offerta: meno di 0,01 miliardi.

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 3, secondo comma, 16, 117, secondo comma, lettera m), e 119, quinto e sesto comma, della Costituzione, la presente legge garantisce in ogni comune un servizio minimo di trasporto pubblico verso i servizi essenziali e orienta le risorse statali per il trasporto pubblico locale verso i territori e le persone che ne hanno più bisogno.
>
> **Art. 2 (Servizio minimo di mobilità).** 1. Nei comuni classificati come periferici e ultraperiferici [ESSENZIALE: ultraperiferici] dalla Strategia nazionale per le aree interne è assicurato almeno un collegamento nei giorni feriali, di andata e ritorno, verso il polo più vicino dotato di presidio ospedaliero, istituto di istruzione secondaria superiore e stazione ferroviaria, anche con servizi a chiamata. 2. Il servizio del comma 1 costituisce livello essenziale delle prestazioni ai sensi dell'articolo 117, secondo comma, lettera m), della Costituzione. Il costo standard è definito con decreto del Ministro delle infrastrutture e dei trasporti, di concerto con il Ministro dell'economia e delle finanze, previa intesa in Conferenza unificata. 3. Il servizio del comma 1 è finanziato con un fondo di [PIENA: 0,15; ESSENZIALE: 0,06] miliardi di euro annui dal 2028, ripartito tra le Regioni, previa intesa in Conferenza unificata, in base al costo standard del servizio nei comuni interessati. Se il costo standard complessivo supera la dotazione, il livello essenziale si applica progressivamente ai comuni con il tempo di accesso più lungo, fino a capienza del fondo.
>
> **Art. 3 (Rinnovo del materiale rotabile).** Una quota delle risorse dei programmi della politica di coesione 2021-2027, pari a 0,6 miliardi di euro nel triennio 2027-2029, è destinata al rinnovo del materiale rotabile delle ferrovie regionali in concessione con l'età media più alta, secondo un piano approvato d'intesa con le Regioni interessate. Il contratto di programma con il gestore della rete ferroviaria nazionale indica come prioritari gli interventi di elettrificazione e di raddoppio nelle Regioni con la quota più bassa di rete elettrificata e a doppio binario.
>
> **Art. 4 (Riparto del Fondo).** All'articolo 16-bis del decreto-legge 6 luglio 2012, n. 95, convertito, con modificazioni, dalla legge 7 agosto 2012, n. 135, e all'articolo 27, comma 2, del decreto-legge 24 aprile 2017, n. 50, convertito, con modificazioni, dalla legge 21 giugno 2017, n. 96, sono apportate le modificazioni necessarie a prevedere che il riparto del Fondo nazionale per il concorso finanziario dello Stato agli oneri del trasporto pubblico locale, disposto con decreto previa intesa in Conferenza unificata, avvenga, a decorrere dal 2028, per il 50 per cento in base ai costi standard e per il 50 per cento in base a indicatori di fabbisogno definiti con il decreto di cui all'articolo 2, comma 2, tra cui i comuni senza servizio minimo, le famiglie senza autoveicolo, il reddito e le caratteristiche del territorio. Nessuna Regione riceve meno del 98 per cento della quota dell'anno precedente. Le Regioni pubblicano ogni anno i servizi offerti per comune.
>
> **Art. 5 (Abbonamento sociale).** 1. I residenti con ISEE non superiore a [PIENA: 20.000; ESSENZIALE: 12.000] euro hanno diritto a una riduzione del 50 per cento sull'abbonamento annuale ai servizi di trasporto pubblico locale e regionale nei comuni in cui l'offerta supera la soglia minima stabilita con il decreto di cui all'articolo 2, comma 2. La riduzione è riconosciuta in modo automatico attraverso la piattaforma dell'INPS ed è a carico del bilancio dello Stato, che la rimborsa agli operatori dei contratti di servizio; l'onere è valutato e soggetto al monitoraggio di cui all'articolo 17, commi 12 e seguenti, della legge 31 dicembre 2009, n. 196. 2. Per chi non può fruire per incapienza della detrazione di cui all'articolo 15, comma 1, lettera i-decies, del testo unico delle imposte sui redditi, l'importo non fruito è rimborsato con la dichiarazione dei redditi o, in mancanza, dall'INPS su domanda, entro l'anno successivo all'acquisto. 3. [PIENA] Per i collegamenti aerei tra la Sicilia e il resto del territorio nazionale per i quali la valutazione di necessità e proporzionalità lo giustifica, sono imposti oneri di servizio pubblico con tariffe massime nei periodi di maggiore domanda, ai sensi degli articoli 16 e 17 del regolamento (CE) n. 1008/2008 e dell'articolo 36 della legge 17 maggio 1999, n. 144, d'intesa con la Regione siciliana. In alternativa, ai passeggeri residenti in Sicilia può essere riconosciuto un contributo sul prezzo del biglietto, senza distinzione di nazionalità, notificato alla Commissione europea come aiuto a carattere sociale.
>
> **Art. 6 (Tempi di accesso).** L'ISTAT e il Ministero delle infrastrutture e dei trasporti pubblicano ogni anno, per comune, il tempo di accesso con il trasporto pubblico al presidio ospedaliero, alla scuola secondaria superiore e alla stazione più vicini.
>
> **Art. 7 (Copertura finanziaria).** Agli oneri, pari a [PIENA: 0,05 miliardi per il 2027, 0,40 miliardi per il 2028, 0,45 miliardi annui dal 2029] si provvede mediante riduzione delle autorizzazioni di spesa indicate, per capitolo e per anno, nell'allegato. Agli oneri dell'articolo 3 si provvede con le risorse dei programmi della politica di coesione 2021-2027.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; mappa dei comuni senza servizio minimo; piano dei treni da rinnovare con le Regioni | MIT, MEF, Regioni, ISTAT |
| 12 mesi | Costo standard del servizio minimo e indicatori di fabbisogno; primo riparto nuovo del Fondo; sconto sull'abbonamento attivo sulla piattaforma INPS | MIT, Conferenza unificata, INPS |
| Fine legislatura | Servizio minimo in tutti i comuni interessati; treni nuovi in esercizio; valutazione: uso del trasporto pubblico, famiglie senza auto raggiunte, tempi di accesso | Regioni, aziende di trasporto, valutatore indipendente |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Comuni periferici e ultraperiferici con un collegamento al giorno verso il polo | da rilevare (2026) | 70% | 100% |
| Capoluoghi con meno di 1.000 posti-km per abitante | 19 (2024) | 14 | 8 |
| Giovani a rischio di povertà che arrivano a scuola o al lavoro in meno di un'ora senza auto | 65% (2024) | 70% | 75% |
| Età media dei treni delle ferrovie ex concesse più vecchie | 24-38 anni (2025) | 20 anni | 15 anni |

**Rischi e mitigazione.**
- **Corse vuote nei comuni piccoli:** si usa il servizio a chiamata dove la domanda è bassa, e il costo standard premia chi organizza meglio.
- **Il nuovo riparto toglie risorse a qualcuno:** la metà sui costi standard spinge l'efficienza, la metà sul bisogno protegge il Sud, e nessuna regione perde più del 2% l'anno.
- **Sconto in comuni senza servizio, che non serve a nessuno:** lo sconto vale solo dove il servizio supera la soglia minima.
- **Treni comprati ma non messi in esercizio:** il piano lega i fondi ai contratti di servizio e alla manutenzione.
*Controllo giuridico del 4 dicembre 2026: compatibile con condizioni; servono l'intesa con le Regioni sul costo standard, sul riparto del Fondo e sui treni, e la modifica dei programmi di coesione. Il servizio minimo è un livello essenziale, quindi lo Stato lo finanzia per intero e, se il fondo non basta, parte dai comuni più isolati; il riparto modifica sia il decreto del 2012 sia quello del 2017. Lo sconto sull'abbonamento lo paga lo Stato alle aziende; chi non può usare la detrazione riceve un rimborso. Le tariffe massime sui voli valgono solo sulle rotte dove servono, con le regole europee, oppure si dà un contributo ai residenti autorizzato da Bruxelles. La copertura non usa le auto aziendali, già usate dalla copertura SAD05. Le correzioni sono recepite.*

---

## 04-P13 — Strade che non uccidono e mezzi per tutti: 30 all'ora dove si vive, multe giuste, uscire di casa a ogni età e con ogni disabilità, tornare a casa la sera

*Aggiunta il 4 dicembre 2026 dopo la ricerca sull'equità dei trasporti (`benchmark/trasporti_equita.md`, con `benchmark/trasporti_gruppi.md`, `trasporti_territori.md`, `trasporti_redditi.md`; dati `dati/serie/04e_*`, `04f_*`, `04g_*`). Scelte politiche di chi guida il progetto: 30 all'ora come regola sulle strade locali dei centri abitati; multe legate al reddito solo per le infrazioni gravi, a parità di incassi totali. Le altre misure aiutano chi oggi resta in casa: anziani, persone con disabilità, donne di sera, braccianti, bambini davanti a scuola.*

**Problema in un dato.**
- **Strade.** Nel 2025 sulle strade sono morte 2.868 persone. L'Italia è ventesima su 27 nella UE: 48,7 morti per milione di abitanti, contro 43,4. Pedoni, ciclisti e chi va su due ruote sono il 53,3% dei morti; i ciclisti morti sono saliti a 228 (+23%). Rispetto al 2019 i morti sono scesi solo del 4%, contro l'obiettivo europeo di −50% al 2030 (ISTAT-ACI, Eurostat).
- **Anziani a piedi.** Nel 2024 il 61% dei pedoni morti aveva più di 65 anni. Per milione di over 65 i pedoni morti sono 19,9 in Italia, 12,8 in Germania e 9,0 nei Paesi Bassi. Il 9,8% degli over 65 dice di non riuscire a uscire di casa, contro il 4,4% nella UE; tra le donne anziane il 13,2% (ISTAT, Eurostat).
- **Disabilità.** L'80% delle persone con limitazioni non usa mai il trasporto pubblico (UE 57%). Le stazioni RFI accessibili sono 678, circa il 32%, e solo 457 si usano senza assistenza (RFI, Eurostat).
- **Sera.** Il 19,5% delle donne non esce di sera per paura, contro il 5,3% degli uomini (ISTAT). Chi non usa il trasporto pubblico per paura è il doppio della media UE.
- **Regole.** Nel 2025 le multe per comportamento sono calate del 13,3%. Le multe sono uguali per tutti, quindi pesano molto di più su chi guadagna poco. A Bologna, con il limite di 30 all'ora, i morti sono scesi da 39 a 22 in due anni (dato di stampa, da verificare sull'originale).

**Soluzione.** Cinque interventi: 30 all'ora dove si vive, multe giuste e controlli dove si muore, viaggiare con una disabilità, uscire di casa da anziani, tornare a casa la sera e andare a scuola e al lavoro in sicurezza.
1. **30 all'ora dove si vive.**
   - Nei centri abitati il limite diventa 30 all'ora sulle strade locali e residenziali. Sulle strade di quartiere e di scorrimento resta 50 all'ora, che il Comune può ridurre.
   - Ogni Comune sopra i 30.000 abitanti pubblica ogni anno dove muoiono pedoni e ciclisti e lì fa attraversamenti rialzati, marciapiedi e illuminazione, con la quota delle multe già vincolata per legge alla sicurezza stradale.
   - Davanti alle scuole primarie e medie la strada si può chiudere al traffico all'entrata e all'uscita con una procedura semplice.
2. **Multe giuste e controlli dove si muore.**
   - Per le infrazioni gravi (velocità oltre 40 all'ora sopra il limite, guida con il telefono ripetuta, semaforo rosso) la multa si calcola in «quote giornaliere», con regole scritte nella legge: il numero di quote dipende dalla gravità, il valore della quota è un trecentosessantacinquesimo del reddito dichiarato, tra la multa minima di oggi e dieci volte tanto. Le infrazioni lievi restano a importo fisso.
   - L'Agenzia delle entrate comunica solo la fascia di reddito, sentito il Garante della privacy. Chi non ha redditi dichiarati paga il minimo, e la fascia si può contestare nel ricorso.
   - Chi ha redditi bassi paga come oggi, chi ha redditi alti paga di più. Ogni anno il Ministero verifica gli incassi totali: se crescono, le quote si riducono.
   - Gli autovelox fissi si mettono solo dove i dati mostrano incidenti, con un elenco pubblico. Gli incassi vanno in un conto separato del Comune e si spendono per la sicurezza delle strade, con un rendiconto pubblico.
3. **Viaggiare con una disabilità.**
   - Assistenza in stazione con un preavviso massimo di 12 ore (oggi 24) e senza preavviso nelle stazioni più frequentate.
   - Le stazioni usabili in autonomia salgono da 457 a 700, dentro il contratto di programma di RFI.
   - Il contrassegno per la sosta vale in tutta Europa, come chiede la direttiva europea, e su richiesta si ha anche in versione digitale.
   - Il trasporto scolastico degli alunni con disabilità entra tra i livelli essenziali, con un costo standard finanziato dallo Stato.
4. **Uscire di casa da anziani.**
   - Gli over 75 senza auto e le persone con disabilità grave con ISEE basso hanno un budget annuo per il trasporto a chiamata e il taxi sociale, per andare dal medico, a fare la spesa e ai servizi.
   - Chi dopo i 75 anni restituisce la patente riceve tre anni di trasporto pubblico gratuito.
5. **Tornare a casa la sera, arrivare al lavoro.**
   - Sulle corse serali e notturne degli autobus chiunque può chiedere di scendere tra due fermate; l'autista lo consente dove non è pericoloso.
   - Le fermate e le stazioni più usate di sera vengono controllate per luce, visibilità e presidio, insieme alle persone che le usano.
   - Nelle città metropolitane c'è almeno una rete notturna verso ospedali, poli logistici e zone industriali, utile anche a chi lavora di notte.
   - Nei 10 distretti agricoli con più lavoro stagionale c'è una navetta gratuita dai paesi ai campi, prenotata dalle imprese in regola, contro il trasporto dei caporali.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | Tutti e cinque gli interventi | 0,05 / 0,30 / 0,40 → 0,40 (2029) | 1 | RIALLOCAZIONE 0,40 |
| ESSENZIALE | Regole su velocità, multe e autovelox; disabilità; trasporto a chiamata solo per le persone con disabilità grave e gli over 80 con ISEE fino a 15.000 euro; strade scolastiche; senza rete notturna e navette | 0,03 / 0,14 / 0,17 → 0,17 (2029) | 0,6 | RIALLOCAZIONE 0,17 |
| **ZERO** | Solo regole: 30 all'ora, multe giuste, autovelox dove si muore, preavviso di 12 ore in stazione, contrassegno digitale, discesa tra due fermate, chiusura delle strade scolastiche | 0,015 / 0,015 / 0,015 → 0,015 | 0,4 | RIALLOCAZIONE 0,015 |

**Costi stimati da GovernAI:**
- 30 all'ora: le opere si pagano con la quota delle multe già vincolata per legge (circa 1,8 miliardi l'anno di incassi dei Comuni); un fondo di avvio di 0,03 miliardi per i Comuni sotto i 30.000 abitanti. [Stima] Circa 150 morti in meno l'anno;
- multe legate al reddito: 0,01-0,02 miliardi per il collegamento con l'Agenzia delle entrate; incassi totali invariati;
- disabilità: 0,06-0,10 miliardi l'anno; gli investimenti nelle stazioni sono nel contratto di programma di RFI;
- trasporto a chiamata e taxi sociale: 0,15-0,30 miliardi nella piena (200.000-300.000 persone per 700-1.000 euro l'anno), circa 0,08 nella essenziale;
- sera sicura e reti notturne: 0,05-0,08 miliardi; navette per i braccianti: 0,02-0,04 miliardi, anche con i fondi europei per l'inclusione.

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 2, 3, 16 e 32 della Costituzione e della Convenzione delle Nazioni Unite sui diritti delle persone con disabilità, la presente legge riduce i morti e i feriti sulle strade, in particolare tra pedoni, ciclisti e anziani, e garantisce la possibilità di muoversi alle persone che oggi ne sono escluse.
>
> **Art. 2 (Limiti di velocità nei centri abitati).** 1. All'articolo 142, comma 1, del decreto legislativo 30 aprile 1992, n. 285, è aggiunto, in fine, il seguente periodo: "Nei centri abitati, sulle strade urbane locali di cui all'articolo 2, comma 2, lettera F, il limite massimo di velocità è di 30 km/h; sulle strade urbane di quartiere e di scorrimento il limite resta di 50 km/h e può essere ridotto dall'ente proprietario con provvedimento motivato in base alla funzione della strada e ai dati sugli incidenti." La disposizione è coordinata con le modifiche introdotte dalla legge 25 novembre 2024, n. 177. 2. I Comuni con più di 30.000 abitanti pubblicano ogni anno la mappa degli incidenti con pedoni e ciclisti e il programma degli interventi, finanziato con la quota dei proventi di cui all'articolo 208 del decreto legislativo n. 285 del 1992. 3. È istituito un fondo di 30 milioni di euro annui per tre anni per gli interventi dei Comuni con meno di 30.000 abitanti. 4. All'articolo 7, comma 11-bis, del decreto legislativo n. 285 del 1992, è previsto che nelle zone scolastiche davanti alle scuole primarie e secondarie di primo grado il Comune possa vietare la circolazione dei veicoli a motore negli orari di ingresso e di uscita, salvi i veicoli autorizzati.
>
> **Art. 3 (Sanzioni proporzionate).** 1. Per le violazioni di cui agli articoli 142, comma 9, 146, comma 3, e 173, comma 3-bis, del decreto legislativo n. 285 del 1992, nei casi di reiterazione [verificare i riferimenti dopo la legge n. 177 del 2024], la sanzione amministrativa pecuniaria è determinata in quote giornaliere. Il numero di quote è stabilito dalla tabella allegata in base alla gravità; il valore della quota è pari a un trecentosessantacinquesimo del reddito complessivo dell'ultima dichiarazione, con un minimo pari alla sanzione minima prevista per la violazione e un massimo pari a dieci volte tale sanzione. 2. Il valore della quota è comunicato dall'Agenzia delle entrate all'organo accertatore come fascia di importo, senza altri dati, con le modalità stabilite con provvedimento del direttore dell'Agenzia, sentito il Garante per la protezione dei dati personali. In mancanza di dati si applica il minimo; il trasgressore può contestare la fascia nel ricorso. Il pagamento in misura ridotta di cui all'articolo 202 è pari al numero di quote moltiplicato per il valore della quota, ridotto del 30 per cento se il pagamento avviene entro cinque giorni. 3. Il Ministro delle infrastrutture e dei trasporti, sentito il Ministro dell'economia e delle finanze, verifica ogni anno che il gettito complessivo delle violazioni del comma 1 non aumenti e, se aumenta, propone la riduzione dei coefficienti della tabella. 3. Gli impianti fissi di controllo della velocità sono installati nei tratti individuati in base ai dati sugli incidenti e indicati in un elenco pubblico; i relativi proventi sono destinati ai sensi dell'articolo 142, commi 12-bis e 12-ter, del decreto legislativo n. 285 del 1992, sono iscritti in un capitolo separato del bilancio comunale e sono rendicontati pubblicamente ogni anno; restano ferme le disposizioni sulla collocazione dei dispositivi di controllo.
>
> **Art. 4 (Persone con disabilità).** 1. Fermo il regolamento (UE) 2021/782, il gestore delle stazioni ferroviarie presta l'assistenza alle persone con disabilità o a mobilità ridotta che l'hanno richiesta almeno 12 ore prima della partenza; nelle stazioni con frequentazione superiore alla soglia stabilita dall'Autorità di regolazione dei trasporti l'assistenza è prestata senza preavviso. 2. Il contratto di programma con il gestore della rete indica il numero di stazioni accessibili in autonomia da raggiungere entro il 2031. 3. Il contrassegno per la sosta delle persone con disabilità è rilasciato in formato fisico secondo la direttiva (UE) 2024/2841 e, su richiesta, anche in formato digitale. 4. Il trasporto scolastico degli alunni con disabilità costituisce livello essenziale delle prestazioni, con costo standard definito previa intesa in Conferenza unificata.
>
> **Art. 5 (Mobilità degli anziani e delle persone con disabilità grave).** 1. Alle persone con più di [PIENA: 75; ESSENZIALE: 80] anni senza autoveicolo e alle persone con disabilità grave, con ISEE non superiore a [PIENA: 25.000; ESSENZIALE: 15.000] euro, è riconosciuto un budget annuo per servizi di trasporto a chiamata e taxi sociale, gestito dagli ambiti territoriali sociali. 2. [PIENA] Chi, dopo il compimento dei 75 anni, rinuncia alla patente di guida ha diritto a tre anni di abbonamento gratuito ai servizi di trasporto pubblico locale.
>
> **Art. 6 (Sicurezza e lavoro).** [PIENA] 1. In deroga agli articoli 157 e 158 del decreto legislativo n. 285 del 1992, sulle corse serali e notturne del trasporto pubblico su gomma il conducente può consentire, su richiesta, la discesa tra due fermate nei punti in cui la fermata non crea pericolo, secondo le regole stabilite dall'ente affidante. 2. Le città metropolitane assicurano una rete notturna minima verso ospedali, poli logistici e aree industriali. 3. Nei distretti agricoli individuati dal piano triennale contro lo sfruttamento lavorativo le Regioni organizzano servizi di trasporto gratuito dei lavoratori stagionali, anche con le risorse dei fondi europei.
>
> **Art. 7 (Copertura finanziaria).** Agli oneri, pari a [PIENA: 50 milioni per il 2027, 0,30 miliardi per il 2028 e 0,40 miliardi annui dal 2029] si provvede mediante riduzione delle autorizzazioni di spesa indicate, per capitolo e per anno, nell'allegato.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; decreto sulle infrazioni gravi e sulle quote giornaliere; mappe degli incidenti nei Comuni sopra 30.000 abitanti | MIT, Ministero dell'interno, Agenzia delle entrate, ANCI |
| 12 mesi | 30 all'ora in vigore con le delibere dei Comuni sulle strade di scorrimento; primi interventi sugli attraversamenti; budget di trasporto a chiamata negli ambiti sociali; preavviso di 12 ore in stazione | Comuni, RFI, ambiti sociali, Regioni |
| Fine legislatura | Valutazione: morti e feriti per tipo di utente e per età, over 65 che non escono di casa, stazioni accessibili, multe per reddito | ISTAT, ACI, ART, valutatore indipendente |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Morti sulle strade | 2.868 (2025) | 2.400 | 2.000 |
| Pedoni over 65 morti per milione di over 65 | 19,9 (2024) | 16 | 13 |
| Over 65 che non riescono a uscire di casa | 9,8% (2025) | 8,5% | 7% |
| Stazioni usabili in autonomia | 457 (2026) | 580 | 700 |

**Rischi e mitigazione.**
- **Traffico più lento e proteste:** il Comune tiene 50 all'ora sulle strade di scorrimento; i 30 all'ora valgono sulle strade dove si vive, come in molte città europee.
- **Multe legate al reddito difficili da calcolare o da aggirare:** si usa la fascia di reddito che l'Agenzia delle entrate conosce già, con un minimo e un massimo scritti nella legge; le infrazioni lievi restano fisse.
- **Autovelox usati per fare cassa:** solo dove si muore, con elenco pubblico e incassi spesi per la sicurezza delle strade.
- **Budget per il trasporto a chiamata usato male:** prenotazioni tracciate e controlli a campione da parte degli ambiti sociali.
*Controllo giuridico del 4 dicembre 2026: compatibile con condizioni; serve l'intesa con le Regioni sui livelli essenziali del trasporto scolastico e del taxi sociale. Il limite di 30 all'ora è scritto nel Codice della strada per le strade urbane locali, coordinato con la riforma del 2024. Le multe legate al reddito hanno infrazioni, quote e limiti scritti nella legge, l'Agenzia delle entrate comunica solo la fascia, e chi non ha redditi paga il minimo. Il contrassegno digitale si aggiunge a quello fisico; la discesa tra due fermate è una deroga espressa al Codice, decisa dall'autista. Le correzioni sono recepite.*

---

## 04-P14 — Case che restano: un fondo che presta per costruire affitti a costo, il 30% alle famiglie in graduatoria, terreni pubblici gratis e una quota del 20% nei grandi cantieri delle città care

*Aggiunta il 6 dicembre 2026 dopo la ricerca sulle case sociali di ieri e di oggi (`benchmark/casa_social_housing.md`). Le proposte sulla casa già nel programma recuperano gli alloggi popolari vuoti (04-P2), aiutano a pagare l'affitto (04-P10) e aprono le porte chiuse (04-P11), ma nessuna costruisce case nuove in affitto. Scelte di chi guida il progetto il 6 dicembre 2026: un fondo rotativo come in Austria; alloggi misti con una quota per chi è in graduatoria; nessuna entrata vincolata, si paga con le coperture generali del programma; terreni ed edifici pubblici gratis e una quota del 20% nei grandi interventi privati nelle città care.*

**Problema in un dato.**
- **Poche case sociali.** In Italia le case in affitto sociale sono circa il 2,4% di tutte le abitazioni, contro l'8% della media UE e oltre il 20% in Austria, Danimarca e Paesi Bassi (OCSE, Affordable Housing Database). Le famiglie in graduatoria per una casa popolare sono oltre 650.000 (Federcasa).
- **Si è smesso di costruire.** Il Piano INA-Casa (legge 43 del 1949) e la GESCAL (legge 60 del 1963), pagati con un contributo su ogni busta paga, hanno costruito circa 800.000 alloggi tra il 1951 e il 1970. Finiti quei contributi nel 1998, la produzione si è quasi fermata: nel 2023 gli enti Federcasa hanno finito 1.147 alloggi nuovi, e dal 1993 ne sono stati venduti oltre 210.000.
- **L'ultimo piano ha fatto poco.** Il sistema di fondi immobiliari del Piano casa 2008 (FIA, 2 miliardi) ha realizzato in 16 anni circa 12.000 alloggi sociali e 5.500 posti letto, il 73% degli investimenti al Nord, con canoni per la fascia media.
- **Lo Stato spende poco per costruire case:** circa lo 0,08% del PIL l'anno prima dei bonus edilizi (2015-2019), contro lo 0,2% della media UE (Eurostat, COFOG 06.1).

**Soluzione.** Lo Stato non costruisce da solo e non regala le case: presta a lungo e a poco, come fanno i paesi che costruiscono di più. Cinque interventi.
1. **Un fondo che presta e si ricostituisce.** Presso la Cassa depositi e prestiti nasce il Fondo nazionale per la casa a canone di costo, alimentato dal risparmio postale. Presta fino al 40% del costo di alloggi nuovi o recuperati da edifici vuoti, per 35-40 anni. Lo Stato paga la differenza di interessi, così chi costruisce paga circa l'1%. Le rate restituite tornano nel fondo e finanziano altri alloggi.
2. **Chi può costruire.** Solo soggetti che non lavorano per il profitto: enti per la casa pubblica, cooperative a proprietà indivisa, fondazioni e società a profitto limitato iscritte in un albo pubblico. Gli utili distribuiti hanno un tetto; il resto si reinveste nelle case.
3. **Affitto pari al costo, per sempre.** Il canone copre solo rata, manutenzione e gestione, con un tetto al canone concordato della zona. Gli alloggi restano in affitto sociale per almeno 50 anni e non si vendono sul mercato: possono passare solo a un altro soggetto a profitto limitato, con lo stesso vincolo. Quando il prestito è restituito, il canone scende.
4. **Case miste, con il 30% a chi è in graduatoria.** Almeno il 30% degli alloggi di ogni intervento va alle famiglie nelle graduatorie delle case popolari. Per queste case lo Stato dà in più un contributo a fondo perduto del 25% del costo, così il canone scende; il contributo all'affitto di 04-P10 aiuta a pagare il resto. Il resto degli alloggi va alla fascia media: giovani, lavoratori e famiglie che guadagnano troppo per la casa popolare e troppo poco per il mercato.
5. **Terreni gratis e una quota nei grandi cantieri.** Terreni ed edifici pubblici inutilizzati dello Stato, delle Regioni e dei Comuni si danno gratis in diritto di superficie per 99 anni a chi costruisce case a canone di costo. Nei Comuni ad alta tensione abitativa ogni grande intervento privato di nuove abitazioni riserva almeno il 20% della superficie ad affitto a canone concordato o sociale, per almeno 30 anni.

| Variante | Contenuto | Costo 2027/28/29 → regime | Intensità | Coperture |
|---|---|---|---|---|
| PIENA | 10.000 alloggi l'anno dal 2029 (2.000 nel 2027, 6.000 nel 2028), cinque interventi | 0,03 / 0,10 / 0,19 → 0,30 (2033) | 1 | SPESE_FISCALI 0,25; RIALLOCAZIONE 0,05 |
| ESSENZIALE | 5.000 alloggi l'anno dal 2029, stesse regole | 0,015 / 0,05 / 0,10 → 0,15 (2033) | 0,5 | SPESE_FISCALI 0,12; RIALLOCAZIONE 0,03 |
| PILOTA | 1.500 alloggi l'anno in 10 città care, stesse regole, con valutazione nel 2030 | 0,005 / 0,015 / 0,03 → 0,045 (2033) | 0,15 | RIALLOCAZIONE 0,045 |
| ZERO | Solo regole: terreni ed edifici pubblici gratis in diritto di superficie, quota del 20% nei grandi interventi, albo dei soggetti a profitto limitato, definizione di alloggio sociale aggiornata alle nuove regole UE, divieto di vendita degli alloggi costruiti con soldi pubblici, registro pubblico | 0,005 / 0,005 / 0,005 → 0,005 | 0,2 | RIALLOCAZIONE 0,005 |

**Costi stimati da GovernAI** (ipotesi: alloggio di 70 m² da 200.000 euro su terreno pubblico, prestito del 40%, cioè 80.000 euro, all'1% invece del 4%):
- **differenza di interessi pagata dallo Stato:** circa il 3% dei prestiti in essere. Nella versione piena i prestiti nuovi agevolati sono al massimo 0,8 miliardi l'anno e solo fino al 2036; dopo, il fondo presta soltanto le rate che rientrano. Così i prestiti in essere si fermano a circa 7 miliardi e la differenza di interessi a circa 0,21 miliardi l'anno. Senza questo limite crescerebbe per quarant'anni, fino a 0,4-0,5 miliardi;
- **contributo a fondo perduto per il 30% delle case:** 50.000 euro ad alloggio, 0,15 miliardi l'anno nella versione piena fino al 2036, poi circa 0,04 sugli alloggi finanziati con le rate che rientrano;
- **totale della versione piena:** 0,30 miliardi l'anno nel 2033, al massimo circa 0,36 nel 2036, poi circa 0,25 l'anno fino alla fine dei contributi. L'articolo 7 scrive l'onere anno per anno. Il valore del costo «a regime» del programma è quello del 2033;
- **prestiti:** circa 0,8 miliardi l'anno nella versione piena. Li fa la Cassa depositi e prestiti con il risparmio postale. Se, come oggi, la Cassa resta fuori dal perimetro delle amministrazioni pubbliche, i prestiti non entrano nel debito pubblico (da verificare con ISTAT ed Eurostat);
- **terreni e quota del 20%:** nessuna spesa. Lo Stato e i Comuni rinunciano a vendere i terreni; i costruttori hanno un margine più basso sulla parte riservata.

Il canone risultante [Stima]: circa 700-870 euro al mese per un alloggio nuovo di 70 m² nelle grandi città, contro circa 950 euro sul mercato a Roma e 1.200 a Milano; circa 450-550 euro per le case del 30% con il contributo a fondo perduto, prima del contributo all'affitto di 04-P10.

**Articolato normativo essenziale** (disegno di legge collegato alla manovra)

> **Art. 1 (Finalità).** In attuazione degli articoli 3, 42, 47 e 117, secondo comma, lettere l) e m), e terzo comma, della Costituzione, la presente legge aumenta l'offerta di abitazioni in locazione a canone sostenibile, stabilmente destinate a tale uso, e ne detta i principi fondamentali in materia di governo del territorio.
>
> **Art. 2 (Fondo nazionale per la casa a canone di costo).** 1. È istituito presso la Cassa depositi e prestiti S.p.A., nell'ambito della gestione separata di cui all'articolo 5, comma 8, del decreto-legge 30 settembre 2003, n. 269, e ai sensi del comma 7, lettera a), del medesimo articolo, il Fondo nazionale per la casa a canone di costo, a carattere rotativo, che concede finanziamenti di durata fino a quarant'anni per la costruzione o il recupero di abitazioni destinate alla locazione a canone di costo, fino al [40] per cento del costo dell'intervento. I rapporti sono regolati da una convenzione tra il Ministero dell'economia e delle finanze, il Ministero delle infrastrutture e dei trasporti e la Cassa. 2. Lo Stato corrisponde un contributo in conto interessi pari alla differenza tra il tasso applicato dalla Cassa e il tasso dell'[1] per cento, per i finanziamenti concessi entro il 31 dicembre 2036 e nel limite di un volume di nuovi finanziamenti agevolati di [0,8] miliardi di euro annui. Il rischio di credito resta a carico della Cassa; lo Stato non presta garanzia sui finanziamenti. 3. Le somme restituite sono destinate a nuovi finanziamenti, anche dopo il 2036, nel limite del contributo complessivo autorizzato. 4. I criteri di concessione e il riparto territoriale sono stabiliti con decreto del Ministro delle infrastrutture e dei trasporti, di concerto con il Ministro dell'economia e delle finanze, previa intesa in Conferenza unificata; premiano il costo per metro quadro più basso, l'efficienza energetica, il recupero di edifici esistenti e la localizzazione nei Comuni ad alta tensione abitativa, e assicurano una riserva non inferiore al [30] per cento delle risorse per le regioni del Mezzogiorno, coordinata con l'articolo 7-bis del decreto-legge 29 dicembre 2016, n. 243.
>
> **Art. 3 (Soggetti a profitto limitato).** 1. Possono accedere al Fondo gli enti gestori dell'edilizia residenziale pubblica, con contabilità separata per l'attività finanziata, le cooperative edilizie a proprietà indivisa, le fondazioni, le imprese sociali di cui al decreto legislativo 3 luglio 2017, n. 112, e le società, anche costituite in un altro Stato membro dell'Unione europea con statuto equivalente, iscritte nell'albo nazionale dei soggetti dell'abitare a profitto limitato, istituito presso il Ministero delle infrastrutture e dei trasporti. 2. Per l'iscrizione lo statuto prevede: utili distribuiti entro il limite di un utile ragionevole ai sensi dell'articolo 6 della decisione (UE) 2025/2630 e, per le cooperative, nei limiti dell'articolo 2514 del codice civile; reinvestimento degli altri utili nell'attività abitativa; devoluzione del patrimonio, in caso di scioglimento, ad altro soggetto iscritto; bilancio separato e pubblicato.
>
> **Art. 4 (Canone di costo, vincolo e servizio di interesse economico generale).** 1. Il canone delle abitazioni finanziate copre il rimborso dei finanziamenti, gli oneri di gestione e manutenzione e una remunerazione del capitale proprio entro il limite dell'articolo 3, e non supera il canone concordato di cui all'articolo 2, comma 3, della legge 9 dicembre 1998, n. 431. Estinto il finanziamento, il canone è ridotto in misura corrispondente. 2. Le abitazioni restano destinate alla locazione a canone di costo per almeno cinquant'anni. Possono essere trasferite, anche in sede di esecuzione forzata, solo a soggetti iscritti nell'albo, e il vincolo segue l'immobile; il vincolo è trascritto nei registri immobiliari a cura del beneficiario. Alle abitazioni non si applicano la legge 24 dicembre 1993, n. 560, e l'articolo 5 del decreto-legge n. 66 del 2026. 3. Almeno il [30] per cento delle abitazioni di ogni intervento è assegnato a nuclei collocati nelle graduatorie dell'edilizia residenziale pubblica, secondo criteri definiti con intesa in Conferenza unificata, senza requisiti di durata della residenza né di cittadinanza ulteriori a quelli previsti per l'accesso all'edilizia residenziale pubblica; il canone di tali abitazioni è fissato dalla Regione entro il canone di costo ridotto per effetto del contributo. Per tali abitazioni è concesso un contributo in conto capitale pari al [25] per cento del costo. 4. La convenzione di finanziamento costituisce atto di incarico ai sensi dell'articolo 4 della decisione (UE) 2025/2630 della Commissione, con durata motivata dal periodo di ammortamento, verifica almeno ogni cinque anni e recupero dell'eventuale sovracompensazione. Le abitazioni di cui al comma 3 rientrano nell'edilizia sociale di cui all'articolo 2, paragrafo 1, lettera d), della decisione; le altre nell'edilizia accessibile di cui alla lettera e). Entro un anno il decreto del Ministro delle infrastrutture e dei trasporti 22 aprile 2008 è aggiornato alla decisione.
>
> **Art. 5 (Terreni ed edifici pubblici).** 1. Lo Stato, le Regioni, gli enti locali e gli enti pubblici possono concedere in diritto di superficie, per non più di novantanove anni e senza corrispettivo, aree ed edifici del patrimonio disponibile, o trasferiti al patrimonio disponibile, non utilizzati, ai soggetti di cui all'articolo 3 per la realizzazione di abitazioni a canone di costo, con procedura pubblica, trasparente e comparativa. Restano ferme le disposizioni del decreto legislativo 22 gennaio 2004, n. 42. 2. Il valore stimato del diritto concesso è indicato nell'atto e considerato ai fini della compensazione di cui all'articolo 4. Se il vincolo non è rispettato, il diritto si estingue e il bene torna all'ente. 3. Gli immobili individuati dalla ricognizione degli immobili pubblici disponibili per uso abitativo sono pubblicati in un elenco aperto aggiornato ogni anno.
>
> **Art. 6 (Quota negli interventi privati).** 1. Costituisce principio fondamentale in materia di governo del territorio che, nei Comuni ad alta tensione abitativa individuati con elenco aggiornato sentita la Conferenza unificata, i piani attuativi e i permessi di costruire convenzionati ai sensi dell'articolo 28-bis del decreto del Presidente della Repubblica 6 giugno 2001, n. 380, presentati dopo l'entrata in vigore della presente legge e relativi a interventi di nuova costruzione o di ristrutturazione urbanistica con destinazione residenziale superiore a [5.000] metri quadri, riservino una quota della superficie residenziale, di norma pari al [20] per cento, a locazione a canone concordato o a canone di costo per almeno trent'anni. 2. La quota può essere assolta anche con la cessione degli alloggi a prezzo convenzionato ai sensi degli articoli 17 e 18 del medesimo decreto ai soggetti di cui all'articolo 3, con la cessione di aree o, in via residuale, con la monetizzazione destinata alla casa a canone di costo. 3. La convenzione può prevedere una riduzione degli oneri di urbanizzazione a carico del Comune per la parte riservata, come compensazione di servizio di interesse economico generale o nei limiti degli aiuti de minimis. 4. Le Regioni possono modulare la quota con motivazione, in relazione al fabbisogno abitativo.
>
> **Art. 7 (Copertura finanziaria).** Agli oneri derivanti dai contributi di cui agli articoli 2, comma 2, e 4, comma 3, pari a [30] milioni per il 2027, [100] per il 2028, [190] per il 2029, [230] per il 2030, [240] per il 2031, [270] per il 2032, [300] per il 2033, [320] per il 2034, [340] per il 2035, [360] per il 2036 e, dal 2037, nel limite di [250] milioni annui fino all'estinzione dei contributi, si provvede mediante corrispondente riduzione dell'accantonamento del fondo speciale di parte corrente di cui all'articolo 18 della legge 31 dicembre 2009, n. 196, relativo al Ministero dell'economia e delle finanze, alimentato con le misure di riordino delle spese fiscali indicate nell'allegato, e mediante riduzione delle autorizzazioni di spesa per il funzionamento dei ministeri indicate, per capitolo e per anno, nell'allegato.

**Cronoprogramma**

| Fase | Cosa | Chi |
|---|---|---|
| Primi 100 giorni | Ddl collegato; convenzione con la Cassa depositi e prestiti; albo dei soggetti a profitto limitato; elenco aperto degli immobili pubblici disponibili; decreto che aggiorna la definizione di alloggio sociale | Ministero delle infrastrutture, MEF, Cassa depositi e prestiti, Agenzia del demanio |
| 12 mesi | Primo bando del Fondo; primi terreni assegnati; intesa sulle quote per le graduatorie; quota del 20% nei nuovi piani attuativi delle città care | Regioni, Comuni, enti gestori, cooperative |
| Fine legislatura | Circa 28.000 alloggi finanziati e i primi 8.000 consegnati; valutazione indipendente di costi, canoni e mix sociale | Ministero delle infrastrutture, ISTAT, valutatore indipendente |

**Indicatori**

| KPI | Base | Obiettivo 3 anni (2029) | Obiettivo 5 anni (2031) |
|---|---|---|---|
| Alloggi sociali in affitto nuovi o recuperati da edifici vuoti consegnati in un anno | 1.147 (2023, enti Federcasa) | 2.500 | 8.000 |
| Quota delle case in affitto sociale sul totale | 2,4% (OCSE) | 2,4% | 2,5% (la quota sale piano: servono decenni) |
| Quota degli alloggi finanziati assegnati a famiglie in graduatoria | 0 (2026) | 30% | 30% |
| Canone medio degli alloggi finanziati rispetto al mercato della zona | — | almeno il 25% in meno | almeno il 25% in meno |

**Rischi e mitigazione.**
- **Canoni ancora alti per chi ha poco:** il 30% delle case ha il contributo a fondo perduto e chi è in graduatoria ha anche il contributo all'affitto di 04-P10. Il canone scende quando il prestito è pagato.
- **Gestori deboli al Sud, soldi solo al Nord, come con il FIA:** riserva del 30% delle risorse per il Mezzogiorno e assistenza tecnica agli enti piccoli.
- **Cantieri lenti:** si paga sugli alloggi consegnati, non sui cantieri aperti; si premiano il recupero di edifici vuoti e il costo per metro quadro più basso.
- **Ricorsi contro la quota del 20%:** vale solo nei grandi interventi delle città care, è scritta nella convenzione con riduzione degli oneri e le Regioni possono adattarla.
- **Un governo futuro taglia il contributo sugli interessi:** i prestiti già concessi restano a tasso fisso fino alla fine.
- **Vendite che svuotano il patrimonio, come dopo il 1993:** gli alloggi finanziati non si vendono agli inquilini né sul mercato per almeno 50 anni.
*Controllo giuridico del 6 dicembre 2026: serve un passaggio prima, cioè l'intesa con le Regioni sui criteri e sul riparto del Fondo; fisco e diritto UE compatibili con condizioni. Le correzioni sono recepite negli articoli: convenzione MEF-CDP e rischio di credito alla Cassa senza garanzia dello Stato; limite ai prestiti agevolati nuovi (0,8 miliardi l'anno fino al 2036) e onere scritto anno per anno; utile ragionevole secondo la decisione (UE) 2025/2630, che ha sostituito la decisione 2012/21/UE; albo aperto anche a operatori di altri Stati membri; nessun requisito di residenza o cittadinanza in più; terreni solo dal patrimonio disponibile, con gara e ritorno all'ente; quota del 20% come principio che le Regioni possono modulare, solo per i progetti nuovi e con alternative. Da verificare: classificazione statistica degli enti per la casa pubblica e trattamento Eurostat del Fondo.*
