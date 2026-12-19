"""Area 04 (infrastrutture): treni, Ponte sullo Stretto e controllo dei ponti, con fonti di chi governa e di chi controlla.

Ogni argomento della politica deve poggiare su dati scaricati. Qui cinque blocchi:
1. Investimenti e manutenzione di ferrovie e strade, Italia contro Francia, Germania e Spagna
   (OCSE-ITF, Transport infrastructure investment and maintenance; ente internazionale, ma i numeri li comunica
   ogni governo). L'Italia ha una rottura di serie nel 2023 (stato «B»): non si confronta il 2023 con gli anni prima.
2. Passeggeri del treno, miliardi di passeggeri-km, Italia, Francia, Germania, Spagna (Eurostat rail_pa_total).
3. Puntualità dei treni dell'anno passato (RFI, gestore della rete del gruppo FS, cioè controllato dallo Stato), con
   le due misure che RFI pubblica: «Puntualità RFI», che conta solo i ritardi causati dal gestore dei binari, e «Nessuna
   esclusione», che conta tutti i treni. La distanza tra le due è il primo controllo incrociato. Il PDF dell'anno è
   conservato in dati/raw con l'anno nel nome, perché RFI tiene in linea solo l'ultimo.
4. Ponte sullo Stretto: come il decreto-legge 11 marzo 2026, n. 32 (art. 1, commi 8 e 17) sposta negli anni
   l'autorizzazione di spesa della legge 213/2023, art. 1, comma 272. Testo letto da Normattiva (fonte: Parlamento),
   da confrontare con la Ragioneria (OpenBDAP, MIT capitolo 7190) quando il catalogo torna in linea.
5. Cifre trascritte con fonte e pagina (04h_cifre_trascritte): costo del Ponte (CIPESS), esito della Corte dei conti,
   ponti e viadotti contati da ANSFISA (autorità indipendente), assenza di una banca dati unica (ANSFISA).
   Ogni cifra ha la colonna «chi_la_produce»: governo, indipendente o internazionale.

Fonti non raggiungibili l'8 dicembre 2026 e da riprovare: catalogo OpenBDAP (manutenzione), AINOP e dati.mit.gov.it
(errore 503), dettaglio dei progetti OpenCUP. Nota delle fonti: benchmark/infrastrutture_fonti.md.

Esecuzione: PYTHONIOENCODING=utf-8 python 04h_ferrovie_ponti_opere.py   (dalla cartella dati/script)
"""
from __future__ import annotations

import html
import io
import re
from datetime import date
from urllib.parse import urljoin

import pandas as pd
import pdfplumber

from fonti import RAW, _get, eurostat, salva, scarica

AREA = "04h"
PAESI = {"ITA": "Italia", "FRA": "Francia", "DEU": "Germania", "ESP": "Spagna",
         "IT": "Italia", "FR": "Francia", "DE": "Germania", "ES": "Spagna"}
URL_ITF = ("https://sdmx.oecd.org/public/rest/data/OECD.ITF,DSD_INFRINV@DF_INFRINV,/ITA+FRA+DEU+ESP....."
           "?startPeriod=2010&format=csvfilewithlabels")
URL_RFI = ("https://www.rfi.it/it/chi-siamo/visione--missione-e-valori/Le-vostre-esigenze-al-centro/"
           "Qualita-e-puntualita-dei-servizi-alle-IF.html")
URL_DL32 = "https://www.normattiva.it/eli/id/2026/03/11/26G00049/CONSOLIDATED/"
URL_CIPESS = "https://programmazioneeconomica.gov.it/media/3eel5sg1/esito-cipess-6-agosto-2025.pdf"
URL_CDC = "https://www.giureta.unipa.it/Corte_Conti_delibera_19_2025_SCCLEG.pdf"
URL_ANSFISA = "https://www.camera.it/temiap/2026/02/04/OCD177-8791.pdf"
URL_CDS = ("https://mit.gov.it/nfsmitgov/files/media/conferenza-servizio/2024-12/"
           "Allegato_3_Verbale_CDS_16.04.2024_condiviso-signed.pdf")


