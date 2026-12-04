"""Area 09 (Pubblica amministrazione): una PA più equa, chi sei conta. Come cambia il rapporto con gli uffici pubblici
per stranieri, persone con disabilità, anziani, persone con bassa istruzione, donne (dirigenza), giovani (concorsi),
persone senza dimora e persone detenute.

Metodo. Tre blocchi.
1. Serie scaricate in automatico:
   - Eurostat isoc_ciegi_ac: uso dei servizi pubblici online (interazione, sito o app, certificati, prestazioni,
     prenotazioni) per età, titolo di studio, Paese di nascita e cittadinanza;
   - Eurostat isoc_sk_dskl_i21: competenze digitali almeno di base per età e titolo di studio;
   - Eurostat lfsa_egan2: occupati nella pubblica amministrazione in senso stretto (NACE O) per età;
   - EIGE wmid_natadmin: donne ai livelli 1 e 2 dell'amministrazione dei ministeri (download CSV dal portale EIGE).
2. PDF ufficiali salvati in dati/raw/09j_* (se il sito li concede), da cui sono trascritte le cifre.
3. Tabelle trascritte a mano (09j_cifre_trascritte): ogni riga ha fonte, URL e tipo di fonte (primaria, secondaria,
   stampa). Le cifre sono copiate senza modifiche; le elaborazioni sono in 09j_stime_gruppi e sono etichettate [Stima].
   Le cifre AgID sono lette da pagine di notizie AgID (il sito rifiuta lo scarico automatico): vanno ricontrollate a vista.

Esecuzione: python 09j_pa_gruppi.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive dati/serie/09j_*.csv e le registra in _registro_09j.csv.
Limiti: i tempi reali delle Questure, le domande di cittadinanza pendenti, le deleghe SPID e i dinieghi di residenza
non sono pubblicati da nessuno: nelle tabelle compaiono come «non pubblicato». L'indagine Eurostat sull'uso delle ICT
copre 16-74 anni (fino a 89 per alcune voci) e persone residenti in famiglia: non vede chi vive in istituto, in
carcere o in strada, né chi non parla italiano abbastanza per rispondere.
"""
from __future__ import annotations

import io
import sys
import zipfile

import pandas as pd
import requests

from fonti import HEADERS, RAW, SERIE, eurostat, salva, scarica

AREA = "09j"
GEO5 = ["IT", "EU27_2020", "DE", "FR", "ES"]
GRUPPI = ["IND_TOTAL", "Y16_24", "Y25_54", "Y55_74", "Y65_74", "Y75_89", "I0_2", "I3_4", "I5_8",
          "Y65_74", "Y55_74LO", "Y55_74HI", "CB_NAT", "CB_EU_FOR", "CB_EXT_EU", "CC_NAT", "CC_EXT_EU",
          "RETIR_OTHER", "UNE", "F_Y16_74", "M_Y16_74", "F_Y75_89", "M_Y75_89"]


def _uniq(x: list[str]) -> list[str]:
    return list(dict.fromkeys(x))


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
    m = pd.Series(True, index=df.index)
    for k, v in f.items():
        m &= df[k].astype(str) == str(v)
    s = df.loc[m, "valore"]
    return float(s.iloc[0]) if len(s) else None


# --- 1. Serie scaricate ---------------------------------------------------------------------------------------

def digitale() -> pd.DataFrame:
    """Uso dei servizi pubblici online e competenze digitali per gruppo."""
    d = _es("isoc_ciegi_ac", since="2022", geo=GEO5, unit="PC_IND", ind_type=_uniq(GRUPPI),
            indic_is=["I_IUGOV1", "I_IGOVANYS", "I_IGOVODC", "I_IGOVBE", "I_IGOVAPR", "I_IGOVRX"])
    _salva_es(d, "09j_egov_per_gruppo", "isoc_ciegi_ac",
              "% di persone (16-74 anni, Y75_89 = 75-89) per gruppo. I_IUGOV1 = interazione online con la PA negli ultimi "
              "12 mesi; I_IGOVANYS = sito o app pubblici; I_IGOVODC = richiesta di documenti o certificati; I_IGOVBE = "
              "richiesta di prestazioni; I_IGOVAPR = prenotazione di un appuntamento; I_IGOVRX = nessuna richiesta online. "
              "I0_2 = al più licenza media, I5_8 = laurea; CB = Paese di nascita, CC = cittadinanza; LO/HI = istruzione bassa/alta")
    s = _es("isoc_sk_dskl_i21", since="2021", geo=GEO5, unit="PC_IND", indic_is="I_DSK2_BAB",
            ind_type=["IND_TOTAL", "Y16_24", "Y25_54", "Y55_74", "Y65_74", "Y75_89", "I0_2", "I5_8", "CB_EXT_EU", "CB_NAT"])
    _salva_es(s, "09j_competenze_digitali_gruppi", "isoc_sk_dskl_i21",
              "% con competenze digitali almeno di base, per gruppo; rilevazione biennale (2021, 2023, 2025)")
    return d


def personale_eta() -> pd.DataFrame:
    """Occupati nella pubblica amministrazione in senso stretto (NACE O) per età."""
    d = _es("lfsa_egan2", since="2015", geo=GEO5, nace_r2="O", sex="T", unit="THS_PER",
            age=["Y15-24", "Y15-39", "Y_GE15", "Y50-64", "Y55-64", "Y_GE65"])
    _salva_es(d, "09j_pa_occupati_eta", "lfsa_egan2",
              "occupati (migliaia) nella sezione NACE O (amministrazione pubblica e difesa, previdenza obbligatoria): "
              "esclude scuola e sanità, che sono nelle sezioni P e Q")
    return d


