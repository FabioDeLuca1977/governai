"""Area 06 (Salute), secondo giro sull'equità: quanto guadagni. Spesa sanitaria privata e farmaci.

Completa 06c_sanita_accesso.py (rinunce per quinto, ticket, detrazione per reddito, ALPI) senza ripeterlo.

Che cosa misura:
1. Spesa di tasca propria (HF3) e regimi volontari (HF2: assicurazioni, fondi, imprese) in % della spesa corrente,
   euro e PPS per abitante, Italia e paesi di confronto (Eurostat hlth_sha11_hf).
2. Spesa di tasca propria in % dei consumi finali delle famiglie (HF3 / nama_10_fcs P31_S14): è l'indicatore che
   l'OCSE usa in Health at a Glance, ricalcolato qui sui dati Eurostat.
3. Rinuncia per motivi economici per tipo di cura (visite, dentista, salute mentale, farmaci prescritti) e quinto di
   reddito, EHIS 2019 (Eurostat hlth_ehis_un2i). È l'unica fonte che misura la rinuncia ai FARMACI per reddito.
4. Rinuncia a cure mediche per costo per regione (Eurostat hlth_silc_08_r, EU-SILC, NUTS 2), 2021-2025.
5. Spesa delle famiglie per la salute per regione (ISTAT, Spese per consumi delle famiglie 2025, tavole allegate,
   prospetto 2), accanto alla rinuncia per costo.
6. Farmaci (AIFA, Rapporto OsMed 2025, luglio 2026; trascritto dal PDF):
   - spesa a carico dei cittadini 2019-2025 per voce (tab. 1.3.1);
   - compartecipazione per regione 2025: ticket fisso e differenza di prezzo rispetto al generico (tab. 1.3.3),
     con il valore per abitante calcolato sulla popolazione Eurostat (demo_r_d2jan).
7. Cifre trascritte da PDF e pagine web (06e_cifre_trascritte), con fonte e URL per ogni cifra.
8. Stime GovernAI per le azioni candidate (06e_stime_azioni), con ipotesi esplicite.

Esecuzione: python 06e_sanita_spesa_privata.py   (dalla cartella dati/script; su Windows con PYTHONIOENCODING=utf-8)
Scrive dati/serie/06e_*.csv, registro _registro_06e.csv; copie dei file grezzi in dati/raw/06e_*.
"""
from __future__ import annotations

import sys

import pandas as pd

from fonti import eurostat, salva, scarica

AREA = "06e"
GEO = ["IT", "EU27_2020", "DE", "FR", "ES", "PT", "EL", "BE", "AT"]

URL_OSMED = "https://www.aifa.gov.it/documents/20142/3941839/AIFA_Rapporto_OsMed_2025.pdf"
URL_ISTAT_TAV = "https://www.istat.it/wp-content/uploads/2026/10/SR-Spese-2025_Tavole-allegate.xlsx"
URL_ISTAT_REP = "https://www.istat.it/wp-content/uploads/2026/10/REPORT_Spese-per-consumi-2025.docx.pdf"
URL_OMS = "https://iris.who.int/server/api/core/bitstreams/66f86dc3-7d83-4745-ace0-c1aacfec6a26/content"
URL_CDC = ("https://documenti.camera.it/leg19/documentiAcquisiti/COM05/Audizioni/"
           "leg19.com05.Audizioni.Memoria.PUBBLICO.ideGes.102541.14-10-2026-10-37-55.681.pdf")
URL_OCPI = ("https://osservatoriocpi.unicatt.it/pubblicazioni/2025/"
            "il-ruolo-dei-fondi-sanitari-integrativi-nel-sistema-sanitario-italiano.html")
URL_OMS_BRIEF_RP = "https://www.who.int/europe/publications/i/item/9789289062367"
URL_OMS_BRIEF_CAP = "https://www.who.int/europe/publications/i/item/9789289061858"
URL_OMS_BRIEF_EE = "https://www.who.int/europe/publications/i/item/9789289061780"
URL_OMS_BRIEF_FI = "https://www.who.int/europe/publications/i/item/9789289061971"
URL_OMS_NEWS = ("https://www.who.int/italy/news/item/"
                "18-12-2025-new-who-europe-briefs-show-how-countries-are-improving-affordable-access-to-health-care")
