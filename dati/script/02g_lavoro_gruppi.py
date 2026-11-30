"""Area 02 (Lavoro): equità del lavoro per gruppo. Chi sei conta: donne e madri, lavoratori stranieri, lavoratori
anziani (55-64), lavoratori delle piattaforme e autonomi senza dipendenti, vittime di infortuni, discriminazione
nelle assunzioni.

Metodo. Due blocchi.
1. Serie scaricate in automatico da Eurostat (indagine sulle forze di lavoro, EU-SILC, retribuzioni, ESAW):
   - occupazione per sesso, numero ed età dei figli e titolo di studio (lfst_hheredch), per sesso e titolo (lfsa_ergaed);
   - part-time e part-time involontario per sesso (lfsa_eppga, lfsa_eppgai);
   - inattivi per motivo (cura della famiglia, malattia o disabilità) per sesso ed età (lfsa_igar);
   - divario retributivo di genere non corretto (earn_gr_gpgr2);
   - donne tra dirigenti e direttivi (ISCO 1) da occupati per professione (lfsa_egais);
   - occupazione, sovraqualificazione, contratti a termine, autonomi senza dipendenti e lavoro povero per cittadinanza
     (lfsa_ergan, lfsa_egan, lfsa_eoqgan, lfsa_etpgan, lfsa_esgan, ilc_iw15);
   - occupazione e occupati 55-64 anni (lfsi_emp_a);
   - infortuni mortali e gravi per età e incidenza ogni 100.000 occupati (hsw_ph3_08, hsw_n2_02).
2. Tabelle trascritte a mano da fonti ufficiali o studi, perché non esistono in formato aperto (ogni riga riporta fonte
   e URL; i valori sono copiati senza modifiche, le sole elaborazioni sono indicate come stime):
   - INL, Relazione sulle convalide delle dimissioni e risoluzioni consensuali di lavoratrici madri e lavoratori padri,
     anno 2025 (11 giugno 2026);
   - INL, Rapporto annuale dell'attività di vigilanza 2025 (aprile 2026): ispettori, irregolarità, fenomeni accertati,
     patente a crediti;
   - INAIL, Relazione annuale 2025 (luglio 2026): denunce di infortunio mortale per sesso, età e Paese di nascita;
   - Ministero del lavoro, XVI Rapporto «Gli stranieri nel mercato del lavoro in Italia» (sintesi, 2026);
   - INPS, Osservatorio sugli stranieri, dati 2024 (dicembre 2025);
   - decreto flussi 2024-2025: quote, nulla osta, contratti di soggiorno (analisi UIL su dati dei ministeri: fonte
     secondaria, va verificata sui dati del Ministero dell'interno);
   - ISTAT, Molestie: vittime e contesto, anni 2022-2023; ISTAT, Lavoratori delle piattaforme digitali, anno 2022;
   - Consob, Rapporto sulla corporate governance 2025 (luglio 2026): donne ai vertici delle quotate;
   - test per corrispondenza nelle assunzioni: Martini, Fabbris e Brocco (Quality & Quantity, 2026), Veneto;
   - che cosa funziona: trasparenza retributiva in Danimarca (Bennedsen e altri), curriculum anonimo in Francia
     (Behaghel, Crépon e Le Barbanchon, 2015), ispezioni casuali in California (Levine, Toffel e Johnson, 2012),
     certificazione della parità di genere (UNI/PdR 125, dati Accredia), Rete del lavoro agricolo di qualità (INPS);
   - stato del recepimento delle direttive (UE) 2023/970 e 2024/2831.

Esecuzione: python 02g_lavoro_gruppi.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive dati/serie/02g_*.csv e le registra in _registro_02g.csv.
Limiti: l'indagine sulle forze di lavoro intervista famiglie residenti: lavoratori irregolari, stagionali senza
residenza e braccianti negli insediamenti informali sono contati poco o niente. INAIL conta le denunce, non tutti gli
infortuni: il lavoro nero (circa 3,3 milioni di unità di lavoro irregolari, ISTAT) resta in gran parte fuori.
INAIL classifica per Paese di nascita, l'indagine sulle forze di lavoro per cittadinanza: i due dati non si dividono
l'uno per l'altro senza una stima.
"""
from __future__ import annotations

import sys

import pandas as pd

from fonti import eurostat, salva

AREA = "02g"
GEO = ["IT", "EU27_2020"]
GEO5 = ["IT", "EU27_2020", "DE", "FR", "ES"]
CITT = ["NAT", "EU27_2020_FOR", "NEU27_2020_FOR", "FOR", "TOTAL"]


def _es(dataset: str, **filtri) -> pd.DataFrame:
    df = eurostat(dataset, **filtri)
    return df.drop(columns=[c for c in ("freq",) if c in df.columns])