EIGE_URL = "https://dgs-p.eige.europa.eu/data/download"


def donne_dirigenza() -> pd.DataFrame | None:
    """EIGE: quota di donne ai livelli 1 e 2 dei ministeri (POST al modulo di download del portale EIGE)."""
    RAW.mkdir(parents=True, exist_ok=True)
    dest = RAW / "09j_eige_wmid_natadmin.zip"
    try:
        r = requests.post(EIGE_URL, data={"exportType": 2, "takeCodes": "true", "fullExtract": "true",
                                          "code": "bpfa_g__wmid_natadmin"}, headers=HEADERS, timeout=90)
        r.raise_for_status()
        dest.write_bytes(r.content)
    except requests.RequestException as e:
        if not dest.exists():
            print("EIGE non disponibile:", e)
            return None
        print("EIGE non riscaricato, uso la copia locale:", e.__class__.__name__)
    z = zipfile.ZipFile(io.BytesIO(dest.read_bytes()))
    t = pd.read_csv(z.open("wmid_natadmin_Data.csv"))
    t = t[t.geo.isin(["IT", "EU27_2020", "FR", "DE", "ES"]) & (t.sex == "W") & (t.UNIT == "PC")
          & t.POSITION.isin(["ADMIN_L1", "ADMIN_L2"])]
    t = t.rename(columns={"Time": "time", "Value": "valore"})[["geo", "POSITION", "BEIS", "EGROUP", "time", "valore"]]
    salva(t, "09j_donne_vertici_ministeri", "EIGE Gender Statistics Database, wmid_natadmin (bpfa_g__wmid_natadmin)",
          "https://dgs-p.eige.europa.eu/data/information/bpfa_g__wmid_natadmin",
          "% di donne tra i dirigenti dei ministeri: ADMIN_L1 = livello 1 (capi dipartimento e direttori generali), "
          "ADMIN_L2 = livello 2 (dirigenti di divisione). Metadati EIGE: per l'Italia l'anno t si riferisce spesso a t-1 "
          "e alcuni anni ripetono il precedente; il dato 2023 copriva 3 ministeri su 16", area=AREA)
    return t


# --- 2. PDF ufficiali (copia grezza) -----------------------------------------------------------------------------

PDF = {
    "09j_istat_non_comunitari_2025.pdf": "https://www.istat.it/wp-content/uploads/2026/10/Cittadini-non-comunitari-2025.pdf",
    "09j_unar_relazione_2024.pdf": "https://documenti.camera.it/_dati/leg19/lavori/documentiparlamentari/indiceetesti/130/004_RS/INTERO_COM.pdf",
    "09j_istat_senza_dimora_2026.pdf": "https://www.istat.it/wp-content/uploads/2026/11/Focus_Le-persone-senza-dimora.pdf",
    "09j_dfp_relazione_concorsi_2025.pdf": "https://www.camera.it/temiap/2026/09/08/OCD177-9243.pdf",
    "09j_inps_civ_verifica_2025.pdf": "https://www.inps.it/content/dam/inps-site/it/scorporati/comunicati-stampa/2026/03/Allegati/4064_Comunicato-stampa_CIV-INPS-presenta-relazione-di-verifica-2025-1-.pdf",
    "09j_istat_cittadini_ict_2025.pdf": "https://www.istat.it/wp-content/uploads/2026/04/Testo-integrale-e-nota-metodologica.pdf",
    "09j_ddd_prefectures_2026.pdf": "https://www.defenseurdesdroits.fr/sites/default/files/2026-07/ddd_enquete_prefectures_20260710_3.pdf",
}


def pdf_grezzi() -> list[dict]:
    esiti = []
    for nome, url in PDF.items():
        try:
            p = scarica(url, nome)
            esiti.append({"file": nome, "url": url, "byte": p.stat().st_size, "esito": "ok"})
        except Exception as e:  # un PDF mancante non ferma lo script
            esiti.append({"file": nome, "url": url, "byte": 0, "esito": f"non scaricato ({e.__class__.__name__})"})
    return esiti


# --- 3. Cifre trascritte ------------------------------------------------------------------------------------------

