"""Prezzi dei carburanti: quanto costano, quanta parte sono tasse, confronto con l'Europa, differenze sul territorio.

  - Serie settimanale dal 2005 (Commissione europea, Weekly Oil Bulletin): prezzo alla pompa e prezzo senza tasse.
    L'accisa si ricava: prezzo / (1 + IVA) - prezzo senza tasse. Deve coincidere con l'aliquota di legge.
  - Medie regionali e autostradali del giorno (Ministero delle imprese, self service).
  - Prezzi di ogni distributore (Ministero delle imprese): quanto cambia il prezzo dentro la stessa provincia e
    quanto costa in più il servito. Le medie ricalcolate da qui devono tornare con quelle del Ministero.

Unità: euro al litro. Esecuzione: python 10h_carburanti.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
"""
from __future__ import annotations

import csv
import html
import io
import re
import time
from datetime import datetime, timedelta

import openpyxl
import pandas as pd

from fonti import _get, eurostat, salva

AREA = "10h"
PAGINA_UE = "https://energy.ec.europa.eu/data-and-analysis/weekly-oil-bulletin_en"
MIMIT = "https://www.mimit.gov.it"
PRODOTTI = {"benzina": "euro95", "gasolio": "diesel"}
REGIONI = {"Abruzzo": "AQ CH PE TE", "Basilicata": "MT PZ", "Bolzano": "BZ", "Calabria": "CS CZ KR RC VV",
           "Campania": "AV BN CE NA SA", "Emilia Romagna": "BO FC FE MO PC PR RA RE RN", "Friuli Venezia Giulia": "GO PN TS UD",
           "Lazio": "FR LT RI RM VT", "Liguria": "GE IM SP SV", "Lombardia": "BG BS CO CR LC LO MB MI MN PV SO VA",
           "Marche": "AN AP FM MC PU", "Molise": "CB IS", "Piemonte": "AL AT BI CN NO TO VB VC", "Puglia": "BA BR BT FG LE TA",
           "Sardegna": "CA NU OR SS SU CI VS OG OT", "Sicilia": "AG CL CT EN ME PA RG SR TP",
           "Toscana": "AR FI GR LI LU MS PI PO PT SI", "Trento": "TN", "Umbria": "PG TR", "Valle d'Aosta": "AO",
           "Veneto": "BL PD RO TV VE VI VR"}
REGIONE_DI = {p: r for r, pp in REGIONI.items() for p in pp.split()}


def scarica(url: str):
    """Il sito della Commissione limita le richieste ravvicinate (429): si riprova con calma."""
    for attesa in (0, 15, 40):
        time.sleep(attesa)
        try:
            return _get(url)
        except Exception as e:  # noqa: BLE001
            errore = e
    raise errore


def iva_italia(d: datetime) -> float:
    """IVA ordinaria: 20%, poi 21% dal 17/9/2011 (d.l. 138/2011) e 22% dall'1/10/2013 (d.l. 98/2011 e 76/2013)."""
    return 0.20 if d < datetime(2011, 9, 17) else 0.21 if d < datetime(2013, 10, 1) else 0.22


