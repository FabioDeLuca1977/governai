"""Area 06 (Salute): equità della sanità per gruppo sociale. Chi sei conta: istruzione, reddito, età, disabilità, origine, genere.

Metodo. Due blocchi.
1. Serie scaricate in automatico da Eurostat (indagini EU-SILC ed EHIS, conti SHA, posti letto di lunga assistenza):
   salute percepita e malattie croniche per titolo di studio e quinto di reddito, rinuncia a visite per costo o attesa
   per reddito e per disabilità, screening e vaccino antinfluenzale per titolo di studio e reddito (EHIS 2019),
   speranza di vita sana a 65 anni per sesso, posti letto residenziali per 1.000 persone di 65 anni e più, quota di
   spesa per l'assistenza di lunga durata pagata dalle famiglie.
2. Tabelle trascritte a mano da PDF ufficiali, perché non esistono in formato aperto (ogni tabella riporta fonte e
   pagina; i valori sono copiati senza modifiche, le sole elaborazioni sono indicate come stime):
   - ISTAT, Rapporto annuale 2026, cap. 2, par. 2.5: speranza di vita a 30 e 65 anni per titolo di studio (2022);
     multimorbilità e limitazioni per titolo di studio (2025);
   - ISTAT, Audizione alla Camera del 7 luglio 2026 (LEA): rinuncia a visite ed esami (2024);
   - Ministero della salute, Annuario statistico SSN 2023, ripreso nel Rapporto OASI 2025 (CERGAS Bocconi), tab. 5.7
     e 5.8: casi ADI over 65 e ospiti in RSA per regione, con la stima CERGAS degli anziani non autosufficienti;
   - Ministero della salute, Rapporto salute mentale - dati SISM 2023 (giugno 2024), tab. 7.1.1 e 7.1.3 e sintesi;
   - Ministero della salute, CeDAP 2024 e ISS-ItOSS: percorso nascita delle madri straniere;
   - ISS, PASSI e PASSI d'Argento: screening, aiuti agli anziani con limitazioni, immunità alla rosolia;
   - ISS, Indagine nazionale sui consultori familiari 2018-2019.

Esecuzione: python 06d_sanita_gruppi.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive dati/serie/06d_*.csv e le registra in _registro_06d.csv.
Limite: i dati per titolo di studio sono confondibili con l'età (i meno istruiti sono più anziani): per questo si
usano classi d'età strette (25-64, 65+) o dati standardizzati quando la fonte li offre.
"""
from __future__ import annotations

import sys

import pandas as pd

from fonti import eurostat, salva

AREA = "06d"
GEO = ["IT", "EU27_2020"]
GEO_LTC = ["IT", "EU27_2020", "DE", "FR", "ES", "NL", "SE"]


def _es(dataset: str, **filtri) -> pd.DataFrame:
    df = eurostat(dataset, **filtri)
    return df.drop(columns=[c for c in ("freq",) if c in df.columns])


def _salva_es(df: pd.DataFrame, nome: str, dataset: str, nota: str) -> pd.DataFrame:
    salva(df, nome, f"Eurostat {dataset}", df.attrs.get("url", ""), nota, area=AREA)
    return df


# --- 1. Serie Eurostat ----------------------------------------------------------------------------------------

def gradiente_salute() -> None:
    """Salute cattiva o molto cattiva e malattie croniche per titolo di studio e per quinto di reddito."""
    d = _es("hlth_silc_02", since="2015", geo=GEO, sex="T", age=["Y25-64", "Y_GE65"], levels="B_VB", unit="PC")
    _salva_es(d, "06d_salute_cattiva_istruzione", "hlth_silc_02",
              "% che dichiara salute cattiva o molto cattiva, per titolo di studio ISCED; rottura di serie IT nel 2016 e 2025")
    d = _es("hlth_silc_10", since="2015", geo=GEO, sex="T", age=["Y16-64", "Y_GE65"], levels="B_VB", unit="PC")
    _salva_es(d, "06d_salute_cattiva_reddito", "hlth_silc_10", "% salute cattiva o molto cattiva per quinto di reddito equivalente")
    d = _es("hlth_silc_05", since="2015", geo=GEO, sex="T", age=["Y25-64", "Y_GE65"], unit="PC")
    _salva_es(d, "06d_cronici_istruzione", "hlth_silc_05", "% con malattia o problema di salute di lunga durata, per titolo di studio")
    d = _es("hlth_silc_11", since="2015", geo=GEO, sex="T", age=["Y16-64", "Y_GE65"], unit="PC")
    _salva_es(d, "06d_cronici_reddito", "hlth_silc_11", "% con malattia di lunga durata per quinto di reddito")


