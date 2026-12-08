"""Bollo auto (tassa automobilistica regionale) 2026, regione per regione, dai tariffari ufficiali.

Chi decide: la tassa è un tributo regionale (D.Lgs. 504/1992, L. 296/2006 c. 321 per le tariffe base; dal 2026
«tributo proprio derivato» delle Regioni). Lo Stato fissa le tariffe di base per kW e classe Euro; ogni Regione
può aumentarle (di norma fino al 10%) e decide esenzioni e sconti. Le Province autonome di Trento e Bolzano hanno
tariffe proprie. Sopra i 185 kW c'è anche il «superbollo» dello Stato (20 euro per kW in più, DL 98/2011), qui non incluso.

Fonti: i tariffari 2026 pubblicati da ACI (ente pubblico che gestisce la tassa per conto di molte Regioni) e dai
siti delle Regioni che la gestiscono da sole. Ogni Regione ha una pagina ufficiale da cui lo script ritrova il link
del tariffario dell'anno, così l'anno prossimo basta cambiare ANNO.

Si legge la tariffa delle autovetture Euro 6 (o della classe «Euro 4/5/6»), pagamento annuale:
  euro per kW fino a 100 kW, ed euro per ogni kW oltre i 100.
Esempi calcolati: un'auto Euro 6 da 70 kW (95 CV, un'utilitaria o una compatta) e una da 110 kW (150 CV).
Dove il tariffario non si legge in automatico, la riga resta vuota con il link alla fonte: nessun numero inventato.

Scrive dati/serie/10f_bollo_auto_regioni_2026.csv (registro _registro_10f.csv). File grezzi in dati/raw/10f_*.
"""
from __future__ import annotations

import io
import re
import sys
import time
from pathlib import Path

import pandas as pd
import pdfplumber
import requests

from fonti import RAW, salva

AREA = "10f"
ANNO = 2026
H = {"User-Agent": "Mozilla/5.0 (compatible; GovernAI-ricerca/0.1)"}
ACI = "https://aci.gov.it/approfondimento/guida-al-bollo-auto/regioni-e-province-autonome-convenzionate/"

