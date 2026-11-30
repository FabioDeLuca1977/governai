"""Area 02 (lavoro), approfondimento 02b: giovani che non studiano e non lavorano (NEET), chi sono, dove, perché,
e quanto le politiche attuali li raggiungono.

Metodo, con le tre lenti di equità del progetto (dove abiti, quanto guadagna la tua famiglia, chi sei):
1. Serie Eurostat (indagine sulle forze di lavoro) per l'Italia, la media UE e tre Paesi di confronto:
   - tasso NEET per età, sesso e condizione (disoccupati, inattivi, inattivi che vorrebbero lavorare o no), edat_lfse_20;
   - per titolo di studio (edat_lfse_21), cittadinanza (edat_lfse_23), grado di urbanizzazione (edat_lfse_29);
   - per regione (NUTS2) e sesso (edat_lfse_22) e per regione e cittadinanza (edat_lfse_38);
   - inattivi 15-29 per motivo, compresa la cura dei familiari (lfsa_igar);
   - transizione scuola-lavoro: tasso di occupazione 1-3 anni dopo il titolo (edat_lfse_24), contratti a termine
     (lfsa_etpgan) e quota a termine «perché non si trova un lavoro stabile» (lfsa_etgar), part-time involontario
     (yth_empl_080), disoccupazione giovanile di lunga durata nazionale e regionale (yth_empl_120, yth_empl_130),
     età media di uscita dalla casa dei genitori (yth_demo_030).
2. Tabelle trascritte a mano da documenti PDF ufficiali (nessuna API disponibile), con nota della pagina:
   - ISTAT, Rapporto annuale 2026, cap. 2: profilo dei NEET (condizione, madri, famiglia d'origine, persistenza);
   - ISTAT, Migrazioni interne e internazionali 2024-2025 e Rapporto annuale 2026: emigrazione di giovani laureati;
   - Garanzia Giovani (ANPAL, nota al 31/8/2023), GOL (INAPP nota n. 12 al 30/9/2025; Ministero del lavoro al
     31/8/2026), Supporto formazione e lavoro (INPS, dicembre 2025), Servizio civile (Relazione al Parlamento 2025,
     bando 2026): quanto le politiche raggiungono i giovani.
   Le trascrizioni vanno riscontrate sul PDF prima di citarle in una scheda: alcune tabelle erano impaginate male
   nel testo estratto (lo dice la colonna `nota`).

Esecuzione: python 02b_giovani_neet.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive dati/serie/02b_*.csv e li registra in _registro_02b.csv.
"""
from __future__ import annotations

import sys

import pandas as pd

from fonti import eurostat, salva

PAESI = ["IT", "EU27_2020", "ES", "FR", "DE"]
DAL = "2008"
ES = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"


def _regioni(df: pd.DataFrame) -> pd.DataFrame:
    """Tiene l'Italia e le regioni italiane NUTS2 (codici IT + 2 caratteri)."""
    return df[df.geo.str.match(r"^IT([A-Z]\d)?$")]