def investimenti() -> None:
    f = scarica(URL_ITF, "04h_itf_investimenti.csv")
    d = pd.read_csv(f)
    d = d[(d.PRICE_BASE == "V") & (d.UNIT_MEASURE == "EUR") & d.MEASURE.isin(["INV", "MNT"])
          & d.TRANSPORT_MODE.isin(["RAIL", "ROAD"]) & d.OBS_VALUE.notna()]
    out = pd.DataFrame({
        "paese": d.REF_AREA.map(PAESI), "anno": d.TIME_PERIOD.astype(int),
        "modo": d.TRANSPORT_MODE.map({"RAIL": "ferrovia", "ROAD": "strada"}),
        "spesa": d.MEASURE.map({"INV": "investimento", "MNT": "manutenzione"}),
        "milioni_euro": (d.OBS_VALUE / 1e6).round(0),
        "stato": d.OBS_STATUS.map({"B": "rottura di serie", "P": "provvisorio"}).fillna(""),
    }).sort_values(["paese", "modo", "spesa", "anno"])
    salva(out, f"{AREA}_investimenti_trasporti_ue", "OCSE-ITF, Transport infrastructure investment and maintenance",
          URL_ITF, "euro correnti; manutenzione disponibile solo per Italia e Francia; Italia 2023 con rottura di "
          "serie: non confrontarlo con gli anni prima; dati comunicati dai governi", AREA)
    it = out[out.paese == "Italia"].pivot_table(index="anno", columns=["modo", "spesa"], values="milioni_euro")
    it.columns = [f"{m}_{s}" for m, s in it.columns]
    it = it.reset_index()
    if {"ferrovia_investimento", "strada_investimento"} <= set(it.columns):
        it["quota_ferrovia_su_investimenti_pct"] = (100 * it.ferrovia_investimento
                                                    / (it.ferrovia_investimento + it.strada_investimento)).round(1)
    salva(it, f"{AREA}_investimenti_ferrovia_strada_it", "OCSE-ITF, Transport infrastructure investment and maintenance",
          URL_ITF, "Italia, milioni di euro correnti; il 2023 è una rottura di serie", AREA)


def passeggeri() -> None:
    d = eurostat("rail_pa_total", geo=["IT", "FR", "DE", "ES"], unit="MIO_PKM")
    out = pd.DataFrame({"paese": d.geo.map(PAESI), "anno": d.time.astype(int),
                        "miliardi_passeggeri_km": (d.valore / 1000).round(2), "flag": d.flag}).sort_values(["paese", "anno"])
    out.attrs.update(d.attrs)
    salva(out, f"{AREA}_passeggeri_treno_ue", "Eurostat, rail_pa_total", d.attrs["url"],
          "passeggeri-km in treno; 2020-2021 segnati dalla pandemia", AREA)


def _numeri(riga: str) -> list[float]:
    return [float(x.replace(",", ".")) for x in re.findall(r"\d+,\d+", riga)]


