"""Area 04 (Trasporti): mobilità più equa per gruppo. Chi sei conta: persone con disabilità, anziani, donne, bambini
e ragazzi, giovani, persone povere o senza auto, pedoni e ciclisti, lavoratori che si spostano (in itinere, turni,
braccianti); rispetto delle regole (controlli di velocità, sanzioni).

Metodo. Due blocchi.
1. Serie scaricate in automatico da Eurostat:
   - morti sulle strade per età, sesso e categoria di utente (tran_sf_roadus), per tipo di veicolo, comprese le
     biciclette (tran_sf_roadve), per tipo di strada (tran_sf_roadro);
   - uso del trasporto pubblico e motivi per non usarlo, per povertà, disabilità, età, sesso, tipo di famiglia e
     grado di urbanizzazione (EU-SILC, modulo 2024: ilc_atst01-04, ilc_atst06);
   - mezzo principale e chi raggiunge lavoro o scuola entro un'ora senza auto (EU-SILC 2025: ilc_enevt_01, ilc_enevt_02);
   - persone che non possono permettersi un'auto, per povertà ed età (ilc_mddu05b) e per disabilità (hlth_dm110);
   - occupati che lavorano di sera o di notte (lfsa_ewpnig, lfsa_ewpeve), per misurare chi si sposta fuori orario.
2. Cifre trascritte da PDF e pagine ufficiali (`04g_cifre_trascritte`, con fonte e URL per ogni riga). Le fonti
   secondarie (stampa, associazioni) sono segnate nella colonna `tipo_fonte`. I PDF ufficiali sono salvati in
   dati/raw/04g_*:
   - ISTAT-ACI, Incidenti stradali anno 2025 (luglio 2026): vittime per utente, età, sesso, costo sociale, confronto UE,
     sanzioni;
   - ISTAT, Percezione della sicurezza 2022-2023 (novembre 2024) e Molestie sessuali 2015-2016 (febbraio 2018): donne
     e anziani;
   - RFI, comunicato FIABADAY 2026 (ottobre 2026): stazioni accessibili e assistenza alle persone a ridotta mobilità;
   - INAIL, Relazione annuale 2025: morti in itinere (già nella serie 02g_inail_gruppi_2025, qui richiamata);
   - Comune di Bologna, report Città 30 2025 (27 gennaio 2026, via ANSA): fonte secondaria;
   - incassi delle multe dei Comuni (SIOPE, elaborazioni Facile.it e Codacons) e censimento autovelox MIT: fonti
     secondarie;
   - multe proporzionate al reddito (Finlandia, Svizzera) ed evidenze su zone 30 e autovelox (studi).

Esecuzione: python 04g_trasporti_gruppi.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive dati/serie/04g_*.csv e le registra in _registro_04g.csv.
Limiti: Eurostat tran_sf_* arriva al 2024; il 2025 è nelle cifre ISTAT-ACI trascritte. EU-SILC intervista famiglie
residenti: braccianti negli insediamenti informali, persone senza dimora e detenuti non ci sono. Il modulo 2024 sul
trasporto pubblico chiede i motivi solo a chi non lo usa regolarmente; i motivi possono essere più di uno.
"""
from __future__ import annotations

import sys

import pandas as pd

from fonti import eurostat, salva, scarica

AREA = "04g"
GEO5 = ["IT", "EU27_2020", "DE", "FR", "ES"]
GEO_STRADE = ["IT", "DE", "FR", "ES", "NL", "SE", "PL"]  # tran_sf_* non ha sempre l'aggregato UE27


def _es(dataset: str, **filtri) -> pd.DataFrame:
    df = eurostat(dataset, **filtri)
    return df.drop(columns=[c for c in ("freq",) if c in df.columns])


def _salva_es(df: pd.DataFrame, nome: str, dataset: str, nota: str) -> pd.DataFrame:
    salva(df, nome, f"Eurostat {dataset}", df.attrs.get("url", ""), nota, area=AREA)
    return df


def _v(df: pd.DataFrame, **f) -> float | None:
    m = pd.Series(True, index=df.index)
    for k, v in f.items():
        m &= df[k].astype(str) == str(v)
    s = df.loc[m, "valore"]
    return float(s.iloc[0]) if len(s) else None


