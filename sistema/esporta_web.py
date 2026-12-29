"""Esporta i dati di GovernAI per l'interfaccia web (cartella docs/, pubblicabile con GitHub Pages).

Scrive docs/data.js con window.GOVERNAI = {...}: un unico file JavaScript, così l'interfaccia
funziona anche aprendo docs/index.html con un doppio clic, senza server.

Uso:  python esporta_web.py
"""
from __future__ import annotations

import csv
import itertools
import json
import re
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

QUI = Path(__file__).resolve().parent
RADICE = QUI.parent
sys.path.insert(0, str(RADICE / "motore"))
sys.path.insert(0, str(QUI))
sys.path.insert(0, str(RADICE / "integrita"))
import catena  # noqa: E402
import decidi  # noqa: E402
import pipeline  # noqa: E402
import trappole  # noqa: E402  (le trappole dei numeri: avvertenze accanto a ogni indicatore)

AREE = {"01": "Economia, Imprese, Turismo", "02": "Lavoro, Welfare, Famiglia", "03": "Ambiente, Energia, Agricoltura",
        "04": "Infrastrutture e Territori", "05": "Istruzione, Ricerca, Cultura", "06": "Salute",
        "07": "Giustizia, Interno, Difesa", "08": "Esteri, Europa, Istituzioni", "09": "PA e Digitale"}
SCENARI = [
    ("base", "Programma base", "Solo coperture a basso costo sociale", "selezione_livello1.csv"),
    ("completo", "Programma completo", "Con le coperture strutturali", "selezione_livello2.csv"),
    ("intermedio", "Programma intermedio", "Nessun aumento di aliquote su casa, eredità, affitti e IVA (sulle eredità si chiude solo l'esenzione per i patrimoni finanziari parcheggiati nelle holding); più istruzione e servizi sociali; squadre infermieristiche di quartiere e compensazione dell'autotrasporto inserite per scelta politica; dopo la verifica delle coperture del 13 novembre escono il pilota del personale infermieristico, il credito per la ricerca, il pilota del reddito di inclusione e le merci sul treno; dopo quella del 14 novembre Ufficio per il processo e governo dei flussi migratori passano a pilota; restano accise su tabacco e alcol e il riordino di agevolazioni e sussidi dannosi; dal 12 novembre 2026 entrano, senza tasse in più oltre quelle già previste, Case della Comunità, squadre infermieristiche di quartiere e riqualificazione degli amministrativi della sanità; dal 13 novembre il progetto di vita per le persone con disabilità parte come pilota; dal 6 dicembre il fondo per le case in affitto a costo entra solo con le regole (terreni pubblici, quota del 20% nei grandi cantieri, albo, divieto di vendita); 0,06 mld restano da parte per smettere di fumare e per il dopo 2029", "selezione_intermedio.csv"),
    ("momento", "Completo adattato ai dati di oggi", "Il programma completo ricalcolato con le priorità delle allerte attive: cambia quando cambiano i dati e serve a vedere che cosa suggerirebbero, non è un impegno", "selezione_momento.csv"),
    ("dividendo", "Completo + dividendo climatico", "Restituzione compensativa di 1,2 mld del gettito dal taglio dei sussidi ambientalmente dannosi (SAD)", "selezione_dividendo.csv"),
    ("difesa", "Completo + Difesa al 2,5%", "Traiettoria graduale della spesa militare (+9,1 mld)", "selezione_difesa.csv"),
]
RE_SCHEDA = re.compile(r"^## (0[1-9]-[PC]\d{1,2})\b.*$", re.M)


def leggi(p: Path) -> str:
    return p.read_text(encoding="utf-8") if p.exists() else ""


def pulisci(v):
    if isinstance(v, (float, np.floating)):
        return None if np.isnan(v) else round(float(v), 4)
    if isinstance(v, (np.integer,)):
        return int(v)
    if isinstance(v, (np.bool_,)):
        return bool(v)
    return v


def records(df: pd.DataFrame) -> list[dict]:
    return [{k: pulisci(v) for k, v in r.items()} for r in df.to_dict("records")]


def schede() -> dict[str, str]:
    out = {}
    for f in sorted((RADICE / "programma" / "schede").glob("*.md")):
        t = leggi(f)
        pos = [(m.group(1), m.start()) for m in RE_SCHEDA.finditer(t)]
        for i, (pid, ini) in enumerate(pos):
            fine = pos[i + 1][1] if i + 1 < len(pos) else len(t)
            blocco = t[ini:fine]
            coda = re.search(r"^## (?!0[1-9]-)", blocco[3:], re.M)  # sezioni finali non legate a una proposta
            out[pid] = blocco[: coda.start() + 3] if coda else blocco
    return out


def valori_carta() -> list[dict]:
    t = leggi(RADICE / "01_carta_valori.md")
    out = []
    for m in re.finditer(r"### \d+\. (.+?) \((\w{3})\)\n\*\*Definizione\.\*\* (.+?)\n", t):
        out.append({"id": m.group(2), "nome": m.group(1), "definizione": m.group(3).strip()})
    return out


# Fondi con un proprio vincolo (programma/ottimizza.py): la spesa che vi attinge oltre il gettito delle
# coperture dello stesso fondo usa risorse già stanziate (capienza del registro), non nuove tasse né deficit.
GENERALI = {"SAD", "SPESE_FISCALI", "ACCISE_SALUTE", "RIORDINO_BONUS", "RIALLOCAZIONE"}
FUORI_BILANCIO = {"TARIFFE"}
NOMI_FONDI = {"COESIONE_2127": "fondi europei di coesione 2021-2027", "COESIONE_2834": "fondi europei di coesione 2028-2034",
              "FSN": "fondo sanitario nazionale", "PENSIONI": "risorse del sistema pensionistico", "FONDI_UE": "fondi europei",
              "TASSA_SOGGIORNO": "tassa di soggiorno", "ETS2_FSC": "Fondo sociale per il clima (ETS2)"}


def prelievi_varianti() -> pd.DataFrame:
    """Una riga per variante e fondo: la somma dei prelievi di una variante è il suo costo."""
    file = sorted((RADICE / "programma" / "varianti").glob("*.csv"))
    v = pd.concat([pd.read_csv(f) for f in file], ignore_index=True)
    v["chiave"] = v.proposta_id + ":" + v.variante.str.upper().str.strip()
    v["fondo_id"] = v.fondo_id.str.upper().str.strip()
    v["prelievo_regime"] = pd.to_numeric(v.prelievo_regime, errors="coerce").fillna(0.0)
    return v[["chiave", "fondo_id", "prelievo_regime"]]


def dopo_2029(v: pd.DataFrame, prelievi: pd.DataFrame) -> dict:
    """Che cosa succede dopo il 2029 alla spesa pagata con la coesione 2021-2027 (programma/coesione_dopo_2029.csv).
    Le varianti PILOTA finiscono con una valutazione; per le altre il file dice se la spesa finisce o ha un successore."""
    f = RADICE / "programma" / "coesione_dopo_2029.csv"
    regole = pd.read_csv(f).set_index("proposta_id") if f.exists() else pd.DataFrame()
    pr = prelievi[(prelievi.fondo_id == "COESIONE_2127") & prelievi.chiave.isin(v.chiave)].groupby("chiave").prelievo_regime.sum()
    voci, tot = [], {"fine": 0.0, "valutazione": 0.0, "successore": 0.0, "da_decidere": 0.0}
    for chiave, mld in pr.items():
        if mld <= 0:
            continue
        pid, var = chiave.split(":")
        if var == "PILOTA":
            esito, succ, motivo = "valutazione", "", "sperimentazione: finisce nel 2029 e prosegue solo con una valutazione positiva e risorse nuove"
        elif pid in regole.index:
            r = regole.loc[pid]
            esito, succ, motivo = r.esito, ("" if pd.isna(r.successore) else r.successore), r.motivo
        else:
            esito, succ, motivo = "da_decidere", "", "non ancora classificata"
        tot[esito] += float(mld)
        voci.append({"id": pid, "variante": var, "mld": round(float(mld), 3), "esito": esito, "successore": succ, "motivo": motivo})
    return {**{k: round(x, 2) for k, x in tot.items()}, "voci": sorted(voci, key=lambda x: (x["esito"], -x["mld"]))}


def annuale(file_sel: str) -> list[dict]:
    """Conti anno per anno 2027-2035 (programma/annuale.py): saldo delle risorse generali con ipotesi prudente
    e favorevole sulle rampe delle coperture."""
    try:
        sys.path.insert(0, str(RADICE / "programma"))
        import annuale as an
    except Exception:
        return []
    etichetta = file_sel.removeprefix("selezione_").removesuffix(".csv")
    t, tf = an.conti(etichetta), an.conti(etichetta, anticipo=1)
    if t is None or tf is None:
        return []
    return [{"anno": int(r.anno), "spesa": r.spesa, "spesa_generali": r.spesa_generali, "gettito_generali": r.gettito_generali,
             "saldo": r.saldo_generali, "saldo_favorevole": f.saldo_generali, "da_rifinanziare": r.da_rifinanziare}
            for r, f in zip(t.itertuples(), tf.itertuples())]


def osservatorio() -> dict:
    """Osservatorio sul governo di oggi (osservatorio/): metodo e commenti agli atti, uno per file YAML."""
    cart = RADICE / "osservatorio"
    if not cart.exists():
        return {}
    atti = []
    for f in sorted((cart / "atti").glob("*.yaml")):
        try:
            x = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        except Exception:
            continue
        if x.get("id"):
            x["data"] = str(x.get("data", ""))
            for r in x.get("revisioni") or []:
                r["data"] = str(r.get("data", ""))
            x["file"] = f"osservatorio/atti/{f.name}"
            atti.append(x)
    ordine = {"legge di bilancio": 0, "decreto-legge": 1, "legge": 2, "decreto legislativo": 3}
    atti.sort(key=lambda x: (ordine.get(x.get("tipo"), 9), x.get("tema", ""), x["id"]))
    return {"metodo": leggi(cart / "metodo.md"), "atti": atti}


def calendario(file_sel: str) -> dict:
    """Calendario di avvio (programma/annuale.py, scelta del 13 novembre 2026)."""
    try:
        sys.path.insert(0, str(RADICE / "programma"))
        import annuale as an
        p = an.piano(file_sel.removeprefix("selezione_").removesuffix(".csv"))
    except Exception:
        return {}
    if not p:
        return {}
    tardi = {k: v for k, v in p["misure"].items() if v.get("gruppo") == "g3" and v.get("spesa_max", 0) > 0.005}
    inizio = {k: next((a for a, q in sorted(v["anni"].items()) if q > 0.005), None) for k, v in tardi.items()}
    pieno = {k: next((a for a, q in sorted(v["anni"].items()) if q >= 0.999), None) for k, v in tardi.items()}
    nucleo_pieno = next((a["anno"] for a in p["anni"] if a["quota_nucleo"] >= 0.995), None)
    return {"anni": p["anni"], "rinviata_totale": p["rinviata_totale"], "rinviata_nucleo": p["rinviata_nucleo"],
            "coesione_rinviata": p["coesione_rinviata"], "riforme_subito": p["riforme_subito"], "nucleo_pieno": nucleo_pieno,
            "pieno_dal": {k: a for k, a in pieno.items() if a}, "inizio": {k: a for k, a in inizio.items() if a}}