def bollettino_ue() -> tuple[pd.DataFrame, pd.DataFrame, str]:
    s = scarica(PAGINA_UE).text
    m = re.search(r'href="(/document/download/[^"]*Prices_History[^"]*\.xlsx)"', s)
    if not m:
        raise RuntimeError("Weekly Oil Bulletin: file storico non trovato nella pagina")
    url = "https://energy.ec.europa.eu" + html.unescape(m[1])
    time.sleep(5)
    w = openpyxl.load_workbook(io.BytesIO(scarica(url).content), read_only=True, data_only=True)

    def foglio(nome):
        righe = list(w[nome].iter_rows(values_only=True))
        return righe[0], {r[0]: r for r in righe[3:] if isinstance(r[0], datetime)}
    hc, con = foglio("Prices with taxes")
    hs, sen = foglio("Prices wo taxes")
    it, ue = [], []
    ultima = max(con)
    for nome, cod in PRODOTTI.items():
        def v(d, paese, tasse):
            h, t = (hc, con) if tasse else (hs, sen)
            c = f"{paese}_price_{'with' if tasse else 'wo'}_tax_{cod}"
            x = t[d][h.index(c)] if c in h and d in t else None
            return x / 1000 if isinstance(x, (int, float)) and x > 0 else None
        for d in sorted(con):
            p, n = v(d, "IT", True), v(d, "IT", False)
            if not p or not n:
                continue
            netto_iva = p / (1 + iva_italia(d))
            it.append({"data": d.date().isoformat(), "carburante": nome, "prezzo": round(p, 4), "prodotto": round(n, 4),
                       "accisa": round(netto_iva - n, 4), "iva": round(p - netto_iva, 4),
                       "ue_prezzo": v(d, "EU", True) and round(v(d, "EU", True), 4),
                       "ue_prodotto": v(d, "EU", False) and round(v(d, "EU", False), 4)})
        for c in hc:
            m = re.fullmatch(rf"(\w+)_price_with_tax_{cod}", str(c or ""))
            if m and v(ultima, m[1], True) and v(ultima, m[1], False):
                p, n = v(ultima, m[1], True), v(ultima, m[1], False)
                ue.append({"data": ultima.date().isoformat(), "paese": m[1], "carburante": nome, "prezzo": round(p, 4),
                           "prodotto": round(n, 4), "tasse": round(p - n, 4)})
    it, ue = pd.DataFrame(it), pd.DataFrame(ue)
    assert ue[~ue.paese.isin(["EU", "EUR"])].paese.nunique() >= 25, "troppi paesi mancanti"
    ult = it.groupby("carburante").tail(1)
    assert ult.accisa.between(0.30, 0.80).all(), f"accisa ricavata non plausibile: {ult.accisa.tolist()}"
    return it, ue, url


def medie_ministero(pagina: str) -> tuple[list[dict], str]:
    url = f"{MIMIT}/it/prezzo-medio-carburanti/{pagina}"
    s = _get(url).text
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style).*?</\1>", "", s, flags=re.S))))
    g = re.search(r"Aggiornamento (\d{2})-(\d{2})-(\d{4})", t)
    if not g:
        raise RuntimeError(f"Ministero, {pagina}: data di aggiornamento non trovata")
    giorno = f"{g[3]}-{g[2]}-{g[1]}"
    t = t[t.index("PREZZO MEDIO") - 120:]
    nomi = "|".join(re.escape(r) for r in REGIONI) if pagina == "regioni" else "TIPOLOGIA"
    out, dove = [], "Autostrade"
    for m in re.finditer(rf"({nomi})(?= TIPOLOGIA)|(Gasolio|Benzina) SELF ([\d.,]+)", t):
        if m[1]:
            dove = m[1]
        elif m[2]:
            out.append({"data": giorno, "dove": dove, "carburante": m[2].lower(), "prezzo_self": float(m[3].replace(",", "."))})
    return out, url


