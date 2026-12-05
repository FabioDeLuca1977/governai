"""Area 06 (Salute), secondo giro sull'equità per gruppo: salute mentale, dipendenze, non autosufficienza,
detenuti e persone senza dimora.

Non ripete 06d_sanita_gruppi.py (ADI casi per regione, ospiti RSA, posti LTC Eurostat, utenti DSM per regione,
aiuti PASSI d'Argento, spesa LTC). Aggiunge:
1. Serie Eurostat (automatiche):
   - suicidi per età e sesso (hlth_cd_aro) e tassi grezzi 15-24 con la popolazione (demo_pjangroup);
   - tassi standardizzati di suicidio IT/UE/DE/FR/ES (hlth_cd_asdr2);
   - sintomi depressivi per titolo di studio e per reddito (EHIS 2019, hlth_ehis_mh1e, hlth_ehis_mh1i);
   - anziani con limitazioni gravi senza aiuto sufficiente, per quinto di reddito (hlth_ehis_tadlhi);
   - chi presta cure informali (hlth_ehis_ic1e); psichiatri per 100.000 (hlth_rs_spec);
   - episodi di forte consumo di alcol per reddito (hlth_ehis_al3i).
2. Cifre trascritte a mano da PDF ufficiali in `06g_cifre_trascritte` (una riga per cifra, con fonte, pagina e URL,
   e colonna `verifica`: V = letta sul documento primario, S = fonte secondaria non verificata, C = calcolo GovernAI).
3. Due tabelle regionali dall'Annuario statistico del SSN 2023 (Ministero della salute): ADI ore per caso anziano
   e posti residenziali per anziani ogni 1.000 over 65.
4. Download dei PDF principali in dati/raw/06g_* (alcuni siti bloccano i download automatici: si continua).

Esecuzione (dalla cartella dati/script): PYTHONIOENCODING=utf-8 python 06g_sanita_gruppi_cura.py [--no-pdf]
"""
from __future__ import annotations

import sys

import pandas as pd

from fonti import eurostat, salva, scarica

AREA = "06g"
GEO = ["IT", "EU27_2020"]
GEO5 = ["IT", "EU27_2020", "DE", "FR", "ES"]

# --- URL delle fonti principali --------------------------------------------------------------------------------
U = {
    "SISM24": "https://storagehub.homnya.net/cmsimage/2026/04/rapporto-salute-mentale-anno-2024-ver.2.3_def.pdf",
    "SISM23": "https://www.certifico.com/component/attachments/download/42398",
    "SISM22": "https://certifico.com/component/attachments/download/37173",
    "BES25": "https://www.istat.it/wp-content/uploads/2025/11/01-Salute.pdf",
    "BES26": "https://www.istat.it/wp-content/uploads/2026/10/01-Salute.pdf",
    "ISTAT_SM": "https://www.istat.it/wp-content/uploads/2025/10/Giornata-Salute-Mentale-10-ottobre-4.pdf",
    "ISTAT_CM23": "https://www.istat.it/wp-content/uploads/2026/05/Report-cause-di-morte_Anno-2023.pdf",
    "INPS_RA22": "https://www.inps.it/content/dam/inps-site/pdf/dati-analisi-bilanci/rapporti-annuali/xxii-rapporto-annuale/XII_RA_INPS_2023.pdf",
    "INPS_MSG2133": "https://www.informazionefiscale.it/IMG/pdf/15146_messaggio-numero-2133-del-05-06-2024.pdf",
    "DM_BONUS": "https://www.fiscoetasse.com/files/20558/decreto-ministero-salute-del-10072025.pdf",
    "CAMERA_BONUS": "https://documenti.camera.it/leg19/resoconti/commissioni/bollettini/pdf/2025/12/16/leg.19.bol0603.data20251216.com12.pdf",
    "INFANZIA": "https://documenti.camera.it/_dati/leg19/lavori/documentiparlamentari/IndiceETesti/017bis/007/INTERO.pdf",
    "DPA26": "https://www.camera.it/temiap/2026/06/24/OCD177-9062.pdf",
    "ALC24": "https://www.camera.it/temiap/2025/11/18/OCD177-8566.pdf",
    "ISS_DANNOSI": "https://www.epicentro.iss.it/alcol/apd2026/3%20CONSUMATORI%20DANNOSI%2010_04.pdf",
    "LB24": "https://www.adm.gov.it/portale/documents/20182/261920520/Libro+blu+2024+-+Appendice.pdf/24bcae50-505e-1fcf-75e2-d4b9d5e1f52c",
    "OCPI": "https://osservatoriocpi.unicatt.it/pubblicazioni/2026/il-gioco-d-azzardo-in-italia-vizio-privato-e-pubblica-virtu.html",
    "QS_GIOCO": "https://www.quotidianosanita.it/?p=74679",
    "CSR118": "https://www.statoregioni.it/media/aflog4wi/p-16-csr-atto-rep-n-118-10lug2025.pdf",
    "ISTAT_ANZ": "https://www.istat.it/it/files/2021/07/Report-anziani-2019.pdf",
    "ISTAT_COMM": "https://www.istat.it/it/files/2021/06/rapporto_commissione_anziani.pdf",
    "ANNUARIO23": "https://www.salute.gov.it/new/sites/default/files/imported/C_17_pubblicazioni_3523_allegato.pdf",
    "ANNUARIO23_WB": "http://web.archive.org/web/20260925095227/https://www.salute.gov.it/new/sites/default/files/imported/C_17_pubblicazioni_3523_allegato.pdf",
    "ISTAT_PRESIDI": "https://www.istat.it/wp-content/uploads/2026/01/Report-Presidi-2023.pdf",
    "INPS_DOM": "https://inps.it/it/it/inps-comunica/notizie/dettaglio-news-page.news.2026.06.osservatorio-sui-lavoratori-domestici-i-nuovi-dati.html",
    "ISTAT_ENO": "https://www.istat.it/wp-content/uploads/2025/10/Report-ECONOMIA-NON-OSSERVATA-NEI-CONTI-NAZIONALI_ANNO2023.pdf",
    "ISTAT_AIUTI": "https://www.istat.it/wp-content/uploads/2026/07/StatisticaReport_Aiuti-dati-e-ricevuti.pdf",
    "CAMERA_CAREGIVER": "https://documenti.camera.it/leg19/dossier/testi/AS0489a.htm",
    "INPS_INV": "https://www.inps.it/content/dam/inps-site/pdf/dati-analisi-bilanci/osservatori-statistici/Analisi_pensioni_invalidita_civile_27gen2026.pdf",
    "INPS_ACC": "https://www.inps.it/content/dam/inps-site/pdf/dati-analisi-bilanci/osservatori-statistici/Analisi_indennita_di_accompagnamento.pdf",
    "INPS_ACC_IMP": "https://www.inps.it/it/it/dettaglio-approfondimento.schede-informative.indennit-di-accompagnamento-agli-invalidi-civili.html",
    "OASI25": "https://cergas.unibocconi.eu/sites/default/files/media/attach/05_Fosti_et_al_B2_OASI25.pdf",
    "RGS27": "https://www.fiscoetasse.com/files/22454/rapporto-2026-n27-sintesi.pdf",
    "AGEING24": "https://economy-finance.ec.europa.eu/publications/2024-ageing-report-economic-and-budgetary-projections-eu-member-states-2022-2070_en",
    "BMG26": "https://www.bundesgesundheitsministerium.de/fileadmin/Dateien/3_Downloads/Statistiken/Pflegeversicherung/Zahlen_und_Fakten/Zahlen-Fakten_Pflegeversicherung.pdf",
    "DREES26": "https://drees.solidarites-sante.gouv.fr/publications-communique-de-presse-documents-de-reference/panoramas-de-la-drees/260625-Panoramas-aide-sociale-personnes-agees-ou-handicapees",
    "AVVENIRE_ANTIGONE": "https://www.avvenire.it/attualita/pochi-medici-e-attese-lunghissime-curarsi-in-carcere-e-impossibile_108694",
    "QS_ARS": "https://www.quotidianosanita.it/?p=30538",
    "DRS_SICILIA": "https://regione.sicilia.it/index%2ephp/system/files/2026-08/D.R.S.%20n.1021%20del%2011%20agosto%202026.pdf",
    "ISTAT_PSD": "https://www.istat.it/wp-content/uploads/2026/11/Focus_Le-persone-senza-dimora.pdf",
    "FIOPSD": "https://www.fiopsd.org/wp-content/uploads/2026/01/La_Strage_Invisibile_2025.pdf",
    "L176": "https://www.normattiva.it/eli/stato/LEGGE/2024/11/18/176/ORIGINAL",
}