def _salva_es(df: pd.DataFrame, nome: str, dataset: str, nota: str) -> pd.DataFrame:
    salva(df, nome, f"Eurostat {dataset}", df.attrs.get("url", ""), nota, area=AREA)
    return df


def _salva_tab(righe: list[dict], nome: str, fonte: str, url: str, nota: str) -> pd.DataFrame:
    df = pd.DataFrame(righe)
    salva(df, nome, fonte, url, nota, area=AREA)
    return df


def _v(df: pd.DataFrame, **f) -> float | None:
    """Valore singolo da una serie Eurostat filtrata (None se manca)."""
    m = pd.Series(True, index=df.index)
    for k, v in f.items():
        m &= df[k].astype(str) == str(v)
    s = df.loc[m, "valore"]
    return float(s.iloc[0]) if len(s) else None


# --- 1. Serie Eurostat ----------------------------------------------------------------------------------------

def donne() -> dict:
    """Occupazione di madri e padri, part-time, inattività per cura, divario retributivo, donne dirigenti."""
    d = _es("lfst_hheredch", since="2015", geo=GEO5, sex=["F", "M"], age="Y25-49", n_child=["0", "1", "2", "GE3", "TOTAL"],
            agechild=["TOTAL", "Y_LT6", "NAP"], isced11=["TOTAL", "ED0-2", "ED3_4", "ED5-8"], unit="RT")
    _salva_es(d, "02g_occupazione_genitori", "lfst_hheredch",
              "tasso di occupazione 25-49 anni per sesso, numero di figli (0 = senza figli), età del figlio più piccolo "
              "(Y_LT6 = sotto i 6 anni) e titolo di studio (ED0-2 = al più licenza media, ED5-8 = laurea)")
    e = _es("lfsa_ergaed", since="2015", geo=GEO5, sex=["F", "M", "T"], age=["Y25-64", "Y55-64"],
            isced11=["TOTAL", "ED0-2", "ED3_4", "ED5-8"], unit="PC")
    _salva_es(e, "02g_occupazione_sesso_istruzione", "lfsa_ergaed", "tasso di occupazione 25-64 e 55-64 anni per sesso e titolo di studio")
    p = _es("lfsa_eppga", since="2015", geo=GEO5, sex=["F", "M", "T"], age="Y20-64", unit="PC")
    _salva_es(p, "02g_part_time", "lfsa_eppga", "% di occupati 20-64 anni a tempo parziale, per sesso")
    pi = _es("lfsa_eppgai", since="2015", geo=GEO5, sex=["F", "M", "T"], age="Y20-64", unit="PC")
    _salva_es(pi, "02g_part_time_involontario", "lfsa_eppgai", "% di part-time involontario sul totale del part-time, 20-64 anni")
    i = _es("lfsa_igar", since="2015", geo=GEO5, sex=["F", "M"], age=["Y25-54", "Y55-64"], unit="PC_POP",
            reason=["FAM_CARE", "ILL_DIS_OWN", "EDUC_TNG", "OTH"])
    _salva_es(i, "02g_inattivi_motivo", "lfsa_igar",
              "inattivi che non cercano lavoro, % della popolazione, per motivo: FAM_CARE = cura di figli o adulti non autosufficienti, "
              "ILL_DIS_OWN = propria malattia o disabilità. ATTENZIONE: dal 2021 il motivo è chiesto solo a chi dichiara di voler "
              "lavorare, quindi i valori sono molto più bassi del totale degli inattivi per cura; usare solo per confronti tra Paesi")
    g = _es("earn_gr_gpgr2", since="2010", geo=GEO5, nace_r2="B-S_X_O", unit="PC")
    _salva_es(g, "02g_divario_retributivo_genere", "earn_gr_gpgr2",
              "divario retributivo orario lordo non corretto (imprese con 10 addetti e più, esclusa la PA): in Italia è basso "
              "anche perché lavorano soprattutto le donne più istruite (selezione)")
    try:
        m = _es("lfsa_egais", since="2015", geo=GEO5, sex=["F", "T"], age="Y15-74", isco08=["OC1", "TOTAL"], unit="THS_PER")
        _salva_es(m, "02g_dirigenti_per_sesso", "lfsa_egais", "occupati (migliaia) per sesso, ISCO OC1 = dirigenti e direttivi: quota donne = F/T")
    except Exception as ex:  # serie non essenziale
        print("lfsa_egais non disponibile:", ex)
    a = max(d.time.astype(int))
    return {"anno": a,
            "madri_figlio_sotto6": _v(d, geo="IT", sex="F", n_child="TOTAL", agechild="Y_LT6", isced11="TOTAL", time=a),
            "donne_senza_figli": _v(d, geo="IT", sex="F", n_child="0", agechild="NAP", isced11="TOTAL", time=a),
            "padri_figlio_sotto6": _v(d, geo="IT", sex="M", n_child="TOTAL", agechild="Y_LT6", isced11="TOTAL", time=a)}


