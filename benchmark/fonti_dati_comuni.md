# Fonti di dati per ogni singolo Comune

Analisi del 19 dicembre 2026. Serve a decidere che cosa aggiungere alla scheda «Il tuo Comune». Completa [fonti_dati_autorevoli.md](fonti_dati_autorevoli.md), che riguarda i dati nazionali.

## 1. In breve

- **I dati per Comune sono molti più di quelli che usiamo.** Bilanci, debito, dipendenti, lavoro, istruzione, scuole, farmacie, case, incidenti e fondi PNRR si possono avere per quasi tutti i 7.896 Comuni.
- **La fonte più comoda** è «A misura di Comune» di Istat: 36 file pronti, quasi tutti con dati comunali, spesso con dieci anni di storia.
- **La fonte più importante che mancava** sono i rendiconti 2025 della Ragioneria (OpenBDAP). Il vecchio catalogo è fermo, ma i file si scaricano da un altro indirizzo.
- **Alcuni numeri ufficiali ingannano.** In almeno 2.131 Comuni l'indicatore «debito per abitante» dice zero, mentre il Comune paga interessi o rate (sezione 4).
- **Alcune cose non le abbiamo trovate per Comune:** povertà, Assegno di inclusione, reati, cause di morte, elenco dei dissesti, programmi dei sindaci.

## 2. Come abbiamo lavorato

Tre ricerche separate (conti e persone; servizi e salute; territorio e fondi) hanno raccolto 124 voci, con alcuni doppioni. Per 97 l'indirizzo è stato interrogato; una risposta, però, non vuol dire che il dato sia utile. Le altre erano bloccate, non trovate o non provate.

Abbiamo posto domande anche a Perplexity. Ha risposto bene a due; poi chiedeva di registrarsi e ci siamo fermati. Le sue indicazioni sono state usate solo come tracce da verificare:

- **giuste:** la pagina OpenBDAP, «A misura di Comune», il Conto annuale, le scuole del Ministero;
- **da correggere:** i file grandi della pagina OpenBDAP indicata si fermano al 2015. I dati 2025 sono altrove.

**Segni nelle tabelle.** ✔ = file aperto e ricontrollato da noi una seconda volta. ○ = aperto in una sola ricerca, da ricontrollare prima dell'uso.

## 3. Le fonti utilizzabili

