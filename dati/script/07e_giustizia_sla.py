"""Area 07 (giustizia): quanti uffici rispetterebbero oggi dei livelli di servizio (SLA) candidati.

Metodo: si riusano le serie per ufficio già scaricate da 07b_giustizia_territori.py (Ministero della giustizia,
DG Statistica: durata SICID 2025, durata penale 2025, monitoraggio PNRR al 30/6/2026) e si contano, per ogni soglia
candidata, gli uffici che la rispettano, la quota di procedimenti che vi sono definiti e la quota per Mezzogiorno
(Sud e Isole) e Centro-Nord. Per l'arretrato si calcola anche quante cause andrebbero chiuse perché ogni tribunale
scenda sotto la soglia (somma degli eccessi, tribunale per tribunale).

Avvertenze: la durata è la media dei procedimenti definiti nell'anno, non una percentuale di cause entro un termine
(il Ministero non pubblica per ufficio la distribuzione delle durate civili); la media sale quando un ufficio chiude
cause vecchie. Per questo ogni SLA usa insieme durata e arretrato. Le soglie sono ipotesi di lavoro, non norme.

Esecuzione: python 07e_giustizia_sla.py   (dalla cartella dati/script; prima eseguire 07b_giustizia_territori.py)
Scrive dati/serie/07e_sla_uffici.csv (una riga per tribunale) e dati/serie/07e_sla_soglie.csv (sintesi per soglia),
registrati in _registro_07e.csv.
"""
from __future__ import annotations

import sys

import pandas as pd

from fonti import SERIE, salva

URL = ("https://datiestatistiche.giustizia.it/cmsresources/cms/documents/Durata_SICID_20142025.xlsx; "
       "https://datiestatistiche.giustizia.it/cmsresources/cms/documents/Durata_penale_20142025.xlsx; "
       "https://datiestatistiche.giustizia.it/cmsresources/cms/documents/Monitoraggio_PNRR.xlsx")
FONTE = ("Ministero della giustizia, DG Statistica: durata SICID 2025, durata penale 2025, monitoraggio PNRR "
         "I semestre 2026 (serie 07b_*); elaborazione GovernAI")
SUD = {"Sud", "Isole"}


def chiave(d: pd.DataFrame) -> pd.DataFrame:
    """Le sedi sono scritte in modo diverso nei file del Ministero (es. «Vallo Della Lucania»): si unisce su una chiave."""
    d = d.copy()
    d["k"] = d.sede.str.split("/").str[0].str.lower().str.replace(r"[^a-z]", "", regex=True)
    return d


def tribunali() -> pd.DataFrame:
    civ = pd.read_csv(SERIE / "07b_durata_civile_uffici.csv")
    civ = civ[(civ.tipo_ufficio == "Tribunale") & (civ.materia == "Civile ordinario")]
    civ = civ[["ripartizione", "distretto", "sede", "definiti_2025", "durata_gg_2019", "durata_gg_2025"]]
    pen = pd.read_csv(SERIE / "07b_durata_penale_uffici.csv")
    pen = pen[(pen.ufficio == "Tribunale") & (pen.sezione == "Dibattimento monocratico")]
    pen = pen[["sede", "definiti_2025", "definiti_oltre_2_anni", "durata_media_gg"]].rename(
        columns={"definiti_2025": "pen_mono_definiti_2025", "definiti_oltre_2_anni": "pen_mono_oltre_2_anni",
                 "durata_media_gg": "pen_mono_durata_gg"})
    pnd = pd.read_csv(SERIE / "07b_pendenze_arretrato_uffici.csv")
    pnd = pnd[(pnd.tipo_ufficio == "Tribunale") & (pnd.anno == 2026)][["sede", "civ_pendenti", "civ_arretrato_pinto"]]
    t = chiave(civ).merge(chiave(pen).drop(columns="sede"), on="k", how="left").merge(
        chiave(pnd).drop(columns="sede"), on="k", how="left").drop(columns="k")
    t["mezzogiorno"] = t.ripartizione.isin(SUD)
    t["quota_arretrato"] = t.civ_arretrato_pinto / t.civ_pendenti
    t["pen_mono_quota_oltre_2_anni"] = t.pen_mono_oltre_2_anni / t.pen_mono_definiti_2025
    return t


def appello() -> pd.DataFrame:
    civ = pd.read_csv(SERIE / "07b_durata_civile_uffici.csv")
    civ = civ[(civ.tipo_ufficio == "Corte d'appello") & (civ.materia == "Civile ordinario")]
    civ = civ[["ripartizione", "sede", "definiti_2025", "durata_gg_2025"]]
    pnd = pd.read_csv(SERIE / "07b_pendenze_arretrato_uffici.csv")
    pnd = pnd[(pnd.tipo_ufficio == "Corte d'appello") & (pnd.anno == 2026)][["sede", "civ_pendenti", "civ_arretrato_pinto"]]
    pen = pd.read_csv(SERIE / "07b_durata_penale_uffici.csv")
    pen = pen[pen.ufficio == "Corte di Appello"][["sede", "definiti_2025", "definiti_oltre_2_anni"]].rename(
        columns={"definiti_2025": "pen_definiti", "definiti_oltre_2_anni": "pen_oltre_2"})
    a = chiave(civ).merge(chiave(pnd).drop(columns="sede"), on="k", how="left").merge(
        chiave(pen).drop(columns="sede"), on="k", how="left").drop(columns="k")
    a["mezzogiorno"] = a.ripartizione.isin(SUD)
    a["quota_arretrato"] = a.civ_arretrato_pinto / a.civ_pendenti
    a["pen_quota_oltre_2_anni"] = a.pen_oltre_2 / a.pen_definiti
    return a