def stranieri() -> None:
    """Occupazione, sovraqualificazione, contratti a termine, autonomi senza dipendenti, lavoro povero per cittadinanza."""
    d = _es("lfsa_ergan", since="2015", geo=GEO5, sex=["F", "M", "T"], age="Y20-64", citizen=CITT, unit="PC")
    _salva_es(d, "02g_stranieri_occupazione", "lfsa_ergan", "tasso di occupazione 20-64 anni per cittadinanza (NAT = italiani, NEU27_2020_FOR = extra UE)")
    n = _es("lfsa_egan", since="2015", geo="IT", sex=["F", "M", "T"], age="Y15-64", citizen=CITT, unit="THS_PER")
    _salva_es(n, "02g_stranieri_occupati_migliaia", "lfsa_egan", "occupati 15-64 anni (migliaia) per cittadinanza")
    o = _es("lfsa_eoqgan", since="2015", geo=GEO5, sex=["F", "M", "T"], age="Y20-64", citizen=CITT, unit="PC")
    _salva_es(o, "02g_stranieri_sovraqualificazione", "lfsa_eoqgan",
              "% di laureati occupati 20-64 anni in professioni che non richiedono la laurea (ISCO 4-9), per cittadinanza")
    t = _es("lfsa_etpgan", since="2015", geo=GEO5, sex="T", age="Y20-64", citizen=CITT, unit="PC")
    _salva_es(t, "02g_stranieri_tempo_determinato", "lfsa_etpgan", "% di dipendenti 20-64 anni a tempo determinato, per cittadinanza")
    s = _es("lfsa_esgan", since="2015", geo=GEO5, sex="T", age="Y20-64", citizen=CITT, wstatus="SELF_NS", unit="PC_EMP")
    _salva_es(s, "02g_autonomi_senza_dipendenti", "lfsa_esgan", "autonomi senza dipendenti, % degli occupati 20-64 anni, per cittadinanza")
    w = _es("ilc_iw15", since="2015", geo=GEO5, sex="T", age="Y18-64", citizen=["NAT", "FOR", "NEU27_2020_FOR"], unit="PC")
    _salva_es(w, "02g_lavoro_povero_cittadinanza", "ilc_iw15", "% di occupati 18-64 anni a rischio di povertà, per cittadinanza")


def anziani() -> None:
    """Occupazione 55-64 anni (tasso e occupati) per sesso."""
    d = _es("lfsi_emp_a", since="2010", geo=GEO5, sex=["F", "M", "T"], age="Y55-64", indic_em="EMP_LFS", unit=["PC_POP", "THS_PER"])
    _salva_es(d, "02g_occupazione_55_64", "lfsi_emp_a", "tasso di occupazione (PC_POP) e occupati in migliaia (THS_PER), 55-64 anni")


def infortuni() -> None:
    """Infortuni mortali e gravi: incidenza per età (ESAW) e totale dei mortali."""
    d = _es("hsw_ph3_08", since="2015", geo=GEO5, nace_r2="A_C-N", sex="T", age=["TOTAL", "Y_LT25", "Y25-54", "Y_GE55"],
            severity=["FAT", "D_GE4"], modinj="TOTAL", unit=["RT_INC", "NR"])
    _salva_es(d, "02g_infortuni_eta", "hsw_ph3_08",
              "infortuni sul lavoro (ESAW): FAT = mortali, D_GE4 = con più di 3 giorni di assenza; RT_INC = ogni 100.000 occupati; "
              "settori A, C-N; esclusi gli infortuni stradali e in itinere secondo la metodologia ESAW")
    m = _es("hsw_n2_02", since="2015", geo=GEO5, nace_r2="A_C-N", unit=["RT_INC", "NR"])
    _salva_es(m, "02g_infortuni_mortali", "hsw_n2_02", "infortuni mortali sul lavoro (ESAW), numero e incidenza ogni 100.000 occupati")
    n = _es("hsw_n2_01", since="2015", geo=GEO5, nace_r2="A_C-N", sex="T", unit=["RT_INC", "NR"])
    _salva_es(n, "02g_infortuni_non_mortali", "hsw_n2_01",
              "infortuni non mortali con più di 3 giorni di assenza (ESAW): l'incidenza dipende anche da quanto si denuncia")


# --- 2. Tabelle trascritte -------------------------------------------------------------------------------------