### Conti del Comune
| Dato | Fonte | Anno | Comuni | |
|---|---|---|---|---|
| Risultato di amministrazione, debiti, spese, patrimonio | [Ragioneria, Schemi di bilancio](https://openbdap.rgs.mef.gov.it/Datasets_FET/Rendiconto/2025/2025_Rendiconto%20-%20Schemi%20di%20bilancio.zip) | 2025 | 7.705 | ✔ |
| Spese rigide, personale, investimenti | [Ragioneria, Piano degli indicatori](https://openbdap.rgs.mef.gov.it/Datasets_FET/Rendiconto/2025/2025_Rendiconto%20-%20Piano%20degli%20indicatori.zip) | 2025 | 7.720 | ✔ |
| Pagamenti, interessi, rate dei prestiti | [SIOPE](https://www.siope.it/documenti/siope2/open/last/SIOPE_USCITE.2025.zip) | 2025 | 7.896 | ✔ |
| Dipendenti comunali | [Conto annuale](https://contoannuale.rgs.mef.gov.it/ext/CSV/2024Tutto.zip) | 2024 | 7.699 | ○ |
| Aliquote dell'addizionale IRPEF | [Dipartimento Finanze](https://www1.finanze.gov.it/finanze2/dipartimentopolitichefiscali/fiscalitalocale/nuova_addcomirpef/download/download.php?anno=2026) | 2026 | 7.897 | ○ |
| Società partecipate | [MEF](https://www.de.mef.gov.it/modules/documenti_it/attivo_patrimonio/partecipazioni_2023/dati_partecipazioni_anno_2023.csv) | 2023 | 7.093 | ○ |

### Persone, lavoro, istruzione, casa
| Dato | Fonte | Anno | Comuni | |
|---|---|---|---|---|
| Occupazione e disoccupazione | [Istat, A misura di Comune](https://www.istat.it/storage/misura-comune/5-Lavoro.xlsx) | 2023 | circa 7.900 | ✔ |
| Diplomati, laureati, giovani fermi | [Istat](https://www.istat.it/storage/misura-comune/4-Istruzione.xlsx) | 2022-2023 | circa 7.900 | ○ |
| Redditi bassi, famiglie con poco lavoro | [Istat](https://www.istat.it/storage/misura-comune/6-Benessere-economico.xlsx) | 2022-2023 | circa 7.900 | ○ |
| Spesa sociale per abitante | [Istat](https://www.istat.it/storage/misura-comune/10b-Servizi-sociali-per-abitante.xlsx) | 2022 | circa 7.900 | ○ |
| Affluenza alle comunali | [Istat](https://www.istat.it/storage/misura-comune/7-Politica-e-istituzioni.xlsx) | 2024 | circa 7.900 | ○ |
| Nascite, morti, arrivi e partenze | [Istat](https://demo.istat.it/data/d7b/Bilancio_demografico_mensile_2025.zip) | 2025 | 7.896 | ○ |
| Case occupate e non occupate | Istat, censimento permanente | 2023 | tutti | ○ |
| Famiglie in proprietà o in affitto | Istat, censimento permanente | 2021 | 7.904 | ○ |
| Pendolari per lavoro | [Istat](https://esploradati.istat.it/databrowser/DWL/PERMPOP/MATPEN/matrix_pendoLAVORO_2021.zip) | 2021 | 7.904 | ○ |

«A misura di Comune» è una **statistica sperimentale**: sono stime di Istat, e va scritto.

### Servizi
| Dato | Fonte | Anno | Comuni | |
|---|---|---|---|---|
| Scuole statali e alunni | [Ministero dell'Istruzione](https://dati.istruzione.it/opendata/opendata/catalogo/elements1/SCUANAGRAFESTAT20262720260901.csv) | 2026/27; alunni 2024/25 | 6.648 con una scuola | ○ |
| Edifici scolastici, età e certificati | Ministero dell'Istruzione | 2024/25 | 6.613 | ○ |
| Bambini nei servizi per l'infanzia | Istat, A misura di Comune | 2023 | circa 7.900 | ○ |
| Farmacie | Ministero della Salute | 19/12/2026 | 7.258 con una farmacia | ○ |
| Incidenti, morti e feriti | Istat | 2025 | tutti | ○ |
| Auto circolanti | [ACI, Autoritratto](https://aci.gov.it//app/uploads/2026/06/Autoritratto2025_Parco_veicolare.zip) | 2025 | tutti | ○ |
| Turismo, biblioteche, musei | Istat, A misura di Comune | 2022-2024 | circa 7.900 | ○ |
| Fondi per i servizi digitali | [PA digitale 2026](https://raw.githubusercontent.com/teamdigitale/padigitale2026-opendata/main/data/candidature_comuni_finanziate.csv) | 18/12/2026 | 7.890 | ○ |

### Territorio e fondi pubblici
| Dato | Fonte | Anno | Comuni | |
|---|---|---|---|---|
| Progetti PNRR sul territorio | [Italia Domani](https://www.italiadomani.gov.it/content/dam/sogei-ng/opendata_giugno26/PNRR_Localizzazione.csv) | 13/06/2026 | 7.895 | ○ |
| Progetti dei fondi di coesione | [OpenCoesione](https://opencoesione.gov.it/it/opendata/localizzazioni.zip) | 31/08/2026 | 7.895 | ○ |
| Distanza dai servizi essenziali (aree interne) | [Istat](https://www.istat.it/wp-content/uploads/2022/07/20220715_Elenco_Comuni_Classi_di_Aree_Interne.xlsx) | 2020 | 7.887 | ○ |
| Componenti della fragilità comunale | Istat | 2023 | 7.892 | ○ |
| Immobili pubblici | MEF, un file per Regione | 2024 | da contare | ○ |
| Aree bruciate | EFFIS, Commissione europea (satellite) | 2016-2026 | solo i colpiti | ○ |
| Beni confiscati | ANBSC | 16/12/2026 | 1.451 con beni | ○ |

## 4. Le trappole trovate

1. **Debito zero che non è zero.** Nel Piano degli indicatori 2.400 Comuni su 7.720 hanno debito per abitante pari a zero. Di questi, almeno 2.131 nel 2025 hanno pagato più di 1.000 euro di interessi o di rate (SIOPE). Quell'indicatore non si può pubblicare così com'è.
   - **Rimedio:** usare i «debiti da finanziamento» dello stato patrimoniale. Il rapporto tra interessi e debito ha lì un valore di mezzo del 4,1%, credibile.
   - Anche lì 398 Comuni segnano zero ma pagano. Per loro si scrive «dato non affidabile», mai zero.
2. **Comuni in difficoltà non vuol dire dissesto.** 84 Comuni su 7.689 risultano «strutturalmente deficitari» e 836 su 7.705 hanno una parte disponibile negativa. Sono conteggi nostri sui file 2025. Il dissesto è un'altra cosa, decisa con un atto.
3. **Fibra.** Per lo stesso Comune Istat (2024) e AGCOM (2026) possono dare valori lontanissimi. Non si pubblica finché la differenza non è spiegata.
4. **Edifici scolastici.** «NO» al certificato di agibilità vuol dire assente o non dichiarato, non scuola pericolosa.
5. **«Non occupate»** comprende le seconde case: non sono tutte case vuote.
6. **Incidenti.** Nel file Istat `M` e `F` sono morti e feriti, non maschi e femmine.
7. **Turismo 2025.** Comprende nuovi alloggi privati: non si confronta con gli anni prima.
8. **PNRR.** I progetti *sul territorio* non sono i progetti *del Comune*. Vanno contati separati.
9. **Scarichi incompleti.** Il servizio dati di Istat può troncare un file senza avvisare; altri siti mostrano «manutenzione» come se fosse una risposta valida. Lo script deve sempre contare i Comuni ricevuti.

## 5. Che cosa non si può avere, oggi

| Tema | Situazione |
|---|---|
| Reati | Dati aperti solo per provincia e capoluoghi |
| Povertà, Assegno di inclusione | Trovati solo per aree più grandi |
| Medici di famiglia e pediatri | Solo per ASL |
| Cause di morte | Non trovate per Comune |
| Comuni in dissesto | Nessun elenco ufficiale scaricabile. Esiste una banca dati IFEL-Ca' Foscari, non ministeriale |
| Aliquote IMU e tariffe TARI | Dentro documenti singoli, non in tabella nazionale |
| Appalti | ANAC blocca gli scarichi automatici. Non abbiamo aggirato il blocco |
| Opere pubbliche (BDAP) | Servizio in manutenzione |
| Impianti fotovoltaici | Elenco GSE non accessibile |
| Siti da bonificare | Visibili in mappa, senza file. Si può chiedere a ISPRA |
| Posti nei nidi | Servizio Istat in errore. Da riprovare |
| Perdite d'acqua | Ferme al 2018 |
| Programmi dei sindaci | Nessuna raccolta nazionale trovata. Vanno cercati Comune per Comune |

## 6. Esiste già una scheda simile

L'Agenzia per l'Italia Digitale pubblica [Cruscotto Italia](https://cruscotto-italia.dati.gov.it), con dati per Comune, codice aperto e licenza CC BY 4.0. È utile per controllare i nostri numeri e per prezzi delle case, fibra e appalti, dove la fonte originale è difficile da scaricare.

Il sito ammette le consultazioni fatte per conto di una persona, ma vieta lo scarico in massa dei dati ai raccoglitori AI, compreso quello di Anthropic. **Prima di scaricare tutti i Comuni conviene chiedere ad AgID.**

Che cosa può offrire in più la nostra scheda: confronto con Comuni simili, parole semplici, limiti dichiarati, nessun voto.

## 7. Che cosa aggiungere, in ordine

1. **Lavoro, istruzione e servizi sociali** da «A misura di Comune». Poca fatica: file pronti con codice Istat.
2. **Bilancio e debito 2025**, con controllo incrociato SIOPE. È la parte più utile e la più delicata.
3. **Dipendenti comunali e aliquote IRPEF.**
4. **Scuole, farmacie e incidenti.**
5. **PNRR e fondi di coesione:** quanti progetti, quanto finanziato, quanto pagato.
6. **Aree interne**, per scegliere meglio i Comuni simili. Cambia la regola di confronto, quindi va deciso prima e scritto in `temi/comuni_regola.md`.

**Meglio pochi numeri per tema.** Tre o quattro indicatori chiari valgono più di trenta.

## 8. Regole da rispettare

- **Niente indice di fragilità come voto.** Istat lo pubblica in decili, cioè quasi una graduatoria. Si usano solo le componenti.
- **Privacy.** Alcuni file contengono nomi, codici fiscali o indirizzi: si pubblicano solo totali. Con una o due persone il numero si nasconde. Non usiamo archivi con un record per vittima.
- **Dato mancante** non è mai zero.
- **Licenze.** Lette per OpenCoesione, OpenCUP, ANBSC, farmacie, PA digitale e Cruscotto Italia. Per tutte le altre vanno controllate prima di pubblicare.
- **Due controlli** su ogni numero nuovo: ricalcolo dal file originale e confronto con una fonte diversa, quando esiste.
