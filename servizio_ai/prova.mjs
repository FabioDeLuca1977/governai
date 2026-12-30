/* Prova del servizio senza Cloudflare: esegue worker.js in Node e al posto dell'AI online usa Ollama su questo computer.
   Esame:  node servizio_ai/prova.mjs esame casi.json [salva.json]
   Pagina: node servizio_ai/prova.mjs pagina   (servizio su http://127.0.0.1:8799, sito di prova su http://127.0.0.1:8798) */
import { readFileSync, writeFileSync } from "node:fs";
import { createServer } from "node:http";
import { createRequire } from "node:module";
import worker, { pulisci } from "./worker.js";

const { capisci, cifra } = createRequire(import.meta.url)("../docs/lettura-casa.js");
const SITO = "http://127.0.0.1:8798", MODELLO = process.env.MODELLO || "gemma4:26b";
const conta = { in: 0, out: 0, n: 0 };
const AI = { async run(_, x) {
  const r = await fetch("http://127.0.0.1:11434/api/chat", { method: "POST", body: JSON.stringify({ model: MODELLO, stream: false, think: MODELLO.startsWith("gemma4") ? false : undefined, keep_alive: "10m", messages: x.messages, options: { temperature: 0, seed: 1, num_ctx: 6144, num_predict: x.max_completion_tokens } }) });
  if (!r.ok) throw new Error("Ollama " + r.status);
  const j = await r.json(); conta.in += j.prompt_eval_count || 0; conta.out += j.eval_count || 0; conta.n++;
  return { choices: [{ message: { content: j.message.content } }] };
} };
const env = { AI, MODELLO, SITI: SITO };
// Con ONLINE=<indirizzo> l'esame dei casi usa il servizio acceso su Cloudflare (i controlli restano locali)
const ONLINE = process.env.ONLINE, tempi = [];
const online = async (testo) => { const t = Date.now(), r = await fetch(ONLINE, { method: "POST", headers: { Origin: "https://fabiodeluca1977.github.io", "Content-Type": "application/json" }, body: JSON.stringify({ testo }) }); tempi.push(Date.now() - t); return r; };
const chiedi = (testo, origine = SITO, e = env) => worker.fetch(new Request("http://servizio/", { method: "POST", headers: { Origin: origine, "Content-Type": "application/json" }, body: JSON.stringify({ testo }) }), e);

