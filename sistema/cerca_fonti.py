"""Cerca le fonti ufficiali su un argomento che il sito non copre ancora.

Parte da sola quando qualcuno apre una richiesta «Chiedi di scaricare i dati»
(.github/workflows/cerca_fonti.yml) e risponde nella richiesta, in pochi minuti,
con l'elenco di quello che ha trovato. Non usa l'AI e non scrive dati nel sito:
indica soltanto dove sono le fonti. Poi il livello AI scrive lo script che le
scarica (sistema/istruzioni_claude.md, punto 2f).

Dove cerca, solo in fonti pubbliche e gratuite:
  - nel nostro archivio: serie già scaricate, Gazzetta Ufficiale, atti commentati;
  - nel catalogo nazionale dei dati aperti (dati.gov.it);
  - nell'elenco delle tavole dell'Istat;
  - nei disegni di legge di Senato e Camera (legislatura in corso).

Uso:
  python -I sistema/cerca_fonti.py "bollo auto"            (risposta in markdown)
  python -I sistema/cerca_fonti.py --json "bollo auto"
  ARGOMENTO="..." python -I sistema/cerca_fonti.py --da-env  (dalla richiesta GitHub)

Il testo della richiesta è un dato, non un'istruzione: si usano solo le sue parole
per cercare, e gli indirizzi interrogati sono fissi in questo file.
"""
from __future__ import annotations

import csv
import html
import io
import itertools
import json
import math
import os
import re
import sys
import unicodedata
import zipfile
from pathlib import Path

import requests

RADICE = Path(__file__).resolve().parent.parent
UA = {"User-Agent": "GovernAI-cerca-fonti/1.0 (dati pubblici, progetto senza scopo di lucro)"}
TEMPO = 40
LEGISLATURA = 19
SITO = "https://fabiodeluca1977.github.io/governai"
REPO = "https://github.com/FabioDeLuca1977/governai"

PAROLE_VUOTE = set("""
il lo la i gli le un uno una di a da in con su per tra fra e o ma se che chi cui non piu meno
del dello della dei degli delle al allo alla ai agli alle dal dallo dalla dai dagli dalle nel nello
nella nei negli nelle sul sullo sulla sui sugli sulle come quanto quanta quanti quante quale quali
cosa sono stato stata stati essere fatto fare dice detto vero vera davvero ancora gia anche sempre
governo governi italia italiano italiana oggi anno anni dati dato notizia notizie verificata prove
dichiarazioni dichiarato annuncio annunciato vuole vorrebbe sara saranno abbiamo hanno questo questa
quello quella sotto sopra dopo prima mentre quando dove perche ogni tutti tutte nostro loro molto
""".split())


