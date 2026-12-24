"""Dati per «Fai una domanda» (docs/domande.html): le stesse misure ufficiali per i 27 Paesi UE, in un solo formato.

Per ogni misura una sola serie per Paese (se i filtri ne lasciano due lo script si ferma: meglio nessun dato che un dato ambiguo).
Se una fonte non risponde o dà dati monchi restano i numeri di prima, con l'errore segnato.
Uso: python 17_domande.py            scarica tutto e scrive docs/domande.json
     python 17_domande.py debito gas  solo alcune misure
"""
from __future__ import annotations

import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from urllib.parse import urlencode

import requests

sys.stdout.reconfigure(encoding="utf-8")
FUORI = Path(__file__).resolve().parents[2] / "docs" / "domande.json"
API = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
PAESI = "IT DE FR ES AT BE BG CY HR DK EE FI EL IE LV LT LU MT NL PL PT CZ SK RO SI SE HU EU27_2020".split()

# id: (nome, unità, decimali, verso, tabella, filtri, parole che la fanno riconoscere, nota)
# unità "%" = quota (le variazioni si danno in punti); verso: +1 alto è meglio, -1 basso è meglio, 0 non lo diciamo noi
M = {
 "disoccupazione": ("Tasso di disoccupazione", "%", 1, -1, "une_rt_a", dict(age="Y15-74", unit="PC_ACT", sex="T"),
    "disoccupazione|disoccupati|disoccupato|senza lavoro", "Persone che cercano lavoro ogni 100 che lavorano o lo cercano, 15-74 anni."),
 "disoccupazione_donne": ("Tasso di disoccupazione delle donne", "%", 1, -1, "une_rt_a", dict(age="Y15-74", unit="PC_ACT", sex="F"),
    "disoccupazione femminile|disoccupazione delle donne|donne disoccupate|disoccupazione tra le donne", "Donne di 15-74 anni."),
 "disoccupazione_giovani": ("Disoccupazione dei giovani", "%", 1, -1, "une_rt_a", dict(age="Y15-24", unit="PC_ACT", sex="T"),
    "disoccupazione giovanile|disoccupazione dei giovani|giovani disoccupati|disoccupazione tra i giovani|giovani senza lavoro", "15-24 anni, ogni 100 giovani che lavorano o cercano lavoro."),
 "occupazione": ("Tasso di occupazione", "%", 1, 1, "lfsi_emp_a", dict(age="Y20-64", unit="PC_POP", sex="T", indic_em="EMP_LFS"),
    "occupazione|occupati|tasso di occupazione|persone che lavorano|chi lavora", "Persone che lavorano ogni 100 di 20-64 anni."),
 "occupazione_donne": ("Tasso di occupazione delle donne", "%", 1, 1, "lfsi_emp_a", dict(age="Y20-64", unit="PC_POP", sex="F", indic_em="EMP_LFS"),
    "occupazione femminile|occupazione delle donne|donne occupate|donne che lavorano|donne lavorano|lavoro delle donne|lavoro femminile", "Donne di 20-64 anni."),
 "neet": ("Giovani che non studiano e non lavorano", "%", 1, -1, "sdg_08_20", dict(unit="PC_POP", sex="T", age="Y15-29"),
    "neet|giovani che non studiano|non studiano e non lavorano|non studia e non lavora|non studiano ne lavorano|non studia ne lavora", "15-29 anni."),
 "inflazione": ("Inflazione media dell'anno", "%", 1, -1, "tec00118", dict(unit="RCH_A_AVG"),
    "inflazione|prezzi|aumento dei prezzi|crescita dei prezzi|carovita|costo della vita|rincari", "Aumento medio dei prezzi rispetto all'anno prima, indice armonizzato europeo."),
 "crescita": ("Crescita dell'economia (PIL reale)", "%", 1, 1, "nama_10_gdp", dict(unit="CLV_PCH_PRE", na_item="B1GQ"),
    "crescita|cresce|crescono|cresciamo|crescita del pil|crescita economica|pil|economia|prodotto interno lordo", "Variazione del PIL sull'anno prima, tolta l'inflazione."),
 "pil_abitante": ("PIL per abitante (media UE = 100)", "indice", 0, 1, "nama_10_pc", dict(unit="PC_EU27_2020_HAB_MPPS_CP", na_item="B1GQ"),
    "pil per abitante|pil pro capite|pil procapite|ricchezza per abitante|ricchezza pro capite|ricchezza|paese piu ricco|piu ricco|piu povero", "A parità di potere d'acquisto: 100 è la media dell'Unione europea."),
 "stipendio": ("Stipendio lordo medio a tempo pieno", "euro l'anno", 0, 1, "nama_10_fte", dict(unit="EUR"),
    "stipendio|stipendi|salario|salari|retribuzione|retribuzioni|paga media|paghe|stipendio medio|busta paga|guadagna|guadagnano|guadagna un lavoratore|guadagnano i lavoratori", "Lordo annuo, riportato al tempo pieno. L'inflazione non è tolta e il costo della vita cambia da Paese a Paese."),
 "debito": ("Debito pubblico in rapporto al PIL", "%", 1, -1, "gov_10dd_edpt1", dict(unit="PC_GDP", na_item="GD", sector="S13"),
    "debito|debito pubblico|debito dello stato|indebitato|indebitati", "Debito di tutte le amministrazioni pubbliche a fine anno."),
 "deficit": ("Saldo dei conti pubblici in rapporto al PIL", "%", 1, 1, "gov_10dd_edpt1", dict(unit="PC_GDP", na_item="B9", sector="S13"),
    "deficit|disavanzo|saldo dei conti|saldo pubblico|conti pubblici|indebitamento netto|avanzo", "Con il segno meno lo Stato spende più di quanto incassa: −3 è un deficit del 3%."),
 "interessi": ("Interessi pagati sul debito pubblico, in rapporto al PIL", "%", 1, -1, "gov_10a_main", dict(unit="PC_GDP", na_item="D41PAY", sector="S13"),
    "interessi|interessi sul debito|interessi del debito|spesa per interessi|costo del debito", ""),
 "tasse": ("Pressione fiscale", "%", 1, 0, "gov_10a_taxag", dict(unit="PC_GDP", na_item="D2_D5_D91_D61_M_D995", sector="S13_S212"),
    "pressione fiscale|tasse|imposte|tassazione|carico fiscale|contributi", "Tasse e contributi in rapporto al PIL. Non dice quanto paga una singola persona."),
 "spesa_pubblica": ("Spesa pubblica totale in rapporto al PIL", "%", 1, 0, "gov_10a_main", dict(unit="PC_GDP", na_item="TE", sector="S13"),
    "spesa pubblica|spesa dello stato|spende lo stato|quanto spende lo stato", ""),
 "spesa_sanita": ("Spesa pubblica per la sanità in rapporto al PIL", "%", 1, 0, "gov_10a_exp", dict(unit="PC_GDP", na_item="TE", sector="S13", cofog99="GF07"),
    "spesa sanitaria|sanita|spesa per la sanita|spesa per la salute|spesa pubblica per la sanita|spesa sanitaria pubblica|salute|ospedali", "Tutte le amministrazioni pubbliche. Non comprende quello che le famiglie pagano di tasca propria."),
 "sanita_abitante": ("Spesa sanitaria totale per abitante", "euro", 0, 0, "hlth_sha11_hf", dict(unit="EUR_HAB", icha11_hf="TOT_HF"),
    "spesa sanitaria per abitante|spesa sanitaria pro capite|sanita per abitante|sanita pro capite|salute per abitante|spesa sanitaria a persona|sanita a persona", "Pubblica e privata insieme. L'inflazione non è tolta."),
 "spesa_istruzione": ("Spesa pubblica per l'istruzione in rapporto al PIL", "%", 1, 0, "gov_10a_exp", dict(unit="PC_GDP", na_item="TE", sector="S13", cofog99="GF09"),
    "istruzione|scuola|spesa per l istruzione|spesa per la scuola|spesa in istruzione|spende per la scuola", ""),
 "spesa_difesa": ("Spesa pubblica per la difesa in rapporto al PIL", "%", 1, 0, "gov_10a_exp", dict(unit="PC_GDP", na_item="TE", sector="S13", cofog99="GF02"),
    "difesa|spesa militare|spese militari|spesa per la difesa|armi|armamenti|esercito", "Conti nazionali europei: il calcolo della NATO è diverso e dà numeri più alti."),
 "spesa_vecchiaia": ("Spesa pubblica per la vecchiaia in rapporto al PIL", "%", 1, 0, "gov_10a_exp", dict(unit="PC_GDP", na_item="TE", sector="S13", cofog99="GF1002"),
    "pensioni|spesa per le pensioni|spesa pensionistica|spesa per la vecchiaia|vecchiaia", "Soprattutto pensioni di vecchiaia. Non comprende quelle ai superstiti e di invalidità."),
 "poverta": ("Persone a rischio di povertà", "%", 1, -1, "ilc_li02", dict(unit="PC", statinfo="MED_EI", rskpovth="B_60", sex="T", age="TOTAL"),
    "poverta|rischio di poverta|poveri|a rischio poverta|persone povere|poverta relativa", "Chi ha un reddito sotto il 60% di quello mediano del proprio Paese. I redditi sono dell'anno prima. Non è la povertà assoluta dell'Istat."),
 "poverta_minori": ("Minori a rischio di povertà", "%", 1, -1, "ilc_li02", dict(unit="PC", statinfo="MED_EI", rskpovth="B_60", sex="T", age="Y_LT18"),
    "poverta minorile|bambini poveri|minori poveri|poverta dei minori|poverta dei bambini|poverta infantile|minori a rischio di poverta|bambini a rischio di poverta|poverta tra i minori|poverta tra i bambini", "Sotto i 18 anni."),
 "disuguaglianza": ("Disuguaglianza dei redditi (indice di Gini)", "indice", 1, -1, "ilc_di12", dict(statinfo="GINI_HND", age="TOTAL"),
    "disuguaglianza|disuguaglianze|diseguaglianza|diseguaglianze|gini|distanza tra ricchi e poveri|divario tra ricchi e poveri", "Da 0 (tutti uguali) a 100 (tutto a uno solo)."),
 "abbandono": ("Giovani che lasciano presto la scuola", "%", 1, -1, "sdg_04_10", dict(unit="PC", sex="T"),
    "abbandono scolastico|dispersione scolastica|lasciano la scuola|lasciano presto la scuola|abbandonano la scuola|abbandono", "18-24 anni con al massimo la licenza media e fuori da ogni corso."),
 "laureati": ("Laureati tra i 25 e i 34 anni", "%", 1, 1, "edat_lfse_03", dict(unit="PC", sex="T", age="Y25-34", isced11="ED5-8"),
    "laureati|laurea|giovani laureati|titolo universitario|universita", ""),
 "popolazione": ("Popolazione al 1° gennaio", "abitanti", 0, 0, "demo_gind", dict(indic_de="JAN"),
    "popolazione|abitanti|quante persone vivono|quanti siamo", ""),
 "nascite": ("Bambini nati nell'anno", "nati", 0, 0, "demo_gind", dict(indic_de="LBIRTH"),
    "nascite|nati|bambini nati|neonati|quanti bambini nascono", ""),
 "natalita": ("Nascite ogni 1.000 abitanti", "ogni 1.000", 1, 0, "demo_gind", dict(indic_de="GBIRTHRT"),
    "natalita|tasso di natalita|denatalita|nascite per abitante|nascite ogni 1000 abitanti", ""),
 "figli": ("Numero medio di figli per donna", "figli", 2, 0, "demo_find", dict(indic_de="TOTFERRT"),
    "figli per donna|fecondita|fertilita|tasso di fecondita|tasso di fertilita|quanti figli|numero medio di figli", ""),
 "anziani": ("Persone di 65 anni e più", "%", 1, 0, "demo_pjanind", dict(indic_de="PC_Y65_MAX"),
    "anziani|over 65|persone anziane|65 anni e piu|quota di anziani|sopra i 65 anni|invecchiamento", "Ogni 100 abitanti."),
 "vita": ("Speranza di vita alla nascita", "anni", 1, 1, "demo_mlexpec", dict(unit="YR", sex="T", age="Y_LT1"),
    "speranza di vita|aspettativa di vita|vita media|quanto si vive|vive piu a lungo|si vive di piu|anni si vive|si vive in media|vivere piu a lungo|vivono di piu|viviamo di piu", ""),
 "rinnovabili": ("Energia da fonti rinnovabili", "%", 1, 1, "nrg_ind_ren", dict(unit="PC", nrg_bal="REN"),
    "rinnovabili|energia rinnovabile|fonti rinnovabili|energie rinnovabili|energia pulita", "Ogni 100 unità di energia consumata, compresi trasporti e riscaldamento."),
 "rinnovabili_elettricita": ("Elettricità da fonti rinnovabili", "%", 1, 1, "nrg_ind_ren", dict(unit="PC", nrg_bal="REN_ELC"),
    "elettricita rinnovabile|elettricita da rinnovabili|elettricita da fonti rinnovabili|corrente rinnovabile|elettricita pulita", ""),
 "dipendenza_energia": ("Energia importata dall'estero", "%", 1, -1, "nrg_ind_id", dict(unit="PC", siec="TOTAL"),
    "dipendenza energetica|energia importata|importazioni di energia|importa energia|importiamo energia|energia importiamo|quanta energia importa|energia dall estero|dipende dall estero", "Quanta dell'energia usata viene dall'estero, al netto di quella venduta."),
 "emissioni": ("Emissioni di gas serra per abitante", "tonnellate", 1, -1, "sdg_13_10", dict(unit="T_HAB", src_crf="TOTX4_MEMO"),
    "emissioni|gas serra|co2|anidride carbonica|inquinamento da co2", "Tonnellate di CO₂ equivalente, senza foreste e uso del suolo."),
 "elettricita": ("Prezzo dell'elettricità per le famiglie", "euro per kWh", 3, -1, "nrg_pc_204", dict(siec="E7000", nrg_cons="KWH2500-4999", unit="KWH", tax="I_TAX", currency="EUR"),
    "prezzo dell elettricita|elettricita|energia elettrica|corrente|bolletta della luce|luce|bollette", "Tasse comprese, consumi tra 2.500 e 5.000 kWh l'anno. Media dei due semestri, calcolata da noi."),
 "gas": ("Prezzo del gas per le famiglie", "euro per kWh", 3, -1, "nrg_pc_202", dict(siec="G3000", nrg_cons="GJ20-199", unit="KWH", tax="I_TAX", currency="EUR"),
    "prezzo del gas|gas|metano|bolletta del gas|costo del gas", "Tasse comprese, consumi tra 20 e 200 GJ l'anno. Media dei due semestri, calcolata da noi."),
 "treni_merci": ("Merci trasportate su treno", "milioni di tonnellate-chilometro", 0, 0, "rail_go_total", dict(unit="MIO_TKM"),
    "treni merci|merci su treno|merci su rotaia|trasporto merci ferroviario|merci in treno|merci per ferrovia|trasporto ferroviario delle merci", "Una tonnellata portata per un chilometro vale 1. Non è il numero dei treni."),
 "quota_treno": ("Quota del treno nel trasporto merci via terra", "%", 1, 1, "tran_hv_frmod", dict(unit="PC", tra_mode="RAIL"),
    "quota del treno|quota merci su treno|quota di merci su treno|percentuale di merci su treno|quota su rotaia|quota ferroviaria", "Rispetto a treno, strada e fiumi insieme."),
 "omicidi": ("Omicidi ogni 100.000 abitanti", "ogni 100.000", 2, -1, "crim_off_cat", dict(unit="P_HTHAB", iccs="ICCS0101"),
    "omicidi|omicidio|assassinii|uccisioni|persone uccise", "Omicidi volontari registrati dalla polizia. Sono numeri piccoli: qualche centesimo in più o in meno può essere un caso."),
 "morti_strada": ("Morti in incidenti stradali ogni 100.000 abitanti", "ogni 100.000", 1, -1, "sdg_11_40", dict(unit="RT", tra_infr="TOTAL"),
    "morti sulla strada|morti sulle strade|persone sulle strade|morti in strada|morti stradali|incidenti stradali|vittime della strada|sicurezza stradale", ""),
 "ricerca": ("Spesa per ricerca e sviluppo in rapporto al PIL", "%", 2, 1, "rd_e_gerdtot", dict(unit="PC_GDP", sectperf="TOTAL"),
    "ricerca|ricerca e sviluppo|investimenti in ricerca|investimento in ricerca|spesa in ricerca|spesa per la ricerca|innovazione", "Pubblica e privata insieme."),
 "investimenti": ("Investimenti in rapporto al PIL", "%", 1, 1, "nama_10_gdp", dict(unit="PC_GDP", na_item="P51G"),
    "investimenti|investimento", "Pubblici e privati insieme: edifici, macchinari, opere, software."),
 "turismo": ("Notti passate dai turisti in alberghi e simili", "notti", 0, 1, "tour_occ_ninat", dict(unit="NR", c_resid="TOTAL", nace_r2="I551-I553"),
    "turismo|turisti|presenze turistiche|notti dei turisti|notti in albergo", "Italiani e stranieri. Non è il numero di turisti: chi resta tre notti conta tre."),
 "riciclo": ("Rifiuti urbani riciclati", "%", 1, 1, "sdg_11_60", dict(unit="PC"),
    "riciclo|ricicla|riciclano|ricicliamo|rifiuti riciclati|riciclaggio|raccolta differenziata|rifiuti", "Rifiuti riciclati o trasformati in compost ogni 100 prodotti. È diverso dalla raccolta differenziata."),
}


