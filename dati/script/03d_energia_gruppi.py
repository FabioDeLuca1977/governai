"""Area 03 (Energia): equità dell'energia per gruppo. Chi sei conta: inquilini e proprietari, anziani soli, persone con
disabilità, famiglie con figli, stranieri, donne sole, piccole imprese ed energivori, chi resta fuori da pannelli,
comunità energetiche e auto elettrica, clienti vulnerabili.

Metodo. Due blocchi.
1. Serie scaricate in automatico da Eurostat:
   - prezzi dell'elettricità per le imprese per fascia di consumo (nrg_pc_205) e componenti del prezzo, compresi oneri e
     agevolazioni (nrg_pc_205_c); prezzi per le famiglie per fascia (nrg_pc_204);
   - casa non abbastanza calda: per tipo di famiglia e povertà (ilc_mdes01), per disabilità (hlth_dhc140), per anno di
     costruzione dell'edificio (ilc_enevh_02); bollette arretrate per tipo di famiglia (ilc_mdes07);
   - modulo EU-SILC 2023 «casa non abbastanza calda d'inverno» per età e povertà, tipo di famiglia, disabilità e
     cittadinanza (ilc_lvhe11, ilc_lvhe12, ilc_lvhe13, ilc_lvhe15); casa non abbastanza fresca d'estate (ilc_hcmp03, 2012);
   - lavori di efficienza energetica negli ultimi 5 anni per titolo di godimento, tipo di edificio e povertà (ilc_enevh_01);
   - titolo di godimento per cittadinanza (ilc_lvps15);
   - immatricolazioni di auto per alimentazione (road_eqr_carpda).
2. Cifre trascritte a mano da PDF e pagine ufficiali (tabella unica 03d_cifre_trascritte: ogni riga ha fonte e URL):
   ARERA (bonus sociali 2025, Relazione annuale 2026, memoria 360/2026, Conciliazione, Sportello), CSEA (energivori),
   OIPE, Banca d'Italia, ENEA, GSE, Federcasa-Nomisma (fonte di stampa), Ministero della salute (sorveglianza caldo),
   studi su caldo e freddo, ISTAT, AGCM, MASE (bonus auto elettriche), Motus-E, UNRAE, ACEA.
   Più 03d_cosa_funziona (esperienze estere) e 03d_stime_gruppi (calcoli GovernAI dichiarati).

Esecuzione: python 03d_energia_gruppi.py   (dalla cartella dati/script, con PYTHONIOENCODING=utf-8)
Scrive dati/serie/03d_*.csv e le registra in _registro_03d.csv.
Limiti: EU-SILC intervista famiglie residenti, quindi chi vive in alloggi informali non c'è. Il modulo 2023 sul comfort
invernale non è confrontabile con l'indicatore annuale «non riesce a scaldare la casa». Il dato italiano sul fresco
d'estate è fermo al 2012. Eurostat non incrocia la povertà energetica con il titolo di godimento: per inquilini e
proprietari si usa la quota di chi ha fatto lavori di efficienza (ilc_enevh_01).
"""
from __future__ import annotations

import sys

import pandas as pd

from fonti import eurostat, salva, scarica  # noqa: F401  (scarica: per eventuali PDF grezzi)

AREA = "03d"
GEO5 = ["IT", "EU27_2020", "DE", "FR", "ES"]
FASCE_IMPRESE = ["MWH_LT20", "MWH20-499", "MWH500-1999", "MWH2000-19999", "MWH20000-69999", "MWH70000-149999", "MWH_GE150000"]
FAMIGLIE = ["TOTAL", "A1", "A1_GE65", "A1_LT65", "F1", "M1", "A1_DCH", "A2_DCH_GE3", "A2", "A2_GE1_GE65", "DCH", "NDCH"]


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

def prezzi() -> None:
    p = _es("nrg_pc_205", since="2022-S1", geo=GEO5, siec="E7000", nrg_cons=FASCE_IMPRESE, unit="KWH",
            tax=["X_TAX", "X_VAT", "I_TAX"], currency="EUR")
    _salva_es(p, "03d_prezzi_elettricita_imprese_fasce", "nrg_pc_205",
              "€/kWh per fascia di consumo annuo (MWH_LT20 = meno di 20 MWh, piccole imprese; MWH_GE150000 = oltre 150 GWh); "
              "X_TAX = senza imposte e oneri, X_VAT = senza IVA (prezzo rilevante per le imprese), I_TAX = tutto incluso")
    c = _es("nrg_pc_205_c", since="2019", geo=GEO5, nrg_cons=["MWH_LT20", "MWH20-499", "MWH2000-19999", "MWH70000-149999", "MWH_GE150000"],
            nrg_prc=["NRG_SUP", "NETC", "TAX_FEE_LEV_CHRG", "TAX_RNW", "TAX_RNW_ALLOW", "TAX_FEE_LEV_CHRG_ALLOW", "ALLOW_OTH", "VAT"],
            currency="EUR")
    _salva_es(c, "03d_componenti_prezzo_imprese", "nrg_pc_205_c",
              "componenti del prezzo €/kWh per fascia: NRG_SUP energia, NETC rete, TAX_FEE_LEV_CHRG imposte e oneri, TAX_RNW oneri per "
              "le rinnovabili; le voci *_ALLOW sono le agevolazioni (valori negativi) concesse a chi consuma di più")
    h = _es("nrg_pc_204", since="2022-S1", geo=GEO5, siec="E7000", nrg_cons=["KWH_LT1000", "KWH1000-2499", "KWH2500-4999", "KWH5000-14999"],
            unit="KWH", tax=["X_TAX", "I_TAX"], currency="EUR")
    _salva_es(h, "03d_prezzi_elettricita_famiglie_fasce", "nrg_pc_204",
              "€/kWh pagati dalle famiglie per fascia di consumo annuo; chi consuma meno di 1.000 kWh paga di più per kWh (quote fisse)")


