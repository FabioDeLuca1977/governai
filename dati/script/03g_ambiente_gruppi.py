"""Area 03 (Ambiente): equità ambientale per gruppo. Chi sei conta: bambini e scuole, donne in gravidanza, lavoratori
all'aperto e caldo, comunità vicine a impianti e siti contaminati (SIN, Taranto, Priolo, Terra dei fuochi), rom negli
insediamenti, agricoltori e pesticidi, generazioni future, partecipazione alle decisioni ambientali.

Metodo. Due blocchi.
1. Serie scaricate in automatico da Eurostat:
   - persone che dichiarano inquinamento, sporcizia o altri problemi ambientali nella zona, per tipo di famiglia e
     rischio di povertà (ilc_mddw02) e per grado di urbanizzazione (ilc_mddw05); rumore (ilc_mddw01);
   - morti premature attribuibili al PM2,5 (sdg_11_52, stime AEA);
   - asma dichiarata per quinto di reddito (hlth_ehis_cd1i) e per titolo di studio ed età (hlth_ehis_cd1e), EHIS 2014 e 2019;
   - vendite di prodotti fitosanitari (aei_fm_salpest09);
   - cittadinanza attiva (partecipazione a consultazioni, petizioni, attività politiche o civiche) per quinto di reddito
     (ilc_scp20, moduli 2015 e 2022).
2. Tabelle trascritte a mano da fonti ufficiali o studi, in `03g_cifre_trascritte` (una riga per cifra, con fonte e URL)
   e in `03g_norme_e_casi` (norme, sentenze, casi), `03g_cosa_funziona` (esperienze estere). I PDF letti sono salvati
   in dati/raw/03g_* quando il sito ne consente il download.
3. Stime GovernAI (`03g_stime_gruppi`), con le ipotesi scritte accanto.

Esecuzione: python 03g_ambiente_gruppi.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive dati/serie/03g_*.csv e le registra in _registro_03g.csv.

Limiti: EU-SILC chiede alle famiglie se percepiscono inquinamento nella zona: è una percezione, non una misura
dell'esposizione. EHIS intervista solo dai 15 anni: l'asma dei bambini non c'è. Le stime AEA sui morti da PM2,5 non sono
divise per età, reddito o origine. Gli infortuni da caldo non sono codificati come tali da INAIL: le cifre Worklimate sono
stime epidemiologiche (rischio relativo × casi). SENTIERI misura eccessi rispetto alla media regionale: non dice quanta
parte dipende dall'inquinamento e quanta dalla povertà o dal lavoro.
"""
from __future__ import annotations

import sys

import pandas as pd

from fonti import eurostat, salva, scarica

AREA = "03g"
GEO5 = ["IT", "EU27_2020", "DE", "FR", "ES"]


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


# --- 1. Serie Eurostat ----------------------------------------------------------------------------------------

def inquinamento_percepito() -> pd.DataFrame:
    d = _es("ilc_mddw02", since="2010", geo=GEO5, unit="PC",
            hhcomp=["TOTAL", "A1_GE65", "A2_DCH1", "A2_DCH2", "A2_DCH_GE3", "A1_DCH", "DCH", "NDCH"], rskpovth=["TOTAL", "A_60", "B_60"])
    _salva_es(d, "03g_inquinamento_zona_famiglie", "ilc_mddw02",
              "% di persone che dichiarano inquinamento, sporcizia o altri problemi ambientali nella zona; per tipo di famiglia "
              "(DCH = con figli a carico, A1_DCH = genitore solo, A1_GE65 = over 65 soli) e rischio di povertà (A_60 = sopra "
              "la soglia, B_60 = sotto); percezione, non esposizione misurata; dal 2021 il quesito è nel modulo triennale (2023)")
    u = _es("ilc_mddw05", since="2010", geo=GEO5, unit="PC", deg_urb=["DEG1", "DEG2", "DEG3"], rskpovth=["TOTAL", "A_60", "B_60"])
    _salva_es(u, "03g_inquinamento_zona_urbanizzazione", "ilc_mddw05",
              "come sopra, per grado di urbanizzazione: DEG1 = città, DEG2 = cittadine e periferie, DEG3 = zone rurali")
    r = _es("ilc_mddw01", since="2010", geo=GEO5, unit="PC", hhcomp=["TOTAL", "DCH", "A1_GE65"], rskpovth=["TOTAL", "A_60", "B_60"])
    _salva_es(r, "03g_rumore_famiglie", "ilc_mddw01", "% di persone che dichiarano rumore dai vicini o dalla strada")
    return d


