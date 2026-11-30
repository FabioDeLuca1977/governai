"""Area 02 (lavoro): la «gavetta» al tempo dell'AI. Da quali canali entrano i giovani nel lavoro e quanto sono solidi.

Domanda: se l'AI automatizza i compiti di routine che una volta si davano a chi comincia, dove imparano il mestiere i
giovani? Lo script non misura l'effetto dell'AI (in Italia non ci sono ancora dati per farlo), ma i canali di ingresso
che dovrebbero assorbirlo e il loro confronto con i Paesi ad apprendistato forte (Germania, Austria, Svizzera).

Serie prodotte (tutte in dati/serie, registro _registro_02c.csv):
- 02c_temporanei_giovani: quota di dipendenti a termine per età e, tra i giovani a termine, quanti lo sono perché non
  hanno trovato un posto stabile e quanti perché sono in formazione (apprendistato, tirocinio). Eurostat lfsa_etgar.
- 02c_apprendisti_per_mille: studenti in percorsi duali scuola-lavoro del secondo ciclo (ISCED 3 «school and
  work-based») ogni 1.000 dipendenti di 15-64 anni (Eurostat educ_uoe_enrs04 e lfsa_eegaed); per l'Italia, che
  Eurostat non riporta, si usano i dati INPS-INAPP sull'apprendistato di primo livello e sul totale (2022).
- 02c_salari_giovani: retribuzione oraria mediana sotto i 30 anni e rapporto con quella di tutti i dipendenti, in
  parità di potere d'acquisto (Eurostat earn_ses_pub2a, indagine sulla struttura delle retribuzioni 2018 e 2022).
- 02c_imprese_ivt: imprese che impiegano persone in formazione iniziale (apprendisti, tirocinanti), % del totale
  (Eurostat trng_cvt_34s, indagine CVTS 2015 e 2020).
- 02c_assunzioni_inps: assunzioni nel settore privato per tipo di contratto, 2024-2025 (INPS, Osservatorio sul mercato
  del lavoro, gennaio-dicembre 2025, letto dal PDF).
- 02c_cifre_puntuali: cifre tratte da rapporti ufficiali e studi (apprendistato, tirocini, ITS Academy, Excelsior,
  comunicazioni obbligatorie, personale pubblico, evidenze su AI e giovani), con fonte e URL. Sono trascritte a mano:
  vanno ricontrollate sul documento quando esce una nuova edizione.
- 02c_stima_pa_ingressi: stima d'ordine di grandezza di quanti posti d'ingresso nella PA verrebbero meno con la regola
  di non sostituzione della proposta 09-C11 (ipotesi dichiarate nella colonna «ipotesi»).

Esecuzione: python 02c_giovani_ingresso_ai.py   (dalla cartella dati/script; PYTHONIOENCODING=utf-8 su Windows)
"""
from __future__ import annotations

import io
import re
import sys

import pandas as pd
import requests

from fonti import eurostat, salva

AREA = "02c"
PAESI = ["IT", "DE", "AT", "CH", "FR", "ES", "EU27_2020"]
URL_INPS = ("https://www.inps.it/content/dam/inps-site/pdf/dati-analisi-bilanci/osservatori-statistici/"
            "osservatorio-precariato/OssMercato_Lavoro_GEN-DIC2024-2025.pdf")
URL_INAPP_APP = "https://bollettinoadapt.it/wp-content/uploads/2024/11/INAPP_XXII-Rapporto-apprendistato_ES_2024.pdf"
URL_INAPP_TIR = ("https://www.bollettinoadapt.it/wp-content/uploads/2025/12/"
                 "INAPP_Chiozza-Senatore_V-Rapporto-monitoraggio-nazionale-Tirocini-extracurricolari_2025.pdf")
URL_CO = "https://www.cliclavoro.gov.it/sites/default/files/2025-09/Rapporto-annuale-sulle-comunicazioni-obbligatorie-2025.pdf"
URL_EXC = "https://www.romagna.camcom.it/file/6656/e69c3240/Ita_Boll_2025.pdf"
URL_ILO = "https://www.ilo.org/sites/default/files/2026-08/GET_Youth_2026_Note%20Italy%20in%20IT.pdf"