def rinuncia() -> None:
    """Rinuncia a una visita medica per costo, distanza o attesa: per reddito e per grado di disabilità."""
    d = _es("hlth_silc_08", since="2015", geo=GEO, sex="T", age="Y_GE16",
            reason=["TXP", "WLIST", "TXP_TFAR_WLIST"], unit="PC")
    _salva_es(d, "06d_rinuncia_reddito", "hlth_silc_08",
              "% 16+ con bisogno di visita non soddisfatto, per motivo e quinto di reddito (QU1 = 20% più povero)")
    d = _es("hlth_dh030", since="2015", geo=GEO, sex="T", age=["Y16-64", "Y_GE65"], reason="TXP_TFAR_WLIST", unit="PC")
    _salva_es(d, "06d_rinuncia_disabilita", "hlth_dh030",
              "% con visita rinunciata per costo, distanza o attesa, per livello di limitazione nelle attività (SEV = grave)")


def prevenzione() -> pd.DataFrame:
    """Screening e vaccino antinfluenzale per titolo di studio e reddito (EHIS 2019, ultima ondata pubblicata)."""
    pezzi = []
    spec = [  # (dataset, esame, età, durata, filtri extra)
        ("hlth_ehis_pa7e", "mammografia negli ultimi 2 anni", "Y50-69", "Y_LT2", {}),
        ("hlth_ehis_pa7i", "mammografia negli ultimi 2 anni", "Y50-69", "Y_LT2", {}),
        ("hlth_ehis_pa8e", "Pap test negli ultimi 3 anni", "Y20-69", "Y_LT3", {}),
        ("hlth_ehis_pa8i", "Pap test negli ultimi 3 anni", "Y20-69", "Y_LT3", {}),
        ("hlth_ehis_pa5e", "test colon-retto negli ultimi 2 anni", "Y50-74", "Y_LT2", {"sex": "T"}),
        ("hlth_ehis_pa5i", "test colon-retto negli ultimi 2 anni", "Y50-74", "Y_LT2", {"sex": "T"}),
        ("hlth_ehis_pa1e", "vaccino antinfluenzale", "Y_GE65", None, {"sex": "T"}),
        ("hlth_ehis_pa1i", "vaccino antinfluenzale", "Y_GE65", None, {"sex": "T"}),
    ]
    for ds, esame, eta, durata, extra in spec:
        f = {"geo": GEO, "age": eta, "unit": "PC", **extra}
        if durata:
            f["duration"] = durata
        d = _es(ds, **f)
        gruppo = "isced11" if "isced11" in d.columns else "quant_inc"
        d = d.rename(columns={gruppo: "gruppo"})
        d["dimensione"] = "titolo di studio" if gruppo == "isced11" else "quinto di reddito"
        d["esame"], d["dataset"] = esame, ds
        pezzi.append(d[["dataset", "esame", "dimensione", "gruppo", "age", "geo", "time", "valore", "flag"]])
    out = pd.concat(pezzi, ignore_index=True)
    out.attrs["url"] = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hlth_ehis_pa7e (e pa7i, pa8e, pa8i, pa5e, pa5i, pa1e, pa1i)"
    salva(out, "06d_prevenzione_gruppi", "Eurostat EHIS 2019 (hlth_ehis_pa1e/i, pa5e/i, pa7e/i, pa8e/i)", out.attrs["url"],
          "% della fascia bersaglio con esame nei tempi raccomandati; 2014 e 2019; include screening spontanei", area=AREA)
    return out


def genere_vita_sana() -> None:
    d = _es("hlth_hlye", since="2015", geo=GEO, sex=["M", "F"], hlth_hle=["LE_Y65", "HLY_Y65"], unit="YR")
    _salva_es(d, "06d_anni_vita_sana_65", "hlth_hlye",
              "speranza di vita e anni in buona salute (senza limitazioni) a 65 anni, per sesso; rottura di serie IT nel 2024")


