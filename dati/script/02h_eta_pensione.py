"""Età per la pensione di vecchiaia, per anno e per gruppo, dalle circolari INPS.

Scarica le circolari INPS 35/2012, 63/2015 e 62/2018 e la notizia INPS del 17 marzo 2026 sui requisiti 2027-2028,
legge le tabelle e scrive dati/serie/02h_eta_pensione_vecchiaia.csv.
Serve alla scheda «Pensione a 67 anni» di Verifica le notizie.
"""
from __future__ import annotations

import html
import re

import pandas as pd
from pypdf import PdfReader

from fonti import _get, salva, scarica

PDF = "https://servizi2.inps.it/CircolariZIP/Circolare%20numero%20{}.pdf"
C35, C63, C62 = (PDF.format(x) for x in ("35%20del%2014-03-2012", "63%20del%2020-03-2015", "62%20del%2004-04-2018"))
NEWS = ("https://www.inps.it/it/it/inps-comunica/notizie/dettaglio-news-page.news.2026.03."
        "pensioni-requisiti-aggiornati-per-il-2027-e-il-2028.html")
ETA = r"(\d\d) anni(?: e (\d+|un) mes[ei])?"
GRUPPI = {"a": "donne dipendenti private", "b": "donne autonome", "c": "uomini dipendenti e donne dipendenti pubbliche"}


def mesi(m: re.Match, g: int = 1) -> int:
    x = m.group(g + 1)
    return int(m.group(g)) * 12 + (1 if x == "un" else int(x or 0))


def testo_pdf(url: str, nome: str) -> str:
    return re.sub(r"\s+", " ", " ".join(p.extract_text() or "" for p in PdfReader(scarica(url, nome)).pages))


def blocchi(t: str, inizio: str) -> dict[str, str]:
    """Le lettere a), b) e c) del paragrafo sul requisito di età."""
    t = t[t.index(inizio):]
    t = t[re.search(r"a\) (?:per le l|L)avoratrici", t).start():]
    i = [re.search(rf"(?<!\w){x}\) (?:per )?(?:le )?(?:i )?[Ll]avorat", t).start() for x in "abcd"]
    return {x: t[i[n]:i[n + 1]] for n, x in enumerate("abc")}


righe = []


def aggiungi(anno: int, gruppo: str, m: int, fonte: str) -> None:
    righe.append({"anno": anno, "gruppo": gruppo, "eta_mesi": m,
                  "eta": f"{m // 12} anni" + ("" if not m % 12 else f" e {m % 12} mes" + ("e" if m % 12 == 1 else "i")),
                  "fonte": fonte})


# 2012-2015: circolare 35/2012
for k, b in blocchi(testo_pdf(C35, "02h_inps_circolare_35_2012.pdf"), "1.1.1 Requisito anagrafico").items():
    for m in re.finditer(r"dal 1° gennaio (\d{4}) al 31 ?dicembre (\d{4}) " + ETA, b):
        for a in range(int(m[1]), min(int(m[2]), 2015) + 1):
            aggiungi(a, GRUPPI[k], mesi(m, 3), "INPS, circolare 35/2012")
# 2016-2018: circolare 63/2015
for k, b in blocchi(testo_pdf(C63, "02h_inps_circolare_63_2015.pdf"), "2.1 Pensione di vecchiaia").items():
    for m in re.finditer(r"Anno (201[678]) " + ETA, b):
        aggiungi(int(m[1]), GRUPPI[k], mesi(m, 2), "INPS, circolare 63/2015")
# 2019-2026: una sola età per tutti; circolare 62/2018, confermata fino al 2026 (RGS, rapporto 2026)
t = testo_pdf(C62, "02h_inps_circolare_62_2018.pdf")
m = re.search(r"Dal 1° gennaio 2019 Al 31 dicembre 2020 " + ETA, t)
for a in range(2019, 2027):
    aggiungi(a, "tutti", mesi(m), "INPS, circolare 62/2018" + ("" if a < 2021 else "; RGS, rapporto 2026 sulle pensioni"))
# 2027-2028: notizia INPS sulla circolare 28/2026
t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", _get(NEWS).text)))
m = re.search(r"vecchiaia slitterà a " + ETA + r" nel 2027 e a " + ETA + r" nel 2028", t)
aggiungi(2027, "tutti", mesi(m, 1), "INPS, circolare 28/2026")
aggiungi(2028, "tutti", mesi(m, 3), "INPS, circolare 28/2026")

df = pd.DataFrame(righe).sort_values(["anno", "gruppo"])
attesi = sum(3 for _ in range(2012, 2019)) + 10
assert len(df) == attesi, (len(df), attesi)
salva(df, "02h_eta_pensione_vecchiaia", fonte="INPS, circolari 35/2012, 63/2015, 62/2018 e 28/2026",
      url=" ".join((C35, C63, C62, NEWS)), area="02h",
      nota="Requisito di età per la pensione di vecchiaia di chi ha contributi prima del 1996, con almeno 20 anni di contributi; nel 2012-2018 senza le deroghe transitorie. Esclusi i lavori gravosi e usuranti.")
print(df.pivot(index="anno", columns="gruppo", values="eta").to_string())
