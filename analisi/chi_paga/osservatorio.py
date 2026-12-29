"""Osservatorio della tassazione del lavoro e delle famiglie (regole 2026), con le imposte locali vere dei 21 capoluoghi.

Usa le formule di calcola.py e i parametri di parametri.yaml; le regole locali e l'Assegno unico vengono dalle serie
scaricate da dati/script/10e_fisco_lavoro_famiglie.py (MEF-DF, INPS, ISPRA, IVASS, OCSE). Uso:

    python analisi/chi_paga/osservatorio.py              # casi di prova, poi scrive i CSV osservatorio_*.csv
    python analisi/chi_paga/osservatorio.py --solo-prove

Parte 1, lavoro. Per ogni forma di lavoro e livello di reddito lordo: imposte dello Stato, IRAP, addizionale regionale e
comunale, contributi propri, netto. «Reddito lordo» = quello che il lavoro produce prima di imposte e contributi propri,
dopo i costi veri: RAL per il dipendente (i contributi del datore sono a parte), ricavi senza costi per il professionista,
utile per le imprese e le società.
Parte 2, famiglie. Famiglie tipo con lavoro dipendente: netto, Assegno unico, imposte locali sulla casa e sull'auto.
Parte 3, confronto con Francia, Germania e Spagna (OCSE Taxing Wages) e controllo incrociato del calcolo italiano.
Parte 4, regole dal 2027 (manovra approvata il 29/12/2026, non ancora in Gazzetta), calcolate a parte.
"""
from __future__ import annotations

import contextlib
import copy
import csv
import json
import sys
from pathlib import Path

import pandas as pd

QUI = Path(__file__).resolve().parent
sys.path.insert(0, str(QUI))
import calcola as C  # noqa: E402

P = C.P
SERIE = QUI.parents[1] / "dati" / "serie"
INF = 1e12
LIVELLI = [20000, 30000, 50000, 75000, 100000, 150000, 300000]
MEDIA = "ITALIA (addizionali medie)"
LEGGE, PROPOSTA = "legge 2026", "proposta, non legge (A.C. 3174-bis, art. 9)"


def serie(nome: str) -> pd.DataFrame:
    return pd.read_csv(SERIE / f"{nome}.csv")


# ---------------------------------------------------------------- luoghi (serie 10e)
def luoghi() -> dict[str, dict]:
    add = serie("10e_addizionali_capoluoghi")
    irap = serie("10e_irap_regioni_2026").set_index("regione")["aliquota_ordinaria_pct"]
    imu = serie("10e_imu_capoluoghi").set_index("citta")
    rca = serie("10e_rcauto_province").set_index("provincia")["aliquota_pct"]
    premio = serie("10e_premio_rcauto_province").set_index("provincia")["premio_medio_euro"]
    rif = serie("10e_costo_rifiuti_capoluoghi").set_index("citta")["costo_rifiuti_per_abitante_euro"]
    out = {}
    for r in add.itertuples():
        prov = r.citta
        out[r.citta] = {
            "citta": r.citta, "regione": r.regione,
            "regimi_regione": json.loads(r.regimi_regione), "regimi_comune": json.loads(r.regimi_comune),
            "anno_regole_comune": int(r.anno_regole_comune),
            "irap": irap[r.regione] / 100,
            "imu_lusso_pct": imu.loc[r.citta, "abitazione_principale_lusso_pct"] if r.citta in imu.index else None,
            "imu_altri_pct": imu.loc[r.citta, "altri_fabbricati_pct"] if r.citta in imu.index else None,
            "rc_aliquota": rca.get(prov) / 100 if prov in rca.index else None,
            "rc_premio": premio.get(prov) if prov in premio.index else None,
            "rifiuti_pc": rif.get(r.citta),
            "nota_locale": "; ".join(x for x in (
                "" if prov in rca.index else "imposta RC auto con regole proprie dell'autonomia speciale: non calcolata",
                "" if r.citta in imu.index and pd.notna(imu.loc[r.citta, "abitazione_principale_lusso_pct"])
                else str(imu.loc[r.citta, "nota"]) if r.citta in imu.index else "") if x),
        }
    a = P["addizionali"]
    out[MEDIA] = {"citta": MEDIA, "regione": "", "irap": P["irap"]["aliquota"], "anno_regole_comune": 2026,
                  "regimi_regione": [{"fino": None, "scaglioni": [[0, INF, 100 * a["regionale"]["valore"]]]}],
                  "regimi_comune": [{"fino": None, "scaglioni": [[0, INF, 100 * a["comunale"]["valore"]]]}]}
    return out


