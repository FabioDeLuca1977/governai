"""Scheda «Il tuo Comune»: gli stessi dati ufficiali per tutti i Comuni italiani (regola: temi/comuni_regola.md).

Scrive dati/serie/15_comuni.csv (un Comune per riga) e la registra in _registro_15.csv. Le fonti sono in FONTI.
I codici Istat cambiano (fusioni, nuove province della Sardegna): i file più vecchi si collegano con il codice e, se il
codice non torna, con nome e Regione quando la coppia è unica. I Comuni non collegati restano senza dato.

Esecuzione: python 15_comuni.py   (dalla cartella dati/script). Il primo scarico di IdroGEO dura alcuni minuti.
"""
from __future__ import annotations

import importlib
import io
import json
import re
import sys
import unicodedata
import zipfile
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

from fonti import RAW, _get, salva

U = {
    "elenco": "https://www.istat.it/storage/codici-unita-amministrative/Elenco-comuni-italiani.csv",
    "pop": "https://demo.istat.it/data/posas/POSAS_{}_it_Comuni.zip",
    "variazioni": "https://www.istat.it/storage/codici-unita-amministrative/Variazioni-amministrative-e-territoriali-dal-1991.zip",
    "irpef": "https://www1.finanze.gov.it/finanze/analisi_stat/public/v_4_0_0/contenuti/Redditi_e_principali_variabili_IRPEF_su_base_comunale_CSV_2024.zip",
    "suolo": "https://www.snpambiente.it/wp-content/uploads/2026/10/consumo_suolo_2026_dati_principali-1.xlsx",
    "sisma": "https://rischi.protezionecivile.gov.it/static/4717c6a369cdc298b69730c9d740e39a/classificazione-sismica-aggiornata-maggio-2025.csv",
    "idro": "https://idrogeo.isprambiente.it/api/pir/comuni",
    "censimento": "https://esploradati.istat.it/databrowser/DWL/PERMPOP/MUN/DCSS_ISTR_LAV_PEN_2%20-%20Istruzione,%20lavoro%20e%20spostamenti%20per%20studio%20o%20lavoro%20-%20intero%20ds.csv.zip",
    "giovani": "https://www.istat.it/storage/misura-comune/4-Istruzione.xlsx",
    "sociale": "https://www.istat.it/storage/misura-comune/10b-Servizi-sociali-per-abitante.xlsx",
}


def scarica(url: str, nome: str, pronti: tuple[str, ...] = ()) -> bytes:
    for n in (nome, *pronti):
        if (RAW / n).exists():
            return (RAW / n).read_bytes()
    b = _get(url, timeout=180).content
    (RAW / nome).write_bytes(b)
    return b


def chiave(s: str) -> str:
    s = unicodedata.normalize("NFKD", str(s).split("/")[0]).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]", "", s).replace("j", "i")


def anagrafe() -> pd.DataFrame:
    e = pd.read_csv(io.BytesIO(scarica(U["elenco"], "09h_istat_elenco_comuni.csv")), sep=";", encoding="latin1", dtype=str, keep_default_na=False)  # «None» (Torino) è un Comune
    e = e.iloc[:, [4, 6, 8, 10, 14, 19]]
    e.columns = ["istat", "nome", "rip", "regione", "sigla", "catastale"]
    e["regione"] = e.regione.str.split("/").str[0].str.strip()
    e["zona"] = e.rip.map({"1": "Nord", "2": "Nord", "3": "Centro", "4": "Sud e Isole", "5": "Sud e Isole"})
    return e.drop(columns="rip").set_index("istat")


def collega(an: pd.DataFrame, d: pd.DataFrame, campi: list[str], cosa: str) -> pd.DataFrame:
    """d: colonne istat (6 cifre), nome, regione (facoltativa) e campi. Il nome deve tornare anche quando torna il codice."""
    d = d.copy()
    d["k"] = d.nome.map(chiave) + "|" + (d.regione.map(lambda r: chiave(r)[:6]) if "regione" in d else "")
    ak = an.nome.map(chiave) + "|" + (an.regione.map(lambda r: chiave(r)[:6]) if "regione" in d else "")
    per_cod = d.drop_duplicates("istat").set_index("istat")
    unici = d[~d.k.duplicated(keep=False)].set_index("k")
    doppi = set(ak[ak.duplicated(keep=False)])
    righe = {}
    for i, k in ak.items():
        if i in per_cod.index and per_cod.at[i, "k"][:4] == k[:4]:
            righe[i] = per_cod.loc[i, campi]
        elif k in unici.index and k not in doppi:
            righe[i] = unici.loc[k, campi]
    out = pd.DataFrame(righe).T.reindex(an.index)
    print(f"{cosa}: {len(righe)} Comuni su {len(an)}")
    return out


