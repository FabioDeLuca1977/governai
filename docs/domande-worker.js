// Python dentro il browser, in un processo a parte: la pagina non si blocca e la domanda non esce dal dispositivo.
const PY = "https://cdn.jsdelivr.net/pyodide/v0.29.4/full/";
importScripts(PY + "pyodide.js");
const prendi = async (f) => { const r = await fetch(f, { cache: "no-cache" }); if (!r.ok) throw new Error(f + ": " + r.status); return r.text(); };
const pronto = (async () => {
  const [py, codice, dati] = await Promise.all([loadPyodide({ indexURL: PY }), prendi("calcoli.py"), prendi("domande.json")]);
  py.FS.writeFile("calcoli.py", codice);
  const m = py.pyimport("calcoli");
  return { m, menu: m.carica(dati) };
})();
pronto.then(({ menu }) => postMessage({ tipo: "pronto", dati: JSON.parse(menu) }), (e) => postMessage({ tipo: "guasto", testo: String(e && e.message || e) }));
onmessage = async ({ data }) => {
  try {
    const { m } = await pronto, anno = new Date().getFullYear();
    const r = data.tipo === "domanda" ? m.rispondi(data.testo, anno) : m.ricalcola(JSON.stringify(data.richiesta), anno);
    postMessage({ tipo: data.tipo, n: data.n, dati: JSON.parse(r) });
  } catch (e) { postMessage({ tipo: "errore", n: data.n, testo: String(e && e.message || e) }); }
};
