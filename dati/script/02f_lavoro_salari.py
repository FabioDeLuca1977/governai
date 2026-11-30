"""Area 02 (lavoro): quanto si guadagna. Salari reali, lavoro povero, contratti scaduti e soglie orarie.

Che cosa fa:
1. Scarica da Eurostat:
   - la retribuzione media per dipendente a tempo pieno equivalente (nama_10_fte) e i prezzi (prc_hicp_aind)
     per Italia, UE, Germania, Francia e Spagna, e calcola l'indice reale 2019 = 100;
   - il rischio di povertà di chi lavora per sesso (ilc_iw01), per contratto a termine o permanente (ilc_iw05)
     e per tempo pieno o parziale (ilc_iw07);
   - la quota di dipendenti a bassa retribuzione oraria, sotto i due terzi della mediana (earn_ses_pub1s,
     indagine quadriennale SES, imprese con almeno 10 dipendenti);
   - il part-time sul totale degli occupati (lfsa_eppga) e la quota di part-time involontario (lfsa_eppgai);
   - il differenziale retributivo di genere non corretto (earn_gr_gpgr2).
2. Legge il file ISTAT «Contratti collettivi e retribuzioni contrattuali» (serie storiche, settembre 2026),
   già scaricato in dati/raw/ da 02_lavoro.py (se manca lo riscarica):
   - Tabella 4: quota di dipendenti in attesa di rinnovo e mesi di attesa, per settore, set. 2025-set. 2026;
   - Tabella 3: ultima vigenza nota di ciascun contratto con applicazioni tra gen. 2024 e set. 2026
     (elenco parziale: un contratto senza applicazioni nel periodo non compare).
3. Calcola [Stima] a quanto corrisponde oggi la soglia di 9 euro lordi l'ora simulata dall'ISTAT sui dati 2019
   (rivalutandola con l'indice delle retribuzioni contrattuali orarie) e quanti rapporti di lavoro riguarderebbe.
4. Registra le cifre trascritte a mano da documenti ufficiali (ISTAT, INPS, INL, INAPP, CNEL, Banca d'Italia,
   OCSE, Camera dei deputati), con la fonte e l'URL.

Esecuzione: python 02f_lavoro_salari.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive dati/serie/02f_*.csv e li registra in _registro_02f.csv.
"""
from __future__ import annotations

import sys

import pandas as pd

from fonti import RAW, eurostat, salva, scarica

AREA = "02f"
PAESI = ["IT", "EU27_2020", "DE", "FR", "ES"]
URL_ISTAT = "https://www.istat.it/wp-content/uploads/2026/10/Serie-storiche-SETTEMBRE-retribuzioni-2026.xlsx"
FILE_ISTAT = "02_istat_retribuzioni_serie_set2026.xlsx"
FONTE_ISTAT = "ISTAT, Contratti collettivi e retribuzioni contrattuali, serie storiche (settembre 2026, diffuso il 30/10/2026)"


def salari_reali() -> pd.DataFrame:
    """Retribuzione media per dipendente a tempo pieno equivalente, nominale e reale (prezzi IPCA), 2019 = 100."""
    w = eurostat("nama_10_fte", geo=PAESI, unit="EUR", since="2019")
    p = eurostat("prc_hicp_aind", geo=PAESI, unit="INX_A_AVG", coicop="CP00", since="2019")
    d = w[["geo", "time", "valore"]].rename(columns={"valore": "retribuzione_fte_eur"}).merge(
        p[["geo", "time", "valore"]].rename(columns={"valore": "ipca"}), on=["geo", "time"])
    d["time"] = d["time"].astype(int)
    d = d.sort_values(["geo", "time"])
    base = d[d.time == 2019].set_index("geo")
    d["nominale_2019_100"] = (d.retribuzione_fte_eur / d.geo.map(base.retribuzione_fte_eur) * 100).round(1)
    d["reale_2019_100"] = (d.nominale_2019_100 / (d.ipca / d.geo.map(base.ipca)) ).round(1)
    d.attrs["url"] = w.attrs["url"] + " ; " + p.attrs["url"]
    d.attrs["aggiornato"] = w.attrs.get("aggiornato")
    return d


