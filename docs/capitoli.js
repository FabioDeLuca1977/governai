// Ricerca nei capitoli di spesa. Dati: capitoli.json, scritto da dati/script/10m_capitoli_di_spesa.py. Nessuna AI, nessun dato inviato.
const $ = (s) => document.querySelector(s), esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const ESEMPI = ["fondazioni", "festival", "consulenze", "affitti", "autovetture", "sport", "Libia"];
const VUOTE = new Set("a al alla alle ai agli con da dal dalla dei degli del della delle di e ed gli i il in la le lo nel nella per quanto quanti quanta sono soldi spesa spese spende stato su sul sulla un una".split(" "));
// Parole che nei documenti ufficiali si chiamano in un altro modo
const ANCHE = { affitto: ["fitto", "locazione"], affitti: ["fitto", "locazione"], multa: ["condanna", "sanzione"], multe: ["condanna", "sanzione"], migranti: ["immigrazione", "stranieri"], immigrati: ["immigrazione", "stranieri"],
  armi: ["armamento", "munizionamento"], giornali: ["editoria"], cavalli: ["ippico"], ippica: ["ippico"], scontrini: ["corrispettivi"], lotteria: ["lotterie"], stipendi: ["retribuzioni", "competenze"], bus: ["autobus"], treni: ["ferroviario"], auto: ["autovetture", "automezzi"], carceri: ["penitenziari"], asili: ["nido"] };
const sem = (s) => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
const radice = (w) => (w.length >= 5 ? w.replace(/[aeiou]$/, "") : w);
const reg = (w) => (/^\d+$/.test(w) ? `(?<![a-z0-9])${w}(?![a-z0-9])` : `(?<![a-z0-9])${radice(w)}${w.length >= 5 ? "[a-z]{0,2}" : ""}(?![a-z0-9])`);
const virgola = (n, d) => n.toLocaleString("it-IT", { minimumFractionDigits: 0, maximumFractionDigits: d, useGrouping: "always" });
function euro(v) {
  if (v >= 1e9) return virgola(v / 1e9, 1) + " miliardi";
  if (v >= 1e6) { const t = virgola(v / 1e6, 1); return t + (t === "1" ? " milione" : " milioni"); }
  return virgola(v, 0) + " euro";
}
let D = null, quante = 30, ultimi = [];

