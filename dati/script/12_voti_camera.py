"""Come votano i gruppi alla Camera: voti finali sui testi, questioni di fiducia, mozioni di sfiducia.

Regole per non sbagliare (valgono anche per la pagina del sito):
  - si salvano solo i conti per GRUPPO, mai i nomi dei deputati;
  - «in missione» vuol dire assente per un incarico: non è un'assenza ingiustificata, e «non ha partecipato» può
    essere una scelta politica. Per questo non si fanno classifiche di presenza;
  - nei voti segreti si conosce solo chi ha votato, non come: niente posizione dei gruppi;
  - i dati aperti hanno buchi (il 26 e 27 novembre 2024 mancavano 176 votazioni): i numeri saltati e le sedute assenti
    si cercano tra le schede ufficiali, e ogni decreto convertito in legge deve avere il suo voto finale;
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
TIPI = {r"(?:Identici )?(?:sub)?emendament|(?:Identici )?articol[oi] aggiuntiv": "Emendamento", r"Articolo": "Articolo",
        r"Ordin[ei] del giorno|ODG": "Ordine del Giorno", r"Mozion": "Mozione", r"Risoluzion": "Risoluzione", r"Question[ei] pregiudizial": "Pregiudiziali"}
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


def recupera(tutte: pd.DataFrame) -> pd.DataFrame:
    """Votazioni che mancano nei dati aperti ma hanno la scheda ufficiale. I numeri già provati restano in 12_voti_camera_buchi.csv."""
    campi = ["date", "title", "description", "votazioneFinale", "richiestaFiducia", "votazioneSegreta", "approvato", "favorevoli",
             "contrari", "astenuti", "presenti", "rif_attoCamera", "type", "tipo_camera"]
    file = SERIE / "12_voti_camera_buchi.csv"
    noti = pd.read_csv(file, dtype=str, keep_default_na=False) if file.exists() else pd.DataFrame(columns=["identifier", "esiste", *campi])
    righe = {r["identifier"]: r for r in noti.to_dict("records")}
    numeri = collections.defaultdict(set)
    for i in tutte.identifier:
        numeri[int(i[:-3])].add(int(i[-3:]))
    ultima = max(numeri)

    def prova(seduta: int, n: int) -> bool:
        ident = f"{seduta:03d}{n:03d}"
        if ident in righe and (righe[ident]["esiste"] == "1" or seduta < ultima - 20):  # le sedute recenti si riprovano
            return righe[ident]["esiste"] == "1"
        t = _get(SCHEDA.format(f"{seduta}_{n}"), timeout=60).text
        time.sleep(1)
        riga = dict.fromkeys(campi, "") | {"identifier": ident, "esiste": "0"}
        if "Non esistono votazioni" not in t:
            testo = lambda m: pulisci(m[1]) if m else ""
            titolo, descr = testo(re.search(r"<h1>(.*?)</h1>", t, re.S)), testo(re.search(r"<h4>(.*?)</h4>", t, re.S))
            atto = re.search(r"<h3>Progetto di legge n\. ?(\d+)", t)
            g, m, a = re.search(r"del <strong>(\d+)/(\d+)/(\d+)</strong>", t).groups()
            conta = lambda k: (re.search(rf'<p class="label">{k} ?</p></div><div[^>]*><p class="label">(\d+)', t) or [0, "0"])[1]
            finale = "finale" in titolo.lower()
            tipo = next((v for k, v in TIPI.items() if re.match(k, descr, re.I)), "Altre")
            riga |= {"esiste": "1", "date": f"{a}{m}{g}", "title": titolo, "description": descr, "votazioneFinale": str(int(finale)),
                     "richiestaFiducia": str(int("questione di fiducia" in descr)), "votazioneSegreta": str(int("segret" in titolo.lower())),
                     "approvato": str(int(bool(re.search(r"La Camera\s+(?:<[^>]+>)?\s*APPROVA", t)))),
                     **{c: conta(c.upper()) for c in ("favorevoli", "contrari", "astenuti", "presenti")},
                     "rif_attoCamera": f"http://dati.camera.it/ocd/attocamera.rdf/ac{LEG}_{atto[1]}" if atto else "",
                     "type": "Finale atto Camera" if finale else tipo, "tipo_camera": "Finale atto Camera" if finale else tipo}
        righe[ident] = riga
        return riga["esiste"] == "1"

    for seduta in range(1, ultima + 1):
        presenti = numeri[seduta]
        fine = max(presenti, default=0)
        for n in sorted(set(range(1, fine)) - presenti):
            prova(seduta, n)
        while prova(seduta, fine + 1):
            fine += 1
    tab = pd.DataFrame(righe.values()).sort_values("identifier")[["identifier", "esiste", *campi]]
    salva(tab, "12_voti_camera_buchi", "Camera dei deputati, schede ufficiali delle votazioni",
          "https://documenti.camera.it/apps/votazioni/votazionitutte/formVotazioni.asp?Legislatura=19", area=AREA,
          nota="Numeri assenti dai dati aperti: esiste = 1 se la scheda ufficiale c'è e la votazione è stata recuperata")
    nuove = tab[(tab.esiste == "1") & ~tab.identifier.isin(tutte.identifier)].drop(columns="esiste")
    print(f"votazioni recuperate dalle schede: {len(nuove)}")
    return pd.concat([tutte, nuove]).sort_values("identifier").reset_index(drop=True)


def main() -> None:
    tutte = recupera(votazioni())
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
    # completezza: un decreto si converte solo con un voto finale dell'Aula
    senza = [f"AC {n}: {t[:80]}" for n, (t, legge) in atti.items()
             if legge and re.match(r"\W*(S\. ?\d+\W+)?Conversione in legge", t, re.I) and n not in set(v[v.tipo == "finale"].atto)]
    assert not senza, f"decreti convertiti senza voto finale: {senza}"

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
