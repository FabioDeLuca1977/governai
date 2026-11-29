"""Area 07 (Giustizia): quanto dura la giustizia a seconda di dove si vive. Disuguaglianza territoriale di tempi e arretrato.

Domanda: a parità di tipo di causa, quanto cambia la durata di un processo tra un tribunale e l'altro? Quante persone
vivono nei distretti dove la causa civile media supera i 3 anni (la soglia oltre la quale la legge Pinto riconosce un
indennizzo per il primo grado)? Dove si concentra l'arretrato «Pinto»? Quanto paga lo Stato per la lentezza?

Metodo e fonti (tutte primarie, scaricabili, nessun servizio a pagamento):
1. Durata effettiva civile (Ministero della giustizia, DG Statistica, «Durata_SICID_20142025.xlsx»): durata media in
   giorni dei procedimenti definiti nell'anno, per tribunale (140) e corte d'appello (29), per materia. Si usa la
   materia «Civile ordinario» (il contenzioso: contratti, responsabilità, diritti reali, famiglia contenziosa...), che
   è la causa tipica del cittadino e dell'impresa, e il «Totale delle materie». È durata vera (dalla iscrizione alla
   definizione), non un indicatore teorico. Medie nazionali e per area sono ponderate con i procedimenti definiti.
2. Pendenze e arretrato «Pinto» per ufficio (Ministero della giustizia, «Monitoraggio_PNRR.xlsx»): per ogni tribunale
   e corte d'appello, definiti, pendenti e «arretrato» = pendenti da più di 3 anni in tribunale e da più di 2 anni in
   corte d'appello (i termini di ragionevole durata della legge 89/2001). Dal 2019 al I semestre 2026. Il disposition
   time per ufficio è ricalcolato come pendenti a fine anno / definiti nell'anno x 365 (solo anni interi).
3. Durata penale (Ministero della giustizia, «Durata_penale_20142025.xlsx»): durata media per circondario e sezione e
   distribuzione dei definiti per classi di durata; si usa il dibattimento monocratico (il processo penale più
   frequente) e il collegiale, e la corte d'appello.
4. Popolazione per distretto [stima]: residenti al 1/1 per provincia (Eurostat demo_r_pjanaggr3, NUTS 3) attribuiti al
   distretto di corte d'appello per provincia (es. Massa-Carrara a Genova; Bergamo, Brescia, Cremona, Mantova a
   Brescia; Salerno a Salerno; Taranto, Brindisi, Lecce a Lecce). I confini dei circondari non coincidono sempre con le
   province (es. Lagonegro comprende comuni salernitani): errore di pochi punti decimali sulle quote.
   Per i singoli tribunali non c'è un dato pubblico di popolazione servita: si usano i procedimenti come peso.
5. Indennizzi Pinto pagati: OpenBDAP-RGS, Rendiconto per capitolo 2017-2025 (CKAN package_search, come 09e):
   cap. 1264 Ministero della giustizia (equa riparazione per la durata dei processi ordinari), cap. 1313 MEF (equa
   riparazione per giudizi amministrativi, contabili, tributari e condanne CEDU), cap. 1312 MEF (errori giudiziari e
   ingiusta detenzione, che non è lentezza: tenuto separato). Pagato = pagato in competenza + pagato in conto residui.
   Riscontro: risposta del Ministro all'interrogazione Serracchiani del 16/1/2026 (207,4 milioni nel 2025, di cui
   121,3 per 60.836 istanze arretrate), letta dal PDF.
Limiti: il Ministero non pubblica in open data gli indennizzi Pinto per corte d'appello né la popolazione per
circondario; la durata media non separa la complessità delle cause (un tribunale con più cause complesse dura di più).

Esecuzione: python 07b_giustizia_territori.py   (dalla cartella dati/script; ~2 minuti, i file si leggono in memoria)
Scrive dati/serie/07b_*.csv e le registra in _registro_07b.csv.
"""
from __future__ import annotations

import io
import re
import sys

import pandas as pd
import requests

from fonti import eurostat, salva

