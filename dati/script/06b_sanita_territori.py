"""Area 06 (salute): equità territoriale della sanità, cioè dove abiti e in quale ospedale finisci.

Metodo: si mettono insieme le fonti pubbliche ufficiali più recenti, regione per regione e, dove possibile, ospedale
per ospedale:
- Ministero della Salute, «Monitoraggio dei LEA attraverso il Nuovo Sistema di Garanzia - Relazione 2024» (pubblicata
  il 28/10/2026): punteggi CORE 2021-2024 per area (prevenzione, distrettuale, ospedaliera; soglia di sufficienza 60)
  e valori 2024 di alcuni indicatori (screening oncologici P15C, frattura di femore operata entro 48 ore H13C, tagli
  cesarei primari H17C/H18C, interventi per tumore della mammella in reparti ad alto volume H02Z, rinuncia alle cure
  EO01). Le tabelle del PDF sono immagini: i valori sono trascritti a mano dalle tabelle 3, 4, 5c, 6e, 7a e 7c.
- Agenas, portale statistico, mobilità sanitaria interregionale 2025 (ricoveri e specialistica): il cruscotto è un
  Power BI non scaricabile; i saldi per regione sono trascritti dalla sintesi pubblicata nel 2026 da Quotidiano
  Sanità sui dati Agenas (fonte secondaria di dati primari: da riscontrare sul portale). I saldi dei ricoveri
  sommano a -50 milioni e non a zero: la differenza è attribuibile, verosimilmente, agli ospedali fuori dai
  servizi regionali (Bambino Gesù, ACISMOM), che la sintesi non riporta.
- Istat, Rapporto BES 2026, capitolo Salute, tavola «Indicatori per regione»: speranza di vita e speranza di vita in
  buona salute 2025, mortalità evitabile 0-74 anni e mortalità infantile 2023 (trascritti dal PDF).
- Agenas, Programma Nazionale Esiti (PNE) edizione 2025, dati 2024: strutture sopra le soglie di volume (DM 70/2015 o
  letteratura) e quota di casi trattati in strutture ad alto volume (testo e tabella 1). I dati ospedale per ospedale
  sono consultabili sul sito PNE ma non pubblicati come file scaricabile: qui si usano i totali del rapporto.
- Eurostat hlth_cd_apr: mortalità evitabile (prevenibile e trattabile) Italia e UE, scaricata in diretta; Eurostat
  demo_r_d2jan: popolazione per regione al 1/1/2025, per i valori per abitante.
Infine, come per i tribunali (07e_giustizia_sla.py), si conta quante regioni rispetterebbero oggi alcuni standard
candidati e quanta popolazione vi abita. Le soglie sono ipotesi di lavoro, non norme (salvo dove indicato).

Esecuzione: python 06b_sanita_territori.py   (dalla cartella dati/script)
Scrive dati/serie/06b_*.csv e li registra in _registro_06b.csv.
"""
from __future__ import annotations

import sys

import pandas as pd

from fonti import eurostat, salva

AREA = "06b"
URL_NSG = "https://storagehub.homnya.net/cmsimage/2026/11/monitoraggio-nsg_2024.pdf"
FONTE_NSG = "Ministero della Salute, Monitoraggio dei LEA attraverso il Nuovo Sistema di Garanzia - Relazione 2024"
URL_MOB = "https://stat.agenas.it/web/index.php?r=public%2Findex&report=41; https://www.quotidianosanita.it/?p=154999"
FONTE_MOB = "Agenas, portale statistico, mobilità sanitaria interregionale 2025 (sintesi di Quotidiano Sanità, 2026)"
URL_BES = "https://www.istat.it/wp-content/uploads/2026/10/01-Salute.pdf"
FONTE_BES = "Istat, Rapporto BES 2026, cap. 1 Salute, Indicatori per regione e ripartizione geografica"
URL_PNE = "https://certifico.com/component/attachments/download/46442; https://pne.agenas.it/"
FONTE_PNE = "Agenas, Programma Nazionale Esiti, edizione 2025 (dati 2024)"

