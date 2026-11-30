"""Area 10 (Fisco): quanto resta di un euro guadagnato in più. Aliquote marginali effettive, scalini, drenaggio fiscale, incapienti.

Che cosa misura:
1. Aliquote marginali effettive (AME) calcolate con le regole 2026 per tre famiglie tipo, sommando contributi INPS del
   lavoratore, IRPEF con detrazione da lavoro, somma esente e ulteriore detrazione (L. 207/2024), trattamento
   integrativo, addizionali, detrazione per il coniuge a carico, Assegno unico (con ISEE e maggiorazione per il secondo
   percettore), Assegno di inclusione e bonus per le madri lavoratrici:
   a) persona sola con lavoro dipendente, da 0 a 80.000 euro di retribuzione lorda (RAL);
   b) coppia con due figli di 4 e 6 anni: chi lavora già ha una RAL di 28.000 euro, il secondo percettore entra al lavoro
      e la sua RAL va da 0 a 40.000 euro;
   c) madre o padre solo con due figli di 4 e 6 anni, che parte dall'Assegno di inclusione e trova lavoro (0-40.000 euro).
   Il calcolo è statico e «a regime»: suppone che l'ISEE rifletta già il reddito dell'anno. In realtà l'ISEE usa i redditi
   di due anni prima, quindi la perdita di Assegno unico arriva dopo (vedi la nota).
   I parametri IRPEF e INPS vengono da analisi/chi_paga/parametri.yaml e programma/busta_paga.yaml; quelli di Assegno unico,
   ISEE, Assegno di inclusione e bonus madri sono scritti qui sotto con la fonte.
2. Scalini: punti in cui un euro lordo in più fa perdere reddito netto (aliquota marginale oltre il 100%).
3. Aliquota da partecipazione (quanto del primo stipendio si perde in imposte e prestazioni) per il secondo percettore e
   per il genitore solo.
4. Drenaggio fiscale con le regole 2026 non indicizzate: quanta imposta in più paga ogni anno un dipendente se la
   retribuzione cresce solo quanto i prezzi (2% e 5,6%, l'inflazione IPCA di ottobre 2026); valore reale delle soglie IRPEF
   ferme dal 2022 (indice armonizzato dei prezzi Eurostat prc_hicp_aind, scaricato).
5. Confronto internazionale: aliquote da partecipazione e aliquote effettive sull'aumento delle ore (OCSE, modello
   TaxBEN, dataflow DF_PTRSA, DF_PTRCCSA e DF_METR, scaricati via SDMX).
6. Cifre trascritte dai documenti ufficiali (UPB, Banca d'Italia, MEF-DF, INPS): drenaggio fiscale, incapienti,
   trattamento integrativo restituito, aliquote da partecipazione.

Esecuzione: python 10c_fisco_aliquote.py   (dalla cartella dati/script; su Windows con PYTHONIOENCODING=utf-8)
Scrive dati/serie/10c_*.csv e li registra in _registro_10c.csv. Stime GovernAI su famiglie tipo, non microsimulazione.
"""
from __future__ import annotations

import io
import sys
from pathlib import Path

import pandas as pd
import requests
import yaml

from fonti import eurostat, salva

AREA = "10c"
RADICE = Path(__file__).resolve().parents[2]
P = yaml.safe_load((RADICE / "analisi" / "chi_paga" / "parametri.yaml").read_text(encoding="utf-8"))
B = yaml.safe_load((RADICE / "programma" / "busta_paga.yaml").read_text(encoding="utf-8"))["regole_2026"]
H = {"User-Agent": "Mozilla/5.0 (GovernAI ricerca)"}
OCSE = "https://sdmx.oecd.org/public/rest/data/OECD.ELS.JAI,{df},1.0/{chiave}?startPeriod={da}&endPeriod={a}&format=csvfilewithlabels"

