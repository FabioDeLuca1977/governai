# Una sanità più equa: chi sei conta (istruzione, reddito, età, disabilità, origine, genere)

*Nota di ricerca GovernAI, area 06 (Salute), 29 novembre 2026. Bozza scritta da un agente AI, non rivista da una persona. Script: `dati/script/06d_sanita_gruppi.py` (da `dati/script`: `PYTHONIOENCODING=utf-8 python 06d_sanita_gruppi.py`). Serie: `dati/serie/06d_*.csv` (19 file), registro `_registro_06d.csv`.*
*Etichette: **[Fatto]** = numero letto da una fonte ufficiale; **[Stima]** = calcolo GovernAI sui dati; **[Valutazione]** = giudizio.*

## In breve

1. **Chi ha studiato meno vive meno, e il divario non si chiude.** A 30 anni un uomo con al massimo la licenza media può attendersi 4,2 anni di vita in meno di un laureato; una donna 2,8 anni in meno. Un uomo poco istruito delle Isole vive 5,7 anni meno di un laureato del Nord-est. Tra chi ha poca istruzione le limitazioni gravi sono il 72% più frequenti. [Fatto]
2. **Chi non viene ai servizi è proprio chi ne ha più bisogno.** Il 20% più povero fa la mammografia nei tempi giusti nel 60% dei casi, il 20% più ricco nell'80%. Il quinto più povero rinuncia a una visita per il costo dieci volte più spesso del quinto più ricco. Chi ha una disabilità grave rinuncia sei volte più spesso di chi non ne ha. [Fatto]
3. **Anziani: l'aiuto dipende da dove abiti e da quanto puoi pagare.** L'Italia ha 22 posti in residenza ogni 1.000 persone di 65 anni e più; la media UE è 37. L'ADI raggiunge 19 anziani su 100 in Molise e 3 su 100 in Sardegna. Il 37% degli anziani non autosufficienti è aiutato da una badante pagata dalla famiglia, l'11,8% da un operatore pubblico. [Fatto; Stima per i posti per 1.000]
4. **Le madri straniere arrivano tardi al primo controllo.** Una su dieci fa il primo controllo dopo il primo trimestre (le italiane: meno di 2 su 100), anche se il percorso nascita è gratuito per tutte. La mortalità materna è più alta (10,8 contro 7,4 ogni 100.000 nati vivi). [Fatto]

