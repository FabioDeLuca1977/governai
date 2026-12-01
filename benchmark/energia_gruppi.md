# Un'energia più equa: chi sei conta (inquilini, anziani soli, disabilità, figli, stranieri, donne sole, piccole imprese, comunità energetiche, auto elettrica, clienti vulnerabili)

*Nota di ricerca GovernAI, area 03 (Ambiente ed energia), 1 dicembre 2026. È una bozza scritta da un agente AI e non è stata rivista da una persona.*

*Script: `dati/script/03d_energia_gruppi.py`. Per eseguirlo, dalla cartella `dati/script`: `PYTHONIOENCODING=utf-8 python 03d_energia_gruppi.py`. Produce le serie `dati/serie/03d_*.csv` (18 file) e il registro `_registro_03d.csv`.*

*Etichette usate nella nota:*
- ***[Fatto]**: numero letto da una fonte ufficiale o da uno studio;*
- ***[Stima]**: calcolo GovernAI sui dati, con le ipotesi dichiarate;*
- ***[Valutazione]**: giudizio.*

*Fonti lette:*
- *Eurostat: prezzi dell'elettricità per fascia `nrg_pc_204`, `nrg_pc_205`, `nrg_pc_205_c`; EU-SILC `ilc_mdes01`, `ilc_mdes07`, `hlth_dhc140`, `ilc_enevh_01`, `ilc_enevh_02`, `ilc_lvhe11`-`15`, `ilc_hcmp03`, `ilc_lvps15`; immatricolazioni `road_eqr_carpda`;*
- *ARERA: bonus sociali 2025 (413/2026), Relazione annuale 2026, memoria 360/2026, Relazione tecnica 98/2026, Conciliazione, Sportello;*
- *CSEA: rapporto sugli energivori, competenza 2025;*
- *OIPE: la povertà energetica nel 2024;*
- *Banca d'Italia: QEF 845/2024 e QEF 1083/2026;*
- *ENEA: certificazione energetica 2025 e report Superbonus al 31/10/2026;*
- *GSE: dati CER e rapporto sul fotovoltaico 2025;*
- *Federcasa-Nomisma, tramite stampa;*
- *Ministero della salute-DEP Lazio: sorveglianza del caldo, estate 2025;*
- *studi sulla mortalità da caldo e da freddo; ISTAT: anziani e dotazioni energetiche;*
- *AGCM: Relazione annuale 2026;*
- *MASE: bonus per le auto elettriche; ACEA;*
- *esperienze estere: Francia, Inghilterra, Germania.*

*La nota non ripete cose già trattate altrove:*
- *03-P1: dividendo climatico e SAD; bonus clima per ISEE fino a 15.000 €;*
- *03-P2: contratti per differenza (CfD) e pool rinnovabile per vulnerabili, CER e PMI;*
- *01-P5: contratti di lungo periodo (PPA) per le PMI;*
- *04-P10 e 04-P11: contributo all'affitto e case accessibili;*
- *coperture SF28 (bonus edilizi per reddito), SAD10 (gasolio da riscaldamento in montagna), SAD12 (IVA sul gas) e SAD22 (compensazione ETS agli energivori);*
- *`benchmark/casa_redditi.md` §1.4 (povertà energetica in generale).*

*Attenzione: nel programma intermedio 03-P1 e 03-P2 sono nella variante ZERO. Quindi oggi nel programma non ci sono né il bonus clima né il pool rinnovabile.*

## In breve