# Regioni nell'ordine delle tabelle NSG, con codice NUTS 2 e ripartizione
REGIONI = [
    ("Piemonte", "ITC1", "Nord"), ("Valle d'Aosta", "ITC2", "Nord"), ("Lombardia", "ITC4", "Nord"),
    ("PA Bolzano", "ITH1", "Nord"), ("PA Trento", "ITH2", "Nord"), ("Veneto", "ITH3", "Nord"),
    ("Friuli-Venezia Giulia", "ITH4", "Nord"), ("Liguria", "ITC3", "Nord"), ("Emilia-Romagna", "ITH5", "Nord"),
    ("Toscana", "ITI1", "Centro"), ("Umbria", "ITI2", "Centro"), ("Marche", "ITI3", "Centro"), ("Lazio", "ITI4", "Centro"),
    ("Abruzzo", "ITF1", "Mezzogiorno"), ("Molise", "ITF2", "Mezzogiorno"), ("Campania", "ITF3", "Mezzogiorno"),
    ("Puglia", "ITF4", "Mezzogiorno"), ("Basilicata", "ITF5", "Mezzogiorno"), ("Calabria", "ITF6", "Mezzogiorno"),
    ("Sicilia", "ITG1", "Mezzogiorno"), ("Sardegna", "ITG2", "Mezzogiorno"),
]
NOMI = [r[0] for r in REGIONI]

# NSG, punteggi CORE per area: (prevenzione, distrettuale, ospedaliera). Tabella 4 (2021-2023) e tabella 3 (2024).
NSG = {
    2021: [(86, 84, 81), (45, 49, 53), (87, 93, 85), (52, 68, 81), (93, 79, 97), (85, 96, 85), (85, 79, 78),
           (73, 86, 74), (91, 96, 94), (91, 95, 88), (92, 74, 82), (83, 89, 86), (81, 78, 77), (78, 68, 69),
           (83, 65, 49), (78, 58, 63), (68, 62, 80), (80, 64, 64), (53, 49, 59), (46, 62, 75), (62, 49, 59)],
    2022: [(89, 87, 87), (48, 47, 55), (90, 95, 86), (54, 77, 75), (94, 76, 98), (94, 96, 91), (71, 73, 75),
           (61, 87, 77), (96, 96, 94), (87, 96, 92), (80, 84, 84), (61, 91, 91), (74, 72, 81), (49, 62, 73),
           (51, 61, 68), (70, 56, 69), (76, 70, 80), (68, 62, 78), (37, 35, 64), (47, 58, 78), (47, 50, 69)],
    2023: [(93, 90, 87), (77, 35, 53), (95, 76, 86), (58, 82, 62), (98, 83, 97), (98, 96, 94), (81, 81, 73),
           (54, 85, 80), (97, 89, 92), (95, 95, 96), (93, 80, 84), (74, 83, 91), (63, 68, 85), (54, 45, 83),
           (58, 73, 62), (62, 72, 72), (74, 69, 85), (68, 52, 69), (68, 40, 69), (49, 44, 80), (65, 67, 60)],
    2024: [(95, 90, 87), (86, 64, 63), (96, 89, 85), (59, 83, 64), (98, 79, 94), (96, 95, 97), (88, 85, 75),
           (93, 84, 73), (97, 94, 91), (96, 94, 90), (95, 82, 77), (65, 85, 87), (81, 75, 81), (80, 74, 75),
           (70, 62, 60), (61, 80, 68), (85, 76, 81), (70, 64, 71), (66, 52, 71), (49, 73, 74), (81, 65, 66)],
}