AREA = "07b"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
DOC = "https://datiestatistiche.giustizia.it/cmsresources/cms/documents/"
URL_SICID = DOC + "Durata_SICID_20142025.xlsx"
URL_PNRR = DOC + "Monitoraggio_PNRR.xlsx"
URL_PEN = DOC + "Durata_penale_20142025.xlsx"
URL_BDAP = "https://bdap-opendata.rgs.mef.gov.it/SpodCkanApi/api/3/action/package_search?q=rendiconto%20pubblicato%20elaborabile&rows=100"
URL_INTERR = "https://www.giustizia.it/cmsresources/cms/documents/interrogazione_serracchiani_e_altri_risposta_16gen2026.pdf"
FONTE_MG = "Ministero della giustizia, DG Statistica e analisi organizzativa"
MEZZOGIORNO = {"Sud", "Isole"}
PINTO_PRIMO_GRADO = 3 * 365  # termine di ragionevole durata in tribunale (art. 2, c. 2-bis, l. 89/2001)

# Provincia (NUTS 3, versione 2024) -> distretto di corte d'appello. Le regioni intere sono indicate col prefisso NUTS 2.
DISTRETTO_NUTS = [
    ("ITI11", "Genova"),  # Massa-Carrara
    ("ITC46", "Brescia"), ("ITC47", "Brescia"), ("ITC4A", "Brescia"), ("ITC4B", "Brescia"),
    ("ITF35", "Salerno"), ("ITF43", "Lecce"), ("ITF44", "Lecce"), ("ITF45", "Lecce"), ("ITF65", "Reggio Calabria"),
    ("ITG11", "Palermo"), ("ITG12", "Palermo"), ("ITG14", "Palermo"), ("ITG13", "Messina"),
    ("ITG15", "Caltanissetta"), ("ITG16", "Caltanissetta"), ("ITG17", "Catania"), ("ITG18", "Catania"), ("ITG19", "Catania"),
    ("ITC1", "Torino"), ("ITC2", "Torino"), ("ITC3", "Genova"), ("ITC4", "Milano"), ("ITH1", "Trento"), ("ITH2", "Trento"),
    ("ITH3", "Venezia"), ("ITH4", "Trieste"), ("ITH5", "Bologna"), ("ITI1", "Firenze"), ("ITI2", "Perugia"),
    ("ITI3", "Ancona"), ("ITI4", "Roma"), ("ITF1", "L'Aquila"), ("ITF2", "Campobasso"), ("ITF3", "Napoli"),
    ("ITF4", "Bari"), ("ITF5", "Potenza"), ("ITF6", "Catanzaro"), ("ITG2", "Cagliari"),
]


def log(msg: str) -> None:
    sys.stdout.buffer.write((msg + "\n").encode("utf-8", "replace"))


def get(url: str) -> bytes:
    r = requests.get(url, headers=UA, timeout=600)
    r.raise_for_status()
    return r.content


def media_pesata(g: pd.DataFrame, v: str, w: str) -> float:
    g = g.dropna(subset=[v, w])
    return float((g[v] * g[w]).sum() / g[w].sum())


def quantile_pesato(g: pd.DataFrame, v: str, w: str, q: float) -> float:
    g = g.dropna(subset=[v, w]).sort_values(v)
    c = g[w].cumsum() / g[w].sum()
    return float(g.loc[c >= q, v].iloc[0])


def distretto_di(geo: str) -> str | None:
    return next((d for p, d in DISTRETTO_NUTS if geo.startswith(p)), None)


def popolazione_distretti() -> pd.DataFrame:
    df = eurostat("demo_r_pjanaggr3", since="2024", age="TOTAL", sex="T", unit="NR")
    df = df[df.geo.str.match(r"^IT[A-Z]\d[0-9A-Z]$")]
    anno = df.time.max()
    df = df[df.time == anno].assign(distretto=lambda x: x.geo.map(distretto_di))
    p = df.groupby("distretto", as_index=False).valore.sum().rename(columns={"valore": "popolazione"})
    p.attrs.update(url=df.attrs.get("url", ""), anno=anno)
    log(f"  popolazione {anno}: {p.popolazione.sum():,.0f} residenti in {len(p)} distretti")
    return p