# ------------------------------------------------------------------ parametri non presenti negli YAML del progetto
AUU = {  # Assegno unico 2026, circolare INPS n. 7 del 30/1/2026 (importi e soglie rivalutati dell'1,4%)
    "max_mese": 203.80, "min_mese": 58.30, "isee_basso": 17468.51, "isee_alto": 46582.71,
    # Maggiorazione per nuclei con entrambi i genitori titolari di reddito da lavoro (d.lgs. 230/2021, art. 4, c. 8):
    # 30 euro nel 2022 tra ISEE 15.000 e 40.000; qui rivalutata con lo stesso fattore dell'importo base (203,80/175).
    # STIMA: l'importo esatto 2026 è nell'allegato 1 della circolare 7/2026, non letto.
    "magg_secondo_percettore_mese": round(30 * 203.80 / 175, 2),
}
ISEE = {  # DPCM 159/2013, all. 1; L. 199/2025, art. 1, c. 208 (dal 2026, solo per AUU, ADI, SFL, bonus nido); messaggio INPS 799/2026
    "scala": {1: 1.00, 2: 1.57, 3: 2.04, 4: 2.46, 5: 2.85},
    "magg_due_figli": 0.10,          # nuova dal 2026 (L. 199/2025)
    "magg_genitori_lavoratori": 0.20,  # figli minori ed entrambi i genitori (o l'unico) al lavoro per almeno 6 mesi
    "deduzione_lavoro_quota": 0.20, "deduzione_lavoro_max": 3000.0,
    "soglia_lavoro_6_mesi": 5000.0,  # IPOTESI GovernAI: sotto 5.000 euro di RAL non si considera il semestre di lavoro
}
ADI = {  # Assegno di inclusione: DL 48/2023 come modificato dalla L. 207/2024; INPS, Osservatorio ADI-SFL, report 3/2/2026
    "soglia": 6500.0, "scala_primo": 1.0, "scala_minore": 0.15, "isee_max": 10140.0, "minimo_annuo": 480.0,
    # DL 48/2023, art. 3: il maggior reddito da lavoro avviato durante la fruizione non conta fino a 3.000 euro lordi annui
    "franchigia_lavoro": 3000.0,
}
BONUS_MADRI = {  # L. 199/2025: madri lavoratrici con almeno due figli (il minore sotto 10 anni), reddito da lavoro fino a 40.000
    "mese": 60.0, "reddito_max": 40000.0,  # DA VERIFICARE sul testo di legge; 2027: 100 euro/mese (ddl di bilancio 2027)
}
CONIUGE = {"reddito_max_a_carico": 2840.51}  # art. 12, c. 1, lett. a) e c. 2, TUIR


# ------------------------------------------------------------------ IRPEF e contributi (regole 2026 del progetto)
def irpef_lorda(r: float) -> float:
    imposta, inf = 0.0, 0.0
    for lim, al in P["irpef"]["scaglioni"]["valore"]:
        sup = r if lim is None else min(r, lim)
        if sup > inf:
            imposta += (sup - inf) * al
        if lim is None or r <= lim:
            break
        inf = lim
    return imposta


def det_lavoro(r: float) -> float:
    d = P["irpef"]["detrazione_lavoro_dipendente"]
    if r <= 0:
        return 0.0
    if r <= 15000:
        x = d["fino_15000"]
    elif r <= 28000:
        f = d["tra_15000_28000"]; x = f["base"] + f["variabile"] * (f["soglia"] - r) / f["ampiezza"]
    elif r <= 50000:
        f = d["tra_28000_50000"]; x = f["base"] * (f["soglia"] - r) / f["ampiezza"]
    else:
        x = 0.0
    if 25000 < r <= 35000:
        x += d["maggiorazione_25000_35000"]
    return x


def ulteriore_detrazione(r: float) -> float:
    c = P["irpef"]["ulteriore_detrazione_cuneo"]
    if r <= c["da"] or r > c["azzera_a"]:
        return 0.0
    return c["importo"] if r <= c["pieno_fino"] else c["importo"] * (c["azzera_a"] - r) / (c["azzera_a"] - c["pieno_fino"])


def det_coniuge(r: float) -> float:
    """Art. 12, c. 1, lett. a), TUIR: detrazione per il coniuge a carico, con le piccole maggiorazioni tra 29.000 e 35.200."""
    if r <= 15000:
        x = 800 - 110 * r / 15000
    elif r <= 40000:
        x = 690.0
    elif r <= 80000:
        x = 690 * (80000 - r) / 40000
    else:
        x = 0.0
    for a, b, m in ((29000, 29200, 10), (29200, 34700, 20), (34700, 35000, 30), (35000, 35100, 20), (35100, 35200, 10)):
        if a < r <= b:
            x += m
    return x


def somma_esente(r_lav: float, r_compl: float) -> float:
    s = B["somma_esente"]
    if r_lav <= 0 or r_compl > s["fino_a_reddito"]:
        return 0.0
    for lim, q in s["fasce"]:
        if r_lav <= lim:
            return r_lav * q
    return 0.0


def dipendente(ral: float, coniuge_a_carico: bool = False) -> dict:
    """Netto annuo di una persona con solo lavoro dipendente (regole 2026). Il reddito complessivo è RAL meno contributi."""
    d = P["inps"]["dipendente"]
    base = min(ral, P["inps"]["massimale_post_1995"]["valore"])
    inps = base * d["aliquota_lavoratore"] + max(0.0, base - d["soglia_aggiuntiva"]) * d["aliquota_aggiuntiva_lavoratore"]
    r = max(0.0, ral - inps)
    lorda = irpef_lorda(r)
    dl = det_lavoro(r)
    dc = det_coniuge(r) if coniuge_a_carico else 0.0
    netta_pre = max(0.0, lorda - dl - dc)
    ud = min(ulteriore_detrazione(r), netta_pre)
    netta = netta_pre - ud
    a = P["addizionali"]
    add = r * (a["regionale"]["valore"] + a["comunale"]["valore"]) if netta > 0 else 0.0  # dovute solo se IRPEF netta > 0
    ti_p = B["trattamento_integrativo"]
    ti = 0.0
    if 0 < r <= ti_p["fino_a_reddito"] and lorda > dl - ti_p["riduzione_capienza"]:
        ti = ti_p["importo"]
    elif ti_p["fino_a_reddito"] < r <= 28000 and dl + dc > lorda:  # DL 3/2020, art. 1, c. 1-bis (solo detrazioni art. 12-13)
        ti = min(ti_p["importo"], dl + dc - lorda)
    se = somma_esente(r, r)
    netto = ral - inps - netta - add + ti + se
    return dict(ral=ral, inps=inps, reddito=r, irpef_netta=netta, addizionali=add, trattamento_integrativo=ti,
                somma_esente=se, det_coniuge=min(dc, max(0.0, lorda - dl)), netto=netto)