# NSG 2024, valori degli indicatori (tabelle 5c, 6e, 7a, 7c). None = non calcolato.
# screening cervice, mammella, colon-retto (% popolazione bersaglio con test di primo livello); femore entro 48 ore (%);
# cesarei primari in maternità <1.000 parti e >=1.000 parti (%); quota interventi mammella in reparti >150 l'anno (%);
# rinuncia a prestazioni per liste d'attesa, distanza o costi (% popolazione, Istat).
IND = [
    (59.7, 53.4, 35.7, 67.25, 16.52, 20.30, 76.46, 8.9), (41.9, 50.2, 64.1, 51.64, 24.93, None, 100.0, 8.0),
    (58.1, 60.0, 47.3, 59.07, 17.82, 19.77, 85.86, 9.7), (31.1, 58.1, 31.4, 69.51, 20.26, 20.86, 55.96, 5.3),
    (90.3, 74.0, 56.2, 78.02, 13.23, 14.08, 100.0, 7.1), (67.5, 65.7, 58.8, 78.51, 16.39, 17.67, 88.13, 7.2),
    (58.4, 59.7, 53.2, 50.94, 13.98, 18.78, 84.23, 7.9), (35.1, 47.8, 29.7, 42.05, 19.65, 25.14, 83.23, 8.9),
    (74.7, 73.9, 55.6, 67.26, 15.47, 17.15, 97.11, 8.0), (63.3, 64.9, 42.3, 60.31, 17.69, 18.50, 98.14, 8.0),
    (64.1, 69.0, 42.1, 46.72, 20.16, 22.87, 100.0, 11.3), (69.7, 40.3, 29.2, 71.37, 21.26, 21.47, 95.24, 10.2),
    (37.9, 42.3, 25.1, 70.10, 22.43, 26.52, 84.34, 11.6), (53.6, 48.4, 26.7, 47.71, 23.85, 22.91, 89.50, 12.2),
    (37.9, 42.7, 23.4, 42.11, 20.58, None, 0.0, 10.6), (28.7, 29.6, 14.3, 52.53, 26.01, 30.34, 73.56, 10.1),
    (65.8, 47.8, 26.1, 63.27, 22.51, 25.39, 92.40, 11.1), (52.2, 56.5, 32.9, 36.77, 19.24, 21.86, 96.26, 11.3),
    (12.2, 15.2, 4.5, 53.99, 21.96, 27.91, 83.53, 11.3), (27.8, 28.9, 14.6, 58.90, 30.28, 28.24, 86.87, 10.1),
    (35.9, 33.0, 19.7, 30.44, 25.69, 25.96, 81.21, 16.0),
]
IND_ITALIA = (51.0, 50.0, 33.3, 60.49, 21.37, 22.28, 86.57, 9.8)
IND_COL = ["screening_cervice_pct", "screening_mammella_pct", "screening_colon_pct", "femore_48h_pct",
           "cesarei_primari_sotto_1000_parti_pct", "cesarei_primari_sopra_1000_parti_pct",
           "mammella_reparti_alto_volume_pct", "rinuncia_cure_pct"]

# Agenas, mobilità 2025: saldo (attrazione meno fuga) in milioni di euro, ricoveri e specialistica ambulatoriale
MOB = {
    "Piemonte": (2.4, -15.1), "Valle d'Aosta": (-8.4, -1.6), "Lombardia": (381.9, 103.9), "PA Bolzano": (-6.5, 1.2),
    "PA Trento": (3.3, -0.1), "Veneto": (108.2, 57.7), "Friuli-Venezia Giulia": (-17.9, 2.8), "Liguria": (-68.5, -13.1),
    "Emilia-Romagna": (412.7, 10.2), "Toscana": (29.8, 17.8), "Umbria": (-30.9, -4.9), "Marche": (-27.4, -18.4),
    "Lazio": (-8.7, 21.0), "Abruzzo": (-61.4, -15.4), "Molise": (11.9, 30.2), "Campania": (-208.5, -41.4),
    "Puglia": (-123.0, -28.3), "Basilicata": (-57.7, -8.4), "Calabria": (-192.4, -44.9), "Sicilia": (-135.3, -39.5),
    "Sardegna": (-53.9, -13.7),
}
# Agenas, ricoveri in mobilità 2025 per tipo: (ricoveri, milioni di euro); il resto è mobilità casuale o apparente
MOB_TIPI = [
    ("Alta complessità", 114150, 1305.0), ("Media e bassa complessità", 351000, 942.0),
    ("DRG a rischio di inappropriatezza", 75740, 145.0), ("Mobilità casuale (vacanze, lavoro)", 105000, 478.0),
    ("Mobilità apparente (domicilio diverso dalla residenza)", 24280, 84.0),
]

