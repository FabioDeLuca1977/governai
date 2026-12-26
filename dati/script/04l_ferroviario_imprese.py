"""Pagina «Per le imprese», prova sul ferroviario: gare aperte (TED), opere RFI (contratto MIT-RFI), PNRR ferroviario.

Uso:  python 04l_ferroviario_imprese.py            gare aperte e contratto RFI (meno di un minuto)
      Gira ogni mattina con la sentinella (sistema/config.yaml, parametri.ogni_giorno). Le gare si aggiornano sempre;
      il contratto RFI si rilegge solo se ci sono PyMuPDF e il PDF, altrimenti restano le serie già salvate.
      python 04l_ferroviario_imprese.py --pnrr X   anche il PNRR; X è la copia di PNRR_Progetti.csv (317 MB, si scarica a mano)

Se un totale del contratto non torna con quello stampato nel documento, lo script si ferma.
Nessun nome di imprese vincitrici nelle serie."""
import csv
import re
import sys
import time
from datetime import date

import pandas as pd
import requests

from fonti import HEADERS, salva, scarica

AREA = "04l"
OGGI = date.today().isoformat()
TED = "https://api.ted.europa.eu/v3/notices/search"
CDP = "https://www.rfi.it/content/dam/rfi/chi-siamo/contratto-con-lo-stato/aggiornamento_2026/CdP-I_Agg_%202025%20Articolato%20e%20tabelle_signed.pdf"
PNRR = "https://www.italiadomani.gov.it/content/dam/sogei-ng/opendata_giugno26/PNRR_Progetti.csv"

# ---------- 1. Gare aperte (TED) ----------
CAMPI = ["publication-number", "publication-date", "notice-type", "buyer-name", "classification-cpv", "notice-title", "title-proc",
         "deadline-receipt-tender-date-lot", "deadline-receipt-request-date-lot", "estimated-value-proc", "estimated-value-cur-proc",
         "procedure-identifier", "procedure-type", "contract-nature"]
CPV = "classification-cpv IN (45234100 34940000 34600000 50220000 45234110 45234116 45234115 34632000 45213320 45221112 71311230)"
ENTI = ["Rete Ferroviaria Italiana", "Italferr", "Trenitalia", "Ferrovie dello Stato", "Ferrovienord", "Trenord", "Infrarail", "Mercitalia",
        "Ente Autonomo Volturno", "Ferrovie", "Ferrovia", "Grandi Stazioni", "FS Engineering", "Ferservizi"]


def ted(q: str) -> list[dict]:
    """Tutte le pagine di una ricerca. Il servizio a volte risponde vuoto: si riprova, e se non va ci si ferma."""
    out, pagina = [], 1
    while True:
        for t in range(6):
            r = requests.post(TED, json={"query": q, "fields": CAMPI, "limit": 100, "page": pagina, "scope": "ALL"}, headers=HEADERS, timeout=60)
            try:
                js = r.json()
            except ValueError:
                js = {}
            if r.status_code == 200 and "notices" in js:
                break
            time.sleep(3 + 3 * t)
        else:
            raise RuntimeError(f"TED non risponde: {r.status_code} {q[:90]}")
        out += js["notices"]
        if len(out) >= js["totalNoticeCount"] or not js["notices"]:
            return out
        pagina += 1


def testo(v) -> str:
    if isinstance(v, dict):
        v = v.get("ita") or next(iter(v.values()), "")
    if isinstance(v, list):
        v = v[0] if v else ""
    return re.sub(r"\s+", " ", str(v or "")).strip()


def categoria(cpv: list[str], natura: list[str]) -> str:
    """Dal codice principale dell'avviso (il primo)."""
    c = cpv[0] if cpv else ""
    if c.startswith("45") or (natura and natura[0] == "works"):
        return "Lavori"
    if c.startswith(("3494", "34632")):
        return "Binari e impianti"
    if c.startswith("346"):
        return "Treni e ricambi"
    if c.startswith("502"):
        return "Manutenzione e riparazioni"
    return "Altri acquisti"


