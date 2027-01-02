"""10n - Legge di bilancio 2027 (legge 30 dicembre 2026, n. 242): tabelle finali pubblicate in Gazzetta Ufficiale.

Legge il supplemento ordinario 48/L alla Gazzetta Ufficiale n. 302 del 30 dicembre 2026 e scrive:
  dati/serie/10n_missioni_legge_2027.csv  le 34 missioni, confrontate con il testo d'autunno (serie 10i)
  dati/serie/10n_azioni_legge_2027.csv    ogni azione di ogni ministero, 2027-2029
  dati/serie/10n_saldi_legge_2027.csv     entrate, spese e saldi del quadro generale
  dati/serie/10n_aci.csv                  le norme della legge che danno soldi per l'ACI

Nel PDF le lettere delle tabelle non hanno il codice del carattere: lo script le riconosce confrontando la forma
di ogni lettera con il carattere Arial del computer (serve Windows). Le cifre non si prendono sulla fiducia:
azioni = programmi = missioni = totale di ogni ministero, e la somma delle missioni = totale della legge.

Esecuzione: python 10n_legge_bilancio_2027.py [--scarica]   (dalla cartella dati/script). Va prima di 10m.
"""
from __future__ import annotations

import io
import re
import sys
import unicodedata

import pandas as pd
import requests

from fonti import HEADERS, RAW, SERIE, salva

URL = "https://www.gazzettaufficiale.it/eli/gu/2026/12/30/302/so/48/sg/pdf"
FILE = RAW / "10n_legge_242_2026.pdf"
FONTE = "Gazzetta Ufficiale n. 302 del 30 dicembre 2026, supplemento ordinario 48/L: legge 30 dicembre 2026, n. 242"
CARATTERI = "C:/Windows/Fonts/"
MIN = {"020": "MEF", "030": "IMPRESE", "040": "LAVORO", "050": "GIUSTIZIA", "060": "ESTERI", "070": "MIM", "080": "INTERNO", "090": "AMBIENTE",
       "100": "MIT", "110": "MUR", "120": "DIFESA", "130": "AGRICOLTURA", "140": "CULTURA", "150": "SALUTE", "160": "TURISMO"}
CIFRA = re.compile(r"^-?\d{1,3}(\.\d{3})*$")


def ferma(ok: bool, testo: str) -> None:
    if not ok:
        sys.exit("ERRORE: " + testo)


def chiave(t: str) -> str:
    """Nome di un'azione con le sole consonanti: le due fonti scrivono (o perdono) in modo diverso le lettere accentate."""
    t = unicodedata.normalize("NFD", t.upper())
    return re.sub(r"[^B-DF-HJ-NP-TV-Z0-9]", "", t)


def numero(t: str) -> int:
    ferma(bool(CIFRA.match(t)) or t in ("<<", ">>", "-", "«»"), f"cifra non capita: {t!r}")
    return int(t.replace(".", "")) if CIFRA.match(t) else 0


def lettere(d, da: int, a: int) -> dict[int, list]:
    """Per ogni pagina: (x, y, testo) di ogni pezzo scritto con i caratteri senza codice."""
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    from fontTools.ttLib import TTFont

    def forma(gs, n):
        p = DecomposingRecordingPen(gs)
        gs[n].draw(p)
        return gs[n].width, repr(p.value)
    noti: dict = {}
    for f in ("arial.ttf", "arialbd.ttf", "arialbi.ttf", "ariali.ttf"):
        t = TTFont(CARATTERI + f)
        gs = t.getGlyphSet()
        for u, n in sorted(t.getBestCmap().items()):
            if u < 0x2100:
                noti.setdefault(forma(gs, n), chr(u))
    mappe: dict = {}

    def mappa(x):
        if x not in mappe:
            t = TTFont(io.BytesIO(d.extract_font(x)[3]))
            gs = t.getGlyphSet()
            mappe[x] = {i: noti.get(forma(gs, g)) for i, g in enumerate(t.getGlyphOrder())}
        return mappe[x]
    out, tot, persi = {}, 0, 0
    for p in range(da, a + 1):
        g = d[p - 1]
        fx = {f[3].split("+")[-1]: f[0] for f in g.get_fonts(full=True) if f[2] == "Type0"}
        r = []
        for b in g.get_text("rawdict")["blocks"]:
            for l in b.get("lines", []):
                for s in l["spans"]:
                    if s["font"] in fx:
                        m = mappa(fx[s["font"]])
                        t = "".join(m.get(ord(c["c"])) or "¿" for c in s["chars"])
                        tot += len(t)
                        persi += t.count("¿")
                        if t.strip():
                            r.append((s["bbox"][0], (s["bbox"][1] + s["bbox"][3]) / 2, t.strip()))
        out[p] = r
    print(f"lettere lette {tot}, non riconosciute {persi}")
    ferma(persi < tot * 0.001, "troppe lettere non riconosciute")
    return out