def scenario(file: Path, prelievi: pd.DataFrame) -> dict | None:
    if not file.exists():
        return None
    s = pd.read_csv(file)
    v = s[(s.tipo == "variante") & (s.scelta == 1)]
    c = s[(s.tipo == "copertura") & (s.scelta == 1)]
    # Come si paga la spesa: coperture nuove, risorse già stanziate nei fondi vincolati, tariffe fuori bilancio
    usa = prelievi[prelievi.chiave.isin(v.chiave)].groupby("fondo_id").prelievo_regime.sum()
    get = c.assign(fondo_id=c.fondo_id.str.upper().str.strip()).groupby("fondo_id").gettito_min.sum()
    gia = {f: round(float(x - get.get(f, 0.0)), 2) for f, x in usa.items()
           if f not in GENERALI | FUORI_BILANCIO and x - get.get(f, 0.0) > 0.005}
    tariffe = round(float(usa[usa.index.isin(FUORI_BILANCIO)].sum()), 2)
    spesa, gettito = round(float(v.costo_regime.sum()), 2), round(float(c.gettito_min.sum()), 2)
    risorse = round(gettito + sum(gia.values()) + tariffe, 2)
    # Margine vero: solo le risorse generali sono spostabili da una spesa all'altra; il resto è vincolato
    margine_gen = round(float(get[get.index.isin(GENERALI)].sum() - usa[usa.index.isin(GENERALI)].sum()), 2)
    # Spesa pagata con la coesione 2021-2027: le spese sono ammissibili solo fino al 2029, poi va sostituita
    temporanei = round(float(usa.get("COESIONE_2127", 0.0)), 2)
    # Varianti imposte per scelta politica (riga "Vincoli di scenario" del file .md dell'ottimizzatore)
    vincoli = re.search(r"forzate \[([^\]]*)\]", leggi(file.with_suffix(".md")))
    forzate = sorted(re.findall(r"'([^']+)'", vincoli.group(1))) if vincoli else []
    return {"misure": {r.proposta_id: {"variante": r.variante, "costo": round(float(r.costo_regime), 3),
                                       "robustezza": round(float(r.robustezza), 3),
                                       **({"imposta": True} if r.chiave in forzate else {})} for r in v.itertuples()},
            "coperture": sorted(c.chiave.tolist()),
            "spesa": spesa, "gettito": gettito,
            "gia_stanziati": [{"fondo": f, "nome": NOMI_FONDI.get(f, f.lower()), "mld": x} for f, x in sorted(gia.items())],
            "tariffe": tariffe, "risorse": risorse,
            "deficit": round(max(0.0, spesa - risorse), 2), "margine": round(max(0.0, risorse - spesa), 2),
            "margine_generali": max(margine_gen, 0.0), "vincolati_non_usati": round(max(0.0, risorse - spesa - max(margine_gen, 0.0)), 2),
            "temporanei_2029": temporanei, "dopo_2029": dopo_2029(v, prelievi)}


def repo_url() -> str:
    try:
        u = subprocess.run(["git", "remote", "get-url", "origin"], cwd=RADICE, capture_output=True, text=True).stdout.strip()
    except OSError:
        return ""
    return u[:-4] if u.endswith(".git") else u


def analisi() -> list[dict]:
    out = []
    for f in sorted((RADICE / "analisi").glob("*.json"), reverse=True)[:100]:
        d = json.loads(leggi(f))
        out.append({"id": f.stem, "titolo": d["dossier"]["titolo"], "richiesta": d["richiesta"]["titolo"],
                    "issue": d["richiesta"].get("numero"), "testo": leggi(f.with_suffix(".md"))})
    return out


def obiettivi() -> list[dict]:
    f = RADICE / "apprendimento" / "esiti.csv"
    return records(pd.read_csv(f)) if f.exists() else []


def mappa() -> dict:
    """Mappa dei ministeri per la home: temi e relazioni tra aree (programma/mappa_ministeri.yaml, dalle sezioni B e D dei dossier)."""
    f = RADICE / "programma" / "mappa_ministeri.yaml"
    if not f.exists():
        return {}
    m = yaml.safe_load(leggi(f)) or {}
    dossier = {x.name[:2]: "ministeri/" + x.name for x in sorted((RADICE / "ministeri").glob("0*.md"))}
    for k, a in (m.get("aree") or {}).items():
        a["dossier"] = dossier.get(k, "")
    return m


def schema() -> dict:
    """Il programma in una pagina: missioni con perché, come, cosa misuriamo e chi ne beneficia (programma/schema.yaml).
    Gli indicatori sono presi da apprendimento/obiettivi.yaml, così base e traguardi restano quelli delle schede."""
    f = RADICE / "programma" / "schema.yaml"
    if not f.exists():
        return {}
    s = yaml.safe_load(leggi(f))
    obi = {o["id"]: o for o in (yaml.safe_load(leggi(RADICE / "apprendimento" / "obiettivi.yaml")) or {}).get("obiettivi", [])}
    usati = set(s.get("programma", {}).get("indicatori_chiave", []))
    for m in s.get("missioni", []):
        usati |= set(m.get("indicatori", []))
    s["indicatori"] = {}
    for i in sorted(usati):
        o = obi.get(i)
        if not o:
            continue
        base = o.get("base") or {}
        sch = o.get("scheda") or {}
        s["indicatori"][i] = {"nome": o.get("nome"), "proposta": o.get("proposta"), "unita": o.get("unita"),
                              "direzione": o.get("direzione"), "valori": o.get("valori") or [],
                              "base": base.get("valore"), "periodo": base.get("periodo"), "fonte": base.get("fonte"),
                              "obiettivo_3a": o.get("obiettivo_3a"), "obiettivo_5a": o.get("obiettivo_5a"),
                              "testo_base": sch.get("base"), "testo_5a": sch.get("obiettivo_5a")}
        semplice = (s.get("indicatori_semplici") or {}).get(i) or {}
        if "obiettivo_5a" in semplice:
            s["indicatori"][i]["testo_5a"] = None
        s["indicatori"][i].update(semplice)
    s.pop("indicatori_semplici", None)
    return s


def integrita() -> dict:
    anelli = catena.leggi_catena()
    campi = ("n", "data", "evento", "nota", "hash", "precedente", "radice_regole", "radice_input", "radice_output",
             "regole_cambiate")
    return {"anelli": len(anelli), "errori": catena.verifica(),
            "ultimi": [{k: a.get(k) for k in campi} for a in anelli[-30:]][::-1]}


