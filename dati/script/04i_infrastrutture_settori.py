"""Area 04 (infrastrutture): quanto costano le opere strategiche, quanti soldi ci sono e a che punto sono, settore per settore.

Crea quattro file:
  - 04i_opere_settori: costo e soldi disponibili per settore al 31 agosto 2026 (milioni di euro);
  - 04i_opere_avanzamento: costo per stato dei lavori in cinque rilevazioni, da maggio 2022 ad agosto 2026;
  - 04i_cifre_trascritte: altre cifre da rapporti ufficiali, con la pagina;
  - 04i_confronto_europeo: investimenti pubblici, internet veloce e passeggeri degli aerei, Italia, Francia, Germania, Spagna e UE (Eurostat).

Fonte delle opere: Camera dei deputati, Servizio Studi, con ANAC e Cresme, «Infrastrutture strategiche e prioritarie 2026». Le cifre sono
trascritte dal PDF e lo script controlla che ci siano ancora: se il testo cambia si ferma.

Attenzioni:
  - il perimetro cambia ogni anno (nel 2026 sono entrate 12 opere nuove): l'aumento del costo totale non è tutto rincaro;
  - «ultimati» comprende opere iniziate molti anni prima: non misura il lavoro di un solo governo;
  - il rapporto conta soprattutto opere di trasporto: acqua, energia e internet qui sono solo una piccola parte;
  - gli investimenti pubblici (P51G) sono quelli delle amministrazioni: RFI è compresa, le società fuori dal perimetro pubblico no.
"""
from __future__ import annotations

import re

import pandas as pd
import pdfplumber

from fonti import eurostat, salva, scarica

AREA = "04i"
CAMERA = "https://documenti.camera.it/leg19/dossier/pdf/Am0150.pdf"
ARERA = "https://www.arera.it/fileadmin/allegati/com_stampa/26/Comunicato_stampa_ARERA__I_numeri_della_Relazione_Annuale_2025.pdf"
PNRR = "https://www.camera.it/temiap/allegati/2026/12/03/OCD177-9431.pdf"
NOME = "Camera dei deputati, ANAC e Cresme, Infrastrutture strategiche e prioritarie 2026"

SETTORI = [  # grafico 5, p. 55: costo, disponibilità (milioni di euro)
    ("Ferrovie", 253414, 133836), ("Strade e autostrade", 172985, 121654), ("Metropolitane e tram", 65110, 52007),
    ("Porti e interporti", 20525, 16006), ("Ponte sullo Stretto", 13532, 14312), ("Aeroporti", 8128, 5323), ("Ciclovie", 2639, 618),
    ("Mo.S.E.", 6689, 6689), ("Acqua", 5529, 4803), ("Energia", 2382, 2382), ("Edilizia pubblica", 2138, 1807), ("Altre", 686, 700)]
DATE = ["2022-05", "2023-08", "2024-08", "2025-11", "2026-08"]
STATI = {  # grafico 6, p. 58
    "Progettazione": [192950, 188256, 182098, 189541, 207995], "In gara": [9586, 14473, 7228, 14426, 17192],
    "Aggiudicati": [10778, 19388, 3928, 5481, 585], "Con contratto, da avviare": [10366, 32347, 36363, 32950, 38115],
    "In corso": [67870, 89505, 145997, 173751, 161050], "Ultimati": [53045, 54536, 68687, 75194, 98142],
    "Stato misto": [49333, 49318, 39105, 30678, 30678]}
TOTALI = [393928, 447823, 483406, 522021, 553757]
CIFRE = [  # argomento, cifra, valore, unità, pagina, testo da ritrovare, documento
    ("Nord e Sud", "Soldi disponibili sul costo, Centro-Nord", 69, "%", 60, "copertura finan- ziaria del 69%", CAMERA),
    ("Nord e Sud", "Soldi disponibili sul costo, Sud e Isole", 61, "%", 60, "è del 61%", CAMERA),
    ("Nord e Sud", "Lavori PNRR in corso che finiscono dopo il 2027, Sud e Isole", 36, "%", 21, "dove il 36% delle opere", CAMERA),
    ("Nord e Sud", "Lavori PNRR in corso che finiscono dopo il 2027, Centro-Nord", 16, "%", 21, "contro il 16% del Centro-Nord", CAMERA),
    ("Dieci grandi opere", "Costo", 83250, "milioni di euro", 70, "83,250 miliardi", CAMERA),
    ("Dieci grandi opere", "Soldi disponibili sul costo", 41, "%", 70, "coprono il 41% dei costi", CAMERA),
    ("Dieci grandi opere", "Ancora in progettazione", 67, "%", 71, "il 67% dei costi", CAMERA),
    ("Dieci grandi opere", "Finite", 957, "milioni di euro", 71, "957 milioni", CAMERA),
    ("PNRR", "Spesa per opere prevista dopo il 2026", 24.2, "miliardi di euro", 17, "circa 24,2 miliardi", CAMERA),
    ("Internet", "Indirizzi collegati dal Piano Italia a 1 Giga", 2692905, "indirizzi", 116, "2.692.905", CAMERA),
    ("Internet", "Indirizzi da collegare entro giugno 2030 con il nuovo fondo", 477000, "indirizzi", 117, "477.000", CAMERA),
    ("Acqua", "Acqua persa nelle reti, Italia", 42.5, "%", 10, "42,5%", ARERA),
    ("Acqua", "Acqua persa nelle reti, Sud e Isole", 50.6, "%", 10, "50,6%", ARERA),
    ("Acqua", "Acqua persa nelle reti, Nord-Ovest", 34.4, "%", 10, "34,4%", ARERA),
    ("Acqua", "Investimenti previsti 2024-2029, per abitante all'anno", 90, "euro", 11, "90 euro/abitante/anno", ARERA),
    ("Ferrovie", "Alta velocità verso il Sud con il PNRR, obiettivo iniziale", 274, "km", 1, "274 km", PNRR),
    ("Ferrovie", "Alta velocità verso il Sud con il PNRR, obiettivo attuale", 97.5, "km", 1, "97,5 km", PNRR)]
