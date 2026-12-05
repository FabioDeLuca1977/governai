"""Sintesi del test con cinque persone (design/07_test_con_cinque_persone.md).

Legge test_utenti/risultati.csv (una riga per persona e compito) e scrive test_utenti/sintesi.md:
per ogni giro e compito quante persone ci sono riuscite, tempo mediano, facilità media, errori e note.
Senza l'AI e senza dati personali: le persone sono P1...P5.
"""
import csv
import statistics
import sys
from collections import defaultdict
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
CARTELLA = RADICE / "test_utenti"
COMPITI = {"C1": "Capire: chi paga", "C2": "Imparare: che cos'è una copertura", "C3": "Decidere: se conta di più la sicurezza",
           "C4": "Fidarsi: da dove viene il numero", "C5": "Partecipare: il problema che non c'è"}
ESITI = {"si", "con_aiuto", "no"}


def num(x: str, d: int = 1) -> str:
    return f"{x:.{d}f}".replace(".", ",")


def leggi(f: Path) -> list[dict]:
    righe, errori = [], []
    for i, r in enumerate(csv.DictReader(f.open(encoding="utf-8")), start=2):
        r = {k: (v or "").strip() for k, v in r.items()}
        if r["esito"] not in ESITI:
            errori.append(f"riga {i}: esito «{r['esito']}» non valido (si, con_aiuto, no)")
        if r["compito"] not in COMPITI:
            errori.append(f"riga {i}: compito «{r['compito']}» non valido (C1-C5)")
        if not r["persona"].startswith("P"):
            errori.append(f"riga {i}: la persona va indicata come P1...P5, senza nomi")
        try:
            r["minuti"] = float(r["minuti"].replace(",", ".")) if r["minuti"] else None
            r["facilita"] = int(r["facilita"]) if r["facilita"] else None
            r["errori"] = int(r["errori"]) if r["errori"] else 0
        except ValueError:
            errori.append(f"riga {i}: minuti, facilità o errori non sono numeri")
            continue
        if r["facilita"] is not None and not 1 <= r["facilita"] <= 7:
            errori.append(f"riga {i}: facilità fuori dalla scala 1-7")
        righe.append(r)
    if errori:
        raise SystemExit("Errori in " + f.name + ":\n- " + "\n- ".join(errori))
    return righe


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    f = CARTELLA / "risultati.csv"
    if not f.exists():
        print(f"manca {f.relative_to(RADICE)}: copia risultati_modello.csv, cancella le righe di esempio e annota il test")
        return 1
    righe = leggi(f)
    per = defaultdict(list)
    for r in righe:
        per[(r["giro"], r["compito"])].append(r)
    giri = sorted({r["giro"] for r in righe})
    out = ["# Test con cinque persone: sintesi", "",
           "*Scritta da `sistema/test_utenti.py` da `test_utenti/risultati.csv`. Metodo: `design/07_test_con_cinque_persone.md`.*", ""]
    for g in giri:
        persone = sorted({r["persona"] for r in righe if r["giro"] == g})
        disp = defaultdict(int)
        for p in persone:
            disp[next(r["dispositivo"] for r in righe if r["giro"] == g and r["persona"] == p)] += 1
        out += [f"## Giro {g}", "", f"{len(persone)} persone ({', '.join(f'{v} {k}' for k, v in sorted(disp.items()))}).", "",
                "| Compito | Riuscito da solo | Con aiuto | No | Tempo mediano | Facilità media (1-7) | Errori medi | Da rivedere |",
                "|---|---|---|---|---|---|---|---|"]
        note = []
        for c, nome in COMPITI.items():
            rr = per.get((g, c), [])
            if not rr:
                continue
            n = len(rr)
            si = sum(r["esito"] == "si" for r in rr)
            aiuto = sum(r["esito"] == "con_aiuto" for r in rr)
            tempi = [r["minuti"] for r in rr if r["minuti"] is not None]
            fac = [r["facilita"] for r in rr if r["facilita"] is not None]
            media_fac = statistics.mean(fac) if fac else None
            rivedere = si < 3 * n / 5 or (media_fac is not None and media_fac < 5)
            out.append(f"| {c} · {nome} | {si} su {n} | {aiuto} | {n - si - aiuto} | "
                       f"{num(statistics.median(tempi)) + ' min' if tempi else '—'} | {num(media_fac) if media_fac else '—'} | "
                       f"{num(statistics.mean(r['errori'] for r in rr))} | {'sì' if rivedere else 'no'} |")
            note += [f"- **{c}, {r['persona']}** ({r['dispositivo']}, {r['esito'].replace('_', ' ')}): {r['nota']}" for r in rr if r["nota"]]
        out += ["", "«Da rivedere» se meno di 3 persone su 5 ci riescono da sole o se la facilità media è sotto 5.", ""]
        if note:
            out += ["### Note", ""] + note + [""]
    if len(giri) >= 2:
        a, b = giri[0], giri[-1]
        out += [f"## Prima e dopo: giro {a} e giro {b}", "", "| Compito | Riuscito da solo | Tempo mediano | Facilità media |", "|---|---|---|---|"]
        for c in COMPITI:
            x, y = per.get((a, c), []), per.get((b, c), [])
            if not x or not y:
                continue
            q = lambda rr: (sum(r["esito"] == "si" for r in rr) / len(rr),
                            statistics.median([r["minuti"] for r in rr if r["minuti"] is not None] or [0]),
                            statistics.mean([r["facilita"] for r in rr if r["facilita"] is not None] or [0]))
            (sa, ta, fa), (sb, tb, fb) = q(x), q(y)
            out.append(f"| {c} | {num(sa * 100, 0)}% → {num(sb * 100, 0)}% | {num(ta)} → {num(tb)} min | {num(fa)} → {num(fb)} |")
        out += ["", "Con cinque persone per giro le differenze piccole possono essere caso: contano i cambiamenti grandi e le note.", ""]
    (CARTELLA / "sintesi.md").write_text("\n".join(out), encoding="utf-8")
    print(f"scritto test_utenti/sintesi.md ({len(righe)} righe, giri: {', '.join(giri)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
