"""Scenari per l'Italia nel 2027: cifre trascritte da Banca d'Italia, BCE, ISTAT, MEF e UPB, e quattro calcoli nostri.
Ogni cifra è ricontrollata: lo script riapre il documento (alla pagina indicata, se è un PDF) e cerca la frase. Se non la trova si ferma."""
import html
import re

import pandas as pd
from pypdf import PdfReader

from fonti import salva, scarica

AREA = "04m"
DOC = {
    "Banca d'Italia, proiezioni 18 dicembre 2026": "https://www.bancaditalia.it/pubblicazioni/proiezioni-macroeconomiche/2026/Proiezioni-macroeconomiche-Italia-dicembre-2026.pdf",
    "BCE, proiezioni dicembre 2026": "https://www.ecb.europa.eu/press/projections/html/ecb.projections202612_eurosystemstaff~871a29237f.en.html",
    "BCE, decisione 17 dicembre 2026": "https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.mp261217~97b834c192.en.html",
    "ISTAT, prospettive novembre 2026": "https://www.istat.it/wp-content/uploads/2026/11/Nota-sullandamento-e-prospettive-2026_2027-1.pdf",
    "MEF, DPFP 2026": "https://www.mef.gov.it/export/sites/MEF/inevidenza/2026/article_00390/DPFP26.pdf",
    "UPB, audizione 12 ottobre 2026": "https://www.upbilancio.it/wp-content/uploads/2026/10/UPB-Audizione-DPFP-2026.pdf",
}
BI, EC, ED, IS, DP, UA = DOC
FAV, AVV, SEV = "Scenario favorevole 0,2 0,3 0,1 -0,5 -0,2 0,0", "Scenario avverso -0,4 -0,5 -0,1 0,9 0,2 0,0", "Scenario severo -1,3 -1,0 -0,1 3,3 0,9 0,1"
PIL, CPI = "PIL (1) 0,9 0,7 0,9 0,8", "Prezzi al consumo (IPCA) 3,4 2,8 1,7 1,8"
CIFRE = [
    ("PIL 2027, base", 0.7, "%", BI, 2, PIL), ("PIL 2028, base", 0.9, "%", BI, 2, PIL),
    ("Prezzi 2027, base", 2.8, "%", BI, 2, CPI), ("Prezzi 2028, base", 1.7, "%", BI, 2, CPI),
    ("PIL 2027, scarto migliore", 0.2, "punti", BI, 3, FAV), ("PIL 2028, scarto migliore", 0.3, "punti", BI, 3, FAV),
    ("Prezzi 2027, scarto migliore", -0.5, "punti", BI, 3, FAV), ("Prezzi 2028, scarto migliore", -0.2, "punti", BI, 3, FAV),
    ("PIL 2027, scarto difficile", -0.4, "punti", BI, 3, AVV), ("PIL 2028, scarto difficile", -0.5, "punti", BI, 3, AVV),
    ("Prezzi 2027, scarto difficile", 0.9, "punti", BI, 3, AVV), ("Prezzi 2028, scarto difficile", 0.2, "punti", BI, 3, AVV),
    ("PIL 2027, scarto grave", -1.3, "punti", BI, 3, SEV), ("PIL 2028, scarto grave", -1.0, "punti", BI, 3, SEV),
    ("Prezzi 2027, scarto grave", 3.3, "punti", BI, 3, SEV), ("Prezzi 2028, scarto grave", 0.9, "punti", BI, 3, SEV),
    ("Petrolio 2027, base", 83, "dollari al barile", EC, None, "compared with USD 83 per barrel and €68 per MWh in the baseline in 2027"),
    ("Gas 2027, base", 68, "euro al megawattora", EC, None, "compared with USD 83 per barrel and €68 per MWh in the baseline in 2027"),
    ("Petrolio 2027, migliore", 68, "dollari al barile", EC, None, "oil prices drop to around USD 68 per barrel and gas prices to €53 per MWh"),
    ("Gas 2027, migliore", 53, "euro al megawattora", EC, None, "oil prices drop to around USD 68 per barrel and gas prices to €53 per MWh"),
    ("Petrolio 2027, difficile", 98, "dollari al barile", EC, None, "oil prices stand at USD 98 per barrel on average in 2027"),
    ("Gas 2027, difficile", 89, "euro al megawattora", EC, None, "gas prices increase to €89 per MWh"),
    ("Petrolio 2027, grave", 129, "dollari al barile", EC, None, "reaching USD 129 per barrel and €149 per MWh"),
    ("Gas 2027, grave", 149, "euro al megawattora", EC, None, "reaching USD 129 per barrel and €149 per MWh"),
    ("Retribuzioni lorde 2027", 2.7, "%", IS, 1, "Retribuzioni lorde per unità di lavoro dipendente 2,1 2,6 2,5 2,7"),
    ("Euribor a tre mesi 2026", 2.4, "%", BI, 4, "Euribor a tre mesi (2) 2,4 3,2"), ("Euribor a tre mesi 2027", 3.2, "%", BI, 4, "Euribor a tre mesi (2) 2,4 3,2"),
    ("Tasso BCE sui depositi dal 23 dicembre 2026", 2.75, "%", ED, None, "2.75%"),
    ("Debito pubblico 2027, governo", 138.5, "% del PIL", DP, 82, "136,7 138,1 138,5 137,9 136,6"),
    ("Debito pubblico 2029, governo", 136.6, "% del PIL", DP, 82, "136,7 138,1 138,5 137,9 136,6"),
    ("Simulazioni con debito peggiore del previsto", 60, "% (più di)", UA, 78, "oltre il 60 per cento degli scenari simulati"),
    ("Debito pubblico 2029, simulazione mediana", 139.6, "% del PIL", UA, 78, "arriverebbe al 139,6 per cento nel 2029"),
    ("Petrolio, quarto trimestre 2026", 104, "dollari al barile", BI, 1, "104 dollari al barile"), ("Gas, quarto trimestre 2026", 87, "euro al megawattora", BI, 1, "87 euro per megawattora"),
    ("Gas 2027, previsione di ottobre", 60.1, "euro al megawattora", BI, 4, "Prezzo del gas naturale (2), (5) 59,1 67,8 39,4 28,9 57,2 60,1"),
    ("Interessi in più nel 2027 con un punto di inflazione in più", 2.6, "mld euro", UA, 34, "circa 2,6 miliardi"),
    ("Interessi in più nel 2027 se salgono anche i tassi", 4.4, "mld euro", UA, 35, "circa 4,4 miliardi nel 2027"),
]
SCENARI = ["migliore", "base", "difficile", "grave"]


