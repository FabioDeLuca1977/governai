"""10m - Tutti i capitoli di spesa dello Stato: disegno di legge di bilancio 2027 e consuntivo 2025.

Legge gli allegati tecnici per capitoli dei 15 ministeri (Ragioneria generale dello Stato, PDF),
li unisce al Rendiconto 2025 per capitolo (OpenBDAP) e scrive:
  dati/serie/10m_capitoli.csv        un capitolo per riga, 2025 e 2027-2029
  dati/serie/10m_sottovoci.csv       i piani gestionali del 2027
  dati/serie/10m_voci_da_guardare.csv le voci spiegate in docs/capitoli.html
  dati/serie/10m_contributi_singoli.csv i contributi fino a un milione a un solo ente con nome
  docs/capitoli.json                 i dati della pagina di ricerca

Controlli che fermano lo script: la somma dei capitoli deve coincidere all'euro con azioni, programmi
e missioni di ogni ministero; le sottovoci con il loro capitolo; il totale con la tabella delle missioni
della Camera (serie 10i).
Limite: il 2027 e' il testo presentato dal governo in autunno. La legge finale (serie 10n, da lanciare prima)
pubblica le cifre solo per "azione", cioe' per gruppi di capitoli: per ogni capitolo diciamo se il totale del
suo gruppo e' rimasto uguale all'euro. Se il gruppo ha un solo capitolo, la cifra della legge e' quella del capitolo.

Esecuzione: python 10m_capitoli_di_spesa.py [--scarica]   (dalla cartella dati/script)
"""
from __future__ import annotations

import html
import importlib
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

import pandas as pd
import requests

from fonti import HEADERS, RAW, SERIE, salva

SITO = "https://www.rgs.mef.gov.it"
PAGINA = SITO + "/VERSIONE-I/attivita_istituzionali/formazione_e_gestione_del_bilancio/bilancio_di_previsione/bilancio_finanziario/"
CARTELLA = RAW / "10m_dlb"
CONSUNTIVO = RAW / "00b_openbdap_rendiconto_2025_spese_capitolo.csv"  # lo scarica 00b_bilancio.py
URL_CONS = "https://bdap-opendata.rgs.mef.gov.it/SpodCkanApi/api/3/datastore/dump/a7625ae5-79f7-41c5-b7ca-2e45dc40ea21.csv"
DOCS = Path(__file__).resolve().parents[2] / "docs"
ANNI = ("2027", "2028", "2029")
NUM = re.compile(r"^-?\d{1,3}(\.\d{3})*$")
NOMI = {"MEF": "Economia", "IMPRESE": "Imprese", "LAVORO": "Lavoro", "GIUSTIZIA": "Giustizia", "ESTERI": "Esteri", "MIM": "Istruzione",
        "INTERNO": "Interno", "AMBIENTE": "Ambiente", "MIT": "Infrastrutture e trasporti", "MUR": "Università", "DIFESA": "Difesa",
        "AGRICOLTURA": "Agricoltura", "CULTURA": "Cultura", "SALUTE": "Salute", "TURISMO": "Turismo"}
CONS = [("AGRICOLTURA", "AGRICOLTURA"), ("ECONOMIA E DELLE", "MEF"), ("IMPRESE", "IMPRESE"), ("LAVORO", "LAVORO"), ("GIUSTIZIA", "GIUSTIZIA"),
        ("ESTERI", "ESTERI"), ("ISTRUZIONE", "MIM"), ("INTERNO", "INTERNO"), ("AMBIENTE", "AMBIENTE"), ("INFRASTRUTTURE", "MIT"),
        ("UNIVERSITA", "MUR"), ("DIFESA", "DIFESA"), ("CULTURA", "CULTURA"), ("SALUTE", "SALUTE"), ("TURISMO", "TURISMO")]


def ferma(ok: bool, testo: str) -> None:
    if not ok:
        sys.exit("ERRORE: " + testo)