URL_RSF = "https://www.mef.gov.it/ministero/commissioni/red_spe_fis/ (Rapporto 2025, copia in dati/raw/01_mef_rapporto_spese_fiscali_2025.pdf)"
URL_RGS = ("https://finanze.regione.emilia-romagna.it/documenti-di-finanza/"
           "mef-monitoraggio-spesa-sanitaria-2024-rapporto-11-dic-2024.pdf/@@download/file")
URL_ALPI = "https://www.camera.it/temiap/2025/07/14/OCD177-8245.pdf"
URL_HAAG = "https://healthsystemsfacts.org/italy/italy-health-system-expenditures/"

# Ordine delle regioni come nelle tabelle AIFA, con il codice NUTS 2
REG = [("Piemonte", "ITC1"), ("Valle d'Aosta", "ITC2"), ("Lombardia", "ITC4"), ("Bolzano", "ITH1"),
       ("Trento", "ITH2"), ("Veneto", "ITH3"), ("Friuli-Venezia Giulia", "ITH4"), ("Liguria", "ITC3"),
       ("Emilia-Romagna", "ITH5"), ("Toscana", "ITI1"), ("Umbria", "ITI2"), ("Marche", "ITI3"), ("Lazio", "ITI4"),
       ("Abruzzo", "ITF1"), ("Molise", "ITF2"), ("Campania", "ITF3"), ("Puglia", "ITF4"), ("Basilicata", "ITF5"),
       ("Calabria", "ITF6"), ("Sicilia", "ITG1"), ("Sardegna", "ITG2")]
MACRO = {"ITC": "Nord", "ITH": "Nord", "ITI": "Centro", "ITF": "Sud e Isole", "ITG": "Sud e Isole"}

# AIFA OsMed 2025, tab. 1.3.3: spesa lorda convenzionata, ticket fisso, quota sul prezzo di riferimento (milioni, 2025)
OSMED_REG = [(645.3, 0.6, 55.8), (17.8, 1.4, 1.6), (1894.7, 142.1, 138.1), (61.8, 5.0, 6.2), (80.1, 0.2, 6.9),
             (676.7, 61.2, 66.9), (189.9, 0.0, 17.4), (243.1, 21.3, 23.7), (615.8, 32.4, 63.8), (530.6, 0.4, 49.0),
             (138.5, 0.1, 15.9), (265.6, 0.2, 29.0), (1018.6, 17.0, 136.7), (240.8, 6.1, 26.4), (57.2, 3.0, 6.7),
             (1049.8, 80.5, 127.6), (732.8, 44.8, 82.2), (108.2, 0.1, 13.0), (368.0, 14.1, 43.3),
             (832.9, 50.2, 105.6), (295.7, 0.2, 27.8)]
OSMED_ITALIA = (10063.9, 480.8, 1043.7)

# AIFA OsMed 2025, tab. 1.3.1: spesa farmaceutica a carico dei cittadini, milioni di euro
OSMED_PRIVATA = {
    "Ticket fisso regionale (ricetta o confezione)": [459, 409, 398, 417, 424, 441, 481],
    "Differenza di prezzo rispetto al prezzo di riferimento (generico)": [1123, 1078, 1083, 1084, 1057, 1061, 1044],
    "Acquisto privato di farmaci di fascia A": [1544, 1528, 1644, 1908, 1410, 1486, 1727],
    "Fascia C con ricetta": [3066, 3269, 3466, 3523, 3839, 3652, 3924],
    "Automedicazione (SOP e OTC) in farmacia": [2392, 2134, 2337, 2661, 2941, 2992, 3187],
    "Esercizi commerciali (parafarmacie, GDO)": [259, 250, 287, 326, 368, 364, 384],
    "Totale spesa a carico dei cittadini": [8843, 8668, 9215, 9919, 10039, 9996, 10747],
    "Spesa farmaceutica territoriale pubblica": [12244, 11875, 11878, 12615, 12998, 13776, 14253],
}
ANNI_OSMED = list(range(2019, 2026))