def popolazione(an: pd.DataFrame) -> pd.DataFrame:
    def anno(a: int) -> pd.DataFrame:
        z = zipfile.ZipFile(io.BytesIO(scarica(U["pop"].format(a), f"15_POSAS_{a}_it_Comuni.zip", ())))  # non il file 09_ già scaricato: nel 2026 era la stima di marzo, i dati definitivi sono del 17 dicembre
        p = pd.read_csv(z.open(z.namelist()[0]), sep=";", skiprows=1, dtype={"Codice comune": str}, encoding="utf-8-sig", keep_default_na=False)
        eta, tot = p.columns[2], next(c for c in p.columns if c in ("Totale", "Totale maschi e femmine"))
        for c in (eta, tot):          # le ultime righe del file sono note di testo
            p[c] = pd.to_numeric(p[c], errors="coerce")
        p = p.dropna(subset=[eta, tot])
        v = p[p[eta] != 999]
        som = lambda m: v[m].groupby("Codice comune")[tot].sum()
        o = pd.DataFrame({"pop": v.groupby("Codice comune")[tot].sum(), "u5": som(v[eta] < 5), "u15": som(v[eta] < 15), "o65": som(v[eta] >= 65)})
        t = p[p[eta] == 999].set_index("Codice comune")[tot].reindex(o.index)
        assert (o["pop"] == t).all(), f"totali diversi nel {a}"
        o["Comune"] = v.groupby("Codice comune").Comune.first()
        o = o.reset_index()
        return o.rename(columns={"Codice comune": "istat", "Comune": "nome"})
    a = collega(an, anno(2026), ["pop", "u5", "u15", "o65"], "popolazione 2026")
    b = collega(an, anno(2019), ["pop"], "popolazione 2019")
    return pd.DataFrame({"abitanti": a["pop"], "abitanti_2019": b["pop"], "var_abitanti": 100 * (a["pop"] / b["pop"] - 1),
                         "quota_u5": 100 * a.u5 / a["pop"], "quota_u15": 100 * a.u15 / a["pop"], "quota_o65": 100 * a.o65 / a["pop"]})


def confini(an: pd.DataFrame) -> pd.DataFrame:
    """1 se dal 2019 il Comune è nato da una fusione, ha assorbito un altro Comune o ne ha perso una parte diventata Comune."""
    z = zipfile.ZipFile(io.BytesIO(scarica(U["variazioni"], "15_istat_variazioni_comuni.zip")))
    d = pd.read_excel(io.BytesIO(z.read(next(n for n in z.namelist() if n.endswith(".xlsx")))), sheet_name=0)
    d = d[(d.Anno >= 2019) & d["Tipo variazione"].isin(["AQES", "CECS", "CS"])]
    cod = d["Codice Comune formato alfanumerico"].astype(int).astype(str).str.zfill(6)
    nomi = set(d["Denominazione Comune"].map(chiave))
    out = pd.DataFrame({"confini_cambiati": (an.index.isin(cod) | (an.nome.map(chiave).isin(nomi) & ~an.nome.map(chiave).duplicated(keep=False))).astype(int)}, index=an.index)
    print(f"confini cambiati dal 2019: {out.confini_cambiati.sum()} Comuni")
    return out


def redditi(an: pd.DataFrame) -> pd.DataFrame:
    z = zipfile.ZipFile(io.BytesIO(scarica(U["irpef"], "10b_irpef_comunale_2024.zip")))
    d = pd.read_csv(z.open(z.namelist()[0]), sep=";", dtype=str, encoding="latin1").set_index("Codice catastale")
    n = lambda c: pd.to_numeric(d[c], errors="coerce")
    o = pd.DataFrame({"reddito_medio": n("Reddito complessivo - Ammontare in euro") / n("Reddito complessivo - Frequenza"),
                      "addizionale_media": n("Addizionale comunale dovuta - Ammontare in euro") / n("Addizionale comunale dovuta - Frequenza")})
    o = o[~o.index.duplicated()]
    out = o.reindex(an.catastale).set_axis(an.index)
    print(f"redditi: {out.reddito_medio.notna().sum()} Comuni")
    return out


