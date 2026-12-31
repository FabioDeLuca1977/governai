/* GovernAI · interfaccia web. Legge window.GOVERNAI (data.js, generato da sistema/esporta_web.py).
   Design: design/04_design_system.md; template scelto con il confronto in design/confronto/. */
(function () {
  "use strict";
  const D = window.GOVERNAI;
  const main = document.getElementById("contenuto");
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  // Costo annuo arrotondato: sotto il miliardo in milioni (multipli di 5), sopra con un decimale
  const euro = (x) => x == null ? "—" : !+x ? "costo zero" : x < 0.0475 ? `${Math.max(1, Math.round(x * 1000))} mln` : x < 0.9975 ? `${Math.round(x * 200) * 5} mln` : `${(+x).toLocaleString("it-IT", { minimumFractionDigits: 1, maximumFractionDigits: 1 })} mld`;
  const nf = (n, d = 2) => n == null || n === "" || Number.isNaN(+n) ? "—" : Number(n).toLocaleString("it-IT", { minimumFractionDigits: d, maximumFractionDigits: d });
  const MESI = ["gen", "feb", "mar", "apr", "mag", "giu", "lug", "ago", "set", "ott", "nov", "dic"];
  const MESI_LUNGHI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"];
  const dataBreve = (iso) => { const [a, m, g] = String(iso).slice(0, 10).split("-"); return g ? `${+g} ${MESI[+m - 1]} ${a}` : String(iso); };
  const dataLunga = (iso) => new Date(String(iso).slice(0, 10) + "T12:00").toLocaleDateString("it-IT", { day: "numeric", month: "long", year: "numeric" });
  const piano = (s) => String(s || "").replace(/\*\*|`/g, "").replace(/\[([^\]]+)\]\([^)]+\)/g, "$1").trim();
  const valoreBreve = (v) => { const m = String(v).match(/^(-?[\d.]+,\d+)\s*(.*)$/); if (!m) return v; const n = parseFloat(m[1].replace(/\./g, "").replace(",", ".")); return nf(n, 1) + (m[2] === "%" ? "%" : " " + m[2]); };
  const periodoBreve = (p) => { const m = String(p).match(/^(\d{4})-(\d{2})$/); if (m) return MESI[+m[2] - 1] + " " + m[1]; const q = String(p).match(/^(\d{4})-Q(\d)$/); return q ? ["I", "II", "III", "IV"][+q[2] - 1] + " trim " + q[1] : p; };
  const del_ = (iso) => (/^(8|11) /.test(dataBreve(iso)) ? "dell'" : "del ") + dataBreve(iso);
  const ACC = { a: "à", e: "è", i: "ì", o: "ò", u: "ù" };
  const tit = (s) => String(s || "").replace(/"/g, "").replace(/([aeiou])'(?=[\s,.;:)]|$)/g, (m, v) => ACC[v]);
  const breveEResto = (s, max = 200) => { const x = piano(s); if (x.length <= max + 60) return esc(x); const frasi = x.split(/(?<=[.;])\s+/); let b = ""; while (frasi.length && (b + frasi[0]).length <= max) b += (b ? " " : "") + frasi.shift(); if (!b) b = frasi.shift(); return esc(b) + (frasi.length ? ` <details class="leggi"><summary>Leggi tutto</summary>${esc(frasi.join(" "))}</details>` : ""); };
  const icona = (n) => `<i data-lucide="${n}" aria-hidden="true"></i>`;
  const ext = (url, testo) => `<a href="${esc(url)}" target="_blank" rel="noopener">${testo}<span class="vh"> (si apre in una nuova scheda)</span> ${icona("external-link")}</a>`;

  if (!D) {
    main.innerHTML = `<div class="avviso alto" role="alert"><div class="avviso-titolo">${icona("triangle-alert")}Non riusciamo a caricare i dati.</div>
      <p>Il sito legge <code>docs/data.js</code>: genera il file con <code>python sistema/esporta_web.py</code>.</p></div>`;
    return;
  }

  // ---------- vocabolari del design system ----------
  const CLASSE = {
    "robusta": ["favorevole", "shield-check", "Conviene quasi sempre"],
    "dipendente dai valori": ["info", "scale", "Dipende dai valori"],
    "in coda": ["", "clock", "Conviene di rado"],
    "sfavorevole": ["alto", "circle-arrow-down", "Più costi che benefici"],
  };
  const ESITO_GIUR = {
    compatibile: ["favorevole", "circle-check", "In regola"],
    condizionato: ["attenzione", "circle-alert", "In regola, con condizioni"],
    richiede_notifica: ["attenzione", "circle-alert", "Serve un passaggio prima"],
    incompatibile: ["critico", "octagon-x", "Non ammessa"],
  };
  // le stesse classi dette in parole semplici (testata e bilancio delle schede)
  const CLASSE_SEMPLICE = { "robusta": "Conviene quasi sempre, anche cambiando i valori a cui si dà più importanza", "dipendente dai valori": "Conviene o no secondo i valori che contano di più", "in coda": "Conviene di rado: altre proposte rendono di più", "sfavorevole": "Più costi che benefici" };
  const GIUR_SEMPLICE = { compatibile: "In regola con Costituzione e UE", condizionato: "Si può fare, con condizioni giuridiche", richiede_notifica: "Serve un passaggio prima: intesa con le Regioni o notifica alla Commissione UE", incompatibile: "Una versione non è ammessa" };
  const solidita = (r) => r >= 0.995 ? "resta nel programma in tutte le simulazioni" : r >= 0.9 ? "resta nel programma in quasi tutte le simulazioni" : `resta nel programma in ${Math.round(r * 100)} simulazioni su 100`;
  const GRAVITA_GIUR = { compatibile: 0, condizionato: 1, richiede_notifica: 1, incompatibile: 3 };
  const AMBITO = { FIS: "Fiscale", COS: "Costituzionale", UE: "Europeo" };
  const ESITO_DEC = { adottata: ["favorevole", "check", "Accolta"], respinta: ["alto", "x", "Respinta"], rinviata: ["", "calendar-clock", "Rinviata"] };
  // nomi semplici delle versioni di una misura; nei documenti e nei file restano PIENA, ESSENZIALE, PILOTA, ZERO
  const NOME_V = { PIENA: "Completa", ESSENZIALE: "Ridotta", PILOTA: "Di prova", ZERO: "Minima" };
  const versione = (v) => (NOME_V[v] || String(v)).toLowerCase();
  const DOSE = { PIENA: 3, ESSENZIALE: 2, PILOTA: 1, ZERO: 0 };
  const GRAVITA = { critica: ["critico", "octagon-x", "Critica"], alta: ["alto", "triangle-alert", "Alta"], media: ["attenzione", "circle-alert", "Media"], bassa: ["", "circle-dashed", "Bassa"], info: ["info", "info", "Info"] };

  const chip = ([cls, ic, testo], extra = "") => `<span class="chip ${cls} ${extra}">${icona(ic)}${esc(testo)}</span>`;
  const chipClasse = (c) => chip(CLASSE[c] || ["", "circle-dashed", c]);
  const misuratore = (v) => {
    if (!v) return `<span class="chip tratteggio">${icona("circle-dashed")}Non inclusa</span>`;
    const n = DOSE[v] ?? 0, nome = NOME_V[v] || v.charAt(0) + v.slice(1).toLowerCase();
    return `<span class="misuratore" aria-label="Versione ${nome.toLowerCase()}, intensità ${n} su 3"><span aria-hidden="true">${nome}</span><span class="pallini" aria-hidden="true">${[1, 2, 3].map((i) => `<i class="${i <= n ? "pieno" : ""}"></i>`).join("")}</span></span>`;
  };
  // Badge di verifica: solo sulle cifre che vengono da fonti esterne o da stime (design/confronto/valutazione_P3.md)
  const BADGE = { verificato: ["favorevole", "badge-check", "Verificato"], stima: ["info", "calculator", "Stima GovernAI"], verificare: ["attenzione", "circle-help", "Da verificare"], provvisorio: ["neutro", "hourglass", "Provvisorio"], fonte: ["neutro", "file-text", "Fonte"] };
  const badge = (tipo, fonte, url = "") => { const [c, i, t] = BADGE[tipo]; return `<button type="button" class="badge ${c}" data-fonte="${esc(fonte)}" ${url ? `data-url="${esc(url)}"` : ""} aria-haspopup="dialog">${icona(i)}<span>${t}</span></button>`; };
  const STIMA = "Stima GovernAI: calcolata dal modello, non certificata dalla Ragioneria generale dello Stato (RGS). Fonte: registro delle coperture e ottimizzatore del programma.";
  const md = (t) => window.marked && window.DOMPurify ? DOMPurify.sanitize(marked.parse(t || "")) : `<p>${esc(t)}</p>`;
  const proposta = (id) => D.proposte.find((p) => p.id === id);
  // Nomi semplici delle proposte (programma/parole_semplici.yaml). nomeP: HTML con i due nomi, il CSS mostra quello della
  // versione scelta; nomeT: solo testo, per etichette e titoli. «breve» accorcia il titolo ufficiale ai due punti.
  D.proposte.forEach((p) => { p.semplice = (D.parole_semplici || {})[p.id]; });
  // Altri testi semplici (programma/testi_semplici.yaml): governo di oggi, storia, sedute, obiettivi
  const TS = D.testi_semplici || {};
  const due = (semplice, completo) => semplice ? `<span class="t-semplice">${esc(semplice)}</span><span class="t-completa">${esc(completo)}</span>` : esc(completo);
  const sempl = (tipo, id, campo) => (((TS[tipo] || {})[id] || {})[campo]) || "";
  (((D.osservatorio || {}).atti) || []).forEach((a) => { a.s = (TS.atti || {})[a.id] || {}; });
  const sedutaS = (id) => Object.entries(TS.sedute || {}).find(([k]) => String(id || "").endsWith(k));
  const titoloSedutaS = (id) => { const x = sedutaS(id); return x ? (/riesame/.test(id) ? "Nuovo esame. " : "") + x[1].titolo : ""; };
  const domandaSedutaS = (id) => (sedutaS(id) || [0, {}])[1].domanda || "";
  const nomeP = (p, breve) => { const u = esc(breve ? tit(p.titolo).split(":")[0] : tit(p.titolo)); return p.semplice ? `<span class="t-semplice">${esc(p.semplice.nome)}</span><span class="t-completa">${u}</span>` : u; };
  const nomeT = (p) => p.semplice && document.documentElement.dataset.lettura !== "completa" ? p.semplice.nome : tit(p.titolo);
  const scenario = (id) => D.scenari.find((s) => s.id === id) || D.scenari[0];
  const RIF_ID = (D.schema && D.schema.scenario) || "intermedio";
  const rif = scenario(RIF_ID); // versione di riferimento dei documenti: la stessa in ogni pagina
  // Da dove vengono i soldi: coperture nuove + risorse già stanziate nei fondi vincolati + tariffe (calcolato in sistema/esporta_web.py)
  const fontiSoldi = (sc) => [`${nf(sc.gettito, 1)} da coperture nuove`, ...(sc.gia_stanziati || []).map((f) => `${nf(f.mld, 1)} da ${f.nome} già stanziati${/2021-2027/.test(f.nome) ? " (fino al 2029)" : ""}`),
    ...(sc.tariffe ? [`${nf(sc.tariffe, 1)} da tariffe pagate da chi usa il servizio`] : [])].join(" + ") +
    (sc.risorse - sc.spesa > 0.05 ? ` (in tutto ${nf(sc.risorse, 1)} mld di risorse: ${nf(sc.risorse - sc.spesa, 1)} non sono spesi${sc.margine_generali > 0.005 ? `, di cui ${nf(sc.margine_generali, 2)} tenuti da parte` : ""}${sc.vincolati_non_usati > 0.005 ? ` e ${nf(sc.vincolati_non_usati, 2)} di fondi vincolati non spostabili` : ""})` : "");
  // Barre impilate sulla stessa scala: da dove vengono i soldi di ogni versione, con la spesa segnata da una linea
  function barreSoldi(scs, titolo = true) {
    const max = Math.max(...scs.map((x) => Math.max(x.risorse ?? x.gettito, x.spesa)));
    const parti = (x) => [["nuove", x.gettito, "coperture nuove"], ...(x.gia_stanziati || []).map((f) => ["stanziati", f.mld, `${f.nome} già stanziati`]), ...(x.tariffe ? [["tariffe", x.tariffe, "tariffe pagate da chi usa il servizio"]] : [])];
    const riga = (x) => { const tot = x.risorse ?? x.gettito; const desc = parti(x).map(([, v, t]) => `${nf(v, 1)} da ${t}`).join(", ");
      return `<div class="bs-riga"><span class="bs-nome">${esc(x.nome)}${x.id === RIF_ID ? ` <span class="nota">riferimento</span>` : ""}</span>
        <span class="bs-barra" role="img" aria-label="${esc(x.nome)}: ${nf(tot, 1)} mld di risorse (${esc(desc)}); spesa ${nf(x.spesa, 1)} mld">${parti(x).map(([k, v, t]) => `<span class="bs-${k}" style="width:${(v / max * 100).toFixed(2)}%" title="${esc(nf(v, 1) + " mld da " + t)}">${v / max > 0.1 ? nf(v, 1) : ""}</span>`).join("")}<span class="bs-spesa" style="left:${(x.spesa / max * 100).toFixed(2)}%" title="spesa ${nf(x.spesa, 1)} mld"></span></span>
        <span class="bs-tot">${nf(x.spesa, 1)} <span class="nota">spesa</span></span></div>`; };
    return `<div class="barre-soldi">${titolo ? `<p class="etichetta">Da dove vengono i soldi, in miliardi l'anno</p>` : ""}
      <p class="bs-legenda nota" aria-hidden="true"><span><i class="bs-nuove"></i>coperture nuove</span><span><i class="bs-stanziati"></i>fondi europei già stanziati</span><span><i class="bs-tariffe"></i>tariffe</span><span><i class="bs-linea"></i>spesa</span></p>
      ${scs.map(riga).join("")}</div>`;
  }
  const linkP = (id) => `#/programma/${encodeURIComponent(id)}`;
  const linkSeduta = (id) => `#/governo/sedute/${encodeURIComponent(id)}`;
  const codici = (s) => String(s || "").replace(/\b(\d{2}-[PC]\d{1,2})\b/g, (m) => proposta(m) ? `<a href="${linkP(m)}">${m}</a>` : m);
  const OGGI = String(D.generato).slice(0, 10);
  const traGiorni = (iso) => Math.round((new Date(iso + "T12:00") - new Date(OGGI + "T12:00")) / 864e5);
  const bannerSim = (tipo = "") => `<div class="banner-sim ${tipo}" role="note">${icona("flask-conical")}<span><strong>Governo ombra · simulazione:</strong> tutti i ruoli, capo di governo compreso, sono agenti AI. Nessuna decisione è in vigore e nessuna persona l'ha presa.</span></div>`;
  // testata delle sezioni: il titolo è il nome della pagina aperta, la sezione resta sopra come etichetta
  const schede = (voci, attiva, sez, nota = "") => `${sez ? `<p class="etichetta sez-etichetta">${esc(sez)}</p><h1>${esc((voci.find((v) => v[0] === attiva) || [])[1] || sez)}</h1>${nota}` : ""}<nav class="schede" aria-label="Sezioni">${voci.map(([k, t, href, conta]) => `<a href="${href}" ${k === attiva ? 'aria-current="page"' : ""}>${esc(t)}${conta != null ? ` <span class="conta">${conta}</span>` : ""}</a>`).join("")}</nav>`;
  const vuoto = (testo) => `<p class="vuoto">${esc(testo)}</p>`;
  const repo = D.repo || "https://github.com/FabioDeLuca1977/governai";
  const RAW = repo.replace("https://github.com/", "https://raw.githubusercontent.com/") + "/main/";
  const SCENARI_FILE = new Set(["intermedio", "momento", "dividendo", "difesa", "riferimento", "livello1", "livello2", "senza_tasse", "senza_tasse_istruzione"]);
  // «Scarica i dati»: i file del repository da cui viene la pagina, scaricabili così come sono
  const linkFile = (f) => `<a href="${esc(RAW + f)}" download>${esc(f.split("/").pop())}</a>`;
  const scaricaDati = (files) => { const l = [...new Set(files.filter(Boolean))]; return l.length ? `<p class="scarica-dati">${icona("download")}<span><strong>Scarica i dati:</strong> ${l.map(linkFile).join(" · ")}. <a href="${esc(repo)}/tree/main" target="_blank" rel="noopener">Tutto il repository</a>.</span></p>` : ""; };
  function fileDiPagina(a, b, params) {
    if (a === "programma") {
      const p = b && /^\d{2}-[PC]\d+$/.test(b) ? proposta(b) : null;
      if (p) return [p.file_varianti, "motore/proposte.csv", "motore/esito_proposte.csv", "motore/punteggi_A.csv", "motore/punteggi_B.csv", "motore/punteggi_C.csv", "giuridico/conformita.csv"];
      if (b === "coperture") return ["programma/coperture_menu.csv", "giuridico/conformita.csv"];
      if (b === "ai") return ["programma/ai_pagina.yaml", "dati/serie/09_personale_funzioni_centrali.csv"];
      if (b === "scuole") return ["programma/lenti_economiche.yaml"];
      if (b === "risparmi") return ["programma/inefficienze.yaml", ...((D.inefficienze || {}).metodi || []).flatMap((m) => [m.ricerca, ...(m.dati || [])])];
      if (b === "busta-paga") return ["programma/busta_paga.yaml", "analisi/chi_paga/parametri.yaml", "docs/busta.js"];
      const sc = params.get("scenario") || RIF_ID;
      if (b === "una-pagina") return ["programma/schema.yaml", SCENARI_FILE.has(sc) ? `programma/selezione_${sc}.csv` : ""];
      if (!b) return ["motore/proposte.csv", "motore/esito_proposte.csv", SCENARI_FILE.has(sc) ? `programma/selezione_${sc}.csv` : ""];
      return [];
    }
    if (a === "dati") {
      if (!b) return ["sistema/stato/indicatori.json", "sistema/config.yaml"];
      if (b === "allerte") return ["sistema/config.yaml", "sistema/stato/allerte.json"];
      if (b === "obiettivi") return ["apprendimento/obiettivi.yaml", "apprendimento/esiti.csv"];
      if (b === "storia") return ["storia/decisioni_1977_2026.csv", "storia/periodi.yaml"];
      if (b === "governi" || b === "verifica") return ["storia/governi_confronto.csv", "storia/legislature_confronto.csv", "storia/punti_di_vista.csv", "storia/punti_di_vista_ambiti.csv"];
      if (b === "voti") return ["dati/serie/12_voti_camera.csv", "dati/serie/12_voti_camera_gruppi.csv", "dati/serie/12_voti_camera_tipi.csv", "dati/serie/12_voti_camera_buchi.csv"];
      if (b === "comune") return ["temi/comuni_regola.md", "temi/comuni.yaml", "dati/serie/15_comuni.csv"];
      if (b === "scenari") return ["temi/scenari.yaml", "dati/script/04m_scenari_2027.py", "dati/serie/04m_scenari_2027.csv", "dati/serie/04m_scenari_cifre.csv"];
      if (b === "ferrovie") return ["temi/ferrovie.yaml", "dati/script/04l_ferroviario_imprese.py", ...["gare_ferroviarie_aperte", "contratto_rfi_opere", "contratto_rfi_prossime", "opere_gia_assegnate", "pnrr_ferrovie"].map((n) => `dati/serie/04l_${n}.csv`)];
      if (b === "pnrr") return ["temi/pnrr.yaml", "dati/script/04j_pnrr.py", "dati/serie/04j_pnrr_cifre.csv", "dati/serie/04j_crescita_dal_2019.csv", "dati/serie/07_disposition_time_pnrr.csv"];
      if (b === "infrastrutture") return ["temi/infrastrutture.yaml", "dati/script/04i_infrastrutture_settori.py", ...["opere_settori", "opere_avanzamento", "confronto_europeo", "cifre_trascritte"].map((n) => `dati/serie/04i_${n}.csv`), "dati/serie/04h_puntualita_rfi.csv", "dati/serie/04k_corrente_interrotta_2024.csv", "dati/serie/09f_opere_tempi.csv", "dati/serie/09f_opere_costi_varianti.csv"];
      if (b === "mantenute") return ["temi/mantenute_regola.md", "temi/mantenute_esiti.yaml", "temi/mantenute_approfondimenti.yaml", "dati/serie/14_indicatori.csv", "dati/serie/14_gas_concessioni.csv", "dati/serie/14_gas_riepilogo.csv", "temi/mantenute_precedenti_regola.md", "temi/mantenute_precedenti_scelte.yaml", "temi/mantenute_precedenti_esiti.yaml", "temi/mantenute_precedenti_sito.yaml", "dati/script/16_discorsi_fiducia.py"];
      if (b === "promesse") return ["temi/promesse_regola.md", "temi/promesse_scelte.yaml", "temi/promesse_esiti.yaml", "dati/serie/12_voti_camera.csv", "dati/serie/12_voti_camera_gruppi.csv", "dati/serie/13_proposte_camera.csv"];
      if (b === "sicurezza") return ["sicurezza_bes", "reati_denunciati_it", "reati_europa", "omicidi_vittime_it", "omicidi_dal_1993_it", "reati_province", "quota_denunce"].map((n) => `dati/serie/11_${n}.csv`);
      if (b === "fonti") return ["sistema/stato/fonti.json", "sistema/stato/ultima_sentinella.json"];
      if (b === "controllo") return ["sistema/doppio_controllo.yaml", "sistema/stato/doppio_controllo.json"];
      return [];
    }
    if (a === "controlli" && b === "integrita") return ["integrita/catena.jsonl"];
    if (a === "temi") return ["temi/temi.yaml"];
    return [];
  }
  // Comunità su invito (comunita.js): il programma resta pubblico, la discussione è per le persone iscritte
  const C = window.Comunita;
  if (C) C.init({ md, D, icone: () => icone() });

  // ---------- testi generati ----------
  function sezioni(testo) {
    const out = { _testa: "" };
    String(testo || "").split(/\n(?=## )/).forEach((blocco, i) => {
      if (i === 0 && !blocco.startsWith("## ")) { out._testa = blocco; return; }
      const nl = blocco.indexOf("\n");
      out[blocco.slice(3, nl < 0 ? undefined : nl).trim()] = nl < 0 ? "" : blocco.slice(nl + 1).trim();
    });
    return out;
  }
  // «Riesame: Riesame: …» diventa «Terzo esame: …»: il numero di esami si legge dal codice della seduta
  const ORDINE = ["", "", "Secondo", "Terzo", "Quarto", "Quinto", "Sesto"];
  const senzaRiesame = (t) => String(t || "").replace(/^(Riesame:\s*)+/i, "");
  const titoloSeduta = (id, t) => { const n = (String(id).match(/riesame-/g) || []).length + 1; return n < 2 ? t : `${ORDINE[n] ? ORDINE[n] + " esame" : `Esame numero ${n}`}: ${senzaRiesame(t)}`; };
  function verbale(v) {
    const S = sezioni(v.testo);
    const dec = (S["Decisioni"] || "").split("\n").filter((r) => r.startsWith("| ") && !r.startsWith("| Proposta") && !r.startsWith("|---"))
      .map((r) => { const c = r.slice(2, -2).split(" | "); const id = c[0].split(" ")[0]; return { id, titolo: c[0].slice(id.length).trim(), variante: c[1], esito: c[2], regola: c[3], motivo: c.slice(4).join(" | ") }; });
    const deroghe = (S["Deroghe dall'esito del motore"] || "").split("\n").map((r) => r.match(/^- \*\*([^*]+)\*\*: (.*)/)).filter(Boolean).map((m) => ({ id: m[1], testo: m[2] }));
    const obiezioni = [];
    (S["Obiezioni dell'opposizione e risposte"] || "").split("\n").forEach((r) => {
      let m = r.match(/^- \*\*(.+?)\*\* — (.*)/);
      if (m) { obiezioni.push({ titolo: m[1], testo: m[2] }); return; }
      const u = obiezioni[obiezioni.length - 1];
      if (!u) return;
      if ((m = r.match(/^\s+- Prova: (.*)/))) u.prova = m[1];
      if ((m = r.match(/^\s+- Cosa le farebbe cambiare idea: (.*)/))) u.cambia = m[1];
      if ((m = r.match(/^\s+- Risposta del capo: (.*)/))) u.risposta = m[1];
    });
    const sotto = (t) => (t || "").split(/\n(?=### )/).filter((x) => x.startsWith("### ")).map((x) => { const nl = x.indexOf("\n"); return nl < 0 ? { titolo: x.slice(4).trim(), testo: "" } : { titolo: x.slice(4, nl).trim(), testo: x.slice(nl + 1).trim() }; });
    const mandati = (S["Mandati"] || "").split("\n").map((r) => r.match(/^- (M\d+) — (.+?), entro il (\d{4}-\d{2}-\d{2}): (.*)/)).filter(Boolean).map((m) => ({ id: m[1], chi: m[2], scadenza: m[3], compito: m[4] }));
    const prev = (S["Mandati"] || "").match(/\*\*Previsioni registrate:\*\* (\d+)/);
    const dom = (S["Domanda posta al Consiglio"] || "").split("\n").map((r) => r.replace(/^> ?/, "")).join("\n");
    const domTitolo = (dom.match(/^# (.+)/m) || [])[1];
    const domanda = ((dom.match(/\*\*Domanda:\*\*\s*([^\n]+)/) || [])[1] || "").replace(/^(.*?\?).*$/, "$1") || undefined;
    const motivo = (S._testa.match(/\*\*Motivo della convocazione\.\*\* (.*)/) || [])[1] || "";
    const ver = (D.governo.verifiche || []).find((x) => x.seduta === v.seduta);
    return {
      id: v.seduta, data: v.seduta.slice(0, 10), S, dec, deroghe, obiezioni, mandati, previsioni: prev ? +prev[1] : null,
      pareri: sotto(S["Pareri degli esperti"]), ministri: sotto(S["Posizioni dei ministri"]),
      tipo: motivo.startsWith("Richiesta") ? "Seduta a richiesta" : "Seduta ordinaria",
      titolo: titoloSeduta(v.seduta, (ver && ver.titolo) || domTitolo || piano(motivo).replace(/\.$/, "")), domanda, dom, motivo, verifica: ver,
      rilievi: (S["Rilievi formali"] || "").split("\n").filter((r) => r.startsWith("- ")).length,
    };
  }
  const VERBALI = ((D.governo && D.governo.verbali) || []).map(verbale).sort((a, b) => b.id.localeCompare(a.id));

  // allerte attive: regole di sistema/config.yaml con il valore dell'indicatore
  const IND = Object.fromEntries((D.indicatori || []).map((i) => [i.id, i]));
  const ALLERTE = (D.regole || []).filter((r) => (D.allerte_attive || []).includes(r.id)).map((r) => ({ ...r, ind: IND[r.indicatore] || {} }));
  const gravAllerta = (r) => (r.sospendi || []).length || /valore/.test(r.condizione || "") ? GRAVITA.alta : GRAVITA.media;

  // scadenze europee da europa/scadenze.csv
  const breveUE = (t) => {
    let b = String(t || "").replace(/\s*\(Testo rilevante ai fini del SEE\)\s*/i, "").replace(/\s*\(rifusione\)/i, "");
    b = b.replace(/^.*?,\s*(?:del|dell[’']|dello)\s*\d{1,2}\s+\S+\s+\d{4},\s*/i, "");
    const pq = b.match(/per quanto (?:riguarda|concerne)\s+(.*)$/i);
    if (pq) b = pq[1];
    b = b.split(/,\s*(?:che (?:abroga|modifica)|e che)\s/)[0].replace(/,\s*$/, "");
    b = b.replace(/^(?:riguardante|relativ[ao]|concernente|recante|in materia di)\s+/i, "").replace(/^che\s+/i, "")
      .replace(/^(?:il|lo|la|i|gli|le|al|allo|alla|ai|agli|alle|sul|sullo|sulla|sui|sugli|sulle|un|una|uno)\s+|^(?:l|all|sull)[’']/i, "");
    b = b.charAt(0).toUpperCase() + b.slice(1);
    return b.length > 110 ? b.slice(0, 108).replace(/\s\S*$/, "") + "…" : b;
  };
  const attoUE = (t) => (String(t).match(/^(Direttiva|Regolamento|Decisione)[^,]*?\d{4}\/\d+/) || [String(t).slice(0, 40)])[0].replace(/ del Parlamento europeo e del Consiglio| del Consiglio/, "");
  const SCADENZE = ((D.europa && D.europa.scadenze) || []).map((x) => ({
    data: x.termine_recepimento, pr: x.priorita, breve: x.nome || breveUE(x.titolo), atto: attoUE(x.titolo), titolo: x.titolo, celex: x.celex,
    stato: x.stato, infrazione: x.infrazione, url: x.url_eurlex || `https://eur-lex.europa.eu/legal-content/IT/TXT/?uri=CELEX:${x.celex}`,
    proposte: String(x.proposte || "").split(",").map((s) => s.trim()).filter(Boolean), aree: String(x.aree || "").split(",").filter(Boolean),
  })).sort((a, b) => a.data.localeCompare(b.data));
  const FUTURE = SCADENZE.filter((s) => s.data >= OGGI);
  // lo stato di ogni direttiva, detto in parole semplici
  const statoUE = (t) => /infrazione/.test(t) ? ["alto", "triangle-alert", "L'Unione europea ha aperto una procedura"]
    : /completezza/.test(t) ? ["", "circle-check", "L'Italia ha comunicato le sue leggi; non sappiamo se bastano"]
    : /scaduto/.test(t) ? ["alto", "triangle-alert", "L'Italia non ha comunicato nessuna legge"]
    : /nessuna/.test(t) ? ["attenzione", "hourglass", "L'Italia non ha ancora comunicato una legge"]
    : ["favorevole", "circle-check", "L'Italia ha già comunicato una legge"];
  const nomeUfficiale = (t) => `<details class="nome-ufficiale"><summary>Nome ufficiale</summary><p>${esc(t)}</p></details>`;

  // ---------- componenti ----------
  function contatore(dec) {
    const n = (e) => dec.filter((d) => d.esito === e).length, a = n("adottata"), r = n("respinta"), v = n("rinviata"), t = dec.length || 1;
    return `<div class="contatore"><div class="barra" aria-hidden="true">
        <span style="width:${a / t * 100}%;background:var(--c-favorevole)"></span><span style="width:${r / t * 100}%;background:var(--c-alto)"></span><span style="width:${v / t * 100}%;background:var(--c-neutro)"></span></div>
      <div class="legenda"><span style="color:var(--c-favorevole)">${icona("circle-check")}<b>${a}</b> accolte</span><span style="color:var(--c-alto)">${icona("circle-x")}<b>${r}</b> respinte</span><span>${icona("clock")}<b>${v}</b> ${v === 1 ? "rinviata" : "rinviate"}</span></div></div>`;
  }
  function cardProposta(p, motivo = "", sc = rif) {
    const m = sc.misure[p.id];
    return `<a class="card card-proposta" href="${linkP(p.id)}">
      <div class="testa-card"><p class="etichetta">${esc(D.aree[p.area])} · ${esc(p.id)}</p></div>
      <h3 class="titolo-card">${nomeP(p)}</h3>
      <div class="chips">${chipClasse(p.classe)}${p.linea_rossa ? chip(["critico", "octagon-x", "Linea rossa in alcune versioni"]) : ""}</div>
      <div class="riga-dati">${misuratore(m && m.variante)}${m ? `<span>${euro(m.costo)} l'anno</span>` : ""}${motivo ? `<span>${esc(motivo)}</span>` : ""}</div>
    </a>`;
  }
  const voceIndice = (voci) => voci.map(([id, t]) => `<li><a href="#${id}" data-ancora>${esc(t)}</a></li>`).join("");
  const indiceMobile = (voci) => `<details class="indice-mobile"><summary>${icona("list")}In questa pagina</summary><ol>${voceIndice(voci)}</ol></details>`;
  const indiceLaterale = (voci, azioni) => `<aside class="indice" aria-label="In questa pagina"><p class="etichetta">In questa pagina</p><ol>${voceIndice(voci)}</ol><div class="azioni">${azioni}</div></aside>`;
  const linkErrore = () => `${repo}/issues/new?title=${encodeURIComponent("[Errore] " + document.title)}&body=${encodeURIComponent("Pagina: " + location.href + "\n\nChe cosa non torna:\n")}`;
  const azioniCondividi = () => `<button class="btn s" type="button" data-azione="copia">${icona("link-2")}<span>Copia link permanente</span></button>
    <a class="btn terziario s" href="${esc(linkErrore())}" target="_blank" rel="noopener">${icona("flag")}Segnala un errore<span class="vh"> (si apre in una nuova scheda)</span></a>`;

  function trend(i, campo = "delta") {
    const d = i[campo];
    if (d == null) return "";
    const buona = i.meglio === "su" ? d > 0 : i.meglio === "giu" ? d < 0 : null;
    const parola = d === 0 ? "stabile" : buona == null ? "" : buona ? "favorevole" : "sfavorevole";
    const cifre = Math.abs(d) < 0.1 && d !== 0 ? 2 : 1;
    return `<span class="trend ${d === 0 || buona == null ? "" : buona ? "buona" : "cattiva"}">${icona(d > 0 ? "arrow-up-right" : d < 0 ? "arrow-down-right" : "minus")}${d > 0 ? "+" : d < 0 ? "−" : ""}${nf(Math.abs(d), cifre)} ${parola}</span>`;
  }
  const valoreInd = (i) => nf(i.valore, i.id === "fecondita" ? 2 : 1);
  const unitaInd = (i) => ({ "%": "%", "% PIL": "% del PIL", pb: "punti base", indice: "2021 = 100", saldo: "saldo", "": "figli per donna" }[i.unita] ?? i.unita);
  // avvertenze delle trappole dei numeri (sistema/trappole.py): [[trappola, testo], ...]
  const TRAPPOLE = D.trappole || [];
  const trappoleDi = (i) => ((i && i.trappole) || {}).avvertenze || [];
  const nomeInd = (i) => String(i.nome).replace(/\s*\((?:%|% annua|punti base|% PIL[^)]*|2021=100|saldo|figli per donna|% sul trimestre prec\.)\)/, "").replace(/\s*\(HICP, % annua\)/, "");
  function badgeInd(i) {
    const f = i.fonte || {};
    const testo = `${f.fonte || "Fonte ufficiale"} · dato ${periodoBreve(i.periodo)}${i.provvisorio ? ", provvisorio: può essere rivisto" : ""}. Scaricato ogni giorno dalla sentinella dei dati.`;
    return badge(i.provvisorio ? "provvisorio" : "verificato", testo, f.url || "");
  }
  function sparkline(i) {
    const s = i.serie;
    if (!s || !s.v || s.v.filter((x) => x != null).length < 2) return "";
    const v = s.v.filter((x) => x != null), min = Math.min(...v), max = Math.max(...v), span = max - min || 1, n = s.v.length;
    const pts = s.v.map((y, k) => y == null ? null : [k / (n - 1) * 200, 40 - ((y - min) / span) * 34]).filter(Boolean);
    const dd = pts.map((p, k) => (k ? "L" : "M") + p[0].toFixed(1) + " " + p[1].toFixed(1)).join(" ");
    const u = pts[pts.length - 1];
    return `<svg class="sparkline" viewBox="0 0 200 44" preserveAspectRatio="none" role="img" aria-label="Andamento da ${esc(periodoBreve(s.t[0]))} a ${esc(periodoBreve(s.t[n - 1]))}: minimo ${nf(min, 1)}, massimo ${nf(max, 1)}"><path d="${dd}" vector-effect="non-scaling-stroke"/><circle cx="${u[0]}" cy="${u[1]}" r="2.5"/></svg>`;
  }
  // date accanto alla fonte: quando la fonte ha pubblicato il dato e quando lo abbiamo scaricato
  const datiFonte = (f) => !f ? "" : [f.aggiornato ? `aggiornata il ${dataBreve(f.aggiornato)}` : "", f.scaricato ? `scaricata il ${dataBreve(f.scaricato)}` : ""].filter(Boolean).map((x) => " · " + x).join("");
  function cardIndicatore(i) {
    return `<article class="card indicatore">
      <div class="sinistra"><h3>${esc(nomeInd(i))}</h3><p class="nota" style="margin:0">${esc(periodoBreve(i.periodo))} · ${esc(unitaInd(i))}</p></div>
      <div class="destra"><div class="riga"><span class="numero">${valoreInd(i)}${i.unita.startsWith("%") ? "%" : ""}</span>${badgeInd(i)}</div>${trend(i)}</div>
      ${sparkline(i)}
      ${rigaControllo(i)}
      <p class="fonte">Fonte: ${i.fonte && i.fonte.url ? ext(i.fonte.url, esc(i.fonte.fonte)) : esc((i.fonte || {}).fonte || "—")}${datiFonte(i.fonte)}${i.fonte && i.fonte.file ? ` · <a href="${esc(RAW + i.fonte.file)}" download>Scarica i dati</a>` : ""}</p>
    </article>`;
  }
  function avvisoAllerta(r, conAzione = false) {
    const g = gravAllerta(r), i = r.ind;
    const [titolo, ...resto] = String(r.messaggio).split(": ");
    return `<div class="avviso ${g[0]}"><div class="avviso-titolo">${chip(g)}<span>${esc(titolo.replace(/\.$/, ""))}</span></div>
      ${i.valore != null ? `<p><strong>${esc(nomeInd(i))}: ${valoreInd(i)}${i.unita.startsWith("%") ? "%" : " " + esc(unitaInd(i))}</strong> · ${esc(periodoBreve(i.periodo))} ${trend(i)}</p>` : ""}
      ${resto.length ? `<p>${esc(resto.join(": ").replace(/^./, (x) => x.toUpperCase()))}</p>` : ""}
      ${conAzione && r.azione ? `<p><strong>Che cosa fa il programma:</strong> ${codici(esc(r.azione))}</p>` : ""}
      ${(r.priorita || []).length ? `<div class="mini-codici">Diventano prioritarie: ${r.priorita.map((c) => `<a href="${linkP(c)}">${c}</a>`).join("")}</div>` : ""}
      ${(r.sospendi || []).length ? `<div class="mini-codici">Sospesa: ${r.sospendi.map((c) => `<a href="${linkP(c)}">${c}</a>`).join("")}</div>` : ""}</div>`;
  }
  // Allerta in parole semplici, per la home: niente codici, solo misure del programma di riferimento
  function allertaHome(r) {
    const i = r.ind, titolo = String(r.messaggio).split(": ")[0].replace(/\.$/, "");
    const pr = (r.priorita || []).filter((c) => rif.misure[c] && proposta(c)).map((c) => `<a href="${linkP(c)}">${nomeP(proposta(c))}</a>`);
    return `<li><p><strong>${esc(titolo)}</strong>${i.valore != null ? ` <span class="nota">(${esc(nomeInd(i))}: ${valoreInd(i)}${i.unita.startsWith("%") ? "%" : " " + esc(unitaInd(i))}, ${esc(periodoBreve(i.periodo))})</span>` : ""}</p>${pr.length ? `<p class="nota">Il programma dà la precedenza a: ${pr.join(" · ")}</p>` : ""}</li>`;
  }
  function rigaScadenza(s) {
    const t = traGiorni(s.data);
    return `<li><span class="data">${dataBreve(s.data)}${t >= 0 ? `<small>tra ${t} ${t === 1 ? "giorno" : "giorni"}</small>` : ""}</span>
      <span class="testo"><strong>${esc(s.breve)}</strong>
        <span class="chips">${chip(statoUE(s.stato))}</span>
        ${s.proposte.length ? `<span class="mini-codici">Le nostre proposte: ${s.proposte.map((c) => proposta(c) ? `<a href="${linkP(c)}">${c}</a>` : esc(c)).join("")}</span>` : ""}
        ${nomeUfficiale(s.titolo).replace("</p>", ` ${ext(s.url, "Leggi il testo")}</p>`)}</span></li>`;
  }

  // ---------- Le aree di governo (home e #/programma/mappa): tre viste sincronizzate, GovernAI 4.0 ----------
  // Solo dati reali di programma/mappa_ministeri.yaml: relazioni (sinergia, tensione, entrambe), temi, proposte.
  // Un solo stato: ministero scelto, vista, filtro e relazione aperta. Cambiare vista non azzera la scelta.
  const TIPO_REL = { sinergia: ["favorevole", "handshake", "Collaborazione"], tensione: ["attenzione", "scale", "Tensione"], entrambe: ["", "arrow-left-right", "Collaborazione e tensione"] };
  const KIND = { sinergia: ["sinergia", "C", "collaborazione"], tensione: ["tensione", "T", "tensione"], entrambe: ["mista", "C/T", "collaborazione e tensione"] };
  const MAPPA = D.mappa || {};
  const relazioniDi = (k) => (MAPPA.relazioni || []).filter((r) => r.aree.includes(k));
  const relCoppia = (a, b) => (MAPPA.relazioni || []).find((r) => r.aree.includes(a) && r.aree.includes(b) && a !== b);
  const chiaveCoppia = (a, b) => [a, b].sort().join("|");
  const REL = { sel: null, vista: "ecosistema", filtro: "tutte", aperta: null };
  const VISTE = [["ecosistema", "orbit", "I legami"], ["architettura", "layout-grid", "I ministeri"], ["atlante", "grid-3x3", "Tabella"], ["flussi", "workflow", "Uno alla volta"]];
  const FILTRI = [["tutte", "Tutte"], ["sinergia", "Collaborazioni"], ["tensione", "Tensioni"]];
  const passaFiltro = (r) => REL.filtro === "tutte" || r.tipo === REL.filtro || r.tipo === "entrambe";
  const nomeBreve = (k) => ((MAPPA.aree || {})[k] || {}).breve || D.aree[k] || k;
  const iconaMin = (k) => icona(((MAPPA.aree || {})[k] || {}).icona || "landmark");
  const nProposte = (k) => D.proposte.filter((p) => p.area === k).length;
  const kindTag = (r) => { const [d, s, t] = KIND[r.tipo] || KIND.entrambe; return `<span class="ga-rel-kind" data-kind="${d}"><span aria-hidden="true">${s}</span><span class="vh">${t}</span></span>`; };
  const ordineRel = (k) => { const altro = (r) => r.aree[0] === k ? r.aree[1] : r.aree[0], o = { tensione: 0, entrambe: 1, sinergia: 2 }; return (x, y) => (o[x.tipo] ?? 3) - (o[y.tipo] ?? 3) || altro(x).localeCompare(altro(y)); };

  function mappaMinisteri(perArea) {
    const aree = MAPPA.aree || {};
    if (!Object.keys(aree).length) return `<section class="sezione" aria-labelledby="t-temi">
        <div class="sezione-testa"><h2 id="t-temi">Le proposte per tema</h2><a href="#/programma">Tutte e ${D.proposte.length}</a></div>
        <div class="temi">${perArea.map(([k, nome, c]) => `<a href="#/programma?tema=${k}">${esc(nome)}<span>${c}</span></a>`).join("")}</div></section>`;
    return `<section class="sezione" aria-labelledby="t-mappa">
        <p class="etichetta sez-etichetta">${icona("landmark")} Le aree di governo</p>
        <div class="sezione-testa"><h2 id="t-mappa">Chi fa che cosa: i nove ministeri</h2><a href="#/programma">Tutte le ${D.proposte.length} proposte</a></div>
        <p class="nota" style="margin-top:-8px">Nove ministeri, i temi di cui si occupano e dove lavorano insieme o si contendono le risorse. Puoi guardarli in quattro modi diversi.</p>
        <div class="ga-rel" id="ga-rel">${relCorpo()}</div>
      </section>`;
  }
  function relCorpo() {
    const keys = Object.keys(MAPPA.aree || {}).sort();
    const tab = ([v, ic, t]) => `<button type="button" role="tab" id="ga-tab-${v}" aria-selected="${REL.vista === v}" aria-controls="ga-vista-${v}" tabindex="${REL.vista === v ? 0 : -1}" data-rel-vista="${v}">${icona(ic)}${t}</button>`;
    const filtro = ([f, t]) => `<button type="button" aria-pressed="${REL.filtro === f}" data-rel-filtro="${f}">${t}</button>`;
    const pannello = (v, html) => `<div role="tabpanel" id="ga-vista-${v}" aria-labelledby="ga-tab-${v}" tabindex="0" class="ga-rel-vista"${REL.vista === v ? "" : " hidden"}>${html}</div>`;
    return `<div class="ga-rel-main">
        <div class="ga-rel-tabs" role="tablist" aria-label="Come vedere i ministeri">${VISTE.map(tab).join("")}</div>
        <div class="ga-rel-filters" role="group" aria-label="Relazioni da mostrare">${FILTRI.map(filtro).join("")}</div>
        ${pannello("ecosistema", REL.vista === "ecosistema" ? relEcosistema(keys) : "")}
        ${pannello("architettura", relArchitettura(keys))}
        ${pannello("atlante", REL.vista === "atlante" ? relAtlante(keys) : "")}
        ${pannello("flussi", REL.vista === "flussi" ? relFlussi(keys) : "")}
      </div>
      <aside class="ga-rel-panel" aria-labelledby="ga-rel-titolo">${relPannello()}</aside>
      <p class="vh" id="ga-rel-annuncio" aria-live="polite"></p>`;
  }
  // Ecosistema: i nove ministeri in cerchio attorno al Consiglio, legami curvi verso il centro
  function relEcosistema(keys) {
    const n = keys.length, pos = {}, R = 38, f = (x) => x.toFixed(2), sel = REL.sel;
    keys.forEach((k, i) => { const a = (-90 + i * 360 / n) * Math.PI / 180; pos[k] = [50 + R * Math.cos(a), 50 + R * Math.sin(a)]; });
    const linee = (MAPPA.relazioni || []).filter((r) => passaFiltro(r) && pos[r.aree[0]] && pos[r.aree[1]]).map((r) => {
      const [a, b] = r.aree, [x1, y1] = pos[a], [x2, y2] = pos[b], mx = (x1 + x2) / 2, my = (y1 + y2) / 2;
      const d = `M${f(x1)} ${f(y1)} Q${f(mx + (50 - mx) * .55)} ${f(my + (50 - my) * .55)} ${f(x2)} ${f(y2)}`;
      const kind = KIND[r.tipo][0], stato = sel ? (r.aree.includes(sel) ? " on" : " off") : "", ap = REL.aperta === chiaveCoppia(a, b) ? " aperta" : "";
      return `<g class="ga-eco-l${stato}${ap}" data-kind="${kind}" data-a="${a}" data-b="${b}" data-rel-coppia="${a}|${b}"><path class="ga-eco-hit" d="${d}"/><path class="ga-eco-tr" d="${d}"/>${kind === "mista" ? `<path class="ga-eco-tr2" d="${d}"/>` : ""}</g>`;
    }).join("");
    const vicini = new Set(sel ? relazioniDi(sel).filter(passaFiltro).flatMap((r) => r.aree) : []);
    const nodi = keys.map((k) => `<button type="button" class="ga-eco-nodo${sel && k !== sel ? (vicini.has(k) ? " vicino" : " lontano") : ""}" data-rel-min="${k}" aria-pressed="${sel === k}" style="left:${f(pos[k][0])}%;top:${f(pos[k][1])}%"><span class="ga-eco-icona">${iconaMin(k)}</span><span class="ga-eco-nome">${esc(nomeBreve(k))}</span><span class="vh">: ${nProposte(k)} proposte, ${relazioniDi(k).length} ministeri collegati</span></button>`).join("");
    const anteprima = keys.map((k) => `.ga-eco:has([data-rel-min="${k}"]:is(:hover,:focus-visible)) .ga-eco-l:is([data-a="${k}"],[data-b="${k}"])`).join(",");
    return `<div class="ga-eco"${sel ? ' data-sel="1"' : ""}><style>${anteprima}{opacity:1}</style>
        <svg viewBox="0 0 100 100" aria-hidden="true" focusable="false"><circle class="ga-eco-anello" cx="50" cy="50" r="${R}"/><circle class="ga-eco-anello ga-eco-anello-2" cx="50" cy="50" r="${R - 9}"/>${linee}<circle class="ga-eco-hub" cx="50" cy="50" r="12"/></svg>
        <a class="ga-eco-centro" href="#/governo">${icona("users-round")}<span>Consiglio dei ministri</span></a>
        ${nodi}
      </div>
      ${relLegenda(true)}
      <p class="nota">Passa sopra un ministero per vedere i suoi legami, sceglilo per leggerli nel pannello; puoi anche toccare una linea. Le linee dicono il tipo di relazione, non la sua forza, che le nostre analisi non misurano.</p>`;
  }
  function relArchitettura(keys) {
    return `<div class="ga-rel-grid">${keys.map((k) => `<button type="button" class="ga-rel-tile" data-rel-min="${k}" aria-pressed="${REL.sel === k}">${iconaMin(k)}<strong>${esc(nomeBreve(k))}</strong><small>${nProposte(k)} proposte · ${relazioniDi(k).length} ministeri collegati</small><span class="vh">: ${esc(D.aree[k])}</span></button>`).join("")}</div>
      <a class="ga-rel-consiglio" href="#/governo">${icona("users-round")}<span><strong>Consiglio dei ministri</strong><small>Il governo ombra che mette alla prova le proposte</small></span>${icona("arrow-right")}</a>`;
  }
  function relLegenda(conLinee) {
    return `<ul class="ga-rel-legend" aria-label="Legenda">${Object.entries(KIND).map(([t, [d, s, testo]]) => `<li>${conLinee ? `<span class="ga-rel-campione" data-kind="${d}" aria-hidden="true"></span>` : `<span class="ga-rel-kind" data-kind="${d}" aria-hidden="true">${s}</span>`}${testo.charAt(0).toUpperCase() + testo.slice(1)}</li>`).join("")}${conLinee ? "" : `<li><span class="ga-rel-kind" aria-hidden="true">—</span>Nessuna relazione nei dossier</li>`}</ul>`;
  }
  function relAtlante(keys) {
    const cella = (a, b) => {
      if (a === b) return `<td class="ga-rel-diag"><span aria-hidden="true">·</span><span class="vh">non applicabile</span></td>`;
      const r = relCoppia(a, b), cur = REL.sel && (a === REL.sel || b === REL.sel) ? " ga-rel-current" : "";
      if (!r) return `<td class="ga-rel-vuota${cur}"><span aria-hidden="true">—</span><span class="vh">${esc(nomeBreve(a))} e ${esc(nomeBreve(b))}: nessuna relazione</span></td>`;
      const off = !passaFiltro(r), aperta = REL.aperta === chiaveCoppia(a, b);
      return `<td class="${cur.trim()}"><button type="button" data-rel-coppia="${a}|${b}"${off ? ' class="ga-rel-off"' : ""}${aperta ? ' aria-current="true"' : ""} aria-label="${esc(nomeBreve(a))} e ${esc(nomeBreve(b))}: ${KIND[r.tipo][2]}. ${esc(r.tema)}${off ? ". Nascosta dal filtro" : ""}">${kindTag(r)}</button></td>`;
    };
    const lista = (MAPPA.relazioni || []).filter(passaFiltro);
    return `<div class="ga-rel-matrix-wrap" tabindex="0" role="region" aria-label="Tabella delle relazioni, scorre in orizzontale">
        <table class="ga-rel-matrix"><caption class="vh">Tabella delle relazioni tra i nove ministeri: C collaborazione, T tensione, C/T entrambe, trattino nessuna relazione</caption>
        <thead><tr><td></td>${keys.map((k) => `<th scope="col" class="${REL.sel === k ? "ga-rel-current" : ""}"><span class="ga-rel-th">${iconaMin(k)}<span>${esc(nomeBreve(k))}</span></span></th>`).join("")}</tr></thead>
        <tbody>${keys.map((a) => `<tr><th scope="row" class="${REL.sel === a ? "ga-rel-current" : ""}"><button type="button" class="ga-rel-riga" data-rel-min="${a}" aria-pressed="${REL.sel === a}">${iconaMin(a)}${esc(nomeBreve(a))}</button></th>${keys.map((b) => cella(a, b)).join("")}</tr>`).join("")}</tbody></table>
      </div>
      ${relLegenda(false)}
      <details class="ga-rel-testo"><summary>Le stesse relazioni in elenco (${lista.length})</summary><ul>${lista.map((r) => `<li><button type="button" class="ga-rel-link" data-rel-coppia="${r.aree[0]}|${r.aree[1]}">${esc(nomeBreve(r.aree[0]))} e ${esc(nomeBreve(r.aree[1]))}</button>: ${KIND[r.tipo][2]}, ${esc(r.tema)}</li>`).join("")}</ul></details>`;
  }
  function relFlussi(keys) {
    if (!REL.sel) return `<p class="ga-rel-vuoto">Scegli il ministero da cui partono i flussi.</p>
      <div class="ga-rel-grid ga-rel-grid-mini">${keys.map((k) => `<button type="button" class="ga-rel-tile" data-rel-min="${k}" aria-pressed="false">${iconaMin(k)}<strong>${esc(nomeBreve(k))}</strong></button>`).join("")}</div>`;
    const k = REL.sel, altro = (r) => r.aree[0] === k ? r.aree[1] : r.aree[0];
    const tutte = relazioniDi(k).sort(ordineRel(k)), rel = tutte.filter(passaFiltro);
    const senza = keys.filter((x) => x !== k && !relCoppia(k, x));
    return `<div class="ga-rel-flow">
        <div class="ga-rel-source">${iconaMin(k)}<span>${esc(nomeBreve(k))}</span><small>${nProposte(k)} proposte</small></div>
        <ul class="ga-rel-branches" aria-label="Ministeri collegati a ${esc(nomeBreve(k))}">${rel.map((r) => { const o = altro(r); return `<li class="ga-rel-branch" data-kind="${KIND[r.tipo][0]}"><button type="button" class="ga-rel-target" data-rel-coppia="${k}|${o}"${REL.aperta === chiaveCoppia(k, o) ? ' aria-current="true"' : ""}><span class="ga-rel-target-testa">${iconaMin(o)}<strong>${esc(nomeBreve(o))}</strong>${kindTag(r)}</span><small>${esc(r.tema)}</small><small>${(r.proposte || []).length} proposte collegate</small></button></li>`; }).join("") || `<li class="nota">Nessuna relazione con questo filtro.</li>`}</ul>
      </div>
      ${relLegenda(true)}
      <p class="nota">Le linee hanno tutte lo stesso spessore: dicono il tipo di relazione, non la sua forza, che le nostre analisi non misurano.${tutte.length > rel.length ? ` ${tutte.length - rel.length === 1 ? "Una relazione nascosta" : `${tutte.length - rel.length} relazioni nascoste`} dal filtro.` : ""}${senza.length ? ` Nessuna relazione con: ${senza.map((x) => esc(nomeBreve(x))).join(", ")}.` : ""}</p>`;
  }
  function relPannello() {
    const R = MAPPA.relazioni || [], k = REL.sel;
    if (!k) {
      const c = (t) => R.filter((r) => r.tipo === t || r.tipo === "entrambe").length;
      return `<p class="etichetta">${icona("info")} Come leggere</p>
        <h3 id="ga-rel-titolo" tabindex="-1">Scegli un ministero</h3>
        <p>Ogni ministero mostra i temi di cui si occupa, le sue proposte e le relazioni con gli altri, ricavate dalle nostre analisi.</p>
        <div class="ga-rel-stats"><div><strong>${Object.keys(MAPPA.aree || {}).length}</strong>ministeri</div><div><strong>${R.length}</strong>relazioni</div><div><strong>${c("sinergia")}</strong>di collaborazione</div><div><strong>${c("tensione")}</strong>di tensione</div></div>
        <p class="nota">Collaborazione: due ministeri lavorano sugli stessi problemi. Tensione: le scelte dell'uno limitano l'altro, di solito per le risorse. Molte relazioni hanno entrambe.</p>`;
    }
    const a = (MAPPA.aree || {})[k] || {}, tutte = relazioniDi(k).sort(ordineRel(k)), rel = tutte.filter(passaFiltro);
    const altro = (r) => r.aree[0] === k ? r.aree[1] : r.aree[0];
    const conta = (t) => tutte.filter((r) => r.tipo === t || r.tipo === "entrambe").length;
    return `<p class="etichetta">${icona(a.icona || "landmark")} Ministero</p>
      <h3 id="ga-rel-titolo" tabindex="-1">${esc(D.aree[k])}</h3>
      ${a.domanda ? `<p class="ga-rel-domanda">${esc(a.domanda)}</p>` : ""}
      <div class="ga-rel-stats"><div><strong>${nProposte(k)}</strong>proposte</div><div><strong>${tutte.length}</strong>ministeri collegati</div><div><strong>${conta("sinergia")}</strong>relazioni di collaborazione</div><div><strong>${conta("tensione")}</strong>relazioni di tensione</div></div>
      ${(a.temi || []).length ? `<p class="etichetta">Di che cosa si occupa</p><ul class="mappa-temi">${a.temi.map((t) => `<li>${esc(t)}</li>`).join("")}</ul>` : ""}
      <div class="azioni"><a class="btn s primario" href="#/programma?tema=${k}">Le ${nProposte(k)} proposte ${icona("arrow-right")}</a>${a.dossier ? `<span class="btn s">${ext(repo + "/blob/main/" + a.dossier, "L'analisi completa")}</span>` : ""}</div>
      <p class="etichetta">Relazioni con gli altri ministeri (${rel.length}${rel.length < tutte.length ? ` di ${tutte.length}` : ""})</p>
      ${rel.map((r) => { const o = altro(r), t = TIPO_REL[r.tipo] || TIPO_REL.entrambe; return `<details data-coppia="${chiaveCoppia(k, o)}"${REL.aperta === chiaveCoppia(k, o) ? " open" : ""}><summary>${iconaMin(o)}<span><strong>${esc(nomeBreve(o))}</strong> · ${esc(r.tema)}</span></summary>
        <div class="ga-rel-dett"><p class="chips">${chip(t)}</p>${r.spiegazione ? `<p>${esc(r.spiegazione)}</p>` : ""}
        ${(r.proposte || []).length ? `<div class="mini-codici">Proposte: ${r.proposte.map((c) => proposta(c) ? `<a href="${linkP(c)}" title="${esc(proposta(c).titolo)}">${c}</a>` : esc(c)).join("")}</div>` : ""}
        <button type="button" class="ga-rel-link" data-rel-min="${o}" data-rel-pannello="1">${iconaMin(o)}Apri ${esc(nomeBreve(o))}</button></div></details>`; }).join("") || `<p class="nota">${tutte.length ? "Nessuna relazione con questo filtro." : "Nessuna relazione indicata."}</p>`}`;
  }
  // Ridisegna il componente e rimette il fuoco dove era (o dove serve)
  function relAggiorna(fuoco, annuncio) {
    const box = $("#ga-rel");
    if (!box) return;
    box.innerHTML = relCorpo();
    icone();
    const el = fuoco && $(fuoco, box);
    if (el) el.focus({ preventScroll: !fuoco.includes("titolo") && !fuoco.includes("summary") });
    if (annuncio) setTimeout(() => { const a = $("#ga-rel-annuncio"); if (a) a.textContent = annuncio; }, 60);
  }
  function relClick(e) {
    const v = e.target.closest("[data-rel-vista]");
    if (v) { REL.vista = v.dataset.relVista; relAggiorna(`#ga-tab-${REL.vista}`, `Vista ${v.textContent.trim()}`); return true; }
    const f = e.target.closest("[data-rel-filtro]");
    if (f) { REL.filtro = f.dataset.relFiltro; relAggiorna(`[data-rel-filtro="${REL.filtro}"]`, `Relazioni mostrate: ${f.textContent.trim().toLowerCase()}`); return true; }
    const m = e.target.closest("[data-rel-min]");
    if (m) {
      const k = m.dataset.relMin, dalPannello = !!m.dataset.relPannello;
      REL.sel = k; REL.aperta = null;
      relAggiorna(dalPannello ? "#ga-rel-titolo" : `.ga-rel-vista:not([hidden]) [data-rel-min="${k}"]`, `${D.aree[k]}: ${nProposte(k)} proposte, ${relazioniDi(k).length} ministeri collegati`);
      if (innerWidth < 1000 && !dalPannello) $(".ga-rel-panel").scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
      return true;
    }
    const c = e.target.closest("[data-rel-coppia]");
    if (c) {
      const [a, b] = c.dataset.relCoppia.split("|");
      if (REL.sel !== a && REL.sel !== b) REL.sel = a;
      const o = REL.sel === a ? b : a;
      REL.aperta = chiaveCoppia(a, b);
      if (!passaFiltro(relCoppia(a, b))) REL.filtro = "tutte";
      relAggiorna(`.ga-rel-panel details[data-coppia="${REL.aperta}"] summary`, `${nomeBreve(REL.sel)} e ${nomeBreve(o)}: ${KIND[relCoppia(a, b).tipo][2]}`);
      return true;
    }
    return false;
  }
  // Tab con frecce, Home e Fine
  document.addEventListener("keydown", (e) => {
    const t = e.target.closest && e.target.closest('.ga-rel-tabs [role="tab"]');
    if (!t) return;
    const i = VISTE.findIndex(([v]) => v === t.dataset.relVista), n = VISTE.length;
    const j = e.key === "ArrowRight" ? (i + 1) % n : e.key === "ArrowLeft" ? (i - 1 + n) % n : e.key === "Home" ? 0 : e.key === "End" ? n - 1 : -1;
    if (j < 0) return;
    e.preventDefault();
    REL.vista = VISTE[j][0];
    relAggiorna(`#ga-tab-${REL.vista}`, `Vista ${VISTE[j][2]}`);
  });

  // Calendario di avvio: la spesa sulle risorse generali segue il gettito di ogni anno, con un ponte di fondi UE nel 2027-29
  function calendarioAvvio(sc) {
    const c = sc.calendario || {};
    if (!(c.anni || []).length) return "";
    const pct = (x) => `${Math.round(x * 100)}%`;
    const nome = (id) => (D.proposte.find((p) => p.id === id) || {}).titolo || id;
    const gruppi = {};
    Object.entries(c.pieno_dal || {}).sort((a, b) => a[1] - b[1] || a[0].localeCompare(b[0])).forEach(([id, a]) => { (gruppi[a] = gruppi[a] || []).push(id); });
    const a1 = c.anni[0] || {}, a2 = c.anni[1] || {};
    const tab = `<div class="tabella-box"><table class="tabella"><thead><tr><th>Anno</th><th>Spesa prevista</th><th>Avviata</th><th>Rinviata</th><th>di cui nucleo</th><th>Riforme a costo quasi zero</th><th>Nucleo, sperimentazioni, 04-P8 e 06-C8</th><th>Altre misure</th></tr></thead><tbody>${c.anni.map((x) => `<tr><td>${x.anno}</td><td>${nf(x.prevista, 2)}</td><td>${nf(x.avviata, 2)}</td><td>${nf(x.rinviata, 2)}</td><td>${nf(x.rinviata_nucleo, 2)}</td><td>${pct(x.quota_riforme)}</td><td>${pct(x.quota_nucleo)}</td><td>${pct(x.quota_altre)}</td></tr>`).join("")}</tbody></table></div>`;
    return `<p><strong>Come si chiude: un calendario di avvio</strong> (scelte del 13 novembre 2026). Ogni anno la spesa sulle risorse generali non supera il gettito dell'anno, con l'ipotesi prudente, tenendo da parte i servizi per smettere di fumare dal 2028 e la riserva per il dopo 2029 dal 2030. I fondi europei 2021-2027 pagano solo spese una tantum, non spesa corrente.</p>
      <ul>
        <li><strong>Partono subito, per intero, le ${(c.riforme_subito || []).length} riforme a costo quasi zero</strong> (al massimo 20 milioni l'anno ciascuna).</li>
        <li><strong>Il ${a1.anno} è un anno di preparazione:</strong> quasi tutte le coperture rendono dal ${a2.anno}, quindi le proposte più solide partono al ${pct(a1.quota_nucleo)} e arrivano al ${pct(a2.quota_nucleo)} nel ${a2.anno}; sono a pieno dal ${c.nucleo_pieno || "—"}.</li>
        ${Object.keys(c.pieno_dal || {}).length ? `<li><strong>Le altre misure partono dopo</strong>, tutte nello stesso modo.</li>` : `<li><strong>Non ci sono altre misure da rinviare:</strong> dopo la verifica delle coperture il programma contiene il nucleo, le sperimentazioni e le riforme a costo quasi zero.</li>`}
        <li>Negli anni di passaggio slittano ${nf(c.rinviata_totale, 1)} mld di spesa, <strong>di cui ${nf(c.rinviata_nucleo, 1)} del nucleo</strong>: nessun anno chiude in deficit, ma il programma arriva a regime più tardi.</li>
      </ul>
      <details><summary>Calendario anno per anno e misure che partono più tardi</summary>${tab}${Object.entries(gruppi).map(([a, ids]) => `<p><strong>A pieno dal ${a}:</strong> ${ids.map((id) => `<a href="#/programma/${encodeURIComponent(id)}">${esc(id)}</a> ${esc(nome(id))}${c.inizio && c.inizio[id] ? ` (comincia nel ${c.inizio[id]})` : ""}`).join("; ")}</p>`).join("")}</details>`;
  }

  // Conti anno per anno 2027-2035 (programma/annuale.py): il vincolo "senza deficit" vale a regime, qui si vede ogni anno
  function avvisoAnnuale(sc) {
    const a = sc.annuale || [];
    const neg = a.filter((x) => x.saldo < -0.005), negf = a.filter((x) => x.saldo_favorevole < -0.005);
    const segno = (x) => (x < -0.005 ? `<strong>${nf(x, 2)}</strong>` : nf(x, 2));
    const tab = `<div class="tabella-box"><table class="tabella"><thead><tr><th>Anno</th><th>Spesa</th><th>Risorse generali: spesa</th><th>Gettito</th><th>Saldo (prudente)</th><th>Saldo (favorevole)</th></tr></thead><tbody>${a.map((x) => `<tr><td>${x.anno}</td><td>${nf(x.spesa, 2)}</td><td>${nf(x.spesa_generali, 2)}</td><td>${nf(x.gettito_generali, 2)}</td><td>${segno(x.saldo)}</td><td>${segno(x.saldo_favorevole)}</td></tr>`).join("")}</tbody></table></div>`;
    const cal = (sc.calendario || {}).anni || [];
    const titolo = !neg.length ? "Anno per anno le risorse generali coprono la spesa." : cal.length ? `Anno per anno: senza calendario mancherebbero fino a ${nf(-Math.min(...neg.map((x) => x.saldo)), 1)} mld; con il calendario di avvio i conti tornano ogni anno.` : `Anno per anno i conti non tornano ancora: negli anni di passaggio mancano fino a ${nf(-Math.min(...neg.map((x) => x.saldo)), 1)} mld.`;
    return `<div class="avviso ${neg.length && !cal.length ? "attenzione" : ""}" style="margin-top:12px"><div class="avviso-titolo">${icona("calendar")}${titolo}</div>
      <p>"Senza deficit" è verificato a regime, quando tutte le coperture rendono a pieno. Alcune però crescono piano: il taglio graduale del gasolio agevolato per l'autotrasporto arriva al pieno in 8 anni, la rivalutazione ridotta delle pensioni più alte in 6. Intanto le spese partono prima. ${negf.length ? `Anche con l'ipotesi favorevole, coperture attive dal primo anno, restano scoperti ${negf.map((x) => x.anno).join(", ")}, per ${nf(-negf.reduce((t, x) => t + x.saldo_favorevole, 0), 1)} mld in tutto.` : ""}${cal.length ? "" : " Va deciso come chiudere questo scarto: è scritto tra le scelte aperte."}</p>
      ${calendarioAvvio(sc)}
      <details><summary>Tabella 2027-2035 senza calendario (mld di euro)</summary>${tab}<p class="nota">Stima di <code>programma/annuale.py</code>: spese anno per anno dalle varianti, coperture che crescono in modo lineare fino all'anno di regime. Da verificare con la Ragioneria.</p></details></div>`;
  }

  // Spesa pagata con la coesione 2021-2027: che cosa succede dopo il 2029, misura per misura
  function avvisoDopo2029(sc) {
    const d = sc.dopo_2029 || {};
    const nome = (id) => (D.proposte.find((p) => p.id === id) || {}).titolo || id;
    const gruppo = (es) => (d.voci || []).filter((x) => x.esito === es);
    const riga = (x) => `<li><a href="#/programma/${encodeURIComponent(x.id)}">${esc(x.id)}</a> ${esc(nome(x.id))}: ${euro(x.mld)}. ${esc(x.motivo.charAt(0).toUpperCase() + x.motivo.slice(1))}${x.successore ? `. <strong>Dopo il 2029:</strong> ${esc(x.successore)}` : ""}</li>`;
    const blocco = (es, titolo) => gruppo(es).length ? `<p><strong>${titolo}</strong></p><ul>${gruppo(es).map(riga).join("")}</ul>` : "";
    return `<div class="avviso attenzione" style="margin-top:12px"><div class="avviso-titolo">${icona("hourglass")}${nf(sc.temporanei_2029, 1)} mld di questa spesa sono pagati con i fondi europei di coesione 2021-2027, ammessi fino al 2029.</div>
      <p>Per ogni misura diciamo prima che cosa succede dopo: <strong>${nf(d.fine || 0, 2)} mld finiscono</strong> perché sono investimenti fatti una volta; <strong>${nf(d.valutazione || 0, 2)} mld sono sperimentazioni</strong> che proseguono solo con una valutazione positiva e risorse nuove; <strong>${nf(d.successore || 0, 2)} mld servono anche dopo</strong> e hanno bisogno di un fondo che li sostituisca. Il successore indicato è soprattutto il ciclo europeo 2028-2034, i cui importi per l'Italia non sono ancora noti: oggi la loro copertura dopo il 2029 non è garantita. Senza nuove decisioni, dal 2030 la spesa del programma scende quindi a circa ${nf(sc.spesa - (d.fine || 0) - (d.valutazione || 0), 1)} mld l'anno, di cui ${nf(d.successore || 0, 1)} da rifinanziare.${d.da_decidere > 0 ? ` <strong>${nf(d.da_decidere, 2)} mld non sono ancora classificati.</strong>` : ""}</p>
      <details><summary>Misura per misura</summary>${blocco("successore", "Servono anche dopo il 2029")}${blocco("valutazione", "Sperimentazioni")}${blocco("fine", "Finiscono nel 2029")}${blocco("da_decidere", "Da classificare")}</details></div>`;
  }

  // Misure del nucleo sotto la versione essenziale, con lo stato della scelta (programma/schema.yaml)
  function eccezioniNucleo(sc) {
    const ecc = (D.schema && D.schema.eccezioni_nucleo) || {};
    const fuori = D.proposte.filter((p) => p.classe === "robusta" && !(sc.misure[p.id] && ["PIENA", "ESSENZIALE"].includes(sc.misure[p.id].variante)));
    if (!fuori.length) return "";
    const voce = (p) => {
      const e = ecc[p.id];
      const stato = !e ? "non ancora spiegata" : e.stato === "dichiarata" ? "eccezione dichiarata: " + e.motivo : "scelta aperta: " + e.motivo;
      return `<a href="#/programma/${encodeURIComponent(p.id)}" title="${esc(stato)}">${esc(p.id)}</a> ${e && e.stato === "dichiarata" ? "(eccezione dichiarata)" : "(scelta aperta)"}`;
    };
    return `; sotto: ${fuori.map(voce).join(", ")}`;
  }

  // ---------- Oggi ----------
  function home() {
    const n = D.numeri || {};
    const nucleo = D.proposte.filter((p) => p.classe === "robusta");
    const coperto = nucleo.filter((p) => rif.misure[p.id] && ["PIENA", "ESSENZIALE"].includes(rif.misure[p.id].variante)).length;
    const spese = D.scenari.map((s) => s.spesa);
    const integra = D.integrita && !D.integrita.errori.length;
    const ult = VERBALI[0];
    const perArea = Object.keys(D.aree).map((k) => [k, D.aree[k], D.proposte.filter((p) => p.area === k).length]);
    const solide = [...nucleo].sort((a, b) => b.p_prima_meta - a.p_prima_meta).slice(0, 6);
    return `
      <section class="hero" aria-labelledby="titolo-home">
        <div>
          <p class="etichetta sopratitolo">Un programma di governo aperto, basato su dati e valori dichiarati</p>
          <h1 id="titolo-home">Governare con i dati,<br>scegliere con i valori.</h1>
          <p class="risposta">${n.proposte} proposte valutate su ${n.valori} valori, finanziate senza deficit e controllate su Costituzione e regole europee. <span class="firma">L'AI propone e verifica. Le persone decidono.</span></p>
          <nav class="porte-grandi" aria-label="Da dove vuoi partire">${[
            ["#/programma/per-me", "list-checks", "Capire che cosa proponiamo", "Che cosa cambia per te e le scelte principali del programma."],
            ["#/impara", "graduation-cap", "Imparare come funziona la politica", "Lezioni brevi con casi veri: chi decide, da dove vengono i soldi, valori e compromessi."],
            ["#/decidi", "scale", "Decidere su un problema", "Parti da un problema vero: dati, opzioni, criteri in chiaro e il perché della scelta."],
            ["#/temi", "newspaper", "Capire una notizia o un tema", "Sanità, lavoro, tasse, casa…: notizie verificate, dati di oggi e punti di vista diversi."],
          ].map(([h, ic, t, d], i) => `<a class="card porta${i === 0 ? " porta-prima" : ""}" href="${h}">${icona(ic)}<span><strong>${t}</strong><span class="nota">${d}</span></span></a>`).join("")}</nav>
          <p class="nota porte-nota"><a href="#/programma/una-pagina">Il programma in una pagina</a> · <a href="#/osservatorio">Il governo di oggi</a> · <a href="#/metodo">Come funziona GovernAI</a> · <a href="#/programma/sintesi">Le idee in 10 minuti</a></p>
        </div>
        <div class="hero-lato">
        <a class="cta-programma" href="#/programma/una-pagina"><span class="etichetta">Il programma per l'Italia</span><strong>Le proposte, il loro impatto, i costi e le coperture</strong><span class="cta-vai">Leggilo in una pagina ${icona("arrow-right")}</span></a>
        <div class="oggi-box" aria-label="Oggi in breve">
          <p class="etichetta">Oggi, ${dataLunga(D.generato)}</p>
          <ul>
            <li>${icona("activity")}<a href="#t-allerte" data-ancora>${ALLERTE.length ? `${ALLERTE.length} segnali da seguire nei dati di oggi` : "Gli indicatori sono nelle soglie"}</a></li>
            ${ult ? `<li>${icona("users-round")}<span>Ultima seduta del governo ombra: <a href="${linkSeduta(ult.id)}">${ult.data === OGGI ? "oggi" : dataBreve(ult.data)}</a></span></li>` : ""}
          </ul>
        </div>
        </div>
      </section>
      <ul class="numeri-chiave" aria-label="GovernAI in numeri">
        <li><b>${n.proposte}</b><span>proposte valutate</span></li>
        <li><b>${n.valori}</b><span>valori dichiarati</span></li>
        <li><b>${n.cifre_verificate}</b><span>cifre verificate</span></li>
        <li><b>${n.serie}</b><span>serie di dati, ogni giorno</span></li>
      </ul>

      <section class="parere-home" aria-labelledby="t-parere">
        <div><p class="etichetta">Il governo di oggi, con i dati</p><h2 id="t-parere">Chiedi un parere sul governo in carica</h2><p class="nota">Rispondiamo solo con dati ufficiali: confronto con i governi dal 1979 e con Francia, Germania e Spagna, dati di oggi e atti commentati.</p><p><a href="domande.html">Vuoi un numero preciso o un confronto tra Paesi? Fai una domanda ai dati</a></p></div>
        <div><form class="parere-form" id="parere-form" role="search"><label class="vh" for="parere-q">La tua domanda sul governo di oggi</label><div class="parere-riga"><input id="parere-q" name="q" type="search" maxlength="160" placeholder="Es.: il bollo auto, a che punto è?" autocomplete="off"><button class="btn primario" type="submit">${icona("search")}Chiedi</button></div></form>
        <div class="parere-chip" role="group" aria-label="Temi pronti">${ARGOMENTI.map((x) => `<a class="btn s" href="#/parere?t=${x.id}">${esc(x.t)}</a>`).join("")}</div></div>
      </section>

      <section class="sezione" aria-labelledby="t-percorso">
        <div class="sezione-testa"><h2 id="t-percorso">Da dove partire: cinque passi</h2></div>
        <p class="nota" style="margin-top:-8px">Se è la prima volta, leggi in quest'ordine. Ogni passo è breve e porta al successivo.</p>
        <ol class="percorso-home">${[
          ["#t-mappa", "Chi fa che cosa", "I nove ministeri, i loro temi e dove lavorano insieme. È qui sotto.", true],
          ["#/programma/per-me", "Che cosa cambia per me", "Scegli la tua situazione e vedi le misure che ti riguardano."],
          ["#/programma/una-pagina", "Il programma in una pagina", "Le scelte principali, quanto costano e come si pagano senza deficit."],
          ["#/metodo", "Come decidiamo", "I valori della Carta, chi valuta le proposte e che cosa fa l'AI."],
          ["#/osservatorio", "Il governo di oggi", "Che cosa sta facendo il governo in carica, confrontato con il programma."],
        ].map(([h, t, d, anc], i) => `<li><a class="card" href="${h}"${anc ? " data-ancora" : ""}><span class="ph-n" aria-hidden="true">${i + 1}</span><span><strong>${t}</strong><span class="nota">${d}</span></span></a></li>`).join("")}</ol>
      </section>

      ${mappaMinisteri(perArea)}

      <section class="sezione" aria-label="Il giorno in quattro numeri" style="margin-top:32px">
        <div class="griglia g2 g4-d">
          <div class="card kpi"><p class="etichetta"><a href="#/programma/una-pagina">Programma di riferimento</a></p><p class="numero">${nf(rif.spesa, 1)}<small>mld/anno</small></p><p class="nota">${rif.deficit > 0 ? `deficit ${nf(rif.deficit, 1)} mld` : "senza deficit"} · le ${D.scenari.length} versioni vanno da ${nf(Math.min(...spese), 1)} a ${nf(Math.max(...spese), 1)} mld</p>${badge("stima", STIMA)}</div>
          <div class="card kpi"><p class="etichetta">Misure incluse</p><p class="numero">${Object.keys(rif.misure).length}<small>su ${D.proposte.length}</small></p><p class="nota">delle ${nucleo.length} misure più solide, ${coperto} sono finanziate per intero${nucleo.length > coperto ? `; le altre ${nucleo.length - coperto} partono in versione ridotta, <a href="#/programma/una-pagina">dichiarata</a>` : ""}</p></div>
          <div class="card kpi"><p class="etichetta">Cifre verificate</p><p class="numero">${n.cifre_verificate}</p><p class="nota">controllate una per una su fonte primaria</p></div>
          <div class="card kpi"><p class="etichetta">Serie di dati</p><p class="numero">${n.serie}</p><p class="nota">aggiornate ogni giorno da fonti ufficiali</p></div>
        </div>
      </section>

      <section class="sezione" aria-labelledby="t-solide">
        <div class="sezione-testa"><h2 id="t-solide">Le proposte più solide</h2><a href="#/programma?classe=robusta">Tutte e ${nucleo.length}</a></div>
        <p class="nota" style="margin-top:-8px">Restano tra le migliori quasi sempre, anche se cambiano i valori a cui si dà più importanza.</p>
        <div class="proposte-lista">${solide.map((p) => cardProposta(p, `nella metà alta della classifica in ${Math.round(p.p_prima_meta * 100)} prove su 100`)).join("")}</div>
      </section>

      <section class="sezione" aria-labelledby="t-allerte">
          <div class="sezione-testa"><h2 id="t-allerte">Che cosa ci preoccupa nei dati di oggi</h2><a href="#/dati/allerte">Il dettaglio</a></div>
          ${ALLERTE.length ? `<div class="card"><ul class="allerte-home">${ALLERTE.map(allertaHome).join("")}</ul><p class="nota">Ogni giorno confrontiamo i dati ufficiali con soglie fissate prima. Quando una soglia scatta, il programma cambia le priorità, senza spendere di più.</p></div>` : `<div class="avviso"><div class="avviso-titolo">${icona("circle-check")}Gli indicatori sono nelle soglie.</div></div>`}
        </section>

      ${osservatorioHome()}

      <section class="sezione" aria-labelledby="t-fiducia">
        <div class="sezione-testa"><h2 id="t-fiducia">Fiducia verificabile</h2><a href="#/metodo">Metodo</a></div>
        <div class="fiducia">
          <div class="card">${icona("link-2")}<div><h3>Registro a prova di modifica${integra ? "" : ": da verificare"}</h3><p>Ogni aggiornamento di dati, regole e risultati lascia un'impronta crittografica (${D.integrita.anelli} finora): una modifica nascosta si vede subito.</p></div></div>
          <div class="card">${icona("octagon-x")}<div><h3>Linee rosse automatiche</h3><p>Le proposte che violano diritti o scaricano costi sulle persone con redditi bassi o in condizioni di fragilità sono escluse da regole fisse.</p></div></div>
          <div class="card">${icona("repeat")}<div><h3>Tutto riproducibile</h3><p>Codice, dati, punteggi e regole sono pubblici: chiunque può rifare il calcolo.</p></div></div>
        </div>
      </section>

      <p class="partecipa-riga">${icona("messages-square")}<span><strong>Vuoi ragionarci insieme?</strong> Nella comunità, su invito, si discutono le proposte con altre persone e con l'AI. <a href="#/comunita">Entra nella comunità</a> · <a href="#/partecipa">Altri modi di partecipare</a></span></p>`;
  }

  // ---------- Programma ----------
  // Programma: quattro gruppi al posto di 14 schede; sotto, le pagine del gruppo aperto
  const GRUPPI_PROG = [
    ["Per te", [["per-me", "Che cosa cambia per me", "#/programma/per-me"], ["busta-paga", "La tua busta paga", "#/programma/busta-paga"], ["valori", "I tuoi valori", "#/programma/valori"]]],
    ["Il programma", [["una-pagina", "In una pagina", "#/programma/una-pagina"], ["sintesi", "In sintesi", "#/programma/sintesi"], ["proposte", "Tutte le proposte", "#/programma", () => D.proposte.length], ["mappa", "La mappa dei ministeri", "#/programma/mappa"], ["pronto", "Pronto domani", "#/programma/pronto"]]],
    ["I conti", [["coperture", "Come si paga", "#/programma/coperture"], ["chi-paga", "Chi paga davvero", "#/programma/chi-paga"], ["tasse", "Quanto resta in tasca", "#/programma/tasse"], ["risparmi", "Dove si può risparmiare", "#/programma/risparmi"]]],
    ["Approfondimenti", [["ai", "AI e Stato", "#/programma/ai"], ["scuole", "Le scuole economiche", "#/programma/scuole"], ["equita", "Equità", "#/programma/equita"], ["strategia", "Strategia", "#/programma/strategia"], ["confronti", "Confronti", "#/programma/confronti"], ["proponi", "Proponi un programma", "#/programma/proponi"]]],
  ];
  const schedeProgramma = (k) => {
    const g = GRUPPI_PROG.find((x) => x[1].some((v) => v[0] === k)) || GRUPPI_PROG[1];
    const v = g[1].find((x) => x[0] === k) || g[1][0];
    const voce = (x) => `<a href="${x[2]}" ${x[0] === k ? 'aria-current="page"' : ""}>${esc(x[1])}${x[3] ? ` <span class="conta">${x[3]()}</span>` : ""}</a>`;
    return `<p class="etichetta sez-etichetta">Programma · ${esc(g[0])}</p><h1>${esc(v[1])}</h1>
      <nav class="schede" aria-label="Sezioni del programma">${GRUPPI_PROG.map((x) => `<a href="${x[1][0][2]}" ${x === g ? 'aria-current="page"' : ""}>${esc(x[0])}</a>`).join("")}</nav>
      ${g[1].length > 1 ? `<nav class="sottoschede" aria-label="${esc(g[0])}">${g[1].map(voce).join("")}</nav>` : ""}`;
  };

  // apertura di «In una pagina» e «Tutte le proposte»: prima che cosa contiene il programma, poi (a richiesta)
  // le altre versioni e la cronologia delle scelte
  function aperturaProgramma(sc, selettore, extraCronologia = "") {
    const rif = sc.id === RIF_ID;
    const min = D.scenari.reduce((a, x) => x.spesa < a.spesa ? x : a, D.scenari[0]), max = D.scenari.reduce((a, x) => x.spesa > a.spesa ? x : a, D.scenari[0]);
    return `<p class="risposta">${rif ? "Il programma che proponiamo" : `Stai guardando il <strong>${esc(sc.nome.toLowerCase())}</strong>`}: <strong>${Object.keys(sc.misure).length} misure su ${D.proposte.length}</strong>, per <strong>${nf(sc.spesa, 1)} mld l'anno</strong> ${sc.deficit > 0 ? `con ${nf(sc.deficit, 1)} mld di deficit` : "senza deficit"} ${badge("stima", STIMA)}. Si paga con coperture nuove, fondi europei già stanziati e tariffe: <a href="#/programma/coperture">come si paga</a>.</p>
      <details class="richiudibile versioni" ${rif ? "" : "open"}><summary>${icona("layers")}${rif ? "Altre versioni del programma" : "Cambia versione del programma"}<span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo">
        <p class="nota">Lo stesso programma esiste in ${D.scenari.length} versioni, dalla più piccola (${esc(min.nome.toLowerCase())}, ${nf(min.spesa, 1)} mld l'anno) alla più ampia (${esc(max.nome.toLowerCase())}, ${nf(max.spesa, 1)} mld). Tutte senza deficit: cambiano quante misure si fanno e con quali coperture. Quella di riferimento è il ${esc(scenario(RIF_ID).nome.toLowerCase())}.</p>
        ${selettore}</div></details>
      <details class="richiudibile"><summary>${icona("history")}Come ci siamo arrivati: le scelte fatte su questa versione<span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo"><p>${esc(sc.descrizione)}.</p>${extraCronologia}</div></details>`;
  }
  function elenco(params) {
    const sc = scenario(params.get("scenario") || RIF_ID);
    const nucleo = D.proposte.filter((p) => p.classe === "robusta");
    const coperto = nucleo.filter((p) => sc.misure[p.id] && ["PIENA", "ESSENZIALE"].includes(sc.misure[p.id].variante)).length;
    return `${schedeProgramma("proposte")}
      ${aperturaProgramma(sc, `<div class="segmenti" role="group" aria-label="Versione del programma">${D.scenari.map((x) => `<button type="button" data-scenario="${x.id}" aria-pressed="${x.id === sc.id}" title="${esc(x.descrizione)}">${esc(x.nome)}</button>`).join("")}</div>`,
        `<p class="nota">Le ${nucleo.length} proposte più solide (nei documenti: nucleo robusto) sono finanziate almeno in versione ridotta per ${coperto} su ${nucleo.length}${eccezioniNucleo(sc)}.</p><p class="nota">Da dove vengono i soldi: ${fontiSoldi(sc)}.</p>`)}
      <form class="filtri-barra" role="search" onsubmit="return false">
        <label class="campo largo">Cerca<input type="search" id="f-cerca" value="${esc(params.get("q") || "")}" placeholder="Parola o codice, es. asili, 01-P3"></label>
        <label class="campo">Tema<select id="f-tema"><option value="">Tutti i temi</option>${Object.entries(D.aree).map(([k, v]) => `<option value="${k}" ${k === params.get("tema") ? "selected" : ""}>${esc(v)}</option>`).join("")}</select></label>
        <label class="campo">Giudizio<select id="f-classe"><option value="">Tutti i giudizi</option>${Object.entries(CLASSE).map(([k, v]) => `<option value="${esc(k)}" ${k === params.get("classe") ? "selected" : ""}>${esc(v[2])}</option>`).join("")}</select></label>
        <label class="spunta"><input type="checkbox" id="f-incluse" ${params.get("incluse") ? "checked" : ""}>Solo quelle nel programma</label>
      </form>
      <details class="leggi"><summary>Come leggere la tabella</summary><ul class="nota">
        <li><strong>Giudizio</strong>: abbiamo provato migliaia di modi diversi di dare importanza ai dieci valori. <em>Conviene quasi sempre</em> = resta tra le migliori quasi in ogni caso (nei documenti si chiama «nucleo robusto»); <em>dipende dai valori</em> = conviene solo se certi valori contano di più, quindi è una scelta politica; <em>conviene di rado</em> = è utile, ma altre rendono di più; <em>più costi che benefici</em> = peggiora i valori.</li>
        <li><strong>Versione</strong>: quanto è grande la misura. <em>Completa</em>, <em>ridotta</em>, <em>di prova</em> (solo in pochi posti) o <em>minima</em> (regole nuove e poca o nessuna spesa). Nei documenti si chiamano piena, essenziale, pilota e zero.</li>
        <li><strong>Costo l'anno</strong>: una nostra stima, arrotondata, quando la misura è partita del tutto.</li>
        <li><strong>Quanto è solida</strong>: in quante prove su 100 la proposta entra nel programma in questa versione. <em>Scelta politica</em> = non è uscita dal calcolo: l'ha voluta chi guida il progetto.</li>
        <li><strong>È in regola?</strong>: il risultato peggiore tra i controlli su Costituzione, diritto europeo e fisco. <em>Serve un passaggio prima</em> = prima di partire bisogna avvisare la Commissione europea o fare un accordo con le Regioni.</li></ul></details>
      <p class="nota" id="f-conta" role="status" aria-live="polite"></p>
      <div class="tabella-box"><table class="tabella a-card"><thead><tr><th>Proposta</th><th>Giudizio</th><th>Versione</th><th class="num">Costo l'anno</th><th>Quanto è solida</th><th>È in regola?</th></tr></thead><tbody id="f-corpo"></tbody></table></div>`;
  }
  function aggiornaElenco() {
    const q = ($("#f-cerca").value || "").trim().toLowerCase(), tema = $("#f-tema").value, classe = $("#f-classe").value, incl = $("#f-incluse").checked;
    const sc = scenario(new URLSearchParams(location.hash.split("?")[1] || "").get("scenario") || RIF_ID);
    const righe = D.proposte.filter((p) => (!tema || p.area === tema) && (!classe || p.classe === classe) && (!incl || sc.misure[p.id])
      && (!q || (p.id + " " + p.titolo + " " + (p.semplice ? p.semplice.nome : "") + " " + D.aree[p.area]).toLowerCase().includes(q)));
    let html = "", area = null;
    for (const p of righe) {
      if (p.area !== area) { area = p.area; html += `<tr class="gruppo"><td colspan="6">${esc(D.aree[area])}</td></tr>`; }
      const m = sc.misure[p.id];
      const g = (p.giuridico || []).filter((r) => r.tipo === "proposta" || (m && r.id === `${p.id}:${m.variante}`));
      const peggiore = g.reduce((a, r) => (GRAVITA_GIUR[r.esito] ?? 0) > (GRAVITA_GIUR[a] ?? -1) ? r.esito : a, null);
      html += `<tr class="${m ? "" : "esclusa"}"><td class="principale"><a class="riga" href="${linkP(p.id)}">${nomeP(p)}</a> <span class="codice">${esc(p.id)}</span>${p.linea_rossa ? " " + chip(["critico", "octagon-x", "Linea rossa in alcune versioni"]) : ""}</td>
        <td data-etichetta="Giudizio">${chipClasse(p.classe)}</td><td data-etichetta="Versione">${misuratore(m && m.variante)}</td>
        <td class="num" data-etichetta="Costo l'anno">${m ? euro(m.costo) : "—"}</td>
        <td data-etichetta="Quanto è solida">${!m ? "—" : m.imposta ? `<span class="nota">scelta politica</span>` : `<span class="robustezza" aria-hidden="true"><span style="width:${Math.round(m.robustezza * 100)}%"></span></span>${Math.round(m.robustezza * 100)}%`}</td>
        <td data-etichetta="È in regola?">${peggiore ? chip(ESITO_GIUR[peggiore]) : chip(["", "circle-dashed", "Non valutato"])}</td></tr>`;
    }
    $("#f-corpo").innerHTML = html || `<tr><td colspan="6" class="vuoto">Nessuna proposta con questi filtri.</td></tr>`;
    $("#f-conta").textContent = `${righe.length} proposte mostrate`;
    const pr = new URLSearchParams();
    if (q) pr.set("q", q); if (tema) pr.set("tema", tema); if (classe) pr.set("classe", classe); if (incl) pr.set("incluse", "1"); if (sc.id !== RIF_ID) pr.set("scenario", sc.id);
    history.replaceState(null, "", "#/programma" + (pr.toString() ? "?" + pr : ""));
    icone();
  }

  // Ogni soluzione ragionata: perché, come, che cosa, chi, e griglia oceano blu (programma/quattro_domande_*.yaml)
  const Q4 = [["perche", "Perché", "circle-help", "Il problema e il dato"], ["come", "Come", "settings-2", "Il meccanismo e come si paga"], ["cosa", "Che cosa", "target", "Risultati e come li misuriamo"], ["chi", "Chi", "users-round", "Chi decide, chi ne beneficia, chi paga"]];
  const ERRC = [["eliminare", "Elimina", "x"], ["ridurre", "Riduce", "arrow-down"], ["aumentare", "Aumenta", "arrow-up"], ["creare", "Crea", "sparkles"]];
  function grigliaErrc(o, titolo) {
    return `<div class="errc" aria-label="${esc(titolo)}">${ERRC.map(([k, t, ic]) => {
      const v = o[k], lista = Array.isArray(v) ? v : [v];
      const vuota = !v || (lista.length === 1 && /^niente\.?$/i.test(String(lista[0]).trim()));
      return `<div class="errc-c ${k}${vuota ? " vuota" : ""}"><p class="errc-t">${icona(ic)}${t}</p>${vuota ? `<p class="nota">Niente</p>` : lista.length > 1 ? `<ul>${lista.map((x) => `<li>${codici(esc(x))}</li>`).join("")}</ul>` : `<p>${codici(esc(lista[0]))}</p>`}</div>`;
    }).join("")}</div>`;
  }
  function sezioneQuattro(q) {
    return `<section class="blocco" id="ragionamento" aria-labelledby="h-ragionamento">
      <h2 id="h-ragionamento">La soluzione ragionata <small>perché, come, che cosa, chi</small></h2>
      <div class="quattro">${Q4.map(([k, t, ic, sub]) => `<div class="card q4"><p class="q4-t">${icona(ic)}${t}<small>${sub}</small></p><p>${codici(esc(q[k] || ""))}</p></div>`).join("")}</div>
      ${q.oceano_blu ? `<h3 class="q4-sotto">Rispetto a come fa oggi lo Stato <small>griglia della strategia oceano blu</small></h3>${grigliaErrc(q.oceano_blu, "Elimina, riduce, aumenta, crea")}` : ""}
    </section>`;
  }
  // ---------- «Il bilancio in breve»: che cosa cambia, che cosa si ottiene, chi ci guadagna e chi paga, costo, valori, solidità
  const frasi = (t) => String(t || "").replace(/\s+/g, " ").trim().split(/(?<=\.)\s+(?=[A-ZÀÈÉÌÒÙ«])/);
  const corto = (t, max = 260) => { let o = ""; for (const f of String(t || "").replace(/\s+/g, " ").trim().split(/(?<=[.;])\s+/)) { if (o && (o + " " + f).length > max) break; o = o ? o + " " + f : f; } if (o.length > max + 60) o = o.slice(0, o.lastIndexOf(" ", max)) + "…"; return o.replace(/;$/, ".").replace(/^./, (c) => c.toUpperCase()); };
  function bilancio(p, m, q4, medie, peggiore, S) {
    const soluzione = (S.match(/\*\*Soluzione\.?\*\*\.?\s*([^\n]+)/) || [])[1];
    const M = ((D.bilancio_breve || {}).schede || {})[p.id] || {};   // testi scritti a mano (programma/bilancio_breve.yaml)
    const RE_OB = /Obiettiv[oi][^:.;]{0,50}:\s*/;
    const cosaQ = q4 && q4.cosa ? q4.cosa.split(RE_OB)[0] : "";
    const frase = (S.match(/\*In una frase:\s*([^*\n]+)\*/) || [])[1];
    const titoloLungo = ((S.match(/^## [^—]+— (.+)$/m) || [])[1]) || tit(p.titolo);
    const sol = soluzione && piano(soluzione).replace(/^[-–]\s*/, "");
    // ordine: la frase riassuntiva della scheda, poi la soluzione (se non ripete il titolo), poi la lettura ragionata
    const cambia = M.cambia ? M.cambia : frase ? corto(piano(frase)) : sol && sol.trim() !== titoloLungo.trim() ? corto(sol) : cosaQ ? corto(cosaQ) : corto(((p.varianti || []).find((v) => m && v.variante === m.variante) || (p.varianti || [])[0] || {}).descrizione || titoloLungo, 220);
    const ob = M.obiettivo || (q4 && q4.cosa ? (q4.cosa.match(new RegExp(RE_OB.source + "([^;.]+(?:\\.\\d[^;.]*)*)")) || [])[1] : "");
    // «chi»: una frase su chi decide e attua, una su chi ne beneficia, le altre su chi paga o ci perde
    const chi = q4 ? frasi(q4.chi) : [];
    const eBeneficio = (f) => /^(Ne )?benefic/i.test(f), eAttore = (f) => /^(Decid|Attua|Propon|Controll|Certific|Valut|Approv)/i.test(f);
    const guadagna = M.guadagna ? [M.guadagna] : chi.filter(eBeneficio).map((f) => f.replace(/^Ne benefic\w*\s*/i, "").replace(/^./, (c) => c.toUpperCase()));
    const paga = M.paga ? [M.paga] : chi.filter((f) => !eBeneficio(f) && !eAttore(f));
    const pos = medie.filter((x) => x.m >= 0.25).sort((a, b) => b.m - a.m).slice(0, 3), neg = medie.filter((x) => x.m <= -0.25).sort((a, b) => a.m - b.m).slice(0, 2);
    const v = (x) => `${esc(x.nome)} <span class="num">${x.m > 0 ? "+" : "−"}${nf(Math.abs(x.m), 1)}</span>`;
    const costo = m ? (m.costo > 0 ? `<strong>${euro(m.costo)} l'anno</strong> nella versione ${esc(String(m.variante).toLowerCase())}, pagati con le <a href="#/programma/coperture">coperture del programma</a>, senza deficit` : `<strong>Costo zero o quasi</strong>: sono regole, non spesa`) : `Non è nel programma di riferimento; la versione piena costerebbe ${euro(p.costo_pieno)} l'anno`;
    const solid = [CLASSE_SEMPLICE[p.classe] ? `${CLASSE_SEMPLICE[p.classe]}${p.classe === "dipendente dai valori" && p.trainanti ? ` (soprattutto ${esc(p.trainanti)})` : ""}` : "", peggiore ? GIUR_SEMPLICE[peggiore] : "", m && !m.imposta ? solidita(m.robustezza) : m && m.imposta ? "inserita per scelta politica" : ""].filter(Boolean).join(" · ");
    return [
      ["sparkles", "Che cosa cambia", esc(cambia)],
      ...(ob ? [["target", "Che cosa si vuole ottenere", esc(corto(ob, 220).replace(/^./, (c) => c.toUpperCase()))]] : []),
      ...(guadagna.length ? [["thumbs-up", "Chi ci guadagna", esc(corto(guadagna.join(" "), 240))]] : []),
      ...(paga.length ? [["wallet", "Chi paga o ci perde", esc(corto(paga.join(" "), 240))]] : []),
      ["coins", "Quanto costa", costo],
      ["scale", "Valori", pos.length || neg.length ? `${pos.length ? `Aiuta soprattutto ${pos.map(v).join(", ")}` : "Nessun valore migliora in modo netto"}${neg.length ? `; pesa su ${neg.map(v).join(", ")}` : "; non pesa in modo netto su nessun valore"}` : "Effetti piccoli su tutti i valori"],
      ["shield-check", "Quanto è solida", esc(solid)],
    ];
  }
  // ---------- le versioni di una proposta affiancate
  function tabellaVarianti(p, m, medie) {
    const vs = (p.varianti || []).slice().sort((a, b) => (b.intensita || 0) - (a.intensita || 0));
    const piena = vs[0] || {};
    const top = medie.filter((x) => x.m >= 0.25).sort((a, b) => b.m - a.m).slice(0, 2), giu = medie.filter((x) => x.m <= -0.25).sort((a, b) => a.m - b.m).slice(0, 1);
    const pct = (a, b) => b > 0 ? Math.round(a / b * 100) : null;
    return `<div class="tabella-scorre"><table class="tabella a-card var-tab"><thead><tr><th>Versione</th><th class="num">Costo l'anno</th><th>Che cosa si ottiene</th><th>Che cosa fa</th></tr></thead><tbody>
      ${vs.map((v) => {
        const k = piena.intensita ? (v.intensita || 0) / piena.intensita : 1;
        const pe = pct(v.intensita || 0, piena.intensita || 0), pc = pct(v.costo || 0, piena.costo || 0);
        const valori = [...top.map((x) => `${esc(x.nome)} +${nf(x.m * (v.intensita || 0), 1)}`), ...giu.map((x) => `${esc(x.nome)} −${nf(Math.abs(x.m) * (v.intensita || 0), 1)}`)].join(", ");
        const rapporto = v === piena ? "Tutto l'effetto previsto" : `${pe}% dell'effetto${pc != null && piena.costo > 0 ? ` con il ${pc}% del costo` : ""}`;
        return `<tr class="${m && m.variante === v.variante ? "scelta" : ""}"><td class="principale">${misuratore(v.variante)}${m && m.variante === v.variante ? ` ${chip(["info", "check", "Nel programma"])}` : ""}</td>
          <td class="num" data-etichetta="Costo l'anno">${v.costo > 0 ? euro(v.costo) : "costo zero"}</td>
          <td data-etichetta="Che cosa si ottiene"><strong>${rapporto}</strong>${valori && k > 0 ? `<small>${valori}</small>` : ""}</td>
          <td data-etichetta="Che cosa fa">${breveEResto(v.descrizione, 160)}${v.strumento ? `<small>Strumento: ${esc(v.strumento)}</small>` : ""}</td></tr>`;
      }).join("")}</tbody></table></div>`;
  }
  // ---------- le lenti delle scuole economiche (programma/lenti_economiche.yaml): argomenti, non voti
  const GIUDIZIO_LENTE = { favorevole: ["favorevole", "thumbs-up", "Favorevole"], "con riserve": ["attenzione", "circle-alert", "Con riserve"], contraria: ["critico", "thumbs-down", "Contraria"], neutra: ["", "minus", "Non rilevante"] };
  const LENTI = (D.lenti || {}).scuole || [];
  const letturaLenti = (id) => ((D.lenti || {}).proposte || {})[id];
  const nLenti = (c) => { const n = (k) => c[k] || 0; return `${n("favorevole")} ${n("favorevole") === 1 ? "favorevole" : "favorevoli"}, ${n("con riserve")} con riserve, ${n("contraria")} ${n("contraria") === 1 ? "contraria" : "contrarie"}`; };
  const contaLenti = (l) => LENTI.reduce((a, sc) => { const g = (l[sc.id] || {}).giudizio; a[g] = (a[g] || 0) + 1; return a; }, {});
  function sezioneLenti(id) {
    const l = letturaLenti(id);
    if (!l || !LENTI.length) return "";
    const c = contaLenti(l);
    return `<section class="blocco" id="lenti" aria-labelledby="h-lenti">
      <h2 id="h-lenti">Che cosa ne direbbero sei scuole economiche <small>argomenti da punti di vista diversi, non un voto</small></h2>
      ${l.compromesso ? `<p class="lenti-compromesso">${icona("scale")}<span><strong>Il compromesso:</strong> ${esc(l.compromesso)}</span></p>` : ""}
      <p class="nota">${nLenti(c)}${c.neutra ? `, ${c.neutra} senza nulla di rilevante da dire` : ""}.</p>
      <div class="lenti-griglia">${LENTI.map((sc) => { const x = l[sc.id] || {}; return `<div class="card lente"><p class="lente-testa"><strong>${esc(sc.nome)}</strong> ${chip(GIUDIZIO_LENTE[x.giudizio] || ["", "circle-dot", x.giudizio || "—"])}</p><p>${esc(x.perche || "")}</p></div>`; }).join("")}</div>
      <p class="nota">Letture scritte da agenti AI con una griglia comune, per mostrare gli argomenti di scuole diverse: non cambiano i punteggi del panel né le scelte del programma, che restano guidati dai valori della Carta. <a href="#/programma/scuole">Le sei scuole e la mappa di tutte le proposte</a>.</p>
    </section>`;
  }
  function scuoleEconomiche(params) {
    const P = (D.lenti || {}).proposte || {};
    const ids = Object.keys(P).filter((id) => proposta(id));
    if (!ids.length) return `${schedeProgramma("scuole")}${vuoto("Le letture non sono ancora disponibili.")}`;
    const righe = ids.map((id) => ({ id, p: proposta(id), c: contaLenti(P[id]), l: P[id] }));
    const consenso = righe.slice().sort((a, b) => (b.c.favorevole || 0) - (a.c.favorevole || 0) || (a.c.contraria || 0) - (b.c.contraria || 0)).slice(0, 10);
    const divide = righe.filter((r) => (r.c.favorevole || 0) >= 2 && (r.c.contraria || 0) >= 1).sort((a, b) => ((b.c.contraria || 0) + (b.c["con riserve"] || 0)) - ((a.c.contraria || 0) + (a.c["con riserve"] || 0))).slice(0, 10);
    const voce = (r) => `<li><a href="${linkP(r.id)}">${nomeP(r.p)}</a> <span class="codice">${esc(r.id)}</span> <span class="nota">· ${nLenti(r.c)}</span></li>`;
    const sigla = { favorevole: "＋", "con riserve": "±", contraria: "−", neutra: "·" };
    return `${schedeProgramma("scuole")}
      <p class="risposta">GovernAI non sceglie una scuola economica, come non sceglie un unico peso tra i valori. Per ogni proposta mostra come la leggerebbero sei scuole di pensiero diverse e qual è il compromesso tra risparmio e agilità dello Stato da un lato, benessere e benefici per le persone dall'altro.</p>
      <div class="avviso info"><div class="avviso-titolo">${icona("scale")}Prima i valori</div><p>Le lenti non decidono nulla. Le scelte del programma restano guidate dai dieci valori della Carta e dalle sue linee rosse: nessun costo scaricato su chi ha redditi bassi o è in condizioni di fragilità. Le scuole servono a vedere gli argomenti a favore e contro, e a capire dove un risparmio dello Stato rischia di pesare sulle persone.</p></div>
      <section class="sezione"><h2>Le sei scuole</h2><div class="lenti-griglia">${LENTI.map((sc) => `<div class="card lente"><p class="lente-testa"><strong>${esc(sc.nome)}</strong></p><p>${esc(sc.idea)}</p><p class="nota">Guarda: ${esc(sc.guarda)}. Autori: ${esc(sc.persone)}.</p></div>`).join("")}</div></section>
      <div class="griglia g2-d sezione">
        <section><h2>Le proposte che convincono scuole lontane</h2><p class="nota">Più scuole favorevoli, meno contrarie: argomenti solidi da più punti di vista.</p><ol class="elenco-punti">${consenso.map(voce).join("")}</ol></section>
        <section><h2>Le proposte che dividono</h2><p class="nota">Almeno due scuole favorevoli e almeno una contraria: qui la scelta dipende dai valori.</p><ol class="elenco-punti">${divide.map(voce).join("")}</ol></section>
      </div>
      <details class="richiudibile sezione"><summary>${icona("table")}Tutte le ${righe.length} proposte, scuola per scuola<span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo">
        <p class="nota">＋ favorevole · ± con riserve · − contraria · · non rilevante</p>
        <div class="tabella-scorre"><table class="tabella a-card lenti-tab"><thead><tr><th>Proposta</th>${LENTI.map((sc) => `<th>${esc(sc.nome.split(" ")[0])}</th>`).join("")}</tr></thead><tbody>
        ${righe.map((r) => `<tr><td class="principale"><a href="${linkP(r.id)}">${nomeP(r.p, true)}</a> <span class="codice">${esc(r.id)}</span></td>${LENTI.map((sc) => { const g = (r.l[sc.id] || {}).giudizio; return `<td class="lente-cella ${esc(String(g || "").replace(" ", "-"))}" data-etichetta="${esc(sc.nome)}" title="${esc((r.l[sc.id] || {}).perche || "")}">${sigla[g] || "—"}</td>`; }).join("")}</tr>`).join("")}
        </tbody></table></div></div></details>
      <p class="nota">Letture scritte da agenti AI il 29 novembre 2026 con una griglia comune, non riviste da una persona: <code>programma/lenti_economiche.yaml</code>.</p>`;
  }
  function schedaProposta(id) {
    const p = proposta(id);
    if (!p) return nonTrovato(`Nessuna proposta con codice «${id}».`);
    const m = rif.misure[p.id];
    const S = p.scheda || "";
    const para = (etichetta) => { const r = S.match(new RegExp("\\*\\*" + etichetta + "\\.?\\*\\*\\.?\\s*([^\\n]+)")); return r ? r[1] : ""; };
    const problema = para("Problema in un dato"), soluzione = para("Soluzione");
    const grande = (problema.match(/\*\*([^*]+)\*\*/) || [])[1];
    const fonteProb = (problema.match(/\(([^()]*(?:\([^()]*\)[^()]*)*)\)[^(]*$/) || [])[1];
    const titoloLungo = (S.match(/^## [^—]+— (.+)$/m) || [])[1];
    let dec = null, seduta = null, deroga = null;
    for (const v of VERBALI) { const d = v.dec.find((x) => x.id === p.id); if (d) { dec = d; seduta = v; deroga = v.deroghe.find((x) => x.id === p.id); break; } }
    // stessa proposta, due versioni: quella del programma di riferimento e quella scelta nella simulazione
    const mRif = rif.misure[p.id];
    const costoDec = dec && (p.varianti || []).find((y) => y.variante === dec.variante);
    const diversa = dec && DOSE[dec.variante] != null && (!mRif || mRif.variante !== dec.variante)
      ? `il governo ombra ha ${{ adottata: "accolto", respinta: "respinto", rinviata: "rinviato" }[dec.esito] || "esaminato"} la versione ${versione(dec.variante)}${costoDec && costoDec.costo > 0 ? ` (${euro(costoDec.costo)} l'anno)` : ""}; il programma che proponiamo ${mRif ? `usa quella ${versione(mRif.variante)} (${euro(mRif.costo)}${mRif.costo > 0 ? " l'anno" : ""})` : "non la include"}.` : "";
    const mandati = (D.governo.mandati || []).filter((x) => x.stato === "aperto" && x.compito.includes(p.id));
    const obiettivi = (D.obiettivi || []).filter((o) => o.proposta === p.id);
    const scadenze = SCADENZE.filter((s) => s.proposte.includes(p.id));
    const medie = p.punteggi ? D.valori.map((v, j) => ({ nome: v.nome, id: v.id, m: p.punteggi[j].reduce((a, b) => a + b, 0) / 3 })) : [];
    const nonZero = medie.filter((x) => Math.abs(x.m) >= 0.05).sort((a, b) => b.m - a.m), zero = medie.filter((x) => Math.abs(x.m) < 0.05);
    const giur = p.giuridico || [];
    const peggiore = giur.reduce((a, r) => (GRAVITA_GIUR[r.esito] ?? 0) > (GRAVITA_GIUR[a] ?? -1) ? r.esito : a, null);
    const q4 = (D.quattro_domande || {})[p.id];
    const B = bilancio(p, m, q4, medie, peggiore, S);
    const PS = p.semplice;
    const voci = [...(PS ? [["in-parole", "In parole semplici"]] : []), ["bilancio", "Il bilancio in breve"], ["in-breve", "In breve"], ...(q4 ? [["ragionamento", "Perché, come, chi"]] : []), ["valori", "Effetto sui valori"], ...(letturaLenti(p.id) ? [["lenti", "Scuole economiche"]] : []), ["varianti", "Versioni"], ["controlli", "Controlli"], ["obiettivi", "Obiettivi"], ["governo", "Governo ombra"], ["testo", "Testo completo"], ["fonti", "Fonti e metodo"]];
    const esitoDec = dec ? (deroga ? ["attenzione", "git-branch", `${(ESITO_DEC[dec.esito] || [0, 0, dec.esito])[2]} con deroga`] : ESITO_DEC[dec.esito] || ["", "circle-dashed", dec.esito]) : null;
    const collegati = [
      ...scadenze.map((s) => `<li>${icona("landmark")}<a href="#/controlli/europa">${esc(s.breve)}</a> <span class="nota">scadenza UE ${dataBreve(s.data)}</span></li>`),
      ...mandati.map((x) => `<li>${icona("clipboard-check")}<a href="${linkSeduta(VERBALI.find((v) => v.mandati.some((y) => y.id === x.id))?.id || "")}">Mandato ${x.id}</a> <span class="nota">entro il ${dataBreve(x.scadenza)}</span></li>`),
      ...(seduta ? [`<li>${icona("users-round")}<a href="${linkSeduta(seduta.id)}">${due(titoloSedutaS(seduta.id), seduta.titolo)}</a> <span class="nota">seduta ${del_(seduta.data)}</span></li>`] : []),
      ...ALLERTE.filter((r) => (r.priorita || []).includes(p.id) || (r.sospendi || []).includes(p.id)).map((r) => `<li>${icona("bell-ring")}<a href="#/dati/allerte">${esc(String(r.messaggio).split(":")[0])}</a></li>`),
    ].slice(0, 6);

    return `
      <nav class="briciole" aria-label="Briciole di pane"><a href="#/programma">Programma</a><span aria-hidden="true">›</span><a href="#/programma?tema=${p.area}">${esc(D.aree[p.area])}</a><span aria-hidden="true">›</span><span aria-current="page">${esc(p.id)}</span></nav>
      <div class="con-indice">
        <article>
          <header class="intestazione">
            <p class="etichetta">${esc(D.aree[p.area])} · ${esc(p.id)}</p>
            <h1>${nomeP(p)}</h1>
            ${PS ? `<div class="solo-semplice">${nomeUfficiale(tit(p.titolo))}</div>` : ""}
            <div class="verdetto"><p class="etichetta">Il giudizio in breve</p>
            <div class="chips">${chip([...CLASSE[p.classe] || ["", "circle-dot", p.classe]].map((x, i) => i === 2 ? CLASSE_SEMPLICE[p.classe] || x : x))}${p.linea_rossa ? chip(["critico", "octagon-x", "Una versione è esclusa"]) : ""}${peggiore ? chip([...ESITO_GIUR[peggiore]].map((x, i) => i === 2 ? GIUR_SEMPLICE[peggiore] || x : x)) : ""}</div>
            <div class="stato">Nel programma di riferimento: ${misuratore(m && m.variante)}${m ? `<span>· ${euro(m.costo)} l'anno · ${m.imposta ? "inserita per scelta politica" : solidita(m.robustezza)}</span>` : `<span>· non inclusa</span>`}</div></div>
            ${indiceMobile(voci)}
          </header>
          ${p.linea_rossa ? `<div class="avviso critico" role="alert"><div class="avviso-titolo">${icona("octagon-x")}Linea rossa in alcune versioni</div><p>Almeno una versione di questa proposta supera una linea rossa della Carta dei valori ed è esclusa in automatico. Le altre versioni restano possibili: vedi le varianti e il programma.</p></div>` : ""}

          ${PS ? `<section class="card in-breve blocco" id="in-parole" aria-labelledby="h-parole" style="margin-top:0">
            <h2 id="h-parole">In parole semplici</h2>
            <h3>Il problema</h3>
            <p class="testo-lettura">${esc(PS.problema)} ${badge(fonteProb ? "verificato" : "verificare", fonteProb ? piano(fonteProb) : "La fonte non è indicata nel testo della scheda.")}</p>
            <h3>Che cosa proponiamo</h3>
            <p class="testo-lettura">${esc(PS.proposta)}</p>
            ${m ? "" : `<p class="nota">Questa proposta oggi non è nel programma di riferimento: è un'idea studiata, ma messa da parte.</p>`}
          </section>` : ""}
          <section class="card bilancio blocco" id="bilancio" aria-labelledby="h-bilancio" style="margin-top:${PS ? "16px" : "0"}">
            <h2 id="h-bilancio">Il bilancio in breve</h2>
            <dl>${B.map(([ic, t, v]) => `<div${PS && t === "Che cosa cambia" ? ' class="t-completa"' : ""}><dt>${icona(ic)}${t}</dt><dd>${v}</dd></div>`).join("")}</dl>
            <p class="nota">Riassunto delle sezioni qui sotto: obiettivi e «chi» dalla lettura ragionata, effetti sui valori dai tre valutatori, costo dal programma di riferimento ${badge("stima", STIMA)}.</p>
          </section>

          <section class="card in-breve blocco" id="in-breve" aria-labelledby="h-breve">
            <h2 id="h-breve" class="vh">In breve</h2>
            <h3>Il problema in un dato</h3>
            ${grande ? `<p class="dato-grande">${esc(grande)}</p>` : ""}
            <p class="testo-lettura">${esc(piano(problema))} ${badge(fonteProb ? "verificato" : "verificare", fonteProb ? piano(fonteProb) : "La fonte non è indicata nel testo della scheda.")}</p>
            <h3>La soluzione</h3>
            <p class="testo-lettura">${esc(piano(soluzione)) || esc(titoloLungo || "")}</p>
            <h3>Costo e chi paga</h3>
            <p>${m ? `<strong>${euro(m.costo)} l'anno</strong> nella versione ${esc(versione(m.variante))}` : `Costo pieno ${euro(p.costo_pieno)} l'anno; non inclusa nel programma di riferimento`} ${badge("stima", STIMA)}</p>
            <h3>Il governo ombra</h3>
            ${dec ? `${bannerSim("piccolo")}<p>${chip(esitoDec)} in versione ${esc(versione(dec.variante))} nella seduta <a href="${linkSeduta(seduta.id)}">«${due(titoloSedutaS(seduta.id), seduta.titolo)}»</a> (${dataBreve(seduta.data)}).</p>
              ${diversa ? `<p class="nota"><strong>Attenzione, sono due versioni diverse:</strong> ${diversa}</p>` : ""}
              ${deroga ? `<p class="nota">${codici(esc(piano(deroga.testo)))}</p>` : ""}
              ${mandati.length ? `<p>${mandati.map((x) => `Mandato <strong class="mono">${x.id}</strong> entro il ${dataBreve(x.scadenza)}`).join(" · ")}</p>` : ""}`
              : `<p class="nota">Non ancora all'ordine del giorno del Consiglio.</p>`}
          </section>

          ${q4 ? sezioneQuattro(q4) : ""}

          <section class="blocco" id="valori" aria-labelledby="h-valori">
            <h2 id="h-valori">Effetto sui 10 valori <small>mediana dei tre valutatori AI, media di breve, medio e lungo periodo, da −3 a +3</small></h2>
            ${medie.length ? `<div class="valori" role="img" aria-label="Effetto sui valori: ${nonZero.map((x) => `${x.nome} ${x.m > 0 ? "più" : "meno"} ${nf(Math.abs(x.m), 1)}`).join("; ")}${zero.length ? `; ${zero.length} valori a zero` : ""}.">
                <span aria-hidden="true"></span><div class="asse-testa" aria-hidden="true"><span>−3 peggiora</span><span>0</span><span>migliora +3</span></div><span aria-hidden="true"></span>
                ${nonZero.map((x) => `<span>${esc(x.nome)}</span><div class="traccia" title="breve, medio, lungo: ${p.punteggi[D.valori.findIndex((v) => v.id === x.id)].join(", ")}"><span class="${x.m >= 0 ? "pos" : "neg"}" style="width:${Math.abs(x.m) / 3 * 50}%"></span></div><span class="num">${x.m > 0 ? "+" : "−"}${nf(Math.abs(x.m), 1)}</span>`).join("")}
                ${zero.length ? `<p class="zero">A zero: ${zero.map((x) => esc(x.nome)).join(", ")}.</p>` : ""}
              </div>
              <p class="nota">Prima metà della classifica nel ${Math.round(p.p_prima_meta * 100)}% delle combinazioni di pesi; posizione tra ${p.rango[0]}ª e ${p.rango[1]}ª.${p.trainanti ? ` Sale se si dà più peso a: ${esc(p.trainanti)}.` : ""} <a href="#/programma/valori">Prova i tuoi pesi</a></p>`
              : vuoto("Il panel non ha ancora valutato questa proposta.")}
          </section>

          ${sezioneLenti(p.id)}

          <section class="blocco" id="varianti" aria-labelledby="h-varianti">
            <h2 id="h-varianti">Le versioni a confronto <small>quanto si fa, quanto costa, che cosa si ottiene · costi: stime GovernAI</small></h2>
            <p class="nota">Ogni versione dà una parte dell'effetto della versione piena: i valutatori giudicano la proposta, il motore moltiplica il giudizio per la «dose» della versione.</p>
            ${tabellaVarianti(p, m, medie)}
          </section>

          <section class="blocco" id="controlli" aria-labelledby="h-controlli">
            <h2 id="h-controlli">Controlli <small>fiscale, costituzionale, europeo</small></h2>
            ${giur.length ? `<div class="card" style="padding-top:4px;padding-bottom:4px">${giur.map((r) => `<details class="controllo">
                <summary><span class="ambito">${esc(AMBITO[r.ambito] || r.ambito)}${r.tipo === "variante" ? ` · versione ${esc(versione(r.id.split(":")[1] || ""))}` : ""}<small>${esc(String(r.norme).slice(0, 90))}${String(r.norme).length > 90 ? "…" : ""}</small></span>${chip(ESITO_GIUR[r.esito] || ["", "circle-dashed", r.esito])}<span class="freccia">${icona("chevron-down")}</span></summary>
                <div class="corpo"><p><strong>Norme:</strong> ${esc(r.norme)}</p><p>${esc(r.motivazione)}</p>${r.condizioni ? `<p><strong>Condizioni:</strong> ${esc(r.condizioni)}</p>` : ""}
                  <p>${String(r.fonti || "").split(/[\s;,]+/).filter((u) => /^https?:/.test(u)).map((u, i) => ext(u, `Fonte ${i + 1}`)).join(" · ")}</p></div></details>`).join("")}</div>`
              : `<p>${chip(["", "circle-dashed", "Non valutato"])} La verifica giuridica non è ancora disponibile.</p>`}
            ${scadenze.map((s) => `<div class="avviso ${s.pr === "critica" ? "critico" : "attenzione"}" style="margin-top:12px"><div class="avviso-titolo">${icona("calendar")}Scadenza europea collegata: ${dataBreve(s.data)}</div><p>${esc(s.breve)} · ${ext(s.url, esc(s.atto))} · ${esc(statoUE(s.stato)[2])}</p></div>`).join("")}
          </section>

          <section class="blocco" id="obiettivi" aria-labelledby="h-obiettivi">
            <h2 id="h-obiettivi">Obiettivi misurabili</h2>
            ${obiettivi.length ? tabellaObiettivi(obiettivi, false) : vuoto("Obiettivi non ancora definiti per questa proposta.")}
          </section>

          <section class="blocco" id="governo" aria-labelledby="h-governo">
            <h2 id="h-governo">Che cosa ha deciso il governo ombra</h2>
            ${dec ? `${bannerSim()}<div class="card decisione"><p class="etichetta">${dataBreve(seduta.data)} · ${esc(seduta.tipo)}</p>
                <div class="testa">${misuratore(DOSE[dec.variante] != null ? dec.variante : null)}${chip(ESITO_DEC[dec.esito] || ["", "circle-dashed", dec.esito])}<span class="nota">Regola: ${esc(dec.regola)}</span></div>
                <p class="motivo">${codici(esc(piano(dec.motivo)))}</p>
                ${deroga ? `<div class="deroga" style="margin-top:12px"><p class="etichetta">Deroga dall'esito del motore</p>${codici(esc(piano(deroga.testo)))}</div>` : ""}
                <p><a href="${linkSeduta(seduta.id)}">Apri il verbale della seduta ${icona("arrow-right")}</a></p></div>
                ${mandati.map((x) => `<div class="avviso" style="margin-top:12px"><div class="avviso-titolo">${icona("clipboard-check")}Mandato ${x.id} · entro il ${dataBreve(x.scadenza)}</div><p>${codici(esc(x.compito))}</p></div>`).join("")}`
              : vuoto("Non ancora all'ordine del giorno del Consiglio.")}
          </section>

          <section class="blocco" id="testo" aria-labelledby="h-testo">
            <h2 id="h-testo" class="vh">Testo completo</h2>
            <details class="richiudibile" data-md="scheda"><summary>${icona("scroll-text")}Testo completo <span class="conta">articolato normativo, cronoprogramma, indicatori</span><span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo md"></div></details>
          </section>
          <section class="blocco" id="fonti" aria-labelledby="h-fonti" style="margin-top:12px">
            <h2 id="h-fonti" class="vh">Fonti e metodo</h2>
            <details class="richiudibile"><summary>${icona("book-open")}Fonti e metodo<span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo">
              <p>Punteggi assegnati da ${D.valutatori.length} valutatori AI, distinti dagli agenti che hanno scritto le proposte; non sono persone, ed è un limite dichiarato. Classe calcolata provando migliaia di combinazioni di pesi tra i 10 valori.</p>
              <p>Costi: stime GovernAI, non certificate dalla Ragioneria generale dello Stato.</p>
              <p>Dati ${del_(D.generato)} · anello n. ${D.integrita.ultimi[0].n} della catena di integrità · impronta <span class="impronta">${esc(D.integrita.ultimi[0].hash)}</span></p></div></details>
          </section>
          ${collegati.length ? `<section class="blocco"><h2>Collegato a</h2><ul class="mandati">${collegati.join("")}</ul></section>` : ""}
          ${C ? C.sezione("proposta:" + id) : ""}
          <div class="azioni" style="margin-top:24px">${azioniCondividi()}</div>
        </article>
        ${indiceLaterale(voci, azioniCondividi())}
      </div>`;
  }

  // stato degli obiettivi in parole semplici (apprendimento/valuta.py: «in osservazione» = seguito sui dati ufficiali
  // finché la misura non è in vigore; «manuale» = nessuna serie ufficiale, si misura a mano)
  const STATO = { raggiunto: ["favorevole", "circle-check", "Raggiunto"], "in linea": ["info", "trending-up", "In linea"], "in ritardo": ["attenzione", "circle-alert", "In ritardo"], peggiorato: ["alto", "trending-down", "Peggiorato"], "in osservazione": ["", "eye", "Seguito sui dati ufficiali"], manuale: ["", "pencil-ruler", "Senza dato ufficiale: si misura a mano"] };
  function tabellaObiettivi(lista, conProposta) {
    return `<div class="tabella-box"><table class="tabella a-card"><thead><tr>${conProposta ? "<th>Proposta</th>" : ""}<th>Obiettivo</th><th class="num">Base</th><th class="num">Ultimo</th><th class="num">Traguardo</th><th>Stato</th></tr></thead><tbody>
      ${lista.map((o) => `<tr>${conProposta ? `<td class="principale"><a href="${linkP(o.proposta)}">${proposta(o.proposta) ? nomeP(proposta(o.proposta), true) : esc(o.proposta)}</a> <span class="codice">${esc(o.proposta)}</span></td>` : ""}<td ${conProposta ? 'data-etichetta="Obiettivo"' : 'class="principale"'}>${due((TS.obiettivi || {})[o.id], o.nome)} <span class="nota">${esc(o.unita || "")}</span></td><td class="num" data-etichetta="Base">${nf(o.base, 1)}${o.periodo_base ? ` <span class="nota">(${esc(o.periodo_base)})</span>` : ""}</td><td class="num" data-etichetta="Ultimo">${nf(o.ultimo, 1)}${o.periodo ? ` <span class="nota">(${esc(periodoBreve(o.periodo))})</span>` : ""}</td><td class="num" data-etichetta="Traguardo">${nf(o.obiettivo, 1)}</td>
        <td data-etichetta="Stato">${chip(STATO[o.stato] || ["", "circle-dashed", o.stato])}</td></tr>`).join("")}</tbody></table></div>`;
  }

  // «Come si paga» in breve: quanto vale, da dove arriva, chi paga di più
  function riassuntoCoperture(attive) {
    const att = D.coperture.filter((c) => attive.has(c.misura_id));
    const tot = att.reduce((a, c) => a + (c.gettito_min || 0), 0);
    const perFondo = {};
    att.forEach((c) => { perFondo[c.fondo_id] = (perFondo[c.fondo_id] || 0) + (c.gettito_min || 0); });
    const nomi = (MOT && MOT.nomi_fondi) || {};
    const fondi = Object.entries(perFondo).sort((a, b) => b[1] - a[1]).slice(0, 4);
    const grandi = att.slice().sort((a, b) => (b.gettito_min || 0) - (a.gettito_min || 0)).slice(0, 5);
    const nomeC = (c) => { let t = String(c.descrizione || "").split(/:\s/)[0].replace(/\s*\([^)]*\)/g, "").trim(); return t.length > 110 ? t.slice(0, t.lastIndexOf(" ", 107)) + "…" : t; };
    return `<section class="card blocco riassunto-coperture" aria-labelledby="h-rc"><h2 id="h-rc">In breve</h2>
      <ul class="elenco-punti">
        <li>Le ${att.length} coperture attive valgono almeno <strong>${nf(tot, 1)} mld l'anno</strong> ${badge("stima", STIMA)}, ognuna contata una sola volta. Le altre ${D.coperture.length - att.length} restano pronte per i programmi più ampi.</li>
        <li><strong>Da dove arrivano:</strong> ${fondi.map(([f, v]) => `${esc(NOMI_FONDI_CORTI[f] || nomi[f] || f)} ${nf(v, 1)} mld`).join(" · ")}.</li>
        <li><strong>Le cinque più grandi:</strong></li>
      </ul>
      <ol class="elenco-punti">${grandi.map((c) => `<li>${esc(nomeC(c))} <span class="nota">(${nf(c.gettito_min, 2)}–${nf(c.gettito_max, 2)} mld · paga: ${esc(String(c.chi_paga || "").split(/[;(]/)[0].trim())})</span></li>`).join("")}</ol>
      <p class="nota">Chi paga di più e chi di meno, per reddito: <a href="#/programma/equita">Equità, capitolo «Chi paga»</a> · confronto tra lavoro, capitale e rendite: <a href="#/programma/chi-paga">Chi paga davvero</a>.</p></section>`;
  }
  function coperture() {
    const base = new Set(scenario("base").coperture), comp = new Set(scenario("completo").coperture), mom = new Set(rif.coperture);
    const fondi = [...new Set(D.coperture.map((c) => c.fondo_id))].sort();
    const tot = (set) => D.coperture.filter((c) => set.has(c.misura_id)).reduce((a, c) => a + (c.gettito_min || 0), 0);
    // caselle con + e − dentro: il giudizio si legge anche senza distinguere i colori
    const punti = (c) => `<span class="punti" role="img" aria-label="${D.valori.map((v) => v.nome + " " + (c[v.id] > 0 ? "+" : "") + c[v.id]).join(", ")}">${D.valori.map((v) => `<span class="${c[v.id] > 0 ? "p" : c[v.id] < 0 ? "n" : ""}" aria-hidden="true">${c[v.id] > 0 ? "+" : c[v.id] < 0 ? "−" : ""}</span>`).join("")}</span>`;
    return `${schedeProgramma("coperture")}
      <p class="risposta">Il programma si finanzia con ${D.coperture.length} coperture concrete: un registro unico impedisce di contare due volte gli stessi soldi. Nel programma di riferimento ne sono attive ${mom.size}.</p>
      ${riassuntoCoperture(mom)}
      <h2 class="sezione">I sei programmi a confronto</h2>
      <div class="griglia g2 g4-d">${D.scenari.map((s) => `<div class="card kpi"><p class="etichetta">${esc(s.nome)}</p><p class="numero">${nf(s.spesa, 1)}<small>mld/anno</small></p><p class="nota">${s.id === RIF_ID ? "<strong>riferimento</strong> · " : ""}${s.coperture.length} coperture · deficit ${s.deficit > 0 ? nf(s.deficit, 1) + " mld" : "zero"}</p></div>`).join("")}</div>
      <div class="card" style="margin-top:16px">${barreSoldi(D.scenari)}<details class="leggi"><summary>Il dettaglio in parole</summary><ul>${D.scenari.map((x) => `<li class="nota"><strong>${esc(x.nome)}:</strong> ${fontiSoldi(x)}</li>`).join("")}</ul></details></div>
      <p style="margin-top:12px">${badge("stima", STIMA)} <span class="nota">Gettito minimo delle coperture: programma base ${nf(tot(base))} mld, completo ${nf(tot(comp))} mld.</span></p>
      <details class="richiudibile sezione" id="c-tutte"><summary>${icona("table")}Tutte le ${D.coperture.length} coperture, con ricerca e filtri<span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo">
      <form class="filtri-barra" role="search" onsubmit="return false">
        <label class="campo largo">Cerca<input type="search" id="c-cerca" placeholder="es. gasolio, IVA, tabacco"></label>
        <label class="campo">Fondo<select id="c-fondo"><option value="">Tutti i fondi</option>${fondi.map((f) => `<option>${esc(f)}</option>`).join("")}</select></label>
        <label class="campo">Livello<select id="c-livello"><option value="">Tutti</option><option value="1">1 · basso costo sociale</option><option value="2">2 · strutturali</option></select></label>
      </form>
      <div class="tabella-box"><table class="tabella a-card"><thead><tr><th>Copertura</th><th>Fondo</th><th class="num">Gettito min–max</th><th>Chi paga</th><th>Effetto sui valori</th><th>Nel riferimento</th></tr></thead>
        <tbody id="c-corpo">${D.coperture.map((c) => `<tr data-testo="${esc((c.misura_id + " " + c.descrizione + " " + c.chi_paga).toLowerCase())}" data-fondo="${esc(c.fondo_id)}" data-livello="${c.livello ?? 1}">
          <td class="principale"><span class="mono nota">${esc(c.misura_id)} · livello ${c.livello ?? 1}</span><br>${esc(c.descrizione)}</td><td data-etichetta="Fondo">${esc(c.fondo_id)}</td>
          <td class="num" data-etichetta="Gettito min–max">${nf(c.gettito_min)}–${nf(c.gettito_max)} mld</td><td data-etichetta="Chi paga">${esc(c.chi_paga)}</td>
          <td data-etichetta="Valori">${punti(c)}</td><td data-etichetta="Nel riferimento">${mom.has(c.misura_id) ? chip(["info", "check", "Attiva"]) : "—"}</td></tr>`).join("")}</tbody></table></div></div></details>`;
  }

  // ---------- Proponi un programma ----------
  // Stesse regole dell'ottimizzatore (programma/ottimizza.py): un vincolo per le risorse generali, uno per ogni
  // fondo vincolato, coperture legate, linee rosse automatiche. I conti anno per anno li fa la validazione completa.
  const MOT = D.motore || { prelievi: {}, capienze: {}, generali: [], fuori_bilancio: [], legami: {}, linee_rosse: {}, nomi_fondi: {} };
  const VLET = { PIENA: "P", ESSENZIALE: "E", PILOTA: "T", ZERO: "Z" }, LETV = { P: "PIENA", E: "ESSENZIALE", T: "PILOTA", Z: "ZERO" };
  const PP = { nome: "", m: {}, c: new Set() };
  // codice compatto e leggibile: n=nome&m=01-P1.E,02-C2.P&c=AS01,SF06 (P piena, E essenziale, T prova, Z solo regole)
  const ppCodice = () => (PP.nome ? "n=" + encodeURIComponent(PP.nome) + "&" : "") +
    "m=" + Object.entries(PP.m).sort().map(([p, v]) => p + "." + VLET[v]).join(",") + "&c=" + [...PP.c].sort().join(",");
  const ppLink = () => location.href.split("#")[0] + "#/programma/proponi?" + ppCodice();
  function ppCarica(params) {
    PP.m = {}; PP.c = new Set(); PP.nome = params.get("n") || "";
    const da = params.get("da");
    const sc = da ? D.scenari.find((s) => s.id === da) : null;
    if (sc) { Object.entries(sc.misure).forEach(([p, x]) => { PP.m[p] = x.variante; }); (sc.coperture || []).forEach((c) => PP.c.add(c)); return; }
    (params.get("m") || "").split(",").filter(Boolean).forEach((t) => { const [p, l] = t.split("."); if (proposta(p) && LETV[l]) PP.m[p] = LETV[l]; });
    (params.get("c") || "").split(",").filter(Boolean).forEach((c) => { if (D.coperture.some((x) => x.misura_id === c)) PP.c.add(c); });
  }
  function ppConti(misure, cop) {
    const G = new Set(MOT.generali), FB = new Set(MOT.fuori_bilancio), spesa = {}, gett = {};
    let totale = 0, tariffe = 0;
    Object.entries(misure).forEach(([p, v]) => Object.entries(MOT.prelievi[p + ":" + v] || {}).forEach(([f, x]) => { spesa[f] = (spesa[f] || 0) + x; totale += x; if (FB.has(f)) tariffe += x; }));
    const cs = D.coperture.filter((c) => cop.has(c.misura_id));
    cs.forEach((c) => { const f = String(c.fondo_id).toUpperCase().trim(); gett[f] = (gett[f] || 0) + (+c.gettito_min || 0); });
    const somma = (o, filtro) => Object.entries(o).filter(([f]) => filtro(f)).reduce((a, [, x]) => a + x, 0);
    const gen = { spesa: somma(spesa, (f) => G.has(f)), gettito: somma(gett, (f) => G.has(f)) };
    const vincolati = Object.keys(spesa).filter((f) => !G.has(f) && !FB.has(f)).map((f) => ({ f, spesa: spesa[f], disp: (MOT.capienze[f] || 0) + (gett[f] || 0) }));
    const avvisi = [];
    if (gen.spesa > gen.gettito + 1e-6) avvisi.push(`Mancano ${nf(gen.spesa - gen.gettito)} mld di coperture sulle risorse generali: così il programma fa deficit.`);
    vincolati.filter((x) => x.spesa > x.disp + 1e-6).forEach((x) => avvisi.push(`Il fondo «${MOT.nomi_fondi[x.f] || x.f}» non basta: servono ${nf(x.spesa)} mld, ce ne sono ${nf(x.disp)}${D.coperture.some((c) => String(c.fondo_id).toUpperCase() === x.f) ? ". Attiva le coperture di questo fondo o scegli una versione più leggera" : ""}.`));
    Object.entries(misure).forEach(([p, v]) => { const m = MOT.linee_rosse[p + ":" + v] || MOT.linee_rosse[p]; if (m) avvisi.push(`Linea rossa: ${proposta(p) ? nomeT(proposta(p)) : p} (${(NOME_V[v] || v).toLowerCase()}), ${m}.`); });
    cs.forEach((c) => { const m = MOT.linee_rosse[c.misura_id]; if (m) avvisi.push(`Linea rossa: copertura ${c.misura_id}, ${m}.`); });
    Object.entries(MOT.legami).forEach(([c, ok]) => {
      if (cop.has(c) && !ok.some((k) => { const [p, v] = k.split(":"); return misure[p] === v; }))
        avvisi.push(`La copertura ${c} si può usare solo insieme a ${[...new Set(ok.map((k) => (proposta(k.split(":")[0]) ? nomeT(proposta(k.split(":")[0])) : k.split(":")[0])))].join(", ")} (${ok.map((k) => (NOME_V[k.split(":")[1]] || "").toLowerCase()).join(" o ")}).`);
    });
    // profilo sui valori: punteggio mediano del panel (media dei tre orizzonti) × intensità della variante, più i valori delle coperture
    const val = D.valori.map((vv, j) => {
      let s = 0;
      Object.entries(misure).forEach(([p, v]) => { const pr = proposta(p), va = pr && pr.varianti.find((x) => x.variante === v); if (pr && pr.punteggi && va) s += (pr.punteggi[j].reduce((a, b) => a + b, 0) / 3) * (+va.intensita || 0); });
      cs.forEach((c) => { s += +c[vv.id] || 0; });
      return s;
    });
    const regressive = cs.filter((c) => (+c.EQU || 0) < 0).reduce((a, c) => a + (+c.gettito_min || 0), 0);
    return { totale, tariffe, gen, vincolati, avvisi, val, regressive, gettitoTot: cs.reduce((a, c) => a + (+c.gettito_min || 0), 0), n: Object.keys(misure).length, nc: cs.length };
  }
  const NOMI_FONDI_CORTI = { SAD: "Sussidi dannosi per l'ambiente", SPESE_FISCALI: "Agevolazioni fiscali", ACCISE_SALUTE: "Accise sulla salute", RIORDINO_BONUS: "Riordino dei bonus", RIALLOCAZIONE: "Risparmi di spesa", PENSIONI: "Pensioni", TASSA_SOGGIORNO: "Tassa di soggiorno" };
  function proponi(params) {
    ppCarica(params);
    const rif = D.scenari.find((s) => s.id === "intermedio") || D.scenari[0];
    const perArea = Object.entries(D.aree).map(([a, nome]) => [a, nome, D.proposte.filter((p) => p.area === a)]);
    const fondi = [...new Set(D.coperture.map((c) => String(c.fondo_id).toUpperCase()))];
    return `${schedeProgramma("proponi")}
      <p class="risposta">Componi il tuo programma con le stesse regole del nostro: scegli le misure e la loro versione, poi le coperture con cui pagarle. La pagina controlla subito se i conti tornano senza deficit, se tocchi una linea rossa e che effetto ha sui 10 valori. Si usano solo le ${D.coperture.length} coperture verificate: una copertura nuova si propone a parte e passa dallo stesso esame.</p>
      ${(D.proposte_validate || []).length ? `<details class="pp-gruppo pp-validati"><summary>Programmi già validati (${D.proposte_validate.length})</summary><ul class="pp-lista">${D.proposte_validate.slice().reverse().map((e) => `<li><span class="pp-nome"><strong>${esc(e.nome)}</strong> <span class="nota">${esc(dataBreve(e.data))} · ${e.misure} misure · ${nf(e.spesa)} mld · ${e.esito === "valido" ? "conti in ordine" : "da sistemare"} · regge sui valori in ${Math.round(e.robustezza * 100)} casi su 100 rispetto all'intermedio</span></span><span><a class="btn s" href="#/programma/proponi?${esc(e.codice)}">Apri</a> ${ext(repo + "/blob/main/proposte/" + encodeURIComponent(e.file), "Rapporto")}</span></li>`).join("")}</ul></details>` : ""}
      <div class="pp" id="pp-app" data-rif="${esc(rif.id)}">
        <div class="pp-scelte">
          <div class="card pp-avvio">
            <label for="pp-nome">Nome del programma</label><input id="pp-nome" type="text" maxlength="80" placeholder="Per esempio: più scuola e più treni" value="${esc(PP.nome)}">
            <label for="pp-da">Parti da</label>
            <select id="pp-da"><option value="">Scegli un punto di partenza</option><option value="vuoto">Un programma vuoto</option>${D.scenari.map((s) => `<option value="${esc(s.id)}">${esc(s.nome)} (${nf(s.spesa, 1)} mld)</option>`).join("")}</select>
            <label for="pp-cerca">Cerca tra misure e coperture</label><input id="pp-cerca" type="search" placeholder="scuola, treni, pensioni, IMU…">
          </div>
          <h2 class="pp-titolo">${icona("list-checks")}Le misure</h2>
          ${perArea.map(([a, nome, ps]) => `<details class="pp-gruppo"><summary>${esc(nome)} <span class="nota" data-conta-area="${a}"></span></summary><ul class="pp-lista">${ps.map((p) => `<li data-testo="${esc((p.id + " " + p.titolo).toLowerCase())}"><span class="pp-nome"><a href="${linkP(p.id)}" title="${esc(p.id)}">${nomeP(p)}</a>${p.classe === "robusta" ? " " + chipClasse("robusta") : ""}</span>
              <select data-pp-misura="${esc(p.id)}" aria-label="Versione di ${esc(nomeT(p))}"><option value="">Non inclusa</option>${p.varianti.map((v) => `<option value="${esc(v.variante)}">${NOME_V[v.variante] || esc(v.variante)} · ${nf(v.costo)} mld${MOT.linee_rosse[p.id + ":" + v.variante] ? " · linea rossa" : ""}</option>`).join("")}</select></li>`).join("")}</ul></details>`).join("")}
          <h2 class="pp-titolo">${icona("coins")}Le coperture</h2>
          ${fondi.map((f) => `<details class="pp-gruppo"><summary>${esc(NOMI_FONDI_CORTI[f] || MOT.nomi_fondi[f] || f)} <span class="nota" data-conta-fondo="${esc(f)}"></span></summary><ul class="pp-lista">${D.coperture.filter((c) => String(c.fondo_id).toUpperCase() === f).map((c) => `<li data-testo="${esc((c.misura_id + " " + c.descrizione + " " + (c.chi_paga || "")).toLowerCase())}"><label class="pp-cop"><input type="checkbox" data-pp-cop="${esc(c.misura_id)}"><span><span class="pp-desc">${esc(c.descrizione)}</span><span class="nota">${esc(c.misura_id)} · ${nf(c.gettito_min)}–${nf(c.gettito_max)} mld · paga: ${esc(c.chi_paga || "—")}${(+c.EQU || 0) < 0 ? " · pesa di più su chi ha meno" : ""}${MOT.linee_rosse[c.misura_id] ? " · linea rossa" : ""}</span></span></label></li>`).join("")}</ul></details>`).join("")}
        </div>
        <aside class="card pp-esito" aria-live="polite"><div id="pp-esito"></div></aside>
      </div>`;
  }
  function ppEsito() {
    const k = ppConti(PP.m, PP.c), rif = D.scenari.find((s) => s.id === $("#pp-app").dataset.rif);
    const kr = ppConti(Object.fromEntries(Object.entries(rif.misure).map(([p, x]) => [p, x.variante])), new Set(rif.coperture || []));
    const ok = !k.avvisi.length && k.n > 0, manca = k.gen.spesa > k.gen.gettito + 1e-6;
    const max = Math.max(...k.val.map(Math.abs), ...kr.val.map(Math.abs), 1);
    const barra = (x, cls) => `<span class="pp-b ${cls}${x < 0 ? " neg" : ""}" style="width:${(Math.abs(x) / max * 50).toFixed(1)}%"></span>`;
    const corpo = `Nome: ${PP.nome || "Senza nome"}\n\nLink: ${ppLink()}\n\nMisure: ${k.n}, spesa a regime ${nf(k.totale)} mld. Coperture: ${k.nc}, ${nf(k.gettitoTot)} mld.\n\nPerché propongo questo programma (facoltativo):\n`;
    $("#pp-esito").innerHTML = `
      <h2>${ok ? icona("circle-check") + "I conti tornano" : k.n ? icona("triangle-alert") + "Da sistemare" : icona("circle-dashed") + "Il tuo programma"}</h2>
      <dl class="pp-cifre">
        <div><dt>Misure</dt><dd>${k.n}</dd></div><div><dt>Spesa a regime</dt><dd>${nf(k.totale)} mld</dd></div>
        <div><dt>Coperture</dt><dd>${k.nc} · ${nf(k.gettitoTot)} mld</dd></div>
        <div><dt>Risorse generali</dt><dd class="${manca ? "rosso" : "verde"}">${nf(Math.abs(k.gen.gettito - k.gen.spesa))} mld ${manca ? "mancanti" : "di margine"}</dd></div>
      </dl>
      ${k.vincolati.length ? `<p class="nota">Fondi vincolati: ${k.vincolati.map((x) => `${esc(MOT.nomi_fondi[x.f] || x.f)} ${nf(x.spesa)} su ${nf(x.disp)}`).join(" · ")}${k.tariffe ? `. Pagati con tariffe, fuori bilancio: ${nf(k.tariffe)} mld` : ""}.</p>` : ""}
      ${k.avvisi.length ? `<ul class="pp-avvisi">${k.avvisi.map((t) => `<li>${icona("octagon-x")}<span>${esc(t)}</span></li>`).join("")}</ul>` : ""}
      ${k.nc ? `<p class="nota">Coperture che pesano di più su chi ha meno: ${nf(k.regressive)} mld su ${nf(k.gettitoTot)} (${Math.round(k.regressive / (k.gettitoTot || 1) * 100)}%).</p>` : ""}
      <h3>Effetto sui 10 valori</h3><p class="nota">Barra scura: il tuo programma. Barra chiara: il ${esc(rif.nome.toLowerCase())}. Punteggio indicativo dai tre valutatori del panel.</p>
      <ul class="pp-valori">${D.valori.map((v, j) => `<li><span class="pp-v">${esc(v.nome)}</span><span class="pp-asse"><span class="pp-zero"></span>${barra(kr.val[j], "rif")}${barra(k.val[j], "tuo")}</span><span class="num">${nf(k.val[j], 1)}</span></li>`).join("")}</ul>
      <div class="azioni"><button class="btn primario s" type="button" id="pp-copia">${icona("link-2")}Copia il link</button>
        ${ok ? `<a class="btn s" href="${esc(repo + "/issues/new?title=" + encodeURIComponent("[Programma proposto] " + (PP.nome || "Senza nome")) + "&body=" + encodeURIComponent(corpo))}" target="_blank" rel="noopener">${icona("send")}Invia per la validazione</a>` : `<button class="btn s" type="button" disabled>${icona("send")}Invia per la validazione</button>`}</div>
      <p class="nota">${ok ? "La validazione completa rifà i conti anno per anno dal 2027 al 2035 e controlla la robustezza con migliaia di pesi diversi tra i valori. L'esito viene pubblicato accanto agli altri programmi. Per inviare serve un account GitHub gratuito." : k.n ? "Per inviarlo, sistema prima i punti in rosso." : "Scegli almeno una misura."}</p>`;
    icone();
    $("#pp-copia").addEventListener("click", async () => { try { await navigator.clipboard.writeText(ppLink()); $("#pp-copia").innerHTML = icona("check") + "Link copiato"; icone(); } catch (e) { prompt("Copia il link:", ppLink()); } });
    Object.keys(D.aree).forEach((a) => { const n = Object.keys(PP.m).filter((p) => p.startsWith(a + "-")).length; const el = $(`[data-conta-area="${a}"]`); if (el) el.textContent = n ? `· ${n} ${n === 1 ? "scelta" : "scelte"}` : ""; });
    $$("[data-conta-fondo]").forEach((el) => { const n = D.coperture.filter((c) => String(c.fondo_id).toUpperCase() === el.dataset.contaFondo && PP.c.has(c.misura_id)).length; el.textContent = n ? `· ${n} ${n === 1 ? "attiva" : "attive"}` : ""; });
    history.replaceState(null, "", "#/programma/proponi?" + ppCodice());
  }
  function montaProponi() {
    const sincronizza = () => {
      $$("[data-pp-misura]").forEach((s) => { s.value = PP.m[s.dataset.ppMisura] || ""; });
      $$("[data-pp-cop]").forEach((c) => { c.checked = PP.c.has(c.dataset.ppCop); });
      ppEsito();
    };
    $$("[data-pp-misura]").forEach((s) => s.addEventListener("change", () => { if (s.value) PP.m[s.dataset.ppMisura] = s.value; else delete PP.m[s.dataset.ppMisura]; ppEsito(); }));
    $$("[data-pp-cop]").forEach((c) => c.addEventListener("change", () => { if (c.checked) PP.c.add(c.dataset.ppCop); else PP.c.delete(c.dataset.ppCop); ppEsito(); }));
    $("#pp-nome").addEventListener("input", (e) => { PP.nome = e.target.value.trim(); ppEsito(); });
    $("#pp-da").addEventListener("change", (e) => {
      const v = e.target.value; if (!v) return;
      if ((Object.keys(PP.m).length || PP.c.size) && !confirm("Sostituire le scelte fatte finora?")) { e.target.value = ""; return; }
      const nome = $("#pp-nome").value.trim();
      ppCarica(new URLSearchParams(v === "vuoto" ? "" : "da=" + v)); PP.nome = nome; e.target.value = ""; sincronizza();
    });
    $("#pp-cerca").addEventListener("input", (e) => {
      const t = e.target.value.toLowerCase().trim();
      $$(".pp-lista li").forEach((li) => { li.hidden = !!t && !li.dataset.testo.includes(t); });
      $$(".pp-gruppo").forEach((d) => { const vis = [...d.querySelectorAll("li")].some((li) => !li.hidden); d.hidden = !vis; if (t && vis) d.open = true; });
    });
    sincronizza();
  }

  function strategia() {
    const O = D.oceano_blu || {}, F = O.fattori || [];
    const W = 760, H = 320, sx = 40, dx = 130, top = 16, bot = 130, n = F.length;
    const x = (i) => sx + (n > 1 ? i * (W - sx - dx) / (n - 1) : 0), y = (v) => top + (10 - v) * (H - top - bot) / 10;
    const curva = (k, cls) => `<polyline class="sc-l ${cls}" points="${F.map((f, i) => `${x(i).toFixed(1)},${y(+f[k] || 0).toFixed(1)}`).join(" ")}"/>${F.map((f, i) => `<circle class="sc-p ${cls}" cx="${x(i).toFixed(1)}" cy="${y(+f[k] || 0).toFixed(1)}" r="4"><title>${esc(f.nome)}: ${f[k]}</title></circle>`).join("")}`;
    return `${schedeProgramma("strategia")}
      <p class="risposta">Dove compete oggi la politica e dove sceglie di stare GovernAI. Analisi con il metodo della strategia oceano blu: non battere gli altri sugli stessi fattori, ma cambiare i fattori.</p>
      ${O.slogan ? `<p class="dato-grande">«${esc(O.slogan)}»</p>` : ""}
      <section class="card"><h2>Il canvas strategico <small>quanto ciascuno investe su ogni fattore, da 0 a 10</small></h2>
        <div class="sc-leg"><span class="gov">Manovra tipica del governo</span><span class="par">Programmi tipici dei partiti</span><span class="gai">GovernAI</span></div>
        <div class="sc-scroll"><svg class="canvas-strategico" viewBox="0 0 ${W} ${H}" role="img" aria-label="Canvas strategico: ${esc(F.map((f) => `${f.nome}: governo ${f.governo}, partiti ${f.partiti}, GovernAI ${f.governai}`).join("; "))}">
          ${[0, 5, 10].map((v) => `<line class="sc-g" x1="${sx}" x2="${W - dx}" y1="${y(v)}" y2="${y(v)}"/><text class="sc-a" x="${sx - 8}" y="${y(v) + 4}" text-anchor="end">${v}</text>`).join("")}
          ${curva("governo", "gov")}${curva("partiti", "par")}${curva("governai", "gai")}
          ${F.map((f, i) => `<text class="sc-x" transform="translate(${x(i).toFixed(1)},${H - bot + 14}) rotate(40)">${esc(f.nome.length > 30 ? f.nome.slice(0, 29) + "…" : f.nome)}</text>`).join("")}
        </svg></div>
        <details><summary>Perché questi punteggi</summary><ul class="elenco">${F.map((f) => `<li><strong>${esc(f.nome)}</strong> (governo ${f.governo}, partiti ${f.partiti}, GovernAI ${f.governai}): ${codici(esc(f.perche || ""))}</li>`).join("")}</ul></details>
      </section>
      ${O.errc ? `<section class="blocco"><h2>Che cosa cambia GovernAI <small>elimina, riduce, aumenta, crea</small></h2>${grigliaErrc(O.errc, "Griglia del programma")}</section>` : ""}
      ${(O.non_clienti || []).length ? `<section class="blocco"><h2>Chi oggi la politica non raggiunge</h2><div class="griglia g3">${O.non_clienti.map((c) => `<div class="card"><p class="etichetta">${esc(c.fascia)}</p><h3>${esc(c.chi)}</h3><p>${codici(esc(c.offerta))}</p></div>`).join("")}</div></section>` : ""}
      <p class="nota">Il rapporto completo, con rischi e punti deboli dichiarati: ${ext(repo + "/blob/main/programma/oceano_blu.md", "programma/oceano_blu.md")}. Ogni proposta ha la sua griglia nella scheda.</p>`;
  }

  // ---------- Dove lo Stato può risparmiare (programma/inefficienze.yaml) ----------
  function risparmiPagina() {
    const P = D.inefficienze || {};
    const M = P.metodi || [];
    if (!M.length) return `${schedeProgramma("risparmi")}${vuoto("Pagina non ancora disponibile.")}`;
    const fileGit = (f) => ext(repo + "/blob/main/" + f, f.split("/").pop());
    return `${schedeProgramma("risparmi")}
      <p class="risposta">${esc(P.in_breve || "")}</p>
      <section class="blocco"><h2>I cinque metodi in una tabella</h2>
        <div class="tabella-scorre"><table class="tabella a-card"><thead><tr><th>Metodo</th><th>Che cosa abbiamo trovato</th><th class="num">Risparmio ipotizzabile</th><th>A chi va</th><th>Nel programma</th></tr></thead>
        <tbody>${M.map((m) => `<tr><td class="principale"><a href="#metodo-${esc(m.id)}">${esc(m.nome)}</a></td><td data-etichetta="Trovato">${esc(m.numero)}</td><td class="num" data-etichetta="Risparmio"><strong>${esc(m.risparmio)}</strong></td><td data-etichetta="A chi va">${esc(m.chi)}</td><td data-etichetta="Nel programma">${(m.proposte || []).length ? m.proposte.map((id) => `<a href="${linkP(id)}">${esc(id)}</a>`).join(", ") : esc(m.etichetta || "—")}</td></tr>`).join("")}</tbody></table></div>
        ${P.somma ? `<p class="nota">${esc(P.somma)}</p>` : ""}</section>
      ${P.valori ? `<div class="avviso info"><div class="avviso-titolo">${icona("scale")}Prima i valori</div><p>${esc(P.valori)}</p></div>` : ""}
      <section class="blocco"><h2>Metodo per metodo <small>fonte e dati in ogni riquadro</small></h2>
        <div class="griglia g2-d">${M.map((m) => `<article class="card metodo" id="metodo-${esc(m.id)}">
          <h3>${esc(m.nome)}</h3>
          <p class="ai-num">${esc(m.numero)}</p>
          <p><strong>La domanda.</strong> ${esc(m.domanda)}</p>
          <p><strong>Come.</strong> ${esc(m.come)}</p>
          <p><strong>Che cosa abbiamo trovato.</strong> ${esc(m.trovato)}</p>
          <p><strong>Risparmio ipotizzabile:</strong> ${esc(m.risparmio)}. ${esc(m.chi)}</p>
          <p><strong>Nel programma.</strong> ${codici(esc(m.cosa_fa || ""))}</p>
          <p class="nota">Fonte: ${esc(m.fonte)}. Ricerca: ${fileGit(m.ricerca)}. Dati: ${(m.dati || []).map(linkFile).join(" · ")}.</p>
        </article>`).join("")}</div></section>
      <section class="blocco"><h2>La lettura ragionata</h2>
        <div class="quattro">${Q4.map(([k, t, ic]) => `<div class="card q4"><p class="q4-t">${icona(ic)}${t}</p><p>${codici(esc(P[k] || ""))}</p></div>`).join("")}</div>
        ${P.oceano_blu ? `<h3 class="q4-sotto">Che cosa cambia <small>griglia della strategia oceano blu</small></h3>${grigliaErrc(P.oceano_blu, "Elimina, riduce, aumenta, crea")}` : ""}
      </section>
      ${(P.limiti || []).length ? `<div class="avviso"><div class="avviso-titolo">${icona("info")}Limiti da tenere presenti</div><ul>${P.limiti.map((x) => `<li>${esc(x)}</li>`).join("")}</ul></div>` : ""}
      <p class="nota">Testi: ${ext(repo + "/blob/main/programma/inefficienze.yaml", "programma/inefficienze.yaml")}. Ogni calcolo è uno script in <code>dati/script/</code> (09c-09g) che il controllo settimanale rilancia.</p>`;
  }

  // ---------- L'AI come chiave per l'Italia (programma/ai_pagina.yaml) ----------
  function aiPagina() {
    const P = D.ai || {};
    if (!P.in_breve) return `${schedeProgramma("ai")}${vuoto("Pagina non ancora disponibile.")}`;
    const prop = (P.proposte || []).map((id) => proposta(id)).filter(Boolean);
    return `${schedeProgramma("ai")}
      <p class="risposta">${esc(P.in_breve)}</p>
      <section class="blocco"><h2>Da dove partiamo <small>dati ufficiali, fonte in ogni riquadro</small></h2>
        <div class="griglia g3 ai-dati">${(P.dati || []).map((x) => `<div class="card"><p class="ai-num">${esc(x.numero)}</p><p>${esc(x.testo)}</p><p class="nota">${esc(x.fonte)}</p></div>`).join("")}</div></section>
      <section class="card blocco"><h2>Le macchine e le persone</h2><p>${esc(P.tesi || "")}</p></section>
      <section class="blocco"><h2>La lettura ragionata</h2>
        <div class="quattro">${Q4.map(([k, t, ic]) => `<div class="card q4"><p class="q4-t">${icona(ic)}${t}</p><p>${codici(esc(P[k] || ""))}</p></div>`).join("")}</div>
        ${P.oceano_blu ? `<h3 class="q4-sotto">Che cosa cambia <small>griglia della strategia oceano blu</small></h3>${grigliaErrc(P.oceano_blu, "Elimina, riduce, aumenta, crea")}` : ""}
      </section>
      ${P.elusione ? `<section class="blocco"><h2>Contro chi ama aggirare le regole</h2><p>${esc(P.elusione.intro || "")}</p>
        <div class="tabella-scorre"><table class="tabella a-card"><thead><tr><th>Il trucco</th><th>La regola che lo chiude</th></tr></thead>
        <tbody>${(P.elusione.righe || []).map((r) => `<tr><td class="principale">${esc(r.trucco)}</td><td data-etichetta="Regola">${esc(r.regola)}</td></tr>`).join("")}</tbody></table></div></section>` : ""}
      ${P.tasse ? `<section class="blocco"><h2>Quanto si risparmierebbe in tasse <small>stima indicativa, a regime</small></h2><p>${esc(P.tasse.intro || "")}</p>
        <div class="tabella-scorre"><table class="tabella a-card"><thead><tr><th>Scenario</th><th class="num">Posti non sostituiti</th><th class="num">Risparmio lordo</th><th class="num">Taglio delle tasse l'anno</th><th class="num">Per contribuente IRPEF</th><th class="num">Rispetto all'IRPEF</th></tr></thead>
        <tbody>${(P.tasse.righe || []).map((r) => `<tr><td class="principale">${esc(r.scenario)}</td><td class="num" data-etichetta="Posti non sostituiti">${esc(r.posti)}</td><td class="num" data-etichetta="Risparmio lordo">${esc(r.lordo)}</td><td class="num" data-etichetta="Taglio delle tasse"><strong>${esc(r.tasse)}</strong></td><td class="num" data-etichetta="Per contribuente">${esc(r.persona)}</td><td class="num" data-etichetta="Rispetto all'IRPEF">${esc(r.irpef)}</td></tr>`).join("")}</tbody></table></div>
        <details class="pv-metodo"><summary>Le ipotesi del calcolo</summary><ul>${(P.tasse.ipotesi || []).map((x) => `<li>${esc(x)}</li>`).join("")}</ul></details>
        ${P.tasse.riesame ? `<h3>In più, il riesame delle funzioni (09-C12) <small>dopo i suoi tre anni</small></h3><p>${esc(P.tasse.riesame.intro || "")}</p>
        <div class="tabella-scorre"><table class="tabella a-card"><thead><tr><th>Scenario</th><th class="num">Persone ricollocate</th><th class="num">Risparmio netto</th><th class="num">Alle tasse (50%)</th><th class="num">Ai servizi (25%)</th><th class="num">Al debito (25%)</th><th class="num">Per contribuente IRPEF</th></tr></thead>
        <tbody>${(P.tasse.riesame.righe || []).map((r) => `<tr><td class="principale">${esc(r.scenario)}</td><td class="num" data-etichetta="Persone ricollocate">${esc(r.persone)}</td><td class="num" data-etichetta="Risparmio netto">${esc(r.netto)}</td><td class="num" data-etichetta="Alle tasse"><strong>${esc(r.tasse)}</strong></td><td class="num" data-etichetta="Ai servizi">${esc(r.servizi)}</td><td class="num" data-etichetta="Al debito">${esc(r.debito)}</td><td class="num" data-etichetta="Per contribuente">${esc(r.persona)}</td></tr>`).join("")}</tbody></table></div>
        <details class="pv-metodo"><summary>Le ipotesi del calcolo del riesame</summary><ul>${(P.tasse.riesame.ipotesi || []).map((x) => `<li>${esc(x)}</li>`).join("")}</ul></details>` : ""}</section>` : ""}
      ${P.stime ? `<section class="blocco"><h2>Quanti posti ripetitivi si possono risparmiare</h2><p>${esc(P.stime.intro || "")}</p>
        <div class="tabella-scorre"><table class="tabella a-card"><thead><tr><th>Chi lo dice</th><th>Che cosa dice</th></tr></thead>
        <tbody>${(P.stime.righe || []).map((r) => `<tr><td class="principale">${esc(r.chi)}</td><td data-etichetta="Stima">${esc(r.cosa)}</td></tr>`).join("")}</tbody></table></div>
        <p class="nota">Fonti: ${esc(P.stime.fonti || "")}</p></section>` : ""}
      ${prop.length ? `<section class="blocco"><h2>Le proposte <small>${prop.length} nel programma</small></h2>
        <ul class="ai-prop">${prop.map((p) => `<li><a href="${linkP(p.id)}">${nomeP(p)}</a> <span class="codice">${esc(p.id)}</span></li>`).join("")}</ul></section>` : ""}
      ${(P.limiti || []).length ? `<div class="avviso"><div class="avviso-titolo">${icona("info")}Limiti da tenere presenti</div><ul>${P.limiti.map((x) => `<li>${esc(x)}</li>`).join("")}</ul></div>` : ""}
      <p class="nota">Testi e fonti: ${ext(repo + "/blob/main/programma/ai_pagina.yaml", "programma/ai_pagina.yaml")}. Le proposte 09-C11 e 09-C12, con l'articolato e il controllo giuridico, sono nelle loro schede.</p>`;
  }

  // ---------- 50 anni di scelte (cartella storia/) ----------
  const ST = D.storia || { periodi: [], decisioni: [], serie: {} };
  const PAESI = { IT: "Italia", FR: "Francia", DE: "Germania", ES: "Spagna", EA: "Area euro", UE27: "Unione europea", Nord: "Nord", Centro: "Centro", Mezzogiorno: "Mezzogiorno" };
  const GIUDIZIO = { "efficace": ["favorevole", "circle-check", "Efficace"], "efficace in parte": ["info", "circle-dot", "Efficace in parte"], "inefficace": ["attenzione", "circle-minus", "Inefficace"], "effetti negativi": ["critico", "circle-x", "Effetti negativi"], "evidenza insufficiente": ["", "circle-dashed", "Prove insufficienti"] };
  const SERIE_TITOLI = { pil_pro_capite_indice: "Ricchezza prodotta per abitante (1977 = 100)", pil_pro_capite_pps_ue27: "Ricchezza per abitante a parità di potere d'acquisto (UE = 100)", produttivita_oraria_crescita: "Crescita della produttività per ora lavorata (% l'anno)", debito_pil: "Debito pubblico (% del PIL)", saldo_primario_pil: "Saldo primario, al netto degli interessi (% del PIL)", pressione_fiscale_ocse: "Tasse e contributi (% del PIL)", spesa_pubblica_pil: "Spesa pubblica (% del PIL)", occupazione_15_64: "Persone occupate tra 15 e 64 anni (%)", occupazione_femminile_15_64: "Donne occupate tra 15 e 64 anni (%)", disoccupazione_giovanile: "Disoccupazione tra 15 e 24 anni (%)", spread_bund: "Differenza di rendimento con i titoli tedeschi (punti base)", inflazione: "Inflazione (% l'anno)", fecondita: "Figli per donna", emigrazione_cittadini: "Cittadine e cittadini che emigrano (persone l'anno)", laureati_25_34: "Laureate e laureati tra 25 e 34 anni (%)", poverta_assoluta: "Persone in povertà assoluta (%)", divario_nord_sud: "Ricchezza per abitante del Mezzogiorno (% del Centro-Nord)" };
  const periodoDi = (anno) => ST.periodi.find((x) => +anno >= +x.da && +anno <= +x.a);
  function graficoStoria(nome) {
    const S = ST.serie[nome]; if (!S) return vuoto("Serie non disponibile.");
    let dati = Object.entries(S.dati).filter(([k]) => ["IT", "FR", "DE", "ES", "Nord", "Centro", "Mezzogiorno"].includes(k) || (k === "IT"));
    const tutti = dati.flatMap(([, v]) => v.map((x) => x[1])); if (!tutti.length) return vuoto("Serie non disponibile.");
    let lo = Math.min(...tutti), hi = Math.max(...tutti); const marg = (hi - lo) * 0.08 || 1; lo -= marg; hi += marg; if (lo > 0 && lo < (hi - lo) * 0.5) lo = 0;
    const W = 760, H = 300, sx = 46, dx = 14, top = 26, bot = 28, A0 = 1970, A1 = 2025;
    const x = (a) => sx + (a - A0) * (W - sx - dx) / (A1 - A0), y = (v) => top + (hi - v) * (H - top - bot) / (hi - lo);
    const passo = (hi - lo) > 80 ? 20 : (hi - lo) > 30 ? 10 : (hi - lo) > 8 ? 2 : (hi - lo) > 3 ? 1 : 0.5;
    const tacche = []; for (let t = Math.ceil(lo / passo) * passo; t <= hi; t += passo) tacche.push(t);
    const bande = ST.periodi.map((pp, i) => `<rect class="st-banda ${i % 2 ? "b" : "a"}" x="${x(Math.max(+pp.da, A0)).toFixed(1)}" y="${top - 18}" width="${(x(Math.min(+pp.a, A1) + 1) - x(Math.max(+pp.da, A0))).toFixed(1)}" height="${H - bot - top + 18}"/><text class="st-bt" x="${(x(Math.max(+pp.da, A0)) + 4).toFixed(1)}" y="${top - 6}">${pp.da}</text>`).join("");
    const linee = dati.map(([k, v]) => `<polyline class="st-l ${k === "IT" || k === "Mezzogiorno" ? "it" : "alt " + k}" points="${v.filter((q) => q[0] >= A0).map(([a, val]) => `${x(a).toFixed(1)},${y(val).toFixed(1)}`).join(" ")}"><title>${esc(PAESI[k] || k)}</title></polyline>`).join("");
    const ultimi = dati.map(([k, v]) => { const u = v[v.length - 1]; return u ? `<span class="st-leg ${k === "IT" || k === "Mezzogiorno" ? "it" : "alt " + k}">${esc(PAESI[k] || k)} <strong>${nf(u[1], Math.abs(u[1]) >= 100 ? 0 : 1)}</strong> <small>(${u[0]})</small></span>` : ""; }).join("");
    return `<div class="st-legenda">${ultimi}</div>
      <div class="sc-scroll"><svg class="st-grafico" data-serie="${esc(nome)}" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(SERIE_TITOLI[nome] || nome)}, dal 1970 al 2025: ${esc(dati.map(([k, v]) => `${PAESI[k] || k} da ${nf((v[0] || [])[1], 1)} nel ${(v[0] || [])[0]} a ${nf((v[v.length - 1] || [])[1], 1)} nel ${(v[v.length - 1] || [])[0]}`).join("; "))}">
        ${bande}${tacche.map((t) => `<line class="sc-g" x1="${sx}" x2="${W - dx}" y1="${y(t).toFixed(1)}" y2="${y(t).toFixed(1)}"/><text class="sc-a" x="${sx - 6}" y="${(y(t) + 4).toFixed(1)}" text-anchor="end">${nf(t, passo < 1 ? 1 : 0)}</text>`).join("")}
        ${lo < 0 && hi > 0 ? `<line class="st-zero" x1="${sx}" x2="${W - dx}" y1="${y(0).toFixed(1)}" y2="${y(0).toFixed(1)}"/>` : ""}
        ${[1970, 1980, 1990, 2000, 2010, 2020].map((a) => `<text class="sc-a" x="${x(a).toFixed(1)}" y="${H - 8}" text-anchor="middle">${a}</text>`).join("")}
        ${linee}<line class="st-cursore" x1="0" x2="0" y1="${top - 18}" y2="${H - bot}" visibility="hidden"/>
      </svg></div><p class="nota st-valori" aria-live="polite">Passa sul grafico per leggere i valori di un anno.</p>
      <p class="nota">${esc(S.descrizione)} Fonte: ${S.url ? ext(S.url, esc(S.fonte)) : esc(S.fonte)}. Le bande colorate sono i sei periodi.</p>`;
  }
  function storiaVista(params) {
    if (!ST.decisioni.length) return `${schedeDati("storia")}${vuoto("La storia non è ancora disponibile.")}`;
    const pid = params.get("p") || "", P = ST.periodi.find((x) => x.id === pid);
    const serie = ST.serie[params.get("s")] ? params.get("s") : "pil_pro_capite_indice";
    const conta = (lista) => Object.keys(GIUDIZIO).map((g) => [g, lista.filter((d) => d.giudizio === g).length]);
    const decP = P ? ST.decisioni.filter((d) => +d.anno >= +P.da && +d.anno <= +P.a) : ST.decisioni;
    const ambiti = [...new Set(ST.decisioni.map((d) => d.ambito))].sort();
    const q4p = (pp) => `<div class="quattro">${Q4.map(([k, t, ic]) => `<div class="card q4"><p class="q4-t">${icona(ic)}${t}</p><p>${linkDec(esc(pp[k] || ""))}</p></div>`).join("")}</div>`;
    return `${schedeDati("storia")}
      <p class="risposta">Dal 1977 a oggi: ${ST.decisioni.length} decisioni dei governi e i loro effetti misurati, ${Object.keys(ST.serie).length} serie di dati confrontate con Francia, Germania e Spagna. Si giudicano le decisioni, non le persone o i partiti. Le coincidenze tra una decisione e un cambio nei dati sono ipotesi, non prove.</p>
      <nav class="st-periodi" aria-label="Periodi"><a href="#/dati/storia${serie !== "pil_pro_capite_indice" ? "?s=" + serie : ""}" class="st-p ${P ? "" : "attivo"}" ${P ? "" : 'aria-current="page"'}><span class="st-anni">1977-2026</span><span>Tutti i periodi</span></a>${ST.periodi.map((pp) => `<a href="#/dati/storia?p=${esc(pp.id)}${serie !== "pil_pro_capite_indice" ? "&s=" + serie : ""}" class="st-p ${pp.id === pid ? "attivo" : ""}" ${pp.id === pid ? 'aria-current="page"' : ""}><span class="st-anni">${pp.da}-${pp.a}</span><span>${due(sempl("storia", pp.id, "titolo"), pp.titolo)}</span></a>`).join("")}</nav>
      ${P ? `<section class="blocco"><h2>${P.da}-${P.a}: ${due(sempl("storia", P.id, "titolo"), P.titolo)}</h2><p class="testo-lettura">${due(sempl("storia", P.id, "in_breve"), P.in_breve || "")}</p>
          ${(P.dati || []).length ? `<div class="st-dati">${P.dati.map((d) => `<div class="card kpi"><p class="etichetta">${esc(d.etichetta)}</p><p class="st-num">${esc(d.valore)}</p><p class="nota">${esc(String(d.fonte || "").replace(/^([a-z0-9_]+)\s*/, (m, k) => SERIE_TITOLI[k] ? "" : m).replace(/^\((.*)\)$/, "Fonte: $1"))}</p></div>`).join("")}</div>` : ""}
          ${q4p(P)}
          ${P.lezione ? `<div class="avviso" style="margin-top:12px"><div class="avviso-titolo">${icona("lightbulb")}La lezione per oggi</div><p>${sempl("storia", P.id, "lezione") ? `<span class="t-semplice">${esc(sempl("storia", P.id, "lezione"))}</span><span class="t-completa">${linkDec(esc(P.lezione))}</span>` : linkDec(esc(P.lezione))}</p></div>` : ""}
        </section>`
        : `<section class="blocco"><h2>I sei periodi</h2><div class="griglia g3">${ST.periodi.map((pp) => `<a class="card st-card" href="#/dati/storia?p=${esc(pp.id)}"><p class="etichetta">${pp.da}-${pp.a}</p><h3>${due(sempl("storia", pp.id, "titolo"), pp.titolo)}</h3><p>${due(sempl("storia", pp.id, "in_breve"), pp.in_breve || "")}</p></a>`).join("")}</div></section>`}
      <section class="card blocco"><h2>I dati in 50 anni</h2>
        <label for="st-serie" class="vh">Indicatore</label>
        <select id="st-serie" class="st-sel">${Object.keys(ST.serie).map((k) => `<option value="${esc(k)}" ${k === serie ? "selected" : ""}>${esc(SERIE_TITOLI[k] || k)}</option>`).join("")}</select>
        <div id="st-grafico">${graficoStoria(serie)}</div>
      </section>
      <section class="blocco"><h2>Le decisioni${P ? ` del periodo ${P.da}-${P.a}` : ""} <small>${decP.length} · ${conta(decP).filter(([, n]) => n).map(([g, n]) => `${n} ${GIUDIZIO[g][2].toLowerCase()}`).join(" · ")}</small></h2>
        <div class="filtri"><label class="vh" for="st-cerca">Cerca</label><input id="st-cerca" type="search" placeholder="Cerca: pensioni, condono, euro…">
          <label class="vh" for="st-ambito">Ambito</label><select id="st-ambito"><option value="">Tutti gli ambiti</option>${ambiti.map((a) => `<option>${esc(a)}</option>`).join("")}</select>
          <label class="vh" for="st-giudizio">Giudizio</label><select id="st-giudizio"><option value="">Tutti i giudizi</option>${Object.entries(GIUDIZIO).map(([g, c]) => `<option value="${esc(g)}">${esc(c[2])}</option>`).join("")}</select></div>
        <ul class="st-dec" id="st-dec">${decP.map((d) => `<li id="${esc(d.id)}" data-testo="${esc((d.decisione + " " + d.cosa_cambia + " " + d.atto + " " + d.ambito + " " + d.anno).toLowerCase())}" data-ambito="${esc(d.ambito)}" data-giudizio="${esc(d.giudizio)}"><details>
          <summary><span class="st-a">${esc(d.anno)}</span><span class="st-t">${esc(d.decisione)}<small>${esc(d.ambito)} · ${esc(d.atto)}</small></span>${chip(GIUDIZIO[d.giudizio] || ["", "circle-dashed", d.giudizio])}</summary>
          <div class="corpo"><p><strong>Che cosa cambia.</strong> ${esc(d.cosa_cambia)}</p>${d.effetto_conti && d.effetto_conti !== "n.d." ? `<p><strong>Effetto sui conti.</strong> ${esc(d.effetto_conti)}</p>` : ""}
            <p><strong>Effetti misurati.</strong> ${esc(d.effetti_misurati)}</p>
            <p class="nota">Solidità delle prove: ${esc(d.solidita_evidenza)} · ${esc(d.governo_anno)}${d.presidente_consiglio ? ` (presidenza del Consiglio: ${esc(d.presidente_consiglio)})` : ""} · ${esc(d.id)}</p>
            <p class="nota">${String(d.fonti || "").split(" | ").filter(Boolean).map((f, i) => { const u = (f.match(/https?:\/\/\S+/) || [])[0]; return u ? ext(u.replace(/[).,;]+$/, ""), `Fonte ${i + 1}`) : esc(f); }).join(" · ")}</p></div></details></li>`).join("")}</ul>
      </section>
      <p class="nota">File completi: ${ext(repo + "/blob/main/storia/decisioni_1977_2026.md", "catalogo delle decisioni")} · ${ext(repo + "/blob/main/storia/serie_lunghe.md", "serie lunghe")} · ${ext(repo + "/tree/main/storia", "dati e script")}.</p>`;
  }
  const linkDec = (t) => String(t).replace(/\b(D\d{3})\b/g, (m) => ST.decisioni.some((d) => d.id === m) ? `<a href="#/dati/storia?d=${m}" data-dec="${m}">${m}</a>` : m);
  function montaStoria() {
    const filtra = () => { const t = $("#st-cerca").value.toLowerCase().trim(), a = $("#st-ambito").value, g = $("#st-giudizio").value;
      $$("#st-dec li").forEach((li) => { li.hidden = (t && !li.dataset.testo.includes(t)) || (a && li.dataset.ambito !== a) || (g && li.dataset.giudizio !== g); }); };
    ["#st-cerca", "#st-ambito", "#st-giudizio"].forEach((x) => $(x).addEventListener("input", filtra));
    const agganciaGrafico = () => {
      const svg = $(".st-grafico"); if (!svg) return; const nome = svg.dataset.serie, S = ST.serie[nome];
      const cur = $(".st-cursore", svg), out = $(".st-valori");
      svg.addEventListener("mousemove", (e) => {
        const r = svg.getBoundingClientRect(), vb = svg.viewBox.baseVal, px = (e.clientX - r.left) * vb.width / r.width;
        const anno = Math.round(1970 + (px - 46) * (2025 - 1970) / (760 - 46 - 14)); if (anno < 1970 || anno > 2025) return;
        const xx = 46 + (anno - 1970) * (760 - 46 - 14) / 55; cur.setAttribute("x1", xx); cur.setAttribute("x2", xx); cur.setAttribute("visibility", "visible");
        const val = Object.entries(S.dati).map(([k, v]) => { const q = v.find((z) => z[0] === anno); return q && PAESI[k] && !["EA", "UE27"].includes(k) ? `${PAESI[k]} ${nf(q[1], Math.abs(q[1]) >= 100 ? 0 : 1)}` : ""; }).filter(Boolean);
        const pp = periodoDi(anno); out.textContent = `${anno}${pp ? " · " + pp.titolo : ""}: ${val.join(" · ") || "nessun dato"}`;
      });
      svg.addEventListener("mouseleave", () => cur.setAttribute("visibility", "hidden"));
    };
    $("#st-serie").addEventListener("change", (e) => {
      $("#st-grafico").innerHTML = graficoStoria(e.target.value); icone(); agganciaGrafico();
      const q = new URLSearchParams(location.hash.split("?")[1] || ""); q.set("s", e.target.value); q.delete("d"); history.replaceState(null, "", "#/dati/storia?" + q.toString());
    });
    agganciaGrafico();
    const d = new URLSearchParams(location.hash.split("?")[1] || "").get("d");
    if (d && $("#" + d)) { $("#" + d + " details").open = true; $("#" + d).scrollIntoView({ block: "center" }); }
  }

  // ---------- Chi paga davvero (analisi/chi_paga) ----------
  const CP = D.chi_paga || {};
  const LIVELLI = ["25000", "50000", "100000", "300000", "1000000"];
  function barreChiPaga(livello) {
    const righe = (CP.gruppi || []).map((g) => ({ g, v: (g.valori || {})[livello] })).filter((x) => x.v);
    if (!righe.length) return vuoto("Nessun gruppo con dati a questo livello di reddito.");
    righe.sort((a, b) => b.v[0] - a.v[0]);
    return `<ul class="cp-barre">${righe.map(({ g, v }) => `<li class="${esc(g.tipo)}"><span class="cp-nome">${esc(g.etichetta)}</span>
      <span class="cp-asse"><span class="cp-tot" style="width:${Math.min(v[1] || v[0], 70) / 70 * 100}%"></span><span class="cp-imp" style="width:${Math.min(v[0], 70) / 70 * 100}%"></span></span>
      <span class="num"><strong>${nf(v[0], 1)}%</strong>${v[1] && Math.abs(v[1] - v[0]) > 0.05 ? ` <small>${nf(v[1], 1)}% con i contributi</small>` : ""}</span></li>`).join("")}</ul>`;
  }
  // Prima e dopo le scelte del 16/11/2026: parità per le imprese di persone (01-P25 essenziale, con la patrimoniale minima)
  // e dividendi parcheggiati nelle holding (dentro 01-P19 piena). Utile lasciato tutto in impresa.
  function primaDopo() {
    const N = CP.neutralita || []; if (!N.length) return "";
    const RIGHE = [["Socio di SNC (2 soci al 50%)", "ESSENZIALE", "Socio di SNC"], ["Ditta individuale in ordinaria", "ESSENZIALE", "Ditta individuale"], ["Socio di SRL (senza holding)", "PIENA", "Socio di SRL"], ["SRL tramite holding, utili fermi", "PIENA", "SRL tramite holding, utili fermi"], ["SRL tramite holding, utili reinvestiti", "PIENA", "SRL tramite holding, utili reinvestiti"]];
    const LIV = [50000, 100000, 300000, 1000000];
    const cella = (g, v, r) => { const x = N.find((y) => y.gruppo === g && y.variante_proposta === v && +y.reddito_lordo === r && +y.quota_lasciata_in_impresa === 1); if (!x) return "<td>—</td>"; const d = +x.aliquota_imposte_dopo - +x.aliquota_imposte_prima;
      return `<td class="num" data-etichetta="${nf(r, 0)} €">${nf(+x.aliquota_imposte_prima, 1)}% ${Math.abs(d) < 0.05 ? `<span class="nota">invariata</span>` : `→ <strong class="${d < 0 ? "giu" : "su"}">${nf(+x.aliquota_imposte_dopo, 1)}%</strong>`}</td>`; };
    return `<section class="blocco"><h2>Prima e dopo le scelte del programma <small>solo imposte, utile lasciato tutto nell'impresa</small></h2>
      <div class="tabella-scorre"><table class="tabella cp-pd"><thead><tr><th>Forma d'impresa</th>${LIV.map((r) => `<th class="num">${nf(r, 0)} €</th>`).join("")}</tr></thead>
      <tbody>${RIGHE.map(([g, v, et]) => `<tr><td class="principale">${esc(et)}</td>${LIV.map((r) => cella(g, v, r)).join("")}</tr>`).join("")}</tbody></table></div>
      <p class="nota">SNC e ditta individuale: parità con le società (${codici("01-P25")}, versione ridotta, 24% fino a 100.000 € trattenuti per socio), attiva solo insieme alla patrimoniale minima (${codici("01-P24")}). Holding: dividendi della propria società fermi e non reinvestiti oltre la franchigia di 100.000 € l'anno per famiglia (${codici("01-P19")}). Chi preleva tutto non vede cambiamenti. Calcolo: ${ext(repo + "/blob/main/analisi/chi_paga/neutralita.py", "neutralita.py")}.</p></section>`;
  }
  function chiPaga(params) {
    if (!CP.gruppi) return `${schedeProgramma("chi-paga")}${vuoto("Analisi non ancora disponibile.")}`;
    const liv = LIVELLI.includes(params.get("r")) ? params.get("r") : "1000000";
    const pop = (CP.popolazione || []).filter((x) => x.numero && x.numero !== "n.d.");
    return `${schedeProgramma("chi-paga")}
      <p class="risposta">${esc(CP.in_breve || "")}</p>
      <section class="card blocco"><h2>Quante imposte paga lo stesso reddito <small>regole di legge del 2026, aliquota effettiva sul reddito lordo prodotto</small></h2>
        <div class="segmenti" role="group" aria-label="Reddito lordo prodotto">${LIVELLI.map((l) => `<a class="btn s ${l === liv ? "primario" : ""}" href="#/programma/chi-paga?r=${l}" ${l === liv ? 'aria-current="true"' : ""}>${nf(+l, 0)} €</a>`).join("")}</div>
        <div class="cp-leg"><span class="lavoro">Lavoro e pensione</span><span class="impresa">Impresa</span><span class="capitale">Capitale e holding</span><span class="contr">Parte più chiara: contributi, che danno una pensione</span></div>
        ${barreChiPaga(liv)}
        <p class="nota">Ipotesi principali: addizionali regionali e comunali medie, nessuna detrazione per spese, società senza dipendenti. Calcolatore, parametri e fonti: ${ext(repo + "/tree/main/analisi/chi_paga", "analisi/chi_paga")}. Alcuni gruppi non esistono a ogni livello: il forfettario arriva fino a 85.000 € di ricavi.</p>
      </section>
      <section class="blocco"><h2>La lettura ragionata</h2>
        <div class="quattro">${Q4.map(([k, t, ic]) => `<div class="card q4"><p class="q4-t">${icona(ic)}${t}</p><p>${codici(esc(CP[k] || ""))}</p></div>`).join("")}</div>
        ${CP.oceano_blu ? `<h3 class="q4-sotto">Che cosa vogliamo cambiare <small>griglia della strategia oceano blu</small></h3>${grigliaErrc(CP.oceano_blu, "Elimina, riduce, aumenta, crea")}` : ""}
      </section>
      ${CP.evasione ? `<div class="avviso attenzione"><div class="avviso-titolo">${icona("scale")}Il dato scomodo, detto con equilibrio</div><p>${codici(esc(CP.evasione))}</p></div>` : ""}
      ${pop.length ? `<section class="blocco"><h2>Chi c'è in ogni gruppo <small>dichiarazioni 2024, Ministero dell'economia</small></h2>
        <div class="tabella-scorre"><table class="tabella"><thead><tr><th>Gruppo</th><th class="num">Persone</th><th class="num">Reddito medio dichiarato</th><th class="num">Imposta media</th><th class="num">Quota dell'IRPEF</th></tr></thead>
        <tbody>${pop.map((x) => `<tr><td class="principale">${esc(x.gruppo)}</td><td class="num" data-etichetta="Persone">${/^\d+$/.test(x.numero) ? nf(+x.numero, 0) : esc(x.numero)}</td><td class="num" data-etichetta="Reddito medio">${/^\d+$/.test(x.reddito_dichiarato_medio_eur) ? nf(+x.reddito_dichiarato_medio_eur, 0) + " €" : esc(x.reddito_dichiarato_medio_eur)}</td><td class="num" data-etichetta="Imposta media">${/^\d+$/.test(x.imposta_netta_media_eur) ? nf(+x.imposta_netta_media_eur, 0) + " €" : esc(x.imposta_netta_media_eur)}</td><td class="num" data-etichetta="Quota IRPEF">${/^[\d.]+$/.test(x.quota_irpef_totale_pct) ? nf(+x.quota_irpef_totale_pct, 1) + "%" : esc(x.quota_irpef_totale_pct)}</td></tr>`).join("")}</tbody></table></div>
        <p class="nota">Medie su tutte le persone del gruppo, comprese quelle con imposta zero. Per dividendi, rendite e holding non esistono dati ufficiali per persona: per questo quei gruppi non sono in tabella. Dettagli e fonti: ${ext(repo + "/blob/main/analisi/chi_paga/popolazione.md", "popolazione.md")}.</p></section>` : ""}
      ${primaDopo()}
      ${(CP.proposte || []).length ? `<section class="blocco"><h2>Che cosa fa il programma</h2><ul class="elenco">${CP.proposte.filter((x) => proposta(x)).map((x) => `<li><a href="${linkP(x)}">${nomeP(proposta(x))}</a> <span class="nota">${esc(x)}${rif.misure[x] ? " · nel programma intermedio" : ""}</span></li>`).join("")}</ul></section>` : ""}`;
  }

  // ---------- Quanto resta in tasca: osservatorio della tassazione (analisi/chi_paga/osservatorio.py, serie 10e) ----------
  const TX = D.tassazione || {};
  const TX_MEDIA = "ITALIA (addizionali medie)";
  const txRighe = (t) => ((t || {}).righe || []).map((r) => Object.fromEntries(t.col.map((c, i) => [c, r[i]])));
  let TXL = null, TXF = null;
  const txCitta = (c) => c === TX_MEDIA ? "Italia, addizionali medie" : String(c).toLowerCase().replace(/(^|[\s'])\S/g, (m) => m.toUpperCase());
  const txEur = (v) => `${nf(Math.round(+v || 0), 0)} €`;
  const TX_VISTE = [["lavoro", "Lavoro"], ["famiglie", "Famiglie"], ["governi", "Governo per governo"], ["bollo", "Bollo auto"], ["carburanti", "Carburanti"], ["europa", "Con l'Europa"], ["proposte", "Regole dal 2027"], ["fonti", "Fonti e chi decide"]];
  const TX_LIVELLI = [20000, 30000, 50000, 75000, 100000, 150000, 300000];
  const TX_GRUPPI = [["sola", "Persona sola", (f) => f.startsWith("Persona sola")], ["genitore", "Genitore solo", (f) => f.startsWith("Genitore solo")], ["uno", "Coppia, un reddito", (f) => f.startsWith("Coppia, un solo")], ["due", "Coppia, due redditi", (f) => f.startsWith("Coppia, due")]];
  const txLink = (q) => { const p = new URLSearchParams(location.hash.split("?")[1] || ""); Object.entries(q).forEach(([k, v]) => p.set(k, v)); return "#/programma/tasse?" + p.toString(); };
  const txProposta = (r) => String(r.regola || "").startsWith("proposta") ? ` <span class="tx-proposta">dal 2027</span>` : "";
  function txSceltaCitta(c, conMedia) {
    const citta = [...new Set((TXL || []).map((r) => r.citta))].filter((x) => conMedia || x !== TX_MEDIA);
    return `<label class="campo">Città<select id="tx-citta">${citta.map((x) => `<option value="${esc(x)}" ${x === c ? "selected" : ""}>${esc(txCitta(x))}</option>`).join("")}</select></label>`;
  }
  function txBarra(parti, tot) {
    return `<span class="tx-asse" aria-hidden="true">${parti.filter(([, v]) => v > 0).map(([k, v]) => `<span class="${k}" style="width:${(100 * v / tot).toFixed(2)}%"></span>`).join("")}</span>`;
  }
  const TX_LEG = `<p class="tx-leg"><span class="tx-netto">Netto, resta a te</span><span class="tx-contr">Contributi (pensione)</span><span class="tx-stato">Imposte allo Stato</span><span class="tx-locali">Imposte a Regione e Comune</span></p>`;
  function txLavoro(params) {
    const c = (TXL.some((r) => r.citta === params.get("c")) ? params.get("c") : "ROMA");
    const liv = TX_LIVELLI.includes(+params.get("r")) ? +params.get("r") : 50000;
    const sel = TXL.filter((r) => r.citta === c && +r.lordo === liv);
    const dip = TXL.filter((r) => r.forma === "Dipendente" && +r.lordo === liv).sort((a, b) => b.netto - a.netto);
    const top = dip[0] ? dip[0].netto : 0;
    return `<section class="card blocco"><h2>Su ${txEur(liv)} lordi, quanto resta? <small>${esc(txCitta(c))}, regole 2026</small></h2>
      <p>${esc((TX.testo_lavoro || {}).intro || "")}</p>
      <div class="tx-filtri">${txSceltaCitta(c, true)}</div>
      <div class="segmenti" role="group" aria-label="Reddito lordo">${TX_LIVELLI.map((l) => `<a class="btn s ${l === liv ? "primario" : ""}" href="${txLink({ v: "lavoro", r: l })}" ${l === liv ? 'aria-current="true"' : ""}>${nf(l, 0)} €</a>`).join("")}</div>
      ${TX_LEG}
      <ul class="tx-barre">${sel.map((r) => { const loc = r.addizionale_regionale + r.addizionale_comunale + r.irap; return `<li><span class="tx-nome">${esc(r.forma)}<small>${esc(r.variante)}</small>${txProposta(r)}</span>
        ${txBarra([["tx-netto", r.netto], ["tx-contr", r.contributi], ["tx-stato", r.imposte_stato], ["tx-locali", loc]], r.lordo)}
        <span class="num"><strong>${txEur(r.netto)}</strong> <small>${nf(100 * r.netto / r.lordo, 1)}%</small></span></li>`; }).join("")}</ul>
      ${sel.some((r) => String(r.regola).startsWith("proposta")) ? `<p class="nota">Il forfettario sopra 85.000 € di ricavi è una regola <strong>nuova, dal 2027</strong>: il Parlamento l'ha approvata il 29 dicembre 2026 con la manovra e si aspetta la Gazzetta Ufficiale. Nel 2026 chi supera 85.000 € passa al regime ordinario.</p>` : ""}
      <details class="tx-dettaglio"><summary>Tutte le voci, in euro</summary><div class="tabella-scorre"><table class="tabella"><thead><tr><th>Forma di lavoro</th><th class="num">Imposte allo Stato</th><th class="num">IRAP</th><th class="num">Addizionale regionale</th><th class="num">Addizionale comunale</th><th class="num">Contributi</th><th class="num">Netto</th></tr></thead>
      <tbody>${sel.map((r) => `<tr><td class="principale">${esc(r.forma)} <span class="nota">${esc(r.variante)}</span>${txProposta(r)}${r.nota ? `<br><span class="nota">${esc(r.nota)}</span>` : ""}</td><td class="num" data-etichetta="Imposte allo Stato">${txEur(r.imposte_stato)}</td><td class="num" data-etichetta="IRAP">${txEur(r.irap)}</td><td class="num" data-etichetta="Addizionale regionale">${txEur(r.addizionale_regionale)}</td><td class="num" data-etichetta="Addizionale comunale">${txEur(r.addizionale_comunale)}</td><td class="num" data-etichetta="Contributi">${txEur(r.contributi)}${r.contributi_datore ? `<br><span class="nota">+ ${txEur(r.contributi_datore)} del datore</span>` : ""}</td><td class="num" data-etichetta="Netto"><strong>${txEur(r.netto)}</strong></td></tr>`).join("")}</tbody></table></div></details>
      <p class="nota">${esc((TX.testo_lavoro || {}).ipotesi || "")}</p></section>
      <section class="blocco"><h2>Dove vivi conta <small>dipendente con ${txEur(liv)} lordi</small></h2>
      <p>${esc((TX.testo_lavoro || {}).dove_vivi || "")}</p>
      <div class="tabella-scorre"><table class="tabella"><thead><tr><th>Città</th><th class="num">Addizionale regionale</th><th class="num">Addizionale comunale</th><th class="num">Netto</th><th class="num">Meno della città migliore</th></tr></thead>
      <tbody>${dip.map((r) => `<tr${r.citta === c ? ' class="tx-scelta"' : ""}><td class="principale">${esc(txCitta(r.citta))}</td><td class="num" data-etichetta="Regionale">${txEur(r.addizionale_regionale)}</td><td class="num" data-etichetta="Comunale">${txEur(r.addizionale_comunale)}</td><td class="num" data-etichetta="Netto"><strong>${txEur(r.netto)}</strong></td><td class="num" data-etichetta="Differenza">${r.netto === top ? "—" : "−" + txEur(top - r.netto)}</td></tr>`).join("")}</tbody></table></div></section>`;
  }
  function txFamiglie(params) {
    const citta = [...new Set(TXF.map((r) => r.citta))];
    const c = citta.includes(params.get("c")) ? params.get("c") : "ROMA";
    const g = TX_GRUPPI.find((x) => x[0] === params.get("f")) || TX_GRUPPI[3];
    const sel = TXF.filter((r) => r.citta === c && g[2](r.famiglia));
    const tipo = TXF.filter((r) => r.famiglia === "Coppia, due redditi, 2 figli" && r.redditi === "35.000 + 25.000").sort((a, b) => b.resta_alla_famiglia - a.resta_alla_famiglia);
    const F = TX.testo_famiglie || {};
    return `<section class="card blocco"><h2>Quanto resta alla famiglia <small>${esc(txCitta(c))}, regole 2026</small></h2>
      <p>${esc(F.intro || "")}</p>
      <div class="tx-filtri">${txSceltaCitta(c, false)}</div>
      <div class="segmenti" role="group" aria-label="Tipo di famiglia">${TX_GRUPPI.map((x) => `<a class="btn s ${x === g ? "primario" : ""}" href="${txLink({ v: "famiglie", f: x[0] })}" ${x === g ? 'aria-current="page"' : ""}>${esc(x[1])}</a>`).join("")}</div>
      <div class="tabella-scorre"><table class="tabella"><thead><tr><th>Famiglia</th><th class="num">Lordo</th><th class="num">Imposte e contributi</th><th class="num">Assegno unico</th><th class="num">Casa e auto</th><th class="num">Resta</th></tr></thead>
      <tbody>${sel.map((r) => { const ic = r.contributi + r.irpef + r.addizionale_regionale + r.addizionale_comunale - r.bonus_lavoro, loc = r.tari_stimata + r.imposta_rc_auto; return `<tr><td class="principale">${esc(r.famiglia.replace(/^(Persona sola|Genitore solo|Coppia, un solo reddito|Coppia, due redditi),?\s*/, "") || "senza figli")}<br><span class="nota">redditi ${esc(r.redditi)} €</span></td>
        <td class="num" data-etichetta="Lordo">${txEur(r.lordo)}</td><td class="num" data-etichetta="Imposte e contributi">−${txEur(ic)}</td><td class="num" data-etichetta="Assegno unico">${r.assegno_unico ? "+" + txEur(r.assegno_unico) : "—"}<br><span class="nota">ISEE ${nf(r.isee_stimato, 0)}</span></td><td class="num" data-etichetta="Casa e auto">−${txEur(loc)}<br><span class="nota">TARI ${txEur(r.tari_stimata)}${r.imposta_rc_auto ? ", RC auto " + txEur(r.imposta_rc_auto) : ""}</span></td>
        <td class="num" data-etichetta="Resta"><strong>${txEur(r.resta_alla_famiglia)}</strong><br><span class="nota">${nf(r.resta_pct, 1)}% del lordo</span></td></tr>`; }).join("")}</tbody></table></div>
      <p class="nota">${esc(F.ipotesi || "")} Se «resta» supera il 100% del lordo, l'Assegno unico vale più di imposte e contributi.</p>
      <div class="avviso"><div class="avviso-titolo">${icona("info")}Figli e imposte dopo la riforma del 2022</div><p>${esc(F.riforma_2022 || "")}</p></div></section>
      <section class="blocco"><h2>Dove vivi conta <small>coppia con 2 figli, redditi 35.000 + 25.000 €</small></h2>
      <div class="tabella-scorre"><table class="tabella"><thead><tr><th>Città</th><th class="num">Addizionali</th><th class="num">TARI stimata</th><th class="num">Imposta RC auto</th><th class="num">Resta</th></tr></thead>
      <tbody>${tipo.map((r) => `<tr${r.citta === c ? ' class="tx-scelta"' : ""}><td class="principale">${esc(txCitta(r.citta))}</td><td class="num" data-etichetta="Addizionali">${txEur(r.addizionale_regionale + r.addizionale_comunale)}</td><td class="num" data-etichetta="TARI">${txEur(r.tari_stimata)}</td><td class="num" data-etichetta="RC auto">${r.imposta_rc_auto ? txEur(r.imposta_rc_auto) : "n.d."}</td><td class="num" data-etichetta="Resta"><strong>${txEur(r.resta_alla_famiglia)}</strong></td></tr>`).join("")}</tbody></table></div>
      <p class="nota">RC auto «n.d.»: Trento, Bolzano e il Friuli-Venezia Giulia hanno regole proprie, non pubblicate nell'elenco del Ministero.</p></section>`;
  }
  function txEuropa() {
    const O = TX.ocse || [], casi = [...new Set(O.map((x) => x.caso))], E = TX.testo_europa || {};
    return `<section class="card blocco"><h2>Su 100 euro lordi, quanti restano <small>OCSE, anno ${esc(String((O.find((x) => x.fonte.startsWith("OCSE")) || {}).anno || ""))}</small></h2><p>${esc(E.intro || "")}</p>
      ${casi.map((k) => { const r = O.filter((x) => x.caso === k); return `<h3 class="tx-caso">${esc(k)}</h3><ul class="tx-barre tx-ue">${r.map((x) => `<li${x.fonte.startsWith("OCSE") ? "" : ' class="tx-controllo"'}><span class="tx-nome">${esc(x.paese)}</span>${txBarra([["tx-netto", Math.min(+x.resta_su_100_lordi, 130)]], 130)}<span class="num"><strong>${nf(x.resta_su_100_lordi, 1)} €</strong></span></li>`).join("")}</ul>`; }).join("")}
      <p class="nota">${esc(E.nota || "")} Fonte: ${ext("https://data-explorer.oecd.org/", "OCSE, Taxing Wages")}.</p></section>`;
  }
  function txProposte() {
    const R = TX.proposte || [];
    return `<div class="avviso attenzione"><div class="avviso-titolo">${icona("triangle-alert")}Regole nuove dal 2027</div><p>${esc(TX.testo_proposte || "")} ${TX.atto_proposte ? ext(TX.atto_proposte, "Scheda della Camera") : ""}</p></div>
      <div class="tabella-scorre"><table class="tabella"><thead><tr><th>Misura e caso</th><th class="num">Netto con le regole 2026</th><th class="num">Netto con le regole 2027</th><th class="num">Differenza</th></tr></thead>
      <tbody>${R.map((x) => `<tr><td class="principale">${esc(x.proposta)} <span class="tx-proposta">${/^IRPEF/.test(x.proposta) ? "solo 2027" : "dal 2027"}</span><br><span class="nota">${esc(x.caso)}${x.nota ? " · " + esc(x.nota) : ""}</span></td><td class="num" data-etichetta="Regole 2026">${txEur(x.netto_legge_2026)}</td><td class="num" data-etichetta="Regole 2027">${txEur(x.netto_proposta)}</td><td class="num" data-etichetta="Differenza"><strong>${+x.differenza > 0 ? "+" : ""}${txEur(x.differenza)}</strong></td></tr>`).join("")}</tbody></table></div>
      <p class="nota">Calcolo con le addizionali medie. Misure ricontrollate il 29/12/2026 sulla sintesi ufficiale del testo approvato (Senato, 23 dicembre 2026). I numeri degli articoli sono quelli del testo di ottobre.</p>`;
  }
  function txFonti() {
    const CHI = [["IRPEF e imposta sostitutiva del forfettario", "Stato (Parlamento)"], ["Addizionale regionale all'IRPEF", "Regione, entro i limiti di legge"], ["Addizionale comunale all'IRPEF", "Consiglio comunale, fino allo 0,8%"], ["IRAP (società)", "Stato, con aumento o riduzione della Regione fino a 0,92 punti"], ["IMU", "Consiglio comunale; prima casa non di lusso esente per legge"], ["TARI", "Consiglio comunale, che deve coprire tutto il costo dei rifiuti"], ["Imposta sull'RC auto", "Provincia o Città metropolitana (12,5% ± 3,5 punti)"], ["Bollo auto (tassa automobilistica)", "Regione o Provincia autonoma, sulle tariffe base dello Stato; superbollo oltre 185 kW: Stato"], ["Contributi", "Stato; li incassa l'INPS e diventano pensione"], ["Assegno unico", "Stato; lo paga l'INPS in base all'ISEE"]];
    const L = (TX.luoghi || []).filter((x) => x.nota_locale);
    return `<section class="card blocco"><h2>Chi decide ogni imposta</h2><div class="tabella-scorre"><table class="tabella"><thead><tr><th>Imposta o prestazione</th><th>Chi decide</th></tr></thead><tbody>${CHI.map(([a, b]) => `<tr><td class="principale">${esc(a)}</td><td data-etichetta="Chi decide">${esc(b)}</td></tr>`).join("")}</tbody></table></div></section>
      <section class="blocco"><h2>Da dove vengono i numeri</h2><p>${esc(TX.testo_fonti || "")}</p>
      <ul class="elenco tx-fonti">${(TX.fonti || []).map((f) => `<li>${ext(f.url, f.fonte)} <span class="nota">· serie ${esc(f.nome)} · scaricata il ${esc(dataBreve(f.scaricato))}${f.nota ? " · " + esc(f.nota) : ""}</span></li>`).join("")}</ul>
      ${L.length ? `<p class="nota">Limiti noti: ${L.map((x) => `${esc(txCitta(x.citta))}: ${esc(x.nota_locale)}`).join(" · ")}.</p>` : ""}
      <p class="nota">Programmi: ${ext(repo + "/blob/main/dati/script/10e_fisco_lavoro_famiglie.py", "scarico dei dati")} · ${ext(repo + "/blob/main/analisi/chi_paga/osservatorio.py", "calcolatore")} · ${ext(repo + "/blob/main/analisi/chi_paga/parametri.yaml", "regole con le norme")}.</p></section>`;
  }
  // potere d'acquisto per governo (dati/script/10g_potere_acquisto_governi.py): aumenti, prezzi, tasse e contributi
  function txGoverni(params) {
    const G = TX.governi || {}, T = TX.testo_governi || {}, E = G.effetti || [];
    if (!E.length) return vuoto("Confronto tra governi non ancora disponibile.");
    const tipi = [...new Set(E.map((r) => r.tipo))];
    const n = /^\d$/.test(params.get("t") || "") && tipi[+params.get("t")] ? +params.get("t") : 1, tipo = tipi[n];
    const R = E.filter((r) => r.tipo === tipo), A = (G.anni || []).filter((r) => r.tipo === tipo), primo = A[0], ult = A[A.length - 1];
    const sg = (v, d = 1) => `${Math.abs(v) < 0.5 * 10 ** -d ? "" : v > 0 ? "+" : "−"}${nf(Math.abs(v), d)}`;
    const tot = 100 * (ult.netto_reale / primo.netto_reale - 1), eurT = ult.netto_reale - primo.netto_reale;
    const max = Math.max(...R.map((r) => Math.abs(r.netto_reale_pct))) || 1;
    const maiu = (x) => x.charAt(0).toUpperCase() + x.slice(1);
    const V = {}; (G.voci || []).forEach((r) => { (V[r.voce] = V[r.voce] || {})[r.anno] = r.valore; });
    const anni = Object.keys(V.pressione_fiscale || {}).map(Number).sort((a, b) => a - b);
    const F = {}; (G.famiglie || []).forEach((r) => { (F[r.geo] = F[r.geo] || {})[r.anno] = r.valore; });
    const cresce = (g, a, b) => 100 * (F[g][b] / F[g][a] - 1);
    const VOCI = [["pressione_fiscale", "Pressione fiscale"], ["imposte_dirette", "di cui imposte dirette (IRPEF e altre)"], ["imposte_indirette", "di cui imposte indirette (IVA e altre)"], ["contributi_sociali", "di cui contributi sociali (in gran parte INPS)"], ["contributi_dipendenti", "contributi pagati dai dipendenti"], ["contributi_datori", "contributi pagati dai datori di lavoro"]];
    return `<section class="card blocco"><h2>Quanto compra lo stipendio netto, governo per governo</h2>
      <p>${esc(T.intro || "")}</p>
      <div class="segmenti" role="group" aria-label="Chi lavora">${tipi.map((t, i) => `<a class="btn s ${i === n ? "primario" : ""}" href="${txLink({ v: "governi", t: i })}" ${i === n ? 'aria-current="true"' : ""}>${esc(maiu(t))}</a>`).join("")}</div>
      <div class="avviso info"><p>Dal ${primo.anno} al ${ult.anno}, tolti i prezzi, il netto di questo caso è cambiato del <strong>${sg(tot)}%</strong>: ${sg(eurT, 0)} € l'anno su ${txEur(ult.netto_reale)}. Lordo nel ${ult.anno}: ${txEur(ult.lordo)}.</p></div>
      <ul class="tx-barre tx-gov">${R.map((r) => { const w = 50 * Math.abs(r.netto_reale_pct) / max; return `<li><span class="tx-nome">Governo ${esc(r.governo)}<small>confronto ${r.a} su ${r.da}</small></span>
        <span class="tx-asse tx-zero" aria-hidden="true"><span class="${r.netto_reale_pct < 0 ? "giu" : "su"}" style="width:${w.toFixed(1)}%;margin-left:${(r.netto_reale_pct < 0 ? 50 - w : 50).toFixed(1)}%"></span></span>
        <span class="num"><strong>${sg(r.netto_reale_pct)}%</strong> <small>${sg(r.euro_anno, 0)} €</small></span></li>`; }).join("")}</ul>
      <div class="tabella-box"><table class="tabella a-card"><thead><tr><th>Governo</th><th class="num">Aumenti in busta</th><th class="num">Prezzi</th><th class="num">Tasse, contributi e assegni</th><th class="num">Netto reale</th><th class="num">Euro l'anno</th></tr></thead>
      <tbody>${R.map((r) => `<tr><td class="principale">${esc(r.governo)}</td><td class="num" data-etichetta="Aumenti in busta">${sg(r.stipendio_lordo)}</td><td class="num" data-etichetta="Prezzi">${sg(r.prezzi)}</td><td class="num" data-etichetta="Tasse, contributi e assegni">${sg(r.tasse_contributi_sussidi)}</td><td class="num" data-etichetta="Netto reale"><strong>${sg(r.netto_reale_pct)}%</strong></td><td class="num" data-etichetta="Euro l'anno">${sg(r.euro_anno, 0)} €</td></tr>`).join("")}</tbody></table></div>
      <p class="nota">Il segno più vuol dire che resta più potere d'acquisto, il meno che ne resta di meno. Euro ai prezzi del ${ult.anno}. ${esc(T.ipotesi || "")}</p>
      <div class="avviso"><div class="avviso-titolo">${icona("info")}Non è una pagella</div><p>${esc(T.attribuzione || "")} ${esc(T.misure || "")}</p></div>
      <details class="tx-dettaglio"><summary>Anno per anno</summary><div class="tabella-box"><table class="tabella a-card"><thead><tr><th>Anno</th><th class="num">Netto ai prezzi del ${ult.anno}</th><th class="num">Contributi del lavoratore</th><th class="num">IRPEF e addizionali</th></tr></thead>
      <tbody>${A.map((r) => `<tr><td class="principale">${r.anno}</td><td class="num" data-etichetta="Netto">${txEur(r.netto_reale)}</td><td class="num" data-etichetta="Contributi">${nf(r.contributi_pct, 1)}% del lordo</td><td class="num" data-etichetta="IRPEF e addizionali">${nf(r.irpef_pct, 1)}% del lordo</td></tr>`).join("")}</tbody></table></div></details></section>
      ${F.IT && F.EU27_2020 ? `<section class="blocco"><h2>E le famiglie, tutte insieme?</h2><p>${esc(T.famiglie || "")}</p>
      <div class="tabella-box"><table class="tabella a-card"><thead><tr><th>Governo</th><th class="num">Italia</th><th class="num">Media UE</th></tr></thead>
      <tbody>${R.filter((r) => F.IT[r.a] && F.EU27_2020[r.a]).map((r) => `<tr><td class="principale">${esc(r.governo)} <span class="nota">${r.a} su ${r.da}</span></td><td class="num" data-etichetta="Italia"><strong>${sg(cresce("IT", r.da, r.a))}%</strong></td><td class="num" data-etichetta="Media UE">${sg(cresce("EU27_2020", r.da, r.a))}%</td></tr>`).join("")}</tbody></table></div>
      <p class="nota">Reddito reale per abitante, dopo tasse e contributi (Eurostat). L'ultimo anno è provvisorio e può essere rivisto.</p></section>` : ""}
      ${anni.length ? `<section class="blocco"><h2>Pressione fiscale e contributi <small>in % del PIL</small></h2><p>${esc(T.contributi || "")}</p>
      <div class="tabella-scorre" tabindex="0" role="region" aria-label="Pressione fiscale per anno, scorre in orizzontale"><table class="tabella"><thead><tr><th>Voce</th>${anni.map((a) => `<th class="num">${a}</th>`).join("")}</tr></thead>
      <tbody>${VOCI.filter(([k]) => V[k]).map(([k, t], i) => `<tr><td class="principale">${i ? `<span class="nota">${esc(t)}</span>` : esc(t)}</td>${anni.map((a) => `<td class="num" data-etichetta="${a}">${i ? "" : "<strong>"}${V[k][a] == null ? "—" : nf(V[k][a], 1)}${i ? "" : "</strong>"}</td>`).join("")}</tr>`).join("")}</tbody></table></div>
      <p class="nota">La pressione fiscale misura quanto incassa lo Stato rispetto al PIL, non quanto paga una persona: sale anche se il PIL cala, come nel 2020. Non compaiono le imposte sul capitale e le piccole differenze di calcolo.</p></section>` : ""}
      <p class="nota">Fonti: ${ext("https://data-explorer.oecd.org/", "OCSE, Taxing Wages")}; ${ext("https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_aind/default/table", "Eurostat, prezzi al consumo")}; ${ext("https://ec.europa.eu/eurostat/databrowser/view/gov_10a_taxag/default/table", "Eurostat, imposte e contributi")}; ${ext("https://ec.europa.eu/eurostat/databrowser/view/tepsr_wc310/default/table", "Eurostat, reddito delle famiglie")}. Programma: ${ext(repo + "/blob/main/dati/script/10g_potere_acquisto_governi.py", "dati/script/10g_potere_acquisto_governi.py")}. Per gli altri indicatori: <a href="#/dati/governi">Governi a confronto</a>.</p>`;
  }
  // bollo auto per regione (dati/script/10f_bollo_auto.py): tariffari ufficiali 2026, auto Euro 6
  function txBollo() {
    const B = TX.bollo || [], T = TX.testo_bollo || {};
    const con = B.filter((r) => r.bollo_70kw != null).sort((a, b) => a.bollo_70kw - b.bollo_70kw), senza = B.filter((r) => r.bollo_70kw == null);
    if (!con.length) return vuoto("Tariffari del bollo non ancora disponibili.");
    const min = con[0], max = con[con.length - 1], top = Math.max(...con.map((r) => r.bollo_110kw || 0)) || 1;
    const pari = (x) => { const n = con.filter((r) => Math.round(r.bollo_70kw) === Math.round(x.bollo_70kw)).map((r) => r.regione); return n.length > 1 ? n.slice(0, -1).join(", ") + " e " + n[n.length - 1] : n[0]; };
    const eur = (x) => x == null ? "—" : `${nf(x, 0)} €`, kw = (x) => x == null ? "—" : `${nf(x, 2)} €`;
    return `<section class="blocco"><h2>Quanto costa il bollo, regione per regione</h2>
        <p>${esc(T.intro || "")}</p>
        <div class="avviso info"><p>Per un'auto Euro 6 da 70 kW (95 cavalli) si va da <strong>${eur(min.bollo_70kw)}</strong> (${esc(pari(min))}) a <strong>${eur(max.bollo_70kw)}</strong> (${esc(pari(max))}) all'anno. Per la stessa auto la differenza è di ${eur(max.bollo_70kw - min.bollo_70kw)}.</p></div>
        <p class="nota">${esc(T.ipotesi || "")} ${esc(T.superbollo || "")}</p>
        <ul class="tx-barre">${con.map((r) => `<li><span class="tx-nome">${esc(r.regione)}<small>${esc(r.chi_pubblica || "")}</small></span>
          <span class="tx-asse" role="img" aria-label="${esc(r.regione)}: ${eur(r.bollo_70kw)} per 70 kW, ${eur(r.bollo_110kw)} per 110 kW"><span class="tx-locali" style="width:${(r.bollo_70kw / top * 100).toFixed(1)}%"></span><span class="tx-stato" style="width:${((r.bollo_110kw - r.bollo_70kw) / top * 100).toFixed(1)}%"></span></span>
          <span class="num">${eur(r.bollo_70kw)} <small>· ${eur(r.bollo_110kw)}</small></span></li>`).join("")}</ul>
        <p class="tx-leg"><span class="tx-locali">Auto da 70 kW</span><span class="tx-stato">In più per un'auto da 110 kW (150 cavalli)</span></p>
      </section>
      <section class="card blocco"><h2>Le tariffe lette nei tariffari ${esc(String((B[0] || {}).anno || ""))}</h2>
        <div class="tabella-box"><table class="tabella a-card"><thead><tr><th>Regione</th><th class="num">€ per kW fino a 100</th><th class="num">€ per kW oltre 100</th><th class="num">Auto 70 kW</th><th class="num">Auto 110 kW</th><th>Fonte</th></tr></thead>
        <tbody>${con.concat(senza).map((r) => `<tr><td class="principale">${esc(r.regione)}</td><td class="num" data-etichetta="€/kW fino a 100">${kw(r.euro_kw_fino_100)}</td><td class="num" data-etichetta="€/kW oltre 100">${kw(r.euro_kw_oltre_100)}</td><td class="num" data-etichetta="Auto 70 kW">${eur(r.bollo_70kw)}</td><td class="num" data-etichetta="Auto 110 kW">${eur(r.bollo_110kw)}</td><td data-etichetta="Fonte">${r.url ? ext(r.url, "tariffario") : ext(r.pagina, "pagina ufficiale")}${r.nota ? ` <span class="nota">${esc(r.nota)}</span>` : ""}</td></tr>`).join("")}</tbody></table></div>
        <p class="nota">${esc(T.mancano || "")} Programma: ${ext(repo + "/blob/main/dati/script/10f_bollo_auto.py", "dati/script/10f_bollo_auto.py")}.</p>
      </section>`;
  }
  // prezzi dei carburanti (dati/script/10h_carburanti.py): prodotto, accisa, IVA; storia, Europa, territori
  function txCarburanti(params) {
    const C = TX.carburanti || {}, T = TX.testo_carburanti || {};
    if (!C.oggi || !C.oggi.benzina) return vuoto("Prezzi dei carburanti non ancora disponibili.");
    const c = params.get("c") === "benzina" ? "benzina" : "gasolio", art = c === "benzina" ? "La benzina" : "Il gasolio", diC = c === "benzina" ? "della benzina" : "del gasolio";
    const O = C.oggi[c].ora, P = C.oggi[c].anno_fa, tasse = (r) => r.accisa + r.iva, e3 = (v) => `${nf(v, 3)} €`;
    const cent = (v, d = 1) => `${Math.abs(v * 100) < 0.5 * 10 ** -d ? "" : v > 0 ? "+" : "−"}${nf(Math.abs(v * 100), d)}`;
    const PAESI_UE = { AT: "Austria", BE: "Belgio", BG: "Bulgaria", CY: "Cipro", CZ: "Cechia", DE: "Germania", DK: "Danimarca", EE: "Estonia", ES: "Spagna", FI: "Finlandia", FR: "Francia", GR: "Grecia", HR: "Croazia", HU: "Ungheria", IE: "Irlanda", IT: "Italia", LT: "Lituania", LU: "Lussemburgo", LV: "Lettonia", MT: "Malta", NL: "Paesi Bassi", PL: "Polonia", PT: "Portogallo", RO: "Romania", SE: "Svezia", SI: "Slovenia", SK: "Slovacchia", EU: "Media UE" };
    const U = C.europa.filter((r) => r.carburante === c && r.paese !== "EUR"), soli = U.filter((r) => r.paese !== "EU");
    const posto = (k) => 1 + soli.filter((r) => r[k] > soli.find((x) => x.paese === "IT")[k]).length;
    const pt = posto("tasse"), pp = posto("prodotto"), ue = U.find((r) => r.paese === "EU"), top = Math.max(...U.map((r) => r.prezzo));
    const diff = (k) => { const d = (soli.find((r) => r.paese === "IT")[k] - ue[k]) * 100; return Math.abs(d) < 0.5 ? "quasi lo stesso" : `${nf(Math.abs(d), 0)} centesimi in ${d > 0 ? "più" : "meno"}`; };
    const barra = (r, max, nome, sotto) => `<li><span class="tx-nome">${nome}${sotto ? `<small>${sotto}</small>` : ""}</span><span class="tx-asse" aria-hidden="true"><span class="tx-contr" style="width:${(r.prodotto / max * 100).toFixed(1)}%"></span>${r.accisa != null ? `<span class="tx-stato" style="width:${(r.accisa / max * 100).toFixed(1)}%"></span><span class="tx-locali" style="width:${(r.iva / max * 100).toFixed(1)}%"></span>` : `<span class="tx-stato" style="width:${(r.tasse / max * 100).toFixed(1)}%"></span>`}</span><span class="num"><strong>${e3(r.prezzo)}</strong></span></li>`;
    const scelti = ["IT", "EU", "DE", "FR", "ES"].map((k) => U.find((r) => r.paese === k)).filter(Boolean).sort((a, b) => b.prezzo - a.prezzo);
    const M = C.mesi[c], W = 760, H = 280, sx = 46, dx = 14, su = 14, giu = 28, hi = Math.ceil(Math.max(...M.map((m) => Math.max(m[1], m[2]))) * 5) / 5, lo = 0;
    const x = (i) => sx + i * (W - sx - dx) / (M.length - 1), y = (v) => su + (hi - v) * (H - su - giu) / (hi - lo);
    const linea = (k, cls) => `<polyline class="st-l ${cls}" points="${M.map((m, i) => `${x(i).toFixed(1)},${y(m[k]).toFixed(1)}`).join(" ")}"/>`;
    const tacche = []; for (let t = 0; t <= hi + 1e-9; t += 0.5) tacche.push(t);
    const R = C.regioni.filter((r) => r.carburante === c), reg = R.filter((r) => r.dove !== "Autostrade").sort((a, b) => a.prezzo_self - b.prezzo_self), aut = R.find((r) => r.dove === "Autostrade");
    const media = reg.reduce((s, r) => s + r.prezzo_self, 0) / reg.length, prov = C.province[c].tipica, r0 = reg[0], r1 = reg[reg.length - 1];
    const A = C.accise[c], mx = C.massimi[c], delta = O.prezzo - P.prezzo, pieno = 50;
    const VOCI = [["prodotto", "Prodotto", "petrolio, raffinazione, distribuzione, margini"], ["accisa", "Accisa", "fissa al litro, decisa dallo Stato"], ["iva", "IVA", "22% su prodotto e accisa"]];
    return `<section class="card blocco"><h2>Che cosa paghi in un litro</h2>
      <div class="segmenti" role="group" aria-label="Carburante">${[["gasolio", "Gasolio"], ["benzina", "Benzina"]].map(([k, t]) => `<a class="btn s ${k === c ? "primario" : ""}" href="${txLink({ v: "carburanti", c: k })}" ${k === c ? 'aria-current="true"' : ""}>${t}</a>`).join("")}</div>
      <p style="margin-top:16px">${esc(T.intro || "")}</p>
      <div class="avviso info"><p>${art} costa <strong>${e3(O.prezzo)}</strong> al litro (media italiana del ${esc(dataBreve(O.data))}). Le tasse sono <strong>${e3(tasse(O))}</strong>, cioè il ${nf(tasse(O) / O.prezzo * 100, 0)}% del prezzo. Un pieno da ${pieno} litri costa ${nf(O.prezzo * pieno, 2)} €: ${nf(tasse(O) * pieno, 2)} € sono tasse.</p></div>
      <ul class="tx-barre">${barra(O, Math.max(O.prezzo, P.prezzo), "Oggi", esc(dataBreve(O.data)))}${barra(P, Math.max(O.prezzo, P.prezzo), "Un anno fa", esc(dataBreve(P.data)))}</ul>
      <p class="tx-leg"><span class="tx-contr">Prodotto</span><span class="tx-stato">Accisa</span><span class="tx-locali">IVA</span></p>
      <div class="tabella-box"><table class="tabella a-card"><thead><tr><th>Parte del prezzo</th><th class="num">Oggi</th><th class="num">Un anno fa</th><th class="num">Differenza, centesimi</th></tr></thead>
      <tbody>${VOCI.map(([k, t, n]) => `<tr><td class="principale">${t} <span class="nota">${n}</span></td><td class="num" data-etichetta="Oggi">${e3(O[k])}</td><td class="num" data-etichetta="Un anno fa">${e3(P[k])}</td><td class="num" data-etichetta="Differenza, centesimi">${cent(O[k] - P[k])}</td></tr>`).join("")}
      <tr><td class="principale"><strong>Prezzo alla pompa</strong></td><td class="num" data-etichetta="Oggi"><strong>${e3(O.prezzo)}</strong></td><td class="num" data-etichetta="Un anno fa"><strong>${e3(P.prezzo)}</strong></td><td class="num" data-etichetta="Differenza, centesimi"><strong>${cent(delta)}</strong></td></tr></tbody></table></div>
      <p class="nota" style="margin-top:12px">${esc(T.accisa || "")}</p></section>
      <section class="blocco"><h2>Con l'Europa</h2><p>${esc(T.europa || "")}</p>
      <div class="avviso info"><p>Su 27 paesi l'Italia è al <strong>${pt}° posto per le tasse</strong> su un litro di ${c} e al <strong>${pp}° per il prezzo senza tasse</strong> (1° = più alto). Su ogni litro paghiamo ${diff("tasse")} di tasse rispetto alla media UE, e ${diff("prodotto")} per il prodotto.</p></div>
      <ul class="tx-barre">${scelti.map((r) => barra(r, top, r.paese === "IT" ? "<strong>Italia</strong>" : esc(PAESI_UE[r.paese]))).join("")}</ul>
      <p class="tx-leg"><span class="tx-contr">Prodotto</span><span class="tx-stato">Accisa, IVA e altre tasse</span></p>
      <details class="tx-dettaglio"><summary>Tutti i 27 paesi</summary><div class="tabella-box"><table class="tabella a-card"><thead><tr><th>Paese</th><th class="num">Prezzo</th><th class="num">Tasse</th><th class="num">Senza tasse</th></tr></thead>
      <tbody>${U.slice().sort((a, b) => b.prezzo - a.prezzo).map((r) => `<tr ${r.paese === "IT" ? 'class="tx-scelta"' : ""}><td class="principale">${esc(PAESI_UE[r.paese] || r.paese)}</td><td class="num" data-etichetta="Prezzo">${e3(r.prezzo)}</td><td class="num" data-etichetta="Tasse">${e3(r.tasse)}</td><td class="num" data-etichetta="Senza tasse">${e3(r.prodotto)}</td></tr>`).join("")}</tbody></table></div></details>
      <p class="nota">Prezzi in euro, anche per chi ha un'altra moneta. La media UE è pesata sui consumi. Alcuni paesi hanno tagli temporanei delle tasse: la classifica può cambiare in poche settimane.</p></section>
      <section class="card blocco"><h2>È il prezzo più alto di sempre?</h2><p>${esc(T.storia || "")}</p>
      <p>Dal 2005 il prezzo più alto scritto alla pompa è ${e3(mx.prezzo.valore)} (${esc(dataBreve(mx.prezzo.data))}). Tolta l'inflazione, il record è del ${esc(dataBreve(mx.reale.data))}: <strong>${e3(mx.reale.valore)}</strong> di oggi.</p>
      <div class="st-legenda"><span class="st-leg it">Ai prezzi di oggi <strong>${e3(M[M.length - 1][2])}</strong></span><span class="st-leg alt">Prezzo scritto alla pompa</span></div>
      <div class="sc-scroll" tabindex="0" role="region" aria-label="Grafico del prezzo, scorre in orizzontale"><svg class="st-grafico" viewBox="0 0 ${W} ${H}" role="img" aria-label="Prezzo ${diC} al litro, media mensile dal ${M[0][0].slice(0, 4)}: alla pompa da ${e3(M[0][1])} a ${e3(M[M.length - 1][1])}; ai prezzi di oggi da ${e3(M[0][2])} a ${e3(M[M.length - 1][2])}">
        ${tacche.map((t) => `<line class="sc-g" x1="${sx}" x2="${W - dx}" y1="${y(t).toFixed(1)}" y2="${y(t).toFixed(1)}"/><text class="sc-a" x="${sx - 6}" y="${(y(t) + 4).toFixed(1)}" text-anchor="end">${nf(t, 1)} €</text>`).join("")}
        ${M.map((m, i) => /-01$/.test(m[0]) && +m[0].slice(0, 4) % 5 === 0 ? `<text class="sc-a" x="${x(i).toFixed(1)}" y="${H - 8}" text-anchor="${i ? "middle" : "start"}">${m[0].slice(0, 4)}</text>` : "").join("")}
        ${linea(1, "alt")}${linea(2, "it")}</svg></div>
      <p class="nota">Medie mensili. Euro di ${esc(periodoBreve(C.mese_prezzi))}, con l'indice dei prezzi al consumo di Eurostat.</p>
      <details class="tx-dettaglio"><summary>Come è cambiata l'accisa dal 2022</summary><div class="tabella-box"><table class="tabella a-card"><thead><tr><th>Dal</th><th class="num">Accisa al litro</th><th class="num">Differenza, centesimi</th></tr></thead>
      <tbody>${A.map((r, i) => `<tr><td class="principale">${r[0] ? esc(dataBreve(r[0])) : "Inizio 2022"}</td><td class="num" data-etichetta="Accisa">${e3(r[1])}</td><td class="num" data-etichetta="Differenza, centesimi">${i ? cent(r[1] - A[i - 1][1]) : "—"}</td></tr>`).join("")}</tbody></table></div><p class="nota">${esc(T.accise || "")}</p></details></section>
      <section class="blocco"><h2>Dove costa meno</h2><p>${esc(T.territori || "")}</p>
      <div class="st-dati"><div class="card kpi"><p class="etichetta">Tra le regioni</p><p class="st-num">${nf((r1.prezzo_self - r0.prezzo_self) * 100, 1)} cent</p><p class="nota">${esc(r1.dove)} contro ${esc(r0.dove)}: ${nf((r1.prezzo_self - r0.prezzo_self) * pieno, 2)} € su un pieno.</p></div>
      <div class="card kpi"><p class="etichetta">Nella stessa provincia</p><p class="st-num">${nf(prov * 100, 1)} cent</p><p class="nota">Tra i distributori più cari e i meno cari, nella provincia tipica: ${nf(prov * pieno, 2)} € su un pieno.</p></div>
      <div class="card kpi"><p class="etichetta">Servito invece di self</p><p class="st-num">${nf(C.servito[c] * 100, 0)} cent</p><p class="nota">Nello stesso distributore, differenza tipica: ${nf(C.servito[c] * pieno, 2)} € su un pieno.</p></div></div>
      <details class="tx-dettaglio"><summary>Tutte le regioni e le autostrade</summary><div class="tabella-box"><table class="tabella a-card"><thead><tr><th>Regione</th><th class="num">Self, al litro</th><th class="num">Rispetto alla media, centesimi</th></tr></thead>
      <tbody>${reg.concat(aut ? [aut] : []).map((r) => `<tr><td class="principale">${esc(r.dove === "Bolzano" || r.dove === "Trento" ? "Provincia di " + r.dove : r.dove)}</td><td class="num" data-etichetta="Self, al litro">${e3(r.prezzo_self)}</td><td class="num" data-etichetta="Rispetto alla media">${cent(r.prezzo_self - media)}</td></tr>`).join("")}</tbody></table></div></details>
      <p class="nota">Medie del ${esc(dataBreve(R[0].data))}. La media qui è quella semplice tra regioni e province autonome. Più cari e meno cari: 10% dei distributori con il prezzo più alto e 10% con il più basso, su ${nf(C.distributori, 0)} distributori di benzina self. ${esc(T.limiti || "")}</p></section>
      <p class="nota">Fonti: ${ext("https://energy.ec.europa.eu/data-and-analysis/weekly-oil-bulletin_en", "Commissione europea, Weekly Oil Bulletin")}; ${ext("https://www.mimit.gov.it/it/prezzo-medio-carburanti/regioni", "Ministero delle imprese, prezzi medi")}; ${ext("https://www.mimit.gov.it/it/open-data/elenco-dataset/carburanti-prezzi-praticati-e-anagrafica-degli-impianti", "Ministero delle imprese, prezzi dei distributori")}; ${ext("https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr/default/table", "Eurostat, prezzi al consumo")}. Programma: ${ext(repo + "/blob/main/dati/script/10h_carburanti.py", "dati/script/10h_carburanti.py")}.</p>`;
  }
  function tassePagina(params) {
    if (!TX.lavoro) return `${schedeProgramma("tasse")}${vuoto("Osservatorio non ancora disponibile.")}`;
    TXL = TXL || txRighe(TX.lavoro); TXF = TXF || txRighe(TX.famiglie);
    const v = TX_VISTE.some((x) => x[0] === params.get("v")) ? params.get("v") : "lavoro";
    const corpo = v === "famiglie" ? txFamiglie(params) : v === "governi" ? txGoverni(params) : v === "bollo" ? txBollo() : v === "carburanti" ? txCarburanti(params) : v === "europa" ? txEuropa() : v === "proposte" ? txProposte() : v === "fonti" ? txFonti() : txLavoro(params);
    return `${schedeProgramma("tasse")}
      <p class="risposta">${esc(TX.in_breve || "")}</p>
      <p class="nota">${esc(TX.come_leggere || "")}</p>
      <nav class="schede" aria-label="Parti dell'osservatorio">${TX_VISTE.map(([k, t]) => `<a href="${txLink({ v: k })}" ${k === v ? 'aria-current="page"' : ""}>${esc(t)}</a>`).join("")}</nav>
      ${corpo}`;
  }

  // ---------- Reati e sicurezza (dati/script/11_sicurezza.py, testi in temi/sicurezza.yaml) ----------
  const SZ = D.sicurezza || {};
  function sicurezzaVista(params) {
    if (!SZ.italia || !SZ.omicidi) return `${schedeDati("sicurezza")}${vuoto("Dati sulla sicurezza non ancora disponibili.")}`;
    const T = SZ.testi || {}, I = SZ.italia, anni = (o) => Object.keys(o || {}).map(Number).sort((a, b) => a - b), ult = (o) => anni(o).pop();
    const MISURE = { furti_abitazione: ["Furti in casa", "ogni 1.000 famiglie", 1], borseggi: ["Borseggi", "ogni 1.000 abitanti", 1], rapine: ["Rapine", "ogni 1.000 abitanti", 1], omicidi: ["Omicidi", "ogni 100.000 abitanti", 2] };
    const sg = (v, d = 0) => `${Math.abs(v) < 0.5 * 10 ** -d ? "" : v > 0 ? "+" : "−"}${nf(Math.abs(v), d)}`;
    const k = MISURE[params.get("i")] ? params.get("i") : "furti_abitazione", S = I[k], P = I.zona_a_rischio;
    const a1 = ult(S), v1 = S[a1], picco = anni(S).reduce((m, a) => S[a] > S[m] ? a : m), prima = a1 - 1, MM = MISURE[k];
    // grafico: numero indice, primo anno comune = 100
    const comuni = anni(S).filter((a) => P[a] != null), b0 = comuni[0], serie = (o) => comuni.map((a) => 100 * o[a] / o[b0]);
    const sa = serie(S), sp = serie(P), W = 760, H = 280, sx = 46, dx = 14, su = 14, giu = 28, hi = Math.ceil(Math.max(...sa, ...sp) / 50) * 50;
    const x = (i) => sx + i * (W - sx - dx) / (comuni.length - 1), y = (v) => su + (hi - v) * (H - su - giu) / hi;
    const linea = (s, c) => `<polyline class="st-l ${c}" points="${s.map((v, i) => `${x(i).toFixed(1)},${y(v).toFixed(1)}`).join(" ")}"/>`;
    const tacche = []; for (let t = 0; t <= hi; t += 50) tacche.push(t);
    const O = SZ.omicidi, o0 = anni(O)[0], o1 = ult(O), V = SZ.vittime, F = V.vittime.F, M = V.vittime.M, vv = ult(F), v0 = anni(F)[0], PF = V["da partner o familiare"];
    const E = SZ.europa, EO = E.reati.omicidi, NOMI = { IT: "Italia", DE: "Germania", FR: "Francia", ES: "Spagna" };
    const barre = [...Object.entries(NOMI).map(([g, n]) => [n, EO.paesi[g], g]), ["Paese UE a metà classifica", EO.mediana, ""]].sort((a, b) => b[1] - a[1]), topO = Math.max(...barre.map((r) => r[1]));
    const D0 = SZ.denunciati, da = ult(D0.furti), colonne = [2016, 2019, 2022, da].filter((a, i, l) => l.indexOf(a) === i);
    const RD = [["furti", "Furti, tutti"], ["furti_abitazione", "di cui in casa"], ["furti_veicoli", "di cui di veicoli o loro parti"], ["truffe", "Truffe e frodi"], ["droga", "Reati di droga"], ["rapine", "Rapine"], ["violenza_sessuale", "Violenze sessuali"]];
    const anniT = [2005, 2014, 2019, 2022, ult(I.furti_abitazione)].filter((a, i, l) => l.indexOf(a) === i);
    const R = Object.entries(SZ.regioni).sort((a, b) => a[0].localeCompare(b[0], "it")), ar = ult(I.furti_abitazione);
    const sicuri = I.si_sente_sicuro_al_buio, s1 = ult(sicuri), DONNE = [["violenza_fisica_donne", "Violenza fisica"], ["violenza_sessuale_donne", "Violenza sessuale"], ["violenza_coppia_donne", "Violenza nella coppia <span class=\"nota\">tra chi ha o ha avuto un partner</span>"]], ad = anni(I.violenza_fisica_donne);
    return `${schedeDati("sicurezza")}
      <p class="risposta">${esc(T.come_leggere || "")}</p>
      <section class="blocco"><h2>In breve</h2><div class="st-dati">
        <div class="card kpi"><p class="etichetta">Omicidi nel ${o1}</p><p class="st-num">${nf(O[o1], 0)}</p><p class="nota">Nel ${o0} erano ${nf(O[o0], 0)}. Il minimo è del ${anni(O).reduce((m, a) => O[a] < O[m] ? a : m)}, con ${nf(Math.min(...Object.values(O)), 0)}.</p></div>
        <div class="card kpi"><p class="etichetta">Furti in casa nel ${ar}</p><p class="st-num">${nf(I.furti_abitazione[ar], 1)} su 1.000</p><p class="nota">Famiglie colpite in un anno. Nel 2014 erano ${nf(I.furti_abitazione[2014], 1)}, nel 2021 ${nf(I.furti_abitazione[2021], 1)}.</p></div>
        <div class="card kpi"><p class="etichetta">Si sente sicuro al buio, ${s1}</p><p class="st-num">${nf(sicuri[s1], 0)}%</p><p class="nota">Persone che camminano da sole la sera nella propria zona. Nel 2014 erano il ${nf(sicuri[2014], 0)}%, nel 2023 il ${nf(sicuri[2023], 0)}%.</p></div></div></section>
      <section class="card blocco"><h2>I reati aumentano?</h2>
        <div class="segmenti" role="group" aria-label="Reato">${Object.entries(MISURE).map(([q, m]) => `<a class="btn s ${q === k ? "primario" : ""}" href="#/dati/sicurezza?i=${q}" ${q === k ? 'aria-current="true"' : ""}>${m[0]}</a>`).join("")}</div>
        <div class="avviso info" style="margin-top:16px"><p>${MM[0]} nel ${a1}: <strong>${nf(v1, MM[2])}</strong> ${MM[1]}. Un anno prima ${nf(S[prima], MM[2])}. Il massimo dal ${anni(S)[0]} è del ${picco}: ${nf(S[picco], MM[2])}.</p></div>
        <div class="st-legenda" style="margin-top:16px"><span class="st-leg it">${MM[0]}</span><span class="st-leg alt">Famiglie che vedono la zona a rischio</span></div>
        <div class="sc-scroll" tabindex="0" role="region" aria-label="Grafico, scorre in orizzontale"><svg class="st-grafico" viewBox="0 0 ${W} ${H}" role="img" aria-label="${MM[0]} e percezione del rischio, ${b0} uguale a 100: nel ${comuni[comuni.length - 1]} ${nf(sa[sa.length - 1], 0)} e ${nf(sp[sp.length - 1], 0)}">
          ${tacche.map((t) => `<line class="sc-g" x1="${sx}" x2="${W - dx}" y1="${y(t).toFixed(1)}" y2="${y(t).toFixed(1)}"/><text class="sc-a" x="${sx - 6}" y="${(y(t) + 4).toFixed(1)}" text-anchor="end">${t}</text>`).join("")}
          ${comuni.map((a, i) => a % 5 === 0 ? `<text class="sc-a" x="${x(i).toFixed(1)}" y="${H - 8}" text-anchor="${i ? "middle" : "start"}">${a}</text>` : "").join("")}${linea(sp, "alt")}${linea(sa, "it")}</svg></div>
        <p class="nota">Il ${b0} vale 100: una linea a 150 vuol dire metà in più di allora. ${esc(T.paura || "")} ${esc(T.andamento || "")}</p>
        <div class="tabella-scorre" tabindex="0" role="region" aria-label="Reati e percezione per anno, scorre in orizzontale"><table class="tabella"><thead><tr><th>Misura</th>${anniT.map((a) => `<th class="num">${a}</th>`).join("")}</tr></thead>
        <tbody>${[...Object.entries(MISURE), ["zona_a_rischio", ["Vede la zona a rischio", "% delle famiglie", 0]], ["si_sente_sicuro_al_buio", ["Si sente sicuro al buio", "% delle persone", 0]]].map(([q, m]) => `<tr><td class="principale">${m[0]} <span class="nota">${m[1]}</span></td>${anniT.map((a) => `<td class="num">${I[q][a] == null ? "—" : nf(I[q][a], m[2])}</td>`).join("")}</tr>`).join("")}</tbody></table></div></section>
      <section class="blocco"><h2>Denunciati non vuol dire commessi</h2><p>${esc(T.denunce || "")}</p>
        <ul class="tx-barre">${SZ.quota.map((r) => `<li><span class="tx-nome">${esc(r.reato.charAt(0).toUpperCase() + r.reato.slice(1))}</span><span class="tx-asse" aria-hidden="true"><span class="tx-contr" style="width:${r.denunciati_pct}%"></span></span><span class="num"><strong>${nf(r.denunciati_pct, 0)} su 100</strong></span></li>`).join("")}</ul>
        <p class="nota">Vittime che hanno denunciato, ogni 100: casi riusciti e tentati, ${esc(SZ.quota[0].periodo)}.</p>
        <h3>I reati denunciati, anno per anno</h3><div class="tabella-scorre" tabindex="0" role="region" aria-label="Reati denunciati, scorre in orizzontale"><table class="tabella"><thead><tr><th>Reato</th>${colonne.map((a) => `<th class="num">${a}</th>`).join("")}<th class="num">Dal ${colonne[0]}</th></tr></thead>
        <tbody>${RD.filter(([q]) => D0[q]).map(([q, t]) => `<tr><td class="principale">${t}</td>${colonne.map((a) => `<td class="num">${D0[q][a] == null ? "—" : nf(D0[q][a], 0)}</td>`).join("")}<td class="num"><strong>${D0[q][colonne[0]] && D0[q][da] ? sg(100 * (D0[q][da] / D0[q][colonne[0]] - 1)) + "%" : "—"}</strong></td></tr>`).join("")}</tbody></table></div>
        <p class="nota">${esc(T.violenza_sessuale || "")}</p></section>
      <section class="card blocco"><h2>Gli omicidi</h2><p>${esc(T.omicidi || "")}</p>
        <div class="tabella-box"><table class="tabella a-card"><thead><tr><th>Vittime</th><th class="num">${v0}</th><th class="num">2019</th><th class="num">${vv}</th><th class="num">Dal ${v0}</th></tr></thead>
        <tbody>${[["Uomini", M], ["Donne", F]].map(([n, o]) => `<tr><td class="principale">${n}</td><td class="num" data-etichetta="${v0}">${o[v0]}</td><td class="num" data-etichetta="2019">${o[2019]}</td><td class="num" data-etichetta="${vv}"><strong>${o[vv]}</strong></td><td class="num" data-etichetta="Dal ${v0}">${sg(100 * (o[vv] / o[v0] - 1))}%</td></tr>`).join("")}</tbody></table></div>
        <div class="avviso info"><p>Nel ${vv}, su ${F[vv]} donne uccise, <strong>${PF.F[vv]}</strong> sono morte per mano del partner, dell'ex o di un familiare: ${nf(100 * PF.F[vv] / F[vv], 0)} su 100. Tra gli uomini sono ${PF.M[vv]} su ${M[vv]}: ${nf(100 * PF.M[vv] / M[vv], 0)} su 100.</p></div>
        <p class="nota">${esc(T.omicidi_caso || "")}</p></section>
      <section class="blocco"><h2>La violenza contro le donne</h2><p>${esc(T.donne || "")}</p>
        <div class="tabella-box"><table class="tabella a-card"><thead><tr><th>Donne che l'hanno subita, %</th>${ad.map((a) => `<th class="num">${a}</th>`).join("")}</tr></thead>
        <tbody>${DONNE.map(([q, t]) => `<tr><td class="principale">${t}</td>${ad.map((a) => `<td class="num" data-etichetta="${a}">${I[q][a] == null ? "—" : nf(I[q][a], 1)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>
        <div class="avviso"><div class="avviso-titolo">${icona("phone")}Serve aiuto?</div><p>${esc(T.aiuto || "")}</p></div></section>
      <section class="card blocco"><h2>Con l'Europa</h2><p>${esc(T.europa || "")}</p>
        <div class="avviso info"><p>Nel ${E.anno} in Italia ci sono stati ${nf(EO.paesi.IT, 2)} omicidi ogni 100.000 abitanti: siamo al <strong>${EO.posto}° posto su ${EO.n}</strong> paesi UE (1° = più omicidi).</p></div>
        <ul class="tx-barre">${barre.map(([n, v, g]) => `<li><span class="tx-nome">${g === "IT" ? `<strong>${n}</strong>` : n}</span><span class="tx-asse" aria-hidden="true"><span class="${g === "IT" ? "tx-stato" : "tx-contr"}" style="width:${(v / topO * 100).toFixed(1)}%"></span></span><span class="num"><strong>${nf(v, 2)}</strong></span></li>`).join("")}</ul>
        <details class="tx-dettaglio"><summary>Gli altri reati, da leggere con cautela</summary><div class="tabella-box"><table class="tabella a-card"><thead><tr><th>Denunciati ogni 100.000 abitanti</th><th class="num">Italia</th><th class="num">Germania</th><th class="num">Francia</th><th class="num">Spagna</th><th class="num">Paese UE a metà classifica</th></tr></thead>
        <tbody>${RD.filter(([q]) => E.reati[q]).map(([q, t]) => `<tr><td class="principale">${t}</td>${["IT", "DE", "FR", "ES"].map((g) => `<td class="num" data-etichetta="${NOMI[g]}">${E.reati[q].paesi[g] == null ? "—" : nf(E.reati[q].paesi[g], 0)}</td>`).join("")}<td class="num" data-etichetta="Metà classifica">${nf(E.reati[q].mediana, 0)}</td></tr>`).join("")}</tbody></table></div><p class="nota">${esc(T.europa_altri || "")}</p></details></section>
      <section class="blocco"><h2>Regione per regione</h2><p>${esc(T.territori || "")}</p>
        <details class="tx-dettaglio"><summary>Tutte le regioni, ${ar}</summary><div class="tabella-box"><table class="tabella a-card"><thead><tr><th>Regione</th><th class="num">Furti in casa <span class="nota">su 1.000 famiglie</span></th><th class="num">Borseggi <span class="nota">su 1.000 abitanti</span></th><th class="num">Rapine <span class="nota">su 1.000 abitanti</span></th><th class="num">Si sente sicuro al buio</th></tr></thead>
        <tbody>${[["Italia", I], ...R].map(([n, r]) => `<tr ${n === "Italia" ? 'class="tx-scelta"' : ""}><td class="principale">${esc(n)}</td>${[["furti_abitazione", "Furti in casa"], ["borseggi", "Borseggi"], ["rapine", "Rapine"]].map(([q, e]) => `<td class="num" data-etichetta="${e}">${(r[q] || {})[ar] == null ? "—" : nf(r[q][ar], 1)}</td>`).join("")}<td class="num" data-etichetta="Si sente sicuro">${(r.si_sente_sicuro_al_buio || {})[ar] == null ? "—" : nf(r.si_sente_sicuro_al_buio[ar], 0) + "%"}</td></tr>`).join("")}</tbody></table></div></details>
        <details class="tx-dettaglio"><summary>Tutte le province, ${SZ.province.anno}</summary><p class="nota">${esc(T.province || "")} È l'ultimo anno con i dati di tutta Italia.</p><div class="tabella-box"><table class="tabella a-card"><thead><tr><th>Provincia</th><th class="num">Furti, tutti</th><th class="num">Furti in casa</th><th class="num">Rapine</th></tr></thead>
        <tbody>${SZ.province.righe.map((r) => `<tr><td class="principale">${esc(r[0])}</td><td class="num" data-etichetta="Furti, tutti">${nf(r[1], 0)}</td><td class="num" data-etichetta="Furti in casa">${nf(r[2], 0)}</td><td class="num" data-etichetta="Rapine">${nf(r[3], 0)}</td></tr>`).join("")}</tbody></table></div></details></section>
      <div class="avviso"><div class="avviso-titolo">${icona("info")}Non è una pagella</div><p>${esc(T.governi || "")}</p></div>
      <p class="nota" style="margin-top:16px">${esc(T.limiti || "")}</p>
      <p class="nota">Fonti: ${ext("https://www.istat.it/statistiche-per-temi/focus/benessere-e-sostenibilita/la-misurazione-del-benessere-bes/gli-indicatori-del-bes/", "Istat, indicatori BES")}; ${ext("https://www.istat.it/comunicato-stampa/reati-contro-la-persona-e-contro-la-proprieta-vittime-ed-eventi-2022-2023/", "Istat, vittime dei reati")}; ${ext("https://ec.europa.eu/eurostat/databrowser/view/crim_off_cat/default/table", "Eurostat, reati registrati")}; ${ext("https://ec.europa.eu/eurostat/databrowser/view/crim_hom_vrel/default/table", "Eurostat, vittime di omicidio")}; ${ext("https://ec.europa.eu/eurostat/databrowser/view/crim_gen_reg/default/table", "Eurostat, province")}. Programma: ${ext(repo + "/blob/main/dati/script/11_sicurezza.py", "dati/script/11_sicurezza.py")}.</p>`;
  }

  // ---------- Voti alla Camera (dati/script/12_voti_camera.py, testi in temi/voti.yaml) ----------
  const VC = D.voti_camera || {};
  const VC_POS = { f: "Sì", c: "No", a: "Astenuto", d: "Diviso", "": "Non ha votato" };
  const VC_TIPI = { finale: "Voto finale", fiducia: "Fiducia", sfiducia: "Sfiducia", mozione: "Mozione" };
  const vcSu = (x) => nf(x, x > 99 && x < 100 ? 1 : 0);
  const vcTitolo = (v) => { const t = v.titolo.replace(/^\W*S\.\s*[\d\-B.]+\W+/, "").replace(/^Conversione in legge, con modificazioni, del/, "Conversione del").replace(/^Conversione in legge del/, "Conversione del"); return t.charAt(0).toUpperCase() + t.slice(1); };
  const vcCorto = (t) => t.length > 170 ? t.slice(0, 170).replace(/\s+\S*$/, "") + "…" : t;
  // singolare e plurale insieme («scuola» trova «scuole» e «scolastico»)
  const VC_ALTRE = { scuol: ["scolastic"], tass: ["tribut", "fiscal"], pont: ["collegamento stabile"], strett: ["collegamento stabile"] };
  const vcTrova = (w) => { const r = w.length >= 5 ? w.replace(/[aeiou]$/, "") : w, re = new RegExp(r.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + (r === w ? "" : "[aeiou]?(?![a-zàèéìòù])")); return (t) => re.test(t) || (VC_ALTRE[r] || []).some((x) => t.includes(x)); };
  function vcFiltrati() {
    const q = ($("#vc-cerca") ? $("#vc-cerca").value : "").toLowerCase().trim().split(/\s+/).filter((w) => w && !["sul", "sullo", "sulla", "di", "del", "della", "il", "la", "lo"].includes(w)).map(vcTrova), t = $("#vc-tipo") ? $("#vc-tipo").value : "";
    return VC.voti.filter((v) => (!t || (t === "legge" ? v.legge : t === "divisi" ? Object.values(v.pos).includes("d") : v.tipo === t)) && q.every((f) => f(`${v.titolo} ${v.atto} ${v.data}`.toLowerCase())));
  }
  function vcVoce(v) {
    const t = vcTitolo(v), g = Object.keys(VC.nomi).filter((k) => v.gruppi[k]), per = (p) => g.filter((k) => v.pos[k] === p).map((k) => VC.nomi[k]);
    const riga = ["f", "c", "a", "d"].map((p) => [VC_POS[p], per(p)]).filter((x) => x[1].length).map(([n, l]) => `<strong>${n}:</strong> ${esc(l.join(", "))}`).join(". ");
    return `<li class="card"><p class="etichetta">${esc(VC_TIPI[v.tipo])} · ${dataBreve(v.data)}${v.atto ? ` · A.C. ${esc(v.atto)}` : ""}</p>
      <h3>${esc(vcCorto(t))}</h3>
      <p>${(v.ok ? "Approvat" : "Respint") + (/^Mozione/.test(t) ? "a" : "o")}: ${nf(v.voti[0], 0)} sì, ${nf(v.voti[1], 0)} no, ${v.voti[2] === 1 ? "1 astenuto" : nf(v.voti[2], 0) + " astenuti"}.${v.legge ? ` ${esc(v.legge)}.` : ""}</p>
      ${riga ? `<p class="nota">${riga}.</p>` : `<p class="nota">${v.segreto ? "Voto segreto: non si sa come ha votato ogni gruppo." : "Il dettaglio per gruppo non è disponibile."}</p>`}
      ${g.length ? `<details class="tx-dettaglio"><summary>Numeri per gruppo</summary>${t.length > 170 ? `<p class="nota">${esc(t)}</p>` : ""}<div class="tabella-scorre" tabindex="0" role="region" aria-label="Voti per gruppo, scorre in orizzontale"><table class="tabella"><thead><tr><th>Gruppo</th><th class="num">Sì</th><th class="num">No</th><th class="num">Astenuti</th><th class="num">Non hanno votato</th></tr></thead>
        <tbody>${g.map((k) => `<tr><td class="principale">${esc(VC.nomi[k])}</td>${v.gruppi[k].map((n) => `<td class="num">${n}</td>`).join("")}</tr>`).join("")}</tbody></table></div></details>` : ""}
      <p class="nota">${ext(v.link, "Scheda ufficiale della Camera")}</p></li>`;
  }
  let vcQuanti = 10;
  function aggiornaVoti() {
    const l = vcFiltrati();
    $("#vc-conto").textContent = l.length === 1 ? "1 votazione" : `${nf(l.length, 0)} votazioni`;
    $("#vc-elenco").innerHTML = l.length ? l.slice(0, vcQuanti).map(vcVoce).join("") : `<li>${vuoto("Nessun voto con queste parole. Prova con una parola sola, per esempio «scuola».")}</li>`;
    $("#vc-altri").hidden = l.length <= vcQuanti;
    icone();
  }
  function votiVista(params) {
    if (!VC.voti || !VC.voti.length) return `${schedeDati("voti")}${vuoto("Voti alla Camera non ancora disponibili.")}`;
    vcQuanti = 10;
    const T = VC.testi || {}, F = VC.voti.filter((v) => v.tipo === "finale"), FI = VC.voti.filter((v) => v.tipo === "fiducia"), SF = VC.voti.filter((v) => v.tipo === "sfiducia");
    const noZero = F.filter((v) => v.voti[1] === 0).length, G = Object.keys(VC.insieme), k = G.includes(params.get("g")) ? params.get("g") : G[0];
    const R = G.filter((x) => x !== k && VC.insieme[k][x][1] >= 20).map((x) => [x, 100 * VC.insieme[k][x][0] / VC.insieme[k][x][1], VC.insieme[k][x][1]]).sort((a, b) => b[1] - a[1]);
    const tot = (g) => "fcad".split("").reduce((s, p) => s + VC.scelte[g][p], 0), pc = (g, p) => nf(100 * VC.scelte[g][p] / tot(g), 0);
    return `${schedeDati("voti")}
      <p class="risposta">${esc(T.come_leggere || "")}</p>
      <section class="blocco"><h2>In breve</h2><div class="st-dati">
        <div class="card kpi"><p class="etichetta">Voti finali</p><p class="st-num">${nf(F.length, 0)}</p><p class="nota">Dal ${dataBreve(VC.voti[VC.voti.length - 1].data)} al ${dataBreve(VC.voti[0].data)}. Tutte le votazioni in Aula, con gli emendamenti, sono ${nf(VC.tutte, 0)}.</p></div>
        <div class="card kpi"><p class="etichetta">Senza nessun no</p><p class="st-num">${nf(100 * noZero / F.length, 0)} su 100</p><p class="nota">${nf(noZero, 0)} testi approvati senza voti contrari, spesso accordi internazionali.</p></div>
        <div class="card kpi"><p class="etichetta">Voti di fiducia</p><p class="st-num">${nf(FI.length, 0)}</p><p class="nota">${FI.every((v) => v.ok) ? "Il Governo li ha vinti tutti." : `Vinti ${FI.filter((v) => v.ok).length}.`} Le mozioni di sfiducia votate sono ${SF.length}, ${SF.some((v) => v.ok) ? `approvate ${SF.filter((v) => v.ok).length}` : "tutte respinte"}.</p></div></div></section>
      <section class="blocco"><h2>Cerca una legge</h2><p>${esc(T.elenco || "")}</p>
        <div class="filtri-barra"><label class="campo largo">Cerca<input type="search" id="vc-cerca" value="${esc(params.get("q") || "")}" placeholder="es. scuola, bilancio, sicurezza"></label>
        <label class="campo">Mostra<select id="vc-tipo"><option value="">Tutti i voti</option><option value="finale">Voti finali</option><option value="legge">Già diventati legge</option><option value="fiducia">Voti di fiducia</option><option value="sfiducia">Mozioni di sfiducia</option><option value="divisi">Un gruppo si è diviso</option></select></label></div>
        <p class="nota" id="vc-conto" role="status"></p><ul class="vc-elenco" id="vc-elenco"></ul><button class="btn" id="vc-altri" type="button">Mostra altri 10</button>
        <details class="tx-dettaglio"><summary>Che cosa sono fiducia e sfiducia</summary><p>${esc(T.fiducia || "")} ${esc(T.sfiducia || "")}</p></details></section>
      <section class="card blocco" id="vc-insieme"><h2>Chi vota allo stesso modo</h2><p>${esc(T.insieme || "")}</p>
        <div class="segmenti" role="group" aria-label="Gruppo">${G.map((g) => `<a class="btn s ${g === k ? "primario" : ""}" href="#/dati/voti?g=${encodeURIComponent(g)}" ${g === k ? 'aria-current="true"' : ""}>${esc(VC.nomi[g])}</a>`).join("")}</div>
        <div class="avviso info" style="margin-top:16px"><p>Su 100 voti finali, <strong>${esc(VC.nomi[k])}</strong> ha votato come <strong>${esc(VC.nomi[R[0][0]])}</strong> ${vcSu(R[0][1])} volte e come <strong>${esc(VC.nomi[R[R.length - 1][0]])}</strong> ${nf(R[R.length - 1][1], 0)} volte.</p></div>
        <ul class="tx-barre">${R.map(([g, v]) => `<li><span class="tx-nome">${esc(VC.nomi[g])}</span><span class="tx-asse" aria-hidden="true"><span class="tx-contr" style="width:${v.toFixed(1)}%"></span></span><span class="num"><strong>${vcSu(v)} su 100</strong></span></li>`).join("")}</ul>
        <p class="nota">${nf(VC.base, 0)} voti finali. ${esc(T.trattati || "")}</p></section>
      <section class="blocco"><h2>Sì, no o astenuto</h2><p>${esc(T.gruppi || "")}</p>
        <div class="tabella-scorre" tabindex="0" role="region" aria-label="Scelte dei gruppi, scorre in orizzontale"><table class="tabella"><thead><tr><th>Su 100 voti finali</th><th class="num">Sì</th><th class="num">No</th><th class="num">Astenuto</th><th class="num">Diviso</th></tr></thead>
        <tbody>${G.map((g) => `<tr><td class="principale">${esc(VC.nomi[g])}</td>${["f", "c", "a", "d"].map((p) => `<td class="num">${pc(g, p)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>
        <p class="nota">Accordi internazionali esclusi. ${esc(T.assenze || "")}</p></section>
      <div class="avviso"><div class="avviso-titolo">${icona("info")}Non è una pagella</div><p>${esc(T.non_pagella || "")}</p></div>
      <p class="nota" style="margin-top:16px">${esc(T.limiti || "")}</p>
      <p class="nota">Fonti: ${ext("https://dati.camera.it/", "Camera dei deputati, dati aperti")}; ${ext("https://documenti.camera.it/apps/votazioni/votazionitutte/formVotazioni.asp?Legislatura=19", "schede ufficiali delle votazioni")}. Programma: ${ext(repo + "/blob/main/dati/script/12_voti_camera.py", "dati/script/12_voti_camera.py")}.</p>`;
  }

  // ---------- Promesse e voti (temi/promesse_scelte.yaml, temi/promesse_esiti.yaml; esiti calcolati da sistema/esporta_web.py) ----------
  const PV = D.promesse || {};
  const PV_ESITI = { coerente: ["favorevole", "circle-check", "Voto coerente"], contrario: ["attenzione", "circle-x", "Voto contrario"], mai: ["", "circle-dashed", "Mai votato"], dubbio: ["", "circle-help", "Non si può dire"] };
  const PV_NOMI = { azione: "Azione e Italia Viva", pd: "Partito Democratico", centrodestra: "Centrodestra" };
  const PV_STATI = { "legame chiaro": "c'è una legge specifica", "solo in parte": "le leggi votate fanno solo una parte della promessa", "solo in leggi con molte cose": "la promessa è dentro leggi che parlano di molte cose", "dubbio": "il legame con le leggi è dubbio", "mai votato": "non è mai stata votata" };
  const PV_PROPOSTA = { "sì": "sì", "si": "sì", "in parte": "sì, ma copre solo una parte", "no": "non trovata" };
  const PV_VERSO = { fa: "Fa la cosa promessa", contrario: "Va nel verso opposto", "in parte": "Ne fa una parte" };
  const pvFrase = (f) => { const s = f === f.toUpperCase() ? f.toLowerCase().replace("costituzione", "Costituzione").replace("stato", "Stato").replace("titolo v ", "Titolo V ") : f; return s.charAt(0).toUpperCase() + s.slice(1); };
  function pvMotivo(p, g) {
    if (g.esito !== "dubbio") return "";
    return { lettori: `i due lettori non concordano. Per uno ${PV_STATI[p.letture[0]]}; per l'altro ${PV_STATI[p.letture[1]]}.`, parte: "le leggi votate fanno solo una parte della promessa.", molte: "la promessa è dentro leggi che parlano di molte cose, e il voto riguarda tutto il testo.",
      legame: "il legame tra la promessa e le leggi votate è dubbio.", astenuto: "il gruppo si è astenuto.", diviso: "il gruppo si è diviso.", assente: "il gruppo non ha votato.", "voti opposti": "il gruppo ha votato in modi diversi su leggi diverse." }[g.motivo] || "";
  }
  function pvLegge(l, p) {
    const verso = (x) => [...new Set(x.map((y) => y.split(", ")[0]))], uno = !l.letture[0].length || !l.letture[1].length, a = verso(l.letture[0]), b = verso(l.letture[1]);
    const tutti = [...new Set([...a, ...b])], molte = l.letture.flat().some((x) => x.endsWith("molte cose"));
    const voti = l.voti.map((i) => VC.voti.find((v) => v.id === i)).filter(Boolean);
    const num = (voti.find((v) => v.legge) || {}).legge;
    return `<li><h4>${esc(l.nome)}${num && !/^Legge/.test(l.nome) ? `, convertito nella legge ${esc(num.replace(/^Legge /, ""))}` : ""}</h4>
      <p>${esc(l.contenuto)} <span class="nota">(${esc(l.articolo)})</span></p>
      <p class="nota">${tutti.length === 1 ? PV_VERSO[tutti[0]] : "I lettori non concordano sul verso"}.${molte ? " La legge parla anche di altro." : ""}${uno ? " Collegata da un solo lettore." : ""}</p>
      ${voti.map((v) => { const per = (x) => p.gruppi.filter((g) => (v.pos[g.g] || "") === x).map((g) => VC.nomi[g.g]); return `<p class="nota">Voto finale, ${dataBreve(v.data)}. ${["f", "c", "a", "d", ""].map((x) => [VC_POS[x], per(x)]).filter((x) => x[1].length).map(([n, q]) => `<strong>${n}:</strong> ${esc(q.join(", "))}`).join(". ")}. ${ext(v.link, "Scheda del voto")}</p>`; }).join("")}
      <p class="nota">${ext(l.fonte, "Testo ufficiale")}</p></li>`.replace("convertito nella legge Legge", "convertito nella legge");
  }
  function pvVoce(s, p, perTema) {
    const uguali = new Set(p.gruppi.map((g) => g.esito + g.motivo)).size === 1, atti = p.gruppi.filter((g) => g.atti.length);
    const prop = [...new Set(p.gruppi.map((g) => g.proposta))].map((e) => [e, p.gruppi.filter((g) => g.proposta === e).map((g) => VC.nomi[g.g])]);
    const blocchi = uguali ? [[p.gruppi[0], p.gruppi.map((g) => VC.nomi[g.g])]] : p.gruppi.map((g) => [g, [VC.nomi[g.g]]]);
    return `<li class="card"><p class="etichetta">${esc(perTema ? s.nome : p.tema)}</p>
      <h3>«${esc(pvFrase(p.frase))}»</h3>
      <p class="nota">${ext(`${s.link}#page=${p.pagina}`, `Programma 2022, pagina ${p.pagina}`)}</p>
      ${blocchi.map(([g, n]) => `<div class="pv-esito">${chip(PV_ESITI[g.esito])}<p>${n.length > 1 || p.gruppi.length > 1 ? `<strong>${esc(n.join(", "))}</strong>` : ""}${pvMotivo(p, g) ? `${p.gruppi.length > 1 ? ": " : ""}${esc(p.gruppi.length > 1 ? pvMotivo(p, g) : pvMotivo(p, g).replace(/^./, (c) => c.toUpperCase()))}` : g.esito === "coerente" || g.esito === "contrario" ? `${p.gruppi.length > 1 ? ": " : ""}${esc(pvCome(p, g, p.gruppi.length > 1))}` : p.gruppi.length > 1 ? "" : "Nessun voto finale della Camera su questa promessa."}</p></div>`).join("")}
      ${p.note.map((n) => `<div class="avviso info"><p>${esc(n.testo)}${n.fonti.length ? ` ${n.fonti.map((f) => ext(f.link, esc(f.nome))).join(" ")}` : ""}</p></div>`).join("")}
      <p><strong>Un suo deputato ha presentato una proposta di legge?</strong> ${prop.map(([e, n]) => p.gruppi.length > 1 ? `${esc(n.join(", "))}: ${PV_PROPOSTA[e] || esc(e)}` : (PV_PROPOSTA[e] || e).replace(/^./, (c) => c.toUpperCase())).join(". ")}.</p>
      ${p.leggi.length ? `<details class="tx-dettaglio"><summary>${p.leggi.length === 1 ? "La legge e il voto" : `Le ${p.leggi.length} leggi e i voti`}</summary><ul class="pv-leggi">${p.leggi.map((l) => pvLegge(l, p)).join("")}</ul></details>` : ""}
      ${atti.length ? `<details class="tx-dettaglio"><summary>Le proposte di legge presentate</summary><ul class="pv-leggi">${[...new Map(atti.flatMap((g) => g.atti.map((a) => [a.atto, a]))).values()].map((a) => `<li><p>${p.gruppi.length > 1 ? `<strong>${esc(atti.filter((g) => g.atti.some((x) => x.atto === a.atto)).map((g) => VC.nomi[g.g]).join(", "))}.</strong> ` : ""}${esc(a.contenuto)}</p><p class="nota">${dataBreve(a.data)}. ${ext(a.link, `Atto Camera ${a.atto}`)}</p></li>`).join("")}</ul></details>` : ""}
      ${p.altra ? `<p class="nota">Un lettore avrebbe scelto un'altra promessa: «${esc(p.altra)}». Vale quella che nel programma viene prima.</p>` : ""}</li>`;
  }
  // come ha votato il gruppo sulle sole leggi specifiche che decidono l'esito
  function pvCome(p, g, minuscolo) {
    const L = p.leggi.filter((l) => ["fa, specifica", "contrario, specifica"].includes(l.letture[0].join()) && l.letture[0].join() === l.letture[1].join());
    const fa = L.every((l) => l.letture[0][0].startsWith("fa")), si = (g.esito === "coerente") === fa, t = `${si ? "sì" : "no"} a ${L.length > 1 ? "leggi che" : "una legge che"} ${fa ? (L.length > 1 ? "fanno la cosa promessa" : "fa la cosa promessa") : (L.length > 1 ? "vanno nel verso opposto" : "va nel verso opposto")}: ${L.map((l) => l.nome.charAt(0).toLowerCase() + l.nome.slice(1)).join(" e ")}.`;
    return minuscolo ? t : t.charAt(0).toUpperCase() + t.slice(1);
  }
  function promesseVista(params) {
    if (!PV.programmi || !VC.voti) return `${schedeDati("promesse")}${vuoto("Promesse e voti non ancora disponibili.")}`;
    const T = PV.testi, S = PV.programmi.map((x) => ({ ...x, nome: PV_NOMI[x.id] || x.nome })).sort((a, b) => a.nome.localeCompare(b.nome, "it")), temi = S[0].promesse.map((p) => p.tema), ti = parseInt(params.get("tema"), 10);
    const tema = temi[ti - 1], s = S.find((x) => x.id === params.get("p")) || S[0], tutte = S.flatMap((x) => x.promesse);
    const casi = { si: tutte.filter((p) => p.gruppi.some((g) => g.esito === "coerente" || g.esito === "contrario")).length, mai: tutte.filter((p) => p.gruppi[0].esito === "mai").length };
    const voci = tema ? S.map((x) => pvVoce(x, x.promesse.find((p) => p.tema === tema), true)) : s.promesse.map((p) => pvVoce(s, p, false));
    return `${schedeDati("promesse")}
      <p class="risposta">${esc(T.intro)}</p>
      <div class="avviso"><div class="avviso-titolo">${icona("info")}Da sapere prima</div><p>${esc(T.maggioranza)}</p></div>
      <section class="blocco"><h2>In breve</h2><div class="st-dati">
        <div class="card kpi"><p class="etichetta">Confronto possibile</p><p class="st-num">${casi.si} su ${tutte.length}</p><p class="nota">C'è una legge specifica su quella promessa e un voto finale.</p></div>
        <div class="card kpi"><p class="etichetta">Mai votate</p><p class="st-num">${casi.mai} su ${tutte.length}</p><p class="nota">La Camera non ha fatto nessun voto finale.</p></div>
        <div class="card kpi"><p class="etichetta">Non si può dire</p><p class="st-num">${tutte.length - casi.si - casi.mai} su ${tutte.length}</p><p class="nota">Legge parziale, legge con molte cose o lettori in disaccordo.</p></div></div></section>
      <section class="blocco" id="pv-scelta"><h2>Le promesse</h2>
        <p class="nota">Guarda un programma</p><div class="segmenti" role="group" aria-label="Programma">${S.map((x) => `<a class="btn s ${!tema && x === s ? "primario" : ""}" href="#/dati/promesse?p=${x.id}" ${!tema && x === s ? 'aria-current="true"' : ""}>${esc(x.nome)}</a>`).join("")}</div>
        <div class="filtri-barra"><label class="campo">Oppure confronta tutti su un tema<select id="pv-tema"><option value="">Scegli un tema</option>${temi.map((x, i) => `<option value="${i + 1}" ${x === tema ? "selected" : ""}>${esc(x)}</option>`).join("")}</select></label></div>
        <h3 id="pv-titolo" tabindex="-1">${esc(tema || s.nome)}</h3>${!tema && s.gruppi !== s.nome ? `<p class="nota">Gruppi alla Camera: ${esc(s.gruppi)}.</p>` : ""}
        <ul class="vc-elenco">${voci.join("")}</ul></section>
      <section class="card blocco"><h2>Che cosa vogliono dire gli esiti</h2><dl class="pv-legenda">${["coerente", "contrario", "mai", "dubbio"].map((k) => `<dt>${chip(PV_ESITI[k])}</dt><dd>${esc(T.esiti[k])}</dd>`).join("")}</dl></section>
      <div class="avviso"><div class="avviso-titolo">${icona("info")}Non è una pagella</div><p>${esc(T.non_pagella)}</p></div>
      <section class="blocco"><h2>Come abbiamo scelto</h2><p>${esc(T.scelta)} ${ext(repo + "/blob/main/temi/promesse_regola.md", "Leggi la regola")}</p>
        <details class="tx-dettaglio"><summary>I limiti di questo confronto</summary><ul>${T.limiti.map((x) => `<li>${esc(x)}</li>`).join("")}</ul></details></section>
      <p class="nota">Fonti: ${ext("https://dait.interno.gov.it/elezioni/trasparenza/elezioni-politiche-2022", "Ministero dell'Interno, programmi depositati")}; ${ext("https://dati.camera.it/", "Camera dei deputati")}; ${ext("https://www.normattiva.it/", "Normattiva")}. Tutti i voti: <a href="#/dati/voti">Voti alla Camera</a>.</p>`;
  }

  // ---------- Promesse mantenute (temi/mantenute_esiti.yaml; esiti calcolati da sistema/esporta_web.py con temi/mantenute_regola.md) ----------
  const PM = D.mantenute || {};
  const PM_ESITI = { "Fatta": ["favorevole", "circle-check", "Fatta"], "Fatta in parte": ["", "circle-dot", "Fatta in parte"], "Avviata": ["", "clock", "Avviata"], "Fermata": ["", "ban", "Fermata"], "Non fatta": ["", "circle-dashed", "Non fatta"], "Non si può dire": ["", "circle-help", "Non si può dire"] };
  const pmNum = (c, i) => { const d = Math.abs(c.v) >= 1000 ? 0 : i.unita === "miliardi di euro" ? 2 : 1; return c.v.toLocaleString("it-IT", { minimumFractionDigits: d, maximumFractionDigits: d, useGrouping: "always" }) + (i.unita === "%" ? "%" : ""); };
  const pmAnno = (c, i) => (i.scolastico ? `${c.anno}/${String(c.anno + 1).slice(2)}` : c.anno) + (c.flag.includes("p") ? ", provvisorio" : "");
  function pmDato(i) {
    const voci = [["prec", "Prima"], ["base", i.base.anno === 2022 ? "Nel 2022" : "Ultimo dato prima del governo"], ["ultimo", "Ultimo dato"]].filter(([k]) => i[k]);
    const ue = i.ue ? `<p class="nota">${esc(i.ue_nome)}: ${pmNum(i.ue.base, i)} nel ${i.ue.base.anno}, ${pmNum(i.ue.ultimo, i)} nel ${i.ue.ultimo.anno}.</p>` : "";
    return `<li><p><strong>${esc(i.nome)}</strong>${["%", "posti", "nati", "minori"].includes(i.unita) ? "" : ` <span class="nota">(${esc(i.unita)})</span>`}</p>
      <dl class="pm-num">${voci.map(([k, n]) => `<div><dt>${n}<span>${k === "base" && i.base.anno === 2022 ? "" : pmAnno(i[k], i)}</span></dt><dd>${pmNum(i[k], i)}</dd></div>`).join("")}</dl>${ue}<p class="nota">Fonte: ${esc(i.fonte)}.</p></li>`;
  }
  function pmParte(p, sola) {
    const diversi = p.letture[0] !== p.letture[1];
    return `<div class="pm-parte">${sola ? "" : `<h4>${esc(p.nome)}</h4><p>${chip(PM_ESITI[p.esito])}</p>`}<p>${esc(p.motivo)}</p>
      ${diversi ? `<ul>${[0, 1].map((n) => `<li><strong>${n ? "Secondo" : "Primo"} lettore: ${esc(p.letture[n])}.</strong> ${esc(n ? p.lettura_b : p.lettura_a)}</li>`).join("")}</ul>` : ""}
      ${p.prima ? `<p><strong>Che cosa c'era già.</strong> ${esc(p.prima)}</p>` : ""}${p.contro ? `<p><strong>Perché si può non essere d'accordo.</strong> ${esc(p.contro)}</p>` : ""}</div>`;
  }
  const pmLink = (h) => h.replace(/<a href="([^"]+)">(.*?)<\/a>/g, (_, u, t) => `<a href="${u}" target="_blank" rel="noopener">${t}<span class="vh"> (si apre in una nuova scheda)</span></a>`);
  function pmVoce(p, n) {
    const sola = p.parti.length === 1, incerte = p.parti.some((q) => q.esito === "Non si può dire");
    const perche = p.fermata_da ? `Fermata ${p.fermata_da}.` : p.esito === "Non si può dire" ? "I due lettori non concordano su una parte, e l'esito complessivo dipende da quella." : incerte ? "Su una parte i lettori non concordano, ma l'esito complessivo non cambia." : "";
    const soldi = p.soldi.length ? `<ul class="pv-leggi">${p.soldi.map((s) => `<li><p><strong>Soldi ${esc(s.tipo)}.</strong> ${esc(s.testo)}.</p><p class="nota">${ext(s.url, esc(s.fonte))}</p></li>`).join("")}</ul>` : "";
    const numeri = p.indicatori.length ? `<ul class="pv-leggi">${p.indicatori.map(pmDato).join("")}</ul>` : "";
    return `<li class="card" id="pm-${n + 1}"><p class="etichetta">${esc(p.tema)}</p><h3>«${esc(pvFrase(p.frase))}»</h3>
      <p class="nota">${ext(`${PM.link}#page=${p.pagina}`, `Programma 2022, pagina ${p.pagina}`)}</p>
      <div class="pv-esito">${chip(PM_ESITI[p.esito])}${perche ? `<p>${esc(perche)}</p>` : ""}</div>
      ${p.parti.map((q) => pmParte(q, sola)).join("")}
      ${p.approfondimenti.length ? `<details class="tx-dettaglio pm-perche"><summary>Perché è così e che cosa può cambiare</summary>${p.approfondimenti.map((a) => `<h4>${esc(a.titolo)}</h4>${pmLink(md(a.testo))}`).join("")}<p class="nota">Aggiornato al ${dataBreve(PM.approfonditi)}. Queste spiegazioni non cambiano l'esito.</p></details>` : ""}
      ${soldi || numeri || p.nota_dati ? `<details class="tx-dettaglio"><summary>${soldi ? (numeri || p.nota_dati ? "I soldi e i numeri" : "I soldi") : "I numeri"}</summary>${soldi}${numeri}${p.nota_dati ? `<p>${esc(p.nota_dati)}</p>` : ""}${numeri ? `<p class="nota">${esc(PM.testi.dopo)}</p>` : ""}</details>` : ""}
      <details class="tx-dettaglio"><summary>Gli atti e le fonti</summary><ul class="pv-leggi">${p.atti.map((a) => `<li><p><strong>${esc(a.nome)}.</strong> ${esc(a.cosa)}.</p><p class="nota">${dataBreve(a.data)}. ${ext(a.url, "Apri la fonte")}</p></li>`).join("")}${p.controlli.map((c) => `<li><p class="nota">${ext(c.url, esc(c.nome))}</p></li>`).join("")}</ul></details>
      ${p.manca ? `<p class="nota"><strong>Che cosa manca.</strong> ${esc(p.manca)}</p>` : ""}</li>`;
  }
  const pmPrimaVoce = (p) => `<li class="card"><p class="etichetta">${esc(p.tema)}</p><h3>«${esc(pvFrase(p.frase))}»</h3>
      <div class="pv-esito">${chip(PM_ESITI[p.esito])}</div><p>${esc(p.motivo)}</p>${p.nota ? `<p><strong>Da sapere.</strong> ${esc(p.nota)}</p>` : ""}
      <p><strong>Dopo.</strong> ${esc(p.dopo)}</p>
      <details class="tx-dettaglio"><summary>Leggi e documenti</summary><ul class="pv-leggi">${p.atti.map((a) => `<li><p class="nota">${ext(a.url, esc(a.nome))}</p></li>`).join("")}</ul></details></li>`;
  function pmPrima() {
    const P = PM.precedenti;
    if (!P || !P.governi) return "";
    const conta = (g) => Object.keys(PM_ESITI).map((k) => [k, g.promesse.filter((p) => p.esito === k).length]).filter(([, n]) => n).map(([k, n]) => `${n} ${(n > 1 ? { "Fatta": "fatte", "Fatta in parte": "fatte in parte", "Avviata": "avviate", "Fermata": "fermate", "Non fatta": "non fatte" }[k] : "") || k.toLowerCase()}`).join(", ");
    return `<section class="blocco" id="pm-prima"><h2>E i governi prima?</h2><p>${esc(P.testi.intro)}</p>
      <div class="avviso"><div class="avviso-titolo">${icona("info")}Il confronto non è alla pari</div><p>${esc(P.testi.attenzione)}</p></div>
      ${P.governi.map((g) => `<details class="tx-dettaglio pm-perche"><summary>${esc(g.titolo)}: ${g.promesse.length} promesse (${conta(g)})</summary>
        <p>${esc(g.periodo)} ${ext(g.fonte.url, esc(g.fonte.nome))}</p>${g.senza_promessa ? `<p class="nota">${esc(g.senza_promessa)}</p>` : ""}
        <ul class="vc-elenco">${g.promesse.map(pmPrimaVoce).join("")}</ul></details>`).join("")}
      <p class="nota">${esc(P.testi.dopo)} ${esc(P.testi.lettori)} ${ext(repo + "/blob/main/temi/mantenute_precedenti_regola.md", "Leggi la regola")}</p></section>`;
  }
  function mantenuteVista() {
    if (!PM.promesse) return `${schedeDati("mantenute")}${vuoto("Promesse mantenute non ancora disponibili.")}`;
    const T = PM.testi;
    return `${schedeDati("mantenute")}
      <p class="risposta">${esc(T.intro)}</p>
      <div class="avviso"><div class="avviso-titolo">${icona("info")}Da sapere prima</div><p>${esc(T.finora)} Ultimo controllo: ${dataBreve(PM.controllo)}.</p></div>
      <section class="blocco"><h2>In breve</h2><ul class="pm-breve">${PM.promesse.map((p, n) => `<li><button type="button" data-pm="${n + 1}">${esc(p.tema)}</button>${chip(PM_ESITI[p.esito])}</li>`).join("")}</ul></section>
      <section class="blocco"><h2>Una promessa alla volta</h2><ul class="vc-elenco">${PM.promesse.map(pmVoce).join("")}</ul></section>
      <section class="card blocco"><h2>Che cosa vogliono dire gli esiti</h2><dl class="pv-legenda">${Object.keys(PM_ESITI).map((k) => `<dt>${chip(PM_ESITI[k])}</dt><dd>${esc(T.esiti[k])}</dd>`).join("")}</dl></section>
      <div class="avviso"><div class="avviso-titolo">${icona("info")}Non è una pagella</div><p>${esc(T.non_pagella)}</p></div>
      <section class="blocco"><h2>Come abbiamo controllato</h2><p>${esc(T.lettori)} ${ext(repo + "/blob/main/temi/mantenute_regola.md", "Leggi la regola")}</p>
        <details class="tx-dettaglio"><summary>I limiti di questo controllo</summary><ul>${T.limiti.map((x) => `<li>${esc(x)}</li>`).join("")}</ul></details></section>
      ${pmPrima()}
      <p class="nota">Come hanno votato i partiti sulle loro promesse: <a href="#/dati/promesse">Promesse e voti</a>.</p>`;
  }

  // ---------- Infrastrutture (testi in temi/infrastrutture.yaml, tabelle da dati/serie/04i_*.csv) ----------
  function infrastruttureVista() {
    const I = D.infrastrutture || {};
    if (!I.settori) return `${schedeDati("infrastrutture")}${vuoto("Analisi delle infrastrutture non ancora disponibile.")}`;
    const n = (x, d = 1) => x.toLocaleString("it-IT", { minimumFractionDigits: d, maximumFractionDigits: d }), mld = (x) => n(x / 1000);
    const t = (x) => pmLink(md(x)), cella = (e, v) => `<td data-etichetta="${esc(e)}">${v}</td>`;
    const tab = (nome, teste, righe) => `<div class="tabella-box"><table class="tabella a-card"><caption class="vh">${esc(nome)}</caption><thead><tr>${teste.map((x) => `<th scope="col">${esc(x)}</th>`).join("")}</tr></thead><tbody>${righe.map((r) => `<tr>${r.map((v, i) => cella(teste[i], v)).join("")}</tr>`).join("")}</tbody></table></div>`;
    const camera = (p) => ext(`https://documenti.camera.it/leg19/dossier/pdf/Am0150.pdf#page=${p}`, `Camera, ANAC e Cresme, rapporto 2026, pagina ${p}`);
    const eu = (k) => ext(`https://ec.europa.eu/eurostat/databrowser/view/${k}/default/table`, `Eurostat, ${k}`);
    return `${schedeDati("infrastrutture")}
      <p class="risposta">${esc(I.intro)}</p>
      <section class="blocco if-testo"><h2>In breve</h2>${t(I.breve)}</section>
      <div class="avviso"><div class="avviso-titolo">${icona("info")}Non è una pagella</div><p>${esc(I.avviso)}</p></div>
      <section class="blocco"><h2>Un settore alla volta</h2><ul class="vc-elenco">${I.settori.map((s) => `<li class="card if-testo"><h3>${esc(s.nome)}</h3><p><strong>${esc(s.breve)}</strong></p>${t(s.punto)}<details class="tx-dettaglio pm-perche"><summary>Perché è così e che cosa può cambiare</summary><h4>Perché</h4>${t(s.perche)}<h4>Che cosa può cambiare</h4>${t(s.cambia)}</details></li>`).join("")}</ul></section>
      <section class="blocco"><h2>Quanto costano le opere e quanti soldi ci sono</h2><p>Miliardi di euro, al 31 agosto 2026.</p>
        ${tab("Costo delle opere e soldi disponibili per settore", ["Settore", "Costo", "Soldi disponibili", "Parte coperta", "Mancano"], I.soldi.map(([s, c, d]) => [esc(s), mld(c), mld(d), `${n(100 * d / c, 0)}%`, c - d > 0 ? mld(c - d) : "niente"]))}
        <p class="nota">${esc(I.nota_soldi)} ${camera(55)}</p></section>
      <section class="blocco"><h2>A che punto sono i lavori</h2><p>Miliardi di euro.</p>
        ${tab("Costo delle opere per stato dei lavori", ["Stato", "Maggio 2022", "Novembre 2025", "Agosto 2026"], I.stati.map(([s, ...v]) => [esc(s), ...v.map(mld)]))}
        <p class="nota">L'elenco delle opere cambia ogni anno. ${camera(58)}</p>
        ${I.lavori.map((l) => `<details class="tx-dettaglio pm-perche"><summary>${esc(l.titolo)}</summary>${t(l.testo)}</details>`).join("")}</section>
      ${I.approfondimento ? `<section class="blocco if-testo"><h2>Perché le opere si fermano</h2>${I.approfondimento.map((l) => `<details class="tx-dettaglio pm-perche"><summary>${esc(l.titolo)}</summary>${t(l.testo)}</details>`).join("")}</section>` : ""}
      <section class="blocco if-testo"><h2>Nord e Sud</h2>${t(I.nord_sud)}</section>
      <section class="blocco"><h2>Confronto con gli altri Paesi</h2><p>Tra parentesi il valore del 2019.</p>
        ${tab("Confronto europeo", ["Che cosa", ...I.paesi, "Anno"], I.europa.map((r) => [esc(r.nome), ...r.valori.map(([a, b]) => `${n(b, r.dec)}% <span class="nota">(${n(a, r.dec)}%)</span>`), r.anno]))}
        <p class="nota">${esc(I.nota_europa)} ${eu("gov_10a_main")}, ${eu("gov_10a_exp")}, ${eu("isoc_cbt")}</p></section>
      <section class="card blocco if-testo"><h2>La nostra lettura</h2><p>Questa è un'opinione sui dati, non un dato.</p>${t(I.lettura)}<h3>Chi non è d'accordo può dire</h3>${t(I.obiezione)}</section>
      <section class="blocco if-testo"><h2>Che cosa non sappiamo</h2>${t(I.manca)}</section>
      <p class="nota">Dati raccolti il ${dataBreve(I.aggiornati)}.</p>`;
  }

  // ---------- PNRR (testi in temi/pnrr.yaml, tabelle da dati/serie/04j_*.csv) ----------
  function pnrrVista() {
    const I = D.pnrr || {};
    if (!I.conti) return `${schedeDati("pnrr")}${vuoto("Analisi del PNRR non ancora disponibile.")}`;
    const t = (x) => pmLink(md(x));
    const tab = (nome, teste, righe) => `<div class="tabella-box"><table class="tabella a-card"><caption class="vh">${esc(nome)}</caption><thead><tr>${teste.map((x) => `<th scope="col">${esc(x)}</th>`).join("")}</tr></thead><tbody>${righe.map((r) => `<tr>${r.map((v, i) => `<td data-etichetta="${esc(teste[i])}">${v}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;
    const tabelle = {
      obiettivi: () => `<ul class="vc-elenco">${I.obiettivi.map((o) => `<li class="card if-testo"><h4>${esc(o.cosa)}</h4><p>Obiettivo di prima: <strong>${esc(o.prima)}</strong><br>Obiettivo finale: <strong>${esc(o.finale)}</strong></p>${t(o.risultato)}</li>`).join("")}</ul>`,
      crescita: () => tab("Crescita del PIL dal 2019", ["Paese", `Crescita del PIL 2019-${I.crescita_anno}, senza l'inflazione`], I.crescita.map(([p, v]) => [esc(p), `+${v.toLocaleString("it-IT", { minimumFractionDigits: 1 })}%`])),
      interessi: () => tab("Interessi sui prestiti del PNRR", ["Anno", "Interessi", "Pagati o previsti"], I.interessi.map(([a, v, k]) => [a, `${v.toLocaleString("it-IT", { useGrouping: "always" })} milioni`, k])),
    };
    const voci = (l) => l.map((v) => `<details class="tx-dettaglio pm-perche"><summary>${esc(v.titolo)}. <span class="nota">${esc(v.breve)}</span></summary>${v.tabella ? tabelle[v.tabella]() : ""}${t(v.testo)}</details>`).join("");
    return `${schedeDati("pnrr")}
      <p class="risposta">${esc(I.intro)}</p>
      <section class="blocco if-testo"><h2>In breve</h2>${t(I.breve)}</section>
      <div class="avviso"><div class="avviso-titolo">${icona("info")}Non è una pagella</div><p>${esc(I.avviso)}</p></div>
      <section class="blocco if-testo"><h2>A che punto siamo</h2>${t(I.cosa)}</section>
      <section class="blocco if-testo"><h2>I vantaggi</h2>${voci(I.vantaggi)}</section>
      <section class="blocco if-testo"><h2>Gli svantaggi</h2>${voci(I.svantaggi)}</section>
      <section class="blocco if-testo"><h2>Le conseguenze sui conti dello Stato</h2>${voci(I.conti)}</section>
      <section class="card blocco if-testo"><h2>La nostra lettura</h2><p>Questa è un'opinione sui dati, non un dato.</p>${t(I.lettura)}<h3>Chi non è d'accordo può dire</h3>${t(I.obiezione)}<h3>Che cosa si può fare adesso</h3>${t(I.proposte)}</section>
      <section class="blocco if-testo"><h2>Che cosa non sappiamo</h2>${t(I.manca)}</section>
      <p class="nota">Dati raccolti il ${dataBreve(I.aggiornati)}. <a href="#/dati/infrastrutture">Vedi anche: le infrastrutture, settore per settore</a>.</p>`;
  }

  // ---------- Scenari 2027 (testi in temi/scenari.yaml, numeri da dati/serie/04m_scenari_2027.csv) ----------
  function scenariVista() {
    const I = D.scenari_anno || {};
    if (!I.scenari) return `${schedeDati("scenari")}${vuoto("Scenari per il 2027 non ancora disponibili.")}`;
    const t = (x) => pmLink(md(x));
    const segno = (v, dec = 1) => `${v > 0 ? "+" : v < 0 ? "−" : ""}${Math.abs(v).toLocaleString("it-IT", { minimumFractionDigits: dec, maximumFractionDigits: dec })}`;
    const teste = ["Scenario", "Petrolio nel 2027", "Gas nel 2027", "Economia nel 2027", "Prezzi nel 2027", "Economia nel 2028", "Prezzi nel 2028", "Potere d'acquisto di 2.000 € al mese"];
    const righe = I.scenari.map((s) => [`<strong>${esc(s.titolo)}</strong>`, `${s.petrolio_2027} dollari`, `${s.gas_2027} euro`, `${segno(s.pil_2027)}%`, `${segno(s.prezzi_2027)}%`, `${segno(s.pil_2028)}%`, `${segno(s.prezzi_2028)}%`, `${segno(s.potere_acquisto_2000_euro, 0)} €`]);
    const voci = (l) => l.map((v) => `<details class="tx-dettaglio pm-perche"><summary>${esc(v.titolo)}. <span class="nota">${esc(v.breve)}</span></summary>${t(v.testo)}</details>`).join("");
    return `${schedeDati("scenari")}
      <p class="risposta">${esc(I.intro)}</p>
      <section class="blocco if-testo"><h2>In breve</h2>${t(I.breve)}</section>
      <div class="avviso"><div class="avviso-titolo">${icona("info")}Non sono certezze</div><p>${esc(I.avviso)}</p></div>
      <section class="blocco if-testo"><h2>I quattro scenari</h2>
        <div class="tabella-box"><table class="tabella a-card"><caption class="vh">I quattro scenari in numeri</caption><thead><tr>${teste.map((x) => `<th scope="col">${esc(x)}</th>`).join("")}</tr></thead><tbody>${righe.map((r) => `<tr>${r.map((v, i) => `<td data-etichetta="${esc(teste[i])}">${v}</td>`).join("")}</tr>`).join("")}</tbody></table></div>
        ${t(I.tabella_nota)}${voci(I.scenari)}</section>
      <section class="blocco if-testo"><h2>Altri rischi che possono sommarsi</h2>${voci(I.rischi)}</section>
      <section class="blocco if-testo"><h2>Come capire dove stiamo andando</h2>${t(I.segnali)}</section>
      <section class="card blocco if-testo"><h2>La nostra lettura</h2><p>Questa è un'opinione sui dati, non un dato.</p>${t(I.lettura)}<h3>Chi non è d'accordo può dire</h3>${t(I.obiezione)}</section>
      <section class="blocco if-testo"><h2>Che cosa non sappiamo</h2>${t(I.manca)}</section>
      <p class="nota">Dati raccolti il ${dataBreve(I.aggiornati)}. <a href="#/dati/pnrr">Vedi anche: il PNRR e i conti dello Stato</a>.</p>`;
  }

  // ---------- Lavorare con le ferrovie (testi in temi/ferrovie.yaml, numeri da dati/serie/04l_*.csv) ----------
  function ferrovieVista() {
    const I = D.ferrovie || {};
    if (!I.gare) return `${schedeDati("ferrovie")}${vuoto("Pagina sulle ferrovie non ancora disponibile.")}`;
    const t = (x) => pmLink(md(x));
    const tab = (id, nome, teste, righe) => `<div class="tabella-box"><table class="tabella a-card"${id ? ` id="${id}"` : ""}><caption class="vh">${esc(nome)}</caption><thead><tr>${teste.map((x) => `<th scope="col">${esc(x)}</th>`).join("")}</tr></thead><tbody>${righe.join("")}</tbody></table></div>`;
    const riga = (teste, v, attr = "") => `<tr${attr}>${v.map((x, i) => `<td data-etichetta="${esc(teste[i])}"><div>${x}</div></td>`).join("")}</tr>`; // un solo blocco per cella: sul telefono la cella è flessibile
    const cdp = (p, testo) => `<a href="${esc(I.cdp)}#page=${p}" target="_blank" rel="noopener">${esc(testo || `contratto, p. ${p}`)}</a>`;
    const TG = ["Scadenza", "Chi compra", "Che cosa", "Importo stimato"];
    const gare = I.gare.map((g) => riga(TG, [`<strong>${dataBreve(g.scadenza)}</strong>`, esc(g.ente), `<strong>${esc(g.tipo)}</strong><br><a href="${esc(g.link)}" target="_blank" rel="noopener">${esc(g.oggetto)}</a>${g.note.map((n) => `<br><span class="nota">${esc(n)}</span>`).join("")}`, esc(g.importo)], ` data-cat="${esc(g.categoria)}" data-scad="${esc(g.scadenza)}"`));
    const cat = [...new Set(I.gare.map((g) => g.categoria))];
    const TA = ["Lavoro", "Costo", "Soldi già assegnati", "Fonte"], TS = ["Opera", "Costo", "Assegnati", "Fonte"], TI = ["Lavoro", "Com'è andata"], TM = ["Per che cosa", "2027", "2028"];
    return `${schedeDati("ferrovie")}
      <p class="risposta">${esc(I.intro)}</p>
      <section class="blocco if-testo"><h2>In breve</h2>${t(I.breve)}</section>
      <div class="avviso"><div class="avviso-titolo">${icona("info")}Non è una consulenza</div><p>${esc(I.avviso)}</p></div>
      <section class="blocco"><h2>Gare aperte</h2>${t(I.aperte)}
        <div class="filtri-barra"><label class="campo largo">Cerca una parola<input type="search" id="fe-cerca" placeholder="es. rotaie, pulizia, Sicilia"></label>
          <label class="campo">Tipo<select id="fe-tipo"><option value="">Tutti</option>${cat.map((c) => `<option value="${esc(c)}">${esc(c)}</option>`).join("")}</select></label></div>
        <p class="nota" id="fe-conto" role="status"></p>
        ${tab("fe-gare", "Gare ferroviarie aperte", TG, gare)}
        <p class="nota">${esc(I.aperte_nota)}</p></section>
      <section class="blocco if-testo"><h2>Gare su invito: prima bisogna qualificarsi</h2>${t(I.invito)}</section>
      <section class="blocco if-testo"><h2>Le opere: quali hanno i soldi</h2>${t(I.opere)}
        <h3>In attesa di autorizzazione</h3>${t(I.attesa_testo)}
        ${tab("", "Lavori in attesa di autorizzazione", TA, I.attesa.map(([l, c, a, p]) => riga(TA, [esc(l), `${c} milioni`, `${a} milioni`, cdp(p, `p. ${p}`)])))}
        <h3>«In gara» secondo il contratto. Ma oggi?</h3>${t(I.in_gara_testo)}
        ${tab("", "Opere date in gara dal contratto", TI, I.in_gara.map((x) => riga(TI, [`${esc(x.lavoro)}<br><span class="nota">${cdp(x.pagina)}</span>`, pmLink(md(x.esito))])))}
        <h3>Grandi opere quasi senza soldi</h3>${t(I.senza_testo)}
        ${tab("", "Opere quasi senza finanziamento", TS, I.senza.map(([o, c, a, p]) => riga(TS, [esc(o), `${c} milioni`, `${a} milioni`, cdp(p, `p. ${p}`)])))}
        <p class="nota">${esc(I.senza_nota)}</p></section>
      <section class="blocco if-testo"><h2>Che cosa cambia con la manovra 2027</h2><div class="avviso">${t(I.manovra_avviso)}</div>
        ${tab("", "Soldi per le ferrovie nella manovra 2027", TM, I.manovra.map(([c, a, b], i) => riga(TM, i === I.manovra.length - 1 ? [`<strong>${esc(c)}</strong>`, `<strong>${a} milioni</strong>`, `<strong>${b} milioni</strong>`] : [esc(c), `${a} milioni`, `${b} milioni`])))}
        ${t(I.manovra_dopo)}</section>
      <section class="blocco if-testo"><h2>Com'è andato il PNRR sui binari</h2>${t(I.pnrr)}</section>
      <section class="blocco if-testo"><h2>Chi paga e che cosa può fermare i lavori</h2>${t(I.rischi)}</section>
      <section class="card blocco if-testo"><h2>Da dove partire</h2>${t(I.consigli)}</section>
      <section class="blocco if-testo"><h2>Che cosa non sappiamo</h2>${t(I.manca)}</section>
      <p class="nota">Dati raccolti il ${dataBreve(I.aggiornati)}. <a href="#/dati/infrastrutture">Vedi anche: le infrastrutture, settore per settore</a>.</p>`;
  }
  function montaFerrovie() {
    const d = new Date(), oggi = [d.getFullYear(), String(d.getMonth() + 1).padStart(2, "0"), String(d.getDate()).padStart(2, "0")].join("-");
    const tutte = $$("#fe-gare tbody tr"), vive = tutte.filter((r) => r.dataset.scad >= oggi), scadute = tutte.length - vive.length;
    tutte.forEach((r) => { if (r.dataset.scad < oggi) r.hidden = true; });
    const piano = (s) => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
    const filtra = () => {
      const p = piano($("#fe-cerca").value).split(/\s+/).filter(Boolean), c = $("#fe-tipo").value;
      let n = 0;
      vive.forEach((r) => { const ok = (!c || r.dataset.cat === c) && p.every((w) => piano(r.textContent).includes(w)); r.hidden = !ok; n += ok; });
      $("#fe-conto").textContent = `${n === 1 ? "1 gara" : `${n} gare`}${scadute ? `. Tolte ${scadute} già scadute.` : "."}${n ? "" : " Prova con un'altra parola."}`;
    };
    ["#fe-cerca", "#fe-tipo"].forEach((s) => $(s).addEventListener("input", filtra));
    filtra();
  }

  // ---------- Il tuo Comune (docs/comuni.json, scaricato solo qui; testi in temi/comuni.yaml, regola in temi/comuni_regola.md) ----------
  let CM = null;
  const cmPiano = (s) => String(s).normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();
  function cmNum(v, i) {
    if (v == null) return i.vuoto || "dato non disponibile";
    if (i.unita === "%" && v > 200) return "oltre il doppio in più";
    const perc = i.unita.startsWith("%"), giorni = i.unita === "giorni";
    const dec = perc ? 1 : 0, x = +v.toFixed(dec) || 0;
    const n = x.toLocaleString("it-IT", { minimumFractionDigits: dec, maximumFractionDigits: dec, useGrouping: "always", signDisplay: i.segno ? "exceptZero" : "auto" });
    return n + (perc ? "%" : giorni ? (Math.abs(x) === 1 ? " giorno" : " giorni") : i.unita.startsWith("euro") ? " euro" : "");
  }
  const migliaia = (n) => n.toLocaleString("it-IT", { useGrouping: "always" });
  const cmUnita = (u) => u === "%" || u === "giorni" ? "" : u.replace(/^% /, "").replace(/^euro /, "");
  function cmRiga(i, c) {
    const v = c[7 + CM.campi.indexOf(i.id)], g = CM.gruppi[`${i.id}|${c[4]}|${c[5]}`];
    const prima = i.prima ? c[7 + CM.campi.indexOf(i.prima)] : null;
    let conf = "";
    if (v != null && (i.senza_confronto || []).includes(c[2])) conf = `<p class="cm-conf">${esc(i.perche_no)}</p>`;
    else if (v != null && g) {
      const [n, q1, med, q3, dove] = g;
      const pari = cmNum(v, i) === cmNum(med, i);
      const come = pari || (v >= q1 && v <= q3) ? "Come molti Comuni simili" : v > q3 ? i.alto || "Più alto di molti Comuni simili" : i.basso || "Più basso di molti Comuni simili";
      conf = `<p class="cm-conf"><strong>${esc(come)}.</strong> Valore di mezzo: ${cmNum(med, i)} <span class="nota">(${migliaia(n)} Comuni, ${dove === "Italia" ? "tutta Italia" : dove})</span></p>`;
    } else if (v != null) conf = `<p class="nota">Troppo pochi Comuni simili per un confronto.</p>`;
    return `<li><p class="cm-nome">${esc(i.nome)}</p><p class="${v == null ? "nota" : "cm-val"}">${cmNum(v, i)}${v == null || !cmUnita(i.unita) ? "" : ` <span>${esc(cmUnita(i.unita))}</span>`}</p>
      ${conf}${prima != null && v != null ? `<p class="nota">Nel ${i.prima_anno}: ${cmNum(prima, i)}.</p>` : ""}${i.spiega ? `<p class="nota">${esc(i.spiega)}</p>` : ""}
      <p class="nota">Anno: ${esc(i.anno)}. ${ext(i.url, "Fonte: " + esc(i.fonte))}</p></li>`;
  }
  function cmSisma(z) {
    if (!z) return "Dato non disponibile.";
    const n = [...new Set(String(z).match(/[1-4]/g) || [])].sort(), T = { 1: "pericolo più alto", 2: "pericolo medio-alto", 3: "pericolo medio-basso", 4: "pericolo basso" };
    return n.length > 1 ? `Il territorio è diviso in zone diverse: ${n.map((x) => `${x} (${T[x]})`).join(", ")}.` : `Zona ${n[0]}: ${T[n[0]]}.`;
  }
  function cmScheda(c) {
    const [cod, nome, sigla, reg, zona, fascia, ab] = c, T = CM.testi, campo = (k) => c[7 + CM.campi.indexOf(k)];
    const avvisi = [ab <= 1000 ? T.piccolo : "", campo("confini_cambiati") ? T.confini : "", Math.abs(campo("var_abitanti") || 0) > 25 ? T.salto : ""].filter(Boolean);
    const senza = campo("spesa_ab") == null && ["Sicilia", "Sardegna", "Trentino-Alto Adige", "Friuli-Venezia Giulia", "Valle d'Aosta"].includes(CM.regioni[reg]);
    return `<section class="blocco" id="cm-scheda"><h2 tabindex="-1">${esc(nome)} <small>${esc(sigla)}, ${esc(CM.regioni[reg])}</small></h2>
      <p>${migliaia(ab)} abitanti al 1° gennaio 2026 (Istat). Lo confrontiamo con i Comuni ${esc(CM.fasce[fascia])}, ${["al Nord", "al Centro", "al Sud e nelle Isole"][zona]}.</p>
      ${avvisi.length ? `<div class="avviso"><div class="avviso-titolo">${icona("info")}Da sapere prima</div>${avvisi.map((a) => `<p>${esc(a)}</p>`).join("")}</div>` : ""}
      <p class="nota">${esc(T.simili)}</p>
      ${CM.temi.map((t) => `<section class="card blocco"><h3>${esc(t.nome)}</h3>${senza && t.id === "conti" ? `<p class="nota">${esc(T.speciale)}</p>` : ""}
        <ul class="cm-lista">${t.indicatori.filter((i) => !(senza && i.url.includes("opencivitas"))).map((i) => cmRiga(i, c)).join("")}${t.id === "rischi" ? `<li><p class="cm-nome">Terremoti</p><p>${esc(cmSisma(campo("zona_sismica")))}</p><p class="nota">Anno: maggio 2025. ${ext("https://rischi.protezionecivile.gov.it/it/sismico/attivita/classificazione-sismica/", "Fonte: Protezione civile")}</p></li>` : ""}</ul></section>`).join("")}
      <section class="blocco"><h3>Che cosa non dicono questi dati</h3><ul>${T.limiti.map((x) => `<li>${esc(x)}</li>`).join("")}</ul>
        <p>${ext(repo + "/blob/main/temi/comuni_regola.md", "Leggi la regola dei confronti")}</p></section></section>`;
  }
  const comuneVista = () => `${schedeDati("comune")}<div id="cm"><p class="vuoto" role="status">Carico i dati dei Comuni…</p></div>`;
  async function comuneAvvia(params) {
    const box = $("#cm");
    if (!CM) {
      try { const r = await fetch("comuni.json?v=" + (document.querySelector('script[src*="app.js"]').src.split("v=")[1] || "")); if (!r.ok) throw r.status; CM = await r.json(); }
      catch (e) { if (box.isConnected) box.innerHTML = vuoto("Non riusciamo a caricare i dati dei Comuni. Riprova tra poco."); return; }
    }
    if (!box.isConnected) return;
    const scelto = CM.comuni.find((x) => x[0] === params.get("c"));
    box.innerHTML = `<p class="risposta">${esc(CM.testi.intro)}</p>
      <div class="filtri-barra"><label class="campo largo">Nome del Comune<input type="search" id="cm-cerca" autocomplete="off" placeholder="es. Matera"></label></div>
      <p class="nota">${esc(CM.testi.privacy)}</p><p class="vh" role="status" id="cm-stato"></p><ul class="cm-trovati" id="cm-trovati"></ul>${scelto ? cmScheda(scelto) : ""}`;
    icone();
    $("#cm-cerca").addEventListener("input", (e) => {
      const q = cmPiano(e.target.value), el = $("#cm-trovati");
      if (q.length < 2) { el.innerHTML = ""; $("#cm-stato").textContent = ""; return; }
      const peso = (n) => n === q ? 0 : n.startsWith(q) ? 1 : (" " + n).includes(" " + q) ? 2 : 9;
      const t = CM.comuni.map((c) => [peso(cmPiano(c[1])), c]).filter((x) => x[0] < 9).sort((a, b) => a[0] - b[0] || b[1][6] - a[1][6]);
      $("#cm-stato").textContent = t.length === 1 ? "1 Comune trovato" : `${t.length} Comuni trovati`;
      el.innerHTML = t.length ? t.slice(0, 8).map(([, c]) => `<li><a href="#/dati/comune?c=${c[0]}">${esc(c[1])} <span class="nota">${esc(c[2])}, ${esc(CM.regioni[c[3]])}</span></a></li>`).join("") + (t.length > 8 ? `<li class="nota">Altri ${t.length - 8}: scrivi qualche lettera in più.</li>` : "") : `<li class="nota">Nessun Comune con questo nome.</li>`;
    });
    if (scelto) { document.title = `${scelto[1]} · GovernAI`; const h = $("#cm-scheda h2"); h.scrollIntoView({ block: "start" }); h.focus({ preventScroll: true }); }
  }

  // ---------- Governi a confronto (storia/governi_confronto.csv) ----------
  const GV = D.governi || { righe: [] };
  const AMBITI_GV = [["conti", "Conti pubblici"], ["crescita", "Crescita"], ["lavoro", "Lavoro"], ["qualità del lavoro", "Qualità del lavoro"], ["prezzi e mercati", "Prezzi e mercati"], ["società", "Società"]];
  const conVerso = (r) => r.rango != null && r.n && !String(r.verso).startsWith("descrittivo");
  const pos = (r) => r.n > 1 ? (r.n - r.rango) / (r.n - 1) * 100 : 100;
  function mediana(a) { const b = a.slice().sort((x, y) => x - y); const m = Math.floor(b.length / 2); return b.length ? (b.length % 2 ? b[m] : (b[m - 1] + b[m]) / 2) : null; }
  function governiVista(params) {
    if (!GV.righe.length) return `${schedeDati("governi")}${vuoto("Confronto non ancora disponibile.")}`;
    const ver = params.get("v") === "spostata" ? "spostata" : "base";
    const LG = GV.legislature && (GV.legislature.righe || []).length ? GV.legislature : null;
    const leg = !!LG && params.get("per") === "legislatura";
    const T = leg ? { ...GV, ...LG } : GV;   // testi della vista: per legislatura prendono quelli propri
    const R = (leg ? LG.righe : GV.righe).filter((r) => r.v === (ver === "spostata" ? "ritardo_1_anno" : "base"));
    const unita = [...new Map(R.map((r) => [r.u, r.g])).entries()];
    const sel = unita.find(([u]) => u === params.get("g")) ? params.get("g") : unita[unita.length - 1][0];
    const nomeSel = (unita.find(([u]) => u === sel) || [])[1] || "";
    const sintesi = (u) => Object.fromEntries(AMBITI_GV.map(([a]) => [a, mediana(R.filter((r) => r.u === u && r.amb === a && conVerso(r)).map(pos))]));
    const tutte = unita.map(([u, g]) => [u, g, sintesi(u), (R.find((r) => r.u === u) || {}).anni]);
    const classe = (x) => x == null ? "nd" : x >= 66.7 ? "alto" : x >= 33.3 ? "medio" : "basso";
    const righeSel = R.filter((r) => r.u === sel);
    const fmt = (x, um) => x == null ? "—" : `${nf(x, Math.abs(x) >= 100 ? 0 : 1)}${um && um.startsWith("%") ? "%" : um === "punti" ? " punti" : ""}`;
    const qp = leg ? "&per=legislatura" : "";
    const qv = (ver === "spostata" ? "&v=spostata" : "") + qp;
    const nome = leg ? ["legislatura", "Legislatura", "Tutte le legislature", "ultima", "prima"] : ["governo", "Governo", "Tutti i governi", "ultimo", "primo"];
    return `${schedeDati("governi")}
      <p class="risposta">${esc(T.in_breve || "")}</p>
      ${LG ? `<div class="segmenti" role="group" aria-label="Unità di confronto"><a class="btn s ${leg ? "" : "primario"}" href="#/dati/governi${ver === "spostata" ? "?v=spostata" : ""}">Per governo</a><a class="btn s ${leg ? "primario" : ""}" href="#/dati/governi?per=legislatura${ver === "spostata" ? "&v=spostata" : ""}">Per legislatura</a></div>` : ""}
      <div class="segmenti" role="group" aria-label="Versione"><a class="btn s ${ver === "base" ? "primario" : ""}" href="#/dati/governi?g=${esc(sel)}${qp}">Anni ${leg ? "della legislatura" : "del mandato"}</a><a class="btn s ${ver === "spostata" ? "primario" : ""}" href="#/dati/governi?g=${esc(sel)}&v=spostata${qp}">Anni spostati di uno (effetti in ritardo)</a></div>
      <p class="nota">Hai sentito un confronto e non sai se è giusto? ${`<a href="#/dati/verifica?g=${esc(sel)}${qp}">Verificalo indicatore per indicatore</a>`}.</p>
      <section class="card blocco"><h2>${nome[2]}, ambito per ambito <small>posizione rispetto ai vicini, da 0 (${nome[3]}) a 100 (${nome[4]})</small></h2>
        <div class="tabella-scorre"><table class="tabella gv-mappa"><thead><tr><th>${nome[1]}</th><th>Anni contati</th>${AMBITI_GV.map(([, t]) => `<th class="num">${esc(t)}</th>`).join("")}</tr></thead>
        <tbody>${tutte.map(([u, g, sx, anni]) => `<tr class="${u === sel ? "gv-sel" : ""}"><td class="principale"><a href="#/dati/governi?g=${esc(u)}${qv}">${esc(g)}</a></td><td data-etichetta="Anni">${esc(anni || "")}</td>${AMBITI_GV.map(([a, t]) => `<td class="num gv-c ${classe(sx[a])}" data-etichetta="${esc(t)}">${sx[a] == null ? "—" : Math.round(sx[a])}</td>`).join("")}</tr>`).join("")}</tbody></table></div>
        <p class="nota">Verde: primo terzo; giallo: terzo centrale; arancio: ultimo terzo. Ogni cella è la mediana delle posizioni degli indicatori dell'ambito; la pressione fiscale non entra, perché salire o scendere non è in sé meglio o peggio. Per la società il confronto usa solo il dato italiano.</p>
      </section>
      ${sezionePV(leg)}
      ${((leg ? LG.emerge : GV.emerge) || []).length ? `<section class="blocco"><h2>Che cosa emerge <small>${leg ? "tra le legislature" : "tra i governi"}, anni ${leg ? "della legislatura" : "del mandato"}</small></h2>
        <ol class="gv-emerge">${(leg ? LG.emerge : GV.emerge).map((x) => `<li class="card"><strong>${esc(x.titolo)}</strong><p>${esc(x.testo)}</p></li>`).join("")}</ol></section>` : ""}
      <section class="blocco"><h2>${esc(nomeSel)}, indicatore per indicatore</h2>
        <label class="vh" for="gv-sel">Scegli ${leg ? "la legislatura" : "il governo"}</label><select id="gv-sel" class="st-sel">${unita.map(([u, g]) => `<option value="${esc(u)}" ${u === sel ? "selected" : ""}>${esc(g)}</option>`).join("")}</select>
        <ul class="gv-ind">${righeSel.map((r) => `<li><span class="gv-nome">${esc(r.ind)}<small>${esc(r.amb)}</small></span>
          <span class="gv-scala" aria-hidden="true">${r.rango != null && r.n ? `<span class="gv-punto ${conVerso(r) ? classe(pos(r)) : "nd"}" style="left:${(r.n > 1 ? (r.rango - 1) / (r.n - 1) : 0) * 100}%"></span>` : ""}</span>
          <span class="gv-val">${r.rango != null ? `<strong>${r.rango}° su ${r.n}</strong>` : "—"}<small>Italia ${fmt(r.it, r.um)}${r.vic != null ? ` · vicini ${fmt(r.vic, r.um)}` : ""}${String(r.verso).startsWith("descrittivo") ? " · 1° = calo maggiore" : ""}</small></span></li>`).join("")}</ul>
        <p class="nota">La scala va dal 1° posto (a sinistra) all'ultimo (a destra). Il posto è calcolato sulla differenza con la media di Francia, Germania e Spagna; per povertà ed emigrazione sul solo dato italiano.</p>
      </section>
      <section class="blocco"><h2>La lettura ragionata</h2>
        <div class="quattro">${Q4.map(([k, t, ic]) => `<div class="card q4"><p class="q4-t">${icona(ic)}${t}</p><p>${codici(esc(T[k] || ""))}</p></div>`).join("")}</div>
        ${GV.oceano_blu ? `<h3 class="q4-sotto">Perché questo confronto è diverso <small>griglia della strategia oceano blu</small></h3>${grigliaErrc(GV.oceano_blu, "Elimina, riduce, aumenta, crea")}` : ""}
      </section>

      ${(GV.verifica || {}).ind ? `<section class="blocco" id="dati-usati"><h2>I dati usati <small>${GV.verifica.ind.length} indicatori, gli stessi per tutti</small></h2>
        <p class="nota">Ogni indicatore è una serie ufficiale scaricata con uno script ripetibile. «Media» vuol dire media degli anni contati; «variazione» vuol dire differenza tra l'anno prima dell'inizio e l'ultimo anno contato. Il confronto è sempre con la media di Francia, Germania e Spagna, tranne dove è indicato.</p>
        <div class="tabella-scorre"><table class="tabella gv-dati"><thead><tr><th>Indicatore</th><th>Che cosa misura</th><th>Come si conta</th><th>Fonte e anni</th></tr></thead>
        <tbody>${GV.verifica.ind.map((x) => `<tr><td class="principale" data-etichetta="Indicatore"><a href="#/dati/verifica?i=${esc(x.id)}${leg ? "&per=legislatura" : ""}">${esc(x.nome)}</a><small>${esc(x.ambito)}</small></td>
          <td data-etichetta="Che cosa misura">${esc(x.descr || "")}</td>
          <td data-etichetta="Come si conta">${x.tipo === "media" ? "media" : "variazione"}; ${x.verso === 1 ? "più alto è meglio" : x.verso === -1 ? "più basso è meglio" : "solo descrittivo"}${x.vicini ? "" : "; solo dato italiano"}</td>
          <td data-etichetta="Fonte e anni">${x.url && x.url.startsWith("http") ? ext(x.url.split(" ; ")[0], x.fonte) : esc(x.fonte)}<small>${esc(x.anni_dati || "")}</small><small>${ext(repo + "/blob/main/storia/serie/" + x.file + ".csv", "serie scaricata")}</small></td></tr>`).join("")}</tbody></table></div>
      </section>` : ""}
      ${(T.limiti || []).length ? `<div class="avviso"><div class="avviso-titolo">${icona("info")}Limiti da tenere presenti</div><ul>${T.limiti.map((x) => `<li>${esc(x)}</li>`).join("")}</ul></div>` : ""}
      <p class="nota">${leg ? `Tabelle complete e limiti: ${ext(repo + "/blob/main/storia/legislature_confronto.md", "rapporto per legislatura")} · ${ext(repo + "/blob/main/storia/governi_metodo.md", "metodo")} · ${ext(repo + "/blob/main/storia/script/legislature.py", "script")}.` : `Metodo, punto di partenza di ogni governo, shock esterni e decisioni del catalogo: ${ext(repo + "/blob/main/storia/governi_confronto.md", "rapporto completo")} · ${ext(repo + "/blob/main/storia/governi_metodo.md", "metodo")} · ${ext(repo + "/blob/main/storia/script/governi.py", "script")}.`}</p>`;
  }

  // ---------- Verifica un confronto (stessi dati di Governi a confronto) ----------
  function verificaVista(params) {
    const VF = GV.verifica || {};
    if (!GV.righe.length || !VF.ind) return `${schedeDati("verifica")}${vuoto("Verifica non ancora disponibile.")}`;
    const leg = params.get("per") === "legislatura" && GV.legislature && (GV.legislature.righe || []).length;
    const tutte = leg ? GV.legislature.righe : GV.righe;
    const base = tutte.filter((r) => r.v === "base"), rit = tutte.filter((r) => r.v === "ritardo_1_anno");
    const unita = [...new Map(base.map((r) => [r.u, r.g])).entries()];
    const u = unita.some(([x]) => x === params.get("g")) ? params.get("g") : unita[unita.length - 1][0];
    const I = VF.ind.find((x) => x.id === params.get("i")) || VF.ind.find((x) => x.id === "debito") || VF.ind[0];
    const rb = base.find((r) => r.u === u && r.ind === I.nome) || {}, rr = rit.find((r) => r.u === u && r.ind === I.nome) || {};
    const nomeU = (unita.find(([x]) => x === u) || [])[1] || "";
    const parola = leg ? "legislature" : "governi";
    const descr = I.verso === 0;
    const fmt = (x, um = I.unita) => x == null ? "n.d." : `${nf(x, Math.abs(x) >= 100 ? 0 : 1)}${um === "% del PIL" ? "% del PIL" : um.startsWith("%") ? "%" : um.startsWith("punti di PIL") ? " punti di PIL" : um === "punti" ? " punti" : um === "punti base" ? " punti base" : um === "migliaia" ? " mila" : ""}`;
    const maiu = (t) => t.charAt(0).toUpperCase() + t.slice(1);
    // il livello si misura in % (debito, occupazione...), la variazione in punti
    const fmtLiv = (x) => fmt(x, I.tipo === "variazione" && (I.unita === "punti" || I.unita.startsWith("punti di PIL")) ? (I.unita === "punti" ? "%" : "% del PIL") : I.unita);
    const segnato = (x) => x == null ? "n.d." : (x > 0 ? "+" : "") + fmt(x);
    const posiz = (k, n) => n > 1 ? (n - k) / (n - 1) * 100 : 100;
    const terzo = (x) => x == null ? "" : x >= 66.7 ? "nel primo terzo" : x >= 33.3 ? "nel terzo centrale" : "nell'ultimo terzo";
    const classe = (x) => x == null ? "nd" : x >= 66.7 ? "alto" : x >= 33.3 ? "medio" : "basso";
    // 1. assoluto: posto del solo dato italiano tra tutte le unità
    const conIt = base.filter((r) => r.ind === I.nome && r.it != null);
    const rkIt = rb.it == null || descr ? null : [1 + conIt.filter((r) => I.verso > 0 ? r.it > rb.it + 1e-9 : r.it < rb.it - 1e-9).length, conIt.length];
    const pAbs = rkIt ? posiz(...rkIt) : null;
    const pRel = !descr && I.vicini && rb.rango ? posiz(rb.rango, rb.n) : null;
    const pRit = !descr && rr.rango ? posiz(rr.rango, rr.n) : null;
    // 3. livello: valori dell'anno di partenza e dell'ultimo anno
    const S = (VF.serie || {})[I.file] || {};
    const val = (p, a) => { const x = (S[p] || []).find((q) => q[0] === a); return x ? x[1] : null; };
    const [a0, a1x] = String(rb.anni || "").split("-").map(Number); const a1 = a1x || a0;
    const vic = (a) => { const v = ["FR", "DE", "ES"].map((p) => val(p, a)).filter((x) => x != null); return I.vicini && v.length >= 2 ? v.reduce((x, y) => x + y, 0) / v.length : null; };
    const storiaIt = (S.IT || []).filter((q) => q[0] >= VF.primo && q[0] <= VF.ultimo);
    const fineIt = val("IT", a1);
    const rkLiv = fineIt == null ? null : 1 + storiaIt.filter((q) => q[1] > fineIt + 1e-9).length;
    const livTxt = rkLiv == null ? "" : rkLiv === 1 ? `il valore più alto dal ${VF.primo}` : rkLiv === storiaIt.length ? `il valore più basso dal ${VF.primo}` : `il ${rkLiv}° valore più alto su ${storiaIt.length} anni dal ${VF.primo}`;
    // 4. gli altri indicatori della stessa unità
    const altri = base.filter((r) => r.u === u && r.ind !== I.nome && r.rango && r.n && !String(r.verso).startsWith("descrittivo"))
      .map((r) => [r, posiz(r.rango, r.n)]).sort((x, y) => y[1] - x[1]);
    const lista = (xs) => xs.map(([r]) => `<li><a href="#/dati/verifica?g=${esc(u)}&i=${esc((VF.ind.find((q) => q.nome === r.ind) || {}).id || "")}${leg ? "&per=legislatura" : ""}">${esc(r.ind)}</a>: ${r.rango}° su ${r.n}</li>`).join("");
    // verdetto: le tre letture vanno nella stessa direzione?
    const letture = [["in assoluto", pAbs], ["rispetto ai vicini", pRel], ["con gli anni spostati", pRit]].filter(([, x]) => x != null);
    const xs = letture.map(([, x]) => x);
    const opposte = xs.length > 1 && Math.max(...xs) - Math.min(...xs) >= 50;
    const concordi = xs.length > 1 && new Set(xs.map(classe)).size === 1;
    const verdetto = descr ? `<div class="avviso info"><p><strong>Indicatore descrittivo.</strong> Per ${esc(I.nome.toLowerCase())} salire o scendere non è in sé meglio o peggio: chi lo presenta come un successo o un fallimento sta aggiungendo un giudizio, non un dato.</p></div>`
      : opposte ? `<div class="avviso attenzione" role="status"><p><strong>Attenzione: questi numeri si prestano a letture opposte.</strong> ${maiu(letture.map(([t, x]) => `${t} ${terzo(x)}`).join("; "))}. Chi cita solo una lettura può dire una cosa vera e dare un'idea sbagliata.</p></div>`
      : concordi ? `<div class="avviso favorevole" role="status"><p><strong>Le letture vanno nella stessa direzione:</strong> ${letture.map(([t]) => t).join(", ")}, sempre ${terzo(xs[0])}. Qui è difficile che due persone oneste arrivino a conclusioni opposte.</p></div>`
      : `<div class="avviso info" role="status"><p><strong>Letture in parte diverse:</strong> ${letture.map(([t, x]) => `${t} ${terzo(x)}`).join("; ")}. Conta dire quale lettura si usa.</p></div>`;
    const frase = `${nomeU}, ${I.nome.toLowerCase()} (anni ${rb.anni || "n.d."}): Italia ${fmt(rb.it)}${rb.vic != null ? `, media di Francia, Germania e Spagna ${fmt(rb.vic)}` : ""}.${rkIt ? ` In assoluto è ${rkIt[0]}° su ${rkIt[1]} ${parola}` : ""}${pRel != null ? `; rispetto ai vicini ${rb.rango}° su ${rb.n}` : ""}${pRit != null ? `; con gli anni spostati di uno ${rr.rango}° su ${rr.n}` : ""}${rkIt || pRel != null ? "." : ""} Fonte: ${I.fonte}.`;
    const opz = (xs, cur) => xs.map(([v, t]) => `<option value="${esc(v)}" ${v === cur ? "selected" : ""}>${esc(t)}</option>`).join("");
    const carta = (n, t, corpo) => `<div class="card vf-carta"><p class="vf-n">${n}</p><h3>${t}</h3>${corpo}</div>`;
    return `${schedeDati("verifica")}
      <p class="risposta">${esc(VF.in_breve || "")}</p>
      <div class="card vf-scelte">
        <label class="campo">Che cosa confronti<select id="vf-per">${opz([["governo", "Governi"], ["legislatura", "Legislature"]], leg ? "legislatura" : "governo")}</select></label>
        <label class="campo">${leg ? "Legislatura" : "Governo"}<select id="vf-g">${opz(unita, u)}</select></label>
        <label class="campo">Indicatore<select id="vf-i">${opz(VF.ind.map((x) => [x.id, x.nome]), I.id)}</select></label>
      </div>
      ${verdetto}
      <div class="vf-carte">
        ${carta(1, "Assoluto o confrontato?", `<p><strong>Solo Italia:</strong> ${fmt(rb.it)} ${I.tipo === "media" ? "di media negli anni contati" : `di variazione dal ${a0 - 1} al ${a1}`}${rkIt ? `, ${rkIt[0]}° su ${rkIt[1]} ${parola}` : ""}.</p>
          <p><strong>Rispetto ai vicini:</strong> ${I.vicini ? `media di Francia, Germania e Spagna ${fmt(rb.vic)}, differenza ${segnato(rb.diff)}${rb.rango ? `, ${rb.rango}° su ${rb.n}${descr ? " (1° = calo maggiore, non un giudizio)" : ""}` : ""}.` : "per questo indicatore non esiste un confronto omogeneo con gli altri Paesi."}</p>`)}
        ${carta(2, "Quali anni?", `<p><strong>Anni ${leg ? "della legislatura" : "del mandato"} (${esc(rb.anni || "n.d.")}):</strong> ${rb.rango ? `${rb.rango}° su ${rb.n}` : fmt(rb.it)}.</p>
          <p><strong>Spostati di uno (${esc(rr.anni || "n.d.")}):</strong> ${rr.rango ? `${rr.rango}° su ${rr.n}` : fmt(rr.it)}. Le misure agiscono spesso in ritardo: se le due righe sono molto diverse, chi cita una sola versione sceglie anche il risultato.</p>`)}
        ${carta(3, "Livello o variazione?", fineIt == null ? `<p>Serie annuale non disponibile per questi anni.</p>` : `<p><strong>Livello italiano:</strong> ${fmtLiv(val("IT", a0 - 1))} nel ${a0 - 1}, ${fmtLiv(fineIt)} nel ${a1}${vic(a1) != null ? ` (vicini ${fmtLiv(vic(a1))})` : ""}.</p>
          <p>Nel ${a1} era ${livTxt}. «Record» parla del livello, «è migliorato» della variazione: possono essere veri o falsi in modo indipendente.</p>`)}
        ${carta(4, "Che cosa resta fuori?", altri.length ? `<p>Gli altri indicatori dello stesso ${leg ? "periodo" : "governo"}, rispetto ai vicini:</p><p class="vf-sotto">Migliori</p><ul>${lista(altri.slice(0, 2))}</ul><p class="vf-sotto">Peggiori</p><ul>${lista(altri.slice(-2).reverse())}</ul>` : "<p>Nessun altro indicatore disponibile.</p>")}
        ${carta(5, "Qual è la fonte?", `<p>${esc(I.fonte)}${I.anni_dati ? ` (${esc(I.anni_dati)})` : ""}.</p>${I.descr ? `<p><strong>Che cosa misura:</strong> ${esc(I.descr)}.</p>` : ""}<p>${ext(repo + "/blob/main/storia/serie/" + I.file + ".csv", "Serie annuale completa")} · ${ext(repo + "/blob/main/storia/governi_metodo.md", "metodo")}</p>`)}
      </div>
      <section class="blocco"><h2>Come dirlo correttamente</h2>
        <p class="card vf-frase" id="vf-frase">${esc(maiu(frase))}</p>
        <div class="azioni"><button class="btn s" type="button" id="vf-copia">${icona("copy")}Copia la frase</button><a class="btn s" href="#/dati/governi?g=${esc(u)}${leg ? "&per=legislatura" : ""}">Tutti gli indicatori di questo ${leg ? "periodo" : "governo"}</a></div>
      </section>
      <section class="blocco"><h2>La lettura ragionata</h2>
        <div class="quattro">${Q4.map(([k, t, ic]) => `<div class="card q4"><p class="q4-t">${icona(ic)}${t}</p><p>${esc(VF[k] || "")}</p></div>`).join("")}</div>
        ${VF.oceano_blu ? `<h3 class="q4-sotto">Perché questa verifica è diversa <small>griglia della strategia oceano blu</small></h3>${grigliaErrc(VF.oceano_blu, "Elimina, riduce, aumenta, crea")}` : ""}
      </section>
      ${(VF.limiti || []).length ? `<div class="avviso"><div class="avviso-titolo">${icona("info")}Limiti da tenere presenti</div><ul>${VF.limiti.map((x) => `<li>${esc(x)}</li>`).join("")}</ul></div>` : ""}`;
  }
  // ---------- Punteggio da più punti di vista (storia/script/punti_di_vista.py) ----------
  const PV_PESI = ["non conta", "peso normale", "conta il doppio", "conta il triplo"];
  function sezionePV(leg) {
    const P = GV.punti_di_vista;
    const tipo = leg ? "legislatura" : "governo";
    if (!P || !P.righe || !(P.righe[tipo] || []).length) return "";
    const rr = P.righe[tipo], n = rr[0].n_unita;
    const qp = leg ? "&per=legislatura" : "";
    const pc = (x) => `${nf(x, x > 0 && x < 1 ? 1 : 0)}%`;
    const posto = (x) => `${nf(x, Number.isInteger(x) ? 0 : 1)}°`;
    return `<section class="card blocco" id="punti-di-vista"><h2>Punteggio da più punti di vista <small>${n} ${leg ? "legislature" : "governi"}, 4.014 combinazioni di pesi</small></h2>
      <p>${esc(P.in_breve || "")}</p>
      <p class="risposta">${esc((leg ? P.cosa_legislature : P.cosa) || "")}</p>
      <div class="tabella-scorre"><table class="tabella pv-tab a-card"><thead><tr><th>${leg ? "Legislatura" : "Governo"}</th><th class="num">Punteggio equo</th><th>Quanto cambia con i pesi</th><th class="num">Nel primo terzo</th><th class="num">Con pesi uguali</th><th>Nei 14 punti di vista dichiarati</th></tr></thead>
      <tbody>${rr.map((r) => `<tr><td class="principale"><span class="pv-posto">${r.posto_equo}°</span> <a href="#/dati/governi?g=${esc(r.id)}${qp}">${esc(r.etichetta)}</a><small>anni ${esc(r.anni)}${r.ambiti_mancanti ? ` · senza dati: ${esc(r.ambiti_mancanti)}` : ""}</small></td>
        <td class="num" data-etichetta="Punteggio equo"><span><strong>${Math.round(r.punteggio_equo)}</strong></span></td>
        <td data-etichetta="Quanto cambia con i pesi"><span class="pv-v"><span class="pv-int" role="img" aria-label="da ${Math.round(r.p10)} a ${Math.round(r.p90)}"><span class="pv-fascia" style="left:${r.p10}%;width:${Math.max(r.p90 - r.p10, 1)}%"></span><span class="pv-med" style="left:${r.punteggio_equo}%"></span></span><small>da ${Math.round(r.p10)} a ${Math.round(r.p90)}</small></span></td>
        <td class="num" data-etichetta="Nel primo terzo"><span>${pc(r.primo_terzo)}<small>ultimo terzo ${pc(r.ultimo_terzo)}</small></span></td>
        <td class="num" data-etichetta="Con pesi uguali"><span>${posto(r.posto_pesi_uguali)}</span></td>
        <td data-etichetta="Nei 14 punti di vista"><span class="pv-v">${r.posto_migliore === r.posto_peggiore ? `sempre ${posto(r.posto_migliore)}` : `dal ${posto(r.posto_migliore)} al ${posto(r.posto_peggiore)}`}<small>peggiore: ${esc(r.punto_peggiore)}</small></span></td></tr>`).join("")}</tbody></table></div>
      <p class="nota">Punteggio equo: posizione mediana da 0 (ultimo) a 100 (primo) su tutte le combinazioni di pesi tra gli ambiti, con gli anni ${leg ? "della legislatura" : "del mandato"} e con quelli spostati di uno. La barra va dal 10° al 90° percentile: più è corta, più il giudizio non dipende dai pesi.</p>
      <h3 class="q4-sotto">Il tuo punto di vista <small>scegli quanto conta ogni ambito</small></h3>
      <div class="simulatore pv-sim" data-pv-tipo="${tipo}">
        <div class="card">
          <div class="segmenti" role="group" aria-label="Pesi predefiniti"><button type="button" data-pv-preset="">Pesi uguali</button>${AMBITI_GV.map(([a, t]) => `<button type="button" data-pv-preset="${esc(a)}">Prima ${esc(t.toLowerCase())}</button>`).join("")}</div>
          ${AMBITI_GV.map(([a, t], j) => `<div class="cursore"><label for="pv-w${j}">${esc(t)} <output id="pv-o${j}" for="pv-w${j}"></output></label><input type="range" id="pv-w${j}" data-pv-amb="${esc(a)}" min="0" max="3" step="1" value="1"></div>`).join("")}
          <label class="pv-check"><input type="checkbox" id="pv-ritardo"> Anni spostati di uno (effetti in ritardo)</label>
          <p class="nota">Con i tuoi pesi il punteggio è la media pesata delle posizioni per ambito della tabella sopra; un ambito senza dati resta fuori.</p>
        </div>
        <div class="card"><h4 class="pv-h">Ordine con i tuoi pesi</h4><p class="nota">Le frecce indicano lo spostamento rispetto ai pesi uguali.</p><ol class="classifica" id="pv-lista" aria-live="polite"></ol></div>
      </div>
      <details class="pv-metodo"><summary>Come si calcola e limiti</summary>
        <p><strong>Perché.</strong> ${esc(P.perche || "")}</p><p><strong>Come.</strong> ${esc(P.come || "")}</p><p><strong>Chi sceglie.</strong> ${esc(P.chi || "")}</p>
        ${P.oceano_blu ? grigliaErrc(P.oceano_blu, "Elimina, riduce, aumenta, crea") : ""}
        <ul>${(P.limiti || []).map((x) => `<li>${esc(x)}</li>`).join("")}</ul>
        <p>${ext(repo + "/blob/main/storia/punti_di_vista.md", "Tabella completa")} · ${ext(repo + "/blob/main/storia/script/punti_di_vista.py", "script del calcolo")}</p>
      </details>
    </section>`;
  }

  function montaPV() {
    const box = $(".pv-sim"), P = GV.punti_di_vista, tipo = box.dataset.pvTipo;
    const A = P.ambiti[tipo] || {}, nomi = Object.fromEntries(P.righe[tipo].map((r) => [r.id, r]));
    const qp = tipo === "legislatura" ? "&per=legislatura" : "";
    const cursori = $$("[data-pv-amb]", box);
    const calcola = (pesi, ver) => Object.keys(nomi).map((id) => {
      const s = (A[id] || {})[ver] || {};
      let num = 0, den = 0;
      AMBITI_GV.forEach(([a]) => { if (s[a] != null && pesi[a] > 0) { num += pesi[a] * s[a]; den += pesi[a]; } });
      return { id, v: den ? num / den : null };
    }).filter((x) => x.v != null).sort((a, b) => b.v - a.v);
    const aggiorna = () => {
      const pesi = {};
      cursori.forEach((c, j) => { pesi[c.dataset.pvAmb] = +c.value; $("#pv-o" + j).textContent = PV_PESI[+c.value]; });
      const ver = $("#pv-ritardo").checked ? "ritardo_1_anno" : "base";
      const base = calcola(Object.fromEntries(AMBITI_GV.map(([a]) => [a, 1])), ver).map((x) => x.id);
      const lista = calcola(pesi, ver);
      $("#pv-lista").innerHTML = lista.length ? lista.map((x, i) => {
        const salto = base.indexOf(x.id) - i;
        return `<li><span class="pos">${i + 1}</span><span><a href="#/dati/governi?g=${esc(x.id)}${qp}">${esc(nomi[x.id].etichetta)}</a></span>
          <span class="salto ${salto > 0 ? "su" : salto < 0 ? "giu" : ""}" aria-label="${salto > 0 ? `sale di ${salto}` : salto < 0 ? `scende di ${-salto}` : "stessa posizione"}">${salto > 0 ? "▲ " + salto : salto < 0 ? "▼ " + -salto : "="}</span>
          <div class="barra" aria-hidden="true"><span style="width:${Math.max(0, x.v)}%"></span></div></li>`;
      }).join("") : `<li>Dai un peso ad almeno un ambito.</li>`;
    };
    cursori.forEach((c) => c.addEventListener("input", aggiorna));
    $("#pv-ritardo").addEventListener("change", aggiorna);
    $$("[data-pv-preset]", box).forEach((b) => b.addEventListener("click", () => { cursori.forEach((c) => { c.value = !b.dataset.pvPreset ? 1 : c.dataset.pvAmb === b.dataset.pvPreset ? 2 : 1; }); aggiorna(); }));
    aggiorna();
  }

  function montaVerifica() {
    const vai = (k, v) => { const q = new URLSearchParams(location.hash.split("?")[1] || ""); q.set(k, v); if (k === "per") q.delete("g"); location.hash = "#/dati/verifica?" + q.toString(); };
    $("#vf-per").addEventListener("change", (e) => vai("per", e.target.value));
    $("#vf-g").addEventListener("change", (e) => vai("g", e.target.value));
    $("#vf-i").addEventListener("change", (e) => vai("i", e.target.value));
    $("#vf-copia").addEventListener("click", async (e) => { try { await navigator.clipboard.writeText($("#vf-frase").textContent); e.currentTarget.lastChild.textContent = "Frase copiata"; } catch (err) { /* appunti non disponibili */ } });
  }

  const ORIZZ = ["breve", "medio", "lungo"];
  function simulatore() {
    return `${schedeProgramma("valori")}
      <p class="risposta">Il programma non sceglie un unico peso tra i valori: qui puoi provare il tuo. La classifica si ricalcola con i punteggi dei tre valutatori AI. Le proposte che «convengono quasi sempre» restano in alto con quasi ogni combinazione.</p>
      <div class="simulatore">
        <div class="card">
          <h2 style="font-size:20px">In tre passi</h2>
          <fieldset class="passi-valori"><legend><span class="passo">1</span>Quali valori contano di più per te? Scegline fino a tre.</legend>
            <div class="scelte-valori" data-passo="su">${D.valori.map((v) => `<button type="button" class="scelta-valore" data-valore="${v.id}" aria-pressed="false">${esc(v.nome)}</button>`).join("")}</div></fieldset>
          <fieldset class="passi-valori"><legend><span class="passo">2</span>Ce n'è uno che per te conta meno? Facoltativo.</legend>
            <div class="scelte-valori" data-passo="giu">${D.valori.map((v) => `<button type="button" class="scelta-valore" data-valore="${v.id}" aria-pressed="false">${esc(v.nome)}</button>`).join("")}</div></fieldset>
          <p class="passi-valori"><span class="passo">3</span><span id="passi-esito">Guarda come cambia la classifica.</span> <button type="button" class="btn terziario s" data-azione-valori="azzera">Ricomincia</button></p>
          <details class="richiudibile"><summary>Regola tu i pesi, uno per uno<span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo">
          <div class="segmenti" role="group" aria-label="Pesi predefiniti">
            <button type="button" data-preset="uguali">Pesi uguali</button>${["FUT", "EQU", "BEN", "INN", "SIC"].map((id) => `<button type="button" data-preset="${id}">Più ${esc((D.valori.find((v) => v.id === id) || {}).nome || id).split(" ")[0].toLowerCase()}</button>`).join("")}
          </div>
          ${D.valori.map((v) => `<div class="cursore"><label for="w-${v.id}">${esc(v.nome)} <output id="wv-${v.id}" for="w-${v.id}"></output></label><input type="range" id="w-${v.id}" data-peso="${v.id}" min="0" max="100" value="50"></div>`).join("")}
          <h3 style="margin-top:16px;font-size:16px">Orizzonti di tempo</h3>
          ${ORIZZ.map((o) => `<div class="cursore"><label for="h-${o}">${o[0].toUpperCase() + o.slice(1)} periodo <output id="hv-${o}" for="h-${o}"></output></label><input type="range" id="h-${o}" data-orizzonte="${o}" min="0" max="100" value="${o === "lungo" ? 40 : 30}"></div>`).join("")}
          <p class="nota">Regola della Carta: il lungo periodo pesa almeno quanto il breve. Il cursore si adegua da solo.</p>
        </div></details>
        </div>
        <div class="card"><h2 style="font-size:20px">Classifica</h2><p class="nota">Effetto pesato sui valori; le frecce indicano lo spostamento rispetto ai pesi uguali.</p><ol class="classifica" id="classifica" aria-live="polite"></ol></div>
      </div>`;
  }
  // tre passi: i valori scelti pesano 90, quello che conta meno 10, gli altri 40 (sulla stessa scala dei cursori)
  function applicaPassiValori() {
    const su = $$('[data-passo="su"] .scelta-valore[aria-pressed=true]').map((x) => x.dataset.valore);
    const giu = $$('[data-passo="giu"] .scelta-valore[aria-pressed=true]').map((x) => x.dataset.valore);
    $$('[data-passo="giu"] .scelta-valore').forEach((x) => { x.disabled = su.includes(x.dataset.valore); });
    D.valori.forEach((v) => { $("#w-" + v.id).value = !su.length && !giu.length ? 50 : su.includes(v.id) ? 90 : giu.includes(v.id) && !su.includes(v.id) ? 10 : 40; });
    const nome = (id) => (D.valori.find((v) => v.id === id) || {}).nome || id;
    $("#passi-esito").textContent = su.length || giu.length ? `Classifica ricalcolata: conta di più ${su.map(nome).join(", ") || "—"}${giu.length ? `, conta meno ${nome(giu[0])}` : ""}. Le frecce mostrano chi sale e chi scende.` : "Guarda come cambia la classifica.";
    aggiornaClassifica();
  }
  function aggiornaClassifica() {
    const w = {}, h = {};
    D.valori.forEach((v) => { w[v.id] = +$("#w-" + v.id).value; $("#wv-" + v.id).textContent = w[v.id]; });
    if (+$("#h-lungo").value < +$("#h-breve").value) $("#h-lungo").value = $("#h-breve").value;
    ORIZZ.forEach((o) => { h[o] = +$("#h-" + o).value; $("#hv-" + o).textContent = h[o]; });
    const sw = Object.values(w).reduce((a, b) => a + b, 0) || 1, sh = Object.values(h).reduce((a, b) => a + b, 0) || 1;
    const punteggio = (p, pesi, oriz) => D.valori.reduce((acc, v, j) => acc + pesi[v.id] * ORIZZ.reduce((a, o, k) => a + oriz[o] * p.punteggi[j][k], 0), 0);
    const uguali = Object.fromEntries(D.valori.map((v) => [v.id, 1 / D.valori.length])), oU = { breve: 1 / 3, medio: 1 / 3, lungo: 1 / 3 };
    const pw = Object.fromEntries(Object.entries(w).map(([k, x]) => [k, x / sw])), ph = Object.fromEntries(Object.entries(h).map(([k, x]) => [k, x / sh]));
    const con = D.proposte.filter((p) => p.punteggi);
    const base = con.map((p) => [p.id, punteggio(p, uguali, oU)]).sort((a, b) => b[1] - a[1]).map((x) => x[0]);
    const lista = con.map((p) => ({ p, u: punteggio(p, pw, ph) })).sort((a, b) => b.u - a.u);
    const max = Math.max(...lista.map((x) => Math.abs(x.u)), 0.01);
    $("#classifica").innerHTML = lista.map((x, i) => {
      const salto = base.indexOf(x.p.id) - i;
      return `<li><span class="pos">${i + 1}</span><span><a href="${linkP(x.p.id)}">${nomeP(x.p)}</a> <span class="codice">${esc(x.p.id)}</span> ${x.p.classe === "robusta" ? chipClasse("robusta") : ""}</span>
        <span class="salto ${salto > 0 ? "su" : salto < 0 ? "giu" : ""}" aria-label="${salto > 0 ? `sale di ${salto}` : salto < 0 ? `scende di ${-salto}` : "stessa posizione"}">${salto > 0 ? "▲ " + salto : salto < 0 ? "▼ " + -salto : "="}</span>
        <div class="barra" aria-hidden="true"><span style="width:${Math.max(0, x.u) / max * 100}%"></span></div></li>`;
    }).join("");
    icone();
  }

  // ---------- Il programma in una pagina: perché, come, cosa misuriamo, chi ne beneficia ----------
  const QUATTRO = [["perche", "heart", "Perché", "Il valore che vogliamo dare"], ["come", "route", "Come", "Le misure e come si pagano"],
    ["cosa", "target", "Cosa misuriamo", "Come sapremo se ce l'abbiamo fatta"], ["chi", "users-round", "Chi ne beneficia", "Le persone avvantaggiate"]];
  const testaQuattro = (k) => { const q = QUATTRO.find((x) => x[0] === k); return `<p class="q-etichetta q-${k}">${icona(q[1])}${q[2]}</p>`; };
  const nomeValore = (id) => (D.valori.find((v) => v.id === id) || {}).nome || id;
  const numIndic = (x) => x == null || x === "" ? null : Number(x).toLocaleString("it-IT", { maximumFractionDigits: 2 });
  function rigaIndicatore(id) {
    const o = (D.schema.indicatori || {})[id];
    if (!o) return "";
    const un = String(o.unita || "");
    const u = !un ? "" : un === "%" ? "%" : un.startsWith("%") ? "% " + esc(un.slice(1).trim()) : " " + esc(un);
    const b = numIndic(o.base), t = numIndic(o.obiettivo_5a);
    const freccia = o.direzione === "giu" ? "trending-down" : "trending-up";
    const da = b != null ? `${b}${u}` : `<span class="nota">${esc(piano(o.testo_base) || "da rilevare")}</span>`;
    const a = t != null ? `<strong>${t}${u}</strong>` : `<strong>${esc(piano(o.testo_5a) || "—")}</strong>`;
    const fonte = [o.fonte, o.periodo].filter(Boolean).join(", ");
    return `<li><span class="q-ind-nome">${esc(piano(o.nome))}</span>
      <span class="q-ind-valori">${da} ${icona(freccia)} ${a} <span class="nota">in 5 anni</span></span>
      <span class="nota">${fonte ? `Base: ${esc(fonte)} · ` : ""}<a href="${linkP(o.proposta)}" title="${esc(o.proposta)}">la misura</a></span></li>`;
  }
  function unaPagina(params) {
    const S = D.schema || {};
    if (!S.missioni) return `${schedeProgramma("una-pagina")}${vuoto("Lo schema del programma non è ancora disponibile.")}`;
    const sc = scenario(params.get("scenario") || RIF_ID);
    const P = S.programma || {};
    const costo = (ids) => ids.reduce((a, id) => a + ((sc.misure[id] || {}).costo || 0), 0);
    const cop = D.coperture.filter((c) => sc.coperture.includes(c.misura_id) && c.gettito_min > 0).sort((a, b) => (b.gettito_min || 0) - (a.gettito_min || 0));
    const dose = (m) => !m ? misuratore(null) : m.variante === "ZERO" && !(m.costo > 0) ? `<span class="chip">${icona("scroll-text")}Solo regole, costo zero</span>` : misuratore(m.variante) + `<span class="nota">${euro(m.costo)}</span>`;
    const misura = (id) => { const p = proposta(id), m = sc.misure[id]; if (!p) return ""; return `<li class="${m ? "" : "fuori"}"><a href="${linkP(id)}" title="${esc(id)}">${nomeP(p)}</a><span class="q-dose">${dose(m)}</span></li>`; };
    const missione = (m) => {
      const dentro = m.proposte.filter((id) => sc.misure[id]).sort((a, b) => sc.misure[b].costo - sc.misure[a].costo);
      const fuori = m.proposte.filter((id) => !dentro.includes(id));
      const prime = dentro.filter((id) => sc.misure[id].variante !== "ZERO").slice(0, 5), altre = dentro.filter((id) => !prime.includes(id));
      const fonteChi = (g) => !g.fonte ? "" : /da stimare/i.test(g.fonte) ? badge("verificare", "Numero da stimare: la fonte non è ancora disponibile.") : badge(/stima|elaborazione|calcol/i.test(g.fonte) ? "stima" : "verificato", g.fonte);
      return `<article class="card missione" id="${esc(m.id)}" aria-labelledby="t-${esc(m.id)}">
        <header class="missione-testa">${icona(m.icona || "circle")}<div><h2 id="t-${esc(m.id)}">${esc(m.titolo)}</h2>
          <p class="nota">${dentro.length} misure su ${m.proposte.length} · ${euro(costo(m.proposte))} l'anno ${badge("stima", STIMA)}</p></div></header>
        <details class="missione-apri"><summary>Apri la missione: perché, come si paga, che cosa misuriamo, chi ne beneficia</summary><div class="quattro">
          <section class="q-cella">${testaQuattro("perche")}<p>${esc(m.perche)}</p><div class="chips">${(m.valori || []).map((v) => `<span class="chip info">${esc(nomeValore(v))}</span>`).join("")}</div></section>
          <section class="q-cella">${testaQuattro("come")}<p>${esc(m.come)}</p>
            <p class="q-sotto">Le misure con più risorse</p>
            <ul class="q-misure">${prime.map(misura).join("")}</ul>
            ${altre.length ? `<details class="leggi"><summary>Altre ${altre.length} ${altre.length === 1 ? "misura" : "misure"} nel programma</summary><ul class="q-misure">${altre.map(misura).join("")}</ul></details>` : ""}
            ${fuori.length ? `<details class="leggi"><summary>${fuori.length} ${fuori.length === 1 ? "misura fuori" : "misure fuori"} da questa versione</summary><ul class="q-misure">${fuori.map(misura).join("")}</ul></details>` : ""}
            <p class="q-sostenibile">${icona("scale")}<span><strong>Sostenibilità.</strong> ${esc(m.sostenibilita)}</span></p></section>
          <section class="q-cella">${testaQuattro("cosa")}<ul class="q-ind">${(m.indicatori || []).map(rigaIndicatore).join("")}</ul></section>
          <section class="q-cella">${testaQuattro("chi")}<ul class="q-lista-chi">${(m.chi || []).map((g) => `<li><strong>${esc(g.gruppo)}</strong>${g.quanti ? `<span class="q-quanti">${esc(g.quanti)} ${fonteChi(g)}</span>` : ""}<span>${esc(g.cosa_cambia)}</span></li>`).join("")}</ul></section>
        </div></details></article>`;
    };
    return `${schedeProgramma("una-pagina")}
      ${aperturaProgramma(sc, `<div class="filtri-barra"><label class="campo">Versione del programma<select id="schema-scenario">${D.scenari.map((x) => `<option value="${x.id}" ${x.id === sc.id ? "selected" : ""}>${esc(x.nome)}${x.id === RIF_ID ? " (riferimento)" : ""}</option>`).join("")}</select></label></div>`)}
      <p class="nota">Qui sotto, per ogni missione: <strong>perché</strong> la facciamo, <strong>come</strong> e con quali soldi, <strong>che cosa misuriamo</strong> per dire che ce l'abbiamo fatta e <strong>chi ne beneficia</strong>.</p>

      <section class="tela" aria-label="Il programma in quattro domande">
        ${QUATTRO.map(([k, ic, t, sotto]) => `<div class="tela-cella q-${k}"><p class="q-etichetta">${icona(ic)}${t}</p><p class="nota">${sotto}</p><p class="tela-testo">${esc(P[k] || "")}</p></div>`).join("")}
      </section>

      <section class="sezione" aria-labelledby="t-conti">
        <div class="sezione-testa"><h2 id="t-conti">I conti in una riga</h2><a href="#/programma/coperture">Come si paga</a></div>
        <div class="griglia g2 g4-d">
          <div class="card kpi"><p class="etichetta">Spesa nuova</p><p class="numero">${nf(sc.spesa, 1)}<small>mld/anno</small></p><p class="nota">a regime</p>${badge("stima", STIMA)}</div>
          <div class="card kpi"><p class="etichetta">Risorse</p><p class="numero">${nf(sc.risorse ?? sc.gettito, 1)}<small>mld/anno</small></p><p class="nota">coperture nuove, fondi europei già stanziati e tariffe, con il gettito al minimo: il dettaglio è nelle barre qui sotto</p></div>
          <div class="card kpi"><p class="etichetta">Nuovo deficit</p><p class="numero">${sc.deficit > 0 ? nf(sc.deficit, 1) : "0"}<small>mld</small></p><p class="nota">${sc.deficit > 0 ? "spesa non coperta" : `margine sulle risorse generali: ${nf(sc.margine_generali ?? sc.margine ?? 0, 1)} mld${sc.vincolati_non_usati > 0 ? ` (più ${nf(sc.vincolati_non_usati, 1)} di fondi vincolati non spostabili)` : ""}`}</p></div>
          <div class="card kpi"><p class="etichetta">Misure</p><p class="numero">${Object.keys(sc.misure).length}<small>su ${D.proposte.length}</small></p><p class="nota">in ${S.missioni.length} missioni; ${Object.values(sc.misure).filter((m) => m.variante === "ZERO").length} sono solo regole, a costo zero</p></div>
        </div>
        <div class="card" style="margin-top:16px">${barreSoldi([sc])}<details class="leggi"><summary>Il dettaglio in parole</summary><p class="nota">${fontiSoldi(sc)}.</p></details></div>
        ${sc.temporanei_2029 > 0 ? avvisoDopo2029(sc) : ""}
        ${(sc.annuale || []).length ? avvisoAnnuale(sc) : ""}
      </section>

      ${(P.indicatori_chiave || []).length ? `<section class="sezione" aria-labelledby="t-chiave">
        <div class="sezione-testa"><h2 id="t-chiave">Ce l'avremo fatta se…</h2><a href="#/dati/obiettivi">Tutti gli obiettivi</a></div>
        <ul class="q-ind griglia g2-d">${P.indicatori_chiave.map(rigaIndicatore).join("")}</ul></section>` : ""}

      <section class="sezione" aria-labelledby="t-missioni">
        <div class="sezione-testa"><h2 id="t-missioni">Le ${S.missioni.length} missioni</h2></div>
        <nav class="temi nav-missioni" aria-label="Missioni">${S.missioni.map((m) => `<a href="#${esc(m.id)}" data-ancora>${esc(m.titolo)}<span>${euro(costo(m.proposte))}</span></a>`).join("")}</nav>
        <div class="missioni">${S.missioni.map(missione).join("")}</div>
      </section>

      <section class="sezione" aria-labelledby="t-contribuisce">
        <div class="sezione-testa"><h2 id="t-contribuisce">Chi contribuisce</h2><a href="#/programma/coperture">Tutte le coperture</a></div>
        <p class="nota" style="margin-top:-8px">Le coperture attive in questa versione, dalla più grande. Ogni euro di spesa ha una copertura certa: niente deficit, niente recupero di evasione non ancora incassato.</p>
        ${(() => { const tab = (v) => `<div class="tabella-box"><table class="tabella a-card"><thead><tr><th>Copertura</th><th>Chi paga o rinuncia</th><th class="num">Gettito minimo</th></tr></thead><tbody>${v.map((c) => `<tr><td class="principale"><span class="mono nota">${esc(c.misura_id)}</span><br>${esc(c.descrizione)}</td><td data-etichetta="Chi paga">${esc(c.chi_paga)}</td><td class="num" data-etichetta="Gettito minimo"><span class="barretta" aria-hidden="true"><span style="width:${(c.gettito_min / cop[0].gettito_min * 100).toFixed(1)}%"></span></span>${nf(c.gettito_min)} mld</td></tr>`).join("")}</tbody></table></div>`;
          return tab(cop.slice(0, 5)) + (cop.length > 5 ? `<details class="leggi"><summary>Le altre ${cop.length - 5} coperture</summary>${tab(cop.slice(5))}</details>` : ""); })()}
      </section>
      <div class="azioni" style="margin-top:24px"><a class="btn primario" href="#/programma">Tutte le ${D.proposte.length} proposte ${icona("arrow-right")}</a>${azioniCondividi()}</div>`;
  }

  // Che cosa cambia per me: profili tipo (programma/profili.yaml), con stato e tempi presi dal programma di riferimento
  // ---------- La tua busta paga con GovernAI (calcolo in docs/busta.js, regole in programma/busta_paga.yaml) ----------
  const eur0 = (n) => `${n < -0.5 ? "−" : ""}${String(Math.abs(Math.round(n))).replace(/\B(?=(\d{3})+(?!\d))/g, ".")} €`;
  const segno = (n) => Math.round(n) === 0 ? "0 €" : (n > 0 ? "+" : "−") + eur0(Math.abs(n));
  function bustaPaga(params) {
    const Q = D.busta || {};
    if (!Q.programma || !window.BUSTA) return `${schedeProgramma("busta-paga")}${vuoto("Il calcolatore non è ancora disponibile.")}`;
    const G = Q.programma, ral = params.get("ral") || "30000";
    const campo = (id, etich, aiuto, val = "") => `<label class="campo">${etich}<input type="number" inputmode="decimal" min="0" step="1" id="${id}" value="${esc(val)}" placeholder="0">${aiuto ? `<small>${aiuto}</small>` : ""}</label>`;
    return `${schedeProgramma("busta-paga")}
      <p class="risposta">Quanto cambierebbe il tuo stipendio netto con il programma, a regime? Inserisci la retribuzione annua lorda (RAL). Il calcolo usa le regole IRPEF del 2026 e le misure del programma ${esc(G.scenario || "intermedio")} che toccano la busta paga. È una stima: non sostituisce il cedolino né un CAF.</p>
      <form class="busta-form" onsubmit="return false">
        <div class="busta-campi">
          ${campo("bp-ral", "Retribuzione annua lorda (RAL)", "Lavoro dipendente, tempo indeterminato, tutto l'anno.", ral)}
          <label class="campo">Quanto vale il taglio delle tasse<select id="bp-scen">${(G.dividendo || []).map((d) => `<option ${d.scenario === "Centrale" ? "selected" : ""}>${esc(d.scenario)}</option>`).join("")}</select><small>Dipende da quanto lavoro ripetitivo si automatizza davvero.</small></label>
        </div>
        <details class="richiudibile"><summary>${icona("receipt")}Le tue spese detraibili e il fondo pensione (facoltativo)<span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo busta-campi">
          ${campo("bp-san", "Spese sanitarie l'anno", "Visite, farmaci, esami.")}
          <label class="campo campo-spunta"><input type="checkbox" id="bp-cron"> Spese per disabilità, malattia cronica grave o non autosufficienza</label>
          ${campo("bp-premi", "Premi di assicurazioni vita e infortuni", "Fino a 530 € detraibili.")}
          ${campo("bp-vet", "Spese veterinarie", "Fino a 550 € detraibili.")}
          ${campo("bp-sport", "Spese per lo sport di figlie e figli 5-18 anni", "Fino a 210 € per ciascuno.")}
          ${campo("bp-figli", "Quante figlie e figli fanno sport", "")}
          ${campo("bp-fondo", "Contributi al fondo pensione", "Quelli che versi tu e il datore, fino a 5.164 €.")}
        </div></details>
      </form>
      <div id="bp-esito" aria-live="polite"></div>
      <section class="sezione"><h2>Come leggere il risultato</h2>
        <ul class="elenco-punti">
          <li><strong>Taglio delle tasse sul lavoro:</strong> ${esc(G.dividendo_ipotesi || "")} <a href="#/programma/ai">Le stime nella pagina AI e Stato</a>.</li>
          <li><strong>Dal quando:</strong> le detrazioni cambiano dal ${Math.min(...(G.misure || []).map((m) => m.dal))}; il taglio delle tasse arriva al più presto dal 2030. «Con GovernAI» indica il risultato quando tutto è a regime, con le regole del 2026 per il resto.</li>
          <li><strong>Che cosa non è nel calcolo:</strong></li>
        </ul>
        <ul class="elenco-punti">${(G.non_calcolate || []).map((x) => `<li>${esc(x)}</li>`).join("")}</ul>
        <p class="nota">Ipotesi: addizionali regionale e comunale al ${nf(Q.regole.addizionali.regionale.valore * 100, 2)}% e ${nf(Q.regole.addizionali.comunale.valore * 100, 1)}% (valori tipici: nella tua Regione e nel tuo Comune possono essere diversi); nessun familiare a carico, mutuo o altro reddito; contributi INPS del lavoratore al ${nf(Q.regole.inps.dipendente.aliquota_lavoratore * 100, 2)}%. Le regole sono verificate norma per norma in <code>analisi/chi_paga/parametri.yaml</code> e <code>programma/busta_paga.yaml</code>; il calcolo, in <code>docs/busta.js</code>, dà gli stessi numeri del calcolatore <a href="#/programma/chi-paga">Chi paga davvero</a>.</p>
      </section>`;
  }
  function aggiornaBusta() {
    const Q = D.busta, v = (id) => +(($(id) || {}).value || 0);
    const x = { ral: v("#bp-ral"), sanitarie: v("#bp-san"), cronica: $("#bp-cron").checked, premi: v("#bp-premi"), veterinarie: v("#bp-vet"), sport: v("#bp-sport"), figli: v("#bp-figli"), fondo: v("#bp-fondo") };
    const sc = $("#bp-scen").value;
    const o = BUSTA.calcola(Q, x, false), g = BUSTA.calcola(Q, x, true, sc);
    const M = Object.fromEntries((Q.programma.misure || []).map((m) => [m.id, m]));
    if (!x.ral) { $("#bp-esito").innerHTML = `<p class="nota">Inserisci la retribuzione annua lorda.</p>`; return; }
    const riga = (t, a, b, fmt = eur0, cls = "") => `<tr class="${cls}"><td class="principale">${t}</td><td class="num" data-etichetta="Oggi">${fmt(a)}</td><td class="num" data-etichetta="Con GovernAI">${fmt(b)}</td><td class="num" data-etichetta="Differenza">${segno(b - a)}</td></tr>`;
    const dNetto = g.netto - o.netto;
    const voci = [
      ["Taglio delle tasse sul lavoro (09-C11 e 09-C12)", g.dividendo, "dal 2030, a regime in circa dieci anni"],
      [M.SF06 ? M.SF06.titolo : "Spese sanitarie", g.oneri.sanitarie - o.oneri.sanitarie, M.SF06 ? `dal ${M.SF06.dal}. ${M.SF06.nota || ""}` : ""],
      [M.FN02 ? M.FN02.titolo : "Premi e veterinarie", g.oneri.premi + g.oneri.veterinarie - o.oneri.premi - o.oneri.veterinarie, M.FN02 ? `dal ${M.FN02.dal}. ${M.FN02.nota || ""}` : ""],
      [M.SF08 ? M.SF08.titolo : "Sport", g.oneri.sport - o.oneri.sport, M.SF08 ? `dal ${M.SF08.dal}` : ""],
      [M.SF22 ? M.SF22.titolo : "Fondo pensione", -g.tettoFondo, M.SF22 ? `dal ${M.SF22.dal}` : ""],
    ].filter(([, d], i) => i === 0 || Math.abs(d) >= 0.5);
    $("#bp-esito").innerHTML = `<div class="card busta-risultato"><p class="etichetta">Netto in più o in meno ogni anno, a regime</p>
        <p class="busta-cifra ${dNetto >= 0 ? "su" : "giu"}">${segno(dNetto)}</p>
        <p>${segno(dNetto / 12)} al mese su 12 mensilità · scenario ${esc(sc.toLowerCase())} del taglio delle tasse</p></div>
      <div class="tabella-scorre"><table class="tabella a-card busta-tab"><thead><tr><th>Ogni anno</th><th class="num">Oggi (regole 2026)</th><th class="num">Con GovernAI, a regime</th><th class="num">Differenza</th></tr></thead><tbody>
        ${riga("Retribuzione annua lorda", o.ral, g.ral)}
        ${riga("Contributi INPS a tuo carico", -o.inps, -g.inps)}
        ${riga("IRPEF", -o.irpef, -g.irpef)}
        ${riga("Addizionali regionale e comunale", -o.addizionali, -g.addizionali)}
        ${o.se || o.ti ? riga("Somma esente e trattamento integrativo", o.se + o.ti, g.se + g.ti) : ""}
        ${riga("Taglio delle tasse sul lavoro", o.dividendo, g.dividendo)}
        ${riga("<strong>Netto l'anno</strong>", o.netto, g.netto, eur0, "totale")}
        ${riga("Netto al mese (12 mensilità)", o.netto / 12, g.netto / 12)}
      </tbody></table></div>
      <h3>Che cosa cambia per te</h3>
      <ul class="elenco-punti">${voci.map(([t, d, q]) => `<li><strong>${segno(d)}</strong> · ${esc(t)}${q ? ` <span class="nota">(${esc(q)})</span>` : ""}</li>`).join("")}</ul>`;
  }
  function perMe(params) {
    const P = D.profili || [];
    if (!P.length) return `${schedeProgramma("per-me")}${vuoto("I profili non sono ancora disponibili.")}`;
    const sel = P.find((p) => p.id === params.get("profilo")) || null;
    const cal = (rif.calendario || {}).pieno_dal || {};
    const cop = Object.fromEntries((D.coperture || []).map((c) => [c.misura_id, c]));
    const attive = new Set(rif.coperture || []);
    const LIV = { PIENA: "versione completa", ESSENZIALE: "versione ridotta", PILOTA: "versione di prova", ZERO: "versione minima" };
    const scheda = (p) => `<a class="card profilo ${sel && sel.id === p.id ? "attivo" : ""}" href="#/programma/per-me?profilo=${encodeURIComponent(p.id)}" ${sel && sel.id === p.id ? 'aria-current="true"' : ""}><p class="etichetta">${icona(p.icona || "user")}${esc(p.titolo)}</p><p class="nota">${esc(p.in_breve || "")}</p></a>`;
    const voceG = (g) => {
      const pr = proposta(g.proposta) || {};
      const m = rif.misure[g.proposta];
      const ini = ((rif.calendario || {}).inizio || {})[g.proposta];
      const quando = m && cal[g.proposta] ? ` · comincia nel ${ini || "—"}, a pieno dal ${cal[g.proposta]}` : "";
      const stato = m ? `${LIV[m.variante] || esc(m.variante.toLowerCase())}${m.costo > 0 ? `, ${euro(m.costo)} l'anno` : ""}${quando}` : "non è nel programma di riferimento";
      return `<li><p><a href="${linkP(g.proposta)}"><strong>${pr.titolo ? nomeP(pr) : esc(g.proposta)}</strong></a> <span class="nota">(${esc(g.proposta)} · ${stato})</span></p><p>${esc(g.testo)}</p></li>`;
    };
    // titolo leggibile della copertura: la descrizione fino ai due punti, senza i codici tecnici tra parentesi; il codice va nella nota
    const nomeCop = (c, id) => { let t = String(c.descrizione || "").split(/:\s/)[0].replace(/\s*\((?=[^)]*\b[A-Z][A-Z0-9]+[.\-]\w)[^)]*\)/g, "").trim(); if (t.length > 140) t = t.slice(0, t.lastIndexOf(" ", 137)) + "…"; return t || id; };
    const voceP = (x) => {
      const c = cop[x.copertura] || {};
      return `<li><p><strong>${esc(nomeCop(c, x.copertura))}</strong> <span class="nota">(${esc(x.copertura)} · ${attive.has(x.copertura) ? `${c.gettito_min ? `${euro(c.gettito_min)} l'anno in tutto, ` : ""}attiva nel programma di riferimento` : "non attiva nel programma di riferimento"})</span></p><p>${esc(x.testo)}</p></li>`;
    };
    const dettaglio = sel ? `<section class="sezione" aria-labelledby="t-profilo"><h2 id="t-profilo">${icona(sel.icona || "user")}${esc(sel.titolo)}</h2>
        <p class="risposta">${esc(sel.in_breve || "")}</p>
        ${sel.chi ? `<p class="nota">${esc(sel.chi)}</p>` : ""}
        ${(() => { const q = sel.in_30_secondi || {}, e = q.esempi || []; return e.length || q.quando ? `<div class="card riassunto-profilo"><h3>${icona("timer")}In 30 secondi, con qualche esempio in euro</h3>
          <ul class="esempi-euro">${e.map((x) => `<li><span>${esc(x.testo)}</span> ${badge(x.stima ? "stima" : "fonte", x.fonte ? String(x.fonte) : STIMA)}</li>`).join("")}</ul>
          ${q.quando ? `<p class="quando">${icona("calendar")}<span><strong>Quando:</strong> ${esc(q.quando)}</span></p>` : ""}
          <p class="nota">Esempi semplici calcolati sui numeri del programma, non una simulazione del tuo caso.</p></div>` : ""; })()}
        <div class="griglia g2-d">
          <div class="card"><h3>${icona("circle-plus")}Che cosa ci guadagni</h3><ul class="voci-profilo">${(sel.guadagna || []).map(voceG).join("") || "<li>Nessuna misura dedicata.</li>"}</ul></div>
          <div class="card"><h3>${icona("circle-minus")}Che cosa ti può costare</h3><ul class="voci-profilo">${(sel.paga || []).map(voceP).join("") || "<li>Nessuna copertura che ti riguardi direttamente.</li>"}</ul></div>
        </div>
        ${(sel.da_sapere || []).length ? `<div class="avviso" style="margin-top:12px"><div class="avviso-titolo">${icona("info")}Da sapere</div><ul>${sel.da_sapere.map((t) => `<li>${esc(t)}</li>`).join("")}</ul></div>` : ""}
      </section>` : "";
    return `${schedeProgramma("per-me")}
      <p class="risposta">Scegli il profilo più vicino a te: vedi che cosa ti dà il <strong>${esc(rif.nome ? rif.nome.toLowerCase() : "programma di riferimento")}</strong>, che cosa ti può costare e che cosa è ancora incerto. Le misure partono in modo graduale tra il 2027 e il 2035, secondo il <a href="#/programma/una-pagina">calendario di avvio</a>.</p>
      ${dettaglio}
      ${sel ? `<h2 style="margin-top:24px">Altri profili</h2>` : ""}<div class="griglia g2 g4-d">${P.filter((p) => !sel || p.id !== sel.id).map(scheda).join("")}</div>
      <p class="nota" style="margin-top:16px">Testi scritti da un agente AI a partire dai dati del programma (<code>programma/profili.yaml</code>); stato, costi e tempi sono letti dal programma di riferimento e si aggiornano da soli. Sono profili tipo: per sapere quanto cambia in euro per ciascuna famiglia serve una microsimulazione, che non abbiamo ancora.</p>
      <div class="azioni" style="margin-top:24px"><a class="btn primario" href="#/programma/una-pagina">Il programma in una pagina ${icona("arrow-right")}</a>${azioniCondividi()}</div>`;
  }

  // Pacchetto "pronto domani": testi in formato parlamentare per misure a costo zero o quasi (cartella pacchetto/)
  function prontoDomani(params) {
    const P = D.pacchetto || [];
    if (!P.length) return `${schedeProgramma("pronto")}${vuoto("Il pacchetto non è ancora disponibile.")}`;
    const sel = P.find((x) => x.id === params.get("misura"));
    const breve = (t) => { const m = t.match(/##+\s*1\.?\s*Scheda in breve[^\n]*\n([\s\S]*?)(?=\n##+\s)/i); return m ? m[1].trim() : ""; };
    if (sel) {
      const pr = proposta(sel.id) || {};
      return `${schedeProgramma("pronto")}
        <p><a href="#/programma/pronto">${icona("arrow-left")}Tutto il pacchetto</a></p>
        <div class="avviso" style="margin:12px 0"><div class="avviso-titolo">${icona("triangle-alert")}Testo preparato da agenti AI</div><p>Va verificato da una persona esperta prima di essere presentato. Il testo sorgente è <code>${esc(sel.file)}</code>${D.repo ? `, ${ext(D.repo + "/blob/main/" + sel.file, "su GitHub")}` : ""}.</p></div>
        <div class="md documento">${md(sel.testo)}</div>
        <div class="azioni" style="margin-top:24px"><a class="btn" href="${linkP(sel.id)}">Scheda della misura ${esc(sel.id)}</a>${azioniCondividi()}</div>`;
    }
    return `${schedeProgramma("pronto")}
      <p class="risposta">Testi che una parlamentare, un parlamentare o un ufficio legislativo potrebbe presentare domani: misure a costo zero o quasi, già passate dal controllo giuridico preventivo. Per ognuna: scheda in breve, relazione illustrativa, articolato, relazione tecnica, analisi tecnico-normativa e d'impatto, note per chi presenta.</p>
      <div class="griglia g2-d">${P.map((x) => { const pr = proposta(x.id) || {}; const m = rif.misure[x.id]; return `<div class="card"><p class="etichetta"><a href="#/programma/pronto?misura=${encodeURIComponent(x.id)}">${icona("file-text")}${esc(((x.testo.match(/^#\s+(.+)$/m) || [])[1]) || (x.id + " · " + tit(pr.titolo || x.id)))}</a></p><div class="md">${md(breve(x.testo).split("\n").slice(0, 4).join("\n"))}</div><p><a class="btn s" href="#/programma/pronto?misura=${encodeURIComponent(x.id)}">Leggi il testo completo ${icona("arrow-right")}</a></p></div>`; }).join("")}</div>
      <p class="nota" style="margin-top:16px">Testi preparati da agenti AI il 13 novembre 2026 a partire dalle schede e dai controlli giuridici del programma; non sono stati rivisti da una persona esperta.</p>`;
  }

  // Osservatorio sul governo di oggi (cartella osservatorio/): commenti di GovernAI agli atti del Governo in carica
  const SEGNO = { "+": ["p", "a favore"], "-": ["n", "contro"], "=": ["z", "neutro"], "±": ["m", "in parte a favore, in parte contro"] };
  // un valore può avere più giudizi nello stesso atto: + e − insieme diventano "±"
  const segniAtto = (x) => { const g = {}; (x.valori || []).forEach((v) => { (g[v.valore] = g[v.valore] || new Set()).add(v.segno); }); return Object.fromEntries(Object.entries(g).map(([k, q]) => [k, q.has("+") && q.has("-") ? "±" : q.has("+") ? "+" : q.has("-") ? "-" : "="])); };
  const BREVE_V = { RIS: "Rispetto", FID: "Fiducia", INN: "Innovazione", BEN: "Benessere", APC: "Cultura", BPA: "Bellezza", FUT: "Futuro", EQU: "Equità", SIC: "Sicurezza", CIT: "Cittadinanza" };
  const TIPI_ATTO = [["tutti", "Tutti"], ["legge di bilancio", "Legge di bilancio 2027"], ["decreto-legge", "Decreti-legge"], ["legge", "Leggi"], ["decreto legislativo", "Decreti legislativi"]];
  const tessera = (segno, extra = "") => `<span class="sv ${SEGNO[segno] ? SEGNO[segno][0] : "nt"}" ${extra}><i aria-hidden="true"></i></span>`;
  // striscia dei 10 valori nell'ordine della Carta: triangolo su = a favore, giù = contro, punto = neutro, tratteggio = non toccato
  function strisciaValori(x, conNomi) {
    const m = segniAtto(x);
    const desc = D.valori.map((v) => `${v.nome}: ${SEGNO[m[v.id]] ? SEGNO[m[v.id]][1] : "non toccato"}`).join("; ");
    return `<div class="striscia-valori${conNomi ? " con-nomi" : ""}" role="img" aria-label="Giudizio sui valori della Carta. ${esc(desc)}">${D.valori.map((v) => `<span class="sv-col" title="${esc(v.nome)}: ${SEGNO[m[v.id]] ? SEGNO[m[v.id]][1] : "non toccato"}">${tessera(m[v.id])}${conNomi ? `<b>${esc(BREVE_V[v.id] || v.id)}</b>` : ""}</span>`).join("")}</div>`;
  }
  const legendaValori = () => `<p class="legenda-valori nota" aria-hidden="true">${tessera("+")} a favore ${tessera("-")} contro ${tessera("=")} neutro ${tessera("±")} in parte sì, in parte no ${tessera("")} non toccato <span>· caselle nell'ordine della Carta: ${D.valori.map((v) => esc(BREVE_V[v.id] || v.id)).join(", ")}</span></p>`;
  // divide "Soggetto: resto" per mettere in evidenza il gruppo
  const gruppo = (t) => { const k = String(t).indexOf(": "); return k > 0 && k < 90 ? `<strong>${esc(String(t).slice(0, k))}</strong>: ${esc(String(t).slice(k + 2))}` : esc(t); };
  const colonnaBilancia = (cls, ic, titolo, v) => { const a = v.slice(0, 3), b = v.slice(3); return `<div class="piatto ${cls}"><p class="etichetta">${icona(ic)}${esc(titolo)} <span class="conta">${v.length}</span></p><ul>${a.map((y) => `<li>${gruppo(y)}</li>`).join("")}</ul>${b.length ? `<details><summary>Altri ${b.length}</summary><ul>${b.map((y) => `<li>${gruppo(y)}</li>`).join("")}</ul></details>` : ""}</div>`; };
  function barreValori(A) {
    const n = A.length || 1;
    const righe = D.valori.map((v) => { const c = (g) => A.filter((x) => (x.valori || []).some((y) => y.valore === v.id && y.segno === g)).length; return { v, piu: c("+"), meno: c("-") }; });
    return `<div class="qv"><div class="qv-riga qv-testa" aria-hidden="true"><span></span><span>contro</span><span>a favore</span></div>${righe.map((r) => `<div class="qv-riga" role="img" aria-label="${esc(r.v.nome)}: ${r.meno} atti contro, ${r.piu} a favore"><span class="qv-nome" aria-hidden="true">${esc(BREVE_V[r.v.id] || r.v.nome)}</span><span class="qv-neg" aria-hidden="true"><span style="width:${r.meno / n * 100}%"></span><b>${r.meno || ""}</b></span><span class="qv-pos" aria-hidden="true"><span style="width:${r.piu / n * 100}%"></span><b>${r.piu || ""}</b></span></div>`).join("")}</div>`;
  }
  function osservatorioHome() {
    const A = (D.osservatorio || {}).atti || [];
    if (!A.length) return "";
    const recenti = [...A].sort((a, b) => String(b.data).localeCompare(String(a.data)) || (a.tipo === "legge di bilancio") - (b.tipo === "legge di bilancio")).slice(0, 3);
    return `<section class="sezione" aria-labelledby="t-osserv">
        <div class="sezione-testa"><h2 id="t-osserv">Il governo di oggi, con il nostro metro</h2><a href="#/osservatorio">Tutti i ${A.length} atti</a></div>
        <p class="nota" style="margin-top:-8px">Legge di bilancio 2027 e decreti di fine 2026, commentati su fatti e valori: chi ci guadagna, chi paga. Nessun partito.</p>
        <div class="griglia g2-d">
          <a class="card" href="#/osservatorio"><p class="etichetta">I ${A.length} atti sui 10 valori della Carta</p>${barreValori(A)}</a>
          <div class="osserv-recenti">${recenti.map((x) => `<a class="card atto-card" href="#/osservatorio/${encodeURIComponent(x.id)}"><p class="etichetta">${esc(x.tipo || "")}${x.legge_finale ? " · confrontata con la legge finale" : x.dopo_voto ? " · proposta di ottobre" : ""}</p><h3 class="titolo-card">${x.s ? due(x.s.titolo, x.titolo) : esc(x.titolo)}</h3>${strisciaValori(x, false)}</a>`).join("")}</div>
        </div>
      </section>`;
  }
  function quadroValori(A) {
    const n = A.length;
    const barre = barreValori(A);
    const matrice = `<div class="tabella-box"><table class="tabella matrice-valori"><caption class="vh">Giudizio di ogni atto su ogni valore</caption><thead><tr><th scope="col">Atto</th>${D.valori.map((v) => `<th scope="col" title="${esc(v.nome)}"><span>${esc(BREVE_V[v.id] || v.id)}</span></th>`).join("")}</tr></thead><tbody>${A.map((x) => { const m = segniAtto(x); return `<tr><th scope="row"><a href="#/osservatorio/${encodeURIComponent(x.id)}">${x.s ? due(x.s.titolo, x.titolo) : esc(x.titolo)}</a></th>${D.valori.map((v) => `<td>${tessera(m[v.id], `role="img" aria-label="${esc(v.nome)}: ${SEGNO[m[v.id]] ? SEGNO[m[v.id]][1] : "non toccato"}"`)}</td>`).join("")}</tr>`; }).join("")}</tbody></table></div>`;
    return `<section class="card quadro-valori" aria-labelledby="h-quadro"><h2 id="h-quadro">Il quadro: ${n} atti sui 10 valori</h2>
      <p class="nota">Per ogni valore della Carta, quanti atti lo peggiorano (a sinistra) e quanti lo migliorano (a destra), secondo i nostri commenti.</p>
      ${barre}
      <details class="sezione"><summary>Atto per atto</summary>${legendaValori()}${matrice}</details></section>`;
  }
  function osservatorio(id, params) {
    const O = D.osservatorio || {}, A = O.atti || [];
    const testa = `<h1>Osservatorio sul governo di oggi</h1>
      <p class="risposta testo-lettura">Che cosa stanno facendo il Governo e il Parlamento per la fine del 2026 e per il 2027, commentato con lo stesso metro che GovernAI usa per sé: prima i fatti, poi un giudizio sui valori della Carta, chiedendosi sempre chi ci guadagna e chi paga. Nessun partito, nessun favoritismo.</p>`;
    const avviso = `<div class="avviso" style="margin:16px 0"><div class="avviso-titolo">${icona("triangle-alert")}Commenti scritti e rivisti da agenti AI</div><p>Non sono ancora stati rivisti da una persona esperta. Il metodo è pubblico: <a href="#/osservatorio/metodo">come scriviamo i commenti</a>. Se trovi un errore, <a href="#/partecipa">segnalalo</a>.</p></div>`;
    if (id === "metodo") return `<p><a href="#/osservatorio">${icona("arrow-left")}Tutti gli atti</a></p><h1>Il metodo dell'Osservatorio</h1><div class="md documento testo-lettura">${md((O.metodo || "").replace(/^# .*\n/, ""))}</div>`;
    if (!A.length) return `${testa}${vuoto("I commenti non sono ancora disponibili.")}`;
    const sel = id && A.find((x) => x.id === id);
    if (sel) {
      const voce = (y) => md(String(y)).replace(/^\s*<p>/, "").replace(/<\/p>\s*$/, "");
      const lista = (v) => `<ul class="testo-lettura">${v.map((y) => `<li>${voce(y)}</li>`).join("")}</ul>`;
      const g = sel.governai || {}, val = sel.valori || [], cg = sel.chi_guadagna || [], cp = sel.chi_paga || [];
      const sa = segniAtto(sel), conta = (x) => Object.values(sa).filter((y) => y === x).length;
      const LF = sel.legge_finale, ESITO = { confermata: ["favorevole", "circle-check", "Confermata"], cambiata: ["attenzione", "refresh-cw", "Cambiata"], cancellata: ["alto", "x", "Cancellata"], nuova: ["info", "plus", "Nuova"] };
      const cifreK = (sel.cifre_chiave || []).length ? `<div class="cifre-chiave">${sel.cifre_chiave.map((c) => `<div class="cifra-k"><p class="numero">${esc(c.numero)}<small>${esc(c.unita || "")}</small></p><p class="cifra-etichetta">${esc(c.etichetta || "")}</p>${c.fonte ? `<p class="nota cifra-fonte">${esc(c.fonte)}</p>` : ""}</div>`).join("")}</div>` : "";
      const finale = LF ? `<section class="blocco" id="finale" aria-labelledby="h-finale"><h2 id="h-finale">Che cosa è rimasto nella legge</h2>
            <p class="nota">Confronto tra la proposta di ottobre e la legge approvata il 29 dicembre 2026.</p>
            <ul class="testo-lettura legge-finale">${LF.punti.map((y) => `<li>${chip(ESITO[y.esito])} ${esc(y.testo)} <span class="nota">(${/[-,]/.test(y.commi) ? "commi" : "comma"} ${esc(y.commi)})</span></li>`).join("")}</ul>
            ${LF.mancano ? `<p><strong>Che cosa manca:</strong> ${esc(LF.mancano)}</p>` : ""}
            <p class="nota">Fonte: sintesi ufficiale di Senato e Camera, 23 dicembre 2026, ${ext(LF.fonte, "documento")}. Il Senato non ha più cambiato il testo.</p></section>` : "";
      const voci = [["in-30", "In 30 secondi"], ...(LF ? [["finale", "Nella legge finale"]] : []), ["fatti", LF ? "La proposta di ottobre" : "I fatti"], ["chi", "Chi guadagna, chi paga"], ...(sel.rischi_giuridici ? [["rischi", "Rischi giuridici"]] : []), ["giudizio", "Il giudizio sui valori"], ["governai", "GovernAI sullo stesso tema"], ...((sel.cosa_cambieremmo || []).length ? [["cambieremmo", "Che cosa cambieremmo"]] : []), ...((sel.fonti || []).length ? [["fonti", "Fonti"]] : []), ["discussione", "Discussione"]];
      const ordine = ["+", "-", "="];
      const giudizio = [...val].sort((a, b) => ordine.indexOf(a.segno) - ordine.indexOf(b.segno));
      return `<nav class="briciole" aria-label="Briciole di pane"><a href="#/osservatorio">Governo di oggi</a><span aria-hidden="true">›</span><a href="#/osservatorio?tipo=${encodeURIComponent(sel.tipo || "")}">${esc(sel.tipo || "")}</a></nav>
      <div class="con-indice">
        <article>
          <header class="intestazione">
            <p class="etichetta">${esc(sel.tipo || "")}${sel.tema && D.aree[sel.tema] ? " · " + esc(D.aree[sel.tema]) : ""}</p>
            <h1>${due(sel.s.titolo, sel.titolo)}</h1>
            <p class="nota">${esc(sel.atto || "")}${sel.data ? " · " + esc(dataBreve(sel.data)) : ""}${sel.stato ? " · " + esc(sel.stato) : ""}${sel.fonte ? " · " + ext(sel.fonte, "testo ufficiale") : ""}</p>
            ${sel.dopo_voto ? `<div class="avviso attenzione" style="margin:14px 0"><div class="avviso-titolo">${icona("triangle-alert")}${sel.legge_finale ? "Confrontata con la legge finale" : "Scritta sulla proposta di ottobre"}</div><p>${esc(sel.dopo_voto)}</p></div>` : ""}
            ${indiceMobile(voci)}
          </header>
          <section class="card riassunto blocco" id="in-30" aria-labelledby="h-30" style="margin-top:0">
            <h2 id="h-30">In 30 secondi</h2>
            <p class="testo-lettura grande">${due(sel.s.in_breve, sel.in_breve || "")}</p>
            ${LF ? "" : cifreK}
            <p class="etichetta" style="margin-top:16px">Il giudizio sui 10 valori della Carta${LF ? " · proposta di ottobre" : ""}</p>
            ${strisciaValori(sel, true)}
            <p class="nota">${conta("+")} a favore · ${conta("-")} contro${conta("±") ? ` · ${conta("±")} in parte sì e in parte no` : ""}${conta("=") ? ` · ${conta("=")} ${conta("=") === 1 ? "neutro" : "neutri"}` : ""} · ${D.valori.length - Object.keys(sa).length} non toccati. <a href="#giudizio" data-ancora>Il perché di ogni giudizio</a></p>
            <div class="riassunto-cifre">
              <a href="#chi" data-ancora class="cifra"><span class="numero">${cg.length}</span><span>gruppi ci guadagnano</span></a>
              <a href="#chi" data-ancora class="cifra"><span class="numero">${cp.length}</span><span>gruppi pagano</span></a>
            </div>
            ${sel.bilancio ? `<div class="nel-complesso"><p class="etichetta">${icona("scale")}Nel complesso${LF ? " · proposta di ottobre" : ""}</p><p class="testo-lettura">${due(sel.s.bilancio, sel.bilancio)}</p></div>` : ""}
          </section>
          ${finale}
          ${avviso}
          <section class="blocco" id="fatti" aria-labelledby="h-fatti">
            <h2 id="h-fatti">${LF ? "La proposta di ottobre" : "I fatti"}</h2>${LF ? `<p class="nota">Da qui in poi leggi l'analisi fatta a ottobre, prima dei cambiamenti del Parlamento.</p>${sel.in_breve_ottobre ? `<p class="testo-lettura">${esc(sel.in_breve_ottobre)}</p>` : ""}${cifreK}` : ""}
            ${(sel.cosa_fa || []).length ? `<h3>Che cosa fa</h3>${lista(sel.cosa_fa)}` : ""}
            ${(sel.numeri || []).length ? `<h3>I numeri</h3><div class="tabella-box"><table class="tabella a-card numeri-atto"><thead><tr><th>Voce</th><th>Valore</th></tr></thead><tbody>${sel.numeri.map((n) => `<tr><td class="principale">${esc(n.voce)}${n.fonte ? `<span class="nota fonte-num">${esc(n.fonte)}</span>` : ""}</td><td data-etichetta="Valore" class="valore-num">${esc(n.valore)}</td></tr>`).join("")}</tbody></table></div>` : ""}
          </section>
          <section class="blocco" id="chi" aria-labelledby="h-chi">
            <h2 id="h-chi">Chi ci guadagna e chi paga</h2>
            <div class="bilancia">${colonnaBilancia("guadagna", "trending-up", "Ci guadagna", cg)}${colonnaBilancia("paga", "wallet", "Paga", cp)}</div>
          </section>
          ${sel.rischi_giuridici ? `<section class="blocco" id="rischi" aria-labelledby="h-rischi"><h2 id="h-rischi">Rischi giuridici</h2><div class="md testo-lettura">${md(String(sel.rischi_giuridici))}</div></section>` : ""}
          <section class="blocco" id="giudizio" aria-labelledby="h-giudizio">
            <h2 id="h-giudizio">Il giudizio sui valori</h2>
            <ul class="giudizi">${giudizio.map((v) => `<li class="${SEGNO[v.segno] ? SEGNO[v.segno][0] : ""}">${tessera(v.segno)}<div><p class="giudizio-nome"><strong>${esc(nomeValore(v.valore))}</strong> <span class="nota">${SEGNO[v.segno] ? SEGNO[v.segno][1] : ""}</span></p><p class="testo-lettura">${esc(v.perche || "")}</p></div></li>`).join("")}</ul>
          </section>
          <section class="blocco" id="governai" aria-labelledby="h-governai">
            <h2 id="h-governai">GovernAI sullo stesso tema</h2>
            ${(g.proposte || []).length ? `<div class="chips">${g.proposte.map((q) => proposta(q) ? `<a class="chip info" href="${linkP(q)}">${icona("list-checks")}${esc(q)} · ${nomeP(proposta(q))}</a>` : `<a class="chip info" href="#/programma/coperture">${icona("coins")}${esc(q)} · copertura</a>`).join("")}</div>` : ""}
            <p class="testo-lettura">${esc(g.confronto || "")}</p>
          </section>
          ${(sel.cosa_cambieremmo || []).length ? `<section class="blocco" id="cambieremmo" aria-labelledby="h-camb"><h2 id="h-camb">Che cosa cambieremmo</h2>${lista(sel.cosa_cambieremmo)}</section>` : ""}
          ${(sel.domande_aperte || []).length ? `<section class="blocco" aria-labelledby="h-dom"><h2 id="h-dom">Domande ancora aperte</h2>${lista(sel.domande_aperte)}</section>` : ""}
          ${(sel.fonti || []).length ? `<details class="blocco" id="fonti"><summary>Fonti (${sel.fonti.length})</summary><ul>${sel.fonti.map((f) => { const u = String(f).match(/https?:\/\/\S+/); return `<li class="nota">${u ? esc(String(f).replace(u[0], "").replace(/[,:;\s(]+$/, "")) + " " + ext(u[0].replace(/[).,;]+$/, ""), "link") : esc(f)}</li>`; }).join("")}</ul></details>` : ""}
          ${(sel.revisioni || []).length ? `<p class="nota">${sel.revisioni.map((r) => `${esc(dataBreve(r.data))}: ${esc(r.nota)}`).join(" · ")} Sorgente: <code>${esc(sel.file)}</code>${D.repo ? `, ${ext(D.repo + "/blob/main/" + sel.file, "su GitHub")}` : ""}.</p>` : ""}
          <div id="discussione">${C ? C.sezione("atto:" + sel.id, "Discussione della comunità su questo atto") : ""}</div>
        </article>
        ${indiceLaterale(voci, azioniCondividi())}
      </div>`;
    }
    const tipo = params.get("tipo") || "tutti";
    const vis = A.filter((x) => tipo === "tutti" || x.tipo === tipo);
    return `${testa}${avviso}
      ${quadroValori(vis)}
      <nav class="schede" aria-label="Tipo di atto">${TIPI_ATTO.filter(([k]) => k === "tutti" || A.some((x) => x.tipo === k)).map(([k, t]) => `<a href="#/osservatorio${k === "tutti" ? "" : "?tipo=" + encodeURIComponent(k)}" ${k === tipo ? 'aria-current="page"' : ""}>${esc(t)} <span class="conta">${k === "tutti" ? A.length : A.filter((x) => x.tipo === k).length}</span></a>`).join("")}</nav>
      ${legendaValori()}
      <div class="griglia g2-d">${vis.map((x) => `<a class="card atto-card" href="#/osservatorio/${encodeURIComponent(x.id)}"><p class="etichetta">${esc(x.tipo || "")}${x.legge_finale ? " · confrontata con la legge finale" : x.dopo_voto ? " · proposta di ottobre" : ""}${x.tema && D.aree[x.tema] ? " · " + esc(D.aree[x.tema]) : ""}</p><h3 class="titolo-card">${x.s ? due(x.s.titolo, x.titolo) : esc(x.titolo)}</h3>${strisciaValori(x, false)}<p class="nota riga2">${x.s ? due(x.s.in_breve, x.in_breve || "") : esc(x.in_breve || "")}</p></a>`).join("")}</div>
      <p class="nota" style="margin-top:16px"><a href="#/osservatorio/metodo">Il metodo</a> · ${A.length} atti commentati · ultimo aggiornamento ${esc(dataBreve(A.flatMap((x) => (x.revisioni || []).map((r) => r.data)).sort().pop() || ""))}</p>`;
  }

  // documenti lunghi: si legge subito il riassunto, i capitoli si aprono uno alla volta
  function documentoACapitoli(testo, aperto) {
    const parti = String(testo).replace(/^# .*\n/, "").split(/^(?=## )/m);
    const testa = parti[0].startsWith("## ") ? "" : parti.shift();
    const cap = parti.map((x) => { const t = x.match(/^## (.+)\n/)[1]; return [t, x.replace(/^## .+\n/, "")]; });
    const primo = cap.find((c) => c[0].trim() === aperto);
    return `<div class="md documento">${testa ? md(testa) : ""}${primo ? md("## " + primo[0] + "\n" + primo[1]) : ""}</div>
      <p class="nota">${cap.length - (primo ? 1 : 0)} capitoli: aprili uno alla volta.</p>
      ${cap.filter((c) => c !== primo).map((c) => `<details class="richiudibile capitolo"><summary>${esc(c[0])}<span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo md documento">${md(c[1])}</div></details>`).join("")}`;
  }
  // Inizio semplice delle pagine lunghe: poche frasi per chi legge per la prima volta, poi il testo completo
  const inParole = (punti, dopo = "") => `<section class="card parole-semplici" aria-labelledby="t-parole"><h2 id="t-parole">${icona("message-circle")}In parole semplici</h2><ul class="elenco-punti">${punti.filter(Boolean).map((x) => `<li>${x}</li>`).join("")}</ul>${dopo ? `<p class="nota">${dopo}</p>` : ""}</section>`;
  const testoCompleto = (corpo, titolo = "Il testo completo, con i dettagli tecnici") => `<details class="richiudibile sezione"><summary>${icona("scroll-text")}${titolo}<span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo">${corpo}</div></details>`;
  function equita() {
    return `${schedeProgramma("equita")}
      ${inParole([
        "<strong>Equità</strong> vuol dire che costi e vantaggi sono divisi in modo giusto. Per ogni proposta chiediamo: chi ci guadagna e chi ci perde?",
        "In Italia le differenze più grandi sono tra i territori, tra chi ha un lavoro stabile e chi no, tra famiglie italiane e straniere, tra persone con e senza disabilità.",
        "Il programma interviene su quasi tutte queste differenze, ma spesso con misure ridotte o di prova.",
        "Non tutto è giusto come vorremmo: una parte dei soldi viene da tasse che pesano di più su chi ha meno, come quelle su tabacco e bevande zuccherate. Lo diciamo apertamente.",
        "Manca ancora un calcolo per fasce di reddito: senza, nessun giudizio è definitivo.",
      ], `Vuoi sapere che cosa cambia per te? Guarda <a href="#/programma/per-me">Che cosa cambia per me</a>.`)}
      ${testoCompleto(documentoACapitoli(D.documenti.equita || "*Capitolo non ancora disponibile.*", "In breve"))}
      <div class="azioni" style="margin-top:24px"><a class="btn primario" href="#/programma/una-pagina">Il programma in una pagina ${icona("arrow-right")}</a>${azioniCondividi()}</div>`;
  }

  function sintesi() {
    return `${schedeProgramma("sintesi")}
      ${inParole([
        `<strong>Che cosa proponiamo:</strong> ${Object.keys(rif.misure).length} misure su ${D.proposte.length} proposte studiate, dalla scuola alla sanità, dalle tasse alla giustizia.`,
        `<strong>Quanto costa:</strong> circa ${nf(rif.spesa, 0)} miliardi di euro l'anno, ${rif.deficit > 0 ? "in parte a debito" : "senza fare nuovo debito"}. È una nostra stima.`,
        `<strong>Chi paga:</strong> in parte fondi europei già assegnati, in parte tagli di spesa e tasse o sconti fiscali che cambiano. <a href="#/programma/coperture">Come si paga</a>.`,
        `<strong>Chi decide:</strong> l'intelligenza artificiale propone e controlla. Le persone decidono.`,
      ])}
      <section class="sezione"><div class="sezione-testa"><h2>Un esempio per ogni tema</h2><a href="#/programma">Tutte le proposte</a></div>
        <ul class="elenco-punti">${[["01-P1", "Conti", "ogni legge importante deve dire chi paga e quando"], ["01-P7", "Tasse", "chi ha solo redditi già noti allo Stato riceve il conto fatto e lo controlla"], ["02-C2", "Famiglie", "più posti al nido e un congedo più lungo per i padri"],
          ["06-C3", "Salute", "più Case della Comunità, cioè ambulatori vicini a casa"], ["03-P4", "Territorio", "un fondo fisso per prevenire frane e alluvioni, prima dell'emergenza"], ["09-C2", "Uffici pubblici", "lo Stato non ti chiede due volte gli stessi documenti"],
          ["07-C4", "Legalità", "i beni tolti alla criminalità tornano alla comunità"], ["08-P1", "Istituzioni", "regole chiare su come lo Stato usa l'AI per decidere"]].filter(([id]) => rif.misure[id] && proposta(id)).map(([id, t, x]) => `<li><strong>${t}:</strong> <a href="${linkP(id)}">${x}</a> <span class="nota">(versione ${versione(rif.misure[id].variante)})</span></li>`).join("")}</ul></section>
      ${testoCompleto(documentoACapitoli(D.documenti.sintesi || "*Sintesi non ancora disponibile.*", "In una frase"))}
      <div class="azioni" style="margin-top:24px"><a class="btn primario" href="#/programma">Tutte le ${D.proposte.length} proposte ${icona("arrow-right")}</a>${azioniCondividi()}</div>`;
  }

  function confronti(params) {
    const doc = params.get("doc") === "partiti" ? "partiti" : "confronto";
    return `${schedeProgramma("confronti")}
      <div class="segmenti" role="group" aria-label="Confronto"><a class="btn s ${doc === "confronto" ? "primario" : ""}" href="#/programma/confronti">Altri Paesi</a><a class="btn s ${doc === "partiti" ? "primario" : ""}" href="#/programma/confronti?doc=partiti">Governo e partiti</a></div>
      <div style="margin-top:24px">${doc === "partiti" ? inParole([
        "Abbiamo messo accanto le nostre proposte, quello che ha fatto il governo e i programmi dei partiti, con lo stesso schema per tutti.",
        "Siamo d'accordo su alcuni punti e in disaccordo su altri con tutti, di ogni parte.",
        "Quasi sempre l'obiettivo è simile ma la strada è diversa.",
        "I numeri delle tabelle <strong>non</strong> dicono a quale partito siamo più vicini: dipendono da quante misure abbiamo trovato per ciascuno.",
      ]) : inParole([
        "Per ognuno dei nove temi abbiamo scelto un dato ufficiale e guardato quali Paesi europei hanno i risultati migliori.",
        "L'Italia è ultima o quasi per persone che lavorano, giovani con la laurea e servizi pubblici online.",
        "I Paesi migliori fanno poche cose, ma le tengono ferme per molti anni.",
        "Non tutto si può copiare: si possono cambiare le leggi, non la storia o la grandezza di un Paese.",
      ])}
      ${testoCompleto(documentoACapitoli(D.documenti[doc] || "*Documento non ancora disponibile.*", doc === "partiti" ? "" : "Quadro di sintesi"), "Il confronto completo, con dati e fonti")}</div>`;
  }

  // ---------- Governo ----------
  const nomeRuolo = (a) => { const e = (D.governo.esperti || {}); return a === "capo" ? "Capo di governo" : a === "opposizione" ? "Opposizione leale" : a.startsWith("esperto_") ? (e[a.slice(8)] || a.slice(8)) : a.startsWith("ministro_") ? "Ministro · " + (D.aree[a.slice(9)] || a.slice(9)) : a; };
  const linkConsiglio = () => `${repo}/issues/new?template=consiglio.yml`;
  const linkTavolo = () => `${repo}/issues/new?template=tavolo.yml`;
  const linkRiesame = (seduta, titolo) => `${repo}/new/main/governo/richieste?filename=${encodeURIComponent(OGGI + "-riesame-" + seduta + ".md")}&value=${encodeURIComponent(`# Riesame: ${senzaRiesame(String(titolo).replace(/^(\S+ esame|Esame numero \d+): /, ""))}\n\nRiesame della seduta: ${seduta}\n\nMotivi del riesame:\n- verifica dello stato dell'arte richiesta da un membro del progetto\n`)}`;
  const schedeGoverno = (k) => `${bannerSim("fisso")}${schede([["sedute", "Sedute", "#/governo", VERBALI.length], ["decisioni", "Esiti ancora validi", "#/governo/decisioni"], ["mandati", "Mandati", "#/governo/mandati", (D.governo.mandati || []).filter((m) => m.stato === "aperto").length], ["credibilita", "Credibilità", "#/governo/credibilita"], ["regolamento", "Chi siede e regole", "#/governo/regolamento"]], k, "Governo ombra")}`;

  function governo() {
    const decisioni = VERBALI.reduce((a, v) => a + v.dec.length, 0);
    return `${schedeGoverno("sedute")}
      <p class="risposta">Una simulazione di governo con agenti AI e regole verificabili: esperti di ogni materia, nove ministri, un'opposizione leale e un capo di governo, tutti agenti AI. Serve a mettere alla prova le proposte, non a decidere: in ${VERBALI.length} sedute ha esaminato ${decisioni} proposte.</p>
      <div class="azioni" style="margin-bottom:8px"><a class="btn primario" href="${esc(linkConsiglio())}" target="_blank" rel="noopener">${icona("message-circle-question")}Fai una domanda al Consiglio<span class="vh"> (si apre in una nuova scheda)</span></a><a class="btn" href="#/partecipa">Altri modi di partecipare</a></div>
      <p class="nota">Il Consiglio si riunisce ogni lunedì, quando scatta un'allerta nuova e su richiesta approvata da una persona del progetto.</p>
      <div class="griglia" style="margin-top:24px">${VERBALI.map((x) => `<a class="card" href="${linkSeduta(x.id)}"><p class="etichetta">${dataBreve(x.data)} · ${esc(x.tipo)}</p><h2 class="titolo-card" style="font-size:22px">${due(titoloSedutaS(x.id), x.titolo)}</h2>${x.domanda ? `<p class="nota">«${due(domandaSedutaS(x.id), x.domanda)}»</p>` : ""}${contatore(x.dec)}<p class="nota">${x.deroghe.length} deroghe · ${x.obiezioni.length} obiezioni · ${x.mandati.length} mandati</p></a>`).join("") || vuoto("Il Consiglio non si è ancora riunito.")}</div>`;
  }
  function decisioniInVigore() {
    const V = D.governo.verifiche || [];
    return `${schedeGoverno("decisioni")}
      <p class="risposta">Ogni giorno il sistema riverifica, con un controllo ripetibile, se gli esiti della simulazione ancora validi reggono sui dati di oggi. Se una non regge, il riesame si mette in coda da solo.</p>
      ${V.length ? `<div class="griglia">${V.map((v) => `<div class="card"><div class="chips">${v.esito === "confermata" ? chip(["favorevole", "circle-check", "Confermata"]) : chip(["attenzione", "refresh-ccw", "Da riesaminare"])}${v.riesame_accodato ? chip(["", "clock", "Riesame in coda"]) : ""}</div>
          <h2 style="font-size:20px;margin-top:8px"><a href="${linkSeduta(v.seduta)}">${due(titoloSedutaS(v.seduta), titoloSeduta(v.seduta, v.titolo))}</a></h2>
          <p class="nota">Seduta ${del_(v.seduta)} · verificata il ${dataBreve(v.verificata)} · ${v.eta_giorni} giorni</p>
          ${[...(v.motivi || []), ...(v.note || [])].map((x) => `<p>${esc(x)}</p>`).join("")}
          <a class="btn s" href="${esc(linkRiesame(v.seduta, v.titolo))}" target="_blank" rel="noopener">${icona("refresh-ccw")}Chiedi un riesame<span class="vh"> (membri del progetto, si apre in una nuova scheda)</span></a></div>`).join("")}</div>` : vuoto("Nessuna verifica ancora.")}`;
  }
  function mandatiVista() {
    const M = (D.governo.mandati || []).slice().sort((a, b) => a.scadenza.localeCompare(b.scadenza));
    const aperti = M.filter((m) => m.stato === "aperto"), chiusi = M.filter((m) => m.stato !== "aperto");
    const riga = (m) => { const t = traGiorni(m.scadenza); return `<li><div class="chips"><b>${esc(m.id)}</b>${m.stato === "aperto" ? (t < 0 ? chip(["alto", "triangle-alert", `Scaduto da ${-t} giorni`]) : chip(["", "calendar", `Entro il ${dataBreve(m.scadenza)}`])) : chip(["favorevole", "circle-check", `Chiuso ${m.chiuso_il ? "il " + dataBreve(m.chiuso_il) : ""}`])}<span class="nota">Ministro · ${esc(D.aree[m.area] || m.area)} · seduta ${del_(m.seduta)}</span></div><p style="margin:6px 0 0">${codici(breveEResto(m.compito, 170))}</p></li>`; };
    const vicini = aperti.filter((m) => traGiorni(m.scadenza) <= 30), perMin = Object.entries(D.aree).map(([k, n]) => [n, aperti.filter((m) => m.area === k)]).filter((x) => x[1].length);
    return `${schedeGoverno("mandati")}
      <p class="risposta">Un mandato è un compito da finire entro una data. Li riceve ogni ministro del governo ombra, che è una simulazione. ${aperti.length} sono ancora aperti, ${vicini.length} scadono entro 30 giorni o sono già scaduti.</p>
      <p class="nota">I testi sono scritti dagli agenti AI in linguaggio tecnico: servono a controllare che il lavoro sia fatto davvero. Scegli un ministero per leggerli.</p>
      ${perMin.map(([n, l]) => `<details class="richiudibile"><summary>${esc(n)} <span class="conta">${l.length}</span><span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo"><ul class="mandati">${l.map(riga).join("")}</ul></div></details>`).join("") || "<p>Nessun mandato aperto.</p>"}
      ${chiusi.length ? `<details class="richiudibile"><summary>Mandati chiusi <span class="conta">${chiusi.length}</span><span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo"><ul class="mandati">${chiusi.map(riga).join("")}</ul></div></details>` : ""}`;
  }
  function credibilita() {
    const C = D.governo.credibilita || [];
    return `${schedeGoverno("credibilita")}
      <p class="risposta">Ogni decisione porta con sé previsioni scritte, confrontate alla scadenza con i dati ufficiali. Così si misura chi legge meglio la realtà.</p>
      <p class="nota">Punteggio di Brier sulle previsioni scadute: 0 = perfetta, 0,25 = come tirare a caso, 1 = sempre sbagliata.</p>
      ${C.length ? `<div class="tabella-box"><table class="tabella a-card"><thead><tr><th>Ruolo</th><th class="num">Verificate</th><th class="num">In attesa</th><th class="num">Brier medio</th></tr></thead><tbody>${C.map((c) => `<tr><td class="principale">${esc(nomeRuolo(c.autore))}</td><td class="num" data-etichetta="Verificate">${esc(c.verificate)}</td><td class="num" data-etichetta="In attesa">${esc(c.in_attesa)}</td><td class="num" data-etichetta="Brier medio">${c.brier_medio === "" || c.brier_medio == null ? "non ancora" : nf(+c.brier_medio, 3)}</td></tr>`).join("")}</tbody></table></div>` : vuoto("Nessuna previsione ancora.")}`;
  }
  function regolamento() {
    const e = D.governo.esperti || {};
    return `${schedeGoverno("regolamento")}
      <section><h2>Il collegio degli esperti <small class="nota">${Object.keys(e).length}</small></h2><div class="chips">${Object.values(e).map((x) => chip(["", "graduation-cap", x])).join("")}</div></section>
      <div class="md documento sezione">${md(D.governo.regolamento || "")}</div>`;
  }

  function schedaSeduta(id) {
    const v = VERBALI.find((x) => x.id === id);
    if (!v) return nonTrovato(`Nessuna seduta «${id}».`);
    const ver = v.verifica;
    const risposta = v.S["Risposta del Consiglio"] || "";
    const indirizzo = v.S["Indirizzo del capo di governo"] || "";
    const breve = (indirizzo || risposta).split(/\n\n/)[0];
    const voci = [["domanda", v.domanda ? "La domanda" : "Il motivo"], ["risposta", "La risposta"], ["decisioni", `Decisioni (${v.dec.length})`], ["deroghe", `Deroghe (${v.deroghe.length})`], ["obiezioni", `Obiezioni (${v.obiezioni.length})`], ["pareri", `Pareri (${v.pareri.length})`], ["ministri", `Ministri (${v.ministri.length})`], ["mandati", `Mandati (${v.mandati.length})`]];
    const altri = VERBALI.filter((x) => x !== v);
    const filtri = [["tutte", `Tutte ${v.dec.length}`], ...["adottata", "respinta", "rinviata"].map((e) => [e, `${ESITO_DEC[e][2].replace(/a$/, "e")} ${v.dec.filter((d) => d.esito === e).length}`])];
    const riesame = `<a class="btn s" href="${esc(linkRiesame(v.id, v.titolo))}" target="_blank" rel="noopener">${icona("refresh-ccw")}Chiedi un riesame<span class="vh"> (si apre in una nuova scheda)</span></a><span class="nota">Riesame: membri del progetto</span>`;
    return `
      ${bannerSim("fisso")}
      <nav class="briciole" aria-label="Briciole di pane"><a href="#/governo">Governo</a><span aria-hidden="true">›</span><a href="#/governo">Sedute</a><span aria-hidden="true">›</span><span aria-current="page">${dataBreve(v.data)}</span></nav>
      <div class="con-indice">
        <article>
          <header class="intestazione">
            <p class="etichetta">${esc(v.tipo)} · ${dataLunga(v.data)}</p>
            <h1>${due(titoloSedutaS(v.id), v.titolo)}</h1>
            <div class="chips">${ver ? chip(ver.esito === "confermata" ? ["favorevole", "circle-check", `Confermata dalla verifica ${del_(ver.verificata)}`] : ["attenzione", "refresh-ccw", "Da riesaminare"]) : chip(["", "circle-dashed", "Superata dalla seduta successiva"])}</div>
            <ol class="percorso" aria-label="Come si è svolta la seduta">
              <li><a href="#pareri"><b>Esperti</b><span>${v.pareri.length} pareri, scritti da soli</span></a></li>
              <li><a href="#ministri"><b>Ministri</b><span>${v.ministri.length} posizioni</span></a></li>
              <li><a href="#obiezioni"><b>Opposizione leale</b><span>${v.obiezioni.length} obiezioni</span></a></li>
              <li><a href="#decisioni"><b>Capo di governo</b><span>${v.dec.length} esiti</span></a></li>
            </ol>
            ${indiceMobile(voci)}
          </header>

          <section class="blocco" id="domanda" aria-labelledby="h-domanda" style="margin-top:8px">
            <h2 id="h-domanda">${v.domanda ? "La domanda" : "Il motivo della convocazione"}</h2>
            ${v.domanda ? `<blockquote class="citazione">${due(domandaSedutaS(v.id), v.domanda)}</blockquote>
              <details class="richiudibile" data-md-testo="${esc(v.dom.replace(/^# .*\n/, ""))}"><summary>Perché ora e vincoli<span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo md"></div></details>`
              : `<blockquote class="citazione">${due(domandaSedutaS(v.id), piano(v.motivo))}</blockquote>`}
          </section>

          <section class="blocco" id="risposta" aria-labelledby="h-risposta">
            <h2 id="h-risposta">La risposta in breve</h2>
            <p class="testo-lettura">${breveEResto(breve, 760)}</p>
            ${risposta ? `<details class="richiudibile" data-md-testo="${esc(risposta)}"><summary>Risposta completa del Consiglio<span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo md"></div></details>` : ""}
          </section>

          <section class="blocco" id="decisioni" aria-labelledby="h-decisioni">
            <h2 id="h-decisioni">Decisioni <small>${v.dec.length} proposte esaminate</small></h2>
            ${contatore(v.dec)}
            <div class="filtri" role="group" aria-label="Filtra le decisioni">${filtri.map(([k, t], i) => `<button type="button" data-filtro="${k}" aria-pressed="${i === 0}">${esc(t)}</button>`).join("")}</div>
            <p class="vh" aria-live="polite" id="esito-filtro"></p>
            <ul class="decisioni">${v.dec.map((d, i) => { const p = proposta(d.id); return `<li class="card decisione" data-esito="${esc(d.esito)}" ${i >= 6 ? "data-oltre hidden" : ""}>
              <h3 class="titolo-card"><a href="${linkP(d.id)}">${p ? nomeP(p) : esc(tit(d.titolo))}</a> <span class="codice">${esc(d.id)}</span></h3>
              <div class="testa">${misuratore(DOSE[d.variante] != null ? d.variante : null)}${chip(ESITO_DEC[d.esito] || ["", "circle-dashed", d.esito])}${v.deroghe.some((x) => x.id === d.id) ? chip(["attenzione", "git-branch", "Con deroga"]) : ""}<span class="nota">Regola: ${esc(d.regola)}</span></div>
              <details><summary>Motivazione</summary><p class="motivo">${codici(esc(piano(d.motivo)))}</p></details></li>`; }).join("")}</ul>
            ${v.dec.length > 6 ? `<p class="altre"><button class="btn" type="button" data-azione="altre">Mostra tutte le ${v.dec.length} decisioni</button></p>` : ""}
          </section>

          <section class="blocco" id="deroghe" aria-labelledby="h-deroghe">
            <h2 id="h-deroghe">Deroghe dall'esito del motore <small>quando il capo di governo si discosta dal calcolo, lo dichiara</small></h2>
            ${v.deroghe.length ? v.deroghe.map((d) => `<div class="deroga"><b><a href="${linkP(d.id)}">${esc(d.id)}</a></b> · ${proposta(d.id) ? nomeP(proposta(d.id)) : ""}<p style="margin:4px 0 0">${codici(esc(piano(d.testo)))}</p></div>`).join("") : `<p class="nota">Nessuna deroga: le decisioni seguono l'esito del motore.</p>`}
          </section>

          <section class="blocco" id="obiezioni" aria-labelledby="h-obiezioni">
            <h2 id="h-obiezioni">Obiezioni dell'opposizione leale <small>cerca il punto debole, con prove</small></h2>
            ${v.obiezioni.length ? `<div class="griglia">${v.obiezioni.map((o) => `<div class="card obiezione">
                <h3>${codici(esc(o.titolo))}</h3>
                <dl><dt>Obiezione</dt><dd>${breveEResto(o.testo)}</dd>
                ${o.prova ? `<dt>Prova</dt><dd>${breveEResto(o.prova, 140)}</dd>` : ""}
                ${o.cambia ? `<dt>Cambierebbe idea se</dt><dd>${breveEResto(o.cambia)}</dd>` : ""}
                <dt>Risposta del capo</dt><dd>${o.risposta && o.risposta !== "—" && o.risposta !== "non registrata" ? codici(esc(piano(o.risposta))) : `${chip(["attenzione", "circle-alert", "Non registrata"])} <span class="nota">La regola 7 chiede una risposta scritta: nel verbale manca.</span>`}</dd></dl></div>`).join("")}</div>`
              : `<p class="nota">L'opposizione leale non ha sollevato obiezioni in questa seduta.</p>`}
          </section>

          <section class="blocco" id="pareri" aria-labelledby="h-pareri">
            <h2 id="h-pareri">Pareri degli esperti <small>${v.pareri.length}</small></h2>
            ${v.pareri.map((x, i) => `<details class="richiudibile" data-sez="pareri" data-i="${i}"><summary>${icona("graduation-cap")}${esc(x.titolo)}<span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo md"></div></details>`).join("") || `<p class="nota">Nessun parere registrato.</p>`}
          </section>
          <section class="blocco" id="ministri" aria-labelledby="h-ministri">
            <h2 id="h-ministri">Posizioni dei ministri <small>${v.ministri.length}</small></h2>
            ${v.ministri.map((x, i) => `<details class="richiudibile" data-sez="ministri" data-i="${i}"><summary>${icona("user-round")}${esc(x.titolo)}<span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo md"></div></details>`).join("")}
          </section>

          <section class="blocco" id="mandati" aria-labelledby="h-mandati">
            <h2 id="h-mandati">Mandati <small>compiti con scadenza affidati ai ministri</small></h2>
            ${v.mandati.length ? `<ul class="mandati">${v.mandati.map((x) => `<li><b>${x.id}</b> · ${esc(x.chi)} · entro il ${dataBreve(x.scadenza)}<br>${codici(esc(x.compito))}</li>`).join("")}</ul>` : `<p class="nota">Nessun mandato in questa seduta.</p>`}
            ${v.previsioni ? `<p class="nota" style="margin-top:12px">${icona("target")} ${v.previsioni} previsioni registrate, verificate alla scadenza con i dati ufficiali.</p>` : ""}
            ${v.rilievi ? `<p class="nota">${v.rilievi} ${v.rilievi === 1 ? "rilievo formale annotato" : "rilievi formali annotati"} dal sistema.</p>` : ""}
            <p class="nota">Registrata nella catena di integrità · <a href="#/controlli/integrita">vedi il registro</a></p>
          </section>
          ${altri.length ? `<section class="blocco"><h2>Altre sedute</h2>${altri.map((x) => `<a class="card" href="${linkSeduta(x.id)}" style="margin-top:12px"><p class="etichetta">${dataBreve(x.data)} · ${esc(x.tipo)}</p><h3 class="titolo-card">${esc(x.titolo)}</h3>${contatore(x.dec)}</a>`).join("")}</section>` : ""}
          <div class="azioni" style="margin-top:24px">${azioniCondividi()}${riesame}</div>
        </article>
        ${indiceLaterale(voci, azioniCondividi() + riesame)}
      </div>`;
  }

  // ---------- Dati ----------
  const GRUPPI = [["Prezzi e conti pubblici", ["inflazione", "debito_trimestrale", "debito_annuo", "deficit_annuo", "interessi", "spread", "rendimento_btp"]], ["Lavoro e giovani", ["disoccupazione", "disoccupazione_giovani", "neet"]], ["Crescita", ["pil_trimestrale", "produzione_industriale", "fiducia_consumatori"]], ["Società", ["fecondita"]]];
  // Dati: quattro gruppi al posto di 17 schede in fila; sotto, le pagine del gruppo aperto
  const GRUPPI_DATI = [
    ["Oggi", [["indicatori", "Indicatori", "#/dati", () => (D.indicatori || []).length], ["allerte", "Allerte", "#/dati/allerte", () => ALLERTE.length], ["obiettivi", "Obiettivi e risultati", "#/dati/obiettivi", () => (D.obiettivi || []).length], ["scenari", "Scenari 2027", "#/dati/scenari"], ["diario", "Diario quotidiano", "#/dati/diario"]]],
    ["Governi e promesse", [["mantenute", "Promesse mantenute?", "#/dati/mantenute"], ["promesse", "Promesse e voti", "#/dati/promesse"], ["governi", "Governi a confronto", "#/dati/governi"], ["verifica", "Verifica un confronto", "#/dati/verifica"], ["voti", "Voti alla Camera", "#/dati/voti"], ["storia", "50 anni di scelte", "#/dati/storia"]]],
    ["Temi e luoghi", [["comune", "Il tuo Comune", "#/dati/comune"], ["infrastrutture", "Infrastrutture", "#/dati/infrastrutture"], ["pnrr", "PNRR", "#/dati/pnrr"], ["ferrovie", "Ferrovie per le imprese", "#/dati/ferrovie"], ["sicurezza", "Reati e sicurezza", "#/dati/sicurezza"]]],
    ["Fonti", [["fonti", "Stato delle fonti", "#/dati/fonti", () => ((D.fonti || {}).serie || []).length], ["controllo", "Doppio controllo", "#/dati/controllo"]]],
  ];
  const schedeDati = (k) => {
    const g = GRUPPI_DATI.find((x) => x[1].some((v) => v[0] === k)) || GRUPPI_DATI[0], v = g[1].find((x) => x[0] === k) || g[1][0];
    return `<p class="etichetta sez-etichetta">Dati · ${esc(g[0])}</p><h1>${esc(v[1])}</h1>
      <nav class="schede a-capo" aria-label="Gruppi di dati">${GRUPPI_DATI.map((x) => `<a href="${x[1][0][2]}" ${x === g ? 'aria-current="page"' : ""}>${esc(x[0])}</a>`).join("")}</nav>
      <nav class="sottoschede" aria-label="${esc(g[0])}">${g[1].map((x) => `<a href="${x[2]}" ${x === v ? 'aria-current="page"' : ""}>${esc(x[1])}${x[3] ? ` <span class="conta">${x[3]()}</span>` : ""}</a>`).join("")}</nav>`;
  };
  function datiVista() {
    const ok = (D.indicatori || []).filter((i) => i.stato === "ok");
    const salgono = ALLERTE.map((r) => nomeInd(r.ind).split(" (")[0].toLowerCase()).filter((x, i, a) => x && a.indexOf(x) === i);
    return `${schedeDati("indicatori")}
      <p class="risposta">${ALLERTE.length ? `${ALLERTE.length} allerte attive su ${D.indicatori.length} indicatori: ${esc(salgono.join(", "))}.` : `Nessuna allerta: i ${D.indicatori.length} indicatori sono nelle soglie.`} Ultimo dato disponibile e variazione sul periodo precedente.</p>
      ${ALLERTE.length ? `<div class="griglia g2-d">${ALLERTE.slice(0, 2).map((r) => avvisoAllerta(r, true)).join("")}</div><p><a href="#/dati/allerte">Tutte le allerte ${icona("arrow-right")}</a></p>` : ""}
      ${GRUPPI.map(([nome, ids]) => { const l = ids.map((id) => ok.find((i) => i.id === id)).filter(Boolean); return l.length ? `<section class="sezione"><div class="sezione-testa"><h2>${esc(nome)}</h2></div><div class="indicatori">${l.map(cardIndicatore).join("")}</div></section>` : ""; }).join("")}
      <p class="nota sezione">HICP: indice armonizzato dei prezzi al consumo. PIL: prodotto interno lordo. NEET: giovani che non lavorano, non studiano e non seguono una formazione. Spread IT-DE: differenza di rendimento tra titoli decennali italiani e tedeschi.</p>`;
  }
  // ---------- Doppio controllo e registro delle revisioni (sistema/doppio_controllo.py) ----------
  const presso = (e) => ({ Istat: "all'Istat", "Banca centrale europea": "alla BCE" })[e] || `presso ${e}`;
  const cifreInd = (i) => (i.id === "fecondita" ? 2 : 1);
  const dataEd = (e) => (/^\d{4}-\d{2}$/.test(String(e)) ? periodoBreve(e) : dataBreve(e));
  // le prime stime dichiarate dalla fonte, confrontate con il valore di oggi
  function primeStime(c) {
    const ed = Object.entries(((c || {}).originale || {}).edizioni || {});
    const su = ed.filter(([, x]) => x.oggi - x.prima > 0.0005).length, giu = ed.filter(([, x]) => x.prima - x.oggi > 0.0005).length;
    const media = ed.length ? ed.reduce((t, [, x]) => t + (x.oggi - x.prima), 0) / ed.length : 0;
    return { ed, su, giu, media };
  }
  function esitoOriginale(o, i) {
    if (!o) return null;
    const v = (x) => nf(x, cifreInd(i));
    return {
      confermato: ["favorevole", "circle-check", `Stesso valore ${presso(o.ente)}`],
      diverso: ["critico", "circle-alert", `Valore diverso ${presso(o.ente)}: ${v(o.valore_fonte)} contro ${v(i.valore)}`],
      in_attesa: ["neutro", "clock", `${o.ente} non ha ancora pubblicato ${periodoBreve(i.periodo)}`],
      non_raggiungibile: ["attenzione", "wifi-off", `${o.ente} non raggiungibile all'ultimo controllo`],
    }[o.esito] || ["neutro", "circle-help", o.esito];
  }
  function rigaControllo(i) {
    const c = i.controllo; if (!c) return "";
    const e = esitoOriginale(c.originale, i), r = c.registro || {};
    const parti = [];
    if (e) parti.push(`<span class="cc-${e[0]}">${icona(e[1])}${esc(e[2])}</span>`);
    if (r.n) parti.push(`${icona("history")}Rivisto ${r.n} ${r.n === 1 ? "volta" : "volte"} dal ${esc(dataBreve(r.dal))}`);
    const nt = trappoleDi(i).length;
    if (nt) parti.push(`${icona("triangle-alert")}${nt} ${nt === 1 ? "avvertenza" : "avvertenze"} prima di trarre conclusioni`);
    if (!parti.length) return "";
    return `<p class="controllo-riga">${parti.join(" · ")} · <a href="#/dati/controllo#c-${esc(i.id)}" data-ancora>dettagli</a></p>`;
  }
  function controlloVista() {
    const L = (D.indicatori || []).filter((i) => i.stato === "ok" && i.controllo);
    const conOrig = L.filter((i) => i.controllo.originale), ok = conOrig.filter((i) => i.controllo.originale.esito === "confermato");
    const diversi = conOrig.filter((i) => i.controllo.originale.esito === "diverso");
    const tot = L.reduce((t, i) => t + ((i.controllo.registro || {}).n || 0), 0);
    const agg = (L[0] || {}).controllo ? L[0].controllo.aggiornato : null;
    const lezioni = L.map((i) => [i, primeStime(i.controllo)]).filter(([, p]) => p.ed.length >= 4 && (p.su >= p.ed.length * 0.75 || p.giu >= p.ed.length * 0.75));
    const indip = (x) => {
      if (!x) return `<p class="nota">Nessuna fonte indipendente dichiarata.</p>`;
      const u = x.ultimo_controllo;
      return `<p><strong>${esc(x.nome)}</strong>${x.ente ? ` · ${esc(x.ente)}` : ""}${x.link ? ` · ${ext(x.link, "apri la fonte")}` : ""}</p><p class="nota">${esc(x.cosa || "")}</p>
        ${x.link ? (u ? `<p>${chip(u.esito === "concorda" ? ["favorevole", "circle-check", "Concorda"] : u.esito === "diverge" ? ["attenzione", "triangle-alert", "Diverge"] : ["neutro", "circle-help", "Non disponibile"])} <span class="nota">controllato il ${esc(dataBreve(u.data))}${u.periodo ? `, periodo ${esc(periodoBreve(u.periodo))}` : ""}. ${esc(u.nota || "")}</span>${u.fonte ? ` ${ext(u.fonte, "documento")}` : ""}</p>` : `<p class="nota">${icona("calendar-clock")}Non ancora controllato: lo fa il livello AI nella revisione del lunedì, al massimo 4 indicatori per volta, e lo scrive qui.</p>`) : ""}`;
    };
    const scheda = (i) => {
      const c = i.controllo, o = c.originale, r = c.registro || {}, e = esitoOriginale(o, i), p = primeStime(c), v = (x) => nf(x, cifreInd(i));
      return `<section class="sezione card cc-scheda" id="c-${esc(i.id)}" aria-labelledby="ct-${esc(i.id)}">
        <h2 id="ct-${esc(i.id)}">${esc(nomeInd(i))} <small>${v(i.valore)} · ${esc(periodoBreve(i.periodo))}</small></h2>
        <h3>1. Lo stesso dato da chi lo produce</h3>
        ${o ? `<p>${chip(e)}</p><p class="nota">${esc(o.nome || "")}${o.pagina ? ` · ${ext(o.pagina, esc(o.ente))}` : ""}${o.data ? ` · controllato il ${esc(dataBreve(o.data))}` : ""}. Controlla che il numero sia arrivato giusto; non è un controllo indipendente, perché il metodo è lo stesso.</p>` : `<p class="nota">Non disponibile in automatico per questo indicatore: il dato arriva solo tramite Eurostat.</p>`}
        <h3>2. Una misura indipendente</h3>
        ${indip(c.indipendente)}
        <h3>3. Revisioni</h3>
        ${p.ed.length ? `<p class="nota">Prima stima pubblicata ${presso(o.ente)} e valore di oggi, per gli ultimi periodi.</p>
          <div class="tabella-box"><table class="tabella"><thead><tr><th scope="col">Periodo</th><th scope="col" class="num">Prima stima</th><th scope="col" class="num">Oggi</th><th scope="col" class="num">Differenza</th></tr></thead>
          <tbody>${p.ed.slice().reverse().map(([per, x]) => { const d = x.oggi - x.prima; return `<tr><td>${esc(periodoBreve(per))}</td><td class="num">${nf(x.prima, 2)}<span class="nota cc-quando">${esc(dataEd(x.prima_edizione))}</span></td><td class="num">${nf(x.oggi, 2)}<span class="nota cc-quando">${x.edizioni} versioni</span></td><td class="num">${d > 0 ? "+" : d < 0 ? "−" : ""}${nf(Math.abs(d), 2)}</td></tr>`; }).join("")}</tbody></table></div>` : ""}
        ${r.n ? `<p class="nota">Nel dato Eurostat usato dal sito, dal ${esc(dataBreve(r.dal))}: ${r.n} valori rivisti (${r.al_rialzo} al rialzo, ${r.al_ribasso} al ribasso). Gli ultimi:</p>
          <ul class="elenco">${r.revisioni.slice(0, 5).map((x) => `<li>${esc(periodoBreve(x.periodo))}: da ${v(x.da)} a ${v(x.a)} <span class="nota">(versione del ${esc(dataBreve(x.versione))})</span></li>`).join("")}</ul>` : `<p class="nota">Nessuna revisione nel dato Eurostat dal ${esc(dataBreve(r.dal || ""))}.</p>`}
        <h3>4. Prima di trarre conclusioni</h3>
        ${trappoleDi(i).length ? `<ul class="tp-elenco">${trappoleDi(i).map(([t, y]) => `<li><span class="tp-tag">${esc((TRAPPOLE.find((x) => x.id === t) || {}).titolo || t)}</span> ${esc(y)}</li>`).join("")}</ul>` : `<p class="nota">Nessuna avvertenza: la variazione è chiara, confrontabile e non dipende dal punto di partenza.</p>`}
        ${(i.trappole || {}).misure && i.trappole.misure.anno_prima ? `<p class="nota">Il confronto «su un anno» usa ${esc(periodoBreve(i.trappole.misure.anno_prima))} contro ${esc(periodoBreve(i.trappole.misure.periodo))}.</p>` : ""}
      </section>`;
    };
    return `${schedeDati("controllo")}
      <p class="risposta">Ogni indicatore viene da Eurostat. Lo controlliamo in tre modi: lo stesso numero da chi lo produce, una misura raccolta in modo diverso, e la storia delle sue revisioni.</p>
      <div class="griglia g2 g4-d sezione">
        <div class="card kpi"><p class="etichetta">Stesso valore alla fonte originale</p><p class="numero">${ok.length}<small>su ${conOrig.length}</small></p><p class="nota">${diversi.length ? `${diversi.length} da spiegare` : "nessuna differenza"}${agg ? ` · controllo del ${esc(dataBreve(agg))}` : ""}</p></div>
        <div class="card kpi"><p class="etichetta">Senza fonte originale automatica</p><p class="numero">${L.length - conOrig.length}<small>su ${L.length}</small></p><p class="nota">arrivano solo tramite Eurostat</p></div>
        <div class="card kpi"><p class="etichetta">Valori rivisti</p><p class="numero">${tot}</p><p class="nota">nel dato Eurostat, da quando li conserviamo</p></div>
        <div class="card kpi"><p class="etichetta">Misure indipendenti controllate</p><p class="numero">${L.filter((i) => ((i.controllo.indipendente || {}).ultimo_controllo)).length}<small>su ${L.filter((i) => (i.controllo.indipendente || {}).link).length}</small></p><p class="nota">aggiornate il lunedì</p></div>
      </div>
      <details class="card sezione tp-lista" id="trappole"><summary><strong>Le trappole dei numeri</strong> · ${TRAPPOLE.length} domande da farsi prima di dire «sale», «scende», «merito» o «colpa»</summary>
        <p class="nota">Ricavate da Darrell Huff, <em>Mentire con le statistiche</em>, per non cadere noi negli stessi errori. Quelle segnate «ogni giorno» le controlla il sistema su ogni indicatore (punto 4 di ogni scheda qui sotto); le altre sono regole per chi scrive i commenti e le verifiche. Elenco: ${ext(repo + "/blob/main/sistema/trappole.yaml", "sistema/trappole.yaml")}.</p>
        <ol class="tp-domande">${TRAPPOLE.map((t) => `<li><strong>${esc(t.titolo)}</strong> <span class="tp-tag">${t.controllo === "auto" ? "ogni giorno" : "regola"}</span><br>${esc(t.domanda)}<br><span class="nota">${esc(t.rischio)}${t.dove ? " " + esc(t.dove) : ""}</span></li>`).join("")}</ol>
      </details>
      <div class="avviso info"><div class="avviso-titolo">${icona("info")}Revisione non vuol dire errore</div><p>Le prime stime escono presto, con informazioni incomplete, e poi vengono corrette quando arrivano i dati pieni. È normale e previsto dalle regole europee. Conta sapere quanto e in che direzione cambiano: per questo le mostriamo. <a href="#/notizie">Verifica le notizie</a> · ${ext(repo + "/blob/main/benchmark/fonti_dati_autorevoli.md", "la nota sulle fonti")}</p></div>
      ${lezioni.length ? `<section class="sezione" aria-labelledby="cc-lezioni"><h2 id="cc-lezioni">Che cosa dicono le revisioni</h2><p class="nota" style="margin-top:-8px">Per questi dati la prima stima tende a cambiare sempre nella stessa direzione: chi la legge deve saperlo.</p><ul class="elenco-punti">${lezioni.map(([i, p]) => `<li><a href="#c-${esc(i.id)}" data-ancora>${esc(nomeInd(i))}</a>: negli ultimi ${p.ed.length} periodi la prima stima è stata rivista ${p.su >= p.giu ? `al rialzo ${p.su}` : `al ribasso ${p.giu}`} volte su ${p.ed.length}, in media di ${p.media > 0 ? "+" : "−"}${nf(Math.abs(p.media), 2)} ${i.unita === "pb" ? "punti base" : i.unita === "indice" ? "punti di indice" : "punti"}.</li>`).join("")}</ul></section>` : ""}
      ${L.map(scheda).join("")}
      <p class="nota sezione">Il controllo sulla fonte originale e il registro delle revisioni si aggiornano ogni giorno con i dati. Le misure indipendenti non hanno un servizio di download stabile: le controlla il livello AI ogni lunedì e una persona del progetto approva la pubblicazione. Configurazione: ${ext(repo + "/blob/main/sistema/doppio_controllo.yaml", "sistema/doppio_controllo.yaml")}.</p>`;
  }
  function fontiVista(params) {
    const F = D.fonti || { serie: [], controllo: {} }, K = F.controllo || {};
    const area = params.get("area") || "";
    const lista = F.serie.filter((x) => !area || x.area.startsWith(area)).sort((x, y) => (y.aggiornato || "").localeCompare(x.aggiornato || "") || x.nome.localeCompare(y.nome));
    const conData = F.serie.filter((x) => x.aggiornato).length;
    const aree = [...new Set(F.serie.map((x) => x.area.slice(0, 2)))].sort();
    const nomeArea = (a) => (D.aree || {})[a] || ({ "00": "Quadro generale", bm: "Confronti internazionali", ob: "Obiettivi" })[a] || a;
    const modo = { mirato: "Controllo mirato: rilanciati solo gli script delle fonti cambiate", completo: "Controllo completo: rilanciati tutti gli script" }[K.modalita] || "Nessuna fonte cambiata";
    return `${schedeDati("fonti")}
      <p class="risposta">${F.serie.length} serie ufficiali alla base del programma. Per ognuna: chi la pubblica, quando la fonte l'ha aggiornata e quando l'abbiamo scaricata. Ogni giorno una sentinella controlla se le fonti hanno pubblicato dati nuovi e rilancia gli script che li scaricano.</p>
      <div class="griglia g3">
        <div class="card"><p class="etichetta">Ultimo controllo</p><h3>${K.data ? dataBreve(K.data) : "—"}</h3><p>${esc(modo)}${K.ultimo_completo ? `; ultimo controllo completo il ${dataBreve(K.ultimo_completo)}` : ""}.</p></div>
        <div class="card"><p class="etichetta">Che cosa controlla</p><h3>${(K.eurostat || 0) + (K.file || 0) + (K.pagine || 0)} fonti</h3><p>${K.eurostat || 0} tabelle Eurostat, ${K.file || 0} file di ministeri ed enti, ${K.pagine || 0} pagine istituzionali dove escono documenti nuovi.</p></div>
        <div class="card"><p class="etichetta">Esito</p><h3>${(K.errori || []).length ? `${K.errori.length} problemi` : "Nessun errore"}</h3><p>Nell'ultimo controllo: ${K.aggiornati === 1 ? "1 fonte aggiornata" : `${K.aggiornati || 0} fonti aggiornate`}, ${K.documenti_nuovi === 1 ? "1 documento nuovo" : `${K.documenti_nuovi || 0} documenti nuovi`}.${(K.errori || []).length ? " " + esc(K.errori.join("; ")) : ""}</p></div>
      </div>
      <form class="filtri-barra" onsubmit="return false"><label class="campo">Tema<select id="fo-area"><option value="">Tutti i temi</option>${aree.map((a) => `<option value="${a}" ${a === area ? "selected" : ""}>${esc(nomeArea(a))}</option>`).join("")}</select></label></form>
      <div class="tabella-scorre"><table class="tabella a-card fo-tab"><thead><tr><th>Serie</th><th>Fonte</th><th>Aggiornata dalla fonte</th><th>Scaricata da noi</th><th>Dati</th></tr></thead>
      <tbody>${lista.map((x) => `<tr><td class="principale">${esc(String(x.nota || x.nome).replace(/^./, (c) => c.toUpperCase()))}<small class="mono">${esc(x.nome)}</small></td><td data-etichetta="Fonte">${x.url ? ext(x.url, esc(x.fonte)) : esc(x.fonte)}</td><td data-etichetta="Aggiornata dalla fonte">${x.aggiornato ? dataBreve(x.aggiornato) : "non indicato"}</td><td data-etichetta="Scaricata da noi">${x.scaricato ? dataBreve(x.scaricato) : "—"}</td><td data-etichetta="Dati">${x.file ? `<a href="${esc(RAW + x.file)}" download>CSV</a>` : "—"}</td></tr>`).join("")}</tbody></table></div>
      <p class="nota">${conData} serie su ${F.serie.length} hanno la data di aggiornamento della fonte; per le altre (documenti PDF, cifre trascritte da relazioni) conta la data del documento citato nella scheda. Un dato vecchio non è un errore: molte statistiche escono una volta l'anno. Registri: <code>dati/serie/_registro_*.csv</code>; sentinella: <code>sistema/sentinella.py</code>.</p>`;
  }
  function allerteVista() {
    return `${schedeDati("allerte")}
      <p class="risposta">Le allerte scattano da regole fisse e pubbliche (<code>sistema/config.yaml</code>). Quando una è attiva, la versione «Completo adattato ai dati di oggi» cambia priorità: mostra che cosa suggerirebbero i dati, senza cambiare il programma di riferimento.</p>
      ${ALLERTE.map((r) => avvisoAllerta(r, true)).join("") || `<div class="avviso favorevole"><div class="avviso-titolo">${icona("circle-check")}Nessuna allerta attiva.</div></div>`}
      <section class="sezione"><div class="sezione-testa"><h2>Tutte le regole</h2></div>
      <div class="tabella-box"><table class="tabella a-card"><thead><tr><th>Regola</th><th>Condizione</th><th>Stato</th></tr></thead><tbody>${(D.regole || []).map((r) => `<tr><td class="principale">${esc(String(r.messaggio).split(":")[0])}</td><td data-etichetta="Condizione"><span class="mono">${esc(nomeInd(IND[r.indicatore] || { nome: r.indicatore }))}: ${esc(r.condizione)}</span></td><td data-etichetta="Stato">${(D.allerte_attive || []).includes(r.id) ? chip(gravAllerta(r).slice(0, 2).concat("Attiva")) : chip(["favorevole", "circle-check", "Non attiva"])}</td></tr>`).join("")}</tbody></table></div></section>`;
  }
  function obiettiviVista(params) {
    const O = D.obiettivi || [];
    const tema = params.get("tema") || "";
    const conta = O.reduce((a, x) => (a[x.stato] = (a[x.stato] || 0) + 1, a), {});
    const lista = O.filter((o) => !tema || o.proposta.startsWith(tema));
    return `${schedeDati("obiettivi")}
      <p class="risposta">Ogni misura ha obiettivi misurabili, con un valore di partenza e un traguardo. Il programma non è in vigore: per ora seguiamo come va il Paese su questi numeri, così quando una misura partirà si vedrà subito se funziona.</p>
      <div class="chips">${Object.entries(conta).map(([k, v]) => chip([...(STATO[k] || ["", "circle-dot", k])].map((x, i) => i === 2 ? `${x}: ${v}` : x))).join("")}</div>
      <form class="filtri-barra" onsubmit="return false"><label class="campo">Tema<select id="o-tema"><option value="">Tutti i temi</option>${Object.entries(D.aree).map(([k, v]) => `<option value="${k}" ${k === tema ? "selected" : ""}>${esc(v)}</option>`).join("")}</select></label></form>
      ${tabellaObiettivi(lista, true)}
      ${D.lezioni ? `<details class="richiudibile sezione" data-md-testo="${esc(D.lezioni)}"><summary>${icona("lightbulb")}Lezioni apprese<span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo md"></div></details>` : ""}`;
  }
  function diario(data) {
    const B = D.bollettini || [];
    const sel = B.find((b) => b.data === data) || B[0];
    return `${schedeDati("diario")}
      <p class="risposta">Ogni giorno la sentinella scarica i dati ufficiali, ricalcola il programma e scrive un bollettino.</p>
      ${sel ? `<div class="diario"><nav aria-label="Bollettini"><ul class="elenco">${B.map((b) => `<li><a href="#/dati/diario/${b.data}" ${b === sel ? 'aria-current="page"' : ""}>${dataLunga(b.data)}</a></li>`).join("")}</ul></nav>
        <div class="card md documento">${md(sel.testo)}</div></div>` : vuoto("Nessun bollettino ancora.")}`;
  }

  // ---------- Controlli ----------
  const schedeControlli = (k) => `${schede([["costituzione", "Costituzione", "#/controlli/costituzione"], ["europa", "Europa", "#/controlli/europa"], ["integrita", "Integrità", "#/controlli/integrita"]], k, "Controlli", `<p class="nota" style="margin:0">Prima i vincoli, poi i valori: Costituzione, diritto europeo e integrità non si pesano, si rispettano.</p>`)}`;
  const AVVERTENZA_COST = `<div class="avviso info"><div class="avviso-titolo">${icona("info")}Controllo preventivo automatico con revisione umana.</div><p>Non è un giudizio: sulla legittimità delle leggi decide solo la Corte costituzionale.</p></div>`;
  function barraRischio(s) {
    const nessuno = s.articoli - s.alto - s.medio;
    return `<div class="barra-rischio" aria-hidden="true"><span style="flex:${nessuno};background:var(--c-favorevole)"></span><span style="flex:${s.medio};background:var(--c-attenzione)"></span><span style="flex:${s.alto};background:var(--c-alto)"></span></div>
      <div class="chips">${chip(["favorevole", "circle-check", `Nessun rilievo ${nessuno}`])}${chip(["attenzione", "circle-alert", `Attenzione ${s.medio}`])}${chip(["alto", "triangle-alert", `Rischio alto ${s.alto}`])}${chip(["critico", "octagon-x", "Critico 0"])}</div>`;
  }
  const NOMI_ESAMI = { AC3174_manovra_2027: "A.C. 3174 · Disegno di legge di bilancio 2027-2029", governai_conti_2027_2029: "Le decisioni di GovernAI sui conti 2027-2029" };
  function costituzioneVista(esame) {
    const C = D.costituzione || {};
    if (esame) {
      const e = (C.esami || []).find((x) => x.id === esame);
      if (!e) return nonTrovato(`Nessun esame «${esame}».`);
      return `<nav class="briciole" aria-label="Briciole di pane"><a href="#/controlli">Controlli</a><span aria-hidden="true">›</span><a href="#/controlli/costituzione">Costituzione</a><span aria-hidden="true">›</span><span aria-current="page">${esc(NOMI_ESAMI[e.id] || e.id)}</span></nav>
        ${AVVERTENZA_COST}<div class="md documento sezione" style="margin-top:24px">${md(e.testo)}</div><div class="azioni" style="margin-top:24px">${azioniCondividi()}</div>`;
    }
    const cos = D.proposte.flatMap((p) => (p.giuridico || []).filter((r) => r.ambito === "COS" && r.tipo === "proposta"));
    const conta = cos.reduce((a, r) => (a[r.esito] = (a[r.esito] || 0) + 1, a), {});
    return `${schedeControlli("costituzione")}
      ${AVVERTENZA_COST}
      ${(C.screening || []).map((s) => { const e = (C.esami || []).find((x) => x.id.startsWith(s.id + "_")); return `<section class="sezione card"><p class="etichetta">Leggi e manovre</p><h2>${esc(e ? NOMI_ESAMI[e.id] || e.id : s.id)}</h2>
        <p class="nota">Un primo controllo automatico ha letto ${s.articoli} articoli e segnalato quelli da guardare meglio. L'esame approfondito li confronta con le decisioni della Corte costituzionale.</p>${barraRischio(s)}
        ${e ? `<p style="margin-top:12px"><a class="btn" href="#/controlli/costituzione/${esc(e.id)}">Leggi l'esame approfondito ${icona("arrow-right")}</a></p>` : ""}</section>`; }).join("")}
      <section class="sezione"><div class="sezione-testa"><h2>Le proposte di GovernAI</h2></div>
        <p>Controllo costituzionale delle ${cos.length} proposte del programma:</p>
        <div class="chips">${Object.entries(conta).map(([k, v]) => chip((ESITO_GIUR[k] || ["", "circle-dashed", k]).slice(0, 2).concat(`${(ESITO_GIUR[k] || [0, 0, k])[2]} ${v}`))).join("")}</div>
        <div class="griglia g2-d" style="margin-top:16px">${(C.esami || []).map((e) => `<a class="card" href="#/controlli/costituzione/${esc(e.id)}"><p class="etichetta">Esame approfondito</p><h3 class="titolo-card">${esc(NOMI_ESAMI[e.id] || e.id)}</h3><p class="nota">${esc(corto(piano((e.testo.match(/^\*([^*]+)\*/m) || [])[1] || "").replace(/\s*\([^()]*\/[^()]*\)/g, ""), 180))}</p></a>`).join("")}</div></section>
      ${(C.gu_alti || []).length ? `<section class="sezione" id="gu-alti"><div class="sezione-testa"><h2>Gazzetta Ufficiale: atti con segnali alti</h2></div><ul class="mandati">${C.gu_alti.map((g) => `<li><span class="mono nota">${esc(g.codice)} · GU ${dataBreve(g.data_gu)}</span><br>${esc(g.titolo)}<div class="chips" style="margin-top:4px">${chip(["alto", "triangle-alert", `Segnali alti: art. ${(g.alto || []).join(", ")}`])}${(g.medio || []).length ? chip(["attenzione", "circle-alert", `Attenzione: art. ${g.medio.join(", ")}`]) : ""}</div></li>`).join("")}</ul></section>` : ""}
      <p class="nota sezione">${C.pronunce_verificate || 0} pronunce della Corte costituzionale verificate sui dati aperti ufficiali e usate negli esami.</p>`;
  }
  function europaVista(sotto, params) {
    const E = D.europa || {}, st = E.stato || {}, tot = st.totali || {};
    const entro60 = FUTURE.filter((s) => traGiorni(s.data) <= 60);
    const scadute = SCADENZE.filter((s) => s.data < OGGI);
    const problemi = scadute.filter((s) => !/completezza/.test(s.stato));
    const inf = E.infrazioni || [];
    const sentenza = inf.filter((x) => /Sentenza/.test(x.fase)).length;
    const pde = (st.semestre || {}).procedura_disavanzo || "";
    const pdeChip = /sospes/i.test(pde) ? chip(["attenzione", "circle-pause", "Sospesa"]) : /chius|abrogat/i.test(pde) ? chip(["favorevole", "circle-check", "Chiusa"]) : chip(["alto", "triangle-alert", "In corso"]);
    const tab = sotto || "scadenze";
    const testa = `${schedeControlli("europa")}
      ${inParole([
        `<strong>Le leggi europee da applicare.</strong> L'Unione europea approva le direttive e ogni Paese ha una data entro cui trasformarle in leggi proprie. Per l'Italia ${entro60.length === 1 ? "ne scade una" : `ne scadono ${entro60.length}`} nei prossimi 60 giorni.`,
        `<strong>Quando un Paese non rispetta le regole.</strong> La Commissione europea apre una «procedura di infrazione», che può finire con una multa. L'Italia ne ha ${tot.infrazioni_aperte ?? inf.length} aperte.`,
        `<strong>Quando un Paese spende troppo in deficit.</strong> Si apre una procedura per disavanzo eccessivo. Quella dell'Italia oggi è ${/sospes/i.test(pde) ? "sospesa" : /chius|abrogat/i.test(pde) ? "chiusa" : "in corso"}.`,
      ])}
      <div class="griglia g2 g4-d">
        <div class="card kpi"><p class="etichetta">In scadenza entro 60 giorni</p><p class="numero">${entro60.length}</p><p class="nota">${entro60.filter((s) => /nessuna misura/.test(s.stato)).length} per cui l'Italia non ha ancora comunicato una legge</p></div>
        <div class="card kpi"><p class="etichetta">Scadute, con un problema</p><p class="numero">${problemi.length}</p><p class="nota">su ${scadute.length} già scadute</p></div>
        <div class="card kpi"><p class="etichetta">Infrazioni aperte</p><p class="numero">${tot.infrazioni_aperte ?? inf.length}</p><p class="nota">${sentenza} già arrivate a una sentenza</p></div>
        <div class="card kpi"><p class="etichetta">Troppo deficit</p><p style="margin:8px 0">${pdeChip}</p><p class="nota">La procedura contro l'Italia per i conti pubblici</p></div>
      </div>
      <nav class="schede" aria-label="Sezioni Europa" style="margin-top:24px">${[["scadenze", "Leggi da applicare", SCADENZE.length], ["infrazioni", "Regole non rispettate", inf.length], ["semestre", "Conti pubblici"]].map(([k, t, c]) => `<a href="#/controlli/europa${k === "scadenze" ? "" : "/" + k}" ${k === tab ? 'aria-current="page"' : ""}>${t}${c != null ? ` <span class="conta">${c}</span>` : ""}</a>`).join("")}</nav>`;
    const fonti = `<p class="nota sezione">Fonti: EUR-Lex e CELLAR (Ufficio delle pubblicazioni dell'UE), EUR-Infra (Dipartimento per le politiche europee), Commissione europea. Aggiornato ${del_(st.aggiornato || OGGI)}. I nomi semplici li abbiamo scritti noi: il nome ufficiale è sotto ogni voce.</p>`;
    if (tab === "infrazioni") {
      // le fasi ufficiali, in ordine, dette in parole semplici
      const FASI = [
        ["Primo avviso", "La Commissione europea chiede spiegazioni.", (f) => /^Messa in mora/.test(f) && !/260/.test(f), ["attenzione", "mail"]],
        ["Secondo avviso", "Chiede di rimediare, di solito entro due mesi.", (f) => /^Parere/.test(f), ["attenzione", "circle-alert"]],
        ["Causa", "Porta l'Italia davanti alla Corte di giustizia.", (f) => /^Ricorso/.test(f), ["alto", "landmark"]],
        ["Sentenza", "La Corte ha deciso e l'Italia deve adeguarsi.", (f) => /^Sentenza/.test(f) && !/260/.test(f), ["alto", "scale"]],
        ["Avviso dopo la sentenza", "Per la Commissione l'Italia non si è ancora adeguata.", (f) => /^Messa in mora/.test(f) && /260/.test(f), ["alto", "triangle-alert"]],
        ["Seconda sentenza", "Può esserci una multa da pagare.", (f) => /^Sentenza/.test(f) && /260/.test(f), ["critico", "octagon-x"]]];
      const area = params.get("tema") || "";
      const lista = inf.filter((x) => !area || String(x.aree).split(",").includes(area));
      const voce = (x, f) => `<li><span class="testo"><strong>${esc(x.nome || x.oggetto)}</strong>
          <span class="nota">Aperta nel ${esc(x.numero.slice(0, 4))}</span>
          <details class="nome-ufficiale"><summary>Nome ufficiale</summary><p>${esc(x.oggetto)}</p><p>Procedura ${esc(x.numero.replace("_", "/"))}. Materia: ${esc(x.materia)}. Fase: ${esc(x.fase)}.</p></details></span></li>`;
      const gruppi = FASI.map((f) => [f, lista.filter((x) => f[2](x.fase))]).concat([[["Altre fasi", "", null, ["", "circle-dashed"]], lista.filter((x) => !FASI.some((f) => f[2](x.fase)))]]).filter(([, l]) => l.length).reverse();
      return `${testa}
        <section class="sezione"><h2>A che punto sono</h2>
          <p>Una procedura va avanti per passi. Se l'Italia rimedia, la procedura si chiude prima. Un avviso non è una condanna: decide la Corte di giustizia. I nomi qui sotto dicono che cosa contesta la Commissione europea.</p>
          <div class="fasi">${FASI.map(([n, d, re], i) => `<div class="fase"><b>${inf.filter((x) => re(x.fase)).length}</b><p style="margin:4px 0"><strong>${i + 1}. ${esc(n)}</strong></p><p class="nota">${esc(d)}</p></div>`).join("")}</div></section>
        <section class="sezione"><h2>Tutte le procedure</h2><p class="nota">Dalla fase più avanzata alla meno avanzata. Tocca una fase per aprire l'elenco.</p>
        <form class="filtri-barra" onsubmit="return false"><label class="campo">Tema<select id="i-tema"><option value="">Tutti i temi</option>${Object.entries(D.aree).map(([k, v]) => `<option value="${k}" ${k === area ? "selected" : ""}>${esc(v)}</option>`).join("")}</select></label></form>
        ${gruppi.map(([f, l], i) => `<details class="richiudibile" style="margin-top:12px" ${i === 0 || area ? "open" : ""}><summary>${icona(f[3][1])}${esc(f[0])} <span class="conta">${l.length}</span><span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo"><ul class="scadenze senza-data">${l.map(voce).join("")}</ul></div></details>`).join("") || vuoto("Nessuna procedura per questo tema.")}</section>${fonti}`;
    }
    if (tab === "semestre") {
      const r = E.raccomandazioni || {};
      return `${testa}
        ${r.punti ? `<section class="sezione card if-testo"><h2>I conti dell'Italia visti dall'Europa</h2><ul class="elenco-punti">${r.conti.map((x) => `<li>${x}</li>`).join("")}</ul></section>
        <section class="sezione card if-testo"><h2>Che cosa chiede l'Europa all'Italia</h2><p>Ogni anno i governi dell'Unione europea danno consigli a ogni Paese. Questi sono del ${esc(r.data)}, riassunti da noi.</p><ul class="elenco-punti">${r.punti.map((x) => `<li>${x}</li>`).join("")}</ul>
          <p>${ext(`https://eur-lex.europa.eu/legal-content/IT/TXT/?uri=CELEX:${r.atto}`, "Leggi l'atto ufficiale")}</p></section>` : ""}
        ${testoCompleto(`<div class="md documento">${md(E.semestre_md || "*Non disponibile.*")}</div>`, "Il testo completo, con le citazioni e tutti i documenti")}${fonti}`;
    }
    const presto = FUTURE.filter((s) => traGiorni(s.data) <= 90), dopo = FUTURE.filter((s) => traGiorni(s.data) > 90);
    const elenco = (l) => `<ul class="scadenze">${l.map(rigaScadenza).join("")}</ul>`;
    const chiuso = (ic, t, l, nota = "") => l.length ? `<details class="richiudibile" style="margin-top:12px"><summary>${icona(ic)}${t} <span class="conta">${l.length}</span><span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo">${nota ? `<p>${nota}</p>` : ""}${elenco(l)}</div></details>` : "";
    return `${testa}
      <section class="sezione"><h2>Nei prossimi 90 giorni</h2>
        ${presto.length ? `<div class="card" style="padding-top:4px;padding-bottom:4px">${elenco(presto)}</div>` : vuoto("Nessuna scadenza.")}</section>
      <section class="sezione"><h2>Tutte le altre</h2>
        ${chiuso("calendar", "Scadono più avanti", dopo)}
        ${chiuso("triangle-alert", "Già scadute, con un problema", problemi.slice().reverse(), "L'Italia non ha comunicato nessuna legge, oppure l'Unione europea ha aperto una procedura.")}
        ${chiuso("history", "Già scadute, con leggi italiane comunicate", scadute.filter((s) => !problemi.includes(s)).reverse(), "L'Italia ha comunicato le sue leggi. Non sappiamo se applicano tutta la direttiva.")}
      </section>${fonti}`;
  }
  function integritaVista() {
    const g = D.integrita || { anelli: 0, errori: [], ultimi: [] };
    const ok = !g.errori.length;
    return `${schedeControlli("integrita")}
      <p class="risposta">Questa pagina serve a dimostrare che nessuno cambia di nascosto dati, regole o decisioni già pubblicati. Se qualcuno lo facesse, qui comparirebbe un problema.</p>
      <p class="nota">Come funziona: ogni esecuzione aggiunge un anello a una catena di impronte crittografiche (SHA-256). Le impronte coprono regole, dati in ingresso e risultati, e ogni anello contiene l'impronta del precedente: cambiare di nascosto qualcosa nel passato spezza la catena.</p>
      <div class="griglia g2 g4-d">
        <div class="card kpi"><p class="etichetta">Stato della catena</p><p style="margin:8px 0">${ok ? chip(["favorevole", "circle-check", "Integra"]) : chip(["critico", "octagon-x", "Problemi"])}</p><p class="nota">${ok ? "nessuna manomissione rilevata" : esc(g.errori.join("; "))}</p></div>
        <div class="card kpi"><p class="etichetta">Anelli registrati</p><p class="numero">${g.anelli}</p></div>
        <div class="card kpi" style="grid-column:span 2"><p class="etichetta">Verifica indipendente</p><p class="nota">Chiunque può ricontrollare la catena con <code>python integrita/catena.py --verifica</code>. Git aggiunge una seconda catena, con autore e data di ogni modifica.</p></div>
      </div>
      <section class="sezione" id="anelli"><div class="sezione-testa"><h2>Ultimi anelli</h2></div>
      <div class="tabella-box"><table class="tabella a-card"><thead><tr><th>#</th><th>Data (UTC)</th><th>Evento</th><th>Impronta</th><th>Regole cambiate</th></tr></thead><tbody>
        ${g.ultimi.map((x) => `<tr><td class="principale">Anello ${x.n}</td><td data-etichetta="Data">${esc((x.data || "").replace("T", " ").slice(0, 16))}</td><td data-etichetta="Evento">${esc(x.evento)} <span class="nota">${esc(x.nota || "")}</span></td>
          <td data-etichetta="Impronta"><span class="impronta" title="${esc(x.hash)}">${esc((x.hash || "").slice(0, 16))}…</span></td><td data-etichetta="Regole cambiate">${x.n === 0 ? "genesi" : (x.regole_cambiate || []).map((r) => `<span class="mono nota">${esc(r)}</span>`).join("<br>") || "—"}</td></tr>`).join("")}
      </tbody></table></div></section>`;
  }

  // ---------- Metodo ----------
  const DOCUMENTI = { programma: "Programma", garanzie: "Garanzie e responsabilità", metodo: "Metodo degli agenti", sistema: "Sistema dinamico", giuridico: "Quadro giuridico e UE", trasparenza: "Rischio negli appalti", legislazione: "Legislazione e redazione" };
  const schedeMetodo = (k) => `${schede([["come", "Come funziona", "#/metodo"], ["carta", "Carta dei valori", "#/metodo/carta"], ["documenti", "Documenti", "#/metodo/documenti"], ["glossario", "Glossario", "#/metodo/glossario"]], k, "Metodo")}`;
  function metodo() {
    const n = D.numeri || {};
    const passi = [
      ["Dati ufficiali, ogni giorno", "Una sentinella controlla Eurostat, ISTAT, MEF, Banca d'Italia, UPB e altre fonti, scarica solo ciò che è cambiato e ne conserva la storia."],
      ["Valori dichiarati", `Una Carta di ${n.valori || 10} valori, dal rispetto delle diversità alla responsabilità verso il futuro. Nessuna etichetta di destra, di sinistra o di centro.`],
      ["Tre valutatori AI", "Tre agenti AI, distinti da quelli che hanno scritto le proposte, danno un punteggio a ogni misura su ogni valore. Il loro disaccordo diventa incertezza dichiarata. Non sono persone: la revisione di persone con orientamenti diversi è il passo successivo."],
      ["Robustezza, non un peso unico", "Il motore prova migliaia di combinazioni di pesi e separa ciò che conviene con quasi tutti i pesi da ciò che è una scelta politica."],
      ["Senza deficit", "Ogni misura preleva da coperture concrete, contate al gettito minimo, o da fondi europei già stanziati: un registro unico impedisce di contare due volte gli stessi soldi."],
      ["Controlli che non si pesano", "Costituzione, diritto europeo e linee rosse sono verificati prima di ogni decisione. Il governo ombra simulato lavora solo dentro questi limiti."],
      ["Verificabile e capace di imparare", "Ogni esecuzione lascia un'impronta nel registro di integrità. Ogni misura ha obiettivi misurabili: quando i risultati si discostano, il sistema ricalibra."],
    ];
    return `${schedeMetodo("come")}
      <p class="risposta">GovernAI è un prototipo: agenti di intelligenza artificiale analizzano i problemi del Paese, propongono opzioni con costi e coperture e rendono espliciti i compromessi. <strong>Le decisioni restano alle persone.</strong></p>
      <ol class="passi sezione">${passi.map(([t, d]) => `<li><strong>${esc(t)}</strong><span>${esc(d)}</span></li>`).join("")}</ol>
      <section class="sezione"><div class="sezione-testa"><h2>Limiti dichiarati</h2></div>
        <ul class="mandati"><li>Le stime di costo sono stime GovernAI: nessuna è certificata dalla Ragioneria generale dello Stato.</li><li>Il governo ombra è una simulazione con agenti AI: le sue decisioni non sono in vigore e non rappresentano persone reali.</li><li>I tre valutatori che danno i punteggi sono agenti AI, non persone: sono distinti da chi ha scritto le proposte, ma non da chi ha progettato il sistema. Il loro accordo misura la coerenza, non la correttezza.</li><li>Il controllo costituzionale è preventivo e automatico, con revisione umana: non sostituisce la Corte costituzionale.</li><li>Alcuni dati sono provvisori e possono essere rivisti dalla fonte.</li></ul></section>`;
  }
  function carta() {
    return `${schedeMetodo("carta")}
      <p class="risposta">I ${D.valori.length} valori della Carta sono il metro con cui si valutano tutte le proposte. Non hanno un peso fisso: il motore prova migliaia di combinazioni.</p>
      <div class="carta">${D.valori.map((v) => `<article class="card" id="${esc(v.id)}"><h3><code>${esc(v.id)}</code> ${esc(v.nome)}</h3><div class="md nota">${md(String(v.definizione || "").split("\n\n")[0])}</div></article>`).join("")}</div>
      <details class="richiudibile sezione" data-md-testo="${esc(D.documenti.carta || "")}"><summary>${icona("scroll-text")}Testo completo della Carta<span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo md"></div></details>`;
  }
  function documenti(doc) {
    const k = DOCUMENTI[doc] ? doc : "programma";
    return `${schedeMetodo("documenti")}
      <div class="segmenti" role="group" aria-label="Documento">${Object.entries(DOCUMENTI).map(([id, t]) => `<a class="btn s ${id === k ? "primario" : ""}" href="#/metodo/documenti/${id}" ${id === k ? 'aria-current="page"' : ""}>${esc(t)}</a>`).join("")}</div>
      <p class="nota t-semplice">Questi sono i documenti completi del progetto, scritti per esperti. Per leggere le stesse cose in parole semplici apri <a href="#/programma">il programma</a> o <a href="#/metodo">come funziona</a>.</p>
      <div class="md documento sezione">${md(D.documenti[k] || "*Documento non ancora disponibile.*")}</div>`;
  }
  const GLOSSARIO = [["A.C.", "Atto della Camera: numero con cui la Camera dei deputati identifica un progetto di legge."], ["Accisa", "Imposta su alcuni prodotti, come carburanti, energia, alcolici e tabacchi, calcolata sulla quantità venduta."], ["AI", "Intelligenza artificiale."], ["APE sociale", "Anticipo pensionistico: un assegno pagato dallo Stato a chi, in alcune condizioni difficili, lascia il lavoro prima dell'età della pensione."], ["ARERA", "Autorità di regolazione per energia reti e ambiente: fissa regole e tariffe per luce, gas, acqua e rifiuti."], ["Brier (punteggio di)", "Misura la qualità delle previsioni: 0 è perfetta, 0,25 come tirare a caso, 1 sempre sbagliata."], ["Catena di integrità", "Registro di impronte crittografiche: ogni anello contiene l'impronta del precedente, così una modifica nascosta si vede."], ["CELEX", "Codice che identifica un atto nella banca dati del diritto europeo EUR-Lex."], ["Clausola nazionale", "Regola europea che permette a uno Stato di spendere di più per la difesa senza violare il percorso di spesa concordato con l'UE."], ["Copertura", "Il modo in cui si paga una misura: un'entrata nuova o un taglio di spesa, indicato prima di spendere."], ["Decreto-legge (DL)", "Atto con forza di legge che il Governo adotta in casi di urgenza. Vale subito, ma perde effetto se il Parlamento non lo converte in legge entro 60 giorni."], ["Decreto legislativo (d.lgs.)", "Atto del Governo con forza di legge, adottato su delega del Parlamento ed entro i limiti fissati dalla legge di delega."], ["Deroga", "Decisione del capo di governo che si discosta dall'esito del motore, sempre dichiarata e motivata."], ["Detrazione", "Somma che si toglie dall'imposta da pagare, per esempio una parte delle spese sanitarie."], ["Disegno di legge (DDL)", "Proposta di legge presentata alle Camere, per esempio dal Governo. Diventa legge solo se Camera e Senato la approvano."], ["DPB", "Documento programmatico di bilancio: il testo che ogni autunno il Governo manda alla Commissione europea con i conti dell'anno successivo."], ["DPFP", "Documento programmatico di finanza pubblica: il documento con cui il Governo presenta il quadro dei conti pubblici e gli obiettivi dei prossimi anni."], ["Governo ombra", "Simulazione di un Consiglio dei ministri fatto di agenti AI con ruoli distinti. Le decisioni non sono in vigore."], ["HICP", "Indice armonizzato dei prezzi al consumo, misura europea dell'inflazione."], ["INPS", "Istituto nazionale della previdenza sociale: paga le pensioni e molte prestazioni sociali."], ["IRAP", "Imposta regionale sulle attività produttive: la pagano le imprese sul valore della produzione."], ["IRES", "Imposta sul reddito delle società."], ["IRPEF", "Imposta sul reddito delle persone fisiche: la principale imposta su stipendi, pensioni e altri redditi delle persone."], ["ISEE", "Indicatore della situazione economica equivalente: misura reddito e patrimonio della famiglia e decide l'accesso a molti aiuti."], ["ISTAT", "Istituto nazionale di statistica."], ["IVA", "Imposta sul valore aggiunto: si paga su beni e servizi acquistati."], ["LEP", "Livelli essenziali delle prestazioni: i servizi minimi che lo Stato deve garantire allo stesso modo in tutto il Paese."], ["Linea rossa", "Limite della Carta che nessuna proposta può superare: se lo supera, è esclusa automaticamente."], ["Mandato", "Compito con scadenza affidato a un ministro dal Consiglio."], ["MEF", "Ministero dell'economia e delle finanze."], ["NEET", "Giovani che non lavorano, non studiano e non seguono una formazione."], ["Nucleo robusto", "Le proposte con l'etichetta «Conviene quasi sempre»: restano nella metà alta della classifica quasi in ogni caso, anche se cambiano i valori a cui si dà più importanza."], ["Opposizione leale", "Ruolo che cerca il punto debole di ogni decisione, con prove; il capo di governo deve rispondere per iscritto."], ["Payback", "Restituzione che le imprese di farmaci e dispositivi medici versano alle Regioni quando la spesa pubblica supera il tetto fissato."], ["PIL", "Prodotto interno lordo."], ["PNRR", "Piano nazionale di ripresa e resilienza: il piano di investimenti e riforme finanziato dall'Unione europea dopo la pandemia."], ["Relazione tecnica", "Documento che accompagna una legge e ne stima costi ed effetti sui conti pubblici; la verifica la Ragioneria generale dello Stato."], ["RGS", "Ragioneria generale dello Stato."], ["Spread", "Differenza di rendimento tra titoli di Stato italiani e tedeschi a 10 anni, in punti base."], ["Stima GovernAI", "Cifra calcolata dal modello, non certificata dalla Ragioneria."], ["TFUE", "Trattato sul funzionamento dell'Unione europea: contiene, tra l'altro, le regole sugli aiuti di Stato (artt. 107-108)."], ["TPL", "Trasporto pubblico locale: autobus, tram, metropolitane e treni regionali."], ["UE", "Unione europea."], ["UPB", "Ufficio parlamentare di bilancio."], ["Variante", "La versione di una misura, cioè quanto è grande: completa, ridotta, di prova o minima. Nei documenti: piena, essenziale, pilota, zero."], ["ZES", "Zona economica speciale: area con agevolazioni per chi investe. Oggi c'è una ZES unica per il Mezzogiorno."]];
  GLOSSARIO.push(["A regime", "Quando una misura è partita del tutto, dopo gli anni di avvio: il costo o l'effetto «a regime» è quello di ogni anno da lì in poi."], ["Scenario", "Una delle versioni complete del programma (base, intermedio, completo…): ognuna sceglie quali misure fare e con quali coperture, sempre senza deficit."], ["Versione piena, essenziale, pilota", "La «dose» di una misura: piena è tutta, essenziale è la parte più importante, pilota è una prova in pochi luoghi, solo regole costa quasi zero."], ["Fondi di coesione", "Fondi europei per ridurre i divari tra territori, già assegnati all'Italia per il 2021-2027 e spendibili fino al 2029."], ["Spese fiscali", "Sconti sulle tasse (detrazioni, deduzioni, esenzioni, aliquote ridotte): lo Stato rinuncia a un'entrata invece di fare una spesa."], ["Sussidi dannosi per l'ambiente", "Agevolazioni che rendono più conveniente inquinare, per esempio sconti sul gasolio; il Ministero dell'ambiente le elenca ogni anno."]);
  GLOSSARIO.sort((a, b) => a[0].localeCompare(b[0], "it"));
  // parole cercate nelle pagine: la voce del glossario e le forme con cui compare nel testo
  const TERMINI = [["Accisa", "accis[ae]"], ["Copertura", "coperture"], ["Detrazione", "detrazion[ei]"], ["Linea rossa", "line[ae] ross[ae]"], ["Nucleo robusto", "nucleo robusto"], ["Variante", "variant[ei]"], ["Spread", "spread"], ["PIL", "PIL"], ["PNRR", "PNRR"], ["ISEE", "ISEE"], ["LEP", "LEP"], ["NEET", "NEET"], ["HICP", "HICP"], ["IRES", "IRES"], ["IRAP", "IRAP"], ["UPB", "UPB"], ["RGS", "RGS"], ["DPB", "DPB"], ["DPFP", "DPFP"], ["ZES", "ZES"], ["TPL", "TPL"], ["Payback", "payback"], ["Clausola nazionale", "clausola nazionale"], ["Relazione tecnica", "relazion[ei] tecnich?[ae]"], ["Governo ombra", "governo ombra"], ["A regime", "a regime"], ["Scenario", "scenari[o]?"], ["Fondi di coesione", "fondi (?:europei )?(?:di|della) coesione"], ["Spese fiscali", "spese fiscali"], ["Sussidi dannosi per l'ambiente", "sussidi dannosi"]];
  const RE_TERMINI = new RegExp("(^|[^\\p{L}\\d])(" + TERMINI.map(([, r]) => r).join("|") + ")(?![\\p{L}\\d])", "iu");
  const definizione = (parola) => { const t = TERMINI.find(([, r]) => new RegExp("^(?:" + r + ")$", "iu").test(parola)); const g = t && GLOSSARIO.find((x) => x[0] === t[0]); return g ? g : null; };
  function segnaCodici(radice) {
    const salta = "a,button,h1,h2,h3,h4,summary,label,code,.mono,.codice,nav,select,option,textarea,input,.chip,.etichetta,script,style,[data-c]";
    const w = document.createTreeWalker(radice, NodeFilter.SHOW_TEXT, { acceptNode: (n) => /\b\d{2}-[PC]\d{1,2}\b/.test(n.nodeValue) && !n.parentElement.closest(salta) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT });
    const nodi = []; while (w.nextNode()) nodi.push(w.currentNode);
    for (const n of nodi) {
      const parti = n.nodeValue.split(/\b(\d{2}-[PC]\d{1,2})\b/);
      if (parti.length < 2) continue;
      const f = document.createDocumentFragment();
      parti.forEach((t, i) => {
        if (i % 2 && proposta(t)) { const a = document.createElement("a"); a.className = "codice"; a.href = linkP(t); a.textContent = t; a.title = nomeT(proposta(t)); f.appendChild(a); }
        else if (t) f.appendChild(document.createTextNode(t));
      });
      n.replaceWith(f);
    }
  }
  function segnaTermini(radice) {
    const visti = new Set();
    const salta = "a,button,h1,h2,h3,h4,summary,label,code,.mono,nav,select,option,textarea,input,.chip,.badge,.etichetta,dt,th,svg,script,style,.termine,.popover,[data-c]";
    const w = document.createTreeWalker(radice, NodeFilter.SHOW_TEXT, { acceptNode: (n) => n.nodeValue.trim().length > 2 && !n.parentElement.closest(salta) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT });
    const nodi = []; while (w.nextNode()) nodi.push(w.currentNode);
    for (const n of nodi) {
      const m = n.nodeValue.match(RE_TERMINI); if (!m) continue;
      const g = definizione(m[2]); if (!g || visti.has(g[0])) continue;
      visti.add(g[0]);
      const inizio = m.index + m[1].length, dopo = n.splitText(inizio); dopo.splitText(m[2].length);
      const b = document.createElement("button"); b.type = "button"; b.className = "termine"; b.dataset.def = g[1]; b.dataset.termine = g[0]; b.setAttribute("aria-haspopup", "dialog");
      b.textContent = dopo.nodeValue; dopo.replaceWith(b);
      if (visti.size >= 12) break;
    }
  }
  function glossario() {
    const voci = GLOSSARIO;
    return `${schedeMetodo("glossario")}<div class="obiezione card"><dl>${voci.map(([t, d]) => `<dt>${esc(t)}</dt><dd>${esc(d)}</dd>`).join("")}</dl></div>`;
  }

  // ---------- Impara: lezioni brevi per chi vuole capire la politica ----------
  const IMPARA_CHIAVE = "governai-impara";
  const lezioniFatte = () => { try { return JSON.parse(localStorage.getItem(IMPARA_CHIAVE) || "[]"); } catch (err) { return []; } };
  const segnaFatta = (id) => { try { const f = lezioniFatte(); if (!f.includes(id)) { f.push(id); localStorage.setItem(IMPARA_CHIAVE, JSON.stringify(f)); } } catch (err) { /* memoria non disponibile: il percorso funziona lo stesso */ } };
  // segnaposto nei testi delle lezioni, riempiti con i dati del giorno
  function riempiLezione(t) {
    const ind = (id) => (D.indicatori.find((x) => x.id === id) || {}).valore;
    const val = {
      debito_annuo: nf(ind("debito_annuo"), 1), deficit_annuo: nf(Math.abs(ind("deficit_annuo")), 1), interessi: nf(ind("interessi"), 1),
      spesa_intermedio: nf(rif.spesa, 1), n_coperture: D.coperture.length, n_proposte: D.proposte.length, n_valori: D.valori.length,
      n_nucleo: D.proposte.filter((p) => p.classe === "robusta").length,
    };
    return String(t || "").replace(/\{(\w+)\}/g, (m, k) => (k in val ? val[k] : m));
  }
  function impara(id) {
    const I = D.impara || {}, L = I.lezioni || [], pronte = L.filter((l) => l.stato !== "in_arrivo");
    const fatte = lezioniFatte();
    if (id) {
      const i = L.findIndex((l) => l.id === id), l = L[i];
      if (!l || l.stato === "in_arrivo") return nonTrovato("Questa lezione non c'è ancora.");
      const prec = L[i - 1], succ = L[i + 1] && L[i + 1].stato !== "in_arrivo" ? L[i + 1] : null;
      return `
        <nav class="briciole" aria-label="Briciole di pane"><a href="#/impara">Impara</a><span aria-hidden="true">›</span><span aria-current="page">Lezione ${i + 1}</span></nav>
        <p class="etichetta sez-etichetta">Lezione ${i + 1} di ${L.length} · ${esc(l.durata || "5 minuti")}</p>
        <h1>${esc(l.titolo)}</h1>
        <p class="risposta">${esc(riempiLezione(l.idea))}</p>
        <section class="sezione lezione-testo" aria-labelledby="lz-idea"><h2 id="lz-idea">In breve</h2><div class="md">${md(riempiLezione(l.testo))}</div></section>
        ${l.caso ? `<section class="sezione" aria-labelledby="lz-caso"><h2 id="lz-caso">Un caso vero</h2>
          <div class="card lezione-caso"><p><strong>${esc(l.caso.titolo)}</strong></p><p>${esc(riempiLezione(l.caso.testo))}</p>${l.caso.link ? `<a class="btn s" href="${esc(l.caso.link)}">${esc(l.caso.etichetta || "Apri")} ${icona("arrow-right")}</a>` : ""}</div></section>` : ""}
        <section class="sezione" aria-labelledby="lz-prova"><h2 id="lz-prova">Mettiti alla prova</h2>
          ${l.attivita ? `<div class="avviso info"><div class="avviso-titolo">${icona("hand")}Da fare con le mani</div><p>${esc(l.attivita.testo)}</p><p><a href="${esc(l.attivita.link)}">${esc(l.attivita.etichetta || "Prova")}</a></p></div>` : ""}
          <p class="nota">Non è un esame: dopo ogni risposta trovi la spiegazione.</p>
          <ol class="quiz" data-lezione="${esc(l.id)}">${(l.domande || []).map((q, qi) => `<li class="card quiz-domanda" data-q="${qi}">
            <fieldset><legend>${esc(riempiLezione(q.domanda))}</legend>
              <div class="quiz-opzioni">${q.opzioni.map((o, oi) => `<button type="button" class="btn quiz-opz" data-quiz="${qi}" data-opz="${oi}"${oi === q.giusta ? " data-giusta" : ""}>${esc(o)}</button>`).join("")}</div>
              <p class="quiz-spiega" aria-live="polite" hidden data-spiega="${esc(q.spiegazione)}"></p>
            </fieldset></li>`).join("")}</ol>
          <p class="nota" id="quiz-esito" aria-live="polite">${fatte.includes(l.id) ? `${icona("circle-check")}Hai già fatto questa lezione.` : ""}</p>
        </section>
        ${(l.hai_imparato || []).length ? `<section class="sezione" aria-labelledby="lz-imparato"><h2 id="lz-imparato">Hai imparato</h2><ul class="elenco-punti">${l.hai_imparato.map((x) => `<li>${esc(x)}</li>`).join("")}</ul></section>` : ""}
        ${(l.approfondisci || []).length ? `<section class="sezione" aria-labelledby="lz-oltre"><h2 id="lz-oltre">Per approfondire</h2><ul class="elenco">${l.approfondisci.map(([h, t]) => `<li><a href="${esc(h)}">${esc(t)}</a></li>`).join("")}</ul></section>` : ""}
        ${C ? C.sezione("lezione:" + l.id, "Un commento su questa lezione? (facoltativo)") : ""}
        <nav class="lezione-nav" aria-label="Lezioni">${prec ? `<a class="btn" href="#/impara/${esc(prec.id)}">${icona("arrow-left")}${esc(prec.titolo)}</a>` : `<a class="btn" href="#/impara">${icona("arrow-left")}Tutte le lezioni</a>`}${succ ? `<a class="btn primario" href="#/impara/${esc(succ.id)}">Prossima: ${esc(succ.titolo)} ${icona("arrow-right")}</a>` : `<a class="btn primario" href="#/impara">Tutte le lezioni ${icona("arrow-right")}</a>`}</nav>`;
    }
    const n = pronte.filter((l) => fatte.includes(l.id)).length;
    return `
      <p class="etichetta sez-etichetta">Impara</p>
      <h1>Come funziona la politica, in ${L.length} lezioni</h1>
      <p class="risposta">${esc(I.introduzione || "")}</p>
      <p class="nota">${n ? `Hai fatto ${n} lezion${n === 1 ? "e" : "i"} su ${pronte.length}. Il segno resta solo in questo browser.` : `Le lezioni pronte sono ${pronte.length}; le altre arrivano presto. Le lezioni fatte si segnano solo in questo browser.`}</p>
      <ol class="percorso-home impara-lista">${L.map((l, i) => {
        const pronta = l.stato !== "in_arrivo", ok = fatte.includes(l.id);
        const corpo = `<span class="ph-n" aria-hidden="true">${ok ? icona("check") : i + 1}</span><span><strong>${esc(l.titolo)}</strong><span class="nota">${esc(riempiLezione(l.idea))}</span><span class="nota impara-stato">${pronta ? `${esc(l.durata || "5 minuti")}${ok ? " · fatta" : ""}` : "In arrivo"}</span></span>`;
        return `<li>${pronta ? `<a class="card" href="#/impara/${esc(l.id)}">${corpo}</a>` : `<div class="card impara-arrivo">${corpo}</div>`}</li>`;
      }).join("")}</ol>
      <div class="avviso info" style="margin-top:24px"><div class="avviso-titolo">${icona("compass")}Dopo le lezioni</div><p>Prova a decidere tu: <a href="#/decidi">parti da un problema vero sul Tavolo delle decisioni</a>, <a href="#/programma/valori">scegli i valori che contano per te</a> e guarda come cambia la classifica, oppure <a href="#/programma/proponi">componi un programma</a> che stia nei conti senza deficit.</p></div>
      <div class="avviso sezione"><div class="avviso-titolo">${icona("message-circle-question")}Una domanda che le lezioni non spiegano?</div><p>Scrivila: entra nella coda del governo ombra e, se una persona del progetto la approva, si studia con il metodo di sempre. La risposta compare nel sito e, se serve, diventa una lezione. Non diamo risposte automatiche senza controlli, per questo serve qualche giorno.</p><p><a class="btn s" href="${esc(linkTavolo())}" target="_blank" rel="noopener">${icona("send")}Fai una domanda<span class="vh"> (si apre GitHub in una nuova scheda)</span></a></p></div>`;
  }
  // ---------- Temi: una porta per chi arriva da una notizia o da un argomento ----------
  function temi(id) {
    const T = D.temi || {}, L = T.temi || [];
    const NN = ((D.notizie || {}).notizie) || [], LZ = ((D.impara || {}).lezioni) || [], PR = (((D.tavolo || {}).catalogo || {}).problemi) || [];
    const notiziaCard = (n) => `<li><a class="card" href="#/notizie/${esc(n.id)}"><span class="nt-ic">${icona(n.tipo === "spiegazione" ? "split" : "newspaper")}</span><span><strong>«${esc(n.titolo)}»</strong><span class="chips">${chipGiudizio(n.giudizio)}</span></span></a></li>`;
    if (id) {
      const t = L.find((x) => x.id === id);
      if (!t) return nonTrovato("Questo tema non c'è.");
      const nn = (t.notizie || []).map((x) => NN.find((n) => n.id === x)).filter(Boolean);
      const lz = (t.lezioni || []).map((x) => [LZ.findIndex((l) => l.id === x), LZ.find((l) => l.id === x)]).filter(([, l]) => l);
      const pr = (t.problemi || []).map((x) => PR.find((p) => p.id === x)).filter(Boolean);
      const ind = (t.indicatori || []).map((x) => D.indicatori.find((i) => i.id === x)).filter(Boolean);
      const pp = (t.proposte || []).map(proposta).filter(Boolean);
      const voci = [nn.length && ["tm-notizie", "Notizie verificate"], ind.length && ["tm-dati", "I dati di oggi"], lz.length && ["tm-lezioni", "Per capire"], pr.length && ["tm-problemi", "Problemi aperti"], pp.length && ["tm-proposte", "Che cosa propone GovernAI"]].filter(Boolean);
      return `
        <nav class="briciole" aria-label="Briciole di pane"><a href="#/temi">Temi</a><span aria-hidden="true">›</span><span aria-current="page">${esc(t.titolo)}</span></nav>
        <p class="etichetta sez-etichetta">Capire un tema</p>
        <h1 class="tm-titolo">${icona(t.icona || "tag")}${esc(t.titolo)}</h1>
        <p class="risposta">${esc(t.domanda)}</p>
        <p class="nota">In questa pagina: ${voci.map(([h, x]) => `<a href="#${h}" data-ancora>${esc(x)}</a>`).join(" · ")}</p>
        ${nn.length ? `<section class="sezione" aria-labelledby="tm-notizie"><h2 id="tm-notizie">Notizie verificate</h2><p class="nota" style="margin-top:-8px">Frasi che circolano su questo tema, controllate sulle fonti ufficiali e lette da vari punti di vista.</p><ul class="nt-lista">${nn.map(notiziaCard).join("")}</ul></section>` : ""}
        ${ind.length ? `<section class="sezione" aria-labelledby="tm-dati"><h2 id="tm-dati">I dati di oggi</h2><div class="indicatori">${ind.map(cardIndicatore).join("")}</div><p class="nota"><a href="#/dati">Tutti i dati</a></p></section>` : ""}
        ${lz.length ? `<section class="sezione" aria-labelledby="tm-lezioni"><h2 id="tm-lezioni">Per capire</h2><p class="nota" style="margin-top:-8px">Lezioni brevi su come funzionano lo Stato e le scelte pubbliche, utili per questo tema.</p><ol class="percorso-home tm-lista">${lz.map(([i, l]) => `<li><a class="card" href="#/impara/${esc(l.id)}"><span class="ph-n" aria-hidden="true">${i + 1}</span><span><strong>${esc(l.titolo)}</strong><span class="nota">${esc(riempiLezione(l.idea))}</span></span></a></li>`).join("")}</ol></section>` : ""}
        ${pr.length ? `<section class="sezione" aria-labelledby="tm-problemi"><h2 id="tm-problemi">Problemi aperti</h2><p class="nota" style="margin-top:-8px">Sul Tavolo delle decisioni ogni problema ha dati, opzioni e criteri in chiaro. Quelli «in arrivo» sono ancora in preparazione.</p><ul class="elenco">${pr.map((p) => `<li>${p.stato === "in_arrivo" ? `${esc(p.titolo)} <span class="nota">· in arrivo</span>` : `<a href="#/decidi/${esc(p.id)}">${esc(p.titolo)}</a>`}</li>`).join("")}</ul></section>` : ""}
        ${pp.length ? `<section class="sezione" aria-labelledby="tm-proposte"><div class="sezione-testa"><h2 id="tm-proposte">Che cosa propone GovernAI</h2><a href="#/programma?tema=${esc(t.area)}">Tutte le proposte su ${esc(D.aree[t.area] || "questo tema")}</a></div><p class="nota" style="margin-top:-8px">Proposte del programma che toccano questo tema, con costi, valori e controlli.</p><div class="proposte-lista">${pp.map((p) => cardProposta(p)).join("")}</div></section>` : ""}
        <div class="avviso info sezione"><div class="avviso-titolo">${icona("message-circle-question")}Hai letto qualcosa che qui non c'è?</div><p>Segnalala: una persona del progetto la guarda e, se serve, diventa una nuova scheda verificata. <a href="${esc(linkNotizia())}" target="_blank" rel="noopener">Segnala una notizia<span class="vh"> (si apre in una nuova scheda)</span></a></p></div>
        <nav class="lezione-nav" aria-label="Temi"><a class="btn" href="#/temi">${icona("arrow-left")}Tutti i temi</a></nav>`;
    }
    const recenti = [...NN].sort((a, b) => String(b.data).localeCompare(String(a.data))).slice(0, 4);
    return `
      <p class="etichetta sez-etichetta">Notizie e temi</p>
      <h1>Capire una notizia o un tema</h1>
      <p class="risposta">${esc(T.introduzione || "")}</p>
      <section class="sezione" aria-labelledby="tm-temi"><h2 id="tm-temi">Scegli un tema</h2>
        <ul class="tm-griglia">${L.map((t) => { const k = (t.notizie || []).length; return `<li><a class="card" href="#/temi/${esc(t.id)}">${icona(t.icona || "tag")}<span><strong>${esc(t.titolo)}</strong><span class="nota">${esc(t.domanda)}</span>${k ? `<span class="nota tm-conta">${k} ${k === 1 ? "notizia verificata" : "notizie verificate"}</span>` : ""}</span></a></li>`; }).join("")}</ul>
      </section>
      ${recenti.length ? `<section class="sezione" aria-labelledby="tm-recenti"><div class="sezione-testa"><h2 id="tm-recenti">Notizie verificate di recente</h2><a href="#/notizie">Tutte le ${NN.length} e il metodo</a></div><ul class="nt-lista">${recenti.map(notiziaCard).join("")}</ul></section>` : ""}
      <div class="avviso info sezione"><div class="avviso-titolo">${icona("message-circle-question")}Hai letto una notizia che qui non c'è?</div><p>Segnalala: una persona del progetto la guarda e, se serve, diventa una nuova scheda verificata, con le fonti e i vari punti di vista. <a href="${esc(linkNotizia())}" target="_blank" rel="noopener">Segnala una notizia<span class="vh"> (si apre in una nuova scheda)</span></a></p></div>`;
  }
  // ---------- Chiedi un parere sul governo di oggi ----------
  // Nessuna AI in diretta: la risposta si compone solo con dati già pubblicati nel sito
  // (Governi a confronto, indicatori del giorno, Osservatorio, notizie, proposte).
  const ARGOMENTI = (((D.parere || {}).argomenti) || []).map((a) => {
    const g = a.governi || {}, nomi = (g.nomi || []).map((x) => x.toLowerCase());
    return { ...a, t: a.titolo, ic: a.icona, k: a.parole || [], ind: a.indicatori || [], serie: a.serie || [], incroci: a.incroci || [],
      gv: (r) => (g.ambiti || []).includes(r.amb) || nomi.some((x) => r.ind.toLowerCase().includes(x)) };
  });
  const normTesto = (s) => String(s || "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, " ");
  const PAROLE_VUOTE = new Set("come andato andata andati governo governi oggi tema temi sulla sullo sulle sugli sull della delle dello degli dell nella nelle cosa cose quanto quanta perche fatto fatta stato stata stati sono parere giudizio attuale questo questa quello quella anni anno meloni italia italiano italiana punto sotto sopra certi certe certo alcuni alcune quando ancora dove quale quali allora fino invece sapere vorrei volevo chiedere chiedo notizie novita analisi analizza analizzi analizzare spiega spieghi spiegami spiegazione semplice semplici breve riassunto riassumi sintesi dimmi fammi allucinata allucinato allucinazioni appena puoi potresti verifica verificare controlla approfondita approfondito approfondimento modo serve servono parla parlami".split(" "));
  // parole che da sole non dicono l'argomento: contano solo se nella domanda non c'è altro
  const PAROLE_DEBOLI = /^(approvat|passat[aoei]$|legg[ei]$|vero$|vera$)/;
  const SINONIMI = { manovra: ["manovra", "legge di bilancio"], finanziaria: ["manovra", "legge di bilancio"], messina: ["messina", "stretto"], stretto: ["stretto", "messina"], occupazione: ["occupa", "lavor"], sanita: ["sanit", "salute", "ospedal"], scuola: ["scuol", "istruzion"], casa: ["casa", "affitt", "abitat"], migranti: ["migra", "immigra"], immigrazione: ["immigra", "migra"], pensioni: ["pension"], giustizia: ["giustizi", "tribunal", "process"], ferrovie: ["ferrovi", "treni", "treno", "rfi", "pendolar"], treni: ["treni", "treno", "ferrovi", "pendolar"], ponti: ["ponti", "viadott", "opere pubbliche"], cavalli: ["cavall", "kw", "potenz"], potenza: ["potenz", "kw", "cavall"], abolizione: ["abolizion", "aboli", "esenzion", "esent", "niente", "taglio", "cancell"], abolire: ["aboli", "esenzion", "esent", "niente", "cancell"], esenzione: ["esenzion", "esent", "aboli", "niente"], bollo: ["bollo", "tassa automobilistic"], auto: ["auto", "veicol", "automobil"], macchina: ["auto", "veicol"] };
  // domande sullo stato di una misura: «a che punto è», «è legge», «quando entra in vigore»…
  const DOMANDA_STATO = /a che punto|che fine|e legge|e passat|e stat[ao] approvat|approvat|in vigore|quando (entra|parte|arriva|si vota|scatta)|stato dell|iter|se e vero che/;
  function parere(params) {
    const q = (params.get("q") || "").trim().slice(0, 160);
    const A = ARGOMENTI.find((x) => x.id === params.get("t")) || (q ? ARGOMENTI.find((x) => x.k.some((k) => (" " + normTesto(q) + " ").includes(k))) : null);
    const chipArg = ARGOMENTI.map((x) => `<a class="btn s${A && A.id === x.id ? " primario" : ""}" href="#/parere?t=${x.id}">${esc(x.t)}</a>`).join("");
    const modulo = `<form class="parere-form" id="parere-form" role="search"><label for="parere-q">La tua domanda sul governo di oggi</label><div class="parere-riga"><input id="parere-q" name="q" type="search" maxlength="160" value="${esc(q)}" placeholder="Es.: il bollo auto, a che punto è?" autocomplete="off"><button class="btn primario" type="submit">${icona("search")}Chiedi</button></div></form>`;
    const testa = `<p class="etichetta sez-etichetta">Il governo di oggi, con i dati</p>`;
    if (!q && !A) return `${testa}<h1>Chiedi un parere sul governo di oggi</h1>
      <p class="risposta">Scrivi un tema o scegline uno: rispondiamo solo con i dati già pubblicati nel sito, confrontando il governo in carica con i governi dal 1979 e con Francia, Germania e Spagna.</p>
      ${modulo}<div class="parere-chip" role="group" aria-label="Temi pronti">${chipArg}</div><p class="sezione"><a class="btn" href="domande.html">${icona("arrow-right")}Vuoi un numero preciso? Fai una domanda ai dati</a> <a class="btn" href="capitoli.html">${icona("arrow-right")}Cerca fra le spese dello Stato, voce per voce</a></p>${parereMetodo()}`;
    // ricerca libera negli atti dell'Osservatorio, nelle notizie e nelle proposte
    const tutte = normTesto(q).split(" ").filter((w) => w.length >= 4 && !PAROLE_VUOTE.has(w)), forti = tutte.filter((w) => !PAROLE_DEBOLI.test(w));
    const parole = (forti.length ? forti : tutte).map((w) => w.replace(/^(\d+)(mila|000)$/, "$1"));
    const gruppi = parole.map((w) => (SINONIMI[w] || [w.length > 6 ? w.slice(0, w.length - 2) : w]));
    const punteggio = (testo) => { const t = " " + normTesto(testo); return gruppi.filter((g) => g.some((x) => t.includes(" " + x))).length; };
    const soglia = gruppi.length <= 2 ? gruppi.length : Math.ceil(gruppi.length * 0.6);
    const volte = (testo) => { const t = " " + normTesto(testo); return gruppi.flat().reduce((n, x) => n + t.split(" " + x).length - 1, 0); };
    const trova = (lista, testo) => gruppi.length ? lista.map((x) => [x, punteggio(testo(x)), volte(testo(x))]).filter(([, s]) => s >= soglia).sort((a, b) => b[1] - a[1] || b[2] - a[2]).map(([x]) => x) : [];
    const ATTI = (D.osservatorio || {}).atti || [], NN = ((D.notizie || {}).notizie) || [];
    const perArg = (testo) => A && A.k.some((k) => (" " + normTesto(testo) + " ").includes(k));
    const testoAtto = (a) => [a.titolo, a.in_breve, a.atto, a.stato, (a.s || {}).titolo].join(" ");
    // argomento con i suoi atti (es. la legge di bilancio): se la domanda nomina anche altro (pensioni, scuola…), quell'atto viene prima
    const attiArg = A && A.atti ? ATTI.filter((a) => a.id.startsWith(A.atti)) : [];
    const inPiu = attiArg.length ? parole.filter((w) => !/^(bilancio|manovr|finanziari|20\d\d$)/.test(w)).flatMap((w) => SINONIMI[w] || [w.length > 6 ? w.slice(0, w.length - 2) : w.length > 4 ? w.slice(0, w.length - 1) : w]) : [];
    const contaPiu = (a) => { const t = " " + normTesto([a.titolo, a.in_breve, (a.s || {}).titolo].join(" ")); return inPiu.reduce((n, x) => n + t.split(" " + x).length - 1, 0); };
    const attiTrovati = attiArg.length ? attiArg.map((a) => [a, contaPiu(a)]).filter(([, n]) => n).sort((a, b) => b[1] - a[1]).map(([a]) => a) : trova(ATTI, testoAtto);
    const atti = attiArg.length ? [...new Set([...attiTrovati, ...attiArg.filter((a) => a.cambiata), ...attiArg])] : [...new Set([...attiTrovati, ...ATTI.filter((a) => perArg(a.titolo + " " + a.in_breve))])].slice(0, 5);
    const statoQ = DOMANDA_STATO.test(" " + normTesto(q) + " ");
    const aggiornatoAl = (a) => (a.revisioni || []).map((r) => r.data).concat(a.data || []).sort().pop() || "";
    const CAT = ((D.fonti || {}).serie) || [];
    const testoSerie = (x) => [x.nome.replace(/^[0-9a-z]+_/, "").replace(/_/g, " "), x.fonte, x.nota].join(" ");
    const serie = [...new Set([...(A ? A.serie.map((n) => CAT.find((x) => x.nome === n)).filter(Boolean) : []), ...(attiArg.length ? [] : trova(CAT, testoSerie))])].slice(0, 8);
    const cifre = A && A.cifre ? { s: CAT.find((x) => x.nome === A.cifre.serie), arg: A.cifre.argomento } : null;
    const incroci = A ? A.incroci.map((c) => ({ ...c, s: CAT.find((x) => x.nome === c.serie) })).filter((c) => c.s) : [];
    const tm = A ? (((D.temi || {}).temi) || []).find((t) => t.id === A.tema) : null;
    const notizie = [...new Set([...(tm ? (tm.notizie || []).map((x) => NN.find((n) => n.id === x)).filter(Boolean) : []), ...trova(NN, (n) => n.titolo + " " + n.in_breve)])].slice(0, 4);
    const proposte = [...new Set([...(attiArg.length ? [] : trova(D.proposte, (p) => p.titolo + " " + (p.scheda || "")).slice(0, 2)), ...(tm ? (tm.proposte || []).map(proposta).filter(Boolean) : [])])].slice(0, 4);
    // confronto con i governi precedenti (stessi dati di #/dati/governi)
    const R = GV.righe || [], ult = R.length ? R[R.length - 1].u : null;
    const righe = A && ult ? R.filter((r) => r.u === ult && r.v === "base" && A.gv(r)) : [];
    const rit = A && ult ? R.filter((r) => r.u === ult && r.v === "ritardo_1_anno" && A.gv(r)) : [];
    const nomeG = ult ? (R.find((r) => r.u === ult) || {}).g : "", anni = (righe[0] || {}).anni || "";
    const conta = (rr) => { const v = rr.filter(conVerso).map(pos); return { n: v.length, alto: v.filter((x) => x >= 66.7).length, medio: v.filter((x) => x >= 33.3 && x < 66.7).length, basso: v.filter((x) => x < 33.3).length, med: mediana(v) }; };
    const c = conta(righe), cr = conta(rit);
    const esito = (m) => m == null ? null : m >= 66.7 ? ["favorevole", "thumbs-up", "Meglio della maggior parte dei governi"] : m >= 33.3 ? ["attenzione", "minus", "Nella media dei governi"] : ["alto", "thumbs-down", "Peggio della maggior parte dei governi"];
    const ind = A ? A.ind.map((x) => D.indicatori.find((i) => i.id === x)).filter(Boolean) : [];
    // variazione sullo stesso periodo di un anno prima (sistema/pipeline.anno_prima) e trappole dei numeri (sistema/trappole.py)
    const recenti = ind.filter((i) => i.delta12 != null && i.meglio).map((i) => { const meglio = i.meglio === "giu" ? i.delta12 < 0 : i.delta12 > 0; const av = trappoleDi(i); const soglia = ((i.trappole || {}).misure || {}).soglia_rumore || 0.05; return { i, meglio, av, fermo: Math.abs(i.delta12) <= soglia + 1e-9 || av.some(([t, x]) => t === "rumore" && x.includes("«stabile»")) }; });
    const fmt = (x, um) => x == null ? "—" : `${nf(x, Math.abs(x) >= 100 ? 0 : 1)}${um && um.startsWith("%") ? "%" : um === "punti" ? " punti" : um === "migliaia" ? " mila" : ""}`;
    let sogg = q.replace(/[?!.]+$/, "").trim(), prima;
    do { prima = sogg; sogg = sogg.replace(/^(e|ma|invece|allora|come|com'è|com’è|cosa|che cosa|è|e'|andat[oaie]|ha fatto|il governo|governo|di oggi|attuale|sul|sulla|sullo|sui|sulle|su|tema|argomento|il|la|lo|di|del|della|dello|con|col|coi|le|i|gli|per|nei|nelle|negli|nel)\s+/i, "").trim(); } while (sogg !== prima);
    const titoloDom = A ? A.t.toLowerCase() : `«${sogg || q}»`;
    const haDati = c.n > 0 || recenti.length > 0;
    const haSerie = serie.length > 0 || incroci.length > 0 || !!(cifre && cifre.s);
    const inBreveAtti = attiTrovati.length && (statoQ || !haDati) ? `<div class="verdetto parere-stato"><p class="etichetta">${icona("file-text")} ${statoQ ? "A che punto è" : "Che cosa ha deciso il governo"}</p>
        ${attiTrovati.slice(0, 2).map((a) => `<div class="parere-atto"><h2><a href="#/osservatorio/${esc(a.id)}">${a.s ? due(a.s.titolo, a.titolo) : esc(a.titolo)}</a></h2>
          ${a.stato ? `<p><strong>Stato:</strong> ${esc(a.stato)}</p>` : ""}
          <p class="nota">${esc(a.atto || a.tipo || "")}${aggiornatoAl(a) ? ` · scheda aggiornata al ${esc(dataBreve(aggiornatoAl(a)))}` : ""}</p>
          ${a.dopo_voto ? `<div class="avviso attenzione" style="margin:10px 0"><div class="avviso-titolo">${icona("triangle-alert")}${a.legge_finale ? "Confrontata con la legge finale" : "Scritta sulla proposta di ottobre"}</div><p>${esc(a.dopo_voto)}</p></div>` : ""}
          ${a.in_breve ? `<p>${a.dopo_voto && !a.legge_finale ? "<strong>La proposta di ottobre:</strong> " : ""}${esc(a.in_breve)}</p>` : ""}
          <p><a class="btn s" href="#/osservatorio/${esc(a.id)}">${icona("arrow-right")}La scheda completa: cifre, chi guadagna e chi paga</a></p></div>`).join("")}
        <p class="nota">Lo stato è quello scritto nella scheda alla data indicata: le leggi in Parlamento possono essere cambiate nel frattempo. Se è superato, <a href="#/partecipa">segnalalo</a>.</p></div>` : "";
    // notizie già verificate che rispondono: quelle scelte per l'argomento, oppure quelle trovate quando non ci sono dati né atti
    const risposte = A && A.risposte ? A.risposte.map((x) => NN.find((n) => n.id === x)).filter(Boolean) : (!haDati && !inBreveAtti ? notizie.slice(0, 2) : []);
    const inBreveNotizie = risposte.length ? `<div class="verdetto parere-stato"><p class="etichetta">${icona("newspaper")} Che cosa abbiamo verificato</p>
        ${risposte.map((n) => `<div class="parere-atto"><h2><a href="#/notizie/${esc(n.id)}">«${esc(n.titolo)}»</a></h2><p class="chips">${chipGiudizio(n.giudizio)}</p>
          ${n.avviso ? `<p><strong>A che punto è:</strong> ${esc(n.avviso)}</p>` : ""}<p>${esc(n.in_breve)}</p>
          <p><a class="btn s" href="#/notizie/${esc(n.id)}">${icona("arrow-right")}La scheda completa: fatti, fonti e punti di vista</a></p></div>`).join("")}
        <p class="nota">La frase tra virgolette è l'affermazione che abbiamo controllato, il testo sotto è quello che abbiamo trovato.</p></div>` : "";
    const verdetto = haDati ? `<div class="verdetto parere-verdetto"><p class="etichetta">Il parere in breve, con i dati</p>
        ${c.n ? `<p class="chips">${chip(esito(c.med))}</p><p>Su ${A.t.toLowerCase()} il ${esc(nomeG)} (anni contati ${esc(anni)}), confrontato con gli altri ${(righe[0] || {}).n - 1 || ""} governi dal 1979 ${c.n === 1 ? `sull'unico indicatore misurato è <strong>${c.alto ? "nel primo terzo" : c.medio ? "nel terzo centrale" : "nell'ultimo terzo"}</strong>.` : `sugli stessi ${c.n} indicatori, è <strong>nel primo terzo in ${c.alto || "nessuno"}</strong>, nel terzo centrale in ${c.medio || "nessuno"} e <strong>nell'ultimo terzo in ${c.basso || "nessuno"}</strong>.`}${cr.n && esito(cr.med)[2] !== esito(c.med)[2] ? ` Se si conta che le scelte di un governo pesano un anno dopo, il quadro cambia: ${esc(esito(cr.med)[2].toLowerCase())}.` : cr.n ? " Il quadro non cambia se si conta che le scelte pesano un anno dopo." : ""}</p>` : ""}
        ${recenti.length ? `<p>Rispetto a un anno prima: ${recenti.map((x) => `${esc((([n]) => /^.[A-Z]/.test(n) ? n : n.charAt(0).toLowerCase() + n.slice(1))([x.i.nome.replace(/ \(.*\)$/, "")]))} ${x.fermo ? "stabile" : x.meglio ? "in miglioramento" : "in peggioramento"} (${x.i.delta12 > 0 ? "+" : ""}${nf(x.i.delta12, Math.abs(x.i.delta12) < 0.1 ? 2 : 1)}${/^%/.test(x.i.unita || "") ? " punti" : x.i.unita === "pb" || /punti base/.test(x.i.unita || "") ? " punti base" : ""}, ultimo dato ${esc(periodoBreve(x.i.periodo))}${x.av.some(([t]) => t === "stima" ) && x.i.provvisorio ? ", provvisorio" : ""})${x.fermo ? "" : x.av.some(([t, y]) => t === "confronto" && y.includes("solo italiana")) ? " — come nell'area euro" : x.av.some(([t, y]) => t === "confronto" && y.includes("comune ad altri")) ? " — in parte anche nell'area euro" : x.av.some(([t, y]) => t === "confronto" && y.includes("verso opposto")) ? " — al contrario dell'area euro" : ""}`).join("; ")}.</p>
          ${(() => { const at = recenti.flatMap((x) => x.av.filter(([t]) => t === "base" || t === "rottura").map(([, y]) => `<li><strong>${esc(nomeInd(x.i))}.</strong> ${esc(y)}</li>`)).slice(0, 4);
            return at.length ? `<p class="nota" style="margin-bottom:4px">${icona("triangle-alert")}Prima di trarre conclusioni:</p><ul class="tp-elenco nota">${at.join("")}</ul><p class="nota"><a href="#/dati/controllo">Le trappole dei numeri, indicatore per indicatore</a></p>` : ""; })()}` : ""}
        <p class="nota">È un parere sui risultati, non sulle intenzioni: i numeri dipendono anche dall'economia europea, dai prezzi dell'energia e dalle scelte dei governi precedenti. Nessun partito, nessun favoritismo: lo stesso metro vale per tutti i governi.</p></div>`
      : inBreveAtti || inBreveNotizie ? ""
      : haSerie ? `<div class="avviso info"><div class="avviso-titolo">${icona("info")}Qui non diamo ancora un giudizio in breve</div><p>Su ${esc(titoloDom)} ci sono dati ufficiali già scaricati, che trovi qui sotto, ma non ancora un confronto con i governi precedenti costruito con lo stesso metro: un giudizio senza quel confronto sarebbe solo un'opinione.</p></div>`
      : `<div class="avviso info"><div class="avviso-titolo">${icona("download")}Su questo argomento non abbiamo ancora scaricato dati</div><p>Ogni argomento della politica deve poggiare su dati ufficiali scaricati da uno script ripetibile. Su ${esc(titoloDom)} non ne abbiamo ancora: chiedili. In pochi minuti, nella tua richiesta, un programma risponde con le fonti ufficiali che ha trovato (leggi in Gazzetta Ufficiale, disegni di legge, dati aperti delle amministrazioni, Istat). Poi il livello AI scrive lo script che scarica i dati e li aggiunge al sito dopo un controllo.</p><p><a class="btn s" href="${esc(linkDati(sogg || q))}" target="_blank" rel="noopener">${icona("download")}Chiedi di scaricare i dati<span class="vh"> (si apre in una nuova scheda)</span></a></p></div>`;
    const domanda = q.replace(/[?!.\s]+$/, "");
    return `${testa}<h1>${statoQ && attiTrovati.length ? `${esc(domanda.charAt(0).toUpperCase() + domanda.slice(1))}?` : A ? (A.risposte ? `${esc(A.t)}: che cosa sappiamo` : `${esc(A.t)}: com'è andato il governo di oggi?`) : parole.length && q.split(/\s+/).length > 6 ? `${esc(domanda.charAt(0).toUpperCase() + domanda.slice(1))}${/\?\s*$/.test(q) ? "?" : ""}` : `Com'è andato il governo di oggi su ${esc(titoloDom)}?`}</h1>
      ${modulo}${q ? `<p><a href="domande.html#q=${encodeURIComponent(q)}">Vuoi un numero preciso? Fai la stessa domanda ai dati</a></p>` : ""}<details class="parere-altri"><summary>Altri temi pronti (${ARGOMENTI.length})${A ? ` · ora: ${esc(A.t)}` : ""}</summary><div class="parere-chip" role="group" aria-label="Altri temi">${chipArg}</div></details>
      ${inBreveAtti}${inBreveNotizie}${verdetto}
      ${righe.length ? `<section class="sezione" aria-labelledby="pr-gov"><div class="sezione-testa"><h2 id="pr-gov">Indicatore per indicatore</h2><a href="#/dati/governi?g=${esc(ult)}">Tutti gli indicatori del governo</a></div>
        <p class="nota" style="margin-top:-8px">Posto tra i governi dal 1979, calcolato sulla differenza con la media di Francia, Germania e Spagna (1° = il migliore). Dati annuali ufficiali fino al 2025.</p>
        <div class="tabella-scorre"><table class="tabella"><thead><tr><th>Indicatore</th><th class="num">Italia</th><th class="num">Francia, Germania, Spagna</th><th class="num">Posto</th><th>Lettura</th></tr></thead>
        <tbody>${righe.map((r) => `<tr><td class="principale" data-etichetta="Indicatore">${esc(r.ind)}<small>${esc(r.verso)}</small></td><td class="num" data-etichetta="Italia">${fmt(r.it, r.um)}</td><td class="num" data-etichetta="Vicini">${r.vic != null ? fmt(r.vic, r.um) : "solo dato italiano"}</td><td class="num" data-etichetta="Posto">${r.rango != null ? `${r.rango}° su ${r.n}` : "—"}</td><td data-etichetta="Lettura">${conVerso(r) ? chip(pos(r) >= 66.7 ? ["favorevole", "circle-check", "primo terzo"] : pos(r) >= 33.3 ? ["attenzione", "minus", "terzo centrale"] : ["alto", "triangle-alert", "ultimo terzo"]) : chip(["neutro", "info", "solo descrittivo"])}</td></tr>`).join("")}</tbody></table></div>
        <p class="nota">Hai sentito un confronto e non sai se è giusto? <a href="#/dati/verifica?g=${esc(ult)}">Verificalo indicatore per indicatore</a>.</p></section>` : ""}
      ${ind.length ? `<section class="sezione" aria-labelledby="pr-oggi"><h2 id="pr-oggi">I dati di oggi</h2><div class="indicatori">${ind.map(cardIndicatore).join("")}</div></section>` : ""}
      ${cifre && cifre.s ? `<section class="sezione" aria-labelledby="pr-cifre"><h2 id="pr-cifre">I fatti, con le fonti</h2><p class="nota" style="margin-top:-8px">Cifre lette da documenti ufficiali, ognuna con la fonte e con chi la produce: chi governa, il Parlamento, un ente indipendente o internazionale.</p><div class="pr-serie">${serieScheda(cifre.s, "Le cifre principali", "", { aperta: true, filtro: cifre.arg })}</div></section>` : ""}
      ${incroci.length ? `<section class="sezione" aria-labelledby="pr-incroci"><h2 id="pr-incroci">Controlli incrociati</h2><p class="nota" style="margin-top:-8px">La stessa misura data da chi governa e da chi controlla. Se i numeri non tornano, lo diciamo.</p><div class="pr-serie">${incroci.map((x) => serieScheda(x.s, `Controllo incrociato: ${x.cosa}`, `${x.governo} contro ${x.indipendente}`)).join("")}</div></section>` : ""}
      ${/carburant|benzin|gasolio|diesel|accis/.test(normTesto(q)) ? `<p class="sezione"><a class="btn" href="#/programma/tasse?v=carburanti">${icona("arrow-right")}Quanto costano benzina e gasolio, e quante tasse ci paghi</a></p>` : A && A.pagina ? `<p class="sezione"><a class="btn" href="${esc(/bollo|automobilist/.test(normTesto(q)) && A.pagina.bollo ? A.pagina.bollo : A.pagina.href)}">${icona("arrow-right")}${esc(/bollo|automobilist/.test(normTesto(q)) && A.pagina.bollo ? "Il bollo auto regione per regione" : A.pagina.testo)}</a></p>` : ""}
      ${serie.length ? `<section class="sezione" aria-labelledby="pr-serie"><div class="sezione-testa"><h2 id="pr-serie">Dati ufficiali scaricati</h2><a href="#/dati/fonti">Tutte le ${CAT.length} serie</a></div><p class="nota" style="margin-top:-8px">Serie che il sistema scarica da solo dalle fonti ufficiali, con la data dell'ultimo scarico. Apri una serie per vedere i numeri.</p><div class="pr-serie">${serie.map((x) => serieScheda(x)).join("")}</div></section>` : ""}
      ${(() => { const giaSu = inBreveAtti ? attiTrovati.slice(0, 2) : []; const altri = atti.filter((a) => !giaSu.includes(a)); return altri.length ? `<section class="sezione" aria-labelledby="pr-atti"><div class="sezione-testa"><h2 id="pr-atti">${attiArg.length ? "Misura per misura" : "Che cosa sta facendo il governo"}</h2><a href="#/osservatorio">Tutti gli atti commentati</a></div><p class="nota" style="margin-top:-8px">Atti del Governo in carica letti con il nostro metro: fatti, chi ci guadagna, chi paga.</p>
        ${attiArg.length && altri.some((a) => a.dopo_voto && !a.legge_finale) ? `<div class="avviso attenzione"><div class="avviso-titolo">${icona("triangle-alert")}Schede scritte sulla proposta di ottobre</div><p>La legge è stata poi cambiata alla Camera e approvata il 29 dicembre 2026. Finora ne abbiamo ricontrollate solo alcune parti: dove abbiamo trovato una differenza, qui sotto c'è scritto. Le altre misure possono essere diverse.</p></div>` : ""}
        <ul class="nt-lista">${altri.map((a) => `<li><a class="card" href="#/osservatorio/${esc(a.id)}"><span class="nt-ic">${icona("file-text")}</span><span><strong>${a.s ? due(a.s.titolo, a.titolo) : esc(a.titolo)}</strong><span class="nota">${(a.dopo_voto && !a.legge_finale ? "<strong>Proposta di ottobre.</strong> " : "") + (a.s ? due(a.s.in_breve, a.in_breve || "") : esc(a.in_breve || ""))}</span></span></a></li>`).join("")}</ul></section>` : ""; })()}
      ${notizie.some((n) => !risposte.includes(n)) ? `<section class="sezione" aria-labelledby="pr-notizie"><h2 id="pr-notizie">Notizie verificate</h2><ul class="nt-lista">${notizie.filter((n) => !risposte.includes(n)).map((n) => `<li><a class="card" href="#/notizie/${esc(n.id)}"><span class="nt-ic">${icona("newspaper")}</span><span><strong>«${esc(n.titolo)}»</strong><span class="chips">${chipGiudizio(n.giudizio)}</span></span></a></li>`).join("")}</ul></section>` : ""}
      ${proposte.length ? `<section class="sezione" aria-labelledby="pr-proposte"><h2 id="pr-proposte">Che cosa faremmo noi</h2><div class="proposte-lista">${proposte.map((p) => cardProposta(p)).join("")}</div></section>` : ""}
      ${haDati ? `<div class="avviso info sezione"><div class="avviso-titolo">${icona("message-circle-question")}Vuoi un'analisi più a fondo?</div><p>Il governo ombra può esaminare la tua domanda con esperti, ministri e opposizione leale, e lascia un verbale pubblico. <a href="${esc(linkConsiglio())}" target="_blank" rel="noopener">Chiedi un approfondimento<span class="vh"> (si apre in una nuova scheda)</span></a></p></div>` : ""}
      ${parereMetodo()}`;
  }
  const linkDati = (tema) => `${repo}/issues/new?template=dati.yml&title=${encodeURIComponent("[Dati] " + tema)}`;
  const nomeSerie = (n) => { const t = n.replace(/^[0-9]+[a-z]?_/, "").replace(/_/g, " "); return t.charAt(0).toUpperCase() + t.slice(1); };
  const serieScheda = (x, titolo, sotto, o = {}) => `<details class="card pr-s" data-csv="${esc(x.file)}"${o.filtro ? ` data-filtro="${esc(o.filtro)}"` : ""}${o.aperta ? " open" : ""}><summary><strong>${esc(titolo || nomeSerie(x.nome))}</strong><span class="nota">${esc(sotto || x.fonte)}${x.scaricato ? ` · scaricata il ${esc(dataBreve(x.scaricato))}` : ""}</span></summary><div class="pr-csv nota">Caricamento dei numeri…</div><p class="nota">${x.nota ? esc(x.nota) + " · " : ""}${x.url && x.url.startsWith("http") ? ext(x.url, "fonte") + " · " : ""}${ext(repo + "/blob/main/" + x.file, "file completo")}</p></details>`;
  function caricaCsv(d) {
    if (d.dataset.pronto) return;
    d.dataset.pronto = "1"; const box = $(".pr-csv", d);
    fetch(repo.replace("https://github.com/", "https://raw.githubusercontent.com/") + "/main/" + d.dataset.csv).then((r) => r.ok ? r.text() : Promise.reject(r.status))
      .then((t) => { box.classList.remove("nota"); box.innerHTML = csvTabella(t, d.dataset.filtro); }).catch(() => { box.textContent = "I numeri non si caricano adesso: apri il file completo."; });
  }
  function csvTabella(testo, filtro) {
    const righe = testo.trim().split(/\r?\n/).map((l) => { const c = []; let v = "", q = false; for (const ch of l) { if (ch === '"') q = !q; else if (ch === "," && !q) { c.push(v); v = ""; } else v += ch; } c.push(v); return c; });
    let [testa, ...dati] = righe;
    let via = -1;
    if (filtro) { via = testa.findIndex((_, k) => dati.some((r) => r[k] === filtro)); if (via >= 0) dati = dati.filter((r) => r[via] === filtro); }
    const iGeo = testa.findIndex((h) => /^(geo|paese|country)$/i.test(h)), iT = testa.findIndex((h) => /^(time|anno|periodo|year)$/i.test(h));
    if (iGeo >= 0 && dati.some((r) => /^(IT|Italia)$/.test(r[iGeo]))) dati = dati.filter((r) => /^(IT|Italia)$/.test(r[iGeo]));
    if (iT >= 0) dati = dati.sort((a, b) => String(a[iT]).localeCompare(String(b[iT]))).slice(-12);
    else dati = dati.slice(0, 12);
    const tieni = testa.map((_, k) => k).filter((k) => k !== via && !/^(flag|freq|verificata_il)$/i.test(testa[k]) && (dati.length < 2 || new Set(dati.map((r) => r[k])).size > 1 || k === iGeo || k === iT || /^(chi_la_produce|fonte|cifra|valore)$/i.test(testa[k])));
    const num = (v) => /^https?:\/\//.test(v) ? ext(v, "apri") : /^-?\d+(\.\d+)?$/.test(v) ? nf(+v, Math.abs(+v) >= 100 || Number.isInteger(+v) && !String(v).includes(".") ? 0 : (String(v).split(".")[1] || "").length > 1 ? 2 : 1) : esc(v);
    return `<div class="tabella-scorre"><table class="tabella"><thead><tr>${tieni.map((k) => `<th>${esc(testa[k].replace(/_/g, " "))}</th>`).join("")}</tr></thead><tbody>${dati.map((r) => `<tr>${tieni.map((k) => `<td>${num(r[k] || "")}</td>`).join("")}</tr>`).join("")}</tbody></table></div>${iGeo >= 0 ? "" : ""}`;
  }
  const parereMetodo = () => `<details class="sezione"><summary>Come costruiamo il parere</summary><div class="testo-lettura"><p>Non c'è un'AI che scrive in diretta: la risposta mette insieme solo dati già pubblicati e controllati nel sito. Il confronto con i governi dal 1979 è quello di <a href="#/dati/governi">Governi a confronto</a>: serie ufficiali (Eurostat, Istat, OCSE), stessi indicatori per tutti, sempre misurati rispetto a Francia, Germania e Spagna, per togliere gli shock che colpiscono tutta l'Europa. Il «parere in breve» è la mediana delle posizioni: primo terzo, terzo centrale o ultimo terzo. Se un tema non ha indicatori misurati, non diamo un parere.</p></div></details>`;

  // ---------- Verifica le notizie ----------
  const GIUDIZI = {
    vero: ["favorevole", "circle-check", "Vero"], in_parte: ["attenzione", "contrast", "Vero in parte"], fuorviante: ["alto", "triangle-alert", "Fuorviante"],
    falso: ["critico", "circle-x", "Falso"], non_verificabile: ["neutro", "circle-help", "Non verificabile"], troppo_semplice: ["info", "split", "Troppo semplice"],
  };
  const chipGiudizio = (g) => chip(GIUDIZI[g] || ["", "circle-dashed", g]);
  // Calcolatore del bonus ristrutturazioni (conti in docs/calcolo-casa.js, regole nella scheda in notizie/notizie.yaml)
  function calcolatoreCasa(R) {
    const scelta = (id, etich, voci, aiuto = "") => `<label class="campo">${etich}<select id="${id}">${voci.map(([v, t, s]) => `<option value="${esc(String(v))}"${s ? " selected" : ""}>${esc(t)}</option>`).join("")}</select>${aiuto ? `<small>${aiuto}</small>` : ""}</label>`;
    return `<section class="sezione" aria-labelledby="cc-tit"><h2 id="cc-tit">Fai il conto per il tuo caso</h2>
      <p class="nota">Vale per il bonus ristrutturazioni, anche sulla tua quota di lavori del condominio. I dati del modulo restano sul tuo dispositivo.</p>
      <form class="busta-form cc-form" onsubmit="return false">
        <fieldset class="cc-chi"><legend>Qual è il tuo caso</legend>
          <p class="nota">«Mia» vuol dire che ne sei proprietario, anche solo in parte o come nudo proprietario, oppure che hai l'usufrutto o il diritto di abitarci. Devi averla già quando cominciano i lavori.</p>
          ${R.chi.map((c, i) => `<label><input type="radio" name="cc-chi" value="${esc(c.id)}"${i ? "" : " checked"}><span>${esc(c.testo)}</span></label>`).join("")}</fieldset>
        <div class="busta-campi">
        <label class="campo">Quanto paghi tu per i lavori, in euro<input type="text" inputmode="decimal" autocomplete="off" id="cc-spesa" value="40.000" aria-describedby="cc-spesa-a"><small id="cc-spesa-a">Per il condominio, solo la tua quota. Lavori dentro casa e lavori del condominio hanno limiti separati: fai due conti. Fai un conto anche per ogni casa.</small></label>
        ${scelta("cc-anno", "In che anno paghi", R.anni.map((a) => [a.anno, String(a.anno), a.anno === 2027]), "Per il condominio conta l'anno in cui l'amministratore fa il bonifico alla ditta.")}
        ${scelta("cc-reddito", "Il tuo reddito complessivo, prima delle tasse", R.redditi.map((r) => [r.id, r.testo]), "È nella dichiarazione dei redditi. Non contare la casa in cui abiti.")}
        <div id="cc-figli-box" hidden>${scelta("cc-figli", "Figli a carico", R.figli.map((t, i) => [i, t]))}</div>
        <label class="campo">Quanta IRPEF paghi in un anno, senza questo sconto<input type="text" inputmode="decimal" autocomplete="off" id="cc-irpef" placeholder="Facoltativo" aria-describedby="cc-irpef-a"><small id="cc-irpef-a">È la tassa sul reddito. Se non la sai, lascia vuoto. Serve a capire se riesci a usare tutto lo sconto. Non contare le tasse di Regione e Comune. Se sei nel regime forfettario e non hai altri redditi, scrivi 0.</small></label>
      </div></form>
      <div id="cc-esito" aria-live="polite"></div>
      <details class="leggi"><summary>Che cosa non è nel conto</summary><ul class="elenco-punti">
        <li>Se il lavoro è ammesso. Il conto parte dall'idea che lo sia e che tu abbia pagato con il bonifico speciale.</li>
        <li>Ecobonus, sismabonus, bonus mobili e gli altri sconti che usi già.</li>
        <li>Gli aiuti pubblici che hai già ricevuto per gli stessi lavori: vanno tolti dalla spesa. Se la casa è anche ufficio o negozio, conta solo metà della spesa.</li>
        <li>I cambi negli anni. Il conto usa per dieci anni lo stesso reddito, le stesse tasse e gli stessi figli a carico.</li></ul></details>
      <p class="nota">È una stima e non sostituisce un CAF o un commercialista. Fonti: ${R.fonti.map(([h, t]) => ext(h, t)).join("; ")}.</p></section>`;
  }
  function aggiornaCasa() {
    const n = ((D.notizie || {}).notizie || []).find((x) => x.calcolatore), R = n.calcolatore, E = $("#cc-esito");
    const spesa = CASA.leggi($("#cc-spesa").value), irpef = CASA.leggi($("#cc-irpef").value), reddito = $("#cc-reddito").value, anno = +$("#cc-anno").value, chi = $("input[name=cc-chi]:checked").value;
    $("#cc-figli-box").hidden = !R.redditi.find((r) => r.id === reddito).tetti;
    if (spesa === null || spesa === 0) { E.innerHTML = `<p class="nota">Scrivi quanto spendi.</p>`; return; }
    if (Number.isNaN(spesa) || Number.isNaN(irpef)) { E.innerHTML = `<div class="avviso">${icona("circle-help")}<p>Non capisco ${Number.isNaN(spesa) ? "la spesa" : "l'IRPEF"}. Scrivi solo la cifra, per esempio 40.000.</p></div>`; return; }
    if (chi === "nessuno") { E.innerHTML = `<div class="avviso">${icona("circle-help")}<p>Fuori da questi casi di solito lo sconto non spetta. Ci sono eccezioni: chiedi a un CAF o a un commercialista.</p></div>`; return; }
    if (spesa > 1e7) { E.innerHTML = `<div class="avviso">${icona("circle-help")}<p>La spesa sembra troppo alta. Controlla la cifra.</p></div>`; return; }
    const r = CASA.calcola(R, { anno, chi, spesa, reddito, figli: +$("#cc-figli").value, irpef });
    const riga = (t, v) => `<tr><td class="principale">${t}</td><td class="num" data-etichetta="Valore">${v}</td></tr>`;
    const note = [];
    if (spesa < 100) note.push(`Hai scritto ${eur0(spesa)}: è giusto? Per quarantamila euro scrivi 40.000.`);
    note.push(`Il limite di ${eur0(r.limite)} vale per la casa, non per la persona. Se pagate in più persone va diviso. Se continui lavori degli anni prima, conta anche quello che hai già speso.`);
    if (r.fuoriLimite > 0) note.push(`Il limite di spesa nel ${anno} è ${eur0(r.limite)}. Su ${eur0(r.fuoriLimite)} non hai sconto.`);
    if (r.tetto != null) note.push(r.quota > r.tetto
      ? `Con il tuo reddito puoi avere sconti su ${eur0(r.tetto)} di spese l'anno. La parte di ogni anno per i lavori sarebbe ${eur0(r.quota)}: quella in più non conta.`
      : `Con il tuo reddito puoi avere sconti su ${eur0(r.tetto)} di spese l'anno. I lavori ne occupano ${eur0(r.quota)}. Anche le altre spese con lo sconto entrano in quel limite, ma non quelle sanitarie, i lavori pagati fino al 2024 e i mutui fatti fino al 2024.`);
    if (r.persoAnno > 0.5) note.push(`Ogni anno perdi ${eur0(r.persoAnno)}, perché lo sconto è più alto delle tasse che paghi.`);
    else if (irpef == null) note.push(`Per usare tutto lo sconto devi pagare almeno ${eur0(r.sconto)} di IRPEF ogni anno. La parte che non usi si perde.`);
    if (r.totaleSenza != null) note.push(Math.round(r.totale) === Math.round(r.totaleSenza) ? "Senza la nuova legge avresti recuperato la stessa cifra." : `Senza la nuova legge avresti recuperato ${eur0(r.totaleSenza)}.`);
    if (anno > 2027) note.push("Sono le regole scritte oggi: un'altra legge può cambiarle.");
    const avv = R.anni.find((a) => a.anno === anno).avviso; if (avv) note.push(esc(avv));
    E.innerHTML = `<div class="card cc-esito"><p class="etichetta">Il risultato</p>
      <p class="risposta">Recuperi circa <strong>${eur0(r.totale)}</strong> in dieci anni: ${eur0(r.usato)} l'anno di tasse in meno.</p>
      <table class="tabella"><tbody>${riga("Spesa che hai scritto", eur0(spesa))}${riga("Spesa che conta", eur0(r.ammessa))}${riga("Percentuale", r.pct + "%")}${riga("Spesa divisa per dieci anni", eur0(r.quota))}${r.tetto != null && r.quota > r.tetto ? riga("Spesa che conta ogni anno, con il tuo reddito", eur0(r.quotaValida)) : ""}${riga("Sconto ogni anno", eur0(r.sconto))}${r.persoAnno > 0.5 ? riga("Sconto che riesci a usare", eur0(r.usato)) : ""}</tbody></table>
      <ul class="elenco-punti">${note.map((x) => `<li>${x}</li>`).join("")}</ul></div>`;
  }
  const linkNotizia = () => `${repo}/issues/new?template=notizia.yml`;
  function notizie(id) {
    const N = D.notizie || {}, L = N.notizie || [], M = N.metodo || {}, K = N.controllo || {}, KS = K.schede || {};
    const statoChip = (nid) => { const k = KS[nid] || {}; return k.stato === "da_riverificare" ? chip(["attenzione", "refresh-cw", "Da riverificare"]) : k.stato === "fonte_cambiata" ? chip(["attenzione", "file-diff", "Una fonte è cambiata"]) : ""; };
    const nomeV = (c) => ((D.valori || []).find((v) => v.id === c) || {}).nome || c;
    const fatto = (f) => `<li>${esc(f.testo)} ${f.tipo === "stima" ? badge("stima", f.fonte || "", f.link || "") : f.tipo === "verificare" || !f.fonte ? badge("verificare", f.fonte || "Da verificare su una fonte primaria", f.link || "") : badge("verificato", f.fonte || "", f.link || "")}</li>`;
    if (id) {
      const n = L.find((x) => x.id === id);
      if (!n) return nonTrovato("Questa notizia non è nel nostro elenco.");
      const sp = n.tipo === "spiegazione";
      return `
        <nav class="briciole" aria-label="Briciole di pane"><a href="#/notizie">Verifica le notizie</a><span aria-hidden="true">›</span><span aria-current="page">${sp ? "Spiegazione troppo semplice" : "Notizia"}</span></nav>
        <p class="etichetta sez-etichetta">${n.origine ? esc(n.origine) : sp ? "Si sente dire" : "Circola sui social"} · verificata il ${esc(dataBreve(n.data))}</p>
        <h1 class="nt-titolo">«${esc(n.titolo)}»</h1>
        <div class="verdetto"><p class="etichetta">Il nostro verdetto</p>
        <div class="chips">${chipGiudizio(n.giudizio)}${statoChip(n.id)}${n.tema ? `<span class="chip">${icona("tag")}${esc(n.tema)}</span>` : ""}</div>
        ${(KS[n.id] || {}).stato === "da_riverificare" ? `<div class="avviso">${icona("refresh-cw")}<p>Questa verifica ha più di tre mesi: la stiamo ricontrollando. Fino ad allora vale con i dati di quella data.</p></div>` : ""}
        ${(KS[n.id] || {}).stato === "fonte_cambiata" ? `<div class="avviso">${icona("file-diff")}<p>Una delle fonti ufficiali citate è cambiata dopo questa verifica: la stiamo ricontrollando. Fonte cambiata: ${(KS[n.id].fonti_cambiate || []).map((u) => `<a href="${esc(u)}" target="_blank" rel="noopener">${esc(u.split("/")[2])}</a>`).join(", ")}.</p></div>` : ""}
        ${n.avviso ? `<div class="avviso" style="margin:14px 0">${icona("calendar-clock")}<p>${esc(n.avviso)}</p></div>` : ""}<p class="risposta">${esc(n.in_breve)}</p></div>
        ${n.calcolatore && window.CASA ? calcolatoreCasa(n.calcolatore) : ""}
        ${(n.tabelle || []).map((t) => `<section class="sezione"><h2>${esc(t.titolo)}</h2><div class="tabella-box"><table class="tabella a-card"><thead><tr>${t.righe[0].map((c, j) => `<th scope="col"${j && !t.parole ? ' class="num"' : ""}>${esc(c)}</th>`).join("")}</tr></thead><tbody>${t.righe.slice(1).map((r) => `<tr>${r.map((c, j) => j ? `<td${t.parole ? "" : ' class="num"'} data-etichetta="${esc(t.righe[0][j])}">${esc(c)}</td>` : `<td class="principale">${esc(c)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>${t.fonte ? `<p class="nota">Fonte: ${t.link ? ext(t.link, t.fonte) : esc(t.fonte)}.</p>` : ""}</section>`).join("")}
        ${(n.di_vero || []).length ? `<section class="sezione" aria-labelledby="nt-vero"><h2 id="nt-vero">${sp ? "Che cosa c'è di vero" : "Che cosa è vero"}</h2><ul class="elenco-punti">${n.di_vero.map(fatto).join("")}</ul></section>` : ""}
        ${(n.fatti || []).length ? `<section class="sezione" aria-labelledby="nt-fatti"><h2 id="nt-fatti">${sp ? "Che cosa dicono i dati" : "I fatti, in ordine"}</h2><ul class="elenco-punti">${n.fatti.map(fatto).join("")}</ul></section>` : ""}
        ${(n.tabella || []).length ? `<section class="sezione" aria-labelledby="nt-tab"><h2 id="nt-tab">${esc(n.tabella_titolo || "I numeri")}</h2><div class="tabella-box"><table class="tabella"><thead><tr>${n.tabella[0].map((c) => `<th scope="col">${esc(c)}</th>`).join("")}</tr></thead><tbody>${n.tabella.slice(1).map((r) => `<tr>${r.map((c, j) => j ? `<td class="num">${esc(c)}</td>` : `<th scope="row">${esc(c)}</th>`).join("")}</tr>`).join("")}</tbody></table></div>${n.tabella_fonte ? `<p class="nota">Fonte: ${esc(n.tabella_fonte)}</p>` : ""}</section>` : ""}
        ${(n.cause || []).length ? `<section class="sezione" aria-labelledby="nt-cause"><h2 id="nt-cause">Le cause che gli studi indicano</h2><ul class="elenco-punti">${n.cause.map(fatto).join("")}</ul></section>` : ""}
        ${(n.manca || []).length ? `<section class="sezione" aria-labelledby="nt-manca"><h2 id="nt-manca">Che cosa manca per capire</h2><ul class="elenco-punti">${n.manca.map((x) => `<li>${esc(x)}</li>`).join("")}</ul></section>` : ""}
        ${(n.punti_di_vista || []).length ? `<section class="sezione" aria-labelledby="nt-pdv"><h2 id="nt-pdv">Da vari punti di vista</h2><p class="nota">Letture serie e diverse degli stessi fatti. Non diciamo quale è giusta: dipende dai valori che contano per te.</p><div class="nt-pdv">${n.punti_di_vista.map((p) => `<div class="card"><p class="etichetta">${esc(p.chi)}</p><p>${esc(p.testo)}</p></div>`).join("")}</div></section>` : ""}
        ${(n.valori || []).length || (n.proposte || []).length ? `<section class="sezione" aria-labelledby="nt-noi"><h2 id="nt-noi">I valori in gioco e che cosa propone GovernAI</h2>
          ${(n.valori || []).length ? `<p>Valori della Carta che la questione tocca: ${n.valori.map((v) => `<a href="#/metodo/carta">${esc(nomeV(v))}</a>`).join(", ")}.</p>` : ""}
          ${(n.proposte || []).length ? `<ul class="elenco">${n.proposte.map((pid) => { const p = proposta(pid); return p ? `<li><a href="#/programma/${esc(pid)}">${esc(pid)} · ${nomeP(p)}</a></li>` : ""; }).join("")}</ul>` : ""}</section>` : ""}
        ${(n.domande || []).length ? `<section class="sezione" aria-labelledby="nt-dom"><h2 id="nt-dom">Domande per pensarci da solo</h2><ul class="elenco-punti">${n.domande.map((x) => `<li>${esc(x)}</li>`).join("")}</ul></section>` : ""}
        ${(n.da_verificare || []).length ? `<div class="avviso sezione"><div class="avviso-titolo">${icona("circle-help")}Ancora da verificare</div><ul class="elenco">${n.da_verificare.map((x) => `<li>${esc(x)}</li>`).join("")}</ul></div>` : ""}
        ${(n.fonti || []).length ? `<section class="sezione" aria-labelledby="nt-fonti"><h2 id="nt-fonti">Fonti</h2><ul class="elenco">${n.fonti.map(([h, t]) => `<li><a href="${esc(h)}" target="_blank" rel="noopener">${esc(t)}<span class="vh"> (si apre in una nuova scheda)</span></a></li>`).join("")}</ul></section>` : ""}
        <div class="avviso info sezione"><div class="avviso-titolo">${icona("pencil")}Hai trovato un errore?</div><p>Se un dato è sbagliato o superato, segnalalo con una fonte: correggiamo e scriviamo la data della correzione in questa pagina.</p><p><a class="btn s" href="${esc(linkNotizia())}" target="_blank" rel="noopener">${icona("send")}Segnala<span class="vh"> (si apre GitHub in una nuova scheda)</span></a></p></div>
        ${(n.correzioni || []).length ? `<p class="nota">Correzioni: ${n.correzioni.map((c) => esc(c)).join(" · ")}</p>` : ""}
        ${KS[n.id] ? `<p class="nota">${icona("calendar-clock")}Controllata ogni giorno: se una fonte ufficiale citata cambia, la scheda torna «in verifica». Prossima riverifica completa entro il ${esc(dataBreve(KS[n.id].riverifica))}.</p>` : ""}
        <nav class="lezione-nav" aria-label="Notizie"><a class="btn" href="#/notizie">${icona("arrow-left")}Tutte le notizie</a>${(((D.temi || {}).temi) || []).filter((t) => (t.notizie || []).includes(n.id)).map((t) => `<a class="btn" href="#/temi/${esc(t.id)}">${icona(t.icona || "tag")}Il tema: ${esc(t.titolo)}</a>`).join("")}</nav>`;
    }
    const gruppo = (tipo, tit, idh, ic) => { const x = L.filter((n) => (n.tipo || "notizia") === tipo); return x.length ? `<section class="sezione" aria-labelledby="${idh}"><h2 id="${idh}">${tit} <small>${x.length}</small></h2>
      <ul class="nt-lista">${x.map((n) => `<li><a class="card" href="#/notizie/${esc(n.id)}"><span class="nt-ic">${icona(ic)}</span><span><strong>«${esc(n.titolo)}»</strong><span class="chips">${chipGiudizio(n.giudizio)}${statoChip(n.id)}</span><span class="nota">${esc(n.in_breve)}</span></span></a></li>`).join("")}</ul></section>` : ""; };
    return `
      <p class="etichetta sez-etichetta">Verifica le notizie</p>
      <h1>Vero, falso o troppo semplice?</h1>
      <p class="risposta">${esc(N.introduzione || "")}</p>
      ${(M.domande || []).length ? `<section class="sezione" aria-labelledby="nt-check"><h2 id="nt-check">Prima di condividere: ${M.domande.length} domande</h2><ol class="tv-passi">${M.domande.map(([t, d], i) => `<li><span class="ph-n" aria-hidden="true">${i + 1}</span><span><strong>${esc(t)}</strong><span class="nota">${esc(d)}</span></span></li>`).join("")}</ol></section>` : ""}
      ${gruppo("notizia", "Notizie verificate", "nt-notizie", "newspaper")}
      ${gruppo("spiegazione", "Spiegazioni troppo semplici", "nt-spieg", "split")}
      ${(K.bozze || []).length ? `<section class="sezione" aria-labelledby="nt-inverifica"><h2 id="nt-inverifica">In verifica <small>${K.bozze.length}</small></h2><p class="nota">L'AI ha preparato la verifica con le fonti e un secondo controllo indipendente. Il giudizio esce quando una persona del progetto la approva.</p><ul class="elenco-punti">${K.bozze.map((b) => `<li><strong>«${esc(b.titolo)}»</strong> <span class="nota">${b.aggiorna ? "riverifica" : "nuova"} · dal ${esc(dataBreve(b.data))}</span></li>`).join("")}</ul></section>` : ""}
      ${(N.altrove || []).some((v) => v.tipo === "verifica") || (N.collegamenti || []).length ? `<section class="sezione" aria-labelledby="nt-altrove"><h2 id="nt-altrove">Verificate di recente da altri</h2><p class="nota">Le ultime verifiche di siti che aderiscono al codice internazionale dei fact-checker, aggiornate ogni mattina. Riportiamo solo il titolo e il link: il giudizio è loro.</p>
        <ul class="elenco">${(N.altrove || []).filter((v) => v.tipo === "verifica").slice(0, 8).map((v) => `<li><a href="${esc(v.link)}" target="_blank" rel="noopener">${esc(v.titolo)}<span class="vh"> (si apre in una nuova scheda)</span></a> <span class="nota">${esc(v.fonte)} · ${esc(dataBreve(v.data))}</span></li>`).join("")}</ul>
        ${(N.collegamenti || []).length ? `<p class="nota">Altri siti di verifica: ${N.collegamenti.map(([h, t]) => `<a href="${esc(h)}" target="_blank" rel="noopener">${esc(t)}</a>`).join(" · ")}.</p>` : ""}</section>` : ""}
      ${(M.scala || []).length ? `<section class="sezione" aria-labelledby="nt-scala"><h2 id="nt-scala">Come giudichiamo</h2><ul class="elenco-punti nt-scala">${M.scala.map((s) => `<li>${chipGiudizio(s.id)} ${esc(s.spiega)}</li>`).join("")}</ul>
        <h3>Come resta aggiornata</h3><ul class="elenco-punti"><li>Ogni mattina un controllo automatico guarda se le fonti ufficiali citate sono cambiate e raccoglie le verifiche recenti di altri siti.</li><li>Ogni scheda si ricontrolla almeno ogni tre mesi; se una fonte cambia, torna subito «da riverificare».</li><li>Ogni giorno l'AI prepara al massimo due verifiche, nuove o riverificate, con un secondo controllo indipendente. Le richieste delle persone hanno la precedenza.</li><li>Nessun giudizio esce senza l'approvazione di una persona del progetto.</li></ul>
        ${(M.regole || []).length ? `<h3>Le nostre regole</h3><ul class="elenco-punti">${M.regole.map((r) => `<li>${esc(r)}</li>`).join("")}</ul>` : ""}</section>` : ""}
      <div class="avviso sezione"><div class="avviso-titolo">${icona("message-circle-question")}Hai visto una notizia che vuoi far verificare?</div><p>Mandacela con il link o il testo del post. Entra nella coda del governo ombra: se una persona del progetto la approva, la verifichiamo con fonti ufficiali e la pubblichiamo qui. Serve qualche giorno: non diamo verdetti automatici.</p><p><a class="btn s" href="${esc(linkNotizia())}" target="_blank" rel="noopener">${icona("send")}Proponi una notizia<span class="vh"> (si apre GitHub in una nuova scheda)</span></a></p></div>`;
  }
  function rispostaQuiz(b) {
    const li = b.closest(".quiz-domanda"); if (!li || li.dataset.fatta) return;
    li.dataset.fatta = "1";
    const giusta = b.hasAttribute("data-giusta");
    li.querySelectorAll(".quiz-opz").forEach((x) => { x.disabled = true; if (x.hasAttribute("data-giusta")) x.classList.add("giusta"); });
    if (!giusta) b.classList.add("sbagliata");
    const sp = li.querySelector(".quiz-spiega"); sp.hidden = false;
    sp.innerHTML = `<strong>${giusta ? "Giusto." : "Non proprio."}</strong> ${esc(sp.dataset.spiega)}`;
    const ol = li.closest(".quiz"), tutte = ol.querySelectorAll(".quiz-domanda"), fatte = ol.querySelectorAll(".quiz-domanda[data-fatta]");
    if (tutte.length === fatte.length) {
      segnaFatta(ol.dataset.lezione);
      const giuste = [...tutte].filter((x) => !x.querySelector(".sbagliata")).length;
      $("#quiz-esito").innerHTML = `${icona("circle-check")}Lezione fatta: ${giuste} rispost${giuste === 1 ? "a giusta" : "e giuste"} su ${tutte.length}.${giuste < tutte.length ? " Rileggi le spiegazioni delle altre." : ""}`;
    }
    icone();
  }

  // ---------- Tavolo delle decisioni (design/06_imparare_e_decidere.md, § 3) ----------
  const TV_VAR = { ...NOME_V, NULLA: "Non fare nulla" };
  const TV_GIUR = { compatibile: "compatibile", condizionato: "compatibile con condizioni", richiede_notifica: "serve una notifica all'UE o un'intesa con le Regioni", incompatibile: "incompatibile", non_verificato: "non ancora verificata" };
  const TV_GRUPPI = [["territori", "map-pin", "Tra territori"], ["redditi", "wallet", "Tra redditi"], ["gruppi", "users", "Tra gruppi di persone"]];
  const tvVar = (v) => TV_VAR[v] || v;
  function tvNumero(d) {
    const v = +d.valore;
    if (d.unita === "quota") return `${nf(v * 100, 0)}%`;
    if (d.unita === "%") return `${nf(v, 1)}%`;
    if (d.unita === "euro") return `${nf(v, 0)} euro`;
    return `${nf(v, Number.isInteger(v) ? 0 : 1)}${d.unita && d.unita !== "domande" && d.unita !== "studenti" ? " " + esc(d.unita) : ""}`;
  }
  const tvBollino = (stato, titolo, testo) => `<li class="bollino b-${stato}">${icona(stato === "ok" ? "circle-check" : stato === "avviso" ? "triangle-alert" : "info")}<span><strong>${titolo}</strong> ${testo}</span></li>`;
  function tvSens(s) {
    const nome = esc(nomeValore(s.valore)), cambi = Object.entries(s.diventa).map(([p, v]) => `${esc(p)} ${esc(tvVar(v).toLowerCase())}`).join(", ");
    const quanto = s.fattore > 1 ? `pesa ${nf(s.fattore, s.fattore % 1 ? 1 : 0)} volte ciascuno degli altri valori` : s.fattore === 0 ? "non conta per niente" : `pesa ${s.fattore === 0.5 ? "la metà" : "un quarto"} degli altri`;
    return `Se <strong>${nome}</strong> ${quanto}, il calcolo sceglie: ${cambi}.`;
  }
  const TV_CHIAVE = "governai-tavolo-pesi";
  function tvPesiSalvati() { try { const x = JSON.parse(localStorage.getItem(TV_CHIAVE) || "null"); return x && Array.isArray(x.su) ? x : { su: [], giu: [] }; } catch (e) { return { su: [], giu: [] }; } }
  function tvSalvaPesi(x) { try { localStorage.setItem(TV_CHIAVE, JSON.stringify(x)); } catch (e) { /* memoria non disponibile: il tavolo funziona lo stesso */ } }
  // stessa scala dei «tre passi» del simulatore: i valori scelti pesano 90, quello che conta meno 10, gli altri 40
  const tvPesi = (x) => x.manuale ? D.valori.map((v) => +(x.manuale[v.id] ?? 50)) : D.valori.map((v) => !x.su.length && !x.giu.length ? 1 : x.su.includes(v.id) ? 90 : x.giu.includes(v.id) ? 10 : 40);
  function tvOttimo(E, pesi) {
    const props = Object.keys(E.valori.programma), V = E.valori, s = pesi.reduce((a, b) => a + b, 0) || 1;
    const u = props.map((p) => E.opzioni[p].per_valore.reduce((a, x, k) => a + x * pesi[k] / s, 0));
    let best = null;
    const giro = (j, costo, val, prem, scelta) => {
      if (costo > V.budget + 1e-6) return;
      if (j === props.length) { const tot = val + prem; if (!best || tot > best.tot + 1e-12) best = { tot, val, costo, scelta: [...scelta] }; return; }
      const o = E.opzioni[props[j]];
      o.versioni.forEach((v) => { scelta.push(v.variante); giro(j + 1, costo + v.costo, val + v.intensita * u[j], prem + (o.classe === "robusta" && (v.variante === "PIENA" || v.variante === "ESSENZIALE") ? 10 : 0), scelta); scelta.pop(); });
    };
    giro(0, 0, 0, 0, []);
    const prog = props.reduce((a, p, j) => a + (E.opzioni[p].versioni.find((v) => v.variante === V.programma[p]) || { intensita: 0 }).intensita * u[j], 0);
    return { versioni: Object.fromEntries(props.map((p, j) => [p, best.scelta[j]])), beneficio: best.val, costo: best.costo, beneficio_programma: prog };
  }
  function tvAggiorna() {
    const box = $("#tv-tuoi"); if (!box) return;
    const id = box.dataset.problema, E = (((D.tavolo || {}).esito || {}).problemi || {})[id]; if (!E) return;
    const x = tvPesiSalvati(), w = tvPesi(x);
    D.valori.forEach((v, k) => { const c = $("#tvw-" + v.id); if (c) { c.value = x.manuale ? w[k] : !x.su.length && !x.giu.length ? 50 : w[k]; $("#tvwv-" + v.id).textContent = c.value; } });
    $$(".tv-valore").forEach((b) => { const su = b.dataset.tvPasso === "su"; b.setAttribute("aria-pressed", String((su ? x.su : x.giu).includes(b.dataset.valore))); b.disabled = !su && x.su.includes(b.dataset.valore); });
    const r = tvOttimo(E, tvPesi(x)), V = E.valori, props = Object.keys(V.programma);
    props.forEach((p) => { const c = $(`[data-tv-tuoi="${p}"]`); if (c) { c.textContent = tvVar(r.versioni[p]); c.classList.toggle("tv-diverso", r.versioni[p] !== V.programma[p]); } });
    const diff = props.filter((p) => r.versioni[p] !== V.programma[p]);
    const nomi = (a) => a.map((v) => nomeValore(v)).join(", ");
    const quali = x.manuale ? "Con i pesi che hai regolato" : x.su.length || x.giu.length ? `Con i tuoi pesi (conta di più: ${nomi(x.su) || "—"}${x.giu.length ? `; conta meno: ${nomi(x.giu)}` : ""})` : "Con pesi uguali";
    box.innerHTML = `<p><strong>${quali}</strong>, a parità di spesa e con le regole della Carta, il calcolo sceglierebbe: ${props.filter((p) => r.versioni[p] !== "NULLA").map((p) => `${esc(p)} ${esc(tvVar(r.versioni[p]).toLowerCase())}`).join(", ")}.</p>
      <p>${diff.length ? `Rispetto al programma cambia ${diff.map((p) => `<strong>${esc(p)}</strong> (${esc(tvVar(V.programma[p]).toLowerCase())} → ${esc(tvVar(r.versioni[p]).toLowerCase())})`).join(", ")}. Il programma tiene la sua scelta per le ragioni scritte al passo 5: è una deroga dichiarata, non un errore nascosto.` : "È la stessa scelta del programma."}${(x.su.length || x.giu.length || x.manuale) && props.every((p) => r.versioni[p] === E.valori.carta.migliore_pesi_uguali[p]) ? " Il calcolo sceglie come con pesi uguali: la scelta è solida. Per cambiarla un valore deve pesare molto più degli altri: prova i cursori." : ""} <span class="nota">Beneficio con i tuoi pesi: ${nf(r.beneficio, 2)} contro ${nf(r.beneficio_programma, 2)} del programma.</span></p>`;
  }
  function tvScarica(id, conPesi) {
    const T = D.tavolo || {}, E = ((T.esito || {}).problemi || {})[id]; let testo = (T.schede || {})[id] || "";
    if (conPesi && E) {
      const x = tvPesiSalvati(), r = tvOttimo(E, tvPesi(x)), V = E.valori;
      testo += `\n## Con i tuoi pesi\n\n*Calcolata nel tuo browser il ${dataBreve(new Date().toISOString())}. Non è la decisione del programma.*\n\n- Conta di più: ${x.su.map(nomeValore).join(", ") || "nessun valore in particolare"}${x.giu.length ? `\n- Conta meno: ${x.giu.map(nomeValore).join(", ")}` : ""}\n- Il calcolo sceglierebbe: ${Object.keys(r.versioni).filter((p) => r.versioni[p] !== "NULLA").map((p) => `${p} ${tvVar(r.versioni[p]).toLowerCase()}`).join(", ")}\n- Rispetto al programma cambia: ${Object.keys(r.versioni).filter((p) => r.versioni[p] !== V.programma[p]).join(", ") || "niente"}\n`;
    }
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([testo], { type: "text/markdown;charset=utf-8" }));
    a.download = `scheda-decisione-${id}${conPesi ? "-tuoi-pesi" : ""}.md`;
    document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500);
  }
  function tavolo(id) {
    const T = D.tavolo || {}, C = T.catalogo || {}, P = C.problemi || [], ES = (T.esito || {}).problemi || {};
    if (!id) {
      const pronti = P.filter((p) => p.stato === "pronto"), arrivo = P.filter((p) => p.stato !== "pronto");
      return `
        <p class="etichetta sez-etichetta">Tavolo delle decisioni</p>
        <h1>Decidere su un problema</h1>
        <p class="risposta">${esc(C.introduzione || "")}</p>
        <ol class="tv-passi">${[["Il problema", "Chi colpisce, dove, da quando"], ["I dati", "Con la fonte, tra territori, redditi e gruppi"], ["Le opzioni", "Le proposte e le loro versioni, compreso non fare nulla"], ["I criteri", "Nell'ordine della Carta: linee rosse, regole, conti, nucleo, valori"], ["Il confronto", "Una tabella con i controlli di coerenza"], ["La scheda di decisione", "Gli otto punti della decisione, da scaricare"], ["Il seguito", "Una previsione scritta, controllata con i dati"]].map(([t, d], i) => `<li><span class="ph-n" aria-hidden="true">${i + 1}</span><span><strong>${t}</strong><span class="nota">${d}</span></span></li>`).join("")}</ol>
        <section class="sezione" aria-labelledby="tv-pronti"><h2 id="tv-pronti">Problemi sul tavolo</h2>
          <ul class="porte-grandi tv-pronti">${pronti.map((p) => `<li><a class="card porta" href="#/decidi/${esc(p.id)}">${icona("scale")}<span><strong>${esc(p.titolo)}</strong><span class="nota">${esc(p.domanda)}</span></span></a></li>`).join("")}</ul></section>
        <section class="sezione" aria-labelledby="tv-arrivo"><h2 id="tv-arrivo">In preparazione <small>${arrivo.length} problemi</small></h2>
          <p class="nota">Entrano sul tavolo quando i loro dati, le opzioni e i controlli sono pronti. Intanto puoi leggere le proposte collegate.</p>
          <ul class="tv-catalogo">${arrivo.map((p) => `<li class="card"><strong>${esc(p.titolo)}</strong><span class="nota">${esc(p.domanda)}</span><span class="nota">Proposte: ${(p.proposte || []).map((x) => `<a href="${linkP(x)}">${esc(x)}</a>`).join(", ")}</span></li>`).join("")}</ul></section>
        <div class="avviso info"><div class="avviso-titolo">${icona("message-circle-question")}Il tuo problema non c'è?</div><p>Puoi proporlo: la domanda entra nella coda del governo ombra e, se una persona del progetto la approva, si studia con il metodo di sempre e il problema entra nel catalogo. Non diamo risposte automatiche non controllate.</p><p><a class="btn s" href="${esc(linkTavolo())}" target="_blank" rel="noopener">${icona("send")}Proponi un problema<span class="vh"> (si apre GitHub in una nuova scheda)</span></a> <a href="#/partecipa">Altri modi per partecipare</a></p></div>`;
    }
    const pb = P.find((p) => p.id === id), E = ES[id];
    if (!pb || pb.stato !== "pronto" || !E) return nonTrovato("Questo problema non è ancora sul tavolo.");
    const V = E.valori, K = V.carta, SV = V.solo_valori, props = pb.opzioni.map((o) => o.proposta);
    const prop = (pid) => D.proposte.find((p) => p.id === pid) || { id: pid, titolo: pid };
    const sc = scenario(RIF_ID) || {};
    // bollini di coerenza
    const dati = [["principale", pb.dati.principale], ...(pb.dati.altri || []).map((d, i) => [`altri.${i}`, d])];
    const datiKo = dati.filter(([k]) => (E.dati[k] || {}).esito !== "ok");
    const obKo = E.obiettivi.filter((o) => o.esito !== "ok");
    const contiAvv = E.conti.coperture_legate.filter((c) => c.avviso);
    const daNotif = props.filter((p) => ["richiede_notifica", "incompatibile"].includes(E.opzioni[p].giuridico.esito));
    const sensMin = [...K.sensibilita].filter((s) => s.fattore > 1).sort((a, b) => a.fattore - b.fattore)[0];
    const bollini = [
      tvBollino(datiKo.length ? "avviso" : "ok", "Dati.", datiKo.length ? `${datiKo.length} numeri su ${dati.length} non coincidono con la serie: ${datiKo.map(([k]) => esc(E.dati[k].messaggio)).join(" ")}` : `Tutti i ${dati.length} numeri coincidono con la serie citata e sono gli ultimi disponibili.`),
      tvBollino(!E.obiettivi.length ? "info" : obKo.length ? "avviso" : "ok", "Obiettivi.", !E.obiettivi.length ? "Nessun obiettivo collegato." : obKo.length ? obKo.map((o) => esc(o.messaggio)).join(" ") : `La base ${E.obiettivi.length === 1 ? "dell'obiettivo collegato coincide" : "degli obiettivi collegati coincide"} con il dato della serie.`),
      tvBollino(K.coincide ? "ok" : "avviso", "Valori.", K.coincide ? "Con pesi uguali e le regole della Carta, la scelta del programma è anche quella che dà più beneficio con la stessa spesa." : "Deroga dichiarata: con la stessa spesa, pesi uguali e le regole della Carta, il calcolo sceglierebbe un'altra combinazione. Il perché è più sotto, al passo 5."),
      tvBollino(contiAvv.length ? "avviso" : "ok", "Conti.", `Le versioni scelte costano ${nf(V.budget, 2)} mld l'anno e stanno nel programma intermedio, che si paga senza deficit.${contiAvv.length ? " " + contiAvv.map((c) => esc(c.avviso)).join(" ") : ""}`),
      tvBollino(E.regole.linee_rosse.length || E.regole.non_verificate.length ? "avviso" : daNotif.length ? "info" : "ok", "Regole.", `${E.regole.linee_rosse.length ? `Linee rosse: ${E.regole.linee_rosse.map(esc).join(", ")}.` : "Nessuna linea rossa."} ${E.regole.non_verificate.length ? `Controllo giuridico mancante per ${E.regole.non_verificate.map(esc).join(", ")}.` : `Tutte le proposte hanno il controllo giuridico${daNotif.length ? `; ${daNotif.length} chiedono una notifica all'UE o un'intesa con le Regioni` : ""}.`}`),
      tvBollino(K.vince_programma >= 0.5 ? "ok" : "avviso", "Solidità.", `La combinazione del programma è la migliore nel ${nf(K.vince_programma * 100, 0)}% di ${nf(T.esito.generato_con.n, 0)} combinazioni di pesi tra i valori.`),
      tvBollino("info", "Sensibilità.", sensMin ? tvSens(sensMin) : "Nessun valore da solo, fino a 10 volte il peso degli altri, cambia la scelta."),
    ];
    // passo 2: dati
    const cardDato = (k, d, grande) => { const e = E.dati[k] || {}; return `<div class="card tv-dato${grande ? " tv-dato-grande" : ""}"><p class="tv-num">${tvNumero(d)}</p><p>${esc(d.testo)}</p><p class="nota"><span class="etichetta-tipo t-${d.tipo === "Fatto" ? "fatto" : "stima"}">${esc(d.tipo)}</span> ${esc(d.periodo)} · ${esc(d.fonte)} · <code>${esc(d.serie.replace("dati/serie/", ""))}</code> ${e.esito === "ok" ? `<span class="tv-ok">${icona("circle-check")}coincide con la serie</span>` : `<span class="tv-ko">${icona("triangle-alert")}${esc(e.messaggio || "da controllare")}</span>`}</p></div>`; };
    // passo 3: opzioni
    const opzione = (o) => {
      const p = prop(o.proposta), Eo = E.opzioni[o.proposta];
      return `<details class="card richiudibile tv-opzione"><summary><span><span class="codice">${esc(p.id)}</span> <strong>${nomeP(p, true)}</strong> ${p.classe === "robusta" ? chipClasse("robusta") : ""}<span class="nota tv-parte">Sul problema: ${esc(o.parte)}</span></span><span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo">
        <p class="nota">Contiene anche: ${esc(o.resto)}${o.serve_anche ? ` ${esc(o.serve_anche)}` : ""}</p>
        <ul class="tv-versioni">${Eo.versioni.map((v) => { const pv = (p.varianti || []).find((x) => x.variante === v.variante); return `<li${v.variante === Eo.nel_programma ? ' class="tv-scelta"' : ""}><strong>${esc(tvVar(v.variante))}</strong> · ${v.variante === "NULLA" ? "0 mld" : `${nf(v.costo, 2)} mld l'anno`}${v.variante === Eo.nel_programma ? " · <em>nel programma</em>" : ""}<span class="nota">${v.variante === "NULLA" ? "Si lascia tutto com'è oggi." : esc(pv ? pv.descrizione : "")}</span></li>`; }).join("")}</ul>
        <p><a href="${linkP(p.id)}">Scheda completa della proposta ${icona("arrow-right")}</a></p></div></details>`;
    };
    // passo 5: confronto
    const lenti = (pid) => { const L = ((D.lenti || {}).proposte || {})[pid] || {}; const g = Object.values(L).map((x) => x && x.giudizio).filter(Boolean); const f = g.filter((x) => x === "favorevole").length, c = g.filter((x) => x === "contraria").length; return `${f} ${f === 1 ? "favorevole" : "favorevoli"}, ${c} ${c === 1 ? "contraria" : "contrarie"}`; };
    const righe = props.map((pid) => {
      const Eo = E.opzioni[pid], piena = Eo.versioni[0], pv = V.programma[pid], kv = K.migliore_pesi_uguali[pid], sv = SV.migliore_pesi_uguali[pid];
      const acc = piena.beneficio_valutatori.map((x) => nf(x, 2)).join(" · ");
      return `<tr><td data-etichetta="Proposta"><a href="${linkP(pid)}">${esc(pid)}</a> <span class="nota">${proposta(pid) ? nomeP(proposta(pid), true) : esc(pid)}</span></td>
        <td data-etichetta="Nel programma"><strong>${esc(tvVar(pv))}</strong></td>
        <td data-etichetta="Carta, pesi uguali"${kv !== pv ? ' class="tv-diverso"' : ""}>${esc(tvVar(kv))}</td>
        <td data-etichetta="Solo valori"${sv !== pv ? ' class="tv-diverso"' : ""}>${esc(tvVar(sv))}</td>
        <td data-etichetta="Con i tuoi pesi" data-tv-tuoi="${esc(pid)}">${esc(tvVar(kv))}</td>
        <td class="num" data-etichetta="Beneficio per mld">${piena.per_mld != null ? nf(piena.per_mld, 2) : "—"}</td>
        <td data-etichetta="Valutatori A · B · C">${acc}</td>
        <td class="num" data-etichetta="Solidità">${nf((K.frequenze[pid][pv] || 0) * 100, 0)}%</td>
        <td data-etichetta="Regole">${esc(TV_GIUR[Eo.giuridico.esito] || Eo.giuridico.esito)}</td>
        <td data-etichetta="Scuole economiche">${lenti(pid)}</td></tr>`;
    }).join("");
    const diff = props.filter((p) => K.migliore_pesi_uguali[p] !== V.programma[p]);
    const elencoV = (m) => props.filter((p) => m[p] !== "NULLA").map((p) => `${esc(p)} ${esc(tvVar(m[p]).toLowerCase())}`).join(", ") || "nessuna";
    return `
      <nav class="briciole" aria-label="Briciole di pane"><a href="#/decidi">Tavolo delle decisioni</a><span aria-hidden="true">›</span><span aria-current="page">${esc(pb.titolo)}</span></nav>
      <p class="etichetta sez-etichetta">Un problema sul tavolo</p>
      <h1>${esc(pb.titolo)}</h1>
      <p class="risposta">${esc(pb.frase)}</p>
      <section class="card tv-bollini" aria-labelledby="tv-b"><h2 id="tv-b" class="tv-h">Controlli di coerenza</h2><p class="nota">Calcolati da uno script ripetibile (<code>sistema/tavolo.py</code>), senza l'AI.</p><ul class="bollini">${bollini.join("")}</ul></section>

      <section class="sezione" aria-labelledby="tv-1"><h2 id="tv-1"><span class="passo">1</span>Il problema</h2>
        <dl class="tv-chi"><dt>Chi colpisce</dt><dd>${esc(pb.chi)}</dd><dt>Dove</dt><dd>${esc(pb.dove)}</dd><dt>Da quando</dt><dd>${esc(pb.da_quando)}</dd></dl></section>

      <section class="sezione" aria-labelledby="tv-2"><h2 id="tv-2"><span class="passo">2</span>I dati</h2>
        ${cardDato("principale", pb.dati.principale, true)}
        <div class="tv-gruppi">${TV_GRUPPI.map(([g, ic, t]) => { const xs = dati.filter(([k, d]) => d.gruppo === g); return xs.length ? `<div><h3>${icona(ic)}${t}</h3>${xs.map(([k, d]) => cardDato(k, d)).join("")}</div>` : ""; }).join("")}</div>
        <div class="avviso"><div class="avviso-titolo">${icona("circle-help")}Che cosa non sappiamo</div><ul class="elenco-punti">${(pb.non_sappiamo || []).map((x) => `<li>${esc(x)}</li>`).join("")}</ul></div>
        ${E.obiettivi.length ? `<p class="nota">Obiettivo collegato: ${E.obiettivi.map((o) => `${esc(o.nome || o.id)} (base ${nf(o.base, 1)}, ${esc(o.periodo)}; obiettivo a 5 anni ${nf(o.obiettivo_5a, 1)})`).join("; ")}.</p>` : ""}</section>

      <section class="sezione" aria-labelledby="tv-3"><h2 id="tv-3"><span class="passo">3</span>Le opzioni</h2>
        <p>Sei proposte del programma rispondono al problema, ognuna con le sue versioni. Per ognuna c'è anche <strong>non fare nulla</strong>. In tutto le combinazioni possibili sono ${nf(V.combinazioni, 0)}.</p>
        ${pb.opzioni.map(opzione).join("")}
        <h3>Strade scartate</h3>
        <ul class="elenco-punti">${(pb.scartate || []).map((s) => `<li><strong>${esc(s.titolo)}</strong>. ${esc(s.motivo)} <span class="nota">(${s.chi === "persona" ? "scelta di una persona" : "valutazione dell'analisi"})</span></li>`).join("")}</ul></section>

      <section class="sezione" aria-labelledby="tv-4"><h2 id="tv-4"><span class="passo">4</span>I criteri, nell'ordine della Carta</h2>
        <ol class="tv-criteri">
          <li><strong>Linee rosse.</strong> ${E.regole.linee_rosse.length ? `Superate da ${E.regole.linee_rosse.map(esc).join(", ")}: escluse.` : "Nessuna proposta le supera."}</li>
          <li><strong>Costituzione e regole europee.</strong> ${props.map((p) => `${esc(p)}: ${esc(TV_GIUR[E.opzioni[p].giuridico.esito] || "")}`).join("; ")}.</li>
          <li><strong>Conti senza deficit.</strong> Si confrontano solo combinazioni che costano al massimo quanto quella del programma: ${nf(V.budget, 2)} mld l'anno. Il programma intermedio nel suo insieme spende ${nf(sc.spesa, 2)} mld e si paga senza deficit.${contiAvv.length ? ` <span class="tv-ko">${icona("triangle-alert")}${contiAvv.map((c) => esc(c.avviso)).join(" ")}</span>` : ""}</li>
          <li><strong>Prima le proposte più solide.</strong> Le proposte che convengono con quasi ogni peso tra i valori (${V.nucleo.map(esc).join(", ")}) vanno finanziate prima, almeno in versione ridotta, come fa il calcolo del programma.</li>
          <li><strong>Poi i valori.</strong> Il beneficio di una versione è il punteggio della proposta sui 10 valori, dato da tre valutatori AI indipendenti, moltiplicato per la dose della versione. Si guarda con pesi uguali e con ${nf(T.esito.generato_con.n, 0)} combinazioni di pesi diverse.</li>
        </ol></section>

      <section class="sezione" aria-labelledby="tv-5"><h2 id="tv-5"><span class="passo">5</span>Il confronto</h2>
        <div class="card tv-pesi"><h3>${icona("sliders-horizontal")}Prova con i tuoi pesi</h3>
          <p class="nota">I punteggi dei valutatori non cambiano: cambi solo quanto conta ogni valore. La scelta resta salvata solo in questo browser.</p>
          <fieldset class="passi-valori"><legend><span class="passo">1</span>Quali valori contano di più per te? Scegline fino a tre.</legend>
            <div class="scelte-valori">${D.valori.map((v) => `<button type="button" class="scelta-valore tv-valore" data-tv-passo="su" data-valore="${v.id}" aria-pressed="false">${esc(v.nome)}</button>`).join("")}</div></fieldset>
          <fieldset class="passi-valori"><legend><span class="passo">2</span>Ce n'è uno che per te conta meno? Facoltativo.</legend>
            <div class="scelte-valori">${D.valori.map((v) => `<button type="button" class="scelta-valore tv-valore" data-tv-passo="giu" data-valore="${v.id}" aria-pressed="false">${esc(v.nome)}</button>`).join("")}</div></fieldset>
          <details class="richiudibile"><summary>Regola tu i pesi, uno per uno<span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo">
            ${D.valori.map((v) => `<div class="cursore"><label for="tvw-${v.id}">${esc(v.nome)} <output id="tvwv-${v.id}" for="tvw-${v.id}"></output></label><input type="range" id="tvw-${v.id}" data-tv-peso="${v.id}" min="0" max="100" value="50"></div>`).join("")}
          </div></details>
          <div id="tv-tuoi" class="tv-tuoi" data-problema="${esc(id)}" aria-live="polite"></div>
          <button type="button" class="btn terziario s" data-tv-azzera>Torna ai pesi uguali</button>
        </div>
        <div class="tabella-scorre"><table class="tabella a-card tv-tab"><thead><tr><th>Proposta</th><th>Nel programma</th><th>Carta, pesi uguali</th><th>Solo valori</th><th>Con i tuoi pesi</th><th class="num">Beneficio per mld</th><th>Valutatori A · B · C</th><th class="num">Solidità</th><th>Regole</th><th>Scuole economiche</th></tr></thead><tbody>${righe}</tbody></table></div>
        <p class="nota"><strong>Carta, pesi uguali</strong>: la combinazione con più beneficio a parità di spesa, dopo aver messo prima le proposte più solide. <strong>Solo valori</strong>: la stessa cosa senza questa precedenza. <strong>Con i tuoi pesi</strong>: come «Carta», ma con i pesi scelti sopra. <strong>Beneficio per mld</strong> e <strong>valutatori</strong>: per la versione piena; se i tre numeri sono vicini, i valutatori sono d'accordo. <strong>Solidità</strong>: in quante combinazioni di pesi resta migliore la versione del programma. In giallo dove il calcolo sceglie diversamente dal programma.</p>
        <div class="card tv-perche">
          <h3>${icona("scale")}Che cosa sceglie il programma, e perché</h3>
          <p><strong>Nel programma:</strong> ${elencoV(V.programma)}. Costo: ${nf(V.budget, 2)} mld l'anno.</p>
          <p><strong>Con la stessa spesa, il calcolo con le regole della Carta e pesi uguali sceglierebbe:</strong> ${elencoV(K.migliore_pesi_uguali)}. Costo: ${nf(K.costo_migliore, 2)} mld.</p>
          ${diff.length ? `<p>La differenza riguarda ${diff.map(esc).join(", ")}. È una <strong>deroga dichiarata</strong>: il programma non è stato deciso problema per problema, ma sul bilancio intero e con scelte fatte da una persona, scritte qui sotto. Il calcolo serve a renderle visibili, non a nasconderle.</p>` : `<p>Il calcolo e il programma coincidono.</p>`}
          <h4>Le scelte di una persona</h4>
          <ul class="elenco-punti">${(pb.scelte_persona || []).map((s) => `<li><span class="nota">${dataBreve(s.data)}</span> ${esc(s.testo)}</li>`).join("")}</ul>
          <h4>Che cosa cambierebbe la scelta</h4>
          <ul class="elenco-punti">${K.sensibilita.length ? K.sensibilita.map((s) => `<li>${tvSens(s)}</li>`).join("") : "<li>Nessun valore da solo, fino a 10 volte il peso degli altri.</li>"}</ul>
          <h4>Con più soldi</h4>
          <ul class="elenco-punti">${K.piu_soldi.map((x) => `<li><strong>+${nf(x.extra, 2)} mld</strong>: ${elencoV(x.versioni)} <span class="nota">(proposte del nucleo almeno in versione ridotta: ${x.nucleo_almeno_essenziale} su ${V.nucleo.length})</span></li>`).join("")}</ul>
          <h4>Chi ha fatto che cosa</h4>
          <ul class="elenco-punti"><li><strong>La macchina</strong> ha controllato i numeri con le serie e calcolato confronto, solidità e sensibilità, senza l'AI.</li><li><strong>Tre valutatori AI</strong>, distinti dagli agenti che scrivono le proposte, hanno dato i punteggi sui valori; un agente AI ha fatto il controllo giuridico. Non sono persone, ed è un limite dichiarato.</li><li><strong>Una persona</strong>, chi guida il progetto, ha fatto le scelte politiche elencate sopra.</li></ul>
        </div></section>

      <section class="sezione" aria-labelledby="tv-6"><h2 id="tv-6"><span class="passo">6</span>La scheda di decisione</h2>
        <p>Gli otto punti della decisione, scritti in automatico con i pesi del programma e registrati nella <a href="#/controlli/integrita">catena di integrità</a>.</p>
        <div class="azioni"><button type="button" class="btn primario" data-tv-scarica="${esc(id)}">${icona("download")}Scarica la scheda</button><button type="button" class="btn" data-tv-scarica="${esc(id)}" data-tv-pesi>${icona("download")}Scarica con i tuoi pesi</button></div>
        <details class="card richiudibile"><summary>Leggi la scheda qui<span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo md">${md((T.schede || {})[id] || "")}</div></details></section>
      ${pb.previsione && E.previsione ? (() => { const pv = pb.previsione, ep = E.previsione, stato = { in_attesa: "In attesa del dato", rispettata: "Rispettata", mancata: "Mancata" }[ep.esito];
        return `<section class="sezione" aria-labelledby="tv-7"><h2 id="tv-7"><span class="passo">7</span>Il seguito</h2>
        <div class="card tv-previsione"><p class="etichetta">Previsione · ${esc(stato)}</p><p class="tv-prev-testo">${esc(pv.testo)}</p>
          <dl class="tv-chi"><dt>Probabilità</dt><dd>${nf(pv.probabilita * 100, 0)}%</dd><dt>Condizionata a</dt><dd>${esc(pv.condizionata_a)}</dd><dt>Ultimo dato</dt><dd>${nf(ep.ultimo_valore, 0)} (${esc(ep.ultimo_periodo.replace("-", "/"))})${ep.base_coincide ? "" : " · la base non coincide con la serie"}</dd><dt>Primo controllo</dt><dd>${dataBreve(pv.primo_controllo)}; poi a ogni aggiornamento della serie</dd><dt>Chi l'ha scritta</dt><dd>${esc(pv.autore)}</dd></dl>
          <h4>Perché questa soglia</h4><ul class="elenco-punti">${(pv.perche || []).map((x) => `<li>${esc(x)}</li>`).join("")}</ul>
          <p class="nota">Ipotesi da verificare: ${esc(pv.ipotesi_da_verificare || "")}</p>
          <p class="nota">Come si controlla: lo script confronta la soglia con la serie <code>${esc(pv.serie.replace("dati/serie/", ""))}</code> appena esce il dato del ${esc(pv.periodo.replace("-", "/"))}. Se la previsione manca, il problema torna sul tavolo per un riesame. Il punteggio di Brier misura quanto era buona: 0 perfetta, 0,25 come tirare a caso.${ep.brier != null ? ` Punteggio: ${nf(ep.brier, 3)}.` : ""}</p></div></section>`; })() : ""}
      <p class="nota">Limite dichiarato: i punteggi dei valutatori riguardano la proposta intera, non solo la parte sulla casa. Per questo il confronto va letto insieme alla colonna «Sul problema» delle opzioni.</p>
      ${window.Comunita ? window.Comunita.sezione("problema:" + pb.id, "Discussione della comunità su questo problema") : ""}`;
  }

  // ---------- Partecipa ----------
  function partecipa(id) {
    const A = D.analisi || [];
    const sel = A.find((x) => x.id === id);
    const nuovoFile = (cartella, nome, testo) => `${repo}/new/main/${cartella}?filename=${encodeURIComponent(OGGI + "-" + nome + ".md")}&value=${encodeURIComponent(testo)}`;
    if (sel) return `<nav class="briciole" aria-label="Briciole di pane"><a href="#/partecipa">Partecipa</a><span aria-hidden="true">›</span><span aria-current="page">Analisi</span></nav><div class="md documento card">${md(sel.testo)}</div>`;
    return `<h1>Partecipa</h1>
      <p class="risposta">GovernAI è un progetto aperto a scopo sociale. Il modo principale per partecipare è la <a href="#/comunita">comunità su invito</a>: si discutono le proposte, si prendono appunti, si confrontano idee con le altre persone e con l'AI. Chi ha un account GitHub può anche proporre analisi e segnalare errori direttamente nel repository.</p>
      <div class="card comunita-porta sezione"><p>${icona("messages-square")} <strong>Comunità:</strong> aperta a ogni cittadino curioso, su invito, con regole pubbliche e moderazione registrata.</p><div class="azioni"><a class="btn primario s" href="#/comunita">Vai alla comunità</a><a class="btn s" href="#/comunita/richiedi">Chiedi un invito</a></div></div>
      <h2 class="sezione">Con un account GitHub</h2>
      <div class="griglia g3-d">
        <div class="card"><h2 style="font-size:20px">${icona("lightbulb")} Proponi un'idea</h2><p>Descrivi un problema o una proposta. GovernAI risponde con una diagnosi e tre opzioni, valutate sui valori della Carta con costi e coperture.</p><a class="btn primario" href="${repo}/issues/new?template=analisi.yml" target="_blank" rel="noopener">Proponi un'idea<span class="vh"> (si apre in una nuova scheda)</span></a></div>
        <div class="card"><h2 style="font-size:20px">${icona("message-circle-question")} Fai una domanda al Consiglio</h2><p>Il governo ombra si riunisce sulla tua domanda, con esperti, ministri e opposizione leale.</p><a class="btn" href="${esc(linkConsiglio())}" target="_blank" rel="noopener">Fai una domanda<span class="vh"> (si apre in una nuova scheda)</span></a></div>
        <div class="card"><h2 style="font-size:20px">${icona("flag")} Segnala un errore</h2><p>Un numero che non torna, una fonte sbagliata, un testo poco chiaro: ogni pagina ha il suo link per segnalarlo.</p><a class="btn" href="${repo}/issues/new" target="_blank" rel="noopener">Segnala un errore<span class="vh"> (si apre in una nuova scheda)</span></a></div>
      </div>
      <section class="sezione"><div class="sezione-testa"><h2>Richieste e analisi</h2></div>
        ${A.length ? `<ul class="risultati">${A.map((x) => `<li><a href="#/partecipa/${encodeURIComponent(x.id)}"><strong>${esc(x.titolo)}</strong><small>${dataBreve(x.id.slice(0, 10))}${x.issue ? " · richiesta n. " + esc(x.issue) : ""}</small></a></li>`).join("")}</ul>` : `<p class="nota">Nessuna analisi pubblicata ancora: la prima la avvii tu.</p>`}</section>
      <details class="richiudibile sezione" data-membri><summary>${icona("key-round")}Per i membri del progetto<span class="freccia">${icona("chevron-down")}</span></summary><div class="corpo">
        <p>I membri del progetto possono scrivere direttamente un file di richiesta, senza passare dall'approvazione.</p>
        <div class="azioni"><a class="btn s" href="${esc(nuovoFile("governo/richieste", "domanda", "# Titolo della domanda\n\n**Domanda:** \n\n**Perché ora:** \n\n**Vincoli o attenzioni:** \n\nMinistri: \n"))}" target="_blank" rel="noopener">Convoca il Consiglio<span class="vh"> (si apre in una nuova scheda)</span></a><a class="btn s" href="${esc(nuovoFile("analisi/richieste", "nuova-richiesta", "# Titolo del problema\n\n### Problema\n\n### Obiettivo\n\n### Area principale\n\n### Vincoli o attenzioni\n"))}" target="_blank" rel="noopener">Richiesta di analisi diretta<span class="vh"> (si apre in una nuova scheda)</span></a><a class="btn s" href="#/governo/decisioni">Chiedi un riesame</a></div></div></details>`;
  }

  // ---------- Cerca ----------
  let INDICE = null;
  function indiceRicerca() {
    if (INDICE) return INDICE;
    INDICE = [
      ...D.proposte.map((p) => ({ tipo: "Proposta", t: nomeT(p), s: `${p.id} · ${D.aree[p.area]}`, href: linkP(p.id), testo: (p.id + " " + p.titolo + " " + (p.semplice ? Object.values(p.semplice).join(" ") : "") + " " + D.aree[p.area] + " " + piano(p.scheda)).toLowerCase() })),
      ...(D.indicatori || []).map((i) => ({ tipo: "Indicatore", t: nomeInd(i), s: `${valoreInd(i)} · ${periodoBreve(i.periodo)}`, href: "#/dati", testo: (i.nome + " " + i.id).toLowerCase() })),
      ...VERBALI.map((v) => ({ tipo: "Seduta", t: v.titolo, s: dataBreve(v.data), href: linkSeduta(v.id), testo: (v.titolo + " " + titoloSedutaS(v.id) + " " + (v.domanda || "")).toLowerCase() })),
      ...SCADENZE.map((s) => ({ tipo: "Obbligo UE", t: s.breve, s: `${s.atto} · ${dataBreve(s.data)}`, href: "#/controlli/europa", testo: (s.titolo + " " + s.celex).toLowerCase() })),
      ...D.coperture.map((c) => ({ tipo: "Copertura", t: c.descrizione, s: c.misura_id, href: "#/programma/coperture", testo: (c.misura_id + " " + c.descrizione).toLowerCase() })),
      ...D.valori.map((v) => ({ tipo: "Valore", t: v.nome, s: v.id, href: `#/metodo/carta`, testo: (v.id + " " + v.nome + " " + v.definizione).toLowerCase() })),
    ];
    return INDICE;
  }
  function cerca(params) {
    return `<h1>Cerca</h1><form class="cerca-campo" role="search" onsubmit="return false"><label for="q" class="vh">Cerca in GovernAI</label><input id="q" type="search" value="${esc(params.get("q") || "")}" placeholder="Proposte, indicatori, sedute, direttive…" autocomplete="off"></form>
      <p class="nota" id="q-conta" role="status" aria-live="polite"></p><ul class="risultati" id="q-risultati"></ul>`;
  }
  function aggiornaRicerca() {
    const q = $("#q").value.trim().toLowerCase();
    history.replaceState(null, "", "#/cerca" + (q ? "?q=" + encodeURIComponent(q) : ""));
    if (q.length < 2) { $("#q-risultati").innerHTML = ""; $("#q-conta").textContent = "Scrivi almeno due lettere."; return; }
    const parole = q.split(/\s+/);
    const r = indiceRicerca().filter((x) => parole.every((p) => x.testo.includes(p))).slice(0, 40);
    $("#q-conta").textContent = !r.length ? "Nessun risultato." : r.length === 1 ? "1 risultato" : `${r.length}${r.length === 40 ? "+" : ""} risultati`;
    $("#q-risultati").innerHTML = r.map((x) => `<li><a href="${x.href}"><span class="etichetta">${esc(x.tipo)}</span><strong>${esc(x.t)}</strong><small>${esc(x.s)}</small></a></li>`).join("");
  }

  function nonTrovato(msg) { return `<div class="vuoto">${icona("search-x")}<h1 style="font-size:28px;margin-top:12px">Pagina non trovata</h1><p>${esc(msg)}</p><a class="btn primario" href="#/">Torna a Oggi</a></div>`; }

  // ---------- instradamento ----------
  const VECCHI = { racconto: "/", cruscotto: "/dati", programma: "/programma", governo: "/governo", valori: "/programma/valori", obiettivi: "/dati/obiettivi", analisi: "/partecipa", coperture: "/programma/coperture", bollettini: "/dati/diario", integrita: "/controlli/integrita", metodo: "/metodo" };
  function vista() {
    const vecchio = location.hash.match(/^#([a-z]+)$/);
    if (vecchio && VECCHI[vecchio[1]]) { history.replaceState(null, "", "#" + VECCHI[vecchio[1]]); }
    const [percorso, query] = (location.hash.slice(1) || "/").split("?");
    const parti = percorso.split("/").filter(Boolean).map(decodeURIComponent);
    const params = new URLSearchParams(query || "");
    const [a, b, c] = parti;
    let html, titolo;
    if (!a) { html = home(); titolo = "Oggi"; }
    else if (a === "programma") {
      if (b && /^\d{2}-[PC]\d+$/.test(b)) { html = schedaProposta(b); titolo = proposta(b) ? nomeT(proposta(b)) : "Proposta"; }
      else if (b === "coperture") { html = coperture(); titolo = "Come si paga"; }
      else if (b === "valori") { html = simulatore(); titolo = "I tuoi valori"; }
      else if (b === "proponi") { html = proponi(params); titolo = "Proponi un programma"; }
      else if (b === "strategia") { html = strategia(); titolo = "Strategia oceano blu"; }
      else if (b === "ai") { html = aiPagina(); titolo = "L'AI come chiave per l'Italia"; }
      else if (b === "scuole") { html = scuoleEconomiche(params); titolo = "Le scuole economiche"; }
      else if (b === "risparmi") { html = risparmiPagina(); titolo = "Dove lo Stato può risparmiare"; }
      else if (b === "chi-paga") { html = chiPaga(params); titolo = "Chi paga davvero"; }
      else if (b === "tasse") { html = tassePagina(params); titolo = "Quanto resta in tasca"; }
      else if (b === "confronti") { html = confronti(params); titolo = "Confronti"; }
      else if (b === "sintesi") { html = sintesi(); titolo = "Le idee in sintesi"; }
      else if (b === "equita") { html = equita(); titolo = "Equità e linguaggio inclusivo"; }
      else if (b === "una-pagina") { html = unaPagina(params); titolo = "Il programma in una pagina"; }
      else if (b === "mappa") { html = `${schedeProgramma("mappa")}${mappaMinisteri(Object.keys(D.aree).map((k) => [k, D.aree[k], D.proposte.filter((p) => p.area === k).length]))}`; titolo = "La mappa dei ministeri"; }
      else if (b === "per-me") { html = perMe(params); titolo = "Che cosa cambia per me"; }
      else if (b === "busta-paga") { html = bustaPaga(params); titolo = "La tua busta paga con GovernAI"; }
      else if (b === "pronto") { html = prontoDomani(params); titolo = "Pronto domani"; }
      else { html = elenco(params); titolo = "Programma"; }
    } else if (a === "osservatorio") {
      html = osservatorio(b, params); titolo = b && b !== "metodo" ? tit((((D.osservatorio || {}).atti || []).find((x) => x.id === b) || {}).titolo || "Atto") : b === "metodo" ? "Il metodo dell'Osservatorio" : "Osservatorio sul governo di oggi";
    } else if (a === "governo") {
      if (b === "sedute" && c) { html = schedaSeduta(c); titolo = "Seduta " + del_(c); }
      else if (b === "decisioni") { html = decisioniInVigore(); titolo = "Esiti ancora validi"; }
      else if (b === "mandati") { html = mandatiVista(); titolo = "Mandati"; }
      else if (b === "credibilita") { html = credibilita(); titolo = "Credibilità"; }
      else if (b === "regolamento") { html = regolamento(); titolo = "Regolamento del Consiglio"; }
      else { html = governo(); titolo = "Governo ombra"; }
    } else if (a === "dati") {
      if (b === "allerte") { html = allerteVista(); titolo = "Allerte"; }
      else if (b === "obiettivi") { html = obiettiviVista(params); titolo = "Obiettivi e risultati"; }
      else if (b === "diario") { html = diario(c); titolo = "Diario quotidiano"; }
      else if (b === "storia") { html = storiaVista(params); titolo = "50 anni di scelte"; }
      else if (b === "governi") { html = governiVista(params); titolo = "Governi a confronto"; }
      else if (b === "sicurezza") { html = sicurezzaVista(params); titolo = "Reati e sicurezza"; }
      else if (b === "voti") { html = votiVista(params); titolo = "Voti alla Camera"; }
      else if (b === "comune") { html = comuneVista(); titolo = "Il tuo Comune"; }
      else if (b === "scenari") { html = scenariVista(); titolo = "Scenari 2027"; }
      else if (b === "pnrr") { html = pnrrVista(); titolo = "PNRR"; }
      else if (b === "ferrovie") { html = ferrovieVista(); titolo = "Lavorare con le ferrovie"; }
      else if (b === "infrastrutture") { html = infrastruttureVista(); titolo = "Infrastrutture"; }
      else if (b === "mantenute") { html = mantenuteVista(); titolo = "Promesse mantenute?"; }
      else if (b === "promesse") { html = promesseVista(params); titolo = "Promesse e voti"; }
      else if (b === "verifica") { html = verificaVista(params); titolo = "Verifica un confronto"; }
      else if (b === "fonti") { html = fontiVista(params); titolo = "Stato delle fonti"; }
      else if (b === "controllo") { html = controlloVista(); titolo = "Doppio controllo dei dati"; }
      else { html = datiVista(); titolo = "Dati"; }
    } else if (a === "controlli") {
      if (b === "europa") { html = europaVista(c, params); titolo = "Europa"; }
      else if (b === "integrita") { html = integritaVista(); titolo = "Integrità"; }
      else { html = costituzioneVista(b === "costituzione" ? c : null); titolo = "Costituzione"; }
    } else if (a === "metodo") {
      if (b === "carta") { html = carta(); titolo = "Carta dei valori"; }
      else if (b === "documenti") { html = documenti(c); titolo = DOCUMENTI[c] || "Documenti"; }
      else if (b === "glossario") { html = glossario(); titolo = "Glossario"; }
      else { html = metodo(); titolo = "Metodo"; }
    } else if (a === "decidi") { html = tavolo(b); titolo = b ? ((((D.tavolo || {}).catalogo || {}).problemi || []).find((p) => p.id === b) || {}).titolo || "Tavolo delle decisioni" : "Tavolo delle decisioni"; }
    else if (a === "impara") { html = impara(b); titolo = b ? tit(((((D.impara || {}).lezioni) || []).find((l) => l.id === b) || {}).titolo || "Lezione") : "Impara"; }
    else if (a === "parere") { html = parere(params); titolo = "Chiedi un parere sul governo di oggi"; }
    else if (a === "temi") { html = temi(b); titolo = b ? ((((D.temi || {}).temi) || []).find((t) => t.id === b) || {}).titolo || "Tema" : "Notizie e temi"; }
    else if (a === "notizie") { html = notizie(b); titolo = b ? tit("«" + ((((D.notizie || {}).notizie) || []).find((n) => n.id === b) || {}).titolo + "»") : "Verifica le notizie"; }
    else if (a === "partecipa") { html = partecipa(b); titolo = "Partecipa"; }
    else if (a === "comunita" && C) { html = C.vista(b, c); titolo = { entra: "Entra", invito: "Iscrizione", richiedi: "Chiedi un invito", profilo: "Profilo", moderazione: "Moderazione", registro: "Registro della moderazione", regole: "Regole della comunità" }[b] || "Comunità"; }
    else if (a === "cerca") { html = cerca(params); titolo = "Cerca"; }
    else { html = nonTrovato("L'indirizzo non corrisponde a nessuna pagina."); titolo = "Pagina non trovata"; }
    const voce = !a ? "oggi" : a;
    html += scaricaDati(fileDiPagina(a, b, params));
    main.innerHTML = html;
    if (["programma", "dati", "osservatorio", "governo", "controlli"].includes(a)) { segnaCodici(main); segnaTermini(main); }
    if (a === "impara" || a === "decidi" || a === "notizie" || a === "temi") segnaTermini(main);
    if (a === "decidi" && b) {
      $$("[data-tv-peso]", main).forEach((el) => el.addEventListener("input", () => {
        const x = tvPesiSalvati(); x.manuale = Object.fromEntries($$("[data-tv-peso]", main).map((c) => [c.dataset.tvPeso, +c.value])); x.su = []; x.giu = [];
        tvSalvaPesi(x); tvAggiorna();
      }));
      tvAggiorna();
    }
    if (C) C.monta(main);
    document.title = `${titolo} · GovernAI`;
    $$("[data-voce]").forEach((x) => { if (x.dataset.voce === voce) x.setAttribute("aria-current", "page"); else x.removeAttribute("aria-current"); });
    // comportamenti delle viste interattive
    if ($("#f-corpo")) { ["#f-cerca", "#f-tema", "#f-classe", "#f-incluse"].forEach((s) => $(s).addEventListener("input", aggiornaElenco)); aggiornaElenco(); }
    if ($("#c-corpo")) { const filtra = () => { const t = $("#c-cerca").value.toLowerCase(), f = $("#c-fondo").value, l = $("#c-livello").value; $$("#c-corpo tr").forEach((tr) => { tr.hidden = (t && !tr.dataset.testo.includes(t)) || (f && tr.dataset.fondo !== f) || (l && tr.dataset.livello !== l); }); }; ["#c-cerca", "#c-fondo", "#c-livello"].forEach((s) => $(s).addEventListener("input", filtra)); }
    if ($("#pp-app")) montaProponi();
    $$("details[open][data-csv]", main).forEach(caricaCsv);
    if ($("#parere-form")) $("#parere-form").addEventListener("submit", (e) => { e.preventDefault(); const v = $("#parere-q").value.trim(); location.hash = "#/parere" + (v ? "?q=" + encodeURIComponent(v) : ""); });
    if ($("#st-dec")) montaStoria();
    if ($("#vf-per")) montaVerifica();
    if ($("#pv-lista")) montaPV();
    if ($("#tx-citta")) $("#tx-citta").addEventListener("change", (e) => { location.hash = txLink({ c: e.target.value }); });
    if ($("#cm")) comuneAvvia(params);
    if ($("#fe-gare")) montaFerrovie();
    document.querySelectorAll("[data-pm]").forEach((b) => b.addEventListener("click", () => { const v = $("#pm-" + b.dataset.pm), h = v.querySelector("h3"); h.tabIndex = -1; v.scrollIntoView({ block: "start" }); h.focus({ preventScroll: true }); }));
    if ($("#pv-tema")) $("#pv-tema").addEventListener("change", (e) => { location.hash = "#/dati/promesse" + (e.target.value ? "?tema=" + e.target.value : ""); });
    if ($("#gv-sel")) $("#gv-sel").addEventListener("change", (e) => { const q = new URLSearchParams(location.hash.split("?")[1] || ""); q.set("g", e.target.value); location.hash = "#/dati/governi?" + q.toString(); });
    if ($("#classifica")) { $$("input[type=range]", main).forEach((el) => el.addEventListener("input", aggiornaClassifica)); aggiornaClassifica(); }
    if ($("#vc-elenco")) { ["#vc-cerca", "#vc-tipo"].forEach((s) => $(s).addEventListener("input", () => { vcQuanti = 10; aggiornaVoti(); })); $("#vc-altri").addEventListener("click", () => { vcQuanti += 10; aggiornaVoti(); }); aggiornaVoti(); }
    if ($("#q")) { $("#q").addEventListener("input", aggiornaRicerca); aggiornaRicerca(); $("#q").focus(); }
    if ($("#schema-scenario")) $("#schema-scenario").addEventListener("change", (e) => { location.hash = "#/programma/una-pagina" + (e.target.value === (D.schema || {}).scenario ? "" : "?scenario=" + e.target.value); });
    if ($("#cc-esito")) { $$(".cc-form input, .cc-form select", main).forEach((el) => el.addEventListener("input", aggiornaCasa)); aggiornaCasa(); }
    if ($("#bp-esito")) { $$(".busta-form input, .busta-form select", main).forEach((el) => el.addEventListener("input", aggiornaBusta)); aggiornaBusta(); }
    if ($("#fo-area")) $("#fo-area").addEventListener("change", (e) => { location.hash = "#/dati/fonti" + (e.target.value ? "?area=" + e.target.value : ""); });
    if ($("#o-tema")) $("#o-tema").addEventListener("change", (e) => { location.hash = "#/dati/obiettivi" + (e.target.value ? "?tema=" + e.target.value : ""); });
    if ($("#i-tema")) $("#i-tema").addEventListener("change", (e) => { location.hash = "#/controlli/europa/infrazioni" + (e.target.value ? "?tema=" + e.target.value : ""); });
    applicaLettura();
    icone();
    osservaIndice();
  }

  // ---------- versione semplice o completa ----------
  // Semplice: prima l'essenziale; le parti tecniche sono nascoste ma elencate in un riquadro, i dettagli sono chiusi.
  // Completa: tutte le parti visibili e i dettagli già aperti. La scelta vale per tutto il sito e resta su questo dispositivo.
  const PARTI_TECNICHE = [
    [/^#\/programma\/\d{2}-[PC]\d+/, "in-breve ragionamento valori lenti varianti controlli obiettivi governo testo"],
    [/^#\/osservatorio\/(?!metodo)./, "rischi giudizio governai"],
    [/^#\/governo\/sedute\/./, "deroghe obiezioni pareri ministri mandati"],
    [/^#\/controlli(\/costituzione)?$/, "gu-alti"],
    [/^#\/controlli\/integrita/, "anelli"],
  ];
  const lettura = () => document.documentElement.dataset.lettura === "completa" ? "completa" : "semplice";
  const idTecnici = () => { const r = PARTI_TECNICHE.find(([re]) => re.test(location.hash.split("?")[0])); return r ? r[1].split(" ") : []; };
  const dettagliTecnici = () => $$("details.richiudibile,details.nome-ufficiale,details.tx-dettaglio,details.leggi", main)
    .filter((d) => !d.dataset.csv && !d.dataset.sez && !d.hasAttribute("data-membri") && !d.querySelector("input,select,textarea,[data-csv]"));
  function applicaLettura() {
    const completa = lettura() === "completa", ids = idTecnici();
    const parti = ids.map((id) => document.getElementById(id)).filter(Boolean).map((x) => x.closest("section") || x);
    parti.forEach((x) => { x.hidden = !completa; });
    ids.forEach((id) => $$(`a[href="#${id}"]`, main).forEach((a) => { (a.closest("li") || a).hidden = !completa; }));
    const det = dettagliTecnici();
    det.forEach((d) => {
      if (completa && !d.open) { d.open = true; d.dataset.apertoDa = "lettura"; }
      else if (!completa && d.dataset.apertoDa === "lettura") { d.open = false; d.dataset.apertoDa = ""; }
    });
    let altre = $("#altre-parti");
    if (parti.length && !altre) {
      const nome = (x) => { const h = x.querySelector("h2"); return h ? [...h.childNodes].filter((n) => !/^(SMALL|SPAN)$/.test(n.nodeName)).map((n) => n.textContent).join("").trim() : ""; };
      parti[parti.length - 1].insertAdjacentHTML("afterend", `<section class="card sezione altre-parti" id="altre-parti"><h2>${icona("layers")}Per chi vuole approfondire</h2><p>Questa è la versione semplice. Nella versione completa trovi anche:</p><ul class="elenco-punti">${parti.map(nome).filter(Boolean).map((n) => `<li>${esc(n)}</li>`).join("")}</ul><button class="btn" type="button" data-lettura="completa">Mostra la versione completa</button></section>`);
      altre = $("#altre-parti");
    }
    if (altre) altre.hidden = completa;
    $$(".lettura [data-lettura]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.lettura === lettura())));
    $("#lettura-nota").textContent = parti.length || det.length ? "Versione:" : "Qui la versione è una sola:";
  }
  function cambiaLettura(v) {
    const daRiquadro = !!(document.activeElement && document.activeElement.closest("#altre-parti"));
    document.documentElement.dataset.lettura = v;
    try { localStorage.setItem("governai-lettura", v); } catch (err) { /* memoria non disponibile: vale per questa visita */ }
    INDICE = null; if ($("#q")) aggiornaRicerca();
    applicaLettura(); icone();
    if (!daRiquadro) return;
    const t = idTecnici().map((id) => document.getElementById(id)).find(Boolean);
    if (t) { const s = t.closest("section") || t; s.tabIndex = -1; s.focus({ preventScroll: true }); s.scrollIntoView({ block: "start" }); }
  }
  document.addEventListener("click", (e) => { const b = e.target.closest("button[data-lettura]"); if (b) cambiaLettura(b.dataset.lettura); });

  function icone() {
    if (!window.lucide) return;
    lucide.createIcons();
    const scuro = document.documentElement.dataset.tema ? document.documentElement.dataset.tema === "scuro" : matchMedia("(prefers-color-scheme: dark)").matches;
    $$(".tema").forEach((t) => { t.setAttribute("aria-label", scuro ? "Attiva il tema chiaro" : "Attiva il tema scuro"); t.innerHTML = icona(scuro ? "sun" : "moon"); });
    lucide.createIcons();
  }

  // contenuti richiusi: si generano solo all'apertura (i verbali superano le 300 mila battute)
  main.addEventListener("toggle", (e) => {
    const d = e.target;
    if (!(d instanceof HTMLDetailsElement) || !d.open) return;
    if (d.dataset.csv) { caricaCsv(d); return; }
    const corpo = $(":scope > .corpo", d);
    if (!corpo || corpo.dataset.pronto || !corpo.classList.contains("md")) return;
    if (d.dataset.md === "scheda") { const p = proposta(decodeURIComponent(location.hash.split(/[/?]/)[2] || "")); corpo.innerHTML = md((p.scheda || "").replace(/^## .*\n/, "")); }
    else if (d.dataset.mdTesto != null) corpo.innerHTML = md(d.dataset.mdTesto);
    else if (d.dataset.sez) { const v = VERBALI.find((x) => x.id === decodeURIComponent(location.hash.split("/")[3] || "")); const x = v[d.dataset.sez][+d.dataset.i];
      if (!x.testo) {
        corpo.innerHTML = `<p class="nota" role="status">Carico il testo…</p>`;
        v.testi = v.testi || fetch(`sedute/${encodeURIComponent(v.id)}.json`).then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); });
        v.testi.then((t) => { corpo.innerHTML = md(t[d.dataset.sez][+d.dataset.i]); corpo.dataset.pronto = "1"; icone(); })
          .catch(() => { v.testi = null; corpo.innerHTML = `<p>Non riusciamo a caricare il testo. Chiudi e riapri per riprovare, oppure leggi il ${ext(`${repo}/blob/main/governo/verbali/${encodeURIComponent(v.id)}.md`, "verbale completo")}.</p>`; icone(); });
        return;
      }
      corpo.innerHTML = md(x.testo); }
    corpo.dataset.pronto = "1";
  }, true);

  // popover delle fonti, filtri, azioni
  let pop = null;
  const chiudiPop = () => { if (pop) { pop._da.setAttribute("aria-expanded", "false"); pop.remove(); pop = null; } };
  document.addEventListener("click", (e) => {
    const td = e.target.closest("[data-def]");
    if (td) {
      e.preventDefault(); const gia = pop && pop._da === td; chiudiPop(); if (gia) return;
      pop = document.createElement("div"); pop._da = td; pop.className = "popover"; pop.setAttribute("role", "dialog"); pop.setAttribute("aria-label", "Che cosa vuol dire");
      pop.innerHTML = `<strong>${esc(td.dataset.termine)}</strong>${esc(td.dataset.def)}<br><a href="#/metodo/glossario">Tutto il glossario</a>`;
      document.body.appendChild(pop);
      const r = td.getBoundingClientRect(), w = Math.min(320, innerWidth - 32);
      pop.style.width = w + "px"; pop.style.left = Math.max(16, Math.min(r.left + scrollX, innerWidth - w - 16)) + "px"; pop.style.top = (r.bottom + scrollY + 6) + "px";
      td.setAttribute("aria-expanded", "true"); return;
    }
    const b = e.target.closest("[data-fonte]");
    if (b) {
      e.preventDefault(); const gia = pop && pop._da === b; chiudiPop(); if (gia) return;
      pop = document.createElement("div"); pop._da = b; pop.className = "popover"; pop.setAttribute("role", "dialog"); pop.setAttribute("aria-label", "Da dove viene questo numero");
      pop.innerHTML = `<strong>Da dove viene questo numero</strong>${esc(b.dataset.fonte)}${b.dataset.url ? `<br>${ext(b.dataset.url, "Apri la fonte")}` : ""}`;
      document.body.appendChild(pop);
      const r = b.getBoundingClientRect(), w = Math.min(320, innerWidth - 32);
      pop.style.width = w + "px"; pop.style.left = Math.max(16, Math.min(r.left + scrollX, innerWidth - w - 16)) + "px"; pop.style.top = (r.bottom + scrollY + 6) + "px";
      b.setAttribute("aria-expanded", "true"); icone(); return;
    }
    if (pop && !e.target.closest(".popover")) chiudiPop();
    const tvv = e.target.closest(".tv-valore");
    if (tvv) { const x = tvPesiSalvati(), k = tvv.dataset.tvPasso, id = tvv.dataset.valore; delete x.manuale;
      if (k === "su") { x.su = x.su.includes(id) ? x.su.filter((v) => v !== id) : [...x.su, id].slice(-3); x.giu = x.giu.filter((v) => !x.su.includes(v)); }
      else x.giu = x.giu.includes(id) ? [] : [id];
      tvSalvaPesi(x); tvAggiorna(); return; }
    if (e.target.closest("[data-tv-azzera]")) { tvSalvaPesi({ su: [], giu: [] }); tvAggiorna(); return; }
    const tvs = e.target.closest("[data-tv-scarica]");
    if (tvs) { tvScarica(tvs.dataset.tvScarica, tvs.hasAttribute("data-tv-pesi")); return; }
    const qz = e.target.closest(".quiz-opz");
    if (qz) { rispostaQuiz(qz); return; }
    if (e.target.closest("#ga-rel") && relClick(e)) return;
    const f = e.target.closest("[data-filtro]");
    if (f) {
      $$("[data-filtro]").forEach((x) => x.setAttribute("aria-pressed", x === f));
      const tutte = f.dataset.filtro === "tutte"; let n = 0;
      $$(".decisioni > li").forEach((li) => { const ok = tutte || li.dataset.esito === f.dataset.filtro; li.hidden = !ok || (tutte && li.hasAttribute("data-oltre") && !main.dataset.tutte); if (!li.hidden) n++; });
      const altre = $(".altre"); if (altre) altre.hidden = !tutte || !!main.dataset.tutte;
      $("#esito-filtro").textContent = `${n} decisioni mostrate`;
    }
    const s = e.target.closest("[data-scenario]");
    if (s) { const pr = new URLSearchParams(location.hash.split("?")[1] || ""); pr.set("scenario", s.dataset.scenario); if (s.dataset.scenario === RIF_ID) pr.delete("scenario"); location.hash = "#/programma" + (pr.toString() ? "?" + pr : ""); }
    const sv = e.target.closest(".scelta-valore");
    if (sv) {
      const gruppo = sv.closest("[data-passo]"), su = gruppo.dataset.passo === "su";
      const premuti = $$(".scelta-valore[aria-pressed=true]", gruppo);
      if (sv.getAttribute("aria-pressed") === "true") sv.setAttribute("aria-pressed", "false");
      else if (su && premuti.length >= 3) { $("#passi-esito").textContent = "Al massimo tre: togline uno prima di sceglierne un altro."; return; }
      else { if (!su) premuti.forEach((x) => x.setAttribute("aria-pressed", "false")); sv.setAttribute("aria-pressed", "true"); }
      applicaPassiValori(); return;
    }
    if (e.target.closest("[data-azione-valori=azzera]")) { $$(".scelta-valore").forEach((x) => x.setAttribute("aria-pressed", "false")); applicaPassiValori(); return; }
    const p = e.target.closest("[data-preset]");
    if (p) { D.valori.forEach((v) => { $("#w-" + v.id).value = p.dataset.preset === "uguali" ? 50 : v.id === p.dataset.preset ? 100 : 35; }); aggiornaClassifica(); }
    const a = e.target.closest("[data-azione]");
    if (!a) return;
    if (a.dataset.azione === "altre") { main.dataset.tutte = "1"; $$(".decisioni > li[data-oltre]").forEach((li) => li.hidden = false); a.closest(".altre").hidden = true; }
    if (a.dataset.azione === "tema") {
      e.preventDefault();
      const scuro = document.documentElement.dataset.tema ? document.documentElement.dataset.tema === "scuro" : matchMedia("(prefers-color-scheme: dark)").matches;
      document.documentElement.dataset.tema = scuro ? "chiaro" : "scuro";
      try { localStorage.setItem("governai-tema", document.documentElement.dataset.tema); } catch (err) { /* memoria non disponibile */ }
      icone();
    }
    if (a.dataset.azione === "copia") { try { navigator.clipboard.writeText(location.href); a.lastElementChild.textContent = "Link copiato"; } catch (err) { a.lastElementChild.textContent = location.href; } }
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && pop) { const b = pop._da; chiudiPop(); b.focus(); }
    if (e.key === "/" && !/input|textarea|select/i.test(document.activeElement.tagName) && !e.ctrlKey && !e.metaKey) { e.preventDefault(); location.hash = "#/cerca"; }
  });
  // ancore interne senza cambiare l'instradamento
  main.addEventListener("click", (e) => {
    const a = e.target.closest('a[href^="#"]:not([href^="#/"])');
    if (!a) return;
    e.preventDefault();
    const t = document.getElementById(a.getAttribute("href").slice(1));
    if (t && t.closest("[hidden]")) cambiaLettura("completa");
    if (t) { t.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }); t.setAttribute("tabindex", "-1"); t.focus({ preventScroll: true }); }
    const d = a.closest("details.indice-mobile"); if (d) d.open = false;
  });
  function osservaIndice() {
    const link = $$(".indice a[data-ancora]");
    if (!link.length || !("IntersectionObserver" in window)) return;
    const io = new IntersectionObserver((voci) => voci.forEach((v) => { if (v.isIntersecting) link.forEach((l) => l.classList.toggle("attivo", l.getAttribute("href") === "#" + v.target.id)); }), { rootMargin: "-90px 0px -65% 0px" });
    link.forEach((l) => { const t = document.getElementById(l.getAttribute("href").slice(1)); if (t) io.observe(t); });
  }

  $("#aggiornato").textContent = `Dati aggiornati al ${dataLunga(D.generato)}, ore ${String(D.generato).slice(11, 16)}.`;
  window.addEventListener("hashchange", () => { chiudiPop(); delete main.dataset.tutte; vista(); window.scrollTo(0, 0); if (!$("#q")) main.focus({ preventScroll: true }); });
  // marked, DOMPurify e Lucide arrivano dalla CDN: se sono lenti si ridisegna quando sono pronti
  window.addEventListener("load", () => { if (main.querySelector(".md:not(.corpo)")) vista(); else icone(); });
  vista();
})();