def popolazione(anno: str = "2025") -> pd.Series:
    d = eurostat("demo_r_d2jan", geo=[n for _, n in REG], sex="T", age="TOTAL", unit="NR", time=anno)
    return d.set_index("geo")["valore"]


def oop_paesi() -> pd.DataFrame:
    d = eurostat("hlth_sha11_hf", since="2015", geo=GEO, icha11_hf=["HF3", "HF2", "HF21", "HF23", "HF1"],
                 unit=["PC_CHE", "EUR_HAB", "PPS_HAB", "MIO_EUR"])
    d = d[["icha11_hf", "unit", "geo", "time", "valore", "flag"]]
    d.attrs.update(url=d.attrs.get("url", ""))
    return d


def oop_consumi(oop: pd.DataFrame) -> pd.DataFrame:
    """HF3 in % della spesa per consumi finali delle famiglie (stesso concetto dell'indicatore OCSE)."""
    n = eurostat("nama_10_fcs", since="2015", geo=GEO, na_item="P31_S14", unit="CP_MEUR")
    h = oop[(oop.icha11_hf == "HF3") & (oop.unit == "MIO_EUR")][["geo", "time", "valore"]]
    m = h.merge(n[["geo", "time", "valore"]], on=["geo", "time"], suffixes=("_oop_mln", "_consumi_mln"))
    m["oop_pc_consumi"] = (100 * m["valore_oop_mln"] / m["valore_consumi_mln"]).round(2)
    m.attrs["url"] = n.attrs["url"]
    return m.sort_values(["geo", "time"])


def rinuncia_tipo() -> pd.DataFrame:
    d = eurostat("hlth_ehis_un2i", geo=["IT", "EU27_2020"], sex="T", age="TOTAL")
    p = d.pivot_table(index=["hlthcare", "geo"], columns="quant_inc", values="valore").reset_index()
    p["rapporto_q1_q5"] = (p["QU1"] / p["QU5"]).round(1)
    p["tipo"] = p["hlthcare"].map({"TOTAL": "qualsiasi cura", "HC_MED": "visite mediche", "HC_DENT": "dentista",
                                   "HC_MENT": "salute mentale", "MG_PMEDS": "farmaci prescritti"})
    p.attrs["url"] = d.attrs["url"]
    return p


def rinuncia_regioni(pop: pd.Series) -> pd.DataFrame:
    d = eurostat("hlth_silc_08_r", since="2021", reason=["TXP", "TXP_TFAR_WLIST", "WLIST"], unit="PC")
    d = d[d.geo.isin([n for _, n in REG])]
    p = d.pivot_table(index="geo", columns=["reason", "time"], values="valore")
    out = pd.DataFrame({"regione": [r for r, _ in REG], "nuts2": [n for _, n in REG]})
    for (reason, t) in p.columns:
        out[f"{reason}_{t}"] = out["nuts2"].map(p[(reason, t)])
    out["costo_media_2024_2025"] = out[["TXP_2024", "TXP_2025"]].mean(axis=1).round(2)
    out["macroarea"] = out["nuts2"].str[:3].map(MACRO)
    out.attrs["url"] = d.attrs["url"]
    return out


def spesa_famiglie_regioni() -> pd.DataFrame:
    p = scarica(URL_ISTAT_TAV, "06e_istat_spese_2025_tavole.xlsx")
    x = pd.read_excel(p, sheet_name="PROSPETTO 2", header=None)
    nomi = {"Valle d’Aosta/ Vallée d’Aoste": "Valle d'Aosta", "- Bolzano/ Bozen": "Bolzano", "- Trento": "Trento"}
    euro = x.iloc[4:27, [0, 2, 11]].copy()
    euro.columns = ["regione", "spesa_media_mensile", "salute_euro_mese"]
    quota = x.iloc[34:57, [0, 11]].copy()
    quota.columns = ["regione", "salute_pc_spesa"]
    euro["regione"] = euro["regione"].str.strip().replace(nomi)
    quota["regione"] = quota["regione"].str.strip().replace(nomi)
    m = euro.merge(quota, on="regione")
    m = m[m.regione != "Trentino-Alto Adige/ Südtirol"]
    for c in ["spesa_media_mensile", "salute_euro_mese", "salute_pc_spesa"]:
        m[c] = pd.to_numeric(m[c], errors="coerce").round(2)
    return m.reset_index(drop=True)