def puntualita() -> None:
    pagina = _get(URL_RFI).text
    link = [html.unescape(h) for h in re.findall(r'href="([^"]+\.pdf)"', pagina) if re.search(r"_IFN\.pdf$", h)]
    if not link:
        raise SystemExit("RFI: nessun PDF di puntualità per l'intera rete nella pagina")
    url = urljoin(URL_RFI, link[0]).replace(" ", "%20")
    anno = int(re.search(r"consuntivo%20(\d{4})", url).group(1))
    f = scarica(url, f"04h_rfi_puntualita_{anno}.pdf")
    with pdfplumber.open(f) as p:
        pag = [(pg.extract_text() or "") for pg in p.pages]
    # le pagine si riconoscono dal titolo, non dalla posizione (la prima è la copertina)
    pne = next((x for x in pag if re.search(r"Puntualit\S* Nessuna Esclusione", x) and "CONSUNTIVO" in x), "")
    prf = next((x for x in pag if re.search(r"Puntualit\S* RFI", x) and re.search(r"OBJ ?\d{4}", x)), "")
    misure = {"nessuna_esclusione": pne, "puntualita_rfi": prf}
    cat = {"MERCATO": "treni a mercato (non solo alta velocità)", "SERVIZIO": "servizio universale (Intercity)",
           "REGIONALE": "regionali", "MERCI": "merci"}
    righe = []
    for misura, testo in misure.items():
        linee = testo.splitlines()
        for i, l in enumerate(linee):
            k = next((c for c in cat if l.startswith(c)), None)
            if not k:
                continue
            n = _numeri(l)
            if k == "SERVIZIO" and len(n) < 12:  # la riga è spezzata in due: i numeri sono sulla riga dopo
                n = _numeri(linee[i + 1]) if i + 1 < len(linee) else n
            if len(n) >= 13:
                annuo = n[12] if misura == "nessuna_esclusione" else n[13]
                obiettivo = None if misura == "nessuna_esclusione" else n[12]
                righe.append({"anno": anno, "treni": cat[k], "misura": misura, "annuo_pct": annuo,
                              "obiettivo_pct": obiettivo, **{f"m{j + 1:02d}": x for j, x in enumerate(n[:12])}})
    out = pd.DataFrame(righe)
    if len(out) != 8:
        raise SystemExit(f"RFI: attese 8 righe (4 tipi di treno per 2 misure), trovate {len(out)}: controllare il PDF")
    salva(out, f"{AREA}_puntualita_rfi", "RFI (gruppo FS), Dati puntualità, consuntivo e obiettivi", url,
          "% di treni arrivati entro 5 minuti (merci entro 30); «puntualità RFI» conta solo i ritardi causati dal gestore dei binari, "
          "«nessuna esclusione» conta tutti i treni", AREA)
    w = out.pivot_table(index="treni", columns="misura", values="annuo_pct").reset_index()
    w["differenza_punti"] = (w.puntualita_rfi - w.nessuna_esclusione).round(1)
    w.insert(0, "anno", anno)
    salva(w, f"{AREA}_incrocio_puntualita", "RFI, stesso PDF, due misure", url,
          "controllo incrociato: quanto cambia la puntualità se si contano tutti i ritardi e non solo quelli del gestore dei binari; "
          "manca ancora una misura di un ente indipendente (ART pubblica solo un grafico per i contratti regionali)", AREA)


def ponte() -> None:
    f = scarica(URL_DL32, "04h_dl32_2026.html")
    t = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", f.read_text(encoding="utf-8", errors="ignore"))))
    num = lambda s: int(s.replace(".", ""))
    giu = re.search(r"quanto a ([\d.]+) milioni di euro per l'anno 2026, ([\d.]+) milioni di euro per l'anno 2027, "
                    r"([\d.]+) milioni di euro per l'anno 2028 e ([\d.]+) milioni di euro per l'anno 2029, mediante "
                    r"corrispondente riduzione dell'autorizzazione di spesa di cui all' ?articolo 1, comma 272", t)
    su = re.search(r"comma 272, della legge 30 dicembre 2023, n\. 213 ?,? (?:\(\()?[^.]{0,40}?incrementata di ([\d.]+) milioni "
                   r"di euro per l'anno 2030, ([\d.]+) milioni di euro per l'anno 2031, ([\d.]+) milioni di euro per "
                   r"l'anno 2032, ([\d.]+) milioni di euro per l'anno 2033 e ([\d.]+) milioni di euro per l'anno 2034", t)
    if not (giu and su):
        raise SystemExit("Normattiva: non trovo i commi del DL 32/2026 sul Ponte; il testo è cambiato, controllare")
    righe = [{"anno": a, "variazione_milioni": -num(v), "comma": "art. 1, comma 17, lettera a"}
             for a, v in zip(range(2026, 2030), giu.groups())]
    righe += [{"anno": a, "variazione_milioni": num(v), "comma": "art. 1, comma 8"}
              for a, v in zip(range(2030, 2035), su.groups())]
    out = pd.DataFrame(righe)
    salva(out, f"{AREA}_ponte_spostamento_fondi", "Normattiva, DL 11 marzo 2026 n. 32 convertito dalla L. 8 maggio 2026 n. 71",
          URL_DL32, f"fondi per il Ponte (L. 213/2023, art. 1, comma 272) tolti dal 2026-2029 e rimessi nel 2030-2034; "
          f"saldo {out.variazione_milioni.sum()} milioni", AREA)