def ministero(pagine: list[list], m: str) -> list[dict]:
    """Missione > programma > azione di un ministero, solo competenza (righe CP)."""
    out, mis, prg = [], None, None
    mv, pv = {}, {}
    for r in pagine:
        r = [a for a in r if a[1] > 150]
        cp = sorted((y for x, y, t in r if t == "CP" and 288 < x < 300))
        for i, y in enumerate(cp):
            fine = cp[i + 1] if i + 1 < len(cp) else 1e9
            te = sorted((a for a in r if 105 < a[0] < 288 and y - 4 <= a[1] < fine - 4), key=lambda a: (round(a[1]), a[0]))
            v = sorted((a[0], a[2]) for a in r if a[0] > 300 and abs(a[1] - y) < 2.5)
            ferma(len(v) == 3 and len(te) > 0, f"{m}: riga non capita {te} {v}")
            v, x, t = [numero(a[1]) for a in v], te[0][0], re.sub(r"\s+", " ", " ".join(a[2] for a in te))
            cod = re.findall(r"\((\d+(?:\.\d+)?)\)", t)
            if t.upper().startswith("TOTAL"):
                ferma(v == [sum(z[i] for z in mv.values()) for i in range(3)], f"{m}: il totale non torna")
            elif x < 131 and cod and "." in cod[-1]:
                prg = cod[-1]
                pv[(mis, prg)] = v
            elif x < 131 and cod:
                mis = cod[-1]
                mv[mis] = v
            else:
                out.append({"min": m, "missione": mis, "programma": prg, "azione": t, "v27": v[0], "v28": v[1], "v29": v[2]})
    z = pd.DataFrame(out)
    for c, k in (("programma", {b: v for (_, b), v in pv.items()}), ("missione", mv)):
        s = z.groupby(c)[["v27", "v28", "v29"]].sum()
        for q, v in k.items():
            ferma(q in s.index and list(s.loc[q]) == v, f"{m}: {c} {q} non torna: {v} {list(s.loc[q]) if q in s.index else None}")
        ferma(set(s.index) == set(k), f"{m}: {c} mancanti {set(s.index) ^ set(k)}")
    return out


def per_azioni(pagine: list[list]) -> tuple[list, int]:
    """Il riepilogo «Bilancio per azioni»: le missioni con il nome, e il totale."""
    out, tot = [], None
    for r in pagine:
        r = [a for a in r if 150 < a[1] < 745]
        ys: list[float] = []
        for y in sorted(a[1] for a in r if 285 < a[0] < 340):
            if not ys or y - ys[-1] > 2.5:
                ys.append(y)
        for i, y in enumerate(ys):
            fine = ys[i + 1] if i + 1 < len(ys) else 1e9
            v = sorted((a[0], a[2]) for a in r if a[0] > 285 and abs(a[1] - y) < 2.5)
            te = sorted((a for a in r if a[0] <= 285 and y - 3.5 <= a[1] < fine - 3.5), key=lambda a: (round(a[1]), a[0]))
            t = re.sub(r"\s+", " ", " ".join(a[2] for a in te))
            if t == "Totale":
                tot = numero(v[0][1])
            elif te and te[0][0] < 90:
                c = re.search(r"\((\d+)\)", t)
                ferma(bool(c) and len(v) == 3, f"missione non capita: {t} {v}")
                out.append([int(c.group(1)), t[:c.start()].strip()] + [numero(a[1]) for a in v])
    return out, tot


