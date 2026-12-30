/* «Scrivi il tuo caso»: dai campi letti dall'AI alle voci del calcolatore, con regole fisse.
   Quello che nel messaggio non c'è resta vuoto e si chiede. Usabile anche da Node (servizio_ai/prova.mjs). */
(function (radice) {
  "use strict";
  const UNITA = { un: 1, uno: 1, due: 2, tre: 3, quattro: 4, cinque: 5, sei: 6, sette: 7, otto: 8, nove: 9, dieci: 10, undici: 11, dodici: 12, tredici: 13, quattordici: 14, quindici: 15, sedici: 16, diciassette: 17, diciotto: 18, diciannove: 19 };
  const DECINE = { venti: 20, trenta: 30, quaranta: 40, cinquanta: 50, sessanta: 60, settanta: 70, ottanta: 80, novanta: 90 };
  function piccolo(p) { // numeri in lettere da 1 a 999
    if (!p) return 0;
    const c = p.indexOf("cento");
    if (c >= 0) { const a = p.slice(0, c), x = a ? UNITA[a] : 1, y = piccolo(p.slice(c + 5)); return !x || y === null ? null : x * 100 + y; }
    if (UNITA[p]) return UNITA[p];
    for (const [k, v] of Object.entries(DECINE)) {
      if (p.startsWith(k)) { const r = p.slice(k.length).replace("tré", "tre"); if (!r) return v; if (UNITA[r] < 10) return v + UNITA[r]; }
      const corta = k.slice(0, -1);
      if (p === corta + "uno") return v + 1;
      if (p === corta + "otto") return v + 8;
    }
    return null;
  }
  // «40.000», «40 mila», «40k», «12.500,00 euro», «quarantamila» → numero. Se non è chiaro: null.
  function cifra(testo) {
    const t = String(testo).toLowerCase().replace(/€/g, " ").replace(/’/g, "'").replace(/\s+/g, " ").trim();
    const x = t.match(/^\D*?(\d{1,3}) ?mila (?:e )?(\d{3})(?!\d)\D*$/);
    if (x) return +x[1] * 1000 + +x[2];
    const tr = [...t.matchAll(/(\d{1,3}(?:[. ]\d{3})+(?:,\d{1,2})?|\d+(?:[.,]\d{1,2})?)\s*(mila(?![a-zà-ù])|k(?![a-zà-ù])|milioni(?![a-zà-ù])|milione(?![a-zà-ù]))?/g)];
    if (tr.length === 1) return +tr[0][1].replace(/[. ](?=\d{3}(?!\d))/g, "").replace(",", ".") * ({ mila: 1e3, k: 1e3, milioni: 1e6, milione: 1e6 }[tr[0][2]] || 1);
    if (tr.length) return null;
    const p = t.replace(/\b(euro|circa|di|spesa|spendo|pago|la mia (parte|quota)|e)\b|[^a-zà-ù]/g, "");
    if (p === "mille") return 1000;
    const m = p.indexOf("mila");
    if (m >= 0) { const a = piccolo(p.slice(0, m)), b = piccolo(p.slice(m + 4)); return !a || b === null ? null : a * 1000 + b; }
    if (p.startsWith("mille")) { const b = piccolo(p.slice(5)); return b === null ? null : 1000 + b; }
    return piccolo(p) || null;
  }
  const netto = (t) => String(t).toLowerCase().replace(/[^a-zà-ù0-9]/g, "");
  const presa = (pezzo, testo) => pezzo && netto(pezzo) && netto(testo).includes(netto(pezzo)) ? cifra(pezzo) : null;
  const anniIn = (t) => [...new Set((String(t).match(/\b20[2-3]\d\b/g) || []).map(Number))];

  function quando(pezzo, testo, oggi, condominio) {
    if (condominio && anniIn(testo).length > 1) { // conta l'anno del bonifico dell'amministratore, non quello in cui si versa la quota
      const x = [...new Set([...testo.toLowerCase().matchAll(/(?:amministrat|bonific)[^.;]*?\b(20[2-3]\d)\b/g)].map((m) => +m[1]))];
      return x.length === 1 ? x[0] : null;
    }
    if (!pezzo || !netto(testo).includes(netto(pezzo))) return null;
    const p = pezzo.toLowerCase(), anni = anniIn(pezzo);
    if (anni.length === 1) return anni[0];
    if (/anno (prossimo|nuovo|che viene)|prossimo anno|ann[oi] che entra/.test(p)) return oggi.getFullYear() + 1;
    if (/quest.? ?anno|entro l.anno|entro dicembre/.test(p)) return oggi.getFullYear();
    return null;
  }

  // L'AI a volte dà per scontate cose non scritte: se nel messaggio non ce n'è traccia, valgono come non dette.
  function prudente(letto, testo) {
    const t = testo.toLowerCase(), a = { ...letto };
    if (["si", "ci_andro"].includes(a.ci_abito) && !/abit(?!azion)|\bviv|\bsto\b|\bstiamo\b|\bstar[eòc]|risied|residen|trasfer|prima casa|principale|\bandr|\bandarci/.test(t)) {
      a.ci_abito = "non_detto";
      if (a.chi_ci_sta === "io") a.chi_ci_sta = "non_detto";
    }
    // di chi è la casa: se le parole del messaggio dicono altro, vale il messaggio o si chiede
    if (["familiare_o_convivente", "altri"].includes(a.casa_di)) {
      if (/\bho (il |l'|un )?(diritto di abitazione|usufrutto)|sono (l'|un')?usufruttuari/.test(t)) a.casa_di = "mia";
      else if (/comodat|in prestito/.test(t)) a.casa_di = "prestito";
      else if (/(cas[ae]|appartament[oi]|alloggi[oi]?|bilocale|trilocale|monolocale) (è |sono |sempre )?((mi[aeo]|miei)\b|di (mia )?proprietà)|\b(ho|possiedo) (due|2|tre|3) (cas[ae]|appartament|alloggi)|\bmi[ao] (cas[ae]|appartamento|alloggio|bilocale|trilocale)|sempre mio|intestat[ao] a me/.test(t)) a.casa_di = "non_detto";
    }
    if (/non (ho|abbiamo) (ancora )?deciso|non so (ancora )?se|(sono|siamo) indecis|non so ancora/.test(t) && a.ci_abito === "ci_andro") { a.ci_abito = "non_detto"; a.chi_ci_sta = "non_detto"; }
    if (/(zero|nessun|senza|niente|non ho) figli|figli (a carico )?(zero|nessuno|0\b)|\b0 figli/.test(t)) a.figli_a_carico = "0";
    else if (!t.includes("caric")) a.figli_a_carico = "non_detto";
    if (/(una sola|unica|non ho altr[ae]) cas[ae]|solo (questa|quella) casa|altr[ae] cas[ae] (di proprietà )?non |non (ne ho|ho|possiedo|abbiamo) altr[ae]/.test(t)) a.vivo_in_altra_casa_mia = "no";
    else if (a.vivo_in_altra_casa_mia === "si" && !/(due|2|tre|3|altra|altre|seconda) (cas[ae]|appartament|alloggi|propriet)|cas[ae] (mia|di proprietà|di mia proprietà)|(mia|propria) cas[ae]|appartamento mio|mio appartamento|(tutt.?e due|entramb.) mi/.test(t)) a.vivo_in_altra_casa_mia = "non_detto";
    if (!/disab|104|invalid|handicap/.test(t)) a.figlio_con_disabilita = "non_detto";
    if (!/registr|in nero|a voce|sulla parola|sottobanco|scritto|contratt/.test(t) || (a.contratto_registrato === "si" && !t.includes("registr"))) a.contratto_registrato = "non_detto";
    if (!t.includes("irpef")) a.irpef = "";
    return a;
  }

  // Dalle cose dette alla voce del calcolatore. Se manca qualcosa: [null, che cosa chiedere].
  function caso(a) {
    if (a.casa_di === "mia") {
      if (["si", "ci_andro"].includes(a.ci_abito)) return ["mia", ""];
      if (a.chi_ci_sta === "mio_familiare") return { si: ["altra", ""], no: ["familiare", ""] }[a.vivo_in_altra_casa_mia] || [null, "Dici che ci abita un tuo familiare. Non dici se tu abiti in un'altra casa tua."];
      if (["inquilini", "vuota_o_vacanze"].includes(a.chi_ci_sta)) return ["altra", ""];
      return [null, "La casa è tua, ma non dici chi ci abita."];
    }
    if (["affitto", "prestito"].includes(a.casa_di)) return { si: ["nonmia", ""], no: ["nessuno", ""] }[a.contratto_registrato] || [null, "Non dici se il contratto è registrato. Se non lo è, lo sconto non spetta."];
    if (a.casa_di === "familiare_o_convivente") return { si: ["nonmia", ""], no: ["nessuno", ""] }[a.ci_abito] || [null, "La casa è di un tuo familiare o convivente. Non dici se ci abiti anche tu."];
    if (a.casa_di === "altri") return ["nessuno", ""];
    return [null, "Non dici di chi è la casa."];
  }

  function avvisi(testo, a, anno) {
    const t = testo.toLowerCase(), v = [];
    if (a.dove === "tutti_e_due") v.push("Parli di lavori dentro casa e del condominio: hanno limiti separati. Fai due conti.");
    if (/caldai/.test(t) && !/pomp[ae] di calore|ibrid/.test(t)) v.push("Una caldaia che funziona solo a gas non ha lo sconto. Togli quella spesa dal conto.");
    if (a.dove !== "condominio" && /imbianc|tinteggi|ridipin|pittura|vernici/.test(t)) v.push("Dentro casa, ridipingere da solo non ha lo sconto. Vale se serve a completare un lavoro più grande.");
    for (const [p, n] of [["ecobonus", "ecobonus"], ["sismabonus", "sismabonus"], ["bonus mobil", "bonus mobili"], ["superbonus", "Superbonus"]]) if (t.includes(p)) v.push(`Nomini il bonus «${n}»: questo conto vale solo per il bonus ristrutturazioni.`);
    if (anno && anno < 2026) v.push(`Il calcolatore parte dal 2026: per il ${anno} valgono altre regole.`);
    return v;
  }

  function capisci(testo, letto, oggi) {
    testo = String(testo).replace(/\s+/g, " ").trim().slice(0, 300); oggi = oggi || new Date();
    const a = prudente(letto, testo), t = testo.toLowerCase();
    if (a.riguarda === "altro") return { stato: "fuori" };
    let [chi, manca_chi] = caso(a);
    if (a.casa_di === "affitto" && /\baffitto (un|una|il|la|ai|a)\b|\baffitto l'/.test(t) && !/(in|d'|pago l'|di) ?affitto/.test(t)) [chi, manca_chi] = [null, "Non è chiaro se affitti la casa ad altri o se sei tu l'inquilino."];
    const spesa = a.spesa_chiara === "si" && (a.dove === "dentro_casa" || netto(a.spesa_che_pago_io) !== netto(a.spesa_di_tutto_il_palazzo)) ? presa(a.spesa_che_pago_io, testo) : null;
    const manca_spesa = spesa ? "" : a.spesa_di_tutto_il_palazzo && a.spesa_chiara !== "forbice" ? "Hai scritto la spesa di tutto il palazzo. Mi serve la tua quota."
      : { forbice: "Hai scritto due cifre. Me ne serve una sola: puoi provarle tutte e due.", piu_cifre: "Hai scritto più spese. Mi serve il totale che paghi tu." }[a.spesa_chiara] || "Non ho capito quanto paghi tu.";
    const anno = quando(a.anno, testo, oggi, a.dove === "condominio"), r = a.reddito_e === "annuo" ? presa(a.reddito, testo) : null;
    const f = a.figlio_con_disabilita === "si" ? 3 : { 0: 0, 1: 1, 2: 2, "3_o_piu": 3 }[a.figli_a_carico];
    return { stato: "ok", chi, manca_chi, spesa, manca_spesa, anno, reddito: !r || r < 1000 ? null : r <= 75000 ? "fino75" : r <= 100000 ? "fino100" : "oltre100", figli: f === undefined ? null : f, irpef: presa(a.irpef, testo), dove: a.dove, avvisi: avvisi(testo, a, anno) };
  }
  const API = { capisci, cifra };
  if (typeof module !== "undefined" && module.exports) module.exports = API; else radice.LETTURA_CASA = API;
})(typeof window !== "undefined" ? window : globalThis);