# ---------------------------------------------------------------- lavoro
def somma_esente(r: float) -> float:
    """L. 207/2024, art. 1, c. 4: parte del reddito di lavoro dipendente che non è tassata, fino a 20.000 euro."""
    s = BP["somma_esente"]
    if r <= 0 or r > s["fino_a_reddito"]:
        return 0.0
    for lim, q in s["fasce"]:
        if r <= lim:
            return r * q
    return 0.0


def det_coniuge(r: float) -> float:
    """Art. 12, c. 1, lett. a), TUIR, con le piccole maggiorazioni tra 29.000 e 35.200 euro."""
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


def esito(forma, variante, lordo, luogo, imposta_stato=0.0, irap=0.0, add=(0.0, 0.0), contributi=0.0, bonus=0.0,
          contributi_datore=0.0, regola=LEGGE, nota="") -> dict:
    netto = lordo - imposta_stato - irap - add[0] - add[1] - contributi + bonus
    return {"forma": forma, "variante": variante, "citta": luogo["citta"], "regione": luogo["regione"],
            "lordo": lordo, "imposte_stato": round(imposta_stato, 2), "irap": round(irap, 2),
            "addizionale_regionale": round(add[0], 2), "addizionale_comunale": round(add[1], 2),
            "imposte_totali": round(imposta_stato + irap + add[0] + add[1] - bonus, 2),
            "contributi": round(contributi, 2), "netto": round(netto, 2),
            "netto_pct": round(100 * netto / lordo, 2), "contributi_datore": round(contributi_datore, 2),
            "regola": regola, "nota": nota}


def dipendente(ral: float, luogo: dict, coniuge_a_carico: bool = False) -> dict:
    inps, dat = C.contributi_dipendente(ral)
    r = max(0.0, ral - inps)
    lorda = C.irpef_lorda(r)
    dl = C.detrazione_dipendente(r) if r > 0 else 0.0
    dc = det_coniuge(r) if coniuge_a_carico else 0.0
    pre = max(0.0, lorda - dl - dc)
    netta = pre - min(C.ulteriore_detrazione_cuneo(r), pre)
    add = C.addizionali_separate(r, luogo) if netta > 0 else (0.0, 0.0)
    ti_p = BP["trattamento_integrativo"]
    ti = 0.0
    if 0 < r <= ti_p["fino_a_reddito"] and lorda > dl - ti_p["riduzione_capienza"]:
        ti = ti_p["importo"]
    elif ti_p["fino_a_reddito"] < r <= 28000 and dl + dc > lorda:  # DL 3/2020, art. 1, c. 1-bis
        ti = min(ti_p["importo"], dl + dc - lorda)
    se = somma_esente(r)
    return {"ral": ral, "inps": inps, "inps_datore": dat, "reddito": r, "irpef": netta, "add": add, "bonus": ti + se,
            "netto": ral - inps - netta - add[0] - add[1] + ti + se}


def lavoro_dipendente(L, luogo):
    d = dipendente(L, luogo)
    return [esito("Dipendente", "RAL, senza familiari a carico", L, luogo, d["irpef"], 0, d["add"], d["inps"], d["bonus"],
                  d["inps_datore"], nota="bonus = trattamento integrativo e somma esente (L. 207/2024)" if d["bonus"] else "")]


def forfettario_prof(ricavi, luogo, limite=None):
    f = P["forfettario"]
    reddito = ricavi * f["coefficiente_professionisti"]
    contr = C.contributi_gs_professionista(reddito)
    imposta = max(0.0, reddito - contr) * f["aliquota"]
    return imposta, contr