function cerca(q, min) {
  const parole = sem(q).replace(/\bauto blu\b/, "autovetture").split(/[^a-z0-9]+/).filter((w) => w && !VUOTE.has(w));
  const extra = [];
  const prove = parole.map((w) => { const a = ANCHE[w] || []; extra.push(...a); return new RegExp([w, ...a].map((x) => reg(sem(x))).join("|")); });
  if (!prove.length && min === "") return null;
  const si = (t) => prove.every((r) => r.test(t)), out = [];
  for (const r of D.righe) {
    if (min !== "" && r[0] !== +min) continue;
    if (si(r.n) || (prove.length === 1 && parole[0] === r[1])) out.push({ r, v: r[3] || 0, f: [] });
    else { const f = r[8].filter((x) => si(x.n)); if (f.length) out.push({ r, v: f.reduce((s, x) => s + x[1], 0), f }); }
  }
  out.sort((a, b) => b.v - a.v || (b.r[4] || 0) - (a.r[4] || 0));
  return { out, extra, prove };
}
function evidenzia(t, prove) {
  const n = sem(t); if (n.length !== t.length) return esc(t);
  const segni = [];
  for (const p of prove) for (const m of n.matchAll(new RegExp(p.source, "g"))) segni.push([m.index, m.index + m[0].length]);
  segni.sort((a, b) => a[0] - b[0]);
  let o = "", i = 0;
  for (const [a, b] of segni) if (a >= i) { o += esc(t.slice(i, a)) + "<mark>" + esc(t.slice(a, b)) + "</mark>"; i = b; }
  return o + esc(t.slice(i));
}
const pdf = (r) => (r[7] ? `<a class="off" href="${D.pdf[r[0]]}#page=${r[7]}" target="_blank" rel="noopener">Apri il documento ufficiale a pagina ${r[7]} (file grande)</a>` : "");
function scheda({ r, f }, prove) {
  const cifra = (t, v) => `<div><dt>${t}</dt><dd>${v}</dd></div>`;
  const dentro = f.length ? f : [];
  return `<article class="scheda"><h3>${evidenzia(r[2], prove)}</h3><p class="dove">Ministero: ${esc(D.ministeri[r[0]])} · voce numero ${esc(r[1])}${r[6] === null ? "" : ` · ${esc(D.missioni[r[6]])}`}</p>
  ${dentro.length ? `<p>Dentro questa voce:</p><ul class="dentro">${dentro.map((x) => `<li>${evidenzia(x[0], prove)}: <strong>${euro(x[1])}</strong> nel 2027</li>`).join("")}</ul>` : ""}
  <dl class="cifre">${cifra(dentro.length ? "Tutta la voce, previsti nel 2027" : "Previsti nel 2027", r[3] === null ? "la voce non c'è più" : euro(r[3]))}${r[4] === null ? cifra("Nel 2025", "voce nuova o non confrontabile") : cifra("Messi da parte nel 2025", euro(r[4])) + cifra("Pagati nel 2025", euro(r[5]))}</dl>
  ${!dentro.length && r[8].length ? `<details><summary>Che cosa c'è dentro (${r[8].length})</summary><ul class="dentro">${[...r[8]].sort((a, b) => b[1] - a[1]).map((x) => `<li>${esc(x[0])}: <strong>${euro(x[1])}</strong></li>`).join("")}</ul></details>` : ""}${pdf(r)}</article>`;
}
function mostra() {
  const q = $("#q").value.trim(), min = $("#min").value, e = cerca(q, min);
  history.replaceState(null, "", q || min !== "" ? "#q=" + encodeURIComponent(q) + (min !== "" ? "&m=" + min : "") : location.pathname);
  if (!e) { $("#esito").innerHTML = `<p id="conto">${virgola(D.righe.length, 0)} voci pronte</p><p>Scrivi una parola o scegli un ministero.</p>`; $("#lista").innerHTML = ""; $("#altre").hidden = true; return; }
  const n = e.out.length, tot = e.out.reduce((s, x) => s + x.v, 0);
  $("#esito").innerHTML = n ? `<p id="conto">${virgola(n, 0)} ${n === 1 ? "voce trovata" : "voci trovate"}: ${euro(tot)} nel 2027</p><p class="nota2">${e.extra.length ? `Ho cercato anche: ${e.extra.join(", ")}. ` : ""}Attenzione: una voce può contenere anche altre spese, quindi la somma è indicativa.</p>`
    : `<p id="conto">Nessuna voce con queste parole</p><p>Prova con una parola sola, o con un altro nome: i documenti ufficiali usano parole diverse da quelle di tutti i giorni.</p>`;
  $("#lista").innerHTML = e.out.slice(0, quante).map((x) => scheda(x, e.prove)).join("");
  $("#altre").hidden = n <= quante; $("#altre").textContent = `Mostra altre voci (ne restano ${virgola(n - quante, 0)})`;
}