# ------------------------------------------------------------------ prestazioni
def isee(redditi: list[float], n_comp: int, n_figli: int, lavorano_tutti: bool) -> float:
    isr = sum(r - min(ISEE["deduzione_lavoro_quota"] * r, ISEE["deduzione_lavoro_max"]) for r in redditi)
    scala = ISEE["scala"][n_comp] + (ISEE["magg_due_figli"] if n_figli == 2 else 0.0)
    if lavorano_tutti:
        scala += ISEE["magg_genitori_lavoratori"]
    return max(0.0, isr) / scala  # patrimonio supposto nullo o sotto le franchigie


def _decresce(isee_v: float, alto: float, basso: float) -> float:
    if isee_v <= AUU["isee_basso"]:
        return alto
    if isee_v >= AUU["isee_alto"]:
        return basso
    return alto - (alto - basso) * (isee_v - AUU["isee_basso"]) / (AUU["isee_alto"] - AUU["isee_basso"])


def assegno_unico(isee_v: float, n_figli: int, entrambi_lavorano: bool) -> float:
    base = _decresce(isee_v, AUU["max_mese"], AUU["min_mese"])
    magg = _decresce(isee_v, AUU["magg_secondo_percettore_mese"], 0.0) if entrambi_lavorano else 0.0
    return 12 * n_figli * (base + magg)


def assegno_inclusione(ral: float, imponibile: float, n_minori: int) -> float:
    """Nucleo già beneficiario che avvia un lavoro: il reddito da lavoro oltre la franchigia riduce l'assegno euro per euro."""
    scala = ADI["scala_primo"] + ADI["scala_minore"] * min(n_minori, 2)
    contato = max(0.0, imponibile - ADI["franchigia_lavoro"] * (imponibile / ral if ral > 0 else 1))
    b = ADI["soglia"] * scala - contato
    if b <= 0:
        return 0.0
    return max(b, ADI["minimo_annuo"])


def bonus_madri(reddito_lavoro: float, n_figli: int) -> float:
    """Si suppone che chi entra al lavoro (o il genitore solo) sia la madre. Soglia sul reddito da lavoro (imponibile)."""
    return 12 * BONUS_MADRI["mese"] if (n_figli >= 2 and 0 < reddito_lavoro <= BONUS_MADRI["reddito_max"]) else 0.0


# ------------------------------------------------------------------ famiglie tipo
RAL_PRIMO = {"b_coppia_secondo_percettore": 28000.0, "b2_coppia_primo_45mila": 45000.0}


def famiglia(tipo: str, ral: float) -> dict:
    if tipo == "a_persona_sola":
        x = dipendente(ral)
        return dict(netto_lavoro=x["netto"], inps=x["inps"], irpef_add=x["irpef_netta"] + x["addizionali"],
                    ti_somma=x["trattamento_integrativo"] + x["somma_esente"], det_coniuge=0.0, auu=0.0, adi=0.0,
                    bonus_madri=0.0, isee=None)
    if tipo in RAL_PRIMO:
        s = dipendente(ral)
        a_carico = s["reddito"] <= CONIUGE["reddito_max_a_carico"]
        p = dipendente(RAL_PRIMO[tipo], coniuge_a_carico=a_carico)
        lav = ral >= ISEE["soglia_lavoro_6_mesi"]
        iv = isee([p["reddito"], s["reddito"]], 4, 2, lav)
        auu = assegno_unico(iv, 2, ral > 0)
        bm = bonus_madri(s["reddito"], 2)
        return dict(netto_lavoro=p["netto"] + s["netto"], inps=p["inps"] + s["inps"],
                    irpef_add=p["irpef_netta"] + p["addizionali"] + s["irpef_netta"] + s["addizionali"],
                    ti_somma=p["trattamento_integrativo"] + p["somma_esente"] + s["trattamento_integrativo"] + s["somma_esente"],
                    det_coniuge=p["det_coniuge"], auu=auu, adi=0.0, bonus_madri=bm, isee=iv)
    if tipo == "c_genitore_solo":
        x = dipendente(ral)
        iv = isee([x["reddito"]], 3, 2, ral >= ISEE["soglia_lavoro_6_mesi"])
        adi = assegno_inclusione(ral, x["reddito"], 2) if iv <= ADI["isee_max"] else 0.0
        return dict(netto_lavoro=x["netto"], inps=x["inps"], irpef_add=x["irpef_netta"] + x["addizionali"],
                    ti_somma=x["trattamento_integrativo"] + x["somma_esente"], det_coniuge=0.0,
                    auu=assegno_unico(iv, 2, False), adi=adi, bonus_madri=bonus_madri(x["reddito"], 2), isee=iv)
    raise ValueError(tipo)