# PDF da salvare in dati/raw (nome locale, chiave URL). Quelli bloccati vengono saltati.
PDF = [
    ("06g_sism_2024.pdf", "SISM24"), ("06g_dpa_relazione_2026.pdf", "DPA26"), ("06g_alcol_relazione_2024.pdf", "ALC24"),
    ("06g_istat_anziani_2019.pdf", "ISTAT_ANZ"), ("06g_istat_commissione_anziani.pdf", "ISTAT_COMM"),
    ("06g_istat_senza_dimora_2026.pdf", "ISTAT_PSD"), ("06g_istat_aiuti_2026.pdf", "ISTAT_AIUTI"),
    ("06g_istat_presidi_2023.pdf", "ISTAT_PRESIDI"), ("06g_bes2026_salute.pdf", "BES26"),
    ("06g_inps_accompagnamento.pdf", "INPS_ACC"), ("06g_annuario_ssn_2023.pdf", "ANNUARIO23_WB"),
    ("06g_libro_blu_2024_appendice.pdf", "LB24"),
]


def _es(dataset: str, **filtri) -> pd.DataFrame:
    df = eurostat(dataset, **filtri)
    return df.drop(columns=[c for c in ("freq",) if c in df.columns])


def _salva_es(df: pd.DataFrame, nome: str, dataset: str, nota: str) -> pd.DataFrame:
    salva(df, nome, f"Eurostat {dataset}", df.attrs.get("url", ""), nota, area=AREA)
    return df


# --- 1. Eurostat -----------------------------------------------------------------------------------------------

def suicidi() -> pd.DataFrame:
    d = _es("hlth_cd_aro", since="2015", geo="IT", icd10="X60-X84_Y870", resid="TOT_IN", unit="NR")
    _salva_es(d, "06g_suicidi_eta_sesso", "hlth_cd_aro", "Suicidi (ICD-10 X60-X84, Y87.0), numero, per età e sesso, Italia")
    pop = _es("demo_pjangroup", since="2015", geo="IT", sex=["T", "M", "F"], age=["Y15-19", "Y20-24"], unit="NR")
    pop = pop.groupby(["sex", "time"], as_index=False)["valore"].sum().rename(columns={"valore": "pop_15_24"})
    s = d[d["age"] == "Y15-24"][["sex", "time", "valore"]].rename(columns={"valore": "suicidi_15_24"})
    t = s.merge(pop, on=["sex", "time"])
    t["tasso_100mila"] = (t["suicidi_15_24"] / t["pop_15_24"] * 1e5).round(2)
    salva(t, "06g_suicidi_15_24_tasso", "Stima GovernAI su Eurostat hlth_cd_aro e demo_pjangroup", d.attrs.get("url", ""),
          "Tasso grezzo di suicidio 15-24 anni per 100.000, per sesso (popolazione al 1° gennaio)", area=AREA)
    d2 = _es("hlth_cd_asdr2", since="2015", geo=GEO5, icd10="X60-X84_Y870", unit="RT")
    _salva_es(d2, "06g_suicidi_standardizzati_ue", "hlth_cd_asdr2", "Tasso standardizzato di suicidio per 100.000, per sesso e classe d'età (TOTAL, <65, 65+)")
    return t


