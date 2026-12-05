"""Area 03 (ambiente): quanto pesano inquinamento e politiche ambientali secondo quanto guadagni.

Che cosa fa:
1. Scarica da Eurostat:
   - quota di persone che dichiarano inquinamento, sporcizia o altri problemi ambientali nella zona (ilc_mddw02)
     e rumore dai vicini o dalla strada (ilc_mddw01), per condizione di povertà (sotto o sopra il 60% della
     mediana): Eurostat non pubblica più queste voci per quinto di reddito; Italia, UE, Germania, Francia, Spagna;
   - le stesse voci per grado di urbanizzazione (ilc_mddw05, ilc_mddw04), Italia e UE;
   - morti premature attribuibili al PM2,5 (sdg_11_52), numero e tasso per 100.000 abitanti;
   - malattie respiratorie croniche dichiarate (asma, broncopneumopatie) per quinto di reddito (hlth_ehis_cd1i, EHIS 2019);
   - imposte ambientali pagate dalle famiglie e dalle imprese (env_ac_taxind2);
   - rifiuti urbani per abitante (env_wasmun).
2. Scarica da ISTAT (Indagine sulle spese delle famiglie, Coicop 2018) la spesa per raccolta dei rifiuti (TARI e
   tariffa, voce 04.4.2) e per l'acqua (04.4.1) per quinto di spesa equivalente, e calcola il peso sulla spesa.
3. Calcola [Stima]:
   - costo del bonus sociale rifiuti e peso della componente UR3 (6 euro fissi per utenza) per quinto;
   - emissioni per gruppo di reddito in Italia (World Inequality Lab, 2019) e rapporto tra gruppi;
   - gettito di un contributo di solidarietà più alto sull'aviazione privata.
4. Registra le cifre trascritte da documenti (EEA, ARERA, ISPRA, ISTAT, Cittadinanzattiva, WIL, CE Delft,
   Corte dei conti via stampa, Legambiente, Greenpeace, governo francese e olandese), con fonte e URL.

Esecuzione: python 03f_ambiente_redditi.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
L'ISTAT è lento: lo script può richiedere qualche minuto. Scrive dati/serie/03f_*.csv e _registro_03f.csv.
"""
from __future__ import annotations

import sys

import pandas as pd

from fonti import eurostat, istat, salva, scarica

AREA = "03f"
PAESI = ["IT", "EU27_2020", "DE", "FR", "ES"]
POV = {"A_60": "sopra la soglia di povertà", "B_60": "sotto la soglia di povertà", "TOTAL": "totale"}


# --- 1. Eurostat ----------------------------------------------------------------------------------------------

def problemi_zona() -> pd.DataFrame:
    """Inquinamento e rumore percepiti nella zona di residenza, per condizione di povertà."""
    out, urls = [], []
    for ds, voce in (("ilc_mddw02", "inquinamento, sporcizia o altri problemi ambientali"),
                     ("ilc_mddw01", "rumore dai vicini o dalla strada")):
        d = eurostat(ds, geo=PAESI, hhcomp="TOTAL", since="2010")
        d["voce"], d["dataset"] = voce, ds
        d["gruppo"] = d.rskpovth.map(POV)
        out.append(d[["dataset", "voce", "gruppo", "geo", "time", "valore", "flag"]])
        urls.append(d.attrs["url"])
    o = pd.concat(out, ignore_index=True)
    o.attrs["url"] = " ; ".join(urls)
    return o


def problemi_urbanizzazione() -> pd.DataFrame:
    out, urls = [], []
    for ds, voce in (("ilc_mddw05", "inquinamento, sporcizia o altri problemi ambientali"),
                     ("ilc_mddw04", "rumore dai vicini o dalla strada")):
        d = eurostat(ds, geo=["IT", "EU27_2020"], since="2019")
        urls.append(d.attrs["url"])
        d["voce"] = voce
        d["urbanizzazione"] = d.deg_urb.map({"DEG1": "città", "DEG2": "piccole città e periferie", "DEG3": "zone rurali"})
        d["gruppo"] = d.rskpovth.map(POV)
        out.append(d[["voce", "urbanizzazione", "gruppo", "geo", "time", "valore", "flag"]])
    o = pd.concat(out, ignore_index=True)
    o.attrs["url"] = " ; ".join(urls)
    return o


