"""Bonus per i lavori in casa: percentuali per anno e costo stimato per lo Stato della proroga al 2027 (legge di bilancio 2027, comma 19).

Fonti: Agenzia delle entrate, guida «Ristrutturazioni edilizie», febbraio 2026 (regole già scritte prima della legge di bilancio 2027);
Camera, Servizio Bilancio, verifica delle quantificazioni sull'A.C. 3174 (tabelle della relazione tecnica, proposta di ottobre 2026);
Dipartimento delle finanze, analisi dei dati IRPEF 2024. La somma delle tabelle si confronta con i totali scritti nel testo.
"""
import re
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd
import requests

from fonti import salva

AREA = "10l"
GUIDA = "https://www.agenziaentrate.gov.it/portale/documents/d/guest/ristrutturazioni_edilizie_le_agevolazioni_fiscali-1"
VERIFICA = "https://documenti.camera.it/leg19/dossier/pdf/VQ3174_1.pdf"
IRPEF = "https://www1.finanze.gov.it/finanze/analisi_stat/public/v_4_0_0/contenuti/analisi_dati_2024_irpef.pdf"
SINTESI = "https://documenti.camera.it/leg19/dossier/pdf/ID0016i.pdf"
MISURE = {"antisismiche": "sismabonus", "efficienza energetica": "ecobonus", "recupero edilizio": "bonus ristrutturazioni", "di mobili": "bonus mobili"}


def testo(url: str) -> str:
    r = requests.get(url, timeout=90, headers={"User-Agent": "Mozilla/5.0"})
    r.raise_for_status()
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "x.pdf"
        f.write_bytes(r.content)
        b = subprocess.run(["pdftotext", "-layout", "-enc", "UTF-8", str(f), "-"], capture_output=True, check=True).stdout
    return re.sub(r"\s+", " ", b.decode("utf-8", "replace"))


def serve(t: str, *frasi: str) -> None:
    """Le frasi su cui si basa la serie devono esserci ancora: se la fonte cambia, lo script si ferma."""
    for f in frasi:
        assert re.search(f, t), f"frase non trovata nella fonte: {f}"


def costo(t: str) -> pd.DataFrame:
    """Effetto sui conti dello Stato, anno per anno: con il meno è un costo. «Totale» comprende le tasse in più che arrivano dai lavori aggiuntivi."""
    t, righe = t.replace("\u2011", "-"), []
    for chiave, nome in MISURE.items():
        inizio = re.search(r"Detrazione per (?:gli interventi|l.acquisto)[^(]{0,60}" + chiave + r" \(articolo 360-", t).start()
        for voce, riga in (("minori_tasse_mln", "IRPEF"), ("effetto_totale_mln", "Totale")):
            n = re.search(riga + r" ((?:-?[\d.]+(?:,\d+)? ){12}-?[\d.,]+)", t[inizio:inizio + 1300])[1].split()
            righe += [{"misura": nome, "anno": 2027 + i, "voce": voce, "valore": float(x.replace(".", "").replace(",", "."))} for i, x in enumerate(n)]
    return pd.DataFrame(righe).pivot(index=["misura", "anno"], columns="voce", values="valore").reset_index()


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as p:
        guida, ver, irpef, sint = p.map(testo, [GUIDA, VERIFICA, IRPEF, SINTESI])
    serve(guida, r"dal 2028 al 2033: detrazione del 30%, con limite mass?ino di spesa agevolabile di 48\.000", r"dal 2034: detrazione del 36%")
    serve(sint, r"36 per cento \(in luogo del 30 per cento a regime\), elevata al 50 per cento per gli interventi sull.abitazione principale")
    serve(irpef, r"79,7 miliardi", r"recupero del patrimonio edilizio \(12,5%\)", r"32,8 miliardi di euro")
    righe = [(a, 50, 50, 96000) for a in (2023, 2024)] + [(a, 50, 36, 96000) for a in (2025, 2026, 2027)] + [(a, 30, 30, 48000) for a in range(2028, 2034)] + [(2034, 36, 36, 48000)]
    salva(pd.DataFrame(righe, columns=["anno", "abitazione_principale_pct", "altre_case_pct", "spesa_massima_euro"]), "10l_bonus_casa_percentuali",
          fonte="Agenzia delle entrate, guida ristrutturazioni (febbraio 2026); per il 2027 legge di bilancio 2027, comma 19", url=GUIDA, area=AREA,
          nota="Bonus ristrutturazioni. Senza la legge di bilancio 2027 il 2027 era 36 e 30. Dal 2028 valgono le regole scritte finora")
    c = costo(ver)
    tot = c.groupby("misura")[["minori_tasse_mln", "effetto_totale_mln"]].sum().round(1)
    print(tot, tot.sum(), sep="\n")
    # i totali devono essere quelli scritti nel testo della relazione
    assert "4.678,7 milioni" in ver and "290,1 milioni" in ver
    assert abs(tot["effetto_totale_mln"]["bonus ristrutturazioni"] + 4678.7) < 1 and abs(tot["effetto_totale_mln"]["sismabonus"] + 290.1) < 1
    salva(c, "10l_bonus_casa_costo", fonte="Camera, Servizio Bilancio, verifica delle quantificazioni sull'A.C. 3174, relazione tecnica", url=VERIFICA, area=AREA,
          nota="Milioni di euro, con il meno è un costo. Vale per la sola proroga al 2027. Stima sulla proposta di ottobre 2026")
