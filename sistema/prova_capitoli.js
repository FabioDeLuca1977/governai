// Prova della pagina docs/capitoli.html: cifre nei testi, documenti citati, ricerche. Esecuzione: node sistema/prova_capitoli.js
const fs = require("fs"), path = require("path"), assert = require("assert");
const base = path.join(__dirname, ".."), m = require(path.join(base, "docs/capitoli.js"));
const d = JSON.parse(fs.readFileSync(path.join(base, "docs/capitoli.json"), "utf8")), v = d.voci;
m.imposta(d);
const T = (id) => { const x = m.VOCI.find((y) => y.id === id); return [x.breve, ...x.d, x.si, x.no].join(" "); };
const mln = (n) => (n / 1e6).toLocaleString("it-IT", { maximumFractionDigits: 1 });
const c = (min, cap) => d.righe.find((r) => d.ministeri[r[0]] === min && r[1] === cap);
let n = 0; const dice = (id, s) => { n++; assert(T(id).includes(s), `${id}: nel testo manca «${s}»`); };
dice("multe-ue", mln(v["multe-ue"].def25) + " milioni"); dice("multe-ue", mln(v["multe-ue"].pag25));
dice("processi-lenti", `${mln(c("Giustizia", "1264")[5])} milioni su ${mln(c("Giustizia", "1264")[4])}`); dice("processi-lenti", `${mln(c("Economia", "1313")[5])} su ${mln(c("Economia", "1313")[4])}`);
dice("rimborsi-in-ritardo", `${mln(v["rimborsi-in-ritardo"].pag25)} milioni su ${mln(v["rimborsi-in-ritardo"].def25)}`);
dice("strade-libia", mln(v["strade-libia"].def25)); dice("strade-libia", mln(v["strade-libia"].pag25)); dice("strade-libia", mln(v["strade-libia"].res25));
dice("lotteria-scontrini", mln(v["lotteria-scontrini"].pag25) + " milioni"); dice("corse-cavalli", `${mln(v["corse-cavalli"].pag25)} milioni su ${mln(v["corse-cavalli"].def25)}`);
dice("formula-1", mln(v["formula-1"].pag25) + " milioni"); dice("campione", "5.400"); assert(Math.round(v.campione.v27 / 1836 / 100) === 54);
for (const id of ["lotteria-scontrini", "processi-lenti", "rimborsi-in-ritardo", "campione"]) assert(v[id].v28 > 0 && v[id].v29 > 0, id);
assert(v["strade-libia"].v28 > 0 && v["strade-libia"].v29 === 0);
const csv = fs.readFileSync(path.join(base, "dati/serie/10m_contributi_singoli.csv"), "utf8").trim().split("\n").slice(1); assert.equal(csv.length, 53);
{ const k = csv.map((r) => { const [min, cap, pg] = r.split(","); return { min, cap, pg, v: +r.trim().split(",").at(-2) }; }), nomi = { SALUTE: "Salute", MUR: "Università", ESTERI: "Esteri", INTERNO: "Interno", CULTURA: "Cultura", IMPRESE: "Imprese", DIFESA: "Difesa", TURISMO: "Turismo" };
  const propri = k.filter((x) => !x.pg), gia = propri.filter((x) => c(nomi[x.min], x.cap)[4] > 0); dice("singoli", mln(k.reduce((s, x) => s + x.v, 0)) + " milioni"); dice("singoli", `dei ${propri.length} che`); dice("singoli", `, ${gia.length} c'erano`); }
dice("formula-1", `autodromi: ${mln(c("Infrastrutture e trasporti", "7360")[3])} milione`); dice("strade-libia", mln(v["strade-libia"].v27) + " milioni");
assert.equal(d.righe.reduce((s, r) => s + (r[3] || 0), 0), d.tot27);
for (const r of d.righe) if (r[8].length) assert(r[8].reduce((s, x) => s + x[1], 0) === r[3], "sottovoci " + r[1]);
assert(d.fasce.slice(0, 3).reduce((s, x) => s + x[2], 0) / d.tot27 < 0.01);
// ricerche: parola cercata, numero della voce che deve uscire
for (const [q, cap] of [["scontrini", "3919"], ["lotteria degli scontrini", "3919"], ["Libia", "7800"], ["multe europa", null], ["gran premio", "1360"], ["Campione d'Italia", "1379"], ["cavalli", "2297"], ["3919", "3919"], ["ponte sullo stretto", "7190"], ["fondazione", null], ["festival", "6632"], ["auto blu", null], ["CITTÀ", null]]) {
  const e = m.cerca(q, ""); n++;
  if (cap) assert(e.out.some((x) => x.r[1] === cap), `«${q}» non trova la voce ${cap}`); else console.log(" ", q, "→", e.out.length, m.euro(e.out.reduce((s, x) => s + x.v, 0)));
}
assert.equal(m.cerca("xyzxyz", "").out.length, 0); assert.equal(m.cerca("di per", ""), null);
assert.equal(m.euro(999), "999 euro"); assert.equal(m.euro(1e6), "1 milione"); assert.equal(m.euro(1836e6), "1,8 miliardi");
// confronto con la legge finale
{ const con = d.righe.filter((r) => r[3]), ponte = c("Infrastrutture e trasporti", "7190"); n += 6;
  assert(con.every((r) => r[9] === null || (r[9].length === 3 && r[9][0] !== r[9][1]))); assert.deepEqual(ponte[9], [712000000, 90000000, true]); assert(m.legge(ponte).includes("erano 712 milioni")); assert.equal(m.cerca("7190", "").out[0].v, 90000000);
  for (const [a, b] of [["Economia", "2816"], ["Economia", "3919"], ["Economia", "4015"], ["Economia", "1313"], ["Giustizia", "1264"], ["Infrastrutture e trasporti", "7800"]]) assert.equal(c(a, b)[9], null, a + b);
  const saldi = fs.readFileSync(path.join(base, "dati/serie/10n_saldi_legge_2027.csv"), "utf8"); assert(saldi.includes(`Spese finali,${d.legge27},`));
  const aci = fs.readFileSync(path.join(base, "dati/serie/10n_aci.csv"), "utf8").split("\n").find((x) => x.startsWith("881")); assert(aci.includes(",10000000,10000000,30000000,"));
  assert.deepEqual(m.VOCI.find((x) => x.id === "aci").cifre.map((x) => x[1]), ["10 milioni", "10 milioni", "30 milioni"]); }
console.log("Prove passate:", n);