def disponibile(f: dict) -> float:
    return f["netto_lavoro"] + f["auu"] + f["adi"] + f["bonus_madri"]


TIPI = {"a_persona_sola": 80000, "b_coppia_secondo_percettore": 40000, "b2_coppia_primo_45mila": 40000, "c_genitore_solo": 40000}
ETICHETTE = {"a_persona_sola": "Persona sola, lavoro dipendente",
             "b_coppia_secondo_percettore": "Coppia con 2 figli (4 e 6 anni): il secondo percettore entra al lavoro, l'altro ha RAL 28.000",
             "b2_coppia_primo_45mila": "Come la precedente, ma chi lavora già ha RAL 45.000",
             "c_genitore_solo": "Genitore solo con 2 figli (4 e 6 anni) che parte dall'Assegno di inclusione"}


def curve() -> pd.DataFrame:
    righe = []
    for tipo, mx in TIPI.items():
        for ral in range(0, mx + 1, 250):
            f = famiglia(tipo, float(ral))
            g = famiglia(tipo, float(ral) + 1000)
            ame = 1 - (disponibile(g) - disponibile(f)) / 1000
            righe.append({"famiglia": tipo, "ral": ral, "reddito_disponibile": round(disponibile(f), 0),
                          "contributi_inps": round(f["inps"], 0), "irpef_e_addizionali": round(f["irpef_add"], 0),
                          "trattamento_integrativo_e_somma_esente": round(f["ti_somma"], 0),
                          "detrazione_coniuge_a_carico": round(f["det_coniuge"], 0), "assegno_unico": round(f["auu"], 0),
                          "assegno_inclusione": round(f["adi"], 0), "bonus_madri": round(f["bonus_madri"], 0),
                          "isee": None if f["isee"] is None else round(f["isee"], 0),
                          "aliquota_marginale_effettiva_pct": round(100 * ame, 1)})
    return pd.DataFrame(righe)


def scalini() -> pd.DataFrame:
    """Cerca, a passi di 5 euro, i punti in cui un aumento lordo fa scendere il reddito disponibile."""
    righe = []
    for tipo, mx in TIPI.items():
        prec = disponibile(famiglia(tipo, 0.0))
        ral = 5.0
        while ral <= mx + 6000:  # oltre il limite della curva per vedere la soglia del bonus madri
            att = disponibile(famiglia(tipo, ral))
            if att < prec - 1:
                f0, f1 = famiglia(tipo, ral - 5), famiglia(tipo, ral)
                voci = [k for k in ("irpef_add", "ti_somma", "det_coniuge", "auu", "adi", "bonus_madri")
                        if abs(f1[k] - f0[k]) > 20]
                righe.append({"famiglia": tipo, "ral_soglia": ral, "perdita_netta_euro": round(prec - att, 0),
                              "voci_che_cambiano": ", ".join(voci),
                              "aumento_lordo_per_recuperare_euro": _recupero(tipo, ral - 5, prec)})
            prec = att
            ral += 5
    return pd.DataFrame(righe)


def _recupero(tipo: str, ral0: float, netto0: float) -> int:
    x = ral0 + 5
    while x < ral0 + 20000:
        if disponibile(famiglia(tipo, x)) >= netto0:
            return int(round(x - ral0, -1))
        x += 10
    return -1


def zone_alte(c: pd.DataFrame) -> pd.DataFrame:
    """Riassume le fasce di RAL in cui l'aliquota marginale effettiva (su 1.000 euro) è almeno del 60%."""
    righe = []
    for tipo, g in c.groupby("famiglia"):
        g = g.sort_values("ral")
        dentro, da, picco = False, None, 0.0
        for _, r in g.iterrows():
            alto = r.aliquota_marginale_effettiva_pct >= 60
            if alto and not dentro:
                dentro, da, picco = True, r.ral, r.aliquota_marginale_effettiva_pct
            elif alto:
                picco = max(picco, r.aliquota_marginale_effettiva_pct)
            elif dentro:
                righe.append({"famiglia": tipo, "ral_da": da, "ral_a": r.ral, "ame_massima_pct": picco})
                dentro = False
        if dentro:
            righe.append({"famiglia": tipo, "ral_da": da, "ral_a": g.ral.max(), "ame_massima_pct": picco})
    return pd.DataFrame(righe)


