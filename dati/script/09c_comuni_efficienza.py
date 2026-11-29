"""Area 09 (PA): Comuni a confronto. Chi spende più del fabbisogno standard e rende meno servizi?

Metodo «enti simili a confronto» (benchmarking con i fabbisogni standard). Per ogni Comune delle Regioni a statuto
ordinario OpenCivitas (SOSE/Sogei, Commissione tecnica per i fabbisogni standard) pubblica, servizio per servizio:
- la spesa storica (quanto ha speso davvero);
- la spesa standard (quanto spenderebbe un Comune con le stesse caratteristiche: abitanti, territorio, contesto
  socio-economico, prezzi e costo del lavoro, a livelli di servizio medi);
- la differenza tra i servizi resi e quelli standard (livelli quantitativi delle prestazioni).
Un Comune che spende più dello standard e rende meno servizi («spesa più, servizi meno») è il caso in cui la spesa in
più non si spiega con servizi in più: è l'indizio di inefficienza più pulito che i dati pubblici permettono.
Non è una prova: la spesa standard non vede tutto (per esempio la qualità dei servizi o costi locali particolari).

Esecuzione: python 09c_comuni_efficienza.py   (dalla cartella dati/script)
Fonte: OpenCivitas, open data 2023 (pubblicati il 1/10/2026), Comuni, «Indicatori e determinanti» per funzione.
Scrive dati/serie/09c_comuni_efficienza_funzioni.csv, _regioni.csv e _classi.csv e le registra in _registro_09c.csv.
"""
from __future__ import annotations

import io
import sys

import pandas as pd
import requests

from fonti import salva

BASE = "https://www.opencivitas.it/portale/documents/20118/0/"
FILE = {  # funzione: percorso del CSV OpenCivitas 2023
    "Totale servizi": "2023_Ind_TOT_01_IT.csv/1086db31-bf42-8678-0520-c77eacce2a23",
    "Amministrazione": "2023_Ind_AMMINISTR_01_IT.csv/45e7ec1b-d282-278d-de7b-73af1b374255",
    "Polizia locale": "2023_Ind_POLIZIA_01_IT.csv/175d849b-35f1-c439-c869-fe48959a24ce",
    "Istruzione": "2023_Ind_ISTRUZ_01_IT.csv/c9b4ea9e-d2c1-9ae4-3587-ceea43985da3",
    "Viabilità e territorio": "2023_Ind_TERR_VIAB_01_IT/5565663a-6434-27e1-1b7a-273e87b02635",
    "Rifiuti": "2023_Ind_RIFIUTI_01_IT.csv/34fd224a-5cac-7676-3016-7c55fe5d6450",
    "Sociale e asili nido": "2023_Ind_SOCNID_01_IT/cfedc2c9-b05d-07cb-da97-decaf9190f5f",
}
ENTI = "Metadati_Enti_2023_IT.xlsx/9af2749a-d3a5-cc6f-c78d-08593c7dbc32"
CAMPI = ["SPESA_STORICA", "SPESA_STORICA_PROAB", "FST_RIPROPORZIONATO_BI", "DIFF_OUT_PERC", "DIFF_OUT_PERC_TOT",
         "FL_SPESA_PIU_OUT_MENO", "FL_SPESA_PIU_OUT_PIU", "FL_SPESA_MENO_OUT_MENO", "FL_SPESA_MENO_OUT_PIU"]
QUOTE = {"prudente": 0.25, "centrale": 0.5, "alto": 1.0}   # quota dell'eccesso recuperata nei Comuni «spesa più, servizi meno»
CLASSI = [(0, 5000, "fino a 5.000 abitanti"), (5000, 20000, "5.000-20.000"), (20000, 60000, "20.000-60.000"),
          (60000, 250000, "60.000-250.000"), (250000, 10**8, "oltre 250.000")]


def scarica(percorso: str) -> bytes:
    r = requests.get(BASE + percorso, timeout=300)
    r.raise_for_status()
    return r.content