def salute_mentale_ehis() -> None:
    d = _es("hlth_ehis_mh1e", geo=GEO, hlth_pb="DPR", unit="PC", sex=["T", "M", "F"],
            age=["TOTAL", "Y15-24", "Y15-29", "Y25-64", "Y_GE65"])
    _salva_es(d, "06g_depressione_istruzione", "hlth_ehis_mh1e", "% con sintomi depressivi in atto (PHQ-8), per titolo di studio, EHIS 2014 e 2019")
    try:
        d = _es("hlth_ehis_mh1i", geo=GEO, hlth_pb="DPR", unit="PC", sex="T", age=["TOTAL", "Y15-29", "Y_GE65"])
        _salva_es(d, "06g_depressione_reddito", "hlth_ehis_mh1i", "% con sintomi depressivi in atto per quinto di reddito, EHIS")
    except Exception as e:  # noqa: BLE001
        print("attenzione: hlth_ehis_mh1i non disponibile:", e)
    d = _es("hlth_rs_spec", since="2015", geo=["IT", "DE", "FR", "ES", "NL", "SE", "AT", "BE"], med_spec="PSY", unit="P_HTHAB")
    _salva_es(d, "06g_psichiatri_ue", "hlth_rs_spec", "Psichiatri per 100.000 abitanti (serie storica, ultimo anno 2021; nessuna media UE)")
    try:
        d = _es("hlth_ehis_al3i", geo=GEO, unit="PC", sex="T", age=["TOTAL", "Y15-29"])
        _salva_es(d, "06g_alcol_episodi_reddito", "hlth_ehis_al3i", "Frequenza di episodi di forte consumo di alcol per quinto di reddito, EHIS")
    except Exception as e:  # noqa: BLE001
        print("attenzione: hlth_ehis_al3i non disponibile:", e)


def non_autosufficienza_ehis() -> pd.DataFrame:
    d = _es("hlth_ehis_tadlhi", geo=GEO5, unit="PC", lev_diff="SEV", age=["Y_GE65", "Y_GE75"])
    _salva_es(d, "06g_anziani_aiuto_reddito", "hlth_ehis_tadlhi",
              "Persone con difficoltà gravi nelle attività di cura personale o domestiche: aiuto sufficiente (ENO), "
              "carenza di aiuto (LACK), nessun bisogno (NND), per quinto di reddito. EHIS 2014 e 2019")
    d2 = _es("hlth_ehis_ic1e", geo=GEO, unit="PC", isced11="TOTAL", sex=["T", "M", "F"], age=["TOTAL", "Y45-64", "Y_GE65"])
    _salva_es(d2, "06g_cure_informali", "hlth_ehis_ic1e", "% che presta cure informali almeno una volta a settimana (PROV), parenti (PROV_R) o no (PROV_NR)")
    return d


