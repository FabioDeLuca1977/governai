"""Come votano i gruppi alla Camera: voti finali sui testi, questioni di fiducia, mozioni di sfiducia.

Regole per non sbagliare (valgono anche per la pagina del sito):
  - si salvano solo i conti per GRUPPO, mai i nomi dei deputati;
  - «in missione» vuol dire assente per un incarico: non è un'assenza ingiustificata, e «non ha partecipato» può
    essere una scelta politica. Per questo non si fanno classifiche di presenza;
  - nei voti segreti si conosce solo chi ha votato, non come: niente posizione dei gruppi;
  - i conti per gruppo devono tornare con i totali del file ufficiale: altrimenti la votazione non si usa.

Fonti: Camera dei deputati, dati aperti (votazione-19, atto-19) e scheda ufficiale di ogni votazione.
La prima volta scarica circa 500 schede, una al secondo; poi solo quelle nuove.
Esecuzione: python 12_voti_camera.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
"""
from __future__ import annotations

import collections
import html
import io
import re
import time
import zipfile

import pandas as pd

from fonti import SERIE, _get, salva

AREA = "12"
LEG, ROMANO = 19, "XIX"
DUMP = "https://dati.camera.it/ocd/dump/{}-" + str(LEG) + ".rdf.zip"
SCHEDA = ("https://documenti.camera.it/apps/votazioni/votazionitutte/schedavotazione.asp"
          f"?Legislatura={ROMANO}&RifVotazione={{}}&tipo=dettaglio")
VOTI = {"Favorevole": "favorevoli", "Contrario": "contrari", "Astensione": "astenuti", "In missione": "missione",
        "Non ha partecipato": "non_partecipa", "Presidente di turno": "presidente", "Ha votato": "segreto"}
COL = list(dict.fromkeys(VOTI.values()))


def pulisci(t: str) -> str:
    t = re.sub(r"\\+u([0-9A-Fa-f]{4})", lambda m: chr(int(m[1], 16)), t)  # lettere accentate scritte come \\u00E0
    t = t.replace('\\\\"', '"').replace('\\"', '"').replace("\\", "")
    for _ in range(2):  # nel file i caratteri sono codificati due volte (&amp;#39;)
        t = html.unescape(t)
    return re.sub(r"\s+", " ", re.sub(r"</?[a-zA-Z][^>]*>", "", t)).strip()


def leggi_rdf(nome: str, campi: set[str]) -> dict:
    z = zipfile.ZipFile(io.BytesIO(_get(DUMP.format(nome), timeout=180).content))
    ris = collections.defaultdict(lambda: collections.defaultdict(list))
    with z.open(z.namelist()[0]) as f:
        for riga in f:
            m = re.match(r'<([^>]+)>\s+<([^>]+)>\s+(?:"(.*)"|<([^>]*)>)', riga.decode("utf-8", "replace"))
            if m and (c := re.split(r"[/#]", m[2])[-1]) in campi:
                ris[m[1]][c].append(m[3] if m[3] is not None else m[4])
    assert len(ris) > 1000, f"formato del file {nome} cambiato"
    return ris


def titoli_atti() -> dict:
    """Numero dell'atto -> (titolo, legge se già in Gazzetta)."""
    ris = {}
    for uri, r in leggi_rdf("atto", {"title", "description"}).items():
        m = re.search(rf"attocamera\.rdf/ac{LEG}_(\d+)$", uri)
        if not m or not r.get("title"):
            continue
        t = pulisci(max(r["title"], key=len))
        virgolette = re.search(r'"(.+)"', t)
        t = virgolette[1] if virgolette else t
        leggi = [x for x in (re.search(r"Legge (?:costituzionale )?(?:n\. )?\d+ del \d{1,2} \w+ \d{4}", pulisci(d)) for d in r.get("description", [])) if x]
        ris[m[1]] = (t, leggi[0][0] if leggi else "")
    return ris


def votazioni() -> pd.DataFrame:
    campi = {"date", "identifier", "title", "description", "votazioneFinale", "richiestaFiducia", "votazioneSegreta",
             "approvato", "favorevoli", "contrari", "astenuti", "presenti", "rif_attoCamera", "type"}
    righe = []
    for uri, r in leggi_rdf("votazione", campi).items():
        u = {k: v[0] for k, v in r.items()}
        if "identifier" not in u:
            continue
        tipo = [t for t in r["type"] if not t.startswith("http")]
        righe.append({**{k: u.get(k, "") for k in campi}, "tipo_camera": tipo[0] if tipo else ""})
    d = pd.DataFrame(righe)
    for c in ("title", "description"):
        d[c] = d[c].map(pulisci)
    return d.drop_duplicates("identifier").sort_values("identifier")