def cifre() -> None:
    c = [
        ("Ponte sullo Stretto", "Costo dell'opera approvato dal CIPESS il 6 agosto 2025", 13532, "milioni di euro",
         "governo", "CIPESS, esito della seduta del 6 agosto 2025, p. 1", URL_CIPESS),
        ("Ponte sullo Stretto", "Codice unico di progetto (CUP) C41C23002750005", None, "",
         "governo", "MIT, verbale della conferenza di servizi del 16 aprile 2024", URL_CDS),
        ("Ponte sullo Stretto", "Corte dei conti: ricusato il visto sulla delibera CIPESS di approvazione (29 ottobre 2025)", None, "",
         "indipendente", "Corte dei conti, deliberazione SCCLEG/19/2025/PREV (copia dell'Università di Palermo)", URL_CDC),
        ("Ponte sullo Stretto", "Fondi spostati dal 2026-2029 al 2030-2034 dal DL 32/2026", 2787, "milioni di euro",
         "parlamento", "DL 32/2026, art. 1, commi 8 e 17 (serie 04h_ponte_spostamento_fondi)", URL_DL32),
        ("Ponte sullo Stretto", "Spesa autorizzata per ridurre il debito di RFI, 2026-2027 (stesso decreto)", 2800, "milioni di euro",
         "parlamento", "DL 32/2026, art. 1, comma 9", URL_DL32),
        ("Ponti e viadotti", "Ponti e viadotti su autostrade in concessione", 8199, "numero",
         "indipendente", "ANSFISA, Relazione annuale 2025, tabella 22, p. 89", URL_ANSFISA),
        ("Ponti e viadotti", "Ponti e viadotti sulle strade statali ANAS", 12873, "numero",
         "indipendente", "ANSFISA, Relazione annuale 2025, tabella 22, p. 89", URL_ANSFISA),
        ("Ponti e viadotti", "Ponti e viadotti su autostrade e strade ANAS, totale", 21072, "numero",
         "indipendente", "ANSFISA, Relazione annuale 2025, tabella 22, p. 89", URL_ANSFISA),
        ("Ponti e viadotti", "Lunghezza dei ponti e viadotti su autostrade e strade ANAS", 2829, "km",
         "indipendente", "ANSFISA, Relazione annuale 2025, tabella 22, p. 89", URL_ANSFISA),
        ("Ponti e viadotti", "Quota della rete stradale coperta da questi dati (autostrade e ANAS)", 4, "% della lunghezza",
         "indipendente", "ANSFISA, Relazione annuale 2025, p. 89: non esiste una banca dati centralizzata; AINOP è "
         "caricato solo in parte da Comuni, Province e Regioni", URL_ANSFISA),
    ]
    out = pd.DataFrame(c, columns=["argomento", "cifra", "valore", "unita", "chi_la_produce", "fonte", "url"])
    out.insert(0, "verificata_il", date.today().isoformat())
    salva(out, f"{AREA}_cifre_trascritte", "Cifre trascritte da documenti ufficiali (vedi colonne fonte e url)",
          URL_ANSFISA, "chi_la_produce: governo (o società che controlla), parlamento, indipendente, internazionale", AREA)


if __name__ == "__main__":
    passi = [investimenti, passeggeri, puntualita, ponte, cifre]
    errori = []
    for p in passi:
        try:
            p()
            print("ok", p.__name__)
        except Exception as e:  # una fonte giù non ferma le altre
            errori.append(f"{p.__name__}: {e}")
            print("ERRORE", p.__name__, e)
    raise SystemExit(1 if errori else 0)