# --- 2. Cifre trascritte ---------------------------------------------------------------------------------------
# (tema, indicatore, valore, unità, anno, gruppo, fonte con pagina, chiave URL, verifica)
CIFRE = [
    # Salute mentale: pronto soccorso
    ("salute mentale", "Accessi in PS per disturbi psichici, 0-17 anni", 74806, "accessi", 2024, "0-17", "Ministero salute, Rapporto salute mentale 2024, tab. 12.6.1, p. 160 (EMUR)", "SISM24", "V"),
    ("salute mentale", "Accessi in PS per disturbi psichici, 0-17 anni", 64319, "accessi", 2023, "0-17", "Rapporto salute mentale 2023, tab. 12.6.1, p. 163", "SISM23", "V"),
    ("salute mentale", "Accessi in PS per disturbi psichici, 0-17 anni", 62174, "accessi", 2022, "0-17", "Rapporto salute mentale 2022, tab. 12.6.1, p. 161", "SISM22", "V"),
    ("salute mentale", "Accessi in PS per disturbi psichici, 18-24 anni", 66120, "accessi", 2024, "18-24", "Rapporto salute mentale 2024, tab. 12.6.1, p. 160", "SISM24", "V"),
    ("salute mentale", "Accessi in PS per disturbi psichici, 18-24 anni", 58170, "accessi", 2023, "18-24", "Rapporto salute mentale 2023, tab. 12.6.1", "SISM23", "V"),
    ("salute mentale", "Accessi in PS per disturbi psichici, 18-24 anni", 56127, "accessi", 2022, "18-24", "Rapporto salute mentale 2022, tab. 12.6.1", "SISM22", "V"),
    ("salute mentale", "Accessi in PS per disturbi psichici, tutte le età", 636113, "accessi", 2024, "totale", "Rapporto salute mentale 2024, p. 159 (3,3% di tutti gli accessi)", "SISM24", "V"),
    ("salute mentale", "Accessi in PS per disturbi psichici, tutte le età", 547477, "accessi", 2022, "totale", "Rapporto salute mentale 2022, sintesi", "SISM22", "V"),
    # Salute mentale: personale e spesa
    ("salute mentale", "Personale dei DSM (pubblico)", 33142, "unità", 2024, "totale", "Rapporto salute mentale 2024, p. 9", "SISM24", "V"),
    ("salute mentale", "Psicologi nelle unità psichiatriche pubbliche", 2319, "persone", 2023, "DSM", "Rapporto salute mentale 2024, tab. 6.1, p. 40 (Conto annuale)", "SISM24", "V"),
    ("salute mentale", "Psicologi DSM, pubblici e convenzionati", 2915, "persone", 2023, "DSM", "Rapporto salute mentale 2024, tab. 6.1, p. 40", "SISM24", "V"),
    ("salute mentale", "Psicologi dipendenti del SSN (tutti i servizi), stima", 5000, "persone", 2024, "SSN", "CNOP, dichiarazioni riportate da Quotidiano Sanità", "https://www.quotidianosanita.it/?p=136200", "S"),
    ("salute mentale", "Psicologi iscritti all'albo", 141776, "persone", 2025, "totale", "ISTAT, infografica Giornata salute mentale 10/10/2025", "https://www.istat.it/wp-content/uploads/2025/10/Giornata-Salute-Mentale-10-ottobre-2.pdf", "V"),
    ("salute mentale", "Costo territoriale dell'assistenza psichiatrica", 3572.4, "mln €", 2024, "totale", "Rapporto salute mentale 2024, p. 9", "SISM24", "V"),
    ("salute mentale", "Costo dell'assistenza psichiatrica per residente adulto", 75.2, "€", 2024, "adulti", "Rapporto salute mentale 2024, p. 9", "SISM24", "V"),
    ("salute mentale", "Quota della spesa psichiatrica sul FSN (3,76 mld su circa 134)", 2.8, "%", 2024, "totale", "Calcolo GovernAI su Rapporto salute mentale 2024", "SISM24", "C"),
    ("salute mentale", "Posti letto di neuropsichiatria infantile", 403, "posti", 2021, "0-17", "Camera, Doc. XVII-bis n. 7 (Commissione infanzia, 3/12/2025), pp. 7-8, dati ISS; fabbisogno minimo 7 per 100.000 minori", "INFANZIA", "V"),
    # Salute mentale: indice BES
    ("salute mentale", "Indice di salute mentale SF36, ragazze 14-19", 68.5, "punteggio 0-100", 2024, "F 14-19", "ISTAT, Rapporto BES 2025, cap. 1, p. 6", "BES25", "V"),
    ("salute mentale", "Indice di salute mentale SF36, ragazze 14-19", 70.8, "punteggio 0-100", 2023, "F 14-19", "ISTAT, Rapporto BES 2025, cap. 1, p. 1", "BES25", "V"),
    ("salute mentale", "Indice di salute mentale SF36, ragazzi 14-19", 74.9, "punteggio 0-100", 2024, "M 14-19", "ISTAT, Rapporto BES 2025, cap. 1, p. 6", "BES25", "V"),
    ("salute mentale", "Indice di salute mentale SF36, donne 20-24", 65.6, "punteggio 0-100", 2024, "F 20-24", "ISTAT, Rapporto BES 2025, cap. 1, p. 6", "BES25", "V"),
    ("salute mentale", "Indice di salute mentale SF36, uomini 20-24", 71.4, "punteggio 0-100", 2024, "M 20-24", "ISTAT, Rapporto BES 2025, cap. 1, p. 6", "BES25", "V"),
    ("salute mentale", "Indice di salute mentale SF36, valore minimo per gruppo (donne poco istruite del Mezzogiorno)", 63.5, "punteggio 0-100", 2025, "F, bassa istruzione, Mezzogiorno", "ISTAT, Rapporto BES 2026, cap. 1, p. 37", "BES26", "V"),
    ("salute mentale", "Suicidi 15-34 anni sul totale dei suicidi", 13.6, "%", 2022, "15-34", "ISTAT, infografica Giornata salute mentale 10/10/2025 (3.874 suicidi)", "ISTAT_SM", "V"),
    ("salute mentale", "Suicidi con disturbo depressivo diagnosticato tra i giovani", 48.5, "%", 2022, "giovani", "ISTAT, infografica Giornata salute mentale 10/10/2025", "ISTAT_SM", "V"),
    # Bonus psicologo
    ("bonus psicologo", "Fondi", 25, "mln €", 2022, "totale", "INPS, XXII Rapporto annuale, par. 4.7, p. 385", "INPS_RA22", "V"),
    ("bonus psicologo", "Domande", 395000, "domande", 2022, "totale", "INPS, XXII Rapporto annuale, pp. 385-387", "INPS_RA22", "V"),
    ("bonus psicologo", "Domande finanziate", 41600, "domande", 2022, "totale", "INPS, XXII Rapporto annuale, pp. 385-387 (10,5%)", "INPS_RA22", "V"),
    ("bonus psicologo", "ISEE dell'ultima domanda accolta, Sardegna", 1574.62, "€", 2022, "Sardegna (accolte 6,58%)", "INPS, XXII Rapporto annuale, tab. 4.12, p. 388", "INPS_RA22", "V"),
    ("bonus psicologo", "ISEE dell'ultima domanda accolta, Campania", 1909.64, "€", 2022, "Campania", "INPS, XXII Rapporto annuale, tab. 4.12, p. 388", "INPS_RA22", "V"),
    ("bonus psicologo", "ISEE dell'ultima domanda accolta, Lazio", 1931.50, "€", 2022, "Lazio", "INPS, XXII Rapporto annuale, tab. 4.12, p. 388", "INPS_RA22", "V"),
    ("bonus psicologo", "ISEE dell'ultima domanda accolta, Bolzano", 14871.28, "€", 2022, "Bolzano (accolte 38,01%)", "INPS, XXII Rapporto annuale, tab. 4.12, p. 388", "INPS_RA22", "V"),
    ("bonus psicologo", "ISEE medio degli accolti, Sud", 962, "€", 2022, "Sud (Nord circa 2.442)", "INPS, XXII Rapporto annuale, tab. 4.12", "INPS_RA22", "V"),
    ("bonus psicologo", "Fondi (bando 2024)", 10, "mln €", 2023, "totale", "DM salute-MEF 10/7/2025, premesse", "DM_BONUS", "V"),
    ("bonus psicologo", "Domande (bando 2024)", 400505, "domande", 2024, "totale", "INPS, messaggio n. 2133 del 5/6/2024", "INPS_MSG2133", "V"),
    ("bonus psicologo", "Domande accolte (bando 2024, prima dello scorrimento)", 3325, "domande", 2024, "totale", "Lanalista (stampa); INPS non pubblica gli accolti", "https://www.lanalista.it/bonus-psicologo-centinaia-di-migliaia-di-domande-per-una-frazione-ridotta-di-beneficiari/", "S"),
    ("bonus psicologo", "Fondi (bando 2025, fondi 2024 e 2025)", 21.5, "mln €", 2025, "totale", "Risposta del Governo all'interrogazione 5-04816, Comm. XII Camera, 16/12/2025, p. 97", "CAMERA_BONUS", "V"),
    ("bonus psicologo", "Beneficiari massimi teorici (bando 2025)", 14333, "persone", 2025, "totale", "stessa risposta, p. 97", "CAMERA_BONUS", "V"),
    ("bonus psicologo", "Domande (bando 2025)", 360000, "domande", 2025, "totale", "dichiarazione dell'interrogante, stesso bollettino p. 1", "CAMERA_BONUS", "S"),
    ("bonus psicologo", "Fondi a regime dal 2028", 8, "mln €/anno", 2028, "totale", "L. 207/2024, art. 1 c. 344, citata nel DM 10/7/2025", "DM_BONUS", "V"),
    # Dipendenze
    ("dipendenze", "Utenti SerD per droghe illegali", 131328, "persone", 2025, "totale", "DPA, Relazione al Parlamento 2026, cap. 3, p. PDF 51", "DPA26", "V"),
    ("dipendenze", "Utenti SerD per 100.000 abitanti", 223, "per 100.000", 2025, "Italia", "DPA, Relazione 2026, p. PDF 51", "DPA26", "V"),
    ("dipendenze", "Utenti SerD per 100.000 abitanti", 257, "per 100.000", 2025, "Centro", "DPA, Relazione 2026, tav. 3.V", "DPA26", "V"),
    ("dipendenze", "Utenti SerD per 100.000 abitanti", 230, "per 100.000", 2025, "Nord-ovest", "DPA, Relazione 2026, tav. 3.V", "DPA26", "V"),
    ("dipendenze", "Utenti SerD per 100.000 abitanti", 228, "per 100.000", 2025, "Nord-est", "DPA, Relazione 2026, tav. 3.V", "DPA26", "V"),
    ("dipendenze", "Utenti SerD per 100.000 abitanti", 196, "per 100.000", 2025, "Sud", "DPA, Relazione 2026, tav. 3.V", "DPA26", "V"),
    ("dipendenze", "Utenti SerD per 100.000 abitanti", 189, "per 100.000", 2025, "Isole", "DPA, Relazione 2026, tav. 3.V", "DPA26", "V"),
    ("dipendenze", "Età media degli utenti SerD", 43, "anni", 2025, "totale (65% con 40 anni e più)", "DPA, Relazione 2026, p. PDF 52", "DPA26", "V"),
    ("dipendenze", "Servizi per le dipendenze", 587, "servizi", 2025, "totale (1,4 per 100.000 residenti 15-74)", "DPA, Relazione 2026, p. PDF 39 (SIND)", "DPA26", "V"),
    ("dipendenze", "Personale dei servizi pubblici per le dipendenze", 6198, "addetti", 2024, "totale", "DPA, Relazione 2026, p. PDF 39 (Conto annuale RGS)", "DPA26", "V"),
    ("dipendenze", "Utenti per operatore SerD", 23, "utenti", 2025, "media (sopra 30 in FVG, Umbria, Basilicata)", "DPA, Relazione 2026, pp. PDF 39-40", "DPA26", "V"),
    ("dipendenze", "Decessi per overdose", 249, "decessi", 2025, "totale (Centro 9,4, Sud 2,6 per milione 15-74)", "DPA, Relazione 2026, cap. 4, p. PDF 64", "DPA26", "V"),
    ("dipendenze", "Accessi in PS droga-correlati", 9641, "accessi", 2025, "totale", "DPA, Relazione 2026, p. PDF 9", "DPA26", "V"),
    ("dipendenze", "Fondo per le dipendenze patologiche", 94, "mln €/anno", 2025, "totale (34,25% ai piani sul gioco)", "L. 207/2024, art. 1 cc. 367-374; CSR atto 118/2025", "CSR118", "V"),
    ("dipendenze", "Alcoldipendenti in carico ai servizi", 64856, "persone", 2023, "totale", "Ministro della salute, Relazione al Parlamento alcol (anno 2024), p. PDF 6", "ALC24", "V"),
    ("dipendenze", "Consumatori di alcol a rischio (11 anni e più)", 8000000, "persone", 2023, "totale (M 21,2%, F 9,2%)", "Relazione alcol (anno 2024), p. PDF 6", "ALC24", "V"),
    ("dipendenze", "Consumatori dannosi di alcol (15 anni e più)", 730000, "persone", 2024, "totale", "ISS SISMA, nota 16/4/2026, p. 1", "ISS_DANNOSI", "V"),
    ("dipendenze", "Consumatori dannosi in carico ai servizi", 8.3, "%", 2024, "totale", "ISS SISMA, nota 16/4/2026, p. 1", "ISS_DANNOSI", "V"),
    ("dipendenze", "Accessi in PS con diagnosi alcol-attribuibile", 40277, "accessi", 2023, "totale", "Relazione alcol (anno 2024), p. PDF 8", "ALC24", "V"),
    ("dipendenze", "Morti per cause totalmente alcol-attribuibili", 1348, "decessi", 2021, "totale", "Relazione alcol (anno 2024), p. PDF 9", "ALC24", "V"),
    ("gioco", "Raccolta del gioco pubblico", 157391.87, "mln €", 2024, "totale", "ADM, Libro Blu 2024, Appendice, tab. A.55, p. PDF 73", "LB24", "V"),
    ("gioco", "Spesa dei giocatori (raccolta meno vincite)", 21548.41, "mln €", 2024, "totale", "ADM, Libro Blu 2024, tab. A.55", "LB24", "V"),
    ("gioco", "Entrate erariali dal gioco", 11557.10, "mln €", 2024, "totale", "ADM, Libro Blu 2024, tab. A.55", "LB24", "V"),
    ("gioco", "Quota online della raccolta", 58.5, "%", 2024, "totale", "ADM, Libro Blu 2024, tab. A.86", "LB24", "V"),
    ("gioco", "Spesa nel gioco fisico, Lombardia", 3192, "mln €", 2024, "Lombardia", "ADM, Libro Blu 2024, tab. A.87, p. PDF 101", "LB24", "V"),
    ("gioco", "Spesa nel gioco fisico, Campania", 1739, "mln €", 2024, "Campania", "ADM, Libro Blu 2024, tab. A.87", "LB24", "V"),
    ("gioco", "Spesa nel gioco fisico, Lazio", 1610, "mln €", 2024, "Lazio", "ADM, Libro Blu 2024, tab. A.87", "LB24", "V"),
    ("gioco", "Spesa nel gioco fisico, Sicilia", 1152, "mln €", 2024, "Sicilia", "ADM, Libro Blu 2024, tab. A.87", "LB24", "V"),
    ("gioco", "Spesa nel gioco fisico, Puglia", 1133, "mln €", 2024, "Puglia", "ADM, Libro Blu 2024, tab. A.87", "LB24", "V"),
    ("gioco", "Conti di gioco online attivi, Campania", 3340000, "conti", 2024, "Campania (Lombardia 2,59 mln)", "ADM, Libro Blu 2024, tab. A.99, p. PDF 112", "LB24", "V"),
    ("gioco", "Raccolta pro capite, Campania", 3862, "€/abitante", 2025, "Campania (media 2.792; Trentino-AA 1.786)", "Osservatorio CPI, 19/6/2026, su dati ADM", "OCPI", "S"),
    ("gioco", "Giocatori problematici adulti", 1500000, "persone", 2018, "totale (più 1,4 mln a rischio moderato)", "Indagine ISS-ADM 2017-18, via Quotidiano Sanità", "QS_GIOCO", "S"),
    # Non autosufficienza
    ("non autosufficienza", "Over 65 con gravi difficoltà ADL", 1437000, "persone", 2019, "Italia (10,6%)", "ISTAT, Condizioni di salute della popolazione anziana 2019, p. 7", "ISTAT_ANZ", "V"),
    ("non autosufficienza", "Con gravi difficoltà ADL: senza ausili o assistenza adeguati", 65.8, "%", 2019, "totale", "ISTAT, report anziani 2019, p. 9", "ISTAT_ANZ", "V"),
    ("non autosufficienza", "Con gravi difficoltà ADL: senza aiuto adeguato, reddito basso", 77.2, "%", 2019, "quinto più povero", "ISTAT, report anziani 2019, p. 9", "ISTAT_ANZ", "V"),
    ("non autosufficienza", "Con gravi difficoltà ADL: senza aiuto adeguato, reddito alto", 61.7, "%", 2019, "quinto più ricco", "ISTAT, report anziani 2019, p. 9", "ISTAT_ANZ", "V"),
    ("non autosufficienza", "Con gravi difficoltà ADL: senza aiuto adeguato, Sud e Isole", 74.1, "%", 2019, "Sud e Isole (Nord 56,2)", "ISTAT, report anziani 2019, p. 9", "ISTAT_ANZ", "V"),
    ("non autosufficienza", "Con gravi difficoltà ADL: aiuto a pagamento, quinto più povero", 24.3, "%", 2019, "quinto più povero", "ISTAT, report anziani 2019, p. 8, fig. 6", "ISTAT_ANZ", "V"),
    ("non autosufficienza", "Con gravi difficoltà ADL: aiuto a pagamento, quinto più ricco", 48.0, "%", 2019, "quinto più ricco", "ISTAT, report anziani 2019, p. 8, fig. 6", "ISTAT_ANZ", "V"),
    ("non autosufficienza", "Over 75 senza aiuto adeguato", 1300000, "persone", 2019, "over 75 (18,8%)", "ISTAT, Rapporto per la Commissione anziani, p. 6", "ISTAT_COMM", "V"),
    ("non autosufficienza", "Over 75 soli senza aiuto adeguato, quinto più povero", 92620, "persone", 2019, "soli, I quinto", "ISTAT, Rapporto per la Commissione anziani, fig. 3", "ISTAT_COMM", "V"),
    ("non autosufficienza", "Over 65 non autosufficienti stimati", 4030000, "persone", 2023, "Italia (28,4%)", "CERGAS, Rapporto OASI 2025, tab. 5.1", "OASI25", "V"),
    ("non autosufficienza", "Posti letto nei presidi residenziali", 425780, "posti", 2024, "Italia (7,2 per 1.000 residenti)", "ISTAT, Presidi residenziali al 1/1/2024, pp. 1-3", "ISTAT_PRESIDI", "V"),
    ("non autosufficienza", "Posti per anziani non autosufficienti ogni 1.000 anziani, Sud", 6, "per 1.000", 2024, "Sud (Nord-est 32)", "ISTAT, Presidi residenziali, p. 5", "ISTAT_PRESIDI", "V"),
    ("non autosufficienza", "Ore ADI totali", 17226138, "ore", 2023, "Italia", "OASI 2025, tab. 5.3, su Annuario SSN", "OASI25", "V"),
    ("non autosufficienza", "Over 65 in ADI (perimetro PNRR)", 10.9, "%", 2024, "Italia", "Agenas via Quotidiano Sanità", "https://www.quotidianosanita.it/?p=146355", "S"),
    ("non autosufficienza", "Lavoratori domestici con contributi", 804464, "persone", 2025, "Italia", "INPS, Osservatorio lavoratori domestici, 18/6/2026", "INPS_DOM", "V"),
    ("non autosufficienza", "Quota badanti sui lavoratori domestici", 51.3, "%", 2025, "Italia", "INPS, Osservatorio lavoratori domestici", "INPS_DOM", "V"),
    ("non autosufficienza", "Badanti regolari (stima)", 412700, "persone", 2025, "Italia", "Calcolo GovernAI: 51,3% di 804.464", "INPS_DOM", "C"),
    ("non autosufficienza", "Retribuzione media annua dei lavoratori domestici, donne", 8100, "€", 2025, "donne", "INPS, Osservatorio lavoratori domestici", "INPS_DOM", "V"),
    ("non autosufficienza", "Tasso di irregolarità, altri servizi alle persone (incl. domestico)", 40.5, "%", 2023, "Italia", "ISTAT, Economia non osservata 2023", "ISTAT_ENO", "V"),
    ("non autosufficienza", "Costo annuo per la famiglia di una badante convivente", 18000, "€", 2026, "Italia", "DOMINA (stampa), non verificato", "https://www.osservatoriolavorodomestico.it", "S"),
    ("non autosufficienza", "Caregiver di 18 anni e più", 12300000, "persone", 2024, "Italia (24,9%)", "ISTAT, Aiuti dati e ricevuti, luglio 2026, pp. 7-8", "ISTAT_AIUTI", "V"),
    ("non autosufficienza", "Caregiver di conviventi con problemi di salute", 4400000, "persone", 2024, "Italia (11,0%)", "ISTAT, Aiuti dati e ricevuti, pp. 7-8", "ISTAT_AIUTI", "V"),
    ("non autosufficienza", "Caregiver con 20 ore o più a settimana", 4000000, "persone", 2024, "Italia (31,9%; donne di conviventi 33,1%)", "ISTAT, Aiuti dati e ricevuti, pp. 7-8", "ISTAT_AIUTI", "V"),
    ("non autosufficienza", "Stanziamento per il DDL caregiver dal 2027", 207, "mln €/anno", 2027, "Italia", "L. 199/2025, art. 1 c. 227, in Dossier Camera AS0489a", "CAMERA_CAREGIVER", "V"),
    ("non autosufficienza", "Indennità di accompagnamento vigenti", 2361982, "prestazioni", 2024, "Italia", "INPS, Analisi pensioni di invalidità civile, p. 1", "INPS_INV", "V"),
    ("non autosufficienza", "Nuove indennità di accompagnamento", 436000, "prestazioni", 2023, "Italia (età media d'ingresso donne 80,4)", "INPS, Analisi indennità di accompagnamento, pp. 2-3", "INPS_ACC", "V"),
    ("non autosufficienza", "Importo mensile dell'indennità di accompagnamento", 551.53, "€", 2026, "Italia", "INPS, scheda informativa", "INPS_ACC_IMP", "V"),
    ("non autosufficienza", "Spesa per indennità agli over 65", 0.53, "% PIL", 2024, "Italia", "RGS, in OASI 2025, tab. 5.10", "OASI25", "V"),
    ("non autosufficienza", "Spesa pubblica LTC, tutte le età", 1.7, "% PIL", 2025, "Italia", "RGS, Rapporto n. 27 (2026), sintesi, pp. 14-16", "RGS27", "V"),
    ("non autosufficienza", "Prestazione universale: domande", 7000, "domande", 2026, "Italia (accolte 61%)", "PMI.it (stampa), monitoraggio luglio 2026", "https://www.pmi.it", "S"),
    # Confronto UE LTC (Ageing Report 2024, tab. II.1.114-117, p. 239)
    ("LTC UE", "Spesa pubblica LTC, Italia (di cui in denaro 0,9)", 1.6, "% PIL", 2022, "IT", "Commissione europea, 2024 Ageing Report, tab. II.1.114-117, p. 239", "AGEING24", "V"),
    ("LTC UE", "Spesa pubblica LTC, Germania (in denaro 0,7)", 1.9, "% PIL", 2022, "DE", "2024 Ageing Report, p. 239", "AGEING24", "V"),
    ("LTC UE", "Spesa pubblica LTC, Francia (in denaro 0,1)", 1.9, "% PIL", 2022, "FR", "2024 Ageing Report, p. 239", "AGEING24", "V"),
    ("LTC UE", "Spesa pubblica LTC, Paesi Bassi", 3.8, "% PIL", 2022, "NL", "2024 Ageing Report, p. 239", "AGEING24", "V"),
    ("LTC UE", "Spesa pubblica LTC, UE (in denaro 0,4)", 1.7, "% PIL", 2022, "UE", "2024 Ageing Report, p. 239", "AGEING24", "V"),
    ("LTC UE", "Beneficiari assicurazione pubblica non autosufficienza, Germania", 6011267, "persone", 2025, "DE (86% a domicilio)", "BMG, Zahlen und Fakten Pflegeversicherung, luglio 2026", "BMG26", "V"),
    ("LTC UE", "Beneficiari APA, Francia", 1392700, "persone", 2024, "FR (832.100 a domicilio)", "DREES, Panorama 2026", "DREES26", "V"),
    # Detenuti
    ("carcere", "Detenuti tossicodipendenti presenti", 20767, "persone", 2025, "Italia (33% di 63.499)", "DPA, Relazione 2026, p. PDF 54", "DPA26", "V"),
    ("carcere", "Ingressi in carcere di tossicodipendenti", 17308, "persone", 2025, "Italia (41% degli ingressi)", "DPA, Relazione 2026, p. PDF 55", "DPA26", "V"),
    ("carcere", "Detenuti seguiti dai SerD", 32823, "persone", 2025, "Italia", "DPA, Relazione 2026, p. PDF 55", "DPA26", "V"),
    ("carcere", "Detenuti con diagnosi psichiatrica grave (istituti visitati)", 9.5, "%", 2025, "istituti visitati da Antigone", "Antigone, XXII rapporto, via Avvenire 22/5/2026", "AVVENIRE_ANTIGONE", "S"),
    ("carcere", "Detenuti che assumono sedativi o ipnotici", 46.5, "%", 2025, "istituti visitati", "Antigone, XXII rapporto, via Avvenire", "AVVENIRE_ANTIGONE", "S"),
    ("carcere", "Ore settimanali di psichiatra ogni 100 detenuti", 7, "ore", 2025, "istituti visitati (psicologo 16)", "Antigone, XXII rapporto, via Avvenire", "AVVENIRE_ANTIGONE", "S"),
    ("carcere", "Posti nelle REMS", 709, "posti", 2026, "Italia (31 REMS)", "Antigone, via Avvenire", "AVVENIRE_ANTIGONE", "S"),
    ("carcere", "Persone in lista d'attesa per le REMS", 872, "persone", 2026, "Italia", "Antigone, via Avvenire", "AVVENIRE_ANTIGONE", "S"),
    ("carcere", "Detenuti con almeno un disturbo psichiatrico (studio su 6 regioni)", 40, "%", 2014, "15.751 detenuti", "ARS Toscana, via Quotidiano Sanità", "QS_ARS", "S"),
    ("carcere", "Quota FSN per la medicina penitenziaria", 165.4, "mln €", 2025, "Italia (ferma in valore nominale dal 2018)", "Intesa CSR 267/2025, in DRS Regione Siciliana 1021/2026", "DRS_SICILIA", "V"),
    ("carcere", "Spesa sanitaria penitenziaria per detenuto", 2600, "€/anno", 2025, "Italia", "Calcolo GovernAI: 165,4 mln / 63.499", "DRS_SICILIA", "C"),
    # Senza dimora
    ("senza dimora", "Persone senza dimora che dichiarano problemi di salute", 54.2, "%", 2026, "14 comuni metropolitani", "ISTAT, Focus Le persone senza dimora, novembre 2026", "ISTAT_PSD", "V"),
    ("senza dimora", "Con disturbi mentali o disagio psicologico", 9.0, "%", 2026, "14 comuni metropolitani", "ISTAT, Focus senza dimora", "ISTAT_PSD", "V"),
    ("senza dimora", "Con tessera sanitaria (pieno accesso al SSN)", 51.6, "%", 2026, "nati all'estero 40,6", "ISTAT, Focus senza dimora", "ISTAT_PSD", "V"),
    ("senza dimora", "Senza tessera né codice STP/ENI", 25.9, "%", 2026, "totale", "ISTAT, Focus senza dimora", "ISTAT_PSD", "V"),
    ("senza dimora", "Causa della condizione: alcol, droghe o gioco", 21.9, "%", 2026, "totale", "ISTAT, Focus senza dimora", "ISTAT_PSD", "V"),
    ("senza dimora", "Persone senza dimora morte in strada", 414, "decessi", 2025, "Italia (età media 46,3 anni)", "fio.PSD, La strage invisibile 2025", "FIOPSD", "S"),
    ("senza dimora", "Fondo della legge 176/2024 sul medico di base", 1, "mln €/anno", 2025, "Italia (2025 e 2026, sperimentale)", "Legge 18/11/2024 n. 176", "L176", "V"),
]

