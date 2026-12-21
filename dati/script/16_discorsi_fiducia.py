"""Testi ufficiali dei discorsi per la fiducia dei governi Conte II e Draghi (regola: temi/mantenute_precedenti_regola.md).

Questi due governi non avevano un programma depositato per le elezioni. Gli impegni presi davanti al Parlamento
sono nelle dichiarazioni programmatiche, lette prima del voto di fiducia. Si usano i resoconti stenografici ufficiali:
  - governo Conte II: Camera dei deputati, seduta 222 del 9 settembre 2019;
  - governo Draghi: Camera dei deputati, seduta 458 del 17 febbraio 2021, dove è allegato il testo delle dichiarazioni
    lette la mattina al Senato (il sito del Senato non risponde ai programmi che scaricano).

Salva in dati/raw/ il file scaricato e il solo testo del discorso, e stampa l'impronta SHA-256 di ognuno.
"""
from __future__ import annotations

import hashlib
import html
import re

from fonti import RAW, scarica

CAMERA = "https://documenti.camera.it/leg18/resoconti/assemblea/html/sed0222/stenografico.htm"
CAMERA_2021 = "https://documenti.camera.it/leg18/resoconti/assemblea/html/sed0458/stenografico.htm"


def impronta(p) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def testo_html(p) -> str:
    s = p.read_bytes().decode("utf-8", errors="replace")
    s = re.sub(r"(?is)<(script|style).*?</\1>", " ", s)
    s = re.sub(r"(?i)<br\s*/?>|</p>|</div>", "\n", s)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    return re.sub(r"[ \t\xa0]+", " ", s)


TURNO = re.compile(r"\r?\n[ \t\r]*\n[ \t\r\n]*(?=[A-ZÀ-Ý][A-ZÀ-Ý'’ ]{3,}\s*[(,.])")
CONTE = "GIUSEPPE CONTE , Presidente del Consiglio dei ministri"
FINE_CONTE = "Il coraggio di disegnare un Paese migliore"  # ultimo turno delle dichiarazioni, prima del dibattito
DRAGHI = "TESTO DELLE DICHIARAZIONI PROGRAMMATICHE DEL GOVERNO"


def discorso_conte(t: str) -> str:
    """Solo le parole di Conte nelle dichiarazioni: la seduta le interrompe spesso con richiami e proteste."""
    fine = t.index(FINE_CONTE)
    pezzi = []
    for blocco in TURNO.split(t[: fine + 2000]):
        blocco = blocco.strip()
        if blocco.startswith(CONTE):
            pezzi.append(blocco[len(CONTE):].lstrip(" .…"))
    return "\n\n".join(re.sub(r"\s+", " ", p) for p in pezzi)


def discorso_draghi(t: str) -> str:
    return re.sub(r"[ \t]*\r?\n[\s]*", "\n", t[t.index(DRAGHI):]).strip()


def main() -> None:
    camera = scarica(CAMERA, "16_camera_seduta222_2019-09-09.htm")
    camera21 = scarica(CAMERA_2021, "16_camera_seduta458_2021-02-17.htm")
    testi = {"16_discorso_conte2.txt": discorso_conte(testo_html(camera)),
             "16_discorso_draghi.txt": discorso_draghi(testo_html(camera21))}
    for nome, t in testi.items():
        (RAW / nome).write_text(t, encoding="utf-8")
        print(nome, len(t.split()), "parole")
    for p in (camera, camera21, *(RAW / n for n in testi)):
        print(p.name, impronta(p))


if __name__ == "__main__":
    main()
