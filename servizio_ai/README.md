# Servizio che legge i testi con l'AI

Serve alla casella «Scrivi il tuo caso» nella scheda sui bonus casa.

## Come funziona

1. La persona scrive il suo caso con parole sue.
2. Il sito manda il testo a `worker.js`, un piccolo programma su Cloudflare.
3. Il programma lo fa leggere all'AI e restituisce solo campi fissi: di chi è la casa, chi ci abita, quanto paga.
4. Una cifra che non è scritta nel messaggio viene scartata.
5. Nel sito, regole fisse (`docs/lettura-casa.js`) riempiono il modulo. Quello che manca si chiede.
6. La persona controlla e conferma. Il conto lo fa il calcolatore (`docs/calcolo-casa.js`), non l'AI.

## Dati personali

- Il programma non scrive registri e non conserva i testi.
- Cloudflare dichiara di non conservare i testi letti dall'AI e di non usarli per addestrare modelli: https://developers.cloudflare.com/workers-ai/platform/data-usage/
- L'indirizzo di rete di chi scrive serve solo a contare le richieste, al massimo 5 al minuto.
- La casella avvisa prima dell'invio e chiede di non scrivere nomi, indirizzi o notizie sulla salute.
- La pagina sulla privacy (`comunita/privacy.md`) spiega il passaggio da Cloudflare.

## Costi

Piano gratuito: 10.000 unità al giorno (https://developers.cloudflare.com/workers-ai/platform/pricing/). Finite quelle, l'AI si ferma fino al giorno dopo e non c'è addebito. Il modulo del sito continua a funzionare.

## Accendere

1. Creare un account gratuito su Cloudflare, senza carta. Non attivare «Workers Paid».
2. Da questa cartella: `npx wrangler login`, poi `npx wrangler deploy`. Il secondo comando mostra l'indirizzo del servizio.
3. Fare l'esame dei casi sul modello online, prima di mostrarlo.
4. Scrivere l'indirizzo in `docs/ai-config.js` e pubblicare.

## Spegnere

Svuotare l'indirizzo in `docs/ai-config.js`: la casella sparisce. Oppure mettere `SPENTO` a `si` in `wrangler.jsonc` e rifare il deploy.

## Prove

- `node servizio_ai/prova.mjs controlli`: siti estranei respinti, troppe richieste, quota finita, cifre inventate.
- `node servizio_ai/prova.mjs esame casi.json`: i casi, con Ollama su questo computer al posto dell'AI online.
- `node servizio_ai/prova.mjs pagina`: il sito di prova su http://127.0.0.1:8798
- Con `ONLINE=<indirizzo del servizio>` davanti, esame e pagina usano il servizio acceso invece di Ollama. Attenzione al limite di 5 richieste al minuto.