# Istat BES 2026: speranza di vita 2025, speranza di vita in buona salute 2025, mortalità evitabile 0-74 anni 2023
# (per 10.000), mortalità infantile 2023 (per 1.000 nati vivi), mortalità per tumore 20-64 anni 2023 (per 10.000)
BES = {
    "Piemonte": (83.6, 59.2, 16.7, 2.3, 7.7), "Valle d'Aosta": (83.7, 59.4, 15.1, 2.8, 5.4),
    "Lombardia": (84.3, 60.2, 14.6, 2.7, 7.0), "PA Bolzano": (84.5, 67.9, 13.3, 1.9, 5.8),
    "PA Trento": (85.0, 62.7, 13.2, 3.2, 6.1), "Veneto": (84.4, 61.4, 13.3, 2.2, 6.4),
    "Friuli-Venezia Giulia": (84.1, 62.1, 15.6, 2.1, 6.8), "Liguria": (83.7, 60.8, 15.6, 2.2, 7.4),
    "Emilia-Romagna": (84.2, 58.9, 14.4, 2.1, 6.8), "Toscana": (84.3, 61.7, 13.8, 2.1, 6.9),
    "Umbria": (84.1, 59.6, 14.5, 2.9, 6.5), "Marche": (84.4, 60.4, 13.9, 2.3, 6.8), "Lazio": (83.6, 59.1, 17.0, 2.5, 7.6),
    "Abruzzo": (83.7, 60.6, 16.9, 2.5, 7.5), "Molise": (82.6, 58.4, 18.1, 2.4, 7.8),
    "Campania": (82.1, 56.9, 20.6, 3.3, 9.2), "Puglia": (83.5, 57.8, 16.2, 2.4, 7.6),
    "Basilicata": (83.1, 54.9, 15.6, 2.2, 7.6), "Calabria": (82.9, 52.6, 18.7, 2.6, 8.0),
    "Sicilia": (82.6, 55.9, 17.6, 3.7, 7.8), "Sardegna": (83.1, 56.6, 17.6, 1.8, 8.2),
}
BES_ITALIA = (83.7, 59.1, 16.0, 2.6, 7.4)

# PNE 2025, dati 2024: (procedura, soglia l'anno, base della soglia, strutture sopra 2015, totale 2015,
# sopra 2024, totale 2024, % casi in strutture sopra soglia 2015, idem 2024, casi 2024)
PNE = [
    ("Tumore della mammella", 150, "DM 70/2015", 123, 717, 168, 415, 68, 85, 67442),
    ("Tumore della mammella (soglia PNE 135)", 135, "PNE, DM 70 con tolleranza 10%", 139, 717, 192, 415, 72, 90, 67442),
    ("Tumore del colon", 50, "letteratura", 175, 759, 192, 656, 63, 68, 26404),
    ("Tumore della prostata", 50, "letteratura", 84, 443, 137, 352, 63, 82, 21347),
    ("Tumore del polmone", 96, "letteratura", 42, 227, 51, 169, 66, 75, 14709),
    ("Tumore del retto", 50, "letteratura", 30, 635, 16, 527, 30, 22, 7198),
    ("Resezione del pancreas per tumore", 50, "letteratura", 10, 299, 17, 214, 38, 54, 3920),
    ("Bypass aorto-coronarico isolato", 200, "DM 70/2015", 23, None, 15, None, 41, 29, None),
    ("Colecistectomia laparoscopica", 100, "DM 70/2015", 394, None, 436, None, None, 84, None),
    ("Parti (punti nascita)", 1000, "DM 70/2015 e Accordo 2010", None, 530, None, 406, None, 63, 369295),
]


