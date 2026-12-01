"""Area 03 (energia): quanto conta dove abiti per pagare l'energia, scaldarti, rinfrescarti e investire nella casa.

Blocchi:
1. Confronto UE (Eurostat): famiglie che non riescono a scaldare la casa (ilc_mdes01) e arretrati sulle bollette
   (ilc_mdes07), 2019-2025, totale e sotto la soglia di povertà; prezzi dell'elettricità (nrg_pc_204, consumo
   2.500-5.000 kWh) e del gas (nrg_pc_202, 20-200 GJ) per le famiglie, con tasse, in euro e PPS; componenti del
   prezzo elettrico (nrg_pc_204_c).
2. Clima per regione e provincia (Eurostat nrg_chddr2_a): gradi giorno di riscaldamento (HDD) e di raffrescamento
   (CDD), media 2021-2025 e confronto con il 1981-1990.
3. Povertà energetica per regione 2024 (OIPE, TRASCRITTA dalla tabella 1 della nota CGIA dell'11/4/2026, che
   riporta le incidenze OIPE) e bonus sociali elettrico e gas 2025 per regione (ARERA, rapporto 413/2026/I/com,
   figure 7 e 12, TRASCRITTI e controllati sul testo del PDF).
4. Continuità del servizio elettrico 2024 (ARERA, pubblicazione comparativa per ambiti ad alta, media e bassa
   concentrazione, PDF letti con pdfplumber): durata e numero delle interruzioni senza preavviso per utente BT,
   media per regione ponderata per gli utenti.
5. Fotovoltaico al 31/12/2025 (GSE, Rapporto statistico 2025: dati di sintesi letti dal PDF; settore residenziale
   TRASCRITTO dalla tabella 24) e configurazioni di autoconsumo e CER a dicembre 2025 (Legambiente su dati GSE,
   TRASCRITTE).
6. Superbonus per regione al 31/10/2026 (ENEA, bollettino mensile, PDF letto con pdfplumber).
7. Spesa delle famiglie per fonte energetica per regione (ISTAT, Indagine sui consumi energetici delle famiglie,
   flusso 18_635_DF_DCCV_CENERG_1, anno 2013: unico anno pubblicato in SDMX).
8. Quadro regionale: unisce i blocchi e calcola indicatori per abitante e per famiglia.
9. Cifre trascritte da PDF e pagine web (serie 03b_cifre_trascritte), con fonte e URL per ogni cifra.

Esecuzione: PYTHONIOENCODING=utf-8 python 03b_energia_territori.py   (dalla cartella dati/script)
Scrive dati/serie/03b_*.csv e il registro _registro_03b.csv. I file scaricati sono in dati/raw/03b_*.
"""
from __future__ import annotations

import re
import sys

import pandas as pd
import pdfplumber
import requests

from fonti import RAW, eurostat, istat, salva, scarica

AREA = "03b"
EU27 = ("AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU",
        "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK")
ES = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"

URL_CGIA = "https://www.qualenergia.it/wp-content/uploads/2026/04/Poverta-energetica-Cgia-mestre.pdf"
URL_BONUS = "https://www.arera.it/fileadmin/allegati/docs/26/413-2026-I-com.pdf"
URL_CONT = "https://www.arera.it/fileadmin/allegati/dati/ele/Ambiti_territoriali_in_{}_Concentrazione_2024.pdf"
URL_CONT_PAG = "https://www.arera.it/dati-e-statistiche/dettaglio/prestazioni-delle-imprese-distributrici-continuita-del-servizio-23"
URL_GSE_FV = ("https://www.gse.it/documenti_site/Documenti%20GSE/Rapporti%20statistici/"
              "Solare%20Fotovoltaico%20-%20Rapporto%20Statistico%202025.pdf")
URL_GSE_FV_COPIA = "https://www.infobuildenergia.it/wp-content/uploads/2026/11/Solare-Fotovoltaico-Rapporto-Statistico-2025.pdf"
URL_LEGAMB = "https://www.legambiente.it/wp-content/uploads/2026/03/CERS_PositionPaper2026_web.pdf"
URL_ENEA_SB = "https://www.efficienzaenergetica.enea.it/images/Report_31_10_2026.pdf"
URL_QEF = "https://www.bancaditalia.it/pubblicazioni/qef/2026-1083/QEF_1083_26.pdf"
URL_SIAPE = ("https://www.teleborsa.it/DettaglioNews/183_2026-09-24_TLB/"
             "Efficienza-energetica-il-46-degli-edifici-certificati-nel-2025-in-classe-F-o-G.html")
URL_GME_DIC25 = "https://www.mercatoelettrico.org/Portals/0/Documents/it-IT/202512_Dati_di_sintesi_mensile.pdf"
URL_GME_GIU26 = "https://www.mercatoelettrico.org/Portals/0/Documents/Newsletter/20260615Newsletter.pdf"
URL_SAD = "https://www.camera.it/temiap/2026/07/16/OCD177-9133.pdf"

# 20 regioni (Trentino-Alto Adige unito: molte fonti non separano le Province autonome)
REG = ["Piemonte", "Valle d'Aosta", "Lombardia", "Trentino-Alto Adige", "Veneto", "Friuli-Venezia Giulia", "Liguria",
       "Emilia-Romagna", "Toscana", "Umbria", "Marche", "Lazio", "Abruzzo", "Molise", "Campania", "Puglia",
       "Basilicata", "Calabria", "Sicilia", "Sardegna"]
NUTS2 = {"Piemonte": ["ITC1"], "Valle d'Aosta": ["ITC2"], "Liguria": ["ITC3"], "Lombardia": ["ITC4"],
         "Trentino-Alto Adige": ["ITH1", "ITH2"], "Veneto": ["ITH3"], "Friuli-Venezia Giulia": ["ITH4"],
         "Emilia-Romagna": ["ITH5"], "Toscana": ["ITI1"], "Umbria": ["ITI2"], "Marche": ["ITI3"], "Lazio": ["ITI4"],
         "Abruzzo": ["ITF1"], "Molise": ["ITF2"], "Campania": ["ITF3"], "Puglia": ["ITF4"], "Basilicata": ["ITF5"],
         "Calabria": ["ITF6"], "Sicilia": ["ITG1"], "Sardegna": ["ITG2"]}
MACRO = {"Piemonte": "Nord-Ovest", "Valle d'Aosta": "Nord-Ovest", "Liguria": "Nord-Ovest", "Lombardia": "Nord-Ovest",
         "Trentino-Alto Adige": "Nord-Est", "Veneto": "Nord-Est", "Friuli-Venezia Giulia": "Nord-Est",
         "Emilia-Romagna": "Nord-Est", "Toscana": "Centro", "Umbria": "Centro", "Marche": "Centro", "Lazio": "Centro",
         "Abruzzo": "Sud", "Molise": "Sud", "Campania": "Sud", "Puglia": "Sud", "Basilicata": "Sud",
         "Calabria": "Sud", "Sicilia": "Isole", "Sardegna": "Isole"}