def partecipazione() -> pd.DataFrame:
    righe = []
    for tipo in ("b_coppia_secondo_percettore", "b2_coppia_primo_45mila", "c_genitore_solo"):
        zero = disponibile(famiglia(tipo, 0.0))
        for ral in (6000, 10000, 15000, 20000, 25000, 30000):
            f = famiglia(tipo, float(ral))
            righe.append({"famiglia": tipo, "ral_nuovo_lavoro": ral,
                          "guadagno_netto_famiglia": round(disponibile(f) - zero, 0),
                          "aliquota_da_partecipazione_pct": round(100 * (1 - (disponibile(f) - zero) / ral), 1),
                          "isee_aggiornato": "sì (a regime)"})
            # con l'ISEE ancora sui redditi di due anni prima: l'Assegno unico non cambia nel primo anno
            if tipo in RAL_PRIMO:
                f0 = famiglia(tipo, 0.0)
                lag = disponibile(f) - f["auu"] + assegno_unico(f0["isee"], 2, True)
                righe.append({"famiglia": tipo, "ral_nuovo_lavoro": ral,
                              "guadagno_netto_famiglia": round(lag - zero, 0),
                              "aliquota_da_partecipazione_pct": round(100 * (1 - (lag - zero) / ral), 1),
                              "isee_aggiornato": "no (primi due anni: ISEE sui redditi di due anni prima)"})
    return pd.DataFrame(righe)


def drenaggio() -> pd.DataFrame:
    """Imposta in più ogni anno se la RAL cresce come i prezzi e le regole 2026 restano ferme (persona sola)."""
    righe = []
    for ral in (10000, 15000, 20000, 25000, 28000, 32000, 35000, 40000, 50000, 60000, 80000, 100000):
        x = dipendente(float(ral))
        prel = x["ral"] - x["netto"]
        for pi in (0.02, 0.056):
            y = dipendente(ral * (1 + pi))
            extra = (y["ral"] - y["netto"]) - (1 + pi) * prel
            righe.append({"ral": ral, "inflazione_pct": round(100 * pi, 1), "prelievo_oggi": round(prel, 0),
                          "prelievo_in_piu_a_parita_di_potere_acquisto": round(extra, 0),
                          "punti_di_aliquota_media": round(100 * extra / (ral * (1 + pi)), 2)})
    return pd.DataFrame(righe)


def soglie_reali(hicp: pd.DataFrame) -> pd.DataFrame:
    idx = hicp.set_index("time")["valore"].astype(float)
    idx.index = idx.index.astype(int)
    ultimo = int(idx.index.max())
    voci = [("Soglia di 28.000 euro tra aliquota bassa e media (esiste dal 2007)", 28000, 2007),
            ("Soglia di 50.000 euro per l'aliquota del 43% (dal 2022)", 50000, 2022),
            ("No tax area lavoro dipendente 8.500 euro (dal 2024)", 8500, 2024),
            ("Trattamento integrativo: reddito massimo 15.000 euro (dal 2022)", 15000, 2022),
            ("Detrazione massima lavoro dipendente 1.955 euro (dal 2024)", 1955, 2024),
            ("Ulteriore detrazione: azzeramento a 40.000 euro (dal 2025)", 40000, 2025),
            ("Detrazione coniuge a carico 690 euro (dal 2007)", 690, 2007),
            ("Coniuge a carico: reddito massimo 2.840,51 euro (5,5 milioni di lire, dal 1995)", 2840.51, 1996)]
    righe = []
    for nome, val, dal in voci:
        base = idx.get(max(dal, int(idx.index.min())))
        righe.append({"parametro": nome, "valore_nominale": val, "fisso_dal": dal,
                      f"valore_reale_{ultimo}_ai_prezzi_dell_anno_di_introduzione": round(val * base / idx[ultimo], 0),
                      "perdita_reale_pct": round(100 * (1 - base / idx[ultimo]), 1),
                      "nota": "per il 1995 si usa l'indice 1996, primo anno della serie" if dal == 1996 else ""})
    return pd.DataFrame(righe)


# ------------------------------------------------------------------ OCSE
def ocse(df: str, chiave: str, da: int, a: int) -> pd.DataFrame:
    url = OCSE.format(df=df, chiave=chiave, da=da, a=a)
    r = requests.get(url, headers=H, timeout=300)
    r.raise_for_status()
    d = pd.read_csv(io.StringIO(r.text))
    d.attrs["url"] = url
    return d


PAESI = ["ITA", "DEU", "FRA", "ESP", "SWE", "NLD", "AUT", "BEL", "PRT", "GBR", "DNK", "OECD"]


def ocse_ptr() -> pd.DataFrame:
    d = ocse("DSD_TAXBEN_PTR@DF_PTRSA", "." * 14, 2025, 2025)
    d = d[(d.HOUSE_BENEFIT == "NO") & (d.TEMP_INTOWORK_BENEFIT == "NO") & (d.INCOME_CURR == "AW67")]
    casi = {"secondo percettore (coniuge al salario medio), 2 figli": ("C_C2", "AW100"),
            "genitore solo, 2 figli, da reddito minimo": ("S_C2", "_Z"),
            "coppia con 2 figli, unico percettore, da reddito minimo": ("C_C2", "NOEARN_UNEMP_WO_CONBEN"),
            "persona sola, da reddito minimo": ("S_C0", "_Z")}
    righe = []
    for nome, (h, p) in casi.items():
        s = d[(d.HOUSEHOLD_TYPE == h) & (d.INCOME_PART == p)]
        for _, r in s.iterrows():
            righe.append({"caso": nome, "paese": r.REF_AREA, "anno": int(r.TIME_PERIOD), "salario_nuovo_lavoro": "67% del salario medio",
                          "aliquota_da_partecipazione_pct": r.OBS_VALUE})
    out = pd.DataFrame(righe)
    out.attrs["url"] = d.attrs.get("url", "")
    return out