# --- 1. Serie Eurostat ----------------------------------------------------------------------------------------

def strade() -> dict:
    """Morti sulle strade per età, sesso, categoria di utente, veicolo e tipo di strada."""
    u = _es("tran_sf_roadus", since="2010", geo=GEO_STRADE + ["EU27_2020"], sex=["T", "M", "F"],
            age=["TOTAL", "Y_LT15", "Y15-17", "Y18-24", "Y25-49", "Y50-64", "Y_GE65"],
            pers_cat=["TOTAL", "DRIV", "PAS", "PED"], unit=["NR", "P_MHAB"])
    _salva_es(u, "04g_morti_strada_utente_eta", "tran_sf_roadus",
              "morti entro 30 giorni per età, sesso e categoria (PED = pedoni, DRIV = conducenti, anche di biciclette, "
              "PAS = passeggeri); P_MHAB = per milione di abitanti")
    v = _es("tran_sf_roadve", since="2010", geo=GEO_STRADE + ["EU27_2020"], unit="NR")
    _salva_es(v, "04g_morti_strada_veicolo", "tran_sf_roadve",
              "morti per tipo di veicolo su cui viaggiavano (BIKE = bicicletta, EPAC = bici a pedalata assistita, MCMOB = "
              "micromobilità, CAR = auto, MOTO_2WH = moto, MOP = ciclomotori)")
    r = _es("tran_sf_roadro", since="2010", geo=GEO_STRADE + ["EU27_2020"], unit="NR")
    _salva_es(r, "04g_morti_strada_tipo_strada", "tran_sf_roadro", "morti per tipo di strada (RD_URB = urbane, RD_RUR = extraurbane, MWAY = autostrade)")
    a = int(u[(u.geo == "IT")].time.astype(int).max())
    return {"anno_strade": a,
            "ped_tot_it": _v(u, geo="IT", sex="T", age="TOTAL", pers_cat="PED", unit="NR", time=a),
            "ped_65_it": _v(u, geo="IT", sex="T", age="Y_GE65", pers_cat="PED", unit="NR", time=a)}


def trasporto_pubblico() -> None:
    """Modulo EU-SILC 2024 sul trasporto pubblico: frequenza d'uso e motivi per non usarlo."""
    base = dict(geo=GEO5, unit="PC")
    d1 = _es("ilc_atst01", sex=["T", "M", "F"], age=["Y_GE16", "Y16-29", "Y30-64", "Y_GE65"], yn_arope=["TOTAL", "YES_AROPE", "NO_AROPE"], **base)
    _salva_es(d1, "04g_tpl_uso_poverta", "ilc_atst01", "frequenza d'uso del trasporto pubblico (DAY, WEEK, MTH, LT1M, NVR = mai), per povertà o esclusione (AROPE), età e sesso, 2024")
    d2 = _es("ilc_atst02", sex=["T", "M", "F"], age=["Y_GE16", "Y16-29", "Y30-64", "Y_GE65"], yn_arope=["TOTAL", "YES_AROPE", "NO_AROPE"], frequenc="TOTAL", **base)
    _salva_es(d2, "04g_tpl_motivi_poverta", "ilc_atst02",
              "motivi per non usare regolarmente il trasporto pubblico (FIN = costo, SAFE = sicurezza, COM_LG = viaggio lungo, "
              "SKD = orari, DIF_ACS_PHY = accesso fisico difficile, SERV_NAVL = servizio assente), % di chi non lo usa regolarmente, 2024")
    d3 = _es("ilc_atst03", sex=["T", "M", "F"], age=["Y_GE16", "Y16-29", "Y30-64", "Y_GE65"], lev_limit=["TOTAL", "SM_SEV", "NONE"], **base)
    _salva_es(d3, "04g_tpl_uso_disabilita", "ilc_atst03", "frequenza d'uso del trasporto pubblico per limitazione nelle attività (SM_SEV = con limitazioni), 2024")
    d4 = _es("ilc_atst04", sex=["T", "M", "F"], age=["Y_GE16", "Y16-29", "Y30-64", "Y_GE65"], lev_limit=["TOTAL", "SM_SEV", "NONE"], frequenc="TOTAL", **base)
    _salva_es(d4, "04g_tpl_motivi_disabilita", "ilc_atst04", "motivi per non usare il trasporto pubblico, per limitazione nelle attività, 2024")
    d6 = _es("ilc_atst06", hhcomp=["TOTAL", "A1", "A1_DCH", "A1_GE65", "A2_DCH"], deg_urb=["TOTAL", "DEG1", "DEG2", "DEG3"], frequenc="TOTAL", **base)
    _salva_es(d6, "04g_tpl_motivi_famiglia", "ilc_atst06", "motivi per non usare il trasporto pubblico per tipo di famiglia (A1_DCH = un adulto con figli, A1_GE65 = anziano solo) e urbanizzazione, 2024")
    e1 = _es("ilc_enevt_01", sex=["T", "M", "F"], age=["Y_GE16", "Y16-29", "Y30-64", "Y_GE65"], yn_arope=["TOTAL", "YES_AROPE", "NO_AROPE"], **base)
    _salva_es(e1, "04g_mezzo_principale", "ilc_enevt_01",
              "mezzo di trasporto principale (PUB, CAR, BIKE, MOTO_MOP, FOOT; NONE_NLEAV = non riesce a uscire di casa), per età, sesso e povertà, 2025")
    e2 = _es("ilc_enevt_02", sex=["T", "M", "F"], age=["Y16-64", "Y16-29", "Y30-64"], yn_arope=["TOTAL", "YES_AROPE", "NO_AROPE"], **base)
    _salva_es(e2, "04g_lavoro_scuola_entro_ora", "ilc_enevt_02",
              "% di persone che raggiungono lavoro, scuola o università entro un'ora con trasporto pubblico, bici o a piedi, 2025")


