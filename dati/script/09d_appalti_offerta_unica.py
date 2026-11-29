"""Area 09 (PA): prezzi degli acquisti. Quanto si paga in più quando a una gara arriva una sola offerta?

Metodo «offerta unica» (indicatore della Commissione europea nel Single Market Scoreboard sugli appalti): si confronta il
ribasso ottenuto nelle gare con una sola offerta con il ribasso mediano delle gare simili (stesso tipo di contratto,
stessa divisione CPV, stessa classe di importo, stesso criterio) in cui le offerte sono state due o più. La differenza,
applicata all'importo a base di gara, stima il prezzo pagato in più per la mancanza di concorrenza.

Perimetro: gare con CIG pubblicate nel primo semestre 2025 con procedura aperta, ristretta, negoziata con indizione
(settori speciali) o altre procedure di gara, importo del lotto da 40.000 euro, non derivate da accordi quadro, già
aggiudicate con esito noto (numero di offerte ammesse e ribasso tra 0 e 80%). Esclusi i farmaci (CPV 336), dove
l'offerta unica dipende spesso dal brevetto, e le procedure negoziate senza pubblicazione, che la legge ammette per
fornitore unico o urgenza. Non è una prova di spreco: una gara può avere un'offerta sola per buone ragioni.

Esecuzione: python 09d_appalti_offerta_unica.py   (dalla cartella dati/script; scarica circa 290 MB)
Fonte: ANAC, open data «CIG 2025» (mesi 01-06) e «Aggiudicazioni» (file completo).
Scrive dati/serie/09d_appalti_offerta_unica_*.csv e le registra in _registro_09d.csv.
"""
from __future__ import annotations

import io
import sys
import zipfile

import numpy as np
import pandas as pd
import requests

from fonti import salva

B = "https://dati.anticorruzione.it/opendata/download/dataset/"
MESI = ["01", "02", "03", "04", "05", "06"]
URL_CIG = [B + f"cig-2025/filesystem/cig_csv_2025_{m}.zip" for m in MESI]
URL_AGG = B + "aggiudicazioni/filesystem/aggiudicazioni_csv.zip"
UA = {"User-Agent": "Mozilla/5.0 (GovernAI ricerca; dati pubblici ANAC)"}
GARE = ["PROCEDURA APERTA", "PROCEDURA RISTRETTA", "PROCEDURA NEGOZIATA CON PREVIA INDIZIONE DI GARA (SETTORI SPECIALI)",
        "PROCEDURA DI GARA", "ALTRA PROCEDURA A FASE UNICA", "ALTRA PROCEDURA A PIU' FASI"]
COL_CIG = ["cig", "cig_accordo_quadro", "importo_lotto", "oggetto_principale_contratto", "tipo_scelta_contraente",
           "cod_cpv", "sezione_regionale"]
COL_AGG = ["cig", "esito", "numero_offerte_ammesse", "num_imprese_offerenti", "ribasso_aggiudicazione", "criterio_aggiudicazione"]
QUOTE = {"prudente": 0.25, "centrale": 0.5, "alto": 1.0}   # quota delle gare con offerta unica che trova concorrenza


def zip_csv(url: str, colonne: list[str]) -> pd.DataFrame:
    r = requests.get(url, headers=UA, timeout=1800)
    r.raise_for_status()
    z = zipfile.ZipFile(io.BytesIO(r.content))
    return pd.read_csv(z.open(z.namelist()[0]), sep=";", dtype=str, usecols=colonne)


