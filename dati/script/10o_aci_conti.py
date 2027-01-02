"""I conti dell'ACI: quanto ha chiuso nel 2025 e che cosa prevedeva per il 2026, 2027 e 2028 prima del nuovo contributo.

Fonte: atto del Governo alla Camera OCD177 n. 9190 (relazione sull'ACI, con bilancio 2025 e budget 2026-2028).
Produce dati/serie/10o_aci_conti.csv, in euro. Si ferma se le somme non tornano.
"""
from __future__ import annotations

import re
import sys
import urllib.request

import pandas as pd
import pymupdf

from fonti import RAW, salva

URL = "https://www.camera.it/temiap/2026/08/05/OCD177-9190.pdf"
FONTE = "ACI, bilancio 2025 e budget 2026-2028, trasmessi alla Camera dei deputati (documento 9190 del 2026)"


def ferma(ok: bool, testo: str) -> None:
    if not ok:
        sys.exit("ERRORE: " + testo)


def main() -> None:
    f = RAW / "10o_aci_2025.pdf"
    if not f.exists():
        RAW.mkdir(parents=True, exist_ok=True)
        r = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
        f.write_bytes(urllib.request.urlopen(r, timeout=120).read())
    d = pymupdf.open(f)

    def pagina(n: int) -> str:
        return re.sub(r"\s+", " ", d[n - 1].get_text())

    def cifre(testo: str, nome: str, quante: int, unita: int) -> list[int]:
        m = re.search(re.escape(nome) + r"((?: -?\d{1,3}(?:\.\d{3})*){%d})" % quante, testo)
        ferma(bool(m), f"«{nome}» non si trova")
        return [int(x.replace(".", "")) * unita for x in m[1].split()]

    b, g, c = pagina(266), pagina(34), pagina(259)
    ante = cifre(b, "RIS. ANTE IMPOSTE (A - B ± C ± D)", 3, 1)
    tasse = cifre(b, "IMPOSTE SUL REDDITO DELL'ESERCIZIO", 3, 1)
    utile = cifre(b, "UTILE / PERDITA DELL'ESERCIZIO", 3, 1)
    for a, t, u in zip(ante, tasse, utile):
        ferma(a - t == u, f"risultato previsto: {a} - {t} non fa {u}")
    ricavi = cifre(g, "A) VALORE DELLA PRODUZIONE", 4, 1000)
    costi = cifre(g, "B) COSTI DELLA PRODUZIONE", 4, 1000)
    netto = cifre(g, "UTILE / PERDITA DELL'ESERCIZIO", 4, 1000)
    for r in (ricavi, costi, netto):
        ferma(abs(sum(r[:3]) - r[3]) <= 2000, "le tre gestioni non fanno il totale")
    cassa = cifre(c, "Saldo finale presunto al 31/12/2026", 1, 1000)[0]
    righe = [["risultato", "2025", netto[3], "bilancio", 34], *[["risultato", str(2026 + i), u, "previsione", 266] for i, u in enumerate(utile)],
             ["cassa a fine anno", "2026", cassa, "previsione", 259],
             ["gestione del bollo: entrate", "2025", ricavi[2], "bilancio", 34], ["gestione del bollo: costi", "2025", costi[2], "bilancio", 34]]
    t = pd.DataFrame(righe, columns=["voce", "anno", "euro", "tipo", "pagina_pdf"])
    salva(t, "10o_aci_conti", FONTE, URL, "Euro. Le previsioni sono di gennaio 2026, prima del contributo della legge 242/2026.", area="10o")
    print(t.to_string(index=False))


if __name__ == "__main__":
    main()