// Le voci spiegate. Le cifre in grande vengono da capitoli.json; quelle nei testi le controlla sistema/prova_capitoli.js
const VOCI = [
  { id: "multe-ue", t: "Le multe europee", perche: "Paga un errore dello Stato", breve: "Paghiamo perché alcune regole europee non sono rispettate, soprattutto su discariche, rifiuti e fogne.",
    d: ["Nessuno riceve un servizio. I soldi vanno all'Unione europea.", "In parte: nel 2025 erano pronti 85 milioni e ne sono usciti 34,2. Gli altri non sono serviti quell'anno.", "No, anzi: si smette di pagare solo quando il problema è risolto. Delle 200 discariche fuori regola, all'inizio del 2025 ne restavano 16 da sistemare, secondo la Corte dei conti.", "Dal 2012. Fino all'inizio del 2025 l'Italia aveva pagato 1 miliardo e 92 milioni."],
    si: "La multa va pagata per forza: non pagarla costerebbe di più. Meglio tenere i soldi pronti.", no: "Con gli stessi soldi si potevano costruire prima i depuratori. E lo Stato fatica a farsi ridare i soldi da chi ha sbagliato.",
    f: [["Corte dei conti, delibera 3/2025 sulle multe europee", "https://www.corteconti.it/Download?id=2adf936a-30b4-4709-8b8e-02d33fe474f6"], ["Corte di giustizia UE, 27 marzo 2025, sulle fogne", "https://curia.europa.eu/jcms/upload/docs/application/pdf/2025-03/cp250040it.pdf"]] },
  { id: "processi-lenti", t: "I rimborsi per i processi troppo lunghi", perche: "Paga un ritardo dello Stato", breve: "Chi aspetta troppi anni una sentenza ha diritto a un rimborso. Lo prevede la legge Pinto.",
    d: ["Le persone che hanno avuto un processo troppo lungo. Solo nel 2025 sono state pagate 60.836 richieste arretrate.", "Quasi tutti quelli della Giustizia: 195,9 milioni su 221,2. Molto meno quelli dell'Economia: 16,5 su 60.", "Sì, sui pagamenti: il ministero vuole chiudere gli arretrati fino al 2023 entro il 2026. Ma questi soldi non rendono i processi più veloci.", "La legge è del 2001. La spesa è prevista anche nel 2028 e nel 2029."],
    si: "È un diritto di chi ha subito il ritardo. Pagare tardi fa crescere il conto, con altre cause e altre spese.", no: "È il prezzo di una giustizia lenta. Ogni euro speso qui è un euro in meno per avere più giudici e uffici che funzionano.",
    f: [["Ministero della Giustizia, risposta del 16 gennaio 2026", "https://www.giustizia.it/cmsresources/cms/documents/interrogazione_serracchiani_e_altri_risposta_16gen2026.pdf"]] },
  { id: "rimborsi-in-ritardo", t: "Gli interessi sulle tasse da restituire", perche: "Paga un ritardo dello Stato", breve: "Quando hai pagato troppe tasse e lo Stato te le ridà tardi, ti deve anche gli interessi.",
    d: ["Cittadini e imprese che aspettano un rimborso. Il documento non dice quanti sono.", "Sì, quasi tutti: 446,4 milioni su 447,6.", "Non abbiamo trovato un obiettivo ufficiale per ridurre questa spesa.", "È prevista ogni anno, con cifre quasi uguali, fino al 2029."],
    si: "È giusto: se il cittadino paga in ritardo versa gli interessi, quindi deve farlo anche lo Stato.", no: "Con rimborsi più veloci lo Stato pagherebbe meno interessi.", f: [] },
  { id: "strade-libia", t: "L'autostrada in Libia", perche: "Soldi fermi da anni", breve: "Nel 2008 l'Italia ha promesso di costruire opere in Libia. I soldi ci sono, i cantieri quasi no.",
    d: ["Prima di tutto chi vive in Libia, e le imprese italiane che faranno i lavori.", "Quasi per niente: nel 2025 erano pronti 89,9 milioni e ne sono usciti 0,6. Con gli anni passati, a fine 2025 erano fermi 735,6 milioni.", "Non ancora. Nel novembre 2025 è stato firmato un contratto da circa 700 milioni per un tratto di strada. A dicembre 2026, secondo Il Sole 24 Ore, i cantieri non erano aperti.", "La legge è del 2009 e vale fino al 2028. Nel 2014 una legge ha spostato una parte dei soldi degli anni fino al 2020 su cantieri in Italia."],
    si: "È un impegno preso con un trattato. Aiuta i rapporti con un Paese importante per l'energia e l'immigrazione, e dà lavoro a imprese italiane.", no: "Tanti soldi restano bloccati per anni, in un Paese diviso e poco sicuro, mentre in Italia mancano soldi per altre strade.",
    f: [["Legge 7 del 2009, che approva il trattato", "http://www.edizionieuropee.it/law/html/55/zn94_01_e63.html"], ["Parlamento, dossier sulla legge «sblocca cantieri» del 2014", "https://parlamento.it/show-doc?id=807569&leg=17&part=dossier_dossier1-sezione_sezione116&tipodoc=DOSSIER"], ["AGI, 10 novembre 2025, sul contratto", "https://www.agi.it/maeci/it/news/2025-11-10/libia-italia-tripoli-contratto-autostradale-pace-700-milioni-di-euro-34108909/"], ["Il Sole 24 Ore, sui cantieri (in inglese)", "https://en.ilsole24ore.com/art/the-libya-pace-motorway-becomes-a-geopolitical-weapon-AJi7F2pC"]] },
  { id: "lotteria-scontrini", t: "La lotteria degli scontrini", perche: "Risultato non chiaro", breve: "Premia chi paga con la carta, per combattere l'evasione. Ma partecipano sempre meno persone.",
    d: ["Sempre meno: nel 2021 gli scontrini in gioco erano 132 milioni, nel 2024 erano 25,3 milioni.", "Sì, tutti: 45 milioni.", "Non abbiamo trovato un dato ufficiale che dica se ha ridotto l'evasione. La Corte dei conti ha annunciato un controllo nel 2023: a marzo 2025 era ancora in corso.", "È partita nel 2021. I soldi sono gli stessi anche per il 2027, il 2028 e il 2029."],
    si: "Il problema è come funziona: è complicata e il premio arriva tardi. La legge di bilancio 2027 prova a rilanciarla con le vincite immediate.", no: "Costa sempre uguale anche se la usano in pochi. I pagamenti con la carta possono crescere anche senza.",
    f: [["Il Post, 17 marzo 2025", "https://www.ilpost.it/2025/03/17/lotteria-degli-scontrini-esiste-ancora/"], ["Sky TG24, 26 novembre 2026", "https://tg24.sky.it/economia/2026/11/26/lotteria-scontrini-premi-istantanei"], ["Agimeg, che riporta il testo della legge di bilancio 2027, commi 114 e 115", "https://www.agimeg.it/dossier-manovra-2027-dettagli-misure-sul-gioco-previste-nel-provvedimento/"]] },
  { id: "corse-cavalli", t: "Le corse dei cavalli", perche: "Risultato non chiaro", breve: "Lo Stato paga ippodromi, premi e controlli delle corse.",
    d: ["Chi lavora con i cavalli, chi gestisce gli ippodromi e chi segue le corse. Non abbiamo trovato un numero ufficiale e recente.", "Sì, quasi tutti: 155,8 milioni su 160,2.", "Non abbiamo trovato un controllo ufficiale recente sui risultati. Nel 2025 le scommesse sui cavalli in agenzia sono state 303,7 milioni.", "Il ministero dell'Agricoltura segue le corse dal 2012, quando è stata chiusa l'agenzia pubblica che se ne occupava."],
    si: "Dietro le corse ci sono allevamenti, posti di lavoro e una tradizione. E le scommesse portano tasse allo Stato.", no: "Si può chiedere che questo mondo lo paghi chi scommette, non tutti i cittadini.",
    f: [["Jamma, 15 gennaio 2026, sulle scommesse", "https://www.jamma.it/mercato/scommesse-ippiche-in-agenzia-nel-2025-raccolta-da-3037-milioni-milano-in-testa-345376"], ["Decreto-legge 95 del 2012, articolo 23-quater", "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2012-07-06;95~art23quater"]] },
  { id: "formula-1", t: "I Gran Premi di Formula 1", perche: "Risultato non chiaro", breve: "Il nome ufficiale parla dell'Emilia-Romagna, ma nel 2027 si corre solo a Monza.",
    d: ["Chi va alle gare, e alberghi e negozi della zona. A Monza nel 2026 ci sono state 403.666 presenze, secondo l'ACI.", "Sì, tutti: 10 milioni nel 2025.", "Non abbiamo trovato un calcolo ufficiale di quanto torna allo Stato.", "I soldi sono previsti ogni anno fino al 2032, per Monza e Imola insieme. Imola però non è nel calendario del 2027."],
    si: "Le gare portano turisti e fanno conoscere l'Italia nel mondo. Senza aiuti pubblici potrebbero andare in altri Paesi.", no: "È uno spettacolo che muove tantissimi soldi privati: può pagarsi da solo. E non è chiaro che cosa succede alla parte di Imola.",
    f: [["Ministero delle Infrastrutture, 19 maggio 2025", "https://mit.gov.it/comunicazione/news/formula-1-libera-ai-fondi-per-i-gran-premi-monza-e-imola"], ["ACI Sport, calendario 2027", "https://www.acisport.it/it/F1/notizie/2026/128198/%3Cp%3Esvelato-il-calendario-di-f1-del-2027:-il-gran-premio-d%27italia-dal-3-al-5-settembre-nbsp;%3Cp%3E"]] },
  { id: "campione", t: "L'aiuto a Campione d'Italia", perche: "Aiuta poche persone", breve: "È un Comune italiano circondato dalla Svizzera. Riceve 10 milioni l'anno.",
    d: ["I 1.836 abitanti: sono circa 5.400 euro a testa ogni anno.", "Sì, tutti: 10 milioni nel 2025.", "Non abbiamo trovato un obiettivo ufficiale, né una data in cui l'aiuto finirà.", "È previsto anche nel 2027, nel 2028 e nel 2029. Il Comune lo descrive come la sua entrata più importante."],
    si: "Il caso è particolare: il paese è dentro la Svizzera. Nel 2018 ha chiuso il casinò, da cui dipendevano i conti del Comune. Ha riaperto solo nel 2022.", no: "Per abitante è un aiuto molto alto. Ci si può chiedere perché altri piccoli Comuni in difficoltà non abbiano lo stesso aiuto.",
    f: [["Istat, abitanti dei Comuni al 1° gennaio 2026", "https://demo.istat.it/"], ["laRegione, giornale svizzero, sul bilancio del Comune", "https://www.laregione.ch/cantone/luganese/1696387/servizi"], ["Il Post, 18 giugno 2021, sul casinò", "https://www.ilpost.it/2021/06/18/casino-campione-italia-riapertura/"], ["Il Giorno, sulla riapertura del casinò", "https://www.ilgiorno.it/cronaca/como-campione-italia-riapre-casin--e1bcef5c"]] },
  { id: "singoli", t: "I piccoli aiuti con nome e cognome", perche: "Aiuta poche persone", breve: "Contributi fino a 1 milione, dati a un solo ente scelto per nome.",
    d: ["Dipende: ci sono musei, premi, associazioni e fondazioni. Ne abbiamo trovati 38 nel 2027.", "Qui non lo sappiamo voce per voce: puoi controllarlo con la ricerca.", "Il bilancio dice a chi vanno i soldi, non che cosa hanno prodotto.", "Dipende: dei 29 che hanno una voce tutta loro, 19 c'erano già nel 2025. In tutto i 38 valgono 10,9 milioni."],
    si: "Aiutano realtà piccole ma importanti, che non avrebbero altri soldi. Per esempio il museo per non vedenti di Ancona riceve 615 mila euro.", no: "Chi è scelto per nome non deve vincere una gara. Altri enti, uguali o migliori, restano fuori senza sapere perché.",
    f: [] },
];
const DOMANDE = ["Quante persone aiuta?", "I soldi sono stati spesi davvero?", "C'è un risultato misurato?", "Da quanti anni va avanti?"];
function voce(x) {
  const n = D.voci[x.id], righe = CAPITOLI[x.id] || [];
  const doc = righe.map(([m, c]) => D.righe.find((r) => D.ministeri[r[0]] === m && r[1] === c)).filter(Boolean);
  return `<article class="scheda voce" id="${x.id}"><p class="dove">${esc(x.perche)}</p><h3>${esc(x.t)}</h3><p>${esc(x.breve)}</p>
  <dl class="cifre">${n ? `<div><dt>Previsti nel 2027</dt><dd>${euro(n.v27)}</dd></div><div><dt>Messi da parte nel 2025</dt><dd>${euro(n.def25)}</dd></div><div><dt>Pagati nel 2025</dt><dd>${euro(n.pag25)}</dd></div>` : `<div><dt>Previsti nel 2027</dt><dd>10,9 milioni</dd></div>`}</dl>
  <details><summary>Le cinque domande</summary>${DOMANDE.map((q, i) => `<h4>${q}</h4><p>${esc(x.d[i])}</p>`).join("")}
  <h4>Che cosa si può dire a favore e contro?</h4><p><strong>A favore.</strong> ${esc(x.si)}</p><p><strong>Contro.</strong> ${esc(x.no)}</p>
  <h4>Fonti</h4><ul class="dentro">${doc.map((r) => `<li><a href="${D.pdf[r[0]]}#page=${r[7]}" target="_blank" rel="noopener">Bilancio 2027, ministero ${esc(D.ministeri[r[0]])}, voce ${r[1]}, pagina ${r[7]}</a></li>`).join("")}${x.id === "singoli" ? `<li><a href="https://github.com/FabioDeLuca1977/governai/blob/main/dati/serie/10m_contributi_singoli.csv">L'elenco completo dei 38 contributi</a></li>` : "<li>Cifre del 2025: Rendiconto dello Stato, dati aperti OpenBDAP</li>"}${x.f.map(([t, u]) => `<li><a href="${u}" target="_blank" rel="noopener">${esc(t)}</a></li>`).join("")}</ul></details></article>`;
}
const CAPITOLI = { "multe-ue": [["Economia", "2816"]], "processi-lenti": [["Giustizia", "1264"], ["Economia", "1313"]], "rimborsi-in-ritardo": [["Economia", "4015"], ["Economia", "4016"]], "strade-libia": [["Infrastrutture e trasporti", "7800"]],
  "lotteria-scontrini": [["Economia", "3919"]], "corse-cavalli": [["Agricoltura", "2295"], ["Agricoltura", "2297"], ["Agricoltura", "2298"]], "formula-1": [["Infrastrutture e trasporti", "1360"]], campione: [["Interno", "1379"]] };