# regione: (pagina ufficiale da cui ritrovare il link, espressione del link del tariffario dell'anno, chi lo pubblica)
# {a} = anno. Il link trovato deve contenere l'anno, altrimenti la riga resta vuota (tariffario non ancora uscito).
FONTI = {
    "Abruzzo": (ACI + "regione-abruzzo/", r"Tariffario-Abruzzo-{a}\.pdf", "ACI per la Regione Abruzzo"),
    "Basilicata": (ACI + "regione-basilicata/", r"Tariffario-Basilicata-{a}\.pdf", "ACI per la Regione Basilicata"),
    "Bolzano": (ACI + "provincia-autonoma-di-bolzano/", r"Tariffario-Bolzano-Italiano-{a}\.pdf", "ACI per la Provincia autonoma di Bolzano"),
    "Campania": (ACI + "regione-campania/", r"Tariffario-Campania-{a}\.pdf", "ACI per la Regione Campania"),
    "Emilia-Romagna": ("https://finanze.regione.emilia-romagna.it/tributi-regionali/bollo-auto/tariffari-tasse-auto",
                       r"tariff?r?io-{a}/@@download/file", "Regione Emilia-Romagna"),
    "Friuli-Venezia Giulia": (ACI + "regione-friuli-venezia-giulia/", r"Friuli-e-Sardegna-{a}\.pdf", "ACI per la Regione Friuli-Venezia Giulia"),
    "Lazio": (ACI + "regione-lazio/", r"Tariffario-Lazio-{a}\.pdf", "ACI per la Regione Lazio"),
    "Lombardia": ("https://www.regione.lombardia.it/bollo-auto-e-tributi-regionali/tassa-automobilistica-bollo-auto/"
                  "tariffario-della-tassa-auto-{a}", r"Tariffario\+?{a}[^\"]*\.pdf", "Regione Lombardia"),
    "Puglia": (ACI + "regione-puglia/", r"Tariffario-Puglia-{a}\.pdf", "ACI per la Regione Puglia"),
    "Sardegna": (ACI + "regione-sardegna/", r"Friuli-e-Sardegna-{a}\.pdf", "ACI per la Regione Sardegna"),
    "Sicilia": (ACI + "regione-sicilia/", r"Tariffario-Sicilia-{a}\.pdf", "ACI per la Regione Siciliana"),
    "Toscana": (ACI + "regione-toscana/", r"Tariffario-Toscana-{a}\.pdf", "ACI per la Regione Toscana"),
    "Trento": (ACI + "provincia-autonoma-di-trento/", r"Tariffario-Trento-{a}\.pdf", "ACI per la Provincia autonoma di Trento"),
    "Umbria": (ACI + "regione-umbria/", r"Tariffario-Umbria-{a}\.pdf", "ACI per la Regione Umbria"),
    "Valle d'Aosta": (ACI + "regione-valle-daosta/", r"Tariffario-Valle-dAosta-{a}\.pdf", "ACI per la Regione Valle d'Aosta"),
}
# Regioni che pubblicano il tariffario «in vigore» senza un'edizione per ogni anno: (pagina, link da cercare per testo
# o per indirizzo, oppure indirizzo fisso, chi lo pubblica, da quando vale secondo la Regione). Il numero si usa,
# ma la riga dice che il documento non è datato {ANNO}.
VIGENTI = {
    "Calabria": (None, None, "https://tributi.regione.calabria.it/documents/10156/636838/Tariffe%2BAutovetture/8bbb7c8d-c810-4c39-a009-0566ebdd24c9",
                 "Regione Calabria", "tariffe in vigore dal 2009; la tabella indica «Euro 4/5», applicata anche all'Euro 6"),
    "Liguria": ("https://servizi.regione.liguria.it/page/welcome/BOLLO_AUTO/Informative?idinformazione=511",
                r"Autovetture\.pdf", None, "Regione Liguria", "tabella in vigore non datata, pubblicata dalla Regione"),
    "Molise": ("https://www.regione.molise.it/flex/cm/pages/ServeBLOB.php/L/IT/IDPagina/362",
               r"testo:Tariffario tassa automobilistica", None, "Regione Molise", "tariffario in vigore dal 2016"),
    "Piemonte": ("https://www.regione.piemonte.it/web/temi/tributi/tassa-automobilistica-bollo-auto/bollo-auto-quanto-pagare",
                 r"testo:successivi al (?!.*fino)", None, "Regione Piemonte",
                 "tariffario per i pagamenti dal 1° gennaio 2025, ancora in vigore; tariffe per fasce di potenza"),
    "Veneto": ("https://www.regione.veneto.it/web/tributi-regionali/quanto-pagare",
               r"testo:Tabella importi autoveicoli", None, "Regione del Veneto", "tabella in vigore dal 2007, pubblicata dalla Regione"),
}
# Senza lettura automatica: solo il link alla pagina ufficiale.
SENZA_LETTURA = {
    "Marche": ("https://www.regione.marche.it/Regione-Utile/Finanze-e-Tributi/Tassa-Automobilistica/Autoveicoli-e-Motoveicoli",
               "Regione Marche", "il sito della Regione blocca i programmi con un controllo anti-robot: tariffe da leggere sulla pagina ufficiale"),
}
ESEMPI_KW = (70, 110)


def scarica(url: str, nome: str, giorni: int = 7, pagina: bool = False) -> bytes:
    """Copia locale per qualche giorno; rifiuta una pagina HTML servita al posto del PDF."""
    dest = RAW / f"{AREA}_{nome}"
    RAW.mkdir(parents=True, exist_ok=True)
    if dest.exists() and time.time() - dest.stat().st_mtime < giorni * 86400:
        return dest.read_bytes()
    try:
        r = requests.get(url, headers=H, timeout=120)
        r.raise_for_status()
        if not pagina and not r.content.startswith(b"%PDF"):
            raise requests.RequestException(f"{url}: non è un PDF")
        dest.write_bytes(r.content)
        return r.content
    except requests.RequestException as e:
        if dest.exists():
            print(f"attenzione: {nome} non riscaricato ({e.__class__.__name__}), uso la copia locale")
            return dest.read_bytes()
        raise


