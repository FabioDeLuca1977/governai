# Promesse e voti: la regola di scelta

*Prima versione: 12 dicembre 2026, ore 18:42. Versione attuale: 12 dicembre 2026, ore 19:30.*

**Che cosa è cambiato.** La prima versione prevedeva cinque temi sorteggiati con il Lotto. Ora si usano tutti e dieci i temi: il confronto
è più completo e non serve nessun sorteggio. La modifica è stata fatta prima dell'estrazione e prima di scegliere qualunque promessa.
Il resto della regola non è cambiato. La prima versione resta visibile nella cronologia del file.

**Aggiunta delle 19:30.** Leggendo i programmi sono emersi quattro casi che la regola non diceva come trattare. I criteri usati sono ora
scritti nella sezione 3. Sono stati aggiunti **dopo** aver visto le promesse, ma prima di cercare le leggi e i voti su cui confrontarle.

**Trasparenza.** Chi ha scritto la regola aveva già costruito la pagina «Voti alla Camera» e ha quindi visto alcuni voti.
Per questo si usano tutti i temi e le promesse si prendono nell'ordine del testo: nessuno le sceglie.

## 1. Quali programmi
- Solo i programmi depositati al Ministero dell'Interno per le elezioni del 25 settembre 2022.
  Non valgono comizi, interviste, versioni più lunghe uscite sui siti dei partiti.
- Per ogni programma si registrano l'indirizzo, la data dello scarico e l'impronta del file.
- Nove gruppi: Fratelli d'Italia, Partito Democratico, Lega, Movimento 5 Stelle, Forza Italia, Alleanza Verdi e Sinistra,
  Azione, Italia Viva, Noi Moderati. Il Misto è escluso, perché riunisce forze diverse.
- Se due gruppi hanno depositato lo stesso programma, hanno le stesse promesse. I loro voti si guardano separatamente.

## 2. Quali temi
Dieci temi, uguali per tutti:

1. Lavoro e salari
2. Tasse
3. Sanità
4. Scuola e università
5. Giustizia e sicurezza
6. Energia e ambiente
7. Famiglia e natalità
8. Casa, trasporti e grandi opere
9. Immigrazione e cittadinanza
10. Istituzioni e riforme della Costituzione

Si usano tutti e dieci: nessuno può essere escluso perché scomodo per qualcuno.

## 3. Quale promessa per ogni tema
Si legge il programma dall'inizio e si prende la **prima** promessa sul tema che supera tutte e tre le prove:

1. **È concreta:** dice che cosa si farà («introdurre», «abolire», «portare a»), non solo un obiettivo («sostenere», «valorizzare»).
2. **Si può controllare:** leggendo una legge si può rispondere sì o no alla domanda «lo fa?».
3. **Serve una legge dello Stato:** non dipende solo da Regioni, Unione europea o ministeri.

- La promessa si riporta con le parole del programma e il numero di pagina.
- Se nessuna promessa supera le prove, la casella resta vuota: «nessuna promessa chiara su questo tema».
- Dopo la scelta le promesse non si cambiano più, nemmeno se non trovano nessun voto.

**Criteri aggiunti dopo la lettura dei programmi**
- Conta tutto il programma, anche la premessa e i capitoli con un altro titolo. Il tema è quello della cosa che la legge creerebbe
  o cambierebbe; se resta il dubbio, decide il titolo del capitolo.
- Ogni promessa vale per un solo tema.
- Fine vita e norme contro l'omofobia non rientrano in nessuno dei dieci temi. Matrimonio, adozioni e affido vanno in «Famiglia».
- Le promesse sono state scelte da due assistenti AI separati, con l'istruzione di usare solo la regola e i programmi, senza cercare
  voti, leggi o notizie. Dove non concordano vale la promessa che nel programma viene prima, e l'altra resta indicata.

L'elenco è in `temi/promesse_scelte.yaml`. Le due letture concordano su 47 caselle su 50.
Limiti: la prima promessa concreta non è sempre la più importante del programma; gli assistenti AI possono ricordare fatti
politici imparati durante l'addestramento, anche senza cercarli.

## 4. Quale legge
- Si cercano tutte le votazioni finali della Camera dal 2022 sul tema della promessa.
- Il legame vale solo se un articolo preciso della legge fa la cosa promessa, o fa il contrario. L'articolo si cita.
- Se più leggi valgono, si mostrano tutte.
- I voti di fiducia non contano: riguardano il Governo, non il singolo testo.
- Nelle leggi che parlano di molte cose, come quella di bilancio, il voto riguarda tutto il testo. L'esito è «non si può dire».

## 5. Quale esito

| Esito | Quando |
|---|---|
| Voto coerente | Sì a una legge che fa la cosa promessa, o no a una legge che fa il contrario |
| Voto contrario | No a una legge che fa la cosa promessa, o sì a una legge che fa il contrario |
| Mai votato | Nessun voto finale della Camera su quella promessa |
| Non si può dire | Legame dubbio, promessa realizzata solo in parte, legge che parla di molte cose, gruppo astenuto o diviso, voti che si contraddicono |

- Due letture separate: se non concordano, l'esito è «non si può dire».
- «Voto contrario» non vuol dire promessa tradita: un gruppo può votare no per altre parti della legge. La pagina lo scrive
  accanto all'esito e riporta il motivo, se il gruppo lo ha dichiarato in Aula.

## 6. Che cosa la pagina non fa
- Nessun totale, punteggio o classifica dei partiti.
- **La maggioranza decide quali testi arrivano al voto.** Le promesse di chi è all'opposizione finiscono quindi più spesso in
  «mai votato», e non per colpa sua. La pagina lo dice all'inizio. Per tutti i gruppi indica anche se hanno presentato una
  proposta di legge su quella promessa.
- Dieci promesse non riassumono un programma.
- C'è solo la Camera: manca il Senato.

## 7. Correzioni
Chi trova un errore può segnalarlo. Ogni correzione resta visibile con la data e il motivo.
