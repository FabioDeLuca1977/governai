"""Verifica continua delle notizie: controllo quotidiano, senza AI e senza costi.

Cosa fa ogni giorno (lo lancia sistema/pipeline.py):
  1. legge gli elenchi pubblici (RSS) dei siti di verifica in notizie/fonti_altrove.yaml e salva
     solo titolo, link, data e nome della fonte in notizie/stato/altrove.json (nessun testo copiato);
  2. per ogni scheda pubblicata in notizie/notizie.yaml controlla:
     - la scadenza: ogni scheda si riverifica entro `riverifica` (o 90 giorni dalla data);
     - le fonti: se una pagina o un file citato cambia (ETag, Last-Modified, dimensione), la segnala;
  3. elenca le bozze in notizie/bozze/ (verifiche preparate dall'AI e non ancora approvate)
     e le richieste in notizie/richieste/;
  4. scrive notizie/stato/controllo.json (letto dal sito) e notizie/stato/coda.md (il lavoro del giorno
     per l'attività quotidiana di Claude e per chi approva).

Uso:  python notizie/aggiorna.py [--senza-rete]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta
from email.utils import parsedate_to_datetime
from pathlib import Path

import requests
import yaml

QUI = Path(__file__).resolve().parent
STATO = QUI / "stato"
GIORNI_RIVERIFICA = 90
# si sorvegliano solo le fonti ufficiali: le pagine dei giornali cambiano ogni giorno per motivi che non c'entrano
UFFICIALI = ("istat.it", "europa.eu", "bancaditalia.it", "camera.it", "senato.it", "cortecostituzionale.it", "mef.gov.it",
             "upbilancio.it", "inps.it", "gazzettaufficiale.it", "oecd.org", "corteconti.it", "bundestag.de",
             "enea.it", "rgs.mef.gov.it", "governo.it", "agenziaentrate.gov.it", "gov.it")
UA = {"User-Agent": "Mozilla/5.0 (compatible; GovernAI-notizie/1.0; +https://github.com/FabioDeLuca1977/governai)"}


def leggi_yaml(p: Path, vuoto):
    return yaml.safe_load(p.read_text(encoding="utf-8")) or vuoto if p.exists() else vuoto


def data_iso(testo: str) -> str:
    if not testo:
        return ""
    try:
        return parsedate_to_datetime(testo).date().isoformat()
    except (TypeError, ValueError):
        m = re.match(r"\d{4}-\d{2}-\d{2}", testo.strip())
        return m.group(0) if m else ""


def pulisci(t: str) -> str:
    t = re.sub(r"<[^>]+>", "", t or "")
    for a, b in (("&#8217;", "’"), ("&#8216;", "‘"), ("&#8220;", "“"), ("&#8221;", "”"), ("&#8211;", "–"),
                 ("&amp;", "&"), ("&quot;", '"'), ("&#039;", "'"), ("&laquo;", "«"), ("&raquo;", "»")):
        t = t.replace(a, b)
    return re.sub(r"\s+", " ", t).strip()


def raccogli_altrove(conf: dict) -> list[dict]:
    voci = []
    for f in conf.get("feed", []):
        try:
            r = requests.get(f["url"], headers=UA, timeout=30)
            r.raise_for_status()
            radice = ET.fromstring(r.content)
        except (requests.RequestException, ET.ParseError) as e:
            print(f"  fonte non raggiungibile: {f['nome']} ({type(e).__name__})", file=sys.stderr)
            continue
        for it in radice.iter("item"):
            titolo, link = pulisci(it.findtext("title")), (it.findtext("link") or "").strip()
            if titolo and link.startswith("http"):
                voci.append({"titolo": titolo[:200], "link": link, "data": data_iso(it.findtext("pubDate")),
                             "fonte": f["nome"], "tipo": f.get("tipo", "verifica")})
    voci.sort(key=lambda v: v["data"], reverse=True)
    visti, uniche = set(), []
    for v in voci:
        if v["link"] not in visti:
            visti.add(v["link"]); uniche.append(v)
    return uniche[: conf.get("massimo", 30)]


def impronta(url: str) -> str | None:
    """Impronta leggera di una fonte: intestazioni HTTP se ci sono, altrimenti hash del contenuto."""
    try:
        r = requests.head(url, headers=UA, timeout=20, allow_redirects=True)
        h = {k: r.headers.get(k, "") for k in ("ETag", "Last-Modified", "Content-Length")}
        # per i file (PDF, fogli) bastano le intestazioni; le pagine web le dichiarano nuove a ogni richiesta
        if r.ok and "html" not in r.headers.get("Content-Type", "") and (h["ETag"] or h["Last-Modified"]):
            return "|".join(h.values())
        r = requests.get(url, headers=UA, timeout=30)
        if not r.ok:
            return None
        corpo = r.content
        if "html" in r.headers.get("Content-Type", ""):
            # le pagine cambiano per pubblicità e date: si confronta solo il testo visibile principale
            corpo = re.sub(rb"<(script|style)[^>]*>.*?</\1>", b"", corpo, flags=re.S | re.I)
            corpo = re.sub(rb"<[^>]+>", b" ", corpo)
            corpo = re.sub(rb"[A-Za-z0-9_-]{24,}", b"", corpo)  # identificativi di sessione e simili
            # contatori e date cambiano a ogni visita: per le pagine web conta il testo; i numeri rivisti
            # li intercetta comunque la riverifica periodica
            corpo = re.sub(rb"\d+", b"", corpo)
            corpo = re.sub(rb"\s+", b" ", corpo)
        return hashlib.sha256(corpo).hexdigest()[:16]
    except requests.RequestException:
        return None


def controlla_schede(notizie: list[dict], oggi: date, rete: bool, impronte: dict) -> dict:
    esito = {}
    for n in notizie:
        d = date.fromisoformat(str(n.get("data")))
        scad = date.fromisoformat(str(n["riverifica"])) if n.get("riverifica") else d + timedelta(days=GIORNI_RIVERIFICA)
        cambiate = []
        if rete:
            for link in [f.get("link") for f in (n.get("fatti") or []) + (n.get("di_vero") or []) + (n.get("cause") or [])] + \
                        [x[0] for x in (n.get("fonti") or [])]:
                if not link or not str(link).startswith("http") or not any(d in link.split("/")[2] for d in UFFICIALI):
                    continue
                nuova = impronta(link)
                if nuova is None:
                    continue
                prec = impronte.get(link)
                if prec and prec["impronta"] != nuova:
                    # la segnalazione resta finché la scheda non viene riverificata dopo il cambiamento
                    prec["cambiata_il"] = oggi.isoformat()
                if not prec:
                    impronte[link] = {"impronta": nuova, "dal": oggi.isoformat()}
                else:
                    prec["impronta"] = nuova
                c = impronte[link].get("cambiata_il")
                if c and c > d.isoformat():
                    cambiate.append(link)
        stato = "aggiornata"
        if cambiate:
            stato = "fonte_cambiata"
        if oggi > scad:
            stato = "da_riverificare"
        esito[n["id"]] = {"stato": stato, "riverifica": scad.isoformat(), "fonti_cambiate": sorted(set(cambiate))}
    return esito


def main() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("--senza-rete", action="store_true")
    args = a.parse_args()
    oggi = date.today()
    STATO.mkdir(exist_ok=True)
    conf = leggi_yaml(QUI / "fonti_altrove.yaml", {})
    notizie = (leggi_yaml(QUI / "notizie.yaml", {}) or {}).get("notizie", [])

    altrove_p = STATO / "altrove.json"
    altrove = json.loads(altrove_p.read_text(encoding="utf-8")) if altrove_p.exists() else []
    if not args.senza_rete:
        nuove = raccogli_altrove(conf)
        if nuove:
            altrove = nuove
            altrove_p.write_text(json.dumps(altrove, ensure_ascii=False, indent=1), encoding="utf-8")

    imp_p = STATO / "impronte.json"
    impronte = json.loads(imp_p.read_text(encoding="utf-8")) if imp_p.exists() else {}
    schede = controlla_schede(notizie, oggi, not args.senza_rete, impronte)
    imp_p.write_text(json.dumps(impronte, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")

    bozze = []
    for f in sorted((QUI / "bozze").glob("*.yaml")):
        b = leggi_yaml(f, {})
        bozze.append({"id": b.get("id", f.stem), "titolo": b.get("titolo", f.stem), "data": str(b.get("data", "")),
                      "motivo": b.get("motivo", ""), "aggiorna": b.get("id") in {n["id"] for n in notizie},
                      "controllo": (b.get("controllo") or {}).get("esito", "")})
    richieste = sorted(p.name for p in (QUI / "richieste").glob("*.md") if p.name != "README.md") if (QUI / "richieste").exists() else []

    controllo = {"generato": datetime.now().isoformat(timespec="minutes"), "schede": schede,
                 "bozze": bozze, "richieste": len(richieste)}
    (STATO / "controllo.json").write_text(json.dumps(controllo, ensure_ascii=False, indent=1), encoding="utf-8")

    da_fare = [k for k, v in schede.items() if v["stato"] != "aggiornata"]
    righe = [f"# Coda della verifica delle notizie, {oggi.isoformat()}", "",
             "Scritta ogni giorno da `notizie/aggiorna.py`. L'attività quotidiana di Claude prepara le bozze;",
             "una persona del progetto le approva con l'etichetta `notizia-approvata` sulla issue della bozza.", "",
             f"## Richieste delle persone ({len(richieste)})", ""]
    righe += [f"- `notizie/richieste/{r}`" for r in richieste] or ["- nessuna"]
    righe += ["", f"## Schede da riverificare ({len(da_fare)})", ""]
    righe += [f"- `{k}`: {schede[k]['stato'].replace('_', ' ')}" + (f", fonti cambiate: {', '.join(schede[k]['fonti_cambiate'])}" if schede[k]["fonti_cambiate"] else "")
              + f" (scadenza {schede[k]['riverifica']})" for k in da_fare] or ["- nessuna"]
    righe += ["", f"## Bozze in attesa di approvazione ({len(bozze)})", ""]
    righe += [f"- `{b['id']}`: «{b['titolo']}» ({b['data']}, controllo: {b['controllo'] or 'non fatto'})" for b in bozze] or ["- nessuna"]
    righe += ["", "## Verificate di recente da altri (possibili candidate, da scegliere per diffusione e rilevanza pubblica)", ""]
    righe += [f"- {v['data']} · {v['fonte']} · {v['titolo']} — {v['link']}" for v in altrove[:15]] or ["- elenco non disponibile"]
    (STATO / "coda.md").write_text("\n".join(righe) + "\n", encoding="utf-8")
    print(f"notizie: {len(notizie)} schede, {len(da_fare)} da riverificare, {len(bozze)} bozze, "
          f"{len(richieste)} richieste, {len(altrove)} verifiche recenti di altri")
    return 0


if __name__ == "__main__":
    sys.exit(main())