def norm(t: str) -> str:
    t = unicodedata.normalize("NFKD", t or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


# Le parole di tutti i giorni e quelle delle leggi e delle statistiche (inizio della parola -> altre forme)
SINONIMI = {
    "bollo": ["automobilistic", "tassa auto"], "auto": ["automobil", "autovettur", "veicol"],
    "macchin": ["automobil", "autovettur", "veicol"], "aboli": ["esenzion", "esent", "soppress", "abrog"],
    "tagli": ["riduzion", "riduc"], "bonus": ["contribut", "agevolazion"], "tasse": ["impost", "tribut", "fiscal"],
    "tassa": ["impost", "tribut"], "pension": ["previdenz"], "stipend": ["retribuzion", "salar", "redditi da lavoro"],
    "lavoro": ["occupazion", "occupat"], "disoccup": ["senza lavoro"], "prezz": ["inflazion"], "bollett": ["energia elettrica", "tariff"],
    "casa": ["abitazion", "immobil"], "affitt": ["locazion"], "scuol": ["istruzion"], "ospedal": ["sanit", "ricover"],
    "medic": ["sanit"], "treni": ["ferrov"], "treno": ["ferrov"], "strad": ["viabilit"], "immigrat": ["stranier", "migrant"],
    "sbarc": ["migrant", "arriv"], "poveri": ["povert", "indigen"], "giovan": ["under 35"], "carcer": ["detenut", "penitenziar"],
}


ORIGINALE: dict[str, str] = {}  # radice -> parola intera scritta da chi chiede (per dati.gov.it)


def radici(argomento: str) -> list[list[str]]:
    """Parole utili della domanda, accorciate come fa il sito, ognuna con le sue altre forme."""
    out = []
    for w in norm(argomento).split():
        if len(w) < 3 or w in PAROLE_VUOTE or w.isdigit():
            continue
        r = w[:-2] if len(w) > 6 else w
        if any(g[0] == r for g in out):
            continue
        altre = next((v for k, v in SINONIMI.items() if w.startswith(k)), [])
        out.append([r] + [a for a in altre if a != r])
        ORIGINALE[r] = w
    return out[:6]


def _ha(t: str, x: str) -> bool:
    # le parole corte valgono solo intere (auto non è autorità), le lunghe anche come inizio di parola
    return (" " + x + " ") in t if len(x) <= 4 else (" " + x) in t


def punteggio(testo: str, rr) -> int:
    t = " " + norm(testo) + " "
    return sum(1 for g in rr if any(_ha(t, x) for x in g))


def volte(testo: str, rr) -> int:
    """Quante volte compaiono le parole: a parità di parole trovate, prima chi ne parla di più."""
    t = " " + norm(testo) + " "
    # logaritmo: conta che ci siano tutte le parole più di quante volte se ne ripete una sola
    return round(sum(math.log1p(sum(t.count(" " + x + (" " if len(x) <= 4 else "")) for x in g)) for g in rr), 2)


def soglia(rr) -> int:
    return len(rr) if len(rr) <= 2 else -(-len(rr) * 6 // 10)


def migliori(out: list[dict], rr, n: int) -> list[dict]:
    """Tiene i risultati con più parole trovate: se nessuno arriva alla soglia, i migliori con almeno 2 parole."""
    if not out:
        return []
    best = max(x["punti"] for x in out)
    minimo = max(min(soglia(rr), best), min(2, len(rr)))
    return sorted([x for x in out if x["punti"] >= minimo], key=lambda x: -x["punti"])[:n]


def gruppi(rr):
    """Prima tutte le parole insieme, poi sempre meno: per le fonti che cercano a testo pieno."""
    # con tre parole o più non si scende sotto due: una parola sola (magari un nome) porta fuori tema
    for k in range(len(rr), 1 if len(rr) >= 3 else 0, -1):
        for g in itertools.combinations(rr, k):
            if k == 1 and len(g[0][0]) < 5:
                continue
            yield list(g)


def get(url, **kw):
    r = requests.get(url, headers={**UA, **kw.pop("headers", {})}, timeout=TEMPO, **kw)
    r.raise_for_status()
    return r


# --- fonti locali (sempre disponibili) ------------------------------------------------------

def serie_nostre(rr):
    """Serie già scaricate: forse la risposta c'è, ma con altre parole."""
    out = []
    for f in sorted((RADICE / "dati" / "serie").glob("_registro_*.csv")):
        with open(f, encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                nome = r.get("serie") or r.get("nome") or r.get("file") or ""
                testo = " ".join([nome.replace("_", " "), r.get("nota", ""), r.get("fonte", "")])
                s = punteggio(testo, rr)
                if s:
                    out.append({"titolo": nome, "dove": r.get("fonte", ""), "link": r.get("url", ""), "punti": s})
    return migliori(out, rr, 8)


def pezzi(testo: str, lung: int = 1500):
    """Righe unite in pezzi di circa 1500 caratteri (un comma o poco più)."""
    buf = ""
    for par in testo.split("\n"):
        if len(buf) + len(par) > lung and buf:
            yield buf
            buf = ""
        buf += "\n" + par
    if buf:
        yield buf


def argomenti_sito(argomento: str):
    """Argomenti di «Chiedi un parere» (temi/parere.yaml) che coprono già la domanda, con la stessa regola del sito."""
    import yaml
    f = RADICE / "temi" / "parere.yaml"
    if not f.exists():
        return []
    dati = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
    t = " " + norm(argomento) + " "
    out = []
    for a in dati.get("argomenti", []):
        if any(norm(k) and (k.startswith(" ") and " " + norm(k) + " " in t or not k.startswith(" ") and norm(k) in t) for k in a.get("parole", [])):
            out.append({"titolo": a.get("titolo", a.get("id")), "dove": f"{len(a.get('serie', []))} serie: " + ", ".join(a.get("serie", [])[:6]),
                        "link": f"{SITO}/#/parere?t={a.get('id')}"})
    return out


def gazzetta(rr):
    """Archivio della Gazzetta Ufficiale (legislazione/archivio): titolo e testo degli atti."""
    indice = RADICE / "legislazione" / "archivio" / "indice.csv"
    out = []
    if not indice.exists():
        return out
    with open(indice, encoding="utf-8") as fh:
        righe = list(csv.DictReader(fh))
    for r in righe:
        s_tit = punteggio(r.get("titolo", ""), rr)
        s, v = s_tit, 0
        if r.get("testo"):
            p = RADICE / "legislazione" / "archivio" / r["testo"]
            if p.exists():
                # le parole devono stare vicine: si guarda il paragrafo migliore, non tutta la legge
                corpo = p.read_text(encoding="utf-8", errors="ignore")[:400_000]
                for pezzo in pezzi(corpo):
                    s_c = punteggio(pezzo, rr)
                    if s_c > s or (s_c == s and s_c and volte(pezzo, rr) > v):
                        s, v = s_c, volte(pezzo, rr)
        if s:
            out.append({"titolo": f"{r.get('intestazione', '')}: {r.get('titolo', '')}".strip(": "),
                        "dove": f"Gazzetta Ufficiale del {r.get('data_gu', '')}",
                        "link": r.get("url_normattiva") or r.get("eli_gu") or r.get("url_gu", ""),
                        "data": r.get("data_gu", ""), "nel_titolo": s_tit, "volte": v, "punti": s})
    out.sort(key=lambda x: (x["nel_titolo"], x["volte"], x["data"]), reverse=True)
    return migliori(out, rr, 8)


def atti_commentati(rr):
    out = []
    for f in sorted((RADICE / "osservatorio" / "atti").glob("*.yaml")):
        testo = f.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r'^titolo:\s*"?(.+?)"?\s*$', testo, re.M)
        a = re.search(r'^atto:\s*"?(.+?)"?\s*$', testo, re.M)
        s = punteggio(testo[:6000], rr)
        if s and m:
            out.append({"titolo": m.group(1), "dove": a.group(1) if a else "", "link": f"{SITO}/#/osservatorio/{f.stem}", "punti": s})
    return migliori(out, rr, 5)


# --- fonti in rete ---------------------------------------------------------------------------

def dati_gov(rr):
    """Catalogo nazionale dei dati aperti (AgID), API CKAN."""
    for g in gruppi(rr):
        r = get("https://www.dati.gov.it/opendata/api/3/action/package_search",
                params={"q": " AND ".join(f"text:{ORIGINALE.get(a[0], a[0])}" for a in g), "rows": 8, "sort": "score desc, metadata_modified desc"}).json()
        ris = r.get("result", {}).get("results", [])
        if ris:
            return [{"titolo": x.get("title", ""),
                     "dove": (x.get("organization") or {}).get("title", "") or x.get("holder_name", ""),
                     "link": f"https://www.dati.gov.it/view-dataset/dataset?id={x.get('id')}",
                     "aggiornato": (x.get("metadata_modified") or "")[:10],
                     "formati": sorted({(d.get("format") or "").upper() for d in x.get("resources", []) if d.get("format")})[:4]}
                    for x in ris], g
    return [], []


def istat(rr):
    """Elenco delle tavole Istat (SDMX, nomi in italiano)."""
    xml = get("https://esploradati.istat.it/SDMXWS/rest/dataflow/IT1/all/latest").text
    out = []
    for m in re.finditer(r'<structure:Dataflow[^>]*\bid="([^"]+)".*?</structure:Dataflow>', xml, re.S):
        nome = re.search(r'<common:Name xml:lang="it">([^<]+)</common:Name>', m.group(0))
        if not nome:
            continue
        s = punteggio(nome.group(1), rr)
        if s:
            out.append({"titolo": nome.group(1), "dove": f"Istat, tavola {m.group(1)}",
                        "link": f"https://esploradati.istat.it/databrowser/#/it/dw/categories?dataflow={m.group(1)}", "punti": s})
    return migliori(out, rr, 8)


def _sparql(url, q):
    r = get(url, params={"query": q}, headers={"Accept": "application/sparql-results+json"})
    if "json" not in r.headers.get("Content-Type", ""):
        raise RuntimeError(r.text.strip().splitlines()[0][:120])
    return r.json()["results"]["bindings"]


def _filtro(var, g):
    # le parole arrivano da norm(): solo lettere minuscole, cifre e spazi, quindi sicure nella query.
    # Inizio di parola (locazion non deve trovare ricollocazione); le parole corte solo intere.
    def alt(w):
        return w + ("([^a-z]|$)" if len(w) <= 4 else "")
    return " ".join(f'FILTER(REGEX({var}, "(^|[^a-z])(' + "|".join(alt(w) for w in a) + ')", "i"))' for a in g)


def senato(rr):
    for g in gruppi(rr):
        q = f"""PREFIX osr: <http://dati.senato.it/osr/>
SELECT DISTINCT ?ddl ?tit ?data WHERE {{ ?ddl a osr:Ddl; osr:legislatura {LEGISLATURA}; osr:titolo ?tit; osr:dataPresentazione ?data . {_filtro('?tit', g)} }}
ORDER BY DESC(?data) LIMIT 8"""
        b = _sparql("https://dati.senato.it/sparql", q)
        if b:
            return [{"titolo": x["tit"]["value"], "dove": f"Senato, presentato il {x['data']['value'][:10]}",
                     "link": f"https://www.senato.it/leg/{LEGISLATURA}/BGT/Schede/Ddliter/{x['ddl']['value'].rsplit('/', 1)[-1]}.htm"} for x in b], g
    return [], []


# La Camera pubblica gli atti della legislatura anche come file: non dipende dal suo servizio di
# interrogazione (SPARQL), sospeso per manutenzione dal dicembre 2026. Il file può avere qualche giorno di ritardo.
CAMERA_FILE = f"https://dati.camera.it/ocd/dump/atto-{LEGISLATURA}.rdf.zip"
CAMERA_CAMPI = {"http://purl.org/dc/elements/1.1/title": "titolo", "http://purl.org/dc/elements/1.1/identifier": "numero",
                "http://purl.org/dc/elements/1.1/date": "data"}


def atti_camera() -> list[dict]:
    z = zipfile.ZipFile(io.BytesIO(get(CAMERA_FILE).content))
    atti: dict[str, dict] = {}
    with z.open(z.namelist()[0]) as f:
        for riga in io.TextIOWrapper(f, encoding="utf-8", errors="replace"):
            m = re.match(r'<([^>]+/attocamera\.rdf/[^>]+)>\s+<([^>]+)>\s+(?:"(.*)"|<([^>]*)>)', riga)
            if m and m[2] in CAMERA_CAMPI:
                atti.setdefault(m[1], {})[CAMERA_CAMPI[m[2]]] = m[3] if m[3] is not None else m[4]
    out = []
    for a in atti.values():
        if not (a.get("titolo") and a.get("numero")):
            continue
        t = re.sub(r"\\+u([0-9A-Fa-f]{4})", lambda m: chr(int(m[1], 16)), a["titolo"])
        t = re.sub(r"</?\w+>", "", html.unescape(t.replace("\\", "")))
        a["titolo"] = re.sub(r"\s*\([^()]*\)\s*$", "", t).replace('"', "").strip()
        out.append(a)
    if len(out) < 100:  # formato cambiato: meglio dirlo che rispondere «nessun risultato»
        raise RuntimeError(f"file della Camera con solo {len(out)} atti leggibili")
    return sorted(out, key=lambda a: a.get("data", ""), reverse=True)


def camera(rr):
    atti = atti_camera()
    for g in gruppi(rr):
        ris = [a for a in atti if punteggio(a["titolo"], g) == len(g)][:8]
        if ris:
            data = lambda d: f"{d[:4]}-{d[4:6]}-{d[6:8]}" if re.fullmatch(r"\d{8}", d) else d
            return [{"titolo": a["titolo"], "dove": f"Camera, A.C. {a['numero']}, presentato il {data(a.get('data', ''))}",
                     "link": f"https://www.camera.it/leg{LEGISLATURA}/126?leg={LEGISLATURA}&idDocumento={a['numero']}"} for a in ris], g
    return [], []


# --- insieme -----------------------------------------------------------------------------

def cerca(argomento: str) -> dict:
    rr = radici(argomento)
    esito = {"argomento": argomento, "parole": [g[0] for g in rr], "gruppi": rr, "fonti": {}, "errori": {}}
    if not rr:
        return esito
    esito["fonti"]["argomenti"] = {"risultati": argomenti_sito(argomento)}
    locali = {"serie": serie_nostre, "gazzetta": gazzetta, "atti": atti_commentati}
    for k, f in locali.items():
        esito["fonti"][k] = {"risultati": f(rr)}
    for k, f in {"dati_gov": dati_gov, "istat": istat, "senato": senato, "camera": camera}.items():
        try:
            ris = f(rr)
            ris, usate = ris if isinstance(ris, tuple) else (ris, rr)
            esito["fonti"][k] = {"risultati": ris, "parole_usate": [a[0] for a in usate]}
        except Exception as e:  # una fonte giù non ferma le altre
            esito["errori"][k] = f"{type(e).__name__}: {str(e)[:120]}"
    return esito


NOMI = {
    "argomenti": ("Argomenti del sito che coprono già la domanda", "Apri «Chiedi un parere» su questo argomento: i dati ci sono."),
    "serie": ("Serie già nel sito", "Dati che scarichiamo già: forse la risposta c'è, con altre parole."),
    "atti": ("Atti del governo già commentati", "Schede dell'Osservatorio del sito."),
    "gazzetta": ("Leggi e decreti in Gazzetta Ufficiale", "Dal nostro archivio, aggiornato ogni giorno."),
    "senato": ("Disegni di legge al Senato", f"Legislatura {LEGISLATURA}, dal più recente: sono testi presentati; alcuni possono essere già diventati legge."),
    "camera": ("Progetti di legge alla Camera", f"Legislatura {LEGISLATURA}, dal più recente, dal file che la Camera aggiorna ogni pochi giorni: sono testi presentati; alcuni possono essere già diventati legge."),
    "dati_gov": ("Dati aperti delle amministrazioni (dati.gov.it)", "Catalogo nazionale: file scaricabili da ministeri, Regioni e Comuni."),
    "istat": ("Tavole dell'Istat", "Statistiche ufficiali."),
}


def pulisci(t: str) -> str:
    """Testo sicuro in un commento: niente menzioni, link o tabelle nascoste."""
    t = re.sub(r"[\r\n]+", " ", str(t)).replace("@", "@​")
    return re.sub(r"[<>\[\]|`*_]", " ", t).strip()[:220]


def markdown(e: dict) -> str:
    righe = ["### Prima ricerca automatica nelle fonti ufficiali", ""]
    if not e["parole"]:
        righe += ["Non ho trovato parole da cercare nell'argomento. Scrivilo in modo più preciso (per esempio «bollo auto» o «liste d'attesa in sanità»)."]
        return "\n".join(righe)
    righe += [f"Parole cercate: {', '.join('«' + pulisci(p) + '»' for p in e['parole'])}.",
              "Questa è solo una prima ricerca fatta da un programma, non una verifica: indica dove guardare. "
              "Il livello AI la usa come punto di partenza per scrivere lo script che scarica i dati, e un secondo controllo confronta i numeri.", ""]
    trovato = False
    for k, (titolo, nota) in NOMI.items():
        v = e["fonti"].get(k)
        if k in e["errori"]:
            righe += [f"**{titolo}**: oggi la fonte non risponde; il livello AI riproverà.", ""]
            continue
        if not v or not v["risultati"]:
            continue
        trovato = True
        usate = v.get("parole_usate")
        parziale = f" Trovati cercando solo {', '.join('«' + pulisci(p) + '»' for p in usate)}." if usate and len(usate) < len(e["parole"]) else ""
        righe += [f"**{titolo}.** {nota}{parziale}", ""]
        for x in v["risultati"]:
            extra = []
            if x.get("dove"):
                extra.append(pulisci(x["dove"]))
            if x.get("aggiornato"):
                extra.append(f"aggiornato il {x['aggiornato']}")
            if x.get("formati"):
                extra.append(", ".join(pulisci(f) for f in x["formati"]))
            link = x.get("link", "")
            ok = re.match(r"^https?://[\w.-]+(\.gov\.it|\.it|\.eu|github\.io|github\.com)(/|$)", link or "")
            testo = pulisci(x["titolo"]) or "senza titolo"
            righe.append(f"- {'[' + testo + '](' + link + ')' if ok else testo}" + (f" · {' · '.join(extra)}" if extra else ""))
        righe.append("")
    if not trovato:
        righe += ["Non ho trovato nulla nelle fonti consultate. Non vuol dire che i dati non esistano: il livello AI cercherà anche nei siti dei ministeri, della Ragioneria, della Banca d'Italia, dell'UPB, della Corte dei conti, di Eurostat e dell'OCSE.", ""]
    righe += [f"Fonti consultate: archivio di GovernAI ({REPO}), dati.gov.it, Istat, Senato e Camera (dati aperti). "
              "Nessuna fonte a pagamento e nessun dato personale."]
    return "\n".join(righe)


def main(argv):
    if "--da-env" in argv:
        argomento = os.environ.get("ARGOMENTO", "")
        m = re.search(r"### Argomento\s+(.+?)(?:\n###|\Z)", argomento, re.S)
        if m:  # corpo della richiesta GitHub (modulo dati.yml)
            argomento = m.group(1)
        argomento = argomento or os.environ.get("TITOLO", "").replace("[Dati]", "")
    else:
        argomento = " ".join(a for a in argv if not a.startswith("--"))
    argomento = argomento.strip()[:200]
    e = cerca(argomento)
    if "--json" in argv:
        print(json.dumps(e, ensure_ascii=False, indent=1))
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        print(markdown(e))


if __name__ == "__main__":
    main(sys.argv[1:])