def lungo_assistenza() -> pd.DataFrame:
    """Posti letto residenziali per 1.000 persone di 65+ e quota di spesa LTC pagata dalle famiglie."""
    letti = _es("hlth_rs_bdltc", since="2015", geo=GEO_LTC, unit="NR")
    pop = _es("demo_pjanbroad", since="2015", geo=GEO_LTC, age="Y_GE65", sex="T", unit="NR")
    m = letti.merge(pop[["geo", "time", "valore"]], on=["geo", "time"], suffixes=("_letti", "_pop65"))
    m["letti_per_1000_65piu"] = (m.valore_letti / m.valore_pop65 * 1000).round(1)
    m = m[["geo", "time", "valore_letti", "valore_pop65", "letti_per_1000_65piu"]]
    m.attrs["url"] = letti.attrs["url"] + " ; " + pop.attrs["url"]
    salva(m, "06d_posti_ltc_65piu", "Eurostat hlth_rs_bdltc e demo_pjanbroad", m.attrs["url"],
          "[Stima] letti in strutture residenziali di lungo assistenza (HP.2) per 1.000 residenti di 65+", area=AREA)

    s = _es("hlth_sha11_hchf", since="2015", geo=GEO_LTC, unit="MIO_EUR", icha11_hc=["HC3", "HC34", "TOT_HC"],
            icha11_hf=["TOT_HF", "HF1", "HF3"])
    w = s.pivot_table(index=["geo", "icha11_hc", "time"], columns="icha11_hf", values="valore").reset_index()
    w["quota_famiglie_pc"] = (w.HF3 / w.TOT_HF * 100).round(1)
    w["quota_pubblica_pc"] = (w.HF1 / w.TOT_HF * 100).round(1)
    w.attrs["url"] = s.attrs["url"]
    salva(w, "06d_spesa_ltc_finanziamento", "Eurostat hlth_sha11_hchf (conti SHA)", s.attrs["url"],
          "HC3 = assistenza sanitaria di lunga durata, HC34 = a domicilio; HF3 = spesa diretta delle famiglie. "
          "Esclude badanti e la parte sociale (non sanitaria) della LTC", area=AREA)
    return m


# --- 2. Tabelle trascritte ------------------------------------------------------------------------------------

URL_ISTAT_RA = "https://www.istat.it/wp-content/uploads/2026/05/Capitolo-2.pdf"
URL_ISTAT_AUD = "https://www.istat.it/wp-content/uploads/2026/07/Istat-Audizione-Commissione-Affari-Sociali_07-luglio-2026.pdf"
URL_OASI = "https://cergas.unibocconi.eu/sites/default/files/media/attach/05_Fosti_et_al_B2_OASI25.pdf"
URL_SISM = "https://www.salute.gov.it/new/sites/default/files/imported/C_17_pubblicazioni_3212_0_alleg.pdf"
URL_SISM_COPIA = "https://www.certifico.com/component/attachments/download/42398"
URL_CEDAP = "https://www.epicentro.iss.it/materno/cedap-2024"
URL_ITOSS = "https://www.epicentro.iss.it/materno/pdf/Infografica-Equita-assistenza-percorso-nascita.pdf"
URL_PDA = "https://www.oecd.org/it/publications/2025/11/towards-a-structured-and-systemic-integration-of-home-care-for-the-non-self-sufficient-in-italy_c14e88e9/full-report/the-demographic-and-epidemiological-context-and-the-supply-of-home-care_dcb96798.html"
URL_PASSI_MIGR = "https://www.epicentro.iss.it/migranti/pdf/ottobre-2026/diapositive/SESSIONE%202%20ISS/Contoli_contributo_sorveglianze_24settembre.pdf"
URL_PASSI_MAMMO = "https://www.epicentro.iss.it/passi/dati/ScreeningMammografico"
URL_PASSI_COLON = "https://www.epicentro.iss.it/passi/dati/ScreeningColorettale"
URL_PASSI_CAL = "https://www.epicentro.iss.it/passi/pdf2026/Lo%20screening%20cervicale%20in%20Calabria%20i%20dati%20del%20sistema%20di%20sorveglianza%20PASSI%202023-2024.pdf"
URL_CONSULTORI = "https://www.epicentro.iss.it/consultori/indagine-2018-2019"


