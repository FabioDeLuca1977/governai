"""Area 09 (PA): opere pubbliche fuori tempo e fuori costo (Monitoraggio Opere Pubbliche, MOP-BDAP).

Due misure sulle opere concluse:
1. Tempi: data di fine dei lavori effettiva contro quella prevista (ritardo oltre 30 giorni, durata effettiva su
   prevista), per classe di costo.
2. Costi: per le opere con una sola gara, costo finale dei lavori contro l'importo aggiudicato e contro la base
   d'asta. La differenza misura quanto le modifiche in corso d'opera (varianti) si riprendono del ribasso di gara.
Avvertenza: nel MOP i valori «previsti» possono essere aggiornati durante l'opera, quindi il confronto previsto/
effettivo sottostima gli scostamenti; per questo il costo si confronta anche con l'aggiudicazione, che è fissata.

I dati sono 42 file (progetti e gare per 21 territori, circa 1,6 GB). Lo script NON li scarica nel controllo
automatico: va lanciato a mano con --completo (scarica) oppure con --cartella DIR (usa file già scaricati con i nomi
del portale, es. spd_mop_prg_mon_reg10_01_9999.csv).
Esecuzione: python 09f_opere_scostamenti.py --completo   (dalla cartella dati/script)
Fonte: OpenBDAP-RGS, «Progetti Opere Pubbliche MOP» e «Gare Opere Pubbliche MOP» (dati osservati al 30/10/2026).
Scrive dati/serie/09f_opere_*.csv e le registra in _registro_09f.csv.
"""
from __future__ import annotations

import argparse
import io
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import requests

from fonti import salva

API = "https://bdap-opendata.rgs.mef.gov.it/SpodCkanApi/api/3/action/package_search?q=Opere%20Pubbliche%20MOP&rows=300"
C_PRG = ["Codice CUP", "Inizio esecuzione prevista", "Fine esecuzione prevista", "Inizio esecuzione effettiva",
         "Fine esecuzione effettiva", "Costo Lavori Previsto", "Costo Lavori Effettivo"]
C_GAR = ["Codice CUP", "Codice CIG", "Importo Base d'Asta", "Importo Aggiudicazione"]
OSSERVATI = pd.Timestamp("2026-10-30")


def leggi(sorgente, colonne: list[str]) -> pd.DataFrame:
    d = pd.read_csv(sorgente, sep=";", dtype=str, encoding="latin-1", usecols=lambda c: c.replace("�", "") in colonne)
    d.columns = [c.replace("�", "") for c in d.columns]
    return d