def auto() -> None:
    """Chi non può permettersi un'auto: per povertà ed età, per disabilità."""
    c = _es("ilc_mddu05b", since="2015", geo=GEO5, sex=["T", "F", "M"], age=["TOTAL", "Y16-29", "Y18-64", "Y_GE65", "Y_GE75"],
            rskpovth=["TOTAL", "B_60", "A_60"], unit="PC")
    _salva_es(c, "04g_no_auto_poverta_eta", "ilc_mddu05b", "% di persone che non possono permettersi un'auto (deprivazione: la vorrebbero ma non hanno i soldi), per povertà (B_60 = sotto la soglia) ed età")
    d = _es("hlth_dm110", since="2015", geo=GEO5, sex="T", age=["Y_GE16", "Y16-64", "Y_GE65"], lev_limit=["NONE", "SOME", "SEV", "SM_SEV"], unit="PC")
    _salva_es(d, "04g_no_auto_disabilita", "hlth_dm110", "% di persone che non possono permettersi un'auto, per limitazione nelle attività (SEV = grave)")


def orari() -> None:
    """Occupati che lavorano abitualmente di sera o di notte (servono mezzi fuori orario)."""
    for ds, nome, nota in [("lfsa_ewpnig", "04g_lavoro_notturno", "% di occupati 15-64 anni che lavorano di notte (USU = abitualmente)"),
                           ("lfsa_ewpeve", "04g_lavoro_serale", "% di occupati 15-64 anni che lavorano di sera (USU = abitualmente)")]:
        try:
            d = _es(ds, since="2015", geo=GEO5, sex=["T", "F", "M"], age="Y15-64", wstatus="EMP", frequenc=["USU", "SMT"], unit="PC")
            _salva_es(d, nome, ds, nota)
        except Exception as ex:  # serie non essenziale
            print(f"{ds} non disponibile:", ex)


# --- 2. Cifre trascritte -------------------------------------------------------------------------------------