def scarica(chiave: str) -> dict:
    nome, unita, dec, verso, tab, filtri, parole, nota = M[chiave]
    url = API + tab + "?" + urlencode([*filtri.items(), *[("geo", g) for g in PAESI], ("sinceTimePeriod", "2000")])
    for prova in range(3):
        try:
            r = requests.get(url, timeout=50)
            r.raise_for_status()
            break
        except requests.RequestException:
            if prova == 2:
                raise
            time.sleep(2 * (prova + 1))
    js = r.json()
    dims, size = js["id"], js["size"]
    libere = [d for d, n in zip(dims, size) if n > 1 and d not in ("geo", "time")]
    if libere:
        raise ValueError(f"filtri incompleti: {libere}")
    ig, it = js["dimension"]["geo"]["category"]["index"], js["dimension"]["time"]["category"]["index"]
    assert dims.index("geo") < dims.index("time")
    n_t = len(it)
    dati: dict = {}
    for g, a in ig.items():
        punti = {}
        for t, b in it.items():
            v = js["value"].get(str(a * n_t + b))
            if v is not None:
                punti[t] = [v, js.get("status", {}).get(str(a * n_t + b), "")]
        if any("-S" in t for t in punti):  # semestri: media solo se ci sono tutti e due
            anni = {t[:4] for t in punti}
            punti = {y: [round((punti[f"{y}-S1"][0] + punti[f"{y}-S2"][0]) / 2, 5), "".join(sorted(set(punti[f"{y}-S1"][1] + punti[f"{y}-S2"][1])))]
                     for y in sorted(anni) if f"{y}-S1" in punti and f"{y}-S2" in punti}
        if punti:
            dati["UE" if g == "EU27_2020" else "GR" if g == "EL" else g] = punti
    if "IT" not in dati or len(dati) < 15:
        raise ValueError(f"solo {len(dati)} Paesi, Italia {'sì' if 'IT' in dati else 'no'}")
    return dict(nome=nome, unita=unita, dec=dec, verso=verso, parole=parole.split("|"), nota=nota, tabella=tab,
                aggiornato=(js.get("updated") or "")[:10], scaricato=date.today().isoformat(), dati=dati)