def freddo_caldo() -> dict:
    m = _es("ilc_mdes01", since="2015", geo=GEO5, hhcomp=FAMIGLIE, rskpovth=["TOTAL", "B_60"], unit="PC")
    _salva_es(m, "03d_casa_fredda_famiglie", "ilc_mdes01",
              "% di persone che non riescono a scaldare adeguatamente la casa, per tipo di famiglia (A1_GE65 = persona sola di 65 anni e più, "
              "F1 = donna sola, A1_DCH = un adulto con figli, A2_DCH_GE3 = due adulti con tre figli o più); B_60 = sotto la soglia di povertà")
    b = _es("ilc_mdes07", since="2015", geo=GEO5, hhcomp=FAMIGLIE, rskpovth=["TOTAL", "B_60"], unit="PC")
    _salva_es(b, "03d_bollette_arretrate_famiglie", "ilc_mdes07", "% di persone in famiglie con bollette arretrate, per tipo di famiglia")
    d = _es("hlth_dhc140", since="2015", geo=GEO5, lev_limit=["TOTAL", "SEV", "SOME", "NONE"], sex="T", age=["Y_GE16", "Y_GE65"], unit="PC")
    _salva_es(d, "03d_casa_fredda_disabilita", "hlth_dhc140",
              "% di persone che non riescono a scaldare la casa, per limitazione nelle attività (SEV = grave, NONE = nessuna)")
    e = _es("ilc_enevh_02", geo=GEO5, yn_arope=["TOTAL", "YES_AROPE"], age="TOTAL", unit="PC")
    _salva_es(e, "03d_casa_fredda_anno_costruzione", "ilc_enevh_02",
              "% di persone che non riescono a scaldare la casa, per anno di costruzione dell'edificio e rischio di povertà o esclusione")
    w1 = _es("ilc_lvhe11", geo=GEO5, sex="T", age=["Y_GE16", "Y16-29", "Y16-64", "Y_GE65"], yn_arope=["TOTAL", "YES_AROPE"], unit="PC")
    _salva_es(w1, "03d_inverno_eta_poverta", "ilc_lvhe11", "modulo EU-SILC 2023: % che vive in una casa non abbastanza calda d'inverno, per età e povertà")
    w2 = _es("ilc_lvhe12", geo=GEO5, sex="T", deg_urb="TOTAL",
             hhcomp=["TOTAL", "A1", "A1_GE65", "F1", "M1", "A1_DCH", "A2_DCH_GE3", "DCH", "NDCH"], unit="PC")
    _salva_es(w2, "03d_inverno_famiglie", "ilc_lvhe12", "modulo 2023: casa non abbastanza calda d'inverno, per tipo di famiglia")
    w3 = _es("ilc_lvhe13", geo=GEO5, sex="T", age=["Y_GE16", "Y_GE65"], lev_limit=["SEV", "SM_SEV", "NONE"], unit="PC")
    _salva_es(w3, "03d_inverno_disabilita", "ilc_lvhe13", "modulo 2023: casa non abbastanza calda d'inverno, per limitazione nelle attività")
    w4 = _es("ilc_lvhe15", geo=GEO5, sex="T", age=["Y_GE16", "Y16-64"], citizen=["NAT", "EU27_2020_FOR", "NEU27_2020_FOR", "FOR"], unit="PC")
    _salva_es(w4, "03d_inverno_cittadinanza", "ilc_lvhe15", "modulo 2023: casa non abbastanza calda d'inverno, per cittadinanza")
    s = _es("ilc_hcmp03", geo=GEO5, deg_urb="TOTAL", quant_inc=["TOTAL", "QU1", "QU2", "QU3", "QU4", "QU5"], unit="PC")
    _salva_es(s, "03d_estate_non_fresca_quintili", "ilc_hcmp03",
              "% che vive in una casa non abbastanza fresca d'estate, per quinto di reddito; per l'Italia l'ultimo dato è del 2012")
    a = int(max(m.time.astype(int)))
    return {"anno": a,
            "fredda_tot": _v(m, geo="IT", hhcomp="TOTAL", rskpovth="TOTAL", time=a),
            "fredda_anziano_solo": _v(m, geo="IT", hhcomp="A1_GE65", rskpovth="TOTAL", time=a),
            "fredda_poveri": _v(m, geo="IT", hhcomp="TOTAL", rskpovth="B_60", time=a)}


