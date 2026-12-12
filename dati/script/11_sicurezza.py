"""Reati e sicurezza: quanti reati ci sono, se aumentano, confronto con l'Europa, quanto ci sentiamo sicuri.

Regole per non sbagliare (valgono anche per la pagina del sito):
  - i reati DENUNCIATI non sono quelli commessi: se più vittime denunciano, il numero sale senza più reati.
    Per furti in casa, borseggi e rapine si usano perciò le stime Istat (BES), corrette per chi non denuncia;
  - tra paesi si confrontano bene solo gli omicidi: gli altri reati dipendono da leggi, definizioni e denunce;
  - nel 2014 cambia la classificazione di rapine e lesioni gravi: gli anni prima non si confrontano e si tolgono;
  - omicidi per provincia o di pochi casi l'anno: oscillano per caso, non si fanno classifiche.

Fonti: Eurostat (crim_off_cat, crim_gen_reg, crim_hom_soff, crim_hom_vrel, crim_gen), Istat (appendice BES, indagine
sulla sicurezza dei cittadini).
Esecuzione: python 11_sicurezza.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
"""
from __future__ import annotations

import io
import re
import zipfile

import openpyxl
import pandas as pd
from pypdf import PdfReader

from fonti import _get, eurostat, salva

AREA = "11"
PAGINA_BES = ("https://www.istat.it/statistiche-per-temi/focus/benessere-e-sostenibilita/"
              "la-misurazione-del-benessere-bes/gli-indicatori-del-bes/")
REPORT_VITTIME = ("https://www.istat.it/wp-content/uploads/2025/06/"
                  "Report_REATI-CONTRO-LA-PERSONA-E-LA-PROPRIETA_VITTIME-ED-EVENTI.pdf")
BES = {"07SIC001": "omicidi", "07SIC002": "furti_abitazione", "07SIC003": "borseggi", "07SIC004": "rapine",
       "07SIC005": "violenza_fisica_donne", "07SIC006": "violenza_sessuale_donne", "07SIC007": "violenza_coppia_donne",
       "07SIC020": "si_sente_sicuro_al_buio", "07SIC022": "zona_a_rischio"}
REATI = {"ICCS0101": "omicidi", "ICCS0301": "violenza_sessuale", "ICCS0401": "rapine", "ICCS0502": "furti",
         "ICCS05012": "furti_abitazione", "ICCS05021": "furti_veicoli", "ICCS0601": "droga", "ICCS0701": "truffe"}
# rapine: nel 2014 il numero scende di un terzo per la nuova classificazione, non per meno reati
PRIMO_ANNO = {"rapine": 2014}
DENUNCE = {"Scippi": "scippi", "Borseggi": "borseggi", "Rapine": "rapine", "Aggressioni": "aggressioni",
           "Truffe su internet al momento di acquisti": "truffe negli acquisti online",
           "Furti all'interno della abitazione principale": "furti in casa", "Furti di automobile o camion": "furti di auto o camion"}


def bes() -> tuple[pd.DataFrame, str]:
    """Appendice statistica del BES più recente (il nome del file cambia a ogni edizione)."""
    pagina = _get(PAGINA_BES).text
    zips = sorted({z for z in re.findall(r'https://www\.istat\.it/wp-content/uploads/\d{4}/\d{2}/[^"\s]+\.zip', pagina)},
                  key=lambda u: re.search(r"/(\d{4}/\d{2})/", u)[1], reverse=True)
    for url in zips[:4]:
        z = zipfile.ZipFile(io.BytesIO(_get(url, timeout=120).content))
        nome = next((n for n in z.namelist() if "regione_sesso" in n.lower() and n.endswith(".xlsx")), None)
        if nome:
            break
    else:
        raise RuntimeError("BES: appendice con gli indicatori per regione non trovata")
    righe = list(openpyxl.load_workbook(io.BytesIO(z.read(nome)), read_only=True, data_only=True).worksheets[0].iter_rows(values_only=True))
    h = list(righe[0])
    i = {c: h.index(c) for c in ("CODICE", "SESSO", "TERRITORIO", "UNITA_MISURA")}
    out = []
    for r in righe[1:]:
        if r[i["CODICE"]] not in BES:
            continue
        for k, anno in enumerate(h):
            if isinstance(anno, int) or (isinstance(anno, str) and anno.isdigit()):
                try:
                    v = float(str(r[k]).replace(",", "."))
                except ValueError:
                    continue
                out.append({"indicatore": BES[r[i["CODICE"]]], "territorio": r[i["TERRITORIO"]], "sesso": r[i["SESSO"]],
                            "anno": int(anno), "valore": v, "unita": r[i["UNITA_MISURA"]]})
    d = pd.DataFrame(out)
    it = d[(d.territorio == "Italia") & (d.sesso == "Totale")]
    assert set(it.indicatore) == set(BES.values()), f"BES: indicatori mancanti {set(BES.values()) - set(it.indicatore)}"
    return d, url


def quota_denunce() -> pd.DataFrame:
    testo = "\n".join(p.extract_text() or "" for p in PdfReader(io.BytesIO(_get(REPORT_VITTIME).content)).pages[:3])
    out = []
    for riga, nome in DENUNCE.items():
        m = re.search(rf"^{re.escape(riga)}\s+([\d.]+)(?:\(\w\))?\s+(\d+,\d)(?:\(\w\))?\s+(\d+,\d+)\s+(\d+,\d)", testo.replace("’", "'"), re.M)
        if not m:
            raise RuntimeError(f"Istat, vittime: riga «{riga}» non trovata nella tabella")
        out.append({"reato": nome, "periodo": "2022-2023", "denunciati_pct": float(m[4].replace(",", "."))})
    return pd.DataFrame(out)


