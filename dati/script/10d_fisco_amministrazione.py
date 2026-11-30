"""Area 10d (fisco ed equità): chi sei davanti all'amministrazione finanziaria.
Controlli, contenzioso, riscossione, rimborsi, costi di adempimento.

Che cosa fa:
1. Scarica i documenti ufficiali in dati/raw/ (prefisso 10d_) ed estrae il testo con PyMuPDF.
2. Contenzioso tributario: legge in automatico dalla Relazione MEF sul contenzioso 2024 (Doc. CLV n. 1, allegato
   statistico) le tabelle 7.1 e 7.13 (corti di primo grado, per sede) e 7.2 e 7.14 (corti di secondo grado, per
   regione). Calcola per regione il tempo medio del processo (media dei tempi delle sedi pesata con le cause
   definite), il tempo di smaltimento (pendenti / definiti x 365) e la quota del nuovo contenzioso.
3. Tabelle trascritte a mano dai PDF (nessuna API disponibile), con la tavola o la pagina in nota:
   - Corte dei conti, Relazione sul rendiconto generale dello Stato 2025, vol. I tomo I (24/6/2026): tavole 1.21,
     1.22, 1.23 (rimborsi), 4.20, 4.24, 4.25, 4.34-4.38 (accertamenti), 4.31 (concordato preventivo), 4.83 (magazzino);
     paragrafo 3.5.1 (adempimento collaborativo);
   - Commissione per l'analisi del magazzino (art. 7 d.lgs. 110/2024), relazione con dati al 31/1/2025: figure 2, 3, 6;
   - MEF, Relazione sul contenzioso tributario 2024: esiti, scaglioni di valore, pendenti per anzianità;
   - Banca mondiale, B-READY 2025, scheda Italia, tema Taxation;
   - Commissione europea, Mind the Gap Report, scheda Italia (dati ISORA 2023);
   - Agenzia delle entrate, comunicato sui risultati 2025 (25/3/2026).
   Ogni cifra trascritta ha un controllo: la frase che la contiene deve comparire nel testo del PDF.

Esecuzione: PYTHONIOENCODING=utf-8 python 10d_fisco_amministrazione.py   (dalla cartella dati/script)
Scrive dati/serie/10d_*.csv e il registro _registro_10d.csv.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pandas as pd

from fonti import RAW, salva, scarica

AREA = "10d"

DOC = {
    "10d_mef_contenzioso_2024.pdf": "https://documenti.camera.it/_dati/leg19/lavori/documentiparlamentari/indiceetesti/155/001_RS/INTERO_COM.pdf",
    "10d_cdc_rendiconto_2025_vol1.pdf": "https://www.corteconti.it/Download?id=5fa05361-4690-45cd-9d10-5096da8a752d",
    "10d_commissione_magazzino_2025.pdf": "https://www.money.it/IMG/pdf/KklyftQr6Lt4gPbV6GZ11hD2XcCbJBLRyMLDRxeC.pdf",
    "10d_bready_italia_2025.pdf": "https://www.worldbank.org/content/dam/sites/b-ready/documents/pdf/economy/2025/italy-2025.pdf",
    "10d_ce_mind_the_gap_italia_2025.pdf": "https://data.consilium.europa.eu/doc/document/ST-16801-2025-ADD-15/en/pdf",
    "10d_ade_risultati_2025.pdf": "https://www.lavorosi.it/wp-content/uploads/2026/04/entrate-risultati-attivita-2025-comunicato-stampa-25-03-2026_compressed.pdf",
}
URL = {k.removeprefix("10d_").removesuffix(".pdf"): v for k, v in DOC.items()}
FONTE_CDC = "Corte dei conti, Sezioni riunite, Relazione sul rendiconto generale dello Stato 2025, vol. I tomo I (24/6/2026)"
FONTE_MEF = "MEF, Relazione sul monitoraggio del contenzioso tributario e sull'attività delle Corti di giustizia tributaria 2024 (Doc. CLV n. 1)"
FONTE_COMM = ("Commissione per l'analisi del magazzino in carico ad AdE-Riscossione (art. 7 d.lgs. 110/2024), relazione "
              "al Ministro con dati al 31/1/2025 (copia del documento pubblicata da money.it)")

# Frasi che devono comparire nei PDF (spazi e a-capo ignorati): garantiscono che le cifre trascritte sotto ci siano.
CONTROLLI = [
    ("10d_cdc_rendiconto_2025_vol1.pdf", "Grandi contribuenti 1.650 2.777 146.782"),
    ("10d_cdc_rendiconto_2025_vol1.pdf", "Imprese di piccole dimensioni 79.719 5.626 13.144"),
    ("10d_cdc_rendiconto_2025_vol1.pdf", "Totale 223.647 15.707 4.001"),
    ("10d_cdc_rendiconto_2025_vol1.pdf", "TOTALE 2.732.989 87.620 92.921 103.449 3,8%"),
    ("10d_cdc_rendiconto_2025_vol1.pdf", "Lombardia 5.904.299.400 78 7"),
    ("10d_cdc_rendiconto_2025_vol1.pdf", "TOTALE 20.831.752.226 68"),
    ("10d_cdc_rendiconto_2025_vol1.pdf", "2025 98.372 19.735,7 103.188 20.831,8"),
    ("10d_cdc_rendiconto_2025_vol1.pdf", "Magazzino residuo 93,1"),
    ("10d_cdc_rendiconto_2025_vol1.pdf", "Soggetti ISA 2.736.243 2.762.754"),
    ("10d_cdc_rendiconto_2025_vol1.pdf", "passati dal 9,5 per cento nel 2024 al 16,9 per cento nel 2025"),
    ("10d_cdc_rendiconto_2025_vol1.pdf", "definiti per inerzia del contribuente 52.307 51.208 64.591"),
    ("10d_cdc_rendiconto_2025_vol1.pdf", "2024 82 31 3.232 2025 57 79 3.232"),
    ("10d_commissione_magazzino_2025.pdf", "Persone fisiche senza attività economica 15,53 71,3% 298,11 23,4%"),
    ("10d_commissione_magazzino_2025.pdf", "di cui Società di capitali 1,69 7,8% 662,88 52,1%"),
    ("10d_commissione_magazzino_2025.pdf", "misura agevolativa (importo non corrisposto / importo da corrispondere) 53% 68% 70% 45% 49%"),
    ("10d_commissione_magazzino_2025.pdf", "sono 537,75 miliardi, poco più del 42% del carico residuo"),
    ("10d_commissione_magazzino_2025.pdf", "nel 2023 AdeR ha eseguito solo 81 pignoramenti immobiliari"),
    ("10d_mef_contenzioso_2024.pdf", "favorevoli all’ufficio sono pari al 47,8% e quelli favorevoli al contribuente sono pari al 28,8%"),
    ("10d_mef_contenzioso_2024.pdf", "favorevoli all’ufficio è pari al 47,4% e gli esiti favorevoli al contribuente sono pari al 27,0%"),
    ("10d_mef_contenzioso_2024.pdf", "il numero di ricorsi con valore fino a 20.000 euro è pari al 76,6% del totale ma rappresenta solo il 3,2% del valore"),
    ("10d_mef_contenzioso_2024.pdf", "nel 63,2% dei provvedimenti emessi le spese del giudizio sono risultate a carico del contribuente"),
    ("10d_mef_contenzioso_2024.pdf", "nel 58,3% dei casi le spese sono state poste a carico dell’ufficio"),
    ("10d_mef_contenzioso_2024.pdf", "favorevoli al contribuente nel 42,0% le spese sono state poste a carico dell’ufficio"),
    ("10d_mef_contenzioso_2024.pdf", "spese del giudizio sono risultate a carico del contribuente e nel 44,1% compensate"),
    ("10d_mef_contenzioso_2024.pdf", "solo il 6,7% delle istanze sono state definite entro 30 giorni"),
    ("10d_mef_contenzioso_2024.pdf", "Totale 175.460 100,0 83.993 100,0 259.453 100,0"),
    ("10d_mef_contenzioso_2024.pdf", "nel 2025 si osserva una significativa riduzione del 15% del contenzioso tributario di primo grado"),
    ("10d_bready_italia_2025.pdf", "Total time for preparation, filing, and payment of all taxes (hours) 50"),
    ("10d_bready_italia_2025.pdf", "VAT refund due to processes being too burdensome (%) 22"),
    ("10d_bready_italia_2025.pdf", "decision is issued (days) 255"),
    ("10d_ce_mind_the_gap_italia_2025.pdf", "amounted to 180.8 (compared to the EU average at 30,7)"),
    ("10d_ce_mind_the_gap_italia_2025.pdf", "total year-end arrears amount to only 5.0 %"),
    ("10d_ade_risultati_2025.pdf", "quasi il 60% (il 57,7%) delle somme (9,7 miliardi di euro) è stato versato da contribuenti con debiti superiori a 100mila euro"),
]

MEZZOGIORNO = {"Abruzzo", "Molise", "Campania", "Puglia", "Basilicata", "Calabria", "Sicilia", "Sardegna"}

# Sede della Corte di giustizia tributaria di primo grado -> regione (Trentino-Alto Adige separato in Trento e Bolzano,
# come le corti di secondo grado).
SEDE_REGIONE = {
    "Piemonte": "Alessandria Asti Biella Cuneo Novara Torino Verbania Vercelli",
    "Valle d'Aosta": "Aosta",
    "Lombardia": "Bergamo Brescia Como Cremona Lecco Lodi Mantova Milano Pavia Sondrio Varese",
    "Bolzano": "Bolzano",
    "Trento": "Trento",
    "Veneto": "Belluno Padova Rovigo Treviso Venezia Verona Vicenza",
    "Friuli Venezia Giulia": "Gorizia Pordenone Trieste Udine",
    "Liguria": "Genova Imperia La_Spezia Savona",
    "Emilia Romagna": "Bologna Ferrara Forlì Modena Parma Piacenza Ravenna Reggio_Emilia Rimini",
    "Toscana": "Arezzo Firenze Grosseto Livorno Lucca Massa_Carrara Pisa Pistoia Prato Siena",
    "Umbria": "Perugia Terni",
    "Marche": "Ancona Ascoli_Piceno Macerata Pesaro",
    "Lazio": "Frosinone Latina Rieti Roma Viterbo",
    "Abruzzo": "Chieti L'Aquila Pescara Teramo",
    "Molise": "Campobasso Isernia",
    "Campania": "Avellino Benevento Caserta Napoli Salerno",
    "Puglia": "Bari Brindisi Foggia Lecce Taranto",
    "Basilicata": "Matera Potenza",
    "Calabria": "Catanzaro Cosenza Crotone Reggio_Calabria Vibo_Valentia",
    "Sicilia": "Agrigento Caltanissetta Catania Enna Messina Palermo Ragusa Siracusa Trapani",
    "Sardegna": "Cagliari Nuoro Oristano Sassari",
}
SEDE2REG = {s.replace("_", " "): r for r, sedi in SEDE_REGIONE.items() for s in sedi.split()}


# --- Utilità -----------------------------------------------------------------------------------------------------

def testo_pdf(path: Path) -> str:
    import pymupdf  # PyMuPDF
    with pymupdf.open(path) as doc:
        return "\n".join(p.get_text() for p in doc)


def _norm(s: str) -> str:
    return re.sub(r"\s+", "", s.replace("’", "'").replace("‘", "'"))


def documenti() -> dict[str, str]:
    testi = {}
    for nome, url in DOC.items():
        p = RAW / nome
        if not p.exists() or p.stat().st_size < 10_000:
            scarica(url, nome)
        testi[nome] = testo_pdf(p)
    errori = [(f, s) for f, s in CONTROLLI if _norm(s) not in _norm(testi[f])]
    for f, s in errori:
        print(f"CONTROLLO FALLITO in {f}: «{s}»")
    if errori:
        raise SystemExit("cifre trascritte non trovate nei PDF: verificare prima di usare le serie")
    print(f"controlli sulle trascrizioni: {len(CONTROLLI)} superati")
    return testi


def _nome(x: str) -> str:
    x = re.sub(r"\s*\(.*?\)", "", x).replace("’", "'").replace("�", "'").strip()
    return {"Forl'": "Forlì", "Forli": "Forlì"}.get(x, x)


NUM = re.compile(r"^-?[\d.]+(,\d+)?$|^-$|^n\.d\.$")


def _tabella(righe: list[str], titolo: str, n: int) -> pd.DataFrame:
    """Legge una tabella dell'allegato statistico: una riga con il nome della sede seguita da n numeri."""
    i = next(k for k, x in enumerate(righe) if x.startswith(titolo))
    j = next((k for k in range(i + 1, len(righe)) if righe[k].startswith("TAB. ")), len(righe))
    L, out, k = righe[i:j], [], 0
    while k < len(L):
        if L[k] and not NUM.match(L[k]) and k + n < len(L) and all(NUM.match(v) for v in L[k + 1:k + 1 + n]):
            vals = [float(v.replace(".", "").replace(",", ".")) if v not in ("-", "n.d.") else None for v in L[k + 1:k + 1 + n]]
            out.append([_nome(L[k])] + vals)
            k += n + 1
        else:
            k += 1
    return pd.DataFrame(out)