def morti_pm25() -> pd.DataFrame:
    d = _es("sdg_11_52", geo=GEO5, airpol="PM2_5", effect="PMD", unit=["NR", "RT"])
    _salva_es(d, "03g_morti_premature_pm25", "sdg_11_52",
              "morti premature attribuibili all'esposizione di lungo periodo al PM2,5 (stime AEA); NR = numero, RT = per "
              "100.000 abitanti; non divise per età, reddito o territorio")
    return d


def asma() -> pd.DataFrame:
    q = _es("hlth_ehis_cd1i", geo=GEO5, hlth_pb="ASTHMA", sex="T", age=["TOTAL", "Y15-24", "Y_GE65"],
            quant_inc=["QU1", "QU2", "QU3", "QU4", "QU5", "TOTAL"], unit="PC")
    _salva_es(q, "03g_asma_reddito", "hlth_ehis_cd1i",
              "% di persone 15+ che dichiarano asma (inclusa allergica) per quinto di reddito; EHIS 2014 e 2019")
    e = _es("hlth_ehis_cd1e", geo=GEO5, hlth_pb="ASTHMA", sex=["T", "F", "M"], age=["TOTAL", "Y15-24", "Y_GE65"],
            isced11=["ED0-2", "ED3_4", "ED5-8", "TOTAL"], unit="PC")
    _salva_es(e, "03g_asma_istruzione", "hlth_ehis_cd1e", "% di persone 15+ con asma per titolo di studio, sesso ed età; EHIS 2014 e 2019")
    return q


def pesticidi() -> None:
    d = _es("aei_fm_salpest09", geo=GEO5, pesticid=["TOTAL", "F", "H", "I"], unit="KG")
    _salva_es(d, "03g_vendite_fitosanitari", "aei_fm_salpest09",
              "vendite di prodotti fitosanitari in kg di sostanza attiva: TOTAL, F = fungicidi, H = erbicidi, I = insetticidi")


def partecipazione() -> pd.DataFrame:
    d = _es("ilc_scp20", geo=GEO5, acl00=["AC41A", "AC42A", "AC43A"], quant_inc=["QU1", "QU2", "QU3", "QU4", "QU5", "TOTAL"],
            deg_urb="TOTAL", hhcomp="TOTAL", unit="PC")
    _salva_es(d, "03g_partecipazione_reddito", "ilc_scp20",
              "% di persone 16+ che negli ultimi 12 mesi hanno partecipato: AC41A = volontariato in organizzazioni, AC42A = "
              "volontariato informale, AC43A = cittadinanza attiva (attività politiche, petizioni, consultazioni pubbliche, "
              "manifestazioni); moduli EU-SILC 2015 e 2022; per quinto di reddito")
    return d


# --- 2. Cifre trascritte --------------------------------------------------------------------------------------

U = {
    "sentieri": "https://epiprev.it/articoli_scientifici/stime-globali-della-mortalita-e-ospedalizzazione-nei-siti-contaminati-italiani-inclusi-nel-progetto-sentieri",
    "sentieri_pop": "https://www.rinnovabili.it/clima-e-ambiente/inquinamento/si-continua-a-morire-di-contaminazione-presentato-il-sesto-rapporto-sentieri/",
    "sentieri_giovani": "https://epiprev.it/4189",
    "ispra_sin": "https://indicatoriambientali.isprambiente.it/sites/default/files/pdf/Ambiente%20in%20Italia%202024/23%20Siti%20contaminati.pdf",
    "bressan": "https://usiena-air.unisi.it/retrieve/8e9ca696-fecf-4f30-97fc-e9566eed146a/Bressan_Connecting-the-plots_2022.pdf.pdf",
    "taranto2012": "https://www.camera.it/temiap/temi16/Rapporto_Ambiente_e_Salute_Taranto2012.pdf",
    "bisceglia": "https://www.snpambiente.it/wp-content/uploads/2019/10/Bisceglia-Inquinamento-atmosferico-di-origine-industriale-e-impatto-sulla-salute-il-caso-Taranto.pdf",
    "marinaccio": "https://www.worklimate.it/wp-content/uploads/2026/03/Marinaccio.pdf",
    "wl2025": "https://www.worklimate.it/wp-content/uploads/2025/09/REPORT-CALDO-E-LAVORO-finale_compressed.pdf",
    "wl2026": "https://www.worklimate.it/wp-content/uploads/2026/07/report-caldo-e-lavoro-07.12_compressed.pdf",
    "inps2026": "https://www.inps.it/it/it/inps-comunica/notizie/dettaglio-news-page.news.2026.07.cassa-integrazione-tutele-rafforzate-per-il-caldo-estremo.html",
    "cig2026": "https://www.informazionefiscale.it/cassa-integrazione-cig-caldo-estremo-2026-inps-istruzioni",
    "unimi": "https://www.unimi.it/sites/default/files/comunicati_stampa/images/CS%20strade%20scolastiche.pdf",
    "eea_bambini": "https://www.eea.europa.eu/en/analysis/publications/air-pollution-and-childrens-health",
    "ispra_pest": "https://www.isprambiente.gov.it/it/archivio/notizie-e-novita-normative/notizie-ispra/2020/12/su-426-sostanze-inquinanti-cercate-nelle-acque-trovate-299-insetticidi-quelle-piu-diffuse",
    "ispra_pest21": "https://certifico.com/ambiente/documenti-ambiente/documenti-ambiente-ispra/rapporto-nazionale-pesticidi-nelle-acque-dati-2021",
    "fivp": "https://www.techniques-ingenieur.fr/actualite/breves-afp/fonds-dindemnisation-des-victimes-de-pesticides-plus-de-1-000-demandes-en-2025-une-premiere-163271/",
    "ceds": "https://www.errc.org/press-releases/european-committee-orders-italy-to-take-immediate-measures-to-protect-evicted-romani-families-in-giugliano-campania",
    "ilpost_tdf": "https://www.ilpost.it/2025/03/19/terra-dei-fuochi-area-vasta-bonifiche/",
    "cndp": "https://www.camera.it/temiap/2023/03/08/OCD177-6193.pdf",
    "ecos_dp": "https://www.arpae.it/it/ecoscienza/numeri-ecoscienza/anno-2026/numero-2-anno-2026/attualita/17-martello-ecos-02-2026.pdf",
    "aicarr": "https://www.focus.it/scienza/salute/indagine-l-85percent-dei-reparti-in-ospedale-e-al-fresco-ma-non-tutti-hanno-climatizzazione-ad-hoc",
}