U_ISTAT_NC = PDF["09j_istat_non_comunitari_2025.pdf"]
U_UNAR24 = PDF["09j_unar_relazione_2024.pdf"]
U_UNAR23 = "https://documenti.camera.it/_dati/leg19/lavori/documentiparlamentari/indiceetesti/130/003/INTERO.pdf"
U_DLGS83 = "https://www.normattiva.it/eli/id/2026/05/20/26G00100/CONSOLIDATED/"
U_POLIZIA = "https://poliziadistato.it/articolo/225"
U_CC63 = "https://www.cortecostituzionale.it/stampa-pdf-pronuncia/2026/63"
U_SDGS = "https://www.istat.it/storage/rapporti-tematici/sdgs/2026/Goal10-2026.pdf"
U_INPS24 = "https://italia-informa.com/public/italiainforma/ComunicatiStampa/INPS/INPS_29_OTTOBRE_25.pdf"
U_INPS25 = PDF["09j_inps_civ_verifica_2025.pdf"]
U_INPS_RIF = "https://www.inps.it/it/it/inps-comunica/notizie/dettaglio-news-page.news.2026.03.avviata-la-terza-fase-sperimentale-della-riforma-della-disabilit.html"
U_AGID24 = "https://www.agid.gov.it/it/notizie/monitoraggio-accessibilita-online-i-dati-del-quarto-trimestre-2024"
U_AGID23 = "https://www.agid.gov.it/it/agenzia/stampa-e-comunicazione/notizie/2023/08/03/monitoraggio-accessibilita-siti-web-online-statistiche-sulle-dichiarazioni.html"
U_AGID_DICH = "https://www.agid.gov.it/it/notizie/e-online-il-nuovo-portale-tematico-di-agid-sullaccessibilita-digitale"
U_AGENDA = "https://www.agendadigitale.eu/?p=283447"
U_ACCESSIWAY = "https://cr.campania.it/garante-disabili/images/articoli/articoli3/22_Maggio_2024_-_Disabilità_-AccessiWay-il-web-dei-Comuni-italiani-non-è-accessibile.pdf"
U_ICT = PDF["09j_istat_cittadini_ict_2025.pdf"]
U_AGID_SPID = "https://www.agid.gov.it/sites/agid/files/2025-10/2025.10.08_CS_Rinnovo_convenzioni_Spid.pdf"
U_POLIS = "https://tgposte.poste.it/en/2026/07/24/from-polis-to-the-esg-identity-corporate-index-the-results-of-the-second-quarter/"
U_PDF_FACILE = "https://www.regioni.it/download/news/662939/"
U_PIAAC = "https://www.inapp.gov.it/wp-content/uploads/Non-organizzati/PIAAC_IIc_Country-note_IT.pdf"
U_FPA = "https://www.astrid-online.it/static/upload/fpa_/fpa_ricerca-lavoro-pubblico-2025.pdf"
U_DFP = PDF["09j_dfp_relazione_concorsi_2025.pdf"]
U_ZANGRILLO = "https://www.orizzontescuola.it/pa-zangrillo-ridotta-a-quattro-mesi-la-durata-dei-concorsi-prima-duravano-2-anni-e-mezzo-assunti-800mila-dipendenti-in-due-anni/"
U_LENTE = "https://lentepubblica.it/cittadini-e-imprese/dipendenti-pubblici-under-30-boom-del-33-in-un-anno-ma-oltre-meta-della-pa-ha-piu-di-50-anni/"
U_CENS21 = "https://www.istat.it/it/files/2022/12/CENSIMENTO-E-DINAMICA-DEMOGRAFICA-2021.pdf"
U_SD26 = PDF["09j_istat_senza_dimora_2026.pdf"]
U_FIOPSD = "https://www.fiopsd.org/wp-content/uploads/2019/02/nota_fiopsd_5_2_2019.pdf"
U_L176 = "https://www.normattiva.it/eli/stato/LEGGE/2024/11/18/176/ORIGINAL"
U_SICILIA = "https://regione.sicilia.it/index%2Ephp/la-regione-informa/garante-regionale-soluzione-rinnovo-carte-d-identita-detenuti"
U_CC186 = "https://www.gazzettaufficiale.it/eli/id/2020/08/05/T-200186/S1"
U_ASGI_FI = "https://asgi.it/wp-content/uploads/2024/03/Lettera-Questura-definitiva-Firenze.pdf"
U_GIORNO = "https://www.ilgiorno.it/bergamo/cronaca/permessi-di-soggiorno-tempi-troppo-lunghi-perdiamo-il-lavoro-negati-tanti-diritti-5f140e35"
U_REFERENDUM = "https://www.ilpost.it/2025/06/09/referendum-risultati-definitivi/"

P, S, ST = "primaria", "secondaria", "stampa o azienda"