# --- 1. Contenzioso tributario per sede e regione (lettura automatica) ---------------------------------------------

def contenzioso(t: str) -> None:
    righe = [x.strip() for x in t.split("\n")]
    a = _tabella(righe, "TAB. 7.1 -", 6)
    a.columns = ["sede", "pendenti_2023", "pervenuti_2024", "definiti_2024", "pendenti_2024", "var_n", "var_pct"]
    b = _tabella(righe, "TAB. 7.13", 5)
    b.columns = ["sede", "tmp_2020", "tmp_2021", "tmp_2022", "tmp_2023", "tmp_2024"]
    s = a[a.sede != "Totale"].merge(b[b.sede != "TMp complessivo"], on="sede", how="left")
    s["regione"] = s.sede.map(SEDE2REG)
    if s.regione.isna().any() or len(s) != 103:
        raise SystemExit(f"sedi non riconosciute: {s[s.regione.isna()].sede.tolist()} (lette {len(s)})")
    s["disposition_time_gg"] = (s.pendenti_2024 / s.definiti_2024 * 365).round(0)
    s["grado"] = "primo"
    salva(s.drop(columns=["var_n", "var_pct"]), "10d_contenzioso_cgt1_sedi", FONTE_MEF + ", allegato statistico tab. 7.1 e 7.13",
          URL["mef_contenzioso_2024"], "103 Corti di primo grado; tempo medio del processo (TMp) in giorni dal deposito alla "
          "definizione; disposition time = pendenti 31/12/2024 / definiti 2024 x 365 (calcolo GovernAI)", area=AREA)

    s["tmp_x_def"] = s.tmp_2024 * s.definiti_2024
    r1 = s.groupby("regione").agg(pervenuti_2024=("pervenuti_2024", "sum"), definiti_2024=("definiti_2024", "sum"),
                                  pendenti_2024=("pendenti_2024", "sum"), tmp_x_def=("tmp_x_def", "sum"),
                                  tmp_min=("tmp_2024", "min"), tmp_max=("tmp_2024", "max")).reset_index()
    r1["tmp_2024_gg"] = (r1.tmp_x_def / r1.definiti_2024).round(0)
    r1["disposition_time_gg"] = (r1.pendenti_2024 / r1.definiti_2024 * 365).round(0)
    r1["quota_pervenuti_pct"] = (r1.pervenuti_2024 / r1.pervenuti_2024.sum() * 100).round(1)
    r1["grado"] = "primo"
    c = _tabella(righe, "TAB. 7.2 -", 6)
    c.columns = ["regione", "pendenti_2023", "pervenuti_2024", "definiti_2024", "pendenti_2024", "var_n", "var_pct"]
    d = _tabella(righe, "TAB. 7.14", 5)
    d.columns = ["regione", "tmp_2020", "tmp_2021", "tmp_2022", "tmp_2023", "tmp_2024_gg"]
    r2 = c.merge(d, on="regione")
    r2["disposition_time_gg"] = (r2.pendenti_2024 / r2.definiti_2024 * 365).round(0)
    r2["quota_pervenuti_pct"] = (r2.pervenuti_2024 / r2.pervenuti_2024.sum() * 100).round(1)
    r2["grado"] = "secondo"
    col = ["grado", "regione", "pervenuti_2024", "definiti_2024", "pendenti_2024", "tmp_2024_gg", "disposition_time_gg", "quota_pervenuti_pct"]
    reg = pd.concat([r1[col + ["tmp_min", "tmp_max"]], r2[col]], ignore_index=True)
    reg["area"] = reg.regione.map(lambda x: "Mezzogiorno" if x in MEZZOGIORNO else "Centro-Nord")
    # sintesi per area e Italia (tempi pesati con i definiti)
    sint = []
    for g, x in reg.groupby("grado"):
        for nome, y in list(x.groupby("area")) + [("Italia", x)]:
            sint.append({"grado": g, "regione": nome, "area": nome, "pervenuti_2024": y.pervenuti_2024.sum(),
                         "definiti_2024": y.definiti_2024.sum(), "pendenti_2024": y.pendenti_2024.sum(),
                         "tmp_2024_gg": round((y.tmp_2024_gg * y.definiti_2024).sum() / y.definiti_2024.sum()),
                         "disposition_time_gg": round(y.pendenti_2024.sum() / y.definiti_2024.sum() * 365),
                         "quota_pervenuti_pct": round(y.pervenuti_2024.sum() / x.pervenuti_2024.sum() * 100, 1)})
    reg = pd.concat([reg, pd.DataFrame(sint)], ignore_index=True)
    salva(reg, "10d_contenzioso_regioni", FONTE_MEF + ", allegato statistico tab. 7.1, 7.2, 7.13, 7.14", URL["mef_contenzioso_2024"],
          "primo grado: aggregazione GovernAI delle sedi per regione, TMp pesato con le cause definite; secondo grado: dati "
          "per regione della fonte. Per Mezzogiorno, Centro-Nord e Italia il TMp è pesato con i definiti (calcolo GovernAI; "
          "per l'Italia la fonte dà 373 giorni in primo grado e 947 in secondo)", area=AREA)
    print(reg[reg.regione.isin(["Mezzogiorno", "Centro-Nord", "Italia"])].to_string(index=False))