URL_CONV = "https://www.ispettorato.gov.it/files/2026/06/RELAZIONE-CONVALIDE-2025-11-giugno-2026-.pdf"
URL_INL = "https://certifico.com/sicurezza-lavoro/documenti-sicurezza/documenti-enti/rapporto-annuale-ispettorato-nazionale-del-lavoro-2025"
URL_INAIL = "https://certifico.com/sicurezza-lavoro/documenti-sicurezza/guide-sicurezza-lavoro-inail/relazione-annuale-inail-2025"


def convalide() -> None:
    f = "INL, Relazione convalide dimissioni e risoluzioni consensuali 2025"
    r = [
        ("convalide totali", "totale", 59770, "n."), ("convalide lavoratrici madri", "F", 40628, "n."),
        ("convalide lavoratori padri", "M", 19142, "n."), ("quota madri sul totale", "F", 68.0, "%"),
        ("dimissioni volontarie sul totale delle convalide delle madri", "F", 98.1, "%"),
        ("convalide con figli fino a 1 anno", "totale", 49.2, "%"), ("convalide con 1 figlio", "totale", 57.1, "%"),
        ("convalide di madri tra 29 e 44 anni", "F", 31890, "n."),
        ("madri: motivazione difficoltà legate ai servizi (sul totale delle motivazioni delle madri)", "F", 46.4, "%"),
        ("madri: motivazione difficoltà legate al lavoro (organizzazione, datore)", "F", 32.6, "%"),
        ("madri: passaggio ad altra azienda", "F", 14.1, "%"), ("padri: passaggio ad altra azienda", "M", 62.3, "%"),
        ("padri: motivazioni legate alla cura dei figli", "M", 24.9, "%"),
        ("motivazioni totali (più di una per convalida)", "totale", 99138, "n."),
        ("difficoltà servizi: costo elevato di nido o baby sitter, sul totale delle difficoltà legate ai servizi", "totale", 7.3, "%"),
        ("difficoltà servizi: mancato accoglimento al nido", "totale", 4.7, "%"),
        ("difficoltà servizi: assenza di parenti di supporto", "totale", 43.2, "%"),
        ("«il datore non vuole concedermi il part-time»: madri", "F", 828, "n."),
        ("«il datore non vuole concedermi il part-time»: padri", "M", 14, "n."),
        ("«il datore non può o non vuole modificare i miei orari»: madri", "F", 907, "n."),
        ("«il datore non può o non vuole modificare i miei orari»: padri", "M", 96, "n."),
        ("convalide di madri con orario part-time", "F", 45.8, "%"), ("convalide di padri con orario part-time", "M", 7.3, "%"),
        ("convalide di cittadini extra UE sul totale", "totale", 12.1, "%"),
    ]
    _salva_tab([{"indicatore": a, "sesso": b, "valore": c, "unita": u, "anno": 2025, "fonte": f} for a, b, c, u in r],
               "02g_convalide_dimissioni_2025", f, URL_CONV,
               "trascritto a mano (tab. 1, 5, 6, 18, 22, 23 e testo); le motivazioni sono multiple: le % sono sul totale delle motivazioni")


def vigilanza() -> None:
    f = "INL, Rapporto annuale dell'attività di vigilanza 2025 (aprile 2026)"
    r = [
        ("ispettori in forza al 31/12/2025 (INL civili, INPS, INAIL, Carabinieri)", 4366, "n."),
        ("ispettori civili INL", 2969, "n."), ("di cui tecnici", 949, "n."), ("ispettori INPS", 730, "n."), ("ispettori INAIL", 175, "n."),
        ("ispezioni definite (INL, INPS, INAIL)", 112768, "n."), ("ispezioni irregolari", 83488, "n."), ("tasso di irregolarità complessivo", 74.0, "%"),
        ("irregolarità: lavoro e legislazione sociale", 64.0, "%"), ("irregolarità: salute e sicurezza", 82.1, "%"),
        ("lavoratori trovati in nero", 18397, "n."), ("di cui extra UE senza permesso di soggiorno", 1725, "n."),
        ("lavoratori coinvolti in interposizione illecita di manodopera", 14570, "n."),
        ("vittime di caporalato (art. 603-bis c.p.), dato provvisorio", 895, "n."),
        ("caporalato: agricoltura", 227, "n."), ("caporalato: industria", 477, "n."), ("caporalato: edilizia", 53, "n."), ("caporalato: terziario", 138, "n."),
        ("lavoratori interessati da violazioni su lavoratrici madri e pari opportunità", 112, "n."),
        ("violazioni penali in materia di salute e sicurezza", 89851, "n."),
        ("patenti a crediti rilasciate dal 1/10/2024", 479020, "n."), ("patenti a crediti revocate", 14, "n."), ("patenti a crediti sospese dopo infortuni", 6, "n."),
        ("sanzioni per assenza della patente a crediti", 1088, "n."), ("violazioni del committente che non ha verificato la patente", 687, "n."),
        ("diffide accertative per crediti dei lavoratori", 12879, "n."),
    ]
    _salva_tab([{"indicatore": a, "valore": b, "unita": u, "anno": 2025, "fonte": f} for a, b, u in r],
               "02g_vigilanza_inl_2025", f, URL_INL, "trascritto dal PDF (tab. 9 e testo); il PDF ufficiale è su ispettorato.gov.it")


