/* Programma in mezzo tra il sito e l'AI, da mettere su Cloudflare Workers (passi in README.md).
   Riceve il testo di «Scrivi il tuo caso», lo fa leggere all'AI e restituisce solo i campi previsti: mai testo libero dell'AI.
   Non scrive registri e non conserva niente. Le regole sul bonus e i conti stanno nel sito, non qui. */
import { ISTRUZIONI, ESEMPI, CAMPI } from "./istruzioni.js";

const LUNGO = 300;
const netto = (t) => String(t).toLowerCase().replace(/[^a-zà-ù0-9]/g, "");

export function messaggi(testo) {
  const m = [{ role: "system", content: ISTRUZIONI }];
  for (const [q, a] of ESEMPI) m.push({ role: "user", content: q }, { role: "assistant", content: JSON.stringify(a) });
  m.push({ role: "user", content: testo });
  return m;
}

// Dalla risposta dell'AI ai soli campi previsti. Un valore fuori elenco, o una cifra che non è nel messaggio, vale come «non detto».
export function pulisci(uscita, testo) {
  const s = String(uscita || ""), i = s.indexOf("{"), j = s.lastIndexOf("}");
  let a;
  try { a = typeof uscita === "object" && uscita ? uscita : JSON.parse(s.slice(i, j + 1)); } catch (e) { return null; }
  if (!a || typeof a !== "object" || !CAMPI.riguarda.includes(a.riguarda)) return null;
  const r = {};
  for (const [k, valori] of Object.entries(CAMPI)) {
    if (valori) r[k] = valori.includes(String(a[k])) ? String(a[k]) : valori[valori.length - 1];
    else { const v = typeof a[k] === "string" || typeof a[k] === "number" ? String(a[k]).slice(0, 60) : ""; r[k] = v && netto(v) && netto(testo).includes(netto(v)) ? v : ""; }
  }
  return r;
}

export default {
  async fetch(richiesta, env) {
    const permessi = (env.SITI || "").split(",").map((x) => x.trim()).filter(Boolean), origine = richiesta.headers.get("Origin") || "";
    const intestazioni = { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store", Vary: "Origin", "X-Content-Type-Options": "nosniff" };
    const rispondi = (stato, dati) => new Response(dati ? JSON.stringify(dati) : null, { status: stato, headers: intestazioni });
    if (!permessi.includes(origine)) return rispondi(403, { stato: "vietato" }); // solo il nostro sito
    intestazioni["Access-Control-Allow-Origin"] = origine;
    if (richiesta.method === "OPTIONS") {
      Object.assign(intestazioni, { "Access-Control-Allow-Methods": "POST", "Access-Control-Allow-Headers": "Content-Type", "Access-Control-Max-Age": "86400" });
      return rispondi(204);
    }
    if (richiesta.method !== "POST" || +(richiesta.headers.get("Content-Length") || 0) > 4000) return rispondi(405, { stato: "vietato" });
    if (env.SPENTO === "si") return rispondi(200, { stato: "spento" });
    if (env.FRENO) { // poche domande al minuto da ogni collegamento
      const { success } = await env.FRENO.limit({ key: richiesta.headers.get("CF-Connecting-IP") || "ignoto" });
      if (!success) return rispondi(429, { stato: "piano" });
    }
    let testo;
    try { testo = String((JSON.parse((await richiesta.text()).slice(0, 4000))).testo || "").replace(/\s+/g, " ").trim().slice(0, LUNGO); } catch (e) { return rispondi(400, { stato: "vuoto" }); }
    if (testo.length < 5) return rispondi(400, { stato: "vuoto" });
    try {
      const x = await env.AI.run(env.MODELLO, { messages: messaggi(testo), temperature: 0, max_completion_tokens: 500, chat_template_kwargs: { enable_thinking: false } });
      const campi = pulisci(x && (x.response || (x.choices && x.choices[0] && x.choices[0].message && x.choices[0].message.content)), testo);
      return campi ? rispondi(200, { stato: "letto", campi }) : rispondi(200, { stato: "guasto" });
    } catch (e) {
      const m = String((e && e.message) || e);
      return rispondi(200, { stato: /3036|daily free allocation/i.test(m) ? "finito" : "guasto" });
    }
  },
};