def scarica_pdf() -> dict[str, str]:
    """Indirizzi degli allegati tecnici; scarica quelli che mancano (o tutti con --scarica)."""
    CARTELLA.mkdir(parents=True, exist_ok=True)
    reg = CARTELLA / "indirizzi.json"
    if reg.exists() and "--scarica" not in sys.argv:
        ind = json.loads(reg.read_text(encoding="utf-8"))
    else:
        t = requests.get(PAGINA, headers=HEADERS, timeout=60).text
        ind = {u.split("-")[-1][:-4]: SITO + u for u in map(html.unescape, re.findall(r'href="([^"]*DLB-04-AT-[^"]*\.pdf)"', t)) if "ENTRATA" not in u}
        reg.write_text(json.dumps(ind), encoding="utf-8")
    ferma(set(ind) == set(NOMI), f"ministeri attesi {sorted(NOMI)}, trovati {sorted(ind)}")

    def uno(u):
        f = CARTELLA / u.split("/")[-1]
        if not f.exists() or "--scarica" in sys.argv:
            b = requests.get(u, headers=HEADERS, timeout=170).content
            ferma(b.startswith(b"%PDF"), f"non e' un PDF: {u}")
            f.write_bytes(b)
    list(ThreadPoolExecutor(4).map(uno, ind.values()))
    return ind


def _valore(parole):
    for w in (w for w in parole if w[0] > 735):
        if NUM.match(w[4]):
            return int(w[4].replace(".", ""))
        if w[4] in ("<<", "PER", "MEMORIA", "SOPPRESSO", "SOPPRESSA"):
            return 0
    return None


def leggi(a):
    """Righe della tabella, lette dalla posizione delle parole nella pagina."""
    import pymupdf
    f, i0, i1 = a
    d = pymupdf.open(f)
    out = []
    for i in range(i0, i1):
        W = d[i].get_text("words")
        if not any(w[4] == "Rimodulazioni" for w in W):
            continue
        rs = sorted(w[1] for w in W if w[4] == "RS" and 330 < w[0] < 345)
        fine = min([w[1] for w in W if w[4] == "ESPLICATIVE" and w[0] > 350] + [1e9])
        for k, y in enumerate(rs):
            y1 = rs[k + 1] if k + 1 < len(rs) else fine
            B = [w for w in W if y - 4 <= w[1] < y1 - 4]
            cod = sorted(w for w in B if w[0] < 92 and abs(w[1] - y) < 5)
            T = sorted((w for w in B if 70 <= w[0] < 333 and not (w[0] < 92 and w in cod)), key=lambda w: (round(w[1]), w[0]))
            r = {"pag": i + 1, "cod": [(round(w[0]), w[4]) for w in cod], "x": round(min([w[0] for w in T], default=0)), "t": " ".join(w[4] for w in T)}
            for an in ANNI:
                c = [w for w in B if w[4] == an and 350 < w[0] < 360]
                r[an] = _valore([w for w in B if abs(w[1] - c[0][1]) < 5]) if c else None
            out.append(r)
    return out