def distributori() -> tuple[pd.DataFrame, pd.DataFrame, str]:
    def leggi(nome):
        url = f"{MIMIT}/images/exportCSV/{nome}.csv"
        testo = scarica(url).content.decode("utf-8", "replace").split("\n", 1)[1]  # la prima riga è la data di estrazione
        # keep_default_na: la sigla NA è Napoli, non un dato mancante
        return pd.read_csv(io.StringIO(testo), sep="|", quoting=csv.QUOTE_NONE, on_bad_lines="skip", keep_default_na=False, dtype=str), url
    p, url = leggi("prezzo_alle_8")
    a, _ = leggi("anagrafica_impianti_attivi")
    p["prezzo"] = pd.to_numeric(p.prezzo, errors="coerce")
    p["quando"] = pd.to_datetime(p.dtComu.str.strip(), format="%d/%m/%Y %H:%M:%S", errors="coerce")
    giorno = p.quando.max()
    # i gestori devono comunicare almeno ogni 8 giorni: i prezzi più vecchi non sono affidabili
    p = p[(p.quando >= giorno - timedelta(days=8)) & p.descCarburante.isin(["Benzina", "Gasolio"])]
    m = p.merge(a[["idImpianto", "Tipo Impianto", "Provincia"]], on="idImpianto")
    m = m.drop_duplicates(["idImpianto", "descCarburante", "isSelf"])
    m["carburante"] = m.descCarburante.str.lower()
    m["regione"] = m.Provincia.str.strip().map(REGIONE_DI)
    # errori di battitura evidenti: fuori dal 25% attorno alla mediana
    med = m.groupby(["carburante", "isSelf"]).prezzo.transform("median")
    m = m[(m.prezzo / med).between(0.75, 1.25)]
    strada = m[m["Tipo Impianto"] == "Stradale"]
    self_ = strada[strada.isSelf == "1"].dropna(subset=["regione"])
    prov = self_.groupby(["regione", "Provincia", "carburante"]).prezzo.agg(
        distributori="count", medio="mean", basso=lambda x: x.quantile(.1), mediano="median", alto=lambda x: x.quantile(.9)).round(4).reset_index()
    prov.insert(0, "data", giorno.date().isoformat())
    prov = prov.rename(columns={"Provincia": "provincia"})
    coppie = strada.pivot_table(index=["idImpianto", "carburante"], columns="isSelf", values="prezzo").dropna()
    serv = (coppie["0"] - coppie["1"]).groupby("carburante").agg(impianti="count", mediana="median").round(4).reset_index()
    serv.insert(0, "data", giorno.date().isoformat())
    reg = self_.groupby(["regione", "carburante"]).prezzo.mean()
    return prov, serv, url, reg


def prezzi_consumo() -> pd.DataFrame:
    d = eurostat("prc_hicp_minr", since="2005-01", geo="IT", coicop18="TOTAL", unit="I25")
    return d


def main() -> int:
    it, ue, url_ue = bollettino_ue()
    salva(it, "10h_carburanti_settimane", "Commissione europea, Weekly Oil Bulletin", url_ue,
          "euro al litro, rilevazione del lunedì; accisa ricavata da prezzo, IVA e prezzo senza tasse", area=AREA)
    salva(ue, "10h_carburanti_europa", "Commissione europea, Weekly Oil Bulletin", url_ue,
          "euro al litro, ultima settimana; EU = media dei 27 paesi pesata sui consumi", area=AREA)

    reg, url_reg = medie_ministero("regioni")
    aut, _ = medie_ministero("autostrade")
    r = pd.DataFrame(reg + aut).drop_duplicates(["dove", "carburante"])
    assert len(r) == 2 * (len(REGIONI) + 1), f"Ministero: {len(r)} medie invece di {2 * (len(REGIONI) + 1)}"
    prov, serv, url_d, nostre = distributori()
    r["ricalcolato"] = [round(nostre.get((d, c), float("nan")), 4) for d, c in zip(r.dove, r.carburante)]
    scarto = (r.ricalcolato - r.prezzo_self).abs().max()
    print(f"scarto massimo tra le medie del Ministero e il nostro ricalcolo: {scarto:.3f} euro")
    assert scarto < 0.03, "le medie ricalcolate dai distributori non tornano con quelle del Ministero"
    salva(r, "10h_carburanti_regioni", "Ministero delle imprese, prezzi medi dei carburanti", url_reg,
          "euro al litro, self service, strade; «Autostrade» = rete autostradale", area=AREA)
    salva(prov, "10h_carburanti_province", "Ministero delle imprese, prezzi dei singoli distributori", url_d,
          "euro al litro, self service, strade non autostradali; basso e alto = 10% meno caro e 10% più caro", area=AREA)
    salva(serv, "10h_carburanti_servito", "Ministero delle imprese, prezzi dei singoli distributori", url_d,
          "quanto costa in più il servito nello stesso distributore, euro al litro, mediana", area=AREA)

    p = prezzi_consumo()
    salva(p, "10h_prezzi_consumo_mensili", "Eurostat, prc_hicp_minr", p.attrs["url"], "indice armonizzato dei prezzi al consumo, Italia", area=AREA)
    print(it.groupby("carburante").tail(1).to_string(index=False), p.tail(2).to_string(index=False), sep="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