CIFRE = [
    # tema, indicatore, valore, unità, anno, fonte, url, tipo
    ("stranieri", "permessi di soggiorno validi di cittadini non comunitari al 31/12", 4030016, "n.", 2025, "ISTAT, Cittadini non comunitari in Italia, anno 2025 (22/10/2026)", U_ISTAT_NC, P),
    ("stranieri", "permessi validi al 31/12 dell'anno precedente", 3810741, "n.", 2024, "ISTAT, Cittadini non comunitari, anno 2025", U_ISTAT_NC, P),
    ("stranieri", "quota di permessi di lungo periodo (senza scadenza)", 46.6, "%", 2025, "ISTAT, Cittadini non comunitari, anno 2025", U_ISTAT_NC, P),
    ("stranieri", "nuovi permessi rilasciati nell'anno", 426956, "n.", 2025, "ISTAT, Cittadini non comunitari, anno 2025", U_ISTAT_NC, P),
    ("stranieri", "nuovi permessi rilasciati nell'anno precedente", 290119, "n.", 2024, "ISTAT, Cittadini non comunitari, anno 2025", U_ISTAT_NC, P),
    ("stranieri", "nuovi permessi per motivi di famiglia", 168733, "n.", 2025, "ISTAT, Cittadini non comunitari, anno 2025", U_ISTAT_NC, P),
    ("stranieri", "nuovi permessi per asilo e protezione", 135831, "n.", 2025, "ISTAT, Cittadini non comunitari, anno 2025", U_ISTAT_NC, P),
    ("stranieri", "permessi di protezione temporanea (Ucraina): da 160.600 a", 64306, "n.", 2025, "ISTAT, Cittadini non comunitari, anno 2025 (calo per permessi scaduti e non rinnovati)", U_ISTAT_NC, P),
    ("stranieri", "termine di legge per rilascio, rinnovo o conversione del permesso (art. 5 c. 9 TU 286/1998), dal 22/5/2026; prima 60", 90, "giorni", 2026, "d.lgs. 16 aprile 2026, n. 83 (direttiva UE 2024/1233)", U_DLGS83, P),
    ("stranieri", "termine per il permesso unico lavoro, dal completamento della domanda (art. 5 c. 8.1-bis TU)", 30, "giorni", 2026, "d.lgs. 83/2026", U_DLGS83, P),
    ("stranieri", "tempo «medio» dichiarato dalla Polizia di Stato per ottenere il permesso (dichiarazione, non misura)", 60, "giorni", 2024, "Polizia di Stato, pagina «Permesso di soggiorno» (agg. 5/1/2024)", U_POLIZIA, P),
    ("stranieri", "tempi reali di rilascio e rinnovo nelle Questure, code, arretrati", None, "non pubblicato", 2026, "nessuna fonte ufficiale", "", P),
    ("stranieri", "appuntamenti in Questura a Firenze fissati fino a oltre (testimonianze)", 24, "mesi", 2024, "ASGI e associazioni, lettera alla Questura di Firenze", U_ASGI_FI, S),
    ("stranieri", "attese per il rinnovo a Bergamo e Brescia fino a (testimonianze)", 18, "mesi", 2024, "Il Giorno", U_GIORNO, ST),
    ("stranieri", "acquisizioni di cittadinanza", 196955, "n.", 2025, "ISTAT, Cittadini non comunitari, anno 2025", U_ISTAT_NC, P),
    ("stranieri", "acquisizioni di cittadinanza, anno record", 217448, "n.", 2024, "ISTAT, Rapporto SDGs 2026, Goal 10", U_SDGS, P),
    ("stranieri", "termine del procedimento di cittadinanza (art. 9-ter l. 91/1992, d.l. 130/2020), prorogabile a 36", 24, "mesi", 2020, "l. 91/1992 come modificata dal d.l. 130/2020", "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1992-02-05;91", P),
    ("stranieri", "domande di cittadinanza pendenti e tempi medi reali", None, "non pubblicato", 2026, "Ministero dell'interno: nessun dato pubblicato", "", P),
    ("stranieri", "cause pendenti in materia di cittadinanza (riferito da una parte, non accertato dalla Corte)", 61628, "n.", 2024, "Corte costituzionale, sentenza 63/2026, ritenuto in fatto", U_CC63, S),
    ("stranieri", "cause pendenti in materia di cittadinanza, stesso dato per il 2022", 23654, "n.", 2022, "Corte costituzionale, sentenza 63/2026", U_CC63, S),
    ("stranieri", "referendum 8-9/6/2025 sulla cittadinanza (10 → 5 anni): affluenza, quorum non raggiunto", 30.6, "%", 2025, "Il Post su dati Eligendo", U_REFERENDUM, ST),
    ("stranieri", "referendum cittadinanza: voti Sì sui validi", 65, "%", 2025, "Il Post su dati Eligendo (altre testate 64,3-64,6)", U_REFERENDUM, ST),
    ("stranieri", "residenza anagrafica negata ai richiedenti asilo (art. 13 d.l. 113/2018) dichiarata illegittima", 186, "sentenza n.", 2020, "Corte costituzionale, sentenza 186/2020", U_CC186, P),
    ("stranieri", "dinieghi di iscrizione anagrafica, tempi di conversione patenti e di riconoscimento titoli", None, "non pubblicato", 2026, "nessuna fonte ufficiale", "", P),
    ("discriminazione", "UNAR: segnalazioni dirette pertinenti (casi trattati)", 641, "n.", 2024, "UNAR, Relazione al Parlamento anno 2024 (Doc. CXXX n. 4)", U_UNAR24, P),
    ("discriminazione", "UNAR: casi per origine etnica e colore della pelle sul totale dei casi diretti", 70.5, "%", 2024, "UNAR, Relazione anno 2024", U_UNAR24, P),
    ("discriminazione", "UNAR: casi nell'ambito «Enti pubblici e PA»", 63, "n.", 2024, "UNAR, Relazione anno 2024", U_UNAR24, P),
    ("discriminazione", "UNAR: quota dell'ambito «Enti pubblici e PA» sui casi diretti", 9.8, "%", 2024, "UNAR, Relazione anno 2024", U_UNAR24, P),
    ("discriminazione", "UNAR: quota dell'ambito «Erogazione servizi da enti pubblici», anno precedente", 8.6, "%", 2023, "UNAR, Relazione anno 2023 (Doc. CXXX n. 3)", U_UNAR23, P),
    ("discriminazione", "test sul campo (email o visite) verso uffici pubblici italiani per origine", None, "non esiste", 2026, "nessuno studio trovato", "", P),
    ("disabilita", "tempo medio dalla domanda di invalidità civile alla visita, totale", 140, "giorni", 2024, "INPS, comunicato CIV, Rendiconto sociale 2024 (28/10/2025)", U_INPS24, P),
    ("disabilita", "tempo medio domanda-visita, anno precedente", 144, "giorni", 2023, "INPS, comunicato CIV, Rendiconto sociale 2024", U_INPS24, P),
    ("disabilita", "fase sanitaria (soprattutto ASL)", 125, "giorni", 2025, "INPS, CIV, Relazione di verifica 2025 (31/3/2026)", U_INPS25, P),
    ("disabilita", "fase amministrativa INPS", 15, "giorni", 2025, "INPS, CIV, Relazione di verifica 2025", U_INPS25, P),
    ("disabilita", "tempo totale nella regione più rapida", 40, "giorni", 2025, "INPS, CIV, Relazione di verifica 2025", U_INPS25, P),
    ("disabilita", "tempo totale nella regione più lenta", 260, "giorni", 2025, "INPS, CIV, Relazione di verifica 2025", U_INPS25, P),
    ("disabilita", "prestazioni di invalidità civile in pagamento", 2960774, "n.", 2024, "INPS, comunicato CIV, Rendiconto sociale 2024", U_INPS24, P),
    ("disabilita", "riforma d.lgs. 62/2024: province in sperimentazione dal 1/3/2026 (9 + 11 + 40)", 60, "province", 2026, "INPS, avvio della terza fase sperimentale", U_INPS_RIF, P),
    ("disabilita", "riforma d.lgs. 62/2024: avvio su tutto il territorio (dopo la proroga)", 2027, "anno (1° gennaio)", 2026, "INPS, dossier riforma della disabilità", "https://inps.it/it/it/inps-comunica/dossier/riforma-della-disabilita/fase-sperimentale.html", P),
    ("disabilita", "domande nelle province pilota, variazione (stima di un sindacato)", -13.1, "%", 2025, "CGIL, Osservatorio previdenza", "https://files.cgil.it/version/c:MjNkODQwYzYtYmFhOC00:NmU3NTM0ZTEtNDJkMC00/Analisi_Osservatorio_previdenza_invalidita_previdenziale_pdf.pdf", S),
    ("disabilita", "dichiarazioni di accessibilità online, cumulate (4° trimestre 2024)", 65681, "n.", 2024, "AgID, notizia 28/1/2025 (letta da estratto, da verificare)", U_AGID24, P),
    ("disabilita", "dichiarazioni di accessibilità pubblicate nel 2024", 17249, "n.", 2024, "AgID, notizia 22/10/2024 (letta da estratto)", U_AGID_DICH, P),
    ("disabilita", "siti PA controllati in automatico da AgID nel 4° trimestre 2024", 29409, "n.", 2024, "AgID, notizia 28/1/2025 (letta da estratto)", U_AGID24, P),
    ("disabilita", "siti istituzionali (IndicePA) con dichiarazione di accessibilità", 35.74, "%", 2023, "AgID, notizia 3/8/2023 (letta da estratto)", U_AGID23, P),
    ("disabilita", "dichiarazioni «conforme» (autovalutazione)", 43, "%", 2023, "AgID, notizia 3/8/2023", U_AGID23, P),
    ("disabilita", "dichiarazioni «parzialmente conforme» (autovalutazione)", 56, "%", 2023, "AgID, notizia 3/8/2023", U_AGID23, P),
    ("disabilita", "dichiarazioni «parzialmente conforme», 2025", 62.2, "%", 2025, "Agenda Digitale su statistiche AgID (22/9/2026)", U_AGENDA, S),
    ("disabilita", "Comuni esaminati non pienamente accessibili (studio di un'azienda)", 100, "%", 2024, "AccessiWay, Accessibilità digitale dei Comuni d'Italia 2024", U_ACCESSIWAY, ST),
    ("disabilita", "Comuni che dichiarano conformità senza esserlo (studio di un'azienda)", 68, "%", 2024, "AccessiWay 2024", U_ACCESSIWAY, ST),
    ("disabilita", "capoluoghi con piano per l'eliminazione delle barriere (PEBA) approvato, su 118", 43, "n.", 2026, "Associazione Luca Coscioni, monitoraggio febbraio 2026 (letto da sintesi)", "https://www.associazionelucacoscioni.it/", S),
    ("anziani", "uso di internet negli ultimi 3 mesi, 65-74 anni", 72.5, "%", 2025, "ISTAT, Cittadini e ICT 2025 (22/4/2026)", U_ICT, P),
    ("anziani", "uso di internet negli ultimi 3 mesi, 75 anni e più", 35.7, "%", 2025, "ISTAT, Cittadini e ICT 2025", U_ICT, P),
    ("anziani", "competenze digitali almeno di base, 65-74 anni", 27.4, "%", 2025, "ISTAT, Cittadini e ICT 2025", U_ICT, P),
    ("anziani", "uso di SPID o CIE negli ultimi 12 mesi, 15 anni e più", 47.0, "%", 2025, "ISTAT, Cittadini e ICT 2025", U_ICT, P),
    ("bassa istruzione", "uso di SPID o CIE, 25 anni e più con al più la licenza media", 24.7, "%", 2025, "ISTAT, Cittadini e ICT 2025", U_ICT, P),
    ("bassa istruzione", "uso di SPID o CIE, 25 anni e più con laurea", 77.0, "%", 2025, "ISTAT, Cittadini e ICT 2025", U_ICT, P),
    ("anziani", "uso di SPID o CIE, donne di 75 anni e più (lettura da grafico)", 9.5, "%", 2025, "ISTAT, Cittadini e ICT 2025, fig. 7", U_ICT, P),
    ("anziani", "uso di SPID o CIE, uomini di 75 anni e più (lettura da grafico)", 20.9, "%", 2025, "ISTAT, Cittadini e ICT 2025, fig. 7", U_ICT, P),
    ("anziani", "identità SPID rilasciate (ottobre 2025)", 41, "milioni", 2025, "AgID, comunicato rinnovo convenzioni SPID (8/10/2025)", U_AGID_SPID, P),
    ("anziani", "carte d'identità elettroniche valide (ottobre 2025)", 55, "milioni", 2025, "AgID, comunicato 8/10/2025", U_AGID_SPID, P),
    ("anziani", "deleghe dell'identità digitale attive (INPS, ANPR)", None, "non pubblicato", 2026, "nessuna fonte", "", P),
    ("anziani", "uffici postali Polis «trasformati» nei Comuni sotto 15.000 abitanti (giugno 2026)", 5825, "n.", 2026, "Poste italiane, risultati del 2° trimestre 2026", U_POLIS, ST),
    ("anziani", "servizi della PA erogati negli uffici Polis (giugno 2026)", 312000, "n.", 2026, "Poste italiane, 2° trimestre 2026", U_POLIS, ST),
    ("anziani", "Punti Digitale Facile attivi (PNRR M1C1 1.7.2; obiettivo 3.000)", 3700, "n.", 2025, "Conferenza delle Regioni, documento del 18/11/2025, su dati DTD", U_PDF_FACILE, P),
    ("anziani", "persone assistite nei Punti Digitale Facile (obiettivo 2 milioni)", 2040000, "n.", 2025, "Conferenza delle Regioni, 18/11/2025", U_PDF_FACILE, P),
    ("bassa istruzione", "adulti 16-65 al livello 1 o inferiore di literacy (OCSE 26%)", 35, "%", 2023, "OCSE PIAAC 2023, nota Italia (INAPP, dicembre 2024)", U_PIAAC, P),
    ("bassa istruzione", "adulti al livello 1 o inferiore nel 2012", 28, "%", 2012, "OCSE PIAAC, nota Italia", U_PIAAC, P),
    ("bassa istruzione", "punteggio medio di literacy, Italia (OCSE circa 260)", 245, "punti", 2023, "OCSE PIAAC 2023", U_PIAAC, P),
    ("bassa istruzione", "misure di leggibilità (indice Gulpease) su campioni di atti della PA", None, "non esiste", 2026, "nessuno studio trovato", "", P),
    ("donne", "donne sul totale dei dipendenti pubblici", 59.8, "%", 2023, "FPA, Lavoro pubblico 2025, su Conto annuale RGS", U_FPA, S),
    ("donne", "donne tra i dirigenti, tutti i comparti", 49, "%", 2023, "FPA, Lavoro pubblico 2025, su Conto annuale RGS", U_FPA, S),
    ("donne", "dipendenti che sono dirigenti: donne", 4.9, "%", 2023, "FPA, Lavoro pubblico 2025", U_FPA, S),
    ("donne", "dipendenti che sono dirigenti: uomini", 7.4, "%", 2023, "FPA, Lavoro pubblico 2025", U_FPA, S),
    ("donne", "donne tra i dirigenti, Funzioni centrali (donne il 54,4% del personale)", 46, "%", 2023, "FPA, Lavoro pubblico 2025", U_FPA, S),
    ("donne", "donne tra i dirigenti, Funzioni locali (donne il 57,3% del personale)", 43, "%", 2023, "FPA, Lavoro pubblico 2025", U_FPA, S),
    ("donne", "donne tra i dirigenti, Sanità (donne il 69,3% del personale)", 56, "%", 2023, "FPA, Lavoro pubblico 2025", U_FPA, S),
    ("donne", "dirigenti per qualifica (prima fascia, medici, segretari comunali) e divario di paga nella PA", None, "non letto", 2026, "RGS, Conto annuale: tavole per qualifica non scaricabili in automatico", "https://contoannuale.rgs.mef.gov.it", P),
    ("giovani", "utenti registrati sul portale inPA (31/12/2025)", 2846745, "n.", 2025, "Funzione pubblica, Relazione al Parlamento sui concorsi 2025 (Doc. CCXLVIII n. 1)", U_DFP, P),
    ("giovani", "utenti inPA sotto i 30 anni", 25, "%", 2025, "Funzione pubblica, Relazione concorsi 2025", U_DFP, P),
    ("giovani", "candidature ai concorsi RIPAM banditi nel 2025", 1075521, "n.", 2025, "Funzione pubblica, Relazione concorsi 2025", U_DFP, P),
    ("giovani", "candidature RIPAM sotto i 30 anni", 28.11, "%", 2025, "Funzione pubblica, Relazione concorsi 2025", U_DFP, P),
    ("giovani", "candidature RIPAM di donne", 59.65, "%", 2025, "Funzione pubblica, Relazione concorsi 2025", U_DFP, P),
    ("giovani", "termine generale per concludere un concorso (d.P.R. 82/2023)", 180, "giorni", 2023, "d.P.R. 82/2023, richiamato nella Relazione concorsi 2025", U_DFP, P),
    ("giovani", "durata media dei concorsi prima della riforma (dichiarazione del ministro)", 780, "giorni", 2020, "dichiarazioni del ministro per la PA, stampa", U_ZANGRILLO, ST),
    ("giovani", "durata media dei concorsi dopo la riforma (dichiarazione del ministro)", 120, "giorni", 2025, "dichiarazioni del ministro per la PA, stampa («4 mesi»)", U_ZANGRILLO, ST),
    ("giovani", "età media dei vincitori, durata misurata dei concorsi, rinunce", None, "non pubblicato", 2026, "nessuna serie ufficiale", "", P),
    ("giovani", "età media dei dipendenti pubblici", 48.9, "anni", 2023, "FPA, Lavoro pubblico 2025, su Conto annuale", U_FPA, S),
    ("giovani", "dipendenti pubblici sotto i 30 anni (circa)", 210000, "n.", 2024, "FPA su Conto annuale 2024, via lentepubblica.it", U_LENTE, ST),
    ("senza dimora", "persone senza tetto o senza fissa dimora iscritte in anagrafe", 96197, "n.", 2021, "ISTAT, Censimento e dinamica demografica 2021", U_CENS21, P),
    ("senza dimora", "di cui straniere", 36324, "n.", 2021, "ISTAT, Censimento 2021", U_CENS21, P),
    ("senza dimora", "persone senza dimora contate nei 14 grandi Comuni, notte del 26/1/2026", 10037, "n.", 2026, "ISTAT, comunicato 25/3/2026", "https://www.istat.it/", P),
    ("senza dimora", "persone senza dimora senza residenza anagrafica", 28.1, "%", 2026, "ISTAT, Le persone senza dimora. Profili e percorsi di vita (16/11/2026)", U_SD26, P),
    ("senza dimora", "con residenza presso un ente o in via fittizia", 27.2, "%", 2026, "ISTAT, Le persone senza dimora (2026)", U_SD26, P),
    ("senza dimora", "con tessera sanitaria", 51.6, "%", 2026, "ISTAT, Le persone senza dimora (2026)", U_SD26, P),
    ("senza dimora", "senza tessera sanitaria e senza codice STP/ENI", 25.9, "%", 2026, "ISTAT, Le persone senza dimora (2026)", U_SD26, P),
    ("senza dimora", "con assegno di inclusione, nati in Italia", 17.4, "%", 2026, "ISTAT, Le persone senza dimora (2026)", U_SD26, P),
    ("senza dimora", "con assegno di inclusione, nati all'estero", 2.1, "%", 2026, "ISTAT, Le persone senza dimora (2026)", U_SD26, P),
    ("senza dimora", "Comuni con la via fittizia organizzata (dato vecchio)", 209, "n.", 2019, "fio.PSD, nota del 5/2/2019", U_FIOPSD, S),
    ("senza dimora", "fondo per il medico di base alle persone senza residenza (l. 176/2024), per anno 2025 e 2026", 1, "milioni di euro", 2025, "legge 18 novembre 2024, n. 176", U_L176, P),
    ("detenuti", "detenuti presenti (7/4/2026) su 46.331 posti regolamentari", 63940, "n.", 2026, "Garante nazionale, report ripreso da AGI", "https://www.garantenazionaleprivatiliberta.it/", S),
    ("detenuti", "detenuti di Palermo senza rinnovo della carta d'identità dal gennaio 2025 (caso, nessuna cifra)", None, "caso documentato", 2026, "Garante dei detenuti della Regione Siciliana, 22/9/2026", U_SICILIA, P),
]