def piatto(x: str) -> str:
    return re.sub(r"\s+", "", x).replace("’", "'").replace("–", "-").lower()


def testo(doc: str, pag: int | None, aperti: dict) -> str:
    if doc not in aperti:
        nome = AREA + "_" + re.sub(r"\W+", "_", doc.lower())[:40] + (".pdf" if DOC[doc].endswith(".pdf") else ".html")
        f = scarica(DOC[doc], nome)
        aperti[doc] = PdfReader(f) if nome.endswith(".pdf") else html.unescape(re.sub("<[^>]+>", " ", open(f, encoding="utf-8").read()))
    a = aperti[doc]
    return a if isinstance(a, str) else a.pages[pag - 1].extract_text() or ""


def rata(tasso: float, capitale: int = 100_000, mesi: int = 240) -> float:
    r = tasso / 1200
    return capitale * r / (1 - (1 + r) ** -mesi)


def main() -> None:
    aperti, righe = {}, []
    for dato, val, unita, doc, pag, frase in CIFRE:
        if piatto(frase) not in piatto(testo(doc, pag, aperti)):
            raise SystemExit(f"non trovato: «{frase}» in {doc}, pagina {pag}")
        righe.append({"dato": dato, "valore": val, "unita": unita, "documento": doc, "pagina_pdf": pag, "link": DOC[doc] + (f"#page={pag}" if pag else "")})
    c = {r["dato"]: r["valore"] for r in righe}
    mutuo = rata(1 + c["Euribor a tre mesi 2027"]) - rata(1 + c["Euribor a tre mesi 2026"])
    righe.append({"dato": "Rata in più al mese, mutuo variabile di 100.000 euro a 20 anni", "valore": round(mutuo), "unita": "euro",
                  "documento": "nostro calcolo: Euribor medio 2027 contro 2026, più un punto per la banca", "pagina_pdf": None, "link": DOC[BI] + "#page=4"})
    salva(pd.DataFrame(righe), f"{AREA}_scenari_cifre", "Banca d'Italia, BCE, ISTAT, MEF, UPB: documenti ottobre-dicembre 2026", DOC[BI],
          "cifre trascritte; ogni frase ritrovata dallo script nel documento; il link di ogni cifra è nella colonna link", AREA)
    tab = []
    for s in SCENARI:
        v = {f"{k}_{a}": round(c[f"{n} {a}, base"] + (0 if s == "base" else c[f"{n} {a}, scarto {s}"]), 1) for a in (2027, 2028) for k, n in (("pil", "PIL"), ("prezzi", "Prezzi"))}
        potere = 2000 * ((1 + c["Retribuzioni lorde 2027"] / 100) / (1 + v["prezzi_2027"] / 100) - 1)
        tab.append({"scenario": s, "petrolio_2027": c[f"Petrolio 2027, {s}"], "gas_2027": c[f"Gas 2027, {s}"], **v, "potere_acquisto_2000_euro": round(potere)})
    t = pd.DataFrame(tab)
    salva(t, f"{AREA}_scenari_2027", "Banca d'Italia e BCE, proiezioni di dicembre 2026; ISTAT, prospettive di novembre 2026", DOC[BI],
          "PIL e prezzi: base più scarto, nostra somma; potere d'acquisto: nostro calcolo su 2.000 euro al mese con retribuzioni +2,7% in ogni scenario", AREA)
    print(t.to_string(), "\nmutuo", round(mutuo, 1))


if __name__ == "__main__":
    main()