def speranza_vita_istruzione() -> pd.DataFrame:
    """ISTAT, Rapporto annuale 2026, par. 2.5.2 (pp. 105-106): anno 2022. 'Basso' = fino alla licenza media, 'alto' = laurea."""
    r = [("M", 30, 49.9, 54.1), ("F", 30, 54.4, 57.2), ("M", 65, 18.3, 20.9), ("F", 65, 21.6, 23.6)]
    d = pd.DataFrame(r, columns=["sesso", "eta", "istruzione_bassa", "laurea"])
    d["divario_anni"] = (d.laurea - d.istruzione_bassa).round(1)
    d["anno"], d["fonte"] = 2022, "ISTAT RA 2026"
    # Confronto storico: Eurostat demo_mlexpecedu (stessa base ISTAT, ultimo anno pubblicato 2017, ED0-2 vs ED5-8)
    try:
        e = _es("demo_mlexpecedu", geo="IT", sex=["M", "F"], age=["Y30", "Y65"], unit="YR",
                isced11=["ED0-2", "ED5-8"], time=["2012", "2017"])
        w = e.pivot_table(index=["sex", "age", "time"], columns="isced11", values="valore").reset_index()
        w = w.rename(columns={"sex": "sesso", "ED0-2": "istruzione_bassa", "ED5-8": "laurea", "time": "anno"})
        w["eta"] = w.age.str[1:].astype(int)
        w["divario_anni"] = (w.laurea - w.istruzione_bassa).round(1)
        w["fonte"] = "Eurostat demo_mlexpecedu"
        d = pd.concat([d, w[d.columns]], ignore_index=True)
    except Exception as ex:  # il confronto storico è accessorio
        print(f"attenzione: confronto Eurostat non scaricato ({ex.__class__.__name__})")
    salva(d, "06d_speranza_vita_istruzione", "ISTAT, Rapporto annuale 2026, cap. 2, par. 2.5.2 (trascritto); Eurostat demo_mlexpecedu",
          URL_ISTAT_RA, "anni di vita attesi; i valori Eurostat 2012-2017 hanno metodo non identico: confronto indicativo", area=AREA)
    return d


def multimorbilita_istruzione() -> pd.DataFrame:
    """ISTAT, Rapporto annuale 2026, p. 104 e fig. 2.28: persone di 25+ anni, prevalenze standardizzate, anno 2025."""
    r = [("multimorbilità (2+ malattie croniche)", 25.2, 22.6), ("limitazioni nelle attività (gravi e non)", 26.2, 21.8),
         ("limitazioni gravi", 6.7, 3.9)]
    d = pd.DataFrame(r, columns=["indicatore", "fino_licenza_media", "laurea_e_oltre"])
    d["rapporto"] = (d.fino_licenza_media / d.laurea_e_oltre).round(2)
    d["anno"] = 2025
    salva(d, "06d_multimorbilita_istruzione", "ISTAT, Rapporto annuale 2026, cap. 2, p. 104 (trascritto)", URL_ISTAT_RA,
          "% standardizzate per età (pop. europea 2013); rapporto limitazioni gravi = 1,72 nel testo ISTAT", area=AREA)
    return d


def rinuncia_istat() -> pd.DataFrame:
    """ISTAT, Audizione Camera 7/7/2026, p. 16: rinuncia ad almeno una visita o esame pur avendone bisogno."""
    r = [("totale", 2024, 9.9), ("totale", 2019, 6.4), ("donne", 2024, 11.4), ("uomini", 2024, 8.3),
         ("45-64 anni", 2024, 12.6), ("sotto 45 anni", 2024, 7.0),
         ("chi ha già fatto visite o esami nell'anno", 2024, 14.5), ("chi non ne ha fatti", 2024, 4.5)]
    d = pd.DataFrame(r, columns=["gruppo", "anno", "rinuncia_pc"])
    salva(d, "06d_rinuncia_istat", "ISTAT, Audizione Commissione Affari sociali, 7 luglio 2026, p. 16 (trascritto)",
          URL_ISTAT_AUD, "indagine multiscopo; 5,8 milioni di persone nel 2024; motivi: attese e costo", area=AREA)
    return d


