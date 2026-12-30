/* «Scrivi il tuo caso» sopra il calcolatore dei bonus casa.
   L'AI online legge il testo (servizio_ai/), le regole fisse riempiono il modulo (lettura-casa.js), la persona controlla e solo dopo vede il conto.
   Finché l'indirizzo in ai-config.js è vuoto, la casella non compare. */
(function () {
  "use strict";
  const URL_AI = (window.GOVERNAI_AI || {}).url;
  if (!URL_AI || !window.LETTURA_CASA) return;
  const $ = (s, r) => (r || document).querySelector(s), $$ = (s) => [...document.querySelectorAll(s)];
  const esc = (t) => String(t).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const euro = (n) => String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ".");
  const ESEMPI = ["Affitto un appartamento a una famiglia, il condominio rifà il tetto e la mia parte è 5.000 euro", "Vivo in una casa mia, l'anno prossimo rifaccio il bagno e spendo 12 mila euro"];
  let giro = 0;
  const pronto = () => $("input[name=cc-chi]:checked") && $("#cc-spesa").value.trim();
  function vista() {
    const f = $(".cc-form");
    if (!f || $("#ca-box")) return;
    const box = document.createElement("div");
    box.id = "ca-box"; box.className = "card"; box.style.margin = "16px 0";
    box.innerHTML = `<p class="etichetta">Con l'AI · in prova</p>
      <form id="ca-form"><label class="campo">Scrivi il tuo caso con parole tue<textarea id="ca-testo" maxlength="300" rows="3" placeholder="${esc(ESEMPI[0])}"></textarea>
      <small>Di' di chi è la casa, chi ci abita e quanto paghi tu. Non scrivere nomi, indirizzi o notizie sulla salute.</small></label>
      <p class="nota">Quando premi «Leggi il mio caso» o un esempio, il testo va a Cloudflare, una società americana che fa girare l'AI. Cloudflare dichiara di non conservarlo dopo la risposta. Il sito non lo salva. Se preferisci non inviarlo, usa il modulo qui sotto. <a href="#/comunita/regole">Come trattiamo i dati</a></p>
      <div class="azioni" style="margin-top:12px"><button class="btn primario" id="ca-vai">Leggi il mio caso</button></div></form>
      <p class="nota">Oppure prova: ${ESEMPI.map((e, i) => `<button type="button" class="btn s" data-ca-es="${i}" style="height:auto;white-space:normal;text-align:left;margin:4px 0">${esc(e)}</button>`).join(" ")}</p>
      <div id="ca-letto" aria-live="polite"></div>`;
    f.before(box);
    box.querySelectorAll("[data-ca-es]").forEach((b) => b.addEventListener("click", () => { $("#ca-testo").value = ESEMPI[+b.dataset.caEs]; leggi(); }));
    $("#ca-form").addEventListener("submit", (e) => { e.preventDefault(); leggi(); });
    // finché manca il caso, il conto non parte
    f.addEventListener("input", (e) => { if (!$("input[name=cc-chi]:checked")) e.stopImmediatePropagation(); setTimeout(bottone); }, true);
  }
  function bottone() {
    const b = $("#ca-ok");
    if (b) { b.disabled = !pronto(); b.textContent = pronto() ? "È giusto: mostra il conto" : "Completa il modulo qui sotto"; }
  }
  async function leggi() {
    const testo = $("#ca-testo").value.trim(), L = $("#ca-letto"), io = ++giro;
    if (!testo) { L.innerHTML = "<p>Scrivi prima il tuo caso.</p>"; return; }
    $("#cc-esito").hidden = true; $("#ca-vai").disabled = true;
    L.innerHTML = "<p>L'AI sta leggendo. Bastano pochi secondi.</p>";
    let r;
    try {
      const stop = new AbortController(), t = setTimeout(() => stop.abort(), 30000);
      const x = await fetch(URL_AI, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ testo }), signal: stop.signal, credentials: "omit", referrerPolicy: "no-referrer" });
      r = await x.json(); clearTimeout(t);
      if (r.stato === "letto") r = LETTURA_CASA.capisci(testo, r.campi);
    } catch (e) { r = { stato: "guasto" }; }
    if (io !== giro || !$("#ca-letto")) return;
    $("#ca-vai").disabled = false;
    if (r.stato !== "ok") {
      const perche = { fuori: "Qui posso leggere solo casi di lavori in casa o nel condominio. Per altre domande usa «Chiedi».", finito: "Per oggi le letture gratuite dell'AI sono finite. Tornano domani. Intanto puoi compilare il modulo qui sotto.", piano: "Hai fatto molte richieste in poco tempo. Aspetta un minuto e riprova.", vuoto: "Scrivi qualche parola in più sul tuo caso.", spento: "La lettura con l'AI è spenta in questo momento. Puoi compilare il modulo qui sotto." };
      $("#cc-esito").hidden = !$("input[name=cc-chi]:checked");
      L.innerHTML = `<div class="avviso"><p>${perche[r.stato] || "L'AI non è riuscita a leggere il testo. Riprova, oppure puoi compilare il modulo qui sotto."}</p></div>`;
      return;
    }
    $$("input[name=cc-chi]").forEach((x) => { x.checked = x.value === r.chi; });
    const anni = [...$("#cc-anno").options].map((o) => +o.value), anno = anni.includes(r.anno) ? r.anno : 2027;
    $("#cc-spesa").value = r.spesa ? euro(r.spesa) : "";
    $("#cc-irpef").value = r.irpef == null ? "" : euro(r.irpef);
    $("#cc-anno").value = anno; $("#cc-reddito").value = r.reddito || "fino75"; $("#cc-figli").value = r.figli || 0;
    const alto = r.reddito && r.reddito !== "fino75";
    $("#cc-figli-box").hidden = !alto;
    const scelta = (s) => $(s).selectedOptions[0].textContent, det = $("input[name=cc-chi]:checked");
    const detta = (t, v) => `<li><strong>${t}:</strong> ${esc(v)}</li>`, manca = (t, v) => `<li><strong>${t}: da completare.</strong> ${esc(v)}</li>`, messa = (t, v, p) => `<li><strong>${t}:</strong> ${esc(v)}. <em>${esc(p)}</em></li>`;
    const tAnno = r.dove === "condominio" ? "Anno in cui paga l'amministratore" : "Anno in cui paghi";
    L.innerHTML = `<h3 style="margin-top:16px">Ho capito così. È giusto?</h3><ul class="elenco-punti">
      ${det ? detta("Il tuo caso", det.closest("label").innerText.trim()) : manca("Il tuo caso", r.manca_chi)}
      ${r.spesa ? detta("Quanto paghi tu", euro(r.spesa) + " euro") : manca("Quanto paghi tu", r.manca_spesa)}
      ${anni.includes(r.anno) ? detta(tAnno, anno) : messa(tAnno, anno, "Non l'ho trovato nel testo: ho messo il 2027.")}
      ${r.reddito ? detta("Reddito", scelta("#cc-reddito")) : messa("Reddito", scelta("#cc-reddito"), "Non ho trovato un reddito annuo lordo: ho messo la fascia più bassa.")}
      ${!alto ? "" : r.figli != null ? detta("Figli a carico", scelta("#cc-figli")) : messa("Figli a carico", scelta("#cc-figli"), "Non l'ho trovato nel testo.")}
      ${r.irpef == null ? "" : detta("IRPEF che paghi in un anno", euro(r.irpef) + " euro")}</ul>
      ${r.avvisi.length ? `<div class="avviso attenzione"><ul class="elenco">${r.avvisi.map((x) => `<li>${esc(x)}</li>`).join("")}</ul></div>` : ""}
      <p class="nota">L'AI può sbagliare a leggere. Se qualcosa non va, cambialo nel modulo qui sotto.</p>
      <div class="azioni"><button type="button" class="btn primario" id="ca-ok"></button></div>`;
    $("#ca-ok").addEventListener("click", () => {
      if (!pronto()) return;
      $("#cc-esito").hidden = false;
      $("#cc-spesa").dispatchEvent(new Event("input", { bubbles: true }));
      $("#cc-esito").style.scrollMarginTop = "90px"; requestAnimationFrame(() => $("#cc-esito").scrollIntoView({ block: "start" }));
    });
    bottone();
  }
  new MutationObserver(vista).observe(document.body, { childList: true, subtree: true });
  vista();
})();