def inail() -> None:
    f = "INAIL, Relazione annuale 2025 (luglio 2026)"
    r = [
        ("denunce di infortunio mortale, lavoratori, in occasione di lavoro", "totale", 890, "n."),
        ("denunce mortali in occasione di lavoro: donne", "donne", 54, "n."),
        ("denunce mortali in occasione di lavoro: uomini", "uomini", 836, "n."),
        ("denunce mortali: lavoratori nati all'estero", "nati all'estero", 204, "n."),
        ("quota di nati all'estero sui decessi denunciati (2021)", "nati all'estero", 15.0, "%"),
        ("quota di nati all'estero sui decessi denunciati (2025)", "nati all'estero", 22.9, "%"),
        ("quota di nati all'estero sulle denunce di infortunio in occasione di lavoro (2021)", "nati all'estero", 19.4, "%"),
        ("quota di nati all'estero sulle denunce di infortunio in occasione di lavoro (2025)", "nati all'estero", 24.3, "%"),
        ("quota dei 50-64enni sui decessi in occasione di lavoro", "50-64 anni", 54.3, "%"),
        ("quota dei 50-64enni sulle denunce di infortunio in occasione di lavoro", "50-64 anni", 35.5, "%"),
        ("quota degli over 64 sulle denunce di infortunio", "65 e più", 3.2, "%"),
        ("decessi nelle costruzioni (in occasione di lavoro)", "costruzioni", 175, "n."),
        ("denunce mortali in itinere, lavoratori", "totale", 299, "n."),
        ("denunce di malattia professionale", "totale", 98312, "n."),
    ]
    _salva_tab([{"indicatore": a, "gruppo": b, "valore": c, "unita": u, "anno": 2025, "fonte": f} for a, b, c, u in r],
               "02g_inail_gruppi_2025", f, URL_INAIL,
               "denunce, non casi accertati; 890 = 836 uomini + 54 donne; INAIL classifica per Paese di nascita, non per cittadinanza")


def stranieri_tab() -> None:
    u1 = "https://www.lavoro.gov.it/documenti-e-norme/studi-e-statistiche/sintesi-xvi-rapporto-mdl-stranieri-2026-rev"
    f1 = "Ministero del lavoro, XVI Rapporto Gli stranieri nel mercato del lavoro in Italia, sintesi (2026), dati 2025"
    u2 = "https://www.inps.it/it/it/inps-comunica/notizie/dettaglio-news-page.news.2025.12.osservatorio-sugli-stranieri-i-dati-del-2024.html"
    f2 = "INPS, Osservatorio sugli stranieri, dati 2024 (dicembre 2025)"
    r = [
        (f1, u1, 2025, "occupati stranieri (milioni)", 2.5, "mln"), (f1, u1, 2025, "quota stranieri sugli occupati", 10.7, "%"),
        (f1, u1, 2025, "tasso di occupazione 15-64: italiani", 62.5, "%"), (f1, u1, 2025, "tasso di occupazione: UE", 66.4, "%"),
        (f1, u1, 2025, "tasso di occupazione: extra UE", 61.6, "%"), (f1, u1, 2025, "tasso di occupazione: uomini extra UE", 76.0, "%"),
        (f1, u1, 2025, "tasso di occupazione: donne extra UE", 45.7, "%"), (f1, u1, 2025, "tasso di inattività: donne extra UE", 48.3, "%"),
        (f1, u1, 2025, "tasso di disoccupazione: italiani", 5.8, "%"), (f1, u1, 2025, "tasso di disoccupazione: extra UE", 9.6, "%"),
        (f1, u1, 2025, "quota di stranieri tra gli occupati: altri servizi collettivi e personali", 29.8, "%"),
        (f1, u1, 2025, "quota di stranieri tra gli occupati: agricoltura", 21.5, "%"),
        (f1, u1, 2025, "quota di stranieri tra gli occupati: alberghi e ristoranti", 19.2, "%"),
        (f1, u1, 2025, "quota di stranieri tra gli occupati: costruzioni", 17.9, "%"),
        (f1, u1, 2025, "attivazioni a tempo determinato: stranieri", 73.0, "%"), (f1, u1, 2025, "attivazioni a tempo determinato: italiani", 64.7, "%"),
        (f1, u1, 2025, "quota di stranieri nelle entrate programmate: professioni intellettuali", 9.5, "%"),
        (f1, u1, 2025, "quota di stranieri nelle entrate programmate: professioni non qualificate", 31.6, "%"),
        (f2, u2, 2024, "lavoratori stranieri attivi negli archivi INPS", 3980609, "n."),
        (f2, u2, 2024, "retribuzione media annua dipendenti privati stranieri", 16700, "euro"),
        (f2, u2, 2024, "retribuzione media annua stranieri: settori non agricoli", 18800, "euro"),
        (f2, u2, 2024, "retribuzione media annua stranieri: agricoltura", 9700, "euro"),
        (f2, u2, 2024, "retribuzione media annua stranieri: lavoro domestico", 9800, "euro"),
    ]
    _salva_tab([{"indicatore": d, "valore": v, "unita": un, "anno": a, "fonte": f} for f, u, a, d, v, un in r],
               "02g_stranieri_lavoro", f"{f1}; {f2}", f"{u1} ; {u2}",
               "valori arrotondati come pubblicati; per gli italiani l'Osservatorio INPS non dà la retribuzione corrispondente "
               "(il Rapporto annuale INPS 2026 indica 27.649 euro come media di tutti i dipendenti privati nel 2025)")