# --- 2. Contenzioso: esiti, valore, anzianità (trascritti) ---------------------------------------------------------

def contenzioso_esiti() -> None:
    r = [
        # indicatore, grado, anno, valore, unità, pagina
        ("esito favorevole all'ufficio", "primo e secondo", 2022, 51.7, "% definiti", "p. 9"),
        ("esito favorevole all'ufficio", "primo e secondo", 2023, 49.0, "% definiti", "p. 9"),
        ("esito favorevole all'ufficio", "primo e secondo", 2024, 47.7, "% definiti", "p. 9"),
        ("esito favorevole al contribuente", "primo e secondo", 2022, 28.0, "% definiti", "p. 9"),
        ("esito favorevole al contribuente", "primo e secondo", 2023, 28.5, "% definiti", "p. 9"),
        ("esito favorevole al contribuente", "primo e secondo", 2024, 28.3, "% definiti", "p. 9"),
        ("esito favorevole all'ufficio", "primo", 2024, 47.8, "% definiti", "p. 27"),
        ("esito favorevole al contribuente", "primo", 2024, 28.8, "% definiti", "p. 27"),
        ("esito favorevole all'ufficio", "secondo", 2024, 47.4, "% definiti", "p. 27"),
        ("esito favorevole al contribuente", "secondo", 2024, 27.0, "% definiti", "p. 27"),
        ("valore definito con esito favorevole all'ufficio", "primo", 2024, 7.8, "miliardi", "p. 30"),
        ("valore definito con esito favorevole al contribuente", "primo", 2024, 2.5, "miliardi", "p. 30"),
        ("ricorsi fino a 20.000 euro: quota del numero", "primo", 2024, 76.6, "%", "p. 5"),
        ("ricorsi fino a 20.000 euro: quota del valore", "primo", 2024, 3.2, "%", "p. 5"),
        ("ricorsi oltre 1 milione: quota del numero", "primo", 2024, 1.0, "%", "p. 5"),
        ("ricorsi oltre 1 milione: quota del valore", "primo", 2024, 67.5, "%", "p. 5"),
        ("vince l'ufficio: spese a carico del contribuente", "primo", 2024, 63.2, "% delle sentenze", "p. 31"),
        ("vince il contribuente: spese a carico dell'ufficio", "primo", 2024, 58.3, "% delle sentenze", "p. 31"),
        ("vince l'ufficio: spese a carico del contribuente", "secondo", 2024, 55.6, "% delle sentenze", "p. 32"),
        ("vince il contribuente: spese a carico dell'ufficio", "secondo", 2024, 42.0, "% delle sentenze", "p. 32"),
        ("pendenti da oltre 2 anni (fine 2024)", "primo", 2024, 9.4, "% pendenti", "tab. 12 (1,9+7,6, calcolo)"),
        ("pendenti da oltre 2 anni (fine 2024)", "secondo", 2024, 34.6, "% pendenti", "tab. 12 (7,3+27,3, calcolo)"),
        ("istanze di sospensione decise entro 30 giorni (termine di legge)", "primo", 2024, 6.7, "%", "p. 59"),
        ("tempo medio di decisione delle istanze di sospensione", "primo", 2024, 109, "giorni", "p. 59"),
        ("tempo medio del processo, giudice monocratico (liti fino a 5.000 euro)", "primo", 2024, 168.2, "giorni", "tab. 6.2.2"),
        ("tempo medio del processo, collegio (liti oltre 5.000 euro)", "primo", 2024, 194.5, "giorni", "tab. 6.2.2"),
        ("giudici tributari in servizio (31/12/2024)", "primo e secondo", 2024, 2107, "persone", "tab. 42"),
        ("magistrati tributari professionali entrati (interpello l. 130/2022) su 576 posti", "primo e secondo", 2024, 22, "persone", "p. 43"),
        ("ricorsi di primo grado 2025 rispetto al 2024", "primo", 2025, -15, "%", "p. 12 (dato provvisorio)"),
    ]
    df = pd.DataFrame(r, columns=["indicatore", "grado", "anno", "valore", "unita", "pagina"])
    salva(df, "10d_contenzioso_esiti", FONTE_MEF, URL["mef_contenzioso_2024"],
          "trascritto dal PDF (pagine della numerazione interna); 'altri esiti' = giudizio intermedio, conciliazione, estinzione", area=AREA)