URL_ISTAT_INC = "https://www.istat.it/wp-content/uploads/2026/07/REPORT_INCIDENTI_STRADALI_2025.pdf"
URL_ISTAT_SIC = "https://www.istat.it/it/files//2024/11/Report_Percezione-della-sicurezza_2022-23.pdf"
URL_ISTAT_MOL = "https://www.istat.it/it/files/2018/02/statistica-report-MOLESTIE-SESSUALI-13-02-2018.pdf"
URL_RFI = "https://www.rfi.it/it/news-e-media/comunicati-stampa-e-news/2026/10/4/fiabaday-2026--rfi--salgono-a-678-le-stazioni-senza-barriere-arc.html"
URL_INAIL = "https://certifico.com/sicurezza-lavoro/documenti-sicurezza/guide-sicurezza-lavoro-inail/relazione-annuale-inail-2025"
URL_BOLOGNA = "https://www.ladige.it/attualita/bologna-30-vittime-diminuite-del-43-6-e-709-incidenti-in-meno-hpm49gls"
URL_MULTE = "https://www.automoto.it/news/multe-auto-nel-2025-incassi-record-da-1-77-miliardi-ecco-le-citta-dove-si-paga-di-piu.html"
URL_MULTE2 = "https://motori.quotidiano.net/news/multe-stradali-italia-incassi.htm"
URL_VELOX = "https://www.agi.it/cronaca/news/2026-07-11/automibilisti-autovelox-multe-omologazione-37980736/amp/"
URL_FOGGIA = "https://www.ilpost.it/2018/08/07/16-morti-in-48-ore/"
URL_FI = "https://www.oikeus.fi/?p=958"
URL_FI2 = "https://www.minilex.fi/a/päiväsakko"
URL_CH = "https://www.fedlex.admin.ch/eli/cc/54/757_781_799/it#art_34"
URL_GALLES = "https://gov.wales/written-statement-provisional-police-recorded-road-collisions-and-casualties-wales-april-june-2026"
URL_GALLES2 = "https://research.senedd.wales/research-articles/what-impact-has-20mph-had-on-road-safety-in-wales/"
URL_GRUNDY = "https://www.bmj.com/content/339/bmj.b4469"
URL_COCHRANE = "https://www.cochranelibrary.com/cdsr/doi/10.1002/14651858.CD004607.pub4/full"
URL_CARD = "https://eur-lex.europa.eu/eli/dir/2024/2841/oj"


def scarica_pdf() -> None:
    """Copie dei PDF ufficiali in dati/raw (cartella ignorata da git): servono a ricontrollare le cifre trascritte."""
    for url, nome in [(URL_ISTAT_INC, "04g_istat_incidenti_2025.pdf"), (URL_ISTAT_SIC, "04g_istat_percezione_sicurezza_2022_23.pdf"),
                      (URL_ISTAT_MOL, "04g_istat_molestie_2015_16.pdf")]:
        try:
            scarica(url, nome)
        except Exception as ex:
            print(f"attenzione: {nome} non scaricato ({ex.__class__.__name__}); le cifre trascritte restano valide")