def main() -> int:
    d = pd.concat([zip_csv(u, COL_CIG) for u in URL_CIG]).drop_duplicates("cig")
    d = d[d.tipo_scelta_contraente.isin(GARE) & d.cig_accordo_quadro.isna()]
    d["imp"] = pd.to_numeric(d.importo_lotto, errors="coerce")
    d = d[(d.imp >= 40000) & ~d.cod_cpv.fillna("").str.startswith("336")]
    a = zip_csv(URL_AGG, COL_AGG)
    a = a[a.cig.isin(set(d.cig))].drop_duplicates("cig", keep="last")
    m = d.merge(a, on="cig")
    for c in ["numero_offerte_ammesse", "num_imprese_offerenti", "ribasso_aggiudicazione"]:
        m[c] = pd.to_numeric(m[c], errors="coerce")
    m["offerte"] = m.numero_offerte_ammesse.fillna(m.num_imprese_offerenti)
    m = m[(m.esito == "AGGIUDICATA") & m.offerte.between(1, 500) & m.ribasso_aggiudicazione.between(0, 80)].copy()
    m["tipo"] = m.oggetto_principale_contratto.str.capitalize()
    m["cpv2"] = m.cod_cpv.str[:2]
    m["classe"] = pd.cut(m.imp, [4e4, 1.5e5, 1e6, 5.538e6, 1e13], right=False,
                         labels=["40.000-150.000", "150.000-1 mln", "1-5,5 mln", "oltre 5,5 mln"])
    m["criterio"] = np.where(m.criterio_aggiudicazione.str.contains("MINOR PREZZO", na=False), "prezzo", "qualità")
    m["unica"] = m.offerte == 1

    conc = m[~m.unica]
    k1, k2 = ["tipo", "cpv2", "classe", "criterio"], ["tipo", "classe"]
    r1 = conc.groupby(k1, observed=True).ribasso_aggiudicazione.agg(["median", "count"]).reset_index()
    r2 = conc.groupby(k2, observed=True).ribasso_aggiudicazione.median().rename("med2").reset_index()
    u = m[m.unica].merge(r1, on=k1, how="left").merge(r2, on=k2, how="left")
    u["ribasso_concorrenza"] = np.where(u["count"] >= 10, u["median"], u.med2)   # almeno 10 gare simili, se no tipo e classe
    u["gap"] = (u.ribasso_concorrenza - u.ribasso_aggiudicazione).clip(lower=0)
    u["in_piu"] = u.imp * u.gap / 100
    m = m.merge(u[["cig", "in_piu"]], on="cig", how="left").fillna({"in_piu": 0})

    def riassunto(g: pd.DataFrame, et: dict) -> dict:
        un = g[g.unica]
        r = {**et, "gare": len(g), "valore_mld": round(g.imp.sum() / 1e9, 3),
             "gare_offerta_unica": len(un), "quota_offerta_unica_pct": round(100 * len(un) / max(len(g), 1), 1),
             "valore_offerta_unica_mld": round(un.imp.sum() / 1e9, 3),
             "ribasso_mediano_offerta_unica": round(un.ribasso_aggiudicazione.median(), 2) if len(un) else None,
             "ribasso_mediano_concorrenza": round(g[~g.unica].ribasso_aggiudicazione.median(), 2) if (~g.unica).any() else None,
             "pagato_in_piu_semestre_mld": round(g.in_piu.sum() / 1e9, 3)}
        for k, q in QUOTE.items():
            r[f"risparmio_{k}_anno_mld"] = round(2 * q * g.in_piu.sum() / 1e9, 3)
        return r

    tot = [riassunto(m, {"gruppo": "Totale"})] + [riassunto(g, {"gruppo": t}) for t, g in m.groupby("tipo")]
    reg = sorted((riassunto(g, {"regione": r.replace("SEZIONE REGIONALE ", "").title()}) for r, g in m.groupby("sezione_regionale")),
                 key=lambda x: -x["pagato_in_piu_semestre_mld"])
    cl = [riassunto(g, {"classe": str(c)}) for c, g in m.groupby("classe", observed=True)]
    off = m.groupby(m.offerte.clip(upper=10)).ribasso_aggiudicazione.agg(["median", "count"]).reset_index()
    off.columns = ["offerte_fino_a_10", "ribasso_mediano", "gare"]
    fonte = "ANAC, open data CIG 2025 (gennaio-giugno) e Aggiudicazioni"
    url = " ".join(URL_CIG + [URL_AGG])
    nota = "gare aperte, ristrette e simili da 40.000 euro, esclusi farmaci (CPV 336) e accordi quadro; solo gare già aggiudicate"
    salva(pd.DataFrame(tot), "09d_appalti_offerta_unica_totale", fonte, url, nota, area="09d")
    salva(pd.DataFrame(reg), "09d_appalti_offerta_unica_regioni", fonte, url, nota, area="09d")
    salva(pd.DataFrame(cl), "09d_appalti_offerta_unica_classi", fonte, url, nota, area="09d")
    salva(off, "09d_appalti_ribasso_per_offerte", fonte, url, nota, area="09d")
    print(pd.DataFrame(tot).to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