def norm(nome: str) -> str:
    """Riporta i nomi di regione delle diverse fonti alla forma di REG."""
    n = re.sub(r"[^a-z]", "", nome.lower().replace("(cid:415)", "ti"))
    for r in REG:
        k = re.sub(r"[^a-z]", "", r.lower())
        if n.startswith(k[:9]):
            return r
    if n.startswith(("provinciadibolzano", "provautonomabolzano", "bolzano", "provinciaditrento",
                     "provautonomatrento", "trento")):
        return "Trentino-Alto Adige"
    return ""


def scarica_pdf(url: str, nome: str, ripiego: str | None = None):
    """scarica() di fonti.py con ripiego su User-Agent da browser e, se serve, su una copia alternativa."""
    try:
        return scarica(url, nome)
    except Exception as e:  # noqa: BLE001
        print(f"  scarica() fallita per {nome} ({e.__class__.__name__}); riprovo")
        for u in [url] + ([ripiego] if ripiego else []):
            try:
                r = requests.get(u, timeout=120, headers={"User-Agent": "Mozilla/5.0"})
                r.raise_for_status()
                RAW.mkdir(parents=True, exist_ok=True)
                (RAW / nome).write_bytes(r.content)
                return RAW / nome
            except Exception:  # noqa: BLE001
                continue
        if (RAW / nome).exists():
            return RAW / nome
        raise


def testo_pdf(path) -> str:
    with pdfplumber.open(str(path)) as p:
        return "\n".join(f"=== PAGINA {i + 1} ===\n" + (pg.extract_text() or "") for i, pg in enumerate(p.pages))


def controlla(testo: str, attese: list[str], nome: str) -> None:
    t = re.sub(r"\s+", " ", testo)
    mancanti = [s for s in attese if s not in t]
    print(f"  controllo {nome}: {len(attese) - len(mancanti)}/{len(attese)} cifre trovate nel PDF"
          + (f"; mancano {mancanti[:5]}" if mancanti else ""))


def num(s: str) -> float:
    return float(s.replace(".", "").replace(",", "."))


# --- 1. Confronto UE ---------------------------------------------------------------------------------------------

def ue() -> dict:
    out = {}
    for ds, nome, lab in [("ilc_mdes01", "riscaldamento", "non riesce a scaldare adeguatamente la casa"),
                          ("ilc_mdes07", "arretrati_bollette", "in arretrato con le bollette")]:
        d = eurostat(ds, since="2019", hhcomp="TOTAL", rskpovth=["TOTAL", "B_60"], unit="PC")
        d = d[d.geo.isin(list(EU27) + ["EU27_2020"])]
        pv = d.pivot_table(index="geo", columns=["rskpovth", "time"], values="valore")
        t = pd.DataFrame({"geo": pv.index})
        for rk, s in [("TOTAL", "tutti"), ("B_60", "sotto_soglia_poverta")]:
            for anno in ("2019", "2022", "2023", "2024", "2025"):
                if (rk, anno) in pv.columns:
                    t[f"{s}_{anno}"] = pv[(rk, anno)].values
        ult = max(c for c in t.columns if c.startswith("tutti_"))
        paesi = t[t.geo != "EU27_2020"].sort_values(ult, ascending=False).reset_index(drop=True)
        t["posizione_ue_ultimo_anno"] = t.geo.map({g: i + 1 for i, g in enumerate(paesi.geo)})
        t = t.sort_values(ult, ascending=False).reset_index(drop=True)
        salva(t, f"03b_ue_{nome}", f"Eurostat, EU-SILC, {ds}", ES.format(ds),
              f"% di persone che vivono in famiglie che {lab}; totale e sotto il 60% del reddito mediano; posizione "
              f"1 = quota più alta tra i 27 Paesi", area=AREA)
        out[nome] = t
    # Prezzi
    e = eurostat("nrg_pc_204", since="2025", nrg_cons="KWH2500-4999", tax=["I_TAX", "X_TAX"], currency=["EUR", "PPS"])
    g = eurostat("nrg_pc_202", since="2025", nrg_cons="GJ20-199", tax=["I_TAX", "X_TAX"], currency=["EUR", "PPS"],
                 unit="KWH")
    righe = []
    for df, prod in [(e, "elettricita"), (g, "gas")]:
        df = df[df.geo.isin(list(EU27) + ["EU27_2020"])]
        ult = sorted(df.time.unique())[-1]
        for (geo,), x in df[df.time == ult].groupby(["geo"]):
            r = {"prodotto": prod, "semestre": ult, "geo": geo}
            for (tax, cur), v in x.set_index(["tax", "currency"]).valore.items():
                r[f"{'con_tasse' if tax == 'I_TAX' else 'senza_tasse'}_{cur.lower()}_kwh"] = v
            righe.append(r)
    p = pd.DataFrame(righe)
    for prod in ("elettricita", "gas"):
        m = (p.prodotto == prod) & (p.geo != "EU27_2020")
        for col in ("con_tasse_eur_kwh", "con_tasse_pps_kwh"):
            rk = p[m][col].rank(ascending=False, method="min")
            p.loc[m, f"posizione_{col}"] = rk
    p = p.sort_values(["prodotto", "con_tasse_eur_kwh"], ascending=[True, False]).reset_index(drop=True)
    salva(p, "03b_ue_prezzi_famiglie", "Eurostat nrg_pc_204 (elettricità, 2.500-4.999 kWh/anno) e nrg_pc_202 (gas, "
          "20-199 GJ/anno)", ES.format("nrg_pc_204"),
          "euro e PPS per kWh, ultimo semestre disponibile; posizione 1 = prezzo più alto tra i 27 Paesi", area=AREA)
    out["prezzi"] = p
    c = eurostat("nrg_pc_204_c", since="2024", nrg_cons="KWH2500-4999", currency="EUR",
                 geo=["IT", "EU27_2020", "DE", "FR", "ES"])
    c = c[c.nrg_prc.isin(["NRG_SUP", "NETC", "TAX_FEE_LEV_CHRG", "VAT", "TAX_RNW", "TAX_CAP", "TAX_ENV",
                          "ALLOW_OTH"])]
    c = c.pivot_table(index=["geo", "time"], columns="nrg_prc", values="valore").reset_index()
    salva(c, "03b_ue_componenti_prezzo_elettrico", "Eurostat nrg_pc_204_c", ES.format("nrg_pc_204_c"),
          "componenti del prezzo dell'elettricità per le famiglie (2.500-4.999 kWh), euro/kWh, media annua: energia e "
          "fornitura (NRG_SUP), reti (NETC), tasse e oneri (TAX_FEE_LEV_CHRG, di cui rinnovabili TAX_RNW), IVA",
          area=AREA)
    out["componenti"] = c
    return out


# --- 2. Clima ------------------------------------------------------------------------------------------------------