# --- 3. Controlli fiscali per tipo di contribuente (trascritti) ----------------------------------------------------

def controlli() -> None:
    # Tav. 4.24 (numero, MIA, mediana) e tav. 4.34-4.38 (esiti degli accertamenti ordinari 2025)
    t = pd.DataFrame([
        # tipo, accertamenti, MIA mln, mediana MIA euro, soggetti, deflativi, impugnati, inerzia, non ancora, altro, importo inerzia mln
        ("Grandi contribuenti (ricavi >= 100 mln)", 1650, 2777, 146782, 718, 983, 355, 35, 90, 187, 247.41),
        ("Imprese medie (5,2-100 mln)", 8287, 4824, 58685, 4945, 4119, 1398, 533, 735, 1502, 686.90),
        ("Imprese piccole (fino a 5,2 mln)", 79719, 5626, 13144, 58407, 18192, 5558, 24500, 20681, 10788, 2450.9),
        ("Professionisti e lavoratori autonomi", 22628, 376, 5006, 18844, 7124, 1129, 5900, 3897, 4567, 124.5),
        ("Totale accertamenti ordinari", 223647, 15707, 4001, 210482, 65665, 13095, 64591, 46837, 33459, 3988.8),
    ], columns=["tipo", "accertamenti", "mia_mln", "mia_mediana_euro", "soggetti", "definiti_deflativi", "impugnati",
                "definiti_inerzia", "non_ancora_definiti", "altro", "mia_inerzia_mln"])
    t["quota_inerzia_pct"] = (t.definiti_inerzia / t.accertamenti * 100).round(1)
    t["quota_impugnati_pct"] = (t.impugnati / t.accertamenti * 100).round(1)
    t["quota_deflativi_pct"] = (t.definiti_deflativi / t.accertamenti * 100).round(1)
    t["quota_accertamenti_pct"] = (t.accertamenti / 223647 * 100).round(1)
    t["quota_mia_pct"] = (t.mia_mln / 15707 * 100).round(1)
    salva(t, "10d_controlli_tipologia_2025", FONTE_CDC + ", tav. 4.24, 4.34-4.38", URL["cdc_rendiconto_2025_vol1"],
          "accertamenti ordinari II.DD., IVA, IRAP eseguiti nel 2025; MIA = maggiore imposta accertata; per i professionisti "
          "numero e MIA della tav. 4.38 (22.628), la tav. 4.24 riporta 22.617 e 347 mln; quote calcolate da GovernAI", area=AREA)

    f = pd.DataFrame([
        ("0 (esito negativo o annullato)", 23972), ("0-52", 587), ("52-516", 10111), ("516-2.582", 58645),
        ("2.582-5.164", 28967), ("5.164-25.823", 56294), ("25.823-51.646", 18552), ("51.646-185.925", 17731),
        ("185.925-516.457", 5349), ("516.457-2.582.284", 2820), ("2.582.284-5.164.569", 330),
        ("5.164.569-25.822.845", 257), ("oltre 25.822.845", 32)], columns=["fascia_mia_euro", "accertamenti_ordinari"])
    f["quota_pct"] = (f.accertamenti_ordinari / f.accertamenti_ordinari.sum() * 100).round(1)
    salva(f, "10d_controlli_fasce_mia_2025", FONTE_CDC + ", tav. 4.20", URL["cdc_rendiconto_2025_vol1"],
          "accertamenti ordinari 2025 per fascia di maggiore imposta accertata; esiti negativi o annullati in autotutela: "
          "16,9% (9,5% nel 2024); somma = 223.647", area=AREA)

    isa = pd.DataFrame([
        ("Locazione e compravendita di immobili", 178892, 2837), ("Costruzioni", 127317, 5839),
        ("Studi medici e laboratori di analisi", 112632, 1411), ("Installazione di impianti", 111260, 2648),
        ("Ristorazione", 97601, 3301), ("Intermediari del commercio", 96783, 3819),
        ("Bar, gelaterie, pasticcerie", 92848, 2211), ("Intonacatura e finiture edili", 92350, 3749),
        ("Commercialisti e ragionieri", 72868, 2336), ("Studi legali", 69361, 2422),
        ("Totale soggetti ISA", 2732989, 103449)], columns=["attivita", "contribuenti_isa", "controllati_2025"])
    isa["probabilita_controllo_pct"] = (isa.controllati_2025 / isa.contribuenti_isa * 100).round(1)
    isa["anni_attesi_tra_due_controlli"] = (isa.contribuenti_isa / isa.controllati_2025).round(0)
    salva(isa, "10d_controlli_frequenza_isa_2025", FONTE_CDC + ", tav. 4.25", URL["cdc_rendiconto_2025_vol1"],
          "contribuenti ISA del periodo d'imposta 2022; 'anni attesi' = inverso della frequenza (calcolo GovernAI, "
          "ipotesi di selezione casuale: non lo è)", area=AREA)