def gare() -> pd.DataFrame:
    viste = {}
    base = "buyer-country=ITA AND notice-type IN (cn-standard)"
    for filtro in [CPV, "(" + " OR ".join(f'buyer-name ~ "{e}"' for e in ENTI) + ")"]:
        for campo in ("tender", "request"):
            for n in ted(f"{base} AND {filtro} AND deadline-receipt-{campo}-date-lot>={OGGI.replace('-', '')}"):
                viste[n["publication-number"]] = n
    # una gara ritirata, conclusa o cambiata ha un avviso più recente con lo stesso codice di procedura
    ids = sorted({n["procedure-identifier"] for n in viste.values() if n.get("procedure-identifier")})
    ultimo = {}
    for i in range(0, len(ids), 25):
        for n in ted(f"procedure-identifier IN ({' '.join(ids[i:i + 25])})"):
            k = n["procedure-identifier"]
            chiave = (n["publication-date"][:10], int(n["publication-number"].split("-")[0]))
            if k not in ultimo or chiave > ultimo[k][0]:
                ultimo[k] = (chiave, n)
    righe, scartate = [], []
    for num, n in viste.items():
        u = ultimo.get(n.get("procedure-identifier"), (None, n))[1]
        if u["publication-number"] != num:
            scartate.append((num, "c'è un avviso più recente", u["publication-number"], u["notice-type"]))
            continue
        cpv = list(dict.fromkeys(n.get("classification-cpv") or []))
        if cpv and all(c.startswith(("34622", "34121", "34144")) for c in cpv) and not re.search("ferrov", testo(n.get("title-proc")), re.I):
            scartate.append((num, "filobus o autobus", testo(n.get("title-proc"))[:60], ""))
            continue
        invito = not n.get("deadline-receipt-tender-date-lot")
        scad = sorted({d[:10] for d in (n.get("deadline-receipt-tender-date-lot") or n.get("deadline-receipt-request-date-lot")) if d[:10] >= OGGI})
        ted_titolo = testo(n.get("notice-title")).split(" – ")
        righe.append({"avviso": num, "pubblicato": n["publication-date"][:10], "ente": testo(n.get("buyer-name")), "oggetto": testo(n.get("title-proc")),
                      "tipo_acquisto": ted_titolo[1] if len(ted_titolo) > 2 else "", "categoria": categoria(cpv, n.get("contract-nature") or []),
                      "scadenza": scad[0], "scadenze_lotti": len(scad), "su_invito": "sì" if invito else "no",
                      "importo_stimato": float(n["estimated-value-proc"]) if n.get("estimated-value-proc") else None, "valuta": n.get("estimated-value-cur-proc") or "",
                      "cpv": " ".join(cpv), "link": f"https://ted.europa.eu/it/notice/-/detail/{num}"})
    df = pd.DataFrame(righe).sort_values("pubblicato")
    # stessa gara ripubblicata con un codice nuovo: stesso oggetto e stesso importo, vale l'ultima
    chiave = df["oggetto"].str.lower().str.replace(r"\W+", " ", regex=True) + df["importo_stimato"].astype(str)
    for _, r in df[chiave.duplicated(keep="last")].iterrows():
        scartate.append((r["avviso"], "ripubblicata", r["oggetto"][:60], ""))
    df = df[~chiave.duplicated(keep="last")].sort_values(["scadenza", "avviso"]).reset_index(drop=True)
    print(f"TED: {len(viste)} avvisi, {len(df)} gare dopo i controlli; scartati:", *scartate, sep="\n  ")
    return df


# ---------- 2. Contratto MIT-RFI ----------
STATI = {"FAP", "PROG", "ITER", "AN", "RE", "ES"}
COLONNE = {"costo": (350, 392), "assegnati": (555, 580), "priorita": (715, 790), "resto": (790, 830)}  # bordo destro delle colonne, in punti
# costo e risorse assegnate stampati nella Tavola 1, p. 41
ATTESI = {"A": (270541.91, 108103.42), "B": (23613.53, 18010.63)}