def clima() -> dict:
    d = eurostat("nrg_chddr2_a", since="1981", unit="NR")
    d = d[d.geo.str.startswith("IT")].copy()
    d["time"] = d.time.astype(int)

    def medie(df):
        pv = df.pivot_table(index="geo", columns=["indic_nrg"], values="valore", aggfunc="mean")
        return pv

    rec = medie(d[d.time.between(2021, 2025)])
    old = medie(d[d.time.between(1981, 1990)])
    t = pd.DataFrame({"geo": rec.index, "hdd_2021_2025": rec.HDD.round(0).values, "cdd_2021_2025": rec.CDD.round(0).values})
    t["hdd_1981_1990"] = t.geo.map(old.HDD.round(0))
    t["cdd_1981_1990"] = t.geo.map(old.CDD.round(0))
    t["var_hdd_pct"] = ((t.hdd_2021_2025 / t.hdd_1981_1990 - 1) * 100).round(0)
    t["cdd_volte_1981_1990"] = (t.cdd_2021_2025 / t.cdd_1981_1990).round(1)
    t["livello"] = t.geo.str.len().map({2: "Italia", 3: "NUTS1", 4: "NUTS2", 5: "NUTS3"})
    t = t.sort_values(["livello", "hdd_2021_2025"]).reset_index(drop=True)
    salva(t, "03b_gradi_giorno", "Eurostat nrg_chddr2_a (JRC, dati climatici)", ES.format("nrg_chddr2_a"),
          "gradi giorno di riscaldamento (HDD, base 18 °C con soglia 15 °C) e di raffrescamento (CDD, base 21 °C con "
          "soglia 24 °C), medie annue 2021-2025 e 1981-1990, per NUTS1, NUTS2 (regioni) e NUTS3 (province)",
          area=AREA)
    reg = {}
    for r, cod in NUTS2.items():
        x = t[t.geo.isin(cod)]
        reg[r] = {"hdd_2021_2025": x.hdd_2021_2025.mean().round(0), "cdd_2021_2025": x.cdd_2021_2025.mean().round(0),
                  "cdd_1981_1990": x.cdd_1981_1990.mean().round(0)}
    return {"tab": t, "reg": pd.DataFrame(reg).T}


# --- 3. Povertà energetica e bonus ---------------------------------------------------------------------------------

# CGIA, Ufficio studi, 11/4/2026, tab. 1: famiglie e individui in povertà energetica 2024 e incidenza % (OIPE).
POV_EN = {"Puglia": (302591, 699529, 18.1), "Calabria": (143453, 318192, 17.4), "Molise": (22649, 48769, 17.0),
          "Sardegna": (114964, 238268, 15.3), "Sicilia": (302452, 687145, 14.4), "Basilicata": (33806, 74488, 14.1),
          "Trentino-Alto Adige": (53490, 119100, 11.0), "Piemonte": (205062, 428044, 10.1),
          "Abruzzo": (45622, 101200, 8.0), "Campania": (175964, 434008, 7.8), "Liguria": (59132, 115903, 7.7),
          "Emilia-Romagna": (157757, 338010, 7.6), "Lombardia": (331371, 720096, 7.2),
          "Valle d'Aosta": (4210, 8427, 6.9), "Umbria": (25301, 55166, 6.5), "Veneto": (139845, 314451, 6.5),
          "Toscana": (104492, 226042, 6.2), "Marche": (38844, 87068, 5.9), "Friuli-Venezia Giulia": (31429, 65417, 5.5),
          "Lazio": (134552, 284532, 5.0)}
# ARERA 413/2026/I/com, figure 7 e 12: nuclei con bonus sociale per disagio economico riconosciuto nel 2025.
BONUS = {"Campania": (456754, 218549), "Sicilia": (408764, 116333), "Lombardia": (293552, 255499),
         "Puglia": (245160, 156965), "Lazio": (234454, 164607), "Calabria": (160854, 54882),
         "Piemonte": (154792, 122842), "Emilia-Romagna": (124024, 110930), "Veneto": (111711, 96041),
         "Toscana": (108108, 84792), "Sardegna": (90534, 1603), "Liguria": (60748, 49249), "Abruzzo": (51745, 43056),
         "Marche": (45205, 38907), "Friuli-Venezia Giulia": (33842, 26383), "Umbria": (30431, 24930),
         "Basilicata": (27076, 18786), "Trentino-Alto Adige": (19317, 9822), "Molise": (13311, 9888),
         "Valle d'Aosta": (3512, 1218)}


def poverta_bonus() -> pd.DataFrame:
    t_cgia = testo_pdf(scarica_pdf(URL_CGIA, "03b_cgia_poverta_energetica_2026.pdf"))
    controlla(t_cgia, [f"{a:,}".replace(",", ".") + " " + f"{b:,}".replace(",", ".") + " " + f"{c:.1f}".replace(".", ",")
                       for a, b, c in POV_EN.values()], "CGIA tab. 1")
    t_b = testo_pdf(scarica_pdf(URL_BONUS, "03b_arera_bonus_sociali_2025.pdf"))
    controlla(t_b, [f"{e:,}" for e, _ in BONUS.values()] + [f"{g:,}" for _, g in BONUS.values()], "ARERA bonus")
    righe = []
    for r in REG:
        fam_pe, ind_pe, inc = POV_EN[r]
        be, bg = BONUS[r]
        famiglie = fam_pe / inc * 100
        righe.append({"regione": r, "macroarea": MACRO[r], "incidenza_poverta_energetica_2024_pct": inc,
                      "famiglie_poverta_energetica_2024": fam_pe, "persone_poverta_energetica_2024": ind_pe,
                      "famiglie_stimate": round(famiglie), "bonus_elettrico_2025": be, "bonus_gas_2025": bg,
                      "bonus_elettrico_ogni_100_famiglie": round(be / famiglie * 100, 1),
                      "bonus_gas_ogni_100_famiglie": round(bg / famiglie * 100, 1),
                      "bonus_elettrici_per_famiglia_in_pe": round(be / fam_pe, 2)})
    t = pd.DataFrame(righe).sort_values("incidenza_poverta_energetica_2024_pct", ascending=False).reset_index(drop=True)
    salva(t, "03b_poverta_energetica_bonus_regioni",
          "OIPE, La povertà energetica in Italia nel 2024 (via CGIA, nota dell'11/4/2026, tab. 1); ARERA, rapporto "
          "413/2026/I/com sui bonus sociali 2025, figure 7 e 12", URL_CGIA,
          "TRASCRITTE dai PDF e controllate sul testo; famiglie stimate = famiglie in povertà energetica / incidenza "
          "(CGIA usa le famiglie ISTAT al 31/12/2024); povertà energetica secondo l'indicatore OIPE (LIHC più famiglie "
          "con spesa per riscaldamento nulla e spesa totale sotto la mediana); bonus per disagio economico, esclusi "
          f"disagio fisico e contributo straordinario; bonus ARERA: {URL_BONUS}", area=AREA)
    return t


# --- 4. Continuità del servizio elettrico ---------------------------------------------------------------------------