def efficienza_titolo() -> None:
    e = _es("ilc_enevh_01", geo=GEO5, tenure=["TOTAL", "OWN", "RENT"], building=["TOTAL", "HOUSE", "FLAT"],
            yn_arope=["TOTAL", "YES_AROPE", "NO_AROPE"], yes_no="YES", age="TOTAL", unit="PC")
    _salva_es(e, "03d_lavori_efficienza_titolo", "ilc_enevh_01",
              "% di persone in abitazioni con lavori di efficienza energetica negli ultimi 5 anni, per titolo di godimento (OWN = proprietà, "
              "RENT = affitto), tipo di edificio (HOUSE = casa singola, FLAT = appartamento) e rischio di povertà o esclusione: misura dello split incentive. "
              "ATTENZIONE: per l'Italia il 2025 (2,6%) non è confrontabile con il 2023 (14,7%), usare il 2023")
    t = _es("ilc_lvps15", geo=GEO5, tenure=["OWN", "RENT"], citizen=["NAT", "EU27_2020_FOR", "NEU27_2020_FOR", "FOR"], sex="T", age="Y_GE18", unit="PC")
    _salva_es(t, "03d_titolo_cittadinanza", "ilc_lvps15", "% di adulti in proprietà o in affitto, per cittadinanza")


def auto() -> None:
    a = _es("road_eqr_carpda", since="2015", geo=GEO5, unit="NR", mot_nrg=["TOTAL", "ELC", "ELC_PET_PI", "ELC_DIE_PI"])
    _salva_es(a, "03d_auto_nuove_elettriche", "road_eqr_carpda", "immatricolazioni di auto nuove: totale, elettriche (ELC) e ibride plug-in")


# --- 2. Cifre trascritte ---------------------------------------------------------------------------------------

U_BONUS = "https://www.arera.it/fileadmin/allegati/docs/26/413-2026-I-com.pdf"
F_BONUS = "ARERA, Rapporto sui bonus sociali 2025 (413/2026/I/com, novembre 2026)"
U_RA26 = "https://www.arera.it/fileadmin/allegati/relaz_ann/26/RA26_Volume_2.pdf"
F_RA26 = "ARERA, Relazione annuale 2026, vol. 2"
U_RA26_1 = "https://www.arera.it/fileadmin/allegati/relaz_ann/26/RA26_Volume_1.pdf"
U_M360 = "https://www.arera.it/fileadmin/allegati/docs/26/360-2026-I-com.pdf"
F_M360 = "ARERA, Memoria 360/2026/I/com (13/10/2026)"
U_CSEA = "https://www.camera.it/temiap/2026/07/30/OCD177-9170.pdf"
F_CSEA = "CSEA, Rapporto annuale agevolazioni imprese a forte consumo di energia elettrica, competenza 2025 (28/7/2026)"
U_OIPE = "https://oipeosservatorio.it/wp-content/uploads/2025/12/2025_PE_ITA_2024.pdf"
F_OIPE = "OIPE, La povertà energetica in Italia nel 2024 (17/12/2025)"
U_QEF = "https://www.bancaditalia.it/pubblicazioni/qef/2026-1083/QEF_1083_26.pdf"
U_QEF845 = "https://www.bancaditalia.it/pubblicazioni/qef/2024-0845/QEF_845_24_ITA.pdf"
U_ENEA_APE = "https://italiainclassea.enea.it/filesystemMedia/1/2025/10/2f16ffcb3d0eecb5a29f7c132b1c2856.pdf"
U_ENEA_SB = "https://www.efficienzaenergetica.enea.it/images/Report_31_10_2026.pdf"
U_GSE_CER = "https://www.gse.it/servizi-per-te/autoconsumo/gruppi-di-autoconsumatori-e-comunita-di-energia-rinnovabile/dati-e-informazioni-sulle-cer"
U_GSE_SLIDE = "https://greencam.unioncamere.it/wp-content/uploads/2026/02/CACER-Bilancio-e-prospettive-alla-luce-della-revisione-del-PNRR_GSE.pdf"
U_GSE_FV = "https://www.infobuildenergia.it/wp-content/uploads/2026/11/Solare-Fotovoltaico-Rapporto-Statistico-2025.pdf"
U_FEDERCASA = "https://www.rinnovabili.it/green-building/building/edilizia-residenziale-pubblica-report-erp/"
U_CALDO25 = "https://storagehub.homnya.net/cmsimage/allegati/allegato1762332559.pdf"
U_JANOS = "https://www.isglobal.org/en/-/62.700-muertes-asociadas-con-el-calor-del-verano-de-2024"
U_BALL = "https://www.nature.com/articles/s41591-023-02419-z"
U_UNIMI = "https://riviste.unimi.it/index.php/ebph/article/view/29368"
U_ISTAT_ANZ = "https://www.istat.it/wp-content/uploads/2026/02/Focus_Condizione-abitativa-degli-anziani_Anno-2023.pdf"
U_ISTAT_DOT = "https://www.istat.it/wp-content/uploads/2025/10/Report_Dotazioni-energetiche-delle-famiglie_Anno-2024.pdf"
U_AGCM = "https://agcm.it/dotcmsdoc/relazioni-annuali/relazioneannuale2025/AGCM_Relazione_annuale_2026.pdf"
U_AGCM_CS = "https://en.agcm.it/en/media/press-releases/2025/12/PS12978-PS12980-PS12981-PS12983-"
U_CONC = "https://arera.it/fileadmin/allegati/consumatori/conciliazione/Relazione_annuale_2025/Servizio_Conciliazione_Relazione_annuale_2025_IT_20260618.pdf"
U_SPORT = "https://www.arera.it/fileadmin/allegati/consumatori/Sportello_Relazione_annuale_2025.pdf"
U_MASE_AUTO = "https://www.mase.gov.it/portale/-/pnrr-bonus-veicoli-elettrici-esaurito-plafond-per-incentivo-richiesti-oltre-55.600-voucher"
U_ACEA = "https://www.acea.auto/pc-registrations/new-car-registrations-1-8-in-2025-battery-electric-17-4-market-share/"
U_RT98 = "https://www.arera.it/fileadmin/allegati/docs/26/98-2026-R-com_Relazione_tecnica.pdf"
U_MT = "https://www.arera.it/fileadmin/allegati/com_stampa/26/Aggiornamento_Maggior_Tutela_III_trimestre_2026.pdf"
U_GAS_VULN = "https://www.arera.it/comunicati-stampa/dettaglio/gas-valore-materia-prima-vulnerabilita-ottobre-2026"


