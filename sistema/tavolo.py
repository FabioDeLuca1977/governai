"""Controlli di coerenza del «Tavolo delle decisioni» (design/06_imparare_e_decidere.md, § 3.3).

Per ogni problema pronto di `tavolo/problemi.yaml` calcola, senza l'AI e in modo ripetibile:

- **dati**: ogni numero citato esiste nella serie indicata, coincide con il valore della serie ed è il più recente;
- **obiettivi**: la base degli obiettivi collegati coincide con la serie;
- **valori**: con i punteggi dei tre valutatori e migliaia di pesi tra i valori (lo stesso metodo di
  motore/decidi.py), quale combinazione di versioni delle proposte dà più beneficio **con la stessa spesa**
  del programma intermedio; quanto spesso vince la combinazione del programma (solidità); che cosa
  cambierebbe la scelta (sensibilità); che cosa si farebbe con più soldi;
- **conti**: costo di ogni versione, fondi da cui preleva, coperture legate a una misura non finanziata;
- **regole**: linee rosse ed esito del controllo giuridico.

Il beneficio di una versione è (punteggio pesato della proposta) × (intensità della versione), come in
programma/ottimizza.py. I punteggi sono dati alla proposta intera: è un limite dichiarato nel tavolo.

Uso:  python sistema/tavolo.py [--n 20000] [--seed 42]
Scrive tavolo/esito.json.
"""
from __future__ import annotations

import argparse
import itertools
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

QUI = Path(__file__).resolve().parent
RADICE = QUI.parent
sys.path.insert(0, str(RADICE / "motore"))
import decidi  # noqa: E402

ORDINE_GIUR = {"compatibile": 0, "condizionato": 1, "richiede_notifica": 2, "incompatibile": 3}
PIU_SOLDI = [0.25, 0.5, 1.0, 2.0]  # mld in più rispetto alla spesa del programma
TOLL = 1e-6
PREMIO_NUCLEO = 10.0  # come programma/ottimizza.py: rende lessicografica la priorità del nucleo


def valore_serie(d: dict) -> dict:
    """Confronta un numero citato con la sua serie. Restituisce l'esito del controllo."""
    f = RADICE / d["serie"]
    if not f.exists():
        return {"esito": "errore", "messaggio": f"la serie {d['serie']} non esiste"}
    t = pd.read_csv(f, dtype=str)
    for k, v in (d.get("filtro") or {}).items():
        if k not in t.columns:
            return {"esito": "errore", "messaggio": f"la colonna {k} non è nella serie"}
        t = t[t[k].str.strip() == str(v)]
    col = d["colonna"]
    if col not in t.columns or t.empty:
        return {"esito": "errore", "messaggio": "nessuna riga della serie corrisponde al filtro"}
    pc = d.get("periodo_colonna")
    ultimo = None
    if pc:
        t = t.sort_values(pc)
        ultimo = str(t[pc].iloc[-1])
        riga = t[t[pc].astype(str) == str(d.get("periodo"))]
        if riga.empty:
            return {"esito": "errore", "messaggio": f"il periodo {d.get('periodo')} non è nella serie (ultimo: {ultimo})"}
    else:
        if len(t) > 1:
            return {"esito": "errore", "messaggio": "il filtro trova più righe: serve una colonna del periodo"}
        riga = t
    x = pd.to_numeric(riga[col].iloc[0], errors="coerce")
    if pd.isna(x):
        return {"esito": "errore", "messaggio": "il valore nella serie è vuoto"}
    cifre = max(0, len(str(d["valore"]).split(".")[1]) if "." in str(d["valore"]) else 0)
    uguale = abs(round(float(x), cifre) - float(d["valore"])) <= 10 ** -cifre / 2 + TOLL
    recente = not pc or str(d.get("periodo")) == ultimo
    if not uguale:
        return {"esito": "avviso", "trovato": float(x),
                "messaggio": f"Nel testo {d['valore']}, nella serie {float(x):g}."}
    if not recente:
        return {"esito": "avviso", "trovato": float(x), "ultimo": ultimo,
                "messaggio": f"Il dato citato è del {d.get('periodo')}, nella serie c'è il {ultimo}."}
    return {"esito": "ok", "trovato": float(x), **({"ultimo": ultimo} if ultimo else {})}