def cifre() -> pd.DataFrame:
    I = ("ISTAT-ACI, Incidenti stradali anno 2025 (luglio 2026)", URL_ISTAT_INC, "ufficiale")
    S = ("ISTAT, Percezione della sicurezza 2022-2023 (novembre 2024)", URL_ISTAT_SIC, "ufficiale")
    M = ("ISTAT, Le molestie e i ricatti sessuali 2015-2016 (febbraio 2018)", URL_ISTAT_MOL, "ufficiale")
    R = ("RFI, comunicato FIABADAY 2026 (4 ottobre 2026)", URL_RFI, "ufficiale (gestore)")
    N = ("INAIL, Relazione annuale 2025 (serie 02g_inail_gruppi_2025)", URL_INAIL, "ufficiale")
    B = ("Comune di Bologna, report Città 30 2025 (27/1/2026), via ANSA/L'Adige", URL_BOLOGNA, "secondaria")
    F = ("Facile.it su dati SIOPE, gennaio 2026", URL_MULTE, "secondaria")
    C = ("Codacons su dati SIOPE, gennaio 2026", URL_MULTE2, "secondaria")
    V = ("AGI su decreto MIT di omologazione degli autovelox, 11/7/2026", URL_VELOX, "secondaria")
    P = ("Il Post, 7/8/2018", URL_FOGGIA, "secondaria")
    righe = [
        # gruppo, indicatore, valore, unità, anno, (fonte, url, tipo)
        ("tutti", "morti in incidenti stradali", 2868, "n.", 2025, I),
        ("tutti", "feriti in incidenti stradali", 237822, "n.", 2025, I),
        ("tutti", "tasso di mortalità stradale, Italia", 48.7, "per milione di abitanti", 2025, I),
        ("tutti", "tasso di mortalità stradale, UE27", 43.4, "per milione di abitanti", 2025, I),
        ("tutti", "posizione dell'Italia nella graduatoria UE27 della mortalità stradale", 20, "posto su 27", 2025, I),
        ("tutti", "variazione dei morti rispetto al 2019 (obiettivo UE: -50% al 2030)", -9.6, "%", 2025, I),
        ("tutti", "costo sociale degli incidenti con lesioni", 18.0, "mld €", 2025, I),
        ("tutti", "costo sociale con i sinistri con soli danni alle cose (ANIA)", 22.6, "mld €", 2025, I),
        ("pedoni", "pedoni morti", 419, "n.", 2025, I),
        ("pedoni", "pedoni morti: uomini", 249, "n.", 2025, I),
        ("pedoni", "pedoni morti: donne", 170, "n.", 2025, I),
        ("pedoni", "variazione dei pedoni morti rispetto al 2019", -21.5, "%", 2025, I),
        ("pedoni", "morti ogni 100 incidenti con investimento di pedone", 2.4, "indice", 2025, I),
        ("auto", "morti ogni 100 incidenti, occupanti di autovetture", 0.6, "indice", 2025, I),
        ("ciclisti", "ciclisti morti su bicicletta tradizionale", 198, "n.", 2025, I),
        ("ciclisti", "ciclisti morti su bicicletta elettrica", 30, "n.", 2025, I),
        ("ciclisti", "conducenti di monopattino elettrico morti", 25, "n.", 2025, I),
        ("ciclisti", "variazione dei morti tra mobilità attiva e micromobilità rispetto al 2024", 21.6, "%", 2025, I),
        ("auto", "occupanti di autovetture morti", 1125, "n.", 2025, I),
        ("moto", "motociclisti morti", 802, "n.", 2025, I),
        ("moto", "ciclomotoristi morti", 56, "n.", 2025, I),
        ("lavoro", "occupanti di autocarri morti", 166, "n.", 2025, I),
        ("vulnerabili", "quota di utenti vulnerabili (pedoni, ciclisti, monopattini, due ruote a motore) sui morti", 53.3, "%", 2025, I),
        ("bambini", "bambini 0-14 anni morti", 33, "n.", 2025, I),
        ("bambini", "bambini 0-14 anni morti, anno precedente", 29, "n.", 2024, I),
        ("ragazzi", "variazione dei morti 15-17 anni rispetto al 2019", 10.4, "%", 2025, I),
        ("anziani", "tasso di mortalità stradale 85-89 anni (il più alto)", 90.4, "per milione di abitanti", 2025, I),
        ("anziani", "tasso di mortalità stradale 80-84 anni", 82.8, "per milione di abitanti", 2025, I),
        ("giovani", "tasso di mortalità stradale 20-24 anni", 77.1, "per milione di abitanti", 2025, I),
        ("anziani", "variazione dei morti 55-69 anni rispetto al 2019", 12.4, "%", 2025, I),
        ("donne", "donne tra i morti", 19.8, "%", 2025, I),
        ("donne", "donne tra i pedoni morti", 40.6, "%", 2025, I),
        ("regole", "eccesso di velocità: quota sulle contravvenzioni alle norme di comportamento (Polizia stradale, Carabinieri, polizie locali dei capoluoghi)", 37.0, "%", 2025, I),
        ("regole", "variazione delle contravvenzioni alle norme di comportamento rispetto al 2024", -13.3, "%", 2025, I),
        ("regole", "variazione delle contravvenzioni delle polizie locali rispetto al 2024", -17.0, "%", 2025, I),
        ("regole", "variazione delle contravvenzioni per velocità delle polizie locali", -10.3, "%", 2025, I),
        ("regole", "distrazione, precedenza, velocità e manovra irregolare: quota delle cause di incidente", 43.1, "%", 2025, I),
        ("mobilità", "quota modale dell'auto (primo semestre)", 60.8, "%", 2025, I),
        ("mobilità", "quota modale della mobilità collettiva (primo semestre)", 8.9, "%", 2025, I),
        ("mobilità", "quota modale di bici e micromobilità (primo semestre)", 5.2, "%", 2025, I),
        ("donne", "donne che si sentono insicure uscendo da sole di sera", 16.4, "%", 2023, S),
        ("uomini", "uomini che si sentono insicuri uscendo da soli di sera", 7.4, "%", 2023, S),
        ("donne", "donne che non escono di sera per paura", 19.5, "%", 2023, S),
        ("uomini", "uomini che non escono di sera per paura", 5.3, "%", 2023, S),
        ("donne", "donne che evitano strade o situazioni pericolose di sera", 23.3, "%", 2023, S),
        ("anziani", "donne oltre 75 anni che non escono mai da sole o non escono mai", 59.2, "%", 2023, S),
        ("anziani", "uomini oltre 75 anni che non escono mai da soli o non escono mai", 39.2, "%", 2023, S),
        ("donne", "molestie sessuali fisiche subite dalle donne su mezzi pubblici o in stazione, sul totale delle vittime (nella vita)", 27.9, "% delle vittime", 2016, M),
        ("donne", "molestie sessuali fisiche subite dalle donne in strada (nella vita)", 16.1, "% delle vittime", 2016, M),
        ("disabilità", "stazioni RFI accessibili", 678, "n.", 2025, R),
        ("disabilità", "stazioni RFI accessibili sul totale", 32, "%", 2025, R),
        ("disabilità", "viaggiatori che transitano nelle stazioni accessibili", 81, "%", 2025, R),
        ("disabilità", "stazioni accessibili in autonomia, senza assistenza", 457, "n.", 2025, R),
        ("disabilità", "stazioni con assistenza alle persone a ridotta mobilità (Sale Blu)", 380, "n. (oltre)", 2026, R),
        ("disabilità", "richieste di assistenza PRM", 480000, "n. (oltre)", 2025, R),
        ("disabilità", "richieste di assistenza PRM nel 2011", 160000, "n.", 2011, R),
        ("disabilità", "stazioni principali nel piano di riqualificazione (ascensori, marciapiedi a 55 cm)", 600, "n.", 2026, R),
        ("lavoro", "morti in itinere denunciati (tragitto casa-lavoro)", 299, "n.", 2025, N),
        ("città 30", "Bologna: morti, biennio 2024-2025 contro 2022-2023", -43.6, "%", 2025, B),
        ("città 30", "Bologna: morti nel biennio 2022-2023", 39, "n.", 2023, B),
        ("città 30", "Bologna: morti nel biennio 2024-2025", 22, "n.", 2025, B),
        ("città 30", "Bologna: incidenti, biennio 2024-2025 contro 2022-2023", -12.5, "%", 2025, B),
        ("città 30", "Bologna: feriti, biennio 2024-2025 contro 2022-2023", -7.2, "%", 2025, B),
        ("città 30", "Bologna: codici rossi del 118", -22.2, "%", 2025, B),
        ("città 30", "Bologna: morti 2025 su strade rimaste a 50 km/h, su 12", 9, "n.", 2025, B),
        ("città 30", "Bologna: ciclisti coinvolti in incidenti", 20, "%", 2025, B),
        ("città 30", "Bologna: uso della bicicletta", 19, "%", 2025, B),
        ("città 30", "Bologna: traffico veicolare", -9, "%", 2025, B),
        ("città 30", "Bologna: costi sociali evitati nel biennio (stima del Comune)", 66, "mln €", 2025, B),
        ("regole", "incassi dei Comuni da sanzioni del Codice della strada", 1.77, "mld €", 2025, F),
        ("regole", "incassi degli enti locali da sanzioni del Codice della strada", 1.89, "mld €", 2025, C),
        ("regole", "autovelox censiti dal MIT", 4000, "n. (circa)", 2026, V),
        ("regole", "autovelox omologati dal decreto MIT", 3150, "n.", 2026, V),
        ("regole", "autovelox da spegnere", 850, "n.", 2026, V),
        ("braccianti", "braccianti morti in due incidenti nel Foggiano (4 e 6 agosto)", 16, "n.", 2018, P),
    ]
    df = pd.DataFrame([{"gruppo": g, "indicatore": i, "valore": v, "unita": u, "anno": a, "fonte": f[0], "url": f[1], "tipo_fonte": f[2]}
                       for g, i, v, u, a, f in righe])
    salva(df, "04g_cifre_trascritte", "vedi colonne fonte e url", "vedi colonna url",
          "trascritte a mano da PDF e pagine ufficiali; tipo_fonte = secondaria indica stampa o associazioni da verificare sull'originale",
          area=AREA)
    return df