def scheda(ident: str) -> dict:
    """Conti per gruppo dalla scheda ufficiale (i nomi si leggono ma non si salvano)."""
    t = _get(SCHEDA.format(f"{int(ident[:-3])}_{int(ident[-3:])}"), timeout=60).text
    conti = collections.defaultdict(collections.Counter)
    for riga in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S):
        celle = [html.unescape(re.sub("<[^>]+>", "", c)).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", riga, re.S)]
        if len(celle) == 3 and celle[1]:
            assert celle[2] in VOTI, f"voto sconosciuto: {celle[2]!r} ({ident})"
            conti[celle[1]][VOTI[celle[2]]] += 1
    return conti


def main() -> None:
    tutte = votazioni()
    s = lambda c: pd.to_numeric(tutte[c], errors="coerce").fillna(0).astype(int)
    for c in ("votazioneFinale", "richiestaFiducia", "votazioneSegreta", "approvato", "favorevoli", "contrari", "astenuti", "presenti"):
        tutte[c] = s(c)
    anni = tutte.assign(anno=tutte.date.str[:4]).groupby(["anno", "tipo_camera"]).size().reset_index(name="votazioni")
    salva(anni, "12_voti_camera_tipi", "Camera dei deputati, dati aperti, votazioni", DUMP.format("votazione"), area=AREA,
          nota="Tutte le votazioni elettroniche dell'Aula per anno e tipo")

    d = tutte[(tutte.votazioneFinale == 1) | (tutte.richiestaFiducia == 1)].copy()
    atti = titoli_atti()
    righe = []
    for r in d.itertuples():
        testo = f"{r.title} {r.description}"
        sfiducia = r.richiestaFiducia == 1 and re.search(r"\b[Mm]ozione\b.*(?:115|sfiducia)", testo)
        m = re.search(r"/ac\d+_(\d+)$", r.rif_attoCamera) or re.search(r"(?:DDL|PDL|Ddl|Pdl|\bdl|A\.C\.|COST)\s*(?:n\. ?)?0*(\d+)", testo)
        n = m[1] if m and not re.search(r"\bDOC\b|\b[Mm]ozione\b", testo) else ""
        titolo, legge = atti.get(n, ("", ""))
        doc = re.match(r"DOC (II|VIII),? N\.? ?(\d+)", r.description)
        if doc:
            titolo = ("Modifica al Regolamento della Camera" if doc[1] == "II" else "Bilancio interno della Camera dei deputati") + f" (Doc. {doc[1]}, n. {doc[2]})"
        righe.append({"id": r.identifier, "data": f"{r.date[:4]}-{r.date[4:6]}-{r.date[6:]}",
                      "tipo": "sfiducia" if sfiducia else "fiducia" if r.richiestaFiducia == 1 else "mozione" if r.description.startswith("Mozione") else "finale",
                      "atto": n, "titolo": titolo or r.description or r.title, "legge": legge, "segreto": r.votazioneSegreta,
                      "approvato": r.approvato, "presenti": r.presenti, "favorevoli": r.favorevoli, "contrari": r.contrari,
                      "astenuti": r.astenuti, "link": SCHEDA.format(f"{int(r.identifier[:-3])}_{int(r.identifier[-3:])}")})
    v = pd.DataFrame(righe)

    cache = SERIE / "12_voti_camera_gruppi.csv"
    # «NA» non deve diventare un valore mancante; gli id hanno gli zeri davanti
    g = pd.read_csv(cache, dtype={"id": str}, keep_default_na=False) if cache.exists() else pd.DataFrame(columns=["id", "gruppo", *COL])
    nuove = [i for i in v.id if i not in set(g.id)]
    print(f"schede da scaricare: {len(nuove)}", flush=True)
    for k, ident in enumerate(nuove, 1):
        conti = scheda(ident)
        if conti:
            g = pd.concat([g, pd.DataFrame([{"id": ident, "gruppo": q, **{c: n[c] for c in COL}} for q, n in sorted(conti.items())])])
        if k % 25 == 0 or k == len(nuove):
            g.sort_values(["id", "gruppo"]).to_csv(cache, index=False)
            print(k, flush=True)
        time.sleep(1)
    g = g[g.id.isin(v.id)].sort_values(["id", "gruppo"])
    g[COL] = g[COL].astype(int)

    # controllo: i voti sommati per gruppo devono dare i totali del file ufficiale
    # (negli appelli nominali vota anche chi presiede, ma la scheda lo segna solo come «Presidente di turno»: manca 1 voto)
    somme = g.groupby("id")[["favorevoli", "contrari", "astenuti", "presidente"]].sum().reindex(v.id)
    scarti = v[["favorevoli", "contrari", "astenuti"]].to_numpy() - somme[["favorevoli", "contrari", "astenuti"]].to_numpy()
    uguali = (scarti == 0).all(axis=1) | ((scarti >= 0).all(axis=1) & (scarti.sum(axis=1) == 1) & (somme.presidente == 1).to_numpy())
    v["conti_ok"] = (uguali & (v.segreto == 0).to_numpy()).astype(int)
    palesi = v[v.segreto == 0]
    print(f"votazioni {len(v)}, palesi {len(palesi)}, con conti per gruppo uguali ai totali {int(v.conti_ok.sum())}")
    print(palesi[palesi.conti_ok == 0][["id", "titolo", "favorevoli", "contrari", "astenuti"]].to_string(max_colwidth=60))
    assert v.conti_ok.sum() >= 0.99 * len(palesi), "troppe votazioni con conti che non tornano"

    salva(v, "12_voti_camera", "Camera dei deputati, dati aperti, votazioni e atti", DUMP.format("votazione"), area=AREA,
          nota="Voti finali, questioni di fiducia e mozioni di sfiducia in Aula; conti_ok = somma dei gruppi uguale al totale ufficiale")
    salva(g, "12_voti_camera_gruppi", "Camera dei deputati, schede ufficiali delle votazioni",
          "https://documenti.camera.it/apps/votazioni/votazionitutte/formVotazioni.asp?Legislatura=19", area=AREA,
          nota="Conti per gruppo; nessun nome di deputato")


if __name__ == "__main__":
    main()