def flussi() -> None:
    u = "https://www.uil.it/documents/Analisi%20Uil%20su%20attuazione%20Decreto%20Flussi.pdf"
    f = "UIL, Decreto flussi: troppe domande, poco lavoro (analisi su dati dei ministeri ed Erostraniero)"
    r = [(2024, 146850, 72704, 32968, 24858, 16.9), (2025, 181450, 49762, 35287, 14349, 7.9)]
    _salva_tab([{"anno_flussi": a, "quote": q, "nulla_osta": n, "visti": v, "contratti_soggiorno_e_permessi": c,
                 "contratti_su_quote_pct": p, "fonte": f} for a, q, n, v, c, p in r],
               "02g_decreto_flussi_esiti", f, u,
               "FONTE SECONDARIA (sindacato che cita dati ministeriali); per il 2025 dato a dicembre 2025, iter non concluso; "
               "da verificare con i dati del Ministero dell'interno")


def molestie_vertici_piattaforme() -> None:
    r = [
        ("ISTAT, Molestie: vittime e contesto 2022-2023", "https://www.istat.it/comunicato-stampa/molestie-vittime-e-contesto-anno-2022-2023/",
         "donne 15-70 che lavorano o hanno lavorato con molestie sessuali sul lavoro nella vita", 13.5, "%"),
        ("ISTAT, Molestie 2022-2023", "https://www.istat.it/comunicato-stampa/molestie-vittime-e-contesto-anno-2022-2023/",
         "donne 15-24 con molestie sessuali sul lavoro nella vita", 21.2, "%"),
        ("ISTAT, Molestie 2022-2023", "https://www.istat.it/comunicato-stampa/molestie-vittime-e-contesto-anno-2022-2023/",
         "donne con molestie sessuali sul lavoro negli ultimi 3 anni", 4.2, "%"),
        ("ISTAT, Molestie 2022-2023", "https://www.istat.it/comunicato-stampa/molestie-vittime-e-contesto-anno-2022-2023/",
         "uomini 15-70 con molestie sessuali sul lavoro nella vita", 2.4, "%"),
        ("Consob, Rapporto corporate governance 2025", "https://www.consob.it/web/consob-and-its-activities/w/consob-publishes-its-latest-report-on-corporate-governance",
         "quota di donne nei consigli delle quotate (circa)", 44.0, "%"),
        ("Consob, Rapporto corporate governance 2025", "https://www.teleborsa.it/DettaglioNews/161_2026-07-02_TLB/Consob-meno-donne-al-vertice-di-societ-quotate-in-calo-gli-investitori-istituzionali.html",
         "donne amministratrici delegate nelle quotate", 17, "n."),
        ("Consob, Rapporto corporate governance 2025", "https://www.teleborsa.it/DettaglioNews/161_2026-07-02_TLB/Consob-meno-donne-al-vertice-di-societ-quotate-in-calo-gli-investitori-istituzionali.html",
         "donne presidenti nelle quotate", 21, "n."),
        ("ISTAT, Lavoratori delle piattaforme digitali, anno 2022", "https://www.istat.it/it/files/2024/02/StatisticaReport_Lavoratori-digitali_-21-02.pdf",
         "persone 15-64 con almeno un'ora di lavoro tramite piattaforma negli ultimi 12 mesi", 565000, "n."),
        ("ISTAT, Lavoratori delle piattaforme digitali, anno 2022", "https://www.istat.it/it/files/2024/02/StatisticaReport_Lavoratori-digitali_-21-02.pdf",
         "quota sulla popolazione 15-64 (media dei 17 Paesi: 3%)", 1.5, "%"),
        ("ISTAT, Lavoratori delle piattaforme digitali, anno 2022", "https://www.istat.it/it/files/2024/02/StatisticaReport_Lavoratori-digitali_-21-02.pdf",
         "di cui attivi anche nelle ultime 4 settimane", 89000, "n."),
        ("ISTAT, Lavoratori delle piattaforme digitali, anno 2022", "https://www.istat.it/it/files/2024/02/StatisticaReport_Lavoratori-digitali_-21-02.pdf",
         "rifiutare un compito può avere conseguenze (ultime 4 settimane)", 38.9, "%"),
        ("ISTAT, Economia non osservata 2021-2024", "https://www.istat.it/comunicato-stampa/economia-non-osservata-nei-conti-nazionali-anni-2021-2024/",
         "tasso di irregolarità del lavoro 2024: totale", 13.1, "%"),
        ("ISTAT, Economia non osservata 2021-2024", "https://www.istat.it/comunicato-stampa/economia-non-osservata-nei-conti-nazionali-anni-2021-2024/",
         "tasso di irregolarità del lavoro 2024: agricoltura", 18.4, "%"),
        ("ISTAT, Economia non osservata 2021-2024", "https://www.istat.it/comunicato-stampa/economia-non-osservata-nei-conti-nazionali-anni-2021-2024/",
         "tasso di irregolarità del lavoro 2024: altri servizi alle persone", 41.4, "%"),
    ]
    _salva_tab([{"fonte": f, "url": u, "indicatore": d, "valore": v, "unita": un} for f, u, d, v, un in r],
               "02g_molestie_vertici_piattaforme", "ISTAT; Consob", "vedi colonna url",
               "trascritto da comunicati e report; Consob: dati 2025, le quote per settore ISTAT 2024 da sintesi, da verificare sulle tavole")


