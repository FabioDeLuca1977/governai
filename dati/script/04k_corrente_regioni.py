"""Interruzioni della corrente 2024: media per regione e per area, calcolata dalle tre tabelle ARERA (alta, media, bassa concentrazione)."""
import re

import pandas as pd
import pdfplumber

from fonti import salva, scarica

AREA = "04k"
BASE = "https://www.arera.it/fileadmin/allegati/dati/ele/Ambiti_territoriali_in_{}_Concentrazione_2024.pdf"
PAGINA = "https://www.arera.it/dati-e-statistiche/dettaglio/prestazioni-delle-imprese-distributrici-continuita-del-servizio-23"
AREE = {"Nord": "Trentino-Alto Adige|Friuli-Venezia|Emilia-Romagna|Valle d'Aosta|Veneto|Piemonte|Lombardia|Liguria",
        "Centro": "Toscana|Lazio|Umbria|Marche", "Sud e Isole": "Basilicata|Puglia|Sardegna|Calabria|Campania|Sicilia|Abruzzo|Molise"}


def main() -> None:
    righe = []
    for c in ("Alta", "Media", "Bassa"):
        with pdfplumber.open(scarica(BASE.format(c), f"{AREA}_arera_{c.lower()}.pdf")) as pdf:
            testo = pdf.pages[0].extract_text()
        for riga in testo.split("\n"):
            m = re.match(rf"\d+ .*?({'|'.join(AREE.values())})(?: Giulia)? ([\d.]+) ([\d,]+) ", riga)
            if m:
                righe.append((m[1], int(m[2].replace(".", "")), float(m[3].replace(",", "."))))
    d = pd.DataFrame(righe, columns=["regione", "utenti", "minuti"])
    assert d.regione.nunique() == 20 and d.utenti.sum() > 30e6, "ARERA: regioni o utenti mancanti"
    d["area"] = d.regione.map(lambda r: next(a for a, x in AREE.items() if r in x.split("|")))
    d["peso"] = d.utenti * d.minuti
    out = []
    for livello in ("area", "regione"):
        g = d.groupby(livello)[["utenti", "peso"]].sum()
        out += [{"livello": livello, "nome": n.replace("Friuli-Venezia", "Friuli-Venezia Giulia"), "utenti": int(r.utenti), "minuti_senza_corrente": round(r.peso / r.utenti, 1)} for n, r in g.iterrows()]
    salva(pd.DataFrame(out), f"{AREA}_corrente_interrotta_2024", "ARERA, continuità del servizio elettrico 2024", PAGINA,
          "minuti medi per utente, nostra media pesata sugli utenti; solo interruzioni lunghe senza preavviso, esclusi eventi eccezionali e cause di terzi", AREA)
    print(pd.DataFrame(out).head(5))


if __name__ == "__main__":
    main()