def leggi_parti(parti, p, codice, stati, w, y0, y1, ordina):
    """Aggiunge le parti di un'opera tra le altezze y0 e y1, con fase finanziata e stato attuativo."""
    ys = sorted({round(x[1]) for x in stati if y0 < x[1] < y1})
    for j, y in enumerate(ys):
        coppia = [x[4] for x in sorted([x for x in stati if abs(x[1] - y) <= 1.5], key=lambda x: x[0])]
        if len(coppia) != 2:
            raise ValueError(f"p. {p}: stato incompleto a y={y}")
        sotto = ys[j + 1] if j + 1 < len(ys) else y1
        parti.append({"pagina": p, "codice": codice, "parte": ordina([x for x in w if 54 < x[0] < 285 and y - 2 <= x[1] < sotto - 1]),
                      "fase_finanziata": coppia[0], "stato": coppia[1]})


def contratto():
    """Legge le tabelle per posizione delle parole: l'estrazione riga per riga sposta gli stati di una riga."""
    import pymupdf  # PyMuPDF: c'è sul computer, non sui server di GitHub
    d = pymupdf.open(scarica(CDP, "04l_contratto_mit_rfi_2025.pdf"))
    numero = re.compile(r"^-?\d{1,3}(\.\d{3})*,\d{1,2}$")
    f = lambda s: float(s.replace(".", "").replace(",", "."))
    opere, parti, attese = [], [], 0
    for p in [*range(44, 81), 82, 83]:
        w = d[p - 1].get_text("words")
        fine = min([x[1] for x in w if x[4] == "Legenda"] or [520]) - 1
        w = [x for x in w if 172 < x[1] < fine]
        codici = sorted([x for x in w if x[0] < 24 and re.match(r"^[A-Z]{0,2}\d{3,4}[A-Z]?(_\w)?$", x[4])], key=lambda x: x[1])
        testate = [x[1] for x in w if x[0] < 24 and x[3] - x[1] > 8 and x not in codici]  # fasce gialle e totali
        stati = [x for x in w if x[4] in STATI and 280 < x[0] < 340]
        ordina = lambda l: re.sub(r"\s+", " ", " ".join(x[4] for x in sorted(l, key=lambda a: (round(a[1] / 3), a[0]))))
        if opere and (not codici or min([x[1] for x in stati] or [999]) < codici[0][1]):  # le parti dell'ultima opera continuano dalla pagina prima
            leggi_parti(parti, p, opere[-1]["codice"], stati, w, 172, min([k[1] - 4 for k in codici] + testate + [fine]), ordina)
        for i, c in enumerate(codici):
            y1 = min([z - 4 for z in [*(k[1] for k in codici[i + 1:]), *testate] if z > c[1] + 5] + [fine])
            primo = min([x[1] for x in stati if c[1] < x[1] < y1] or [y1])
            v = {k: round(sum(f(x[4]) for x in w if a < x[2] <= b and numero.match(x[4]) and abs(x[1] - c[1]) < 5), 2) for k, (a, b) in COLONNE.items()}
            opere.append({"tabella": "A" if p < 81 else "B", "pagina": p, "codice": c[4],
                          "opera": ordina([x for x in w if 54 < x[0] < 275 and c[1] - 4 < x[1] < min(primo - 6, c[1] + 22) and x[3] - x[1] > 7.5]), **v})
            leggi_parti(parti, p, c[4], stati, w, c[1], y1, ordina)
        attese += len(stati) // 2
    if len(parti) != attese:
        raise ValueError(f"stati letti {len(parti)}, nel documento {attese}")
    o = pd.DataFrame(opere)
    for t, (costo, ass) in ATTESI.items():
        s = o[o.tabella == t][["costo", "assegnati"]].sum().round(2)
        print(f"contratto, tabella {t}: costo {s.costo} (atteso {costo}), assegnati {s.assegnati} (atteso {ass})")
        if abs(s.costo - costo) > 0.2 or abs(s.assegnati - ass) > 0.2:
            raise ValueError("i totali del contratto non tornano")
    storte = o[(o.costo - o.assegnati - o.priorita - o.resto).abs() > 0.06]
    if len(storte):
        raise ValueError(f"righe che non tornano:\n{storte}")
    prossime = pd.DataFrame(parti).merge(o.drop(columns=["pagina"]), on="codice")
    return o, prossime[(prossime.fase_finanziata == "RE") & prossime.stato.isin(["AN", "ITER"])].reset_index(drop=True), pd.DataFrame(parti)