def cifre() -> pd.DataFrame:
    F_S = "ISS e altri, Sesto Rapporto SENTIERI, Epidemiologia & Prevenzione 47(1-2) suppl. 1, 2023"
    F_W = "INAIL, Marinaccio, Epidemiologia dell'impatto dell'esposizione al caldo sulla salute e la sicurezza dei lavoratori, 24/3/2026 (studi Worklimate)"
    F_W25 = "Worklimate, Report caldo e lavoro, estate 2025 (monitoraggio stampa 1/6-21/9/2025)"
    r = [
        # tema, indicatore, valore, unita, anno, fonte, url, nota
        ("SIN", "siti contaminati studiati da SENTIERI", 46, "n.", "2013-2018", F_S, U["sentieri"], ""),
        ("SIN", "residenti nei comuni dei 46 siti", 6.2, "mln", "2013-2018", F_S, U["sentieri_pop"], "fonte di stampa sul rapporto; 10,4% della popolazione"),
        ("SIN", "quota della popolazione italiana residente nei comuni SENTIERI", 10.4, "%", "2013-2018", F_S, U["sentieri_pop"], "fonte di stampa sul rapporto"),
        ("SIN", "decessi in eccesso rispetto all'atteso 2013-2017", 8342, "n.", "2013-2017", F_S, U["sentieri"], "4.353 uomini e 3.989 donne"),
        ("SIN", "decessi in eccesso l'anno", 1668, "n./anno", "2013-2017", F_S, U["sentieri"], ""),
        ("SIN", "eccesso di rischio di mortalità per tutte le cause", 2, "%", "2013-2017", F_S, U["sentieri"], "rispetto ai riferimenti regionali"),
        ("SIN", "eccesso di ricoveri per tutte le cause", 3, "%", "2014-2018", F_S, U["sentieri"], ""),
        ("SIN bambini", "eccesso di ricoveri per tutte le cause, primo anno di vita", 8, "%", "2014-2018", F_S, U["sentieri"], ""),
        ("SIN bambini", "eccesso di ricoveri per tutte le cause, 0-19 e 20-29 anni (circa)", 4, "%", "2014-2018", F_S, U["sentieri"], "fra +3% e +5%"),
        ("SIN bambini", "tumori 0-29 anni in 28 SIN con registro: SIR tumori del sistema nervoso centrale sotto 1 anno", 3.2, "SIR", "2006-2013",
         "Comba, Iavarone e altri, E&P 2018 (SENTIERI-AIRTUM)", U["sentieri_giovani"], "IC 90% 1,4-6,3; 1.050 tumori in 3,16 mln anni-persona"),
        ("SIN bambini", "tumori 0-14 anni: SIR sarcomi dei tessuti molli", 1.6, "SIR", "2006-2013", "Comba, Iavarone e altri, E&P 2018", U["sentieri_giovani"], "IC 90% 1,1-2,3"),
        ("SIN bambini", "tumori 0-14 anni: SIR leucemia mieloide acuta", 1.7, "SIR", "2006-2013", "Comba, Iavarone e altri, E&P 2018", U["sentieri_giovani"], "IC 90% 1,1-2,4"),
        ("SIN bambini", "tumori 0-29 anni: SIR complessivo", 1.03, "SIR", "2006-2013", "Comba, Iavarone e altri, E&P 2018", U["sentieri_giovani"], "IC 90% 0,98-1,09: nessun eccesso complessivo"),
        ("SIN bonifiche", "superficie terrestre dei 42 SIN", 148594, "ettari", "giugno 2024", "ISPRA, Annuario Ambiente in Italia 2024, Siti contaminati", U["ispra_sin"], "0,49% del territorio"),
        ("SIN bonifiche", "suoli dei SIN con iter di bonifica concluso", 17, "%", "giugno 2024", "ISPRA, Annuario 2024", U["ispra_sin"], "sul 65% della superficie di 36 SIN con dati"),
        ("SIN bonifiche", "acque sotterranee dei SIN con iter concluso", 6, "%", "giugno 2024", "ISPRA, Annuario 2024", U["ispra_sin"], ""),
        ("SIN bonifiche", "suoli con bonifica o messa in sicurezza approvata con decreto", 13, "%", "giugno 2024", "ISPRA, Annuario 2024", U["ispra_sin"], ""),
        ("Taranto", "residenti nella coorte Taranto-Massafra-Statte", 321356, "n.", "1998-2010", "ISS, Ambiente e salute a Taranto, 2012", U["taranto2012"], "studio di coorte Mataloni e altri, corretto per livello socioeconomico"),
        ("Taranto", "PM2,5 primario di origine industriale (ILVA), media area della coorte, scenario 2010", 1.90, "µg/m³", 2010, "Bisceglia, Nocioni (AReSS e ARPA Puglia), 2019, VIIAS", U["bisceglia"], ""),
        ("Taranto", "PM2,5 primario di origine industriale (ILVA), quartiere Tamburi, scenario 2010", 7.86, "µg/m³", 2010, "Bisceglia, Nocioni, 2019", U["bisceglia"], "4 volte la media dell'area"),
        ("Taranto", "PM2,5 industriale, Tamburi, scenario 2015 (produzione 4,7 Mt)", 1.76, "µg/m³", 2015, "Bisceglia, Nocioni, 2019", U["bisceglia"], "media area 0,34"),
        ("Taranto", "benzo(a)pirene nel quartiere Tamburi", 1.8, "ng/m³", 2010, "ISS, Ambiente e salute a Taranto, 2012", U["taranto2012"], "valore obiettivo UE 1 ng/m³; 3 ng/m³ nel 2004"),
        ("caldo lavoro", "infortuni sul lavoro attribuibili al caldo l'anno (stima)", 4272, "n./anno", "aggiornamento 2026", F_W, U["marinaccio"], "stima epidemiologica Worklimate"),
        ("caldo lavoro", "costo economico degli infortuni da caldo", 50, "mln €/anno", "aggiornamento 2026", F_W, U["marinaccio"], ""),
        ("caldo lavoro", "infortuni mortali sul lavoro associati al caldo (stima)", 15, "n./anno", "2026", F_W, U["marinaccio"], "Taiano e altri, in revisione"),
        ("caldo lavoro", "rischio relativo di infortunio mortale con caldo: tutti", 1.61, "RR", "", F_W, U["marinaccio"], "IC 1,2-2,1"),
        ("caldo lavoro", "rischio relativo di infortunio mortale con caldo: agricoltura", 5.90, "RR", "", F_W, U["marinaccio"], "IC 2,5-13,9"),
        ("caldo lavoro", "rischio relativo di infortunio mortale con caldo: edilizia", 2.26, "RR", "", F_W, U["marinaccio"], "IC 1,0-4,9"),
        ("caldo lavoro", "rischio relativo di infortunio mortale con caldo: lavoratori italiani", 1.57, "RR", "", F_W, U["marinaccio"], "IC 1,2-2,1"),
        ("caldo lavoro", "rischio relativo di infortunio mortale con caldo: lavoratori non italiani", 2.17, "RR", "", F_W, U["marinaccio"], "IC 1,1-4,5"),
        ("caldo lavoro", "rischio relativo di infortunio con caldo (>75° percentile): 15-34 anni", 1.25, "RR", "", F_W, U["marinaccio"], "Marinaccio e altri, Environ Int 2019"),
        ("caldo lavoro", "rischio relativo di infortunio con caldo: imprese sotto 10 addetti", 1.20, "RR", "", F_W, U["marinaccio"], "oltre 250 addetti: 1,06"),
        ("caldo lavoro", "rischio relativo di infortunio con caldo: costruzioni", 1.30, "RR", "", F_W, U["marinaccio"], ""),
        ("caldo lavoro", "rischio relativo di infortunio con caldo in agricoltura: lavoratori occasionali", 1.25, "RR", "", F_W, U["marinaccio"], "dipendenti 1,01; autonomi 1,15"),
        ("caldo lavoro", "calo di produttività per grado in più nei lavori pesanti", 6.5, "%", "", F_W, U["marinaccio"], ""),
        ("caldo lavoro", "malori e decessi sul lavoro da caldo riportati dalla stampa, estate 2025", 33, "n.", 2025, F_W25, U["wl2025"], "punta dell'iceberg"),
        ("caldo lavoro", "di cui mortali", 18, "n.", 2025, F_W25, U["wl2025"], "17 uomini, 11 italiani; 7 edilizia, 3 agricoltura"),
        ("caldo lavoro", "Regioni con ordinanza anti-caldo nel 2026 (al 12 luglio)", 18, "n.", 2026, "Worklimate, Report caldo e lavoro al 12/7/2026", U["wl2026"],
         "più linee guida in Trentino-Alto Adige; divieto di lavoro all'aperto 12:30-16 nei giorni a rischio; estensioni a cave, logistica e rider in alcune"),
        ("caldo lavoro", "stanziamento 2026 per CIGO da caldo (edilizia, lapidei)", 4.9, "mln €", 2026, "d.l. 107/2026, istruzioni INPS msg. 2418/2026 (cifre da Informazione Fiscale)", U["cig2026"], "misura temporanea 1/7-31/12/2026"),
        ("caldo lavoro", "stanziamento 2026 per CISOA da caldo (agricoltura)", 10.3, "mln €", 2026, "d.l. 107/2026 (cifre da Informazione Fiscale)", U["cig2026"], "misura temporanea 1/7-31/12/2026"),
        ("caldo ospedali", "reparti di degenza climatizzati (stima di un esperto AiCARR)", 85, "%", 2015, "AiCARR via AdnKronos Salute, in Focus 7/7/2015", U["aicarr"], "fonte secondaria e vecchia; una parte con split domestici"),
        ("bambini aria", "morti sotto i 18 anni attribuibili all'inquinamento dell'aria nei 32 Paesi AEA", 1200, "n./anno", 2023, "AEA, Air pollution and children's health, 2023", U["eea_bambini"], ""),
        ("bambini aria", "NO2 medio davanti a circa 2.000 scuole, Milano (campagna febbraio 2023)", 44.4, "µg/m³", 2023, "Boniardi, Ancona, Nobile, Environmental Research 2025 (comunicato UniMi)", U["unimi"], "media città 45,6; limite UE dal 2030: 20 media annua"),
        ("bambini aria", "NO2 medio davanti alle scuole, Roma", 38.7, "µg/m³", 2023, "Boniardi, Ancona, Nobile, 2025", U["unimi"], "media città 38,6"),
        ("bambini aria", "riduzione media mensile di NO2 con strade scolastiche (simulazione)", 6, "%", 2025, "Boniardi, Ancona, Nobile, 2025", U["unimi"], "fino al 20% in alcune scuole"),
        ("pesticidi", "punti di monitoraggio delle acque superficiali con pesticidi", 77.3, "%", "2017-2018", "ISPRA, Rapporto pesticidi nelle acque, dati 2017-2018", U["ispra_pest"], "1.980 punti"),
        ("pesticidi", "punti delle acque sotterranee con pesticidi", 32.2, "%", "2017-2018", "ISPRA, dati 2017-2018", U["ispra_pest"], "2.795 punti"),
        ("pesticidi", "punti delle acque superficiali sopra i limiti di qualità ambientale", 21, "%", "2017-2018", "ISPRA, dati 2017-2018", U["ispra_pest"], "415 punti"),
        ("pesticidi", "prodotti fitosanitari usati in agricoltura", 116000, "t/anno", "2021", "ISPRA-SNPA, Rapporto pesticidi nelle acque, dati 2021 (introduzione)", U["ispra_pest21"], "circa 300 sostanze"),
        ("pesticidi", "domande al fondo francese per le vittime dei pesticidi (FIVP)", 1044, "n.", 2025, "FIVP via AFP, Techniques de l'ingénieur", U["fivp"], "20 per bambini esposti in gravidanza"),
        ("rom", "persone rom sgomberate a Giugliano (via Carrafiello), Terra dei fuochi", 550, "n. (circa)", 2025, "Comitato europeo dei diritti sociali, reclamo 244/2025, decisione 2/7/2025 (comunicato ERRC)", U["ceds"], "120 famiglie; ordinate misure immediate"),
        ("Terra dei fuochi", "comuni dell'area", 90, "n.", 2025, "Il Post, 19/3/2025", U["ilpost_tdf"], "quasi 3 milioni di abitanti; fonte di stampa"),
        ("partecipazione", "dibattiti pubblici attivati in un anno (relazione CNDP)", 14, "n.", 2022, "Commissione nazionale per il dibattito pubblico, relazione 3/1/2023", U["cndp"], "la Commissione è stata poi soppressa dal d.lgs. 36/2023 (Ecoscienza 2/2026)"),
    ]
    df = pd.DataFrame(r, columns=["tema", "indicatore", "valore", "unita", "anno", "fonte", "url", "nota"])
    salva(df, "03g_cifre_trascritte", "vari (colonne fonte e url)", "vedi colonna url",
          "cifre copiate senza modifiche da PDF, comunicati e studi; le fonti di stampa sono indicate nella nota", area=AREA)
    return df