def morti_pm25() -> pd.DataFrame:
    d = eurostat("sdg_11_52", geo=PAESI, since="2005")
    d["misura"] = d.unit.map({"NR": "morti premature (numero)", "RT": "morti premature per 100.000 abitanti"})
    return d[["misura", "geo", "time", "valore", "flag"]].assign(time=lambda x: x.time.astype(int))


def respiratorie_quinti() -> pd.DataFrame:
    d = eurostat("hlth_ehis_cd1i", geo=["IT", "EU27_2020"], sex="T", hlth_pb=["ASTHMA", "CHR_LW_RES"],
                 age=["TOTAL", "Y15-64", "Y_GE65"], time="2019")
    d["malattia"] = d.hlth_pb.map({"ASTHMA": "asma", "CHR_LW_RES": "broncopneumopatie croniche (esclusa asma)"})
    return d[["malattia", "age", "quant_inc", "geo", "time", "valore", "flag"]]


def imposte_ambientali() -> pd.DataFrame:
    """Imposte ambientali: famiglie come consumatrici (EP_HH) contro attività economiche (TOTAL)."""
    d = eurostat("env_ac_taxind2", geo=["IT", "EU27_2020"], unit="MIO_EUR", nace_r2=["TOTAL", "EP_HH", "TOTAL_HH_NRES"],
                 since="2015")
    p = d.pivot_table(index=["geo", "tax", "time"], columns="nace_r2", values="valore").reset_index()
    p["quota_famiglie_pct"] = (p.EP_HH / p.TOTAL_HH_NRES * 100).round(1)
    p = p.rename(columns={"EP_HH": "famiglie_mln", "TOTAL": "imprese_mln", "TOTAL_HH_NRES": "totale_mln"})
    p["tax"] = p.tax.map({"ENV": "tutte le imposte ambientali", "NRG": "energia", "NRG_CO2": "energia: di cui CO2",
                          "POL": "inquinamento", "RES": "risorse", "TRA": "trasporti"})
    p.attrs["url"] = d.attrs["url"]
    p.attrs["aggiornato"] = d.attrs.get("aggiornato")
    return p


# --- 2. ISTAT: TARI e acqua per quinto di spesa ---------------------------------------------------------------

FLUSSO_ISTAT = "31_740_DF_DCCV_SPEMEFAM_COICOP_2018_7"
VOCI = {"ALL": "spesa totale", "0441": "acqua (fornitura)", "0442": "raccolta dei rifiuti (TARI o tariffa)"}
QUINTI = {"I_FIFL": "1° (spesa più bassa)", "II_FIFL": "2°", "III_FIFL": "3°", "IV_FIFL": "4°", "V_FIFH": "5°", "ALL": "totale"}


def tari_quinti() -> pd.DataFrame:
    d = istat(FLUSSO_ISTAT, since="2022", timeout=500)
    url = d.attrs["url"]
    d = d[d.COICOP_2018.astype(str).isin(VOCI) & d.TOT_EQUI_EXPEND_QUANTILE.isin(QUINTI)
          & (d.DATA_TYPE == "SPESA_MEDIA") & (d.HOUSEHOLD_TYPOLOGY == "HH") & (d.NUMBER_HOUSEHOLD_COMP == "TOT")]
    p = d.pivot_table(index=["TIME_PERIOD", "TOT_EQUI_EXPEND_QUANTILE"], columns="COICOP_2018", values="OBS_VALUE").reset_index()
    out = []
    for v in ("0441", "0442"):
        x = p[["TIME_PERIOD", "TOT_EQUI_EXPEND_QUANTILE"]].copy()
        x.columns = ["anno", "quinto"]
        x["voce"] = VOCI[v]
        x["euro_mese"] = p[v].round(2)
        x["euro_anno"] = (p[v] * 12).round(0)
        x["quota_spesa_totale_pct"] = (p[v] / p["ALL"] * 100).round(2)
        out.append(x)
    o = pd.concat(out, ignore_index=True)
    o["quinto"] = o.quinto.map(QUINTI)
    o.attrs["url"] = url
    return o


# --- 3. Stime ---------------------------------------------------------------------------------------------------