def conta(nome: str, d: pd.DataFrame, ok: pd.Series, peso: str, eccesso: float | None = None) -> dict:
    v = d[ok.notna()]
    ok = ok[ok.notna()].astype(bool)
    r = {"soglia": nome, "uffici": len(v), "uffici_che_la_rispettano": int(ok.sum()),
         "quota_uffici": round(ok.mean(), 3),
         "quota_procedimenti_in_uffici_ok": round(v.loc[ok, peso].sum() / v[peso].sum(), 3),
         "quota_uffici_ok_mezzogiorno": round(ok[v.mezzogiorno].mean(), 3),
         "quota_uffici_ok_centro_nord": round(ok[~v.mezzogiorno].mean(), 3),
         "uffici_fuori_soglia_nel_mezzogiorno": int((~ok & v.mezzogiorno).sum())}
    r["cause_da_chiudere_per_rientrare"] = int(round(eccesso)) if eccesso is not None else None
    return r


def main() -> int:
    t, a = tribunali(), appello()
    ecc = lambda d, s: (d.civ_arretrato_pinto - s * d.civ_pendenti).clip(lower=0).sum()
    righe = [
        conta("Tribunale, civile ordinario: durata media 2025 <= 2 anni (730 gg)", t, t.durata_gg_2025 <= 730, "definiti_2025"),
        conta("Tribunale, civile ordinario: durata media 2025 <= 3 anni (1.095 gg, termine Pinto)", t, t.durata_gg_2025 <= 1095, "definiti_2025"),
        conta("Tribunale, civile ordinario: durata media 2019 <= 3 anni (confronto)", t, t.durata_gg_2019 <= 1095, "definiti_2025"),
        conta("Tribunale civile: arretrato Pinto <= 10% dei pendenti (30/6/2026)", t, t.quota_arretrato <= 0.10, "civ_pendenti", ecc(t, 0.10)),
        conta("Tribunale civile: arretrato Pinto <= 20% dei pendenti (30/6/2026)", t, t.quota_arretrato <= 0.20, "civ_pendenti", ecc(t, 0.20)),
        conta("Tribunale civile: arretrato Pinto <= 5% dei pendenti (30/6/2026)", t, t.quota_arretrato <= 0.05, "civ_pendenti", ecc(t, 0.05)),
        conta("Tribunale civile, SLA combinato: durata <= 3 anni E arretrato <= 20%", t,
              (t.durata_gg_2025 <= 1095) & (t.quota_arretrato <= 0.20), "definiti_2025"),
        conta("Tribunale civile, SLA combinato: durata <= 2 anni E arretrato <= 10%", t,
              (t.durata_gg_2025 <= 730) & (t.quota_arretrato <= 0.10), "definiti_2025"),
        conta("Tribunale penale monocratico: <= 20% dei definiti 2025 dopo oltre 2 anni", t,
              (t.pen_mono_quota_oltre_2_anni <= 0.20).where(t.pen_mono_quota_oltre_2_anni.notna()), "pen_mono_definiti_2025"),
        conta("Tribunale penale monocratico: <= 33% dei definiti 2025 dopo oltre 2 anni (media nazionale)", t,
              (t.pen_mono_quota_oltre_2_anni <= 0.33).where(t.pen_mono_quota_oltre_2_anni.notna()), "pen_mono_definiti_2025"),
        conta("Corte d'appello, civile ordinario: durata media 2025 <= 2 anni (termine Pinto)", a, a.durata_gg_2025 <= 730, "definiti_2025"),
        conta("Corte d'appello civile: arretrato Pinto <= 20% dei pendenti (30/6/2026)", a, a.quota_arretrato <= 0.20, "civ_pendenti", ecc(a, 0.20)),
        conta("Corte d'appello penale: <= 20% dei definiti 2025 dopo oltre 2 anni", a,
              (a.pen_quota_oltre_2_anni <= 0.20).where(a.pen_quota_oltre_2_anni.notna()), "pen_definiti"),
    ]
    sintesi = pd.DataFrame(righe)
    t["sla_civile_3anni_20pc"] = (t.durata_gg_2025 <= 1095) & (t.quota_arretrato <= 0.20)
    t["sla_civile_2anni_10pc"] = (t.durata_gg_2025 <= 730) & (t.quota_arretrato <= 0.10)
    out = t.round({"quota_arretrato": 3, "pen_mono_quota_oltre_2_anni": 3, "durata_gg_2025": 0, "durata_gg_2019": 0,
                   "pen_mono_durata_gg": 0}).sort_values("quota_arretrato", ascending=False)
    salva(out, "07e_sla_uffici", FONTE, URL, "una riga per tribunale (140): durata civile ordinaria 2019 e 2025, "
          "arretrato Pinto al 30/6/2026, penale monocratico 2025, esito di due SLA candidati", area="07e")
    salva(sintesi, "07e_sla_soglie", FONTE, URL, "quota di uffici e di procedimenti che rispettano soglie candidate; "
          "cause_da_chiudere = somma degli eccessi di arretrato rispetto alla soglia", area="07e")
    pd.set_option("display.width", 250)
    print(sintesi.to_string(index=False))
    print("\nTribunali che mancano lo SLA combinato 3 anni / 20%:")
    print(out[~out.sla_civile_3anni_20pc][["sede", "distretto", "durata_gg_2025", "quota_arretrato"]].to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