def monta(m, righe, C, P):
    """Ricostruisce l'albero missione > programma > azione > capitolo > sottovoce e controlla le somme."""
    mis = prg = cdr = az = cap = None
    liv = {"mis": [], "prg": [], "az": []}
    for r in righe:
        x0 = r["cod"][0][0] if r["cod"] else None
        if x0 == 21:  # qui cominciano i riassunti
            break
        n = [(x, t) for x, t in r["cod"] if t.isdigit()]
        x1 = n[-1][0] if n else None
        v = [r[a] for a in ANNI]
        if r["x"] < 100 and x1 is not None and (x1 < 48 or 64 < x1 < 72):
            cap = len(C)
            C.append(dict(min=m, cap=n[-1][1], t=r["t"], mis=mis, prg=prg, cdr=cdr, az=az, v27=v[0], v28=v[1], v29=v[2], pag=r["pag"]))
        elif r["x"] < 100 and x0 is not None:
            P.append(dict(i=cap, pg=n[-1][1], t=r["t"], v27=v[0], v28=v[1], v29=v[2]))
        elif r["x"] == 102 and r["cod"]:
            if "." in r["cod"][0][1]:
                prg = r["t"]; liv["prg"].append((mis, prg, v[0]))
            else:
                mis = r["t"]; liv["mis"].append((mis, v[0]))
        elif r["x"] == 112:
            cdr = r["t"]
        elif r["x"] == 117:
            az = r["t"]; liv["az"].append((prg, cdr, az, v[0]))
        else:
            ferma(False, f"{m} pag. {r['pag']}: riga non capita {r}")
    c = pd.DataFrame([k for k in C if k["min"] == m])
    ferma(sum(v for _, v in liv["mis"]) == c.v27.sum(), f"{m}: missioni e capitoli non tornano")
    p = c.groupby(["mis", "prg"]).v27.sum()
    ferma(all(p.get((a, b), 0) == v for a, b, v in liv["prg"]), f"{m}: programmi e capitoli non tornano")
    z = c.groupby(["prg", "cdr", "az"]).v27.sum()
    ferma(all(z.get((a, b, d), 0) == v for a, b, d, v in liv["az"]), f"{m}: azioni e capitoli non tornano")


def pulito(t):
    return re.sub(r"\s+", " ", re.sub(r"\(\s*\d+(\.\d+)*( \d+%)?(\s\d+(\.\d+)* \d+%)*\s*\)|\((SPESE OBBLIGATORIE|VEDI NOTA)\)", "", t)).strip()


SIGLE = """INPS INAIL INPDAP ISTAT PNRR UE ANAS RFI ENAV ENAC ENEA CNR ASI RAI IRPEF IRAP IVA IMU IRES IRCCS ONU NATO UNESCO CONSIP SOGEI ALES MAXXI ACI CONI
ISMEA AGEA CREA CIPE CIPESS CUFA ASL TAR CNEL ANAC ARAN SNA CIE SPID ERTMS EURATOM INVITALIA SACE SIMEST ICE ISPRA INGV INDIRE INVALSI CRUI CIVIT EXPO ETS ONLUS ODV PMI
ITS AFAM MIUR MIM MUR MEF MIT RGS COVID-19 SVIMEZ CENSIS EBRI TWAS FAO OCSE OMS OSCE CEE CDP LEP NASPI ISEE CONSOB IVASS AGID ACN TPL AV/AC II III IV XX XXI""".split()
PROPRI = """Italia Europa Stato Roma Milano Napoli Torino Palermo Genova Bologna Firenze Bari Catania Venezia Verona Messina Padova Trieste Taranto Brescia Prato Parma Modena Reggio
Calabria Emilia Romagna Emilia-Romagna Perugia Ravenna Livorno Cagliari Foggia Rimini Salerno Ferrara Sassari Latina Monza Siracusa Pescara Bergamo Trento Bolzano Vicenza Terni Novara
Piacenza Ancona Arezzo Udine Cesena Lecce L'Aquila Matera Potenza Caivano Pompei Assisi Ischia Lampedusa Campania Puglia Sicilia Sardegna Lombardia Piemonte Veneto Liguria Toscana Umbria
Marche Lazio Abruzzo Molise Basilicata Friuli Giulia Aosta Alto Adige Libia Albania Francia Germania Svizzera Ucraina Africa Mediterraneo Camera Parlamento Repubblica Olimpiadi Giubileo
Biennale Triennale Einaudi Leonardo Cortina Vaticano Gemelli Montecitorio Unione Campione Trieste Siena Trapani Agrigento Crotone Vibo Valentia Imola""".split()
MAPPA = {w.lower(): w for w in SIGLE + PROPRI} | {"s.p.a.": "S.p.A.", "s.p.a": "S.p.A.", "spa": "SpA", "s.r.l.": "S.r.l.", "d.l.": "d.l."}