def continuita() -> pd.DataFrame:
    chiavi = {"Piemonte": "Piemonte", "Valle d'Aosta": "Valle d'Aosta", "Lombardia": "Lombardia",
              "Trentino-Alto Adige": "Trentino", "Veneto": "Veneto", "Friuli-Venezia Giulia": "Friuli",
              "Liguria": "Liguria", "Emilia-Romagna": "Emilia", "Toscana": "Toscana", "Umbria": "Umbria",
              "Marche": "Marche", "Lazio": "Lazio", "Abruzzo": "Abruzzo", "Molise": "Molise", "Campania": "Campania",
              "Puglia": "Puglia", "Basilicata": "Basilicata", "Calabria": "Calabria", "Sicilia": "Sicilia",
              "Sardegna": "Sardegna"}
    righe = []
    for conc in ("Alta", "Media", "Bassa"):
        t = testo_pdf(scarica_pdf(URL_CONT.format(conc), f"03b_arera_continuita_{conc.lower()}_2024.pdf"))
        for riga in t.splitlines():
            m = re.search(r"^\d+ (.+) ([\d.]+) (\d+,\d+) (\d+,\d+) (\d+,\d+)$", riga)
            if not m:
                continue
            reg = next((r for r, k in chiavi.items() if f" {k}" in f" {m.group(1)}"), "")
            if not reg:
                continue
            righe.append({"concentrazione": conc.lower(), "regione": reg, "impresa": m.group(1).split(f" {chiavi[reg]}")[0],
                          "utenti_bt": int(m.group(2).replace(".", "")), "durata_min": num(m.group(3)),
                          "numero": num(m.group(4))})
    d = pd.DataFrame(righe)
    print(f"  continuità: {len(d)} righe impresa-regione-ambito lette")
    d["dur_x_u"] = d.durata_min * d.utenti_bt
    d["num_x_u"] = d.numero * d.utenti_bt

    def agg(g):
        return pd.Series({"utenti_bt": g.utenti_bt.sum(), "durata_min": round(g.dur_x_u.sum() / g.utenti_bt.sum(), 1),
                          "numero": round(g.num_x_u.sum() / g.utenti_bt.sum(), 2)})
    tot = d.groupby("regione").apply(agg, include_groups=False)
    per_c = d.groupby(["regione", "concentrazione"]).apply(agg, include_groups=False).unstack()
    t = pd.DataFrame({"regione": tot.index, "macroarea": tot.index.map(MACRO), "utenti_bt": tot.utenti_bt.astype(int).values,
                      "durata_min_per_utente": tot.durata_min.values, "interruzioni_per_utente": tot.numero.values})
    for c in ("alta", "media", "bassa"):
        t[f"durata_min_{c}_concentrazione"] = t.regione.map(per_c[("durata_min", c)])
    it = agg(d)
    t["rapporto_media_italia_durata"] = (t.durata_min_per_utente / it.durata_min).round(2)
    t = t.sort_values("durata_min_per_utente", ascending=False).reset_index(drop=True)
    for c in ("alta", "media", "bassa"):
        x = d[d.concentrazione == c]
        print(f"  Italia {c} concentrazione: {x.dur_x_u.sum() / x.utenti_bt.sum():.1f} minuti")
    salva(t, "03b_continuita_elettrica_regioni", "ARERA, pubblicazione comparativa della continuità del servizio "
          "elettrico 2024 (ambiti ad alta, media e bassa concentrazione)", URL_CONT_PAG,
          f"PDF letti con pdfplumber; durata annua delle interruzioni senza preavviso lunghe (minuti per utente BT) e "
          f"numero delle interruzioni senza preavviso lunghe e brevi per utente BT; media della regione ponderata per "
          f"gli utenti BT delle imprese; Italia {it.durata_min:.1f} minuti e {it.numero:.2f} interruzioni; ambiti: "
          f"alta = comuni oltre 50.000 abitanti, media 5.000-50.000, bassa sotto 5.000", area=AREA)
    return t


# --- 5. Fotovoltaico e comunità energetiche ------------------------------------------------------------------------

# GSE, Rapporto statistico solare fotovoltaico 2025, tab. 24 (settore residenziale): impianti, MW, GWh,
# impianti ogni 1.000 abitanti, W per abitante.
FV_RES = {"Abruzzo": (43489, 244, 265, 34, 192), "Basilicata": (20851, 99, 112, 39, 185),
          "Calabria": (54162, 305, 340, 29, 166), "Campania": (82805, 471, 499, 15, 84),
          "Emilia-Romagna": (174203, 904, 872, 39, 203), "Friuli-Venezia Giulia": (77278, 438, 417, 65, 367),
          "Lazio": (131609, 688, 725, 23, 120), "Liguria": (19427, 102, 95, 13, 68),
          "Lombardia": (290200, 1538, 1418, 29, 154), "Marche": (52829, 270, 289, 36, 182),
          "Molise": (7664, 43, 48, 26, 150), "Piemonte": (114688, 656, 634, 27, 154),
          "Puglia": (102240, 541, 614, 26, 139), "Sardegna": (65132, 339, 387, 41, 216),
          "Sicilia": (121986, 678, 774, 25, 141), "Toscana": (94389, 499, 503, 26, 136),
          "Bolzano": (12104, 92, 95, 23, 171), "Trento": (29651, 143, 144, 54, 263),
          "Umbria": (32736, 177, 185, 38, 208), "Valle d'Aosta": (3766, 20, 22, 31, 165),
          "Veneto": (250819, 1355, 1317, 52, 279), "Italia": (1782028, 9605, 9755, 30, 163)}
# Legambiente, «Energia condivisa» (marzo 2026), su dati GSE a dicembre 2025: configurazioni di autoconsumo
# (totale, di cui CER) e potenza in kW (totale, di cui CER).
CER = {"Lombardia": (240, 145, 20127, 7040), "Piemonte": (198, 124, 31141, 25603), "Sicilia": (180, 96, 11719, 7841),
       "Veneto": (143, 95, 16452, 9119), "Emilia-Romagna": (105, 44, 10532, 6675),
       "Trentino-Alto Adige": (91, 46, 7739, 4034), "Toscana": (79, 52, 4928, 3225), "Sardegna": (69, 52, 7471, 3669),
       "Puglia": (67, 33, 3139, 1546), "Lazio": (66, 30, 4805, 3816), "Campania": (55, 33, 2498, 1914),
       "Abruzzo": (50, 21, 3281, 1794), "Calabria": (49, 34, 3357, 2786), "Friuli-Venezia Giulia": (49, 44, 8438, 8058),
       "Marche": (42, 20, 6107, 2453), "Umbria": (25, 12, 2383, 1532), "Liguria": (21, 11, 1461, 1307),
       "Molise": (17, 6, 1301, 1119), "Basilicata": (8, 4, 1351, 1280), "Valle d'Aosta": (7, 2, 308, 151)}