def farmaci_privata() -> pd.DataFrame:
    r = []
    for voce, vals in OSMED_PRIVATA.items():
        for a, v in zip(ANNI_OSMED, vals):
            r.append({"voce": voce, "anno": a, "mln_euro": v})
    d = pd.DataFrame(r)
    w = d.pivot(index="voce", columns="anno", values="mln_euro")
    w["var_2019_2025_pc"] = (100 * (w[2025] / w[2019] - 1)).round(1)
    return w.reset_index()


def farmaci_regioni(pop: pd.Series, rin: pd.DataFrame) -> pd.DataFrame:
    d = pd.DataFrame([{"regione": r, "nuts2": n, "spesa_lorda_conv_mln": a, "ticket_fisso_mln": b,
                       "differenza_generico_mln": c} for (r, n), (a, b, c) in zip(REG, OSMED_REG)])
    d["popolazione_2025"] = d["nuts2"].map(pop)
    d["ticket_fisso_pro_capite"] = (1e6 * d["ticket_fisso_mln"] / d["popolazione_2025"]).round(2)
    d["differenza_generico_pro_capite"] = (1e6 * d["differenza_generico_mln"] / d["popolazione_2025"]).round(2)
    d["compartecipazione_pro_capite"] = d["ticket_fisso_pro_capite"] + d["differenza_generico_pro_capite"]
    d["differenza_generico_pc_spesa_lorda"] = (100 * d["differenza_generico_mln"] / d["spesa_lorda_conv_mln"]).round(1)
    d["applica_ticket_fisso"] = d["ticket_fisso_mln"] >= 1.0
    d["macroarea"] = d["nuts2"].str[:3].map(MACRO)
    d = d.merge(rin[["nuts2", "costo_media_2024_2025"]], on="nuts2", how="left")
    tot = d[["spesa_lorda_conv_mln", "ticket_fisso_mln", "differenza_generico_mln"]].sum().round(1)
    print("controllo somme OsMed tab. 1.3.3:", tuple(tot), "contro", OSMED_ITALIA)
    return d