ADI = [  # regione, pop 65+, prevalenza NA stimata %, 65+ non autosuff., casi ADI anziani, ospiti RSA (tab. 5.7)
    ("Friuli-Venezia Giulia", 321370, 22, 69737, 51215, 10908), ("Molise", 76879, 26, 19835, 14495, 520),
    ("PA Trento", 126166, 24, 29901, 17996, 6682), ("Toscana", 959361, 27, 257109, 136716, 27741),
    ("Veneto", 1168563, 23, 267601, 124660, 42053), ("Lazio", 1320956, 27, 355337, 164451, 10807),
    ("Emilia-Romagna", 1086649, 33, 358594, 142630, 25111), ("PA Bolzano", 108307, 24, 26102, 9377, 6232),
    ("Basilicata", 133711, 33, 44125, 14749, 628), ("Liguria", 435304, 23, 97943, 30843, 13734),
    ("Lombardia", 2326530, 24, 567673, 176055, 85636), ("Valle d'Aosta", 30725, 24, 7374, 2257, 443),
    ("Marche", 384637, 32, 124238, 34343, 11367), ("Abruzzo", 321715, 33, 105201, 27604, 3023),
    ("Piemonte", 1121870, 23, 256908, 58806, 33954), ("Campania", 1149394, 34, 390794, 77156, 2887),
    ("Umbria", 229077, 30, 69410, 12746, 4000), ("Sicilia", 1100270, 35, 380693, 66221, 6579),
    ("Puglia", 930437, 33, 305183, 38539, 7591), ("Calabria", 435253, 36, 154950, 17378, 2910),
    ("Sardegna", 414123, 35, 145771, 13966, 1464), ("Italia", 14181297, 28, 4027488, 1232203, 304270),
]


def adi_rsa_regioni() -> pd.DataFrame:
    """Casi ADI over 65 e ospiti RSA per regione, 2023 (Annuario SSN 2023 via Rapporto OASI 2025, tab. 5.7-5.8)."""
    d = pd.DataFrame(ADI, columns=["regione", "pop_65piu", "prevalenza_na_pc", "na_65piu", "casi_adi_65piu", "ospiti_rsa"])
    d["adi_per_100_65piu"] = (d.casi_adi_65piu / d.pop_65piu * 100).round(1)
    d["adi_per_100_non_autosuff"] = (d.casi_adi_65piu / d.na_65piu * 100).round(0)
    d["rsa_per_100_non_autosuff"] = (d.ospiti_rsa / d.na_65piu * 100).round(1)
    d["rsa_per_1000_65piu"] = (d.ospiti_rsa / d.pop_65piu * 1000).round(1)
    d = d.sort_values("adi_per_100_65piu", ascending=False)
    salva(d, "06d_adi_rsa_regioni", "Ministero della salute, Annuario statistico SSN 2023, in CERGAS Bocconi, Rapporto OASI 2025, tab. 5.7-5.8 (trascritto)",
          URL_OASI, "anno 2023; non autosufficienti = stima CERGAS da prevalenza EHIS; un caso ADI non è una persona "
          "(chi ha più prese in carico conta più volte); ore medie per caso: 14 l'anno (Ministero, in OCSE 2025)", area=AREA)
    return d


SISM = [  # tasso standardizzato di utenti trattati per 10.000 adulti, 2023 (tab. 7.1.1): M, F, totale
    ("Piemonte", 187.4, 214.3, 201.3), ("Valle d'Aosta", 160.1, 201.0, 181.2), ("Lombardia", 158.1, 179.7, 169.2),
    ("PA Bolzano", 259.4, 319.6, 290.0), ("PA Trento", 230.9, 290.1, 261.2), ("Veneto", 131.3, 163.2, 147.6),
    ("Friuli-Venezia Giulia", 216.1, 292.4, 255.5), ("Liguria", 304.1, 345.6, 325.9), ("Emilia-Romagna", 196.7, 237.2, 217.6),
    ("Toscana", 101.7, 120.7, 111.6), ("Umbria", 181.1, 244.8, 214.3), ("Marche", 108.1, 108.9, 108.5),
    ("Lazio", 130.5, 148.4, 139.8), ("Abruzzo", None, None, None), ("Molise", 183.3, 185.2, 184.3),
    ("Campania", 113.3, 105.7, 109.4), ("Puglia", 167.1, 159.5, 163.2), ("Basilicata", 198.5, 199.0, 198.7),
    ("Calabria", 105.6, 117.7, 111.8), ("Sicilia", 212.5, 203.7, 207.9), ("Sardegna", 258.3, 340.2, 300.3),
    ("Italia", 159.3, 179.0, 169.5),
]