# --- 4. Rimborsi IVA per regione e serie (trascritti) --------------------------------------------------------------

def rimborsi() -> None:
    reg = pd.DataFrame([
        ("Centro operativo di Pescara", 1049919790, 56), ("Abruzzo", 708992010, 80), ("Basilicata", 94098700, 82),
        ("Calabria", 108179290, 65), ("Campania", 965389449, 73), ("Emilia Romagna", 2245587257, 64),
        ("Friuli Venezia Giulia", 279286304, 44), ("Lazio", 3079963355, 66), ("Liguria", 518883333, 78),
        ("Lombardia", 5904299400, 78), ("Marche", 194334095, 59), ("Molise", 33826731, 72),
        ("Piemonte", 1384516193, 68), ("Puglia", 478198548, 61), ("Sardegna", 192579575, 59),
        ("Sicilia", 341939539, 68), ("Toscana", 1009397368, 55), ("Trento", 250097484, 59),
        ("Bolzano", 417733347, 83), ("Umbria", 185862105, 57), ("Valle d'Aosta", 22648955, 76),
        ("Veneto", 1366019397, 68), ("Italia", 20831752226, 68)],
        columns=["regione", "erogato_euro", "giorni_domanda_liquidazione"])
    reg["giorni_liquidazione_pagamento"] = 7
    reg["giorni_totali_medi"] = reg.giorni_domanda_liquidazione + 7
    reg["entro_90_giorni_in_media"] = reg.giorni_totali_medi <= 90
    salva(reg, "10d_rimborsi_iva_regioni_2025", FONTE_CDC + ", tav. 1.22 (dati Agenzia delle entrate)", URL["cdc_rendiconto_2025_vol1"],
          "solo rimborsi IVA erogati nel 2025: tempi medi, non la distribuzione; i rimborsi ancora in istruttoria o negati "
          "non entrano nella media. Il totale nazionale dei giorni tra liquidazione e pagamento non è dato (7 in ogni regione)", area=AREA)

    s = pd.DataFrame([
        (2023, 99780, 18639.4, 100001, 17908.5, 22189.6, 4280.9, 107929.8),
        (2024, 99652, 19280.9, 102206, 19471.4, 24037.6, 4566.0, 118689.0),
        (2025, 98372, 19735.7, 103188, 20831.8, 26109.1, 5277.2, 123894.0)],
        columns=["anno", "iva_richiesti_n", "iva_richiesti_mln", "iva_erogati_n", "iva_erogati_mln",
                 "rimborsi_totali_mln", "rimborsi_imposte_dirette_mln", "compensazioni_f24_mln"])
    salva(s, "10d_rimborsi_serie", FONTE_CDC + ", tav. 1.21 e 1.23", URL["cdc_rendiconto_2025_vol1"],
          "importi richiesti solo quota capitale, erogati con interessi: gli interessi pagati non sono separati", area=AREA)


