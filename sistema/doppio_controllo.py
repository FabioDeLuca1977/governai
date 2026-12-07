"""Doppio controllo e registro delle revisioni degli indicatori quotidiani.

1. Fonte originale: per gli indicatori dichiarati in doppio_controllo.yaml scarica lo stesso numero da chi
   lo produce (Istat via SDMX, BCE via Data Portal) e lo confronta con quello di Eurostat usato dal sito:
   stesso periodo, differenza entro la tolleranza. Esiti: confermato, diverso, in_attesa (la fonte non ha
   ancora quel periodo), non_raggiungibile.
2. Registro delle revisioni: confronta le versioni delle serie conservate dalla sentinella
   (dati/storico/<serie>/<data>.csv) e scrive ogni valore cambiato: periodo, da, a, data della versione.
   Per l'Istat aggiunge le edizioni dichiarate dalla fonte (dimensione EDITION), che coprono anche il passato.
3. Controllo indipendente: riporta le fonti e l'ultimo controllo scritto a mano nel file di configurazione.

Scrive sistema/stato/doppio_controllo.json. Non ferma mai la pipeline: un errore di rete diventa un esito.
Uso:  python doppio_controllo.py [--senza-rete]
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
import time
from datetime import date
from pathlib import Path

import pandas as pd
import requests
import yaml

QUI = Path(__file__).resolve().parent
RADICE = QUI.parent
STORICO = RADICE / "dati" / "storico"
SERIE = RADICE / "dati" / "serie"
STATO = QUI / "stato"
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; GovernAI-ricerca/0.1)"}
ISTAT = "https://esploradati.istat.it/SDMXWS/rest/data/IT1,{flusso},1.0/all?startPeriod={inizio}"
BCE = "https://data-api.ecb.europa.eu/service/data/{serie}?format=csvdata&lastNObservations=36"

sys.path.insert(0, str(QUI))
import pipeline  # noqa: E402  (serie_indicatore: stesso filtro usato per il cruscotto)


# --- periodi -------------------------------------------------------------------

def norm_periodo(p: str) -> str:
    """Eurostat e Istat scrivono i trimestri come 2026-Q3; la BCE i mesi come 2026-09: tutto in un formato."""
    p = str(p).strip()
    m = re.fullmatch(r"(\d{4})-?Q(\d)", p)
    return f"{m.group(1)}-Q{m.group(2)}" if m else p


def chiave_edizione(e: str) -> tuple:
    """Edizioni Istat: 2026M9, 2026M10_1, 2026M12G2 → ordinabili nel tempo."""
    m = re.match(r"(\d{4})M(\d{1,2})(?:G(\d{1,2}))?(?:_(\d+))?", str(e))
    return tuple(int(x or 0) for x in m.groups()) if m else (0, 0, 0, 0)


def inizio_da(periodo: str) -> str:
    """Primo periodo da chiedere alla fonte: circa due anni prima, per vedere anche le revisioni."""
    a = int(str(periodo)[:4]) - 2
    return f"{a}-Q1" if "Q" in str(periodo) else (f"{a}-01" if "-" in str(periodo) else str(a))


# --- fonti originali -----------------------------------------------------------

def leggi_istat(cfg: dict, periodo: str) -> dict:
    url = ISTAT.format(flusso=cfg["flusso"], inizio=inizio_da(periodo))
    r = requests.get(url, headers={**HEADERS, "Accept": "application/vnd.sdmx.data+csv;version=1.0.0"}, timeout=180)
    r.raise_for_status()
    righe = [x for x in csv.DictReader(io.StringIO(r.text))
             if all(str(x.get(k, "")) == str(v) for k, v in (cfg.get("filtro") or {}).items()) and x.get("OBS_VALUE") not in ("", None)]
    if not righe:
        raise ValueError("nessun dato con il filtro dichiarato")
    edizioni: dict[str, list] = {}
    for x in righe:
        edizioni.setdefault(norm_periodo(x["TIME_PERIOD"]), []).append((x.get("EDITION", ""), float(x["OBS_VALUE"])))
    valori, storia = {}, {}
    for p, lst in edizioni.items():
        lst.sort(key=lambda t: chiave_edizione(t[0]))
        valori[p] = lst[-1][1]
        # revisioni dichiarate dalla fonte: prima stima pubblicata e valore di oggi, con il numero di edizioni
        if lst[0][0] and len(lst) > 1:
            storia[p] = {"prima": round(lst[0][1], 3), "prima_edizione": data_edizione(lst[0][0]),
                         "oggi": round(lst[-1][1], 3), "edizioni": len(lst)}
    ultimi = sorted(storia)[-8:]  # gli ultimi periodi: quelli che interessano chi legge il dato di oggi
    return {"valori": valori, "edizioni": {p: storia[p] for p in ultimi}}


def data_edizione(e: str) -> str:
    """2026M12G2 → 2026-12-02; 2026M10_1 → 2026-10 (l'Istat non sempre indica il giorno)."""
    a, m, g, _ = chiave_edizione(e)
    return f"{a}-{m:02d}-{g:02d}" if g else f"{a}-{m:02d}"


def leggi_bce(serie: str) -> dict[str, float]:
    r = requests.get(BCE.format(serie=serie), headers=HEADERS, timeout=120)
    r.raise_for_status()
    return {norm_periodo(x["TIME_PERIOD"]): float(x["OBS_VALUE"]) for x in csv.DictReader(io.StringIO(r.text)) if x.get("OBS_VALUE")}


def controllo_originale(cfg: dict, ind: dict) -> dict:
    periodo = norm_periodo(ind["periodo"])
    out = {k: cfg.get(k) for k in ("ente", "nome", "pagina")}
    try:
        if cfg["tipo"] == "istat":
            letto = leggi_istat(cfg, periodo)
            valori, out["edizioni"] = letto["valori"], letto["edizioni"]
        elif cfg["tipo"] == "bce":
            valori = leggi_bce(cfg["serie"])
        elif cfg["tipo"] == "bce_spread":
            it, de = (leggi_bce(s) for s in cfg["serie"])
            valori = {p: (it[p] - de[p]) * 100 for p in it if p in de}
        else:
            raise ValueError(f"tipo di fonte sconosciuto: {cfg['tipo']}")
    except Exception as e:  # rete, formato cambiato: lo diciamo, senza fermare la pipeline
        return {**out, "esito": "non_raggiungibile", "dettaglio": str(e)[:200]}
    if periodo not in valori:
        ultimo = max(valori) if valori else None
        return {**out, "esito": "in_attesa", "periodo_fonte": ultimo, "valore_fonte": round(valori[ultimo], 3) if ultimo else None}
    v = valori[periodo]
    diff = round(v - ind["valore"], 3)
    return {**out, "esito": "confermato" if abs(diff) <= cfg.get("tolleranza", 0.05) + 1e-9 else "diverso",
            "periodo_fonte": periodo, "valore_fonte": round(v, 3), "differenza": diff}


# --- registro delle revisioni ----------------------------------------------------

def serie_da_file(cfg: dict, file: Path) -> pd.Series | None:
    """Applica a una versione archiviata lo stesso filtro dell'indicatore (pipeline.serie_indicatore)."""
    vecchio = pipeline.SERIE
    try:
        pipeline.SERIE = file.parent
        nome = file.stem
        c = dict(cfg)
        if c.get("calcolo") == "spread":
            if nome != "00c_rendimenti_decennali":
                # lo spread si calcola dalla serie dei rendimenti: versione archiviata con quel nome
                return None
        else:
            c["serie"] = nome
        d = pipeline.serie_indicatore(c)
    finally:
        pipeline.SERIE = vecchio
    if d is None or d.empty:
        return None
    return pd.Series(d.valore.values, index=[norm_periodo(t) for t in d.time]).round(3)


def versioni(cfg: dict) -> list[tuple[str, pd.Series]]:
    nome = "00c_rendimenti_decennali" if cfg.get("calcolo") == "spread" else cfg["serie"]
    cartella = STORICO / nome
    out = []
    for f in sorted(cartella.glob("*.csv")) if cartella.exists() else []:
        # serie_da_file legge <cartella>/<nome>.csv: copiamo la versione con il nome della serie in memoria
        s = _leggi_versione(cfg, f, nome)
        if s is not None:
            out.append((f.stem, s))
    return out


def _leggi_versione(cfg: dict, f: Path, nome: str) -> pd.Series | None:
    tmp = STATO / "_versione_tmp"
    tmp.mkdir(exist_ok=True)
    dest = tmp / f"{nome}.csv"
    dest.write_bytes(f.read_bytes())
    try:
        return serie_da_file(cfg, dest)
    finally:
        dest.unlink(missing_ok=True)


def registro(cfg: dict) -> dict:
    vv = versioni(cfg)
    cambi = []
    for (d1, s1), (d2, s2) in zip(vv, vv[1:]):
        comuni = s1.index.intersection(s2.index)
        for p in comuni:
            a, b = s1[p], s2[p]
            if pd.notna(a) and pd.notna(b) and abs(b - a) > 1e-6:
                cambi.append({"periodo": p, "da": float(a), "a": float(b), "versione": d2})
    cambi.sort(key=lambda c: (c["versione"], c["periodo"]), reverse=True)
    su = sum(1 for c in cambi if c["a"] > c["da"])
    return {"dal": vv[0][0] if vv else None, "versioni": len(vv), "revisioni": cambi[:40],
            "n": len(cambi), "al_rialzo": su, "al_ribasso": len(cambi) - su}


# --- main --------------------------------------------------------------------------

def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--senza-rete", action="store_true", help="solo registro delle revisioni, senza scaricare")
    a = ap.parse_args()
    conf = yaml.safe_load((QUI / "config.yaml").read_text(encoding="utf-8"))
    dc = (yaml.safe_load((QUI / "doppio_controllo.yaml").read_text(encoding="utf-8")) or {}).get("indicatori", {})
    ind = {i["id"]: i for i in json.loads((STATO / "indicatori.json").read_text(encoding="utf-8")) if i.get("stato") == "ok"}
    prec = {}
    if (STATO / "doppio_controllo.json").exists():
        prec = json.loads((STATO / "doppio_controllo.json").read_text(encoding="utf-8")).get("indicatori", {})
    out, istat_chiamate = {}, 0
    for cfg in conf.get("indicatori", []):
        iid = cfg["id"]
        if iid not in ind:
            continue
        d = dc.get(iid, {})
        voce = {"registro": registro(cfg), "indipendente": d.get("indipendente")}
        fo = d.get("fonte_originale")
        if fo and not a.senza_rete:
            if fo["tipo"] == "istat":
                if istat_chiamate:
                    time.sleep(13)  # l'Istat accetta poche richieste al minuto
                istat_chiamate += 1
            voce["originale"] = controllo_originale(fo, ind[iid])
            voce["originale"]["data"] = date.today().isoformat()
        elif fo:
            voce["originale"] = (prec.get(iid) or {}).get("originale")
        out[iid] = voce
    esiti = [v["originale"]["esito"] for v in out.values() if v.get("originale")]
    rapporto = {"aggiornato": date.today().isoformat(), "indicatori": out,
                "riepilogo": {e: esiti.count(e) for e in sorted(set(esiti))},
                "revisioni_totali": sum(v["registro"]["n"] for v in out.values())}
    (STATO / "doppio_controllo.json").write_text(json.dumps(rapporto, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp = STATO / "_versione_tmp"
    if tmp.exists():
        tmp.rmdir()
    diversi = [k for k, v in out.items() if (v.get("originale") or {}).get("esito") == "diverso"]
    print(f"doppio controllo: {rapporto['riepilogo']}; revisioni registrate: {rapporto['revisioni_totali']}"
          + (f"; DIVERSI: {', '.join(diversi)}" if diversi else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