# Opere che il contratto dà «in attività negoziale» e per cui TED ha già l'esito (ricerca a mano del 19/12/2026, importi riletti dallo script)
ESITI = {"P251": "517895-2025", "P248": "313985-2025", "I107A": "8876-2026"}


def esiti() -> pd.DataFrame:
    CAMPI.append("total-value")
    n = {x["publication-number"]: x for x in ted(f"publication-number IN ({' '.join(ESITI.values())})")}
    return pd.DataFrame([{"codice": c, "avviso": a, "pubblicato": n[a]["publication-date"][:10], "oggetto": testo(n[a]["title-proc"]),
                          "valore_assegnato": float(n[a]["total-value"]), "link": f"https://ted.europa.eu/it/notice/-/detail/{a}"} for c, a in ESITI.items()])


# ---------- 3. PNRR ----------
def pnrr(percorso: str) -> pd.DataFrame:
    csv.field_size_limit(10 ** 9)
    n = lambda s: float((s or "0").replace(".", "").replace(",", ".") or 0)
    g = {}
    with open(percorso, encoding="utf-8-sig", newline="") as f:
        for x in csv.DictReader(f, delimiter=";"):
            if x["Componente"] != "M3C1":
                continue
            for k in ("Descrizione Submisura", "Stato Fase Iter di Progetto", "Esito Ultima Validazione"):
                r = g.setdefault((k, x[k]), [set(), 0.0])
                r[0].add(x["CUP"])
                r[1] += n(x["Finanziamento PNRR"]) / 1e6
    return pd.DataFrame([{"gruppo": k, "voce": v, "progetti": len(c), "pnrr_mln": round(e, 1)} for (k, v), (c, e) in g.items()])


if __name__ == "__main__":
    g = gare()
    if len(g) < 10:  # di solito sono più di 50: un elenco così corto è un guasto di TED, non una notizia
        raise SystemExit(f"solo {len(g)} gare: troppo poche, resta l'elenco precedente")
    salva(g, "04l_gare_ferroviarie_aperte", "TED, gazzetta europea degli appalti", TED, f"gare con scadenza dal {OGGI}; importi stimati senza IVA", AREA)
    salva(esiti(), "04l_opere_gia_assegnate", "TED, gazzetta europea degli appalti", TED, "esiti per opere che il contratto dà ancora in gara; senza nomi di imprese", AREA)
    try:
        o, prossime, parti = contratto()
    except (ImportError, requests.RequestException) as e:
        print(f"contratto RFI non riletto ({e.__class__.__name__}): restano le serie già salvate")
    else:
        salva(o, "04l_contratto_rfi_opere", "MIT-RFI, contratto di programma 2022-2026, aggiornamento 2025", CDP, "milioni di euro; tabelle A e B, totali controllati con la Tavola 1", AREA)
        salva(prossime, "04l_contratto_rfi_prossime", "MIT-RFI, contratto di programma 2022-2026, aggiornamento 2025", CDP, "parti finanziate fino ai lavori, ancora in autorizzazione o in gara; importi dell'intera opera", AREA)
        print(parti.groupby(["fase_finanziata", "stato"]).size().to_string())
    if "--pnrr" in sys.argv:
        salva(pnrr(sys.argv[sys.argv.index("--pnrr") + 1]), "04l_pnrr_ferrovie", "Italia Domani, progetti del PNRR (CC BY 4.0)", PNRR, "componente M3C1; dati estratti il 13/06/2026", AREA)