# Apprendistato in Italia, numero medio annuo di rapporti di lavoro (INPS UniEmens, XXII Rapporto INAPP, tab. 1.1-1.2;
# 2022 provvisorio). Il primo livello è l'unico vicino al «duale» tedesco (porta a un titolo del secondo ciclo).
APP_IT = {2021: {"totale": 544_835, "primo_livello": 10_256, "professionalizzante": 533_401, "alta_formazione": 1_178},
          2022: {"totale": 569_264, "primo_livello": 11_775, "professionalizzante": 556_181, "alta_formazione": 1_307}}


def temporanei() -> pd.DataFrame:
    d = eurostat("lfsa_etgar", since="2015", geo=PAESI, sex="T", age=["Y15-24", "Y15-29", "Y25-59", "Y20-64"],
                 unit=["PC_SAL", "PC_SAL_TEMP"], reason=["TOTAL", "NF_PJOB", "EDUC_TNG"])
    d["indicatore"] = d.unit.map({"PC_SAL": "% dei dipendenti", "PC_SAL_TEMP": "% dei dipendenti a termine"}) + " | " + \
        d.reason.map({"TOTAL": "a termine (tutti i motivi)", "NF_PJOB": "a termine: non ha trovato un posto stabile",
                      "EDUC_TNG": "a termine: in formazione (apprendistato, tirocinio)"})
    d = d[~((d.unit == "PC_SAL_TEMP") & (d.reason == "TOTAL"))]
    out = d[["geo", "age", "indicatore", "time", "valore", "flag"]].rename(columns={"geo": "paese", "age": "eta", "time": "anno"})
    out.attrs["aggiornato"] = d.attrs.get("aggiornato", "")
    return out.sort_values(["indicatore", "eta", "paese", "anno"])


def apprendisti() -> pd.DataFrame:
    s = eurostat("educ_uoe_enrs04", since="2015", geo=PAESI, sex="T", worktime="TOTAL", sector="TOT_SEC",
                 isced11=["ED3SW", "ED35"])
    e = eurostat("lfsa_eegaed", since="2015", geo=PAESI, sex="T", age="Y15-64", isced11="TOTAL", unit="THS_PER")
    sw = s[s.isced11 == "ED3SW"][["geo", "time", "valore"]].rename(columns={"valore": "studenti_duali"})
    voc = s[s.isced11 == "ED35"][["geo", "time", "valore"]].rename(columns={"valore": "studenti_professionali"})
    emp = e[["geo", "time", "valore"]].rename(columns={"valore": "dipendenti_mila"})
    x = sw.merge(voc, on=["geo", "time"], how="outer").merge(emp, on=["geo", "time"], how="left")
    x["fonte_numeratore"] = "Eurostat educ_uoe_enrs04, ISCED 3 school and work-based"
    righe = []
    for anno, v in APP_IT.items():
        dip = emp[(emp.geo == "IT") & (emp.time == str(anno))].dipendenti_mila
        dip = float(dip.iloc[0]) if len(dip) else None
        righe.append({"geo": "IT", "time": str(anno), "studenti_duali": v["primo_livello"], "dipendenti_mila": dip,
                      "fonte_numeratore": "INPS-INAPP, apprendistato di primo livello (media annua)"})
        righe.append({"geo": "IT (tutti gli apprendisti)", "time": str(anno), "studenti_duali": v["totale"],
                      "dipendenti_mila": dip, "fonte_numeratore": "INPS-INAPP, apprendistato di tutti i tipi (97,7% professionalizzante)"})
    x = pd.concat([x[x.studenti_duali.notna()], pd.DataFrame(righe)], ignore_index=True)
    x["per_mille_dipendenti"] = (x.studenti_duali / x.dipendenti_mila).round(1)
    x["quota_duale_su_professionale_pct"] = (100 * x.studenti_duali / x.studenti_professionali).round(1)
    x = x.rename(columns={"geo": "paese", "time": "anno"}).sort_values(["paese", "anno"])
    x.attrs["aggiornato"] = s.attrs.get("aggiornato", "")
    return x