# Annuario statistico SSN 2023 (Ministero della salute), pp. 29-31 (ADI) e p. 127 (posti residenziali anziani)
REGIONI = ["Piemonte", "Valle d'Aosta", "Lombardia", "PA Bolzano", "PA Trento", "Veneto", "Friuli Venezia Giulia",
           "Liguria", "Emilia-Romagna", "Toscana", "Umbria", "Marche", "Lazio", "Abruzzo", "Molise", "Campania",
           "Puglia", "Basilicata", "Calabria", "Sicilia", "Sardegna", "Italia"]
ADI_ANZIANI_1000 = [52.4, 73.5, 75.7, 86.6, 142.6, 106.7, 159.4, 70.9, 131.3, 142.5, 55.6, 89.3, 124.5, 85.8, 188.5,
                    67.1, 41.4, 110.3, 39.9, 60.2, 33.7, 86.9]
ADI_ORE_CASO_ANZIANO = [6, 21, 10, 7, 7, 5, 7, 13, 18, 6, 15, 9, 16, 35, 11, 21, 24, 20, 33, 25, 48, 14]
ADI_ORE_INF_ANZIANO = [5, 20, 7, 7, 7, 4, 6, 9, 11, 5, 10, 8, 8, 25, 6, 12, 10, 15, 28, 14, 37, 9]
POSTI_RES_1000 = [30.1, 10.1, 25.8, 42.5, 35.8, 28.0, 24.6, 16.1, 15.1, 15.8, 9.6, 17.1, 4.9, 5.4, 4.3, 1.8, 6.2,
                  1.7, 5.8, 1.2, 2.7, 15.0]