def stima_bonus_rifiuti(t: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """[Stima] Costo del bonus sociale rifiuti e peso della componente UR3 fissa.

    Ipotesi: 4 milioni di nuclei (ARERA, 31/7/2025); TARI media del primo quinto di spesa (ISTAT, ultimo anno);
    utenze TARI tra 30 e 36 milioni (26,4 milioni di famiglie più seconde case e utenze non domestiche: da verificare).
    """
    ult = t[(t.anno == t.anno.max()) & (t.voce.str.startswith("raccolta"))].set_index("quinto")
    tari_q1 = ult.loc["1° (spesa più bassa)", "euro_anno"]
    righe = []
    for n, nome in ((4.0, "platea ARERA (ISEE ≤ 9.530 o ≤ 20.000 con 4 figli)"),):
        righe.append({"voce": f"costo annuo del bonus, {nome}", "basso_mld": round(n * 1e6 * 0.25 * tari_q1 * 0.9 / 1e9, 2),
                      "alto_mld": round(n * 1e6 * 0.25 * 340 / 1e9, 2),
                      "ipotesi": f"25% di una TARI tra il 90% della media del 1° quinto ({tari_q1:.0f} euro) e la famiglia tipo Cittadinanzattiva (340 euro)"})
    righe.append({"voce": "gettito della componente UR3 (6 euro per utenza)", "basso_mld": round(30e6 * 6 / 1e9, 2),
                  "alto_mld": round(36e6 * 6 / 1e9, 2), "ipotesi": "30-36 milioni di utenze domestiche e non domestiche (da verificare)"})
    # Estensione graduale fino a ISEE 15.000 (come il buono energia di 03-P6)
    righe.append({"voce": "estensione graduale del bonus fino a ISEE 15.000 euro", "basso_mld": round(1.5e6 * 0.125 * tari_q1 / 1e9, 2),
                  "alto_mld": round(2.0e6 * 0.125 * 300 / 1e9, 2),
                  "ipotesi": "1,5-2 milioni di nuclei in più (come il bonus elettrico tra 2023 e 2025), sconto medio 12,5% (metà del 25%)"})
    o = pd.DataFrame(righe)
    # Peso della UR3 sulla spesa per quinto
    tot = ult["euro_anno"] / (ult["quota_spesa_totale_pct"] / 100)  # spesa totale annua per quinto
    ur3 = pd.DataFrame({"quinto": tot.index, "spesa_totale_anno": tot.round(0).values,
                        "ur3_su_spesa_per_mille": (6 / tot * 1000).round(3).values})
    return o, ur3


def emissioni_gruppi() -> pd.DataFrame:
    """Impronta di gas serra per gruppo di reddito, Italia 2019 (WIR 2022, tabella 2 della scheda Italia).
    Comprende consumi, spesa pubblica attribuita e investimenti: per i più ricchi pesano molto gli investimenti."""
    g = {"intera popolazione": 9.1, "50% più povero": 5.2, "40% centrale": 10.3, "10% più ricco": 23.8, "1% più ricco": 63.0}
    quota_pop = {"50% più povero": 0.5, "40% centrale": 0.4, "10% più ricco": 0.1}
    d = pd.DataFrame({"gruppo": list(g), "tCO2e_pro_capite": list(g.values())})
    d["volte_il_50pct_piu_povero"] = (d.tCO2e_pro_capite / 5.2).round(1)
    d["quota_emissioni_pct_stima"] = d.gruppo.map(lambda x: round(quota_pop[x] * g[x] / 9.1 * 100, 1) if x in quota_pop else None)
    d["nota"] = "[Stima] quota = quota di popolazione × emissioni pro capite / media; la somma non fa 100 per arrotondamenti della fonte"
    return d


def stima_aviazione_privata() -> pd.DataFrame:
    """[Stima] Contributo di solidarietà sull'aviazione privata e d'affari (aerei fino a 19 posti), modello francese 2025.

    Base: 55.624 partenze di jet privati dall'Italia nel 2022 (Greenpeace su dati CE Delft, da aggiornare con Eurocontrol).
    Passeggeri per volo: 2-3 (ipotesi; molti voli viaggiano vuoti o con 1-2 persone).
    Tariffa media netta (dopo i 10-200 euro dell'imposta erariale esistente sugli aerotaxi): 250-450 euro a passeggero,
    con prevalenza di voli europei (in Francia 420 euro per i jet in Europa: importo da verificare sul CIBS).
    Calo dei voli: 10-20%.
    """
    righe = []
    for nome, pax, tariffa, calo in (("basso", 2.0, 250, 0.20), ("alto", 3.0, 450, 0.10)):
        g = 55_624 * pax * tariffa * (1 - calo) / 1e9
        righe.append({"scenario": nome, "partenze": 55_624, "passeggeri_per_volo": pax, "euro_netti_per_passeggero": tariffa,
                      "calo_voli": calo, "gettito_mld": round(g, 3)})
    return pd.DataFrame(righe)


# --- 4. Cifre trascritte ----------------------------------------------------------------------------------------

def cifre_trascritte() -> pd.DataFrame:
    EEA_IND = "https://www.eea.europa.eu/en/analysis/indicators/income-related-environmental-inequalities-associated"
    EEA_BOD = "https://www.eea.europa.eu/en/analysis/publications/harm-to-human-health-from-air-pollution-burden-of-disease-status-2025"
    EUN = "https://www.eunews.it/en/2025/12/01/deaths-from-air-pollution-decrease-in-the-eu-italy-still-ranks-last/"
    ARERA = "https://www.arera.it/fileadmin/allegati/com_stampa/25/Comunicato_ARERA_-_Nuovo_bonus_rifiuti.pdf"
    ARERA_C = "https://www.arera.it/consumatori/bonus-sociale/bonus-sociale-per-disagio-economico/bonus-sociale-rifiuti-2-1"
    CITT = "https://www.teleborsa.it/News/2025/11/26/tari-sempre-piu-cara-in-testa-catania-con-602-euro-la-media-e-di-340-59.html"
    ISPRA = "https://www.isprambiente.gov.it/it/istituto-informa/comunicati-stampa/anno-2025/rifiuti-urbani-nel-2024"
    IFEL = "https://fondazioneifel.it/component/k2/item/download/5968_2c327982013e07550d07f9a9586042d9"
    ISTAT_U = "https://www.istat.it/comunicato-stampa/ambiente-urbano-anno-2024/"
    ISPRA_N = "https://indicatoriambientali.isprambiente.it/en/node/4950"
    WIR = "https://wir2022.wid.world/www-site/uploads/2021/12/CountrySheets_WorldInequalityReport2022_-WorldInequalityLab_7Dec.pdf"
    CED = "https://cedelft.eu/publications/health-costs-of-air-pollution-in-european-cities-and-the-linkage-with-transport/"
    ANSA = "https://ansa.it/english/news/2020/10/21/5-italian-cities-in-eu-top-ten-for-air-pollution-costs_c02e1641-7da9-46f8-b0d9-421b70ad0ab0.html"
    TOX = "https://pmc.ncbi.nlm.nih.gov/articles/PMC12473610"
    NC = "https://www.nature.com/articles/s41467-026-71523-8"
    FQ = "https://www.ilfattoquotidiano.it/2024/09/02/come-buttare-un-miliardo-in-dieci-anni-dai-rifiuti-campani-agli-hotel-sardi-ecco-quanto-ha-pagato-litalia-per-non-aver-rispettato-direttive-ue/7673875/"
    LEG = "https://www.agi.it/cronaca/news/2026-10-02/reati-ambientali-ecomafie-39346652/"
    LEG25 = "https://www.renewablematter.eu/rapporto-ecomafia-2025-reati-ambientali-in-crescita"
    GP = "https://www.greenpeace.org/italy/rapporto/17362/le-emissioni-dei-jet-privati-in-italia-e-in-europa/"
    FR = "https://www.ecologie.gouv.fr/sites/default/files/documents/ts_notice_fr_2026.pdf"
    NL = "https://www.rijksoverheid.nl/onderwerpen/luchtvaart/belasting-op-luchtvaart"
    AE = "https://agenziaentrate.gov.it/portale/documents/20143/5409668/Risposta+n.+393_2023.pdf/5e7e677d-6f0e-df2f-0ab4-53839be9359d"
    SB = "https://quifinanza.it/fisco-tasse/superbollo-governo-salvini-2026/1015856/"
    MASE = "https://it.motor1.com/news/776808/incentivi-auto-elettriche-2025-finiti/"
    ECO = "https://www.studiocataldi.it/guide_legali/fisco/ecotassa.asp"
    FRM = "https://www.service-public.gouv.fr/particuliers/actualites/A17079?lang=fr"
    SEN = "https://epiprev.it/newsletter/epidemiologia-prevenzione-2023-47-1-2-gennaio-aprile-suppl-1"
    SEN2 = "https://www.rinnovabili.it/clima-e-ambiente/inquinamento/si-continua-a-morire-di-contaminazione-presentato-il-sesto-rapporto-sentieri/"
    r = [
        # Aria: disuguaglianze tra regioni europee
        ("pm25_regioni_piu_povere_vs_ricche_2007", 19.5, "µg/m³ (ricche 15)", "2007", "EEA, indicatore 8° PAA n. 28 (NUTS3, quinto più povero vs più ricco per PIL pro capite)", EEA_IND),
        ("pm25_divario_regioni_povere", 33, "% in più circa", "2007-2023", "EEA, indicatore income-related environmental inequalities (pubbl. 12/11/2026): divario stabile, nessun progresso", EEA_IND),
        ("morti_no2_italia_2023", 9064, "n.", "2023", "EEA, Burden of disease 2025, via Eunews 1/12/2025 (prima nella UE)", EUN),
        ("morti_ozono_italia_2023", 11230, "n.", "2023", "EEA, Burden of disease 2025, via Eunews (seconda dopo la Germania)", EUN),
        ("morti_pm25_ue_2023", 182000, "n.", "2023", "EEA, Harm to human health from air pollution 2025 (UE27)", EEA_BOD),
        ("capoluoghi_oltre_oms_intermedio_pm25_2024", 74, "su 88", "2024", "ISTAT, Ambiente urbano 2024 (valore OMS intermedio 10 µg/m³)", ISTAT_U),
        ("capoluoghi_oltre_oms_intermedio_pm10_2024", 75, "su 95", "2024", "ISTAT, Ambiente urbano 2024 (20 µg/m³)", ISTAT_U),
        ("no2_torino_istruzione_alta", 55.56, "µg/m³ (bassa 53.54)", "2008-2011", "Costantino et al., Toxics 2025, coorti EPIC Torino e Varese: chi ha meno istruzione ha NO2 leggermente più basso", TOX),
        ("pm25_torino_istruzione_alta", 30.24, "µg/m³ (bassa 30.11)", "2008-2011", "Costantino et al., Toxics 2025: nessun gradiente chiaro sul PM2,5", TOX),
        # Rumore e verde
        ("popolazione_agglomerati_lnight_oltre_55db", 22, "%", "2022", "ISPRA, indicatore popolazione esposta al rumore (28% nel 2017)", ISPRA_N),
        ("verde_urbano_capoluoghi", 33.7, "m²/abitante", "2024", "ISTAT, Ambiente urbano 2024 (+5% dal 2015; 3% del territorio comunale)", ISTAT_U),
        ("citta_europee_con_accesso_3_30_300", 15, "% persone, meno del", "2026", "Nature Communications 2026 (Commissione europea e Univ. di Copenaghen, 862 città), via greenMe", NC),
        # Costi sanitari
        ("costo_sociale_aria_milano", 2843, "euro/abitante/anno", "2018", "CE Delft per EPHA 2020: perdita di benessere (morti premature valutate in denaro), non spesa delle famiglie", CED),
        ("costo_sociale_aria_padova", 2455, "euro/abitante/anno", "2018", "CE Delft per EPHA 2020", CED),
        ("costo_sociale_aria_citta_italiane", 1535, "euro/abitante/anno", "2018", "CE Delft per EPHA 2020, via ANSA (media città UE 1.276)", ANSA),
        # Rifiuti e TARI
        ("tari_famiglia_tipo_2025", 340, "euro/anno", "2025", "Cittadinanzattiva, Osservatorio prezzi e tariffe (3 persone, 100 m²), +3,3% sul 2024", CITT),
        ("tari_catania_2025", 602, "euro/anno", "2025", "Cittadinanzattiva (capoluogo più caro)", CITT),
        ("tari_cremona_2025", 196, "euro/anno", "2025", "Cittadinanzattiva (capoluogo meno caro)", CITT),
        ("tari_nord_2025", 290, "euro/anno", "2025", "Cittadinanzattiva (raccolta differenziata 73%); Centro 364, Sud 385 (differenziata 59%)", CITT),
        ("costo_gestione_rifiuti_pro_capite_2024", 214.4, "euro/abitante", "2024", "ISPRA, Rapporto rifiuti urbani 2025 (Nord 187,2; Centro 256,6; Sud 229,2)", ISPRA),
        ("rifiuti_urbani_pro_capite_2024", 507.7, "kg/abitante", "2024", "ISPRA, Rapporto rifiuti urbani 2025", ISPRA),
        ("raccolta_differenziata_2024", 67.7, "%", "2024", "ISPRA (Nord 74,2; Centro 63,2; Sud 60,2)", ISPRA),
        ("comuni_tariffa_puntuale_2022", 1072, "n.", "2022", "ISPRA, indagine 2022, via IFEL (7,7 mln abitanti); IFEL conta 1.117 comuni e 8,1 mln", IFEL),
        ("comuni_tariffa_puntuale_nordest_2022", 687, "n.", "2022", "IFEL, dati preliminari (49,4% dei comuni e 44,7% della popolazione del Nord-Est)", IFEL),
        ("bonus_rifiuti_nuclei_attesi", 4.0, "mln nuclei", "2026", "ARERA, comunicato 31/7/2025, delibera 355/2025/R/rif", ARERA),
        ("bonus_rifiuti_sconto", 25, "% della TARI", "2026", "ARERA, comunicato 31/7/2025", ARERA),
        ("bonus_rifiuti_soglia_isee", 9796, "euro (20.000 con 4+ figli)", "2026", "ARERA, pagina consumatori (9.530 nel comunicato 2025)", ARERA_C),
        ("componente_ur3", 6, "euro/utenza/anno", "2025", "ARERA, pagina consumatori e delibera 133/2025/R/rif", ARERA_C),
        # Emissioni per reddito
        ("ghg_italia_top1_2019", 63.0, "tCO2e/persona", "2019", "World Inequality Report 2022, scheda Italia, tab. 2 (consumi e investimenti)", WIR),
        ("ghg_italia_top10_2019", 23.8, "tCO2e/persona", "2019", "World Inequality Report 2022, scheda Italia", WIR),
        ("ghg_italia_middle40_2019", 10.3, "tCO2e/persona", "2019", "World Inequality Report 2022, scheda Italia", WIR),
        ("ghg_italia_bottom50_2019", 5.2, "tCO2e/persona", "2019", "World Inequality Report 2022, scheda Italia", WIR),
        # Aviazione privata e beni di lusso
        ("voli_jet_privati_partiti_italia_2022", 55624, "n.", "2022", "Greenpeace su dati CE Delft (4° paese in Europa, +61% sul 2021)", GP),
        ("co2_jet_privati_italia_2022", 266100, "t CO2", "2022", "Greenpeace su dati CE Delft", GP),
        ("imposta_aerotaxi_tratta_fino_100km", 10, "euro/passeggero", "2012-", "art. 16 c. 10-bis DL 201/2011; Agenzia delle entrate, risposta 393/2023 (100 euro fino a 1.500 km, 200 oltre: da verificare sul testo vigente)", AE),
        ("francia_tariffa_aviazione_affari_dal", 2025, "anno (1° marzo)", "2025", "Francia, art. 30 LF 2025, tariffa di solidarietà specifica per aerei d'affari fino a 19 posti; importi nella tabella della notice (immagine, da trascrivere)", FR),
        ("olanda_tassa_jet_privati_corti", 420, "euro/passeggero", "2030", "Paesi Bassi, dal 1/1/2030: 420 sotto 2.000 km, 1.015 medi, 2.100 oltre 5.500 km (aerei fino a 19 posti)", NL),
        ("superbollo_gettito_dichiarato", 250, "mln euro/anno", "2026", "dichiarazione del Ministro dei trasporti (17/9/2026), non verificata; altre stime 100-200", SB),
        ("bonus_auto_elettriche_2025_fondi", 597, "mln euro", "2025", "MASE: esauriti in circa 24 ore (22/10/2025); 11.000 euro con ISEE ≤30.000 in area urbana funzionale", MASE),
        ("ecotassa_auto_oltre_250g", 2500, "euro una tantum", "2025", "ecotassa L. 145/2018 c. 1042: 1.100 (161-175 g/km), 1.600 (176-200), 2.000 (201-250), 2.500 (oltre 250)", ECO),
        ("francia_malus_co2_massimo_2025", 70000, "euro una tantum", "2025", "Francia, malus dal 1/3/2025: soglia 113 g/km, massimo oltre 192 g/km; più malus sul peso", FRM),
        # Siti contaminati
        ("sentieri_siti_studiati", 46, "n.", "2013-2017", "ISS, Sesto Rapporto SENTIERI, Epidemiologia & Prevenzione 2023 suppl. 1: popolazioni spesso più deprivate", SEN),
        ("sentieri_morti_in_eccesso_anno", 1668, "n./anno", "2013-2017", "ISS, Sesto Rapporto SENTIERI (mortalità +2% rispetto alla regione), via Rinnovabili", SEN2),
        # Sanzioni
        ("multe_ue_discariche_abusive_fino_2022", 261.8, "mln euro", "2014-2022", "Corte dei conti, via Il Fatto Quotidiano 2/9/2024 (+10,2 per 2023-I sem. 2024)", FQ),
        ("multe_ue_rifiuti_campania_fino_2022", 311, "mln euro", "2015-2022", "Il Fatto Quotidiano 2/9/2024", FQ),
        ("multe_ue_acque_reflue_fino_2021", 142.8, "mln euro", "2018-2021", "Il Fatto Quotidiano 2/9/2024", FQ),
        ("multe_ue_tutte_2015_2022", 952, "mln euro", "2015-2022", "Il Fatto Quotidiano 2/9/2024 (tutte le procedure, anche non ambientali)", FQ),
        ("reati_ambientali_2025", 35735, "n.", "2025", "Legambiente, Ecomafia 2026, via AGI (-12%); illeciti amministrativi 77.895", LEG),
        ("illeciti_amministrativi_ambientali_2024", 69949, "n.", "2024", "Legambiente, Ecomafia 2025 (reati penali 40.590)", LEG25),
    ]
    return pd.DataFrame(r, columns=["dato", "valore", "unita", "periodo", "fonte", "url"])


DOCUMENTI = {
    "03f_arera_comunicato_bonus_rifiuti_2025.pdf": "https://www.arera.it/fileadmin/allegati/com_stampa/25/Comunicato_ARERA_-_Nuovo_bonus_rifiuti.pdf",
    "03f_wir2022_country_sheets.pdf": "https://wir2022.wid.world/www-site/uploads/2021/12/CountrySheets_WorldInequalityReport2022_-WorldInequalityLab_7Dec.pdf",
    "03f_francia_notice_tarif_solidarite_2026.pdf": "https://www.ecologie.gouv.fr/sites/default/files/documents/ts_notice_fr_2026.pdf",
}


def scarica_documenti() -> None:
    """Copia locale dei documenti da cui sono trascritte le cifre principali (dati/raw/, ignorata da git)."""
    for nome, url in DOCUMENTI.items():
        try:
            scarica(url, nome)
        except Exception as e:  # un documento irraggiungibile non deve fermare le serie
            print(f"attenzione: {nome} non scaricato ({e.__class__.__name__})")


def main() -> int:
    scarica_documenti()
    pz = problemi_zona()
    salva(pz, "03f_inquinamento_rumore_poverta", "Eurostat ilc_mddw02, ilc_mddw01", pz.attrs["url"],
          "% di persone che dichiarano il problema nella zona; per condizione di povertà (60% della mediana); EU-SILC", area=AREA)
    pu = problemi_urbanizzazione()
    salva(pu, "03f_inquinamento_rumore_urbanizzazione", "Eurostat ilc_mddw05, ilc_mddw04", pu.attrs["url"],
          "% di persone; per grado di urbanizzazione e condizione di povertà", area=AREA)
    mp = morti_pm25()
    salva(mp, "03f_morti_pm25", "Eurostat sdg_11_52 (dati EEA)", mp.attrs.get("url", ""), "morti premature attribuibili al PM2,5", area=AREA)
    rq = respiratorie_quinti()
    salva(rq, "03f_respiratorie_quinti", "Eurostat hlth_ehis_cd1i (EHIS 2019)", rq.attrs.get("url", ""),
          "% di persone che dichiarano la malattia; per quinto di reddito; non standardizzato per età", area=AREA)
    ia = imposte_ambientali()
    salva(ia, "03f_imposte_ambientali_chi_paga", "Eurostat env_ac_taxind2", ia.attrs["url"],
          "milioni di euro; famiglie come consumatrici (EP_HH) e attività economiche", area=AREA)
    wm = eurostat("env_wasmun", geo=PAESI, wst_oper="GEN", unit="KG_HAB", since="2010")
    salva(wm, "03f_rifiuti_urbani_pro_capite", "Eurostat env_wasmun", wm.attrs["url"], "kg per abitante", area=AREA)
    tq = tari_quinti()
    salva(tq, "03f_tari_acqua_quinti_istat", "ISTAT, Indagine sulle spese delle famiglie (Coicop 2018), quinti di spesa equivalente",
          tq.attrs["url"], "voce 04.4.2 raccolta dei rifiuti (TARI o tariffa) e 04.4.1 acqua; euro e quota della spesa totale", area=AREA)
    br, ur3 = stima_bonus_rifiuti(tq)
    salva(br, "03f_stima_bonus_rifiuti", "Elaborazione GovernAI su ARERA e ISTAT", "vedi 03f_cifre_trascritte",
          "[Stima] costo del bonus sociale rifiuti, gettito UR3, estensione graduale", area=AREA)
    salva(ur3, "03f_stima_ur3_quinti", "Elaborazione GovernAI su ARERA e ISTAT", "vedi 03f_tari_acqua_quinti_istat",
          "[Stima] peso dei 6 euro fissi della componente UR3 sulla spesa annua per quinto (per mille)", area=AREA)
    eg = emissioni_gruppi()
    salva(eg, "03f_emissioni_gruppi_reddito", "World Inequality Lab, World Inequality Report 2022, scheda Italia",
          "https://wir2022.wid.world/www-site/uploads/2021/12/CountrySheets_WorldInequalityReport2022_-WorldInequalityLab_7Dec.pdf",
          "tCO2e pro capite 2019 per gruppo di reddito; include investimenti; quota [Stima]", area=AREA)
    av = stima_aviazione_privata()
    salva(av, "03f_stima_aviazione_privata", "Elaborazione GovernAI su Greenpeace/CE Delft e tariffe francesi e olandesi",
          "vedi 03f_cifre_trascritte", "[Stima] gettito di un contributo di solidarietà sull'aviazione privata", area=AREA)
    ct = cifre_trascritte()
    salva(ct, "03f_cifre_trascritte", "EEA, ARERA, ISPRA, ISTAT, IFEL, Cittadinanzattiva, WIL, CE Delft, Legambiente, Greenpeace e altri",
          "vedi colonna url", "cifre lette in documenti e pagine web", area=AREA)

    ult = pz.time.max()
    print("Inquinamento e rumore nella zona, per povertà\n",
          pz[pz.time.isin([pz.time.max(), "2019"])].pivot_table(index=["voce", "gruppo"], columns=["geo", "time"], values="valore").to_string())
    print("\nPer urbanizzazione, IT, ultimo anno\n", pu[pu.time == pu.time.max()].pivot_table(index=["voce", "urbanizzazione"], columns=["geo", "gruppo"], values="valore").to_string())
    print("\nMorti PM2,5\n", mp.pivot_table(index="time", columns=["misura", "geo"], values="valore").tail(6).to_string())
    print("\nMalattie respiratorie per quinto (2019)\n", rq.pivot_table(index=["malattia", "age", "geo"], columns="quant_inc", values="valore").to_string())
    print("\nImposte ambientali: quota delle famiglie\n", ia[ia.tax == "tutte le imposte ambientali"].pivot(index="time", columns="geo", values="quota_famiglie_pct").to_string())
    print("\n", ia[(ia.time == ia.time.max())].to_string(index=False))
    print("\nRifiuti per abitante\n", wm.pivot(index="time", columns="geo", values="valore").tail(4).to_string())
    print("\nTARI e acqua per quinto\n", tq.pivot_table(index=["voce", "quinto"], columns="anno", values=["euro_anno", "quota_spesa_totale_pct"]).to_string())
    print("\nBonus rifiuti\n", br.to_string(index=False))
    print("\nUR3 per quinto\n", ur3.to_string(index=False))
    print("\nEmissioni per gruppo\n", eg.to_string(index=False))
    print("\nAviazione privata\n", av.to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
