"""Dove vanno i soldi pubblici: spesa per funzione e risorse stanziate dal governo in carica.

Domanda: come sono stati distribuiti i soldi pubblici, e che cosa è cambiato con il governo in carica dal 22 ottobre 2022?
Tre conti diversi, da non sommare:
  - tutta la spesa di Stato, Regioni, Comuni ed enti previdenziali in un anno, per funzione (Eurostat, gov_10a_exp, COFOG);
  - le risorse che il governo dichiara di avere stanziato con le sue leggi per il 2022-2026, per punto del programma
    (Dipartimento per il programma di Governo, sedicesima relazione, tab. 3). Comprende soldi già stanziati e spostati;
  - il bilancio dello Stato 2027 per missione (Camera, dossier sul disegno di legge A.C. 3174-bis, vol. III, tab. 10),
    testo di novembre 2026, prima degli emendamenti di dicembre.
Anni ai governi: regola di storia/governi_metodo.md, base 2022.

Esecuzione: python 10i_spesa_per_funzione.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
"""
from __future__ import annotations

import io
import itertools
import re

import pandas as pd
import requests

from fonti import salva

AREA = "10i"
API = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
RELAZIONE = "https://www.programmagoverno.gov.it/media/fhmaqn04/relazione-al-30-09-2026.pdf"
DOSSIER = "https://documenti.camera.it/leg19/dossier/pdf/ID0016vol3.pdf"
# voce: (codici che si sommano, codici che si tolgono). Insieme coprono tutta la spesa, senza doppioni.
VOCI = {"Pensioni di vecchiaia e ai superstiti, assistenza agli anziani": (["GF1002", "GF1003"], []),
        "Sanità": (["GF07"], []),
        "Economia, trasporti, aiuti alle imprese": (["GF04"], []),
        "Famiglie, invalidità, disoccupazione, povertà": (["GF10"], ["GF1002", "GF1003"]),
        "Scuola e università": (["GF09"], []),
        "Interessi e costi del debito": (["GF0107"], []),
        "Uffici pubblici, Parlamento, estero, ricerca di base": (["GF01"], ["GF0107"]),
        "Polizia, tribunali, carceri, vigili del fuoco": (["GF03"], []),
        "Difesa": (["GF02"], []),
        "Ambiente e rifiuti": (["GF05"], []),
        "Cultura, sport, religione": (["GF08"], []),
        "Casa e territorio (qui c'è il Superbonus)": (["GF06"], [])}


def eurostat(q: str) -> pd.DataFrame:
    r = requests.get(API + q, timeout=90)
    r.raise_for_status()
    j = r.json()
    cat = [sorted(j["dimension"][i]["category"]["index"], key=j["dimension"][i]["category"]["index"].get) for i in j["id"]]
    d = pd.DataFrame([dict(zip(j["id"], x), valore=j["value"].get(str(n))) for n, x in enumerate(itertools.product(*cat))])
    d = d.dropna(subset=["valore"])
    if d.empty:
        raise RuntimeError(f"Eurostat: nessun valore per {q}")
    d["anno"] = d["time"].astype(int)
    d.attrs["aggiornato"] = j.get("updated", "")
    return d


def stanziamenti() -> pd.DataFrame:
    from pypdf import PdfReader
    r = requests.get(RELAZIONE, timeout=90)
    r.raise_for_status()
    t = next(x for p in PdfReader(io.BytesIO(r.content)).pages if "Tab. 3" in (x := p.extract_text()) and "Tutela della salute" in x)
    t = re.sub(r"\s+", " ", t[t.index("Tab. 3"):])
    t = t[t.index("(in euro)") + 9:]
    righe = [(n.strip(), float(v.replace(".", "").replace(",", "."))) for n, v in re.findall(r"(.+?)\s(\d{1,3}(?:\.\d{3})+,\d{2})", t)]
    d = pd.DataFrame(righe, columns=["punto_del_programma", "euro"])
    tot = d[d.punto_del_programma == "Totale"].euro.iloc[0]
    d = d[d.punto_del_programma != "Totale"]
    assert len(d) == 15 and abs(d.euro.sum() - tot) < 1, (len(d), d.euro.sum(), tot)
    d["quota"] = (d.euro / tot * 100).round(1)
    return d.sort_values("euro", ascending=False)


