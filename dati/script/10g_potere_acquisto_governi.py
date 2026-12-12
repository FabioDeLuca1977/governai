"""Potere d'acquisto, pressione fiscale e contributi INPS per governo, dal 2018.

Domanda: con ogni governo, quanto comprava in più o in meno lo stipendio netto, e per colpa o merito di che cosa?
Il netto reale di un lavoratore tipo cambia per tre motivi, che qui si separano:
  - lo stipendio lordo (contratti e aumenti);
  - i prezzi (IPCA, Eurostat);
  - tasse e contributi pagati dal lavoratore, e per le famiglie i sussidi (OCSE, Taxing Wages).
I tre effetti sono in logaritmi (x100): si sommano esattamente alla variazione del netto reale.

Anni ai governi: regola di storia/governi_metodo.md (l'anno va a chi governa per più giorni;
variazione = ultimo anno del governo meno l'anno prima del suo primo anno).

Fonti: OCSE Taxing Wages (serie 10e già scaricata), Eurostat prc_hicp_aind, gov_10a_taxag, tepsr_wc310.
Esecuzione: python 10g_potere_acquisto_governi.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
"""
from __future__ import annotations

import itertools
import math
from pathlib import Path

import pandas as pd
import requests

from fonti import salva

AREA = "10g"
SERIE = Path(__file__).resolve().parents[1] / "serie"
API = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
# governo, indicato con le date come in tutto il sito: (anno di partenza, ultimo anno). None = ultimo anno osservato.
GOVERNI = {"2018-2019": (2017, 2019), "2019-2021": (2019, 2020), "2021-2022": (2020, 2022), "2022-oggi": (2022, None)}
TIPI = {"single, stipendio basso (67% del medio)": ("S_C0", "AW67", "_Z"),
        "single, stipendio medio": ("S_C0", "AW100", "_Z"),
        "single, stipendio alto (167% del medio)": ("S_C0", "AW167", "_Z"),
        "coppia con 2 figli, uno stipendio medio": ("C_C2", "AW100", "NOEARN_UNEMP"),
        "coppia con 2 figli, stipendi medio e basso": ("C_C2", "AW100", "AW67")}
VOCI = {"D2_D5_D91_D61_M_D995": "pressione_fiscale", "D2": "imposte_indirette", "D5": "imposte_dirette",
        "D61": "contributi_sociali", "D611C": "contributi_datori", "D613CE": "contributi_dipendenti",
        "D613CS": "contributi_autonomi"}


def eurostat(q: str) -> pd.DataFrame:
    r = requests.get(API + q, timeout=90)
    r.raise_for_status()
    j = r.json()
    cat = [sorted(j["dimension"][i]["category"]["index"], key=j["dimension"][i]["category"]["index"].get) for i in j["id"]]
    righe = [dict(zip(j["id"], x), valore=j["value"].get(str(n))) for n, x in enumerate(itertools.product(*cat))]
    d = pd.DataFrame(righe).dropna(subset=["valore"])
    if d.empty:
        raise RuntimeError(f"Eurostat: nessun valore per {q}")
    d["anno"] = d["time"].astype(int)
    return d


def main() -> int:
    q_tax = "gov_10a_taxag?geo=IT&sector=S13_S212&unit=PC_GDP&sinceTimePeriod=2017&" + "&".join(f"na_item={v}" for v in VOCI)
    tax = eurostat(q_tax)
    tax["voce"] = tax.na_item.map(VOCI)
    assert set(tax.voce) == set(VOCI.values()), "voci mancanti"
    salva(tax[["anno", "voce", "valore"]], "10g_pressione_fiscale_voci", "Eurostat, gov_10a_taxag", API + q_tax, "% del PIL, Italia", area=AREA)

    q_red = "tepsr_wc310?sinceTimePeriod=2017&geo=IT&geo=DE&geo=FR&geo=ES&geo=EU27_2020&geo=EA21"
    red = eurostat(q_red)
    salva(red[["geo", "anno", "valore"]], "10g_reddito_reale_famiglie", "Eurostat, tepsr_wc310", API + q_red,
          "reddito lordo disponibile reale delle famiglie per abitante, 2008=100; al netto di imposte e contributi", area=AREA)

    q_ipca = "prc_hicp_aind?unit=INX_A_AVG&coicop=CP00&geo=IT&geo=DE&geo=FR&geo=ES&sinceTimePeriod=2017"
    ipca = eurostat(q_ipca).pivot(index="anno", columns="geo", values="valore")
    tw = pd.read_csv(SERIE / "10e_ocse_taxing_wages.csv")
    iso = {"ITA": "IT", "FRA": "FR", "DEU": "DE", "ESP": "ES"}
    anni, effetti = [], []
    for (tipo, (f, p, c)), (o, g) in itertools.product(TIPI.items(), iso.items()):
        t = tw[(tw.paese == o) & (tw.famiglia == f) & (tw.salario_principale == p) & (tw.salario_coniuge == c)].set_index("anno")
        x = pd.DataFrame({"lordo": t.lordo, "netto": t.netto_dopo_imposte_e_prestazioni, "ipca": ipca[g],
                          "contributi_pct": t.aliquota_contributi_lavoratore_pct, "irpef_pct": t.aliquota_media_imposta_reddito_pct,
                          "prelievo_netto_pct": t.aliquota_netta_personale_pct, "cuneo_pct": t.cuneo_fiscale_pct}).dropna()
        x = x[x.index >= 2017]
        ultimo = int(x.index.max())
        x["netto_reale"] = x.netto * x.ipca[ultimo] / x.ipca  # ai prezzi dell'ultimo anno
        x["netto_reale_2017_100"] = 100 * x.netto_reale / x.netto_reale[2017]
        anni.append(x.round(2).rename_axis("anno").reset_index().assign(paese=g, tipo=tipo))
        for gov, (a, b) in GOVERNI.items():
            b = b or ultimo
            ln = lambda s: 100 * math.log(s[b] / s[a])
            e = {"paese": g, "tipo": tipo, "governo": gov, "da": a, "a": b, "stipendio_lordo": ln(x.lordo), "prezzi": -ln(x.ipca),
                 "tasse_contributi_sussidi": ln(x.netto / x.lordo), "netto_reale": ln(x.netto / x.ipca),
                 "netto_reale_pct": 100 * (x.netto_reale[b] / x.netto_reale[a] - 1),
                 "euro_anno": x.netto_reale[b] - x.netto_reale[a], "prezzi_anno": ultimo}
            assert abs(e["stipendio_lordo"] + e["prezzi"] + e["tasse_contributi_sussidi"] - e["netto_reale"]) < 1e-9
            effetti.append(e)
    nota = "lavoratori tipo OCSE; netto dopo IRPEF, addizionali, contributi del lavoratore e sussidi familiari; prezzi IPCA"
    salva(pd.concat(anni), "10g_netto_reale_anni", "OCSE Taxing Wages ed Eurostat prc_hicp_aind", API + q_ipca, nota, area=AREA)
    eff = pd.DataFrame(effetti).round(4)  # il sito arrotonda una volta sola
    salva(eff, "10g_netto_reale_governi", "OCSE Taxing Wages ed Eurostat prc_hicp_aind", API + q_ipca,
          nota + "; effetti in punti logaritmici, additivi", area=AREA)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