def serie_eurostat() -> None:
    def es(nome, ds, nota, regionale=False, **f):
        df = eurostat(ds, since=DAL, **f)
        if regionale:
            df = _regioni(df)
        salva(df, nome, f"Eurostat {ds}", df.attrs["url"], nota, area="02b")
        return df

    neet = es("02b_neet_condizione", "edat_lfse_20",
              "% della popolazione della classe d'età; NEMP=NEET totale, UNE=disoccupati, INAC=inattivi, "
              "WANT/NWANT=inattivi che vorrebbero/non vorrebbero lavorare",
              geo=PAESI, age=["Y15-24", "Y15-29", "Y15-34", "Y20-24", "Y25-29", "Y30-34"], sex=["T", "M", "F"])
    es("02b_neet_titolo", "edat_lfse_21", "% NEET per titolo di studio (ISCED 2011)",
       geo=PAESI, age=["Y15-29", "Y15-34", "Y25-34"], sex=["T", "F", "M"])
    es("02b_neet_cittadinanza", "edat_lfse_23", "% NEET per cittadinanza (NAT italiani, FOR stranieri, NEU27_2020_FOR extra UE)",
       geo=PAESI, age=["Y15-29", "Y15-34", "Y25-34"], sex=["T", "F", "M"], citizen=["NAT", "FOR", "EU27_2020_FOR", "NEU27_2020_FOR"])
    es("02b_neet_urbanizzazione", "edat_lfse_29", "% NEET per grado di urbanizzazione (DEG1 città, DEG2 piccole città, DEG3 aree rurali)",
       geo=PAESI, age=["Y15-29", "Y15-34"], sex="T")
    es("02b_neet_regioni_sesso", "edat_lfse_22", "% NEET 15-29 per regione NUTS2 e sesso (il totale è già in 02_neet_15_29_regioni)",
       regionale=True, age="Y15-29", sex=["F", "M"])
    es("02b_neet_regioni_cittadinanza", "edat_lfse_38", "% NEET 15-34 per regione NUTS2 e cittadinanza; molte celle mancano (campione piccolo)",
       regionale=True, age="Y15-34", sex="T", citizen=["NAT", "FOR"])
    es("02b_inattivi_motivo", "lfsa_igar", "15-29 fuori dalle forze di lavoro che vorrebbero lavorare ma non cercano, per motivo; unità PC_POP = % della "
       "popolazione, PC_INAC_WWRK = % di questi inattivi (FAM_CARE = cura di figli o adulti non autosufficienti; "
       "B_NJOB = pensa che non ci sia lavoro; OTH = altro). Non filtrare senza scegliere l'unità",
       geo=PAESI, age="Y15-29", sex=["T", "F"])
    es("02b_occupazione_dopo_titolo", "edat_lfse_24", "% occupati tra i 20-34enni non più in istruzione, 1-3 anni dopo il titolo",
       geo=PAESI, age="Y20-34", sex=["T", "F", "M"], duration="Y1-3", isced11=["TOTAL", "ED3_4", "ED5-8", "ED0-2"])
    es("02b_contratti_termine", "lfsa_etpgan", "% dipendenti a termine sul totale dei dipendenti",
       geo=PAESI, age=["Y15-24", "Y15-29", "Y25-34", "Y20-64"], sex="T", citizen="TOTAL")
    es("02b_termine_motivo", "lfsa_etgar", "dipendenti a termine per motivo (NF_PJOB = non ha trovato un lavoro stabile); unità PC_SAL = % dei dipendenti, "
       "PC_SAL_TEMP = % dei dipendenti a termine",
       geo=PAESI, age=["Y15-29", "Y25-34"], sex="T", reason=["TOTAL", "NF_PJOB", "EDUC_TNG", "NW_PJOB"])
    es("02b_parttime_involontario", "yth_empl_080", "% part-time involontario sul totale part-time",
       geo=PAESI, age=["Y15-24", "Y15-29", "Y25-29"], sex=["T", "F"])
    es("02b_disoccupazione_lunga", "yth_empl_120", "% disoccupati da 12 mesi e oltre sulla forza lavoro della classe d'età",
       geo=PAESI, age=["Y15-24", "Y15-29"], sex="T")
    es("02b_disoccupazione_lunga_regioni", "yth_empl_130", "% disoccupati 15-29 da 12 mesi e oltre, regioni NUTS2",
       regionale=True, age="Y15-29", sex="T")
    es("02b_uscita_casa", "yth_demo_030", "età media stimata di uscita dalla casa dei genitori", geo=PAESI, sex=["T", "M", "F"])

    # Riepilogo a video
    it = neet[(neet.geo.isin(["IT", "EU27_2020"])) & (neet.sex == "T") & (neet.age == "Y15-29")]
    print(it.pivot_table(index="time", columns=["geo", "wstatus"], values="valore").tail(4).to_string())


# --- Tabelle trascritte da PDF ufficiali ---------------------------------------

RA26 = "https://www.istat.it/wp-content/uploads/2026/05/Capitolo-2.pdf"
LIV25 = "https://www.istat.it/wp-content/uploads/2026/11/Report_LivelliRitorniOccupazionali_Anno-2025.pdf"
MIGR = ("https://www.istat.it/wp-content/uploads/2026/08/Statistica-report_Migrazioni-interne-e-internazionali-"
        "della-popolazione-residente_ANNI-2024-2025.pdf")
GG = "https://www.bollettinoadapt.it/wp-content/uploads/2023/10/S1_Nota-quadrimestrale-GG-dati-al-31agosto23.pdf"
GOL_INAPP = "https://oa.inapp.gov.it/server/api/core/bitstreams/6e2f24f5-24f8-4303-b840-e6e532ec6f42/content"
GOL_MIN = "https://www.lavoro.gov.it/strumenti-e-servizi/report-monitoraggio-programma-gol-ottobre-2026"
SFL = ("https://www.inps.it/content/dam/inps-site/pdf/dati-analisi-bilanci/osservatori-statistici/osservatorio-adi-sfl/"
       "Report%20ADI_SFL_2026_01.pdf")
SCU = "https://www.camera.it/temiap/2026/07/06/OCD177-9108.pdf"
SCU26 = "https://www.politichegiovanili.gov.it/media/r1ub5niv/report-dol-bando-2026.pdf"
ECA = "https://www.eca.europa.eu/ECAPublications/SR-2026-15/SR-2026-15_EN.pdf"