def trova_link(pagina: str, espressione: str, nome: str) -> str | None:
    """Link del tariffario nella pagina ufficiale. «testo:...» cerca nel testo del collegamento, altrimenti nell'indirizzo."""
    html = scarica(pagina, f"{nome}.htm", giorni=1, pagina=True).decode("utf-8", "replace")
    per_testo = espressione.startswith("testo:")
    espr = espressione[6:] if per_testo else espressione
    for href, testo in re.findall(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', html, re.S | re.I):
        testo = re.sub(r"<[^>]+>|\s+", " ", testo).strip()
        if re.search(espr.format(a=ANNO), testo if per_testo else href, re.I):
            l = href.replace("&amp;", "&")
            if l.startswith("/"):
                l = re.match(r"https?://[^/]+", pagina).group(0) + l
            m = re.search(r"drive\.google\.com/file/d/([^/?]+)", l)
            if m:                                   # il Veneto pubblica la tabella su Google Drive
                l = f"https://drive.google.com/uc?export=download&id={m.group(1)}"
            return l.replace("aci.gov.it//", "aci.gov.it/")
    return None


def num(s: str) -> float:
    return float(s.replace(".", "").replace(",", ".")) if "," in s else float(s)


def leggi_tariffa(testo: str) -> tuple[float, float, str]:
    """Tariffa autovetture Euro 6 per kW: (fino a 100 kW, per ogni kW oltre 100, classe letta).

    Funziona sui tariffari ACI («EURO 4/5/6 (fino a 100 KW) 2,84 ... / (per ogni KW oltre 100 KW) 4,26»),
    su quelli con la riga unica («EURO 4-5-6 € 2,58 € 3,87», Lombardia) e su quelli con l'Euro 6 a parte (Trento)."""
    righe = [re.sub(r"\s+", " ", r).strip() for r in testo.splitlines()]
    schiaccia = lambda r: re.sub(r"[\s€]", "", r).lower()  # noqa: E731
    numeri = lambda r: re.findall(r"\d+[,.]\d{2}\b", r)  # noqa: E731
    classi = [(r"^euro6\(?fino", "Euro 6"), (r"^euro6€", "Euro 6"), (r"^euro4[/-]5[/-]6", "Euro 4/5/6"),
              (r"^euro4/5\(fino", "Euro 4/5")]
    for pat, classe in classi:
        for i, r in enumerate(righe):
            s = schiaccia(r)
            if not re.match(pat, s) or not numeri(r):
                continue
            n = numeri(r)
            if "fino" not in s and len(n) == 4:          # riga unica con anno intero e frazionato (Liguria)
                return num(n[0]), num(n[2]), classe
            if "fino" not in s and len(n) == 2:          # riga unica: fino a 100 e oltre 100 (Lombardia)
                return num(n[0]), num(n[1]), classe
            for r2 in righe[i + 1:i + 4]:                # riga «per ogni kW oltre 100 kW» subito sotto
                if "oltre100" in schiaccia(r2) and numeri(r2):
                    return num(n[0]), num(numeri(r2)[0]), classe
    # tabelle a blocchi (Veneto, Molise): Euro 0, 1, 2, 3, 4/5/6, ciascuno con una riga «fino a 100» e una «oltre 100»
    if re.search(r"euro\s*4\s*[/-]\s*5\s*[/-]\s*6", testo, re.I):
        fino, oltre = [], []
        for i, r in enumerate(righe):
            s = schiaccia(r)
            if s.startswith("finoa100") and numeri(r):
                fino.append(num(numeri(r)[0]))
            elif "oltre100" in s and s.startswith(("oltre100", "euro")):
                n = numeri(r) or (numeri(righe[i + 1]) if i + 1 < len(righe) else [])
                if n:
                    oltre.append(num(n[0]))
        if len(fino) >= 5 and len(oltre) >= 5:
            return fino[4], oltre[4], "Euro 4/5/6"
    raise ValueError("tariffa Euro 6 delle autovetture non trovata")


def leggi_fasce_piemonte(testo: str) -> list[float]:
    """Piemonte, «Euro 4 e superiori»: fino a 53 kW; da 54 a 100; oltre 100 fino a 130 (primi 100, ogni kW in più);
    oltre 130 (primi 100, ogni kW in più). Otto numeri: gli ultimi due sono per i veicoli in locazione."""
    for r in testo.splitlines():
        if re.match(r"\s*Euro 4 e superiori", r):
            n = [num(x) for x in re.findall(r"\d+,\d{2}\b", r)]
            if len(n) >= 6:
                return n[:6]
    raise ValueError("fasce del Piemonte non trovate")


def bollo_fasce(kw: int, f: list[float]) -> float:
    a53, a100, p130, o130, poltre, ooltre = f
    if kw <= 53:
        return round(a53 * kw, 2)
    if kw <= 100:
        return round(a100 * kw, 2)
    if kw <= 130:
        return round(p130 * 100 + o130 * (kw - 100), 2)
    return round(poltre * 100 + ooltre * (kw - 100), 2)


def bollo(kw: int, fino: float, oltre: float) -> float:
    """Tassa annua: i primi 100 kW alla tariffa base, ogni kW in più alla tariffa maggiorata."""
    return round(fino * min(kw, 100) + oltre * max(0, kw - 100), 2)


def regione(nome: str) -> dict:
    pagina, espr, chi = FONTI[nome]
    pagina = pagina.format(a=ANNO)
    riga = {"regione": nome, "anno": ANNO, "chi_pubblica": chi, "pagina": pagina}
    url = trova_link(pagina, espr, re.sub(r"\W", "", nome))
    if not url:
        return {**riga, "nota": f"tariffario {ANNO} non ancora pubblicato sulla pagina ufficiale"}
    pdf = scarica(url, re.sub(r"\W", "", nome) + f"_{ANNO}.pdf")
    with pdfplumber.open(io.BytesIO(pdf)) as p:
        testo = "\n".join((pg.extract_text() or "") for pg in p.pages[:3])
    if str(ANNO) not in re.sub(r"\s", "", testo[:3000]) and str(ANNO) not in url:
        return {**riga, "url": url, "nota": f"il documento non dichiara l'anno {ANNO}: non usato"}
    try:
        fino, oltre, classe = leggi_tariffa(testo)
    except ValueError as e:
        nota = ("la tabella delle tariffe è un'immagine nel PDF: non si legge in automatico, vedi il documento"
                if not re.search(r"fino\s*a\s*100", testo, re.I) else f"{e}: da leggere a mano")
        return {**riga, "url": url, "nota": nota}
    assert 1.5 <= fino <= 3.6 and 2.5 <= oltre <= 5.6 and oltre > fino, (nome, fino, oltre)
    return {**riga, "url": url, "classe_letta": classe, "euro_kw_fino_100": fino, "euro_kw_oltre_100": oltre,
            **{f"bollo_{k}kw": bollo(k, fino, oltre) for k in ESEMPI_KW}, "nota": ""}


def vigente(nome: str) -> dict:
    pagina, espr, fisso, chi, quando = VIGENTI[nome]
    riga = {"regione": nome, "anno": ANNO, "chi_pubblica": chi, "pagina": pagina or fisso}
    url = fisso or trova_link(pagina, espr, re.sub(r"\W", "", nome))
    if not url:
        return {**riga, "nota": "tariffario non trovato sulla pagina ufficiale"}
    pdf = scarica(url, re.sub(r"\W", "", nome) + "_vigente.pdf")
    with pdfplumber.open(io.BytesIO(pdf)) as p:
        testo = "\n".join((pg.extract_text() or "") for pg in p.pages[:2])
    if nome == "Piemonte":
        f = leggi_fasce_piemonte(testo)
        assert all(1.5 <= x <= 5.6 for x in f), f
        return {**riga, "url": url, "classe_letta": "Euro 4 e superiori, per fasce", "euro_kw_fino_100": f[1],
                "euro_kw_oltre_100": f[3], **{f"bollo_{k}kw": bollo_fasce(k, f) for k in ESEMPI_KW},
                "nota": f"{quando}: fino a 53 kW {f[0]:.2f} €/kW, da 54 a 100 kW {f[1]:.2f}, oltre 100 kW {f[2]:.2f} per i primi 100 "
                        f"e {f[3]:.2f} per ogni kW in più (oltre 130 kW: {f[4]:.2f} e {f[5]:.2f})".replace(".", ",")}
    fino, oltre, classe = leggi_tariffa(testo)
    assert 1.5 <= fino <= 3.6 and 2.5 <= oltre <= 5.6 and oltre > fino, (nome, fino, oltre)
    return {**riga, "url": url, "classe_letta": classe, "euro_kw_fino_100": fino, "euro_kw_oltre_100": oltre,
            **{f"bollo_{k}kw": bollo(k, fino, oltre) for k in ESEMPI_KW}, "nota": f"non datato {ANNO}: {quando}"}


def prove() -> None:
    aci = "EURO 3(finoa100KW) 2,97 3,06\n(perogniKWoltre100KW) 4,46 4,59\nEURO4/5/6 (finoa100KW) 2,84 2,93 testo a fianco\n(perogniKWoltre100KW) 4,26 4,39"
    assert leggi_tariffa(aci) == (2.84, 4.26, "Euro 4/5/6")
    lomb = "EURO 3 € 2,70 € 4,05\naltro testo\nEURO 4-5-6 € 2,58 € 3,87 provenienti da altre regioni"
    assert leggi_tariffa(lomb) == (2.58, 3.87, "Euro 4/5/6")
    trento = ("EURO4(finoa100KW) 2,58 2,66\n(perogniKWoltre100KW) 3,87 3,99\nEURO6 (finoa100KW) 1,96 2,02 Nelcaso\n"
              "datodellapotenza\n(perogniKWoltre100KW) 2,95 3,03")
    assert leggi_tariffa(trento) == (1.96, 2.95, "Euro 6")
    camp = "EURO 4/5/6 (fino a 100KW o 136CV) 3,12 2,30 3,22 2,38\nNell'ipotesi\n(per ogni KW o CV oltre 100 KW o 136CV) 4,69 3,45 4,83 3,55"
    assert leggi_tariffa(camp) == (3.12, 4.69, "Euro 4/5/6")
    assert bollo(70, 2.58, 3.87) == 180.6 and bollo(110, 2.58, 3.87) == 296.7
    lig = "Il calcolo (fino a 100 kW ed oltre 100kW)\neuro 4-5-6 € 2.84 € 2.93 € 4.26 € 4.39"
    assert leggi_tariffa(lig) == (2.84, 4.26, "Euro 4/5/6")
    cal = "EURO 4/5 (fino a 100 KW o 136 CV) 2,84 2,09 2,93 2,16\n(per ogni KW o CV oltre 100 KW o 136 CV) 4,26 3,14 4,39 3,23"
    assert leggi_tariffa(cal) == (2.84, 4.26, "Euro 4/5")
    blocchi = "\n".join(f"fino a 100 kw o 136 cv {a} x\nEURO {e}\noltre 100 kw o 136 cv per\n{b} y" for e, a, b in
                         [("0", "3,30", "4,95"), ("1", "3,19", "4,79"), ("2", "3,08", "4,62"), ("3", "2,97", "4,46"), ("4-5-6", "2,84", "4,26")])
    assert leggi_tariffa(blocchi) == (2.84, 4.26, "Euro 4/5/6")
    pie = "Euro 3 2,70 2,86 2,92 4,37 2,97 4,46 2,70 4,05\nEuro 4 e superiori 2,58 2,73 2,79 4,18 2,84 4,26 2,58 3,87 testo"
    f = leggi_fasce_piemonte(pie)
    assert f == [2.58, 2.73, 2.79, 4.18, 2.84, 4.26]
    assert bollo_fasce(50, f) == 129.0 and bollo_fasce(70, f) == 191.1 and bollo_fasce(110, f) == 320.8 and bollo_fasce(150, f) == 497.0
    print("10f: prove superate")


def main() -> int:
    prove()
    righe = []
    for nome in FONTI:
        try:
            righe.append(regione(nome))
        except requests.RequestException as e:
            righe.append({"regione": nome, "anno": ANNO, "chi_pubblica": FONTI[nome][2], "pagina": FONTI[nome][0],
                          "nota": f"fonte non raggiungibile ({e.__class__.__name__})"})
    for nome in VIGENTI:
        try:
            righe.append(vigente(nome))
        except (requests.RequestException, ValueError, AssertionError) as e:
            righe.append({"regione": nome, "anno": ANNO, "chi_pubblica": VIGENTI[nome][3], "pagina": VIGENTI[nome][0] or VIGENTI[nome][2],
                          "nota": f"tariffario non letto ({e.__class__.__name__}): vedi la pagina ufficiale"})
    for nome, (pagina, chi, perche) in SENZA_LETTURA.items():
        righe.append({"regione": nome, "anno": ANNO, "chi_pubblica": chi, "pagina": pagina, "nota": perche})
    df = pd.DataFrame(righe).sort_values("regione")
    lette = df.euro_kw_fino_100.notna().sum()
    assert lette >= 15, f"lette solo {lette} regioni: controllare le fonti"
    salva(df, f"{AREA}_bollo_auto_regioni_{ANNO}", fonte=f"Tariffari {ANNO} della tassa automobilistica (ACI e Regioni)",
          url=ACI, area=AREA,
          nota=f"autovetture Euro 6, pagamento annuale; esempi a 70 e 110 kW; {lette} su {len(df)} territori letti in automatico; "
               "superbollo statale oltre 185 kW non incluso")
    print(f"10f: bollo auto {ANNO}, {lette} territori su {len(df)} letti")
    for r in df.itertuples():
        print(f"  {r.regione:22s} {getattr(r, 'bollo_70kw', float('nan')):>8} {getattr(r, 'bollo_110kw', float('nan')):>8}  {r.nota}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