def lavoro_forfettario(L, luogo):
    f, pr = P["forfettario"], P["proposte_non_legge"]["forfettario_100k"]
    righe = []
    if L <= pr["limite_ricavi_imposte"]:
        imposta, contr = forfettario_prof(L, luogo)
        regola = LEGGE if L <= f["limite_ricavi"] else PROPOSTA
        righe.append(esito("Partita IVA forfettaria", "professionista, nessun costo vero, gestione separata", L, luogo,
                           imposta, 0, (0, 0), contr, regola=regola,
                           nota=f"ricavi {C.eur(L)}; reddito 78% = {C.eur(L * f['coefficiente_professionisti'])}: il 22% non è tassato "
                                f"anche senza costi; sostitutiva 15%; nessuna addizionale"
                                + ("; IVA dovuta oltre 85.000 di ricavi" if L > f["limite_ricavi"] else "")))
    # commerciante: si suppone che i costi veri (le merci) siano il 60% dei ricavi, cioè la quota forfettaria
    ricavi = L / f["coefficiente_commercio"]
    if ricavi <= f["limite_ricavi"]:
        for var, rid in (("commerciante, contributi pieni", 1.0), ("commerciante, con riduzione contributi del 35%", 0.65)):
            contr = C.contributi_artcom(L, "commercianti") * rid
            imposta = max(0.0, L - contr) * f["aliquota"]
            righe.append(esito("Partita IVA forfettaria", var, L, luogo, imposta, 0, (0, 0), contr,
                               nota=f"ricavi {C.eur(ricavi)}, costi veri {C.eur(ricavi - L)} (= quota forfettaria 60%); "
                                    "riduzione del 35% a richiesta (L. 190/2014, c. 77), solo artigiani e commercianti"))
    return righe


def lavoro_ordinario(L, luogo):
    righe = []
    for forma, var, contr in (("Partita IVA ordinaria", "professionista, gestione separata", C.contributi_gs_professionista(L)),
                              ("Ditta individuale", "commercio, INPS commercianti", C.contributi_artcom(L, "commercianti"))):
        imp = L - contr
        netta = max(0.0, C.irpef_lorda(imp) - C.detrazione_autonomo(imp))
        add = C.addizionali_separate(imp, luogo) if netta > 0 else (0.0, 0.0)
        righe.append(esito(forma, var, L, luogo, netta, 0, add, contr, nota="IRAP non dovuta dalle persone fisiche (dal 2022)"))
    return righe


def lavoro_snc(L, luogo):
    n = P["snc"]["numero_soci"]
    irap = C.irap_societa(L * n, "societa_persone", luogo["irap"]) / n
    contr = C.contributi_artcom(L, "commercianti")
    imp = L - contr
    netta = max(0.0, C.irpef_lorda(imp))
    add = C.addizionali_separate(imp, luogo) if netta > 0 else (0.0, 0.0)
    return [esito("Socio di SNC o SAS", f"{n} soci al 50%, INPS commercianti", L, luogo, netta, irap, add, contr,
                  nota=f"IRAP della società {luogo['irap']:.2%} per quota; vale anche per il socio accomandatario di SAS")]


def lavoro_srl(L, luogo):
    a = C.srl_socio(L, 0.0, luogo)
    righe = [esito("Socio di SRL o SRLS", "tutto in dividendi", L, luogo, a["ires"] + a["ritenuta"], a["irap"], (0, 0), 0,
                   nota=f"IRES {C.eur(a['ires'])}, ritenuta 26% {C.eur(a['ritenuta'])}; nessun contributo; SRLS: stesse imposte")]
    best, comp_b = None, 0.0
    comp = 0.0
    while comp <= L:
        c = C.srl_socio(L, comp, luogo)
        if c["base_ires"] >= 0 and (best is None or c["imposte"] + c["contributi"] < best["imposte"] + best["contributi"] - 1e-9):
            best, comp_b = c, comp
        comp += P["srl"]["passo_ricerca_compenso"]
    b = best
    reg, com = C.addizionali_separate(comp_b - b["contr_amm"], luogo) if b["irpef"] > 0 else (0.0, 0.0)
    righe.append(esito("Socio di SRL o SRLS", "compenso + dividendi (mix che paga meno)", L, luogo,
                       b["ires"] + b["ritenuta"] + b["irpef"], b["irap"], (reg, com), b["contributi"],
                       nota=f"compenso {C.eur(comp_b)}; gestione separata 35,03% {C.eur(b['contributi'])}"))
    return righe