def nsg() -> pd.DataFrame:
    righe = []
    for anno, valori in NSG.items():
        for (nome, _, rip), punti in zip(REGIONI, valori):
            for area, p in zip(["prevenzione", "distrettuale", "ospedaliera"], punti):
                righe.append({"anno": anno, "regione": nome, "ripartizione": rip, "area": area, "punteggio": p,
                              "sotto_soglia_60": p < 60})
    return pd.DataFrame(righe)


def popolazione() -> pd.Series:
    """Popolazione al 1° gennaio dell'ultimo anno disponibile per regione (Eurostat demo_r_d2jan)."""
    d = eurostat("demo_r_d2jan", sex="T", age="TOTAL", unit="NR", geo=[r[1] for r in REGIONI], since="2024")
    d = d[d.time == d.time.max()]
    print("Popolazione Eurostat al 1° gennaio", d.time.max())
    return d.set_index("geo").valore.rename(index={r[1]: r[0] for r in REGIONI}).reindex(NOMI)


def regioni(pop: pd.Series) -> pd.DataFrame:
    t = pd.DataFrame(IND, columns=IND_COL)
    t.insert(0, "regione", NOMI)
    t.insert(1, "ripartizione", [r[2] for r in REGIONI])
    t["popolazione_2025"] = pop.values
    p24 = pd.DataFrame(NSG[2024], columns=["nsg_prevenzione", "nsg_distrettuale", "nsg_ospedaliera"])
    t = pd.concat([t, p24], axis=1)
    t["nsg_minimo"] = p24.min(axis=1)
    t["mob_saldo_ricoveri_mln"] = [MOB[n][0] for n in NOMI]
    t["mob_saldo_specialistica_mln"] = [MOB[n][1] for n in NOMI]
    t["mob_saldo_totale_mln"] = t.mob_saldo_ricoveri_mln + t.mob_saldo_specialistica_mln
    t["mob_saldo_euro_per_abitante"] = (t.mob_saldo_totale_mln * 1e6 / t.popolazione_2025).round(1)
    bes = pd.DataFrame([BES[n] for n in NOMI], columns=["speranza_vita_2025", "speranza_vita_buona_salute_2025",
                                                        "mortalita_evitabile_0_74_per10000_2023",
                                                        "mortalita_infantile_per1000_2023",
                                                        "mortalita_tumore_20_64_per10000_2023"])
    return pd.concat([t, bes], axis=1)


