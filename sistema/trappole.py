"""Le trappole dei numeri: controlli automatici prima di trarre una conclusione da un indicatore.

Per ogni indicatore del cruscotto (sistema/config.yaml) guarda i «lati oscuri» descritti in sistema/trappole.yaml
(ricavati da D. Huff, «Mentire con le statistiche») e scrive avvertenze in parole semplici:

  rumore     la variazione è più piccola delle revisioni già viste o dell'oscillazione abituale del dato
  base       un anno fa il dato era a un livello insolito (effetto base)
  rottura    nel periodo confrontato la fonte segnala una rottura di serie (flag Eurostat «b»)
  stima      l'ultimo valore è provvisorio o stimato (flag «p» o «e»)
  confronto  l'area euro / UE si è mossa nello stesso verso (non è solo una storia italiana) o nel verso opposto
  + le avvertenze fisse sulla natura di ogni indicatore (indagine, rapporto al PIL, indice, opinione...)

Non giudica: dice che cosa guardare prima di dire «sale», «scende», «merito» o «colpa».
Uso:  python trappole.py          (rapporto + prove)
      import trappole; trappole.controlla(conf, doppio_controllo)   (usato da esporta_web.py)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd
import yaml

QUI = Path(__file__).resolve().parent
RADICE = QUI.parent
SERIE = RADICE / "dati" / "serie"
sys.path.insert(0, str(QUI))
import pipeline  # noqa: E402  (serie_indicatore, anno_prima: stesse regole del cruscotto)

PARI = ["EA21", "EA20", "EA", "EU27_2020"]           # con chi confrontare, in ordine di preferenza
NOMI_PARI = {"EA21": "l'area euro", "EA20": "l'area euro", "EA": "l'area euro", "EU27_2020": "la media UE"}
DI_PARI = {"EA21": "dell'area euro", "EA20": "dell'area euro", "EA": "dell'area euro", "EU27_2020": "della media UE"}
ANNI_STORIA = 5                             # finestra per «insolito» e «oscillazione abituale»


def leggi_regole() -> dict:
    return yaml.safe_load((QUI / "trappole.yaml").read_text(encoding="utf-8"))


def passi_anno(periodo) -> int:
    p = str(periodo)
    return 12 if len(p) == 7 and p[4] == "-" and p[5:].isdigit() else 4 if "-Q" in p else 1


def cifre(valori) -> int:
    """Quanti decimali pubblica la fonte (serve per non chiamare variazione un arrotondamento)."""
    dec = 0
    for v in valori:
        s = f"{float(v):.6f}".rstrip("0").split(".")
        dec = max(dec, len(s[1]) if len(s) > 1 else 0)
    return min(dec, 3)


def serie_pari(cfg: dict) -> tuple[str, pd.DataFrame] | None:
    """La stessa serie per l'area euro o l'UE, se il file la contiene (stesso filtro, altro geo)."""
    if not cfg.get("serie"):
        return None
    f = SERIE / f"{cfg['serie']}.csv"
    if not f.exists():
        return None
    d = pd.read_csv(f)
    if "geo" not in d.columns:
        return None
    for col, val in (cfg.get("filtro") or {}).items():
        if col != "geo" and col in d.columns:
            d = d[d[col].astype(str) == str(val)]
    for g in PARI:
        x = d[d.geo == g]
        if not x.empty:
            return g, x[["time", "valore"]].dropna().assign(time=lambda z: z.time.astype(str)).drop_duplicates("time", keep="last")
    return None


def valore_al(d: pd.DataFrame, periodo) -> float | None:
    r = d[d.time.astype(str) == str(periodo)]
    return float(r.valore.iloc[-1]) if len(r) else None


def esamina(cfg: dict, d: pd.DataFrame, revisioni: list | None = None, pari=None) -> dict:
    """Controlli su una serie (time, valore, flag). Restituisce misure e avvertenze [id, testo]."""
    d = d.copy()
    d["time"] = d.time.astype(str)
    ult = d.time.iloc[-1]
    v = float(d.valore.iloc[-1])
    k = passi_anno(ult)
    pa = pipeline.anno_prima(ult)
    v_pa = valore_al(d, pa) if pa else None
    dec = cifre(d.valore.tail(24))
    unita = cfg.get("unita", "")
    u = " punti base" if unita == "pb" else " punti" if unita.startswith("%") or unita in ("indice", "saldo") else ""
    nf = lambda x: f"{x:+.{max(dec, 1)}f}".replace(".", ",") + u  # noqa: E731
    avv, misure = [], {"periodo": ult, "anno_prima": pa, "delta_anno": None if v_pa is None else round(v - v_pa, 4)}

    # --- rumore: revisioni già viste e oscillazione abituale ---------------------------------------------
    rev = [abs(float(r["a"]) - float(r["da"])) for r in (revisioni or []) if r.get("a") is not None and r.get("da") is not None]
    soglia_rev = max(rev) if rev else 0.0
    arrotondamento = 0.5 * 10 ** (-dec)
    delta = float(d.valore.iloc[-1] - d.valore.iloc[-2]) if len(d) > 1 else None
    misure["soglia_rumore"] = round(max(soglia_rev, arrotondamento), 4)   # sotto questa soglia «sale» o «scende» non si può dire
    if delta is not None and delta != 0 and abs(delta) <= max(soglia_rev, arrotondamento) + 1e-9:
        avv.append(["rumore", f"L'ultima variazione ({nf(delta)}) non supera le correzioni che questo dato ha già avuto "
                              f"(fino a {nf(soglia_rev).lstrip('+')}): non è ancora un segnale."])
    storia = d.tail(ANNI_STORIA * k + 1)
    if v_pa is not None and len(storia) > 2 * k:
        var_anno = (storia.valore - storia.valore.shift(k)).dropna().abs()
        tipica = float(var_anno.median()) if len(var_anno) >= 3 else None
        misure["variazione_tipica"] = None if tipica is None else round(tipica, 4)
        if tipica and abs(v - v_pa) < 0.25 * tipica:
            avv.append(["rumore", f"In un anno si è mosso di {nf(v - v_pa)}, molto meno del solito ({nf(tipica).lstrip('+')} in un anno tipico): "
                                  "più corretto dire «stabile» che «sale» o «scende»."])

    # --- base: un anno fa il dato era insolito rispetto ai periodi vicini? -------------------------------
    # Non basta che fosse basso o alto: in una serie con una tendenza (la fecondità che scende da anni) il valore
    # di un anno fa è sempre «tra i più bassi». Conta lo scarto dai periodi intorno, rispetto allo scarto abituale.
    if v_pa is not None:
        w = max(1, k // 2)
        vals = d.valore.reset_index(drop=True)
        def scarto(i):
            vicini = pd.concat([vals.iloc[max(0, i - w):i], vals.iloc[i + 1:i + 1 + w]])
            return float(vals.iloc[i] - vicini.median()) if len(vicini) >= 2 else None
        i_pa = int(d.index[d.time == pa][-1]) if (d.time == pa).any() else None
        if i_pa is not None:
            i_pa = list(d.index).index(i_pa)
            s_pa = scarto(i_pa)
            altri = [abs(x) for x in (scarto(i) for i in range(max(0, len(vals) - ANNI_STORIA * k - 1), len(vals) - 1)) if x is not None]
            tip = float(pd.Series(altri).median()) if len(altri) >= 4 else None
            misure["scarto_base"] = None if s_pa is None else round(s_pa, 4)
            if s_pa is not None and tip is not None and abs(s_pa) > max(3 * tip, 0.5 * 10 ** (-dec)):
                quale = "più basso" if s_pa < 0 else "più alto"
                avv.append(["base", f"Un anno fa ({pa}) il valore era insolitamente {quale} dei periodi vicini: "
                                    "il confronto con un anno prima risente del punto di partenza (effetto base)."])

    # --- rottura di serie e stime ---------------------------------------------------------------------------
    if "flag" in d.columns:
        fl = d.flag.fillna("").astype(str)
        finestra = fl[d.time >= (pa or ult)]
        if finestra.str.contains("b").any():
            avv.append(["rottura", "Nel periodo confrontato la fonte segnala una rottura di serie (cambio di metodo o di definizione): "
                                   "parte della differenza può dipendere dal modo di misurare."])
        f_ult = fl.iloc[-1]
        if "p" in f_ult or "e" in f_ult:
            avv.append(["stima", f"L'ultimo valore ({ult}) è {'stimato' if 'e' in f_ult else 'provvisorio'}: la fonte lo correggerà."])

    # --- confronto con l'area euro / UE ---------------------------------------------------------------------
    if pari is not None and v_pa is not None:
        g, dp = pari
        a, b = valore_al(dp, ult), valore_al(dp, pa)
        if a is not None and b is not None:
            dpari, dit = a - b, v - v_pa
            misure["confronto"] = {"geo": g, "delta_anno": round(dpari, 4)}
            chi = NOMI_PARI.get(g, g)
            minimo = max(soglia_rev, arrotondamento) + 1e-9   # sotto questa soglia il verso non si può dire
            if abs(dit) <= minimo or abs(dpari) <= minimo:
                pass
            elif dit * dpari > 0 and abs(dpari) >= abs(dit):
                avv.append(["confronto", f"Nello stesso anno {chi} si è mossa nello stesso verso, altrettanto o di più ({nf(dpari)} contro {nf(dit)}): "
                                         "il cambiamento non è una storia solo italiana."])
            elif dit * dpari > 0 and abs(dpari) >= 0.3 * abs(dit):
                avv.append(["confronto", f"Nello stesso anno anche {chi} si è mossa nello stesso verso ({nf(dpari)} contro {nf(dit)}): "
                                         "una parte del cambiamento è comune ad altri Paesi, il resto è più italiano."])
            elif dit * dpari < 0:
                avv.append(["confronto", f"{chi[0].upper() + chi[1:]} si è mossa nel verso opposto ({nf(dpari)}): "
                                         "qui la differenza è più probabilmente italiana, ma resta da capire la causa."])
        else:
            avv.append(["confronto", f"Per {ult} manca ancora il dato {DI_PARI.get(g, 'di ' + g)}: il confronto è possibile solo sui periodi precedenti."])
    elif pari is None:
        avv.append(["confronto", "Questo dato non ha il confronto con l'area euro nel cruscotto: prima di dare meriti o colpe "
                                 "guarda «Governi a confronto», che usa Francia, Germania e Spagna."])
    return {"misure": misure, "avvertenze": avv}


def controlla(conf: dict, dc: dict | None = None) -> dict:
    """Avvertenze per ogni indicatore del cruscotto: automatiche + fisse da trappole.yaml."""
    regole = leggi_regole()
    fisse = regole.get("indicatori") or {}
    ids = {t["id"] for t in regole["trappole"]}
    out = {}
    for cfg in conf.get("indicatori", []):
        d = pipeline.serie_indicatore(cfg)
        if d is None or len(d) < 2:
            continue
        rev = (((dc or {}).get("indicatori") or {}).get(cfg["id"]) or {}).get("registro", {}).get("revisioni")
        e = esamina(cfg, d, rev, serie_pari(cfg))
        f = (fisse.get(cfg["id"]) or {})
        if any(t == "confronto" for t, _ in f.get("avvertenze", [])):   # il confronto è già spiegato nella natura del dato
            e["avvertenze"] = [a for a in e["avvertenze"] if not a[1].startswith("Questo dato non ha il confronto")]
        for tid, testo in f.get("avvertenze", []):
            assert tid in ids, f"trappole.yaml: {cfg['id']} usa una trappola che non esiste: {tid}"
            e["avvertenze"].append([tid, testo])
        e["tipo"] = f.get("tipo")
        out[cfg["id"]] = e
    return out


def prove() -> None:
    """Casi costruiti a mano: ogni controllo deve scattare quando deve, e solo allora."""
    cfg = {"id": "x", "unita": "%"}
    mesi = [f"{a}-{m:02d}" for a in range(2020, 2027) for m in range(1, 13)]
    piatta = pd.DataFrame({"time": mesi, "valore": [5.0 + (i % 12) * 0.1 for i in range(len(mesi))], "flag": ""})
    # 1. variazione minima rispetto a revisioni di 0,2 -> rumore
    e = esamina(cfg, piatta, [{"da": 1.0, "a": 1.2}])
    assert any(t == "rumore" for t, _ in e["avvertenze"]), e
    # 2. variazione annua nulla in una serie che di solito si muove -> «stabile»
    mossa = pd.DataFrame({"time": mesi, "valore": [float(i % 7) for i in range(len(mesi))], "flag": ""})
    mossa.loc[len(mossa) - 1, "valore"] = mossa.valore.iloc[-13]
    e = esamina(cfg, mossa)
    assert any("stabile" in s for _, s in e["avvertenze"]), e
    # 3. effetto base: un anno fa un minimo eccezionale
    b = piatta.copy(); b.loc[len(b) - 13, "valore"] = -10.0
    e = esamina(cfg, b)
    assert any(t == "base" for t, _ in e["avvertenze"]) and e["misure"]["scarto_base"] < 0, e
    assert not any(t == "base" for t, _ in esamina(cfg, piatta)["avvertenze"])
    # una tendenza costante (cala ogni anno) non è un effetto base
    trend = pd.DataFrame({"time": [str(a) for a in range(2010, 2026)], "valore": [2.0 - 0.05 * i for i in range(16)], "flag": ""})
    assert not any(t == "base" for t, _ in esamina(cfg, trend)["avvertenze"])
    # 4. rottura e stima
    r = piatta.copy(); r.loc[len(r) - 5, "flag"] = "b"; r.loc[len(r) - 1, "flag"] = "p"
    t = [x for x, _ in esamina(cfg, r)["avvertenze"]]
    assert "rottura" in t and "stima" in t, t
    r2 = piatta.copy(); r2.loc[3, "flag"] = "b"   # rottura vecchia, fuori dal confronto: niente avviso
    assert "rottura" not in [x for x, _ in esamina(cfg, r2)["avvertenze"]]
    # 5. confronto: stesso verso, verso opposto, nessun pari
    it = pd.DataFrame({"time": ["2024", "2025"], "valore": [3.0, 2.0], "flag": ""})
    su = ("EA20", pd.DataFrame({"time": ["2024", "2025"], "valore": [3.0, 2.2]}))
    giu = ("EA20", pd.DataFrame({"time": ["2024", "2025"], "valore": [3.0, 4.0]}))
    assert "comune ad altri" in esamina(cfg, it, pari=su)["avvertenze"][-1][1]
    tutto = ("EA20", pd.DataFrame({"time": ["2024", "2025"], "valore": [3.0, 1.5]}))
    assert "non è una storia solo italiana" in esamina(cfg, it, pari=tutto)["avvertenze"][-1][1]
    assert "verso opposto" in esamina(cfg, it, pari=giu)["avvertenze"][-1][1]
    assert "non ha il confronto" in esamina(cfg, it)["avvertenze"][-1][1]
    fermo = ("EA20", pd.DataFrame({"time": ["2024", "2025"], "valore": [3.0, 3.0]}))
    assert not [a for a in esamina(cfg, it, pari=fermo)["avvertenze"] if a[0] == "confronto"]
    # 6. un anno prima per periodo, non per posizione (l'errore corretto in pipeline.calcola_indicatori)
    q = pd.DataFrame({"time": ["2023-Q3", "2024-Q3", "2025-Q2", "2025-Q3"], "valore": [9.0, 1.0, 5.0, 2.0], "flag": ""})
    assert esamina(cfg, q)["misure"]["delta_anno"] == 1.0
    assert passi_anno("2026-10") == 12 and passi_anno("2026-Q3") == 4 and passi_anno(2025) == 1
    # 7. ogni avvertenza fissa usa una trappola dichiarata
    reg = leggi_regole()
    ids = {t["id"] for t in reg["trappole"]}
    for k, v in (reg.get("indicatori") or {}).items():
        for tid, _ in v.get("avvertenze", []):
            assert tid in ids, (k, tid)
    conf = yaml.safe_load((QUI / "config.yaml").read_text(encoding="utf-8"))
    assert set(reg["indicatori"]) <= {i["id"] for i in conf["indicatori"]}, "trappole.yaml: indicatore inesistente"
    print("trappole: prove superate")


def main() -> int:
    prove()
    conf = yaml.safe_load((QUI / "config.yaml").read_text(encoding="utf-8"))
    f = QUI / "stato" / "doppio_controllo.json"
    dc = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    for k, e in controlla(conf, dc).items():
        auto = [a for a in e["avvertenze"] if a[0] in ("rumore", "base", "rottura", "stima", "confronto")]
        print(f"\n{k} ({e['misure']['periodo']}, un anno prima {e['misure']['anno_prima']}):")
        for t, s in auto:
            print(f"  [{t}] {s}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