def leggibile(t):
    """Il nome ufficiale e' tutto maiuscolo: minuscolo, con sigle e luoghi piu' comuni come si scrivono."""
    p = re.split(r"([\s,;:()\"'/]+)", t.lower())
    s = "".join(MAPPA.get(w, w) for w in p)
    # accenti scritti con l'apostrofo: citta' -> città, nonche' -> nonché
    s = re.sub(r"(?<=[a-z]{2})e'(?=[\s,.;:)]|$)", "é", s)
    s = re.sub(r"(?<=[a-z]{2})([aiou])'(?=[\s,.;:)]|$)", lambda m: {"a": "à", "i": "ì", "o": "ò", "u": "ù"}[m.group(1)], s)
    s = re.sub(r"\bcioé\b", "cioè", s)
    s = re.sub(r"\b(attivit|mobilit|universit|societ|libert|solidariet|citt)(?![\wà-ù'])", r"\1à", s)  # nei PDF a volte la «à» manca
    for a, b in (("giovanì", "giovani'"), ("meritò", "merito'"), ("valoré", "valore'"), ("librò", "libro'"), ("organizzazioné", "organizzazione'")):  # qui l'apostrofo chiudeva le virgolette
        s = s.replace(a, b)
    s = re.sub(r"(?<=\s)e'(?=\s)", "è", s)
    s = re.sub(r"(?<=[a-zà-ù)]{4}\. )([a-z])", lambda m: m.group(1).upper(), s).rstrip(". ")
    return s[:1].upper() + s[1:]


def con_la_legge(c: pd.DataFrame) -> dict:
    """(ministero, capitolo) -> None se i suoi gruppi non cambiano nel 2027, altrimenti [prima, dopo, solo lui nel gruppo]."""
    chiave = importlib.import_module("10n_legge_bilancio_2027").chiave
    g = c.assign(p=c.prg.str.extract(r"\((\d+\.\d+)\)")[0], k=c.az.map(lambda t: chiave(re.sub(r"\(\d.*$", "", t))))
    ferma(g.p.notna().all(), "programmi senza numero")
    legge = pd.read_csv(SERIE / "10n_azioni_legge_2027.csv", dtype={"programma": str}).groupby(["min", "programma", "chiave"]).v27.sum()
    prima = g.groupby(["min", "p", "k"]).agg(v=("v27", "sum"), n=("cap", "nunique"))
    persi = [i for i, v in prima.v.items() if v and i not in legge.index]
    ferma(not persi, f"azioni che non trovo nella legge: {persi}")
    nuove = legge[[i not in prima.index and v > 0 for i, v in legge.items()]]
    ferma(int(prima.v.sum() + sum(legge.get(i, 0) - v for i, v in prima.v.items()) + nuove.sum()) == int(legge.sum()), "la differenza con la legge non torna")
    print("gruppi:", len(prima), "| cambiati:", sum(legge.get(i, 0) != v for i, v in prima.v.items()), "| nuovi:", dict(nuove))
    out: dict = {}
    for (m, cap), x in g.groupby(["min", "cap"]):
        az = sorted(set(zip(x["min"], x.p, x.k)))
        diversi = [i for i in az if legge.get(i, 0) != prima.v[i]]
        out[(m, cap)] = [int(sum(prima.v[i] for i in diversi)), int(sum(legge.get(i, 0) for i in diversi)), len(az) == 1 and int(prima.n[az[0]]) == 1] if diversi else None
    return out