def cifre() -> pd.DataFrame:
    righe = [{"tema": a, "indicatore": b, "valore": c, "unita": d, "anno": e, "fonte": f, "url": g, "tipo_fonte": h}
             for a, b, c, d, e, f, g, h in CIFRE]
    return _salva_tab(righe, "09j_cifre_trascritte", "fonti ufficiali e secondarie (vedi colonne fonte e url)", "vedi colonna url",
                      "trascritte a mano; tipo_fonte: primaria, secondaria, stampa o azienda; valore vuoto = dato non pubblicato o non trovato")


COSA_FUNZIONA = [
    ("Francia: permessi di soggiorno online (ANEF)", "oltre l'80% delle domande passa dal portale; rinnovi da 58 giorni (2019) a 117 (2025); domande in attesa da 243.000 a 402.790 (2019-2023)",
     "la digitalizzazione senza personale e senza canale di aiuto non accorcia i tempi; il Défenseur des droits ha misurato tutto con un questionario di 32 indicatori a ogni prefettura",
     "Défenseur des droits, inchiesta luglio 2026", PDF["09j_ddd_prefectures_2026.pdf"]),
    ("Portogallo: struttura di missione AIMA per l'arretrato", "446.000 pratiche arretrate (luglio 2024); circa 150.000 permessi consegnati e 400.000 persone ricevute in un anno",
     "squadra temporanea con un obiettivo numerico e una data di chiusura (31/12/2025)", "Governo portoghese, 2/6/2025",
     "https://portugal.gov.pt/gc24/comunicacao/noticias/levamos-a-cabo-uma-das-mais-bem-sucedidas-operacoes-de-resposta-do-estado-a-processos-atrasados"),
    ("Francia: legge Sauvadet (2012) sulle nomine dirigenziali", "almeno 40% di ciascun sesso nelle prime nomine ai vertici; donne al 43% delle prime nomine 2024 (33% nel 2013); livello 1 dei ministeri da 21,9% (2012) a 39,7% (2026, EIGE)",
     "obbligo con sanzione finanziaria per ogni nomina mancante; soglia al 50% dal 2026", "Ministère de la fonction publique; EIGE",
     "https://www.fonction-publique.gouv.fr/toutes-les-actualites/legalite-professionnelle-continue-de-progresser-dans-la-fonction-publique"),
    ("Francia: domiciliation per chi non ha casa", "indirizzo amministrativo dato da CCAS o associazioni autorizzate; Île-de-France 256.156 persone domiciliate a fine 2024",
     "diritto esigibile, non lasciato alla scelta del Comune", "DRIHL Île-de-France, Porter à connaissance domiciliation 2025",
     "https://www.drihl.ile-de-france.developpement-durable.gouv.fr/IMG/pdf/pac_domiciliation_2025.pdf"),
    ("Stati Uniti: lettere fiscali semplificate (EITC)", "chi riceve l'avviso semplificato chiede il credito nel 23% dei casi, con l'importo indicato nel 31%, contro il 17% dell'avviso standard",
     "linguaggio semplice e cifra in evidenza fanno usare un diritto a chi ne ha bisogno", "Bhargava e Manoli, American Economic Review 105(11), 2015",
     "https://www.cmu.edu/dietrich/sds/docs/bhargava/bhargava-aer-2015.pdf"),
    ("Regno Unito: lettere HMRC con norme sociali", "pagamenti entro 23 giorni più alti di 1,3-5,1 punti; 9 milioni di sterline incassati prima",
     "test randomizzati sui testi delle lettere, a costo quasi nullo", "Hallsworth e altri, Journal of Public Economics 2017",
     "https://www.nber.org/digest/aug14/innovative-ways-increase-tax-compliance"),
    ("Stati Uniti: test di discriminazione negli uffici pubblici locali", "circa 19.000 email: risposta al 72% per nomi «bianchi», circa 4 punti in meno per nomi «neri», risposte meno cortesi",
     "il test per corrispondenza misura la discriminazione allo sportello a basso costo", "Giulietti, Tonin, Vlassopoulos, JEEA 17(1), 2019",
     "https://docs.iza.org/dp9290.pdf"),
    ("Italia: Punti Digitale Facile (PNRR)", "oltre 3.700 punti e oltre 2,04 milioni di persone assistite (novembre 2025), obiettivo raggiunto",
     "assistenza di persona per usare i servizi online; finanziamento oltre il PNRR incerto (14 milioni)", "Conferenza delle Regioni, 18/11/2025", U_PDF_FACILE),
]


