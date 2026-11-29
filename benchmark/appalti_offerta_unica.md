# Prezzi degli acquisti: quanto si paga in più quando a una gara arriva una sola offerta

*Ricerca del 29 novembre 2026, chiesta da chi guida il progetto (secondo metodo per trovare le inefficienze: «prezzi degli acquisti»). Bozza scritta da un agente AI, non rivista da una persona. Calcolo: `dati/script/09d_appalti_offerta_unica.py`; dati: `dati/serie/09d_appalti_*.csv`. Legenda: [Fatto] con fonte; [Stima] GovernAI; [Valutazione].*

## In breve

- **Perché questo metodo.** I dati pubblici italiani non hanno i prezzi unitari degli acquisti. I dati del Ministero della Salute sui dispositivi medici danno la spesa ma non le quantità; quelli AIFA sui farmaci contano le confezioni per classe, non le dosi dello stesso prodotto. ANAC invece pubblica, gara per gara, **quante offerte sono arrivate e quale ribasso si è ottenuto**. Il confronto tra le gare con un'offerta sola e quelle simili con concorrenza è l'indicatore che la Commissione europea usa nel Single Market Scoreboard. [Fatto]
- **Il perimetro.** Gare del primo semestre 2025 con procedura aperta, ristretta o simile, da 40.000 euro in su, non derivate da accordi quadro e già aggiudicate: **9.781 gare per 24,7 miliardi**. Esclusi i farmaci (CPV 336), dove l'offerta unica dipende spesso dal brevetto (lì è unica l'83% delle gare), e le procedure negoziate senza pubblicazione, che la legge ammette per fornitore unico o urgenza. [Fatto: ANAC, open data CIG 2025 e Aggiudicazioni]
- **Quante gare hanno un'offerta sola: il 35,9%**, il 27,5% del valore. La media UE nel Single Market Scoreboard è del 27% (`benchmark/anticorruzione_diagnosi.md`). [Fatto]
- **Che ribasso si ottiene.** Con un'offerta sola il ribasso mediano è dell'**1,75%**; con due offerte del 10%; con quattro del 16,7%; con dieci o più del 21,5%. [Fatto]
- **Quanto si paga in più.** Applicando a ogni gara con offerta unica il ribasso mediano delle gare simili con concorrenza (stesso tipo di contratto, stessa divisione CPV, stessa classe di importo, stesso criterio), il prezzo pagato in più è di **0,58 miliardi in sei mesi**, circa **1,2 miliardi l'anno**. [Stima]
- **Risparmio ipotizzabile** [Stima]: **0,29 mld l'anno** se un quarto delle gare con offerta unica trova concorrenza, che vuol dire scendere più o meno alla media UE; **0,58 mld** se la trova la metà; **1,17 mld** se la trovano tutte.
- **È concentrato nei contratti grandi.** Le gare oltre 5,5 milioni fanno il 63% del prezzo pagato in più. Per tipo: lavori 0,29 mld nel semestre, servizi 0,17, forniture 0,13. [Fatto]

## Ribasso e numero di offerte

| Offerte | Gare | Ribasso mediano |
|---|---|---|
| 1 | 3.512 | 1,75% |
| 2 | 1.690 | 10,0% |
| 3 | 1.194 | 11,0% |
| 4 | 756 | 16,7% |
| 5 | 510 | 15,1% |
| 6-9 | 866 | 15,5-18,6% |
| 10 e più | 1.253 | 21,5% |

## Per tipo di contratto (primo semestre 2025)

| | Gare | Valore (mld) | Con offerta unica | Ribasso mediano: una offerta / concorrenza | Pagato in più nel semestre (mld) |
|---|---|---|---|---|---|
| Forniture | 3.075 | 9,0 | 45,4% | 1,3% / 15,4% | 0,13 |
| Servizi | 4.268 | 9,8 | 44,2% | 1,8% / 13,0% | 0,17 |
| Lavori | 2.438 | 5,9 | 9,4% | 3,5% / 17,9% | 0,29 |
| **Totale** | **9.781** | **24,7** | **35,9%** | **1,75% / 16,1%** | **0,58** |

Per territorio pesano soprattutto la Lombardia (0,18 mld nel semestre) e le stazioni appaltanti nazionali (0,15 mld): sono anche quelle che comprano di più. La quota di gare con offerta unica va dal 23% delle Marche al 45% delle Province autonome di Trento e Bolzano (`dati/serie/09d_appalti_offerta_unica_regioni.csv`). [Fatto]

## Che cosa dice e che cosa non dice

- **È una stima per difetto e per eccesso insieme.** Per difetto: conta solo le gare già aggiudicate e comunicate ad ANAC (circa metà di quelle del semestre). Per eccesso: una gara può avere un'offerta sola perché il mercato è piccolo o la prestazione è speciale, e in quel caso la concorrenza non arriverebbe comunque. [Valutazione]
- **Il ribasso si misura sulla base d'asta.** Se la base d'asta è già bassa, il ribasso è piccolo anche senza spreco. Per questo il confronto è sempre tra gare simili, e il risparmio si usa come ordine di grandezza. [Valutazione]
- **Non è una prova di illecito.** È uno degli indicatori di rischio di ANAC («Misurare la corruzione») e della Commissione europea: dice dove guardare. [Fatto]

## Che cosa fa già il programma e che cosa si può aggiungere

La proposta **08-P7 «Appalti a vetro»** ha già come obiettivo di portare le aggiudicazioni con offerta unica dal 54,8% (2024, tutte le procedure con confronto) al 45% in 3 anni e al 35% in 5, con un cruscotto pubblico dei rischi. Questa ricerca dà **il valore in euro** di quell'obiettivo. [Fatto: `programma/schede/13_integrita.md`]

Le leve che la letteratura e le esperienze europee indicano per avere più offerte, da valutare come misura aggiuntiva [Valutazione]:
- consultazione preliminare del mercato prima delle gare grandi;
- lotti più piccoli, dove non fanno salire i costi;
- tempi per le offerte più lunghi del minimo e requisiti proporzionati;
- quando arriva una sola offerta in una gara grande, un confronto obbligatorio del prezzo con gare simili prima di aggiudicare.

## Fonti

- ANAC, open data «CIG 2025» (mesi gennaio-giugno) e «Aggiudicazioni» (file completo), https://dati.anticorruzione.it/opendata
- Commissione europea, Single Market Scoreboard, Public procurement (indicatore «single bidder»).
- Ministero della Salute, spesa per dispositivi medici 2018-2021 (senza quantità); AIFA, spesa e consumi della farmaceutica convenzionata e degli acquisti diretti (per classe ATC4 e confezioni): valutate e non usate per i prezzi unitari.
