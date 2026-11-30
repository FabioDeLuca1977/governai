# Una scuola più equa: chi sei conta (disabilità, origine, genere, lingua)

*Nota di ricerca GovernAI, area 05 (Istruzione), 30 novembre 2026. Bozza scritta da un agente AI, non rivista da una persona. Script: `dati/script/05d_scuola_gruppi.py` (da `dati/script`: `PYTHONIOENCODING=utf-8 python 05d_scuola_gruppi.py`). Serie: `dati/serie/05d_*.csv` (15 file), registro `_registro_05d.csv`.*
*Etichette: **[Fatto]** = numero letto da una fonte ufficiale o da uno studio pubblicato; **[Stima]** = calcolo GovernAI sui dati; **[Valutazione]** = giudizio.*

## In breve

1. **Il sostegno è cresciuto in quantità, non in stabilità.** Gli alunni con disabilità sono 377.000, il 4,8% degli iscritti, quasi il doppio di dieci anni fa. Ci sono 1,4 alunni per docente di sostegno, meglio del rapporto di 2 previsto dalla legge. Però il 59% dei docenti di sostegno è a tempo determinato (era il 29% nel 2015/16), il 22% non è specializzato e il 58% degli alunni cambia insegnante da un anno all'altro. [Fatto]
2. **Il problema è diverso al Nord e al Sud.** Al Nord mancano i docenti specializzati: il 32% dei posti va a docenti senza titolo e il 26% non è assegnato al primo giorno di scuola. Nel Mezzogiorno i docenti sono specializzati (l'89%), ma mancano scuole accessibili (35%) e assistenti; le famiglie ricorrono al TAR quasi il doppio che al Nord. [Fatto]
3. **Gli alunni con background migratorio restano indietro, e non solo per la lingua.** Sono 915.000 (11,2%), due su tre nati in Italia. È in ritardo scolastico il 26% contro l'8% degli italiani, e il 48% contro il 16% alle superiori. A parità di voto all'esame di terza media scelgono il liceo meno spesso degli italiani: con 8, il 49% contro il 60%. Lascia la scuola presto il 26% dei giovani stranieri, il 30% dei maschi, contro il 7% degli italiani. [Fatto]
4. **Il divario di genere in matematica nasce in seconda elementare.** Le bambine perdono 3,6 punti già in II primaria, 7,3 in V e 8,7 in terza media, a parità di condizioni. Nel PISA 2025 i ragazzi sono avanti di 17 punti in matematica e le ragazze di 28 in lettura. I ragazzi però lasciano la scuola più spesso (10,1% contro 6,2%). [Fatto]

Il programma ha già la quota svantaggio (05-C7), le squadre contro la dispersione con mediazione e il ponte CPIA (05-C1) e il progetto di vita (02-C5). **Non ha niente sul sostegno scolastico, sull'italiano come lingua seconda dentro la scuola, sui pregiudizi nell'orientamento né sul divario di genere in matematica.** Sono i quattro vuoti che questa nota prova a riempire.

---

## 1. Alunni con disabilità

### Quanti sono e che cosa ricevono

- **[Fatto] Numeri e tendenza.** Nel 2024/25 gli alunni con disabilità sono circa **377.000**, il **4,8%** degli iscritti, con 18.000 in più dell'anno prima (+5%). Dieci anni fa erano il 2,6%. La quota è del 6% alla primaria e alle medie, del 3,4% all'infanzia e del 3,7% alle superiori. Ci sono 236 maschi ogni 100 femmine. Le diagnosi più frequenti sono la disabilità intellettiva e i disturbi dello sviluppo psicologico, ciascuna nel 36% dei casi. ISTAT ne attribuisce la crescita a più diagnosi e certificazioni, a più domanda delle famiglie e a più attenzione della scuola (ISTAT, *L'inclusione scolastica degli alunni con disabilità, a.s. 2024-2025*, 27/5/2026, pp. 1-2, https://www.istat.it/wp-content/uploads/2026/05/Statistica-Report_Alunni-con-disabilita_AS-24-25.pdf; `05d_disabilita_quota_iscritti.csv`, `05d_disabilita_indicatori.csv`).
- **[Fatto] Docenti e ore.** I docenti per il sostegno sono più di **261.000** (250.000 nella scuola statale), il 6% in più dell'anno prima. Nella scuola statale ci sono **1,4 alunni per docente**, contro i 2 indicati dalla legge 244/2007; nel 2009/10 erano 2,09. Ogni alunno riceve in media **15,8 ore** di sostegno alla settimana: 17,4 nel Mezzogiorno e 14,3 al Nord. Eppure nel Mezzogiorno fa ricorso al TAR per avere più ore il **5,3%** delle famiglie, contro il 2,9% del Nord (ISTAT, p. 3; MIM, *Focus Alunni con disabilità aa.ss. 2021/22-2022/23*, graf. 12, https://www.mim.gov.it/documents/20182/8938897/Focus_Alunni+con+disabilit%C3%A0+aa.ss.202122_202223.pdf).
- **[Fatto] I docenti di sostegno sono il 23,1% di tutti i docenti** nel 2022/23 (8,6% nel 2001/02) (MIM, Focus, graf. 14).

### Stabilità, specializzazione, continuità

- **[Fatto] Precarietà.** Nel 2022/23 su 217.796 docenti di sostegno **129.298 erano a tempo determinato (59,4%)** e 88.498 di ruolo. Nel 2015/16 era di ruolo il **70,6%**: in sette anni il rapporto si è rovesciato (MIM, Focus, graf. 17-18; `05d_sostegno_contratti.csv`). Il motivo sono i **posti in deroga**, attivati anno per anno oltre l'organico. Il Focus MIM di avvio 2024/25 ne conta 79.083 su 205.253 posti, ma è un dato provvisorio al 5 settembre (tab. 13, https://www.mim.gov.it/documents/20182/8426729/Principali+dati+della+scuola+-+Focus+avvio+anno+scolastico+2024-2025.pdf; `05d_posti_sostegno_regioni.csv`). A consuntivo, secondo Tuttoscuola su dati del Portale unico MIM, i posti in deroga del 2024/25 sono **125.462**, contro 33.371 nel 2015/16 (fonte secondaria, da verificare sul Portale).
- **[Fatto] Specializzazione.** È specializzato il **78%** dei docenti di sostegno: era il 63% nel 2019/20 e il 73% nel 2023/24. Restano **57.000** docenti senza titolo, presi dalle liste dei docenti curricolari. Sono il **32% al Nord** e l'11% nel Mezzogiorno: si va dal 38% del Piemonte e dal 37,6% della Valle d'Aosta al 6% della Campania e al 5% del Molise. Mancano soprattutto all'infanzia e alla primaria, con il 27-28% (ISTAT, p. 3 e tav. 2; `05d_sostegno_regioni.csv`).
- **[Fatto] Ritardi.** All'inizio dell'anno il **22,3%** dei docenti di sostegno non era ancora assegnato: 25,8% al Nord, 22,8% al Centro, 18,6% nel Mezzogiorno. Al 10 ottobre ne mancava ancora il 10,2%, con il 14,7% in Lombardia e il 12,8% nel Lazio (ISTAT, fig. 1 e tav. 3).
- **[Fatto] Continuità.** Il **58%** degli alunni ha cambiato docente di sostegno rispetto all'anno prima, il 70% all'infanzia. Il 9,4% lo ha cambiato durante l'anno. In tutto lo ha cambiato il **59,7%**. Il dato è stabile nel tempo e uguale in tutto il Paese (ISTAT, pp. 1, 4).
- **[Valutazione]** Il numero di docenti non è il problema: l'Italia ne ha più di quanti la legge chieda. Il problema è che più di metà è a tempo determinato, che al Nord uno su tre non ha la formazione, e che ogni anno più di metà degli alunni ricomincia con una persona nuova. La deroga annuale costa quasi quanto un posto stabile, ma produce discontinuità.

### Assistenti, ausili, edifici

- **[Fatto] Assistenti all'autonomia e alla comunicazione (AEC).** Sono circa **85.000** (+7%) e li pagano i Comuni (alle superiori le Regioni o le ex Province). Solo il 4,1% conosce la lingua dei segni. Ci sono 4 alunni per assistente, ma si va da **2,3 in Valle d'Aosta e 2,6 in Sicilia a 7,3 in Veneto, 7,4 in Friuli-Venezia Giulia e 9,3 a Bolzano**. Il **4,3%** degli alunni avrebbe bisogno dell'assistente e non lo ha, il 4,9% nel Mezzogiorno. In tutto **18.000 alunni** sono senza l'assistenza di cui hanno bisogno (AEC o assistente igienico-personale) (ISTAT, p. 4 e tav. 4).
- **[Fatto] Ausili.** Il 31% degli alunni avrebbe bisogno di almeno un ausilio didattico che non ha. Nel 14% dei casi il computer o il tablet lo porta la famiglia (ISTAT, p. 6).
- **[Fatto] Accessibilità.** È accessibile per la disabilità motoria solo il **40%** delle scuole: 44% al Nord, **35% nel Mezzogiorno**, 29% in Liguria e 30% in Campania (il dato esclude le scuole che non hanno risposto, il 19%). Ha segnali visivi per sordi il 16,5% delle scuole; mappe a rilievo e percorsi tattili l'**1,2%**. Nell'anno solo il **12%** delle scuole ha fatto lavori contro le barriere (ISTAT, p. 12 e tav. 9).
- **[Fatto] Inclusione vera.** Per il 19% degli alunni il sostegno è solo individuale, fuori dal gruppo classe. Il 19% delle scuole ha le postazioni adattate solo nell'aula di sostegno. Partecipa alle gite con pernottamento il 59% degli alunni con disabilità, il **46% nel Mezzogiorno** (ISTAT, pp. 5, 7, 8).

### Il progetto di vita e l'uscita dalla scuola

- **[Fatto]** Al 31 ottobre il PEI non era pronto per il **17%** degli alunni. Solo per il **40%** il PEI è coerente con un progetto di vita: il **55% non ha un progetto di vita formalizzato** (ISTAT, p. 9).
- **[Fatto]** Alle superiori il **37%** degli alunni con disabilità segue un percorso con prove non equipollenti, che non porta al diploma ma a un attestato di competenze (ISTAT, p. 10).
- **[Valutazione]** Questi dati collegano direttamente la scuola alla scheda 02-C5: il progetto di vita oggi manca per più di metà degli alunni, e il passaggio dalla scuola al lavoro parte senza un piano.

### Quanto costa

- **[Stima]** La spesa per i docenti di sostegno è di circa **8-10 miliardi l'anno**: tra 220.000 e 250.000 docenti per un costo medio di 38.000-42.000 euro (stipendio più oneri, con i supplenti pagati fino al 30 giugno). Le stime precedenti, intorno ai 5 miliardi, si riferiscono a quando i posti erano circa 140.000 (Corte dei conti, dati 2016, ripresa dalla stampa) e a un'analisi dell'Istituto Bruno Leoni del 2023 (https://www.brunoleoni.it/wp-content/uploads/2023/12/IBL_Focus_342-Alfieri.pdf). **Non ho trovato una stima ufficiale recente** di RGS, UPB o Corte dei conti.
- **[Stima]** Un posto in deroga dato a un supplente fino al 30 giugno costa circa 10/12 di un posto di ruolo. Trasformarlo in organico stabile costa circa **6.000-8.000 euro in più l'anno** (luglio e agosto, poi gli scatti di anzianità), non il prezzo di un posto nuovo.

### La specializzazione: quanti posti si formano

- **[Fatto]** Il DM 436 del 26/6/2025 ha autorizzato **35.784 posti** per il X ciclo del TFA sostegno universitario. A questi si aggiungono i percorsi da 40 CFU per chi ha tre anni di servizio sul sostegno senza titolo, gestiti da INDIRE (**5.850 posti**) e dalle università (20.700), e quelli per chi si è specializzato all'estero (fonti secondarie: Orizzonte Scuola e Tecnica della Scuola, 2025, https://www.orizzontescuola.it/tfa-sostegno-x-ciclo-2025-si-accede-anche-senza-servizio-e-il-corso-ordinario/). Il TFA costa di solito 3.000-3.500 euro e lo pagano i candidati.
- **[Valutazione]** I posti di formazione ci sono, ma sono distribuiti per ateneo e non per fabbisogno regionale. Il 32% di docenti senza titolo al Nord significa che i nuovi specializzati non vanno dove servono, oppure non restano.

## 2. Alunni con background migratorio

### Quanti sono

- **[Fatto]** Nel 2022/23 gli alunni con cittadinanza non italiana sono **914.860**, l'**11,2%** degli iscritti, contro il 2,7% del 2002/03. Gli italiani sono calati di 478.000 in cinque anni e gli stranieri sono cresciuti di 57.000. Per il 2024/25 il MIM ne stima 864.425 nelle sole scuole statali, il 12,2% (MIM, *Gli alunni con cittadinanza non italiana a.s. 2022/2023*, agosto 2024, tav. 1-2; copia integrale: https://immigrazione.it/docs/2024/alunni-non-italiani-22-23.pdf; Focus avvio 2024/25, tab. 11; `05d_cni_serie.csv`). È l'ultimo notiziario nazionale pubblicato.
- **[Fatto] Seconda generazione.** È nato in Italia il **65,4%** degli alunni senza cittadinanza (598.745): l'81% all'infanzia, il 69% alla primaria, il 51% alle superiori. È il primo calo dopo anni di crescita, per l'arrivo di nuovi alunni: **29.186** sono entrati per la prima volta nella scuola italiana nel 2022/23, il 52% in più dell'anno prima (tav. 7-8).
- **[Fatto] Concentrazione.** Il 3,7% delle scuole ha almeno il 40% di alunni stranieri; in Emilia-Romagna l'8,4% e in Lombardia il 7,4%. In Sardegna, Sicilia e Campania circa una scuola su tre non ne ha nessuno (tav. 20).

### Ritardo, scelte, abbandono

- **[Fatto] Ritardo.** È in ritardo di almeno un anno il **26,4%** degli alunni stranieri contro il **7,9%** degli italiani. Alle superiori sono il **48,0% contro il 16,0%**. Il ritardo esplode tra i 14 e i 15 anni, dal 30,0% al 46,7%: è il primo biennio delle superiori. A 18 anni è in ritardo il 59% dei ragazzi stranieri e il 47% delle ragazze. Dieci anni fa a 18 anni era il 72,6% (MIM, graf. 14-15, tav. 31; `05d_cni_ritardo.csv`).
- **[Fatto] Scelta della scuola superiore.** Dopo la terza media si iscrive al liceo il **37,2%** degli stranieri contro il **57,5%** degli italiani; a un professionale il 20,1% contro l'11,7%. Una parte del divario viene dai voti: il 62,1% degli stranieri esce con 6 o 7, contro il 37,2% degli italiani. **Ma a parità di voto il divario resta**: con 8 sceglie il liceo il 49,0% degli stranieri e il 59,8% degli italiani; con 9 il 69,1% e il 79,8% (MIM, tav. 27; `05d_cni_scelte_percorso.csv`).
- **[Fatto] Lo stesso risultato con dati di ricerca.** Carlana, La Ferrara e Pinotti mostrano che a parità di risultati INVALSI in prima media i ragazzi stranieri scelgono meno spesso i licei e i tecnici. Il divario arriva a **16 punti percentuali nel quinto con i risultati migliori**; per le ragazze è piccolo (*Goals and Gaps: Educational Careers of Immigrant Children*, Econometrica 90(1), 2022, https://doi.org/10.3982/ECTA17458).
- **[Fatto] Abbandono precoce.** Nel 2025 ha lasciato presto la scuola il **26,2%** dei giovani stranieri di 18-24 anni, contro il **6,7%** degli italiani: il **30,4% dei maschi** stranieri e il 20,6% delle femmine. Nel 2019 erano il 36,3%: il dato migliora, ma il divario resta di quasi 4 a 1. Nella UE i giovani stranieri sono al 23,6% (Eurostat `edat_lfse_01`; `05d_elet_cittadinanza.csv`).
- **[Fatto] Coorte INVALSI.** Di chi ha fatto la prova di terza media nel 2021, a giugno 2026 è in regola il 77% dei nativi, il **54%** della seconda generazione e il **41%** della prima. Ha abbandonato il 6,2% dei nativi, il 12,7% della seconda generazione e il **16,9%** della prima; è in formazione professionale regionale (IeFP) il 19,9% della prima generazione (INVALSI, *Rapporto prove INVALSI 2026*, tav. 9.2, https://invalsi-areaprove.cineca.it/docs/2026/Rilevazioni_Nazionali/Rapporto/Rapporto_Prove_INVALSI_2026.pdf; `05d_invalsi_coorte_2021.csv`). INVALSI avverte che le stime per prima e seconda generazione hanno un'incertezza non trascurabile.

### Apprendimenti

- **[Fatto] INVALSI 2026, a parità di sesso, regolarità, condizione sociale e territorio** (`05d_invalsi_divari.csv`). In II e V primaria il divario si misura in punti percentuali di risposte corrette, dalla terza media in punti della scala INVALSI:

| Grado | Italiano: 1ª generazione | Italiano: 2ª generazione | Matematica: 1ª | Matematica: 2ª |
|---|---|---|---|---|
| II primaria | −19,1 | −14,6 | −14,1 | −12,4 |
| V primaria | −16,2 | −9,3 | −9,6 | −5,3 |
| III media | **−22,9** | −13,6 | −13,0 | −7,5 |
| II superiore | −13,8 | −7,0 | −6,4 | −3,6 |
| V superiore | −8,3 | −6,9 | −2,1 | −3,1 |

  In terza media il divario in italiano della prima generazione equivale a circa **due anni di scuola**; per la seconda generazione a circa un anno (Rapporto INVALSI 2026, pp. 61-62). **La seconda generazione, nata e cresciuta in Italia, perde ancora quasi un anno in italiano**: il problema non è solo la lingua di chi arriva, ma la lingua dello studio. In inglese invece gli alunni con background migratorio vanno meglio dei nativi (+14,3 punti nell'ascolto in terza media per la seconda generazione). Il divario si riduce alle superiori anche perché chi va peggio ha già lasciato la scuola.
- **[Fatto] Dispersione implicita.** Alla fine della terza media non raggiunge i livelli minimi il **22,5%** degli alunni di prima generazione, l'11,5% degli italiani e il 10,3% della seconda generazione (INVALSI 2026, p. 184; `05d_invalsi_dispersione_implicita.csv`).

### Italiano come lingua seconda: che cosa c'è oggi

- **[Fatto]** L'art. 11 del DL 71/2024 consente dal 2025/26 di assegnare un docente di italiano per stranieri **solo alle classi dove almeno il 20% degli alunni è appena arrivato e non sa l'italiano**, «nei limiti delle risorse di organico disponibili». Prevede anche il test di ingresso secondo il QCER, con l'aiuto dei CPIA, e corsi extracurricolari pagati con i fondi europei del PN Scuola 2021-27 (Camera, dossier D24071, art. 11, https://documenti.camera.it/leg19/dossier/testi/D24071.htm).
- **[Stima]** Chi entra per la prima volta nella scuola italiana è lo **0,4%** degli alunni (29.186 su 8,2 milioni). Una classe con il 20% di neoarrivati è rarissima: lo nota lo stesso dossier della Camera. La norma raggiunge quindi pochissimi alunni.
- **[Fatto, fonte secondaria]** I docenti di ruolo della classe di concorso A023 (italiano per stranieri) sono circa **762**, soprattutto nei CPIA, e spesso usati per altro (Orizzonte Scuola, 2025, https://www.orizzontescuola.it/tetto-30-alunni-stranieri-il-nodo-dei-docenti-a023-italiano-come-seconda-lingua-pochi-instabili-e-spesso-utilizzati-per-altro/). Non esiste un dato nazionale sulle ore di italiano L2 date agli alunni.

### Il pregiudizio dei docenti: che cosa dicono gli esperimenti italiani

- **[Fatto]** Nelle medie italiane i docenti danno **voti più bassi agli alunni stranieri rispetto agli italiani con gli stessi risultati** nelle prove INVALSI, che sono corrette alla cieca. I docenti di matematica con stereotipi impliciti più forti (misurati con il test IAT) danno voti più bassi agli stranieri. **Far conoscere al docente il proprio risultato IAT prima degli scrutini riduce il divario nei voti.** In un secondo esperimento un messaggio generico contro i pregiudizi funziona altrettanto in media, ma i docenti con i pregiudizi più forti cambiano comportamento solo con il proprio risultato (Alesina, Carlana, La Ferrara, Pinotti, *Revealing Stereotypes: Evidence from Immigrants in Schools*, American Economic Review 114(7), 2024, https://www.aeaweb.org/doi/10.1257/aer.20191184).
- **[Fatto]** Un programma di tutoraggio e orientamento per gli alunni stranieri più bravi delle medie, con 13 incontri di orientamento e fino a 55 ore di tutoraggio, valutato con un esperimento casuale in 145 scuole, ha prodotto per i ragazzi **una probabilità di ripetere più bassa del 44%** e una probabilità più alta del **12%** di iscriversi a un liceo o a un tecnico. Il loro percorso è diventato uguale a quello degli italiani. Anche i docenti hanno cambiato il consiglio orientativo. Nessun effetto medio sulle ragazze, che già sceglievano come le italiane, e un effetto positivo anche sui compagni stranieri (Carlana, La Ferrara, Pinotti 2022, cit.).

## 3. Genere

- **[Fatto] Matematica.** A parità di condizioni le bambine sono indietro di **3,6 punti** già in II primaria, di 7,3 in V primaria, di **8,7 punti in terza media** (circa mezzo anno di scuola), di 5,8 in seconda superiore e di 4,5 all'ultimo anno. INVALSI scrive che un divario così precoce richiede misure «già dai primissimi anni di scuola». In italiano le ragazze vanno meglio dalla terza media in poi, di 4,7-5,9 punti (Rapporto INVALSI 2026, capp. 2-6; `05d_invalsi_divari.csv`).
- **[Fatto] PISA 2025.** In matematica i ragazzi quindicenni sono avanti di **17 punti** e nel problem solving computazionale di 22. Le ragazze sono avanti di 28 punti in lettura. **In scienze il divario si è chiuso per la prima volta**, grazie a un miglioramento delle ragazze di 11 punti nel lungo periodo (INVALSI, *PISA 2025 - Sintesi dei risultati*, p. 12, https://www.invalsi.it/wp-content/uploads/2026/09/PISA_2025_Sintesi-risultati.pdf; `05d_pisa2025_genere.csv`). L'OCSE segnala che l'Italia non ha rispettato tutti gli standard di campionamento: i dati vanno letti con prudenza.
- **[Fatto] Il ruolo dei docenti.** Carlana ha mostrato con dati italiani che gli alunni che hanno docenti di matematica con stereotipi di genere più forti (test IAT) hanno un divario di genere in matematica più ampio. Le ragazze perdono fiducia nelle proprie capacità e scelgono superiori meno impegnative, seguendo il consiglio dei docenti (M. Carlana, *Implicit Stereotypes: Evidence from Teachers' Gender Bias*, Quarterly Journal of Economics 134(3), 2019, https://doi.org/10.1093/qje/qjz008).
- **[Fatto] Lauree STEM.** In Italia le donne sono il **39,5%** dei laureati STEM nel 2024, più che nella UE (33,6%). Sono il 58% in scienze e matematica e il 31% in ingegneria, ma solo il **18,2% in informatica** (UE 22,1%; laureate in ICT: 1.596 su 8.787) (Eurostat `educ_uoe_grad02`; `05d_stem_laureate.csv`). [Valutazione] Il problema italiano non sono le lauree STEM in generale: sono la matematica a scuola e l'informatica.
- **[Fatto] I ragazzi lasciano di più.** Nel 2025 ha lasciato presto la scuola il 10,1% dei ragazzi contro il 6,2% delle ragazze (Eurostat; già nella scheda 05-C1). La dispersione implicita in terza media è del 13,5% tra i maschi e dell'11,1% tra le femmine; alla maturità del 7,8% contro il 4,8% (INVALSI 2026, pp. 184-188).

## 4. Altri gruppi: dati scarsi o assenti

- **[Fatto] Scuola in ospedale e a domicilio.** L'ultimo dato nazionale pubblicato è del 2017/18: **68.900 alunni** nelle sezioni ospedaliere (più di 200 sezioni, 740 docenti) e **1.306** in istruzione domiciliare, per 64.715 ore (MIM, portale Scuola in ospedale, https://scuolainospedale.mim.gov.it/sio/assets/PDF/91eccb5d69/Dati.pdf; `05d_scuola_ospedale_domicilio.csv`). Una testata riporta più di 60.000 alunni nel 2022/23, ma non l'ho trovato sulla fonte ministeriale.
- **Rom, sinti e caminanti.** L'ultimo conteggio nazionale trovato è di circa **11.900 alunni** nel 2011/12 (fonte secondaria). Da allora il MIM non pubblica il dato.
- **Giovani caregiver.** Non ho trovato statistiche nazionali sulla scuola.
- **[Fatto] Altri bisogni educativi speciali.** Gli alunni con DSA o in svantaggio (esclusa la disabilità) sono il 9,0% al livello nazionale, ma l'**11,5% al Nord e il 4,9% nel Mezzogiorno**: il 3,4% in Calabria e il 12,7% in Liguria e Valle d'Aosta (ISTAT, tav. 11; `05d_sostegno_regioni.csv`). [Valutazione] È difficile che i bisogni reali siano così diversi: più probabilmente cambia quanto si diagnostica e certifica.

## 5. Che cosa i dati non dicono

1. **Che cosa imparano gli alunni con disabilità.** Non esiste un dato nazionale sugli apprendimenti, sul diploma o sul lavoro dopo la scuola degli alunni con disabilità. Si contano le ore e i docenti, non i risultati.
2. **Se il docente specializzato fa la differenza.** Non ho trovato una valutazione italiana con un gruppo di confronto sull'effetto della specializzazione, della continuità o del co-insegnamento sui risultati. Il buon senso e la letteratura internazionale dicono che la continuità conta, ma l'Italia non lo ha misurato.
3. **Perché crescono le certificazioni.** I dati non distinguono quanto della crescita (dal 2,6% al 4,8% in dieci anni) viene da più bisogni e quanto da più diagnosi. Le differenze tra Nord e Sud nei DSA fanno pensare a pratiche diverse.
4. **Quanto costa il sostegno.** Non c'è una stima ufficiale recente. Anche i posti in deroga cambiano da 79.000 a 125.000 secondo la data di rilevazione.
5. **Il notiziario MIM sugli alunni stranieri si ferma al 2022/23.** Non c'è un dato nazionale sulle ore di italiano L2, sui docenti che le fanno né sul livello QCER in ingresso.
6. **Cittadinanza e origine non coincidono.** Il MIM conta la cittadinanza, INVALSI il luogo di nascita. Chi diventa italiano esce dalle statistiche MIM anche se ha ancora bisogno di sostegno linguistico.
7. **Il consiglio orientativo non si misura.** I dati non dicono quale consiglio danno i docenti a pari voto, per cittadinanza e per genere. Gli esperimenti di Carlana e coautori mostrano che conta.
8. **Rom, sinti, caminanti, giovani caregiver, scuola in ospedale**: dati vecchi o assenti.
9. **PISA 2025 per l'Italia** ha un problema di campionamento segnalato dall'OCSE.

## 6. Azioni candidate

Il programma ha già 05-C1 (squadre contro la dispersione, con mediazione e ponte CPIA per i neoarrivati di 16-24 anni), 05-C7 (quota svantaggio con un menu di interventi provati, che usa anche la quota di alunni appena arrivati) e 02-C5 (progetto di vita). Le azioni qui sotto coprono **sostegno, assistenza, edifici, italiano L2 e pregiudizi nell'orientamento**, che oggi non hanno una scheda. [Stima] per tutti i costi.

| # | Azione | Che cosa cambia | Costo l'anno (ordine di grandezza) | Sovrapposizioni |
|---|---|---|---|---|
| 1 | **Sostegno stabile e specializzato** | (a) In tre anni metà dei posti in deroga diventa organico stabile, nelle province dove la domanda c'è da almeno tre anni (circa 60.000 posti). (b) La specializzazione è pagata dallo Stato per i docenti già in servizio sul sostegno senza titolo, con priorità al Nord (57.000 docenti; 15.000 l'anno). (c) Il docente segue lo stesso alunno per tutto il ciclo, anche se è supplente: lo consente già il DM 32/2025, ma solo su richiesta della famiglia. (d) Nomine entro il 31 agosto e un indicatore pubblico: «docenti non assegnati al primo giorno» per provincia. Obiettivo: cambi di docente dal 58% sotto il 30%, docenti senza titolo dal 22% sotto il 10% | 0,35-0,55 mld: 60.000 posti × 6.000-8.000 € in più rispetto al supplente = 0,36-0,48; specializzazione 15.000 × 3.000 € = 0,05. **Variante leggera** solo (b)+(c)+(d): circa 0,05 | Si collega al **dividendo demografico** (premessa dell'area 05): i docenti curricolari in esubero possono specializzarsi sul sostegno invece di essere spostati. Nessuna scheda esistente sul sostegno |
| 2 | **Assistenza all'autonomia come livello essenziale** | Uno standard nazionale di alunni per assistente AEC e di ore per gravità (oggi da 2,3 a 9,3 alunni per assistente), con un fondo statale ai Comuni e alle Regioni ripartito sul fabbisogno. Contratti annuali invece che a ore. Formazione alla LIS e alla comunicazione aumentativa. Il PEI entra nel progetto di vita in modo obbligatorio. Obiettivo: zero dei 18.000 alunni senza l'assistenza di cui hanno bisogno | 0,15-0,25 mld: 18.000 alunni × 9 ore × 33 settimane × 22 € = 0,12, più la stabilizzazione dei contratti | Si integra con **02-C5**: il progetto di vita oggi manca al 55% degli alunni. Il fondo nazionale per l'assistenza all'autonomia esistente va verificato e assorbito (importo da verificare) |
| 3 | **Scuole accessibili in dieci anni** | Piano nazionale con un'anagrafe pubblica delle barriere per edificio (ascensori, bagni, segnali per sordi, percorsi tattili, comunicazione aumentativa). Priorità al Mezzogiorno (35% di scuole accessibili) e alle scuole con alunni con disabilità motoria o sensoriale. Ogni intervento di edilizia scolastica finanziato deve eliminare le barriere | 0,15-0,35 mld l'anno per dieci anni [Stima con un'ipotesi da verificare]: circa 20.000 edifici da adeguare × 80.000-150.000 € | Si appoggia ai fondi per l'edilizia scolastica e alla coesione 2021-27. È nuova la parte sull'anagrafe e sul vincolo |
| 4 | **Italiano per studiare, dal primo giorno** | (a) Si cambia l'art. 11 del DL 71/2024: la soglia del 20% per classe diventa un diritto individuale. Ogni alunno appena arrivato sotto il livello A2 ha 8-10 ore la settimana di italiano intensivo per 6-12 mesi in piccoli gruppi, organizzati in rete tra scuole, con docenti A023 o formati in italiano L2. Resta in classe con i compagni per il resto dell'orario. (b) Per la seconda generazione, l'«italiano per lo studio» entra nel menu di 05-C7 (divario di un anno in terza media). (c) Un dato nazionale annuale: neoarrivati, livello QCER in ingresso e in uscita, ore date | 0,08-0,12 mld: 30.000 neoarrivati l'anno in gruppi da 9, circa 2.000-2.400 docenti × 40.000 € | Il ponte CPIA per i 16-24enni è già in **05-C1**; la mediazione culturale è in 05-C1; il menu e l'indice sono in **05-C7**. È nuova la parte per gli alunni dai 6 ai 15 anni appena arrivati |
| 5 | **Orientamento senza pregiudizi** | (a) Ogni anno l'INVALSI pubblica per scuola il consiglio orientativo e i voti a parità di risultati nelle prove, per cittadinanza e per genere. (b) La formazione dei docenti neoassunti e di chi dà il consiglio orientativo comprende un test IAT con risultato personale e un modulo contro i pregiudizi: è provato in Italia (AER 2024). (c) Tutoraggio e orientamento per gli alunni stranieri più bravi in seconda e terza media, sul modello valutato da Carlana e coautori. (d) Incontri con donne scienziate e informatiche in terza media e all'ultimo anno delle superiori: in Francia un'ora di incontro ha aumentato di circa il 30% le iscrizioni delle ragazze ai corsi STEM selettivi (Breda e coautori, Economic Journal 2023). (e) Monitoraggio del divario di genere in matematica dalla II primaria, con formazione dei docenti della primaria | 0,03-0,05 mld: tutoraggio per 15.000-20.000 alunni l'anno × 1.000-1.500 € = 0,02-0,03; IAT e formazione 0,005; incontri STEM 0,005; dati INVALSI 0,002 | Si appoggia al docente tutor e orientatore e ai moduli di orientamento già previsti dalla riforma del 2023 (da verificare). Il tutoraggio di matematica è in **05-C1** solo per la primaria. **05-C6, art. 3**: nessun sistema automatico decide l'orientamento |

**Ordine di grandezza complessivo** [Stima]: **0,8-1,3 miliardi l'anno** con la versione piena dell'azione 1. Con la variante leggera dell'azione 1 il totale scende a circa **0,45-0,8 miliardi**. L'azione 3 è un investimento a tempo. Nessun risparmio è contato come copertura, anche se la stabilizzazione riduce i ricorsi al TAR e il costo delle nomine annuali.

**Correzioni a schede esistenti, senza nuove azioni:**
- **05-C1**: il dato sull'abbandono degli stranieri si può aggiornare con il dato generale: **26,2%** dei giovani stranieri di 18-24 anni contro il 6,7% degli italiani (2025), il 30,4% tra i maschi stranieri. Oggi la scheda cita solo il 44,1% di chi è arrivato tra i 16 e i 24 anni.
- **05-C7**: l'indice di fragilità dovrebbe contare anche gli alunni di seconda generazione, non solo quelli appena arrivati: in italiano perdono quasi un anno in terza media.

## Le scelte politiche che i dati non decidono [Valutazione]

1. **Stabilizzare o tenere flessibilità.** Più posti di ruolo danno continuità, ma rendono più difficile adattarsi al calo degli alunni e a domande diverse da un anno all'altro.
2. **Docenti specializzati dove servono.** Per portare docenti specializzati al Nord servono incentivi o vincoli di permanenza. Sono scelte che toccano il contratto e la mobilità.
3. **Chi paga l'assistenza.** Spostare l'assistenza AEC dai Comuni allo Stato rende il servizio uguale ovunque, ma toglie autonomia agli enti locali.
4. **Classi separate o classi comuni per i neoarrivati.** La norma attuale lega l'italiano L2 alla classe; l'azione 4 propone gruppi intensivi a parte per una parte dell'orario. Quanto tempo stare fuori dalla classe è una scelta pedagogica e politica.
5. **Misurare i pregiudizi dei docenti.** Pubblicare i dati sul consiglio orientativo e chiedere un test IAT è provato e costa poco, ma i sindacati e i docenti possono percepirlo come un controllo. Va deciso se è obbligatorio, volontario o anonimo.

## Fonti principali

- ISTAT, *L'inclusione scolastica degli alunni con disabilità - a.s. 2024-2025*, 27/5/2026, report e tavole Excel: https://www.istat.it/wp-content/uploads/2026/05/Statistica-Report_Alunni-con-disabilita_AS-24-25.pdf; https://www.istat.it/wp-content/uploads/2026/05/Tavole-alunni-con-disabilita-as.-2024-25.xlsx
- MIM, *Focus Alunni con disabilità aa.ss. 2021/22-2022/23*: https://www.mim.gov.it/documents/20182/8938897/Focus_Alunni+con+disabilit%C3%A0+aa.ss.202122_202223.pdf
- MIM, *Principali dati della scuola - Focus avvio a.s. 2024/2025*: https://www.mim.gov.it/documents/20182/8426729/Principali+dati+della+scuola+-+Focus+avvio+anno+scolastico+2024-2025.pdf
- MIM, Ufficio di statistica, *Gli alunni con cittadinanza non italiana a.s. 2022/2023*, agosto 2024 (copia integrale): https://immigrazione.it/docs/2024/alunni-non-italiani-22-23.pdf
- INVALSI, *Rapporto prove INVALSI 2026*, 16/7/2026: https://invalsi-areaprove.cineca.it/docs/2026/Rilevazioni_Nazionali/Rapporto/Rapporto_Prove_INVALSI_2026.pdf
- INVALSI, *PISA 2025 - Sintesi dei risultati*: https://www.invalsi.it/wp-content/uploads/2026/09/PISA_2025_Sintesi-risultati.pdf
- Eurostat `edat_lfse_01`, `educ_uoe_grad02`
- Camera dei deputati, dossier D24071 sul DL 71/2024: https://documenti.camera.it/leg19/dossier/testi/D24071.htm
- Alesina, Carlana, La Ferrara, Pinotti, AER 2024: https://www.aeaweb.org/doi/10.1257/aer.20191184
- Carlana, La Ferrara, Pinotti, Econometrica 2022: https://doi.org/10.3982/ECTA17458
- Carlana, QJE 2019: https://doi.org/10.1093/qje/qjz008
- Breda, Grenet, Monnet, Van Effenterre, *How Effective are Female Role Models in Steering Girls towards STEM?*, Economic Journal 2023: https://doi.org/10.1093/ej/uead019
- MIM, Scuola in ospedale: https://scuolainospedale.mim.gov.it/sio/assets/PDF/91eccb5d69/Dati.pdf

**Da verificare prima dell'uso in una scheda:** posti in deroga a consuntivo 2024/25 (125.462, Tuttoscuola); numero dei docenti A023 (762); posti INDIRE e università del 2025; effetto dello studio di Breda e coautori nella versione pubblicata (circa +30% relativo, dalla versione di lavoro); importo del fondo statale esistente per l'assistenza all'autonomia; numero degli edifici scolastici da adeguare; riforma dell'orientamento del 2023 (docente tutor e orientatore).