def cifre_trascritte() -> None:
    r = [
        # Bonus sociali
        ("bonus", "famiglie con bonus sociale elettrico per disagio economico", 2674148, "n.", 2025, F_BONUS + ", tab. 2 p. 14", U_BONUS, ""),
        ("bonus", "famiglie con bonus sociale elettrico per disagio economico", 2801668, "n.", 2024, F_BONUS + ", tab. 2 p. 14", U_BONUS, ""),
        ("bonus", "famiglie con bonus sociale gas", 1605488, "n.", 2025, F_BONUS + ", tab. 2 p. 14", U_BONUS, ""),
        ("bonus", "costo dei bonus sociali (ordinario elettrico 523, contributo straordinario 602, gas 168)", 1293, "mln €", 2025, F_BONUS + ", pp. 6-7", U_BONUS, ""),
        ("bonus", "contributo straordinario di 200 € a famiglie con ISEE oltre la soglia del bonus e fino a 25.000 €: famiglie", 3417660, "n.", 2025, F_BONUS + ", p. 14", U_BONUS, "costo 683 mln €"),
        ("bonus", "soglia ISEE del bonus sociale dal 1/1/2026 (20.000 € con almeno 4 figli a carico)", 9796, "€", 2026, F_BONUS + ", p. 6", U_BONUS, ""),
        ("bonus", "regime a domanda 2008-2020: quota degli aventi diritto che usava il bonus (circa)", 33, "%", 2020, F_BONUS + ", p. 5", U_BONUS, "«solo un terzo degli aventi diritto»"),
        ("bonus", "famiglie con bonus attivo per disagio fisico (apparecchiature elettromedicali) al 31/12", 86010, "n.", 2025, F_BONUS + ", pp. 27-28", U_BONUS, ""),
        ("bonus", "famiglie con bonus attivo per disagio fisico al 31/12", 77175, "n.", 2024, F_BONUS + ", p. 28", U_BONUS, ""),
        ("bonus", "bonus disagio fisico: importo minimo annuo (fascia minima, fino a 3 kW)", 167.90, "€", 2025, F_BONUS + ", tab. 6 p. 29", U_BONUS, ""),
        ("bonus", "bonus disagio fisico: importo massimo annuo (fascia massima)", 543.85, "€", 2025, F_BONUS + ", tab. 6 p. 29", U_BONUS, ""),
        ("bonus", "bonus disagio fisico: quota nella fascia minima di consumo", 64.8, "%", 2025, F_BONUS + ", tab. 5 p. 29", U_BONUS, ""),
        ("bonus", "famiglie in povertà energetica che ricevono il bonus elettrico (meno di)", 20, "%", 2024, "OIPE, nota 2024 p. 8; Banca d'Italia QEF 1083/2026 p. 19", U_QEF, "«poco meno di un quinto»"),
        # Povertà energetica
        ("poverta", "famiglie in povertà energetica", 2.4, "mln", 2024, F_OIPE + ", p. 3", U_OIPE, "9,1% delle famiglie, intervallo 8,4-9,7"),
        ("poverta", "incidenza della povertà energetica", 9.1, "%", 2024, F_OIPE + ", p. 3", U_OIPE, ""),
        ("poverta", "incidenza nelle famiglie con minori", 11.4, "%", 2024, F_OIPE + ", p. 6", U_OIPE, "1,1 milioni di minori"),
        ("poverta", "rischio relativo con persona di riferimento straniera, famiglie con minori (volte)", 2.5, "x", 2024, F_OIPE + ", p. 6", U_OIPE, "senza minori: 2,8 volte"),
        ("poverta", "incidenza regionale minima (Lazio)", 5.0, "%", 2024, F_OIPE + ", p. 5", U_OIPE, ""),
        ("poverta", "incidenza regionale massima (Puglia)", 18.1, "%", 2024, F_OIPE + ", p. 5", U_OIPE, ""),
        ("poverta", "famiglie in alloggi ERP; circa un quinto in povertà energetica", 690000, "n.", 2024, F_OIPE + ", p. 8", U_OIPE, ""),
        ("poverta", "riduzione massima della povertà energetica dovuta ai bonus", 0.9, "punti", 2022, "Banca d'Italia, QEF 1083/2026, tab. 4.1 p. 20", U_QEF, "2022: da 8,6% a 7,7%"),
        ("poverta", "famiglie povere di energia nei primi due decili di spesa (indicatore m-LIHC)", 70, "%", 2024, "Banca d'Italia, QEF 1083/2026, p. 19", U_QEF, "circa"),
        ("poverta", "famiglie in povertà energetica in affitto (metà in ERP)", 600000, "n.", 2022, "Banca d'Italia, QEF 845/2024, p. 8", U_QEF845, "circa"),
        ("inquilini", "famiglie in affitto", 4.6, "mln", 2022, "Banca d'Italia, QEF 845/2024, p. 6", U_QEF845, "locatori: 78% persone fisiche, 15% enti ERP"),
        # Edifici
        ("edifici", "APE residenziali emessi nel 2024 in classe F o G", 45.3, "%", 2024, "ENEA-CTI, Rapporto certificazione energetica 2025, fig. 2.3", U_ENEA_APE, "gli APE non sono un campione dello stock"),
        ("edifici", "APE per locazione in classe F o G", 47.5, "%", 2024, "ENEA-CTI, Rapporto 2025, tab. 2.6", U_ENEA_APE, "211.596 APE residenziali per locazione"),
        ("edifici", "APE per compravendita in classe F o G", 57.0, "%", 2024, "ENEA-CTI, Rapporto 2025, tab. 2.6", U_ENEA_APE, ""),
        ("edifici", "APE di immobili residenziali pubblici in classe F o G (N=9.915)", 39.0, "%", 2024, "ENEA-CTI, Rapporto 2025, tab. 2.10", U_ENEA_APE, "proxy per l'ERP"),
        ("edifici", "Superbonus: condomini (28,1% degli edifici)", 141082, "n.", 2026, "ENEA, report Superbonus al 31/10/2026", U_ENEA_SB, "85,75 mld €, 68,7% degli investimenti"),
        ("edifici", "Superbonus: edifici unifamiliari (48,7%)", 244571, "n.", 2026, "ENEA, report Superbonus al 31/10/2026", U_ENEA_SB, "27,88 mld €"),
        ("edifici", "Superbonus: detrazioni maturate a carico dello Stato", 131.56, "mld €", 2026, "ENEA, report Superbonus al 31/10/2026", U_ENEA_SB, "502.427 edifici"),
        ("erp", "alloggi ERP gestiti", 797034, "n.", 2024, "Federcasa-Nomisma, Osservatorio ERP 2024/25 (fonte di stampa: rinnovabili.it 15/5/2026)", U_FEDERCASA, "da verificare sul PDF"),
        ("erp", "alloggi ERP con efficientamento energetico nel 2024", 96000, "n.", 2024, "Federcasa-Nomisma (fonte di stampa)", U_FEDERCASA, "12% del patrimonio"),
        ("erp", "alloggi ERP sfitti per manutenzione straordinaria", 61300, "n.", 2024, "Federcasa-Nomisma (fonte di stampa)", U_FEDERCASA, "7,7%"),
        ("erp", "canone medio ERP", 130, "€/mese", 2024, "Federcasa-Nomisma (fonte di stampa)", U_FEDERCASA, ""),
        ("erp", "PNC Sicuro, verde e sociale: alloggi ERP finanziati (2 mld €)", 27371, "n.", 2026, "Camera, dossier Politiche abitative (3/7/2026)", "https://temi.camera.it/leg19/temi/politiche-abitative.html", "scadenza dicembre 2026"),
        # CER e fotovoltaico
        ("cer", "domande PNRR CER ammesse (fino al 6/10/2026)", 38895, "n.", 2026, "GSE, Dati e informazioni sulle CER", U_GSE_CER, "contributi 1.031,2 mln €, 2.338 MW"),
        ("cer", "dotazione PNRR iniziale per le CER nei piccoli Comuni", 2200, "mln €", 2023, "GSE, slide CACER 12/2/2026", U_GSE_SLIDE, "ridotta a 795,5 mln dopo la revisione del PNRR (ECOFIN 27/11/2025), poi circa 1.041 mln (stampa)"),
        ("cer", "configurazioni CER operative al 31/12/2025", 1805, "n.", 2025, "dati GSE riportati dal Sole 24 Ore (fonte di stampa)", U_GSE_CER, "174,5 MW, 18.263 membri"),
        ("cer", "configurazioni per l'autoconsumo diffuso al 31/12/2025: clienti finali", 25933, "n.", 2025, "dati GSE riportati dal Sole 24 Ore (fonte di stampa)", U_GSE_CER, "2.779 configurazioni, 252 MW"),
        ("fotovoltaico", "impianti fotovoltaici residenziali", 1782028, "n.", 2025, "GSE, Rapporto statistico solare fotovoltaico 2025, tab. 24", U_GSE_FV, "85,2% degli impianti, 22% della potenza"),
        # Prezzi e oneri
        ("oneri", "agevolazioni agli energivori, competenza 2025", 2002.7, "mln €", 2025, F_CSEA + ", tab. 12 p. 29", U_CSEA, "5.381 imprese"),
        ("oneri", "agevolazioni alle 778 imprese della classe VALR (le più energivore)", 960.3, "mln €", 2025, F_CSEA + ", tab. 12", U_CSEA, "47,95% del totale"),
        ("oneri", "quota delle agevolazioni energivori al Nord", 79.4, "%", 2025, F_CSEA + ", tab. 13 p. 30", U_CSEA, "Centro 12,6%, Sud e Isole 8,0%"),
        ("oneri", "consumi dichiarati dagli energivori", 76589, "GWh", 2025, F_CSEA, U_CSEA, ""),
        ("oneri", "mancato gettito ASOS per gli energivori", 1827.39, "mln €", 2025, F_RA26 + ", tav. 3.5 p. 122", U_RA26, ""),
        ("oneri", "elemento AESOS pagato dai non energivori per coprire le agevolazioni: totale", 1468.25, "mln €", 2025, F_RA26 + ", tav. 3.5", U_RA26, ""),
        ("oneri", "AESOS pagato dalle famiglie (30,4 mln di punti di prelievo)", 434.34, "mln €", 2025, F_RA26 + ", tav. 3.5", U_RA26, ""),
        ("oneri", "AESOS pagato dalle imprese in bassa tensione (6,65 mln di punti)", 479.66, "mln €", 2025, F_RA26 + ", tav. 3.5", U_RA26, ""),
        ("oneri", "AESOS pagato dalle imprese in media tensione non energivore", 510.18, "mln €", 2025, F_RA26 + ", tav. 3.5", U_RA26, ""),
        ("oneri", "gettito degli oneri generali di sistema dagli utenti", 8709.8, "mln €", 2025, F_RA26 + ", tav. 3.4-3.8", U_RA26, "ASOS 8.007,4 + ARIM 702,4"),
        ("oneri", "ASOS €/MWh: famiglie", 39.65, "€/MWh", 2025, F_RA26 + ", tav. 3.7 p. 124", U_RA26, ""),
        ("oneri", "ASOS €/MWh: bassa tensione non energivori", 40.24, "€/MWh", 2025, F_RA26 + ", tav. 3.7", U_RA26, ""),
        ("oneri", "ASOS €/MWh: alta tensione energivori", 2.15, "€/MWh", 2025, F_RA26 + ", tav. 3.7", U_RA26, ""),
        ("oneri", "oneri generali per imprese sotto 20 MWh, 1° sem. 2026", 0.0745, "€/kWh", 2026, F_M360 + ", tab. 4.3 p. 15", U_M360, "prezzo totale 0,4657"),
        ("oneri", "oneri generali per imprese oltre 150 GWh, 1° sem. 2026", 0.0025, "€/kWh", 2026, F_M360 + ", tab. 4.3", U_M360, "prezzo totale 0,1412"),
        ("oneri", "prezzo medio non domestico Italia (Germania 23,80; Francia 17,36; Spagna 16,10)", 26.25, "c€/kWh", 2025, "ARERA, Relazione annuale 2026, vol. 1, tav. 1.14 p. 61", U_RA26_1, ""),
        ("oneri", "DL 21/2026: riduzione ASOS per i non domestici non energivori nel 2027", 501.1, "mln €", 2027, "ARERA, Relazione tecnica 98/2026/R/com", U_RT98, "431,5 mln nel 2026"),
        # Vulnerabili
        ("vulnerabili", "clienti vulnerabili elettrici in maggior tutela (circa)", 3.0, "mln", 2026, "ARERA, comunicato maggior tutela III trim. 2026", U_MT, ""),
        ("vulnerabili", "clienti nel servizio di tutela della vulnerabilità gas (circa)", 2.3, "mln", 2026, "ARERA, comunicato 3/11/2026", U_GAS_VULN, ""),
        ("vulnerabili", "prezzo elettrico domestico mercato libero sopra la maggior tutela, 1° sem. 2026", 22.9, "%", 2026, F_M360 + ", tab. 4.2 p. 15", U_M360, "0,3691 contro 0,3003 €/kWh; +37,5% nella fascia 1.000-2.500 kWh"),
        ("vulnerabili", "prezzo gas domestico mercato libero sopra il servizio di vulnerabilità, 1° sem. 2026", 13.2, "%", 2026, F_M360 + ", tab. 4.6 p. 19", U_M360, "130,1 contro 114,9 c€/m³"),
        ("pratiche", "procedimenti AGCM sul teleselling scorretto chiusi nel 2025 (4 nell'energia)", 7, "n.", 2025, "AGCM, Relazione annuale 2026, p. 107", U_AGCM, "sanzioni totali 520.000 €"),
        ("pratiche", "sanzioni AGCM per teleselling scorretto (energia e telefonia)", 520000, "€", 2025, "AGCM, Relazione annuale 2026, p. 107; comunicato 9/12/2025", U_AGCM_CS, "operatori che si spacciavano per ARERA"),
        ("pratiche", "ristori ai clienti con impegni AGCM su rinnovi unilaterali (Enel Energia, oltre 40.000 clienti)", 5.0, "mln €", 2025, "AGCM, Relazione annuale 2026, pp. 102-103", U_AGCM, "Eni Plenitude: oltre 2 mln a oltre 90.000 clienti"),
        ("pratiche", "richieste al Servizio conciliazione ARERA", 30235, "n.", 2025, "ARERA, Servizio conciliazione, Relazione annuale 2025", U_CONC, "66,1% di esiti positivi"),
        ("pratiche", "chiamate allo Sportello per il consumatore", 786647, "n.", 2025, "ARERA, Sportello, Relazione annuale 2025, p. 6", U_SPORT, ""),
        # Caldo e freddo
        ("caldo", "morti attribuibili al caldo in Italia, estate 2024", 19038, "n.", 2024, "Janoš et al., Nature Medicine 2025 (comunicato ISGlobal 22/9/2025)", U_JANOS, "323 per milione; 2023: 13.790"),
        ("caldo", "morti attribuibili al caldo in Italia, estate 2022", 18010, "n.", 2022, "Ballester et al., Nature Medicine 2023", U_BALL, "valore più alto in Europa"),
        ("caldo", "mortalità estiva nelle città sorvegliate rispetto all'atteso, 85 anni e più, estate 2025", 2, "%", 2025, "Ministero della salute-DEP Lazio, Rapporto HHWWS-SiSMG estate 2025, fig. 4", U_CALDO25, "totale -4%; 2022 +15%"),
        ("caldo", "città con anagrafe dei suscettibili al caldo e sorveglianza attiva", 22, "n.", 2025, "Ministero della salute-DEP Lazio, Rapporto estate 2025, pp. 4-5", U_CALDO25, "27 città con bollettino"),
        ("freddo", "morti in eccesso attribuibili al freddo in Italia, media annua 2011-2024", 85535, "n.", 2024, "studio su 7.895 comuni, Epidemiology Biostatistics and Public Health (abstract)", U_UNIMI, "caldo 9.502; da verificare sul testo"),
        ("anziani", "famiglie di una persona sola con 75 anni e più", 2.7, "mln", 2023, "ISTAT, Anziani: la condizione abitativa (18/2/2026), prospetto 1", U_ISTAT_ANZ, "10% delle famiglie"),
        ("anziani", "famiglie con almeno un condizionatore", 56.0, "%", 2024, "ISTAT, Dotazioni energetiche delle famiglie 2024 (9/10/2025)", U_ISTAT_DOT, "nessun dato per reddito o età"),
        # Auto elettrica
        ("auto", "voucher bonus auto elettriche (11.000 € con ISEE fino a 30.000; 9.000 € fino a 40.000)", 55680, "n.", 2025, "MASE, comunicato 23/10/2025", U_MASE_AUTO, "plafond di circa 595 mln esaurito in poco più di 24 ore"),
        ("auto", "quota di auto elettriche sulle immatricolazioni UE", 17.4, "%", 2025, "ACEA, 27/1/2026", U_ACEA, "Italia 6,2% secondo UNRAE (fonte secondaria)"),
    ]
    _salva_tab([{"tema": t, "indicatore": i, "valore": v, "unita": u, "anno": a, "fonte": f, "url": url, "nota": n}
                for t, i, v, u, a, f, url, n in r],
               "03d_cifre_trascritte", "ARERA, CSEA, OIPE, Banca d'Italia, ENEA, GSE, ISTAT, Ministero della salute, AGCM, MASE e altri",
               "vedi colonna url",
               "trascritte a mano da PDF e pagine ufficiali; Federcasa-Nomisma, CER al 31/12/2025, UNRAE e studio sul freddo sono fonti "
               "secondarie o abstract, da verificare")