def main() -> None:
    import pymupdf
    if not FILE.exists() or "--scarica" in sys.argv:
        b = requests.get(URL, headers=HEADERS, timeout=170).content
        ferma(b.startswith(b"%PDF"), "la Gazzetta non ha risposto con un PDF")
        FILE.write_bytes(b)
    d = pymupdf.open(FILE)
    testo = "".join(d[i].get_text() for i in range(4, 225))
    testo = re.sub(r"(?m)^\s*—\s*\d+\s*—\s*$|^Supplemento ordinario n. 48/L.*$|^Serie generale - n. 302.*$|^30-12-2026\s*$", "", testo)
    testo = re.sub(r"\s+", " ", re.sub(r"-\s*\n\s*(?=[a-zàèéìòù])", "", testo))
    L = lettere(d, 321, len(d) - 1)
    gruppi: dict[str, list] = {}
    for p, r in L.items():
        k = next((re.match(r"(\d{3})/606/", t) for _, y, t in r if y < 125 and re.match(r"\d{3}/606/", t)), None)
        if k and k.group(1) in MIN:
            gruppi.setdefault(MIN[k.group(1)], []).append(r)
    ferma(set(gruppi) == set(MIN.values()), f"ministeri trovati: {sorted(gruppi)}")
    A = pd.DataFrame([a for m in MIN.values() for a in ministero(gruppi[m], m)])
    mis, tot = per_azioni([r for p, r in L.items() if any(t.endswith("BILANCIO PER AZIONI") for _, _, t in r)])
    M = pd.DataFrame(mis, columns=["n", "missione", "legge_2027", "legge_2028", "legge_2029"]).sort_values("n")
    if list(M.n) != list(range(1, 35)):
        print(M.to_string())
    ferma(list(M.n) == list(range(1, 35)) and M.legge_2027.sum() == tot == A.v27.sum(), f"missioni {M.legge_2027.sum()}, totale {tot}, azioni {A.v27.sum()}")
    s = A.assign(n=A.missione.astype(int)).groupby("n")[["v27", "v28", "v29"]].sum()
    ferma((s.values == M[["legge_2027", "legge_2028", "legge_2029"]].values).all(), "missioni e ministeri non tornano")
    print("totale della legge 2027:", tot, "| senza la voce del debito:", M[M.n != 34].legge_2027.sum())

    aut = pd.read_csv(SERIE / "10i_bilancio_stato_2027_missioni.csv").set_index("n")
    M["autunno_2027_milioni"] = M.n.map(aut.bilancio_2027)
    M["differenza_milioni"] = (M.legge_2027 / 1e6 - M.autunno_2027_milioni).round(0).astype(int)
    M["su_100_senza_debito"] = (M.legge_2027 / M[M.n != 34].legge_2027.sum() * 100).round(1).where(M.n != 34)
    salva(M.sort_values("legge_2027", ascending=False), "10n_missioni_legge_2027", FONTE, URL, "Euro, competenza. Confronto con il testo di novembre 2026 (serie 10i), in milioni.", area="10n")
    A["azione"] = A.azione.str.replace("¿", "", regex=False).str.replace(r"(?<=[a-z]) ?([àèéìòù])(?= |$|,)", r"\1", regex=True).str.replace(r"\s+", " ", regex=True).str.strip()
    A.insert(4, "chiave", A.azione.map(chiave))
    salva(A, "10n_azioni_legge_2027", FONTE, URL, "Euro, competenza, per ministero, programma e azione.", area="10n")

    S = []
    for nome, inizio in (("Entrate tributarie", "ENTRATE TRIBUTARIE"), ("Entrate finali", "TOTALE ENTRATE FINALI"), ("Spese finali", "TOTALE SPESE FINALI"), ("Rimborso dei prestiti", "RIMBORSO PASSIVITA"),
                         ("Totale complessivo spese", "TOTALE COMPLESSIVO SPESE"), ("Saldo netto da finanziare", "SALDO NETTO DA FINANZIARE")):
        y = next(y for _, y, t in sorted(L[321], key=lambda a: a[1]) if t.startswith(inizio))
        v = sorted((x, t) for x, yy, t in L[321] if x > 300 and abs(yy - y) < 2.5)
        S.append([nome] + [numero(t) for _, t in v])
    S = pd.DataFrame(S, columns=["voce", "v27", "v28", "v29"])
    k = S.set_index("voce").v27
    ferma(k["Totale complessivo spese"] == tot and k["Entrate finali"] - k["Spese finali"] == k["Saldo netto da finanziare"] and k["Spese finali"] + k["Rimborso dei prestiti"] == tot, "i saldi non tornano")
    salva(S, "10n_saldi_legge_2027", FONTE, URL, "Euro, competenza, quadro generale riassuntivo.", area="10n")

    a = re.search(r"881\. In favore dell.Automobile Club d.Italia è concesso un contributo di (\d+) milioni di euro per ciascuno degli anni 2027 e 2028 e di (\d+) milioni di euro annui a decorrere dall.anno 2029", testo)
    b = re.search(r"è autorizzata complessivamente la spesa di euro ([\d.]+), di cui euro ([\d.]+) per l.anno 2028 ed euro ([\d.]+) per l.anno 2029, da trasferire alla Regione siciliana", testo)
    ferma(bool(a and b), "i commi sull'ACI non si trovano nella legge")
    n = lambda t: int(t.replace(".", ""))  # noqa: E731
    ferma(n(b[1]) == n(b[2]) + n(b[3]), "il comma 770 non torna")
    salva(pd.DataFrame([["881", "Contributo all'Automobile Club d'Italia", int(a[1]) * 10**6, int(a[1]) * 10**6, int(a[2]) * 10**6, "ogni anno, senza scadenza"],
                        ["770", "Alla Regione siciliana, per chiudere la causa con l'ACI sul bollo 1995-1998", 0, n(b[2]), n(b[3]), "solo 2028 e 2029"]],
                       columns=["comma", "che_cosa", "v27", "v28", "v29", "dopo"]), "10n_aci", FONTE, URL, "Euro, dal testo della legge.", area="10n")
    print(M.to_string(), S.to_string(), sep="\n")


if __name__ == "__main__":
    main()