def standard(t: pd.DataFrame) -> pd.DataFrame:
    """Quante regioni (e quanta popolazione) rispettano oggi alcuni standard candidati."""
    it = dict(zip(IND_COL, IND_ITALIA))
    cand = [
        ("LEA sufficienti in tutte e tre le aree (NSG >= 60)", "norma: soglia di adempienza NSG", t.nsg_minimo >= 60),
        ("LEA buoni in tutte e tre le aree (NSG >= 80)", "ipotesi GovernAI", t.nsg_minimo >= 80),
        ("Screening mammografico >= 60% della popolazione bersaglio", "ipotesi; l'UE raccomanda adesione >= 70%",
         t.screening_mammella_pct >= 60),
        ("Tre screening tutti sopra la media italiana (51 / 50 / 33,3%)", "ipotesi GovernAI",
         (t.screening_cervice_pct >= it["screening_cervice_pct"]) & (t.screening_mammella_pct >= it["screening_mammella_pct"])
         & (t.screening_colon_pct >= it["screening_colon_pct"])),
        ("Femore operato entro 48 ore in almeno il 60% degli anziani", "norma: DM 70/2015 (per struttura)",
         t.femore_48h_pct >= 60),
        ("Cesarei primari <= 15% (<1.000 parti) e <= 25% (>=1.000 parti)", "norma: DM 70/2015",
         (t.cesarei_primari_sotto_1000_parti_pct <= 15) & (t.cesarei_primari_sopra_1000_parti_pct.fillna(0) <= 25)),
        ("Mammella: >= 90% degli interventi in reparti con oltre 150 casi", "ipotesi; DM 70/2015 fissa la soglia di reparto",
         t.mammella_reparti_alto_volume_pct >= 90),
        ("Rinuncia alle cure <= 9% della popolazione", "ipotesi GovernAI (media Italia 9,8%)", t.rinuncia_cure_pct <= 9),
        ("Saldo di mobilità non peggiore di -20 euro per abitante", "ipotesi GovernAI", t.mob_saldo_euro_per_abitante >= -20),
        ("Speranza di vita in buona salute >= media italiana (59,1 anni)", "ipotesi GovernAI",
         t.speranza_vita_buona_salute_2025 >= 59.1),
    ]
    sud = t.ripartizione == "Mezzogiorno"
    pop = t.popolazione_2025
    righe = []
    for nome, base, ok in cand:
        righe.append({"standard": nome, "base": base, "regioni_che_lo_rispettano": int(ok.sum()), "su": len(t),
                      "regioni_mezzogiorno_che_lo_rispettano": int((ok & sud).sum()), "su_mezzogiorno": int(sud.sum()),
                      "quota_popolazione_coperta_pct": round(100 * pop[ok].sum() / pop.sum(), 1),
                      "quota_popolazione_mezzogiorno_coperta_pct": round(100 * pop[ok & sud].sum() / pop[sud].sum(), 1),
                      "regioni_che_non_lo_rispettano": ", ".join(t.regione[~ok])})
    return pd.DataFrame(righe)


def pne() -> pd.DataFrame:
    d = pd.DataFrame(PNE, columns=["procedura", "soglia_annua", "base_soglia", "strutture_sopra_2015", "strutture_tot_2015",
                                   "strutture_sopra_2024", "strutture_tot_2024", "casi_in_strutture_sopra_pct_2015",
                                   "casi_in_strutture_sopra_pct_2024", "casi_2024"])
    d["strutture_sotto_2024"] = d.strutture_tot_2024 - d.strutture_sopra_2024
    d["casi_in_strutture_sotto_2024_stima"] = (d.casi_2024 * (100 - d.casi_in_strutture_sopra_pct_2024) / 100).round(-1)
    return d


def mortalita_evitabile() -> pd.DataFrame:
    d = eurostat("hlth_cd_apr", unit="RT", sex="T", icd10="TOTAL", geo=["IT", "EU27_2020", "DE", "FR", "ES"], since="2015")
    d = d.pivot_table(index=["geo", "time"], columns="mortalit", values="valore").reset_index()
    d = d.rename(columns={"PRVT": "prevenibile_per100000", "TRT": "trattabile_per100000", "TOTAL": "evitabile_per100000"})
    d.attrs["url"] = "https://ec.europa.eu/eurostat/databrowser/view/hlth_cd_apr/default/table"
    return d