def profilo_istat() -> None:
    r = [  # (indicatore, valore, unità, anno, url, nota)
        ("NEET 15-29, totale", 13.3, "%", 2025, RA26, "p. 89"),
        ("NEET 15-29 nel 2015", 25.7, "%", 2015, RA26, "p. 89"),
        ("NEET 15-29 donne", 14.9, "%", 2025, RA26, ""),
        ("NEET 15-29 uomini", 11.8, "%", 2025, RA26, ""),
        ("NEET 25-29", 20.0, "%", 2025, RA26, ""),
        ("NEET 15-29 Mezzogiorno", 20.2, "%", 2025, RA26, ""),
        ("NEET 15-29 Centro", 11.8, "%", 2025, RA26, ""),
        ("NEET 15-29 Nord", 8.7, "%", 2025, RA26, ""),
        ("NEET 15-29 italiani", 12.2, "%", 2025, RA26, ""),
        ("NEET 15-29 stranieri", 23.8, "%", 2025, RA26, ""),
        ("NEET 15-29 donne straniere", 34.8, "%", 2025, RA26, "quasi il 60% madri che non cercano per motivi familiari"),
        ("NEET 15-29 donne italiane", 13.0, "%", 2025, RA26, ""),
        ("Quota NEET disoccupati", 35.0, "% dei NEET", 2025, RA26, ""),
        ("Disoccupati NEET da almeno 12 mesi", 40.3, "% dei NEET disoccupati", 2025, RA26, "Mezzogiorno 48,5%, Nord 29,0%"),
        ("Quota NEET forze di lavoro potenziali", 33.3, "% dei NEET", 2025, RA26, "non cercano ma disponibili, o cercano ma non subito disponibili"),
        ("Quota NEET che non cercano e non sono disponibili", 31.7, "% dei NEET", 2025, RA26,
         "in prevalenza donne, oltre metà madri; motivo principale cura di figli o familiari"),
        ("NEET interessati a lavorare, Mezzogiorno", 75.5, "% dei NEET", 2025, LIV25, "Nord 58,7%, Centro 62,7%"),
        ("NEET con al più la licenza media", 34.1, "% dei NEET", 2025, LIV25, "diploma 54,1%, terziario 11,8%"),
        ("NEET che vivono con i genitori: genitori al più licenza media", 50.0, "% circa", 2025, RA26, "«circa la metà»"),
        ("NEET che vivono con i genitori: almeno un genitore laureato", 10.0, "% circa", 2025, RA26, "«circa 1 su 10»"),
        ("NEET che vivono con i genitori: nessun genitore occupato", 30.0, "% circa", 2025, RA26, "«quasi 3 su 10»"),
        ("NEET nel 2024 ancora NEET nel 2025", 52.3, "%", 2025, RA26, "persistenza a un anno; 20-24 anni 54,6%"),
        ("Abbandono precoce 18-24, genitori al più licenza media", 20.7, "%", 2025, LIV25, "non è un tasso NEET"),
        ("Abbandono precoce 18-24, almeno un genitore laureato", 1.1, "%", 2025, LIV25, "non è un tasso NEET"),
    ]
    df = pd.DataFrame(r, columns=["indicatore", "valore", "unita", "anno", "url", "nota"])
    salva(df, "02b_neet_profilo_istat", "ISTAT, Rapporto annuale 2026 cap. 2; Livelli di istruzione e ritorni occupazionali 2025",
          RA26, "trascritto a mano dai PDF; i valori «circa» sono frazioni nel testo", area="02b")


def emigrazione() -> None:
    r = [
        ("Italiani 25-34 laureati emigrati", 25000, 2024, RA26, ""),
        ("Italiani 25-34 laureati rimpatriati", 4000, 2024, RA26, "«poco più di 4.000»"),
        ("Saldo italiani 25-34 laureati", -21000, 2024, RA26, "«quasi 21.000»"),
        ("Italiani 25-34 emigrati, cumulato", 247000, "2019-2024", MIGR, ""),
        ("Italiani 25-34 rimpatriati, cumulato", 86000, "2019-2024", MIGR, ""),
        ("Saldo italiani 25-34 laureati, cumulato", -78000, "2019-2024", MIGR, "compensato da +88.000 laureati stranieri"),
        ("Saldo giovani laureati italiani del Mezzogiorno", -150000, "2019-2025", MIGR, "-122.000 verso Centro-Nord, -28.000 verso l'estero"),
    ]
    df = pd.DataFrame(r, columns=["indicatore", "persone", "periodo", "url", "nota"])
    salva(df, "02b_emigrazione_laureati", "ISTAT, Migrazioni interne e internazionali 2024-2025; Rapporto annuale 2026", MIGR,
          "trascritto a mano; il picco 2024 risente anche delle sanzioni per la mancata iscrizione all'AIRE", area="02b")