Il programma ha già molti strumenti (Case della Comunità, budget di cura, salute mentale, prevenzione). **Manca un metodo per andare a cercare chi non viene** (la «medicina d'iniziativa») e **manca la misura delle disuguaglianze per gruppo sociale**: oggi il SSN conta le prestazioni, non chi resta fuori.

---

## 1. Il gradiente sociale della salute

- **[Fatto] Speranza di vita per titolo di studio, 2022.** Uomini a 30 anni: 49,9 anni con al massimo la licenza media, 54,1 con la laurea (**−4,2 anni**). Donne: 54,4 contro 57,2 (**−2,8**). A 65 anni: uomini 18,3 contro 20,9 (−2,6), donne 21,6 contro 23,6 (−2,0). Il divario nasce soprattutto tra 30 e 69 anni, per tumori, malattie cardiovascolari e cause violente. Un uomo poco istruito delle Isole ha a 30 anni 49,1 anni attesi, **5,7 meno** di un laureato del Nord-est (54,8). ISTAT, *Rapporto annuale 2026*, cap. 2, par. 2.5.2, https://www.istat.it/wp-content/uploads/2026/05/Capitolo-2.pdf (`06d_speranza_vita_istruzione.csv`).
- **[Fatto]** ISTAT: tra il 2012 e il 2022 «i gruppi con istruzione bassa beneficiano solo parzialmente dei progressi complessivi della longevità». La disuguaglianza relativa (RII) è più alta in Campania, Sicilia e Calabria, dove si somma alla mortalità più alta; Marche ed Emilia-Romagna hanno bassa mortalità e bassa disuguaglianza (stessa fonte, fig. 2.30).
- **[Stima] Tendenza.** Con le serie Eurostat `demo_mlexpecedu`, che si fermano al 2017, il divario a 30 anni tra uomini poco istruiti e laureati era di 3,7 anni nel 2012 e 3,6 nel 2017, contro i 4,2 ISTAT del 2022. I metodi non coincidono e le serie Eurostat italiane a 65 anni sono instabili: il confronto dice solo che il divario **non si sta riducendo**.
- **[Fatto] Malattie e limitazioni, 2025, persone di 25 anni e più, valori standardizzati per età.** Multimorbilità: 25,2% con al massimo la licenza media, 22,6% con la laurea. Limitazioni nelle attività: 26,2% contro 21,8%. **Limitazioni gravi: 6,7% contro 3,9%**, cioè un rischio più alto del 72%. Tra gli anziani l'indice di salute mentale vale 66,3 con poca istruzione e 69,4 con la laurea (ISTAT, RA 2026, p. 104; `06d_multimorbilita_istruzione.csv`).
- **[Fatto] Salute percepita (EU-SILC).** Tra i 25 e i 64 anni dichiara salute cattiva o molto cattiva il 3,7% di chi ha al massimo la licenza media e lo 0,9% dei laureati (2024); tra gli over 65 il 19,1% contro l'8,7%. Per reddito, tra gli over 65 nel 2025: 17-20% nei due quinti più poveri, 10,0% nel più ricco. Malattie di lunga durata tra gli over 65: 50,5% con poca istruzione, 37,6% con la laurea (2025). Eurostat `hlth_silc_02`, `hlth_silc_10`, `hlth_silc_05` (`06d_salute_cattiva_*`, `06d_cronici_*`). Le serie italiane hanno rotture nel 2016 e nel 2025.
- **[Fatto] Stili di vita.** Chi ha poca istruzione ha un rischio 4,2 volte più alto di essere sedentario e 2,3 volte più alto di essere obeso. Sedentari: 49,4% in Calabria, 14,1% a Bolzano (ISTAT, Audizione alla Camera del 7 luglio 2026, p. 16, https://www.istat.it/wp-content/uploads/2026/07/Istat-Audizione-Commissione-Affari-Sociali_07-luglio-2026.pdf).
- **[Fatto] Genere.** Le donne vivono più a lungo, ma a 65 anni hanno più o meno gli stessi anni in buona salute degli uomini: 10,7 contro 11,0 nel 2023, rispettivamente su 22,6 e 19,7 anni di vita attesi (Eurostat `hlth_hlye`; il 2024 ha una rottura di serie). Hanno più multimorbilità (26,4% contro 21,3%) e rinunciano più spesso alle cure (11,4% contro 8,3%).

## 2. Chi rinuncia alle cure

- **[Fatto]** Nel 2024 il **9,9%** della popolazione (5,8 milioni di persone) ha rinunciato ad almeno una visita o un esame di cui aveva bisogno, contro il 6,4% del 2019. I motivi principali sono le attese e il costo. La rinuncia è al 12,6% tra i 45 e i 64 anni (ISTAT, Audizione 7/7/2026; `06d_rinuncia_istat.csv`).
- **[Fatto] Per reddito (EU-SILC 2025).** Rinuncia per il costo: **3,0%** nel quinto più povero, **0,3%** nel più ricco (10 volte). Per costo, distanza o attesa: 4,4% contro 0,8%. Nel 2015 erano il 14,5% e l'1,2%: il divario si è ridotto molto dopo la crisi, ma risale dal 2024 (Eurostat `hlth_silc_08`; `06d_rinuncia_reddito.csv`).
- **[Fatto] Per disabilità.** Tra i 16 e i 64 anni rinuncia per costo, distanza o attesa l'**8,3%** di chi ha limitazioni gravi e l'1,4% di chi non ne ha (2025). Nel 2019 erano il 5,3% e l'1,0%, e la media UE delle persone con limitazioni gravi è il 6,9% (Eurostat `hlth_dh030`; `06d_rinuncia_disabilita.csv`).

## 3. Prevenzione: lo screening arriva meno a chi ne ha più bisogno

- **[Fatto] EHIS 2019, ultima indagine europea pubblicata** (Eurostat `hlth_ehis_pa*`; `06d_prevenzione_gruppi.csv`). Quota della fascia bersaglio con un esame nei tempi raccomandati, compresi gli esami fatti fuori dai programmi:

| Esame | Licenza media | Laurea | 20% più povero | 20% più ricco | Totale |
|---|---|---|---|---|---|
| Mammografia, 50-69 anni, ultimi 2 anni | 64,8 | 77,7 | 59,7 | 80,1 | 70,9 |
| Pap test, 20-69 anni, ultimi 3 anni | 63,1 | 76,5 | 58,8 | 75,4 | 69,2 |
| Test colon-retto, 50-74 anni, ultimi 2 anni | 33,8 | 38,5 | 26,9 | 42,5 | 36,0 |
| Vaccino antinfluenzale, 65 anni e più | 48,3 | 43,6 | 45,4 | 46,8 | 47,1 |

  Per il vaccino il gradiente per istruzione è rovesciato perché i meno istruiti sono più anziani e quindi più chiamati: l'età confonde il dato.
- **[Fatto] PASSI (ISS), dati più recenti.** Mammografia nei tempi giusti: 77% tra le donne di 50-69 anni nel 2024-2025, di cui il 57% nei programmi organizzati. Screening del colon-retto: 47% nel 2023-2024, con il 62% al Nord e il **30% al Sud**. L'ISS scrive che lo screening organizzato riduce le disuguaglianze: per le donne meno istruite o con difficoltà economiche è spesso l'unica occasione (https://www.epicentro.iss.it/passi/dati/ScreeningMammografico, https://www.epicentro.iss.it/passi/dati/ScreeningColorettale).
- **[Fatto] Un esempio regionale.** In Calabria il Pap test è al 62% tra le donne senza difficoltà economiche e al **37%** tra quelle con molte difficoltà; al 59% tra le italiane e al 36% tra le straniere (PASSI 2023-2024, https://www.epicentro.iss.it/passi/pdf2026/Lo%20screening%20cervicale%20in%20Calabria%20i%20dati%20del%20sistema%20di%20sorveglianza%20PASSI%202023-2024.pdf).
- **[Fatto] Rosolia.** È immune il 36,0% delle immigrate tra i 18 e i 49 anni, contro il 60,2% delle italiane, anche se il vaccino è gratuito. Lo svantaggio resta a parità di condizioni socioeconomiche: l'ISS lo legge come segno di barriere informative, culturali e di orientamento nel sistema (ISS, convegno migranti, 24/9/2026, https://www.epicentro.iss.it/migranti/pdf/ottobre-2026/diapositive/SESSIONE%202%20ISS/Contoli_contributo_sorveglianze_24settembre.pdf).

## 4. Anziani e non autosufficienti

- **[Fatto] ADI per regione, 2023** (Ministero della salute, *Annuario statistico SSN 2023*, ripreso nel Rapporto OASI 2025, tab. 5.8, https://cergas.unibocconi.eu/sites/default/files/media/attach/05_Fosti_et_al_B2_OASI25.pdf; `06d_adi_rsa_regioni.csv`). Casi ADI ogni 100 persone di 65 anni e più: **Italia 8,7**; Molise 18,9, Friuli-Venezia Giulia 15,9, Toscana e Trento 14,3; Piemonte 5,2, Puglia 4,1, Calabria 4,0, **Sardegna 3,4**. Rispetto agli anziani non autosufficienti stimati da CERGAS, la copertura va dal 73% al 10%.
- **[Fatto] Intensità.** Nel 2023 ogni anziano assistito in ADI ha ricevuto in media **14 ore l'anno**, 9 delle quali infermieristiche: circa 9 accessi per caso (Ministero, in OCSE 2025, https://www.oecd.org/it/publications/2025/11/towards-a-structured-and-systemic-integration-of-home-care-for-the-non-self-sufficient-in-italy_c14e88e9/full-report/the-demographic-and-epidemiological-context-and-the-supply-of-home-care_dcb96798.html). [Valutazione] Il target PNRR del 10% conta casi, non persone né ore: si può raggiungere con prese in carico brevi e leggere.
- **[Stima] Posti residenziali.** L'Italia ha **21,8 posti letto in strutture di lungo assistenza ogni 1.000 persone di 65 anni e più** (2024), contro 37,0 nella UE, 41,5 in Spagna, 45,1 in Francia, 53,0 in Germania e 68,0 nei Paesi Bassi (Eurostat `hlth_rs_bdltc` e `demo_pjanbroad`; `06d_posti_ltc_65piu.csv`).
- **[Fatto] Ospiti RSA per regione, 2023.** Ogni 1.000 over 65 sono 57,5 a Bolzano, 53,0 a Trento e 36,8 in Lombardia, ma **2,5 in Campania**, 3,5 in Sardegna e 4,7 in Basilicata (OASI 2025, tab. 5.7). In sostanza nel Mezzogiorno la residenza pubblica o accreditata quasi non esiste.
- **[Fatto] Chi aiuta gli anziani con limitazioni nelle attività di base (ADL)**, PASSI d'Argento 2023-2024: familiari 95,4%, **persona pagata in proprio, per esempio una badante, 37,0%**, contributi economici 21,6%, operatori pubblici dell'ASL o del Comune 11,8%, centro diurno 2,4%. In Italia lavorano più di 1,1 milioni di assistenti personali, regolari e non (CERGAS 2023, in OCSE 2025; `06d_aiuti_anziani_pda.csv`).
- **[Fatto] Chi paga.** Le famiglie pagano di tasca propria il **24,3%** della spesa sanitaria per l'assistenza di lunga durata (2025), contro il 18,5% nella media UE (2024) e il 6% nei Paesi Bassi e in Svezia. Per l'assistenza domiciliare sanitaria la quota è solo del 3,1%: il problema non è il ticket, ma il servizio che manca (Eurostat `hlth_sha11_hchf`; `06d_spesa_ltc_finanziamento.csv`). I conti SHA non comprendono le badanti né la parte sociale della LTC: il peso vero sulle famiglie è molto più alto.
- **[Fatto]** La spesa pubblica per la LTC degli over 65 è scesa dall'1,43% del PIL nel 2020 all'**1,18% nel 2024**; più della metà sono indennità di accompagnamento (RGS, in OASI 2025, tab. 5.10).

## 5. Salute mentale

- **[Fatto]** Nel 2023 i servizi specialistici hanno seguito **854.040 persone** (manca l'Abruzzo), 169,5 ogni 10.000 adulti. Il tasso standardizzato va da **108,5 nelle Marche, 109,4 in Campania e 111,6 in Toscana** a **300,3 in Sardegna e 325,9 in Liguria**, cioè tre volte tanto (Ministero della salute, *Rapporto salute mentale – SISM 2023*, giugno 2024, tab. 7.1.1; `06d_salute_mentale_regioni.csv`). Il sito del Ministero blocca i download automatici; è stata usata una copia identica (https://www.certifico.com/component/attachments/download/42398).
- **[Fatto] Personale e costi.** Le unità psichiatriche pubbliche hanno 29.114 addetti (2023); 06-C5 riporta 30.101 al 2022, ed è meglio aggiornare il dato. Le strutture convenzionate ne hanno altri 12.692. L'assistenza psichiatrica costa 71,9 € l'anno per adulto (2022). Gli accessi in pronto soccorso per patologie psichiatriche sono 573.663, i TSO 4.879 (`06d_salute_mentale_quadro.csv`).
- **[Stima]** 29.114 addetti pubblici fanno circa 49 ogni 100.000 abitanti, contro lo standard storico di 1 operatore ogni 1.500 abitanti (66,7; Progetto obiettivo 1998-2000). Mancano circa 10.000 operatori, il che conferma l'ordine di grandezza di 06-C5.
- **[Fatto] Chi viene seguito.** Il 44,6% degli utenti ha al massimo la licenza media e il 6,8% è laureato, ma per il 27,1% il titolo di studio è «non noto». Il 14,1% è disoccupato. Gli stranieri residenti in trattamento sono 40.520, cioè 104,4 ogni 10.000 stranieri residenti (tab. 7.1.3, fig. 7.1.7-7.1.8).
- **[Fatto, fonte non ministeriale] Ragazzi.** Nel 2022 erano attivi circa **403 posti letto di neuropsichiatria infantile**, contro un fabbisogno stimato di oltre 700 (Coordinamento nazionale dei primari NPIA, in Quotidiano Sanità). Non esiste un dato ministeriale pubblico.

## 6. Migranti e madri straniere

- **[Fatto] CeDAP 2024.** Il **20,5%** dei parti riguarda madri straniere, più del 30% in Emilia-Romagna, Liguria e Marche. Le madri straniere fanno il primo controllo dopo il primo trimestre nel **9,8%** dei casi, le italiane nell'1,7%. Hanno più spesso un'istruzione medio-bassa (42,2% contro 21,9%) e sono più spesso casalinghe (50,5% contro 16,2%). Per titolo di studio, fra tutte le madri, il controllo tardivo riguarda il 10% di chi ha la licenza elementare o nessun titolo e il 3% di chi ha un titolo alto. Il cesareo è meno frequente tra le straniere (27,2% contro 30,4%) (https://www.epicentro.iss.it/materno/cedap-2024; rapporto: https://www.salute.gov.it/new/it/pubblicazione/certificato-di-assistenza-al-parto-cedap-analisi-dellevento-nascita-anno-2024/).
- **[Fatto] Mortalità materna, ItOSS 2011-2021:** **10,8** ogni 100.000 nati vivi tra le straniere (15,3 tra le africane) e 7,4 tra le italiane. Nei casi gravi segnalati la barriera linguistica pesa in oltre un terzo (https://www.epicentro.iss.it/materno/pdf/Infografica-Equita-assistenza-percorso-nascita.pdf; `06d_nascita_stranieri.csv`).
- **[Fatto] Irregolari (codice STP).** **Non esiste un dato nazionale pubblico** su quanti codici STP o ENI sono rilasciati, né sulle prestazioni erogate. Le regole cambiano da Regione a Regione, per esempio sul pediatra per i figli dei genitori senza permesso (SIMM-NAGA, V Rapporto, ottobre 2024, https://simmweb.it, non scaricabile in automatico).

## 7. Donne e consultori, persone con disabilità

- **[Fatto] Consultori.** L'Italia ha in media **un consultorio familiare ogni 32.325 residenti** (ISS, Indagine nazionale 2018-2019), contro lo standard di uno ogni 20.000 della legge 34/1996. Solo 5 Regioni e una Provincia autonoma stanno sotto i 25.000 residenti (https://www.epicentro.iss.it/consultori/indagine-2018-2019). [Stima] Per arrivare allo standard servirebbero circa 1.100 sedi o équipe in più. Dopo il 2019 non c'è un aggiornamento ufficiale.
- **[Fatto] Persone con disabilità:** rinunciano alle cure 6 volte più spesso (par. 2). [Fatto] Secondo l'ISTAT nel 2022 solo l'1,4% delle persone con disabilità ha ricevuto l'ADI e il 5% l'assistenza domiciliare sociale (in OCSE 2025). Non ci sono dati nazionali su screening, accesso ginecologico o ospedaliero delle persone con disabilità.
- **[Fatto] Medicina di genere.** Esistono la legge 3/2018, art. 3, e un piano attuativo del 2019, ma nessun indicatore nazionale pubblico di risultato. [Valutazione]

## 8. Come si ripartiscono i soldi

- **[Fatto]** Dal 2023 il FSN si ripartisce così: il **98,5%** per popolazione pesata per età, lo **0,75%** per la mortalità sotto i 75 anni, lo **0,75%** per un indice di deprivazione (povertà relativa, bassa istruzione, disoccupazione, con pesi uguali) (DM 30/12/2022; Camera dei deputati, https://temi.camera.it/leg19/post/i-criteri-di-riparto-del-fabbisogno-sanitario-nazionale.html). Sul FSN 2027 da 146,3 mld, lo 0,75% vale circa 1,1 mld [Stima]. Secondo l'UPB il criterio di deprivazione è quello che ha spostato di più (Focus 3/2024).
- **[Fatto]** La rinuncia alle cure è entrata nel 2024 nel Nuovo sistema di garanzia dei LEA solo come indicatore «di contesto» per l'equità (ISTAT, Audizione 2026). Nessun indicatore LEA misura gli esiti per titolo di studio, reddito o cittadinanza.

---

## Che cosa i dati non dicono

- **Il gradiente per reddito dentro i servizi.** Nessun flusso del SSN (SDO, SIAD per l'ADI, SISM, screening) registra reddito o ISEE. Il titolo di studio compare nel SISM, ma per il 27% degli utenti è ignoto. Il collegamento tra i decessi ISTAT e il Registro di base degli individui mostra che l'incrocio con l'istruzione si può fare, ma non viene fatto per i flussi sanitari.
- **Rinuncia: due misure molto diverse.** L'ISTAT stima il 9,9%, EU-SILC l'1,9% (costo, distanza o attesa) perché le domande sono diverse. Per i confronti UE si usa EU-SILC, per la dimensione del problema l'ISTAT.
- **EHIS è del 2019.** La nuova indagine europea (2025) non è ancora pubblicata. PASSI è più recente, ma sul sito non pubblica le percentuali nazionali per istruzione e difficoltà economiche: le mostra solo nei grafici delle schede regionali.
- **ADI: casi, non persone.** Chi ha più prese in carico nell'anno conta più volte. Non esiste una base dati che leghi le persone non autosufficienti all'ADI e al SAD (OCSE 2025). Le «coperture» sui non autosufficienti usano una stima di prevalenza (EHIS 2019), non un conteggio. La percentuale di Agenas per il 2024 (10,9%, citata dalla stampa) non è verificata su fonte primaria.
- **Salute mentale: domanda o offerta?** Le differenze regionali (da 108 a 326 ogni 10.000) dipendono molto da quanti servizi ci sono e da come le Regioni registrano i dati, non solo dal bisogno. Il tasso degli stranieri (104,4) è grezzo e quello generale (169,5) è standardizzato: non si possono confrontare direttamente. Mancano i dati pubblici sulle attese per la prima visita.
- **Neuropsichiatria infantile:** posti letto e utenti non hanno un flusso nazionale pubblico; il dato di 403 posti viene da una società scientifica.
- **Migranti irregolari:** nessun numero nazionale su STP ed ENI. Le sorveglianze PASSI intervistano solo residenti iscritti al SSN che parlano italiano, quindi sottostimano le disuguaglianze.
- **Badanti e spesa delle famiglie per la LTC:** non sono nei conti SHA; per gli 1,1 milioni di assistenti esistono solo stime (CERGAS, DOMINA).
- **Persone con disabilità:** non ci sono dati nazionali su screening, accessibilità degli ambulatori e attese.
- **Causalità:** il gradiente per istruzione riflette anche lavoro, casa, territorio e comportamenti. Una parte non dipende dal SSN, e i dati non dicono quale quota sia evitabile con i servizi.

---

## Azioni candidate

Il programma copre già l'offerta (CdC 06-C3, ADI 06-C8, budget di cura 06-C4, salute mentale 06-C5, fondo prevenzione 06-C6, progetto di vita 02-C5). Le azioni proposte aggiungono **chi va cercato** e **come si misura**, e usano dove possibile i fondi già previsti. [Stima] per tutti i costi.

| # | Azione | Che cosa cambia | Costo o risparmio l'anno | Sovrapposizioni |
|---|---|---|---|---|
| 1 | **Chiamata attiva per chi non risponde agli screening** | Ogni ASL incrocia l'anagrafe degli assistiti con gli inviti. Chi non risponde riceve un secondo invito, una telefonata da un'ostetrica o un infermiere e, per il colon, il test inviato a casa; le fasce orarie sono libere nelle CdC e c'è mediazione linguistica. Si parte dai distretti con alta deprivazione e dal Sud (colon 30%). Obiettivo: ridurre di metà il divario tra il quinto più povero e quello più ricco (oggi 20 punti per la mammografia). | 0,08-0,15 mld: circa 2 milioni di kit a 15 €, 1,5 milioni di telefonate a 5 €, gli esami e gli approfondimenti in più. Nessun risparmio contato; dà diagnosi più precoci | Si finanzia **dentro il fondo di 0,3 mld di 06-C6**, aggiungendo al riparto (oggi solo «coperture sotto la soglia LEA») un criterio di equità. Non è un costo nuovo se 06-C6 PIENA passa |
| 2 | **Medicina d'iniziativa per le malattie croniche** | Da fascicolo sanitario, esenzioni e farmaci si fa una lista delle persone con diabete, scompenso o BPCO che non hanno controlli da oltre 12 mesi. L'infermiere di famiglia le chiama e le prende in carico, con priorità ai meno istruiti e a chi vive solo. Contratto di prossimità con un indicatore: «cronici senza controllo» | 0,02-0,04 mld per sistemi e analisi dei dati; il personale è già in 06-C2/06-C3. Ricoveri evitabili misurati, non usati come copertura | Diventa un **articolo di 06-C3** (quota a risultato) e usa le squadre di **06-C8** a domicilio |
| 3 | **Misurare le disuguaglianze: rapporto annuale e indicatori LEA di equità** | Il titolo di studio (Registro di base ISTAT) e la fascia ISEE (INPS), in forma anonima, si collegano a SDO, SIAD, SISM, CeDAP e screening. Si pubblica ogni anno un rapporto per Regione e ASL: chi rinuncia, chi è chiamato e chi no. Nel Nuovo sistema di garanzia entrano 3-4 indicatori di divario (screening per istruzione, primo controllo tardivo delle straniere, ADI per non autosufficiente e ore). Si conta l'ADI in persone e ore, non in casi | 0,003-0,005 mld (ISTAT, Agenas, ISS); serve un parere del Garante privacy | Rafforza gli indicatori di **06-C3, 06-C5, 06-C6, 06-C8**. La quota di deprivazione nel riparto FSN (oggi 0,75%, circa 1,1 mld) potrebbe salire: **è una scelta politica**, a costo zero ma con Regioni che perdono |
| 4 | **Percorso nascita e consultori per chi arriva da fuori** | Ogni punto nascita e consultorio con più del 20% di madri straniere ha mediatori linguistico-culturali. Al primo test di gravidanza, all'esenzione o all'iscrizione al SSN parte un contatto attivo del consultorio. Regole nazionali uniche per STP ed ENI, compreso il pediatra per i figli dei genitori senza permesso. Le funzioni consultoriali vanno nelle CdC hub per avvicinarsi allo standard di 1 ogni 20.000. Obiettivo: primo controllo tardivo delle straniere dal 9,8% al 5% | Mediatori: circa 1.000 a tempo pieno × 40.000 € = 0,04 mld. Consultori nelle 1.038 CdC hub con ostetrica e psicologo: 0,10-0,15 mld (allo standard pieno circa 0,25) | La parte consultori si appoggia a **06-C3** (spazi) e **06-C5** (psicologo di base). È nuova la parte su mediatori e STP |
| 5 | **Percorsi di cura accessibili per le persone con disabilità** | In ogni ASL un percorso ospedaliero dedicato (modello DAMA: accoglienza, sedazione, esami concentrati in un giorno), con ginecologia e mammografi accessibili. Nel progetto di vita entra un «piano di salute» annuale con screening e controlli. Obiettivo: rinuncia delle persone con limitazioni gravi dall'8,3% sotto il 5% | Circa 110 percorsi × 0,3 mln = 0,03-0,04 mld l'anno, più 0,05 mld una tantum per le attrezzature | Si integra con **02-C5**: il piano di salute diventa un contenuto obbligatorio del progetto di vita, senza un'altra valutazione |

**Modifiche a schede esistenti, senza nuove azioni:**
- **06-C3, art. 4:** l'obiettivo dell'ADI al 10% degli over 65 va espresso in persone e ore, con un minimo per non autosufficiente, e con la perequazione verso Sardegna, Calabria, Puglia e Piemonte (dal 3,4 al 5,2 ogni 100). Il dato di base, oggi «da verificare», è **8,7 casi ogni 100 over 65 nel 2023**.
- **06-C4:** lo standard RSA va accompagnato da un obiettivo territoriale. Nel Mezzogiorno i posti sono tra 2,5 e 9 ogni 1.000 over 65, contro i 21,8 della media nazionale (che è già metà di quella UE). Senza questo, il budget di cura al Sud diventa solo denaro per pagare una badante.
- **06-C5:** il personale DSM va aggiornato a 29.114 (2023). Serve un indicatore pubblico su posti e attese della neuropsichiatria infantile, che oggi non esiste.

**Ordine di grandezza complessivo** [Stima]: 0,2-0,4 mld l'anno, di cui 0,08-0,15 dentro il fondo già previsto da 06-C6 e 0,1-0,15 sovrapposti a 06-C3. Il costo davvero aggiuntivo è circa **0,1-0,2 mld**. Nessun risparmio è contato come copertura.

## Le scelte politiche che i dati non decidono [Valutazione]

1. **Quanto pesare la deprivazione nel riparto del FSN** (oggi 0,75%): sposta risorse verso il Mezzogiorno e toglie a Lombardia, Veneto ed Emilia-Romagna.
2. **Quanto collegare i dati sanitari a istruzione e ISEE**: è necessario per misurare le disuguaglianze, ma va bilanciato con la privacy.
3. **Accesso degli irregolari**: se uniformare al livello delle Regioni più aperte (pediatra per i minori STP, medicina di base) o lasciare la scelta alle Regioni.
4. **Residenza contro domicilio per gli anziani del Sud**: costruire posti RSA dove non ci sono o puntare tutto su ADI e badanti regolari.