def cifre_trascritte() -> pd.DataFrame:
    r = [
        # AIFA OsMed 2025
        ("farmaci_spesa_totale_2025", 39.0, "mld euro", "2025", "AIFA OsMed 2025, sintesi (spesa farmaceutica totale pubblica e privata; 1,7% del PIL)", URL_OSMED),
        ("farmaci_spesa_privata_totale_2025", 10.8, "mld euro", "2025", "AIFA OsMed 2025, par. 1.1 (comprende la compartecipazione)", URL_OSMED),
        ("farmaci_compartecipazione_totale_2025", 1524, "mln euro", "2025", "AIFA OsMed 2025, tab. 1.3.1 (25,86 euro pro capite; 15,1% della convenzionata lorda)", URL_OSMED),
        ("farmaci_differenza_generico_pro_capite_italia", 17.71, "euro pro capite", "2025", "AIFA OsMed 2025, tab. 2.1.4-2.1.5 (68,5% della compartecipazione)", URL_OSMED),
        ("farmaci_differenza_generico_pro_capite_sud_isole", 22.35, "euro pro capite", "2025", "AIFA OsMed 2025, par. 2.1 e 6.3", URL_OSMED),
        ("farmaci_differenza_generico_pro_capite_centro", 19.43, "euro pro capite", "2025", "AIFA OsMed 2025, par. 2.1 e 6.3", URL_OSMED),
        ("farmaci_differenza_generico_pro_capite_nord", 13.73, "euro pro capite", "2025", "AIFA OsMed 2025, par. 2.1 e 6.3", URL_OSMED),
        ("farmaci_differenza_generico_pro_capite_campania", 24.42, "euro pro capite", "2025", "AIFA OsMed 2025, par. 6.3 (massimo)", URL_OSMED),
        ("farmaci_differenza_generico_pro_capite_lazio", 24.16, "euro pro capite", "2025", "AIFA OsMed 2025, par. 2.1", URL_OSMED),
        ("farmaci_differenza_generico_pro_capite_basilicata", 24.13, "euro pro capite", "2025", "AIFA OsMed 2025, par. 2.1", URL_OSMED),
        ("farmaci_differenza_generico_pro_capite_bolzano", 12.32, "euro pro capite", "2025", "AIFA OsMed 2025, par. 6.3 (minimo)", URL_OSMED),
        ("farmaci_equivalenti_quota_spesa_brevetto_scaduto_nord", 41.2, "%", "2025", "AIFA OsMed 2025, par. 2.1 (quota dei generici unbranded sulla spesa per farmaci a brevetto scaduto)", URL_OSMED),
        ("farmaci_equivalenti_quota_spesa_brevetto_scaduto_centro", 29.4, "%", "2025", "AIFA OsMed 2025, par. 2.1", URL_OSMED),
        ("farmaci_equivalenti_quota_spesa_brevetto_scaduto_sud", 23.3, "%", "2025", "AIFA OsMed 2025, par. 2.1 (Campania, Calabria, Sicilia 19-23%; Trento e Lombardia 45%)", URL_OSMED),
        ("farmaci_equivalenti_quota_consumi_nord", 46, "%", "2025", "AIFA OsMed 2025, par. 2.1 (media nazionale 36%)", URL_OSMED),
        ("farmaci_equivalenti_quota_spesa_classeA_italia", 23.5, "%", "2025", "AIFA OsMed 2025, par. 2.1 (consumi 32,1%; brevetto scaduto 72,9% della spesa e 88,1% dei consumi)", URL_OSMED),
        ("farmaci_equivalenti_quota_spesa_territoriale_confronto_ue10_italia", 47.6, "%", "2025", "AIFA OsMed 2025, par. 1.8 (media 10 paesi 49,9%; Italia quartultima; consumi 57,8%, penultima)", URL_OSMED),
        ("regioni_senza_ticket_fisso_farmaci", 9, "regioni", "2025", "AIFA OsMed 2025, par. 6.3 (Piemonte, Trento, FVG, Toscana, Umbria, Marche, Basilicata, Sardegna; il testo ne elenca 8); Emilia-Romagna lo introduce nel 2025", URL_OSMED),
        ("farmaci_classeA_privato_variazione_2025", 16.2, "%", "2025", "AIFA OsMed 2025, tab. 1.3.1 (1.727 mln; confezioni +1,7%)", URL_OSMED),
        ("farmaci_classeC_ricetta_variazione_2025", 7.4, "%", "2025", "AIFA OsMed 2025, tab. 1.3.1 (3.924 mln; confezioni -0,5%: cresce il prezzo, non la quantità)", URL_OSMED),
        ("farmaci_spesa_privata_pro_capite_sud", 152.3, "euro pro capite", "2025", "AIFA OsMed 2025, tab. 1.3.7 (Italia 156,4)", URL_OSMED),
        # ISTAT spese per consumi
        ("istat_spesa_salute_famiglia_mese_2025", 113.18, "euro al mese", "2025", "ISTAT, Spese per consumi delle famiglie 2025, prospetto A (116,22 nel 2024)", URL_ISTAT_REP),
        ("istat_spesa_salute_quota_2025", 4.07, "% della spesa", "2025", "ISTAT, tavole allegate, prospetto 1", URL_ISTAT_TAV),
        ("istat_famiglie_che_hanno_cambiato_acquisti_sanita_2025", 25.4, "% delle famiglie", "2025", "ISTAT, Spese per consumi 2025 (74,6% non ha cambiato comportamenti, era 78,6% nel 2024)", URL_ISTAT_REP),
        ("istat_spesa_salute_anziani_soli_quota", 5.4, "% della spesa", "2025", "ISTAT, Spese per consumi 2025 (104 euro al mese; coppie anziane 5,8%, 164 euro)", URL_ISTAT_REP),
        ("istat_spesa_salute_sud_euro_mese", 84.36, "euro al mese", "2025", "ISTAT, tavole allegate, prospetto 1 (Centro 134,65; Nord-est 124,82; Nord-ovest 116,68; Isole 99,23)", URL_ISTAT_TAV),
        # OMS Europa
        ("oms_quota_compartecipazione_evitabile_regioni_con_ticket", 65, "% della compartecipazione", "2023", "OMS Europa, Financial protection in Italy (2025), cap. 6 (da AIFA 2024)", URL_OMS),
        ("oms_generici_quota_valore_mercato_2021", 9, "%", "2021", "OMS Europa 2025 da OCSE 2025 (volume 27%; media OCSE26: 27% e 54%)", URL_OMS),
        ("oms_incentivo_farmacie_per_confezione_lista_trasparenza", 0.115, "euro", "2025", "OMS Europa 2025, cap. 6 (sostituisce l'incentivo ai soli generici)", URL_OMS),
        ("oms_prezzo_riferimento_sconto_minimo_su_originale", 20, "%", "", "OMS Europa 2025, tab. su compartecipazione farmaci", URL_OMS),
        # Corte dei conti, OCPI
        ("sha_regimi_volontari_2025", 7.0, "mld euro", "2025", "Corte dei conti, audizione DPFP 2026, ottobre 2026 (+10% sul 2024; 3,7% del finanziamento, era 3,4%; fonte ISTAT SHA)", URL_CDC),
        ("fondi_integrativi_numero_2023", 324, "fondi", "2023", "OCPI (Geraci, Turati), feb. 2025, su dati Ministero della salute (276 nel 2013; 13 di tipo A)", URL_OCPI),
        ("fondi_integrativi_iscritti_2023", 16.2, "mln", "2023", "OCPI 2025 su dati Ministero della salute (83% lavoratori; circa 8 mln dipendenti via welfare aziendale; pensionati 3%)", URL_OCPI),
        ("fondi_integrativi_risorse_erogate_2023", 3.2, "mld euro", "2023", "OCPI 2025 su dati Ministero della salute (circa due terzi per prestazioni già nei LEA)", URL_OCPI),
        ("fondi_integrativi_quota_prestazioni_extra_lea", 33, "%", "2023", "OCPI 2025 (soglia di legge 20%; di questa quota il 67% è dentista)", URL_OCPI),
        ("fondi_integrativi_deduzione_costo", 838.3, "mln euro", "2026", "MEF, Rapporto spese fiscali 2025, misura 232 (9,97 mln beneficiari)", URL_RSF),
        ("oocse_oop_pc_consumi_famiglie_italia_2023", 3.5, "% consumi famiglie", "2023", "OCSE Health at a Glance 2025, letto da sintesi secondaria (media OCSE 3,2%); confrontare con 06e_oop_consumi", URL_HAAG),
        # Esperienze estere (brief OMS dicembre 2025)
        ("estero_tetti_reddito_paesi", 4, "paesi", "2025", "OMS Europa, brief sui tetti legati al reddito: Austria, Belgio, Germania, Spagna; tetto automatico, per nucleo, mensile", URL_OMS_BRIEF_CAP),
        ("estero_finlandia_ticket_diabete_quota", 35, "% del prezzo", "2017", "OMS Europa, brief Finlandia: da 4,50 euro fissi a confezione al 35% del prezzo; più disagio e meno uso dei farmaci non insulinici", URL_OMS_BRIEF_FI),
    ]
    return pd.DataFrame(r, columns=["indicatore", "valore", "unita", "anno", "fonte", "url"])