def main():
    ind = scarica_pdf()
    import pymupdf
    J = []
    for m, u in ind.items():
        f = str(CARTELLA / u.split("/")[-1])
        n = len(pymupdf.open(f))
        J += [(m, (f, i, min(n, i + 120))) for i in range(0, n, 120)]
    R: dict[str, list] = {}
    with ProcessPoolExecutor(8) as ex:
        for (m, _), o in zip(J, ex.map(leggi, [a for _, a in J])):
            R.setdefault(m, []).extend(o)
    C, P = [], []
    for m in NOMI:
        monta(m, R[m], C, P)
    c, p = pd.DataFrame(C), pd.DataFrame(P)
    s = p.groupby("i").v27.sum()
    ferma(all(c.v27[i] == v for i, v in s.items()), "sottovoci e capitoli non tornano")
    c["nome"], p["nome"] = c.t.map(pulito), p.t.map(pulito)
    c["eco"] = c.t.str.extract(r"\( ?(\d+)(?:\.\d+)* ?\)")[0].astype(float)
    c["debito"] = c.eco.isin([61, 62, 63])
    cam = pd.read_csv(SERIE / "10i_bilancio_stato_2027_missioni.csv")
    ferma(abs(cam.bilancio_2027.sum() - c.v27.sum() / 1e6) < len(cam), "il totale non torna con la tabella della Camera")
    print("Totale 2027:", c.v27.sum(), "| senza rimborso del debito:", c[~c.debito].v27.sum())

    legge = con_la_legge(c)
    d = pd.read_csv(CONSUNTIVO, sep=";", dtype=str, encoding="latin-1")
    D, I, G, V = "Previsioni Definitive CP", "Totale CP", "Pagato CP", "RS al 31/12"
    for x in (D, I, G, V):
        d[x] = pd.to_numeric(d[x])
    d["min"] = d.Amministrazione.map(lambda a: next(v for k, v in CONS if k in a))
    r = d.groupby(["min", "Numero Capitolo di Spesa"]).agg(n25=("Capitolo di Spesa", "first"), def25=(D, "sum"), imp25=(I, "sum"), pag25=(G, "sum"), res25=(V, "sum"),
                                                          tit=("Codice Titolo", "first")).reset_index().rename(columns={"Numero Capitolo di Spesa": "cap"})
    q = c.groupby(["min", "cap"]).agg(nome=("nome", "first"), v27=("v27", "sum"), v28=("v28", "sum"), v29=("v29", "sum"), missione=("mis", "first"),
                                      pagina=("pag", "first"), debito=("debito", "max")).reset_index()
    m = q.merge(r, on=["min", "cap"], how="outer")
    W = lambda s: set(re.findall(r"[A-Z]{4,}", str(s).upper()))
    m["simili"] = [round(len(W(a) & W(b)) / max(1, min(len(W(a)), len(W(b)))), 2) for a, b in zip(m.nome, m.n25)]
    # stesso numero ma contenuto diverso: il 2025 non si confronta
    diversi = m.nome.notna() & m.n25.notna() & (m.simili < .6)
    print("capitoli nei due anni:", (m.nome.notna() & m.n25.notna()).sum(), "| numero riusato, non confrontati:", int(diversi.sum()))
    m["confrontabile"] = m.nome.notna() & m.n25.notna() & ~diversi
    m["debito"] = m.debito.fillna(m.tit == "3").astype(bool)

    m["gruppo_invariato"] = [legge.get((a, b)) is None if isinstance(n, str) else None for a, b, n in zip(m["min"], m.cap, m.nome)]

    fonte = "Ragioneria generale dello Stato: allegati tecnici per capitoli al disegno di legge di bilancio 2027-2029; Rendiconto 2025 per capitolo (OpenBDAP)"
    url = PAGINA + " " + URL_CONS
    nota = "Euro. 2027-2029: testo presentato dal governo, non la legge finale; gruppo_invariato: il totale 2027 dell'azione e' uguale nella legge 242/2026. def25 stanziato, imp25 impegnato, pag25 pagato nell'anno, res25 impegnato e ancora da pagare a fine 2025."
    salva(m[["min", "cap", "nome", "v27", "v28", "v29", "missione", "pagina", "debito", "n25", "def25", "imp25", "pag25", "res25", "confrontabile", "gruppo_invariato"]], "10m_capitoli", fonte, url, nota, area="10m")
    p["min"], p["cap"], p["pagina"] = p.i.map(c["min"]), p.i.map(c.cap), p.i.map(c.pag)
    salva(p[p.v27 + p.v28 + p.v29 != 0][["min", "cap", "pg", "nome", "v27", "v28", "v29", "pagina"]], "10m_sottovoci", fonte, PAGINA, "Piani gestionali del 2027 diversi da zero, euro.", area="10m")

    # --- le voci spiegate nella pagina ---
    voci = {"multe-ue": [("MEF", "2816")], "processi-lenti": [("GIUSTIZIA", "1264"), ("MEF", "1313")], "rimborsi-in-ritardo": [("MEF", "4015"), ("MEF", "4016")],
            "strade-libia": [("MIT", "7800")], "lotteria-scontrini": [("MEF", "3919")], "corse-cavalli": [("AGRICOLTURA", "2295"), ("AGRICOLTURA", "2297"), ("AGRICOLTURA", "2298")],
            "formula-1": [("MIT", "1360")], "campione": [("INTERNO", "1379")]}
    k = m.set_index(["min", "cap"])
    righe = [dict(voce=v, min=a, cap=b, nome=k.nome[(a, b)], **{z: int(round(k[z][(a, b)])) for z in ("def25", "imp25", "pag25", "res25", "v27", "v28", "v29")}) for v, l in voci.items() for a, b in l]
    g = pd.DataFrame(righe)
    ferma(all(k.confrontabile[(a, b)] for l in voci.values() for a, b in l), "una voce spiegata non e' confrontabile")
    salva(g, "10m_voci_da_guardare", fonte, url, nota, area="10m")

    con = set(p.i)
    F = pd.concat([p[["min", "cap", "pg", "nome", "v27", "pagina"]], c[~c.index.isin(con)].assign(pg="", pagina=lambda x: x.pag)[["min", "cap", "pg", "nome", "v27", "pagina"]]])
    ente = F.nome.str.contains(r"FONDAZIONE|ASSOCIAZIONE |ACCADEMIA |COMUNE DI |SOCIETA' DI STUDI|MUSEO|BIBLIOTECA") & F.nome.str.match(r"(CONTRIBUT|SOMM[AE] |RISORSE|SPESE PER IL FUNZIONAMENTO DELLA FONDAZIONE|SPESA PER LE ATTIVITA CULTURALI)")
    no = r"IMU|PERSONALE|UNITA' DI|CALAMITA|CAIVANO|VITTIME|POLIZIA|INTERNAZIONALI? DI|PARCO NAZIONALE|FINANZIERI|MINOR GETTITO|QUOTA DI IMPOSTA|STATO DELLA SPESA|PROVVIDENZE|SPESE OBBLIG"
    # contributi a un solo ente che le parole qui sopra non prendono, letti uno per uno (la Fondazione Rimed, MEF 7386, e' fuori: 22,5 milioni nel 2025)
    altri = {("SALUTE", "3415", ""), ("MUR", "2678", ""), ("ESTERI", "2741", "1"), ("INTERNO", "2310", ""), ("CULTURA", "2070", ""), ("CULTURA", "2551", "31"), ("CULTURA", "5620", ""), ("CULTURA", "5132", ""),
             ("ESTERI", "4539", ""), ("CULTURA", "2552", ""), ("INTERNO", "7229", ""), ("CULTURA", "4652", ""), ("ESTERI", "3381", ""), ("CULTURA", "2551", "4"), ("INTERNO", "1336", "")}
    a_mano = pd.Series([(a, b, str(g_)) in altri for a, b, g_ in zip(F["min"], F.cap, F.pg)], index=F.index)
    ferma(int(a_mano.sum()) == len(altri), f"contributi indicati a mano: trovati {int(a_mano.sum())} su {len(altri)}")
    u = F[((ente & ~F.nome.str.contains(no)) | a_mano) & (F.v27 > 0) & (F.v27 <= 1_000_000)].sort_values("v27", ascending=False)
    salva(u, "10m_contributi_singoli", fonte, PAGINA, "Contributi 2027 fino a un milione di euro a un solo ente, associazione o Comune indicato per nome. Scelti con parole nel nome della voce, piu' 15 aggiunti a mano: elenco indicativo, puo' non essere completo.", area="10m")
    print("contributi singoli:", len(u), round(u.v27.sum() / 1e6, 2), "mln")

    # --- dati della pagina di ricerca ---
    mis = sorted(set(m.missione.dropna()))
    cod = list(NOMI)
    figli: dict = {}
    for a, b, n, nm, v in p[p.v27 != 0][["min", "cap", "pg", "nome", "v27"]].itertuples(index=False):
        figli.setdefault((a, b), []).append([leggibile(nm), int(v)])
    out = []
    for x in m.itertuples(index=False):
        c27, c25 = isinstance(x.nome, str), isinstance(x.n25, str)
        if x.debito or ((x.v27 if c27 else 0) == 0 and (x.def25 if c25 else 0) == 0):
            continue
        anno = c25 and (x.confrontabile or not c27)
        f = figli.get((x.min, x.cap), []) if c27 else []
        if len(f) == 1 and f[0][0][:60] == leggibile(x.nome)[:60]:
            f = []
        out.append([cod.index(x.min), x.cap, leggibile(x.nome if c27 else pulito(x.n25)), int(x.v27) if c27 else None, round(x.def25) if anno else None,
                    round(x.pag25) if anno else None, mis.index(x.missione) if c27 else None, int(x.pagina) if c27 else None, f, legge.get((x.min, x.cap)) if c27 else None])
    tot27, tot25 = int(c[~c.debito].v27.sum()), round(d[d["Codice Titolo"].isin(["1", "2"])][D].sum())
    z = q[~q.debito.astype(bool) & (q.v27 > 0)]
    fasce = [[a, int(((z.v27 > lo) & (z.v27 <= hi)).sum()), int(z.v27[(z.v27 > lo) & (z.v27 <= hi)].sum())] for a, lo, hi in
             (("fino a 100 mila euro", 0, 1e5), ("da 100 mila a 1 milione", 1e5, 1e6), ("da 1 a 10 milioni", 1e6, 1e7), ("da 10 a 100 milioni", 1e7, 1e8), ("da 100 milioni a 1 miliardo", 1e8, 1e9), ("più di 1 miliardo", 1e9, 1e13))]
    ferma(sum(f[2] for f in fasce) == tot27, "le fasce non tornano con il totale")
    s_ = pd.read_csv(SERIE / "10n_saldi_legge_2027.csv").set_index("voce").v27
    finali = int(s_["Spese finali"])
    js = {"ministeri": [NOMI[a] for a in cod], "pdf": [ind[a] for a in cod], "missioni": [leggibile(re.sub(r"\s*\(\d+\)$", "", a)) for a in mis], "tot27": tot27, "tot25": tot25, "legge27": finali, "fasce": fasce,
          "voci": {v: {a: int(b) for a, b in g[g.voce == v][["def25", "imp25", "pag25", "res25", "v27", "v28", "v29"]].sum().items()} for v in voci}, "righe": out}
    ferma(sum(r[3] or 0 for r in out) == tot27, "la pagina di ricerca perde qualche capitolo")
    (DOCS / "capitoli.json").write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("righe nella pagina:", len(out), "| MB", round((DOCS / "capitoli.json").stat().st_size / 1e6, 2), "| tot27", tot27, "| tot25", tot25, fasce)
    print(g.drop(columns="nome").to_string()); print(u[["min", "cap", "pg", "v27", "nome"]].to_string())


if __name__ == "__main__":
    main()