def cosa_funziona() -> None:
    _salva_tab([{"misura": a, "risultato": b, "lezione": c, "studio_o_fonte": d, "url": e} for a, b, c, d, e in COSA_FUNZIONA],
               "09j_cosa_funziona", "studi e fonti ufficiali (vedi colonna url)", "vedi colonna url",
               "sintesi trascritte; i numeri sono degli autori o delle fonti")


def stime(eg: pd.DataFrame, pa: pd.DataFrame) -> pd.DataFrame:
    """Stime GovernAI dai dati salvati. Ipotesi dichiarate riga per riga."""
    r = []
    a = int(eg.time.astype(int).max())

    def g(t, ind="I_IUGOV1", geo="IT"):
        return _v(eg, geo=geo, ind_type=t, indic_is=ind, time=a)

    for t, lab in [("Y75_89", "75-89 anni"), ("Y65_74", "65-74 anni"), ("I0_2", "al più licenza media"),
                   ("CB_EXT_EU", "nati fuori dalla UE")]:
        it, ue = g(t), g(t, geo="EU27_2020")
        if it is not None and ue is not None:
            r.append({"stima": f"interazione online con la PA, {lab}: distanza Italia - UE ({a})", "valore": round(it - ue, 1),
                      "unita": "punti", "ipotesi": "differenza semplice tra due percentuali Eurostat"})
    hi, lo = g("Y55_74HI"), g("Y55_74LO")
    if hi is not None and lo is not None:
        r.append({"stima": f"interazione online con la PA, 55-74 anni: istruzione alta meno istruzione bassa ({a})",
                  "valore": round(hi - lo, 1), "unita": "punti", "ipotesi": "differenza semplice"})
    # Rinnovi annui dei permessi: permessi a scadenza / durata media (ipotesi 1,5 anni).
    a_term = 4030016 * (1 - 0.466)
    r.append({"stima": "rinnovi annui di permessi di soggiorno a scadenza (circa)", "valore": round(a_term / 1.5, -4), "unita": "n.",
              "ipotesi": "permessi validi non di lungo periodo (4,03 mln × 53,4%) divisi per una durata media di 1,5 anni (ipotesi GovernAI)"})
    r.append({"stima": "pratiche annue nelle Questure tra nuovi rilasci e rinnovi (circa)", "valore": round(a_term / 1.5 + 426956, -4), "unita": "n.",
              "ipotesi": "rinnovi stimati + 426.956 nuovi permessi ISTAT 2025; esclusi duplicati, aggiornamenti e conversioni"})
    # Giovani nella PA (NACE O)
    y = int(pa.time.astype(int).max())
    for geo in ["IT", "EU27_2020"]:
        tot = _v(pa, geo=geo, age="Y_GE15", time=y)
        u24 = _v(pa, geo=geo, age="Y15-24", time=y)
        u39 = _v(pa, geo=geo, age="Y15-39", time=y)
        o55 = _v(pa, geo=geo, age="Y55-64", time=y)
        if tot:
            r.append({"stima": f"occupati sotto i 25 anni nella PA in senso stretto, {geo} ({y})", "valore": round(u24 / tot * 100, 1), "unita": "%", "ipotesi": "lfsa_egan2, NACE O"})
            r.append({"stima": f"occupati sotto i 40 anni nella PA in senso stretto, {geo} ({y})", "valore": round(u39 / tot * 100, 1), "unita": "%", "ipotesi": "lfsa_egan2, NACE O"})
            r.append({"stima": f"occupati 55-64 anni nella PA in senso stretto, {geo} ({y})", "valore": round(o55 / tot * 100, 1), "unita": "%", "ipotesi": "lfsa_egan2, NACE O"})
    # Invalidità civile: giorni di attesa in eccesso rispetto alla regione migliore
    r.append({"stima": "divario di attesa per l'invalidità civile tra la regione più lenta e la più rapida (2025)", "valore": 260 - 40,
              "unita": "giorni", "ipotesi": "estremi regionali del CIV INPS 2025"})
    return _salva_tab(r, "09j_stime_gruppi", "elaborazione GovernAI su Eurostat, ISTAT, INPS", "",
                      "[Stima]: ipotesi nella colonna ipotesi")


def main() -> int:
    eg = digitale()
    pa = personale_eta()
    donne_dirigenza()
    esiti = pdf_grezzi()
    _salva_tab(esiti, "09j_pdf_scaricati", "elenco dei PDF ufficiali salvati in dati/raw", "vedi colonna url",
               "copia grezza delle fonti da cui sono trascritte le cifre; esito = ok se scaricato")
    cifre()
    cosa_funziona()
    s = stime(eg, pa)
    print("Serie 09j salvate.")
    print(s.to_string(index=False))
    print(pd.DataFrame(esiti)[["file", "esito"]].to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