def main() -> int:
    n = nsg()
    salva(n, "06b_nsg_punteggi_regioni", FONTE_NSG + ", tabelle 3 e 4", URL_NSG,
          "punteggi CORE 2021-2024 per area; soglia di sufficienza 60; trascritti dalle tabelle (immagini) del PDF; "
          "l'area distrettuale cambia un indicatore tra 2021-2023 e 2022", area=AREA)

    pop = popolazione()
    t = regioni(pop)
    salva(t, "06b_regioni_equita", f"{FONTE_NSG} (tab. 5c, 6e, 7a, 7c); {FONTE_MOB}; {FONTE_BES}; Eurostat demo_r_d2jan",
          f"{URL_NSG}; {URL_MOB}; {URL_BES}",
          "una riga per regione; NSG 2024; mobilità 2025 (saldo = attrazione - fuga, milioni); BES 2025/2023; "
          "valori trascritti dai PDF; saldi Agenas da sintesi giornalistica, da riscontrare sul portale Agenas", area=AREA)

    s = standard(t)
    salva(s, "06b_standard_regioni", "Elaborazione GovernAI su serie 06b_regioni_equita", URL_NSG,
          "regioni e popolazione che rispettano oggi standard candidati; le soglie sono ipotesi di lavoro salvo dove "
          "indicato come norma", area=AREA)

    mt = pd.DataFrame(MOB_TIPI, columns=["tipo", "ricoveri", "milioni_euro"])
    mt["quota_ricoveri_pct"] = (100 * mt.ricoveri / 671000).round(1)
    mt["quota_spesa_pct"] = (100 * mt.milioni_euro / 2954).round(1)
    salva(mt, "06b_mobilita_tipi_2025", FONTE_MOB, URL_MOB,
          "ricoveri in mobilità interregionale 2025 per complessità; totale 671.000 ricoveri e 2.954 milioni", area=AREA)

    p = pne()
    salva(p, "06b_pne_volumi_strutture", FONTE_PNE + ", cap. «L'assistenza ospedaliera e il DM 70/2015», tab. 1", URL_PNE,
          "strutture sopra soglia di volume e quota di casi; casi in strutture sotto soglia = stima GovernAI "
          "(casi x quota sotto soglia); dati per singolo ospedale consultabili su pne.agenas.it, non scaricati", area=AREA)

    m = mortalita_evitabile()
    salva(m, "06b_mortalita_evitabile_it_ue", "Eurostat hlth_cd_apr", m.attrs["url"],
          "tassi standardizzati per 100.000 abitanti 0-74 anni; Eurostat non pubblica il dato per le regioni italiane",
          area=AREA)

    # Sintesi a schermo
    sud = t.ripartizione == "Mezzogiorno"
    pagato = -t.loc[sud & (t.mob_saldo_totale_mln < 0), "mob_saldo_totale_mln"].sum()
    netto_sud = t.loc[sud, "mob_saldo_totale_mln"].sum()
    print(n[n.anno == 2024].pivot(index="regione", columns="area", values="punteggio").reindex(NOMI).to_string())
    print("\nRegioni sotto 60 in almeno un'area:",
          {a: sorted(n[(n.anno == a) & n.sotto_soglia_60].regione.unique()) for a in NSG})
    print(f"\nMezzogiorno: saldi negativi {pagato:.0f} mln; saldo netto {netto_sud:.0f} mln "
          f"({netto_sud * 1e6 / t.loc[sud, 'popolazione_2025'].sum():.0f} euro per abitante)")
    print(f"Correlazione punteggio NSG minimo - saldo mobilità per abitante: "
          f"{t.nsg_minimo.corr(t.mob_saldo_euro_per_abitante):.2f}")
    print(f"Correlazione speranza di vita in buona salute - screening mammella: "
          f"{t.speranza_vita_buona_salute_2025.corr(t.screening_mammella_pct):.2f}")
    print(t[["regione", "mob_saldo_totale_mln", "mob_saldo_euro_per_abitante", "nsg_minimo",
             "speranza_vita_buona_salute_2025", "mortalita_evitabile_0_74_per10000_2023"]].to_string(index=False))
    print("\n" + s.drop(columns="regioni_che_non_lo_rispettano").to_string(index=False))
    print("\n" + p.to_string(index=False))
    print("\n" + m[m.time >= "2019"].round(0).to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