def ocse_ptr_nido() -> pd.DataFrame:
    d = ocse("DSD_TAXBEN_PTR@DF_PTRCCSA", "." * 14, 2015, 2025)
    d = d[(d.HOUSE_BENEFIT == "NO") & (d.TEMP_INTOWORK_BENEFIT == "NO") & (d.INCOME_CURR == "AW67")
          & d.REF_AREA.isin(PAESI) & d.INCOME_PART.isin(["AW100", "_Z"])]
    out = d[["REF_AREA", "HOUSEHOLD_TYPE", "INCOME_PART", "CONTRIBUTION", "Participation tax rate breakdown", "TIME_PERIOD", "OBS_VALUE"]]
    out = out.rename(columns={"REF_AREA": "paese", "HOUSEHOLD_TYPE": "famiglia", "INCOME_PART": "salario_coniuge",
                              "CONTRIBUTION": "componente", "Participation tax rate breakdown": "componente_descrizione",
                              "TIME_PERIOD": "anno", "OBS_VALUE": "pct_del_nuovo_salario"})
    out.attrs["url"] = d.attrs.get("url", "")
    return out.sort_values(["paese", "famiglia", "componente", "anno"])


def ocse_metr_ita() -> pd.DataFrame:
    d = ocse("DSD_TAXBEN_METR@DF_METR", "ITA" + "." * 10, 2015, 2025)
    d = d[(d.HOUSE_BENEFIT == "NO") & (d.SOC_ASS_BENEFIT == "NO")]
    out = d[["WORKING_HOURS_INCREASE", "Increase in working hours", "INCOME_CURR", "HOUSEHOLD_TYPE", "INCOME_PART",
             "TIME_PERIOD", "OBS_VALUE"]].rename(columns={
        "WORKING_HOURS_INCREASE": "aumento_ore", "Increase in working hours": "aumento_ore_descrizione",
        "INCOME_CURR": "salario_pieno_tempo", "HOUSEHOLD_TYPE": "famiglia", "INCOME_PART": "salario_coniuge",
        "TIME_PERIOD": "anno", "OBS_VALUE": "aliquota_effettiva_su_ore_in_piu_pct"})
    out.attrs["url"] = d.attrs.get("url", "")
    return out.sort_values(["aumento_ore", "salario_pieno_tempo", "famiglia", "salario_coniuge", "anno"])


# ------------------------------------------------------------------ cifre trascritte
U_UPB24 = "https://www.upbilancio.it/wp-content/uploads/2024/06/Estrai-cap.-4.pdf"
U_UPB26 = "https://www.upbilancio.it/wp-content/uploads/2026/01/Presentazione-Marino_29_01_2026.pdf"
U_UPB_F4 = "https://www.upbilancio.it/wp-content/uploads/2024/04/Sintesi-Focus-4_2024_Detrazioni.pdf"
U_MEF = "https://www1.finanze.gov.it/finanze/analisi_stat/public/v_4_0_0/contenuti/analisi_dati_2024_irpef.pdf"
U_BDI = "https://www.bancaditalia.it/pubblicazioni/qef/2023-0748/QEF_748_23.pdf"
U_BDI26 = "https://www.bancaditalia.it/pubblicazioni/interventi-vari/int-var-2026/Brandolini_audizione_12.11.2026.pdf"
U_OCPI = "https://osservatoriocpi.unicatt.it/pubblicazioni/2025/fiscal-drag-facciamo-chiarezza-sui-numeri-12-miliardi-o-25.html"
U_INPS = "https://www.inps.it/content/dam/inps-site/pdf/dati-analisi-bilanci/osservatori-statistici/osservatorio-adi-sfl/Report%20ADI_SFL_2026_01.pdf"
U_TB = "https://www.teleborsa.it/News/2025/06/12/fisco-con-la-nuova-irpef-aumenta-il-fiscal-drag-21.html"

