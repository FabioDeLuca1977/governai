/* Calcolatore del bonus ristrutturazioni. Solo conti: le regole stanno in notizie/notizie.yaml (campo «calcolatore»)
   e le percentuali vengono da dati/serie/10l_bonus_casa_percentuali.csv. Niente esce dal dispositivo di chi lo usa. */
(function (radice) {
  "use strict";
  // «40.000», «40000», «40.000,50», «€ 40 000» → numero. Se non si capisce: NaN. Se è vuoto: null.
  function leggi(testo) {
    const t = String(testo == null ? "" : testo).replace(/[€\s\u00a0']/g, "").replace(/euro$/i, "");
    if (!t) return null;
    if (/^0\d*\./.test(t)) return NaN;
    if (/^\d{1,3}(\.\d{3})+(,\d{1,2})?$/.test(t)) return +t.replace(/\./g, "").replace(",", ".");
    if (/^\d+([.,]\d{1,2})?$/.test(t)) return +t.replace(",", ".");
    return NaN;
  }
  // x: { anno, chi, spesa, reddito, figli, irpef (null se non si sa) }
  function calcola(R, x) {
    const a = R.anni.find((r) => r.anno === x.anno), chi = R.chi.find((c) => c.id === x.chi);
    if (!a || !chi || chi.alta === undefined || !(x.spesa > 0)) return null;
    const pct = chi.alta ? a.alta : a.bassa, ammessa = Math.min(x.spesa, a.limite), quota = ammessa / R.rate;
    const f = R.redditi.find((r) => r.id === x.reddito), tetto = f && f.tetti ? f.tetti[x.figli || 0] : null;
    const quotaValida = tetto == null ? quota : Math.min(quota, tetto);
    const sconto = quotaValida * pct / 100, usato = x.irpef == null ? sconto : Math.min(sconto, x.irpef);
    const senza = a.senza ? (chi.alta ? a.senza.alta : a.senza.bassa) : null;
    return {
      pct, limite: a.limite, ammessa, fuoriLimite: x.spesa - ammessa, quota, tetto, quotaValida, sconto, usato,
      persoAnno: sconto - usato, totale: usato * R.rate, senza,
      totaleSenza: senza == null ? null : (x.irpef == null ? quotaValida * senza / 100 : Math.min(quotaValida * senza / 100, x.irpef)) * R.rate,
    };
  }
  const API = { leggi, calcola };
  if (typeof module !== "undefined" && module.exports) module.exports = API; else radice.CASA = API;
})(typeof window !== "undefined" ? window : globalThis);