def discriminazione() -> None:
    u = "https://doi.org/10.1007/s11135-026-02654-9"
    f = "Martini, Fabbris, Brocco, Quality & Quantity (2026): 600 CV di laureati, 142 annunci in Veneto"
    r = [("Veneto (italiani)", 16.0), ("Sud Italia (italiani)", 11.0), ("Europa dell'Est", 6.0), ("Nord Africa", 5.0),
         ("Africa centrale", 5.0), ("Medio Oriente", 2.0)]
    _salva_tab([{"origine_dichiarata": o, "richiamate_entro_7_giorni_pct": v, "fonte": f} for o, v in r],
               "02g_test_discriminazione_assunzioni", f, u,
               "100 CV per origine; nessuna differenza significativa per genere; campione piccolo: solo il confronto Medio Oriente-Veneto "
               "resta significativo considerando anche le risposte tardive")


def cosa_funziona() -> None:
    r = [
        ("Trasparenza retributiva", "Danimarca, obbligo di statistiche per genere nelle imprese con 35+ dipendenti (2006)",
         "divario retributivo ridotto di circa 2 punti, il 13% del livello iniziale; soprattutto per crescita più lenta dei salari maschili",
         "Bennedsen, Simintzi, Tsoutsoura, Wolfenzon, NBER w25435", "https://www.nber.org/papers/w25435.pdf"),
        ("Curriculum anonimo", "Francia, esperimento con Pôle emploi, 1.268 candidati, 598 offerte",
         "nessun effetto medio; le imprese aderenti hanno convocato e assunto MENO candidati di origine immigrata",
         "Behaghel, Crépon, Le Barbanchon, AEJ Applied 7(3), 2015", "https://www.povertyactionlab.org/fr/evaluation/discrimination-lembauche-et-cv-anomymes-en-france?lang=en"),
        ("Ispezioni sulla sicurezza", "California, ispezioni Cal/OSHA assegnate a sorte (409 imprese ispezionate e 409 di confronto)",
         "infortuni -9,4% e costi degli infortuni -26% nei 4 anni successivi, senza effetti su occupazione e sopravvivenza delle imprese",
         "Levine, Toffel, Johnson, Science 336, 2012", "https://clear.dol.gov/sites/default/files/OSHALevine2012.pdf"),
        ("Certificazione della parità di genere", "UNI/PdR 125 con sgravio contributivo (L. 162/2021)",
         "da 150 organizzazioni certificate (2022) a 14.612 (maggio 2026); nessuna valutazione d'impatto su salari o carriere",
         "Accredia via UNI (fonte di stampa)", "https://www.pmi.it/?p=388204"),
        ("Rete del lavoro agricolo di qualità", "elenco INPS di imprese agricole in regola",
         "12.408 imprese iscritte al 29/7/2026, su un universo di imprese agricole con dipendenti molto più ampio; nessuna valutazione",
         "INPS", "https://www.inps.it/content/dam/inps-site/pdf/allegati/2026/RLAQ_imprese_ammesse_al_29_luglio_2026.pdf"),
        ("Recepimento direttiva (UE) 2023/970", "d.lgs. 7 maggio 2026, n. 96, in vigore dal 7/6/2026",
         "trasparenza retributiva: divieto di clausole di riservatezza sui salari, inversione dell'onere della prova; effetti non ancora misurabili",
         "Normattiva", "https://www.normattiva.it/eli/id/2026/06/01/26G00112"),
        ("Recepimento direttiva (UE) 2024/2831", "d.lgs. 2 novembre 2026, n. 208 (GU n. 266 del 14/11/2026)",
         "presunzione di subordinazione, spiegazione scritta delle decisioni automatiche entro 15 giorni, revisione umana; "
         "comunicazione al SIISL del numero di lavoratori delle piattaforme",
         "Ministero del lavoro", "https://lavoro.gov.it/notizie/pagine/lavoro-su-piattaforme-recepita-la-direttiva-ue"),
    ]
    _salva_tab([{"misura": a, "contesto": b, "risultato": c, "studio_o_fonte": d, "url": e} for a, b, c, d, e in r],
               "02g_cosa_funziona", "studi e fonti ufficiali (vedi colonna url)", "vedi colonna url",
               "sintesi trascritte; i numeri sono degli autori o delle fonti")