def missioni() -> pd.DataFrame:
    from pypdf import PdfReader
    r = requests.get(DOSSIER, timeout=90)
    r.raise_for_status()
    pag = [x for p in PdfReader(io.BytesIO(r.content)).pages if "MISSIONI" in (x := p.extract_text()) and ("Tabella 10 - Spesa per missioni" in x or "34. Debito pubblico" in x)]
    t = re.sub(r"\s+", " ", " ".join(pag))
    n = r"-?\d[\d.]*|-"
    righe = re.findall(rf"(?<![\d.])(\d{{1,2}})\. ([A-Z][^\d]+?) ({n}) ({n}) ({n}) ({n}) ({n}) -?[\d.]+,\d", t)
    num = lambda x: 0 if x == "-" else int(x.replace(".", ""))  # noqa: E731
    d = pd.DataFrame([(int(a), b.strip(), num(ass), num(blv), num(man), num(bil)) for a, b, ass, blv, man, bil, _ in righe],
                     columns=["n", "missione", "assestato_2026", "legislazione_vigente_2027", "manovra_2027", "bilancio_2027"])
    tot = int(re.search(r"Totale spesa complessiva \S+ \S+ \S+ (\S+)", t).group(1).replace(".", ""))
    assert list(d.n) == list(range(1, 35)) and abs(d.bilancio_2027.sum() - tot) <= 20, (list(d.n), d.bilancio_2027.sum(), tot)
    d["su_100_senza_debito"] = (d.bilancio_2027 / d[d.n != 34].bilancio_2027.sum() * 100).round(1).where(d.n != 34)
    return d.sort_values("bilancio_2027", ascending=False)


def main() -> int:
    q = "gov_10a_exp?geo=IT&unit=MIO_EUR&sector=S13&na_item=TE&sinceTimePeriod=2019"
    e = eurostat(q)
    p = e.pivot(index="cofog99", columns="anno", values="valore") / 1000
    v = pd.DataFrame({k: p.loc[piu].sum() - (p.loc[meno].sum() if meno else 0) for k, (piu, meno) in VOCI.items()}).T
    assert (v.sum() - p.loc["TOTAL"]).abs().max() < 0.05, "le voci non fanno il totale"
    v.loc["Totale"] = p.loc["TOTAL"]
    q_prezzi = "prc_hicp_aind?geo=IT&unit=INX_A_AVG&coicop=CP00&sinceTimePeriod=2019"
    prezzi = eurostat(q_prezzi).set_index("anno").valore
    u = int(v.columns.max())
    t = v.copy()
    t[f"su_100_euro_{u}"] = v[u] / v.loc["Totale", u] * 100
    t[f"var_2022_{u}_pct"] = (v[u] / v[2022] - 1) * 100
    t[f"var_2022_{u}_al_netto_prezzi_pct"] = (v[u] / v[2022] / (prezzi[u] / prezzi[2022]) - 1) * 100
    t = t.reset_index(names="voce").round(2)
    t.columns = [str(c) for c in t.columns]
    t.attrs = e.attrs
    salva(t, "10i_spesa_per_funzione", "Eurostat, gov_10a_exp e prc_hicp_aind", API + q, "miliardi di euro, Italia, amministrazioni pubbliche", area=AREA)
    codici = ["TOTAL", "GF0107", "GF02", "GF07", "GF09", "GF1002", "GF1003"]
    q_ue = f"gov_10a_exp?geo=IT&geo=EU27_2020&unit=PC_GDP&sector=S13&na_item=TE&time=2022&time={u}&" + "&".join(f"cofog99={c}" for c in codici)
    ue = eurostat(q_ue)
    salva(ue[["geo", "anno", "cofog99", "valore"]], "10i_spesa_per_funzione_ue", "Eurostat, gov_10a_exp", API + q_ue, "% del PIL", area=AREA)
    s = stanziamenti()
    salva(s, "10i_stanziamenti_governo", "Dipartimento per il programma di Governo, sedicesima relazione (30 settembre 2026), tab. 3", RELAZIONE, "euro, esercizi 2022-2026", area=AREA)
    m = missioni()
    salva(m, "10i_bilancio_stato_2027_missioni", "Camera dei deputati, dossier sul disegno di legge di bilancio 2027 (A.C. 3174-bis), vol. III, tab. 10", DOSSIER, "milioni di euro, competenza, testo di novembre 2026", area=AREA)
    print(m.to_string(), "totale", m.bilancio_2027.sum())
    print(f"prezzi 2022-{u}: {(prezzi[u] / prezzi[2022] - 1) * 100:.1f}%", f"senza casa: {((v[u]['Totale'] - v[u].iloc[11]) / (v[2022]['Totale'] - v[2022].iloc[11]) - 1) * 100:.1f}%", sep="\n")
    print(t.iloc[:, [0, 4, 5, 6, 7, 8, 9]].to_string(), ue.pivot_table(index="cofog99", columns=["geo", "anno"], values="valore").to_string(), s.to_string(), sep="\n\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