def cifre_trascritte() -> pd.DataFrame:
    righe = []
    for tema, ind, val, uni, anno, gr, fonte, chiave, ver in CIFRE:
        righe.append({"tema": tema, "indicatore": ind, "valore": val, "unita": uni, "anno": anno, "gruppo": gr,
                      "fonte": fonte, "url": U.get(chiave, chiave), "verifica": ver})
    df = pd.DataFrame(righe)
    salva(df, "06g_cifre_trascritte", "Trascrizione GovernAI da PDF e pagine ufficiali (vedi colonna fonte)", "vari",
          "verifica: V = letta sul documento primario; S = fonte secondaria non verificata; C = calcolo GovernAI", area=AREA)
    return df


def regioni_adi_residenze() -> pd.DataFrame:
    df = pd.DataFrame({"regione": REGIONI, "anziani_adi_per_1000_over65": ADI_ANZIANI_1000,
                       "ore_adi_per_caso_anziano": ADI_ORE_CASO_ANZIANO, "ore_infermiere_per_caso_anziano": ADI_ORE_INF_ANZIANO,
                       "posti_residenziali_ssn_per_1000_over65": POSTI_RES_1000})
    # Stima: ore di ADI l'anno per ogni residente di 65 anni e più = casi per 1.000 × ore per caso / 1.000
    df["ore_adi_per_over65_residente"] = (df["anziani_adi_per_1000_over65"] * df["ore_adi_per_caso_anziano"] / 1000).round(2)
    salva(df, "06g_adi_residenze_regioni", "Ministero della salute, Annuario statistico del SSN 2023, pp. 29-31 e 127",
          U["ANNUARIO23"], "Ultima colonna stima GovernAI (casi × ore). Copia letta via Wayback: " + U["ANNUARIO23_WB"], area=AREA)
    return df