TRASCRITTE = [
    # drenaggio fiscale
    ("drenaggio", "Dipendenti senza carichi: beneficio delle riforme IRPEF 2014-2024", 3.0, "% reddito imponibile", "2014-2024", "UPB, Rapporto sulla politica di bilancio, cap. 4 (estratto giugno 2024), fig. 4.12", U_UPB24),
    ("drenaggio", "Dipendenti senza carichi: drenaggio fiscale 2014-2024", 3.6, "% reddito imponibile", "2014-2024", "idem", U_UPB24),
    ("drenaggio", "Dipendenti: saldo riforme meno drenaggio 2014-2024", -0.6, "% reddito imponibile", "2014-2024", "idem", U_UPB24),
    ("drenaggio", "Pensionati: saldo riforme meno drenaggio 2014-2024", -1.0, "% reddito imponibile (circa)", "2014-2024", "idem", U_UPB24),
    ("drenaggio", "Operai: drenaggio 2014-2024", 4.0, "% reddito", "2014-2024", "idem, fig. 4.13", U_UPB24),
    ("drenaggio", "Impiegati: drenaggio 2014-2024", 3.7, "% reddito", "2014-2024", "idem, fig. 4.13", U_UPB24),
    ("drenaggio", "Saldo per decile di reddito equivalente: 4° decile", -1.07, "% reddito disponibile", "2014-2024", "idem, fig. 4.14", U_UPB24),
    ("drenaggio", "Saldo per decile di reddito equivalente: 5° decile", -0.86, "% reddito disponibile", "2014-2024", "idem, fig. 4.14", U_UPB24),
    ("drenaggio", "Saldo per decile di reddito equivalente: 10° decile", -0.78, "% reddito disponibile", "2014-2024", "idem, fig. 4.14", U_UPB24),
    ("drenaggio", "Saldo medio, tutti i decili", -0.72, "% reddito disponibile", "2014-2024", "idem, fig. 4.14", U_UPB24),
    ("drenaggio", "Perdita reddito disponibile dipendente a 25.000 euro rispetto al 2014 a parità di potere d'acquisto", -351, "euro", "2024", "idem, fig. 4.11", U_UPB24),
    ("drenaggio", "Aggravio a 100.000 euro rispetto al 2014 a parità di potere d'acquisto", -1000, "euro (poco più di)", "2024", "idem, fig. 4.11", U_UPB24),
    ("drenaggio", "Drenaggio per 2 punti di inflazione, regole 2025", 3262, "milioni di euro", "2025", "UPB, Rapporto sulla politica di bilancio 2025 (11/6/2025), via Teleborsa", U_TB),
    ("drenaggio", "Drenaggio per 2 punti di inflazione, regole 2022", 2892, "milioni di euro", "2022", "idem", U_TB),
    ("drenaggio", "Dipendenti 10.000-32.000 euro: aliquota media 2026 sotto quella del sistema 2021 indicizzato", -2.5, "punti (circa 2-3)", "2026", "UPB, presentazione Marino 29/1/2026 (audizione ddl bilancio 2026)", U_UPB26),
    ("drenaggio", "Drenaggio 2019-2023 dipendenti e pensionati, definizione tradizionale (salari)", 12.2, "miliardi", "2019-2023", "OCPI, Galli e Ferraro, 31/10/2025", U_OCPI),
    ("drenaggio", "Drenaggio 2019-2023 dipendenti e pensionati, definizione sui prezzi", 18.5, "miliardi", "2019-2023", "idem", U_OCPI),
    ("drenaggio", "Inflazione IPCA ottobre 2026 su ottobre 2025", 5.6, "%", "2026", "Banca d'Italia, audizione Brandolini 12/11/2026", U_BDI26),
    # incapienti e trattamento integrativo
    ("incapienti", "Contribuenti con imposta netta zero", 8.7, "milioni", "a.i. 2024", "MEF-DF, Analisi dei dati IRPEF a.i. 2024, par. 1.8", U_MEF),
    ("incapienti", "Contribuenti che di fatto non versano IRPEF (anche per trattamento integrativo)", 11.3, "milioni", "a.i. 2024", "idem", U_MEF),
    ("incapienti", "Dipendenti e pensionati con imposta azzerata dalle sole detrazioni da lavoro e pensione", 4.1, "milioni", "a.i. 2024", "idem, par. 3.2", U_MEF),
    ("incapienti", "Imposta azzerata da detrazioni per familiari e oneri", 1.2, "milioni", "a.i. 2024", "idem, par. 3.2", U_MEF),
    ("incapienti", "Beneficiari trattamento integrativo", 4.8, "milioni", "a.i. 2024", "idem, par. 1.9", U_MEF),
    ("incapienti", "Trattamento integrativo spettante", 4.1, "miliardi", "a.i. 2024", "idem", U_MEF),
    ("incapienti", "Parte del trattamento che è un trasferimento oltre l'imposta (2,6 mln persone)", 1.3, "miliardi", "a.i. 2024", "idem", U_MEF),
    ("incapienti", "Persone che hanno restituito in tutto o in parte il trattamento integrativo", 2.3, "milioni", "a.i. 2024", "idem", U_MEF),
    ("incapienti", "Trattamento integrativo restituito in dichiarazione", 1.0, "miliardi", "a.i. 2024", "idem", U_MEF),
    ("incapienti", "Detrazioni per oneri teoriche", 6313, "milioni", "a.i. 2021", "UPB, Focus 4/2024, tab. 1 (microsimulazione)", U_UPB_F4),
    ("incapienti", "Detrazioni per oneri effettivamente fruite", 5819, "milioni", "a.i. 2021", "idem", U_UPB_F4),
    ("incapienti", "Detrazioni per oneri perse per incapienza (differenza)", 494, "milioni", "a.i. 2021", "calcolo GovernAI su UPB Focus 4/2024", U_UPB_F4),
    ("incapienti", "Spese sanitarie dichiarate non detraibili per incapienza (21,3 - 20,5 mld)", 0.8, "miliardi di spesa", "a.i. 2021", "UPB, Focus 4/2024, nota 9", U_UPB_F4),
    # aliquote marginali e partecipazione
    ("aliquote", "AME media 35-40 mila di imponibile prima della riforma 2022", 66.5, "%", "2021", "Banca d'Italia, QEF 748 (2023)", U_BDI),
    ("aliquote", "AME media dei dipendenti: prima e dopo le riforme 2022", 41.4, "% (da 42,5)", "2022", "idem", U_BDI),
    ("aliquote", "Aliquota effettiva da partecipazione media di disoccupati e inattivi", 20.9, "% (da 22,9)", "2022", "idem", U_BDI),
    ("aliquote", "Quota della riduzione AEP dovuta all'AUU attribuibile alla maggiorazione per genitori entrambi lavoratori", 100, "%", "2022", "idem", U_BDI),
    ("aliquote", "Picco AME con la decontribuzione 2023-24 (soglie 25.000 e 35.000)", 100, "% (oltre)", "2024", "UPB, cap. 4 (2024), par. 4.2.1", U_UPB24),
    ("aliquote", "Perdita alla soglia di 35.000 euro con la decontribuzione 2024", 1100, "euro", "2024", "idem", U_UPB24),
    ("prestazioni", "Nuclei con ADI a dicembre 2025", 647, "migliaia", "2025", "INPS, Osservatorio ADI-SFL, report 3/2/2026", U_INPS),
    ("prestazioni", "Importo medio ADI dicembre 2025", 697, "euro al mese", "2025", "idem", U_INPS),
    ("prestazioni", "Beneficiari SFL dicembre 2025", 84.8, "migliaia", "2025", "idem", U_INPS),
]