def cosa_funziona() -> None:
    r = [
        ("Bonus automatico", "Francia, chèque énergie inviato d'ufficio con i dati fiscali (5,5-5,7 milioni di famiglie)",
         "usato da circa l'83-85% dei beneficiari (2022-2023); quando si è dovuto chiederlo, ricorso stimato al 40% e quasi nullo per i nuovi aventi diritto nel 2024",
         "DREES, Minima sociaux 2024, fiche 36; Senato francese, rapporto PLF 2025",
         "https://drees.solidarites-sante.gouv.fr/sites/default/files/2024-10/MS24%20-%20Fiche%2036%20-%20Le%20ch%C3%A8que%20%C3%A9nergie.pdf"),
        ("Standard minimi per affittare", "Francia, legge Clima e resilienza 2021: le case in classe G non si possono più affittare come nuovi contratti dal 2025, F dal 2028, E dal 2034",
         "obbligo graduale con calendario noto; effetti su offerta e canoni ancora in valutazione",
         "Loi n. 2021-1104, art. 160", "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000043956924"),
        ("Standard minimi per affittare", "Inghilterra e Galles, MEES: dal 2018 non si affitta sotto la classe E, con tetto di spesa per il proprietario",
         "regola semplice, con esenzioni se il costo supera il tetto",
         "UK Government, Private rented property minimum energy efficiency standard",
         "https://www.gov.uk/guidance/domestic-private-rented-property-minimum-energy-efficiency-standard-landlord-guidance"),
        ("Costo della CO2 diviso tra proprietario e inquilino", "Germania, CO2KostAufG dal 2023: più l'edificio è inefficiente, più paga il proprietario (fino al 95%)",
         "incentivo al proprietario a investire senza togliere all'inquilino il segnale di prezzo",
         "Kohlendioxidkostenaufteilungsgesetz", "https://www.gesetze-im-internet.de/co2kostaufg/"),
        ("Auto elettrica in leasing sociale", "Francia, leasing sociale 2024 e 2025: auto elettrica a meno di 100-200 €/mese per redditi bassi e pendolari",
         "50.000 auto per edizione; nel 2025 il 55% degli ordini da famiglie rurali",
         "Ministero dell'economia francese, 13/1/2026",
         "https://www.economie.gouv.fr/actualites/voitures-electriques-50-000-vehicules-attribues-dans-le-cadre-du-leasing-social"),
        ("Piano caldo con registro dei vulnerabili", "Francia, piano canicola dopo il 2003 con registro comunale delle persone fragili",
         "nell'ondata del 2006 circa 4.400 morti in meno di quelli attesi dal modello del 2003",
         "Fouillet et al., International Journal of Epidemiology 37(2), 2008", "https://doi.org/10.1093/ije/dym253"),
    ]
    _salva_tab([{"misura": a, "contesto": b, "risultato": c, "studio_o_fonte": d, "url": e} for a, b, c, d, e in r],
               "03d_cosa_funziona", "studi e fonti ufficiali (vedi colonna url)", "vedi colonna url",
               "sintesi; i numeri sono delle fonti. Chèque énergie: percentuali da rapporti parlamentari e DREES, da ricontrollare per anno")


