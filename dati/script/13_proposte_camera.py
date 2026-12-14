"""Progetti di legge presentati alla Camera (XIX legislatura), con il gruppo del primo firmatario.

Serve alla pagina «Promesse e voti»: una promessa mai votata può essere stata almeno proposta.
  - il gruppo è quello del primo firmatario nel periodo in cui ha presentato il testo, letto dalle schede ufficiali
    delle votazioni (una ogni tre mesi circa); se non compare in nessuna scheda resta vuoto;
  - non si salvano i nomi dei deputati;
  - ci sono solo i testi presentati alla Camera o arrivati dal Senato, non quelli fermi al Senato.

Fonti: Camera dei deputati, dati aperti (atto-19) e schede ufficiali delle votazioni.
Va eseguito dopo 12_voti_camera.py, da cui prende l'elenco dei voti.
"""
from __future__ import annotations

import html
import importlib
import re
import time

import pandas as pd

from fonti import SERIE, _get, salva

voti = importlib.import_module("12_voti_camera")
norma = lambda x: re.sub(r"[^A-Z]", "", voti.html.unescape(x).upper().translate(str.maketrans("ÀÁÈÉÌÍÒÓÙÚÇ", "AAEEIIOOUUC")))


def gruppi() -> pd.DataFrame:
    """Gruppo di ogni deputato nelle votazioni campione (solo in memoria)."""
    v = pd.read_csv(SERIE / "12_voti_camera.csv", dtype={"id": str}, keep_default_na=False).sort_values(["data", "presenti"])
    v["periodo"] = pd.PeriodIndex(v.data, freq="Q").astype(str)
    righe = []
    for r in v.groupby("periodo").tail(1).itertuples():
        t = _get(voti.SCHEDA.format(f"{int(r.id[:-3])}_{int(r.id[-3:])}"), timeout=60).text
        for riga in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S):
            c = [html.unescape(re.sub("<[^>]+>", "", x)).strip() for x in re.findall(r"<td[^>]*>(.*?)</td>", riga, re.S)]
            if len(c) == 3 and c[1]:
                righe.append((norma(c[0]), r.data, c[1]))
        time.sleep(1)
    return pd.DataFrame(righe, columns=["nome", "data", "gruppo"])


def main() -> None:
    campi = {"title", "date", "iniziativa", "creator", "primo_firmatario", "description"}
    g = {n: list(zip(t.data, t.gruppo)) for n, t in gruppi().groupby("nome")}
    righe = []
    for uri, r in voti.leggi_rdf("atto", campi).items():
        m = re.search(rf"attocamera\.rdf/ac{voti.LEG}_(\d+)$", uri)
        if not m or not r.get("title"):
            continue
        t = voti.pulisci(max(r["title"], key=len))
        v = re.search(r'"(.+)"', t)
        d = r["date"][0] if r.get("date") else ""
        data = f"{d[:4]}-{d[4:6]}-{d[6:8]}"
        iniziativa = voti.pulisci(r["iniziativa"][0]) if r.get("iniziativa") else ""
        senato = bool(re.match(r"S\. ?\d+", t))
        gr = ""
        if iniziativa == "Parlamentare" and not senato and r.get("creator"):
            storia = g.get(norma(voti.pulisci(r["creator"][0])), [])
            if storia:
                gr = min(storia, key=lambda x: abs((pd.Timestamp(x[0]) - pd.Timestamp(data)).days))[1]
        leggi = [x[0] for x in (re.search(r"Legge (?:costituzionale )?(?:n\. )?\d+ del \d{1,2} \w+ \d{4}", voti.pulisci(y)) for y in r.get("description", [])) if x]
        righe.append({"atto": int(m[1]), "data": data, "iniziativa": iniziativa, "dal_senato": int(senato), "gruppo": gr,
                      "titolo": v[1] if v else t, "legge": leggi[0] if leggi else "",
                      "link": f"https://www.camera.it/leg19/126?tab=&leg=19&idDocumento={m[1]}"})
    d = pd.DataFrame(righe).sort_values("atto")
    p = d[(d.iniziativa == "Parlamentare") & (d.dal_senato == 0)]
    print(len(d), "parlamentari della Camera", len(p), "senza gruppo", int((p.gruppo == "").sum()))
    print(p.gruppo.value_counts().to_string())
    assert (p.gruppo == "").mean() < 0.05, "troppi firmatari senza gruppo"
    salva(d, "13_proposte_camera", "Camera dei deputati, dati aperti, atti; gruppo dalle schede delle votazioni", voti.DUMP.format("atto"), area="13",
          nota="Progetti di legge della XIX legislatura; gruppo del primo firmatario al momento della presentazione; nessun nome")


if __name__ == "__main__":
    main()