def salari() -> pd.DataFrame:
    d = eurostat("earn_ses_pub2a", geo=PAESI, age=["TOTAL", "Y_LT30"], unit="PPS")
    p = d.pivot_table(index=["geo", "time"], columns="age", values="valore").reset_index()
    p["rapporto_under30_su_totale"] = (p.Y_LT30 / p.TOTAL).round(3)
    ue = p[p.geo == "EU27_2020"].set_index("time").Y_LT30
    p["under30_vs_ue_pct"] = (100 * (p.Y_LT30 / p.time.map(ue) - 1)).round(1)
    p = p.rename(columns={"geo": "paese", "time": "anno", "TOTAL": "mediana_oraria_tutti_pps", "Y_LT30": "mediana_oraria_under30_pps"})
    p.attrs["aggiornato"] = d.attrs.get("aggiornato", "")
    return p


def imprese_ivt() -> pd.DataFrame:
    d = eurostat("trng_cvt_34s", geo=PAESI, unit="PC")
    out = d[["geo", "size_emp", "time", "valore", "flag"]].rename(
        columns={"geo": "paese", "size_emp": "dimensione", "time": "anno", "valore": "pct_imprese_con_formazione_iniziale"})
    out.attrs["aggiornato"] = d.attrs.get("aggiornato", "")
    return out.sort_values(["dimensione", "paese", "anno"])


def assunzioni_inps() -> pd.DataFrame:
    import pypdf
    r = requests.get(URL_INPS, headers={"User-Agent": "Mozilla/5.0 (GovernAI ricerca)"}, timeout=120)
    r.raise_for_status()
    testo = "\n".join(p.extract_text() or "" for p in pypdf.PdfReader(io.BytesIO(r.content)).pages)
    riga = re.search(r"gen - dic ([\d\. ]+)\n", testo)
    if not riga:
        raise RuntimeError("Tabella 1 INPS non trovata: il formato del PDF è cambiato")
    n = [int(v.replace(".", "")) for v in riga.group(1).split()]
    tipi = ["tempo indeterminato", "a termine", "apprendistato", "stagionali", "somministrazione", "intermittente", "totale"]
    righe = [{"tipo": t, "anno": a, "assunzioni": n[2 * i + j]} for i, t in enumerate(tipi) for j, a in enumerate((2024, 2025))]
    d = pd.DataFrame(righe)
    tot = d[d.tipo == "totale"].set_index("anno").assunzioni
    d["quota_pct"] = (100 * d.assunzioni / d.anno.map(tot)).round(1)
    return d