def conti(an: pd.DataFrame) -> pd.DataFrame:
    sys.path.insert(0, str(RAW.parent / "script"))
    m = importlib.import_module("09c_comuni_efficienza")
    e = pd.read_excel(io.BytesIO(scarica(m.BASE + m.ENTI, "15_opencivitas_enti_2023.xlsx")), dtype=str)
    com = e[e.TIPOLOGIA_ENTE == "COMUNE"].set_index("USERNAME")
    col = []
    for nome, campo in (("Totale servizi", "tot"), ("Istruzione", "istruzione"), ("Sociale e asili nido", "sociale")):
        w = m.tabella(m.FILE[nome], com[["ENTE", "REGIONE_DES", "PROVINCIA_DES"]])
        x = pd.DataFrame({f"servizi_{campo}": w.DIFF_OUT_PERC})
        if campo == "tot":
            x["spesa_ab"] = w.SPESA_STORICA_PROAB
            x["spesa_vs_standard"] = 100 * (w.SPESA_STORICA / w.FST_RIPROPORZIONATO_BI - 1)
        col.append(x)
    d = pd.concat(col, axis=1)
    d.index = com.COMUNE_CATASTO_COD.reindex(d.index).str.strip()
    d = d[~d.index.duplicated() & d.index.notna()].reindex(an.catastale).set_axis(an.index)
    print(f"spesa e servizi: {d.spesa_ab.notna().sum()} Comuni")
    return d


def pagamenti(an: pd.DataFrame) -> pd.DataFrame:
    h = importlib.import_module("09h_pa_territori")
    t = h.leggi_tp(2025).dropna(subset=["ipa"]).drop_duplicates("ipa").set_index("ipa")
    o = t.tmr.reindex("c_" + an.catastale.str.lower()).set_axis(an.index)
    # circa 170 Comuni hanno un codice IPA fuori standard: si usa l'Indice PA (codice -> Comune), solo per enti chiamati «Comune di ...»
    resto = t[t.ente.str.upper().str.startswith("COMUNE DI ") & ~t.index.isin("c_" + an.catastale.str.lower())].copy()
    resto["istat"] = h.ipa_comune().drop_duplicates("ipa").set_index("ipa").istat.reindex(resto.index)
    resto["nome"] = resto.ente.str.replace(r"^COMUNE DI |\s*\([^()]*\)\s*$", "", regex=True, case=False)
    resto = resto[resto.istat.isin(an.index)]
    resto = resto[resto.nome.map(chiave).str[:4] == resto.istat.map(an.nome).map(chiave).str[:4]].drop_duplicates("istat").set_index("istat")
    o = o.fillna(resto.tmr.reindex(an.index))
    print(f"pagamenti: {o.notna().sum()} Comuni")
    return pd.DataFrame({"ritardo_pagamenti": o})


def rifiuti(an: pd.DataFrame) -> pd.DataFrame:
    a = importlib.import_module("03e_ambiente_territori")
    out = {}
    for anno in (2019, 2024):
        d = a.ru_comunale(anno)
        d = d.rename(columns={"Comune": "nome", "Regione": "regione"})
        d["istat"] = d.IstatComune.astype(str).str.strip().str[-6:]
        out[f"differenziata_{anno}"] = collega(an, d, ["rd_pct"], f"rifiuti {anno}").rd_pct
    return pd.DataFrame(out)


def suolo(an: pd.DataFrame) -> pd.DataFrame:
    d = pd.read_excel(io.BytesIO(scarica(U["suolo"], "03e_ispra_consumo_suolo_2026.xlsx")), "Comuni_2006_2025", keep_default_na=False)
    d = d.rename(columns={"Nome_Comune": "nome", "Nome_Regione": "regione", "Suolo consumato 2025 [%]": "suolo_consumato"})
    d["istat"] = d.PRO_COM.astype(int).astype(str).str.zfill(6)
    return collega(an, d, ["suolo_consumato"], "suolo")


