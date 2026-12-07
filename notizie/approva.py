"""Approva o respinge una bozza di verifica preparata dall'AI.

L'AI scrive le bozze in notizie/bozze/<id>.yaml e non tocca mai notizie/notizie.yaml.
Solo questo comando sposta una bozza nelle schede pubblicate, e lo lancia:
  - il flusso GitHub .github/workflows/notizie.yml, quando il proprietario del progetto applica
    l'etichetta `notizia-approvata` alla issue della bozza;
  - oppure una persona del progetto, a mano.

Uso:  python notizie/approva.py <id>            approva
      python notizie/approva.py <id> --respingi respinge (la bozza va in notizie/bozze/respinte/)
      python notizie/approva.py --controlla       controlla tutte le bozze senza toccare nulla
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
from datetime import date
from pathlib import Path

import yaml

QUI = Path(__file__).resolve().parent
SCHEDE = QUI / "notizie.yaml"
BOZZE = QUI / "bozze"
NOMI = {"vero": "vero", "in_parte": "vero in parte", "fuorviante": "fuorviante", "falso": "falso",
         "non_verificabile": "non verificabile", "troppo_semplice": "troppo semplice"}
GIUDIZI = set(NOMI)
SOLO_BOZZA = ("motivo", "controllo", "stato", "richiesta")


def problemi(b: dict, valori: set[str]) -> list[str]:
    p = []
    for campo in ("id", "titolo", "data", "giudizio", "in_breve"):
        if not b.get(campo):
            p.append(f"manca il campo {campo}")
    if b.get("giudizio") not in GIUDIZI:
        p.append(f"giudizio non ammesso: {b.get('giudizio')}")
    if not re.fullmatch(r"[a-z0-9-]{3,60}", str(b.get("id", ""))):
        p.append("id non valido (solo lettere minuscole, cifre e trattini)")
    fatti = (b.get("fatti") or []) + (b.get("di_vero") or []) + (b.get("cause") or [])
    if not fatti:
        p.append("nessun fatto")
    for f in fatti:
        if not f.get("fonte") and f.get("tipo") != "verificare":
            p.append(f"fatto senza fonte non segnato da verificare: {str(f.get('testo'))[:60]}")
    if len(b.get("punti_di_vista") or []) < 2 and b.get("giudizio") != "vero":
        p.append("servono almeno due punti di vista")
    for v in b.get("valori") or []:
        if valori and v not in valori:
            p.append(f"valore sconosciuto: {v}")
    c = b.get("controllo") or {}
    if c.get("esito") not in ("concorda", "concorda_con_correzioni"):
        p.append(f"il secondo controllo non concorda (esito: {c.get('esito') or 'mancante'})")
    return p


def blocco(b: dict) -> str:
    pulita = {k: v for k, v in b.items() if k not in SOLO_BOZZA}
    pulita["data"] = str(pulita["data"])
    testo = yaml.safe_dump([pulita], allow_unicode=True, sort_keys=False, width=1000, default_flow_style=None)
    return "\n" + "\n".join(("  " + r) if r else r for r in testo.rstrip("\n").splitlines()) + "\n"


def approva(id_: str) -> str:
    f = BOZZE / f"{id_}.yaml"
    b = yaml.safe_load(f.read_text(encoding="utf-8"))
    testo = SCHEDE.read_text(encoding="utf-8")
    attuali = {n["id"]: n for n in (yaml.safe_load(testo) or {}).get("notizie", [])}
    oggi = date.today().isoformat()
    if id_ in attuali:
        vecchia = attuali[id_]
        corr = list(vecchia.get("correzioni") or []) + list(b.get("correzioni") or [])
        nota = f"{oggi}: riverificata"
        if vecchia.get("giudizio") != b.get("giudizio"):
            nota += f", giudizio cambiato da «{NOMI.get(vecchia.get('giudizio'), vecchia.get('giudizio'))}» a «{NOMI.get(b.get('giudizio'), b.get('giudizio'))}»"
        corr.append(nota + (f" ({b['motivo']})" if b.get("motivo") else ""))
        b["correzioni"] = list(dict.fromkeys(corr))
        m = re.search(rf"\n  - id: {re.escape(id_)}\n.*?(?=\n  - id: |\Z)", testo, flags=re.S)
        testo = testo[:m.start()] + blocco(b).rstrip("\n") + testo[m.end():]
        esito = "aggiornata"
    else:
        i = testo.index("\nnotizie:\n") + len("\nnotizie:\n") - 1
        testo = testo[:i] + blocco(b) + testo[i + 1:]
        esito = "aggiunta"
    yaml.safe_load(testo)  # deve restare valido
    SCHEDE.write_text(testo, encoding="utf-8", newline="")
    f.unlink()
    return f"scheda {id_} {esito}"


def main() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("id", nargs="?")
    a.add_argument("--respingi", action="store_true")
    a.add_argument("--controlla", action="store_true")
    a.add_argument("--forza", action="store_true", help="approva anche se il controllo automatico trova problemi")
    args = a.parse_args()
    valori = set()
    carta = QUI.parent / "motore" / "punteggi_A.csv"
    if carta.exists():
        valori = {r.split(",")[1] for r in carta.read_text(encoding="utf-8").splitlines()[1:] if r.count(",") > 2}
        valori = {v for v in valori if re.fullmatch(r"[A-Z]{3}", v)}
    if args.controlla or not args.id:
        tot = 0
        for f in sorted(BOZZE.glob("*.yaml")):
            p = problemi(yaml.safe_load(f.read_text(encoding="utf-8")) or {}, valori)
            tot += len(p)
            print(f"{f.stem}: " + ("pronta" if not p else "; ".join(p)))
        return 1 if tot else 0
    f = BOZZE / f"{args.id}.yaml"
    if not f.exists():
        print(f"bozza non trovata: {f}", file=sys.stderr)
        return 2
    if args.respingi:
        (BOZZE / "respinte").mkdir(exist_ok=True)
        shutil.move(str(f), BOZZE / "respinte" / f"{date.today().isoformat()}-{args.id}.yaml")
        print(f"bozza {args.id} respinta")
        return 0
    p = problemi(yaml.safe_load(f.read_text(encoding="utf-8")) or {}, valori)
    if p and not args.forza:
        print("non approvata, problemi: " + "; ".join(p), file=sys.stderr)
        return 3
    print(approva(args.id))
    return 0


if __name__ == "__main__":
    sys.exit(main())
