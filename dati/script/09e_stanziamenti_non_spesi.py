"""Area 09 (PA): soldi stanziati e non spesi dallo Stato. Quanti sono, e quanti si potrebbero davvero usare?

Metodo: dal Rendiconto generale dello Stato per capitolo (OpenBDAP-RGS) per il 2023, il 2024 e il 2025 si cercano i
capitoli di spesa corrente e in conto capitale (titoli I e II) che in tutti e tre gli anni hanno lasciato senza impegno
almeno il 50% dello stanziamento definitivo di competenza (economie), con almeno 5 milioni stanziati ogni anno. Poi si
dividono in tre gruppi, in base al nome del capitolo:
- fondi tecnici e di riserva (fondo di riserva, interessi, anticipazioni di tesoreria, fondi da ripartire), che per
  costruzione non si spendono tutti;
- diritti e spese su domanda (cassa integrazione, pensioni, indennizzi, rimborsi), che si spendono solo se arrivano
  le domande;
- programmi e interventi, l'unico gruppo dove un taglio libera risorse senza toccare diritti o margini di sicurezza.
Avvertenza: le economie sono soldi già non spesi, quindi non peggiorano il deficit. Tagliarli libera spazio nel
bilancio per altre spese, ma migliora il deficit solo per la parte che le previsioni contavano come spesa.

Esecuzione: python 09e_stanziamenti_non_spesi.py   (dalla cartella dati/script)
Fonte: OpenBDAP-RGS, «Rendiconto Pubblicato Elaborabile Spese Capitolo» 2023, 2024, 2025.
Scrive dati/serie/09e_stanziamenti_non_spesi_*.csv e le registra in _registro_09e.csv.
"""
from __future__ import annotations

import io
import re
import sys

import pandas as pd
import requests

from fonti import salva

API = "https://bdap-opendata.rgs.mef.gov.it/SpodCkanApi/api/3/action/package_search?q=rendiconto%20pubblicato%20elaborabile&rows=100"
ANNI = (2023, 2024, 2025)
V = ["Previsioni Definitive CP", "Pagato CP", "Totale CP", "Economie-Maggiori Spese CP", "RS al 31/12",
     "Previsioni Definitive RS", "Pagato RS"]
SOGLIA, MINIMO = 0.5, 5e6


def categoria(nome: str) -> str:
    if re.search(r"RISERVA|INTERESSI|RICORSO AL MERCATO|ANTICIPAZION|INDIFFERIBIL|DA RIPARTIRE|RIACCERTAMENTO|"
                 r"PROVVEDIMENTI LEGISLATIVI IN CORSO|RECEPIMENTO DELLA NORMATIVA|INTERVENTI STRUTTURALI DI POLITICA|"
                 r"CESSIONI DI VALUTA|DIFFERENZE DI CAMBIO", nome):
        return "fondi tecnici e di riserva"
    if re.search(r"INTEGRAZIONE SALARIALE|CASSA INTEGRAZIONE|PENSION|INDENNIZZ|RISARCIMENT|TRANSAZION|VINCITE|RIMBORSO|"
                 r"ONERI RELATIVI ALLA TUTELA|INDENNITA|ASSEGNI VITALIZI|CONTENZIOSO|SOSPENSIONI DEI TERMINI|ESENZIONE|"
                 r"RISCATTO|RICONGIUNZIONE|INFORTUN|CONTRIBUTI IN CONTO INTERESSI|COMPETENZE FISSE", nome):
        return "diritti e spese su domanda"
    return "programmi e interventi"


def main() -> int:
    pacchetti = requests.get(API, timeout=120).json()["result"]["results"]
    fr, urls = [], []
    for anno in ANNI:
        p = next(x for x in pacchetti if x["name"] == f"spd_rnd_spe_elb_cap_01_{anno}")
        url = next(r["url"] for r in p["resources"] if "datastore/dump" in (r.get("url") or "")).replace("http://", "https://")
        urls.append(url)
        r = requests.get(url, timeout=600)
        r.raise_for_status()
        d = pd.read_csv(io.BytesIO(r.content), sep=";", dtype=str, encoding="latin-1")
        d.columns = [c.replace("�", "") for c in d.columns]
        fr.append(d)
    d = pd.concat(fr)
    for c in V:
        d[c] = pd.to_numeric(d[c], errors="coerce")
    d = d[d["Codice Titolo"].isin(["1", "2"])]
    k = ["Amministrazione", "Numero Capitolo di Spesa"]
    g = d.groupby(["Esercizio Finanziario"] + k + ["Capitolo di Spesa", "Codice Titolo"], as_index=False)[V].sum()
    g["economie"] = -g["Economie-Maggiori Spese CP"]

    anni = g.groupby("Esercizio Finanziario").agg(stanziamenti_mld=("Previsioni Definitive CP", "sum"), impegni_mld=("Totale CP", "sum"),
                                                 economie_mld=("economie", "sum"), residui_fine_anno_mld=("RS al 31/12", "sum")).div(1e9).round(2).reset_index()
    st = g.pivot_table(index=k, columns="Esercizio Finanziario", values="Previsioni Definitive CP", aggfunc="sum")
    ec = g.pivot_table(index=k, columns="Esercizio Finanziario", values="economie", aggfunc="sum")
    nome = g.drop_duplicates(k, keep="last").set_index(k)[["Capitolo di Spesa", "Codice Titolo"]]
    cron = ((ec / st >= SOGLIA) & (st >= MINIMO)).all(axis=1)
    c = nome.join(pd.DataFrame({"stanziamento_medio_mln": st.mean(axis=1) / 1e6, "economie_medie_mln": ec.mean(axis=1) / 1e6}))
    c = c[cron.reindex(c.index, fill_value=False)]
    c["gruppo"] = c["Capitolo di Spesa"].map(categoria)
    c = c.reset_index().sort_values("economie_medie_mln", ascending=False).round(2)
    gruppi = c.groupby("gruppo").agg(capitoli=("Capitolo di Spesa", "count"), economie_medie_mld=("economie_medie_mln", lambda x: round(x.sum() / 1e3, 2))).reset_index()

    fonte = "OpenBDAP-RGS, Rendiconto Pubblicato Elaborabile Spese Capitolo 2023, 2024, 2025"
    nota = "titoli I e II; capitoli con economie almeno 50% dello stanziamento e almeno 5 mln in tutti e tre gli anni"
    salva(anni, "09e_stanziamenti_non_spesi_anni", fonte, " ".join(urls), "titoli I e II, miliardi di euro", area="09e")
    salva(gruppi, "09e_stanziamenti_non_spesi_gruppi", fonte, " ".join(urls), nota, area="09e")
    salva(c, "09e_stanziamenti_non_spesi_capitoli", fonte, " ".join(urls), nota, area="09e")
    print(anni.to_string(index=False)); print(gruppi.to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