def stime_azioni(fr: pd.DataFrame) -> pd.DataFrame:
    """Ordini di grandezza per le azioni candidate. Ipotesi nella colonna 'ipotesi'."""
    diff = OSMED_ITALIA[2] / 1000  # mld
    tick = OSMED_ITALIA[1] / 1000
    autom = (3187 + 384) / 1000
    r = [
        ("A1 generico di default: risparmio delle famiglie", round(diff * 0.3, 2), round(diff * 0.5, 2),
         "mld/anno a favore delle famiglie", "la differenza di prezzo (1,04 mld) cala del 30-50% se il farmaco al prezzo di riferimento è la scelta predefinita (al Sud la quota dei generici è metà del Nord)"),
        ("A1 costo pubblico (campagne, software farmacie, rimborso non sostituibili)", 0.01, 0.03, "mld/anno",
         "campagne e adeguamento software 5-10 mln; differenza pagata dal SSN quando il medico indica non sostituibilità per motivi clinici, 5-20 mln"),
        ("A2 abolizione del ticket fisso regionale sui farmaci", round(tick, 2), round(tick, 2), "mld/anno (costo)",
         "480,8 mln pagati nel 2025 in 12-13 regioni; nessun effetto sui consumi contato"),
        ("A2 versione solo ISEE sotto 25.000 euro", round(tick * 0.25, 2), round(tick * 0.4, 2), "mld/anno (costo)",
         "le famiglie con ISEE sotto 25.000 sono circa il 60% dei nuclei con ISEE, ma molte sono già esenti per età o patologia: quota del ticket fisso a carico 25-40%"),
        ("A4 copertura: niente detrazione per automedicazione (SOP e OTC)", 0.25, 0.40, "mld/anno (gettito)",
         "spesa 3,57 mld; quota portata in dichiarazione 45-60%; 19%; meno 10-15% per sovrapposizione con SF06"),
        ("A4 copertura: niente detrazione sul sovrapprezzo del marchio", round(diff * 0.5 * 0.19, 2), round(diff * 0.7 * 0.19, 2),
         "mld/anno (gettito)", "il Sistema TS conosce il codice AIC e il prezzo di riferimento; quota detratta 50-70% di 1,04 mld; il gettito cala se A1 funziona"),
        ("A5 copertura: contributo di solidarietà sui contributi ai fondi sanitari dal 10% al 15-20%", 0.10, 0.30,
         "mld/anno (gettito)", "contributi datoriali ai fondi sanitari 2,5-3,5 mld (le risorse erogate sono 3,2 mld); +5-10 punti; dato dei contributi non pubblicato"),
        ("A3 fascia C essenziale per ISEE basso e cronici", 0.08, 0.20, "mld/anno (costo)",
         "lista AIFA ristretta di farmaci di fascia C a uso cronico; 5-10% della spesa C con ricetta (3,9 mld), metà dei pazienti con ISEE basso o patologia"),
        ("A6 conto della spesa di tasca propria per fascia ISEE", 0.003, 0.008, "mld/anno (costo)",
         "elaborazioni Sistema TS, INPS (fascia ISEE) e ISTAT; nessun dato individuale esce dal Sistema TS"),
    ]
    return pd.DataFrame(r, columns=["azione", "min", "max", "unita", "ipotesi"])