GEO = {"IT": "Italia", "FR": "Francia", "DE": "Germania", "ES": "Spagna", "EU27_2020": "Unione europea"}


def liscio(s: str) -> str:
    return re.sub(r"[\s\-]+", "", s)


def pagine(url: str, nome: str, servono: set[int]) -> dict[int, str]:
    with pdfplumber.open(scarica(url, nome)) as pdf:
        return {p: liscio(pdf.pages[p - 1].extract_text() or "") for p in servono}


def opere() -> None:
    cam = pagine(CAMERA, "04i_camera_infrastrutture_2026.pdf", {55, 58} | {c[4] for c in CIFRE if c[6] == CAMERA})
    altri = {u: pagine(u, n, {q for c in CIFRE if c[6] == u for q in (c[4], c[4] + 1)})
             for u, n in ((ARERA, "04i_arera_comunicato_2026.pdf"), (PNRR, "04i_camera_pnrr_dicembre_2026.pdf"))}
    it = lambda n: f"{n:,}".replace(",", ".")
    for nome, costo, disp in SETTORI:
        assert it(costo) in cam[55] and it(disp) in cam[55], f"settore non ritrovato nel rapporto: {nome}"
    assert sum(s[1] for s in SETTORI) == TOTALI[-1] and sum(s[2] for s in SETTORI) == 360137, "i settori non fanno il totale"
    for stato, v in STATI.items():
        assert all(it(x) in cam[58] for x in v), f"stato non ritrovato nel rapporto: {stato}"
    for i, t in enumerate(TOTALI):
        assert abs(sum(v[i] for v in STATI.values()) - t) <= 2, f"gli stati non fanno il totale: {DATE[i]}"
    s = pd.DataFrame(SETTORI, columns=["settore", "costo", "disponibili"])
    s["mancano"] = s.costo - s.disponibili
    s["coperti_pct"] = (100 * s.disponibili / s.costo).round(1)
    salva(s, "04i_opere_settori", NOME, CAMERA, area=AREA, nota="Milioni di euro al 31 agosto 2026, p. 55; mancano negativo = soldi in più del costo")
    a = pd.DataFrame([{"rilevazione": d, "stato": k, "milioni": v[i], "quota_pct": round(100 * v[i] / TOTALI[i], 1)} for i, d in enumerate(DATE) for k, v in STATI.items()])
    salva(a, "04i_opere_avanzamento", NOME, CAMERA, area=AREA, nota="Costo per stato dei lavori, p. 58; il perimetro delle opere cambia tra le rilevazioni")
    righe = []
    for arg, cifra, v, u, p, testo, url in CIFRE:
        testi = cam if url == CAMERA else altri[url]
        assert any(liscio(testo) in testi.get(q, "") for q in (p, p + 1)), f"cifra non ritrovata: {cifra} ({testo}, p. {p})"
        righe.append({"argomento": arg, "cifra": cifra, "valore": v, "unita": u, "pagina": p,
                      "fonte": {CAMERA: NOME, ARERA: "ARERA, I numeri della Relazione annuale 2025", PNRR: "Camera, dossier PNRR del 3 dicembre 2026"}[url], "url": url})
    salva(pd.DataFrame(righe), "04i_cifre_trascritte", "Camera dei deputati, ARERA (fonte di ogni riga nel file)", CAMERA, area=AREA, nota="Cifre trascritte, con la pagina del PDF")


def europa() -> None:
    righe = []

    def prendi(serie: str, unita: str, tavola: str, since: str, **f) -> None:
        d = eurostat(tavola, geo=list(GEO), since=since, **f)
        righe.extend({"serie": serie, "paese": GEO[r.geo], "anno": int(r.time), "valore": r.valore, "unita": unita, "flag": r.flag,
                      "fonte": f"Eurostat {tavola}", "url": d.attrs["url"]} for r in d.itertuples())

    prendi("investimenti_pubblici", "% del PIL", "gov_10a_main", "2010", na_item="P51G", sector="S13", unit="PC_GDP")
    prendi("investimenti_pubblici_trasporti", "% del PIL", "gov_10a_exp", "2010", na_item="P51G", sector="S13", unit="PC_GDP", cofog99="GF0405")
    prendi("internet_1_giga", "% delle famiglie", "isoc_cbs", "2018", inet_spd="GBPS_GT1", terrtypo="TOTAL", unit="PC_HH")
    for zona, n in (("TOTAL", "fibra_fino_a_casa"), ("DEG3", "fibra_fino_a_casa_campagna")):
        prendi(n, "% delle famiglie", "isoc_cbt", "2018", inet_tec="FTTP", terrtypo=zona, unit="PC_HH")
    prendi("passeggeri_aerei", "passeggeri", "ttr00012", "2015")
    d = pd.DataFrame(righe).dropna(subset=["valore"]).sort_values(["serie", "paese", "anno"])
    assert not d.duplicated(["serie", "paese", "anno"]).any(), "più valori per lo stesso anno"
    salva(d, "04i_confronto_europeo", "Eurostat (tavola di ogni riga nel file)", "https://ec.europa.eu/eurostat/", area=AREA, nota="flag: p = provvisorio, b = rottura di serie, e = stima")
    print(d[d.anno >= 2019].pivot_table(index=["serie", "paese"], columns="anno", values="valore").to_string())


if __name__ == "__main__":
    opere()
    europa()
