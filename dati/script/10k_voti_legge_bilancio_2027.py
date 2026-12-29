"""Percorso della legge di bilancio 2027 alla Camera: voti in Aula e modifiche accettate in commissione Bilancio.

Fonti: Camera dei deputati, resoconti stenografici delle sedute 765 e 766 e dossier «Sintesi degli emendamenti approvati» (21 dicembre 2026).
Gli emendamenti si contano dai titoli del dossier, anche quando occupano più righe. Mancano poche voci delle tabelle allegate,
quindi il totale è un minimo. Più emendamenti uguali stanno nello stesso titolo: i titoli distinti dicono quanti cambiamenti diversi ci sono.
La data è quella della seduta: la seduta del 18 dicembre è finita alle 7.10 del 19 (bollettino della commissione, 18 dicembre 2026).
"""
import html
import re
import subprocess
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd
import requests

from fonti import salva

AREA = "10k"
STENO = "https://documenti.camera.it/apps/commonServices/getDocumento.ashx?idLegislatura=19&sezione=assemblea&tipoDoc=stenografico&nomefile=stenografico&idSeduta="
DOSSIER = "https://documenti.camera.it/leg19/dossier/pdf/ID0016g.pdf"
OPPOSIZIONE = {"PD", "M5S", "AZ", "IV", "AVS"}


def scarica(url: str) -> bytes:
    r = requests.get(url, timeout=90, headers={"User-Agent": "Mozilla/5.0"})
    r.raise_for_status()
    return r.content


def testo(b: bytes) -> str:
    try:
        s = b.decode("utf-8")
    except UnicodeDecodeError:
        s = b.decode("cp1252", "replace")
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s)))


def chi(x: str) -> str:
    if "overno" in x:
        return "governo"
    if "elator" in x:
        return "relatori"
    g = re.search(r"\(([^)]+)\)", x)
    if not g:
        return "non leggibile"
    return "opposizione" if re.split(r"[-( ]", g[1].upper())[0] in OPPOSIZIONE else "maggioranza e gruppo misto"


def emendamenti(pdf: bytes) -> list[tuple]:
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "x.pdf"
        f.write_bytes(pdf)
        t = subprocess.run(["pdftotext", "-layout", str(f), "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace")
    codici, titoli, L = {}, {}, t.replace("\f", "\n\n").split("\n")
    for i, r in enumerate(L):
        g = re.search(r"(\d{1,2})\.12\.2026\s*$", r)
        if not g:
            continue
        r, j = r[:g.start()].rstrip(), i + 1
        while j < len(L) and re.match(r"\s*(\d{1,3}\.\d|NF|\(|[A-Z][\w'’]+ ?(NF )?\()", L[j]):  # il titolo continua sotto
            r, j = r + " " + L[j].strip(), j + 1
        p = re.split(r"(?<![\w.,/])(\d{1,3}(?:-\w+)?\.\d{1,5})(?!\d)", r)
        for c, x in zip(p[1::2], p[2::2]):
            codici.setdefault(c, (chi(x), int(g[1])))
        if len(p) > 1:
            titoli.setdefault(p[1], 0)
    n, g = Counter(v[0] for v in codici.values()), Counter(v[1] for v in codici.values())
    return [("Emendamenti approvati in commissione, contati (minimo)", "totale", len(codici)), ("Emendamenti approvati, titoli distinti", "totale", len(titoli)), *(("Emendamenti approvati, primo firmatario", k, v) for k, v in n.most_common()),
            *(("Emendamenti approvati, data", f"2026-12-{k}", v) for k, v in sorted(g.items()))]


def main() -> int:
    with ThreadPoolExecutor(3) as x:
        s765, s766, pdf = x.map(scarica, [STENO + "0765", STENO + "0766", DOSSIER])
    a, b, righe = testo(s765), testo(s766), []
    g = re.search(r"Votanti: \W*(\d+) Astenuti: \W*(\d+) .{0,40}?Hanno risposto s\S* *: \W*(\d+) Hanno risposto no *: \W*(\d+)", a)
    righe += [("Fiducia sull'articolo 1, 21 dicembre 2026", k, int(v)) for k, v in zip(("sì", "no", "astenuti"), (g[3], g[4], g[2]))]
    for nome, chiave in (("Nota di variazione, 22 dicembre 2026", "NOTA DI VARIAZIONE"), ("Voto finale, 22 dicembre 2026", r"DDL 3174-BIS-A/R - VOTO FINALE")):
        g = re.search(chiave + r" (\d+) (\d+) (\d+) (\d+) (\d+) (\d+)", b)
        righe += [(nome, k, int(v)) for k, v in zip(("sì", "no", "astenuti"), (g[5], g[6], g[3]))]
    d = pd.DataFrame(righe + emendamenti(pdf), columns=["voce", "dettaglio", "valore"])
    salva(d, "10k_voti_legge_bilancio_2027", "Camera dei deputati, resoconti delle sedute 765 e 766 e dossier ID0016g", DOSSIER, "conteggio nostro degli emendamenti", area=AREA)
    print(d.to_string())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