def cosa_funziona() -> None:
    r = [
        ("Multe proporzionate al reddito", "Finlandia, dal 1921: sanzione in «giorni-multa»",
         "un giorno-multa = 1/60 del reddito netto mensile meno 255 € (minimo 6 €); da 1 a 120 giorni-multa secondo la gravità; "
         "gli eccessi di velocità lievi restano a importo fisso", "Oikeus.fi; Minilex", f"{URL_FI} ; {URL_FI2}"),
        ("Multe proporzionate al reddito", "Svizzera, Codice penale art. 34",
         "pena pecuniaria fino a 180 aliquote giornaliere, fino a 3.000 CHF l'una, fissata secondo reddito, patrimonio e famiglia; "
         "si applica ai reati stradali gravi, non alle multe d'ordine", "Fedlex", URL_CH),
        ("Limite urbano a 30 all'ora", "Galles, limite generale a 20 mph (32 km/h) dal 17/9/2023",
         "aprile-giugno 2026 contro lo stesso trimestre 2023: collisioni -37% e feriti -35% sulle strade a 20 e 30 mph; "
         "la ricerca del Senedd avverte che i dati sono di breve periodo", "Governo gallese; Senedd Research", f"{URL_GALLES} ; {URL_GALLES2}"),
        ("Zone 30 di quartiere", "Londra, zone a 20 mph 1986-2006 (serie temporale su 900 zone)",
         "vittime -41,9% dentro le zone, senza spostare gli incidenti sulle strade vicine", "Grundy e altri, BMJ 339, 2009", URL_GRUNDY),
        ("Autovelox fissi e mobili", "revisione sistematica Cochrane, 35 studi",
         "nelle aree con autovelox morti e feriti gravi -11% / -44% nel lungo periodo; effetto più forte vicino all'apparecchio",
         "Wilson e altri, Cochrane, 2010", URL_COCHRANE),
        ("Contrassegno europeo", "direttiva (UE) 2024/2841: Carta europea della disabilità e contrassegno europeo di parcheggio",
         "recepimento entro il 5/6/2027, applicazione dal 5/6/2028; il contrassegno vale in tutti gli Stati membri",
         "EUR-Lex", URL_CARD),
        ("Città 30 in Italia", "Bologna, limite 30 km/h sul 70% delle strade dal 16/1/2024",
         "morti -43,6% nel biennio 2024-2025 contro 2022-2023; 9 morti su 12 nel 2025 sulle strade rimaste a 50; ciclisti coinvolti +20% "
         "con uso della bici +19%", "Comune di Bologna via ANSA (fonte secondaria)", URL_BOLOGNA),
    ]
    df = pd.DataFrame([{"misura": a, "contesto": b, "risultato": c, "studio_o_fonte": d, "url": e} for a, b, c, d, e in r])
    salva(df, "04g_cosa_funziona", "studi e fonti ufficiali (vedi colonna url)", "vedi colonna url",
          "sintesi trascritte; i numeri sono degli autori o delle fonti", area=AREA)