def fotovoltaico_cer(pop: dict) -> pd.DataFrame:
    t = testo_pdf(scarica_pdf(URL_GSE_FV, "03b_gse_fotovoltaico_2025.pdf", ripiego=URL_GSE_FV_COPIA))
    sint = {}
    for riga in t.split("=== PAGINA 6 ===")[0].splitlines():
        m = re.match(r"^([A-Za-z' ]+?) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)$", riga.strip())
        if m:
            r = norm(m.group(1)) or ("Italia" if m.group(1) == "ITALIA" else "")
            if r:
                v = [int(x.replace(".", "")) for x in m.groups()[1:]]
                a = sint.setdefault(r, [0] * 7)
                sint[r] = [x + y for x, y in zip(a, v)]
    print(f"  GSE dati di sintesi: {len(sint)} righe (attese 21 con Italia)")
    controlla(t, [f"{v[0]:,}".replace(",", ".") for k, v in FV_RES.items() if k not in ("Italia",)][:10],
              "GSE tab. 24 (prime 10)")
    righe = []
    for r in REG:
        if r == "Trentino-Alto Adige":
            fr = [a + b for a, b in zip(FV_RES["Bolzano"][:3], FV_RES["Trento"][:3])]
        else:
            fr = FV_RES[r][:3]
        s = sint.get(r, [None] * 7)
        c = CER[r]
        p = pop[r]
        righe.append({"regione": r, "macroarea": MACRO[r], "popolazione_2025": p,
                      "fv_impianti_totali": s[0], "fv_mw_totali": s[1], "fv_w_per_abitante": round(s[1] * 1e6 / p),
                      "fv_impianti_residenziali": fr[0], "fv_mw_residenziali": fr[1],
                      "fv_residenziali_ogni_1000_abitanti": round(fr[0] / p * 1000, 1),
                      "fv_accumuli": s[2], "configurazioni_autoconsumo_dic2025": c[0], "cer_dic2025": c[1],
                      "kw_autoconsumo_dic2025": c[2], "cer_ogni_100000_abitanti": round(c[1] / p * 1e5, 2),
                      "kw_autoconsumo_ogni_1000_abitanti": round(c[2] / p * 1000, 2)})
    d = pd.DataFrame(righe).sort_values("fv_residenziali_ogni_1000_abitanti").reset_index(drop=True)
    salva(d, "03b_fotovoltaico_cer_regioni", "GSE, Solare fotovoltaico - Rapporto statistico 2025 (dati di sintesi e "
          "tab. 24); Legambiente, Energia condivisa (marzo 2026), su dati GSE a dicembre 2025; popolazione Eurostat "
          "demo_r_d2jan", URL_GSE_FV,
          "impianti in esercizio al 31/12/2025; settore residenziale TRASCRITTO dalla tab. 24; CER e configurazioni "
          f"TRASCRITTE da {URL_LEGAMB} (dati GSE a dicembre 2025: 1.561 configurazioni, di cui 904 CER, 148,5 MW); il "
          "GSE riporta numeri più alti a metà 2026 (3.630 CER in esercizio al 30/6/2026) con una definizione diversa",
          area=AREA)
    return d


# --- 6. Superbonus ---------------------------------------------------------------------------------------------------

def superbonus(pop: dict) -> pd.DataFrame:
    t = testo_pdf(scarica_pdf(URL_ENEA_SB, "03b_enea_superbonus_2026_10.pdf"))
    righe = []
    for pg in t.split("=== PAGINA ")[2:]:
        linee = pg.splitlines()
        if len(linee) < 4:
            continue
        r = norm(linee[3])
        m_e = re.search(r"N\. di edifici ([\d.]+)", pg)
        m_i = re.search(r"Totale inves\S* ammessi a detrazione ([\d.]+,\d+)", pg)
        m_d = re.search(r"Detrazioni maturate per i lavori conclusi ([\d.]+,\d+)", pg)
        m_c = re.search(r"N\. di edifici condominiali ([\d.]+)", pg)
        if r and m_e and m_i and m_d:
            righe.append({"regione": r, "edifici": int(m_e.group(1).replace(".", "")),
                          "edifici_condominiali": int(m_c.group(1).replace(".", "")) if m_c else None,
                          "investimenti_ammessi_mld": round(num(m_i.group(1)) / 1e9, 3),
                          "detrazioni_maturate_mld": round(num(m_d.group(1)) / 1e9, 3)})
    d = pd.DataFrame(righe).groupby("regione", as_index=False).sum()
    print(f"  Superbonus: {len(d)} regioni lette")
    d["macroarea"] = d.regione.map(MACRO)
    d["popolazione_2025"] = d.regione.map(pop)
    d["detrazioni_euro_per_abitante"] = (d.detrazioni_maturate_mld * 1e9 / d.popolazione_2025).round(0)
    d["edifici_ogni_1000_abitanti"] = (d.edifici / d.popolazione_2025 * 1000).round(2)
    tot = d.detrazioni_maturate_mld.sum() * 1e9 / d.popolazione_2025.sum()
    d["rapporto_media_italia"] = (d.detrazioni_euro_per_abitante / tot).round(2)
    d = d.sort_values("detrazioni_euro_per_abitante", ascending=False).reset_index(drop=True)
    salva(d, "03b_superbonus_regioni", "ENEA, SuperEcobonus, bollettino al 31 ottobre 2026", URL_ENEA_SB,
          f"PDF letto con pdfplumber; detrazioni maturate per i lavori conclusi = onere a carico dello Stato; media "
          f"Italia {tot:.0f} euro per abitante (popolazione Eurostat al 1/1/2025)", area=AREA)
    return d


# --- 7. Spesa per fonte (ISTAT 2013) ----------------------------------------------------------------------------------