def sisma(an: pd.DataFrame) -> pd.DataFrame:
    b = scarica(U["sisma"], "15_dpc_classificazione_sismica_2025.csv")
    try:
        t = b.decode("utf-8-sig")
    except UnicodeDecodeError:
        t = b.decode("latin1")
    d = pd.read_csv(io.StringIO(t), sep=None, engine="python", dtype=str, keep_default_na=False)
    c = {re.sub(r"[^a-z]", "", x.lower()): x for x in d.columns}
    cod = next(v for k, v in c.items() if "istat" in k or "codcom" in k or "procom" in k)
    nom = next(v for k, v in c.items() if "comune" in k and v != cod)
    reg = next(v for k, v in c.items() if "regione" in k)
    zon = next(v for k, v in c.items() if "zona" in k or "classific" in k)
    d = pd.DataFrame({"istat": d[cod].astype(str).str.replace(r"\.0$", "", regex=True).str.zfill(6), "nome": d[nom], "regione": d[reg], "zona_sismica": d[zon].str.strip()})
    return collega(an, d.dropna(subset=["nome"]), ["zona_sismica"], "zona sismica")


def idro(an: pd.DataFrame) -> pd.DataFrame:
    f = RAW / "15_idrogeo_comuni.json"
    if f.exists():
        d = json.loads(f.read_text(encoding="utf-8"))
    else:
        el = _get(U["idro"]).json()
        campi = ["uid", "nome", "pro_com", "cod_reg", "pop_res021", "pop_res011", "popidp2_p", "popidp3_p", "popfrp3p4p", "pop_idr_p2", "popfr_p3p4"]

        def uno(x: dict) -> dict:
            for prova in range(3):
                try:
                    r = _get(f"{U['idro']}/{x['uid']}", timeout=40).json()
                    return {k: r.get(k) for k in campi} | {"regione": x["breadcrumb"][1]["name"]}
                except Exception:
                    if prova == 2:
                        raise
        with ThreadPoolExecutor(6) as ex:
            d = list(ex.map(uno, el))
        f.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    d = pd.DataFrame(d)
    d["istat"] = d.pro_com.astype(int).astype(str).str.zfill(6)
    d = d.rename(columns={"popfrp3p4p": "pop_frane", "popidp2_p": "pop_alluvioni"})
    return collega(an, d, ["pop_frane", "pop_alluvioni"], "frane e alluvioni")


def censimento() -> pd.DataFrame:
    """Censimento permanente Istat: righe di Comune, totale di sesso e cittadinanza, 15 anni e più (lavoro) e 25-49 anni (titoli di studio).
    Il file intero è 4,6 GB: si legge a blocchi una volta sola e la parte utile resta in dati/raw."""
    f = RAW / "15_censimento_ridotto.csv"
    if not f.exists():
        nome = "15_istat_censimento_istruzione_lavoro.zip"
        if not (RAW / nome).exists():
            scarica(U["censimento"], nome)
        pat = re.compile(rb'^"(?:\d{6}|IT)"\|[^\n]*\|"T"\|"totale"\|"(?:Y_GE15|Y25-49)"\|"[^"\n]*"\|"TOTAL"\|[^\n]*\|"(?:2019|2023|2024)"\|[^\n]*\n', re.M)
        z = zipfile.ZipFile(RAW / nome)
        resto, parti = b"", []
        with z.open(z.infolist()[0]) as h:
            while b := h.read(1 << 25):
                b = resto + b
                k = b.rfind(b"\n") + 1
                resto = b[k:]
                parti += pat.findall(b[:k])
        f.write_bytes(b"".join(parti))
    d = pd.read_csv(f, sep="|", header=None, dtype=str, keep_default_na=False, usecols=[0, 1, 6, 10, 12, 14, 16, 18, 20])
    d.columns = ["istat", "nome", "eta", "titolo", "lavoro", "dest", "motivo", "anno", "v"]
    d = d[(d.dest == "ALL") & (d.motivo == "ALL")]
    return d.assign(v=pd.to_numeric(d.v, errors="coerce"))