def dimensioni(occ: dict) -> None:
    """Stime GovernAI sulla dimensione dei gruppi e sui divari, dalle serie salvate."""
    from fonti import SERIE
    righe = []
    a = occ["anno"]
    if occ["madri_figlio_sotto6"] and occ["donne_senza_figli"]:
        righe.append({"stima": f"divario di occupazione 25-49: donne senza figli meno madri con figlio sotto i 6 anni ({a})",
                      "valore": round(occ["donne_senza_figli"] - occ["madri_figlio_sotto6"], 1), "unita": "punti"})
    if occ["madri_figlio_sotto6"] and occ["padri_figlio_sotto6"]:
        righe.append({"stima": f"divario di occupazione 25-49: padri meno madri con figlio sotto i 6 anni ({a})",
                      "valore": round(occ["padri_figlio_sotto6"] - occ["madri_figlio_sotto6"], 1), "unita": "punti"})
    e = pd.read_csv(SERIE / "02g_occupazione_55_64.csv")
    e = e[(e.geo == "IT") & (e.sex == "T")]
    ult = e.time.max()
    tp = e[(e.time == ult) & (e.unit == "PC_POP")].valore.iloc[0]
    th = e[(e.time == ult) & (e.unit == "THS_PER")].valore.iloc[0]
    righe.append({"stima": f"persone 55-64 anni non occupate ({ult}), migliaia", "valore": round(th / tp * 100 - th), "unita": "migliaia"})
    # Decessi denunciati in occasione di lavoro (INAIL 2025) per 100.000 occupati: nati all'estero vs nati in Italia.
    # Ipotesi: occupati nati all'estero = occupati stranieri (2,5 mln) × 1,3 per includere i naturalizzati (ipotesi GovernAI).
    occ_tot, occ_str = 24.1e6, 2.5e6 * 1.3
    righe.append({"stima": "decessi denunciati ogni 100.000 occupati, nati all'estero (ipotesi: 3,25 mln di occupati nati all'estero)",
                  "valore": round(204 / occ_str * 1e5, 1), "unita": "per 100.000"})
    righe.append({"stima": "decessi denunciati ogni 100.000 occupati, nati in Italia",
                  "valore": round((890 - 204) / (occ_tot - occ_str) * 1e5, 1), "unita": "per 100.000"})
    _salva_tab(righe, "02g_stime_gruppi", "elaborazione GovernAI su Eurostat, INAIL, Ministero del lavoro", "",
               "[Stima]: il numero di occupati nati all'estero non è pubblicato insieme ai dati INAIL; l'ipotesi del fattore 1,3 è GovernAI")


def main() -> int:
    occ = donne()
    stranieri()
    anziani()
    infortuni()
    convalide()
    vigilanza()
    inail()
    stranieri_tab()
    flussi()
    molestie_vertici_piattaforme()
    discriminazione()
    cosa_funziona()
    dimensioni(occ)
    print("Serie 02g salvate.", occ)
    return 0


if __name__ == "__main__":
    sys.exit(main())