# --- 5. Riscossione: magazzino, debitori, definizioni agevolate (trascritti) ---------------------------------------

def riscossione() -> None:
    d = pd.DataFrame([
        ("Persone fisiche senza attività economica", 15.53, 298.11, 19196),
        ("Persone fisiche con attività economica", 2.82, 154.86, 54915),
        ("Società di persone", 0.86, 73.75, 85756),
        ("Società di capitali", 1.69, 662.88, 392237),
        ("Altri (cooperative, enti, associazioni)", 0.88, 83.31, 94670),
        ("Totale", 21.78, 1272.90, None)], columns=["debitore", "contribuenti_mln", "carico_residuo_mld", "carico_procapite_euro"])
    d["quota_contribuenti_pct"] = (d.contribuenti_mln / 21.78 * 100).round(1)
    d["quota_carico_pct"] = (d.carico_residuo_mld / 1272.90 * 100).round(1)
    salva(d, "10d_magazzino_debitori", FONTE_COMM + ", figura 6", URL["commissione_magazzino_2025"],
          "carichi affidati 2000-2024, dati al 31/1/2025; tasso di riscossione sul carico affidato: persone giuridiche 7,6%, "
          "persone fisiche con attività 13,6%, media 9,6% (fig. 16)", area=AREA)

    m = pd.DataFrame([
        ("Carico affidato 2000-2025", 1957.0), ("Sgravi e annullamenti", 431.4), ("Riscosso", 194.7),
        ("Carico residuo contabile", 1331.0), ("di cui sospeso", 46.7), ("di cui procedure concorsuali", 149.3),
        ("di cui deceduti e ditte cessate", 254.2), ("di cui nullatenenti", 137.9),
        ("di cui già sottoposti ad azione cautelare o esecutiva", 609.9), ("di cui rate a scadere su dilazioni", 40.0),
        ("Magazzino residuo lavorabile", 93.1)], columns=["voce", "miliardi"])
    m["quota_residuo_pct"] = (m.miliardi / 1331.0 * 100).round(1)
    salva(m, "10d_magazzino_composizione_2025", FONTE_CDC + ", tav. 4.83 (dati AdE-Riscossione al 31/12/2025)",
          URL["cdc_rendiconto_2025_vol1"], "quota sul carico residuo contabile calcolata da GovernAI", area=AREA)

    r = pd.DataFrame([
        ("Prima rottamazione (DL 193/2016)", "2000-2016", 1.71, 28.0, 19.7, 9.3, 53),
        ("Rottamazione-bis (DL 148/2017)", "gen.-set. 2017", 0.97, 12.9, 9.3, 3.0, 68),
        ("Rottamazione-ter (DL 119/2018)", "2000-2017", 1.63, 39.8, 29.4, 8.9, 70),
        ("Saldo e stralcio (L. 145/2018)", "2000-2017", 0.43, 8.1, 1.4, 0.8, 45),
        ("Rottamazione-quater (L. 197/2022)", "2000-giu. 2022", 3.05, 81.0, 52.8, 12.2, 49)],
        columns=["misura", "carichi", "contribuenti_mln", "carichi_domanda_mld", "dovuto_mld", "riscosso_fine2024_mld", "decadenza_pct"])
    r["riscosso_su_carichi_pct"] = (r.riscosso_fine2024_mld / r.carichi_domanda_mld * 100).round(1)
    salva(r, "10d_rottamazioni", FONTE_COMM + ", figura 3 (elaborazione AdE-Riscossione, audizione al Senato del 25/3/2025)",
          URL["commissione_magazzino_2025"], "importi in miliardi; decadenza = importo non pagato / importo dovuto (per la "
          "quater: rate 2023-2024). Le definizioni agevolate valgono il 19% di tutto il riscosso 2000-2024 (34,2 mld su 180,3)", area=AREA)