def scarica_pdf() -> None:
    for nome, chiave in PDF:
        try:
            p = scarica(U[chiave], nome)
            print(f"  scaricato {p.name} ({p.stat().st_size // 1024} kB)")
        except Exception as e:  # noqa: BLE001
            print(f"  non scaricato {nome}: {e.__class__.__name__}")


def main() -> int:
    print("Eurostat: suicidi")
    t = suicidi()
    print(t[t["time"] == t["time"].max()].to_string(index=False))
    print("Eurostat: salute mentale, psichiatri, alcol")
    salute_mentale_ehis()
    print("Eurostat: anziani senza aiuto per reddito")
    d = non_autosufficienza_ehis()
    v = d[(d["geo"] == "IT") & (d["age"] == "Y_GE65") & (d["assist"] == "LACK") & (d["time"] == "2019")]
    print(v[["quant_inc", "valore"]].to_string(index=False))
    print("Cifre trascritte")
    c = cifre_trascritte()
    print(f"  {len(c)} righe; verificate {sum(c.verifica == 'V')}, secondarie {sum(c.verifica == 'S')}, calcoli {sum(c.verifica == 'C')}")
    r = regioni_adi_residenze()
    print(r.sort_values("ore_adi_per_over65_residente").to_string(index=False))
    if "--no-pdf" not in sys.argv:
        print("Download PDF in dati/raw")
        scarica_pdf()
    return 0


if __name__ == "__main__":
    sys.exit(main())