def norme() -> None:
    r = [
        ("Costituzione art. 9 e 41", "L. cost. 11 febbraio 2022, n. 1", "tutela di ambiente, biodiversità ed ecosistemi «anche nell'interesse delle future generazioni»; l'iniziativa economica non può recare danno a salute e ambiente",
         "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge.costituzionale:2022-02-11;1"),
        ("Corte costituzionale", "sentenza n. 105/2024 (decreto Priolo)", "prima applicazione dei nuovi artt. 9 e 41: la prosecuzione di impianti strategici sequestrati è legittima solo se temporanea (massimo 36 mesi)",
         "https://www.cortecostituzionale.it/scheda-pronuncia/2024/105"),
        ("Corte di giustizia UE", "C-626/22, Ilva, 25 giugno 2024", "la valutazione del danno sanitario fa parte dell'autorizzazione; con pericoli gravi per salute e ambiente l'esercizio va sospeso",
         "https://curia.europa.eu/jcms/jcms/p1_4443799"),
        ("Corte EDU", "Cannavacciuolo e altri c. Italia, 30 gennaio 2025", "violazione del diritto alla vita (art. 2) per la Terra dei fuochi; strategia generale, monitoraggio indipendente e piattaforma unica dei dati entro due anni",
         "https://www.commissariobonificadiscariche.governo.it/media/4lqp0y5l/cedu_judgment-cannavacciuolo-v-italy_30012025.pdf"),
        ("Corte EDU", "Cordella e altri c. Italia, 24 gennaio 2019", "violazione dell'art. 8 per i residenti di Taranto esposti alle emissioni ILVA",
         "https://pnrr-semplificazione.regione.veneto.it/documents/255955/dc3d3f01-e750-c52c-8012-05dc401db2f2"),
        ("Corte EDU", "Verein KlimaSeniorinnen c. Svizzera, 9 aprile 2024", "lo Stato viola l'art. 8 se non protegge dal cambiamento climatico; ricorso di donne anziane, il gruppo più colpito dal caldo",
         "https://hudoc.echr.coe.int/eng?i=001-233206"),
        ("Cassazione", "Sezioni unite, ord. 21 luglio 2025 n. 20381 (Greenpeace, ReCommon c. ENI)", "il giudice italiano ha giurisdizione su una causa climatica contro un'impresa; la causa prosegue a Roma",
         "https://diritti-cedu.unipg.it/wp-content/uploads/2025/10/Cass.-Civ.-Ord.-Ss.-Uu.-21-luglio-2025-n.-20381.pdf"),
        ("Corte di giustizia UE", "C-644/18 (10 novembre 2020) e C-573/19 (12 maggio 2022)", "Italia condannata per superamento sistematico di PM10 e NO2; per il PM10 messa in mora ex art. 260 TFUE (13/3/2024)",
         "https://temi.camera.it/leg19/temi/aria.html"),
        ("Direttiva (UE) 2024/2881", "recepimento entro 11/12/2026, schema di d.lgs. AG n. 435", "limiti più severi dal 2030 (NO2 20 µg/m³, PM2,5 10 µg/m³); lo schema italiano aggiunge l'aria indoor (artt. 25-26); la direttiva prevede il diritto al risarcimento dei danni alla salute (art. 28)",
         "https://temi.camera.it/leg19/temi/aria.html"),
        ("Caldo e lavoro", "art. 10-bis d.l. 92/2025 (l. 113/2025); d.l. 107/2026 per il 2026, INPS msg. 2418/2026", "CIGO per caldo non conteggiata nei limiti, CISOA per caldo anche agli stagionali, senza contributo addizionale; solo dal 1/7 al 31/12 di ogni anno",
         U["inps2026"]),
        ("Caldo e lavoro", "Linee di indirizzo della Conferenza delle Regioni (19/6/2025) e Protocollo quadro sulle emergenze climatiche (2/7/2025)", "indirizzi e accordo con le parti sociali; i divieti vincolanti sono nelle ordinanze regionali",
         U["wl2025"]),
        ("Convenzione di Aarhus", "ratificata con l. 16 marzo 2001, n. 108", "accesso alle informazioni, partecipazione e accesso alla giustizia in materia ambientale",
         "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2001-03-16;108"),
        ("Dibattito pubblico", "d.lgs. 36/2023, art. 40 e allegato I.6", "dibattito pubblico rimesso in larga parte alla stazione appaltante; soppressa la Commissione nazionale (CNDP)",
         U["ecos_dp"]),
    ]
    _salva_tab([{"ambito": a, "atto": b, "contenuto": c, "url": d} for a, b, c, d in r], "03g_norme_e_casi",
               "Normattiva, Corte costituzionale, CGUE, Corte EDU, Cassazione, Camera, INPS", "vedi colonna url",
               "sintesi GovernAI; le date sono da verificare sui testi ufficiali dove la fonte è secondaria")