def politiche() -> None:
    r = [  # (misura, indicatore, valore, unità, data, url, nota)
        ("Garanzia Giovani", "Registrati netti 2014-2023", 1746523, "persone", "2023-08-31", GG, ""),
        ("Garanzia Giovani", "Presi in carico", 1479508, "persone", "2023-08-31", GG, "85% circa dei registrati (calcolo GovernAI)"),
        ("Garanzia Giovani", "Avviati a una misura / presi in carico", 65.2, "%", "2023-08-31", GG, "Nord-Ovest 83,0%, Sud e Isole 54,7%"),
        ("Garanzia Giovani", "Avviati a una misura, profilo di svantaggio alto", 56.5, "%", "2023-08-31", GG, "profilo basso 66,4%"),
        ("Garanzia Giovani", "Tirocini sulle misure concluse", 58.6, "%", "2023-08-31", GG, "calcolo GovernAI: 486.913 su 831.151"),
        ("Garanzia Giovani", "Occupati a 6 mesi dalla fine della misura", 56.0, "%", "2023-08-31", GG, ""),
        ("Garanzia Giovani", "Occupati a 6 mesi, profilo di svantaggio alto", 43.0, "%", "2023-08-31", GG, "profilo basso 75,2%"),
        ("Garanzia Giovani", "Occupati a 6 mesi, Sud e Isole", 40.0, "%", "2023-08-31", GG, "Nord-Ovest 74,1%"),
        ("Garanzia Giovani", "NEET già noti ai servizi per l'impiego prima del programma", 38.0, "%", "2017",
         "https://www.eca.europa.eu/lists/ecadocuments/sr17_5/sr_youth_guarantee_en.pdf", "Corte dei conti europea, relazione 5/2017"),
        ("GOL", "Presi in carico 15-29 anni", 1241950, "persone", "2025-09-30", GOL_INAPP, "30,4% dei presi in carico"),
        ("GOL", "Quota 15-29 nel percorso 1 (reinserimento)", 28.8, "%", "2025-09-30", GOL_INAPP, "percorso 4 (inclusione) 16,0%"),
        ("GOL", "Occupati alla data, tutte le età", 41.8, "%", "2025-09-30", GOL_INAPP, "esiti per età non pubblicati"),
        ("GOL", "Beneficiari totali", 3875199, "persone", "2026-08-31", GOL_MIN, "quota under 30 per regione tra 24,0% e 35,9%"),
        ("Supporto formazione e lavoro", "Percettori, totale", 84815, "persone", "2025-12", SFL, "tab. 2.4"),
        ("Supporto formazione e lavoro", "Percettori 18-29", 26344, "persone", "2025-12", SFL, "31,1% (18-24: 18.897; 25-29: 7.447)"),
        ("Assegno di inclusione", "Componenti 18-29", None, "persone", "2025-12", SFL, "non pubblicato: nessuna tavola per età"),
        ("Servizio civile universale", "Operatori volontari avviati", 51450, "persone", "2025", SCU, "64.451 posti, 147.592 domande"),
        ("Servizio civile universale", "Giovani con minori opportunità avviati", 10264, "persone", "2025", SCU, "20% circa degli avviati"),
        ("Servizio civile universale", "Domande per posto, bando 2026", 2.39, "rapporto", "2026-04", SCU26, "66.073 posti, 157.998 domande"),
        ("Servizio civile universale", "Fondo nazionale, stanziamento definitivo", 604.01, "mln euro", "2025", SCU, "2024: 378,47"),
        ("PN Giovani, donne e lavoro", "Strategia di contatto dei NEET, dotazione iniziale", 500, "mln euro", "2023", ECA,
         "Corte dei conti europea 15/2026, riquadro 10: non avviata; ridotta a 150 mln nel 2025"),
    ]
    df = pd.DataFrame(r, columns=["misura", "indicatore", "valore", "unita", "data", "url", "nota"])
    salva(df, "02b_politiche_raggiungimento", "ANPAL, INAPP, Ministero del lavoro, INPS, Dipartimento politiche giovanili, Corte dei conti europea",
          GG, "trascritto a mano dai PDF; Garanzia Giovani da copia della nota ANPAL (sito ANPAL soppresso); "
          "tabella regionale GG impaginata male nel testo estratto: riscontrare", area="02b")


def main() -> int:
    serie_eurostat()
    profilo_istat()
    emigrazione()
    politiche()
    return 0


if __name__ == "__main__":
    sys.exit(main())
