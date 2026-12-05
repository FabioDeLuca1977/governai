# Sanità più equa, secondo giro: chi sei conta (salute mentale, dipendenze, non autosufficienza, carcere, strada)

*Nota di ricerca GovernAI, area 06 (Salute), 5 dicembre 2026. Bozza scritta da un agente AI, non rivista da una persona. Script: `dati/script/06g_sanita_gruppi_cura.py` (da `dati/script`: `PYTHONIOENCODING=utf-8 python 06g_sanita_gruppi_cura.py`). Serie: `dati/serie/06g_*.csv` (11 file), registro `_registro_06g.csv`; PDF in `dati/raw/06g_*` (12 file).*
*Etichette: **[Fatto]** = numero letto da una fonte; **[Stima]** = calcolo GovernAI; **[Valutazione]** = giudizio. Dove la fonte è stampa o un'associazione, lo scriviamo.*

*Non ripete:* `benchmark/sanita_gruppi.md` (ADI casi per regione, ospiti RSA, posti LTC Eurostat, utenti DSM per regione, aiuti PASSI d'Argento, NPIA 403 posti), 06-C4 (budget di cura), 06-C5 (salute mentale al 5%), 06-C8 (squadre infermieristiche), 06-C9 (équipe scolastiche), 06-C11 (dentista, ticket, chiamata attiva), 06-C12 (carta della qualità), 02-C5 (progetto di vita), 02-C7 (Housing First), `benchmark/giustizia_carcere.md` (suicidi in carcere), `benchmark/comunita_abitative_anziani.md`.

## Fonti lette

- Ministero della salute, *Rapporto salute mentale* 2022, 2023 e **2024** (dati 2024, aprile 2026): accessi in PS per età, personale, costi.
- ISTAT: *Rapporto BES 2025 e 2026*, cap. Salute; infografica Giornata salute mentale 2025; *Cause di morte 2023*; *Condizioni di salute della popolazione anziana 2019* (2021); *Rapporto per la Commissione anziani* (2021); *Presidi residenziali al 1/1/2024*; *Aiuti dati e ricevuti* (2026); *Le persone senza dimora* (Focus, novembre 2026); *Economia non osservata 2023*.
- Eurostat: `hlth_cd_aro`, `hlth_cd_asdr2`, `demo_pjangroup` (suicidi), `hlth_ehis_mh1e`, `hlth_ehis_mh1i` (sintomi depressivi), `hlth_ehis_tadlhi` (anziani senza aiuto), `hlth_ehis_ic1e` (cure informali), `hlth_rs_spec` (psichiatri), `hlth_ehis_al3i` (alcol).
- INPS: XXII Rapporto annuale (bonus psicologo 2022); messaggio 2133/2024; Osservatorio lavoratori domestici 2025; analisi su invalidità civile e indennità di accompagnamento (2026).
- Camera: risposta all'interrogazione 5-04816 sul bonus psicologo (16/12/2025); Doc. XVII-bis n. 7 della Commissione infanzia (3/12/2025); Dossier AS0489a sul DDL caregiver.
- Dipartimento politiche antidroga, *Relazione al Parlamento 2026* (dati 2025); Ministro della salute, *Relazione al Parlamento sull'alcol* (anno 2024, dati 2023); ISS, nota sui consumatori dannosi (aprile 2026).
- ADM, *Libro Blu 2024*, appendice; Conferenza Stato-Regioni, atto 118/2025 (Fondo dipendenze).
- Ministero della salute, *Annuario statistico del SSN 2023* (ADI e posti residenziali per regione; letto in copia Wayback perché il sito blocca i download).
- CERGAS Bocconi, *Rapporto OASI 2025*; RGS, *Rapporto n. 27* (sintesi); Commissione europea, *2024 Ageing Report*; BMG (Germania); DREES (Francia).
- Fonti secondarie, segnate nel testo: Antigone (via Avvenire, L'Espresso), ARS Toscana (via Quotidiano Sanità), fio.PSD, Osservatorio CPI, DOMINA, PMI.it, Lanalista.

---

## In breve

1. **I ragazzi in crisi arrivano in pronto soccorso.** Gli accessi per disturbi psichici di minori sono saliti da 62.174 nel 2022 a **74.806 nel 2024 (+20%)**. Altri 66.120 accessi riguardano i 18-24enni. I posti di neuropsichiatria infantile sono 403, contro un minimo di circa 700. Le ragazze di 14-19 anni stanno peggio dei ragazzi: indice di salute mentale 68,5 contro 74,9, in calo dal 70,8 del 2023. [Fatto]
2. **Il bonus psicologo è una lotteria.** Nel 2022 ha finanziato il **10,5%** delle 395.000 domande. Nel bando 2024 i fondi bastavano per meno del 4% delle 400.505 domande; gli accolti noti sono 3.325. Al Sud è passato solo chi aveva un ISEE sotto i 2.000 euro, a Bolzano fino a 14.871. Dal 2028 il fondo è di **8 milioni l'anno**. [Fatto; Stima per le quote]
3. **Il suicidio pesa sui giovani e sugli anziani.** In Italia il tasso è basso (5,8 ogni 100.000, UE 10,4). Ma tra i 15 e i 24 anni il suicidio causa il **14% dei morti** (214 nel 2023), seconda causa dopo la strada. Il 37% dei suicidi riguarda persone di 65 anni e più. [Fatto; Stima per le quote]
4. **Le dipendenze hanno pochi operatori e soldi fermi.** I SerD seguono 131.328 persone per droghe e 64.856 per alcol con **6.198 addetti**. Solo l'8% dei 730.000 consumatori dannosi di alcol è in cura. I giocatori perdono **21,5 miliardi l'anno**; lo Stato incassa 11,6 miliardi e spende circa 32 milioni per curare il gioco patologico, cioè 15 centesimi ogni 100 euro persi. [Fatto; Stima per il rapporto]
5. **Chi è povero e non autosufficiente resta senza aiuto.** Tra gli anziani con limitazioni gravi dichiara un aiuto insufficiente il **51% del quinto più povero** e il 38% del più ricco. Solo il 24% dei più poveri paga un aiuto, contro il 48% dei più ricchi. Al Sud e nelle Isole manca un aiuto adeguato al 74% (Nord 56%). [Fatto]
6. **La residenza dipende dalla Regione.** I posti residenziali SSN per anziani vanno da **42,5 ogni 1.000 over 65 a Bolzano a 1,2 in Sicilia** e 1,8 in Campania. L'ADI dà in media **1,2 ore l'anno per ogni residente over 65**: 0,3 in Piemonte, 3,0 in Abruzzo. [Fatto; Stima per le ore per residente]
7. **L'Italia paga in contanti, non in servizi.** Su 1,6 punti di PIL di spesa pubblica per la non autosufficienza, **0,9 sono assegni**, soprattutto l'indennità di accompagnamento (2,36 milioni di indennità, 551,53 euro al mese). Nella media UE gli assegni sono 0,4 su 1,7. Le badanti regolari sono circa 413.000; 4 milioni di caregiver familiari danno 20 ore o più alla settimana. [Fatto; Stima per le badanti]
8. **Carcere e strada: la cura non arriva.** Un detenuto su tre è tossicodipendente (20.767). Per le REMS ci sono **872 persone in lista per 709 posti** (Antigone, fonte secondaria). La quota del FSN per la sanità in carcere è ferma a 165 milioni dal 2018. Tra le persone senza dimora il 54% dichiara problemi di salute e **una su quattro non ha né tessera sanitaria né codice STP**. [Fatto]

---

## 1. Salute mentale per gruppo

### Ragazzi e giovani
- **[Fatto] Pronto soccorso.** Accessi per disturbi psichici di persone 0-17 anni: 62.174 (2022), 64.319 (2023), **74.806 (2024)**; nel 2024 maschi 36.276 e femmine 36.223. Per i 18-24 anni: 56.127, 58.170, **66.120**. Tutte le età: 636.113 nel 2024, il 3,3% di tutti gli accessi (Rapporto salute mentale 2024, tab. 12.6.1, p. 160; `06g_cifre_trascritte.csv`).
- **[Stima]** Circa 8 accessi ogni 1.000 minori nel 2024. Il dato conta episodi, non persone: un ragazzo può tornare più volte.
- **[Fatto] Ricoveri e neuropsichiatria infantile.** Non esiste un flusso nazionale NPIA: c'è solo in Emilia-Romagna, Piemonte e in parte in Toscana. Nessuna Regione raggiunge lo standard di specialisti NPIA; Calabria, Basilicata, Campania e Abruzzo hanno meno di un terzo del necessario. I ricoveri per disturbi alimentari delle ragazze di 11-17 anni sono circa raddoppiati dal 2020 (Camera, Doc. XVII-bis n. 7, pp. 7-10, dati ISS).
- **[Fatto] Come stanno.** Indice di salute mentale (0-100) nel 2024: ragazze 14-19 anni **68,5**, ragazzi 74,9; donne 20-24 anni 65,6, uomini 71,4 (ISTAT, BES 2025). Nel 2025 il valore più basso è quello delle donne poco istruite del Mezzogiorno, 63,5 (BES 2026, p. 37).
- **[Fatto] Sintomi depressivi per reddito (EHIS 2019).** In Italia 5,1% nel quinto più povero e 3,2% nel più ricco; nella UE 11,6% e 4,2% (Eurostat `hlth_ehis_mh1i`; `06g_depressione_reddito.csv`). I dati italiani sono bassi rispetto alla UE: in parte può pesare il modo di rispondere all'indagine. [Valutazione]

### Suicidi
- **[Fatto]** 3.821 suicidi nel 2023 (uomini 2.969, donne 852). Tasso standardizzato: Italia 5,78 ogni 100.000, UE 10,37, Germania 11,38, Francia 13,00 (Eurostat `hlth_cd_asdr2`; `06g_suicidi_standardizzati_ue.csv`).
- **[Fatto e Stima] Giovani.** 214 suicidi tra 15 e 24 anni nel 2023: 3,7 ogni 100.000 (maschi 5,3, femmine 1,9). Sono il 14,3% di tutti i morti di quell'età (`06g_suicidi_15_24_tasso.csv`). Il numero è salito nel 2021 (221, da 179 nel 2020) e non è più sceso. Per l'ISTAT tra i giovani morti per suicidio il 48,5% aveva una depressione diagnosticata.
- **[Fatto] Anziani.** 1.396 suicidi tra le persone di 65 anni e più nel 2023 (37% del totale), 294 sopra gli 85 anni (`06g_suicidi_eta_sesso.csv`).

### Psicologi e bonus psicologo
- **[Fatto] Psicologi pubblici.** Nei Dipartimenti di salute mentale lavorano 2.319 psicologi pubblici (2.915 con i convenzionati), il 7% del personale (Rapporto salute mentale 2024, tab. 6.1). In tutto il SSN sono circa 5.000 secondo l'Ordine degli psicologi (fonte secondaria). Gli iscritti all'albo sono 141.776. [Stima] Circa 8,5 psicologi pubblici ogni 100.000 abitanti: il servizio pubblico usa meno del 4% degli psicologi del Paese.
- **[Fatto] Spesa.** L'assistenza psichiatrica territoriale costa 3,57 miliardi (2024), 75,2 euro per adulto. [Stima] Con i ricoveri è circa il **2,8% del FSN**: il dato conferma la base di 06-C5.
- **[Fatto] Bonus psicologo**:

| Bando | Fondi | Domande | Finanziate | Fonte |
|---|---|---|---|---|
| 2022 | 25 mln (fino a 600 € a persona) | circa 395.000 | circa 41.600 (10,5%) | INPS, XXII Rapporto annuale, pp. 385-388 |
| 2024 (fondi 2023) | 10 mln (fino a 1.500 €) | 400.505 | 3.325 note a settembre 2024 (fonte di stampa) | INPS, messaggio 2133/2024; DM 10/7/2025 |
| 2025 (fondi 2024-2025) | 21,5 mln | circa 360.000 (dichiarazione in Parlamento) | al massimo 14.333 | Camera, interrogazione 5-04816 |
| dal 2028 | 8 mln l'anno | — | — | L. 207/2024, c. 344 |

- **[Fatto] Chi resta fuori.** Nel 2022 la graduatoria era regionale e per ISEE. L'ultima domanda accolta aveva un ISEE di 1.575 euro in Sardegna (accolte 6,6%), 1.910 in Campania, 1.932 nel Lazio e 14.871 a Bolzano (accolte 38%). L'ISEE medio degli accolti era 962 euro al Sud e circa 2.442 al Nord. Il 70% delle domande veniva da donne. [Valutazione] Il bonus misura bene la domanda: almeno 400.000 persone l'anno chiedono aiuto. Non la soddisfa: a una famiglia del Sud con ISEE di 5.000 euro il bonus di fatto non arriva mai.
- **[Fatto] UE.** Psichiatri ogni 100.000 abitanti (2021): Italia 19,3, Germania 28,2, Francia 22,9 (Eurostat `hlth_rs_spec`, serie ferma al 2021).

## 2. Dipendenze

- **[Fatto] SerD.** 131.328 utenti per droghe illegali nel 2025, 223 ogni 100.000 abitanti: 257 al Centro, 196 al Sud, 189 nelle Isole. Età media 43 anni; 85% uomini; per il 57% la sostanza principale sono gli oppiacei, per il 28% cocaina e crack. 587 servizi. **6.198 addetti** (2024), in media 23 utenti per operatore solo per le droghe (sopra 30 in Friuli-Venezia Giulia, Umbria e Basilicata) (DPA, Relazione 2026, pp. PDF 39-52).
- **[Stima]** Con gli utenti per alcol il carico supera i **30 utenti per operatore**, senza contare il gioco.
- **[Fatto] Alcol.** 8 milioni di consumatori a rischio (uomini 21,2%, donne 9,2%; tra i 16-17enni il 39% dei maschi). 730.000 consumatori dannosi, di cui solo l'**8,3%** in carico ai servizi. 40.277 accessi in PS alcol-attribuibili (2023) e 1.348 morti per cause solo alcoliche (2021) (Relazione alcol, anno 2024; ISS 2026).
- **[Fatto] Gioco d'azzardo.** Raccolta 157,4 miliardi, perdite dei giocatori **21,5 miliardi**, entrate erariali 11,6 miliardi (2024). Il 58,5% della raccolta è online. Spesa nel gioco fisico: Lombardia 3,2 miliardi, Campania 1,7, Lazio 1,6. Conti di gioco online attivi: **3,34 milioni in Campania**, più che in Lombardia (2,59) con metà degli abitanti (ADM, Libro Blu 2024, tab. A.55, A.86, A.87, A.99).
- **[Fatto, fonte secondaria]** Raccolta pro capite 2025: Campania 3.862 euro, Abruzzo 3.550, Sicilia 3.290, contro 1.786 in Trentino-Alto Adige e una media di 2.792. L'Osservatorio CPI trova una relazione negativa con il reddito. I giocatori problematici adulti erano 1,5 milioni nell'indagine ISS-ADM 2017-18, l'ultima.
- **[Fatto] Fondi.** Dal 2025 c'è un Fondo per le dipendenze patologiche di 94 milioni l'anno, di cui il 34,25% (circa 32 milioni) per il gioco; ha sostituito il vecchio fondo da 50 milioni (L. 207/2024, cc. 367-374).
- **[Fatto] UE.** In Italia i morti per overdose sono circa 6 per milione di 15-74enni (249 nel 2025). La UE conta circa 7.600 decessi droga-indotti nel 2024 (EUDA, letto da sintesi).

## 3. Non autosufficienza

### Chi resta senza aiuto
- **[Fatto] Per reddito (EHIS 2019, over 65 con difficoltà gravi).** Dichiara un aiuto insufficiente il 51,3% nel quinto più povero, il 38,2% nel più ricco, il 44,2% in media (UE 46,4%) (Eurostat `hlth_ehis_tadlhi`; `06g_anziani_aiuto_reddito.csv`). L'ISTAT, con una definizione più larga (ausili o assistenza), trova 77,2% contro 61,7%.
- **[Fatto] Chi paga e chi no.** Tra gli anziani con gravi difficoltà nelle attività di base riceve aiuto a pagamento il 24,3% del quinto più povero e il 48,0% del più ricco. Aiuta la famiglia nell'84% dei casi, a ogni livello di reddito (ISTAT 2021, fig. 6).
- **[Fatto] Soli e poveri.** 1,3 milioni di over 75 non hanno un aiuto adeguato. Di questi, **92.620 vivono soli nel quinto più povero** (fino a circa 650 euro al mese) e 166.824 vivono soli nel secondo quinto (ISTAT, Rapporto per la Commissione anziani, fig. 3). L'indagine EHIS 2025 non è ancora pubblicata.

### Servizi per Regione (Annuario SSN 2023; `06g_adi_residenze_regioni.csv`)
- **[Fatto] ADI.** Ore per caso anziano: 5 in Veneto, 6 in Piemonte e Toscana, 48 in Sardegna, 35 in Abruzzo, 33 in Calabria; Italia 14. Le Regioni del Nord seguono molte persone per poche ore; quelle del Sud poche persone per più ore.
- **[Stima] Ore per residente.** Moltiplicando casi e ore, ogni over 65 riceve in media **1,2 ore di ADI l'anno**: 0,3 in Piemonte, 0,5 in Veneto, 2,4 in Emilia-Romagna, 3,0 in Abruzzo. Nessuna Regione arriva a una vera presa in carico: un anziano grave ha bisogno di ore alla settimana, non all'anno.
- **[Fatto] Residenze.** Posti residenziali SSN per anziani ogni 1.000 over 65: Bolzano 42,5, Trento 35,8, Piemonte 30,1, Veneto 28,0; **Sicilia 1,2, Basilicata 1,7, Campania 1,8**, Sardegna 2,7; Italia 15,0. Secondo l'ISTAT i posti per anziani non autosufficienti (anche sociali) sono 32 ogni 1.000 anziani nel Nord-est e 6 al Sud (1/1/2024).

### Badanti, caregiver, accompagnamento
- **[Fatto] Badanti.** 804.464 lavoratori domestici con contributi nel 2025; il 51,3% sono badanti. [Stima] Circa 413.000 badanti regolari, contro 1,1 milioni di assistenti stimati in tutto (CERGAS, in `sanita_gruppi.md`). Tra tutti i lavoratori domestici l'89% sono donne e il 69% stranieri; il 58% lavora nel Nord-ovest e al Centro, solo il 22% al Sud e nelle Isole. L'irregolarità nei servizi alle persone è del 40,5% (ISTAT). Una badante convivente costa a una famiglia circa 18.000 euro l'anno (DOMINA, fonte secondaria).
- **[Valutazione]** Pochi anziani del Sud hanno una badante regolare, pochi un posto in residenza, pochi l'ADI. A riempire il vuoto è la famiglia, e soprattutto le donne.
- **[Fatto] Caregiver.** 12,3 milioni di adulti aiutano qualcuno (2024); 4,4 milioni assistono un familiare convivente con problemi di salute; circa **4 milioni danno 20 ore o più alla settimana**. Tra i caregiver di conviventi lo fa il 33,1% delle donne e il 24,8% degli uomini. Le quote sono più alte nel Mezzogiorno (ISTAT, Aiuti dati e ricevuti, 2026). Il DDL caregiver ha 207 milioni l'anno dal 2027 (L. 199/2025); è stato approvato dalla Camera ed è all'esame del Senato (fonte di stampa).
- **[Fatto] Accompagnamento.** 2.361.982 indennità a fine 2024; 436.000 nuove nel 2023, con età media d'ingresso di 80 anni per le donne. Valgono 551,53 euro al mese (2026), uguali per tutti, a prescindere da reddito e gravità. Per gli over 65 costano lo 0,53% del PIL (INPS; RGS in OASI 2025).
- **[Fatto] Prestazione universale.** Circa 7.000 domande, il 61% accolte (luglio 2026, fonte di stampa); INPS non pubblica dati.

## 4. Detenuti e persone senza dimora

- **[Fatto] Carcere e droghe.** 20.767 detenuti tossicodipendenti a fine 2025, il 33% (53% in Emilia-Romagna); 41% degli ingressi; 32.823 detenuti seguiti dai SerD nell'anno (DPA 2026, pp. PDF 54-55). Ci sono SerD interni in 36-39 istituti su 189.
- **[Fatto, fonte secondaria] Salute mentale.** Negli istituti visitati da Antigone il 9,5% dei detenuti ha una diagnosi psichiatrica grave e il 46,5% prende sedativi o ipnotici. Ogni 100 detenuti ci sono 7 ore di psichiatra e 16 di psicologo alla settimana. Per le REMS ci sono 31 strutture e 709 posti, con **872 persone in lista** (Antigone 2026, via Avvenire). Uno studio ARS su 6 Regioni trovava un disturbo psichiatrico in oltre il 40% dei detenuti (2014).
- **[Fatto] Soldi.** La quota del FSN per la medicina penitenziaria è di **165,4 milioni** (riparto 2025), lo stesso valore nominale del 2018. [Stima] Circa 2.600 euro per detenuto l'anno, e circa un sesto in meno in termini reali rispetto al 2018.
- **[Fatto] Persone senza dimora** (ISTAT, Focus novembre 2026, 14 città metropolitane). Il 54,2% dichiara problemi di salute; il 9% disturbi mentali. Ha la tessera sanitaria il 51,6% (40,6% dei nati all'estero); il **25,9% non ha né tessera né codice STP o ENI**, quindi ha solo il pronto soccorso. Per il 21,9% la causa della vita in strada sono alcol, droghe o gioco; per il 20,4% la salute mentale o la disabilità.
- **[Fatto] Legge 176/2024.** Dà il medico di base alle persone senza dimora senza residenza, in via sperimentale nelle città metropolitane, con **1 milione l'anno** per il 2025 e il 2026. Esclude chi non ha il permesso di soggiorno. Non abbiamo trovato il decreto di riparto né il numero di iscritti.
- **[Fatto, fonte secondaria]** fio.PSD conta 414 persone senza dimora morte in strada nel 2025, con un'età media di 46 anni.

---

## Cosa funziona altrove

- **Regno Unito, NHS Talking Therapies.** Accesso diretto, senza medico, a cicli brevi di psicoterapia per ansia e depressione, con esiti misurati a ogni seduta. Tasso di guarigione 50,5% nel 2024-25 (NHS England Digital). [Fatto]
- **Norvegia, «Rask psykisk helsehjelp».** Squadre comunali di psicologi per un aiuto rapido, senza lista d'attesa. Nei primi 12 progetti pilota il 57% è guarito (FHI 2016; studio senza gruppo di controllo). [Fatto]
- **Australia, headspace.** 173 centri per i giovani di 12-25 anni, con un solo ingresso per salute mentale, droghe, lavoro e studio. Il 71% migliora in modo significativo su almeno una misura (58.233 giovani, 2023). [Fatto]
- **Portogallo, depenalizzazione del consumo (2001).** Chi viene trovato con droga va davanti a una commissione di dissuasione con operatori sanitari, non in tribunale. I morti per droga sono circa 6 per milione di 15-64enni, contro 23,7 nella UE (2019; fonte di advocacy). [Fatto, fonte secondaria]
- **Norvegia, gioco.** Monopolio pubblico con limite di perdita obbligatorio per ogni giocatore dal 2016. Secondo l'Università di Bergen i problemi di gioco si sono dimezzati dal 2019 (fonte secondaria; più misure insieme). Il **Regno Unito** nel 2019 ha portato la puntata massima delle slot da 100 a 2 sterline. [Fatto]
- **Germania, assicurazione per la non autosufficienza.** Contributo del 3,6% del salario. 6 milioni di beneficiari, l'86% a domicilio. Si sceglie tra assegno, servizi o un mix; i livelli di bisogno sono 5 (BMG 2026). La **Francia** dà l'APA a 1,39 milioni di persone, graduata per bisogno e reddito (DREES 2026). [Fatto]
- **Danimarca, visite preventive a domicilio.** Dal 1998 i Comuni offrono visite a casa agli anziani; circa il 60% accetta, di più se la lettera propone già una data (studi accademici). [Fatto]
- **Trieste.** Centri di salute mentale aperti 24 ore su 24 con 8 posti letto ciascuno. Trattamenti obbligatori molto sotto la media italiana (7 contro 24 ogni 100.000 nel 2009: dato vecchio). [Fatto]
- **Finlandia, Housing First.** Le persone senza dimora di lungo periodo sono calate del 70% tra il 2008 e il 2024 (ARA 2025). È già alla base di 02-C7. [Fatto]

---

## Azioni candidate

Costi in miliardi di euro l'anno a regime, tutti **[Stima]**. Le coperture usano i codici del menu (`programma/coperture_menu.csv`); **GIOCO_SALUTE** è una copertura nuova da far valutare all'agente coperture.

| # | Azione | Che cosa cambia | Costo | Chi paga e copertura | Strumento | UE e Costituzione | Sovrapposizioni |
|---|---|---|---|---|---|---|---|
| 1 | **Psicoterapia garantita al posto del bonus** | Il bonus psicologo, una lotteria da 8 mln, diventa un livello essenziale. Ciclo breve di psicoterapia (8-12 sedute) prescritto dal medico di famiglia o dallo psicologo di base della CdC, con psicologi pubblici o accreditati, pagati a seduta con esiti misurati a ogni incontro, come nel modello inglese. Gratis sotto 15.000 € di ISEE, poi ticket crescente. Obiettivo: 300.000 persone l'anno, poi 600.000 | 0,15 (300.000 × 10 sedute × 50 €), poi 0,30. Meno 0,008 di bonus abolito | ACCISE_SALUTE (accise su tabacco e alcol); in alternativa GIOCO_SALUTE | DPCM LEA (art. 26 sull'assistenza psicologica), DM tariffe; legge di bilancio per il fondo | Sanità di competenza nazionale (art. 168 TFUE). Attua l'art. 32 Cost.; prestazione uniforme nei LEA (art. 117, c. 2, lett. m) | È il «secondo gradino» di **06-C5** (lo psicologo di base nelle CdC è il primo). Se 06-C5 ESSENZIALE o PIENA passa, si finanzia dentro la quota vincolata e **non costa in più**. Le équipe di **06-C9** inviano i ragazzi |
| 2 | **Ragazzi in crisi: una rete che risponde** | In ogni ASL un'équipe di crisi per i 12-24 anni, raggiungibile 24 ore su 24 e collegata al PS. Posti NPIA da 403 a 700, prima nelle 5 Regioni senza letti. Un flusso nazionale NPIA su utenti, attese e ricoveri. Centri unici per i giovani sul modello headspace, dentro le CdC hub | 0,13-0,16: 300 posti × 0,25 mln = 0,075; 110 équipe × 0,5 mln = 0,055; flusso 0,005 | ACCISE_SALUTE; investimento iniziale (letti) da COESIONE_2127 nel Sud | Legge di bilancio; intesa Stato-Regioni sugli standard NPIA; DM sul flusso informativo | Compatibile; art. 31 Cost. (protezione dell'infanzia e della gioventù) | Attua l'art. 3 di **06-C5** (servizio 14-25): metà del costo è già lì. Non duplica le équipe scolastiche di **06-C9** |
| 3 | **Chi guadagna dal gioco paga la cura** | Contributo di scopo dell'1,5% sulla spesa dei giocatori (perdite), vincolato a SerD e prevenzione. Limite mensile di perdita obbligatorio per ogni conto online, che il giocatore fissa e che non può alzare subito (modello norvegese). Standard minimo di personale SerD: +2.000 operatori, con priorità alle Regioni sopra 30 utenti per operatore. Intervento breve sull'alcol in PS e dal medico di famiglia | Spesa 0,12-0,15 (2.000 × 55.000 € = 0,11; intervento breve 0,02). Gettito 0,25-0,32 lordo (1,5% di 21,5 mld), che cala se si gioca meno | GIOCO_SALUTE: pagano i concessionari, e in parte i giocatori | Legge di bilancio; decreto ADM sui limiti di gioco online; intesa Stato-Regioni sugli standard SerD | I limiti al gioco sono ammessi dalla Corte di giustizia UE se proporzionati e motivati dalla salute (art. 56 TFUE; cause Gambelli, Placanica). Art. 32 e 41 Cost. (l'iniziativa economica non può contrastare con la salute) | Nuova; nessuna scheda copre dipendenze e gioco. L'eccedenza di gettito (circa 0,15) può coprire le azioni 1 o 4 |
| 4 | **Cura dentro e dopo il carcere** | La quota FSN per la sanità penitenziaria si adegua all'inflazione dal 2018 e cresce con i detenuti. Un SerD e un'équipe di salute mentale in ogni istituto sopra 200 detenuti. Piano per svuotare la lista REMS: più posti nelle Regioni in deficit, e soprattutto percorsi territoriali e comunità per chi può curarsi fuori, sul modello di Trieste. Presa in carico garantita all'uscita (appuntamento al SerD o al CSM prima della scarcerazione) | 0,06-0,10: adeguamento 0,03; équipe 0,03-0,05; REMS e percorsi 0,02 | RIALLOCAZIONE (beni e servizi non sanitari del SSN) | Legge di bilancio; accordo Stato-Regioni sulla sanità penitenziaria; norma sulle REMS chiesta dalla Corte cost. (sent. 22/2022) | Art. 27 e 32 Cost.; CEDU art. 3 (condanne all'Italia per detenzione senza cura adeguata) | Complementare a **07-C2** (misure di comunità) e **07-C8**: lì il carcere come ultima scelta, qui la cura. Per i detenuti tossicodipendenti si collega alle misure alternative già in 07-C2 |
| 5 | **Visita a casa per gli anziani soli** | Ogni anziano di 75 anni e più che vive solo ha diritto a una visita preventiva l'anno a casa dell'infermiere di famiglia (due sopra gli 85 anni), con una lettera che propone già una data, come in Danimarca. Si parte dai primi due quinti di ISEE (circa 260.000 over 75 soli senza aiuto adeguato). La visita apre, quando serve, la valutazione unica di 06-C4 e l'ADI | 0,06-0,12: da 1 a 1,5 milioni di visite × 60-80 € | ACCISE_SALUTE; personale già in **06-C2** | DPCM LEA (assistenza distrettuale); intesa sull'infermiere di famiglia (DM 77) | Compatibile; art. 32 e 38 Cost. | Estende la chiamata attiva di **06-C11** (oggi per malattie croniche e screening) alla fragilità e alla solitudine. Usa le squadre di **06-C8**. Porta dentro il budget di cura di **06-C4**. Non duplica le comunità abitative |
| 6 | **Tempo di sollievo per chi assiste** | Chi assiste a casa un familiare con indennità di accompagnamento ha diritto ogni anno a 3 settimane di sollievo: ricovero temporaneo in residenza o assistenza a casa, e centri diurni aperti il sabato. Un'ora al mese di consulenza da un'assistente sociale o uno psicologo. Priorità a chi assiste da solo più di 20 ore la settimana | 0,15-0,30: da 100.000 a 200.000 caregiver × 3 settimane × 70-100 €/giorno | Si appoggia per 0,1 sui **207 mln del DDL caregiver** (L. 199/2025); il resto da RIORDINO_BONUS | Legge sul caregiver in esame al Senato (emendamento); LEP sociale | Compatibile; art. 37 Cost. (lavoro di cura, soprattutto delle donne) e art. 38 | Complementare a **06-C4**, dove il budget di cura paga l'assistenza, non il riposo di chi assiste. Il «Dopo di noi» è in **02-C5** |
| 7 | **Salute per chi vive in strada** | La legge 176/2024 diventa stabile e nazionale, e vale anche per chi ha solo il codice STP o ENI. Un ambulatorio di strada con équipe mobile (medico, infermiere, psichiatra, operatore SerD) in ognuna delle 14 città metropolitane, collegato alle stazioni di posta. Obiettivo: dimezzare il 26% senza alcuna copertura sanitaria | 0,02-0,03: 14 équipe × 1-1,5 mln, più 0,005 per il medico di base | RIALLOCAZIONE | Modifica della L. 176/2024; intesa Stato-Regioni | Art. 32 Cost.: le cure essenziali sono un diritto anche per gli stranieri senza permesso (Corte cost. 252/2001) | Lavora con **02-C7** (Housing First: la casa) e con le regole uniche su STP ed ENI di **06-C11**/`sanita_gruppi.md`, azione 4 |
| 8 | **Contare chi resta fuori** | L'INPS pubblica ogni anno domande, accolti, ISEE e regione del bonus psicologo, fino a che esiste, e della Prestazione universale. Il SISM pubblica gli accessi in PS per età e le attese. L'ADI si conta in persone e ore per anziano non autosufficiente. Si pubblicano ogni anno gli utenti SerD per regione e per gioco, e le persone in lista REMS | 0,005 | RIALLOCAZIONE | Decreti ministeriali sui flussi; nessuna legge | Compatibile (GDPR: dati aggregati) | Rafforza la misura delle disuguaglianze di **06-C12** e gli indicatori di **06-C4, 06-C5, 06-C8** |

**[Stima] Ordine di grandezza.** Costo lordo 0,7-1,2 miliardi l'anno. Se 06-C5 ESSENZIALE passa, le azioni 1 e 2 ci stanno dentro per circa 0,2-0,3. L'azione 6 usa per circa 0,1 il fondo caregiver già stanziato. L'azione 3 porta 0,25-0,32 di gettito nuovo. Il costo davvero aggiuntivo è circa **0,3-0,6 miliardi**. Nessun risparmio, per esempio meno accessi in PS o meno ricoveri, è contato come copertura.

**[Valutazione] Modifiche a schede esistenti:**
- **06-C5:** aggiornare il personale DSM a **33.142 unità (2024)**, non 30.101, e la spesa a 3,57 miliardi, circa il 2,8% del FSN (Rapporto salute mentale 2024). Il KPI «accessi in PS di under 25» ha ora una base: **140.926 nel 2024** (0-17 e 18-24).
- **06-C4:** il budget di cura dovrebbe dare di più a chi ha ISEE basso e vive al Sud, perché lì manca sia l'aiuto pagato (24% dei più poveri) sia la residenza (1-2 posti ogni 1.000 anziani in Sicilia, Campania e Basilicata).
- **06-C8:** come indicatore di base, oltre alle ore per caso usare le **ore per residente over 65** (1,2 l'anno in Italia, 0,3 in Piemonte). Altrimenti le Regioni con pochi casi lunghi sembrano migliori di quanto sono.

## Scelte politiche aperte [Valutazione]

1. **Bonus o servizio?** Tenere un bonus in denaro (8 mln, per pochi e a sorte) o trasformarlo in un diritto alla psicoterapia nei LEA con ticket per reddito (azione 1). Il secondo costa 20-40 volte di più.
2. **Gioco: salute o gettito?** Un contributo di scopo e limiti di perdita riducono il gioco, quindi anche gli 11,6 miliardi di entrate erariali. Bisogna decidere quanto gettito si accetta di perdere per avere meno giocatori patologici, e se intervenire prima sull'online o sul gioco fisico.
3. **L'accompagnamento resta uguale per tutti?** Oggi sono 551 euro al mese a prescindere da reddito e gravità. 06-C4 tutela chi già lo riceve. Resta da decidere se, per le nuove domande, graduarlo per bisogno, come in Germania, o anche per reddito, come in Francia con l'APA.
4. **REMS o territorio?** Per svuotare la lista si possono costruire più posti REMS o puntare su comunità e centri di salute mentale 24 ore su 24. La legge 81/2014 vuole la REMS come ultima scelta.

## Dati mancanti

- **Neuropsichiatria infantile:** nessun flusso nazionale su utenti, attese e ricoveri; i 403 posti sono del 2021.
- **Bonus psicologo:** INPS non pubblica gli accolti dal 2023 né la loro distribuzione per ISEE e regione; l'unico dato completo è del 2022.
- **Psicologi nel SSN:** non c'è un dato ufficiale per regione (il Conto annuale RGS non si scarica in automatico); i circa 5.000 vengono dall'Ordine.
- **Gioco:** l'ultima stima dei giocatori problematici è del 2017-18; la spesa regionale ADM copre solo il gioco fisico; non ci sono dati ufficiali su gioco e reddito.
- **SerD:** i tassi regionali sono solo in grafico; non c'è il totale degli utenti per gioco; le serie dal 2024 non si confrontano con le precedenti.
- **Alcol:** la Relazione con dati 2024 è uscita (ottobre 2026), ma il sito del Ministero blocca i download: qui usiamo quella con dati 2023.
- **Anziani per reddito:** i dati sono dell'EHIS 2019; l'indagine 2025 non è ancora pubblicata.
- **ADI:** l'Annuario conta casi, non persone; il 10,9% di Agenas (2024) ha un perimetro diverso e non è verificato sul documento.
- **Posti residenziali ISTAT per regione:** non sono nel report; vanno presi da IstatData.
- **Prestazione universale, rette RSA, costo di una badante, badanti irregolari:** solo fonti di stampa o associazioni.
- **Carcere:** i dati sulla salute mentale vengono da Antigone, non da una rilevazione ufficiale; manca un dato ufficiale recente del Garante sulle REMS.
- **Senza dimora:** nessun dato sugli iscritti al medico di base dopo la legge 176/2024.

## Fonti con URL

- Ministero della salute, Rapporto salute mentale 2024 (copia su Quotidiano Sanità): https://storagehub.homnya.net/cmsimage/2026/04/rapporto-salute-mentale-anno-2024-ver.2.3_def.pdf
- Rapporto salute mentale 2023 e 2022 (copie certifico.com): https://www.certifico.com/component/attachments/download/42398 ; https://certifico.com/component/attachments/download/37173
- ISTAT, BES 2025 e 2026, Salute: https://www.istat.it/wp-content/uploads/2025/11/01-Salute.pdf ; https://www.istat.it/wp-content/uploads/2026/10/01-Salute.pdf
- ISTAT, Giornata salute mentale 2025: https://www.istat.it/wp-content/uploads/2025/10/Giornata-Salute-Mentale-10-ottobre-4.pdf
- ISTAT, Cause di morte 2023: https://www.istat.it/wp-content/uploads/2026/05/Report-cause-di-morte_Anno-2023.pdf
- Eurostat API (dataset citati): https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/
- INPS, XXII Rapporto annuale: https://www.inps.it/content/dam/inps-site/pdf/dati-analisi-bilanci/rapporti-annuali/xxii-rapporto-annuale/XII_RA_INPS_2023.pdf
- INPS, messaggio 2133/2024 (copia): https://www.informazionefiscale.it/IMG/pdf/15146_messaggio-numero-2133-del-05-06-2024.pdf
- DM 10/7/2025 sul bonus psicologo (copia): https://www.fiscoetasse.com/files/20558/decreto-ministero-salute-del-10072025.pdf
- Camera, Commissione XII, 16/12/2025: https://documenti.camera.it/leg19/resoconti/commissioni/bollettini/pdf/2025/12/16/leg.19.bol0603.data20251216.com12.pdf
- Camera, Doc. XVII-bis n. 7: https://documenti.camera.it/_dati/leg19/lavori/documentiparlamentari/IndiceETesti/017bis/007/INTERO.pdf
- DPA, Relazione al Parlamento 2026: https://www.camera.it/temiap/2026/06/24/OCD177-9062.pdf
- Ministro della salute, Relazione alcol (anno 2024): https://www.camera.it/temiap/2025/11/18/OCD177-8566.pdf
- ISS, consumatori dannosi: https://www.epicentro.iss.it/alcol/apd2026/3%20CONSUMATORI%20DANNOSI%2010_04.pdf
- ADM, Libro Blu 2024, Appendice: https://www.adm.gov.it/portale/documents/20182/261920520/Libro+blu+2024+-+Appendice.pdf/24bcae50-505e-1fcf-75e2-d4b9d5e1f52c
- Osservatorio CPI sul gioco: https://osservatoriocpi.unicatt.it/pubblicazioni/2026/il-gioco-d-azzardo-in-italia-vizio-privato-e-pubblica-virtu.html
- Conferenza Stato-Regioni, atto 118/2025: https://www.statoregioni.it/media/aflog4wi/p-16-csr-atto-rep-n-118-10lug2025.pdf
- ISTAT, anziani 2019: https://www.istat.it/it/files/2021/07/Report-anziani-2019.pdf ; Commissione anziani: https://www.istat.it/it/files/2021/06/rapporto_commissione_anziani.pdf
- Ministero della salute, Annuario SSN 2023: https://www.salute.gov.it/new/sites/default/files/imported/C_17_pubblicazioni_3523_allegato.pdf (copia Wayback: http://web.archive.org/web/20260925095227/https://www.salute.gov.it/new/sites/default/files/imported/C_17_pubblicazioni_3523_allegato.pdf)
- ISTAT, Presidi residenziali: https://www.istat.it/wp-content/uploads/2026/01/Report-Presidi-2023.pdf
- INPS, Osservatorio lavoratori domestici 2025: https://inps.it/it/it/inps-comunica/notizie/dettaglio-news-page.news.2026.06.osservatorio-sui-lavoratori-domestici-i-nuovi-dati.html
- ISTAT, Aiuti dati e ricevuti: https://www.istat.it/wp-content/uploads/2026/07/StatisticaReport_Aiuti-dati-e-ricevuti.pdf
- Camera, Dossier DDL caregiver: https://documenti.camera.it/leg19/dossier/testi/AS0489a.htm
- INPS, invalidità civile e accompagnamento: https://www.inps.it/content/dam/inps-site/pdf/dati-analisi-bilanci/osservatori-statistici/Analisi_pensioni_invalidita_civile_27gen2026.pdf ; https://www.inps.it/content/dam/inps-site/pdf/dati-analisi-bilanci/osservatori-statistici/Analisi_indennita_di_accompagnamento.pdf
- CERGAS, OASI 2025: https://cergas.unibocconi.eu/sites/default/files/media/attach/05_Fosti_et_al_B2_OASI25.pdf
- Commissione europea, 2024 Ageing Report: https://economy-finance.ec.europa.eu/publications/2024-ageing-report-economic-and-budgetary-projections-eu-member-states-2022-2070_en
- BMG, Pflegeversicherung: https://www.bundesgesundheitsministerium.de/fileadmin/Dateien/3_Downloads/Statistiken/Pflegeversicherung/Zahlen_und_Fakten/Zahlen-Fakten_Pflegeversicherung.pdf
- DREES, Panorama 2026: https://drees.solidarites-sante.gouv.fr/publications-communique-de-presse-documents-de-reference/panoramas-de-la-drees/260625-Panoramas-aide-sociale-personnes-agees-ou-handicapees
- Antigone, via Avvenire: https://www.avvenire.it/attualita/pochi-medici-e-attese-lunghissime-curarsi-in-carcere-e-impossibile_108694
- Riparto sanità penitenziaria (DRS Regione Siciliana 1021/2026): https://regione.sicilia.it/index%2ephp/system/files/2026-08/D.R.S.%20n.1021%20del%2011%20agosto%202026.pdf
- Corte costituzionale, sentenza 22/2022: https://www.cortecostituzionale.it/actionSchedaPronuncia.do?anno=2022&numero=22
- ISTAT, Le persone senza dimora (2026): https://www.istat.it/wp-content/uploads/2026/11/Focus_Le-persone-senza-dimora.pdf
- Legge 176/2024: https://www.normattiva.it/eli/stato/LEGGE/2024/11/18/176/ORIGINAL
- fio.PSD, La strage invisibile 2025: https://www.fiopsd.org/wp-content/uploads/2026/01/La_Strage_Invisibile_2025.pdf
- NHS Talking Therapies 2024-25: https://digital.nhs.uk/data-and-information/publications/statistical/nhs-talking-therapies-for-anxiety-and-depression-annual-reports/2024-25
- FHI, Rask psykisk helsehjelp: https://fhi.no/publ/2016/rask-psykisk-helsehjelp-evaluering-av-de-forste-12-pilotene-i-norge
- headspace, studio sugli esiti: https://pmc.ncbi.nlm.nih.gov/articles/PMC10313045/
- Portogallo (Transform): https://transformdrugs.org/drug-decriminalisation-in-portugal-setting-the-record-straight
- Norvegia, gioco (STM Finlandia): https://stm.fi/en/-/gambling-problems-halved-in-norway-thanks-to-successful-policy
- Danimarca, visite preventive: https://pmc.ncbi.nlm.nih.gov/articles/PMC5546330
- ARA Finlandia, senza dimora 2024: https://www.varke.fi/en/document/homeless-people-2024
- Trieste, trattamenti obbligatori: https://www.cambridge.org/core/journals/european-psychiatry/article/compulsory-health-treatment-in-trieste-an-epidemiological-evaluation-of-the-20112013-period/B4ACE6E83256A9492DB5C4A626427AA6
