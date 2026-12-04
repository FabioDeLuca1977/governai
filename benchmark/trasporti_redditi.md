# Trasporti più equi: quanto pesa muoversi secondo quanto guadagni

*Nota di ricerca del 4 dicembre 2026 per l'area 04 (infrastrutture e trasporti). Bozza scritta da un agente AI, non rivista da una persona. Non rifà 04-P3 (Fondo TPL, abbonamento unico a 39 €/mese, tariffa sociale), 04-P6 (aree interne), 04-P8 (camion), 03-P1 (SAD e dividendo climatico), 03-P6 (contributo carburanti nelle crisi) né il leasing sociale di `benchmark/energia_redditi.md` (azione 5). Dove le azioni candidate si sovrappongono lo dico.*

Script nuovo: `dati/script/04f_trasporti_redditi.py` (gira in circa 3-5 minuti; registro `dati/serie/_registro_04f.csv`). Serie in `dati/serie/`:
- da ISTAT: `04f_spesa_trasporti_quinti` (spese delle famiglie 2022-2025, Coicop 2018, 15 voci);
- dai microdati Banca d'Italia IBF 2022: `04f_ibf_auto_decili` (famiglie senza auto, valore delle auto, acquisti, debiti, per decile e ripartizione);
- da Eurostat: `04f_non_puo_permettersi_auto` (ilc_mddu05a/b), `04f_prezzi_trasporti_hicp` (prc_hicp_aind), `04f_ripartizione_modale` (tran_hv_psmod), `04f_tempi_casa_lavoro` (lfso_19plwk28), `04f_hbs_trasporti_quinti_reddito` (hbs_str_t223; per l'Italia solo fino al 2005);
- da IVASS e MEF: `04f_rc_auto_province` e `04f_rc_auto_province_eta` (IPER II trim. 2026 e reddito IRPEF per provincia);
- calcolate: `04f_accise_carburanti_quinti`, `04f_stime_azioni`;
- trascritte: `04f_cifre_trascritte` (78 cifre con fonte e URL).

Legenda: **[Fatto]** dato ufficiale, testo normativo o risultato pubblicato (con fonte); **[Stima]** calcolo GovernAI con ipotesi dichiarate; **[Valutazione]** giudizio.

**Fonti lette.** In testo integrale o tabella: ISTAT, spese delle famiglie 2022-2025 (SDMX) e report 2025; microdati e questionario IBF 2022; Eurostat (5 dataset); IVASS, IPER II trim. 2026 (report e tavole) e Relazione annuale 2026; MEF, Rapporto spese fiscali 2025 e 2023; MASE, Catalogo SAD 2025; MLPS, *I numeri del Bonus trasporti 2023*; Raccomandazione (UE) 2025/1021 sulla povertà dei trasporti; ART, XIII Relazione annuale (settembre 2026); Legambiente, *Pendolaria 2025*; tariffari ATM, ATAC, GTT, Trenitalia (Toscana); Regione Siciliana DDG 3029/2026; Rechnungshof austriaco (ottobre 2025); valutazione BMV e infas del Deutschlandticket (2026); rassegna Ariadne/PIK (2025); EsadeEcPol (2023); CNMC (giugno 2026); governo del Lussemburgo (febbraio 2025). Solo da sintesi o stampa: Piano sociale per il clima italiano (testo ufficiale non pubblico), studio T&E-Università della Tuscia (ottobre 2026), Green Paper del Transport Poverty Lab, UPB Flash 2/2022 (via Pagella Politica), Cour des comptes francese, prezzi TPL di Firenze, Napoli, Palermo, Genova.

---

## In breve

1. **[Fatto] Chi guadagna poco spende poco per muoversi, ma quasi tutto in carburante.** Il quinto di famiglie che spende meno destina ai trasporti 84 € al mese (5,8% della spesa); il quinto più alto 678 € (14,1%). Nel quinto più basso il carburante è 67 € su 84; treno, bus e abbonamenti insieme fanno **5,7 € al mese** (ISTAT 2025).
2. **[Stima] Una famiglia povera su tre non ha l'auto, ma al Sud molte meno.** Nel 2022 è senza auto il **35-37%** delle famiglie dei due decili di reddito più bassi, contro il 6% del nono decile. Nei tre decili più bassi è senza auto il 39% delle famiglie del Nord e solo il **30%** di quelle del Sud e Isole, dove le alternative mancano. Per il decile più povero l'auto vale il 38% del reddito annuo (IBF 2022, microdati).
3. **[Fatto] I prezzi che sono saliti di più sono quelli dei voli e dell'auto.** Dal 2019 al 2025 l'indice generale cresce del 20%. Voli +86%, automobili +18%, manutenzione +19%, RC auto +12% (ma +15% solo dal 2022), abbonamenti integrati +13%, treno +11%, carburanti +12%. In Germania i biglietti integrati sono scesi del 9% (Deutschlandticket), in Spagna del 40% (gratuità) (Eurostat).
4. **[Stima] La RC auto pesa il doppio dove si guadagna meno.** Il premio medio è di 596 € a Napoli e 412 € a Milano. In rapporto al reddito medio per contribuente vale il **2,8%** a Napoli e il 2,7% a Caserta, contro l'1,2% a Milano. Per chi ha meno di 25 anni a Caserta è il 6,2%. Tra province il premio non segue il reddito (correlazione 0,09) (IVASS IPER II trim. 2026, MEF).
5. **[Stima] Le accise pesano di più sul ceto medio-basso che sui più ricchi.** Accisa più IVA sull'accisa: circa 376 € l'anno per il quinto più basso (2,2% della spesa), 722 € per il terzo (2,4%), 1.039 € per il più alto (1,8%). L'ETS2 a 45 €/t aggiungerebbe circa 50 € l'anno al primo quinto e 140 € al quinto (ISTAT, L. 199/2025, ECCO).
6. **[Fatto] Lo Stato aiuta di più l'auto aziendale che l'abbonamento.** Il fringe benefit sulle auto aziendali vale come sussidio **1,59 miliardi** l'anno (MASE). Detrazione del 19% sugli abbonamenti e welfare aziendale per il TPL valgono insieme **50 milioni**: 994.000 persone con 39 € medi di detrazione, 127.000 con 90 € dal datore di lavoro (MEF, RSF 2025).
7. **[Fatto] Il bonus trasporti è finito, e nessuno lo ha valutato.** Nel 2023 sono stati usati 2,79 milioni di buoni (143 milioni, 51 € medi; reddito sotto 20.000 €), il 60% da persone sotto i 30 anni. Click day esaurito in due ore. Non esistono dati per reddito o regione. Dal 2027 il Piano sociale per il clima prevede «Il mio conto mobilità», 100-400 € l'anno, **1,74 miliardi in sei anni** (MLPS; stampa sul Piano).
8. **[Valutazione] All'estero la tariffa bassa per tutti costa molto e sposta poco.** Il Deutschlandticket costa 3 miliardi l'anno e riduce i km in auto di circa il 5%, ma i nuovi utenti sono meno del 5% e non aiuta di più i redditi bassi. A Madrid la gratuità dei treni non ha ridotto il traffico. Funziona meglio una tariffa sociale mirata insieme a più servizio, come ad Amburgo (abbonamento sociale a 22,50 €: quasi il 50% dei più poveri lo usa).

---

## 1. Quanto si spende e per cosa, per quinto

**[Fatto] ISTAT, spesa media mensile 2025, quinti di spesa equivalente** (serie `04f_spesa_trasporti_quinti`).

| € al mese, 2025 | 1° (spende meno) | 2° | 3° | 4° | 5° | Totale |
|---|---|---|---|---|---|---|
| Trasporti, totale | **84** | 140 | 225 | 343 | **678** | 294 |
| di cui acquisto di auto e moto | 3 | 6 | 27 | 70 | 296 | 80 |
| di cui carburanti | **67** | 98 | 128 | 147 | 185 | 125 |
| di cui manutenzione e ricambi | 6 | 18 | 37 | 73 | 104 | 48 |
| di cui pedaggi, parcheggi, altri servizi | 3 | 7 | 15 | 24 | 34 | 16 |
| di cui treno | 0,8 | 1,4 | 3,5 | 6,2 | 11,4 | 4,7 |
| di cui bus, pullman e taxi | 2,2 | 2,2 | 3,2 | 3,7 | 6,7 | 3,6 |
| di cui abbonamenti multimodali | 1,1 | 1,4 | 2,2 | 2,2 | 3,2 | 2,0 |
| di cui aereo | 1,4 | 4,2 | 5,9 | 10,2 | 23,4 | 9,0 |
| **Trasporti, % della spesa** | **5,8** | 7,1 | 8,9 | 10,9 | **14,1** | 10,6 |
| Carburanti, % della spesa | 4,6 | 5,0 | 5,1 | 4,7 | 3,8 | 4,5 |

- **[Fatto]** La quota dei trasporti sale con il reddito, soprattutto perché i ricchi comprano auto. Il carburante invece è quasi proporzionale (4,6-5,1%) e pesa meno solo sul quinto più alto. Questo conferma `energia_redditi.md` § 1.1.
- **[Fatto]** Tra il 2022 e il 2025 la quota dei trasporti scende nel primo quinto (6,4% → 5,8%) e sale nel quinto (12,1% → 14,1%). I poveri non hanno speso di più: hanno tagliato.
- **[Valutazione]** La spesa media dei poveri per il trasporto pubblico è minima. Può voler dire tre cose: abbonamenti già agevolati, nessun servizio vicino, o rinuncia a muoversi. I dati ISTAT non le distinguono. È il motivo per cui la Raccomandazione UE misura anche l'**accesso**, non solo la spesa.
- **[Fatto] Manca la RC auto.** Nella Coicop 2018 l'assicurazione è nella voce 1254, che il flusso ISTAT per quinti non pubblica. Le spese per l'auto qui sono quindi sottostimate di circa 30-45 € al mese per chi ha un'auto.
- **[Fatto] Eurostat HBS.** La serie per quinto di reddito dell'Italia si ferma al 2005 (`04f_hbs_trasporti_quinti_reddito`); nel 2020 l'UE dà il 7,1% per il primo quinto di reddito e il 13,3% per il quinto.

## 2. Chi ha l'auto e chi no

**[Stima] Banca d'Italia, IBF 2022, microdati (9.641 famiglie)** (serie `04f_ibf_auto_decili`). «Senza auto»: valore delle automobili possedute pari a zero (domanda E05).

| Decile di reddito equivalente | Reddito netto medio € | Senza auto % | Valore auto € | Valore auto / reddito % | Ha comprato un'auto nel 2022 % | Debiti per l'auto % |
|---|---|---|---|---|---|---|
| 1° | 8.347 | **34,8** | 3.181 | **38** | 1,5 | 1,6 |
| 2° | 14.018 | **37,1** | 4.404 | 31 | 3,2 | 2,9 |
| 3° | 18.381 | 27,4 | 4.611 | 25 | 4,0 | 7,0 |
| 5° | 24.059 | 22,4 | 7.160 | 30 | 4,2 | 6,5 |
| 7° | 32.521 | 10,9 | 10.590 | 33 | 7,1 | 8,9 |
| 9° | 44.020 | **6,0** | 14.265 | 32 | 14,1 | 12,9 |
| 10° | 82.025 | 8,6 | 18.093 | 22 | 8,5 | 8,0 |
| Totale | 30.740 | 19,3 | 8.832 | 29 | 6,0 | 7,1 |

| Primi tre decili | Senza auto % | Senza alcun mezzo % |
|---|---|---|
| Nord | 39,1 | 31,2 |
| Centro | 33,3 | 29,3 |
| Sud e Isole | **29,9** | 27,5 |

- **[Stima]** Le famiglie povere del Sud hanno l'auto più spesso di quelle del Nord, pur avendo redditi simili. È il segno della **dipendenza forzata dall'auto**: dove il servizio pubblico manca, l'auto si compra anche con poco reddito (vecchia e usata). Coerente con T&E-Tuscia: il 47,7% delle 643.000 famiglie povere più esposte al prezzo del carburante vive in Sicilia, Puglia, Campania e Calabria.
- **[Fatto] Eurostat, persone che non possono permettersi un'auto** (`04f_non_puo_permettersi_auto`): Italia 2,0% nel 2024 (UE 5,6%); tra le persone a rischio di povertà 5,6% (UE 15,9%), il valore più basso dell'UE secondo la Raccomandazione 2025/1021. Nel 2025 il dato italiano raddoppia (4,0%; poveri 10,5%; città 5,7%): **possibile rottura di serie, da verificare**.
- **[Valutazione]** In Italia quasi nessuno dice di «non potersi permettere» l'auto: chi non ce l'ha spesso non guida (anziani soli, persone con disabilità), chi è povero e ce l'ha la tiene anche se costa troppo. L'indicatore UE sottostima la povertà da trasporto italiana, che è soprattutto **povertà «indotta»**: auto obbligata, vecchia, cara da mantenere.

## 3. Prezzi: cosa è aumentato dal 2019

**[Fatto] Eurostat, prezzi al consumo armonizzati, 2025 (2019 = 100)** (`04f_prezzi_trasporti_hicp`).

| Voce | Italia | UE | Germania | Francia | Spagna |
|---|---|---|---|---|---|
| Indice generale | 120,4 | 126,5 | 125,0 | 118,6 | 121,5 |
| Aereo | **185,9** | 140,0 | 127,7 | 138,1 | 103,7 |
| Automobili | 118,4 | 120,7 | 129,6 | 112,4 | 122,2 |
| Manutenzione e riparazione | 119,0 | 133,3 | 138,9 | 131,7 | 123,9 |
| Assicurazione dei mezzi | 111,7 | 129,4 | 161,2 | 124,0 | 125,5 |
| Carburanti | 112,0 | 119,0 | 125,0 | 112,5 | 114,1 |
| Pedaggi, parcheggi, altri servizi | 111,7 | 122,5 | 128,7 | 113,9 | 100,4 |
| Treno | 111,2 | 109,3 | 95,7 | 116,0 | 91,0 |
| Bus, pullman, taxi | 110,2 | 118,8 | 126,3 | 127,8 | 92,7 |
| Biglietti e abbonamenti integrati | 113,0 | 96,3 | **91,1** | 108,8 | **59,5** |

- **[Fatto]** In Italia i trasporti sono cresciuti **meno** dei prezzi in generale, tranne i voli. Il problema non è un'inflazione dei trasporti più alta: è il livello di partenza (auto obbligata) e l'andamento dei salari (vedi `lavoro_salari.md`: salari reali 2025 al 94% del 2019).
- **[Fatto] RC auto.** Il premio medio effettivo delle autovetture è di 421,5 € nel II trimestre 2026: +19% sul 2022 (353 €), ma ancora −13,6% sul 2014. Al netto delle tasse l'Italia paga 320 € contro 194 in Francia e 197 in Spagna, ma il divario con la media di Francia, Spagna e Germania è sceso da 165 € (2008) a 41 € (2024). Nel 2025 il ramo ha un utile tecnico di 731 milioni (392 nel 2024) (IVASS).
- **[Fatto] Voli con le isole.** La Sicilia rimborsa il 25% del biglietto ai residenti, il 50% a studenti, persone con disabilità e famiglie con ISEE sotto 15.000 €, con 10,8 milioni nel 2026. In Sardegna la continuità territoriale fissa tariffe massime per i residenti (30 € per Fiumicino, 44 € per Linate, tasse escluse).

## 4. RC auto: dove si paga di più

**[Stima] Premio medio IPER delle autovetture e reddito complessivo medio per contribuente IRPEF (anno d'imposta 2024)** (`04f_rc_auto_province`, 106 province).

| Provincia | Premio medio € | Reddito medio € | Premio / reddito % | Premio under 25 € | Under 25 / reddito % |
|---|---|---|---|---|---|
| Napoli | **595** | 21.515 | **2,77** | 1.273 | 5,9 |
| Caserta | 534 | 19.863 | 2,69 | 1.229 | **6,2** |
| Foggia | 453 | 18.258 | 2,48 | — | — |
| Prato | 591 | 24.077 | 2,45 | 1.264 | 5,3 |
| Roma | 505 | 28.749 | 1,76 | 1.186 | 4,1 |
| Potenza | 310 | 20.204 | 1,53 | 729 | 3,6 |
| Bolzano | 389 | 29.204 | 1,33 | — | — |
| Milano | 412 | **33.803** | **1,22** | — | — |
| Valle d'Aosta | 340 | 27.157 | 1,25 | 786 | 2,9 |

- **[Fatto]** IVASS: il differenziale Napoli-Aosta è di 255 €, quasi la metà del 2014. Gli under 25 pagano in media 937 €, 2,4 volte chi ha più di 60 anni. La scatola nera dà uno sconto medio di 212 € ed è nel 16% delle polizze (54% a Caserta).
- **[Stima]** Il premio non dipende dal reddito della provincia (correlazione 0,09): dipende dalla frequenza dei sinistri e delle frodi. Il risultato è che **le province più povere del Sud pagano in proporzione il doppio di Milano**. Il reddito per contribuente è un indicatore grossolano: non misura il reddito delle famiglie che hanno l'auto.
- **[Fatto] Il fisco sulla polizza.** Sui premi RC si pagano il contributo al Servizio sanitario nazionale (10,5%) e l'imposta provinciale (fino al 16%). Su una raccolta di circa 13,4 miliardi il contributo vale circa 1,4 miliardi [Stima]. ANFIA stima 4,14 miliardi di tributi su RC, furto e incendio nel 2024 (fonte di settore). Sono imposte proporzionali al premio: **più alto il premio, più alta l'imposta**, quindi pesano di più dove la polizza costa di più.

## 5. Carburanti, accise ed ETS2

**[Stima] Accise pagate per quinto di spesa, 2025-2026** (`04f_accise_carburanti_quinti`). Ipotesi: accisa di 0,6729 €/l su benzina e gasolio dal 2026 (L. 199/2025, art. 1 c. 129); prezzo medio 1,75 €/l; tutta la voce «carburanti» trattata come benzina e gasolio (stima per eccesso); consumi invariati.

| Quinto | Spesa carburanti € l'anno | Litri | Accisa € | Accisa + IVA sull'accisa € | % della spesa totale | ETS2 a 45 €/t € |
|---|---|---|---|---|---|---|
| 1° | 800 | 457 | 308 | 376 | 2,15 | 50 |
| 2° | 1.175 | 671 | 452 | 551 | 2,34 | 74 |
| 3° | 1.540 | 880 | 592 | 722 | **2,38** | 97 |
| 4° | 1.768 | 1.010 | 680 | 830 | 2,20 | 111 |
| 5° | 2.216 | 1.266 | 852 | 1.039 | 1,80 | 139 |

- **[Stima]** Le accise sono leggermente regressive in cima (il quinto più ricco paga l'1,8% della spesa) e piatte sul resto. Il gruppo che paga di più in proporzione è il **ceto medio-basso con l'auto obbligata**.
- **[Fatto] Tagliare le accise per tutti aiuta soprattutto chi ha più auto.** Nel 2022 il taglio è costato 6,5-7,3 miliardi; secondo l'UPB il 10% più ricco ne ha ricevuto 6,5 volte il 10% più povero in valore assoluto (Flash 2/2022, via Pagella Politica). Nel 2026 i tagli temporanei del gasolio legati alla crisi del greggio sono stati ripetuti con otto decreti; il costo totale non è pubblicato.
- **[Fatto] ETS2.** Parte nel 2028. A 45 €/t aggiunge circa 0,11 €/l a benzina e gasolio, a 100 €/t circa 0,25 € (ECCO, ottobre 2025). Il costo per le famiglie di carburanti e riscaldamento è stimato in circa 5 miliardi l'anno a 45 €/t (`energia_redditi.md` § 8, serie `03c_ets2_costo_quinti`): qui non lo ricalcolo.
- **[Fatto] Il carburante è il primo gettito dell'auto.** Nel 2024 accise e IVA sui carburanti valgono 39,7 miliardi su 83 miliardi di gettito legato alla motorizzazione (ANFIA, fonte di settore).

## 6. Treni, autostrade e trasporto pubblico locale

- **[Fatto] Il treno pesa poco.** Nel 2024 il treno fa il 7,0% dei passeggeri-km su terra in Italia, contro l'8,9% nell'UE, il 10,6% in Germania e l'11,6% in Francia. L'auto fa l'83,3% (Eurostat `tran_hv_psmod`).
- **[Fatto] Ma si va al lavoro vicino.** Nel 2019 il 41% degli occupati italiani impiega meno di 15 minuti per andare al lavoro (UE 29%); il 28,6% ci mette 30 minuti o più (UE 36,3%). Nelle aree rurali il 46% resta sotto i 15 minuti (Eurostat, modulo LFS 2019). Nel 2023 il 71% degli occupati va al lavoro guidando l'auto (ISTAT AVQ, dato da verificare).
- **[Fatto] AV e regionali.** Roma-Milano in Frecciarossa a tariffa base costa 95 €, circa 0,16 €/km (Legambiente). Un abbonamento regionale mensile per 41-50 km costa 88 € in Toscana, 73 € in Calabria, circa 91 € in Lombardia: con 44 viaggi al mese sono circa 0,04 €/km [Stima]. Il regionale costa per km un quarto dell'AV, ma per un pendolare vale il 4-5% di uno stipendio da 1.800 € netti.
- **[Fatto] Il TPL si paga poco con i biglietti.** I biglietti coprono il 25,6% dei costi (Osservatorio TPL, 2023), contro l'obiettivo del 35% del d.lgs. 422/1997; per la contabilità ART circa il 17%. Il Fondo TPL 2025 è di 5,35 miliardi: −35% reale sul 2009 (Legambiente).
- **[Fatto] Abbonamenti urbani 2026.** Milano 39 € al mese (annuale 330; 50 € l'anno con ISEE fino a 6.000 €; 22 € al mese sotto i 27 anni); Roma 35 € (annuale 250); Firenze 42,40 € dal 1° agosto 2026 (31 con ISEE; stampa); Torino 25 € sotto i 26 anni; Bari 20 € l'anno per i residenti con «Muvt»; in Emilia-Romagna gratis per elementari e medie, e per le superiori con ISEE fino a 30.000 € («Salta su!»). Le tariffe sociali esistono, ma **ognuna con regole, soglie e domande diverse**.
- **[Fatto] Autostrade.** Ricavi da pedaggio di circa 7,4 miliardi nel 2024. Nel 2026 le tariffe salgono dell'1,5% per quasi tutte le concessionarie, dopo che la Corte costituzionale (sent. 147/2025) ha fatto cadere il blocco. Dal 2025 l'ART impone il rimborso del pedaggio per code da cantiere (50-100%) e vieta di recuperarlo in tariffa. Gli sconti per pendolari (fino al 20% sotto i 50 km, ASPI, dal 2014) non risultano più confermati.

## 7. Aiuti pubblici: chi li prende

| Misura | Costo annuo | Chi la usa | Fonte |
|---|---|---|---|
| Fringe benefit auto aziendali (tassato al 50%, 20% ibride plug-in, 10% elettriche) | **1.589 mln** (stima SAD) | Dipendenti con auto ad uso promiscuo: numero non pubblicato | MASE, Catalogo SAD 2025, TR.SI.04 |
| Detrazione 19% abbonamenti TPL (tetto 250 €) | 38,9 mln | 993.962 persone, 39,1 € medi | MEF, RSF 2025, misura 171 |
| Abbonamento TPL pagato dal datore, esente | 11,4 mln | 126.645 persone, 90,3 € medi | MEF, RSF 2025, misura 402 |
| Bonus trasporti 2023 (60 €, reddito < 20.000 €) | 143 mln (una volta) | 2,79 mln buoni, 60% under 30 | MLPS |
| «Il mio conto mobilità» (Piano sociale per il clima, dal 2027) | circa 290 mln (1,74 mld in 6 anni) | ISEE fino a 20.000 €, 100-400 € l'anno; platea 1-5 milioni secondo le fonti | stampa |

- **[Fatto]** La detrazione TPL è cresciuta del 33% in beneficiari in due anni, e dal 2025 i dati entrano nella precompilata. Ma **non arriva a chi non paga IRPEF** (incapienti) e il massimo è 47,50 € l'anno. Il dettaglio per reddito non è pubblicato.
- **[Fatto]** T&E stima 14,3 miliardi l'anno di vantaggi fiscali complessivi alle auto aziendali non elettriche (fringe benefit, ammortamento, IVA, carte carburante): perimetro molto più ampio della spesa fiscale ufficiale, stima di una ONG.
- **[Valutazione]** L'auto aziendale va soprattutto a dirigenti e quadri, l'abbonamento agevolato a chi ha un lavoro dipendente stabile e capienza fiscale. Gli aiuti fiscali alla mobilità sono quindi **regressivi**. Il bonus trasporti era mirato (60% under 30, reddito basso) ma a click day, una tantum e non valutato. Il «conto mobilità» lo rende stabile: bisogna evitare di ripetere la domanda a sportello.

## 8. Povertà da trasporto: definizione e misure

- **[Fatto] Definizione UE** (Reg. 2023/955, art. 2, punto 2): incapacità o difficoltà di sostenere i costi del trasporto pubblico o privato, oppure mancanza di accesso o accesso limitato al trasporto necessario per raggiungere servizi e attività socio-economiche essenziali, tenendo conto del contesto nazionale e territoriale.
- **[Fatto] Indicatori della Raccomandazione (UE) 2025/1021** (allegato I): non potersi permettere un'auto; biglietti TPL troppo cari; spesa per trasporti oltre il 6% o oltre il doppio della mediana con spesa totale bassa; fermata troppo lontana o accesso molto difficile; pendolarismo oltre 30 minuti; persone in deprivazione che possiedono comunque un'auto.
- **[Fatto] Stime italiane.**
  - T&E e Università della Tuscia (ottobre 2026): **4,9 milioni** di famiglie (18,5%) spendono per la mobilità oltre il doppio della quota mediana; spesa media 297 € al mese; 766 comuni (9,7%) senza alternative all'auto; auto elettriche 7,8 ogni 1.000 abitanti nei comuni più ricchi e 1,5 nei più poveri.
  - Transport Poverty Lab (Fondazione per lo sviluppo sostenibile, marzo 2026, via stampa): **1,2 milioni** di famiglie in povertà «acuta» (basso reddito e nessuna alternativa); in Calabria oltre il 10%, in Trentino-Alto Adige sotto il 2%.
  - ISTAT: il **34,5%** delle famiglie dichiara difficoltà di collegamento con i mezzi pubblici nella propria zona (2024; 32,7% nel 2023).
- **[Fatto] Piano sociale per il clima** (CdM 4/8/2026, 9,3 miliardi 2026-2032; testo non pubblico, dati di stampa): 4,63 miliardi ai trasporti, di cui 1,74 al conto mobilità; il resto a servizi a chiamata, sharing, hub nelle aree interne e rinnovo dei veicoli commerciali di microimprese. **Il leasing sociale non c'è.** La platea ufficiale di famiglie in povertà da trasporto non è pubblicata.
- **[Fatto] Lavoro.** Non esiste un dato ufficiale su chi rinuncia a un lavoro per mancanza di trasporto: l'indagine sulle forze di lavoro non ha il motivo «trasporti» tra le cause di inattività.

---

## 9. Cosa funziona altrove

- **[Fatto] Germania, Deutschlandticket.** 63 € al mese nel 2026 (66,80 dal 2027, poi indicizzato), 14,5 milioni di abbonati, 3 miliardi l'anno di fondi pubblici (Bund e Länder) fino al 2030. Effetti: km in auto circa −5% (controllo sintetico, Amberg e Koch 2025); CO2 −2,5/3 Mt l'anno secondo la valutazione ufficiale; nuovi utenti veri meno del 5%; **nessun beneficio maggiore per i redditi bassi** (infas 2026). Amburgo, con un abbonamento sociale a 22,50 €, raggiunge quasi il 50% di diffusione nella fascia più povera.
- **[Fatto] Austria, KlimaTicket.** 1.400 € l'anno dal 2026. 1,13 miliardi di contributi pubblici 2021-2024 tra biglietto nazionale e regionali; CO2 evitata 0,11 Mt nel 2024, lo 0,2% dei trasporti. Per la Corte dei conti l'effetto è «piuttosto modesto» e il ministero non conosceva il profilo degli utenti.
- **[Fatto] Lussemburgo, gratis dal 2020.** Costo iniziale 41 milioni l'anno di biglietti persi. Passeggeri del treno da 25 a 31,3 milioni (2019-2024), ma il traffico in auto non è calato: la gratuità si aggiunge alle abitudini (LISER).
- **[Fatto] Malta, bus gratis per i residenti dal 2022.** 82,9 milioni di viaggi nel 2025 (+9,5%); l'auto come mezzo principale scende dal 55% al 53%. Nessuna valutazione causale.
- **[Fatto] Spagna.** Abbonamenti Renfe gratuiti 2022-2025: nessuna riduzione significativa del traffico a Madrid (EsadeEcPol, controllo sintetico). Dopo la fine, il 26% dei beneficiari ha smesso di usare il treno (CNMC). Dal 2026 «abono único» a 60 € (30 € sotto i 26 anni), 1,37 miliardi nel 2026 insieme agli sconti locali.
- **[Fatto] Francia.** Il datore di lavoro rimborsa per legge il **50% dell'abbonamento** del dipendente; il «forfait mobilités durables» è esente fino a 600 € l'anno. La Cour des comptes (2025) giudica la gratuità urbana in circa 40 città poco efficace per togliere auto e consiglia misure mirate.
- **[Fatto] Elasticità.** Un taglio del 10% del prezzo aumenta i passeggeri del bus di circa il 4% nel breve periodo e fino al 10% nel lungo (Paulley e altri 2006). In Irlanda una gratuità simulata darebbe +22% di passeggeri ma solo −1% di viaggi in auto, soprattutto a scapito di piedi e bici (EY per NTA, 2023).
- **[Valutazione] Lezione.** La tariffa bassa per tutti è cara e sposta soprattutto chi già usa il trasporto pubblico. Per l'equità funzionano tre cose: **tariffa sociale automatica**, **contributo del datore di lavoro** e **più servizio** dove manca. È la logica di 04-P3 (prima l'offerta), che però oggi è fuori dal programma intermedio per mancanza di risorse.

---

## 10. Azioni candidate (ordini di grandezza)

Costi annui a regime per la finanza pubblica, **[Stima]** GovernAI da verificare (`04f_stime_azioni`). Il programma intermedio non ha margine: le azioni usano fondi europei vincolati, spostano risorse da sussidi regressivi o sono regolatorie.

**A. «Abbonamento sociale automatico»: la parte di 04-P3 che si può fare subito**
- Chi ha ISEE sotto 20.000 € paga l'abbonamento annuale del proprio bacino (urbano o regionale) al **massimo il 25% del prezzo pieno** (circa 80-100 € l'anno nelle grandi città). Nessun click day: lo sconto si applica all'acquisto, verificando l'ISEE con l'INPS, come per il bonus sociale elettrico.
- Lo Stato rimborsa alle aziende la differenza con un prezzo standard. Le Regioni che hanno già tariffe sociali più generose le mantengono.
- È il modo di spendere il **conto mobilità del Piano sociale per il clima**: invece di 100-400 € sparsi, un abbonamento quasi gratis per chi lo usa ogni giorno, più il voucher per chi non ha servizio.
- Costo: 1,5-2,5 milioni di utenti per 15-20 € al mese di sconto = **0,3-0,6 mld**. Di questi 0,29 sono già nel Piano (75% Fondo sociale per il clima, 25% cofinanziamento nazionale). Costo nazionale aggiuntivo: **0-0,3 mld**.
- Chi paga: Fondo sociale per il clima e Stato; la parte eccedente con SAD05 (sotto).
- Strumento: decreto MIT-MASE-MEF attuativo del Piano, con intesa in Conferenza unificata.
- UE: compatibile; il Reg. 2023/955 (art. 8) ammette espressamente il sostegno a tariffe ridotte del trasporto pubblico per le persone in povertà da trasporto. Costituzione: il TPL è materia regionale (art. 117, c. 4); un fondo statale vincolato richiede l'intesa con le Regioni (giurisprudenza costante della Corte costituzionale) oppure la qualificazione come livello essenziale delle prestazioni (art. 117, c. 2, lett. m).
- Sovrapposizioni: **è la versione più economica e mirata di 04-P3** (art. 4, tariffa sociale), senza l'abbonamento unico a 39 € per tutti né l'indicizzazione del Fondo. Può entrare nel programma intermedio perché usa risorse UE già assegnate. Sostituisce il bonus trasporti; coerente con il canale unico del buono energia di 03-P6.

**B. «Metà abbonamento lo paga il datore di lavoro» (modello francese)**
- Le imprese con almeno 50 addetti e le pubbliche amministrazioni rimborsano il 50% dell'abbonamento TPL o ferroviario dei dipendenti che lo chiedono. Il rimborso è esente da IRPEF e contributi e deducibile. Le imprese più piccole possono farlo su base volontaria, come oggi.
- Costo: 1-2 milioni di dipendenti per 150-200 € l'anno; per lo Stato la perdita di gettito vale **0,05-0,16 mld**, più il costo come datore pubblico (circa 0,1 mld) [Stima].
- Chi paga: imprese (costo del lavoro, modesto) e Stato.
- Copertura: **SAD05** (auto aziendali, 0,15-0,3 mld nel menu coperture): si sposta il vantaggio dall'auto aziendale all'abbonamento.
- Strumento: legge di bilancio (art. 51 TUIR) e legge ordinaria per l'obbligo.
- UE: misura generale, non aiuto di Stato. Costituzione: obbligo proporzionato per l'impresa (art. 41, utilità sociale e ambiente).
- Sovrapposizioni: nessuna scheda la prevede; usa SAD05, che oggi non ha una destinazione vincolata.

**C. La detrazione TPL diventa uno sconto alla cassa**
- La detrazione del 19% (max 47,50 €) diventa un credito che chi è incapiente riceve come sconto immediato all'acquisto, o è assorbita dall'azione A per chi ha ISEE sotto soglia.
- Costo: **0,015-0,03 mld** in più rispetto ai 38,9 milioni attuali.
- Strumento: legge di bilancio (art. 15 TUIR) e decreto attuativo.
- Sovrapposizioni: `fisco_aliquote.md` e il riordino delle detrazioni; se si fa A, C riguarda solo chi sta tra 20.000 € di ISEE e la soglia IRPEF.

**D. «Compensazione carbonio per chi non ha alternative» dal 2028**
- Dal 2028 una parte delle aste nazionali ETS2 finanzia un rimborso annuo automatico alle famiglie con ISEE basso che vivono nei comuni senza alternative all'auto (indicatore ISTAT di accessibilità da costruire; T&E ne conta 766). Importo: circa 150-250 € l'anno, più del costo ETS2 sul carburante del primo quinto (50 € a 45 €/t).
- Regola permanente: niente tagli generalizzati delle accise oltre sei mesi senza una valutazione per decile (già in 03-P6).
- Costo: 0,6-0,7 milioni di famiglie per 150-250 € = **0,1-0,16 mld**, interamente da aste ETS2 (fondo ETS2_FSC).
- Strumento: decreto legislativo di recepimento della direttiva ETS2 (art. 30 quinquies e seguenti della dir. 2003/87/CE come modificata); pagamento con il buono energia di 03-P6.
- UE: le entrate ETS2 devono andare a clima e misure sociali: compatibile. Costituzione: nessun problema.
- Sovrapposizioni: **variante territoriale del dividendo climatico 03-P1** e versione stabile del contributo carburanti di 03-P6, che vale solo nelle crisi. Non duplica il leasing sociale (`energia_redditi.md` az. 5), che può usare lo stesso indicatore territoriale.

**E. «RC auto giusta»**
- Obbligo per le compagnie di offrire nelle 20 province più care un contratto con scatola nera a un premio massimo pubblicato da IVASS per chi non ha sinistri da 5 anni, compresi i giovani.
- Banca dati antifrode comune e controlli mirati nelle province con più frodi; esito dell'indagine conoscitiva IVASS-AGCM annunciata nel 2026.
- Opzione con costo: dimezzare il contributo SSN del 10,5% per gli assicurati sotto i 26 anni con ISEE sotto 20.000 € (**0,02-0,05 mld** [Stima grezza]).
- Strumento: legge annuale sulla concorrenza e regolamento IVASS (Codice delle assicurazioni private).
- UE: la dir. 2009/138/CE (Solvibilità II) vieta il controllo preventivo delle tariffe; un premio massimo obbligatorio va limitato a un'offerta standard, non a tutte le polizze. Rischio giuridico medio. Costituzione: art. 41.
- Sovrapposizioni: nessuna.

**F. «Sconto pendolari in autostrada» nei nuovi piani tariffari**
- Nei nuovi piani economico-finanziari delle concessioni (L. 193/2024, delibera ART 240/2025) uno sconto obbligatorio del 30% per chi fa almeno 20 transiti al mese su tratte fino a 50 km, compensato dentro la tariffa.
- Costo per il bilancio: **0**. Costo per i concessionari o per gli altri utenti: 0,03-0,14 mld su 7,4 di ricavi.
- Strumento: atto di indirizzo MIT e delibera ART; fondo TARIFFE.
- UE: compatibile con la dir. 1999/62/CE come modificata (consente riduzioni per utenti frequenti, entro limiti). Costituzione: nessun problema.
- Sovrapposizioni: opzione T di 04-P8 (componente CO2 sui pedaggi dei camion), che riguarda altri veicoli.

**G. «Lavoro raggiungibile»**
- Chi è preso in carico da GOL o dall'ADI/SFL e accetta un lavoro a più di 20 km riceve per 6 mesi l'abbonamento gratuito o un rimborso chilometrico. Nelle aree industriali e ZES senza servizio, gare per navette consortili con le imprese.
- Costo: **0,03-0,09 mld**, su FSE+ (programma GOL).
- Strumento: decreto MLPS sulle misure di GOL; accordi con Regioni e consorzi industriali.
- UE: ammissibile al FSE+. Costituzione: nessun problema.
- Sovrapposizioni: 02-C4 (ADI con «lavoro che conviene»), 02-C9 (GOL), 04-P6 (trasporto a chiamata nelle aree interne).

**Riepilogo.** A, C, D, G usano soprattutto fondi UE vincolati (Fondo sociale per il clima, ETS2, FSE+): costo nazionale netto **0,05-0,4 mld**. B è coperta da SAD05. E e F sono regolatorie. Insieme non sostituiscono 04-P3: danno la tariffa sociale **senza** aumentare il servizio, che resta il nodo vero al Sud.

---

## 11. Scelte politiche aperte

1. **Prezzo basso per tutti o prezzo bassissimo per chi ha poco?**
   - Opzione 1: abbonamento unico a 39 € per tutti (04-P3 PIENA). Semplice e popolare, ma costoso e utile soprattutto a chi già viaggia (lezione tedesca e austriaca).
   - Opzione 2: tariffa sociale automatica (azione A). Costa un quinto, ma lascia invariato il prezzo per il ceto medio e richiede l'ISEE.
   - Opzione 3: nessuno sconto ora, tutte le risorse sul servizio (più corse al Sud).
2. **Aiutare secondo il reddito o secondo il luogo?** La famiglia povera di Milano ha la metropolitana; il lavoratore a reddito medio di un comune della Calabria interna ha solo l'auto. Opzioni: solo ISEE (semplice, ma ignora l'assenza di servizio); ISEE più indicatore territoriale (più giusto, più complesso: va costruito con l'ISTAT); due strumenti separati (abbonamento sociale in città, compensazione carbonio fuori).
3. **Obbligare i datori di lavoro o incentivarli?** In Francia il 50% dell'abbonamento è un obbligo. In Italia oggi è un benefit volontario usato da 127.000 persone. Un obbligo sposta un piccolo costo sulle imprese e rende la misura universale per i dipendenti; un incentivo lascia fuori proprio i lavori poveri.
4. **A chi vanno le entrate dell'ETS2 sui carburanti?** Opzioni: dividendo uguale per tutti (03-P1); compensazione mirata a chi non ha alternative (azione D); più servizio di trasporto pubblico. Lo stesso euro non può fare le tre cose.

## 12. Dati mancanti

- RC auto per reddito della famiglia (IPER non lo rileva) e voce Coicop 1254 nei dati ISTAT per quinto.
- Distribuzione per classe di reddito della detrazione TPL (codice 40 del quadro E) e numero e reddito di chi ha l'auto aziendale: servono elaborazioni ad hoc del Dipartimento Finanze.
- Bonus trasporti 2022 e 2023 per reddito, regione e titolo di viaggio; consuntivo ufficiale 2022.
- Testo ufficiale del Piano sociale per il clima italiano (platea, indice di vulnerabilità, definizione nazionale).
- Rinuncia al lavoro o alla formazione per mancanza di trasporto (nessuna rilevazione ISTAT o INAPP).
- Indicatore ufficiale di accessibilità al TPL per comune (fermata entro 500 m e frequenza); stime JRC per l'Italia.
- Ricavo medio per passeggero-km dell'alta velocità; corrispettivi regionali Trenitalia 2025.
- Spiegazione del raddoppio 2025 dell'indicatore Eurostat «non può permettersi un'auto» per l'Italia.
- Prezzi ufficiali 2026 degli abbonamenti di Napoli, Palermo, Genova, Venezia e Bologna (in parte solo da stampa).

## 13. Fonti principali

- ISTAT, spese delle famiglie (SDMX 31_740_DF_DCCV_SPEMEFAM_COICOP_2018_7): https://esploradati.istat.it/SDMXWS/rest/data/IT1,31_740_DF_DCCV_SPEMEFAM_COICOP_2018_7,1.0/ALL ; report 2025: https://www.istat.it/wp-content/uploads/2026/10/REPORT_Spese-per-consumi-2025.docx.pdf
- Banca d'Italia, IBF 2022, microdati: https://www.bancaditalia.it/statistiche/tematiche/indagini-famiglie-imprese/bilanci-famiglie/distribuzione-microdati/documenti/ind22_ascii.zip
- Eurostat: ilc_mddu05b, ilc_mddu05a, prc_hicp_aind, tran_hv_psmod, lfso_19plwk28, hbs_str_t223 (API: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/)
- IVASS, IPER II trim. 2026: https://www.ivass.it/pubblicazioni-e-statistiche/statistiche/comunicazioni-statistiche/2026/cs-n-7-2026/cs_n_7_2026_Report_IPER.pdf ; tavole: https://www.ivass.it/pubblicazioni-e-statistiche/statistiche/comunicazioni-statistiche/2026/cs-n-7-2026/cs_n_7_2026_tavole_II_trimestre.xlsx
- IVASS, Relazione annuale 2026: https://www.camera.it/temiap/2026/06/30/OCD177-9091.pdf
- MEF, IRPEF su base comunale 2024: https://www1.finanze.gov.it/finanze/analisi_stat/public/v_4_0_0/contenuti/Redditi_e_principali_variabili_IRPEF_su_base_comunale_CSV_2024.zip
- MEF, Rapporto spese fiscali 2025: https://www.mef.gov.it/export/sites/MEF/documenti-allegati/2025/RSF-2025-bis.pdf ; 2023: https://www.camera.it/temiap/2025/01/20/OCD177-7804.pdf
- MASE, Catalogo SAD 2025: https://www.camera.it/temiap/2025/11/26/OCD177-8641.pdf
- MLPS, Bonus trasporti 2023: https://www.lavoro.gov.it/priorita/pagine/i-numeri-del-bonus-trasporti-2023
- Raccomandazione (UE) 2025/1021: https://www.boe.es/doue/2025/1021/L00001-00012.pdf (anche https://eur-lex.europa.eu/eli/reco/2025/1021/oj)
- Piano sociale per il clima: https://www.mase.gov.it/portale/-/il-cdm-ha-esaminato-il-piano-sociale-per-il-clima-9-3-miliardi-per-famiglie-microimprese-e-mobilita ; ItaliaOggi 31/8/2026: https://www.italiaoggi.it/economia-e-politica/cosa-prevede-il-piano-sociale-per-il-clima-da-9-3-miliardi-di-euro-le-misure-per-famiglie-e-imprese-e1gk5myk
- T&E e Università della Tuscia: https://www.transportenvironment.org/te-italia/articles/poverta-dei-trasporti-quasi-una-famiglia-italiana-su-cinque-fatica-a-sostenere-il-costo-della-mobilita ; auto aziendali: https://www.transportenvironment.org/uploads/files/Parte-flotte-TE-briefing_31_10_25.pdf
- Transport Poverty Lab (via Avvenire): https://www.avvenire.it/attualita/economica-o-di-accesso-la-poverta-dei-trasporti-genera-esclusione-sociale_106513
- ISTAT, Rapporto SDGs 2025, Goal 11: https://www.istat.it/storage/rapporti-tematici/sdgs/2025/Goal11-2025.pdf
- Camera, accise: https://temi.camera.it/leg19/temi/19_tl18_accise.html ; ECCO su ETS2: https://www.rinnovabili.it/wp-content/uploads/2025/10/Policy-briefing_ETS2-e-costi-dell-energia_convenienza-per-i-consumatori-1.pdf ; UPB Flash 2/2022: https://www.upbilancio.it/wp-content/uploads/2022/10/Flash_2_2022.pdf
- ANFIA, fiscalità auto 2024: https://s3.eu-south-1.amazonaws.com/wp.cluster01.trucknews.it/wp-content/uploads/2025/12/CS_FISCALITA_2024-PREV.2025_DEF.pdf
- ART, XIII Relazione annuale: https://www.autorita-trasporti.it/wp-content/uploads/2026/09/2026-ART-Relazione-Annuale_web.pdf
- Legambiente, Pendolaria 2025: https://www.legambiente.it/wp-content/uploads/2025/12/Rapporto-Pendolaria-20esima-edizione-1.pdf
- Tariffe: ATM https://www.atm.it/it/ViaggiaConNoi/Documents/TARIFFE%20ATM.pdf ; ATAC https://www.atac.roma.it/biglietti-e-abbonamenti ; GTT https://www.gtt.to.it/cms/en/fares ; Emilia-Romagna https://mobilita.regione.emilia-romagna.it/saltasu ; Trenitalia Toscana https://www.trenitalia.com/content/dam/trenitalia/allegati/info/condizioni-generali-di-trasporto/parte-iii-trasporto-regionale/tariffa-40-versioni-precedenti/Tariffa_40_17_Toscana%20dal%2006.02.26%20al%2031.07.26.pdf
- Regione Siciliana, caro voli: https://www.regione.sicilia.it/index%2Ephp/system/files/2026-11/DDG%203029_Caro_Voli_Estensione_10_gennaio_2027_e_Massimali%20%281%29.pdf
- Germania: https://www.bundesregierung.de/breg-de/aktuell/deutschlandticket-2134074 ; https://www.bmv.de/SharedDocs/DE/Pressemitteilungen/2026/027-schnieder-evaluation-deutschlandticket.html ; https://www.infas.de/wp-content/uploads/2026/08/evaluation-deutschlandticket_Nutzung_Verbreitung.pdf ; https://www.bundestag.de/presse/hib/kurzmeldungen-1107716 ; Ariadne/PIK: https://doi.org/10.48485/pik.2025.005
- Austria: https://rechnungshof.gv.at/rh/home/home_1/fragen-medien/Presseinformation_KlimaTicket_31.10.2025.pdf
- Lussemburgo: https://gouvernement.lu/fr/actualites/toutes_actualites/communiques/2025/02-fevrier/28-bilan-transport-gratuit.html ; https://transports.public.lu/dam-assets/publications/mobilite/transports-collectifs/20200212-mobilite-gratuite-fr-texte-faq.pdf
- Malta: https://nso.gov.mt/road-transport-public-transport/ ; https://www.independent.com.mt/articles/2024-01-30/local-news/31-6m-spent-by-government-on-free-public-transport-in-15-months-6736258210
- Spagna: https://www.esade.edu/ecpol/wp-content/uploads/2023/10/AAFF_ESP_EsadeEcPol_Brief44_Cercanias_v7.pdf ; https://www.cnmc.es/prensa/panel-hogares-gratuidad-trenes-20260612 ; https://valenciaplaza.com/valenciaplaza/nacional/el-gobierno-cifra-en-1371-millones-el-coste-del-abono-unico-y-la-prorroga-de-los-descuentos-en-2026
- Francia: https://www.ecologie.gouv.fr/politiques-publiques/faq-forfait-mobilites-durables-fmd ; https://www.banquedesterritoires.fr/transports-collectifs-urbains-la-gratuite-peut-couter-cher-pointe-la-cour-des-comptes
- Irlanda (EY per NTA): https://www.nationaltransport.ie/wp-content/uploads/2023/03/EY_Fare-Free-Travel-Report_Final-To-Publish.pdf ; Paulley e altri 2006: https://doi.org/10.1016/j.tranpol.2005.12.004
- Greenpeace, prezzi nelle capitali (via Euronews): https://www.euronews.com/2026/09/17/which-european-cities-have-the-most-expensive-public-transport