FORME = [lavoro_dipendente, lavoro_forfettario, lavoro_ordinario, lavoro_snc, lavoro_srl]


def tabella_lavoro(LU: dict) -> list[dict]:
    out = []
    for luogo in LU.values():
        for L in LIVELLI:
            for f in FORME:
                out.extend(f(float(L), luogo))
    return out


# ---------------------------------------------------------------- famiglie
AUU = None


def auu_mese(isee_v: float) -> pd.Series:
    t = AUU
    r = t[(t.isee_da <= isee_v + 1e-9) & ((t.isee_a.isna()) | (isee_v <= t.isee_a + 1e-9))]
    if r.empty:  # tra due fasce (centesimi): la fascia successiva
        r = t[t.isee_da >= isee_v].head(1)
    return r.iloc[0]


def isee(redditi: list[float], n_comp: int, n_figli: int, lavorano_tutti: bool) -> float:
    I = P["famiglie"]["isee"]
    isr = sum(r - min(I["deduzione_lavoro_quota"] * r, I["deduzione_lavoro_max"]) for r in redditi)
    scala = I["scala"].get(n_comp, I["scala"][5] + I["componente_in_piu"] * (n_comp - 5))
    scala += I["maggiorazione_figli"].get(min(n_figli, 3), 0.0)
    if n_figli > 0 and lavorano_tutti:
        scala += I["maggiorazione_genitori_lavoratori"]
    return max(0.0, isr) / scala


def assegno_unico_anno(isee_v: float, n_figli: int, due_redditi: bool) -> float:
    if n_figli == 0:
        return 0.0
    r = auu_mese(isee_v)
    m = n_figli * r.minorenne + max(0, n_figli - 2) * r.magg_figli_oltre_il_secondo
    if due_redditi:
        m += n_figli * r.magg_secondo_percettore
    return 12 * m


FAMIGLIE = (
    [("Persona sola", 1, 0, [r]) for r in (15000, 25000, 35000, 50000)]
    + [(f"Genitore solo, {k} {'figlio' if k == 1 else 'figli'}", 1, k, [r]) for k in (1, 2) for r in (15000, 25000, 35000)]
    + [(f"Coppia, un solo reddito, {k} figli" if k != 1 else "Coppia, un solo reddito, 1 figlio", 2, k, [r])
       for k in (0, 1, 2, 3) for r in (25000, 35000, 50000)]
    + [(f"Coppia, due redditi, {k} figli" if k != 1 else "Coppia, due redditi, 1 figlio", 2, k, list(rr))
       for k in (0, 1, 2, 3) for rr in ((25000, 15000), (35000, 25000), (50000, 35000))]
)


def famiglia(tipo: str, adulti: int, figli: int, ral: list[float], luogo: dict, rc_auto: bool = True) -> dict:
    mono = adulti == 2 and len(ral) == 1
    d = [dipendente(x, luogo, coniuge_a_carico=(mono and i == 0)) for i, x in enumerate(ral)]
    n = adulti + figli
    iv = isee([x["reddito"] for x in d], n, figli, lavorano_tutti=len(ral) == adulti)
    auu = assegno_unico_anno(iv, figli, due_redditi=(adulti == 2 and len(ral) == 2))
    tari = (luogo.get("rifiuti_pc") or 0.0) * n
    rc = 0.0
    if rc_auto and luogo.get("rc_premio") and luogo.get("rc_aliquota"):
        a = luogo["rc_aliquota"]
        rc = luogo["rc_premio"] * a / (1 + a + P["famiglie"]["rc_auto"]["contributo_ssn"])
    lordo = sum(ral)
    contr = sum(x["inps"] for x in d)
    irpef = sum(x["irpef"] for x in d)
    reg = sum(x["add"][0] for x in d)
    com = sum(x["add"][1] for x in d)
    bonus = sum(x["bonus"] for x in d)
    netto_lavoro = sum(x["netto"] for x in d)
    resta = netto_lavoro + auu - tari - rc
    return {"famiglia": tipo, "componenti": n, "figli": figli, "redditi": " + ".join(C.eur(x) for x in ral),
            "citta": luogo["citta"], "regione": luogo["regione"], "lordo": lordo,
            "contributi": round(contr, 2), "irpef": round(irpef, 2), "addizionale_regionale": round(reg, 2),
            "addizionale_comunale": round(com, 2), "bonus_lavoro": round(bonus, 2), "isee_stimato": round(iv, 0),
            "assegno_unico": round(auu, 2), "imu_prima_casa": 0.0, "tari_stimata": round(tari, 2),
            "imposta_rc_auto": round(rc, 2), "resta_alla_famiglia": round(resta, 2),
            "resta_pct": round(100 * resta / lordo, 2),
            "prelievo_netto_pct": round(100 * (lordo - resta) / lordo, 2)}