def main() -> int:
    righe_sintesi: list[dict] = []

    def ind(nome: str, valore, unita: str, tag: str, nota: str = "") -> None:
        righe_sintesi.append({"indicatore": nome, "valore": valore, "unita": unita, "tipo": tag, "nota": nota})
        log(f"  [{tag}] {nome}: {valore} {unita} {nota}")

    # --- 1. Durata effettiva civile ------------------------------------------------------------------
    log("== Durata civile (SICID)")
    s = pd.read_excel(io.BytesIO(get(URL_SICID)), sheet_name="data")
    s = s.rename(columns={"Tipo ufficio": "tipo_ufficio", "Livello di aggregazione": "livello", "Durata media in giorni": "durata_gg",
                          "Definiti": "definiti", "Ripartizione": "ripartizione", "Distretto": "distretto", "Sede": "sede",
                          "Materia": "materia", "Anno": "anno"})
    # Le corti d'appello (29 sedi, comprese le sezioni distaccate) sono righe «Distrettuali» con il nome della sede;
    # i totali distrettuali dei tribunali hanno sede «Totale».
    s["ufficio"] = (s.livello == "Circondariale") | ((s.tipo_ufficio != "Tribunale") & (s.livello == "Distrettuale"))
    circ = s[s.ufficio & s.materia.isin(["Civile ordinario", "Totale delle materie"]) & s.anno.isin([2019, 2025])]
    tab = circ.pivot_table(index=["tipo_ufficio", "ripartizione", "distretto", "sede", "materia"], columns="anno",
                           values=["durata_gg", "definiti"]).reset_index()
    tab.columns = [f"{a}_{b}" if b != "" else a for a, b in tab.columns]
    tab["mezzogiorno"] = tab.ripartizione.isin(MEZZOGIORNO)
    tab["oltre_3_anni_2025"] = tab.durata_gg_2025 > PINTO_PRIMO_GRADO
    tab = tab.round(1).sort_values(["tipo_ufficio", "materia", "durata_gg_2025"])
    salva(tab, "07b_durata_civile_uffici", FONTE_MG + ", Durata dei procedimenti civili (registro SICID) 2014-2025", URL_SICID,
          "durata media effettiva in giorni dei procedimenti definiti nell'anno; tribunali (140) e corti d'appello (29); 2019 e 2025",
          area=AREA)

    t25 = tab[(tab.tipo_ufficio == "Tribunale") & (tab.materia == "Civile ordinario")].dropna(subset=["durata_gg_2025"])
    lento, veloce = t25.iloc[-1], t25.iloc[0]
    naz = media_pesata(t25, "durata_gg_2025", "definiti_2025")
    ind("Tribunale più veloce, civile ordinario 2025", round(veloce.durata_gg_2025), "giorni", "Fatto", veloce.sede)
    ind("Tribunale più lento, civile ordinario 2025", round(lento.durata_gg_2025), "giorni", "Fatto", lento.sede)
    ind("Rapporto più lento / più veloce", round(lento.durata_gg_2025 / veloce.durata_gg_2025, 1), "volte", "Fatto")
    p10, p90 = (quantile_pesato(t25, "durata_gg_2025", "definiti_2025", q) for q in (0.1, 0.9))
    ind("Decile più veloce / più lento delle cause (p10, p90 pesati coi definiti)", f"{p10:.0f} / {p90:.0f}", "giorni", "Fatto",
        f"rapporto {p90 / p10:.1f}")
    ind("Durata media nazionale civile ordinario in tribunale 2025", round(naz), "giorni", "Fatto", "media pesata dei 140 tribunali")
    for anno in (2019, 2025):
        g = tab[(tab.tipo_ufficio == "Tribunale") & (tab.materia == "Civile ordinario")]
        mz = media_pesata(g[g.mezzogiorno], f"durata_gg_{anno}", f"definiti_{anno}")
        cn = media_pesata(g[~g.mezzogiorno], f"durata_gg_{anno}", f"definiti_{anno}")
        ind(f"Civile ordinario in tribunale {anno}: Mezzogiorno / Centro-Nord", f"{mz:.0f} / {cn:.0f}", "giorni", "Fatto",
            f"rapporto {mz / cn:.2f}")
    sopra = t25[t25.oltre_3_anni_2025]
    ind("Tribunali con causa civile ordinaria media oltre 3 anni (2025)", len(sopra), "su 140", "Fatto",
        f"{sopra.definiti_2025.sum() / t25.definiti_2025.sum():.1%} delle cause definite; {sopra.mezzogiorno.mean():.0%} nel Mezzogiorno")
    ca = tab[(tab.tipo_ufficio != "Tribunale") & (tab.materia == "Civile ordinario")].dropna(subset=["durata_gg_2025"])
    ind("Corte d'appello civile ordinario 2025: più veloce / più lenta", f"{ca.iloc[0].durata_gg_2025:.0f} ({ca.iloc[0].sede}) / "
        f"{ca.iloc[-1].durata_gg_2025:.0f} ({ca.iloc[-1].sede})", "giorni", "Fatto")

    # Distretti con popolazione
    d25 = s[(s.livello == "Distrettuale") & (s.anno == 2025) & (s.materia == "Civile ordinario")].assign(gd=lambda x: x.durata_gg * x.definiti)
    d25 = d25.groupby(["distretto", "tipo_ufficio"])[["gd", "definiti"]].sum()
    dist = (d25.gd / d25.definiti).unstack().reset_index()  # corti con sezione distaccata: media pesata delle sedi
    dist = dist.rename(columns={"Corte d'appello": "durata_corte_appello_gg", "Tribunale": "durata_tribunali_gg"})
    dist.columns.name = None
    rip = s[s.livello == "Circondariale"].drop_duplicates("distretto").set_index("distretto").ripartizione
    dist["ripartizione"] = dist.distretto.map(rip)
    try:
        pop = popolazione_distretti()
        dist = dist.merge(pop, on="distretto", how="left")
        url_pop = pop.attrs["url"]
    except Exception as e:  # noqa: BLE001
        log(f"  popolazione non disponibile: {e}")
        dist["popolazione"], url_pop = None, ""
    dist["primo_piu_secondo_grado_gg"] = dist.durata_tribunali_gg + dist.durata_corte_appello_gg

    # --- 2. Pendenze e arretrato Pinto per ufficio (Monitoraggio PNRR) -------------------------------
    log("== Pendenze e arretrato (Monitoraggio PNRR)")
    xp = pd.read_excel(io.BytesIO(get(URL_PNRR)), sheet_name=["Civile", "Penale"])
    civ, pen = xp["Civile"], xp["Penale"]
    k = ["Tipo ufficio", "Ripartizione", "Distretto", "Sede"]
    out = []
    for (anno, periodo), g in civ.groupby(["Anno", "Periodo"]):
        if anno not in (2019, 2025, 2026):
            continue
        gp = pen[(pen.Anno == anno) & (pen.Periodo == periodo)].set_index(k)
        g = g.set_index(k)
        f = pd.DataFrame({"anno": anno, "periodo": periodo, "civ_definiti": g.Definiti, "civ_pendenti": g["Pendenti a fine periodo"],
                          "civ_arretrato_pinto": g.Arretrato, "pen_definiti": gp.Definiti, "pen_pendenti": gp["Pendenti a fine periodo"]})
        out.append(f.reset_index())
    pe = pd.concat(out, ignore_index=True)
    pe = pe[pe["Tipo ufficio"] != "Cassazione"].reset_index(drop=True)
    intero = pe.periodo == "Intero anno"
    pe.loc[intero, "civ_dt_gg"] = pe.civ_pendenti / pe.civ_definiti * 365
    pe.loc[intero, "pen_dt_gg"] = pe.pen_pendenti / pe.pen_definiti * 365
    pe["quota_arretrato_su_pendenti"] = pe.civ_arretrato_pinto / pe.civ_pendenti
    pe = pe.rename(columns={"Tipo ufficio": "tipo_ufficio", "Ripartizione": "ripartizione", "Distretto": "distretto", "Sede": "sede"})
    pe = pe.round(3)
    salva(pe, "07b_pendenze_arretrato_uffici", FONTE_MG + ", Monitoraggio PNRR (dataset del dashboard)", URL_PNRR,
          "arretrato Pinto = pendenti civili da oltre 3 anni (tribunali) o 2 anni (corti d'appello), aggregato SICID; "
          "disposition time ricalcolato = pendenti/definiti x 365, solo anni interi; 2019, 2025, I semestre 2026", area=AREA)

    ult = pe[pe.periodo == "Primo semestre"]
    for tipo in ("Tribunale", "Corte d'appello"):
        u = ult[ult.tipo_ufficio == tipo]
        mz = u[u.ripartizione.isin(MEZZOGIORNO)]
        ind(f"Arretrato Pinto civile, {tipo.lower()}, 30/6/2026", int(u.civ_arretrato_pinto.sum()), "procedimenti", "Fatto",
            f"{mz.civ_arretrato_pinto.sum() / u.civ_arretrato_pinto.sum():.0%} nel Mezzogiorno, che ha il "
            f"{mz.civ_pendenti.sum() / u.civ_pendenti.sum():.0%} dei pendenti")
    a19 = pe[(pe.anno == 2019) & (pe.tipo_ufficio == "Tribunale")].civ_arretrato_pinto.sum()
    a26 = ult[ult.tipo_ufficio == "Tribunale"].civ_arretrato_pinto.sum()
    ind("Arretrato Pinto nei tribunali, variazione 2019 - I sem. 2026", f"{a26 / a19 - 1:+.0%}", "", "Fatto", f"da {a19:,.0f} a {a26:,.0f}")
    for nome, g in (("Mezzogiorno", lambda x: x.ripartizione.isin(MEZZOGIORNO)), ("Centro-Nord", lambda x: ~x.ripartizione.isin(MEZZOGIORNO))):
        x19 = pe[(pe.anno == 2019) & (pe.tipo_ufficio == "Tribunale")]
        x26 = ult[ult.tipo_ufficio == "Tribunale"]
        v19, v26 = x19[g(x19)].civ_arretrato_pinto.sum(), x26[g(x26)].civ_arretrato_pinto.sum()
        ind(f"Arretrato Pinto nei tribunali del {nome}, 2019 - I sem. 2026", f"{v26 / v19 - 1:+.0%}", "", "Fatto",
            f"da {v19:,.0f} a {v26:,.0f}; quota sul totale da {v19 / a19:.0%} a {v26 / a26:.0%}")
    t = ult[ult.tipo_ufficio == "Tribunale"].sort_values("civ_arretrato_pinto", ascending=False)
    top = t.head(10)
    ind("Dieci tribunali con più arretrato Pinto (30/6/2026)", f"{top.civ_arretrato_pinto.sum() / t.civ_arretrato_pinto.sum():.0%}",
        "dell'arretrato nazionale", "Fatto", ", ".join(top.sede))
    d25 = pe[(pe.anno == 2025) & (pe.tipo_ufficio == "Tribunale")]
    for col, nome in (("civ_dt_gg", "civile"), ("pen_dt_gg", "penale")):
        # p10/p90 pesati coi definiti: i minimi e massimi del DT per singola sede risentono di anomalie di registro
        # (es. Trieste civile: 14.173 pendenti per 3.252 definiti, mentre la durata effettiva è 940 giorni)
        w = col.replace("dt_gg", "definiti")
        g = d25.dropna(subset=[col])
        ind(f"Disposition time {nome} in tribunale 2025: p10 / p90 pesati", f"{quantile_pesato(g, col, w, 0.1):.0f} / "
            f"{quantile_pesato(g, col, w, 0.9):.0f}", "giorni", "Fatto", "pendenti/definiti x 365; nazionale "
            f"{g[col.replace('dt_gg', 'pendenti')].sum() / g[w].sum() * 365:.0f}")

    arr = ult.groupby("distretto")[["civ_arretrato_pinto", "civ_pendenti"]].sum().reset_index()
    dist = dist.merge(arr.rename(columns={"civ_arretrato_pinto": "arretrato_pinto_30giu2026", "civ_pendenti": "pendenti_civili_30giu2026"}),
                      on="distretto", how="left")
    if dist.popolazione.notna().all():
        dist["arretrato_pinto_per_10mila_ab"] = dist.arretrato_pinto_30giu2026 / dist.popolazione * 1e4
        tot = dist.popolazione.sum()
        lenti = dist[dist.durata_tribunali_gg > PINTO_PRIMO_GRADO]
        ind("Residenti in distretti dove la causa civile ordinaria media in tribunale supera 3 anni", f"{lenti.popolazione.sum() / 1e6:.1f}",
            "milioni", "Stima", f"{lenti.popolazione.sum() / tot:.0%} della popolazione; distretti: {', '.join(lenti.distretto)}")
        lenti2 = dist[dist.primo_piu_secondo_grado_gg > 5 * 365]
        ind("Residenti dove primo + secondo grado civile superano 5 anni (somma delle durate medie)", f"{lenti2.popolazione.sum() / 1e6:.1f}",
            "milioni", "Stima", f"{lenti2.popolazione.sum() / tot:.0%} della popolazione (5 anni = 3 + 2, termini Pinto); distretti: "
            f"{', '.join(lenti2.distretto)}. Indicatore grezzo: la durata dei definiti sale quando si smaltisce arretrato vecchio")
        mz = dist[dist.ripartizione.isin(MEZZOGIORNO)]
        ind("Arretrato Pinto per 10.000 abitanti: Mezzogiorno / Centro-Nord",
            f"{mz.arretrato_pinto_30giu2026.sum() / mz.popolazione.sum() * 1e4:.1f} / "
            f"{dist[~dist.ripartizione.isin(MEZZOGIORNO)].arretrato_pinto_30giu2026.sum() / dist[~dist.ripartizione.isin(MEZZOGIORNO)].popolazione.sum() * 1e4:.1f}",
            "procedimenti", "Stima", "tribunali + corti d'appello")
    dist = dist.sort_values("durata_tribunali_gg").round(1)
    salva(dist, "07b_distretti", FONTE_MG + " (Durata SICID 2025; Monitoraggio PNRR I sem. 2026); Eurostat demo_r_pjanaggr3",
          f"{URL_SICID} ; {URL_PNRR} ; {url_pop}",
          "durata media civile ordinario 2025 per distretto; popolazione al 1/1 per provincia attribuita al distretto (stima)", area=AREA)

    # --- 3. Durata penale ---------------------------------------------------------------------------
    log("== Durata penale")
    xpen = pd.read_excel(io.BytesIO(get(URL_PEN)), sheet_name=["Durate medie penali", "Durate penali per classi"], dtype={"Anno": str})
    dm, dc = xpen["Durate medie penali"], xpen["Durate penali per classi"]
    sez = ["Dibattimento monocratico", "Dibattimento collegiale", "Ordinaria"]
    dm = dm[(dm["Dettaglio territoriale"] == "Sede") & (dm.Anno == "2025") & dm["Sezione ufficio"].isin(sez)]
    dc = dc[(dc.Anno == "2025") & dc["Sezione ufficio"].isin(sez)]
    kk = ["Ufficio", "Distretto", "Circondario/Sede", "Sezione ufficio"]
    cl = dc.pivot_table(index=kk, columns="Tempo di definizione", values="Definiti", aggfunc="sum").fillna(0)
    # Classi: i tribunali arrivano a «oltre 2 anni», le corti d'appello a «da 2 a 3 anni» e «oltre 3 anni»
    oltre = [c for c in cl.columns if c in ("oltre 2 anni", "da 2 a 3 anni", "oltre 3 anni")]
    cl = pd.DataFrame({"definiti_2025": cl.sum(axis=1), "definiti_oltre_2_anni": cl[oltre].sum(axis=1),
                       "definiti_oltre_3_anni": cl.get("oltre 3 anni", 0)}).reset_index()
    pn = dm[kk + ["Durata media in giorni"]].merge(cl, on=kk, how="left")
    pn["quota_oltre_2_anni"] = pn.definiti_oltre_2_anni / pn.definiti_2025
    pn.loc[pn.Ufficio != "Corte di Appello", "definiti_oltre_3_anni"] = None  # classe non disponibile per i tribunali
    pn = pn.rename(columns={"Ufficio": "ufficio", "Distretto": "distretto", "Circondario/Sede": "sede", "Sezione ufficio": "sezione",
                            "Durata media in giorni": "durata_media_gg"})
    pn["ripartizione"] = pn.distretto.map(rip)
    pn = pn.round(3).sort_values(["ufficio", "sezione", "durata_media_gg"])
    salva(pn, "07b_durata_penale_uffici", FONTE_MG + ", Durata dei procedimenti penali 2014-2025", URL_PEN,
          "2025; tribunali (dibattimento monocratico e collegiale) e corti d'appello (sezione ordinaria); quota definiti dopo oltre 2 anni",
          area=AREA)
    mono = pn[(pn.sezione == "Dibattimento monocratico") & (pn.definiti_2025 > 0)].dropna(subset=["durata_media_gg"])
    ind("Penale monocratico 2025: tribunale più veloce / più lento", f"{mono.durata_media_gg.iloc[0]:.0f} ({mono.sede.iloc[0]}) / "
        f"{mono.durata_media_gg.iloc[-1]:.0f} ({mono.sede.iloc[-1]})", "giorni", "Fatto")
    ind("Penale monocratico 2025: processi definiti dopo oltre 2 anni", f"{mono.definiti_oltre_2_anni.sum() / mono.definiti_2025.sum():.0%}",
        "dei definiti", "Fatto", f"Mezzogiorno {mono[mono.ripartizione.isin(MEZZOGIORNO)].definiti_oltre_2_anni.sum() / mono[mono.ripartizione.isin(MEZZOGIORNO)].definiti_2025.sum():.0%}, "
        f"Centro-Nord {mono[~mono.ripartizione.isin(MEZZOGIORNO)].definiti_oltre_2_anni.sum() / mono[~mono.ripartizione.isin(MEZZOGIORNO)].definiti_2025.sum():.0%}")
    cap = pn[(pn.ufficio == "Corte di Appello") & (pn.definiti_2025 > 0)].dropna(subset=["durata_media_gg"])
    ind("Corte d'appello penale 2025: più veloce / più lenta", f"{cap.durata_media_gg.iloc[0]:.0f} ({cap.sede.iloc[0]}) / "
        f"{cap.durata_media_gg.iloc[-1]:.0f} ({cap.sede.iloc[-1]})", "giorni", "Fatto", "sezione ordinaria")
    cmz = cap.ripartizione.isin(MEZZOGIORNO)
    ind("Appello penale 2025: processi definiti dopo oltre 2 anni (termine Pinto per l'appello)",
        f"{cap.definiti_oltre_2_anni.sum() / cap.definiti_2025.sum():.0%}", "dei definiti", "Fatto",
        f"oltre 3 anni {cap.definiti_oltre_3_anni.sum() / cap.definiti_2025.sum():.0%}; Mezzogiorno "
        f"{cap[cmz].definiti_oltre_2_anni.sum() / cap[cmz].definiti_2025.sum():.0%}, Centro-Nord "
        f"{cap[~cmz].definiti_oltre_2_anni.sum() / cap[~cmz].definiti_2025.sum():.0%}")

    # --- 4. Indennizzi Pinto pagati (OpenBDAP) ------------------------------------------------------
    log("== Indennizzi Pinto (OpenBDAP)")
    pacchetti = requests.get(URL_BDAP, timeout=120).json()["result"]["results"]
    caps = {("MINISTERO DELLA GIUSTIZIA", "1264"): "Giustizia 1264 - equa riparazione durata processi (giustizia ordinaria)",
            ("MINISTERO DELL'ECONOMIA E DELLE FINANZE", "1313"): "MEF 1313 - equa riparazione (giudizi amministrativi, contabili, tributari; CEDU)",
            ("MINISTERO DELL'ECONOMIA E DELLE FINANZE", "1312"): "MEF 1312 - errori giudiziari e ingiusta detenzione (non è lentezza)",
            ("MINISTERO DELLA GIUSTIZIA", "1263"): "Giustizia 1263 - convenzione Formez per smaltire l'arretrato Pinto"}
    V = ["Previsioni Definitive CP", "Totale CP", "Pagato CP", "Pagato RS", "RS al 31/12"]
    fr, urls = [], []
    for anno in range(2017, 2026):
        p = next((x for x in pacchetti if x["name"] == f"spd_rnd_spe_elb_cap_01_{anno}"), None)
        if p is None:
            continue
        url = next(r["url"] for r in p["resources"] if "datastore/dump" in (r.get("url") or "")).replace("http://", "https://")
        urls.append(url)
        d = pd.read_csv(io.BytesIO(get(url)), sep=";", dtype=str, encoding="latin-1")
        d.columns = [c.replace("�", "") for c in d.columns]
        d["chiave"] = list(zip(d.Amministrazione, d["Numero Capitolo di Spesa"]))
        d = d[d.chiave.isin(caps)]
        for c in V:
            d[c] = pd.to_numeric(d[c], errors="coerce")
        g = d.groupby("chiave")[V].sum().reset_index()
        g["anno"], g["capitolo"] = anno, g.chiave.map(caps)
        fr.append(g.drop(columns="chiave"))
    pi = pd.concat(fr)
    pi["pagato_totale"] = pi["Pagato CP"] + pi["Pagato RS"]
    pi = pi.rename(columns={"Previsioni Definitive CP": "stanziamento_definitivo", "Totale CP": "impegnato", "Pagato CP": "pagato_competenza",
                            "Pagato RS": "pagato_residui", "RS al 31/12": "residui_fine_anno"})
    num = ["stanziamento_definitivo", "impegnato", "pagato_competenza", "pagato_residui", "pagato_totale", "residui_fine_anno"]
    pi[num] = (pi[num] / 1e6).round(2)
    pi = pi[["anno", "capitolo"] + num].sort_values(["capitolo", "anno"])
    salva(pi, "07b_pinto_pagamenti", "OpenBDAP-RGS, Rendiconto Pubblicato Elaborabile Spese Capitolo 2017-2025", " ".join(urls),
          "milioni di euro; pagato totale = competenza + residui; cap. 1312 non riguarda la durata", area=AREA)
    g1264 = pi[pi.capitolo.str.startswith("Giustizia 1264")].set_index("anno").pagato_totale
    lent = pi[pi.capitolo.str.startswith(("Giustizia 1264", "MEF 1313"))].groupby("anno").pagato_totale.sum()
    ind("Indennizzi Pinto pagati dal Ministero della giustizia (cap. 1264) 2025", round(g1264.get(2025, float("nan")), 1), "milioni di euro",
        "Fatto", f"media 2017-2024: {g1264.loc[2017:2024].mean():.0f} mln/anno")
    ind("Indennizzi per lentezza pagati 2017-2025 (cap. 1264 + 1313)", round(lent.sum()), "milioni di euro", "Fatto",
        f"in media {lent.mean():.0f} mln/anno; 1313 include anche condanne CEDU")
    try:
        import pypdf
        tx = re.sub(r"\s+", " ", " ".join(pg.extract_text() or "" for pg in pypdf.PdfReader(io.BytesIO(get(URL_INTERR))).pages))
        m = re.search(r"liquidate ben ([\d.]+) istanze arretrate per complessivi ([\d,]+) milioni.*?correnti \S+ pari a ([\d,]+) milioni", tx)
        if m:
            ind("Pinto 2025 secondo il Ministro (risposta a interrogazione, 16/1/2026)", f"{m.group(2)} + {m.group(3)}", "milioni di euro", "Fatto",
                f"{m.group(1)} istanze arretrate + istanze correnti; riscontro del cap. 1264")
    except Exception as e:  # noqa: BLE001
        log(f"  PDF interrogazione non letto: {e}")

    sint = pd.DataFrame(righe_sintesi)
    salva(sint, "07b_sintesi_territori", FONTE_MG + "; OpenBDAP-RGS; Eurostat; elaborazione GovernAI",
          f"{URL_SICID} ; {URL_PNRR} ; {URL_PEN} ; {URL_BDAP} ; {URL_INTERR}",
          "indicatori di sintesi calcolati da questo script; tipo = Fatto (dato ufficiale o calcolo diretto) o Stima (con ipotesi)",
          area=AREA)
    log("Fatto.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