def cosa_funziona() -> None:
    r = [
        ("Regola nazionale sul caldo", "Spagna, Real Decreto-ley 4/2023", "con allerta arancione o rossa, se le misure non bastano, obbligo di ridurre o spostare l'orario del lavoro all'aperto; vale per tutti i settori",
         "https://elderecho.com/impacto-prohibicion-trabajar-al-aire-libre-con-condiciones-meteorologicas-extremas"),
        ("Regola nazionale sul caldo", "Francia, décret 2025-482 del 27/5/2025, in vigore dal 1/7/2025", "obblighi del datore legati ai livelli di allerta di Météo-France: valutazione, orari, pause, acqua, attenzione ai lavoratori fragili; anche al chiuso",
         "https://conseil-etat.fr/avis-consultatifs/analyses-des-sections-consultatives/eclairage-decret-n-2025-482-du-27-mai-2025-proteger-la-sante-des-travailleurs-lors-des-episodes-de-canicule-des-mesures-renforcees-en-droit"),
        ("Pesticidi e malattie professionali", "Francia, Parkinson in tabella per gli agricoltori (2012) e Fondo per le vittime dei pesticidi (2020)", "indennizzo senza dover provare la colpa; 1.044 domande nel 2025, 20 per bambini esposti in gravidanza",
         U["fivp"]),
        ("Generazioni future", "Galles, Well-being of Future Generations (Wales) Act 2015", "un commissario indipendente per le generazioni future e obblighi di valutazione per gli enti pubblici",
         "https://www.futuregenerations.wales/about-us/future-generations-act/"),
        ("Strade scolastiche", "Milano e Roma, simulazione su circa 2.000 scuole", "meno 6% di NO2 al mese in media, fino a meno 20% in alcune scuole",
         U["unimi"]),
        ("Terra dei fuochi", "Corte EDU, misure imposte all'Italia", "monitoraggio indipendente e piattaforma unica dei dati: un modello di trasparenza applicabile a tutti i SIN",
         "https://www.commissariobonificadiscariche.governo.it/media/4lqp0y5l/cedu_judgment-cannavacciuolo-v-italy_30012025.pdf"),
    ]
    _salva_tab([{"misura": a, "dove": b, "risultato_o_contenuto": c, "url": d} for a, b, c, d in r], "03g_cosa_funziona",
               "fonti ufficiali e studi (vedi colonna url)", "vedi colonna url", "sintesi; le valutazioni d'impatto mancano per quasi tutte le misure")