def controlla_obiettivo(o: dict) -> dict:
    s = o.get("serie") or {}
    base = o.get("base") or {}
    if not s or base.get("valore") is None:
        return {"id": o["id"], "esito": "nd", "messaggio": "Obiettivo senza serie collegata: la base non si può controllare."}
    d = {"serie": f"dati/serie/{s['file']}.csv", "filtro": s.get("filtro"), "colonna": s.get("colonna", "valore"),
         "periodo_colonna": s.get("periodo_colonna", "time"), "periodo": base.get("periodo"), "valore": base["valore"]}
    e = valore_serie(d)
    msg = {"ok": "La base dell'obiettivo coincide con la serie ed è l'ultimo dato.",
           }.get(e["esito"], e.get("messaggio", ""))
    if e["esito"] == "avviso" and "trovato" in e and "ultimo" not in e:
        msg = "La base dell'obiettivo non è uguale al dato della serie. " + e["messaggio"]
    return {"id": o["id"], "nome": o.get("nome"), "base": base.get("valore"), "periodo": base.get("periodo"),
            "obiettivo_5a": o.get("obiettivo_5a"), "esito": e["esito"], "messaggio": msg}


def giuridico(conf: pd.DataFrame, pid: str) -> dict:
    g = conf[((conf.tipo == "proposta") & (conf.id == pid)) | ((conf.tipo == "variante") & conf.id.str.startswith(pid + ":"))]
    if g.empty:
        return {"esito": "non_verificato", "ambiti": {}}
    peggiore = max(g.esito, key=lambda e: ORDINE_GIUR.get(e, 1))
    amb = {}
    for r in g.itertuples():
        if ORDINE_GIUR.get(r.esito, 1) >= ORDINE_GIUR.get(amb.get(r.ambito, "compatibile"), 0):
            amb[r.ambito] = r.esito
    return {"esito": peggiore, "ambiti": amb}


def controlla_previsione(pv: dict) -> dict:
    """Confronta la previsione con la serie: in attesa finché non c'è il dato del periodo, poi rispettata o mancata."""
    t = pd.read_csv(RADICE / pv["serie"], dtype=str)
    pc, col = pv["periodo_colonna"], pv["colonna"]
    t = t.sort_values(pc)
    ultimo_p, ultimo_v = str(t[pc].iloc[-1]), float(t[col].iloc[-1])
    base = t[t[pc] == str(pv["base"]["periodo"])]
    base_ok = not base.empty and abs(float(base[col].iloc[0]) - float(pv["base"]["valore"])) < 0.5
    riga = t[t[pc] == str(pv["periodo"])]
    op = {">=": lambda x, s: x >= s, "<=": lambda x, s: x <= s, ">": lambda x, s: x > s, "<": lambda x, s: x < s}[pv["condizione"]]
    if riga.empty:
        esito, valore = "in_attesa", None
    else:
        valore = float(riga[col].iloc[0])
        esito = "rispettata" if op(valore, float(pv["soglia"])) else "mancata"
    brier = None if esito == "in_attesa" else round((float(pv["probabilita"]) - (1.0 if esito == "rispettata" else 0.0)) ** 2, 3)
    return {"esito": esito, "valore": valore, "ultimo_periodo": ultimo_p, "ultimo_valore": ultimo_v,
            "base_coincide": base_ok, "brier": brier}



def it(x: float, d: int = 0) -> str:
    """Numero all'italiana: punto per le migliaia, virgola per i decimali."""
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def accenti(s: str) -> str:
    return re.sub(r"([aeiou])'(?=[\s,.;:)]|$)", lambda m: {"a": "à", "e": "è", "i": "ì", "o": "ò", "u": "ù"}[m.group(1)], s)


def _versioni(m: dict) -> str:
    return ", ".join(f"{p} {NOMI_VAR[v].lower()}" for p, v in m.items() if v != "NULLA") or "nessuna"


NOMI_VAR = {"PIENA": "Piena", "ESSENZIALE": "Essenziale", "PILOTA": "Pilota", "ZERO": "Solo regole", "NULLA": "Non fare nulla"}
ESITI_GIUR = {"compatibile": "compatibile", "condizionato": "compatibile con condizioni",
              "richiede_notifica": "serve una notifica all'UE o un'intesa con le Regioni",
              "incompatibile": "incompatibile", "non_verificato": "non ancora verificata"}