def spesa_istat() -> pd.DataFrame | None:
    dest = RAW / "03b_istat_cenerg1.csv"
    try:
        d = istat("18_635_DF_DCCV_CENERG_1", timeout=(30, 600))  # type: ignore[arg-type]
        RAW.mkdir(parents=True, exist_ok=True)
        d.to_csv(dest, index=False)
    except Exception as e:  # noqa: BLE001
        if not dest.exists():
            print(f"  attenzione: ISTAT CENERG non disponibile ({e.__class__.__name__}): salto")
            return None
        print(f"  attenzione: ISTAT non raggiungibile ({e.__class__.__name__}), uso {dest.name}")
        d = pd.read_csv(dest)
    tot = d[d.DATA_TYPE == "ENER_SOUR_EXP"].pivot_table(index="REF_AREA", columns="ENERGY_SOURCE", values="OBS_VALUE")
    d = d[d.DATA_TYPE == "ENER_SOUR_EXP_AV"]
    nomi = {"IT": "Italia", "ITC": "Nord-Ovest", "ITD": "Nord-Est", "ITE": "Centro", "ITF": "Sud", "ITG": "Isole",
            "ITC1": "Piemonte", "ITC2": "Valle d'Aosta", "ITC3": "Liguria", "ITC4": "Lombardia",
            "ITDA": "Trentino-Alto Adige", "ITD1": "Bolzano", "ITD2": "Trento", "ITD3": "Veneto",
            "ITD4": "Friuli-Venezia Giulia", "ITD5": "Emilia-Romagna", "ITE1": "Toscana", "ITE2": "Umbria",
            "ITE3": "Marche", "ITE4": "Lazio", "ITF1": "Abruzzo", "ITF2": "Molise", "ITF3": "Campania",
            "ITF4": "Puglia", "ITF5": "Basilicata", "ITF6": "Calabria", "ITFG": "Mezzogiorno", "ITG1": "Sicilia",
            "ITG2": "Sardegna"}
    pv = d.pivot_table(index="REF_AREA", columns="ENERGY_SOURCE", values="OBS_VALUE")
    nf = {"ELECTR": "elettricita", "H_OIL": "gasolio", "LPG": "gpl", "METAN": "metano"}
    pv.columns = [f"media_{nf[c]}_euro_per_famiglia_utente" for c in pv.columns]
    t = pv.reset_index().rename(columns={"REF_AREA": "codice"})
    t.insert(1, "territorio", t.codice.map(nomi))
    for c, n in nf.items():
        t[f"quota_{n}_su_spesa_totale_pct"] = t.codice.map((tot[c] / tot["ALL"] * 100).round(1))
    t["quota_gasolio_gpl_pct"] = (t.quota_gasolio_su_spesa_totale_pct.fillna(0)
                                  + t.quota_gpl_su_spesa_totale_pct.fillna(0)).round(1)
    t["spesa_totale_mln_euro"] = t.codice.map((tot["ALL"] / 1000).round(0))
    t = t.sort_values("quota_gasolio_gpl_pct", ascending=False).reset_index(drop=True)
    salva(t, "03b_spesa_energia_fonte_regioni_2013", "ISTAT, Indagine sui consumi energetici delle famiglie, flusso "
          "18_635_DF_DCCV_CENERG_1", "https://esploradati.istat.it/SDMXWS/rest/data/IT1,18_635_DF_DCCV_CENERG_1,1.0/ALL",
          "anno 2013 (ultimo in SDMX; l'indagine 2021 non è pubblicata in questo formato); spesa media annua in euro "
          "per famiglia che usa la fonte (ENER_SOUR_EXP_AV) e quota di ciascuna fonte sulla spesa totale della "
          "regione per elettricità, metano, gasolio e GPL (ENER_SOUR_EXP, migliaia di euro); legna e pellet esclusi",
          area=AREA)
    return t


# --- 9. Cifre trascritte -----------------------------------------------------------------------------------------------

