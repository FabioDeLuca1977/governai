"""Nuovo debito, PIL, interessi e spese citate nel messaggio sui «600 miliardi» (nuovo debito più PNRR).

Fonti: Eurostat (debito trimestrale, conti pubblici, PIL, spesa per funzione, reati registrati).
Il debito si misura da fine settembre 2022, ultimo trimestre prima del governo in carica (22 ottobre 2022).
"""
from concurrent.futures import ThreadPoolExecutor

import pandas as pd
import requests

from fonti import salva

AREA = "10j"
BASE = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
VOCI = {
    "Debito pubblico, milioni di euro": "gov_10q_ggdebt?geo=IT&sector=S13&na_item=GD&unit=MIO_EUR&sinceTimePeriod=2022-Q3",
    "Debito pubblico, % del PIL": "gov_10q_ggdebt?geo=IT&sector=S13&na_item=GD&unit=PC_GDP&sinceTimePeriod=2022-Q3",
    "PIL, crescita al netto dei prezzi, %": "nama_10_gdp?geo=IT&na_item=B1GQ&unit=CLV_PCH_PRE&sinceTimePeriod=2022",
    "Interessi sul debito, milioni di euro": "gov_10a_main?geo=IT&sector=S13&na_item=D41PAY&unit=MIO_EUR&sinceTimePeriod=2022",
    "Spesa per istruzione, milioni di euro": "gov_10a_exp?geo=IT&sector=S13&na_item=TE&unit=MIO_EUR&cofog99=GF09&sinceTimePeriod=2022",
    "Spesa per sanità, milioni di euro": "gov_10a_exp?geo=IT&sector=S13&na_item=TE&unit=MIO_EUR&cofog99=GF07&sinceTimePeriod=2022",
    "Spesa per polizia, milioni di euro": "gov_10a_exp?geo=IT&sector=S13&na_item=TE&unit=MIO_EUR&cofog99=GF0301&sinceTimePeriod=2022",
    "Spesa per trasporti, milioni di euro": "gov_10a_exp?geo=IT&sector=S13&na_item=TE&unit=MIO_EUR&cofog99=GF0405&sinceTimePeriod=2022",
    "Spesa per malattia e invalidità, milioni di euro": "gov_10a_exp?geo=IT&sector=S13&na_item=TE&unit=MIO_EUR&cofog99=GF1001&sinceTimePeriod=2022",
    "Associazione criminale, reati registrati": "crim_off_cat?geo=IT&unit=NR&iccs=ICCS09051&sinceTimePeriod=2022",
}


def leggi(voce: str) -> list[tuple]:
    r = requests.get(BASE + VOCI[voce], timeout=60)
    r.raise_for_status()
    j = r.json()
    return [(voce, t, j["value"].get(str(i))) for t, i in j["dimension"]["time"]["category"]["index"].items()]


def main() -> int:
    with ThreadPoolExecutor(5) as x:
        d = pd.DataFrame([r for b in x.map(leggi, VOCI) for r in b], columns=["voce", "periodo", "valore"]).dropna()
    assert d.voce.nunique() == len(VOCI)
    salva(d, "10j_debito_e_600_miliardi", "Eurostat, più tabelle (gov_10q_ggdebt, gov_10a_main, gov_10a_exp, nama_10_gdp, crim_off_cat)",
          "https://ec.europa.eu/eurostat/databrowser/view/gov_10q_ggdebt/default/table", "vedi voce", area=AREA)
    q = d[d.voce.str.startswith("Debito pubblico, mil")].valore
    print(d.to_string()); print("nuovo debito", (q.iloc[-1] - q.iloc[0]) / 1000)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