def salute_mentale() -> pd.DataFrame:
    d = pd.DataFrame(SISM, columns=["regione", "maschi", "femmine", "totale"])
    salva(d, "06d_salute_mentale_regioni", "Ministero della salute, Rapporto salute mentale - SISM 2023, tab. 7.1.1 (trascritto)",
          URL_SISM, f"utenti trattati per 10.000 abitanti di 18+ anni, standardizzati; Abruzzo non trasmette; "
          f"il sito del Ministero blocca i download automatici, copia identica: {URL_SISM_COPIA}", area=AREA)
    k = [("utenti trattati dai servizi specialistici", 854040, "persone", "2023"),
         ("utenti al primo contatto", 273172, "persone", "2023"),
         ("utenti stranieri residenti in trattamento", 40520, "persone", "2023"),
         ("utenti stranieri per 10.000 stranieri residenti", 104.4, "tasso grezzo", "2023"),
         ("utenti per 10.000 adulti, totale Italia", 169.5, "tasso standardizzato", "2023"),
         ("utenti con titolo di studio non noto", 27.1, "%", "2023"),
         ("utenti con al massimo la licenza media (incl. nessun titolo)", 44.6, "%", "2023"),
         ("utenti laureati", 6.8, "%", "2023"),
         ("utenti occupati", 26.3, "%", "2023"),
         ("personale delle unità psichiatriche pubbliche", 29114, "unità", "2023"),
         ("personale delle strutture convenzionate con il DSM", 12692, "unità", "2023"),
         ("accessi in pronto soccorso per patologie psichiatriche", 573663, "accessi", "2023"),
         ("trattamenti sanitari obbligatori", 4879, "TSO", "2023"),
         ("costo dell'assistenza psichiatrica per residente adulto", 71.9, "euro", "2022"),
         ("costo assistenza psichiatrica territoriale", 3395.2, "milioni di euro", "2022"),
         ("posti letto SPDC per ricoveri ordinari", 3786, "posti", "2023"),
         ("posti letto attivi di neuropsichiatria infantile (Coordinamento primari NPIA)", 403, "posti", "2022"),
         ("fabbisogno stimato di posti NPIA (Coordinamento primari NPIA)", 700, "posti, almeno", "stima")]
    k = pd.DataFrame(k, columns=["indicatore", "valore", "unita", "anno"])
    salva(k, "06d_salute_mentale_quadro", "Ministero della salute, Rapporto salute mentale - SISM 2023, sintesi pp. 7-9, tab. 7.1.3, fig. 7.1.7-7.1.8 (trascritto)",
          URL_SISM, "posti NPIA: documento del Coordinamento nazionale dei primari NPIA (Quotidiano Sanità), non dato ministeriale", area=AREA)
    return d


def nascita_stranieri() -> pd.DataFrame:
    r = [("parti di madri con cittadinanza straniera", None, 20.5, "% dei parti", "CeDAP 2024"),
         ("primo controllo in gravidanza dopo il primo trimestre", 1.7, 9.8, "%", "CeDAP 2024"),
         ("istruzione medio-bassa della madre", 21.9, 42.2, "%", "CeDAP 2024"),
         ("casalinghe", 16.2, 50.5, "%", "CeDAP 2024"),
         ("età media al parto", 33.3, 31.3, "anni", "CeDAP 2024"),
         ("taglio cesareo", 30.4, 27.2, "%", "CeDAP 2024"),
         ("mortalità materna", 7.4, 10.8, "per 100.000 nati vivi", "ItOSS 2011-2021"),
         ("immunità alla rosolia, donne 18-49 anni", 60.2, 36.0, "%", "PASSI (ISS)")]
    d = pd.DataFrame(r, columns=["indicatore", "italiane", "straniere", "unita", "fonte"])
    d["rapporto_straniere_italiane"] = (d.straniere / d.italiane).round(2)
    salva(d, "06d_nascita_stranieri", "Ministero della salute, CeDAP 2024 (via EpiCentro ISS); ISS-ItOSS; ISS PASSI (trascritto)",
          f"{URL_CEDAP} ; {URL_ITOSS} ; {URL_PASSI_MIGR}",
          "primo controllo tardivo per titolo di studio (tutte le madri): 10% con elementare o nessun titolo, 3% con titolo alto", area=AREA)
    return d