def tabella_famiglie(LU: dict) -> list[dict]:
    return [famiglia(t, a, k, [float(x) for x in r], l) for l in LU.values() if l["citta"] != MEDIA
            for t, a, k, r in FAMIGLIE]


# ---------------------------------------------------------------- confronto OCSE
CASI_OCSE = [("Persona sola, salario medio", "S_C0", "AW100", "_Z", 1, 0, [1.0]),
             ("Genitore solo, 2 figli, 67% del salario medio", "S_C2", "AW67", "_Z", 1, 2, [0.67]),
             ("Coppia, 2 figli, un solo reddito (salario medio)", "C_C2", "AW100", "NOEARN_UNEMP", 2, 2, [1.0]),
             ("Coppia, 2 figli, due redditi (100% e 67% del salario medio)", "C_C2", "AW100", "AW67", 2, 2, [1.0, 0.67]),
             ("Coppia senza figli, due redditi (100% e 67%)", "C_C0", "AW100", "AW67", 2, 0, [1.0, 0.67])]
PAESI = {"ITA": "Italia", "FRA": "Francia", "DEU": "Germania", "ESP": "Spagna"}


def tabella_ocse(LU: dict) -> list[dict]:
    o = serie("10e_ocse_taxing_wages")
    anno = int(o[o.paese == "ITA"].anno.max())
    o = o[o.anno == anno]
    aw = float(o[(o.paese == "ITA") & (o.famiglia == "S_C0") & (o.salario_principale == "AW100") & (o.salario_coniuge == "_Z")].lordo.iloc[0])
    out = []
    for nome, h, p, s, ad, fi, quote in CASI_OCSE:
        for paese, it in PAESI.items():
            x = o[(o.paese == paese) & (o.famiglia == h) & (o.salario_principale == p) & (o.salario_coniuge == s)]
            if x.empty:
                continue
            x = x.iloc[0]
            out.append({"caso": nome, "paese": it, "anno": anno, "fonte": "OCSE, Taxing Wages",
                        "lordo_moneta_nazionale": round(x.lordo, 0), "netto_moneta_nazionale": round(x.netto_dopo_imposte_e_prestazioni, 0),
                        "resta_su_100_lordi": round(100 * x.netto_dopo_imposte_e_prestazioni / x.lordo, 2),
                        "aliquota_netta_personale_pct": round(x.aliquota_netta_personale_pct, 2),
                        "cuneo_fiscale_pct": round(x.cuneo_fiscale_pct, 2)})
        # controllo incrociato: lo stesso caso con il calcolatore GovernAI (regole 2026, addizionali medie, senza imposte locali)
        f = famiglia(nome, ad, fi, [aw * q for q in quote], LU[MEDIA], rc_auto=False)
        lordo = f["lordo"]
        netto = f["resta_alla_famiglia"]  # nessuna TARI né RC auto nel luogo medio
        out.append({"caso": nome, "paese": "Italia (calcolo GovernAI, regole 2026)", "anno": 2026,
                    "fonte": "analisi/chi_paga/osservatorio.py", "lordo_moneta_nazionale": round(lordo, 0),
                    "netto_moneta_nazionale": round(netto, 0), "resta_su_100_lordi": round(100 * netto / lordo, 2),
                    "aliquota_netta_personale_pct": round(100 - 100 * netto / lordo, 2), "cuneo_fiscale_pct": None})
    return out


