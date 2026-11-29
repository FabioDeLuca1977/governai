# Opere pubbliche fuori tempo e fuori costo: quanto costano le varianti e i ritardi

*Ricerca del 29 novembre 2026, chiesta da chi guida il progetto (quarto metodo per trovare le inefficienze: «opere fuori costo»). Bozza scritta da un agente AI, non rivista da una persona. Calcolo: `dati/script/09f_opere_scostamenti.py`; dati: `dati/serie/09f_opere_*.csv`. Legenda: [Fatto] con fonte; [Stima] GovernAI; [Valutazione].*

## In breve

- **Le opere che finiscono in ritardo sono una su quattro.** Delle 243.216 opere pubbliche concluse tra il 2010 e l'ottobre 2026 con date complete, il **24,7%** termina i lavori con oltre un mese di ritardo, in mediana **5 mesi** (153 giorni); in media i lavori durano il **16% in più** del previsto. Le più colpite sono le opere tra 100.000 euro e 5 milioni: un terzo è in ritardo. [Fatto: OpenBDAP-RGS, Monitoraggio Opere Pubbliche]
- **Le varianti si mangiano un quarto dei ribassi.** Sulle 24.771 opere concluse con una sola gara e dati coerenti (6,4 miliardi aggiudicati), il **23,8%** costa alla fine più del 5% oltre l'aggiudicazione e il **12,6%** supera perfino la base d'asta. In tutto le modifiche in corso d'opera aggiungono il **6,8%** all'aggiudicato e si riprendono il **24,8%** dei ribassi ottenuti in gara. [Fatto]
- **Quanto vale in un anno.** Nel 2025 si sono appaltati lavori fino a 10 milioni per circa 29 miliardi l'anno (ANAC, CIG del primo semestre per due). Se le varianti aggiungono il 6,8% all'aggiudicato, sono circa **1,8 miliardi l'anno** pagati in più. Evitarne un quarto vale circa **0,45 mld l'anno**, la metà circa **0,9 mld**. [Stima]
- **Non tutte le varianti sono sprechi.** Molte nascono da imprevisti veri (terreno, ritrovamenti, prezzi dei materiali dopo il 2022). Ma la letteratura e i controlli di ANAC e Corte dei conti indicano come causa principale la **progettazione carente**, soprattutto negli enti piccoli senza tecnici. [Valutazione]

## I tempi, per classe di costo

| Costo dei lavori | Opere concluse | In ritardo oltre 30 giorni | Ritardo mediano (giorni) | Durata effettiva / prevista |
|---|---|---|---|---|
| Fino a 100.000 € | 69.333 | 21,9% | 113 | 1,23 |
| 100.000 € - 1 mln | 43.972 | 35,1% | 147 | 1,25 |
| 1-5 mln | 6.108 | 31,3% | 249 | 1,19 |
| 5-50 mln | 1.499 | 14,9% | 387 | 0,89 |
| Oltre 50 mln | 401 | 5,2% | 615 | 0,75 |
| Costo non indicato | 121.902 | 22,3% | 184 | 1,15 |
| **Totale** | **243.216** | **24,7%** | **153** | **1,16** |

**Attenzione alle grandi opere.** Sembrano puntuali, con durata più corta del previsto, ma è un effetto dei dati: nel monitoraggio le date e i costi «previsti» possono essere aggiornati durante l'opera, così lo scostamento sparisce. Quando si sbagliano, poi, sbagliano di molto: il ritardo mediano delle grandi opere in ritardo supera un anno e mezzo. [Fatto per i numeri; Valutazione per la lettura]

## Che cosa dice e che cosa non dice

- **Il confronto con l'aggiudicazione è più solido** di quello con il «previsto», perché l'importo aggiudicato non si aggiorna. Per questo il costo è misurato su questo confronto. [Valutazione]
- **Il campione è fatto soprattutto di opere piccole** (24.771 opere per 6,4 miliardi): la stima annua vale per i lavori fino a 10 milioni, non per le grandi opere. [Fatto]
- **Una variante non è una prova di spreco.** Serve leggere le motivazioni, che il monitoraggio non riporta. [Valutazione]

## Che cosa fa già il programma e che cosa si può aggiungere

- **09-C3 «Squadre tecniche della Repubblica»** porta progettisti e uffici gare qualificati ai Comuni piccoli: è la risposta più diretta alla progettazione carente. Questa ricerca dà il valore in euro di una progettazione migliore.
- **04-P4 «Nessuna grande opera senza prova dei numeri»** chiede l'analisi costi-benefici prima delle grandi opere.
- **08-P7 «Appalti a vetro»** rende pubblici i dati e gli indicatori di rischio delle gare.

Due regole semplici da aggiungere, da valutare [Valutazione]:
1. **Il primo previsto resta registrato.** Nel monitoraggio delle opere il primo quadro economico e il primo cronoprogramma restano visibili accanto agli aggiornamenti, così gli scostamenti non spariscono.
2. **Le varianti sopra il 5% si spiegano in pubblico.** Ogni modifica che fa salire il costo oltre il 5% dell'aggiudicazione viene pubblicata con la motivazione e con l'indicazione se dipende dal progetto.

## Fonti

- OpenBDAP-RGS, Monitoraggio Opere Pubbliche (MOP): «Progetti Opere Pubbliche MOP» e «Gare Opere Pubbliche MOP» per 21 territori, dati osservati al 30/10/2026, https://bdap-opendata.rgs.mef.gov.it
- ANAC, open data «CIG 2025» (gennaio-giugno), per il valore annuo dei lavori appaltati (`benchmark/appalti_offerta_unica.md`).