def main() -> int:
    prima = json.loads(FUORI.read_text(encoding="utf-8"))["misure"] if FUORI.exists() else {}
    scelte = [k for k in M if not sys.argv[1:] or k in sys.argv[1:]]
    nuove, errori = dict(prima), {}

    def prova(k):
        try:
            return k, scarica(k), ""
        except Exception as e:  # noqa: BLE001
            return k, None, f"{type(e).__name__}: {str(e)[:160]}"

    conta = lambda m: sum(len(v) for v in m["dati"].values())  # noqa: E731
    with ThreadPoolExecutor(4) as ex:
        for k, m, e in ex.map(prova, scelte):
            if m and k in prima and conta(m) < 0.8 * conta(prima[k]):
                m, e = None, f"dati monchi: {conta(prima[k])} numeri prima"
            if m:
                nuove[k] = m
                print(f"ok     {k:24} {len(m['dati'])} Paesi, Italia {min(m['dati']['IT'])}-{max(m['dati']['IT'])}: {list(m['dati']['IT'].values())[-1][0]}")
            else:
                errori[k] = e
                print(f"ERRORE {k:24} {e}")
    nuove = {k: nuove[k] for k in M if k in nuove}
    tmp = FUORI.with_suffix(".tmp")
    tmp.write_text(json.dumps(dict(creato=date.today().isoformat(), errori=errori, misure=nuove), ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    tmp.replace(FUORI)
    print(f"{len(nuove)} misure, {FUORI.stat().st_size // 1024} KB, {len(errori)} errori")
    return 1 if errori else 0


if __name__ == "__main__":
    sys.exit(main())