def aiuti_anziani() -> pd.DataFrame:
    """PASSI d'Argento 2023-24 (ISS), riportato in OCSE 2025, tab. 1.1: chi aiuta gli anziani con limitazioni."""
    r = [("familiari", 95.4, 94.5), ("conoscenti, amici", 12.2, 15.0), ("associazioni di volontariato", 2.4, 1.2),
         ("persona pagata in proprio (es. badante)", 37.0, 23.6), ("operatori del servizio pubblico (ASL, Comune)", 11.8, 2.8),
         ("centro diurno", 2.4, 0.4), ("contributi economici (assegno di cura, accompagnamento)", 21.6, 6.6)]
    d = pd.DataFrame(r, columns=["tipo_di_aiuto", "con_limitazioni_ADL_pc", "con_limitazioni_IADL_pc"])
    salva(d, "06d_aiuti_anziani_pda", "ISS, PASSI d'Argento 2023-2024, in OCSE (2025), Verso un'integrazione delle cure domiciliari, tab. 1.1 (trascritto)",
          URL_PDA, "% di anziani 65+ con almeno una limitazione; risposte multiple; 1,1 milioni di assistenti personali "
          "regolari e non (CERGAS 2023, stessa fonte)", area=AREA)
    return d


def accesso_vari() -> pd.DataFrame:
    r = [("screening mammografico 50-69 nei tempi, Italia", 77, "%", "2024-2025", "PASSI", URL_PASSI_MAMMO),
         ("di cui dentro i programmi organizzati", 57, "%", "2024-2025", "PASSI", URL_PASSI_MAMMO),
         ("screening colon-retto 50-69, Nord", 62, "%", "2023-2024", "PASSI", URL_PASSI_COLON),
         ("screening colon-retto 50-69, Sud", 30, "%", "2023-2024", "PASSI", URL_PASSI_COLON),
         ("screening cervicale Calabria, senza difficoltà economiche", 62, "%", "2023-2024", "PASSI Calabria", URL_PASSI_CAL),
         ("screening cervicale Calabria, molte difficoltà economiche", 37, "%", "2023-2024", "PASSI Calabria", URL_PASSI_CAL),
         ("screening cervicale Calabria, italiane", 59, "%", "2023-2024", "PASSI Calabria", URL_PASSI_CAL),
         ("screening cervicale Calabria, straniere", 36, "%", "2023-2024", "PASSI Calabria", URL_PASSI_CAL),
         ("residenti per consultorio familiare, media nazionale", 32325, "residenti", "2018-2019", "ISS indagine consultori", URL_CONSULTORI),
         ("residenti per consultorio, standard L. 34/1996", 20000, "residenti", "norma", "L. 34/1996", URL_CONSULTORI)]
    d = pd.DataFrame(r, columns=["indicatore", "valore", "unita", "periodo", "fonte", "url"])
    salva(d, "06d_accesso_prevenzione_consultori", "ISS, PASSI e Indagine nazionale consultori 2018-2019 (trascritto)",
          URL_PASSI_MAMMO, "PASSI non pubblica sul sito i valori nazionali per istruzione e difficoltà economiche: "
          "gradiente nazionale da EHIS (06d_prevenzione_gruppi); Calabria come esempio regionale", area=AREA)
    return d


# --- Stampa di controllo ------------------------------------------------------------------------------------------

def main() -> int:
    gradiente_salute()
    rinuncia()
    prev = prevenzione()
    genere_vita_sana()
    ltc = lungo_assistenza()
    sv = speranza_vita_istruzione()
    multimorbilita_istruzione()
    rinuncia_istat()
    adi = adi_rsa_regioni()
    salute_mentale()
    nascita_stranieri()
    aiuti_anziani()
    accesso_vari()

    print("Speranza di vita per titolo di studio:\n", sv.to_string(index=False))
    p = prev[(prev.geo == "IT") & (prev.time == "2019")].pivot_table(index="esame", columns="gruppo", values="valore")
    print("\nPrevenzione per gruppo, Italia 2019 (EHIS):\n", p.to_string())
    print("\nPosti LTC per 1.000 65+ (ultimo anno):\n", ltc.sort_values("time").groupby("geo").tail(1).to_string(index=False))
    print("\nADI e RSA per regione 2023:\n", adi[["regione", "adi_per_100_65piu", "adi_per_100_non_autosuff", "rsa_per_1000_65piu"]].to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
