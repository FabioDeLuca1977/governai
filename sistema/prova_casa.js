// Prove del calcolatore del bonus ristrutturazioni. Uso: node sistema/prova_casa.js
const fs = require("fs"), path = require("path"), R0 = path.join(__dirname, "..");
const { leggi, calcola } = require(path.join(R0, "docs", "calcolo-casa.js"));
const s = fs.readFileSync(path.join(R0, "docs", "data.js"), "utf8");
const D = JSON.parse(s.slice(s.indexOf("{"), s.lastIndexOf("}") + 1));
const R = D.notizie.notizie.find((n) => n.id === "bonus-casa-2027").calcolatore;
let ko = 0, n = 0;
const uguale = (nome, a, b) => { n++; if (!(Object.is(a, b) || Math.abs(a - b) < 0.005)) { ko++; console.log("NO", nome, "ottenuto", a, "atteso", b); } };
// 1. le regole sono quelle dei dati scaricati
const righe = fs.readFileSync(path.join(R0, "dati", "serie", "10l_bonus_casa_percentuali.csv"), "utf8").trim().split(/\r?\n/).slice(1).map((r) => r.split(",").map(Number));
for (const [anno, alta, bassa, lim] of righe.filter((r) => r[0] >= 2026)) { const a = R.anni.find((x) => x.anno === anno) || {}; uguale(anno + " alta", a.alta, alta); uguale(anno + " bassa", a.bassa, bassa); uguale(anno + " limite", a.limite, lim); }
// 2. casi con il risultato calcolato a mano: [nome, dati, totale in dieci anni, totale senza la legge]
const c = (anno, chi, spesa, reddito = "fino75", figli = 0, irpef = null) => ({ anno, chi, spesa, reddito, figli, irpef });
for (const [nome, x, tot, senza] of [
  ["40.000 casa mia", c(2027, "mia", 40000), 20000, 14400],
  ["2028 casa mia", c(2028, "mia", 40000), 12000, null],
  ["quota condominio 5.000", c(2027, "mia", 5000), 2500, 1800],
  ["quota condominio, affittata", c(2027, "altra", 5000), 1800, 1500],
  ["inquilino", c(2027, "nonmia", 10000), 3600, 3000],
  ["familiare", c(2027, "familiare", 10000), 5000, 3600],
  ["oltre il limite 2027", c(2027, "mia", 120000), 48000, 34560],
  ["oltre il limite 2028", c(2028, "altra", 60000), 14400, null],
  ["2034", c(2034, "altra", 48000), 17280, null],
  ["80.000 di reddito, sotto il tetto", c(2027, "mia", 40000, "fino100"), 20000, 14400],
  ["80.000 di reddito, sopra il tetto", c(2027, "mia", 96000, "fino100"), 35000, 25200],
  ["oltre 100.000, nessun figlio", c(2027, "mia", 96000, "oltre100"), 20000, 14400],
  ["oltre 100.000, tre figli", c(2027, "mia", 96000, "oltre100", 3), 40000, 28800],
  ["IRPEF bassa", c(2027, "mia", 40000, "fino75", 0, 1500), 15000, 14400],
  ["IRPEF zero", c(2027, "mia", 40000, "fino75", 0, 0), 0, 0],
]) { const r = calcola(R, x); uguale(nome, r.totale, tot); uguale(nome + " (senza)", r.totaleSenza, senza); }
// 3. come si leggono le cifre
for (const [t, v] of [["40.000", 40000], ["40000", 40000], ["€ 40.000,50", 40000.5], ["1.250.000", 1250000], ["5 000 euro", 5000], ["500,5", 500.5], ["", null], ["abc", NaN], ["-5", NaN], ["40.00.0", NaN], ["0.500", NaN], ["40,5", 40.5]]) uguale("leggi " + t, leggi(t), v);
uguale("spesa zero", calcola(R, c(2027, "mia", 0)), null);
uguale("nessun caso", calcola(R, c(2027, "nessuno", 5000)), null);
uguale("limite, tetto e IRPEF bassa insieme", calcola(R, c(2027, "mia", 150000, "oltre100", 0, 1500)).totale, 15000);
console.log(ko ? `${ko} prove su ${n} non riuscite` : `tutte le ${n} prove riuscite`); process.exit(ko ? 1 : 0);
