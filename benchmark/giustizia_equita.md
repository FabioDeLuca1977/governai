# Una giustizia più equa: dove abiti, quanto guadagni, chi sei

*Ricerca del 29 novembre 2026, chiesta da chi guida il progetto («un'analisi della giustizia e delle azioni per renderla più equa»). Bozza scritta da agenti AI, non rivista da una persona. Tre approfondimenti con tutte le fonti: `benchmark/giustizia_territori.md`, `benchmark/giustizia_accesso.md`, `benchmark/giustizia_carcere.md`. Calcoli: `dati/script/07b_giustizia_territori.py`, `07c_giustizia_accesso.py`, `07d_giustizia_carcere.py`; dati: `dati/serie/07b_*`, `07c_*`, `07d_*`. Legenda: [Fatto] con fonte; [Stima] GovernAI; [Valutazione].*

## In breve

La giustizia italiana è diventata più veloce con il PNRR, ma non più uguale. Pesano tre disuguaglianze.

1. **Dove abiti.** La stessa causa civile dura 315 giorni a Ferrara e quasi 7 anni a Vallo della Lucania. Nel Mezzogiorno dura il 60% in più che nel Centro-Nord, esattamente come nel 2019: il PNRR ha ridotto i tempi ma non il divario. Il Mezzogiorno ha il 53% delle cause pendenti e il 69% di quelle che superano i termini della legge Pinto; in proporzione agli abitanti sono 4,2 volte quelle del Centro-Nord. Dal 2017 lo Stato ha pagato 1,49 miliardi di indennizzi per la lentezza, 207 milioni solo nel 2025. [Fatto; Stima per il rapporto per abitante]
2. **Quanto guadagni.** L'avvocato pagato dallo Stato spetta sotto 13.660 euro di reddito familiare, appena il 3% sopra la soglia di povertà di una persona sola. Nel civile la soglia non cresce con i familiari: una famiglia di quattro persone perde l'aiuto a metà della propria soglia di povertà. Non c'è un aiuto parziale, che esiste in 13 Stati UE: chi sta appena sopra perde tutto. Il contributo per iniziare una causa pesa il 7% su una lite da 1.000 euro e l'1,1% su una da 50.000. Gli avvocati di chi non può pagare aspettano da 1 a 4 anni: la Corte europea dei diritti dell'uomo ha condannato l'Italia nel dicembre 2025. [Fatto]
3. **Chi sei.** In carcere gli stranieri sono il 31% e i residenti stranieri il 9%; tre detenuti su quattro con titolo noto hanno al massimo la licenza media. Gli stranieri sono più spesso in custodia senza condanna definitiva (29% contro 22%) e meno spesso nelle misure di comunità (21% delle persone seguite fuori dal carcere). Il 17,8% delle custodie in carcere chiuse nell'anno finisce con un'assoluzione o con una pena sospesa, cioè senza carcere. [Fatto; il campione comprende solo i procedimenti più rapidi]

## Che cosa fa già il programma

- **07-C1** stabilizza l'Ufficio per il processo e assegna il personale ai tribunali «sopra la mediana» dei tempi: riduce la lentezza, ma non punta in modo esplicito sul divario territoriale.
- **07-C2** porta le pene brevi fuori dal carcere, con case di reinserimento e braccialetti: manca un criterio per chi non ha una casa.
- Nessuna proposta tocca l'accesso alla giustizia per chi ha redditi bassi o medi, né la custodia cautelare.

## Le azioni proposte

| # | Azione | Che cosa cambia | Costo o risparmio l'anno | Dove |
|---|---|---|---|---|
| 1 | **Il personale dove c'è più arretrato** | L'Ufficio per il processo si assegna in base all'arretrato Pinto per abitante, con priorità ai 35 tribunali sopra i 3 anni; obiettivo: Mezzogiorno da 64,7 a 30 cause oltre termine ogni 10.000 abitanti | Nessun costo in più rispetto a 07-C1 | Modifica di 07-C1 |
| 2 | **Squadre di magistrati sui dieci tribunali più in ritardo** | Applicazioni anche a distanza, obiettivi trimestrali pubblici; i dieci tribunali hanno il 41% dell'arretrato | Ogni 10.000 cause chiuse in tempo evitano fino a 20 milioni di indennizzi | Nuova proposta |
| 3 | **Aiuto parziale per il ceto medio** | Tra 1 e 1,5 volte la soglia (fino a circa 20.500 euro) lo Stato paga metà dell'avvocato, a tariffe calmierate | 20-40 milioni solo nel civile, 50-100 con il penale | Nuova proposta |
| 4 | **Soglia che conta la famiglia** | Nel civile la soglia cresce con i familiari, come nel penale, e si aggiorna ogni anno con la soglia di povertà | 15-30 milioni | Nuova proposta |
| 5 | **Avvocati pagati entro 12 mesi** | Capitolo di bilancio separato per il patrocinio, stanziamento iniziale pari alla spesa vera, tempi pubblici | Quasi nullo a regime; una tantum fino a 270 milioni di arretrati | Nuova proposta |
| 6 | **Aiuto anche nella mediazione obbligatoria** | Chi ha diritto all'aiuto lo ottiene in automatico anche in mediazione (oggi 0,6 domande ogni 100 mediazioni) | 4-8 milioni | Nuova proposta |
| 7 | **Una casa per chi può scontare la pena fuori** | Posti in housing sociale e beni confiscati per chi ha diritto a una misura alternativa ma non ha un domicilio | 3.000 posti: da un risparmio di 0,1 mld a un costo di 0,03 mld | Modifica di 07-C2 |
| 8 | **Niente carcere prima del processo quando la pena sarà sospesa** | Applicare davvero l'art. 275, comma 2-bis c.p.p.: motivazione rafforzata, controllo a 30 giorni, braccialetto al posto del carcere | Circa 14 milioni risparmiati; il guadagno vero è di equità | Nuova proposta |
| 9 | **Appelli veloci per chi è detenuto** | Corsia prioritaria e termini più brevi per gli appelli di imputati in carcere (in Italia si aspetta 6 mesi contro 4,2 in Europa) | Circa 75 milioni risparmiati a costo pieno, 13 nel breve periodo | Nuova proposta |
| 10 | **Tutto pubblico, tribunale per tribunale** | Cruscotto trimestrale con tempi, arretrato, organico e indennizzi; esiti di tutte le custodie cautelari e motivi dei rigetti delle riparazioni, anche per cittadinanza | 1-2 milioni | Modifica di 07-C1 |

**Ordine di grandezza complessivo** [Stima]: le azioni di accesso (3-6) costano 40-140 milioni l'anno. Quelle su arretrato e carcere (1, 2, 7-9) sono quasi neutre o fanno risparmiare, tra indennizzi Pinto evitati e giornate di carcere in meno. È poco rispetto ai 425 milioni del patrocinio e ai 3,6 miliardi del sistema penitenziario.

## La lettura ragionata

- **Perché.** Una giustizia lenta in un posto e veloce in un altro, o accessibile a chi può pagare e non a chi sta appena sopra la soglia, viola l'articolo 3 della Costituzione e l'articolo 24 sul diritto di difesa. È anche un costo: lo Stato paga gli indennizzi Pinto e le condanne europee invece di spendere dove serve.
- **Come.** Si spostano le risorse che già esistono verso dove la giustizia è più lenta. Si allarga l'aiuto alle famiglie e al ceto medio con un sistema a scaglioni. Si pagano gli avvocati in tempo. Si fanno rispettare le regole già scritte sulla custodia cautelare. Tutto si misura in pubblico.
- **Che cosa.** Si misurano ogni anno: il divario di durata tra Mezzogiorno e Centro-Nord (oggi 1,60), l'arretrato Pinto per abitante, gli indennizzi pagati, le persone ammesse all'aiuto per fascia di reddito, i tempi di pagamento degli avvocati, la quota di custodie seguite da assoluzione o pena sospesa, i detenuti con diritto a un'alternativa che restano dentro per mancanza di casa.
- **Chi.** Ne beneficiano chi vive nei distretti più lenti (9,9 milioni di persone dove una causa civile dura in media più di 3 anni), le famiglie con redditi bassi e medi, chi è in custodia senza condanna e i contribuenti, che pagano meno indennizzi. Costa ai contribuenti 40-140 milioni l'anno per l'accesso. Decidono il Parlamento e il Governo; attuano il Ministero della giustizia e il CSM; controllano la Corte dei conti e il Garante dei detenuti.

**Griglia oceano blu**
- **Elimina:** il «tutto o niente» della soglia del patrocinio; il carcere prima del processo per chi avrà una pena sospesa.
- **Riduce:** il divario di tempi tra territori, gli indennizzi Pinto, l'attesa degli avvocati d'ufficio, il tempo in carcere in attesa d'appello.
- **Aumenta:** il personale dove c'è più arretrato, l'aiuto alle famiglie e al ceto medio, le alternative al carcere per chi non ha una casa.
- **Crea:** un aiuto parziale a scaglioni e un cruscotto pubblico, tribunale per tribunale, dell'equità della giustizia.

## Le scelte politiche che i dati non decidono [Valutazione]

1. **I tribunali piccoli e cronicamente lenti** (Vallo della Lucania, Lagonegro, Vibo Valentia, Tempio Pausania, Caltagirone, Isernia: lì l'arretrato è il 40-60% delle cause pendenti): accorparli, con più specializzazione e meno sedi, o rafforzarli, con più prossimità.
2. **Quanto restringere la custodia cautelare** per i reati di media gravità, oltre ad applicare le regole che ci sono.
3. **Quanto allargare l'aiuto pagato dallo Stato**: solo nel civile o anche nel penale, fino a 1,5 volte la soglia o oltre.

## Limiti

- Una durata media alta può dipendere da cause più complesse o dalla chiusura di cause vecchie, non solo da inefficienza; mancano i dati sull'organico coperto per tribunale.
- Il «ceto medio schiacciato» è dedotto dai redditi IRPEF individuali, non misurato: non esistono dati italiani su chi rinuncia a una causa per i costi.
- Il confronto tra la soglia del patrocinio e la soglia di povertà è indicativo: la prima è un reddito lordo familiare, la seconda un reddito disponibile equivalente.
- Gli esiti della custodia cautelare riguardano solo i procedimenti chiusi nello stesso anno. Il legame tra cittadinanza e accesso alle alternative è un'ipotesi: il DAP non pubblica i motivi.
- Lo studio sulla recidiva (19% dopo l'affidamento in prova contro 68% dopo il carcere) è del 2007 e confronta gruppi selezionati in modo diverso.