def stime(s: dict) -> None:
    """Stime GovernAI dalle serie salvate."""
    from fonti import SERIE
    righe = []
    if s.get("ped_tot_it") and s.get("ped_65_it"):
        righe.append({"stima": f"quota di over 65 tra i pedoni morti ({s['anno_strade']}, Eurostat)",
                      "valore": round(s["ped_65_it"] / s["ped_tot_it"] * 100, 1), "unita": "%"})
    # Eurostat pubblica il tasso per milione solo per il totale degli utenti: la popolazione si ricava come
    # morti totali / tasso, poi si divide il numero di pedoni morti per quella popolazione.
    u = pd.read_csv(SERIE / "04g_morti_strada_utente_eta.csv")
    a = s["anno_strade"]

    def _tasso(g: str, eta: str, cat: str) -> float | None:
        f = (u.geo == g) & (u.sex == "T") & (u.age == eta) & (u.time == a)
        n_cat = u[f & (u.pers_cat == cat) & (u.unit == "NR")].valore
        n_tot = u[f & (u.pers_cat == "TOTAL") & (u.unit == "NR")].valore
        t_tot = u[f & (u.pers_cat == "TOTAL") & (u.unit == "P_MHAB")].valore
        if len(n_cat) and len(n_tot) and len(t_tot) and t_tot.iloc[0]:
            return round(float(n_cat.iloc[0]) / (float(n_tot.iloc[0]) / float(t_tot.iloc[0])), 1)
        return None

    p_all, p_65 = _tasso("IT", "TOTAL", "PED"), _tasso("IT", "Y_GE65", "PED")
    if p_all and p_65:
        righe.append({"stima": f"pedoni morti per milione di abitanti over 65, Italia ({a})", "valore": p_65, "unita": "per milione"})
        righe.append({"stima": f"rischio di morire da pedone: over 65 rispetto alla media ({a})", "valore": round(p_65 / p_all, 1), "unita": "volte"})
    for g in ["IT", "DE", "FR", "ES", "NL", "SE", "PL", "EU27_2020"]:
        t = _tasso(g, "TOTAL", "PED")
        if t:
            righe.append({"stima": f"pedoni morti per milione di abitanti, {g} ({a})", "valore": t, "unita": "per milione"})
        t65 = _tasso(g, "Y_GE65", "PED")
        if t65:
            righe.append({"stima": f"pedoni over 65 morti per milione di over 65, {g} ({a})", "valore": t65, "unita": "per milione"})
    v = pd.read_csv(SERIE / "04g_morti_strada_veicolo.csv")
    tot = u[(u.sex == "T") & (u.age == "TOTAL") & (u.pers_cat == "TOTAL") & (u.time == a)]
    for g in ["IT", "DE", "FR", "ES", "NL", "EU27_2020"]:
        x = v[(v.geo == g) & (v.vehicle.isin(["BIKE", "EPAC"])) & (v.time == a)]
        n = tot[(tot.geo == g) & (tot.unit == "NR")].valore
        t = tot[(tot.geo == g) & (tot.unit == "P_MHAB")].valore
        if len(x) and len(n) and len(t):
            cic = float(x.valore.sum())
            righe.append({"stima": f"ciclisti morti (bici ed e-bike), {g} ({a})", "valore": cic, "unita": "n."})
            righe.append({"stima": f"ciclisti morti per milione di abitanti, {g} ({a})",
                          "valore": round(cic / (float(n.iloc[0]) / float(t.iloc[0])), 1), "unita": "per milione"})
    # Costo sociale per morto evitato (ordine di grandezza): 18 mld / (2.868 morti + feriti) non è un valore per vittima;
    # qui si usa solo il rapporto Bologna per stimare il risparmio nazionale ipotetico di un limite a 30 nelle città.
    # Ipotesi GovernAI: metà dei morti su strade urbane (1.209 nel 2025, ISTAT) è in città dove si applicherebbe il 30;
    # su quella parte una riduzione del 25% (prudente, metà dell'effetto di Bologna e di Grundy).
    righe.append({"stima": "morti evitabili l'anno con il limite a 30 nelle aree urbane dei capoluoghi (ipotesi: 50% dei 1.209 morti "
                           "urbani coinvolti, riduzione del 25%)", "valore": round(1209 * 0.5 * 0.25), "unita": "n."})
    # Multe proporzionate: quota di contravvenzioni per velocità sugli incassi (ordine di grandezza)
    righe.append({"stima": "incasso dei Comuni da sanzioni stradali per abitante (1,77 mld / 58,9 mln di abitanti)",
                  "valore": round(1.77e9 / 58.9e6, 1), "unita": "€ per abitante"})
    df = pd.DataFrame(righe)
    salva(df, "04g_stime_gruppi", "elaborazione GovernAI su Eurostat, ISTAT-ACI, SIOPE", "",
          "[Stima]: le ipotesi sono scritte nella colonna stima", area=AREA)
    print(df.to_string(index=False))


def main() -> int:
    s = strade()
    trasporto_pubblico()
    auto()
    orari()
    scarica_pdf()
    cifre()
    cosa_funziona()
    stime(s)
    print("Serie 04g salvate.", s)
    return 0


if __name__ == "__main__":
    sys.exit(main())