def main() -> int:
    b, url_bes = bes()
    salva(b, "11_sicurezza_bes", "Istat, indicatori del Benessere equo e sostenibile (BES)", url_bes,
          "furti in casa, borseggi e rapine corretti per chi non denuncia; nuovo fattore di correzione dal 2019; ultimo anno provvisorio", area=AREA)

    e = eurostat("crim_off_cat", iccs=list(REATI), unit=["NR", "P_HTHAB"], since="2008")
    e["reato"], e["anno"] = e.iccs.map(REATI), e.time.astype(int)
    e = e[e.anno >= e.reato.map(PRIMO_ANNO).fillna(0)]
    salva(e[e.geo == "IT"][["reato", "anno", "unit", "valore", "flag"]], "11_reati_denunciati_it", "Eurostat, crim_off_cat", e.attrs.get("url", "https://ec.europa.eu/eurostat/databrowser/view/crim_off_cat/default/table"),
          "reati registrati dalla polizia; NR = numero, P_HTHAB = ogni 100.000 abitanti", area=AREA)
    r = e[(e.unit == "P_HTHAB") & (e.anno >= 2019)]
    salva(r[["reato", "geo", "anno", "valore", "flag"]], "11_reati_europa", "Eurostat, crim_off_cat", "https://ec.europa.eu/eurostat/databrowser/view/crim_off_cat/default/table",
          "reati registrati ogni 100.000 abitanti; confrontabili bene solo gli omicidi", area=AREA)

    v = eurostat("crim_hom_soff", geo="IT", unit="NR", iccs="ICCS0101", leg_stat="PER_VICT")
    c = eurostat("crim_hom_vrel", geo="IT", unit="NR")
    c["leg_stat"] = c.pers_cat
    vit = pd.concat([v, c])[["leg_stat", "sex", "time", "valore"]].rename(columns={"leg_stat": "voce", "sex": "sesso", "time": "anno"})
    vit["voce"] = vit.voce.map({"PER_VICT": "vittime", "IPTN_FAM": "da partner o familiare", "IPTN": "da partner", "FAM": "da familiare"})
    salva(vit, "11_omicidi_vittime_it", "Eurostat, crim_hom_soff e crim_hom_vrel", "https://ec.europa.eu/eurostat/databrowser/view/crim_hom_vrel/default/table",
          "vittime di omicidio volontario in Italia, per sesso e legame con l'autore", area=AREA)

    prima = eurostat("crim_gen", geo="IT", iccs="ICCS0101", unit="NR")
    lunga = pd.concat([prima[["time", "valore"]], e[(e.geo == "IT") & (e.reato == "omicidi") & (e.unit == "NR")][["time", "valore"]]])
    lunga = lunga.rename(columns={"time": "anno"}).drop_duplicates("anno").sort_values("anno")
    salva(lunga, "11_omicidi_dal_1993_it", "Eurostat, crim_gen (fino al 2007) e crim_off_cat (dal 2008)", "https://ec.europa.eu/eurostat/databrowser/view/crim_gen/default/table",
          "omicidi volontari in Italia, numero", area=AREA)

    url_p = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/crim_gen_reg?unit=P_HTHAB&iccs=ICCS0502&iccs=ICCS05012&iccs=ICCS0401&sinceTimePeriod=2019"
    j = _get(url_p).json()
    nomi = j["dimension"]["geo"]["category"]["label"]
    p = eurostat("crim_gen_reg", unit="P_HTHAB", iccs=["ICCS0502", "ICCS05012", "ICCS0401"], since="2019")
    p = p[p.geo.str.fullmatch(r"IT[C-I]\w\w")]
    p = p.assign(reato=p.iccs.map(REATI), provincia=p.geo.map(nomi), anno=p.time)[["geo", "provincia", "reato", "anno", "valore"]]
    # gli anni appena usciti possono coprire solo una parte delle regioni: si tengono solo gli anni quasi completi
    completi = p.groupby("anno").provincia.nunique()
    p = p[p.anno.isin(completi[completi >= 100].index)]
    assert not p.empty, "nessun anno con tutte le province"
    salva(p, "11_reati_province", "Eurostat, crim_gen_reg", url_p, "reati denunciati ogni 100.000 residenti", area=AREA)

    q = quota_denunce()
    salva(q, "11_quota_denunce", "Istat, Reati contro la persona e la proprietà: vittime ed eventi", REPORT_VITTIME,
          "percentuale di vittime che ha denunciato, reati riusciti e tentati", area=AREA)

    # controllo: la serie del Ministero (BES) e quella Eurostat devono raccontare la stessa storia
    a = b[(b.indicatore == "omicidi") & (b.territorio == "Italia") & (b.sesso == "Totale")].set_index("anno").valore
    u = e[(e.geo == "IT") & (e.reato == "omicidi") & (e.unit == "P_HTHAB")].set_index("anno").valore
    scarto = (a - u).abs().dropna().max()
    print(f"omicidi, scarto massimo tra Istat ed Eurostat: {scarto:.3f} ogni 100.000 abitanti")
    assert scarto < 0.08, "omicidi: Istat ed Eurostat non tornano"
    print(q.to_string(index=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