def tabella(percorso: str, comuni: pd.DataFrame) -> pd.DataFrame:
    t = pd.read_csv(io.BytesIO(scarica(percorso)), sep=";", encoding="utf-8-sig", dtype=str)
    t = t[t["Indicatore/Determinante"].isin(CAMPI)]
    w = t.pivot_table(index="USERNAME", columns="Indicatore/Determinante", values="Valore", aggfunc="first")
    w = w.apply(lambda c: pd.to_numeric(c.str.replace(",", "."), errors="coerce"))
    w = w.join(comuni, how="inner")          # solo i Comuni (non Unioni, Regioni, aggregati)
    if "DIFF_OUT_PERC" not in w and "DIFF_OUT_PERC_TOT" in w:
        w["DIFF_OUT_PERC"] = w["DIFF_OUT_PERC_TOT"]
    w["abitanti"] = w.SPESA_STORICA / w.SPESA_STORICA_PROAB
    w["eccesso"] = (w.SPESA_STORICA - w.FST_RIPROPORZIONATO_BI).clip(lower=0)
    w["inefficiente"] = w.FL_SPESA_PIU_OUT_MENO == 1
    return w


def riassunto(w: pd.DataFrame, etichetta: dict) -> dict:
    a = w[w.inefficiente]
    r = {**etichetta, "comuni": len(w), "comuni_spesa_piu_servizi_meno": len(a),
         "abitanti_mln": round(w.abitanti.sum() / 1e6, 2), "abitanti_spesa_piu_servizi_meno_mln": round(a.abitanti.sum() / 1e6, 2),
         "spesa_storica_mld": round(w.SPESA_STORICA.sum() / 1e9, 3), "spesa_standard_mld": round(w.FST_RIPROPORZIONATO_BI.sum() / 1e9, 3),
         "eccesso_spesa_piu_servizi_meno_mld": round(a.eccesso.sum() / 1e9, 3),
         "spesa_piu_servizi_piu": int((w.FL_SPESA_PIU_OUT_PIU == 1).sum()),
         "spesa_meno_servizi_meno": int((w.FL_SPESA_MENO_OUT_MENO == 1).sum()),
         "spesa_meno_servizi_piu": int((w.FL_SPESA_MENO_OUT_PIU == 1).sum())}
    for k, q in QUOTE.items():
        r[f"risparmio_{k}_mld"] = round(a.eccesso.sum() * q / 1e9, 3)
    return r


def main() -> int:
    e = pd.read_excel(io.BytesIO(scarica(ENTI)), dtype=str)
    comuni = e[e.TIPOLOGIA_ENTE == "COMUNE"].set_index("USERNAME")[["ENTE", "REGIONE_DES", "PROVINCIA_DES"]]
    funzioni, regioni, classi = [], [], []
    for nome, percorso in FILE.items():
        w = tabella(percorso, comuni)
        funzioni.append(riassunto(w, {"funzione": nome}))
        if nome == "Totale servizi":
            for reg, g in w.groupby("REGIONE_DES"):
                regioni.append(riassunto(g, {"regione": reg.title()}))
            for lo, hi, et in CLASSI:
                classi.append(riassunto(w[(w.abitanti >= lo) & (w.abitanti < hi)], {"classe": et}))
        print(f"{nome}: {funzioni[-1]['comuni_spesa_piu_servizi_meno']} Comuni con spesa più e servizi meno, "
              f"eccesso {funzioni[-1]['eccesso_spesa_piu_servizi_meno_mld']} mld")
    fonte = "OpenCivitas (SOSE/Sogei, CTFS), open data Comuni 2023, Indicatori e determinanti per funzione"
    url = " ".join(BASE + p for p in FILE.values())
    nota = "Comuni RSO; eccesso = spesa storica - spesa standard nei Comuni con spesa sopra lo standard e servizi sotto lo standard"
    salva(pd.DataFrame(funzioni), "09c_comuni_efficienza_funzioni", fonte, url, nota, area="09c")
    salva(pd.DataFrame(regioni).sort_values("eccesso_spesa_piu_servizi_meno_mld", ascending=False), "09c_comuni_efficienza_regioni", fonte, url, nota, area="09c")
    salva(pd.DataFrame(classi), "09c_comuni_efficienza_classi", fonte, url, nota, area="09c")
    return 0


if __name__ == "__main__":
    sys.exit(main())