function avvia(d) {
  D = d;
  for (const r of D.righe) { r.n = sem(r[2]); for (const x of r[8]) x.n = sem(x[0]); }
  $("#min").innerHTML = `<option value="">Tutti</option>` + D.ministeri.map((m, i) => [m, i]).sort((a, b) => a[0].localeCompare(b[0], "it")).map(([m, i]) => `<option value="${i}">${esc(m)}</option>`).join("");
  $("#esempi").innerHTML = ESEMPI.map((e) => `<button type="button" class="es">${esc(e)}</button>`).join("");
  $("#voci").innerHTML = VOCI.map(voce).join("");
  $("#fasce").innerHTML = D.fasce.map(([t, n, v]) => `<tr><th class="t" scope="row">${esc(t)}</th><td>${virgola(n, 0)}</td><td>${euro(v)}</td></tr>`).join("");
  const p = D.fasce.slice(0, 3), n = p.reduce((s, x) => s + x[1], 0), v = p.reduce((s, x) => s + x[2], 0), g = D.fasce[5], tutte = D.fasce.reduce((s, x) => s + x[1], 0);
  $("#peso-frase").textContent = `Le voci sotto i 10 milioni sono tantissime, ${virgola(n, 0)} su ${virgola(tutte, 0)}, ma insieme valgono ${euro(v)}: meno di 1 euro ogni 100. Togliere tutte le spese piccole cambierebbe poco i conti. Le ${g[1]} voci più grandi valgono da sole ${virgola(g[2] / D.tot27 * 100, 0)} euro su 100.`;
  const h = new URLSearchParams(location.hash.slice(1)); if (h.get("q")) $("#q").value = h.get("q"); if (h.get("m")) $("#min").value = h.get("m");
  let attesa; const via = () => { quante = 30; mostra(); };
  $("#q").oninput = () => { clearTimeout(attesa); attesa = setTimeout(via, 250); };
  $("#min").onchange = via; $("#modulo").onsubmit = (e) => { e.preventDefault(); clearTimeout(attesa); via(); };
  $("#esempi").onclick = (e) => { const b = e.target.closest(".es"); if (b) { $("#q").value = b.textContent; $("#min").value = ""; via(); } };
  $("#altre").onclick = () => { quante += 30; mostra(); };
  $("#salta").onclick = (e) => { e.preventDefault(); $("#guardare").scrollIntoView(); };
  mostra();
}
if (typeof module !== "undefined") module.exports = { VOCI, cerca, euro, imposta: (d) => { D = d; for (const r of D.righe) { r.n = sem(r[2]); for (const x of r[8]) x.n = sem(x[0]); } } };
else fetch("capitoli.json?v=20261231a").then((r) => { if (!r.ok) throw 0; return r.json(); }).then(avvia).catch(() => { $("#esito").innerHTML = `<p id="conto">Non riesco a caricare le voci</p><p>Controlla la connessione e ricarica la pagina.</p>`; });