def cifre_puntuali() -> pd.DataFrame:
    c = [
        # Apprendistato
        ("Apprendistato", "Rapporti di apprendistato, media annua", 2022, 569_264, "numero", "INAPP, XXII Rapporto (dati INPS, provvisori)", URL_INAPP_APP),
        ("Apprendistato", "Quota professionalizzante sul totale", 2022, 97.7, "%", "INAPP, XXII Rapporto", URL_INAPP_APP),
        ("Apprendistato", "Apprendisti di primo livello (duale, titolo del secondo ciclo)", 2022, 11_775, "numero", "INAPP, XXII Rapporto", URL_INAPP_APP),
        ("Apprendistato", "Apprendisti di alta formazione e ricerca", 2022, 1_307, "numero", "INAPP, XXII Rapporto", URL_INAPP_APP),
        ("Apprendistato", "Assunzioni in apprendistato", 2022, 365_886, "numero", "INAPP, XXII Rapporto", URL_INAPP_APP),
        ("Apprendistato", "Trasformazioni a tempo indeterminato", 2022, 114_554, "numero", "INAPP, XXII Rapporto", URL_INAPP_APP),
        ("Apprendistato", "Cessazioni (73,1% dimissioni; 61,3% entro un anno)", 2022, 222_314, "numero", "INAPP, XXII Rapporto", URL_INAPP_APP),
        ("Apprendistato", "Apprendisti iscritti alla formazione pubblica regionale", 2022, 120_228, "numero", "INAPP, XXII Rapporto", URL_INAPP_APP),
        ("Apprendistato", "Quota del Mezzogiorno sul professionalizzante", 2022, 19.4, "%", "INAPP, XXII Rapporto", URL_INAPP_APP),
        ("Apprendistato", "Apprendisti confermati a fine periodo formativo", 2025, 115_000, "numero", "INPS, Osservatorio mercato del lavoro", URL_INPS),
        # Tirocini extracurricolari
        ("Tirocini", "Tirocini extracurricolari avviati", 2023, 281_376, "numero", "INAPP, V Rapporto tirocini (CO)", URL_INAPP_TIR),
        ("Tirocini", "Calo degli avvii rispetto al 2019", 2023, -75_000, "numero (circa)", "INAPP, V Rapporto tirocini", URL_INAPP_TIR),
        ("Tirocini", "Quota di primi ingressi dei giovani avvenuti con un tirocinio", 2023, 10, "%", "INAPP, V Rapporto tirocini", URL_INAPP_TIR),
        ("Tirocini", "Under 30 senza esperienze di lavoro nei 5 anni prima, tirocini 2021-23", 2023, 307_000, "persone (circa)", "INAPP, V Rapporto tirocini", URL_INAPP_TIR),
        ("Tirocini", "Inserimento al lavoro a 6 mesi dalla fine", 2023, 55.5, "%", "INAPP, V Rapporto tirocini", URL_INAPP_TIR),
        ("Tirocini", "Trasformazione presso lo stesso ospitante a 6 mesi", 2023, 32.7, "%", "INAPP, V Rapporto tirocini", URL_INAPP_TIR),
        ("Tirocini", "Inserimento a 6 mesi: professioni non qualificate", 2023, 30.9, "%", "INAPP, V Rapporto tirocini", URL_INAPP_TIR),
        ("Tirocini", "Inserimento a 6 mesi: Isole", 2023, 44.4, "%", "INAPP, V Rapporto tirocini", URL_INAPP_TIR),
        ("Tirocini", "Indennità minima delle Linee guida 2017", 2017, 300, "euro lordi al mese", "INAPP, V Rapporto tirocini", URL_INAPP_TIR),
        ("Tirocini", "Indennità minima più alta (Lazio)", 2025, 800, "euro lordi al mese", "INAPP, V Rapporto tirocini", URL_INAPP_TIR),
        # Primo contratto
        ("Primo contratto", "Under 25 attivati: quota con tempo indeterminato", 2024, 7.3, "%", "Ministero del lavoro, Rapporto CO 2025", URL_CO),
        ("Primo contratto", "Under 25 attivati: quota con apprendistato", 2024, 13.6, "%", "Ministero del lavoro, Rapporto CO 2025", URL_CO),
        ("Primo contratto", "Under 25 attivati: intermittente e spettacolo («altro»)", 2024, 16.1, "%", "Ministero del lavoro, Rapporto CO 2025", URL_CO),
        ("Primo contratto", "25-34 anni attivati: quota con tempo indeterminato", 2024, 19.5, "%", "Ministero del lavoro, Rapporto CO 2025", URL_CO),
        ("Primo contratto", "Dipendenti 15-29 anni a termine", 2025, 31.3, "%", "OIL, GET Youth 2026 Nota Italia", URL_ILO),
        # ITS Academy
        ("ITS Academy", "Diplomati occupati a 12 mesi (monitoraggio 2025)", 2025, 84, "%", "INDIRE (via scheda Unioncamere Campania)", "https://sni.unioncamere.it/sites/default/files/contenuto_redazione/notizie/file/ITS_ACADEMY_MONITORAGGIO_2025_FOCUS_CAMPANIA.pdf"),
        ("ITS Academy", "Occupati in area coerente con il percorso", 2025, 93, "%", "INDIRE (via scheda Unioncamere Campania)", "https://sni.unioncamere.it/sites/default/files/contenuto_redazione/notizie/file/ITS_ACADEMY_MONITORAGGIO_2025_FOCUS_CAMPANIA.pdf"),
        # Domanda delle imprese
        ("Imprese", "Entrate previste", 2025, 5_807_270, "numero", "Unioncamere-Ministero del lavoro, Excelsior 2025", URL_EXC),
        ("Imprese", "Quota di entrate per giovani fino a 30 anni", 2025, 27, "%", "Excelsior 2025", URL_EXC),
        ("Imprese", "Entrate per cui è richiesta esperienza specifica", 2025, 64, "%", "Excelsior 2025", URL_EXC),
        ("Imprese", "Entrate con titolo terziario per cui è richiesta esperienza", 2025, 86, "%", "Excelsior 2025", URL_EXC),
        ("Imprese", "Entrate di difficile reperimento", 2025, 47, "%", "Excelsior 2025", URL_EXC),
        ("Imprese", "Imprese che hanno ospitato almeno un tirocinante (2024)", 2024, 12, "%", "Excelsior 2025", URL_EXC),
        ("Imprese", "Imprese formatrici con corsi: formazione per neoassunti come finalità principale", 2024, 16, "%", "Excelsior 2025", URL_EXC),
        ("Imprese", "Imprese che formano con affiancamento", 2025, 16, "%", "Excelsior 2025", URL_EXC),
        # Personale pubblico
        ("PA", "Dipendenti pubblici under 30", 2024, 209_666, "numero", "RGS, Conto annuale 2024 (via FPA, stampa)", "https://lentepubblica.it/cittadini-e-imprese/dipendenti-pubblici-under-30-boom-del-33-in-un-anno-ma-oltre-meta-della-pa-ha-piu-di-50-anni/"),
        ("PA", "Dipendenti pubblici under 30, quota sul totale", 2024, 6.2, "%", "RGS, Conto annuale 2024 (via FPA, stampa)", "https://lentepubblica.it/cittadini-e-imprese/dipendenti-pubblici-under-30-boom-del-33-in-un-anno-ma-oltre-meta-della-pa-ha-piu-di-50-anni/"),
        ("PA", "Dipendenti pubblici under 30 nel 2023", 2023, 157_900, "numero", "RGS, Conto annuale (via stampa)", "https://www.teleborsa.it/News/2026/07/07/pa-al-bivio-generazionale-in-un-anno-33percent-di-dipendenti-pubblici-under-30-209.html"),
        # AI e giovani: studi
        ("AI e giovani", "USA, 22-25enni nelle professioni più esposte: occupazione sotto il controfattuale", 2026, -19, "% rispetto ai meno esposti", "Brynjolfsson, Chandar, Chen, Canaries, vers. agosto 2026 (working paper, dati ADP)", "https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf"),
        ("AI e giovani", "Danimarca, effetto su salari e ore 2 anni dopo: escluso oltre", 2025, 2, "% (nullo stimato)", "Humlum, Vestergaard, NBER WP 33777", "https://www.nber.org/papers/w33777"),
        ("AI e giovani", "Mondo, occupazione 15-29 nelle categorie più esposte alla GenAI", 2026, 6.1, "%", "OIL, GET Youth 2026", URL_ILO),
        ("AI e giovani", "Europa settentrionale, meridionale e occidentale: idem", 2026, 14.9, "%", "OIL, GET Youth 2026", URL_ILO),
        ("AI e giovani", "Italia, 16-24enni che hanno usato la GenAI (UE 63,8%)", 2025, 47.2, "%", "Eurostat via OIL, Nota Italia 2026", URL_ILO),
        ("AI e apprendimento", "Assistenza clienti: aumento di produttività medio con l'AI", 2023, 14, "%", "Brynjolfsson, Li, Raymond, NBER WP 31161 (QJE 2025: circa 15%)", "https://www.nber.org/papers/w31161"),
        ("AI e apprendimento", "Assistenza clienti: aumento per i meno esperti", 2023, 34, "%", "Brynjolfsson, Li, Raymond, NBER WP 31161", "https://www.nber.org/papers/w31161"),
        ("AI e apprendimento", "Programmatori junior: punteggio al test di comprensione con AI vs senza", 2026, -17, "% (circa 50% vs 65%)", "Shen, Tamkin, Anthropic, arXiv 2601.20245 (preprint, 52 persone)", "https://www.anthropic.com/research/AI-assistance-coding-skills"),
        ("AI e apprendimento", "Endoscopisti: tasso di adenomi rilevati senza AI dopo l'uso dell'AI (prima 28,4%)", 2025, 22.4, "%", "Budzyń et al., Lancet Gastroenterol Hepatol 2025 (osservazionale)", "https://wrap.warwick.ac.uk/id/eprint/191005"),
    ]
    return pd.DataFrame(c, columns=["tema", "indicatore", "anno", "valore", "unita", "fonte", "url"])