def raw_pdf() -> None:
    """Salva in dati/raw/ i PDF principali, dove il sito lo consente (non blocca lo script se fallisce)."""
    for url, nome in [(U["marinaccio"], "03g_inail_marinaccio_2026.pdf"), (U["wl2025"], "03g_worklimate_2025.pdf"),
                      (U["wl2026"], "03g_worklimate_2026.pdf"), (U["bisceglia"], "03g_bisceglia_taranto.pdf"),
                      (U["taranto2012"], "03g_iss_taranto_2012.pdf"), (U["ispra_sin"], "03g_ispra_sin_2024.pdf"),
                      (U["unimi"], "03g_unimi_strade_scolastiche.pdf"), (U["bressan"], "03g_bressan_2022.pdf"),
                      (U["ecos_dp"], "03g_ecoscienza_dibattito_pubblico.pdf")]:
        try:
            scarica(url, nome)
        except Exception as e:
            print(f"PDF non scaricato: {nome} ({e.__class__.__name__})")


# --- 3. Stime -------------------------------------------------------------------------------------------------

def stime(inq: pd.DataFrame, pm: pd.DataFrame, asm: pd.DataFrame, part: pd.DataFrame) -> None:
    righe = []
    a = max(inq.time.astype(int))
    tot = _v(inq, geo="IT", hhcomp="TOTAL", rskpovth="TOTAL", time=a)
    pov = _v(inq, geo="IT", hhcomp="TOTAL", rskpovth="B_60", time=a)
    figli = _v(inq, geo="IT", hhcomp="DCH", rskpovth="TOTAL", time=a)
    figli_pov = _v(inq, geo="IT", hhcomp="DCH", rskpovth="B_60", time=a)
    eu = _v(inq, geo="EU27_2020", hhcomp="TOTAL", rskpovth="TOTAL", time=a)
    for k, v in [("tutti", tot), ("poveri", pov), ("famiglie con figli", figli), ("famiglie con figli povere", figli_pov), ("UE, tutti", eu)]:
        righe.append({"stima": f"persone che dichiarano inquinamento nella zona, {k} ({a})", "valore": v, "unita": "%", "ipotesi": "lettura diretta ilc_mddw02"})
    ap = max(pm[pm.geo == "IT"].time.astype(int))
    n = _v(pm, geo="IT", unit="NR", time=ap)
    rt = _v(pm, geo="IT", unit="RT", time=ap)
    rte = _v(pm, geo="EU27_2020", unit="RT", time=ap)
    righe.append({"stima": f"morti premature da PM2,5 in Italia ({ap})", "valore": n, "unita": "n.", "ipotesi": "AEA via Eurostat"})
    if rt and rte:
        righe.append({"stima": f"morti da PM2,5 per 100.000 abitanti: Italia su UE ({ap})", "valore": round(rt / rte, 2), "unita": "rapporto", "ipotesi": ""})
    aa = max(asm.time.astype(int))
    q1 = _v(asm, geo="IT", age="TOTAL", quant_inc="QU1", time=aa)
    q5 = _v(asm, geo="IT", age="TOTAL", quant_inc="QU5", time=aa)
    if q1 and q5:
        righe.append({"stima": f"asma dichiarata (15+): quinto più povero su quinto più ricco ({aa})", "valore": round(q1 / q5, 2), "unita": "rapporto",
                      "ipotesi": "non standardizzato per età: i poveri in Italia sono più giovani della media, quindi il divario è sottostimato più che gonfiato"})
    tp = max(part.time.astype(int))
    for g in ["IT", "EU27_2020"]:
        p1 = _v(part, geo=g, acl00="AC43A", quant_inc="QU1", time=tp)
        p5 = _v(part, geo=g, acl00="AC43A", quant_inc="QU5", time=tp)
        pt = _v(part, geo=g, acl00="AC43A", quant_inc="TOTAL", time=tp)
        righe.append({"stima": f"cittadinanza attiva {g} {tp}: totale / quinto più povero / quinto più ricco", "valore": f"{pt} / {p1} / {p5}", "unita": "%", "ipotesi": "ilc_scp20, AC43A"})
    # Caldo e lavoro: quanto costerebbe una CIG/CISOA per caldo permanente e piena.
    # Ipotesi: 1,2 mln di lavoratori esposti (edilizia operai ~0,9 mln + agricoli dipendenti ~1 mln, di cui metà esposti nei giorni critici)
    # × 6-10 mezze giornate di sospensione l'anno × 4 ore × 10 €/ora di integrazione (80% di una paga oraria di circa 12-13 €) + contributi figurativi 30%.
    lo = 1.2e6 * 6 * 4 * 10 * 1.3 / 1e9
    hi = 1.2e6 * 10 * 4 * 10 * 1.3 / 1e9
    righe.append({"stima": "costo di una CIG/CISOA per caldo permanente usata pienamente", "valore": f"{lo:.2f}-{hi:.2f}", "unita": "mld €/anno",
                  "ipotesi": "1,2 mln di lavoratori esposti; 6-10 mezze giornate l'anno; 10 €/ora; +30% contributi figurativi. Oggi si stanziano 15 mln: "
                             "l'uso effettivo è molto più basso del potenziale"})
    # SENTIERI: decessi in eccesso per 100.000 residenti
    righe.append({"stima": "decessi in eccesso l'anno nei comuni SENTIERI per 100.000 residenti", "valore": round(1668 / 6.2e6 * 1e5, 1), "unita": "per 100.000",
                  "ipotesi": "1.668 decessi l'anno su 6,2 mln di residenti; l'eccesso non è tutto dovuto all'inquinamento (anche lavoro e povertà)"})
    _salva_tab(righe, "03g_stime_gruppi", "elaborazione GovernAI su Eurostat, SENTIERI, Worklimate", "",
               "[Stima]: le ipotesi sono nella colonna ipotesi")


def main() -> int:
    inq = inquinamento_percepito()
    pm = morti_pm25()
    asm = asma()
    pesticidi()
    part = partecipazione()
    cifre()
    norme()
    cosa_funziona()
    raw_pdf()
    stime(inq, pm, asm, part)
    print("Serie 03g salvate.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