# ---------------------------------------------------------------- proposte non legge
@contextlib.contextmanager
def irpef_2027():
    vecchio = copy.deepcopy(P["irpef"]["scaglioni"]["valore"])
    P["irpef"]["scaglioni"]["valore"] = P["proposte_non_legge"]["irpef_2027"]["scaglioni"]
    try:
        yield
    finally:
        P["irpef"]["scaglioni"]["valore"] = vecchio


def tabella_proposte(LU: dict) -> list[dict]:
    m = LU[MEDIA]
    pr = P["proposte_non_legge"]
    out = []
    for ricavi in (85000.0, 90000.0, 100000.0):
        oggi = next(x for x in lavoro_ordinario(ricavi, m) if x["forma"] == "Partita IVA ordinaria")
        if ricavi <= P["forfettario"]["limite_ricavi"]:
            oggi = lavoro_forfettario(ricavi, m)[0]
        imposta, contr = forfettario_prof(ricavi, m)
        dopo = ricavi - imposta - contr
        out.append({"proposta": "Forfettario fino a 100.000 euro (art. 9, c. 2)", "caso": f"Professionista, ricavi {C.eur(ricavi)}, nessun costo",
                    "netto_legge_2026": oggi["netto"], "netto_proposta": round(dopo, 2), "differenza": round(dopo - oggi["netto"], 2),
                    "nota": "oggi: regime ordinario oltre 85.000 di ricavi; dal 2027 IVA dovuta oltre 85.000" if ricavi > 85000 else "già forfettario oggi"})
    for ral in (30000.0, 50000.0, 60000.0, 70000.0, 100000.0):
        a = dipendente(ral, m)["netto"]
        with irpef_2027():
            b = dipendente(ral, m)["netto"]
        out.append({"proposta": "IRPEF 2027: 33% fino a 55.000 euro (art. 9, c. 1)", "caso": f"Dipendente, RAL {C.eur(ral)}",
                    "netto_legge_2026": round(a, 2), "netto_proposta": round(b, 2), "differenza": round(b - a, 2),
                    "nota": "solo per il 2027"})
    b = pr["bonus_madri_2027"]
    for rr in ((25000.0, 15000.0), (35000.0, 25000.0), (50000.0, 45000.0)):
        f = famiglia("Coppia, due redditi, 2 figli", 2, 2, list(rr), m, rc_auto=False)
        madre = dipendente(rr[1], m)["reddito"]  # si suppone che la madre sia chi guadagna meno
        extra = 12 * b["mese"] if madre <= b["reddito_lavoro_max"] else 0.0
        out.append({"proposta": "Bonus madri lavoratrici 100 euro al mese (art. 57)",
                    "caso": f"Coppia con 2 figli, redditi {C.eur(rr[0])} + {C.eur(rr[1])}",
                    "netto_legge_2026": f["resta_alla_famiglia"], "netto_proposta": round(f["resta_alla_famiglia"] + extra, 2),
                    "differenza": extra, "nota": "nel 2026 c'era già un bonus di 60 euro al mese (INPS), qui non contato: per chi lo prendeva l'aumento vero è di circa 480 euro l'anno" if extra else "niente bonus: la madre guadagna più di 40.000 euro"})
    for x in out:
        x["stato"] = "approvata, non ancora in Gazzetta"
        x["atto"] = pr["atto"]
    return out