def stima_pa(cifre: pd.DataFrame) -> pd.DataFrame:
    """Ordine di grandezza dei posti d'ingresso che la regola di non sostituzione di 09-C11 toglierebbe ai giovani."""
    u30_24 = 209_666
    u30_23 = 157_900
    aumento = u30_24 - u30_23
    righe = []
    for scenario, posti, quota_giovani in [("prudente", 6_000, 0.3), ("centrale", 12_000, 0.5), ("alto", 18_000, 0.7)]:
        persi = posti * quota_giovani
        righe.append({"scenario": scenario, "posti_non_sostituiti_anno": posti, "quota_che_sarebbe_andata_a_under30": quota_giovani,
                      "posti_ingresso_under30_in_meno_anno": int(persi),
                      "rispetto_allo_stock_under30_2024_pct": round(100 * persi / u30_24, 1),
                      "rispetto_aumento_under30_2023_24_pct": round(100 * persi / aumento, 1),
                      "ipotesi": "posti non sostituiti 6.000-18.000 l'anno (scheda 09-C11, 5-15% di circa 120.000 uscite); "
                                 "quota che sarebbe andata a under 30 ipotizzata 30-70% perché le funzioni automatizzate sono "
                                 "profili amministrativi d'ingresso; aumento 2023-24 degli under 30 gonfiato dai concorsi PNRR"})
    return pd.DataFrame(righe)