def lavoro_studio(an: pd.DataFrame) -> pd.DataFrame:
    d = censimento()
    nomi = d.drop_duplicates("istat").set_index("istat").nome
    lav = d[(d.eta == "Y_GE15") & (d.titolo == "ALL")].pivot_table(index="istat", columns=["anno", "lavoro"], values="v", aggfunc="first")
    stu = d[(d.eta == "Y25-49") & (d.lavoro == "99")].pivot_table(index="istat", columns=["anno", "titolo"], values="v", aggfunc="first")
    o = pd.DataFrame(index=nomi.index)
    for a in ("2019", "2024"):
        o[f"diplomati_{a}"] = 100 * stu[a][["USE_IF", "BL", "ML_RDD"]].fillna(0).sum(axis=1) / stu[a]["ALL"]
    # niente occupati 2019: nel 2022 la serie salta (Cannobio, al confine svizzero: da 34% a 51% in un anno), quindi il confronto non vale
    o["occupati_2024"] = 100 * lav["2024"]["1"] / lav["2024"]["99"]
    o["disoccupati"] = 100 * lav["2023"]["12"].fillna(0) / lav["2023"]["22"]
    campi = list(o.columns)
    o["nome"] = nomi
    return collega(an, o.drop(index="IT").reset_index(names="istat"), campi, "lavoro e studio")


def tavola_istat(url: str, nome: str, foglio: str, anno: int, campo: str) -> pd.DataFrame:
    """Una tavola comunale di «A misura di Comune» (Istat, statistica sperimentale). I segni «-», «.» e «..» sono dati mancanti."""
    x = pd.ExcelFile(io.BytesIO(scarica(url, nome)))
    t = x.parse(next(f for f in x.sheet_names if f.startswith(foglio)), header=3, dtype=object, keep_default_na=False)
    t.columns = [str(c) for c in t.columns]
    t = t[t["Codice comune Istat"].astype(str).str.fullmatch(r"\d{6}")]
    return pd.DataFrame({"istat": t["Codice comune Istat"].astype(str), "nome": t["Denominazione comune"], "regione": t["Denominazione regione"],
                         campo: pd.to_numeric(t[str(anno)], errors="coerce")})


def giovani_fermi(an: pd.DataFrame) -> pd.DataFrame:
    return collega(an, tavola_istat(U["giovani"], "15_misura_istruzione.xlsx", "Tav. 6.1", 2022, "giovani_fermi"), ["giovani_fermi"], "giovani")


def spesa_sociale(an: pd.DataFrame) -> pd.DataFrame:
    t = tavola_istat(U["sociale"], "15_misura_sociale.xlsx", "Tav. 2.1", 2022, "spesa_sociale")
    t.loc[t.spesa_sociale <= 0, "spesa_sociale"] = np.nan   # zero: spesso il Comune non ha risposto o il servizio è di un altro ente
    return collega(an, t, ["spesa_sociale"], "spesa sociale")


FONTE = ("Istat (elenco dei Comuni; popolazione 2019 e 2026; censimento permanente 2019, 2023 e 2024; A misura di Comune 2022), MEF (dichiarazioni 2025, redditi 2024), OpenCivitas 2023, RGS (pagamenti 2025), "
         "ISPRA (rifiuti 2019 e 2024, suolo 2025, IdroGEO frane e alluvioni), Protezione civile (zone sismiche, maggio 2025)")


def main() -> int:
    if "--idro" in sys.argv:          # solo lo scarico lungo
        idro(anagrafe())
        return 0
    an = anagrafe()
    t = pd.concat([an] + [f(an) for f in (popolazione, confini, lavoro_studio, giovani_fermi, spesa_sociale, redditi, conti, pagamenti, rifiuti, suolo, sisma, idro)], axis=1)
    assert len(t) == len(an) and t.abitanti.notna().mean() > 0.99
    t.loc[t.confini_cambiati == 1, ["abitanti_2019", "var_abitanti", "differenziata_2019", "diplomati_2019"]] = np.nan   # territori diversi: confronto nel tempo non valido
    t.loc[~(t.abitanti > 1000), "disoccupati"] = np.nan   # stima troppo incerta nei Comuni molto piccoli (sezione 4 della regola)
    num = [c for c in t.columns if c not in an.columns and c != "zona_sismica"]
    t[num] = t[num].apply(pd.to_numeric, errors="coerce").replace([np.inf, -np.inf], np.nan).round(2)
    print(t[num].describe().T[["count", "min", "50%", "max"]].to_string())
    salva(t.reset_index(), "15_comuni", FONTE, " ".join(U.values()), "Un Comune per riga. Vuoto = dato non disponibile. Regola: temi/comuni_regola.md", area="15")
    return 0


if __name__ == "__main__":
    sys.exit(main())