const [, , che, file, salva] = process.argv;
if (che === "pagina") {
  createServer(async (q, s) => {
    let corpo = ""; for await (const p of q) corpo += p;
    const r = ONLINE && q.method === "POST" ? new Response(await (await online(JSON.parse(corpo).testo)).text(), { headers: { "Content-Type": "application/json", "Access-Control-Allow-Origin": SITO } })
      : await worker.fetch(new Request("http://servizio/", { method: q.method, headers: q.headers, body: q.method === "POST" ? corpo : undefined }), env);
    s.writeHead(r.status, Object.fromEntries(r.headers)); s.end(await r.text());
  }).listen(8799, "127.0.0.1", () => console.log("servizio di prova acceso"));
  const docs = new URL("../docs/", import.meta.url), tipi = { html: "text/html", js: "text/javascript", css: "text/css", json: "application/json", svg: "image/svg+xml", png: "image/png", woff2: "font/woff2" };
  createServer((q, s) => {
    const nome = decodeURIComponent(q.url.split("?")[0]).slice(1) || "index.html", u = new URL(nome, docs);
    if (nome === "ai-config.js") { s.writeHead(200, { "Content-Type": "text/javascript" }); return s.end('window.GOVERNAI_AI = { url: "http://127.0.0.1:8799/" };'); }
    try { if (!u.href.startsWith(docs.href)) throw 0; const b = readFileSync(u); s.writeHead(200, { "Content-Type": (tipi[nome.split(".").pop()] || "application/octet-stream") + "; charset=utf-8" }); s.end(b); } catch (e) { s.writeHead(404); s.end(); }
  }).listen(8798, "127.0.0.1", () => console.log("sito di prova acceso"));
} else {
  let ko = 0; const ok = (nome, v) => { if (!v) { ko++; console.log("NO", nome); } };
  for (const [t, v] of [["40.000", 4e4], ["40 mila", 4e4], ["40mila euro", 4e4], ["40 k", 4e4], ["12.500,00 euro", 12500], ["quarantamila", 4e4], ["ventottomila euro", 28000], ["trentacinquemila", 35000], ["€ 5 000", 5000], ["duemilacinquecento", 2500], ["mille euro", 1000], ["centoventimila", 120000], ["7,5 mila", 7500], ["tra 20 e 30 mila", null], ["ciao", null], ["6mila e 400", 6400], ["trentottomila", 38000], ["millecinquecento", 1500]]) ok("cifra " + t, cifra(t) === v);
  ok("altro sito respinto", (await chiedi("ciao come va", "https://esempio.it")).status === 403);
  ok("testo vuoto respinto", (await chiedi("")).status === 400);
  ok("troppe domande", (await chiedi("rifaccio il bagno", SITO, { ...env, FRENO: { limit: async () => ({ success: false }) } })).status === 429);
  ok("spento", (await (await chiedi("rifaccio il bagno", SITO, { ...env, SPENTO: "si" })).json()).stato === "spento");
  ok("quota finita", (await (await chiedi("rifaccio il bagno", SITO, { ...env, AI: { run: async () => { throw new Error("3036: You have used up your daily free allocation"); } } })).json()).stato === "finito");
  ok("uscita rotta", pulisci("non so", "x") === null);
  const f = pulisci('{"riguarda":"lavori_in_casa","casa_di":"<b>","spesa_che_pago_io":"99.000 euro","testo":"ciao"}', "spendo 5.000 euro");
  ok("cifra inventata scartata", f.spesa_che_pago_io === "" && f.casa_di === "non_detto" && !("testo" in f));
  console.log(ko ? ko + " controlli non riusciti" : "controlli del servizio: tutti riusciti");
  if (file) {
    const casi = JSON.parse(readFileSync(file, "utf8")), grezzi = []; let giusti = 0, sbagliati = 0, chiede = 0; const t0 = Date.now();
    let risposte = null; const saltati = [];
    if (ONLINE) { risposte = []; for (let i = 0; i < casi.length; i += 4) risposte.push(...await Promise.all(casi.slice(i, i + 4).map(async (x) => (await online(x.testo)).json()))); }
    for (const x of casi) {
      const j = risposte ? await risposte[casi.indexOf(x)] : await (await chiedi(x.testo)).json(); grezzi.push({ id: x.id, testo: x.testo, campi: j.campi });
      const r = j.stato === "letto" ? capisci(x.testo, j.campi, new Date(2026, 11, 29)) : j;
      if (["piano", "finito", "spento"].includes(j.stato)) { saltati.push(x.id); continue; } // non letto: va rifatto, non è né giusto né sbagliato
      let sb, falsi;
      if (x.fuori || r.stato !== "ok") { sb = !!x.fuori === ["fuori", "guasto"].includes(r.stato) ? [] : ["fuori"]; falsi = x.fuori ? sb : []; }
      else { sb = ["chi", "spesa", "anno", "reddito", "figli", "irpef"].filter((k) => r[k] !== x[k]); falsi = sb.filter((k) => r[k] !== null); }
      if (!sb.length) giusti++; else if (falsi.length) sbagliati++; else chiede++;
      if (sb.length) console.log(`\n[${x.id}] ${falsi.length ? "SBAGLIATO" : "chiede in più"} (${r.stato}) | ${x.testo}\n   ` + sb.map((k) => `${k}: letto ${r[k]} atteso ${x[k]}`).join("; ") + `\n   ${JSON.stringify(Object.fromEntries(Object.entries(j.campi || {}).filter(([, v]) => v && !v.startsWith("non_dett"))))}`);
    }
    console.log(`\n${casi.length} casi: ${giusti} giusti, ${chiede} con una domanda in più, ${sbagliati} con una cosa sbagliata. ${Math.round((Date.now() - t0) / 1000)} secondi. ${ONLINE ? `Tempo di risposta: medio ${Math.round(tempi.reduce((x, y) => x + y, 0) / tempi.length)} ms, massimo ${Math.max(...tempi)} ms` : `In media ${Math.round(conta.in / conta.n)} token letti e ${Math.round(conta.out / conta.n)} scritti`}.`);
    if (saltati.length) console.log("NON LETTI, da rifare: " + saltati.join(", "));
    if (salva) writeFileSync(salva, JSON.stringify(grezzi));
  }
  process.exit(ko ? 1 : 0);
}