def main() -> int:
    eu = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
    t = temporanei()
    salva(t, "02c_temporanei_giovani", "Eurostat, EU-LFS, lfsa_etgar", eu.format("lfsa_etgar"),
          "dipendenti a termine per età e motivo; in Italia la quota «in formazione» cala dal 2023: verificare se è un cambio di classificazione", area=AREA)
    a = apprendisti()
    salva(a, "02c_apprendisti_per_mille", "Eurostat educ_uoe_enrs04 e lfsa_eegaed; INAPP-INPS per l'Italia", eu.format("educ_uoe_enrs04"),
          "studenti in percorsi duali ISCED 3 ogni 1.000 dipendenti 15-64; per l'Italia apprendisti di primo livello e tutti gli apprendisti (non confrontabili)", area=AREA)
    s = salari()
    salva(s, "02c_salari_giovani", "Eurostat, Structure of earnings survey, earn_ses_pub2a", eu.format("earn_ses_pub2a"),
          "mediana oraria in PPS, esclusi gli apprendisti, imprese con almeno 10 addetti", area=AREA)
    i = imprese_ivt()
    salva(i, "02c_imprese_ivt", "Eurostat, CVTS, trng_cvt_34s", eu.format("trng_cvt_34s"),
          "imprese con almeno 10 addetti che impiegano persone in formazione iniziale (IVT)", area=AREA)
    try:
        n = assunzioni_inps()
        salva(n, "02c_assunzioni_inps", "INPS, Osservatorio sul mercato del lavoro, gen-dic 2025 (Tab. 1)", URL_INPS,
              "settore privato, esclusi domestici e operai agricoli; 2025 provvisorio", area=AREA)
        print(n.to_string(index=False))
    except Exception as e:  # il PDF INPS cambia nome a ogni aggiornamento
        print(f"ATTENZIONE: assunzioni INPS non aggiornate ({e})", file=sys.stderr)
    c = cifre_puntuali()
    salva(c, "02c_cifre_puntuali", "Rapporti INAPP, INPS, Ministero del lavoro, Unioncamere, INDIRE, RGS, OIL e studi citati", URL_INAPP_APP,
          "cifre trascritte dai documenti il 30/11/2026; vedi colonna url", area=AREA)
    p = stima_pa(c)
    salva(p, "02c_stima_pa_ingressi", "Stima GovernAI su scheda 09-C11 e Conto annuale RGS 2024", "programma/schede/12_pa_produttiva.md",
          "ordine di grandezza, non una previsione", area=AREA)
    ult = lambda df: df[df.anno == df.anno.max()]
    print(ult(t[t.eta == "Y15-29"]).to_string(index=False))
    print(a[["paese", "anno", "studenti_duali", "per_mille_dipendenti", "fonte_numeratore"]].groupby("paese").tail(1).to_string(index=False))
    print(s.to_string(index=False))
    print(i[i.dimensione == "TOTAL"].to_string(index=False))
    print(p.drop(columns="ipotesi").to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