def main() -> int:
    c = curve()
    salva(c, "10c_ame_famiglie_tipo", "Calcolo GovernAI con regole 2026 (parametri.yaml, busta_paga.yaml, parametri AUU/ISEE/ADI nello script)",
          "analisi/chi_paga/parametri.yaml", "aliquota marginale su +1.000 euro di RAL; statico, ISEE allineato al reddito dell'anno", area=AREA)
    s = scalini()
    salva(s, "10c_scalini", "Calcolo GovernAI (scansione a passi di 5 euro)", "analisi/chi_paga/parametri.yaml",
          "punti in cui un euro lordo in più riduce il reddito disponibile", area=AREA)
    z = zone_alte(c)
    salva(z, "10c_zone_ame_alte", "Calcolo GovernAI", "analisi/chi_paga/parametri.yaml", "fasce con AME >= 60%", area=AREA)
    pt = partecipazione()
    salva(pt, "10c_partecipazione", "Calcolo GovernAI", "analisi/chi_paga/parametri.yaml",
          "quota del nuovo stipendio lordo persa in contributi, imposte e prestazioni", area=AREA)
    dr = drenaggio()
    salva(dr, "10c_drenaggio_regole_2026", "Calcolo GovernAI", "analisi/chi_paga/parametri.yaml",
          "persona sola; RAL cresce come i prezzi, parametri IRPEF fermi", area=AREA)
    h = eurostat("prc_hicp_aind", geo="IT", unit="INX_A_AVG", coicop="CP00", since="1996")
    sr = soglie_reali(h)
    salva(sr, "10c_soglie_reali", "Eurostat prc_hicp_aind (IPCA Italia, media annua) e TUIR", h.attrs.get("url", ""),
          "valore reale delle soglie fisse in euro", area=AREA)
    for nome, fn, nota in (("10c_ocse_partecipazione_2025", ocse_ptr, "TaxBEN, PTR, nessun sussidio casa né bonus di ingresso"),
                           ("10c_ocse_partecipazione_nido", ocse_ptr_nido, "TaxBEN, PTR con costo del nido e contributi per il nido"),
                           ("10c_ocse_ame_ore_italia", ocse_metr_ita, "TaxBEN, aliquota effettiva sull'aumento delle ore")):
        try:
            d = fn()
            salva(d, nome, "OCSE, modello tax-benefit TaxBEN (OECD Data Explorer, SDMX)", d.attrs.get("url", ""), nota, area=AREA)
        except Exception as e:  # il servizio OCSE è a volte lento: il resto dello script deve girare comunque
            print(f"ATTENZIONE: {nome} non scaricato ({e})")
    t = pd.DataFrame(TRASCRITTE, columns=["tema", "indicatore", "valore", "unita", "anno", "fonte", "url"])
    salva(t, "10c_cifre_trascritte", "UPB, Banca d'Italia, MEF-DF, INPS, OCPI (trascritte a mano dai documenti)", U_UPB24,
          "vedi colonna fonte per ogni riga", area=AREA)

    print("\nScalini (perdita di reddito disponibile per un euro lordo in più):")
    print(s.to_string(index=False))
    print("\nFasce con aliquota marginale effettiva >= 60%:")
    print(z.to_string(index=False))
    print("\nAliquota da partecipazione:")
    print(pt.to_string(index=False))
    print("\nDrenaggio con regole 2026 ferme:")
    print(dr.to_string(index=False))
    print("\nValore reale delle soglie:")
    print(sr.to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