def carica(tipo: str, colonne: list[str], cartella: Path | None) -> pd.DataFrame:
    if cartella:
        return pd.concat(leggi(f, colonne) for f in sorted(cartella.glob(f"spd_mop_{tipo}_mon_reg*_01_9999.csv")))
    fr = []
    for p in requests.get(API, timeout=120).json()["result"]["results"]:
        if f"_{tipo}_" not in p["name"]:
            continue
        url = next(r["url"] for r in p["resources"] if "datastore/dump" in (r.get("url") or "")).replace("http://", "https://")
        r = requests.get(url, timeout=1800)
        r.raise_for_status()
        fr.append(leggi(io.BytesIO(r.content), colonne))
    return pd.concat(fr)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--completo", action="store_true", help="scarica i 42 file dal portale (circa 1,6 GB)")
    ap.add_argument("--cartella", type=Path, help="usa i file già scaricati in questa cartella")
    a = ap.parse_args()
    if not a.completo and not a.cartella:
        print("09f: dati pesanti (1,6 GB), non aggiornati nel controllo automatico; lanciare con --completo o --cartella")
        return 0

    p = carica("prg", C_PRG, a.cartella).drop_duplicates("Codice CUP")
    for c in C_PRG[1:5]:
        p[c] = pd.to_datetime(p[c], errors="coerce")
    for c in C_PRG[5:]:
        p[c] = pd.to_numeric(p[c], errors="coerce")
    c = p.dropna(subset=C_PRG[1:5])
    c = c[(c["Fine esecuzione effettiva"] <= OSSERVATI) & (c["Fine esecuzione effettiva"] >= pd.Timestamp("2010-01-01"))].copy()
    c["ritardo"] = (c["Fine esecuzione effettiva"] - c["Fine esecuzione prevista"]).dt.days
    c["durp"] = (c["Fine esecuzione prevista"] - c["Inizio esecuzione prevista"]).dt.days
    c["dure"] = (c["Fine esecuzione effettiva"] - c["Inizio esecuzione effettiva"]).dt.days
    c = c[(c.durp > 0) & (c.dure > 0)]
    c["classe"] = pd.cut(c["Costo Lavori Previsto"].fillna(0), [-1, 1, 1e5, 1e6, 5e6, 5e7, 1e13],
                         labels=["costo non indicato", "fino a 100.000", "100.000-1 mln", "1-5 mln", "5-50 mln", "oltre 50 mln"])
    tempi = [{"classe": "Totale", "opere": len(c), "in_ritardo_oltre_30_giorni_pct": round((c.ritardo > 30).mean() * 100, 1),
              "ritardo_mediano_giorni": float(c.ritardo[c.ritardo > 30].median()), "durata_effettiva_su_prevista": round(c.dure.sum() / c.durp.sum(), 2)}]
    for k, g in c.groupby("classe", observed=True):
        tempi.append({"classe": str(k), "opere": len(g), "in_ritardo_oltre_30_giorni_pct": round((g.ritardo > 30).mean() * 100, 1),
                      "ritardo_mediano_giorni": float(g.ritardo[g.ritardo > 30].median()), "durata_effettiva_su_prevista": round(g.dure.sum() / g.durp.sum(), 2)})

    g = carica("gar", C_GAR, a.cartella).drop_duplicates(["Codice CUP", "Codice CIG"])
    for col in C_GAR[2:]:
        g[col] = pd.to_numeric(g[col], errors="coerce")
    ag = g.groupby("Codice CUP").agg(n_gare=("Codice CIG", "count"), base=("Importo Base d'Asta", "sum"), aggiud=("Importo Aggiudicazione", "sum"))
    k = c[(c["Costo Lavori Previsto"] > 0) & (c["Costo Lavori Effettivo"] > 0)].copy()
    k = k[(k["Costo Lavori Effettivo"] / k["Costo Lavori Previsto"]).between(0.2, 5)].set_index("Codice CUP").join(ag, how="inner")
    k = k[(k.aggiud > 0) & (k.base > 0) & (k.n_gare == 1)].copy()
    k["ribasso"] = 1 - k.aggiud / k.base
    k["ea"] = k["Costo Lavori Effettivo"] / k.aggiud
    k = k[k.ea.between(0.3, 4) & k.ribasso.between(0, 0.6)]
    extra = (k["Costo Lavori Effettivo"] - k.aggiud).clip(lower=0)
    riass = np.minimum(extra, k.base - k.aggiud)
    costi = [{"opere_con_una_gara": len(k), "aggiudicato_mld": round(k.aggiud.sum() / 1e9, 2), "ribasso_mediano_pct": round(k.ribasso.median() * 100, 1),
              "oltre_aggiudicazione_piu_5_pct": round((k.ea > 1.05).mean() * 100, 1),
              "oltre_base_asta_pct": round((k["Costo Lavori Effettivo"] > k.base * 1.0001).mean() * 100, 1),
              "costo_in_piu_su_aggiudicato_pct": round(extra.sum() / k.aggiud.sum() * 100, 1),
              "ribasso_ripreso_dalle_varianti_pct": round(riass.sum() / (k.base - k.aggiud).sum() * 100, 1)}]
    fonte = "OpenBDAP-RGS, Monitoraggio Opere Pubbliche (MOP): Progetti e Gare, dati osservati al 30/10/2026"
    nota = "opere concluse tra 2010 e ottobre 2026; costi solo per opere con una gara e dati coerenti"
    salva(pd.DataFrame(tempi), "09f_opere_tempi", fonte, API, nota, area="09f")
    salva(pd.DataFrame(costi), "09f_opere_costi_varianti", fonte, API, nota, area="09f")
    print(pd.DataFrame(tempi).to_string(index=False)); print(pd.DataFrame(costi).T.to_string())
    return 0


if __name__ == "__main__":
    sys.exit(main())