1. **La povertà energetica colpisce chi non sceglie la casa.** [Fatto] Nel 2024 le famiglie in povertà energetica sono **2,4 milioni (9,1%)**. Il rischio è circa **2,5-2,8 volte** più alto se la persona di riferimento è straniera (OIPE). Ha il bonus elettrico **meno di una su cinque** (OIPE; Banca d'Italia). Gli stranieri extra UE sono in affitto nel **72,7%** dei casi, gli italiani nel 17,6% (Eurostat 2025). Nel 2023 viveva in una casa non abbastanza calda d'inverno il **31,7%** degli extra UE, contro il 18,6% degli italiani.
2. **Split incentive: chi è in affitto non migliora la casa.** [Fatto] Nel 2023 ha fatto lavori di efficienza negli ultimi cinque anni il **16,7%** dei proprietari e l'**8,8%** degli inquilini (UE: 29,5% e 16,7%). Tra gli inquilini poveri la quota scende al **5,8%** (Eurostat `ilc_enevh_01`). Il Superbonus è andato per il 49% degli edifici a case unifamiliari. Gli APE per affittare sono in classe F o G nel **47,5%** dei casi (ENEA).
3. **Gli anziani soli hanno freddo d'inverno e muoiono di caldo d'estate.** [Fatto] Il **27,1%** delle persone sole con più di 65 anni vive in una casa non abbastanza calda d'inverno (UE 20,6%; modulo 2023). Le famiglie di una sola persona over 75 sono **2,7 milioni** (ISTAT). Nell'estate 2024 i morti attribuibili al caldo in Italia sono stati **19.038**, cioè 323 per milione: il numero più alto in Europa (Janoš et al., Nature Medicine 2025). Il freddo uccide di più: in media circa **85.500** morti in eccesso l'anno, contro 9.500 per il caldo (studio su 7.895 comuni, da verificare sul testo). L'anagrafe dei suscettibili al caldo è attiva solo in **22 città**.
4. **Chi ha bisogno di corrente per vivere non è contato.** [Fatto] A fine 2025 il bonus per disagio fisico (apparecchi elettromedicali) è attivo per **86.010 famiglie** (+11% in un anno). È il 3,2% dei bonus per disagio economico. Bisogna chiederlo con un certificato ASL, perché non è automatico. Nessuno stima quanti ne avrebbero diritto. Tra le persone con limitazioni gravi, il 25,8% vive in una casa fredda d'inverno, contro il 17,9% di chi non ha limitazioni.
5. **Le piccole imprese pagano lo sconto delle grandi.** [Fatto] Nel 2025 gli energivori hanno ricevuto **2,0 miliardi** di agevolazioni sugli oneri: 5.381 imprese, di cui il 79% al Nord; **778 imprese** hanno preso 960 milioni (CSEA). Gli altri clienti pagano **1,47 miliardi** con l'elemento AESOS: famiglie 434 milioni, piccole imprese in bassa tensione **480 milioni**, media tensione 510 milioni (ARERA). Nel 1° semestre 2026 un'impresa sotto i 20 MWh paga l'elettricità **0,389 €/kWh** senza IVA. È il **36%** sopra la media UE e **2,9 volte** quello che paga un'impresa sopra i 150 GWh (Eurostat).
6. **Comunità energetiche: soldi chiesti, poche persone dentro.** [Fatto] Il PNRR aveva 2,2 miliardi per le CER, ridotti a circa 0,8-1,0 miliardi con la revisione. Sono state ammesse **38.895 domande** per 1,03 miliardi. A fine 2025 le CER operative erano **1.805**, con **18.263 membri** (dati GSE tramite stampa). Il GSE non pubblica chi sono i membri: famiglie, imprese o Comuni, e con quale reddito.
7. **Auto elettrica: un bonus finito in 24 ore.** [Fatto] Nel 2025 le auto elettriche sono state il **6,1%** delle immatricolazioni in Italia, contro il 17,3% nella UE (Eurostat). Il bonus 2025 (11.000 € con ISEE fino a 30.000) ha esaurito circa **595 milioni** in poco più di 24 ore, con 55.680 voucher. Non è pubblicato a quali fasce ISEE sono andati.
8. **I vulnerabili restano protetti solo se nessuno li sposta.** [Fatto] Circa 3 milioni di clienti vulnerabili per l'elettricità e 2,3 milioni per il gas sono nei servizi regolati. Nel 1° semestre 2026 il mercato libero costava il **22,9%** in più per l'elettricità e il 13,2% in più per il gas. Nel 2025 l'AGCM ha chiuso 4 casi di teleselling scorretto nell'energia, con sanzioni totali di **520.000 €** insieme alla telefonia: chi chiamava si presentava come ARERA.

---

## 1. Inquilini e proprietari: chi paga l'efficienza e chi paga la bolletta

- **[Fatto] Quanti sono.** In Italia le famiglie in affitto sono 4,6 milioni. I locatori sono per il 78% persone fisiche e per il 15% enti delle case popolari (ERP). Nel primo decile di spesa è in affitto circa il 40% delle famiglie (Banca d'Italia, QEF 845/2024, p. 6).
- **[Fatto] Lavori di efficienza negli ultimi cinque anni, 2023** (Eurostat `ilc_enevh_01`; `03d_lavori_efficienza_titolo.csv`).

  | | Proprietari | Inquilini | Inquilini poveri o esclusi |
  |---|---|---|---|
  | Italia | **16,7%** | **8,8%** | **5,8%** |
  | UE | 29,5% | 16,7% | 14,6% |

  Tra gli inquilini poveri che vivono in una casa singola la quota è del 2,1%.
  - [Stima] Il divario tra proprietari e inquilini è di **7,9 punti**.
  - [Valutazione] In Italia lavori di efficienza ne fanno pochi tutti, anche negli anni del Superbonus. Tra gli inquilini poveri quasi nessuno.
  - Attenzione: il dato italiano 2025 (2,6% in totale) non è confrontabile con il 2023, probabilmente per un cambio nel questionario. Va chiarito con l'ISTAT.
- **[Fatto] Classe energetica e anno di costruzione.**
  - Sono in classe F o G il **47,5%** degli APE emessi per affittare e il 57,0% di quelli per vendere (ENEA-CTI, Rapporto 2025, tab. 2.6). Gli APE non sono un campione dello stock, ma vanno nella stessa direzione.
  - Non riesce a scaldare la casa l'**11,6%** di chi vive in edifici costruiti prima del 1961, contro il 3,9% di chi vive in edifici costruiti dopo il 2011. Tra le persone povere o escluse le quote sono **27,9%** e 9,7% (Eurostat `ilc_enevh_02`, 2025).
- **[Fatto] A chi è andato il Superbonus** (ENEA, report al 31/10/2026):
  - 502.427 edifici, con 131,6 miliardi di detrazioni maturate;
  - condomini: 141.082 (28%), ma il 69% degli investimenti;
  - case unifamiliari: 244.571 (49%).

  Chi era in affitto non decideva i lavori. La distribuzione per reddito delle detrazioni edilizie è in `casa_redditi.md` (§3) e nella copertura SF28.
- **[Fatto] Condomini.** Il **57,8%** degli italiani vive in appartamento (UE 47,8%), e il 27,2% in edifici con 10 abitazioni o più (Eurostat `ilc_lvho01`, 2025).
  - [Valutazione] Nei condomini pannelli, cappotto e pompe di calore centralizzate richiedono una delibera dell'assemblea. Nei centri storici servono anche le autorizzazioni paesaggistiche. Chi vive in appartamento in affitto ha due ostacoli: non è proprietario e non decide da solo.
  - Non abbiamo trovato un dato ufficiale su quante abitazioni sono in edifici vincolati o nei centri storici. La Banca d'Italia stima circa l'11% di abitazioni costruite prima del 1919.
- **[Fatto] Case popolari (ERP).** Fonte: Federcasa-Nomisma, Osservatorio ERP 2024/25, cifre lette nella stampa (rinnovabili.it, 15/5/2026), da verificare sul rapporto.
  - Alloggi ERP: **797.034**. Nel 2024 sono stati efficientati circa **96.000** alloggi (12%).
  - Alloggi sfitti perché servono lavori: 61.300. Canone medio: 130 € al mese.
  - Famiglie in ERP: circa 690.000, e un quinto è in povertà energetica (OIPE, p. 8). Delle circa 600.000 famiglie in affitto e in povertà energetica, metà vive in ERP (Banca d'Italia, 2022).
  - Classe energetica: sono in F o G il **39%** degli APE di immobili residenziali pubblici, contro il 45% del totale (ENEA, tab. 2.10). È solo un indicatore indiretto.
  - Il programma PNC «Sicuro, verde e sociale» finanzia 27.371 alloggi con 2 miliardi, con scadenza a dicembre 2026. Non ci sono dati sull'avanzamento.
- [Valutazione] Nelle ERP l'ente proprietario non incassa il risparmio in bolletta, e il canone medio di 130 € non paga i lavori. Lo split incentive pubblico è il più facile da risolvere, perché il proprietario è uno solo e i tetti sono grandi.

## 2. Anziani soli: freddo d'inverno, caldo d'estate

- **[Fatto] Freddo** (`03d_casa_fredda_famiglie.csv`, `03d_inverno_*.csv`).
  - **Non riesce a scaldare la casa** (2025): 8,6% in media (UE 8,8%). Persone sole over 65: **11,8%**, poveri tra loro 18,8%. Persone sole sotto i 65 anni: 14,2%, poveri tra loro **26,6%**.
  - **Casa non abbastanza calda d'inverno** (modulo 2023): over 65 **21,3%** (UE 17,4%); over 65 poveri o esclusi **37,7%**; persone sole over 65 **27,1%** (UE 20,6%).
  - [Stima] Le persone sole over 65 hanno freddo 1,4 volte più della media.
- **[Fatto] Pagano di più per kWh perché consumano poco.** Nel 1° semestre 2026 una famiglia che consuma meno di 1.000 kWh l'anno paga **0,64 €/kWh**, contro 0,36 nella fascia 1.000-2.500 kWh. Nella UE la fascia più bassa paga 0,50 €/kWh (`nrg_pc_204`).
  - [Valutazione] Le quote fisse pesano soprattutto su chi vive solo e consuma poco, spesso anziani.
- **[Fatto] Caldo.**
  - Morti attribuibili al caldo: **18.010** nel 2022 (Ballester et al., 2023) e **19.038** nel 2024 (323 per milione), il numero più alto in Europa (Janoš et al., Nature Medicine 2025). Nella UE le donne muoiono di caldo il 47% in più degli uomini e gli over 75 molto di più degli altri. Per l'Italia non c'è una ripartizione per sesso ed età.
  - Nelle 54 città sorvegliate dal Ministero della salute, l'estate 2025 è stata del 4% sotto l'atteso in totale, ma **+2% tra gli 85enni e più**. Nel 2022 l'eccesso era stato del 15%.
  - L'anagrafe dei suscettibili, con sorveglianza attiva, funziona solo in **22 città**. I bollettini di allerta coprono 27 città (Rapporto HHWWS-SiSMG 2025, pp. 4-5).
- **[Fatto] Condizionatori.** Ha almeno un condizionatore il **56%** delle famiglie (Isole 71%, Nord-ovest 48%; ISTAT 2024). Non esiste il dato per reddito o età. Il dato Eurostat sulla casa non abbastanza fresca d'estate per l'Italia è fermo al 2012: 26% in media, **36,9% nel quinto più povero**, 17,7% nel più ricco (`ilc_hcmp03`).
- **[Fatto] Quanti sono.** Le famiglie di una sola persona over 75 sono 2,7 milioni, il 10% delle famiglie. Il 3,2% di loro non ha nessun aiuto da parenti, amici o vicini (ISTAT, febbraio 2026).
- [Valutazione] Il freddo uccide più del caldo, ma riceve meno attenzione: non esiste un «piano freddo» nazionale. Per gli anziani soli contano la telefonata il giorno giusto e la casa isolata più del bonus.

## 3. Persone con disabilità e apparecchi salvavita

- **[Fatto] Bonus per disagio fisico** (ARERA 413/2026, pp. 27-29):
  - **86.010 famiglie** a fine 2025, contro 77.175 nel 2024;
  - importo da 167,90 a 543,85 € l'anno; il 64,8% è nella fascia più bassa;
  - [Stima] l'importo medio è circa 250 € l'anno, quindi la spesa totale è circa 0,02 miliardi;
  - serve una domanda con un certificato ASL.
- **[Fatto] Freddo e bollette.**
  - Non riesce a scaldare la casa il **14,0%** delle persone con limitazioni gravi, contro il 7,7% di chi non ne ha (`hlth_dhc140`, 2025).
  - Nel modulo 2023 vive in una casa non abbastanza calda il 25,8% contro il 17,9%.
  - Ha arretrati su affitto, mutuo o bollette il 17,3% delle persone con limitazioni gravi, contro il 7,0% delle altre (`casa_gruppi.md`).
- [Valutazione] Le persone in ossigenoterapia o in ventilazione a casa sono già note alle ASL, che forniscono gli apparecchi. Il bonus potrebbe partire dal dato sanitario, come il bonus economico parte dall'ISEE. Oggi nessuno sa quanti aventi diritto mancano.

## 4. Famiglie con figli, famiglie numerose, donne sole

- **[Fatto] Casa fredda per tipo di famiglia, 2025** (`ilc_mdes01`):
  - due adulti con tre figli o più: **13,5%**, poveri tra loro **27,0%** (UE 18,3%);
  - un adulto con figli: 11,4%;
  - donna sola: 13,6% (uomo solo 12,3%).
- **[Fatto] Bollette arretrate, 2025** (`ilc_mdes07`): un adulto con figli 10,3%, famiglie con tre figli o più 11,4%, media 5,9%.
- **[Fatto] Povertà energetica delle famiglie con minori: 11,4%**, con 1,1 milioni di minori (OIPE 2024).
- **[Fatto] Il bonus sociale tiene conto dei figli:** con 4 o più figli a carico la soglia ISEE sale a 20.000 €, contro 9.796 € (ARERA).
- **[Fatto] Genere.**
  - Nel modulo 2023 vive in una casa non abbastanza calda il **26,4%** delle donne sole e il 22,3% degli uomini soli.
  - [Valutazione] Le donne sono la maggioranza degli anziani soli e dei morti da caldo in Europa. Lo svantaggio di genere nell'energia è soprattutto un effetto di età e di solitudine.

## 5. Stranieri

- **[Fatto] Titolo di godimento** (`ilc_lvps15`, 2025): sono in affitto il **72,7%** degli adulti extra UE e il 56,9% dei cittadini UE, contro il 17,6% degli italiani.
- **[Fatto] Casa non abbastanza calda d'inverno** (modulo 2023, `ilc_lvhe15`): extra UE **31,7%**, italiani 18,6%. Nella UE il dato è 27,4% contro 17,3%.
- **[Fatto] Povertà energetica:** con persona di riferimento straniera il rischio è **2,5 volte** più alto con minori e 2,8 volte più alto senza (OIPE 2024, p. 6). Il 42,6% degli stranieri adulti vive in una casa sovraffollata (`casa_gruppi.md`).
- [Valutazione] Gli stranieri sono il caso estremo dello split incentive: sono quasi tutti in affitto, spesso in case vecchie, e la discriminazione negli affitti (vedi 04-P11) li spinge verso gli alloggi peggiori.

## 6. Piccole imprese ed energivori

- **[Fatto] Prezzo per fascia di consumo, 1° semestre 2026, €/kWh senza IVA** (Eurostat `nrg_pc_205`; `03d_prezzi_elettricita_imprese_fasce.csv`).

  | Consumo annuo | Italia | UE | Germania | Francia | Spagna |
  |---|---|---|---|---|---|
  | < 20 MWh (piccole imprese) | **0,389** | 0,287 | 0,296 | 0,253 | 0,242 |
  | 20-500 MWh | 0,258 | 0,217 | 0,237 | 0,205 | 0,163 |
  | 2-20 GWh | 0,199 | 0,156 | 0,174 | 0,124 | 0,118 |
  | > 150 GWh | **0,133** | 0,113 | 0,127 | 0,072 | 0,078 |

  [Stima] In Italia la piccola impresa paga **2,9 volte** la grande, contro 2,5 volte nella UE. Il divario con la UE è del **36%** per le piccole e del 18% per le più grandi.
- **[Fatto] Imposte e oneri per fascia, 2025, €/kWh** (`nrg_pc_205_c`):
  - imprese sotto 20 MWh: **0,174**, di cui oneri per le rinnovabili 0,065;
  - imprese sopra 150 GWh: 0,020.

  Secondo ARERA, nel 1° semestre 2026 gli oneri generali sono 0,0745 €/kWh per le piccole imprese e 0,0025 €/kWh per le più grandi (memoria 360/2026, tab. 4.3).
- **[Fatto] Agevolazioni agli energivori** (CSEA, competenza 2025):
  - **2.002,7 milioni €** a 5.381 imprese, con 76.589 GWh di consumi dichiarati;
  - la classe VALR (778 imprese) prende 960 milioni, il 48% del totale;
  - Nord 79,4%, Centro 12,6%, Sud e Isole 8,0%.
- **[Fatto] Chi paga** (ARERA, RA 2026, tav. 3.5). Il mancato gettito è di 1.827 milioni. L'elemento AESOS pagato dai non energivori vale **1.468 milioni**:
  - famiglie: 434 milioni (29,6%);
  - piccole imprese in bassa tensione: **480 milioni** (32,7%);
  - media tensione: 510 milioni (34,7%).

  Per MWh l'ASOS costa 39,65 € alle famiglie, 40,24 € alle piccole imprese e **2,15 €** agli energivori in alta tensione.
  - [Stima] In media ogni utenza domestica paga circa **14 €** l'anno per lo sconto agli energivori, ogni piccola impresa circa **72 €**.
  - [Stima] Famiglie e piccole imprese pagano il 62% della copertura.
- **[Fatto] Misure in corso.**
  - Il DL 21/2026 riduce l'ASOS per i non domestici non energivori: 431,5 milioni nel 2026 e 501,1 nel 2027 (ARERA, Relazione tecnica 98/2026).
  - Il DDL di bilancio 2027, secondo la stampa, dà 1,0 miliardi alle PMI nel 2027 (art. 83) e 1,0 miliardi agli energivori nel 2028 (art. 82), con obbligo di reinvestimento.
  - La compensazione ETS (fino a 600 milioni l'anno) è già trattata nella copertura SAD22.
- [Valutazione] L'aiuto agli energivori ha una ragione europea: evita che la produzione vada dove l'energia costa meno (linee guida CEEAG 2022). Ma oggi lo paga in bolletta anche chi ha un negozio o un laboratorio artigiano, che paga già il prezzo più alto d'Europa. Lo sconto è legato al consumo, non agli investimenti fatti.

## 7. Chi resta fuori: pannelli, comunità energetiche, auto elettrica

- **[Fatto] Fotovoltaico domestico.** Gli impianti residenziali sono 1,78 milioni, l'85% degli impianti e il 22% della potenza (GSE, Rapporto 2025). Il GSE non li ripartisce per reddito né per tipo di edificio.
  - [Valutazione] Con il 58% della popolazione in appartamento e il 73% delle famiglie in proprietà, i pannelli sul tetto sono soprattutto per chi ha una casa singola.
- **[Fatto] Comunità energetiche.**
  - Misura PNRR: 48.750 domande, **38.895 ammesse**, contributi per 1,03 miliardi, 2,3 GW. La fine dei lavori è prorogata al 31/12/2027 (GSE).
  - La dotazione iniziale era di 2,2 miliardi; è stata ridotta a 795,5 milioni dall'ECOFIN del 27/11/2025 e poi portata a circa 1,04 miliardi (stampa).
  - La platea è stata estesa dai Comuni sotto i 5.000 abitanti a quelli sotto i 50.000 (DM 127/2025).
  - Circa il 40% delle configurazioni è in Piemonte, Lombardia e Veneto.
  - A fine 2025 le CER operative erano 1.805, con 174,5 MW e **18.263 membri** (dati GSE tramite stampa).
  - Il GSE non pubblica quanti membri siano famiglie, imprese o Comuni, né il loro reddito.
  - [Valutazione] 18.000 membri su 26 milioni di famiglie sono lo 0,07%. Il pool di 03-P2, che avrebbe dato energia a costo alle CER e alle famiglie con bonus, nell'intermedio non c'è (variante ZERO).
- **[Fatto] Auto elettrica.**
  - Nel 2025 le auto elettriche sono state 94.862 su 1.550.451 immatricolazioni: **6,1%**, contro il 17,3% nella UE (Eurostat).
  - Bonus 2025: 11.000 € con ISEE fino a 30.000 e 9.000 € tra 30.000 e 40.000, con rottamazione, nelle aree urbane funzionali. Circa **595 milioni** esauriti in poco più di 24 ore, 55.680 voucher (MASE, 23/10/2025). A maggio 2026 era liquidato meno del 20% delle pratiche (stampa).
  - Punti di ricarica pubblici: 88.368 al 30/9/2026. A fine 2025 erano per il 59% al Nord e per il 22% al Sud (Motus-E, fonte di settore).
  - [Valutazione] Il bonus per click day premia chi è più rapido e chi ha già il preventivo del concessionario, non chi ne ha più bisogno. La distribuzione per ISEE non è pubblicata.

## 8. Clienti vulnerabili e pratiche commerciali scorrette

- **[Fatto] Chi è vulnerabile** (d.lgs. 210/2021): chi ha il bonus, ha una grave malattia o usa apparecchi salvavita, ha una disabilità (L. 104/1992), ha più di 75 anni, vive in un'abitazione di emergenza o su un'isola minore non connessa.
  - Elettricità: circa 3 milioni di clienti vulnerabili in maggior tutela. Gas: circa 2,3 milioni nel servizio di tutela della vulnerabilità.
  - Il servizio a tutele graduali finisce il 31/3/2027. I vulnerabili che vi si trovano passano alla maggior tutela con un'autodichiarazione allegata alle bollette da settembre 2026 (ARERA).
- **[Fatto] Prezzi, 1° semestre 2026** (memoria 360/2026):
  - elettricità per le famiglie: mercato libero 0,3691 €/kWh, maggior tutela 0,3003 (**+22,9%**), e +37,5% nella fascia 1.000-2.500 kWh;
  - gas: 130,1 contro 114,9 c€/m³ (+13,2%).
- **[Fatto] Pratiche scorrette.**
  - AGCM: nel 2025 sono stati chiusi 7 procedimenti sul teleselling scorretto, 4 nell'energia, con sanzioni totali di 520.000 €. Chi telefonava fingeva di essere ARERA o un «centro assistenza bollette».
  - Sui rinnovi e gli aumenti unilaterali non ci sono state sanzioni, ma impegni: Enel Energia restituisce circa 5 milioni a oltre 40.000 clienti, Eni Plenitude oltre 2 milioni a oltre 90.000 clienti (AGCM, Relazione 2026, pp. 102-107).
  - ARERA: 30.235 richieste al Servizio conciliazione nel 2025 e 786.647 chiamate allo Sportello, dove l'80% delle procedure speciali riguarda il bonus. Non è pubblicato il numero di reclami per contratti non richiesti.
- [Valutazione] Il vulnerabile tipico è un anziano solo: è il cliente più esposto alle telefonate e quello che perde di più se cambia contratto (fino al 37% in più). Le sanzioni AGCM sono piccole rispetto al guadagno di un contratto strappato al telefono.

---

## Cosa funziona altrove

Le fonti sono in `03d_cosa_funziona.csv`.

- **Bonus automatico (Francia, chèque énergie).**
  - [Fatto] Arriva d'ufficio, con i dati fiscali, a 5,5-5,7 milioni di famiglie, e lo usa circa l'83-85% (DREES; rapporti parlamentari).
  - [Fatto] Quando nel 2024 una parte degli aventi diritto ha dovuto fare domanda, lo ha chiesto una minima parte: 31.500 su circa un milione attesi. Il Senato francese stima un ricorso del 40% per un aiuto da chiedere.
  - [Valutazione] Conferma la scelta italiana del bonus automatico dal 2021. Il bonus per disagio fisico è rimasto a domanda.
- **Classe minima per affittare.**
  - [Fatto] Francia, legge Clima e resilienza (2021): le case in classe G non si possono affittare con nuovi contratti dal 2025, quelle in F dal 2028 e quelle in E dal 2034.
  - [Fatto] Inghilterra e Galles: dal 2018 non si può affittare sotto la classe E, con un tetto di spesa per il proprietario.
  - [Valutazione] Funziona se il calendario è noto da anni e se c'è aiuto per i piccoli proprietari. Altrimenti le case escono dal mercato degli affitti.
- **Costo della CO₂ diviso secondo la classe (Germania, CO2KostAufG, 2023).**
  - [Fatto] Più l'edificio è inefficiente, più il costo della CO₂ sul riscaldamento lo paga il proprietario, fino al 95%.
  - [Valutazione] È rilevante per l'Italia dal 2028, quando ETS2 metterà un prezzo alla CO₂ del gas da riscaldamento.
- **Leasing sociale dell'auto elettrica (Francia, 2024 e 2025).**
  - [Fatto] Auto elettrica a 100-200 € al mese per famiglie a basso reddito che usano l'auto per lavoro: 50.000 auto per edizione; nel 2025 il 55% degli ordini veniva da famiglie rurali.
  - [Valutazione] Raggiunge chi usa l'auto per lavorare e non ha i soldi per l'anticipo.
- **Piano caldo con registro dei fragili (Francia dopo il 2003).**
  - [Fatto] Nell'ondata di calore del 2006 ci sono stati circa 4.400 morti in meno di quelli previsti dal modello del 2003 (Fouillet et al., 2008).
  - [Valutazione] L'Italia ha già il sistema dei bollettini. Manca l'anagrafe dei fragili ovunque.

---

## Azioni candidate

Tutti i costi sono [Stima] GovernAI, in ordini di grandezza.

Per le coperture si propone di usare il **Fondo sociale per il clima**:
- [Fatto] all'Italia spetta circa il 10,8% del fondo europeo (Reg. (UE) 2023/955, allegato II), cioè circa **7 miliardi nel 2026-2032**, più il 25% di cofinanziamento nazionale;
- il calendario dipende dall'avvio di ETS2 nel 2028; importi e date sono da verificare;
- oggi questa fonte non è nel menu delle coperture: va aggiunta, perché è una risorsa UE vincolata proprio a questi gruppi.

| # | Azione | Che cosa cambia | Costo l'anno | Chi paga e copertura | Strumento normativo | UE e Costituzione | Sovrapposizioni |
|---|---|---|---|---|---|---|---|
| 1 | **Corrente per vivere, senza domanda** | Il bonus per disagio fisico diventa automatico. Le ASL comunicano al Sistema informativo integrato (SII), con il consenso dell'interessato, chi usa apparecchi salvavita già forniti dal Servizio sanitario. L'ARERA attiva il bonus e il divieto di distacco. Il bonus viene ricalcolato sui consumi reali dell'apparecchio | 0,01-0,03 mld: da 86.000 a circa 120.000-170.000 famiglie (ipotesi), 250 € in media | Bolletta (componente per i bonus), fuori dal bilancio dello Stato | Decreto MASE-Salute e delibera ARERA. Per lo scambio di dati sanitari serve una norma primaria breve (art. 2-sexies del Codice privacy) | Compatibile con l'art. 28 della dir. 2019/944 (tutela dei vulnerabili) e con gli artt. 32 e 38 Cost. Serve la valutazione d'impatto sul trattamento dei dati sanitari (GDPR art. 9) | Principio once-only dell'area 09. Diverso da 03-P1, che riguarda il reddito |
| 2 | **Lo sconto agli energivori lo paga chi lo riceve, non il negozio sotto casa** | Le agevolazioni restano nei limiti europei, ma piene solo per chi attua le misure della diagnosi energetica o copre almeno il 50% dei consumi con contratti rinnovabili. Per gli altri l'intensità scende di circa un quarto. Il risparmio, circa 0,25-0,4 mld, azzera l'AESOS pagato da famiglie e piccole imprese in bassa tensione (0,91 mld oggi), una parte ogni anno. Tetto per gruppo societario | 0 per il bilancio. Spostamento in bolletta: −0,3 mld per famiglie e piccole imprese, +0,3 mld per gli energivori che non investono | TARIFFE: dentro la bolletta | Modifica del DL 131/2023 e del decreto MASE sugli energivori, poi delibera ARERA | Le linee guida CEEAG (§4.11) permettono di chiedere condizioni più severe. È da notificare se cambia il regime. Art. 41 Cost.: serve un periodo transitorio, perché le imprese hanno investito contando sul regime | Stessa logica di SAD22 (compensazione ETS solo a chi investe). Completa 01-P5 (PPA per le PMI). Coordinare con l'art. 82 del DDL di bilancio 2027 |
| 3 | **Classe minima per affittare, con aiuto ai piccoli proprietari** | Calendario noto con dieci anni di anticipo: nessun nuovo contratto di affitto per le case in classe G dal 2030 e in classe F dal 2034, con APE obbligatorio e verificato a campione. Esenzioni per vincoli e per costi sproporzionati, come in Inghilterra. I proprietari che affittano a canone concordato hanno un contributo maggiorato per i lavori, legato al canone. Dal 2028, con ETS2, il costo della CO₂ sul riscaldamento si divide tra proprietario e inquilino secondo la classe, come in Germania | 0,15-0,30 mld per i contributi, circa 15.000-25.000 alloggi l'anno × 10.000-12.000 € | Fondo sociale per il clima. In parte con le risorse di SF28, ma senza contarle due volte con 04-P10 e 04-P11 | Legge di recepimento della direttiva (UE) 2024/1275 (EPBD) e decreto legislativo | La EPBD chiede una traiettoria nazionale per il residenziale e priorità agli edifici peggiori. Art. 42 Cost.: è un limite proporzionato alla proprietà, se c'è gradualità e un tetto di costo | Complementare a 04-P10 (affitto). SF28 riduce i bonus ai redditi alti; questa azione li concentra su chi affitta |
| 4 | **Case popolari in classe migliore, con il sole sul tetto** | Piano decennale per circa 300.000 alloggi ERP in classe F o G: cappotto, caldaie sostituite da pompe di calore, fotovoltaico sui tetti con una CER per caseggiato. Contratti di rendimento energetico con ESCO pagati con i risparmi. L'ente gestore trattiene una quota dei risparmi per la manutenzione. Gli inquilini non pagano di più in totale tra canone e bolletta | 0,3-0,6 mld per la parte pubblica: 300.000 × 25.000-30.000 € in dieci anni, metà coperta dalle ESCO e dagli incentivi CER | Fondo sociale per il clima; coesione 2021-27 per le Regioni del Sud (una tantum); conto termico | Legge di bilancio e decreto MIT-MASE. Le Regioni partecipano per l'ERP (competenza concorrente, art. 117 Cost.) | Il Fondo sociale per il clima finanzia proprio l'efficienza delle case dei vulnerabili. Aiuti di Stato: nessun problema per gli alloggi sociali (SIEG) | Complementare a 04-P2, che recupera gli ERP sfitti: qui si lavora sugli alloggi abitati. Usa le regole CER di 03-P2 |
| 5 | **Nessuno solo con il caldo e il freddo** | L'anagrafe dei suscettibili diventa obbligatoria in ogni Comune sopra 50.000 abitanti e nei distretti sanitari: medici di base, servizi sociali e dati sul bonus per disagio fisico. Nei giorni di allerta di livello 2-3 c'è una chiamata attiva, e d'inverno una visita a chi è in povertà energetica. Si aggiunge un piano freddo nazionale accanto al piano caldo, con la stessa sorveglianza | 0,03-0,06 mld: circa 300.000 persone seguite, operatori dei servizi sociali e dei distretti | Riallocazione dentro il Fondo sanitario nazionale e il Fondo per la non autosufficienza | Intesa Stato-Regioni. Inserimento nel Piano nazionale della prevenzione | Art. 32 Cost. Nessun problema UE | Collegata all'area 06 (salute per gruppi) e alle comunità abitative per anziani (`benchmark/comunita_abitative_anziani.md`). Le persone da seguire si scelgono con i dati dell'azione 1 |
| 6 | **Comunità energetiche aperte a chi non ha un tetto** | Le CER finanziate dal PNRR riservano almeno il 20% dei posti alle famiglie con bonus sociale e agli inquilini ERP, senza costo di ingresso. La tariffa incentivante è maggiorata per l'energia condivisa con queste famiglie. Il GSE pubblica ogni anno i membri delle CER per tipo (famiglie, imprese, enti), per Comune e per quota con bonus | 0,02-0,05 mld di tariffa in più: circa 100.000 famiglie × 200-400 € | Bolletta (componente per l'autoconsumo diffuso). Nessun costo per il bilancio | Decreto MASE che modifica il DM 414/2023 | Compatibile con l'art. 22 della dir. 2018/2001, che chiede di aprire le comunità alle famiglie a basso reddito | È la versione minima del pool di 03-P2, che nell'intermedio è nella variante ZERO. Si collega all'azione 4 |
| 7 | **Auto elettrica in leasing sociale per chi la usa per lavorare** | Sostituisce il bonus a click day. Leasing di 3-4 anni a meno di 150 € al mese per chi ha ISEE sotto 25.000 €, abita a più di 15 km dal lavoro o in un'area interna, e rottama un'auto vecchia. Le auto vengono assegnate con una graduatoria, non a chi arriva primo. Si pubblica la distribuzione per ISEE e per provincia | 0,10-0,15 mld per circa 20.000 auto l'anno, con 5.000-7.000 € di sostegno ciascuna | Fondo sociale per il clima (misure per i trasporti). In alternativa una quota di SAD01 o del gettito ETS2 | Decreto MASE-MIMIT | Il Fondo sociale per il clima ammette esplicitamente il sostegno ai veicoli a zero emissioni per i vulnerabili. Gli aiuti vanno alle famiglie, non alle imprese | 03-P1 (bonus clima per le aree interne) e 04-P3 (treno per i pendolari): il leasing sociale si offre solo dove il trasporto pubblico non c'è |
| 8 | **Contratti di energia senza trappole** | Un contratto di energia proposto al telefono è valido solo se il cliente lo conferma per iscritto dopo avere ricevuto la scheda di confronto con il prezzo regolato. Per i clienti vulnerabili il passaggio al mercato libero richiede anche un avviso dell'ARERA sulla differenza di prezzo. Sanzioni AGCM proporzionate al fatturato, fino al massimo consentito dalla direttiva Omnibus. Pubblicazione annuale dei reclami per operatore | 0,001-0,003 mld per la vigilanza e i dati | Una parte delle sanzioni | Modifica del Codice del consumo (art. 51) e delibera ARERA sul codice di condotta | Coerente con la dir. (UE) 2019/2161 (Omnibus) e con la dir. 2019/944. Art. 41 Cost.: è un limite proporzionato all'iniziativa economica per tutelare i più deboli | Nessuna sovrapposizione: oggi il programma non tratta le pratiche commerciali nell'energia |

**Ordine di grandezza** [Stima]:
- bilancio dello Stato e Fondo sociale per il clima: circa **0,6-1,2 miliardi l'anno**, quasi tutto sul Fondo sociale per il clima (azioni 3, 4, 7) e sulla riallocazione sanitaria (azione 5);
- bollette: le azioni 1, 2 e 6 spostano 0,3-0,4 miliardi dagli energivori che non investono verso famiglie e piccole imprese, con un costo netto quasi nullo.

**Modifiche a schede esistenti, senza nuove azioni:**
- **03-P1:** il bonus clima della variante ESSENZIALE va indicizzato anche al numero di figli (famiglie con tre figli o più povere: 27% con la casa fredda). Va dato in automatico anche a chi ha il bonus per disagio fisico.
- **03-P2:** se resta ZERO nell'intermedio, l'azione 6 ne recupera la parte per le famiglie, a costo quasi nullo per il bilancio.
- **SAD10 e SAD12:** le persone sole over 65 e le famiglie in edifici costruiti prima del 1961 vanno citate tra i gruppi da proteggere nella salvaguardia ISEE.

## Scelte politiche aperte [Valutazione]

1. **Chi paga lo sconto all'industria che consuma molta energia.**
   - Opzioni: (a) resta in bolletta a carico di tutti, come oggi; (b) si condiziona agli investimenti (azione 2); (c) passa alla fiscalità generale, circa 1,5 miliardi l'anno, togliendolo dalle bollette di famiglie e piccole imprese; (d) si riduce verso il minimo europeo.
   - La (c) è la più equa per le piccole imprese, ma costa al bilancio. La (d) rischia di spostare all'estero l'acciaio, la carta e la chimica.
2. **Obbligare o incentivare i proprietari.**
   - La classe minima per affittare (azione 3) funziona in Francia, ma può ridurre le case in affitto proprio dove mancano.
   - Opzioni: (a) solo incentivi; (b) obbligo con calendario lungo e aiuto; (c) obbligo solo per i grandi proprietari, cioè persone giuridiche e chi ha più di 4 alloggi.
3. **Soldi in bolletta o case migliori.**
   - Nel 2025 il contributo straordinario di 200 € è costato 1,3 miliardi: 602 milioni ai titolari del bonus e 683 milioni alle famiglie con ISEE fino a 25.000 €. Con 1,3 miliardi l'anno si riqualificano circa 45.000-50.000 alloggi popolari.
   - Opzioni: (a) aiuti di emergenza ampi quando i prezzi salgono; (b) aiuti solo ai bonus e investimento del resto; (c) una regola automatica che fissa in anticipo quanto va in aiuti e quanto in investimenti.
4. **Auto elettrica o trasporto pubblico per chi ha poco.**
   - Il leasing sociale aiuta chi deve usare l'auto, ma con 20.000 auto l'anno resta piccolo. Gli stessi soldi possono pagare più autobus nelle aree interne.
   - Opzioni: (a) leasing sociale (azione 7); (b) tutto al trasporto pubblico locale; (c) leasing sociale solo dove non c'è trasporto pubblico (proposta dell'azione 7).

## Dati mancanti

- **Inquilini e proprietari:** la povertà energetica e la classe energetica per titolo di godimento non sono incrociate né in EU-SILC né da ISTAT o OIPE. Il dato 2025 di `ilc_enevh_01` per l'Italia è anomalo (2,6% contro 14,7% nel 2023): va chiarito con l'ISTAT.
- **ERP:** non c'è un dato ufficiale Federcasa sulle classi energetiche, sull'anno di costruzione, sull'uso del Superbonus e sul fabbisogno di riqualificazione. Le cifre Federcasa-Nomisma vengono dalla stampa.
- **Bonus per disagio fisico:** non esiste una stima degli aventi diritto. Servono i dati delle ASL su ossigenoterapia, ventilazione e dialisi domiciliari.
- **Caldo e freddo:** per l'Italia non c'è la ripartizione dei morti da caldo per sesso ed età. Lo studio sul freddo (85.535 morti l'anno) è letto solo dall'abstract. Il numero di iscritti all'anagrafe dei suscettibili non è pubblicato. Il dato sulla casa non abbastanza fresca d'estate è fermo al 2012. Non c'è il dato sui condizionatori per reddito.
- **CER:** il GSE non pubblica i membri per tipo, reddito e Comune. Le cifre sulle CER operative cambiano con la definizione e vengono dalla stampa.
- **Auto elettrica:** i voucher 2025 non sono ripartiti per fascia ISEE e per provincia.
- **Energivori:** mancano il numero di imprese 2026, il valore delle agevolazioni ai gasivori e il costo dell'interrompibilità. Il testo del DDL di bilancio 2027 è letto solo nella stampa.
- **Pratiche scorrette:** non esiste un numero nazionale di contratti non richiesti nell'energia, e non c'è un dato ufficiale sul Registro delle opposizioni.
- **Stranieri e genere:** non esiste la povertà energetica per cittadinanza e sesso con i microdati ISTAT sulle spese (solo i rapporti OIPE).
- **Centri storici e vincoli:** non c'è un dato ufficiale su quante abitazioni non possono installare pannelli o pompe di calore.

## Fonti

**Eurostat**
- API Eurostat, dataset `nrg_pc_204`, `nrg_pc_205`, `nrg_pc_205_c`, `ilc_mdes01`, `ilc_mdes07`, `hlth_dhc140`, `ilc_enevh_01`, `ilc_enevh_02`, `ilc_lvhe11`, `ilc_lvhe12`, `ilc_lvhe13`, `ilc_lvhe15`, `ilc_hcmp03`, `ilc_lvps15`, `road_eqr_carpda`: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/ (gli URL esatti sono nel registro `_registro_03d.csv`).

**ARERA e CSEA**
- ARERA, Rapporto sui bonus sociali 2025 (413/2026/I/com): https://www.arera.it/fileadmin/allegati/docs/26/413-2026-I-com.pdf
- ARERA, Relazione annuale 2026, vol. 1: https://www.arera.it/fileadmin/allegati/relaz_ann/26/RA26_Volume_1.pdf
- ARERA, Relazione annuale 2026, vol. 2: https://www.arera.it/fileadmin/allegati/relaz_ann/26/RA26_Volume_2.pdf
- ARERA, Memoria 360/2026/I/com: https://www.arera.it/fileadmin/allegati/docs/26/360-2026-I-com.pdf
- ARERA, Relazione tecnica 98/2026/R/com: https://www.arera.it/fileadmin/allegati/docs/26/98-2026-R-com_Relazione_tecnica.pdf
- ARERA, maggior tutela III trimestre 2026: https://www.arera.it/fileadmin/allegati/com_stampa/26/Aggiornamento_Maggior_Tutela_III_trimestre_2026.pdf
- ARERA, gas per i vulnerabili, ottobre 2026: https://www.arera.it/comunicati-stampa/dettaglio/gas-valore-materia-prima-vulnerabilita-ottobre-2026
- ARERA, Servizio conciliazione, Relazione 2025: https://arera.it/fileadmin/allegati/consumatori/conciliazione/Relazione_annuale_2025/Servizio_Conciliazione_Relazione_annuale_2025_IT_20260618.pdf
- ARERA, Sportello per il consumatore, Relazione 2025: https://www.arera.it/fileadmin/allegati/consumatori/Sportello_Relazione_annuale_2025.pdf
- CSEA, Rapporto sugli energivori, competenza 2025: https://www.camera.it/temiap/2026/07/30/OCD177-9170.pdf

**Povertà energetica**
- OIPE, La povertà energetica in Italia nel 2024: https://oipeosservatorio.it/wp-content/uploads/2025/12/2025_PE_ITA_2024.pdf
- Banca d'Italia, QEF 1083/2026: https://www.bancaditalia.it/pubblicazioni/qef/2026-1083/QEF_1083_26.pdf
- Banca d'Italia, QEF 845/2024: https://www.bancaditalia.it/pubblicazioni/qef/2024-0845/QEF_845_24_ITA.pdf

**Edifici e case popolari**
- ENEA-CTI, Rapporto certificazione energetica 2025: https://italiainclassea.enea.it/filesystemMedia/1/2025/10/2f16ffcb3d0eecb5a29f7c132b1c2856.pdf
- ENEA, report Superbonus al 31/10/2026: https://www.efficienzaenergetica.enea.it/images/Report_31_10_2026.pdf
- Federcasa-Nomisma, sintesi di stampa: https://www.rinnovabili.it/green-building/building/edilizia-residenziale-pubblica-report-erp/
- Camera, dossier Politiche abitative: https://temi.camera.it/leg19/temi/politiche-abitative.html

**Rinnovabili e comunità energetiche**
- GSE, Dati e informazioni sulle CER: https://www.gse.it/servizi-per-te/autoconsumo/gruppi-di-autoconsumatori-e-comunita-di-energia-rinnovabile/dati-e-informazioni-sulle-cer
- GSE, slide CACER del 12/2/2026: https://greencam.unioncamere.it/wp-content/uploads/2026/02/CACER-Bilancio-e-prospettive-alla-luce-della-revisione-del-PNRR_GSE.pdf
- GSE, Rapporto statistico fotovoltaico 2025: https://www.infobuildenergia.it/wp-content/uploads/2026/11/Solare-Fotovoltaico-Rapporto-Statistico-2025.pdf

**Caldo, freddo e anziani**
- Ministero della salute-DEP Lazio, Rapporto HHWWS-SiSMG estate 2025 (copia): https://storagehub.homnya.net/cmsimage/allegati/allegato1762332559.pdf
- Janoš et al., Nature Medicine 2025, comunicato ISGlobal: https://www.isglobal.org/en/-/62.700-muertes-asociadas-con-el-calor-del-verano-de-2024
- Ballester et al., Nature Medicine 2023: https://www.nature.com/articles/s41591-023-02419-z
- Studio sulla mortalità da freddo e caldo in 7.895 comuni (EBPH): https://riviste.unimi.it/index.php/ebph/article/view/29368
- ISTAT, Anziani: la condizione abitativa 2023: https://www.istat.it/wp-content/uploads/2026/02/Focus_Condizione-abitativa-degli-anziani_Anno-2023.pdf
- ISTAT, Dotazioni energetiche delle famiglie 2024: https://www.istat.it/wp-content/uploads/2025/10/Report_Dotazioni-energetiche-delle-famiglie_Anno-2024.pdf

**Pratiche commerciali**
- AGCM, Relazione annuale 2026: https://agcm.it/dotcmsdoc/relazioni-annuali/relazioneannuale2025/AGCM_Relazione_annuale_2026.pdf
- AGCM, comunicato sul teleselling: https://en.agcm.it/en/media/press-releases/2025/12/PS12978-PS12980-PS12981-PS12983-

**Auto elettrica**
- MASE, bonus auto elettriche: https://www.mase.gov.it/portale/-/pnrr-bonus-veicoli-elettrici-esaurito-plafond-per-incentivo-richiesti-oltre-55.600-voucher
- ACEA, immatricolazioni 2025: https://www.acea.auto/pc-registrations/new-car-registrations-1-8-in-2025-battery-electric-17-4-market-share/

**Esperienze estere**
- DREES, chèque énergie: https://drees.solidarites-sante.gouv.fr/sites/default/files/2024-10/MS24%20-%20Fiche%2036%20-%20Le%20ch%C3%A8que%20%C3%A9nergie.pdf
- Senato francese, rapporto PLF 2025: https://www.senat.fr/rap/l24-144-311-1/l24-144-311-121.html
- Loi 2021-1104: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000043956924
- Regno Unito, MEES: https://www.gov.uk/guidance/domestic-private-rented-property-minimum-energy-efficiency-standard-landlord-guidance
- Germania, CO2KostAufG: https://www.gesetze-im-internet.de/co2kostaufg/
- Francia, leasing sociale: https://www.economie.gouv.fr/actualites/voitures-electriques-50-000-vehicules-attribues-dans-le-cadre-du-leasing-social
- Fouillet et al., 2008: https://doi.org/10.1093/ije/dym253

**Norme europee**
- Reg. (UE) 2023/955 (Fondo sociale per il clima): https://eur-lex.europa.eu/eli/reg/2023/955/oj
- Direttiva (UE) 2024/1275 (EPBD): https://eur-lex.europa.eu/eli/dir/2024/1275/oj