CIFRE = [
    # (tema, voce, valore, unità, anno, fonte, url)
    ("povertà energetica", "Famiglie in povertà energetica (OIPE)", 9.1, "% famiglie", 2024, "OIPE via Banca d'Italia QEF 1083/2026", URL_QEF),
    ("povertà energetica", "Famiglie in povertà energetica (OIPE)", 2426985, "famiglie", 2024, "CGIA su OIPE, tab. 1", URL_CGIA),
    ("povertà energetica", "Incidenza nel Mezzogiorno", 13.4, "% famiglie", 2024, "CGIA su OIPE, tab. 1", URL_CGIA),
    ("povertà energetica", "Incidenza nel Centro", 5.6, "% famiglie", 2024, "CGIA su OIPE, tab. 1", URL_CGIA),
    ("povertà energetica", "Incidenza nel Nord-Ovest", 8.1, "% famiglie", 2024, "CGIA su OIPE, tab. 1", URL_CGIA),
    ("povertà energetica", "Incidenza nel Nord-Est", 7.3, "% famiglie", 2024, "CGIA su OIPE, tab. 1", URL_CGIA),
    ("povertà energetica", "Povertà energetica con bonus sociali (stima Istat-Banca d'Italia)", 9.0, "% famiglie", 2023, "QEF 1083/2026, tab. 4.1", URL_QEF),
    ("povertà energetica", "Povertà energetica senza bonus sociali (stima)", 9.5, "% famiglie", 2023, "QEF 1083/2026, tab. 4.1", URL_QEF),
    ("povertà energetica", "Povertà energetica con bonus sociali (stima)", 7.7, "% famiglie", 2022, "QEF 1083/2026, tab. 4.1", URL_QEF),
    ("povertà energetica", "Povertà energetica senza bonus sociali (stima)", 8.6, "% famiglie", 2022, "QEF 1083/2026, tab. 4.1", URL_QEF),
    ("povertà energetica", "Quota di famiglie in povertà energetica che riceve il bonus elettrico", 20, "% (meno di un quinto)", 2024, "QEF 1083/2026 cita OIPE 2025", URL_QEF),
    ("povertà energetica", "Famiglie in povertà energetica: componente LIHC", 1300000, "famiglie", 2024, "OIPE, slide Valbonesi (ACLI, 26/6/2026)", "https://static.acli.it/wp-content/uploads/2026/06/slide-Paola-Valbonesi-poverta-energetica.pdf"),
    ("povertà energetica", "Famiglie in povertà energetica: componente nascosta (riscaldamento a zero)", 1100000, "famiglie", 2024, "OIPE, slide Valbonesi (ACLI, 26/6/2026)", "https://static.acli.it/wp-content/uploads/2026/06/slide-Paola-Valbonesi-poverta-energetica.pdf"),
    ("accesso al gas", "Famiglie con almeno un punto di riconsegna gas (mercato libero) - Nord-Est", 81.1, "% famiglie", 2023, "QEF 1083/2026, tab. 6.1 (HBS-SII)", URL_QEF),
    ("accesso al gas", "Famiglie con almeno un punto di riconsegna gas (mercato libero) - Nord-Ovest", 76.6, "% famiglie", 2023, "QEF 1083/2026, tab. 6.1", URL_QEF),
    ("accesso al gas", "Famiglie con almeno un punto di riconsegna gas (mercato libero) - Centro", 73.0, "% famiglie", 2023, "QEF 1083/2026, tab. 6.1", URL_QEF),
    ("accesso al gas", "Famiglie con almeno un punto di riconsegna gas (mercato libero) - Sud", 56.8, "% famiglie", 2023, "QEF 1083/2026, tab. 6.1", URL_QEF),
    ("accesso al gas", "Famiglie con almeno un punto di riconsegna gas (mercato libero) - Isole", 30.2, "% famiglie", 2023, "QEF 1083/2026, tab. 6.1", URL_QEF),
    ("accesso al gas", "Famiglie con almeno un punto di riconsegna gas (mercato libero) - Italia", 67.9, "% famiglie", 2023, "QEF 1083/2026, tab. 6.1", URL_QEF),
    ("accesso al gas", "Famiglie con almeno un punto di prelievo elettrico (mercato libero) - Italia", 71.3, "% famiglie", 2023, "QEF 1083/2026, tab. 6.1", URL_QEF),
    ("bonus sociali", "Nuclei con bonus elettrico per disagio economico", 2674148, "nuclei", 2025, "ARERA 413/2026/I/com, tab. 2", URL_BONUS),
    ("bonus sociali", "Nuclei con bonus gas per disagio economico", 1605488, "nuclei", 2025, "ARERA 413/2026/I/com, tab. 2", URL_BONUS),
    ("bonus sociali", "Nuclei con contributo straordinario (classi X, Y, Z)", 3417660, "nuclei", 2025, "ARERA 413/2026/I/com", URL_BONUS),
    ("bonus sociali", "Importo del contributo straordinario", 683, "mln euro", 2025, "ARERA 413/2026/I/com", URL_BONUS),
    ("bonus sociali", "Bonus gas per zona climatica A/B", 4.24, "% dei bonus gas", 2025, "ARERA 413/2026/I/com, tab. 3", URL_BONUS),
    ("bonus sociali", "Bonus gas per zona climatica C", 24.98, "% dei bonus gas", 2025, "ARERA 413/2026/I/com, tab. 3", URL_BONUS),
    ("bonus sociali", "Bonus gas per zona climatica D", 26.84, "% dei bonus gas", 2025, "ARERA 413/2026/I/com, tab. 3", URL_BONUS),
    ("bonus sociali", "Bonus gas per zona climatica E", 42.87, "% dei bonus gas", 2025, "ARERA 413/2026/I/com, tab. 3", URL_BONUS),
    ("bonus sociali", "Bonus gas per zona climatica F", 1.07, "% dei bonus gas", 2025, "ARERA 413/2026/I/com, tab. 3", URL_BONUS),
    ("bonus sociali", "Bonus elettrici riconosciuti nelle Isole", 18.67, "% dei bonus elettrici", 2025, "ARERA 413/2026/I/com, tab. 4", URL_BONUS),
    ("bonus sociali", "Bonus gas riconosciuti nelle Isole", 7.5, "% dei bonus gas", 2025, "ARERA 413/2026/I/com, tab. 4", URL_BONUS),
    ("bonus sociali", "Bonus riconosciuti dal SII in rapporto agli aventi diritto con fornitura (mancati: 0,3%)", 99.7, "%", 2025, "ARERA 413/2026/I/com", URL_BONUS),
    ("edifici", "APE in classe F o G, Italia (edifici residenziali, APE richiesti nel 2025)", 46, "% APE", 2025, "SAIE su dati SIAPE-ENEA, via Teleborsa 24/9/2026", URL_SIAPE),
    ("edifici", "APE in classe F o G - Campania", 61, "% APE", 2025, "SAIE su dati SIAPE-ENEA", URL_SIAPE),
    ("edifici", "APE in classe F o G - Lazio", 59, "% APE", 2025, "SAIE su dati SIAPE-ENEA", URL_SIAPE),
    ("edifici", "APE in classe F o G - Toscana", 59, "% APE", 2025, "SAIE su dati SIAPE-ENEA", URL_SIAPE),
    ("edifici", "APE in classe F o G - Basilicata", 57, "% APE", 2025, "SAIE su dati SIAPE-ENEA", URL_SIAPE),
    ("edifici", "APE in classe F o G - Molise", 56, "% APE", 2025, "SAIE su dati SIAPE-ENEA", URL_SIAPE),
    ("edifici", "APE in classe F o G - Puglia", 55, "% APE", 2025, "SAIE su dati SIAPE-ENEA", URL_SIAPE),
    ("edifici", "APE in classe F o G - Umbria", 54, "% APE", 2025, "SAIE su dati SIAPE-ENEA", URL_SIAPE),
    ("edifici", "APE in classe A1-A4 - Valle d'Aosta", 20, "% APE", 2025, "SAIE su dati SIAPE-ENEA", URL_SIAPE),
    ("edifici", "APE in classe A1-A4 - Bolzano", 18.7, "% APE", 2025, "SAIE su dati SIAPE-ENEA", URL_SIAPE),
    ("edifici", "APE in classe A1-A4 - Lombardia", 18, "% APE", 2025, "SAIE su dati SIAPE-ENEA", URL_SIAPE),
    ("edifici", "APE in classe A1-A4 - Italia", 11, "% APE", 2025, "SAIE su dati SIAPE-ENEA", URL_SIAPE),
    ("edifici", "APE in classe F o G - province massime (Isernia, Rieti, Enna)", 70, "% APE", 2025, "SAIE su dati SIAPE-ENEA", URL_SIAPE),
    ("edifici", "APE in classe F o G, Italia, residenziale (APE emessi nel 2024)", 45.3, "% APE", 2024, "ENEA-CTI, RACEE 2025, executive summary", "https://italiainclassea.enea.it/filesystemMedia/1/2025/10/2f16ffcb3d0eecb5a29f7c132b1c2856.pdf"),
    ("edifici", "APE nel SIAPE (archivio nazionale)", 8.5, "milioni", 2026, "QEF 1083/2026, nota 5", URL_QEF),
    ("prezzi", "PUN Index GME, media annua", 115.32, "euro/MWh", 2025, "GME (serie 03_pun_gme)", "https://www.mercatoelettrico.org"),
    ("prezzi", "Prezzo zonale medio maggio 2026 - Nord e Centro Nord", 123, "euro/MWh", 2026, "GME, newsletter giugno 2026", URL_GME_GIU26),
    ("prezzi", "Prezzo zonale medio maggio 2026 - altre zone (minimo)", 111, "euro/MWh", 2026, "GME, newsletter giugno 2026", URL_GME_GIU26),
    ("prezzi", "Prezzo zonale medio maggio 2026 - altre zone (massimo)", 114, "euro/MWh", 2026, "GME, newsletter giugno 2026", URL_GME_GIU26),
    ("prezzi", "PUN Index GME maggio 2026", 119.35, "euro/MWh", 2026, "GME, newsletter giugno 2026", URL_GME_GIU26),
    ("prezzi", "Prezzo zonale baseload dicembre 2025 - Nord", 115.50, "euro/MWh", 2025, "GME, dati di sintesi dicembre 2025", URL_GME_DIC25),
    ("prezzi", "Prezzo zonale baseload dicembre 2025 - Calabria", 114.69, "euro/MWh", 2025, "GME, dati di sintesi dicembre 2025", URL_GME_DIC25),
    ("prezzi", "Prezzo zonale baseload dicembre 2025 - Sicilia", 115.00, "euro/MWh", 2025, "GME, dati di sintesi dicembre 2025", URL_GME_DIC25),
    ("prezzi", "Prezzo medio del gas sul mercato a marzo 2026 (dopo il conflitto in Iran)", 53, "euro/MWh", 2026, "CGIA su GME, 11/4/2026", URL_CGIA),
    ("prezzi", "Prezzo medio dell'elettricità sul mercato a marzo 2026", 143, "euro/MWh", 2026, "CGIA su GME, 11/4/2026", URL_CGIA),
    ("sussidi", "Agevolazione gasolio da riscaldamento nelle zone svantaggiate (EN.SI.22a)", 49.9, "mln euro", 2025, "MASE, Catalogo SAD/SAF VIII ed.", URL_SAD),
    ("sussidi", "Agevolazione GPL da riscaldamento nelle zone svantaggiate (EN.SI.22b)", 70.5, "mln euro", 2025, "MASE, Catalogo SAD/SAF VIII ed.", URL_SAD),
    ("sussidi", "IVA agevolata 10% sul gas domestico (IVA.11)", 431.6, "mln euro", 2025, "MASE, Catalogo SAD/SAF VIII ed.", URL_SAD),
    ("rinnovabili", "Impianti fotovoltaici in esercizio", 2090496, "impianti", 2025, "GSE, Rapporto statistico FV 2025", URL_GSE_FV),
    ("rinnovabili", "Potenza fotovoltaica installata", 43687, "MW", 2025, "GSE, Rapporto statistico FV 2025", URL_GSE_FV),
    ("rinnovabili", "Impianti fotovoltaici residenziali", 1782028, "impianti", 2025, "GSE, Rapporto statistico FV 2025, tab. 24", URL_GSE_FV),
    ("rinnovabili", "Valore dell'energia prodotta dal FV residenziale (autoconsumo più immissione)", 2058, "mln euro", 2025, "GSE, Rapporto statistico FV 2025, nota 11", URL_GSE_FV),
    ("rinnovabili", "Configurazioni di autoconsumo diffuso (GSE, dicembre 2025)", 1561, "configurazioni", 2025, "Legambiente su dati GSE", URL_LEGAMB),
    ("rinnovabili", "Comunità energetiche rinnovabili (GSE, dicembre 2025)", 904, "CER", 2025, "Legambiente su dati GSE", URL_LEGAMB),
    ("rinnovabili", "Utenti delle CER (dicembre 2025)", 8653, "utenti", 2025, "Legambiente su dati GSE", URL_LEGAMB),
    ("rinnovabili", "CER in esercizio al 30/6/2026 (definizione GSE)", 3630, "CER", 2026, "GSE via Legambiente/associazioni (stampa)", "https://www.meteoweb.eu/2026/06/comunita-energetiche-associazioni-in-allarme-il-taglio-dei-fondi-frena-la-spinta-dei-territori/1001943528/"),
    ("rinnovabili", "Fondi PNRR per le CER dopo la revisione (contributo 40%, comuni fino a 50.000 abitanti)", 795.5, "mln euro", 2026, "Italia Solare via stampa", "https://www.meteoweb.eu/2026/06/comunita-energetiche-associazioni-in-allarme-il-taglio-dei-fondi-frena-la-spinta-dei-territori/1001943528/"),
]