def sedute_separate(verbali: list[dict]) -> list[dict]:
    """Pareri degli esperti e posizioni dei ministri sono tre quarti del peso dei verbali e si leggono uno alla volta:
    vanno in docs/sedute/<seduta>.json, che il sito scarica quando si apre un testo. In data.js restano i titoli."""
    cartella = RADICE / "docs" / "sedute"
    cartella.mkdir(exist_ok=True)
    attesi = set()
    for v in verbali:
        fuori = {}
        for chiave, nome in (("pareri", "Pareri degli esperti"), ("ministri", "Posizioni dei ministri")):
            m = re.search(rf"^## {nome}[ \t]*\n(.*?)(?=^## |\Z)", v["testo"], re.M | re.S)
            voci = [x for x in re.split(r"^(?=### )", m.group(1), flags=re.M) if x.startswith("### ")] if m else []
            fuori[chiave] = [x.partition("\n")[2].strip() for x in voci]
            if voci:
                titoli = "\n" + "".join(x.partition("\n")[0] + "\n\n" for x in voci)
                v["testo"] = v["testo"][:m.start(1)] + titoli + v["testo"][m.end(1):]
        f = cartella / f"{v['seduta']}.json"
        attesi.add(f.name)
        f.write_text(json.dumps(fuori, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    for f in cartella.glob("*.json"):
        if f.name not in attesi:
            f.unlink()
    return verbali


def governo() -> dict:
    g = RADICE / "governo"
    leggi_csv = lambda f: records(pd.read_csv(f, dtype=str).fillna("")) if f.exists() else []
    return {"verbali": sedute_separate([{"seduta": f.stem, "testo": leggi(f)} for f in sorted((g / "verbali").glob("*.md"), key=lambda f: f.stem, reverse=True)[:60]]),
            "credibilita": leggi_csv(g / "credibilita.csv"), "mandati": leggi_csv(g / "mandati.csv"),
            "verifiche": sorted((json.loads(leggi(f)) for f in (g / "verifiche").glob("*.json")),
                                key=lambda x: x["seduta"], reverse=True),
            "regolamento": leggi(g / "regolamento.md") if (g / "regolamento.md").exists() else "",
            "esperti": {e["id"]: e["nome"] for e in yaml.safe_load(leggi(g / "esperti.yaml"))["esperti"]}
            if (g / "esperti.yaml").exists() else {}}


def europa() -> dict:
    """Scadenze UE, infrazioni e Semestre (europa/); vuoto se il modulo non c'è."""
    try:
        sys.path.insert(0, str(RADICE / "europa"))
        from uscite import dati_web
        d = dati_web()
        d.pop("novita_md", None)  # il testo completo resta in europa/novita.md: il sito resta leggero
        return d
    except Exception:  # noqa: BLE001
        return {}


def costituzione() -> dict:
    c = RADICE / "costituzione"
    if not c.exists():
        return {}
    esami = [{"id": f.stem, "testo": leggi(f)} for f in sorted((c / "esami").glob("*.md"))
             if not f.stem.endswith("_screening")]
    gu = json.loads(leggi(c / "esami" / "gu" / "stato.json")) if (c / "esami" / "gu" / "stato.json").exists() else {}
    screening = []
    for f in sorted((c / "esami").glob("*_screening.json")):
        j = json.loads(leggi(f))
        screening.append({"id": f.stem.replace("_screening", ""), "origine": j.get("origine", ""),
                          "data": j.get("data_riferimento", ""), "articoli": j.get("articoli", 0),
                          "alto": len(j["alto"]) if isinstance(j.get("alto"), list) else j.get("alto", 0),
                          "medio": len(j["medio"]) if isinstance(j.get("medio"), list) else j.get("medio", 0)})
    return {"esami": esami, "screening": screening,
            "gu_alti": [{"codice": k, **v} for k, v in gu.get("esaminati", {}).items() if v.get("alto")][-30:],
            "pronunce_verificate": len(json.loads(leggi(c / "giurisprudenza_verificata.json")))
            if (c / "giurisprudenza_verificata.json").exists() else 0}


def motore_web() -> dict:
    """Dati per "Proponi un programma": il sito rifà nel browser lo stesso controllo di bilancio dell'ottimizzatore
    (un vincolo per le risorse generali, uno per ogni fondo vincolato, coperture legate) e applica le stesse linee rosse."""
    sys.path.insert(0, str(RADICE / "programma"))
    import ottimizza  # noqa: E402
    var, menu = ottimizza.carica_varianti(), ottimizza.carica_menu()
    cap = ottimizza.capienze_base(menu)
    chiavi, *_ = ottimizza.costruisci(var, menu, cap)
    prel: dict[str, dict[str, float]] = {}
    for r in var.itertuples():
        if r.prelievo_regime:
            d = prel.setdefault(r.chiave, {})
            d[r.fondo_id] = round(d.get(r.fondo_id, 0.0) + float(r.prelievo_regime), 4)
    rosse = {}
    for motivo, chiave, _ in ottimizza.linee_rosse(chiavi, menu):
        rosse.setdefault(chiave, motivo)
    return {"prelievi": prel, "capienze": {k: round(float(v), 4) for k, v in cap.items()},
            "generali": sorted(ottimizza.GENERALI), "fuori_bilancio": sorted(ottimizza.FUORI_BILANCIO),
            "legami": ottimizza.LEGAMI, "linee_rosse": rosse, "nomi_fondi": NOMI_FONDI}


SERIE_STORIA = ["pil_pro_capite_pps_ue27", "produttivita_oraria_crescita", "debito_pil",
                "saldo_primario_pil", "pressione_fiscale_ocse", "spesa_pubblica_pil", "occupazione_15_64",
                "occupazione_femminile_15_64", "disoccupazione_giovanile", "spread_bund", "inflazione", "fecondita",
                "emigrazione_cittadini", "laureati_25_34", "poverta_assoluta", "divario_nord_sud"]


def storia() -> dict:
    """50 anni di scelte: periodi ragionati, catalogo delle decisioni 1977-2026 e serie lunghe (cartella storia/)."""
    d = RADICE / "storia"
    if not d.exists():
        return {}
    dec = pd.read_csv(d / "decisioni_1977_2026.csv", dtype=str).fillna("")
    reg = pd.read_csv(d / "serie" / "_registro.csv", dtype=str).fillna("").set_index("nome")
    serie = {}
    for nome in SERIE_STORIA:
        f = d / "serie" / f"{nome}.csv"
        if not f.exists():
            continue
        t = pd.read_csv(f)
        t = t[(t.anno >= 1970) & (t.anno <= 2025)]
        r = reg.loc[nome] if nome in reg.index else {}
        serie[nome] = {"descrizione": r.get("descrizione", ""), "unita": r.get("unita", ""), "fonte": r.get("fonte", ""),
                       "url": r.get("url", ""),
                       "dati": {paese: [[int(x.anno), round(float(x.valore), 3)] for x in g.sort_values("anno").itertuples()]
                                for paese, g in t.groupby("paese")}}
    # Indice della ricchezza per abitante (1977 = 100) ricostruito dalla crescita annua: così c'è anche la Germania
    # prima del 1991 (Germania Ovest), che nella serie in livelli manca
    f = d / "serie" / "pil_pro_capite_crescita.csv"
    if f.exists():
        t = pd.read_csv(f)
        ind = {}
        for paese, g in t[t.paese.isin(["IT", "FR", "DE", "ES"])].groupby("paese"):
            g = g.set_index("anno").valore
            if 1977 not in g.index:
                continue
            v, righe = 100.0, [[1977, 100.0]]
            for anno in range(1978, 2026):
                if anno not in g.index:
                    break
                v *= 1 + float(g[anno]) / 100
                righe.append([anno, round(v, 2)])
            ind[paese] = righe
        serie = {"pil_pro_capite_indice": {"descrizione": "Indice del PIL pro capite reale, 1977 = 100, ricostruito da GovernAI concatenando la crescita annua AMECO (Germania: Germania Ovest fino al 1991).",
                                           "unita": "indice 1977 = 100", "fonte": "AMECO (Commissione europea), elaborazione GovernAI",
                                           "url": reg.loc["pil_pro_capite_crescita", "url"] if "pil_pro_capite_crescita" in reg.index else "", "dati": ind}, **serie}
    periodi = (yaml.safe_load(leggi(d / "periodi.yaml")) or {}).get("periodi", []) if (d / "periodi.yaml").exists() else []
    campi = ["id", "anno", "atto", "governo_anno", "presidente_consiglio", "ambito", "decisione", "cosa_cambia",
             "effetto_conti", "effetti_misurati", "giudizio", "solidita_evidenza", "fonti"]
    return {"periodi": periodi, "decisioni": dec[campi].to_dict("records"), "serie": serie}


def chi_paga() -> dict:
    """Chi paga davvero: aliquote effettive per gruppo (analisi/chi_paga/calcola.py) e numeri per gruppo (MEF)."""
    d = RADICE / "analisi" / "chi_paga"
    if not (d / "pagina.yaml").exists():
        return {}
    pag = yaml.safe_load(leggi(d / "pagina.yaml")) or {}
    r = pd.read_csv(d / "risultati.csv")
    righe = []
    for g in pag.get("gruppi", []):
        t = r[(r.gruppo == g["gruppo"]) & (r.variante == g["variante"])]
        righe.append({**g, "valori": {str(int(x.reddito_lordo)): [pulisci(x.aliquota_effettiva_imposte), pulisci(x.aliquota_effettiva_totale)]
                                      for x in t.itertuples()}})
    pop = pd.read_csv(d / "popolazione.csv", dtype=str).fillna("")
    neutr = d / "neutralita.csv"
    return {**{k: v for k, v in pag.items() if k != "gruppi"}, "gruppi": righe, "popolazione": pop.to_dict("records"),
            "neutralita": pd.read_csv(neutr).to_dict("records") if neutr.exists() else []}


def carburanti() -> dict:
    """Prezzi dei carburanti (dati/script/10h_carburanti.py): composizione, storia, Europa, territori."""
    d = RADICE / "dati" / "serie"
    nomi = ("settimane", "europa", "regioni", "province", "servito")
    if not all((d / f"10h_carburanti_{n}.csv").exists() for n in nomi) or not (d / "10h_prezzi_consumo_mensili.csv").exists():
        return {}
    s, ue, reg, prov, serv = (pd.read_csv(d / f"10h_carburanti_{n}.csv", keep_default_na=False, na_values=[""]) for n in nomi)
    p = pd.read_csv(d / "10h_prezzi_consumo_mensili.csv")
    indice = dict(zip(p["time"], p["valore"]))
    ultimo = max(indice)
    # prezzo reale: euro dell'ultimo mese con l'indice dei prezzi; i mesi successivi restano invariati
    s["mese"] = s["data"].str[:7]
    s["reale"] = s["prezzo"] * indice[ultimo] / s["mese"].map(indice).fillna(indice[ultimo])
    out = {"mese_prezzi": ultimo, "oggi": {}, "mesi": {}, "massimi": {}, "accise": {}}
    for c, t in s.groupby("carburante"):
        t = t.sort_values("data").reset_index(drop=True)
        quando = pd.to_datetime(t["data"])
        prima = t.loc[(quando - (quando.iloc[-1] - pd.Timedelta(days=364))).abs().idxmin()]
        voci = ["data", "prezzo", "prodotto", "accisa", "iva", "ue_prezzo", "ue_prodotto"]
        out["oggi"][c] = {"ora": {v: pulisci(t.iloc[-1][v]) for v in voci}, "anno_fa": {v: pulisci(prima[v]) for v in voci}}
        out["mesi"][c] = [[m, round(a, 3), round(b, 3)] for m, a, b in t.groupby("mese")[["prezzo", "reale"]].mean().itertuples()]
        out["massimi"][c] = {k: {"data": t.loc[t[k].idxmax(), "data"], "valore": round(float(t[k].max()), 3)} for k in ("prezzo", "reale")}
        # quando cambia l'accisa (più di mezzo centesimo), dal 2022: data della prima rilevazione col nuovo importo
        cambi, prec = [], None
        for r in t.itertuples():
            if prec is None or abs(r.accisa - prec) > 0.005:
                cambi.append([r.data, round(r.accisa, 4)])
                prec = r.accisa
        out["accise"][c] = [x for x in cambi if x[0] >= "2022"]
        out["accise"][c].insert(0, ["", [x for x in cambi if x[0] < "2022"][-1][1]])
    prov["differenza"] = prov["alto"] - prov["basso"]
    out["europa"] = ue.drop(columns="data").to_dict("records")
    out["regioni"] = reg.drop(columns="ricalcolato").to_dict("records")
    out["province"] = {c: {"tipica": round(float(t["differenza"].median()), 4), "n": len(t)} for c, t in prov.groupby("carburante")}
    out["distributori"] = int(prov[prov.carburante == "benzina"]["distributori"].sum())
    out["servito"] = dict(zip(serv["carburante"], serv["mediana"]))
    return out


def sicurezza() -> dict:
    """Reati e sicurezza (dati/script/11_sicurezza.py, testi in temi/sicurezza.yaml)."""
    d = RADICE / "dati" / "serie"
    nomi = ("sicurezza_bes", "reati_denunciati_it", "reati_europa", "omicidi_vittime_it", "omicidi_dal_1993_it", "reati_province", "quota_denunce")
    if not all((d / f"11_{n}.csv").exists() for n in nomi):
        return {}
    bes, den, ue, vit, lunga, prov, quota = (pd.read_csv(d / f"11_{n}.csv") for n in nomi)
    bes = bes[bes.sesso == "Totale"]
    regioni = {}
    for r in bes[~bes.territorio.isin(["Italia", "Nord", "Nord-ovest", "Nord-est", "Centro", "Mezzogiorno", "Sud", "Isole",
                                       "Trentino-Alto Adige/Südtirol"])].itertuples():
        if r.indicatore in ("furti_abitazione", "borseggi", "rapine", "si_sente_sicuro_al_buio"):
            regioni.setdefault(r.territorio.split("/")[0].replace("Provincia Autonoma di", "Provincia di"), {}).setdefault(r.indicatore, {})[r.anno] = r.valore
    paesi_ue = "BE BG CZ DK DE EE IE EL ES FR HR IT CY LV LT LU HU MT NL AT PL PT RO SI SK FI SE".split()
    ue = ue[ue.geo.isin(paesi_ue)]
    n = ue[ue.reato == "omicidi"].groupby("anno").geo.nunique()
    anno_ue = int(n[n >= 25].index.max())
    ue = ue[ue.anno == anno_ue]
    europa = {"anno": anno_ue, "reati": {}}
    for reato, t in ue.groupby("reato"):
        t = t.sort_values("valore", ascending=False)
        if "IT" in set(t.geo):
            europa["reati"][reato] = {"paesi": dict(zip(t.geo, t.valore.round(2))), "mediana": round(float(t.valore.median()), 2),
                                      "posto": int((t.valore > t[t.geo == "IT"].valore.iloc[0]).sum()) + 1, "n": len(t)}
    ultimo = prov.anno.max()
    prov = prov[prov.anno == ultimo].pivot(index="provincia", columns="reato", values="valore")
    return {
        "testi": yaml.safe_load(leggi(RADICE / "temi" / "sicurezza.yaml")) or {},
        "italia": {k: dict(zip(t.anno.tolist(), t.valore.tolist())) for k, t in bes[bes.territorio == "Italia"].groupby("indicatore")},
        "regioni": regioni,
        "denunciati": {k: {int(a): int(v) for a, v in zip(t.anno, t.valore)} for k, t in den[den.unit == "NR"].groupby("reato")},
        "vittime": {v: {s: {int(a): int(x) for a, x in zip(q.anno, q.valore)} for s, q in t.groupby("sesso")} for v, t in vit.groupby("voce")},
        "omicidi": {int(a): int(v) for a, v in zip(lunga.anno, lunga.valore)},
        "europa": europa,
        "province": {"anno": int(ultimo), "righe": [[i] + [pulisci(r[c]) for c in ("furti", "furti_abitazione", "rapine")] for i, r in prov.sort_index().iterrows()]},
        "quota": quota.sort_values("denunciati_pct", ascending=False).to_dict("records"),
    }


def promesse_voti() -> dict:
    """Promesse del 2022 e voti alla Camera: gli esiti si calcolano qui, con la sezione 5 di temi/promesse_regola.md."""
    t = RADICE / "temi"
    voti = voti_camera()
    if not voti or not all((t / f"promesse_{x}.yaml").exists() for x in ("scelte", "esiti")):
        return {}
    scelte = yaml.safe_load(leggi(t / "promesse_scelte.yaml"))["programmi"]
    dati = yaml.safe_load(leggi(t / "promesse_esiti.yaml"))
    esiti = {(e["programma"], e["tema"]): e for e in dati["esiti"]}
    per_id = {v["id"]: v for v in voti["voti"]}

    def esito(e: dict, gruppo: str) -> tuple[str, str]:
        """(esito, motivo) di un gruppo: contano solo le leggi specifiche che i due lettori collegano nello stesso verso."""
        due = [e["lettura_1"], e["lettura_2"]]
        if not e["leggi"]:
            return "mai", ""
        if due != ["legame chiaro"] * 2:
            return "dubbio", "lettori" if due[0] != due[1] else {"solo in parte": "parte", "solo in leggi con molte cose": "molte"}.get(due[0], "legame")
        trovati, motivo = set(), "legame"
        for legge in e["leggi"]:
            if legge["lettura_1"] == legge["lettura_2"] and legge["lettura_1"] in (["fa, specifica"], ["contrario, specifica"]):
                fa = legge["lettura_1"] == ["fa, specifica"]
                for i in legge["voti"]:
                    p = per_id[i]["pos"].get(gruppo, "")
                    if p in ("f", "c"):
                        trovati.add("coerente" if (p == "f") == fa else "contrario")
                    else:
                        trovati.add("dubbio")
                        motivo = {"a": "astenuto", "d": "diviso"}.get(p, "assente")
        if len(trovati) == 1 and "dubbio" not in trovati:
            return trovati.pop(), ""
        return "dubbio", motivo if "dubbio" in trovati else "voti opposti"

    def articolo(x: str) -> str:
        return x if re.match(r"art|allegato|testo", x) else "art. " + x

    programmi = []
    for s in scelte:
        promesse = []
        for p in s["promesse"]:
            e = esiti[(s["id"], p["tema"])]
            gruppi = []
            for g, q in e["proposte"].items():
                es, perche = esito(e, g)
                gruppi.append({"g": g, "esito": es, "motivo": perche, "proposta": q["esito"],
                               "atti": [{**a, "data": str(a["data"])} for a in q["atti"]]})
            leggi_ = [{"nome": x["nome"], "articolo": articolo(x["articolo"]), "contenuto": x["contenuto"], "fonte": x["fonte"], "voti": x["voti"],
                       "letture": [x["lettura_1"], x["lettura_2"]]} for x in e["leggi"]]
            promesse.append({"tema": p["tema"], "frase": p["frase"], "pagina": p["pagina"], "altra": p.get("altra_lettura", ""),
                             "letture": [e["lettura_1"], e["lettura_2"]], "leggi": leggi_, "gruppi": gruppi,
                             "note": [{"testo": n["testo"], "fonti": n.get("fonti", [])} for n in dati["note"] if s["id"] in n["promesse"] and n["tema"] == p["tema"]]})
        programmi.append({"id": s["id"], "nome": s["nome"], "gruppi": s["gruppi"], "link": s["fonti"][0]["indirizzo"], "promesse": promesse})
    assert len(esiti) == sum(len(s["promesse"]) for s in scelte), "promesse senza esito o esiti senza promessa"
    return {"testi": dati["testi"], "programmi": programmi}


ESITI_MANTENUTE = ["Fatta", "Fatta in parte", "Avviata", "Fermata", "Non fatta"]


def combina_mantenute(parti: list[str]) -> str:
    """Sezione 3 di temi/mantenute_regola.md: esito complessivo di una promessa con più parti, tutte con un esito certo."""
    if len(set(parti)) == 1:
        return parti[0]
    if {"Fatta", "Fatta in parte"} & set(parti):
        return "Fatta in parte"
    return "Avviata" if "Avviata" in parti else "Fermata"


def promesse_mantenute() -> dict:
    """Che cosa è stato realizzato delle dieci promesse del governo in carica (temi/mantenute_regola.md, temi/mantenute_esiti.yaml)."""
    t, f = RADICE / "temi", RADICE / "dati" / "serie" / "14_indicatori.csv"
    if not (t / "mantenute_esiti.yaml").exists() or not f.exists():
        return {}
    d = yaml.safe_load(leggi(t / "mantenute_esiti.yaml"))
    prog = next(x for x in yaml.safe_load(leggi(t / "promesse_scelte.yaml"))["programmi"] if x["id"] == "centrodestra")
    scelte = {p["tema"]: p for p in prog["promesse"]}
    s = pd.read_csv(f, keep_default_na=False)
    a = t / "mantenute_approfondimenti.yaml"
    approfondimenti = yaml.safe_load(leggi(a)) if a.exists() else {"aggiornati": "", "temi": {}}
    assert set(approfondimenti["temi"]) <= set(scelte), "approfondimento di un tema sconosciuto"

    def valori(q: dict) -> dict:
        x = s[s.serie == q["serie"]]
        it = x[x.geo == "IT"].sort_values("anno")
        base = it[it.anno <= 2022].iloc[-1]
        ultimo = it.iloc[-1]
        prec = it[it.anno <= 2019]
        prec = prec.iloc[-1] if len(prec) and prec.iloc[-1].anno < base.anno else None
        cella = lambda r: None if r is None else {"anno": int(r.anno), "v": float(r.valore), "flag": r["flag"]}
        out = {"nome": q["nome"], "unita": q["unita"], "scolastico": q.get("scolastico", False), "prec": cella(prec), "base": cella(base), "ultimo": cella(ultimo),
               "fonte": ultimo.fonte, "url": ultimo.url}
        if q.get("confronto"):
            u = x[x.geo == q["confronto"]].set_index("anno")
            out["ue_nome"] = {"UE": "Media dell'Unione europea", "UE22": "Media di 22 Paesi dell'Unione europea"}[q["confronto"]]
            out["ue"] = {a: cella(u.reset_index()[lambda z: z.anno == out[a]["anno"]].iloc[0]) for a in ("base", "ultimo")}
        return out

    promesse = []
    for p in d["promesse"]:
        parti = []
        for q in p["parti"]:
            a, b = q["letture"]
            assert {a, b} <= set(ESITI_MANTENUTE) | {"Non si può dire"}, f"esito sconosciuto: {p['tema']}"
            parti.append({**q, "esito": a if a == b else "Non si può dire"})
        # una parte incerta può valere qualunque esito: il complessivo è certo solo se non dipende da quella parte
        casi = {combina_mantenute(list(c)) for c in itertools.product(*[ESITI_MANTENUTE if q["esito"] == "Non si può dire" else [q["esito"]] for q in parti])}
        v = scelte[p["tema"]]
        promesse.append({**p, "frase": v["frase"], "pagina": v["pagina"], "parti": parti, "esito": casi.pop() if len(casi) == 1 else "Non si può dire",
                         "atti": [{**x, "data": str(x["data"])} for x in p["atti"]], "indicatori": [valori(q) for q in p["indicatori"]],
                         "approfondimenti": approfondimenti["temi"].get(p["tema"], [])})
    assert [p["tema"] for p in promesse] == list(scelte), "le promesse non sono le dieci scelte"
    return {"testi": d["testi"], "controllo": str(d["controllo"]), "approfonditi": str(approfondimenti["aggiornati"]), "governo": d["governo"], "link": prog["fonti"][0]["indirizzo"], "promesse": promesse,
            "precedenti": promesse_precedenti()}


def promesse_precedenti() -> dict:
    """Promesse dei due governi prima di quello in carica (temi/mantenute_precedenti_regola.md): scelte, letture e testi verificati."""
    t = RADICE / "temi"
    f = [t / f"mantenute_precedenti_{n}.yaml" for n in ("scelte", "esiti", "sito")]
    if not all(x.exists() for x in f):
        return {}
    scelte, esiti, sito = (yaml.safe_load(leggi(x)) for x in f)
    governi = []
    for gs in sito["governi"]:
        sc = next(g for g in scelte["governi"] if g["id"] == gs["id"])
        temi_sc = [p["tema"] for p in sc["promesse"] if p.get("frase")]
        es = {p["tema"]: p for p in next(g for g in esiti["governi"] if g["id"] == gs["id"])["promesse"] if p["tema"] in temi_sc}
        assert [p["tema"] for p in gs["promesse"]] == temi_sc == list(es), f"promesse diverse tra scelte, esiti e testi: {gs['id']}"
        promesse = []
        for p in gs["promesse"]:
            frase = next(x["frase"] for x in sc["promesse"] if x["tema"] == p["tema"])
            assert all(pezzo.strip() in frase for pezzo in p["frase"].split("[...]")), f"frase non presa dal discorso: {p['tema']}"
            parti = []
            for q in es[p["tema"]]["parti"]:
                a, b = q["letture"]
                assert {a, b} <= set(ESITI_MANTENUTE) | {"Non si può dire"}, f"esito sconosciuto: {p['tema']}"
                parti.append(a if a == b else "Non si può dire")
            casi = {combina_mantenute(list(c)) for c in itertools.product(*[ESITI_MANTENUTE if x == "Non si può dire" else [x] for x in parti])}
            promesse.append({**p, "esito": casi.pop() if len(casi) == 1 else "Non si può dire"})
        governi.append({**{k: v for k, v in gs.items() if k != "promesse"}, "promesse": promesse})
    return {"testi": sito["testi"], "governi": governi}


def infrastrutture() -> dict:
    """Pagina «Infrastrutture»: testi da temi/infrastrutture.yaml, tabelle da dati/serie/04i_*.csv (script 04i_infrastrutture_settori.py)."""
    t, s = RADICE / "temi" / "infrastrutture.yaml", RADICE / "dati" / "serie"
    if not t.exists() or not (s / "04i_opere_settori.csv").exists():
        return {}
    d = yaml.safe_load(leggi(t))
    o = pd.read_csv(s / "04i_opere_settori.csv").sort_values("costo", ascending=False)
    a = pd.read_csv(s / "04i_opere_avanzamento.csv").pivot(index="stato", columns="rilevazione", values="milioni")
    e = pd.read_csv(s / "04i_confronto_europeo.csv").set_index(["serie", "paese", "anno"]).valore
    stati = [("Solo progetti", ["Progettazione"]), ("In gara o appena assegnati", ["In gara", "Aggiudicati"]), ("Contratto firmato, lavori da avviare", ["Con contratto, da avviare"]),
             ("Lavori in corso", ["In corso"]), ("Finiti", ["Ultimati"]), ("Stato misto", ["Stato misto"])]
    assert sum(len(x) for _, x in stati) == len(a), "stato dei lavori senza nome per il sito"
    date = ["2022-05", "2025-11", "2026-08"]
    paesi = ["Italia", "Francia", "Germania", "Spagna", "Unione europea"]
    serie = [("Investimenti pubblici, sul PIL", "investimenti_pubblici", 2025, 1), ("Di cui per i trasporti", "investimenti_pubblici_trasporti", 2024, 1),
             ("Case raggiunte dalla fibra", "fibra_fino_a_casa", 2025, 0), ("Case in campagna raggiunte dalla fibra", "fibra_fino_a_casa_campagna", 2025, 0)]
    d["aggiornati"] = str(d["aggiornati"])
    d["soldi"] = [[r.settore, int(r.costo), int(r.disponibili)] for r in o.itertuples()]
    d["stati"] = [[n, *[int(a.loc[x, k].sum()) for k in date]] for n, x in stati]
    d["paesi"] = paesi
    d["europa"] = [{"nome": n, "anno": y, "dec": dec, "valori": [[float(e[k, p, 2019]), float(e[k, p, y])] for p in paesi]} for n, k, y, dec in serie]
    return d


def pnrr() -> dict:
    """Pagina «PNRR»: testi da temi/pnrr.yaml, tabelle di interessi e crescita da dati/serie/04j_*.csv (script 04j_pnrr.py)."""
    t, s = RADICE / "temi" / "pnrr.yaml", RADICE / "dati" / "serie"
    if not t.exists() or not (s / "04j_pnrr_cifre.csv").exists():
        return {}
    d = yaml.safe_load(leggi(t))
    c = pd.read_csv(s / "04j_pnrr_cifre.csv").set_index("dato").valore
    g = pd.read_csv(s / "04j_crescita_dal_2019.csv").set_index("anno").iloc[-1]
    d["aggiornati"] = str(d["aggiornati"])
    d["interessi"] = [[a, round(float(c[f"Interessi {k} nel {a}"]) * 1000), k] for a, k in ((2022, "pagati"), (2025, "pagati"), *((a, "previsti") for a in range(2026, 2030)))]
    d["crescita_anno"] = int(g.name)
    d["crescita"] = sorted(([n, float(g[k])] for n, k in (("Italia", "IT"), ("Francia", "FR"), ("Germania", "DE"), ("Spagna", "ES"), ("Unione europea", "EU27_2020"))), key=lambda x: -x[1])
    return d


def scenari_anno() -> dict:
    """Pagina «Scenari 2027»: testi da temi/scenari.yaml, numeri da dati/serie/04m_scenari_2027.csv (script 04m_scenari_2027.py)."""
    t, s = RADICE / "temi" / "scenari.yaml", RADICE / "dati" / "serie" / "04m_scenari_2027.csv"
    if not t.exists() or not s.exists():
        return {}
    d = yaml.safe_load(leggi(t))
    numeri = pd.read_csv(s).set_index("scenario").astype(float).to_dict("index")
    d["aggiornati"] = str(d["aggiornati"])
    d["scenari"] = [{**x, **numeri[x["id"]]} for x in d["scenari"]]
    return d


CDP_RFI = "https://www.rfi.it/content/dam/rfi/chi-siamo/contratto-con-lo-stato/aggiornamento_2026/CdP-I_Agg_%202025%20Articolato%20e%20tabelle_signed.pdf"
ENTI_FERROVIE = [("rete ferroviaria", "RFI"), ("trenitalia", "Trenitalia"), ("ferrovienord", "Ferrovienord"), ("trenord", "Trenord"), ("volturno", "Ente Autonomo Volturno (Campania)"),
                 ("ferservizi", "Ferservizi (Gruppo FS)"), ("infrarail", "Infrarail (Gruppo FS)"), ("grandi stazioni", "Grandi Stazioni Rail (Gruppo FS)"), ("cotral", "Cotral (Lazio)"),
                 ("arst", "ARST (Sardegna)"), ("circumetnea", "Ferrovia Circumetnea (Sicilia)")]
# nomi brevi dei lavori e delle opere del contratto MIT-RFI (pagine rilette a mano, vedi benchmark/fonti_imprese_ferroviario.md)
LAVORI_BREVI = {"P255": "Firenze, fermata Circondaria", "0362A": "Nodo di Verona est (cifre del solo lavoro)",
                "1940": "Nodo di Udine: nuovo posto di movimento Cargnacco, piani dei binari di Udine, raddoppio della linea di cintura"}
OPERE_SCOPERTE = {"AV-AC Salerno - Reggio Calabria completamento": "Alta velocità Salerno-Reggio Calabria, completamento", "Roma-Pescara completamento": "Roma-Pescara, completamento",
                  "Completamento raddoppio asse ferroviario Pontremolese - 2^ fase": "Linea Pontremolese (Parma-La Spezia), raddoppio 2ª fase",
                  "Velocizzazione e potenziamento linea ferroviaria Adriatica 2^ fase": "Linea Adriatica, 2ª fase", "Nuova linea Passo Corese-Rieti": "Nuova linea Passo Corese-Rieti",
                  "Linea AV/AC Verona-Padova 3° lotto funzionale: Tratta Vicenza-Padova": "Alta velocità Vicenza-Padova",
                  "Cintura di Torino e connessione al collegamento Torino- Lione completamento": "Cintura di Torino e collegamento alla Torino-Lione, completamento",
                  "Completamento raddoppio Genova-Ventimiglia: tratta Andora-Finale Ligure": "Genova-Ventimiglia, raddoppio Andora-Finale Ligure"}


def ferrovie() -> dict:
    """Pagina «Lavorare con le ferrovie»: testi da temi/ferrovie.yaml, numeri da dati/serie/04l_*.csv (script 04l_ferroviario_imprese.py)."""
    t, s = RADICE / "temi" / "ferrovie.yaml", RADICE / "dati" / "serie"
    if not t.exists() or not (s / "04l_gare_ferroviarie_aperte.csv").exists():
        return {}
    S = lambda n: pd.read_csv(s / f"04l_{n}.csv", dtype={"codice": str})
    it = lambda v, dec=0: f"{v:,.{dec}f}".replace(",", "@").replace(".", ",").replace("@", ".")
    mesi = "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split()
    giorno = lambda x: (lambda d: f"{d.day} {mesi[d.month - 1]} {d.year}")(date.fromisoformat(str(x)[:10]))
    euro = lambda v: "non indicato" if pd.isna(v) else f"{it(v / 1e6, 1)} milioni".replace(",0 ", " ") if v >= 1e6 else f"{it(round(v, -3))} euro"
    g, pros, opere, ass, pn = S("gare_ferroviarie_aperte"), S("contratto_rfi_prossime"), S("contratto_rfi_opere"), S("opere_gia_assegnate"), S("pnrr_ferrovie")
    reg = pd.read_csv(s / "_registro_04l.csv")
    data = str(reg.loc[reg.nome == "04l_gare_ferroviarie_aperte", "scaricato"].iloc[0])[:10]
    d = yaml.safe_load(leggi(t))

    gare = []
    for r in g.sort_values("scadenza").itertuples():
        note = []
        if r.su_invito == "sì":
            note.append("Entro questa data si chiede di partecipare: l'offerta viene dopo, su invito.")
        if r.scadenze_lotti > 1:
            note.append("Più lotti con scadenze diverse: questa è la prima.")
        if (date.fromisoformat(r.scadenza) - date.fromisoformat(r.pubblicato)).days > 180:
            note.append(f"Avviso pubblicato il {giorno(r.pubblicato)}: scadenza insolita, da controllare.")
        if re.search(r"accordo quadro|\bAQ\b", r.oggetto, re.I):
            note.append("Accordo quadro: l'importo è un tetto, non un ordine sicuro.")
        oggetto = r.oggetto if len(r.oggetto) <= 190 else r.oggetto[:190].rsplit(" ", 1)[0] + "…"
        gare.append({"scadenza": r.scadenza, "ente": next((n for k, n in ENTI_FERROVIE if k in r.ente.lower()), r.ente), "categoria": r.categoria,
                     "tipo": r.tipo_acquisto if isinstance(r.tipo_acquisto, str) else r.categoria, "oggetto": oggetto, "link": r.link, "importo": euro(r.importo_stimato), "note": note})

    def parte(r):
        if r.codice == "P142":
            return "Porto di Ravenna, 1ª fase" if "1^" in r.parte else "Porto di Ravenna, 2ª fase"
        return LAVORI_BREVI.get(r.codice, re.sub(r"(\w)- ", r"\1-", r.parte).replace("AV Salerno-Reggio Calabria: ", "Alta velocità Salerno-Reggio Calabria, "))

    pros.loc[pros.codice == "0362A", ["costo", "assegnati"]] = [550.0, 379.96]   # Verona est: cifre del singolo lavoro, contratto p. 82
    attesa = [[parte(r), it(r.costo), it(r.assegnati), int(r.pagina)] for r in pros[pros.stato == "ITER"].sort_values("assegnati", ascending=False).itertuples()]
    in_gara = []
    for r in pros[pros.stato == "AN"].itertuples():
        x = ass[ass.codice == r.codice]
        if len(x):
            x = x.iloc[0]
            g_ = giorno(x.pubblicato)
            esito = f"**Già assegnata**: {euro(x.valore_assegnato)}. [{'Esito dell' + chr(39) if g_.split()[0] in ('8', '11') else 'Esito del '}{g_}]({x.link})"
        elif r.codice == "P239":
            esito = "**Da verificare.** Su TED c'è l'esito di un lotto, [maggio 2025](https://ted.europa.eu/it/notice/-/detail/295931-2025). Il resto non lo abbiamo trovato."
        else:
            esito = "**Da verificare.** Su TED non abbiamo trovato né la gara né l'esito."
        in_gara.append({"lavoro": parte(r), "pagina": int(r.pagina), "esito": esito})
    senza = opere.set_index("opera").loc[list(OPERE_SCOPERTE)].reset_index().sort_values("costo", ascending=False)

    it_ = pn[pn.gruppo == "Stato Fase Iter di Progetto"].set_index("voce")
    val = pn[pn.gruppo == "Esito Ultima Validazione"].set_index("voce")
    man = d["manovra"]
    v = {"data": giorno(data), "gare": len(g), "entro_mese": int((g.scadenza <= (date.fromisoformat(data) + timedelta(days=30)).isoformat()).sum()),
         "costo": it(opere.costo.sum() / 1000), "assegnati": it(opere.assegnati.sum() / 1000), "in_gara": len(in_gara), "gia_assegnate": len(ass),
         "manovra_totale": it(sum(x[1] + x[2] for x in man) / 1000, 1), "manovra_manut": it(sum(x[1] + x[2] for x in man[:2])),
         "attesa": len(attesa), "senza_max": it((senza.assegnati / senza.costo).max() * 100), "cdp": CDP_RFI,
         "qual": "https://www.rfi.it/it/fornitori-e-gare/qualificazione-operatori-economici",
         "pnrr_progetti": int(it_.progetti.sum()), "pnrr_mld": it(it_.pnrr_mln.sum() / 1000, 1), "pnrr_conclusi": int(it_.progetti["Progetto con iter concluso"]),
         "pnrr_nonval": int(val.progetti["Non validato"]), "pnrr_nonval_mld": it(val.pnrr_mln["Non validato"] / 1000, 1)}
    testi = {k: x.format(**v) for k, x in d.items() if isinstance(x, str)}
    return {**testi, "aggiornati": data, "cdp": CDP_RFI, "gare": gare, "attesa": attesa, "in_gara": in_gara,
            "senza": [[OPERE_SCOPERTE[r.opera], it(r.costo), it(r.assegnati), int(r.pagina)] for r in senza.itertuples()],
            "manovra": [[x[0], it(x[1]), it(x[2])] for x in man] + [["Totale", it(sum(x[1] for x in man)), it(sum(x[2] for x in man))]]}


FASCE_COMUNI = [(1000, "fino a 1.000 abitanti"), (3000, "da 1.000 a 3.000 abitanti"), (5000, "da 3.000 a 5.000 abitanti"), (10000, "da 5.000 a 10.000 abitanti"),
                (20000, "da 10.000 a 20.000 abitanti"), (60000, "da 20.000 a 60.000 abitanti"), (250000, "da 60.000 a 250.000 abitanti"), (10**9, "con più di 250.000 abitanti")]


def comuni_web() -> None:
    """Scrive docs/comuni.json per la scheda «Il tuo Comune» (temi/comuni.yaml, temi/comuni_regola.md). Il sito lo scarica solo quando serve."""
    f, y = RADICE / "dati" / "serie" / "15_comuni.csv", RADICE / "temi" / "comuni.yaml"
    if not f.exists() or not y.exists():
        return
    c = yaml.safe_load(leggi(y))
    d = pd.read_csv(f, dtype={"istat": str, "zona_sismica": str, "nome": str, "sigla": str}, keep_default_na=False, na_values=[""])
    ind = [i["id"] for tema in c["temi"] for i in tema["indicatori"]]
    zone = ["Nord", "Centro", "Sud e Isole"]
    d["fascia"] = d.abitanti.map(lambda a: next(k for k, (m, _) in enumerate(FASCE_COMUNI) if a <= m))
    d["z"] = d.zona.map(zone.index)

    def gruppo(s: pd.Series, ambito: str) -> list:
        q = s.quantile([.25, .5, .75])
        return [len(s), *(round(float(x), 2) for x in q), ambito]

    gruppi = {}
    for i in ind:              # sezione 2 della regola: almeno 20 simili nella zona, altrimenti tutta Italia; sotto 10 nessun confronto
        for k in range(len(FASCE_COMUNI)):
            tutti = d.loc[d.fascia == k, i].dropna()
            for z, nome in enumerate(zone):
                s = d.loc[(d.fascia == k) & (d.z == z), i].dropna()
                if len(s) >= 20:
                    gruppi[f"{i}|{z}|{k}"] = gruppo(s, nome)
                elif len(tutti) >= 10:
                    gruppi[f"{i}|{z}|{k}"] = gruppo(tutti, "Italia")
    extra = [i["prima"] for tema in c["temi"] for i in tema["indicatori"] if i.get("prima")] + ["zona_sismica", "confini_cambiati"]
    regioni = sorted(d.regione.unique())
    pul = lambda v: None if pd.isna(v) else (int(v) if isinstance(v, (float, np.floating)) and float(v).is_integer() else v)
    righe = [[x.istat, x.nome, x.sigla, regioni.index(x.regione), x.z, x.fascia, int(x.abitanti), *[pul(getattr(x, i)) for i in ind + extra]] for x in d.itertuples()]
    out = {"testi": c["testi"], "temi": c["temi"], "campi": ind + extra, "fasce": [n for _, n in FASCE_COMUNI], "regioni": regioni, "gruppi": gruppi, "comuni": righe}
    (RADICE / "docs" / "comuni.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":"), allow_nan=False), encoding="utf-8")
    print(f"docs/comuni.json: {(RADICE / 'docs' / 'comuni.json').stat().st_size / 1024:.0f} KB, {len(righe)} Comuni")


def voti_camera() -> dict:
    """Voti finali e fiducie alla Camera, per gruppo (dati/script/12_voti_camera.py, testi in temi/voti.yaml)."""
    d = RADICE / "dati" / "serie"
    if not all((d / f"12_voti_camera{x}.csv").exists() for x in ("", "_gruppi", "_tipi")):
        return {}
    testo = {"id": str, "atto": str}
    v = pd.read_csv(d / "12_voti_camera.csv", dtype=testo, keep_default_na=False).sort_values(["data", "id"], ascending=False)
    g = pd.read_csv(d / "12_voti_camera_gruppi.csv", dtype=testo, keep_default_na=False)
    nomi = {"FDI": "Fratelli d'Italia", "PD-IDP": "Partito Democratico", "LEGA": "Lega", "M5S": "Movimento 5 Stelle", "FI-PPE": "Forza Italia",
            "AVS": "Alleanza Verdi e Sinistra", "AZ": "Azione", "IV-CR": "Italia Viva", "NM": "Noi Moderati", "MISTO": "Misto"}

    def sigla(x: str) -> str:
        if x in nomi:
            return x
        if x.startswith("NM"):
            return "NM"
        if x.startswith("M-") or x == "------":  # «------» = deputato appena entrato, ancora senza gruppo
            return "MISTO"
        if x == "IVICRE":
            return "IV-CR"
        if x in ("AIV-RE", "A-IV-RE", "AZ-PER-RE", "APERRE"):
            return "AZ"
        raise ValueError(f"gruppo non previsto: {x}")

    g["g"] = g.gruppo.map(sigla)
    g["assenti"] = g.missione + g.non_partecipa
    conti = {i: {r.g: [int(r.favorevoli), int(r.contrari), int(r.astenuti), int(r.assenti)] for r in t.itertuples()}
             for i, t in g.groupby(["id", "g"])[["favorevoli", "contrari", "astenuti", "assenti"]].sum().reset_index().groupby("id")}

    def posizione(c: list) -> str:
        tot = sum(c[:3])
        if not tot:
            return ""
        return "fca"[c.index(max(c[:3]))] if max(c[:3]) / tot >= 2 / 3 else "d"

    def genere(t: str) -> str:
        if re.search(r"ratifica ed esecuzione|adesione della Repubblica", t, re.I):
            return "trattato"
        return "decreto" if re.match(r"\W*(S\. ?\d+\W+)?Conversione in legge", t, re.I) else "altro"

    righe, pos = [], {}
    for r in v.itertuples():
        c = conti.get(r.id, {}) if r.conti_ok else {}
        p = {k: posizione(x) for k, x in c.items() if k != "MISTO"}
        riga = {"id": r.id, "data": r.data, "tipo": r.tipo, "atto": r.atto, "titolo": r.titolo, "legge": r.legge, "genere": genere(r.titolo),
                "ok": int(r.approvato), "voti": [int(r.favorevoli), int(r.contrari), int(r.astenuti)], "gruppi": c, "pos": p, "link": r.link}
        if r.segreto:
            riga["segreto"] = 1
        righe.append(riga)
        if c and r.tipo == "finale" and riga["genere"] != "trattato":
            pos[r.id] = p
    gruppi = [k for k in nomi if k != "MISTO"]
    insieme = {a: {} for a in gruppi}
    for a in gruppi:
        for b in gruppi:
            if a != b:
                comuni = [(p[a], p[b]) for p in pos.values() if p.get(a, "") in tuple("fca") and p.get(b, "") in tuple("fca")]
                insieme[a][b] = [sum(x == y for x, y in comuni), len(comuni)]
    scelte = {a: {k: sum(p.get(a) == k for p in pos.values()) for k in "fcad"} for a in gruppi}
    tipi = pd.read_csv(d / "12_voti_camera_tipi.csv")
    return {"testi": yaml.safe_load(leggi(RADICE / "temi" / "voti.yaml")) or {}, "nomi": nomi, "voti": righe, "insieme": insieme,
            "scelte": scelte, "base": len(pos), "tutte": int(tipi.votazioni.sum())}


def tassazione() -> dict:
    """Osservatorio della tassazione (analisi/chi_paga/osservatorio.py): righe compatte (colonne + valori) per il sito."""
    d = RADICE / "analisi" / "chi_paga"
    if not (d / "osservatorio_lavoro.csv").exists():
        return {}
    def compatta(nome: str, colonne: list[str]) -> dict:
        t = pd.read_csv(d / nome)[colonne]
        return {"col": colonne, "righe": [[pulisci(v) for v in r] for r in t.itertuples(index=False)]}
    reg = pd.concat([pd.read_csv(f).fillna("") for f in (RADICE / "dati" / "serie" / "_registro_10e.csv",
                                                           RADICE / "dati" / "serie" / "_registro_10f.csv",
                                                           RADICE / "dati" / "serie" / "_registro_10g.csv",
                                                           RADICE / "dati" / "serie" / "_registro_10h.csv") if f.exists()])
    fb = RADICE / "dati" / "serie" / "10f_bollo_auto_regioni_2026.csv"
    bollo = pd.read_csv(fb).astype(object).where(lambda x: x.notna(), None).to_dict("records") if fb.exists() else []
    luoghi = pd.read_csv(d / "osservatorio_luoghi.csv").fillna("")
    # potere d'acquisto per governo (dati/script/10g_potere_acquisto_governi.py); governi indicati con le date
    def serie_10g(nome: str, filtro=lambda t: t) -> list:
        f = RADICE / "dati" / "serie" / f"10g_{nome}.csv"
        return filtro(pd.read_csv(f)).to_dict("records") if f.exists() else []
    solo_it = lambda t: t[t.paese == "IT"].drop(columns="paese")
    return {
        **(yaml.safe_load(leggi(d / "tassazione_pagina.yaml")) or {}),
        "lavoro": compatta("osservatorio_lavoro.csv", ["forma", "variante", "citta", "lordo", "imposte_stato", "irap",
                                                       "addizionale_regionale", "addizionale_comunale", "contributi", "netto",
                                                       "contributi_datore", "regola", "nota"]),
        "famiglie": compatta("osservatorio_famiglie.csv", ["famiglia", "componenti", "figli", "redditi", "citta", "lordo",
                                                           "contributi", "irpef", "addizionale_regionale", "addizionale_comunale",
                                                           "bonus_lavoro", "isee_stimato", "assegno_unico", "tari_stimata",
                                                           "imposta_rc_auto", "resta_alla_famiglia", "resta_pct"]),
        "ocse": pd.read_csv(d / "osservatorio_ocse.csv").fillna("").to_dict("records"),
        "proposte": pd.read_csv(d / "osservatorio_proposte.csv").fillna("").to_dict("records"),
        "luoghi": luoghi.to_dict("records"),
        "fonti": reg[["nome", "fonte", "url", "scaricato", "nota"]].to_dict("records"),
        "bollo": [{k: (pulisci(v) if isinstance(v, float) else v) for k, v in r.items()} for r in bollo],
        "governi": {"effetti": serie_10g("netto_reale_governi", solo_it),
                    "anni": serie_10g("netto_reale_anni", lambda t: solo_it(t)[["tipo", "anno", "lordo", "netto_reale", "contributi_pct", "irpef_pct"]]),
                    "voci": serie_10g("pressione_fiscale_voci"),
                    "famiglie": serie_10g("reddito_reale_famiglie", lambda t: t[t.geo.isin(["IT", "EU27_2020"])])},
        "carburanti": carburanti(),
        "atto_proposte": (yaml.safe_load(leggi(d / "parametri.yaml")) or {}).get("proposte_non_legge", {}).get("link", ""),
    }


def governi() -> dict:
    """Governi a confronto (storia/script/governi.py): indicatori per mandato, Italia rispetto a Francia, Germania e
    Spagna. Nella pagina i governi sono indicati per date: i nomi restano solo in storia/governi.csv come dato storico."""
    d = RADICE / "storia"
    if not (d / "governi_confronto.csv").exists():
        return {}
    def righe(f: Path) -> list:
        if not f.exists():
            return []
        c = pd.read_csv(f)
        c = c[c.confrontabile.astype(str).str.lower().isin(["si", "sì", "true", "1"])]
        return [{"u": r.unita_id, "g": r.governo_periodo, "v": r.versione, "anni": str(r.anni) if pd.notna(r.anni) else "",
                 "amb": r.ambito, "ind": r.indicatore, "um": r.unita_misura, "verso": r.verso,
                 "it": pulisci(r.valore_italia), "vic": pulisci(r.valore_vicini), "diff": pulisci(r.differenza),
                 "rango": pulisci(r.rango), "n": pulisci(r.n_confrontati), "base": r.base_del_rango if pd.notna(r.base_del_rango) else ""}
                for r in c.itertuples()]
    pag = yaml.safe_load(leggi(d / "governi_pagina.yaml")) if (d / "governi_pagina.yaml").exists() else {}
    pag = pag or {}
    # vista per legislatura (storia/script/legislature.py): stesse righe, testi propri
    if isinstance(pag.get("legislature"), dict):
        pag["legislature"] = {**pag["legislature"], "righe": righe(d / "legislature_confronto.csv")}
    # pagina "Verifica un confronto": definizioni degli indicatori e serie annuali (Italia e vicini)
    if isinstance(pag.get("verifica"), dict):
        sys.path.insert(0, str(d / "script"))
        import governi as G  # storia/script/governi.py: stesse serie e stesse regole del confronto
        ind, serie = [], {}
        reg = pd.read_csv(d / "serie" / "_registro.csv").set_index("nome")
        for i in G.INDICATORI:
            S = G.leggi_serie(i["file"])
            segno = i.get("segno", 1)
            paesi = ["IT"] + (G.VICINI if i["vicini"] else [])
            serie[i["file"]] = {p_: [[a, round(segno * v, 3)] for a, v in sorted(S.get(p_, {}).items()) if a >= 1970] for p_ in paesi}
            if i.get("germania_zero"):
                serie[i["file"]]["DE"] = [[a, 0.0] for a, _ in serie[i["file"]]["IT"]]
            with open(d / "serie" / f"{i['file']}.csv", encoding="utf-8") as f:
                fonti = sorted({r["fonte"].strip() for r in csv.DictReader(f) if r["paese"] in paesi and "previsione" not in r["fonte"].lower()})
            r = reg.loc[i["file"]] if i["file"] in reg.index else {}
            ind.append({k: i[k] for k in ("id", "nome", "file", "tipo", "verso", "ambito", "unita", "vicini")}
                       | {"fonte": "; ".join(fonti), "descr": str(r.get("descrizione", "")), "url": str(r.get("url", "")),
                          "anni_dati": str(r.get("anni_disponibili", ""))})
        pag["verifica"] = {**pag["verifica"], "ind": ind, "serie": serie, "primo": G.PRIMO_ANNO, "ultimo": G.ULTIMO_ANNO}
    # punteggio da più punti di vista (storia/script/punti_di_vista.py)
    if isinstance(pag.get("punti_di_vista"), dict) and (d / "punti_di_vista.csv").exists():
        pv = pd.read_csv(d / "punti_di_vista.csv", keep_default_na=False)
        am = pd.read_csv(d / "punti_di_vista_ambiti.csv", keep_default_na=False)
        num = ("punteggio_equo", "p10", "p90", "posto_equo", "primo_terzo", "ultimo_terzo", "pesi_uguali",
               "posto_pesi_uguali", "posto_migliore", "posto_peggiore", "n_unita")
        ambiti = {}
        for r in am.itertuples():
            ambiti.setdefault(r.tipo, {}).setdefault(r.id, {}).setdefault(r.versione, {})[r.ambito] = (
                None if r.posizione == "" else float(r.posizione))
        pag["punti_di_vista"] = {**pag["punti_di_vista"], "ambiti": ambiti,
                                 "righe": {t: [{k: (float(v) if k in num else str(v)) for k, v in r.items() if k != "tipo"}
                                               for r in pv[pv.tipo == t].sort_values("posto_equo").to_dict("records")]
                                           for t in ("governo", "legislatura")}}
    return {**pag, "righe": righe(d / "governi_confronto.csv")}



def _data_iso(v: str) -> str:
    """Data in formato AAAA-MM-GG da '2026-11-18T11:00:00+0100', '18.11.2026' o 'Thu, 17 Sep 2026 14:11:22 GMT'."""
    v = (v or "").strip()
    if not v:
        return ""
    m = re.match(r"(\d{4}-\d{2}-\d{2})", v)
    if m:
        return m.group(1)
    m = re.match(r"(\d{2})\.(\d{2})\.(\d{4})", v)
    if m:
        return f"{m.group(3)}-{m.group(2)}-{m.group(1)}"
    try:
        from email.utils import parsedate_to_datetime
        return parsedate_to_datetime(v).date().isoformat()
    except (TypeError, ValueError):
        return ""


def catalogo_fonti() -> dict:
    """Stato delle fonti: ogni serie registrata dagli script (dati/serie/_registro_*.csv), con la data dell'ultimo
    aggiornamento alla fonte (registro, indice Eurostat o intestazione Last-Modified dei file controllati dalla
    sentinella) e la data dell'ultimo scaricamento; più l'esito dell'ultimo controllo della sentinella."""
    stato = json.loads(leggi(QUI / "stato" / "fonti.json") or "{}")
    sent = json.loads(leggi(QUI / "stato" / "ultima_sentinella.json") or "{}")
    euro, firme = stato.get("eurostat", {}), stato.get("file", {})
    serie = []
    for f in sorted((RADICE / "dati" / "serie").glob("_registro_*.csv")):
        area = f.stem.removeprefix("_registro_")
        for x in pd.read_csv(f, dtype=str).fillna("").to_dict("records"):
            urls = [u for u in re.split(r"\s*;\s*|\s+", x.get("url", "")) if u.startswith("http")]
            agg = _data_iso(x.get("aggiornato_fonte", ""))
            if not agg:
                codici = [m.group(1) for u in urls for m in [re.search(r"/data/([A-Za-z0-9_]+)", u)] if m and "eurostat" in u]
                agg = max((_data_iso(euro.get(c, "")) for c in codici), default="")
            if not agg:
                agg = max((_data_iso((firme.get(u, "") + "||").split("|")[1]) for u in urls), default="")
            file = f"dati/serie/{x['nome']}.csv"
            serie.append({"nome": x["nome"], "area": area, "fonte": x.get("fonte", ""), "url": urls[0] if urls else "",
                          "nota": x.get("nota", ""), "scaricato": _data_iso(x.get("scaricato", "")), "aggiornato": agg,
                          "file": file if (RADICE / file).exists() else ""})
    return {"serie": serie,
            "controllo": {"data": sent.get("data", ""), "modalita": sent.get("modalita", ""),
                          "errori": sent.get("errori", []), "ultimo_completo": stato.get("ultimo_completo", ""),
                          "eurostat": len(euro), "file": len(firme), "pagine": len(stato.get("pagine", {})),
                          "aggiornati": len(sent.get("eurostat_aggiornati", [])) + len(sent.get("file_aggiornati", [])),
                          "documenti_nuovi": len(sent.get("documenti_nuovi", []))}}



def busta_paga() -> dict:
    """Calcolatore della busta paga: regole 2026 verificate (analisi/chi_paga/parametri.yaml) e misure del programma
    (programma/busta_paga.yaml). Il calcolo è in docs/busta.js, con i casi di prova in sistema/prova_busta.js."""
    f, g = RADICE / "analisi" / "chi_paga" / "parametri.yaml", RADICE / "programma" / "busta_paga.yaml"
    if not (f.exists() and g.exists()):
        return {}
    par, bp = yaml.safe_load(leggi(f)) or {}, yaml.safe_load(leggi(g)) or {}
    return {"regole": {k: par[k] for k in ("irpef", "addizionali", "inps")}, "regole_2026": bp.get("regole_2026", {}),
            "programma": bp.get("programma", {}), "anno": bp.get("anno")}


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    conf = yaml.safe_load(leggi(QUI / "config.yaml"))

    # Proposte: esito del motore, varianti, schede, punteggi mediani del panel
    prop = pd.read_csv(RADICE / "motore" / "proposte.csv")
    esito = pd.read_csv(RADICE / "motore" / "esito_proposte.csv").set_index("proposta_id")
    S, _, valutatori, ids = decidi.carica_panel()
    mediana = np.median(S, axis=0)  # p, v, h
    pos = {p: i for i, p in enumerate(ids)}
    var = pd.concat([pd.read_csv(f).assign(_file=f"programma/varianti/{f.name}")
                     for f in sorted((RADICE / "programma" / "varianti").glob("*.csv"))])
    var["variante"] = var.variante.str.upper().str.strip()
    sk = schede()
    conf_f = RADICE / "giuridico" / "conformita.csv"
    giur = pd.read_csv(conf_f, dtype=str).fillna("") if conf_f.exists() else pd.DataFrame(columns=["tipo", "id"])
    campi_g = ["tipo", "id", "ambito", "esito", "norme", "fonti", "motivazione", "condizioni"]
    proposte = []
    for r in prop.itertuples():
        e = esito.loc[r.proposta_id]
        vv = var[var.proposta_id == r.proposta_id].drop_duplicates("variante")
        proposte.append({
            "id": r.proposta_id, "titolo": r.titolo, "area": r.proposta_id[:2], "classe": e.classe,
            "utilita": pulisci(e.utilita_attesa), "p_prima_meta": pulisci(e.p_prima_meta),
            "rango": [int(e.rango_p5), int(e.rango_p95)], "costo_pieno": pulisci(e.costo_medio),
            "linea_rossa": bool(e.linea_rossa), "trainanti": e.valori_trainanti if isinstance(e.valori_trainanti, str) else "",
            "punteggi": mediana[pos[r.proposta_id]].round(2).tolist() if r.proposta_id in pos else None,
            "varianti": [{"variante": x.variante, "intensita": pulisci(x.intensita), "costo": pulisci(x.costo_regime),
                          "descrizione": x.descrizione, "strumento": getattr(x, "strumento", "")} for x in vv.itertuples()],
            "scheda": sk.get(r.proposta_id, ""),
            "file_varianti": vv["_file"].iloc[0] if len(vv) else "",
            "giuridico": giur[((giur.tipo == "proposta") & (giur.id == r.proposta_id))
                              | ((giur.tipo == "variante") & giur.id.str.startswith(r.proposta_id + ":"))]
                         .reindex(columns=campi_g).to_dict("records"),
        })

    # Scenari del programma
    scen = []
    prel = prelievi_varianti()
    for sid, nome, desc, f in SCENARI:
        s = scenario(RADICE / "programma" / f, prel)
        if s:
            difesa = (s["misure"].get("07-C5") or {}).get("costo", 0)
            if sid == "difesa" and difesa:  # senza questa riga il totale sembra contraddire i +9,1 mld
                it = lambda x: f"{x:.1f}".replace(".", ",")
                desc = (f"Spesa militare in crescita graduale, +{it(difesa)} mld l'anno a regime (2034). Per restare senza "
                        f"deficit le altre misure scendono a {it(s['spesa'] - difesa)} mld l'anno")
            scen.append({"id": sid, "nome": nome, "descrizione": desc, **s, "annuale": annuale(f), "calendario": calendario(f)})

    # Coperture
    menu = pd.read_csv(RADICE / "programma" / "coperture_menu.csv")
    col = [c for c in ["misura_id", "descrizione", "fondo_id", "gettito_min", "gettito_max", "anno_regime", "chi_paga",
                       "soggetti_coinvolti", "RIS", "FID", "INN", "BEN", "APC", "BPA", "FUT", "EQU", "SIC", "CIT", "strumento", "fonte_dato",
                       "livello"] if c in menu.columns]

    # Cruscotto con serie per i grafici
    ind = json.loads(leggi(QUI / "stato" / "indicatori.json") or "[]")
    cat_fonti = catalogo_fonti()
    registro = {x["nome"]: x for x in cat_fonti["serie"]}
    dc = json.loads(leggi(QUI / "stato" / "doppio_controllo.json") or "{}")
    avvertenze = trappole.controlla(conf, dc)
    for i, cfg in zip(ind, conf.get("indicatori", [])):
        if cfg["id"] in avvertenze:
            i["trappole"] = avvertenze[cfg["id"]]
        c = (dc.get("indicatori") or {}).get(i.get("id"))
        if c:
            i["controllo"] = {**c, "aggiornato": dc.get("aggiornato")}
        r = registro.get(cfg.get("serie") or "00c_rendimenti_decennali", {})
        i["fonte"] = {k: r.get(k, "") for k in ("fonte", "url", "aggiornato", "scaricato", "file")}
        d = pipeline.serie_indicatore(cfg)
        if d is not None and not d.empty:
            d = d.tail(36)
            i["serie"] = {"t": [str(x) for x in d.time], "v": [pulisci(x) for x in d.valore]}
    attive = set(json.loads(leggi(QUI / "stato" / "allerte.json") or "[]"))
    regole = [{k: r.get(k) for k in ("id", "indicatore", "condizione", "messaggio", "azione", "priorita", "sospendi")}
              for r in conf.get("regole", [])]

    # Bollettini (gli ultimi 60)
    boll = sorted((QUI / "bollettini").glob("20*.md"), reverse=True)[:60]

    dati = {
        "generato": datetime.now().isoformat(timespec="minutes"),
        "aree": AREE,
        "valori": valori_carta(),
        "valutatori": valutatori,
        "proposte": proposte,
        "scenari": scen,
        "coperture": [{**c, "giuridico": giur[(giur.tipo == "copertura") & (giur.id == c["misura_id"])]
                       .reindex(columns=campi_g).to_dict("records")} for c in records(menu[col])],
        "indicatori": ind,
        "fonti": cat_fonti,
        "regole": regole,
        "allerte_attive": sorted(attive),
        "bollettini": [{"data": f.stem, "testo": leggi(f)} for f in boll],
        "repo": repo_url(),
        "analisi": analisi(),
        "obiettivi": obiettivi(),
        "schema": schema(),
        "pacchetto": [{"id": f.stem.split("_")[0], "file": f"pacchetto/{f.name}", "testo": leggi(f)}
                      for f in sorted((RADICE / "pacchetto").glob("*.md")) if f.name != "README.md"]
                     if (RADICE / "pacchetto").exists() else [],
        "profili": (yaml.safe_load(leggi(RADICE / "programma" / "profili.yaml")) or {}).get("profili", [])
                   if (RADICE / "programma" / "profili.yaml").exists() else [],
        "osservatorio": osservatorio(),
        "mappa": mappa(),
        "comunita": {"regole": leggi(RADICE / "comunita" / "regole.md"), "privacy": leggi(RADICE / "comunita" / "privacy.md")},
        "lezioni": leggi(RADICE / "apprendimento" / "lezioni.md"),
        "integrita": integrita(),
        "governo": governo(),
        "europa": europa(),
        "costituzione": costituzione(),
        "motore": motore_web(),
        "proposte_validate": json.loads(leggi(RADICE / "proposte" / "validati.json") or "[]"),
        "storia": storia(),
        "chi_paga": chi_paga(),
        "tassazione": tassazione(),
        "sicurezza": sicurezza(),
        "voti_camera": voti_camera(),
        "promesse": promesse_voti(),
        "mantenute": promesse_mantenute(),
        "infrastrutture": infrastrutture(),
        "pnrr": pnrr(),
        "scenari_anno": scenari_anno(),
        "ferrovie": ferrovie(),
        "trappole": [{k: t.get(k) for k in ("id", "titolo", "domanda", "rischio", "controllo", "dove")}
                     for t in trappole.leggi_regole()["trappole"]],
        "governi": governi(),
        "quattro_domande": {k: v for f in sorted((RADICE / "programma").glob("quattro_domande_*.yaml"))
                            for k, v in ((yaml.safe_load(leggi(f)) or {}).get("proposte") or {}).items()},
        "oceano_blu": yaml.safe_load(leggi(RADICE / "programma" / "oceano_blu.yaml")) if (RADICE / "programma" / "oceano_blu.yaml").exists() else {},
        "ai": yaml.safe_load(leggi(RADICE / "programma" / "ai_pagina.yaml")) if (RADICE / "programma" / "ai_pagina.yaml").exists() else {},
        "busta": busta_paga(),
        "notizie": dict(yaml.safe_load(leggi(RADICE / "notizie" / "notizie.yaml")) or {},
                        controllo=json.loads(leggi(RADICE / "notizie" / "stato" / "controllo.json")) if (RADICE / "notizie" / "stato" / "controllo.json").exists() else {},
                        altrove=json.loads(leggi(RADICE / "notizie" / "stato" / "altrove.json"))[:12] if (RADICE / "notizie" / "stato" / "altrove.json").exists() else [],
                        collegamenti=(yaml.safe_load(leggi(RADICE / "notizie" / "fonti_altrove.yaml")) or {}).get("collegamenti", []) if (RADICE / "notizie" / "fonti_altrove.yaml").exists() else []) if (RADICE / "notizie" / "notizie.yaml").exists() else {},
        "impara": yaml.safe_load(leggi(RADICE / "impara" / "lezioni.yaml")) if (RADICE / "impara" / "lezioni.yaml").exists() else {},
        "tavolo": {"catalogo": yaml.safe_load(leggi(RADICE / "tavolo" / "problemi.yaml")),
                   "esito": json.loads(leggi(RADICE / "tavolo" / "esito.json")),
                   "schede": {f.stem: leggi(f) for f in sorted((RADICE / "tavolo" / "schede").glob("*.md"))}} if (RADICE / "tavolo" / "esito.json").exists() else {},
        "inefficienze": yaml.safe_load(leggi(RADICE / "programma" / "inefficienze.yaml")) if (RADICE / "programma" / "inefficienze.yaml").exists() else {},
        "lenti": yaml.safe_load(leggi(RADICE / "programma" / "lenti_economiche.yaml")) if (RADICE / "programma" / "lenti_economiche.yaml").exists() else {},
        "parole_semplici": yaml.safe_load(leggi(RADICE / "programma" / "parole_semplici.yaml")) if (RADICE / "programma" / "parole_semplici.yaml").exists() else {},
        "testi_semplici": yaml.safe_load(leggi(RADICE / "programma" / "testi_semplici.yaml")) if (RADICE / "programma" / "testi_semplici.yaml").exists() else {},
        "bilancio_breve": yaml.safe_load(leggi(RADICE / "programma" / "bilancio_breve.yaml")) if (RADICE / "programma" / "bilancio_breve.yaml").exists() else {},
        "numeri": {"cifre_verificate": 334, "proposte": len(proposte),
                   "varianti": int(var.drop_duplicates(["proposta_id", "variante"]).shape[0]),
                   "coperture": len(menu), "valori": len(valori_carta()),
                   "serie": len([f for f in (RADICE / "dati" / "serie").glob("*.csv") if not f.name.startswith("_")])},
        "documenti": {"carta": leggi(RADICE / "01_carta_valori.md"),
                      "programma": leggi(RADICE / "20_programma_governai.md"),
                      "sintesi": leggi(RADICE / "21_idee_in_sintesi.md"),
                      "equita": leggi(RADICE / "23_equita_e_linguaggio.md") if (RADICE / "23_equita_e_linguaggio.md").exists() else "",
                      "metodo": leggi(RADICE / "00_metodo.md"),
                      "garanzie": leggi(RADICE / "24_garanzie_e_responsabilita.md") if (RADICE / "24_garanzie_e_responsabilita.md").exists() else "",
                      "sistema": leggi(QUI / "README.md"),
                      "giuridico": leggi(RADICE / "giuridico" / "quadro.md"),
                      "confronto": leggi(RADICE / "benchmark" / "confronto.md"),
                      "partiti": leggi(RADICE / "benchmark" / "confronto_programmi.md"),
                      "ue": leggi(RADICE / "europa" / "semestre.md") if (RADICE / "europa" / "semestre.md").exists() else "",
                      "costituzione": "\n\n---\n\n".join(leggi(f) for f in [RADICE / "costituzione" / "esami" / "AC3174_manovra_2027.md",
                                                                       RADICE / "costituzione" / "esami" / "governai_conti_2027_2029.md"] if f.exists()),
                      "trasparenza": leggi(RADICE / "trasparenza" / "rapporto.md"),
                      "legislazione": leggi(RADICE / "legislazione" / "README.md")},
    }
    dati["temi"] = temi_web(dati)
    dati["parere"] = parere_web(dati)
    dest = RADICE / "docs" / "data.js"
    dest.parent.mkdir(exist_ok=True)
    dest.write_text("window.GOVERNAI = " + json.dumps(dati, ensure_ascii=False, separators=(",", ":")) + ";\n",
                    encoding="utf-8")
    comuni_web()
    print(f"docs/data.js: {dest.stat().st_size / 1024:.0f} KB, {len(proposte)} proposte, {len(scen)} scenari, "
          f"{len(ind)} indicatori, {len(boll)} bollettini")
    return 0


def parere_web(dati: dict) -> dict:
    """Argomenti di «Chiedi un parere» (temi/parere.yaml). Ogni codice deve esistere: indicatori, serie scaricate,
    temi e voci di Governi a confronto. Un argomento senza nessun dato scaricato ferma l'esportazione."""
    f = RADICE / "temi" / "parere.yaml"
    if not f.exists():
        return {}
    P = yaml.safe_load(leggi(f)) or {}
    ind = {i["id"] for i in dati.get("indicatori", [])}
    serie = {x["nome"] for x in (dati.get("fonti") or {}).get("serie", [])}
    temi = {t["id"] for t in (dati.get("temi") or {}).get("temi", [])}
    righe = (dati.get("governi") or {}).get("righe", [])
    ambiti, nomi = {r["amb"] for r in righe}, [r["ind"].lower() for r in righe]
    errori = []
    for a in P.get("argomenti", []):
        i, g = a.get("id"), a.get("governi") or {}
        errori += [f"{i}: indicatore '{x}' non esiste" for x in a.get("indicatori", []) if x not in ind]
        errori += [f"{i}: serie '{x}' non scaricata" for x in a.get("serie", []) if x not in serie]
        errori += [f"{i}: incrocio '{c.get('cosa')}' senza serie scaricata" for c in a.get("incroci", [])
                   if c.get("serie") not in serie or not (c.get("governo") and c.get("indipendente"))]
        errori += [f"{i}: tema '{a['tema']}' non esiste" for _ in [0] if a.get("tema") and a["tema"] not in temi]
        errori += [f"{i}: ambito '{x}' non esiste in Governi a confronto" for x in g.get("ambiti", []) if x not in ambiti]
        errori += [f"{i}: nessun indicatore di Governi a confronto contiene '{x}'" for x in g.get("nomi", [])
                   if not any(x.lower() in n for n in nomi)]
        nid = {n["id"] for n in (dati.get("notizie") or {}).get("notizie", [])}
        errori += [f"{i}: notizia '{x}' non esiste" for x in a.get("risposte", []) if x not in nid]
        errori += [f"{i}: nessun atto comincia con '{a['atti']}'" for _ in [0] if a.get("atti") and not any(
            x["id"].startswith(a["atti"]) for x in (dati.get("osservatorio") or {}).get("atti", []))]
        cf = a.get("cifre") or {}
        errori += [f"{i}: serie '{cf['serie']}' delle cifre non scaricata" for _ in [0] if cf and cf.get("serie") not in serie]
        if not (a.get("indicatori") or a.get("serie") or g or cf):
            errori.append(f"{i}: nessun dato scaricato; prima lo script, poi l'argomento")
    if errori:
        raise SystemExit("temi/parere.yaml: " + "; ".join(errori))
    return P


def temi_web(dati: dict) -> dict:
    """Temi (temi/temi.yaml): solo collegamenti a contenuti che esistono già. Un codice sbagliato ferma l'esportazione."""
    f = RADICE / "temi" / "temi.yaml"
    if not f.exists():
        return {}
    T = yaml.safe_load(leggi(f)) or {}
    esistono = {
        "notizie": {n["id"] for n in (dati.get("notizie") or {}).get("notizie", [])},
        "lezioni": {l["id"] for l in (dati.get("impara") or {}).get("lezioni", [])},
        "problemi": {p["id"] for p in ((dati.get("tavolo") or {}).get("catalogo") or {}).get("problemi", [])},
        "indicatori": {i["id"] for i in dati.get("indicatori", [])},
        "proposte": {p["id"] for p in dati.get("proposte", [])},
    }
    errori = [f"tema {t.get('id')}: {k} '{x}' non esiste"
              for t in T.get("temi", []) for k, ids in esistono.items() for x in (t.get(k) or []) if x not in ids]
    errori += [f"tema {t.get('id')}: area '{t.get('area')}' non esiste" for t in T.get("temi", []) if t.get("area") not in dati.get("aree", {})]
    if errori:
        raise SystemExit("temi/temi.yaml: " + "; ".join(errori))
    return T


if __name__ == "__main__":
    sys.exit(main())