# --- 6. Diritti, adempimento, confronti internazionali (trascritti) ------------------------------------------------

def adempimento() -> None:
    r = [
        ("Concordato preventivo biennale 2024-25: aderenti ISA", 460922, "persone", FONTE_CDC + ", tav. 4.31", URL["cdc_rendiconto_2025_vol1"]),
        ("Concordato preventivo biennale 2024-25: quota dei soggetti ISA", 16.8, "%", FONTE_CDC + ", tav. 4.31", URL["cdc_rendiconto_2025_vol1"]),
        ("Concordato preventivo biennale 2025-26: nuovi aderenti ISA (al 12/3/2026)", 59306, "persone", FONTE_CDC + ", tav. 4.31", URL["cdc_rendiconto_2025_vol1"]),
        ("Gettito atteso dal concordato 2024-25 (relazione tecnica)", 1.8, "miliardi", FONTE_CDC + ", par. 4.1.3.6", URL["cdc_rendiconto_2025_vol1"]),
        ("Adempimento collaborativo: imprese ammesse nel 2025", 79, "imprese", FONTE_CDC + ", par. 3.5.1", URL["cdc_rendiconto_2025_vol1"]),
        ("Adempimento collaborativo: imprese potenzialmente interessate", 3232, "imprese", FONTE_CDC + ", par. 3.5.1", URL["cdc_rendiconto_2025_vol1"]),
        ("Adempimento collaborativo: imprese ammesse dal 2017 (comunicato AdE)", 221, "imprese", "Agenzia delle entrate, comunicato 25/3/2026", URL["ade_risultati_2025"]),
        ("ISORA 2023: arretrati fiscali in % delle entrate nette, Italia", 180.8, "%", "Commissione europea, Mind the Gap Report, Italia (SWD(2025) 421)", URL["ce_mind_the_gap_italia_2025"]),
        ("ISORA 2023: arretrati fiscali in % delle entrate nette, media UE", 30.7, "%", "Commissione europea, Mind the Gap Report, Italia (SWD(2025) 421)", URL["ce_mind_the_gap_italia_2025"]),
        ("ISORA 2023: arretrati riscuotibili in % degli arretrati, Italia", 5.0, "%", "Commissione europea, Mind the Gap Report, Italia (SWD(2025) 421)", URL["ce_mind_the_gap_italia_2025"]),
        ("B-READY 2025: ore l'anno per preparare, dichiarare e pagare le imposte (impresa tipo)", 50, "ore", "Banca mondiale, B-READY 2025, Italia, Taxation", URL["bready_italia_2025"]),
        ("B-READY 2025: imprese che non chiedono il rimborso IVA perché troppo oneroso", 22, "%", "Banca mondiale, B-READY 2025, Italia, Taxation", URL["bready_italia_2025"]),
        ("B-READY 2025: tempo per ottenere un rimborso IVA (corretto per le imprese con problemi)", 5, "settimane", "Banca mondiale, B-READY 2025, Italia, Taxation", URL["bready_italia_2025"]),
        ("B-READY 2025: tempo tra ricorso e decisione in una lite fiscale", 255, "giorni", "Banca mondiale, B-READY 2025, Italia, Taxation", URL["bready_italia_2025"]),
        ("B-READY 2025: durata di una verifica fiscale tipo", 4, "settimane", "Banca mondiale, B-READY 2025, Italia, Taxation", URL["bready_italia_2025"]),
        ("B-READY 2025: punteggio Taxation, quadro regolatorio", 52.53, "punti su 100", "Banca mondiale, B-READY 2025, Italia, Taxation", URL["bready_italia_2025"]),
        ("B-READY 2025: punteggio Taxation, servizi pubblici", 76.18, "punti su 100", "Banca mondiale, B-READY 2025, Italia, Taxation", URL["bready_italia_2025"]),
        ("B-READY 2025: punteggio Taxation, efficienza operativa", 34.72, "punti su 100", "Banca mondiale, B-READY 2025, Italia, Taxation", URL["bready_italia_2025"]),
        ("Riscosso da AdE-Riscossione nel 2025 da debitori sopra 100.000 euro", 57.7, "% del riscosso", "Agenzia delle entrate, comunicato 25/3/2026", URL["ade_risultati_2025"]),
        ("Rimborsi fiscali erogati nel 2025", 26.3, "miliardi", "Agenzia delle entrate, comunicato 25/3/2026", URL["ade_risultati_2025"]),
    ]
    df = pd.DataFrame(r, columns=["indicatore", "valore", "unita", "fonte", "url"])
    salva(df, "10d_adempimento_confronti", "vari (vedi colonne fonte e url)", URL["cdc_rendiconto_2025_vol1"],
          "trascritto dai PDF; il comunicato AdE è letto da una copia pubblicata da lavorosi.it; il punteggio B-READY "
          "efficienza operativa comprende l'aliquota effettiva, che pesa metà del pilastro", area=AREA)


def main() -> int:
    t = documenti()
    contenzioso(t["10d_mef_contenzioso_2024.pdf"])
    contenzioso_esiti()
    controlli()
    rimborsi()
    riscossione()
    adempimento()
    return 0


if __name__ == "__main__":
    sys.exit(main())