def cifre() -> pd.DataFrame:
    d = pd.DataFrame(CIFRE, columns=["tema", "voce", "valore", "unita", "anno", "fonte", "url"])
    salva(d, "03b_cifre_trascritte", "Varie (ARERA, OIPE/CGIA, Banca d'Italia, GSE, GME, ENEA/SIAPE, MASE, Legambiente)",
          URL_BONUS, "cifre TRASCRITTE da PDF e pagine web; fonte e URL per ogni riga; le cifre di stampa (SIAPE via "
          "SAIE, CER a metà 2026, fondi PNRR) vanno riscontrate sulla fonte primaria prima di entrare in una scheda",
          area=AREA)
    return d


# --- 8. Quadro regionale -------------------------------------------------------------------------------------------

def popolazione() -> dict:
    d = eurostat("demo_r_d2jan", since="2025", sex="T", age="TOTAL", unit="NR")
    d = d[d.time == d.time.max()].set_index("geo").valore
    return {r: int(sum(d.get(c, 0) for c in cod)) for r, cod in NUTS2.items()}


def quadro(cl, pb, co, fv, sb) -> pd.DataFrame:
    q = pb[["regione", "macroarea", "incidenza_poverta_energetica_2024_pct", "bonus_elettrico_ogni_100_famiglie",
            "bonus_gas_ogni_100_famiglie", "bonus_elettrici_per_famiglia_in_pe"]].copy()
    q = q.merge(cl["reg"].reset_index().rename(columns={"index": "regione"}), on="regione", how="left")
    q = q.merge(co[["regione", "durata_min_per_utente", "interruzioni_per_utente", "durata_min_bassa_concentrazione"]],
                on="regione", how="left")
    q = q.merge(fv[["regione", "fv_residenziali_ogni_1000_abitanti", "fv_w_per_abitante", "cer_ogni_100000_abitanti"]],
                on="regione", how="left")
    q = q.merge(sb[["regione", "detrazioni_euro_per_abitante"]], on="regione", how="left")
    q = q.sort_values("incidenza_poverta_energetica_2024_pct", ascending=False).reset_index(drop=True)
    salva(q, "03b_quadro_regioni", "Elaborazione GovernAI su OIPE/CGIA, ARERA, Eurostat, GSE, Legambiente, ENEA",
          URL_BONUS, "una riga per regione (Trentino-Alto Adige unito); vedi le singole serie 03b_* per fonti e note; "
          "gradi giorno medi 2021-2025 (media semplice delle due Province autonome per il Trentino-Alto Adige)",
          area=AREA)
    corr = q.drop(columns=["regione", "macroarea"]).corr(method="spearman").round(2)
    corr = corr.reset_index().rename(columns={"index": "indicatore"})
    salva(corr, "03b_quadro_correlazioni", "Elaborazione GovernAI su 03b_quadro_regioni", URL_BONUS,
          "correlazioni di rango (Spearman) tra indicatori regionali, 20 regioni: descrittive, non causali", area=AREA)
    return q


def main() -> int:
    pd.set_option("display.width", 250)
    pd.set_option("display.max_columns", 40)
    u = ue()
    for k in ("riscaldamento", "arretrati_bollette"):
        x = u[k]
        print(k, x[x.geo.isin(["IT", "EU27_2020", "ES", "DE", "FR"])].to_string(index=False))
    p = u["prezzi"]
    print(p[p.geo.isin(["IT", "EU27_2020", "DE", "FR", "ES"])].to_string(index=False))
    print(u["componenti"].to_string(index=False))
    pop = popolazione()
    cl = clima()
    t = cl["tab"]
    print(t[t.livello.isin(["Italia", "NUTS2"])].to_string(index=False))
    print(t[t.livello == "NUTS3"].sort_values("cdd_2021_2025", ascending=False).head(12).to_string(index=False))
    pb = poverta_bonus()
    print(pb.to_string(index=False))
    co = continuita()
    print(co.to_string(index=False))
    fv = fotovoltaico_cer(pop)
    print(fv.to_string(index=False))
    sb = superbonus(pop)
    print(sb.to_string(index=False))
    s = spesa_istat()
    if s is not None:
        print(s.to_string(index=False))
    cifre()
    q = quadro(cl, pb, co, fv, sb)
    print(q.to_string(index=False))
    print(pd.read_csv(RAW.parent / "serie" / "03b_quadro_correlazioni.csv").to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