def scrivi_scheda(pb: dict, r: dict, titoli: dict, var: pd.DataFrame, n: int) -> None:
    """Scheda di decisione (design/06, § 3.4) con i pesi del programma: tavolo/schede/<id>.md."""
    V, K = r["valori"], r["valori"]["carta"]
    props = list(V["programma"])
    d0 = pb["dati"]["principale"]
    righe = [f"# Scheda di decisione: {pb['titolo']}", "",
             f"*Scritta in automatico da `sistema/tavolo.py` con i pesi del programma (pesi uguali tra i valori e "
             f"{it(n)} combinazioni di pesi diverse). Le scelte politiche sono di una persona e sono scritte come tali.*", "",
             "## 1. Il problema", "", pb["frase"], "",
             f"Dato principale: {d0['testo']}: **{it(d0['valore'])}** ({d0['periodo']}; {d0['fonte']}; `{d0['serie']}`).", "",
             "## 2. Le opzioni considerate", ""]
    for o in pb["opzioni"]:
        p = o["proposta"]
        vv = ", ".join(f"{NOMI_VAR[x['variante']].lower()} ({it(x['costo'], 2)} mld)" for x in r["opzioni"][p]["versioni"])
        righe.append(f"- **{p}** {accenti(titoli.get(p, '').split(':')[0])}. Sul problema: {o['parte']} Versioni: {vv}.")
    righe += ["", "Strade scartate:"] + [f"- {s['titolo']}: {s['motivo']} ({'scelta di una persona' if s.get('chi') == 'persona' else 'valutazione dell’analisi'})" for s in pb.get("scartate", [])]
    righe += ["", "## 3. I criteri, nell'ordine in cui sono stati applicati", "",
              f"1. Linee rosse: {'superate da ' + ', '.join(r['regole']['linee_rosse']) if r['regole']['linee_rosse'] else 'nessuna proposta le supera'}.",
              "2. Costituzione e regole europee: " + "; ".join(f"{p} {ESITI_GIUR[r['opzioni'][p]['giuridico']['esito']]}" for p in props) + ".",
              f"3. Conti senza deficit: si confrontano combinazioni che costano al massimo {it(V['budget'], 2)} mld l'anno, la spesa del programma.",
              f"4. Prima il nucleo robusto: {', '.join(V['nucleo'])} almeno in versione essenziale, se i soldi bastano.",
              "5. Valori: pesi uguali tra i 10 valori della Carta, con i punteggi di tre valutatori AI indipendenti.", "",
              "## 4. Perché questa opzione", "",
              f"**Decisione del programma:** {_versioni(V['programma'])}. Costo: {it(V['budget'], 2)} mld l'anno, senza deficit.", ""]
    nuc = sum(1 for p in V["nucleo"] if V["programma"][p] in ("PIENA", "ESSENZIALE"))
    righe += [f"- Proposte del nucleo robusto almeno in versione essenziale: {nuc} su {len(V['nucleo'])}.",
              f"- Beneficio sui valori con pesi uguali: {it(V['beneficio_programma'], 2)}, contro {it(K['beneficio_migliore'], 2)} della combinazione migliore con la stessa spesa.",
              f"- La combinazione del programma è la migliore nel {K['vince_programma']:.0%} delle combinazioni di pesi."]
    if not K["coincide"]:
        righe += ["", f"**Deroga dichiarata.** Con la stessa spesa il calcolo sceglierebbe: {_versioni(K['migliore_pesi_uguali'])}. "
                  "La differenza viene dalle scelte di una persona:", ""]
        righe += [f"- {s['data']}: {s['testo']}" for s in pb.get("scelte_persona", [])]
    righe += ["", "## 5. A che cosa si rinuncia", ""]
    fuori = [p for p in props if V["programma"][p] in ("ZERO", "NULLA")]
    elenco_fuori = ", ".join(f"{p} ({NOMI_VAR[V['programma'][p]].lower()})" for p in fuori)
    righe += [f"- Restano solo con le regole o fuori: {elenco_fuori}."]
    for p in fuori:
        o = next(x for x in pb["opzioni"] if x["proposta"] == p)
        righe.append(f"  - {p}: {o['parte']}")
    fondi = sorted({str(x.fondo_id) for x in var.itertuples()
                    if x.proposta_id in props and x.variante == V["programma"].get(x.proposta_id) and str(x.fondo_id) != "nan"})
    righe += [f"- Chi paga: le versioni scelte prelevano da {', '.join(fondi)} (spese fiscali ridotte e risorse riallocate, secondo il menu delle coperture)."]
    righe += [f"- Con più soldi si aggiungerebbe: " + "; ".join(f"+{it(x['extra'], 2)} mld → {_versioni(x['versioni'])}" for x in K["piu_soldi"][:2]) + "."]
    righe += ["", "## 6. Che cosa non sappiamo", ""] + [f"- {x}" for x in pb.get("non_sappiamo", [])]
    righe += ["", "## 7. Chi ha fatto che cosa", "",
              "- **La macchina** (`sistema/tavolo.py`): controllo dei numeri con le serie, confronto, solidità, sensibilità, questa scheda.",
              "- **Agenti AI**: tre valutatori indipendenti per i punteggi sui valori; un agente per il controllo giuridico; l'analisi che ha scritto la previsione.",
              "- **Una persona**, chi guida il progetto: le scelte politiche al punto 4."]
    pv = pb.get("previsione")
    if pv:
        e = r["previsione"]
        righe += ["", "## 8. La previsione", "", f"{pv['testo']} Probabilità: {pv['probabilita']:.0%}. Autore: {pv['autore']}.",
                  f"Condizionata a: {pv['condizionata_a']}. Primo controllo: {pv['primo_controllo']}. "
                  f"Stato: {e['esito'].replace('_', ' ')} (ultimo dato {it(e['ultimo_valore'])}, {e['ultimo_periodo']}).", ""]
        righe += [f"- {x}" for x in pv.get("perche", [])] + [f"- Ipotesi da verificare: {pv['ipotesi_da_verificare']}"]
    cartella = RADICE / "tavolo" / "schede"
    cartella.mkdir(exist_ok=True)
    (cartella / f"{pb['id']}.md").write_text("\n".join(righe) + "\n", encoding="utf-8")


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=20000)
    ap.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()

    cat = yaml.safe_load((RADICE / "tavolo" / "problemi.yaml").read_text(encoding="utf-8"))
    var = pd.concat([pd.read_csv(f) for f in sorted((RADICE / "programma" / "varianti").glob("*.csv"))])
    var["variante"] = var.variante.str.upper().str.strip()
    var = var.drop_duplicates(["proposta_id", "variante"])
    sel = pd.read_csv(RADICE / "programma" / "selezione_intermedio.csv")
    scelte = sel[(sel.tipo == "variante") & (sel.scelta == 1)].set_index("proposta_id").variante.to_dict()
    cop_attive = set(sel[(sel.tipo == "copertura") & (sel.scelta == 1)].chiave)
    menu = pd.read_csv(RADICE / "programma" / "coperture_menu.csv").set_index("misura_id")
    conf = pd.read_csv(RADICE / "giuridico" / "conformita.csv", dtype=str).fillna("")
    esito = pd.read_csv(RADICE / "motore" / "esito_proposte.csv").set_index("proposta_id")
    titoli = pd.read_csv(RADICE / "motore" / "proposte.csv").set_index("proposta_id").titolo.to_dict()
    obiettivi = {o["id"]: o for o in yaml.safe_load((RADICE / "apprendimento" / "obiettivi.yaml").read_text(encoding="utf-8"))["obiettivi"]}

    S, _, valutatori, ids = decidi.carica_panel()
    fattori = decidi.calibrazione(ids)
    pos = {p: i for i, p in enumerate(ids)}
    V = len(decidi.VALORI)

    out = {"generato_con": {"n": a.n, "seed": a.seed, "valutatori": valutatori}, "problemi": {}}
    avvisi = 0
    for pb in cat["problemi"]:
        if pb.get("stato") != "pronto":
            continue
        rng = np.random.default_rng(a.seed)
        r = {"dati": {}, "obiettivi": [], "opzioni": {}, "valori": {}, "conti": {}, "regole": {}}
        # --- dati
        tutti = [("principale", pb["dati"]["principale"])] + [(f"altri.{i}", d) for i, d in enumerate(pb["dati"].get("altri", []))]
        for k, d in tutti:
            r["dati"][k] = valore_serie(d)
        # --- obiettivi
        r["obiettivi"] = [controlla_obiettivo(obiettivi[o]) if o in obiettivi else
                          {"id": o, "esito": "errore", "messaggio": "Obiettivo non trovato."} for o in pb.get("obiettivi", [])]
        # --- opzioni: versioni di ogni proposta, più «non fare nulla»
        props = [o["proposta"] for o in pb["opzioni"]]
        scelte_var = []
        for p in props:
            vv = var[var.proposta_id == p].sort_values("costo_regime", ascending=False)
            versioni = [{"variante": x.variante, "intensita": float(x.intensita), "costo": round(float(x.costo_regime), 4)}
                        for x in vv.itertuples()]
            versioni.append({"variante": "NULLA", "intensita": 0.0, "costo": 0.0})
            scelte_var.append(versioni)
            e = esito.loc[p]
            r["opzioni"][p] = {"versioni": versioni, "nel_programma": scelte.get(p, "NULLA"),
                               "classe": e.classe, "p_prima_meta": round(float(e.p_prima_meta), 3),
                               "linea_rossa": bool(e.linea_rossa), "giuridico": giuridico(conf, p)}
        # --- valori: combinazioni con la stessa spesa del programma
        combo = list(itertools.product(*[range(len(v)) for v in scelte_var]))
        Int = np.array([[scelte_var[j][c[j]]["intensita"] for j in range(len(props))] for c in combo])  # C×P
        Cst = np.array([sum(scelte_var[j][c[j]]["costo"] for j in range(len(props))) for c in combo])
        # Carta, regola 7: prima il nucleo robusto, almeno in versione essenziale (stesso premio di ottimizza.py)
        nucleo = [r["opzioni"][p]["classe"] == "robusta" for p in props]
        Prem = np.array([sum(PREMIO_NUCLEO for j in range(len(props))
                             if nucleo[j] and scelte_var[j][c[j]]["variante"] in ("PIENA", "ESSENZIALE")) for c in combo])
        prog = tuple(next(i for i, v in enumerate(scelte_var[j]) if v["variante"] == r["opzioni"][p]["nel_programma"])
                     for j, p in enumerate(props))
        i_prog = combo.index(prog)
        budget = float(Cst[i_prog])
        idx = [pos[p] for p in props]
        # utilità per estrazione (stesso campionamento di decidi.simula, solo sulle proposte del problema)
        sim = decidi.simula(S[:, idx], a.n, rng, fattori=fattori[idx])
        U = sim["U"].astype(np.float64)  # n×P
        ammesse = Cst <= budget + TOLL
        H3 = np.ones(3) / 3
        Umed = S[:, idx].mean(0)  # P×V×H, media dei valutatori
        per_valore = np.array([(Umed[j] @ H3) * fattori[idx][j] for j in range(len(props))])  # P×V
        u_ug = per_valore @ (np.ones(V) / V)
        for j, p in enumerate(props):
            r["opzioni"][p]["per_valore"] = [round(float(x), 4) for x in per_valore[j]]
        nomi = lambda m: {p: scelte_var[j][combo[m][j]]["variante"] for j, p in enumerate(props)}  # noqa: E731

        def analizza(premio: np.ndarray) -> dict:
            val = U @ Int.T + premio  # n×C
            val[:, ~ammesse] = -np.inf
            migliore = val.argmax(1)
            v_ug = np.where(ammesse, Int @ u_ug + premio, -np.inf)
            best = int(v_ug.argmax())
            freq = {}
            for j, p in enumerate(props):
                sj = np.array([combo[m][j] for m in migliore])
                freq[p] = {scelte_var[j][k]["variante"]: round(float((sj == k).mean()), 3) for k in range(len(scelte_var[j]))}
            sens = []
            for k, vid in enumerate(decidi.VALORI):
                for f in [1.5, 2, 3, 4, 5, 7, 10, 0.5, 0.25, 0.0]:
                    w = np.ones(V)
                    w[k] = f
                    w /= w.sum()
                    bb = int(np.where(ammesse, Int @ (per_valore @ w) + premio, -np.inf).argmax())
                    if bb != best:
                        sens.append({"valore": vid, "fattore": f,
                                     "diventa": {p: x for p, x in nomi(bb).items() if x != nomi(best)[p]}})
                        break
            piu = []
            for extra in PIU_SOLDI:
                bb = int(np.where(Cst <= budget + extra + TOLL, Int @ u_ug + premio, -np.inf).argmax())
                piu.append({"extra": extra, "costo": round(float(Cst[bb]), 3),
                            "beneficio": round(float(Int[bb] @ u_ug), 4), "versioni": nomi(bb),
                            "nucleo_almeno_essenziale": int(round(Prem[bb] / PREMIO_NUCLEO))})
            return {"migliore_pesi_uguali": nomi(best), "beneficio_migliore": round(float(Int[best] @ u_ug), 4),
                    "costo_migliore": round(float(Cst[best]), 3), "coincide": best == i_prog,
                    "vince_programma": round(float((migliore == i_prog).mean()), 3),
                    "frequenze": freq, "sensibilita": sens, "piu_soldi": piu}

        # beneficio di ogni versione: con pesi uguali, per valutatore e intervallo tra le estrazioni
        for j, p in enumerate(props):
            per_val = [float((S[q, pos[p]] @ H3) @ (np.ones(V) / V) * fattori[pos[p]]) for q in range(S.shape[0])]
            for v in r["opzioni"][p]["versioni"]:
                v["beneficio"] = round(float(u_ug[j]) * v["intensita"], 4)
                v["beneficio_valutatori"] = [round(x * v["intensita"], 4) for x in per_val]
                v["beneficio_p10_p90"] = [round(float(np.percentile(U[:, j], q)) * v["intensita"], 4) for q in (10, 90)]
                v["per_mld"] = round(v["beneficio"] / v["costo"], 3) if v["costo"] >= 0.05 else None
        r["valori"] = {
            "budget": round(budget, 3),
            "programma": {p: scelte_var[j][prog[j]]["variante"] for j, p in enumerate(props)},
            "beneficio_programma": round(float(Int[i_prog] @ u_ug), 4),
            "nucleo": [p for j, p in enumerate(props) if nucleo[j]],
            "carta": analizza(Prem),
            "solo_valori": analizza(np.zeros(len(combo))),
            "combinazioni": len(combo),
        }
        # --- conti: coperture legate
        cl = []
        for c in pb.get("coperture_legate", []):
            m = menu.loc[c] if c in menu.index else None
            attiva = c in cop_attive
            legata = [p for p in props if p in str(m.descrizione if m is not None else "")]
            non_finanziate = [p for p in legata if r["opzioni"][p]["nel_programma"] in ("ZERO", "NULLA")]
            msg = ""
            if attiva and non_finanziate:
                msg = (f"La copertura {c} è nel programma, ma il suo gettito è legato a "
                       f"{', '.join(non_finanziate)}, che nel programma resta solo con le regole: "
                       "il legame va sciolto o la misura va finanziata.")
                avvisi += 1
            cl.append({"id": c, "attiva": attiva, "legata_a": legata, "avviso": msg,
                       "gettito": [float(m.gettito_min), float(m.gettito_max)] if m is not None else None})
        r["conti"] = {"coperture_legate": cl}
        # --- regole
        r["regole"] = {"linee_rosse": [p for p in props if r["opzioni"][p]["linea_rossa"]],
                       "non_verificate": [p for p in props if r["opzioni"][p]["giuridico"]["esito"] == "non_verificato"]}
        avvisi += sum(1 for x in r["dati"].values() if x["esito"] != "ok")
        avvisi += sum(1 for x in r["obiettivi"] if x["esito"] not in ("ok",))
        if pb.get("previsione"):
            r["previsione"] = controlla_previsione(pb["previsione"])
        out["problemi"][pb["id"]] = r
        scrivi_scheda(pb, r, titoli, var, a.n)
        for chiave in ("carta", "solo_valori"):
            v = r["valori"][chiave]
            print(f"{pb['id']} [{chiave}]: spesa {r['valori']['budget']} mld; il programma vince nel "
                  f"{v['vince_programma']:.0%} dei pesi; con pesi uguali "
                  f"{'coincide' if v['coincide'] else 'vincerebbe ' + str(v['migliore_pesi_uguali'])}")
            print("   frequenze della versione del programma:",
                  {p: v["frequenze"][p][r["valori"]["programma"][p]] for p in props})
            print("   sensibilità:", v["sensibilita"][:4])
        for k, x in r["dati"].items():
            if x["esito"] != "ok":
                print(f"  dati {k}: {x['messaggio']}")
        for x in r["obiettivi"]:
            print(f"  obiettivo {x['id']}: {x['esito']} {x.get('messaggio', '')}")
        for c in cl:
            if c["avviso"]:
                print("  conti:", c["avviso"])
    (RADICE / "tavolo" / "esito.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"scritto tavolo/esito.json ({avvisi} avvisi)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