def working_poor() -> pd.DataFrame:
    """Rischio di povertà di chi lavora (18 anni e più) per sesso, tipo di contratto e orario."""
    a = eurostat("ilc_iw01", geo=["IT", "EU27_2020"], wstatus=["EMP", "SAL"], age="Y_GE18", sex=["T", "F", "M"], since="2019")
    a["gruppo"] = a.wstatus.map({"EMP": "occupati", "SAL": "dipendenti"}) + " - sesso " + a.sex
    b = eurostat("ilc_iw05", geo=["IT", "EU27_2020"], sex="T", since="2019")
    b["gruppo"] = b.wstatus.map({"SAL_PERM": "dipendenti a tempo indeterminato", "SAL_TEMP": "dipendenti a termine"})
    c = eurostat("ilc_iw07", geo=["IT", "EU27_2020"], since="2019")
    c["gruppo"] = c.worktime.map({"FT": "occupati a tempo pieno", "PT": "occupati a tempo parziale"})
    out = pd.concat([x[["gruppo", "geo", "time", "valore", "flag"]] for x in (a, b, c)], ignore_index=True)
    out.attrs["url"] = " ; ".join(x.attrs["url"] for x in (a, b, c))
    out.attrs["aggiornato"] = a.attrs.get("aggiornato")
    return out


def part_time() -> pd.DataFrame:
    """Part-time sul totale degli occupati 15-64 e quota involontaria sul part-time, per sesso."""
    a = eurostat("lfsa_eppga", geo=["IT", "EU27_2020"], sex=["T", "F", "M"], age="Y15-64", since="2019")
    a["indicatore"] = "part-time, % degli occupati"
    b = eurostat("lfsa_eppgai", geo=["IT", "EU27_2020"], sex=["T", "F", "M"], age="Y15-64", since="2019")
    b["indicatore"] = "part-time involontario, % del part-time"
    out = pd.concat([x[["indicatore", "geo", "sex", "time", "valore", "flag"]] for x in (a, b)], ignore_index=True)
    out.attrs["url"] = a.attrs["url"] + " ; " + b.attrs["url"]
    out.attrs["aggiornato"] = a.attrs.get("aggiornato")
    return out


def gender_gap() -> pd.DataFrame:
    """Differenziale retributivo orario di genere non corretto (industria e servizi, esclusa la PA)."""
    d = eurostat("earn_gr_gpgr2", geo=PAESI, nace_r2=["B-S_X_O", "B-S"], since="2018")
    return d