def stime(fr: dict) -> None:
    """Stime GovernAI dichiarate, dalle cifre trascritte e dalle serie salvate."""
    from fonti import SERIE
    righe = [
        {"stima": "AESOS pagato in media da ogni punto di prelievo domestico per coprire le agevolazioni energivori (434,34 mln / 30,4 mln)",
         "valore": round(434.34 / 30.400513, 1), "unita": "€/anno"},
        {"stima": "AESOS pagato in media da ogni punto in bassa tensione non domestico (479,66 mln / 6,65 mln)",
         "valore": round(479.66 / 6.649773, 1), "unita": "€/anno"},
        {"stima": "quota dell'AESOS pagata da famiglie e piccole imprese in bassa tensione", "valore": round((434.34 + 479.66) / 1468.25 * 100, 1), "unita": "%"},
        {"stima": "agevolazione media per impresa energivora, classe VALR (960,3 mln / 778)", "valore": round(960.3 / 778, 2), "unita": "mln €"},
        {"stima": "rapporto tra famiglie con bonus disagio fisico e famiglie con bonus disagio economico elettrico", "valore": round(86010 / 2674148 * 100, 1), "unita": "%"},
        {"stima": "importo medio stimato del bonus disagio fisico (media pesata, fasce 64,8/21,3/13,9%, importi intermedi ipotizzati)", "valore": 250, "unita": "€/anno"},
        {"stima": "famiglie povere di energia senza bonus elettrico (2,4 mln × circa 80%)", "valore": 1.9, "unita": "mln"},
        {"stima": "auto elettriche sulle immatricolazioni 2025, Italia (94.862 / 1.550.451, Eurostat road_eqr_carpda)", "valore": round(94862 / 1550451 * 100, 1), "unita": "%"},
        {"stima": "prezzo €/kWh senza IVA, imprese sotto 20 MWh rispetto a imprese oltre 150 GWh, Italia 1° sem. 2026 (0,3887 / 0,1332)", "valore": round(0.3887 / 0.1332, 2), "unita": "volte"},
        {"stima": "prezzo €/kWh senza IVA delle imprese sotto 20 MWh, Italia sopra la media UE, 1° sem. 2026 (0,3887 / 0,2868)", "valore": round((0.3887 / 0.2868 - 1) * 100, 1), "unita": "%"},
    ]
    e = pd.read_csv(SERIE / "03d_lavori_efficienza_titolo.csv")
    e = e[(e.geo == "IT") & (e.building == "TOTAL") & (e.yn_arope == "TOTAL")]
    if len(e):
        # Il dato italiano 2025 (2,6% in totale contro 14,7% nel 2023) è anomalo: probabile cambio nel questionario.
        # Si usa il 2023, anno del modulo EU-SILC sull'efficienza energetica.
        a = 2023
        own = _v(e, tenure="OWN", time=a)
        rent = _v(e, tenure="RENT", time=a)
        if own and rent:
            righe.append({"stima": f"divario nei lavori di efficienza negli ultimi 5 anni, proprietari meno inquilini ({a})", "valore": round(own - rent, 1), "unita": "punti"})
    if fr.get("fredda_anziano_solo") and fr.get("fredda_tot"):
        righe.append({"stima": f"anziani soli che non riescono a scaldare la casa, rispetto alla media ({fr['anno']})",
                      "valore": round(fr["fredda_anziano_solo"] / fr["fredda_tot"], 2), "unita": "volte"})
    _salva_tab(righe, "03d_stime_gruppi", "elaborazione GovernAI su ARERA, CSEA, OIPE, Eurostat", "",
               "[Stima]: semplici rapporti tra cifre pubblicate; l'importo medio del bonus disagio fisico usa importi intermedi ipotizzati per le fasce centrali")


def main() -> int:
    prezzi()
    fr = freddo_caldo()
    efficienza_titolo()
    auto()
    cifre_trascritte()
    cosa_funziona()
    stime(fr)
    print("Serie 03d salvate.", fr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
