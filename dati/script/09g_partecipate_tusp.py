"""Area 09 (PA): società partecipate che il Testo unico chiederebbe di chiudere o razionalizzare, e quante restano.

Metodo: dal censimento delle partecipazioni pubbliche del Ministero dell'economia (dati al 31/12/2023) si prendono le
società attive (società di capitali e consortili, escluse cooperative, consorzi, enti e fondazioni) e si applicano i
criteri dell'articolo 20, comma 2, del Testo unico sulle società a partecipazione pubblica (d.lgs. 175/2016):
- lettera b: società senza dipendenti o con più amministratori che dipendenti;
- lettera d: fatturato medio degli ultimi tre anni sotto 1 milione;
- lettera e: risultato negativo in almeno 4 dei 5 esercizi precedenti (la legge esclude le società che gestiscono
  servizi di interesse generale: il censimento non permette di separarle, quindi il dato è un tetto massimo).
Poi si conta quante sono ancora «mantenute» dalle amministrazioni nella revisione periodica, quanto perdono e quanto
ricevono dalle amministrazioni. Non è una prova di inutilità: la legge ammette eccezioni motivate.

Esecuzione: python 09g_partecipate_tusp.py   (dalla cartella dati/script)
Fonte: MEF, Dipartimento dell'economia, open data «Dati partecipazioni al 31/12/2023».
Scrive dati/serie/09g_partecipate_tusp.csv e lo registra in _registro_09g.csv.
"""
from __future__ import annotations

import io
import sys

import pandas as pd
import requests

from fonti import salva

URL = "https://www.de.mef.gov.it/modules/documenti_it/attivo_patrimonio/partecipazioni_2023/dati_partecipazioni_anno_2023.csv"
R = [f"Risultato d'esercizio {a}" for a in range(2019, 2024)]
F = ["Fatturato 2021", "Fatturato 2022", "Fatturato 2023"]
NUM = ["Totale oneri - Importo impegnato", "Partecipata Numero di addetti", "Nr. amministratori"] + R + F


def main() -> int:
    r = requests.get(URL, headers={"User-Agent": "Mozilla/5.0 (GovernAI ricerca)"}, timeout=600)
    r.raise_for_status()
    d = pd.read_csv(io.BytesIO(r.content), sep=";", dtype=str, encoding="latin-1")
    d.columns = [c.replace("�", "") for c in d.columns]
    for c in NUM:
        d[c] = pd.to_numeric(d[c].str.replace(".", "", regex=False).str.replace(",", ".", regex=False), errors="coerce")
    forma = d["Partecipata Forma Giuridica"].fillna("")
    d["societa"] = forma.str.contains("Societ") & ~forma.str.contains("cooperativa")
    co = d.groupby("Partecipata Codice Fiscale").agg(
        societa=("societa", "first"), stato=("Partecipata Stato Giuridico", "first"),
        addetti=("Partecipata Numero di addetti", "max"), amministratori=("Nr. amministratori", "max"),
        oneri=("Totale oneri - Importo impegnato", "sum"),
        mantenimento=("Esito della ricognizione", lambda s: (s == "MANTENIMENTO").any()),
        razionalizzazione=("Esito della ricognizione", lambda s: (s == "RAZIONALIZZAZIONE").any()),
        **{c: (c, "first") for c in R + F})
    s = co[co.societa & (co.stato == "Attiva")].copy()
    s["b"] = (s.addetti == 0) | (s.amministratori > s.addetti)
    s["d"] = s[F].mean(axis=1) < 1e6
    s["e"] = ((s[R] < 0).sum(axis=1) >= 4) & (s[R].notna().sum(axis=1) >= 5)
    s["criterio"] = s[["b", "d", "e"]].any(axis=1)
    perdite = lambda g: round(-g[R].clip(upper=0).sum(axis=1).sum() / 5 / 1e6, 1)

    def riga(nome: str, g: pd.DataFrame) -> dict:
        return {"gruppo": nome, "societa": len(g), "addetti": int(g.addetti.sum()), "amministratori": int(g.amministratori.sum()),
                "perdite_medie_annue_2019_2023_mln": perdite(g), "oneri_impegnati_dalle_pa_mln": round(g.oneri.sum() / 1e6, 1)}

    x = s[s.criterio]
    righe = [riga("Società partecipate attive", s),
             riga("Senza dipendenti o con più amministratori che dipendenti (art. 20, lett. b)", s[s.b]),
             riga("Fatturato medio sotto 1 milione (lett. d)", s[s.d]),
             riga("In perdita in 4 esercizi su 5 (lett. e, tetto massimo)", s[s.e]),
             riga("Almeno uno dei tre criteri", x),
             riga("Almeno un criterio e ancora mantenute da qualche amministrazione", x[x.mantenimento]),
             riga("Almeno un criterio, mantenute e senza piano di razionalizzazione", x[x.mantenimento & ~x.razionalizzazione])]
    out = pd.DataFrame(righe)
    salva(out, "09g_partecipate_tusp", "MEF, Dipartimento dell'economia, Dati partecipazioni al 31/12/2023", URL,
          "società attive; criteri dell'art. 20, c. 2, lett. b, d, e del d.lgs. 175/2016", area="09g")
    print(out.to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