def istat_contratti() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Tensione contrattuale (Tabella 4) e vigenza dei contratti con applicazioni 2024-2026 (Tabella 3)."""
    f = RAW / FILE_ISTAT
    if not f.exists():
        f = scarica(URL_ISTAT, FILE_ISTAT)
    t4 = pd.read_excel(f, sheet_name="Tabella 4", header=None)
    mesi = [f"{m} {a}" for m, a in zip(t4.iloc[3, 2:15], t4.iloc[4, 2:15])]
    righe, blocco = [], None
    titoli = {"DIPENDENTI IN ATTESA": "dipendenti in attesa di rinnovo, %",
              "DURATA MEDIA DELLA VACANZA CONTRATTUALE PER I DIPENDENTI": "mesi di attesa per chi aspetta il rinnovo",
              "DURATA MEDIA DELLA VACANZA CONTRATTUALE PER L'INSIEME": "mesi di attesa sul totale dei dipendenti"}
    for _, r in t4.iterrows():
        et = str(r[1]) if pd.notna(r[1]) else ""
        for k, v in titoli.items():
            if et.upper().startswith(k):
                blocco = v
        if blocco and pd.notna(r[2]) and isinstance(r[2], (int, float)) and et and not et.startswith("("):
            for m, val in zip(mesi, r[2:15]):
                righe.append({"indicatore": blocco, "settore": et.strip(), "mese": m, "valore": val})
    tens = pd.DataFrame(righe)

    t3 = pd.read_excel(f, sheet_name="Tabella 3", header=None).iloc[:, [1, 2, 3, 4, 5]]
    t3.columns = ["contratto", "peso_monte_retributivo_pct", "stipula", "decorrenza_dal", "decorrenza_al"]
    t3["peso_monte_retributivo_pct"] = pd.to_numeric(t3.peso_monte_retributivo_pct, errors="coerce")
    t3 = t3[t3.peso_monte_retributivo_pct.notna() & t3.decorrenza_al.notna()].copy()
    t3["contratto"] = t3.contratto.str.replace(r"\s*\([a-z]\)", "", regex=True).str.replace(r"\s+", " ", regex=True).str.strip()
    # Lo stesso contratto compare con nomi diversi nel file ISTAT: si unificano
    alias = {"Srudi professionali": "Studi professionali",
             "Servizio smaltimento rifiuti privati": "Servizio smaltimento rifiuti - aziende private",
             "Servizio smaltimento rifiuti - aziende private": "Servizio smaltimento rifiuti - aziende private",
             "Servizio smaltimento rifiuti municipalizzati": "Servizio smaltimento rifiuti - aziende municipalizzate",
             "Servizi socio assistenziali_uneba": "Servizi socio assistenziali (Uneba)",
             "Agricoltura-operai": "Agricoltura - Operai",
             "Agricoltura - Operai (accordi provinciali)": "Agricoltura - Operai",
             "Agricoltura - Impiegati (accordi provinciali)": "Agricoltura - Impiegati",
             "Estrazione minerali energ. e petrolifere": "Estrazione minerali energetici e petrolifere"}
    t3["contratto"] = t3.contratto.replace(alias)
    mesi_it = {"Gen": 1, "Feb": 2, "Mar": 3, "Apr": 4, "Mag": 5, "Giu": 6, "Lug": 7, "Ago": 8, "Set": 9, "Ott": 10, "Nov": 11, "Dic": 12}

    def mese(s) -> pd.Period:
        if isinstance(s, (pd.Timestamp,)) or hasattr(s, "year"):  # alcune celle Excel sono date vere
            return pd.Period(year=s.year, month=s.month, freq="M")
        m, a = str(s).strip().split("-")
        return pd.Period(year=2000 + int(a), month=mesi_it[m], freq="M")

    t3["scadenza"] = t3.decorrenza_al.map(mese)
    t3["n"] = t3.scadenza.map(lambda p: p.ordinal)
    v = t3.loc[t3.groupby("contratto").n.idxmax()].drop(columns="n").reset_index(drop=True)  # vigenza più recente nota
    rif = pd.Period("2026-09", freq="M")
    v["mesi_dalla_scadenza_a_set2026"] = v.scadenza.map(lambda p: max(0, (rif - p).n))
    v["scaduto_a_set2026"] = v.scadenza < rif
    v["scadenza"] = v.scadenza.astype(str)
    v = v.sort_values("mesi_dalla_scadenza_a_set2026", ascending=False)
    return tens, v


def soglie_orarie() -> pd.DataFrame:
    """[Stima] Soglia oraria ISTAT (dati 2019) rivalutata con l'indice delle retribuzioni contrattuali orarie.

    Indice ISTAT orario (base dic. 2021 = 100): media 2021 = 99,7; settembre 2026 = 113,5 (Tabella 1).
    Media 2019 ricostruita: 99,7 / (1,006 x 1,006) = 98,5, con le variazioni medie annue ISTAT del 2020 e 2021
    (+0,6% e +0,6%; il 2020 è da verificare sul comunicato di gennaio 2021).
    Platee ISTAT 2019 (RACLI, settore privato extra-agricolo, 19,7 milioni di rapporti, 15,3 milioni di persone):
    sotto 9 euro il 18,2% dei rapporti (3,6 milioni, circa 3 milioni di persone); sotto 10 euro il 30,6% (6 milioni, 5,2 milioni).
    Ipotesi forte: la distribuzione delle retribuzioni orarie è cresciuta in modo uniforme come l'indice contrattuale.
    """
    i2019, i2026 = 99.7 / 1.006 / 1.006, 113.5
    k = i2026 / i2019
    righe = [
        {"soglia_2019_eur": 9.0, "quota_rapporti_2019_pct": 18.2, "rapporti_2019_mln": 3.6, "persone_2019_mln": 3.0},
        {"soglia_2019_eur": 10.0, "quota_rapporti_2019_pct": 30.6, "rapporti_2019_mln": 6.0, "persone_2019_mln": 5.2},
    ]
    d = pd.DataFrame(righe)
    d["rivalutazione_2019_set2026"] = round(k, 3)
    d["soglia_equivalente_set2026_eur"] = (d.soglia_2019_eur * k).round(2)
    d["nota"] = ("con distribuzione cresciuta come l'indice contrattuale, la quota sotto la soglia equivalente resta quella del 2019; "
                 "una soglia di 9 euro nominali nel 2026 vale circa 7,8 euro del 2019 e riguarda quindi meno del 18,2% dei rapporti")
    return d


def cifre_trascritte() -> pd.DataFrame:
    """Cifre lette nei documenti ufficiali (PDF): non scaricabili come serie."""
    I23 = "https://www.istat.it/it/files/2023/07/Audizione-Salario-minimo-12072023.pdf"
    SES = "https://www.istat.it/wp-content/uploads/2025/01/REPORT_STRUTTURA_RETRIBUZIONI_2022.pdf"
    CC = URL_ISTAT  # comunicato del 30/10/2026: cifre lette nel testo del comunicato, serie nel file Excel
    INPS = "https://www.affaritaliani.it/wp-content/uploads/2026/07/Rapporto_annuale_XXV_2026.pdf"  # copia del PDF INPS; infografica: https://www.inps.it/content/dam/inps-site/pdf/dati-analisi-bilanci/rapporti-annuali/xxv-rapporto-annuale/INFOGRAFICA_XXV_RA.pdf
    INL = "https://www.ispettorato.gov.it/files/2026/06/RELAZIONE-CONVALIDE-2025-11-giugno-2026-.pdf"
    TIR = "https://www.bollettinoadapt.it/wp-content/uploads/2025/12/INAPP_Chiozza-Senatore_V-Rapporto-monitoraggio-nazionale-Tirocini-extracurricolari_2025.pdf"
    BI = "https://www.bancaditalia.it/pubblicazioni/qef/2026-1070/QEF_1070_26_IT.pdf"
    CNEL = "https://www.italiaoggi.it/economia-e-politica/attualita/rapporto-cnel-il-72-4-dei-contratti-collettivi-e-unillusione-copre-solo-lo-0-4-adk2bc19"
    OCPI = "https://osservatoriocpi.unicatt.it/pubblicazioni/2026/giusto-salario-potenzialmente-un-cambiamento-importante.html"
    CONF = "https://www.confcommerciomilano.it/export/sites/unione/doc/news_comunicati/pdf/2025/Sintesi_stampa_dumping_contrattuale.pdf"
    CAM = "https://documenti.camera.it/leg19/dossier/Pdf/NC0177.pdf"
    OCSE = "https://www.oecd.org/en/publications/2026/07/oecd-employment-outlook-2026-country-notes_5aa6f0be/italy_fd32ef4f.html"
    r = [
        # Soglie orarie (ISTAT, RACLI 2019)
        ("rapporti_sotto_9_euro_2019", 18.2, "% rapporti", "2019", "ISTAT, audizione 12/7/2023, p. 14 (RACLI, privato extra-agricolo)", I23),
        ("rapporti_sotto_9_euro_2019_n", 3.6, "mln rapporti", "2019", "ISTAT, audizione 12/7/2023, p. 14 (circa 3 mln di persone)", I23),
        ("rapporti_sotto_10_euro_2019", 30.6, "% rapporti", "2019", "ISTAT, audizione 12/7/2023, p. 14 (6 mln rapporti, 5,2 mln persone)", I23),
        ("sotto_9_euro_apprendisti", 53.4, "% rapporti", "2019", "ISTAT, audizione 12/7/2023, p. 14", I23),
        ("sotto_9_euro_operai", 23.3, "% rapporti", "2019", "ISTAT, audizione 12/7/2023, p. 14", I23),
        ("sotto_9_euro_altri_servizi", 59.6, "% rapporti", "2019", "ISTAT, audizione 12/7/2023, p. 14 (Ateco S)", I23),
        ("sotto_9_euro_noleggio_supporto_imprese", 32.9, "% rapporti", "2019", "ISTAT, audizione 12/7/2023, p. 14 (Ateco N: pulizie, vigilanza, agenzie)", I23),
        ("sotto_9_euro_alloggio_ristorazione", 23.2, "% rapporti", "2019", "ISTAT, audizione 12/7/2023, p. 14", I23),
        ("sotto_9_euro_donne", 20.7, "% rapporti", "2019", "ISTAT, audizione 12/7/2023, p. 14", I23),
        ("sotto_9_euro_under30", 29.2, "% rapporti", "2019", "ISTAT, audizione 12/7/2023, p. 14", I23),
        ("sotto_9_euro_sud", 28.5, "% rapporti", "2019", "ISTAT, audizione 12/7/2023, p. 14", I23),
        ("aumento_medio_soglia_9", 804, "euro/anno per rapporto", "2019", "ISTAT, audizione 12/7/2023, p. 15 (monte salari +2,8 mld)", I23),
        ("aumento_monte_salari_soglia_10", 6.4, "mld euro", "2019", "ISTAT, audizione 12/7/2023, p. 15", I23),
        ("ore_retribuite_rapporti_sotto_9", 688, "ore/anno", "2019", "ISTAT, audizione 12/7/2023, p. 16 (media totale 1.107)", I23),
        ("dipendenti_bassa_retribuzione_annua_2021", 4.6, "mln persone", "2021", "ISTAT, audizione 12/7/2023, p. 12 (sotto 12.093 euro annui, 30% dei dipendenti privati extra-agricoli, Uniemens)", I23),
        ("retribuzione_oraria_lavoro_domestico_2022", 7.6, "euro/ora", "2022", "ISTAT, audizione 12/7/2023, p. 17 (Conti nazionali; agricoltura 10,0)", I23),
        # SES 2022
        ("low_wage_earners_2022", 10.7, "% dipendenti", "2022", "ISTAT, Struttura delle retribuzioni 2022 (soglia 8,9 euro/ora, imprese 10+)", SES),
        ("primo_decile_retribuzione_oraria_2022", 8.8, "euro/ora", "2022", "ISTAT, Struttura delle retribuzioni 2022", SES),
        ("gap_tempo_determinato_vs_indeterminato_2022", 24.6, "% in meno", "2022", "ISTAT, Struttura delle retribuzioni 2022", SES),
        ("gender_pay_gap_privato_2022", 15.9, "%", "2022", "ISTAT, Struttura delle retribuzioni 2022 (5,2% nel pubblico; 5,6% totale)", SES),
        # Contratti
        ("dipendenti_attesa_rinnovo_set2026", 2.5, "mln", "set-2026", "ISTAT, CCNL III trim. 2026 (1,1 mln privati, 1,4 mln PA; 19 contratti)", CC),
        ("mesi_attesa_privati_scaduti_set2026", 20.4, "mesi", "set-2026", "ISTAT, CCNL III trim. 2026", CC),
        ("quota_dipendenti_attesa_set2025", 43.1, "%", "set-2025", "ISTAT, CCNL III trim. 2026, Tabella 4", CC),
        ("ccnl_depositati_cnel_giu2025", 1038, "n.", "giu-2025", "CNEL via OCPI 2026 (482 applicati a meno di 100 addetti)", OCPI),
        ("ccnl_sotto_500_addetti_quota", 72.4, "% dei CCNL", "2025", "XXVII Rapporto CNEL via ItaliaOggi 22/4/2026 (626 contratti, 0,4% dei dipendenti privati)", CNEL),
        ("ccnl_che_coprono_97pct", 97, "n. CCNL", "2025", "XXVII Rapporto CNEL via ItaliaOggi (97 contratti con 10.000+ addetti = 97,2%)", CNEL),
        ("contratti_pirata_terziario_turismo_dipendenti", 160000, "dipendenti", "2025", "Confcommercio-Faioli su archivio CNEL, 1/10/2025 (oltre 200 contratti, 21.000 aziende)", CONF),
        ("contratti_pirata_gap_annuo_max", 8000, "euro lordi/anno", "2025", "Confcommercio-Faioli (fino a quasi 8.000 euro in meno rispetto al CCNL Terziario)", CONF),
        ("tabellari_reali_2000_2025", -1.3, "%", "2000-2025", "Banca d'Italia, QEF 1070/2026 (servizi privati -5,9%, industria +4,3%)", BI),
        ("rinnovi_con_ritardo_3mesi_2020_2025", 86, "% rinnovi", "2020-2025", "Banca d'Italia, QEF 1070/2026 (61% nel 2000-2004)", BI),
        ("dl62_2026_anticipo_ipca_testo_originario", 30, "% IPCA dopo 12 mesi", "2026", "Camera, dossier NC0177 su DL 62/2026, art. 10 (testo originario; in conversione 50% dopo 9 mesi, da verificare in GU)", CAM),
        # INPS
        ("dipendenti_inps_2025", 21.045, "mln", "2025", "INPS, XXV Rapporto annuale, tab. 1.29 (esclusi agricoli e domestici)", INPS),
        ("dipendenti_full_year_full_time_2025", 9.441, "mln", "2025", "INPS, XXV Rapporto annuale, tab. 1.29 (retribuzione media 41.872 euro)", INPS),
        ("dipendenti_part_year_part_time_2025", 3.700, "mln", "2025", "INPS, XXV Rapporto annuale, tab. 1.29 (retribuzione media 9.170 euro)", INPS),
        ("retribuzione_media_annua_2025", 27649, "euro", "2025", "INPS, XXV Rapporto annuale (+14,5% sul 2019)", INPS),
        # OCSE
        ("salari_reali_vs_q1_2021_ocse", -6.1, "%", "Q1-2026", "OCSE, Employment Outlook 2026, nota Italia (previsione 2026: -0,9%)", OCSE),
        # Madri
        ("convalide_dimissioni_madri_2025", 40628, "n.", "2025", "INL, Relazione convalide 2025 (68% del totale di 59.770)", INL),
        ("madri_motivo_servizi_2025", 46.4, "% motivazioni", "2025", "INL, Relazione convalide 2025 (organizzazione del lavoro 32,6%)", INL),
        # Tirocini
        ("tirocini_extracurricolari_avviati_2023", 281000, "n.", "2023", "INAPP, V Rapporto tirocini (nov. 2025); -32.000 sul 2022", TIR),
        ("tirocini_lavoro_a_6_mesi", 55.5, "%", "2023", "INAPP, V Rapporto tirocini (64% contando un nuovo tirocinio)", TIR),
        ("tirocini_indennita_minima_linee_guida", 300, "euro/mese", "2017", "Linee guida Stato-Regioni 2017, citate da INAPP", TIR),
    ]
    return pd.DataFrame(r, columns=["dato", "valore", "unita", "periodo", "fonte", "url"])


def main() -> int:
    s = salari_reali()
    salva(s, "02f_salari_reali_ue", "Eurostat nama_10_fte + prc_hicp_aind", s.attrs["url"],
          "retribuzione per dipendente a tempo pieno equivalente; reale = deflazionata con IPCA; 2019 = 100", area=AREA)
    w = working_poor()
    salva(w, "02f_working_poor_tipo", "Eurostat ilc_iw01, ilc_iw05, ilc_iw07", w.attrs["url"],
          "rischio di povertà di chi lavora, 18 anni e più, %", area=AREA)
    lw = eurostat("earn_ses_pub1s", geo=PAESI, sex=["T", "F", "M"])
    url_lw = lw.attrs["url"]
    lw = lw[lw.time.astype(int) >= 2010][["geo", "sex", "time", "valore", "flag"]]
    salva(lw, "02f_low_wage_ses", "Eurostat earn_ses_pub1s", url_lw,
          "dipendenti sotto 2/3 della retribuzione oraria mediana, imprese con 10+ dipendenti, apprendisti esclusi", area=AREA)
    pt = part_time()
    salva(pt, "02f_part_time_involontario", "Eurostat lfsa_eppga, lfsa_eppgai", pt.attrs["url"], "15-64 anni", area=AREA)
    g = gender_gap()
    salva(g, "02f_gender_pay_gap", "Eurostat earn_gr_gpgr2", g.attrs["url"],
          "differenziale orario non corretto; B-S_X_O esclude la PA", area=AREA)
    tens, vig = istat_contratti()
    salva(tens, "02f_tensione_contrattuale", FONTE_ISTAT + ", Tabella 4", URL_ISTAT, "set. 2025-set. 2026", area=AREA)
    salva(vig, "02f_ccnl_vigenza_istat", FONTE_ISTAT + ", Tabella 3", URL_ISTAT,
          "ultima vigenza nota dei contratti con applicazioni gen. 2024-set. 2026; elenco parziale; peso = quota del monte retributivo", area=AREA)
    so = soglie_orarie()
    salva(so, "02f_soglie_orarie", "Elaborazione GovernAI su ISTAT (audizione 12/7/2023; indice retribuzioni contrattuali)",
          "https://www.istat.it/it/files/2023/07/Audizione-Salario-minimo-12072023.pdf ; " + URL_ISTAT,
          "[Stima] ipotesi di crescita uniforme della distribuzione", area=AREA)
    ct = cifre_trascritte()
    salva(ct, "02f_cifre_trascritte", "ISTAT, INPS, INL, INAPP, CNEL, Banca d'Italia, OCSE, Camera (documenti)",
          "vedi colonna url", "cifre lette nei PDF", area=AREA)

    it = s[s.geo.isin(["IT", "EU27_2020", "DE", "ES"])].pivot(index="time", columns="geo", values="reale_2019_100")
    print("Retribuzione reale per dipendente FTE (2019 = 100)\n", it.to_string())
    print("\nWorking poor IT/UE, ultimo anno\n", w[w.time == w.time.max()].pivot(index="gruppo", columns="geo", values="valore").to_string())
    print("\nLow-wage earners (SES)\n", lw[lw.sex == "T"].pivot(index="time", columns="geo", values="valore").to_string())
    print("\nPart-time e involontario, ultimo anno\n", pt[pt.time == pt.time.max()].pivot_table(index=["indicatore", "sex"], columns="geo", values="valore").to_string())
    print("\nGender pay gap B-S_X_O\n", g[g.nace_r2 == "B-S_X_O"].pivot(index="time", columns="geo", values="valore").to_string())
    print("\nTensione contrattuale, set. 2026\n", tens[tens.mese == tens.mese.iloc[-1]].to_string(index=False))
    print("\nContratti scaduti a set. 2026 (elenco parziale)\n", vig[vig.scaduto_a_set2026].to_string(index=False))
    print("\nSoglie orarie\n", so.to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