# ---------------------------------------------------------------- prove
def prove(LU: dict) -> None:
    def vicino(a, b, tol=0.6):
        assert abs(a - b) <= tol, (a, b)

    m = LU[MEDIA]
    # 1. Il caso dell'utente: forfettario professionista con 100.000 di ricavi e nessun costo (proposta 2027).
    #    reddito 78.000; contributi 26,07% = 20.334,60; sostitutiva 15% su 57.665,40 = 8.649,81; netto 71.015,59
    imp, contr = forfettario_prof(100000, m)
    vicino(contr, 20334.60)
    vicino(imp, 8649.81)
    r = lavoro_forfettario(100000.0, m)[0]
    vicino(r["netto"], 71015.59)
    assert r["regola"] == PROPOSTA
    assert lavoro_forfettario(80000.0, m)[0]["regola"] == LEGGE
    # 2. Dipendente RAL 20.000: reddito 18.162, somma esente 4,8% = 871,78 (L. 207/2024)
    d = dipendente(20000, m)
    vicino(d["reddito"], 18162)
    vicino(somma_esente(d["reddito"]), 871.78)
    # 3. Il dipendente a 100.000 con le addizionali medie dà lo stesso netto del calcolatore "Chi paga davvero"
    x = C.gruppo_dipendente(100000)[0]
    vicino(lavoro_dipendente(100000.0, m)[0]["netto"], 100000 - x["prelievo_totale"])
    # 4. Addizionali di Roma su 27.243 euro: stessi euro della serie comunale 10b (calcolata da un altro programma)
    b = pd.read_csv(SERIE / "10b_addizionali_comuni_2026.csv").set_index("COMUNE")
    for citta in ("ROMA", "MILANO", "NAPOLI", "TORINO", "AOSTA", "BOLZANO"):
        vicino(sum(C.addizionali_separate(27243, LU[citta])), b.loc[citta, "tot_27243"], 1.0)
    # 5. Assegno unico: tabella INPS 2026
    vicino(auu_mese(10000).minorenne, 203.8, 0.01)
    vicino(auu_mese(17500).minorenne, 203.2, 0.01)
    vicino(auu_mese(60000).minorenne, 58.3, 0.01)
    vicino(assegno_unico_anno(10000, 3, True), 12 * (3 * (203.8 + 34.9) + 99.1))
    # 6. ISEE della coppia con un reddito (RAL 25.000) e 2 figli: (22.702,50 - 3.000) / (2,46 + 0,10) = 7.696,29
    vicino(isee([22702.5], 4, 2, False), 19702.5 / 2.56)
    # 7. Detrazione per il coniuge a carico
    vicino(det_coniuge(20000), 690)
    vicino(det_coniuge(10000), 800 - 110 * 10000 / 15000)
    # 8. Conti che tornano: lordo = netto + imposte + contributi in ogni riga
    for riga in tabella_lavoro({MEDIA: m, "ROMA": LU["ROMA"]}):
        vicino(riga["lordo"], riga["netto"] + riga["imposte_totali"] + riga["contributi"], 0.05)
    # 9. IRPEF 2027 proposta: con RAL 70.000 il risparmio è 5.000 x 10 punti = 500 euro (meno addizionali invariate)
    a = dipendente(70000, m)["irpef"]
    with irpef_2027():
        vicino(a - dipendente(70000, m)["irpef"], 500)
    assert P["irpef"]["scaglioni"]["valore"][1][0] == 50000  # le regole 2026 tornano al loro posto
    print("Osservatorio: casi di prova superati.")


def scrivi(nome: str, righe: list[dict]) -> None:
    with open(QUI / nome, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(righe[0].keys()))
        w.writeheader()
        w.writerows(righe)
    print(f"{nome}: {len(righe)} righe")


BP = None


def main() -> None:
    global AUU, BP
    import yaml
    BP = yaml.safe_load((QUI.parents[1] / "programma" / "busta_paga.yaml").read_text(encoding="utf-8"))["regole_2026"]
    AUU = serie("10e_assegno_unico_2026")
    LU = luoghi()
    prove(LU)
    if "--solo-prove" in sys.argv:
        return
    scrivi("osservatorio_lavoro.csv", tabella_lavoro(LU))
    scrivi("osservatorio_famiglie.csv", tabella_famiglie(LU))
    scrivi("osservatorio_ocse.csv", tabella_ocse(LU))
    scrivi("osservatorio_proposte.csv", tabella_proposte(LU))
    scrivi("osservatorio_luoghi.csv", [{k: v for k, v in l.items() if not k.startswith("regimi")} for l in LU.values()])


if __name__ == "__main__":
    main()