def main() -> int:
    scarica(URL_OSMED, "06e_aifa_osmed_2025.pdf")
    scarica(URL_ISTAT_REP, "06e_istat_spese_consumi_2025.pdf")
    scarica(URL_OMS, "06e_oms_protezione_finanziaria_italia_2025.pdf")
    scarica(URL_CDC, "06e_cdc_audizione_dpfp2026.pdf")

    pop = popolazione()

    o = oop_paesi()
    salva(o, "06e_oop_paesi", "Eurostat hlth_sha11_hf (conti SHA)", o.attrs["url"],
          "HF3 tasca propria, HF2 regimi volontari, HF21 assicurazioni e fondi, HF23 imprese; % spesa corrente, euro e PPS per abitante, milioni",
          area=AREA)
    v = o[(o.unit == "PC_CHE") & (o.icha11_hf.isin(["HF3", "HF2"]))].pivot_table(index=["icha11_hf", "geo"], columns="time", values="valore")
    print("== HF3 e HF2 in % della spesa corrente\n", v.iloc[:, -4:].to_string())

    c = oop_consumi(o)
    salva(c, "06e_oop_consumi", "Eurostat hlth_sha11_hf (HF3) e nama_10_fcs (P31_S14)", c.attrs["url"],
          "[Stima] spesa di tasca propria in % dei consumi finali delle famiglie, come l'indicatore OCSE", area=AREA)
    print("\n== HF3 in % dei consumi delle famiglie\n", c.pivot(index="geo", columns="time", values="oop_pc_consumi").iloc[:, -4:].to_string())

    t = rinuncia_tipo()
    salva(t, "06e_rinuncia_tipo_quintili", "Eurostat hlth_ehis_un2i (EHIS 2019)", t.attrs["url"],
          "% delle persone con bisogno di cura che rinunciano per motivi economici, per tipo di cura e quinto di reddito; Italia con flag 'u' (bassa affidabilità) su alcune celle",
          area=AREA)
    print("\n== Rinuncia per motivi economici, EHIS 2019\n", t.to_string(index=False))

    rr = rinuncia_regioni(pop)
    salva(rr, "06e_rinuncia_costo_regioni", "Eurostat hlth_silc_08_r (EU-SILC)", rr.attrs["url"],
          "% persone 16+ con bisogno non soddisfatto di visita medica; TXP = troppo costoso; campioni regionali piccoli: usare la media di due anni",
          area=AREA)
    print("\n== Rinuncia per costo per regione\n", rr[["regione", "TXP_2024", "TXP_2025", "costo_media_2024_2025"]].to_string(index=False))

    sf = spesa_famiglie_regioni()
    sf = sf.merge(rr[["regione", "costo_media_2024_2025"]], on="regione", how="left")
    salva(sf, "06e_spesa_salute_famiglie_regioni", "ISTAT, Spese per consumi delle famiglie 2025, tavole allegate, prospetto 2",
          URL_ISTAT_TAV, "euro al mese per famiglia e % della spesa; con la rinuncia per costo EU-SILC 2024-2025", area=AREA)
    print("\n== Spesa per la salute per regione (ISTAT 2025)\n", sf.to_string(index=False))
    rho = sf.dropna()[["salute_euro_mese", "costo_media_2024_2025"]].corr(method="spearman").iloc[0, 1]
    print(f"[Stima] correlazione di rango tra spesa per la salute e rinuncia per costo: {rho:.2f}")

    fp = farmaci_privata()
    salva(fp, "06e_farmaci_spesa_privata", "AIFA, Rapporto OsMed 2025 (luglio 2026), tab. 1.3.1", URL_OSMED,
          "milioni di euro; trascritta dal PDF", area=AREA)
    print("\n== Farmaci a carico dei cittadini (mln)\n", fp.to_string(index=False))

    fr = farmaci_regioni(pop, rr)
    salva(fr, "06e_farmaci_compartecipazione_regioni", "AIFA, Rapporto OsMed 2025, tab. 1.3.3; popolazione Eurostat demo_r_d2jan 2025",
          URL_OSMED, "milioni 2025 trascritti; valori pro capite calcolati da GovernAI (differiscono di poco da quelli AIFA, che usa la popolazione ISTAT)",
          area=AREA)
    print("\n== Compartecipazione per regione\n", fr[["regione", "ticket_fisso_pro_capite", "differenza_generico_pro_capite",
                                                       "compartecipazione_pro_capite", "costo_media_2024_2025"]].to_string(index=False))
    rho2 = fr[["differenza_generico_pro_capite", "costo_media_2024_2025"]].corr(method="spearman").iloc[0, 1]
    print(f"[Stima] correlazione di rango tra differenza di prezzo pro capite e rinuncia per costo: {rho2:.2f}")

    ct = cifre_trascritte()
    salva(ct, "06e_cifre_trascritte", "AIFA, ISTAT, OMS Europa, Corte dei conti, OCPI, MEF, OCSE (indicata)", "vedi colonna url",
          "cifre lette nei documenti; la fonte secondaria è indicata", area=AREA)
    print(f"\n{len(ct)} cifre trascritte")

    st = stime_azioni(fr)
    salva(st, "06e_stime_azioni", "Elaborazione GovernAI su AIFA OsMed 2025, MEF, OCPI", URL_OSMED,
          "[Stima] ordini di grandezza; ipotesi in colonna", area=AREA)
    print("\n== Stime per le azioni candidate\n", st[["azione", "min", "max", "unita"]].to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
