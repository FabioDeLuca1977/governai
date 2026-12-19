"""PNRR: cifre trascritte dai documenti ufficiali (spesa, prestiti, interessi, effetti sul PIL, dopo il 2026).
Ogni cifra è ricontrollata: lo script riapre il documento alla pagina indicata e cerca la frase. Se non la trova si ferma."""
import re

import pandas as pd
from pypdf import PdfReader

from fonti import eurostat, salva, scarica

AREA = "04j"
BIL = "https://www.rgs.mef.gov.it/_Documenti/VERSIONE-I/attivita_istituzionali/formazione_e_gestione_del_bilancio/bilancio_di_previsione/bilancio_finanziario/"
DOC = {
    "Corte dei conti, relazione PNRR maggio 2026": "https://documenti.camera.it/_dati/leg19/lavori/documentiparlamentari/indiceetesti/013bis/007_RS/INTERO_COM.pdf",
    "Corte dei conti, delibera 2/2026 affari europei": "https://www.corteconti.it/Download?id=61067e66-e65c-4211-bf62-15f19a9bd402",
    "UPB, audizione 12 ottobre 2026": "https://www.upbilancio.it/wp-content/uploads/2026/10/UPB-Audizione-DPFP-2026.pdf",
    "UPB, rapporto giugno 2026": "https://www.upbilancio.it/wp-content/uploads/2026/06/UPB-Rapporto-sulla-politica-di-bilancio-2026.pdf",
    "MEF, DPFP 2026": "https://www.mef.gov.it/export/sites/MEF/inevidenza/2026/article_00390/DPFP26.pdf",
    "MEF, bilancio 2026-2028": BIL + "2026-2028/DLB/DLB-04-AT-020-MEF.pdf",
    "MEF, bilancio 2027-2029": BIL + "2027-2029/DLB/DLB-04-AT-020-MEF.pdf",
    "MEF, decreto settima rata": "https://www.dt.mef.gov.it/export/sites/sitodt/modules/documenti_it/debito_pubblico/normativa_spalla_destra/Decreto-7-erogazione-NGEU.pdf",
}
CC, CE, UA, UR, DP, B1, B2, DE = DOC
# dato, valore, unità, documento, pagina del PDF, frase da ritrovare (spazi ignorati)
CIFRE = [
    ("Totale del Piano", 194.4, "mld euro", UA, 43, "194,4 miliardi assegnati"),
    ("Prestiti", 122.6, "mld euro", CE, 38, "122,6 miliardi"),
    ("Spesi al 5 ottobre 2026", 133.4, "mld euro", UA, 41, "spesi 133,4 miliardi"),
    ("Impegnati al 5 ottobre 2026", 193, "mld euro", UA, 41, "somme per 193 miliardi"),
    ("Impegnati ma non spesi", 59.6, "mld euro", UA, 41, "59,6 miliardi di finanziamenti impegnati ma non spesi"),
    ("Spesa dopo il 2026 (stima maggio 2026)", 24.2, "mld euro", CC, 17, "circa 24,2 miliardi"),
    ("Risparmi non usati per il Piano", 3.29, "mld euro", UA, 43, "ammontano a 3,29 miliardi"),
    ("Risorse del dispositivo europeo usate per spese aggiuntive", 136.2, "mld euro", UR, 28, "136,2 miliardi di euro del dispositivo RRF"),
    ("Effetto sul livello del PIL nel 2026, stima UPB", 1.8, "%", UR, 29, "picco dell’1,8 per cento"),
    ("Effetto sul livello del PIL nel 2030, stima UPB", 1.1, "%", UR, 29, "attesterebbe all'1,1 per cento"),
    ("Opere pubbliche finite, sul numero", 36.7, "%", CC, 24, "36,7 per cento"),
    ("Opere pubbliche finite, sul valore", 6.2, "%", CC, 24, "6,2 per cento"),
    ("Spesi per Ecobonus", 13.9, "mld euro", CC, 71, "oltre 13,9 riferibili all’Ecobonus"),
    ("Interessi pagati nel 2022", 0.0206, "mld euro", CE, 40, "20,6 milioni del 2022"),
    ("Interessi pagati nel 2025", 0.945, "mld euro", CE, 40, "945 del 2025"),
    ("Interessi pagati 2022-2025", 2.2, "mld euro", CE, 40, "per 2,2 miliardi"),
    ("Interessi previsti nel 2026", 2.8, "mld euro", B1, 1123, "2.800.000.000"),
    ("Interessi previsti nel 2027", 3.45, "mld euro", B2, 1122, "3.450.000.000"),
    ("Interessi previsti nel 2028", 3.45, "mld euro", B2, 1122, "3.450.000.000"),
    ("Interessi previsti nel 2029", 3.45, "mld euro", B2, 1122, "3.450.000.000"),
    ("Anni senza restituire capitale, per ogni rata", 10, "anni", DE, None, "preammortamento di dieci anni"),
    ("Durata di ogni rata di prestito", 30, "anni", DE, None, "quote capitali costanti dal decimo al trentesimo anno"),
    ("Prima quota di capitale da restituire", 2032, "anno", CE, 39, "a partire dal 2032"),
    ("Investimenti pubblici nel 2026, previsione", 4.0, "% del PIL", DP, 63, "Investimenti fissi lordi 3,9 4,0 3,9 3,6 3,5"),
    ("Investimenti pubblici nel 2029, previsione", 3.5, "% del PIL", DP, 63, "Investimenti fissi lordi 3,9 4,0 3,9 3,6 3,5"),
]


def piatto(x: str) -> str:
    return re.sub(r"\s+", "", x).replace("’", "'").lower()


def main() -> None:
    lettori, righe = {}, []
    for dato, val, unita, doc, pag, frase in CIFRE:
        if doc not in lettori:
            nome = AREA + "_" + re.sub(r"\W+", "_", doc.lower())[:40] + ".pdf"
            lettori[doc] = PdfReader(scarica(DOC[doc], nome))
        pagine = [lettori[doc].pages[pag - 1]] if pag else lettori[doc].pages
        if piatto(frase) not in piatto("".join(p.extract_text() or "" for p in pagine)):
            raise SystemExit(f"non trovato: «{frase}» in {doc}, pagina {pag}")
        righe.append({"dato": dato, "valore": val, "unita": unita, "documento": doc, "pagina_pdf": pag, "link": DOC[doc] + (f"#page={pag}" if pag else "")})
    salva(pd.DataFrame(righe), f"{AREA}_pnrr_cifre", "Corte dei conti, UPB, MEF: documenti 2025-2026", DOC[CC],
          "cifre trascritte; ogni frase ritrovata dallo script alla pagina indicata; il link di ogni cifra è nella colonna link", AREA)
    d = eurostat("nama_10_gdp", geo=["IT", "DE", "FR", "ES", "EU27_2020"], since=2019, na_item="B1GQ", unit="CLV10_MEUR")
    w = d.pivot_table(index="time", columns="geo", values="valore")
    w = (100 * (w / w.iloc[0] - 1)).round(1).reset_index().rename(columns={"time": "anno"})
    salva(w, f"{AREA}_crescita_dal_2019", "Eurostat, nama_10_gdp", d.attrs["url"], "PIL reale, variazione % dal 2019; nostro calcolo", AREA)
    print(w)


if __name__ == "__main__":
    main()
