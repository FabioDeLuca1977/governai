"""«Fai una domanda»: capisce la domanda, sceglie i dati ufficiali e fa i conti.

Gira dentro il browser di chi visita il sito (Pyodide), solo con la libreria di base. Non è un'intelligenza artificiale:
riconosce parole e regole scritte qui sotto. Se non è sicuro lo dice e chiede conferma, invece di indovinare.
"""
import difflib
import json
import re
import unicodedata

PAESI = {
    "IT": ("Italia", "in Italia", "italia|italiano|italiana|italiani|italiane|da noi|nel nostro paese"),
    "UE": ("Unione europea", "nell'Unione europea", "unione europea|media europea|media ue|media dell ue|ue|resto d europa|europa|europea|europeo|europei|europee"),
    "DE": ("Germania", "in Germania", "germania|tedesco|tedesca|tedeschi|tedesche"),
    "FR": ("Francia", "in Francia", "francia|francese|francesi"),
    "ES": ("Spagna", "in Spagna", "spagna|spagnolo|spagnola|spagnoli|spagnole"),
    "AT": ("Austria", "in Austria", "austria|austriaci|austriaca"),
    "BE": ("Belgio", "in Belgio", "belgio|belgi|belga"),
    "BG": ("Bulgaria", "in Bulgaria", "bulgaria|bulgari"),
    "CY": ("Cipro", "a Cipro", "cipro"),
    "HR": ("Croazia", "in Croazia", "croazia|croati"),
    "DK": ("Danimarca", "in Danimarca", "danimarca|danesi|danese"),
    "EE": ("Estonia", "in Estonia", "estonia|estoni"),
    "FI": ("Finlandia", "in Finlandia", "finlandia|finlandesi"),
    "GR": ("Grecia", "in Grecia", "grecia|greci|greca|greco"),
    "IE": ("Irlanda", "in Irlanda", "irlanda|irlandesi"),
    "LV": ("Lettonia", "in Lettonia", "lettonia|lettoni"),
    "LT": ("Lituania", "in Lituania", "lituania|lituani"),
    "LU": ("Lussemburgo", "in Lussemburgo", "lussemburgo"),
    "MT": ("Malta", "a Malta", "malta|maltesi"),
    "NL": ("Paesi Bassi", "nei Paesi Bassi", "paesi bassi|olanda|olandesi|olandese"),
    "PL": ("Polonia", "in Polonia", "polonia|polacchi|polacca"),
    "PT": ("Portogallo", "in Portogallo", "portogallo|portoghesi|portoghese"),
    "CZ": ("Cechia", "in Cechia", "cechia|repubblica ceca|cechi"),
    "SK": ("Slovacchia", "in Slovacchia", "slovacchia|slovacchi"),
    "RO": ("Romania", "in Romania", "romania|romeni|rumeni"),
    "SI": ("Slovenia", "in Slovenia", "slovenia|sloveni"),
    "SE": ("Svezia", "in Svezia", "svezia|svedesi|svedese"),
    "HU": ("Ungheria", "in Ungheria", "ungheria|ungheresi"),
}
FUORI_UE = ("stati uniti|negli usa|gli usa|america|americani|cina|giappone|regno unito|inghilterra|gran bretagna|svizzera|norvegia|islanda|"
            "russia|ucraina|turchia|india|brasile|albania|serbia|argentina|canada|mondo|mondiale|area euro|eurozona|zona euro")
LUOGHI = ("regione|regioni|provincia|province|comune|comuni|citta|nord|sud|mezzogiorno|centro italia|abruzzo|basilicata|calabria|campania|emilia|emilia romagna|"
          "friuli|lazio|liguria|lombardia|marche|molise|piemonte|puglia|sardegna|sicilia|toscana|trentino|alto adige|umbria|valle d aosta|veneto|"
          "roma|milano|napoli|torino|palermo|genova|bologna|firenze|bari|catania|venezia|verona")
# Un governo «conta» negli anni in cui è rimasto in carica più a lungo: la stessa regola di «Governi a confronto»
GOVERNI = {"governo attuale": (2022, None), "attuale governo": (2022, None), "questo governo": (2022, None), "governo di oggi": (2022, None), "governo in carica": (2022, None),
           "il governo": (2022, None), "meloni": (2022, None), "draghi": (2020, 2022), "conte": (2017, 2020), "gentiloni": (2016, 2017),
           "renzi": (2013, 2016), "letta": (2012, 2013), "monti": (2011, 2012)}
NUMERI = {"un": 1, "uno": 1, "due": 2, "tre": 3, "quattro": 4, "cinque": 5, "sei": 6, "sette": 7, "otto": 8, "nove": 9, "dieci": 10, "quindici": 15, "venti": 20}
SU = r"aument\w*|cresc\w*|sal(?:e|ito|ita|iti|ite|gono)|in piu|rialz\w*|cresciut\w*"
GIU = r"scend\w*|sces[oaie]|cal(?:a|o|ato|ata|ati|ate|ano)|diminui\w*|ridott[oaie]|riduce|riduzione|in meno|abbassat\w*|cala\w*"
CAMBIA = r"cambia\w*|variazion\w*|variat\w*|andat[oaie]|andament\w*|evolut\w*|peggiorat\w*|migliorat\w*|differenza|diventat\w*|passat[oaie]"
VUOTE = set("""a ad agli ai al all alla alle allo anche ancora anni anno avere avuto bene c che chi ci cio circa ci come con confronto confrontare confronta contro cosa cos cui d da dai dal dall dalla
 dalle dallo dammi degli dei del dell della delle dello dentro di dimmi dire dove e ed era erano essere fa fai fanno fare farmi fra fatto fino fu gli ha hai hanno ho i il in invece io l la le lei lo loro ma mai mi mia mio molto
 ne negli nei nel nell nella nelle nello nessun no noi non nostra nostro numero numeri o oggi ogni oppure ora adesso attualmente paese paesi stato stata stati state stanno sta per percentuale percento pero piu meno meglio peggio perche piu poi puoi
 qual quale quali qualche quando quant quanta quante quanti quanto quella quelle quelli quello questa queste questi questo rispetto s sa sapere sara se secondo sei sempre si sia siamo sono sopra sotto su sua sue sugli sui sul sull sulla sulle sullo suo suoi
 tasso livello quota dato dati tra troppo tu tua tuo tutta tutti tutto un una uno va vale valore valgono vanno vero veramente davvero vi voglio vorrei vuoi vostro era avevamo abbiamo avevano aveva ultimo ultimi ultima ultime
 alta alto alti alte bassa basso bassi basse maggiore minore massimo massima minimo minima primo prima primi ultimo classifica posto posizione media medio paragone paragonato paragonata mostrami fammi vedere spiegami
 governo dopo finora fino adesso covid pandemia scorso scorsa recente recenti recentemente tempo periodo totale spende spendono spendiamo spesa ci sono persone gente cittadini stare messa messi messo situazione problema
 rapporto pil rispetto quel quell c'e ce percentuali punti stiamo abbia abbiano dall inizio parte grande piccolo forte tanto tanti tante poco pochi record picco tot vs costa costano costava paga pagano paghiamo pagato pagati produce producono
 usa usano nasce nascono muore muoiono vive vivono vivere vengono viene visto confronti riguarda riguardo tema aggiornato aggiornati ufficiale ufficiali disponibile disponibili giu negli stesso stessa uguale simile superato supera superano sorpassato pari
 cioe salve ciao grazie favore piacere buongiorno com puo possibile investe investono investiamo pesa pesano li trovi trovo lavoratore lavoratori situazione elevato elevata elevati elevate principali tassi europa dato medi hanno sapete sai conosci dirmi direi quindi allora insomma oltre almeno davanti dietro migliore migliori peggiore peggiori posizionata posizionato piazza trova trovano fosse fossero siano facendo""".split())
DEBOLI = {"prezzi", "economia", "pil", "ricchezza", "abitanti", "rifiuti", "contributi", "salute", "ospedali", "luce", "corrente", "bollette", "popolazione", "crescita", "cresce", "crescono", "cresciamo", "guadagna", "guadagnano"}
CUMULA = {"prezzi", "aumento dei prezzi", "crescita dei prezzi", "carovita", "costo della vita", "rincari", "pil", "economia", "crescita", "crescita del pil", "crescita economica", "prodotto interno lordo"}
LIVELLO = {"prezzi", "carovita", "costo della vita", "rincari", "pil", "economia", "prodotto interno lordo"}  # «i prezzi sono saliti» parla dei prezzi, «l'inflazione è salita» parla del tasso
CONFRONTO = r"piu|meno|maggior[ei]?|minor[ei]?|alt[oaie]|bass[oaie]"
OPERAZIONI = {"valore": "Quanto vale", "variazione": "Quanto è cambiato", "cumulata": "Quanto è cresciuto in tutto", "classifica": "Classifica dei Paesi UE", "quando": "Quando è stato più alto o più basso"}
DATI = {}


def carica(testo):
    """Riceve docs/domande.json. Restituisce l'elenco delle misure per i menu."""
    DATI.clear()
    DATI.update(json.loads(testo))
    return json.dumps({"misure": [{"id": k, "nome": m["nome"], "anni": sorted({int(a) for g in m["dati"].values() for a in g}), "paesi": list(m["dati"]), "cumula": k in ("inflazione", "crescita")}
                                  for k, m in DATI["misure"].items()],
                       "paesi": {k: v[0] for k, v in PAESI.items()}, "operazioni": OPERAZIONI, "creato": DATI["creato"]}, ensure_ascii=False)


# ---------- capire la domanda ----------
def pulisci(t):
    t = unicodedata.normalize("NFD", t.lower().replace("₂", "2"))
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", t)).strip()


def cerca(parole, t):
    """Tutte le espressioni di «parole» presenti in t come parole intere, le più lunghe per prime."""
    return sorted({p for p in (parole.split("|") if isinstance(parole, str) else parole) if re.search(rf"\b{re.escape(p)}\b", t)}, key=len, reverse=True)


def togli(p, t):
    return re.sub(rf"\b{re.escape(p)}\b", " ", t)


def no(motivo, tipo, **altro):
    return {"stato": "no", "tipo": tipo, "motivo": motivo, **altro}


def capisci(domanda, anno_oggi=2026):
    q = pulisci(domanda)
    if not q:
        return no("Scrivi una domanda, per esempio: «La disoccupazione è scesa più in Italia o in Spagna?»", "vuota")
    M = DATI["misure"]
    note = []
    # errori di battitura: solo parole lunghe e molto simili a quelle conosciute
    noti = {w for m in M.values() for p in m["parole"] for w in p.split() if len(w) > 5} | {w for v in PAESI.values() for w in v[2].split("|") if len(w) > 5 and " " not in w}
    for w in q.split():
        if len(w) > 5 and w not in noti and w not in VUOTE and not re.fullmatch("|".join((SU, GIU, CAMBIA)), w):
            v = difflib.get_close_matches(w, noti, 1, 0.92)
            if v and v[0][:-1] != w[:-1]:
                q = re.sub(rf"\b{w}\b", v[0], q)
                note.append(f"Ho letto «{w}» come «{v[0]}».")
    t = re.sub(r"\b(in rapporto al|rispetto al|sul|in percentuale del|del|in percentuale al) pil\b", " ", q) if len(cerca("debito|deficit|spesa|sanita|scuola|istruzione|difesa|interessi|ricerca|investimenti|pensioni|tasse|pressione fiscale", q)) else q

    # 1. quale misura
    trovate = []
    for k, m in M.items():
        for p in cerca(m["parole"], t)[:1]:
            trovate.append((len(p), k, p))
    trovate.sort(key=lambda x: -x[0])
    scelte, resto = [], t
    for _, k, p in trovate:
        if re.search(rf"\b{re.escape(p)}\b", resto):
            scelte.append((k, p))
            resto = togli(p, resto)
    if len(scelte) > 1:
        forti = [s for s in scelte if s[1] not in DEBOLI] or ([s for s in scelte if s[1] not in ("crescita", "cresce", "crescono", "cresciamo")] or scelte)[:1]
        if any(s[1] in ("crescita", "cresce", "crescono") for s in scelte) and forti[0][1] not in ("crescita", "cresce", "crescono", "cresciamo"):
            resto += " cresciuto"  # «crescita del turismo»: chiede quanto è cambiato
        scelte = forti
    # 2. domande che i dati non possono risolvere
    if re.search(r"\b(perche|come mai|colpa|merito|grazie a|a causa|causa|cause|motivo|motivi|dipende dal|effetto|effetti)\b", q):
        return no("Chiedi il perché. I numeri dicono che cosa è successo, non perché: per le cause servono studi. Posso dirti quanto è cambiato.", "perche", misure=[s[0] for s in scelte])
    if re.search(r"\bse (io |lo stato |il governo |si |noi )?(togl\w+|abol\w+|aument(?!at)\w+|riduc\w+|tagli\w+|mett\w+|diminu\w+(?<!ita)(?<!ito)|elimin\w+|pag\w+|lavor\w+|spend\w+)|\b\w+(erebbe|erebbero|irebbe|irebbero|erei|remmo)\b|\b(sarebbe|farebbe|succede se|risparmia|risparmierei|risparmio|converrebbe)\b", q):
        return no("È una domanda «che cosa succederebbe se». Serve una simulazione preparata apposta, non un confronto tra numeri già misurati.", "ipotesi", misure=[s[0] for s in scelte])
    if re.search(r"\b(prevision\w*|previst\w*|futuro|prossim\w+|sara|saranno|aumentera|aumenteranno|scendera|scenderanno|calera|crescera|cresceranno|diventera|succedera)\b", q):
        return no("Chiedi del futuro. Qui ci sono solo numeri già misurati, non previsioni.", "futuro", misure=[s[0] for s in scelte])
    if re.search(r"\b(e giusto|giusto|sbagliato|dovremmo|dovrebbe|bisogna|bene|male|votare|voto|conviene|corretto|onest\w+|bravo|brava|bravi)\b", q):
        return no("Chiedi un giudizio. I conti non possono darlo: posso mostrarti i numeri per farti un'idea.", "giudizio", misure=[s[0] for s in scelte])
    if re.search(r"\b(collegament\w+|correlazion\w+|legam[ei]|legat[oaie]|relazione|rapporto tra|nesso|influisc\w+|influenz\w+|c entra\w*)\b", q) \
            or re.search(rf"^(?!qual)(?:e vero che )?(?:(?:nei|negli|i|gli) (?:paesi|stati)|chi|dove|piu|meno)\b.*\b(?:{CONFRONTO})\b.* (?:anche|pure|allora|poi) .*\b(?:{CONFRONTO})\b", q) \
            or re.search(rf"^(?!qual)(?:e vero che )?(?:nei|negli|i|gli) (?:paesi|stati) (?:con|che|dove|in cui)\b.*\b(?:{CONFRONTO})\b(?!.* (?:e|o|ma|oppure) ).+ .*\b(?:{CONFRONTO})\b", q):
        return no("Chiedi se due cose sono legate tra loro. Confrontare due numeri non basta per dirlo: servono studi. Posso mostrarteli uno per volta.", "legame", misure=[s[0] for s in scelte])
    if any(int(y) > anno_oggi for y in re.findall(r"\b20\d\d\b", q)):
        return no("Chiedi del futuro. Qui ci sono solo numeri già misurati, non previsioni.", "futuro", misure=[s[0] for s in scelte])
    fuori = cerca(FUORI_UE, q)
    if fuori:
        return no(f"Ho dati solo per i 27 Paesi dell'Unione europea: «{fuori[0]}» non c'è.", "luogo", misure=[s[0] for s in scelte])
    luogo = cerca(LUOGHI, q)
    if luogo:
        return no(f"Qui ci sono solo dati nazionali: non posso rispondere su «{luogo[0]}».", "luogo", misure=[s[0] for s in scelte])
    if not scelte:
        return no("Non ho capito di quale dato parli, oppure non è tra quelli disponibili.", "misura", misure=[])
    if len(scelte) > 1:
        return {"stato": "scegli", "motivo": "Nella domanda vedo più argomenti. Rispondo a uno per volta: quale ti interessa?", "misure": [s[0] for s in scelte], "domanda": domanda}
    mis, frase = scelte[0]

    # 3. gruppi di persone: si usa la misura giusta, altrimenti lo si dice
    for parole, varianti, chi in (
            ("donne|donna|femminile|femminili|ragazze", {"disoccupazione": "disoccupazione_donne", "occupazione": "occupazione_donne"}, "le sole donne"),
            ("uomini|uomo|maschile|maschi", {}, "i soli uomini"),
            ("giovani|giovane|giovanile|ragazzi|under 25|under 30|under 35", {"disoccupazione": "disoccupazione_giovani"}, "i soli giovani"),
            ("bambini|minori|minorenni|minorile", {"poverta": "poverta_minori"}, "i soli minori"),
            ("stranieri|immigrati|migranti|extracomunitari", {}, "i soli stranieri"),
            ("anziani|pensionati", {}, "i soli anziani")):
        g = cerca(parole, resto)
        if g and mis in ("nascite", "natalita", "figli", "neet", "abbandono", "laureati", "anziani", "vita", "spesa_vecchiaia") and chi in ("i soli minori", "le sole donne" if mis in ("nascite", "natalita", "figli") else "", "i soli giovani" if mis in ("neet", "abbandono", "laureati") else "", "i soli anziani" if mis in ("anziani", "spesa_vecchiaia") else ""):
            for w in g:
                resto = togli(w, resto)  # il gruppo è già dentro la misura
        elif g:
            if mis not in varianti:
                return no(f"Ho «{M[mis]['nome']}», ma non per {chi}.", "gruppo", misure=[mis])
            mis = varianti[mis]
            for w in g:
                resto = togli(w, resto)
    m = M[mis]

    # 4. anni
    tutti = sorted({int(a) for a in m["dati"]["IT"]})
    ultimo = tutti[-1]
    da = a = None
    r = resto
    anni = [int(x) for x in re.findall(r"\b(?:19|20)\d\d\b", r)]
    x = re.search(r"\b(?:ultim[ie]|negli|in|da|di) (\d+|" + "|".join(NUMERI) + r") ann[io]\b|\bultim[ie] (\d+|" + "|".join(NUMERI) + r") ann[io]\b|\b(\d+|" + "|".join(NUMERI) + r") anni fa\b", r)
    gov = cerca(list(GOVERNI), r)
    gov.sort(key=lambda g: g == "il governo")  # il nome vince su «il governo»
    if anni:
        if len(set(anni)) > 2:
            return no("Hai scritto più di due anni. Posso confrontarne due per volta.", "anni", misure=[mis])
        if len(set(anni)) == 2:
            da, a = min(anni), max(anni)
        elif re.search(r"\b(dal|dall|da|rispetto al|dopo il|confronto al|confronto con il|a partire dal|contro il) (?:19|20)\d\d\b", r):
            da = anni[0]
        else:
            a = anni[0]
        r = re.sub(r"\b(?:19|20)\d\d\b", " ", r)
    elif x:
        n = next(g for g in x.groups() if g)
        da = ultimo - (NUMERI.get(n) or int(n))
        r = r.replace(x.group(0), " ")
        note.append(f"Conto gli anni all'indietro dall'ultimo dato, il {ultimo}.")
    elif gov and re.search(rf"\b(con|da quando c e|sotto|durante|del|governo|dal|dall|il|l) ?(?:governo )?{gov[0].split()[-1]}\b|{re.escape(gov[0])}", r):
        da, a = GOVERNI[gov[0]]
        note.append(f"Parto dal {da}, l'ultimo anno prima di quelli contati per questo governo. Quello che cambia durante un governo non è per forza merito o colpa sua.")
        for g in gov:
            r = togli(g, r)
    elif re.search(r"\b(prima del covid|prima della pandemia|dal covid|dalla pandemia|covid|pandemia)\b", r):
        da = 2019
        note.append("Uso il 2019 come ultimo anno prima della pandemia.")
    elif re.search(r"\bultimo anno\b", r) and re.search(rf"\b(?:{SU}|{GIU}|{CAMBIA})\b", r):
        da = ultimo - 1
        note.append(f"L'ultimo anno con i dati è il {ultimo}: lo confronto con il {ultimo - 1}.")
    elif re.search(r"\banno scorso\b", r):
        a = anno_oggi - 1
    if gov and not anni:
        r = togli("governo", r)
    for w in ("berlusconi", "prodi", "ciampi", "amato", "dini", "d alema", "andreotti", "craxi"):
        if re.search(rf"\b{w}\b", r):
            return no("Per questo governo scrivi gli anni, per esempio «dal 2008 al 2011».", "anni", misure=[mis])

    # 5. Paesi
    geo = []
    for k, (_, _, parole) in PAESI.items():
        p = cerca(parole, r)
        if p:
            geo.append((re.search(rf"\b{re.escape(p[0])}\b", r).start(), k, p))
    geo.sort()
    paesi = [k for _, k, _ in geo]

    # 6. che cosa calcolare
    mis_perc = m["unita"] == "%" and re.search(r"Persone|persone|Giovani|Minori|giovani|Donne|donne|Tasso|Laureati", m["nome"])

    def partenza():
        y = ultimo - 5
        if y in (2020, 2021):  # partire dalla pandemia falserebbe il confronto
            note.append("Non hai scritto gli anni: parto dal 2019, l'ultimo prima della pandemia. Li puoi cambiare qui sotto.")
            return 2019
        note.append("Non hai scritto gli anni: ho preso gli ultimi cinque. Li puoi cambiare qui sotto.")
        return y
    segno = 1 if re.search(rf"\b(?:{SU})\b", r) else -1 if re.search(rf"\b(?:{GIU})\b", r) else 0
    cambia = segno or re.search(rf"\b(?:{CAMBIA})\b", r) or da is not None
    basso = bool(re.search(r"\b(bass[oaie]|minor[ei]?|minim[oa]|piu poc\w+|meno)\b", r)) and not re.search(r"\b(alt[oaie]|elevat[oaie]|massim[oa]|in meno)\b", r)
    if re.search(r"\b(peggio|peggior[ei])\b", r) and m["verso"]:
        basso = m["verso"] > 0
    elif re.search(r"\b(meglio|miglior[ei])\b", r) and m["verso"]:
        basso = m["verso"] < 0
    molti = re.search(r"\b(chi|paese|paesi|stato con|stati con|dove|classifica|posto|posizione|d europa|in europa|dell ue|paesi europei|dell unione europea|al mondo|tra i paesi)\b", r) or re.search(r"\bqual[ei] economi[ae]\b", q)
    sup = re.search(r"\b(piu|meno|maggior[ei]?|minor[ei]?|massim[oa]|minim[oa]|prim[oaie]|ultim[oaie]|meglio|peggio|miglior[ei]|peggior[ei]|classifica|posto|posizione)\b", q)
    veri = [g for g in paesi if g != "UE"]
    quale_anno = re.search(r"\b((che|quale|qual e|qual e stato|quale e stato|e stato) (l )?anno|anno (peggiore|migliore|nero|record|d oro|piu|con (il|la|piu|meno)))\b", r) and sup and (not segno or mis in ("inflazione", "crescita"))
    if da is None and a is None and segno and mis not in ("inflazione", "crescita") and re.search(r"\b(quando|(in )?(che|quale) anno|l anno (in cui|con|che))\b", r):
        return no("Chiedi in quale anno il dato è cambiato. Posso dirti in quale anno è stato più alto o più basso, oppure quanto è cambiato tra due anni.", "quando", misure=[mis])
    if (re.search(r"\b(quando|in che anno|in quale anno|record)\b", r) or quale_anno) and da is None:
        op = "quando"
    elif molti and sup and len(veri) < 2 and not re.search(r"\b(media)\b", r):
        op = "classifica"
        paesi = veri or ["IT"]
        if re.search(r"\b(ultim[ioae]|fanalino)\b(?! (ann|dat|mes))", r) and m["verso"] >= 0 and not segno and not re.search(r"\b(alt[oaie]|bass[oaie]|peggio\w*|meglio|miglior\w*|prim[ioae])\b", r):
            basso = True  # «siamo ultimi per occupazione»: si parte dal valore più basso
    elif cambia:
        op = "cumulata" if mis in ("inflazione", "crescita") and frase in CUMULA else "variazione"
    else:
        op = "valore"
    if len(veri) == 1 and veri[0] != "IT" and op != "classifica" and "UE" not in paesi and re.search(r"\b(rispetto (?!al (19|20))|confronto|paragone|contro|siamo|noi|abbiamo|ci (ha|hanno|sta|stanno)|\w+iamo|(piu|meno) (\w+ )?(di|che|del|della|dei|in))\b", q):
        paesi = ["IT"] + veri  # «rispetto alla Francia»: l'altro termine è l'Italia
    if not paesi:
        paesi = ["IT"]
    elif paesi == ["UE"] and re.search(r"\b(media|resto|sopra|sotto|rispetto|confronto|contro)\b", r) and op != "classifica":
        paesi = ["IT", "UE"]
    if op in ("variazione", "cumulata") and da is None:
        if a is not None:
            da, a = a - 1, a
            note.append(f"Hai scritto un solo anno: confronto il {a} con l'anno prima.")
        else:
            da = partenza()
    if mis_perc and re.search(r"\b(quanti|quante)\b", q) and op in ("valore", "variazione"):
        note.append("Ho il dato in percentuale, non il numero di persone.")
    classifica_var = op == "classifica" and bool(da or (segno and not re.search(r"\b(alt[oaie]|bass[oaie])\b", r)))
    tasso = False
    if op == "classifica" and mis in ("inflazione", "crescita"):
        # sono già variazioni sull'anno prima: «i prezzi aumentano di più» è la classifica dell'ultimo anno, «sono aumentati di più» la somma degli anni
        tasso = bool(segno) and frase not in LIVELLO
        if not tasso and da is None and (a is not None or not re.search(r"\b(aumentat|cresciut|salit|rialzat|sces|calat|diminuit|abbassat|ridott)[oaie]\b", r)):
            classifica_var = False
            basso = (segno == -1) != basso
        elif tasso:
            note.append("Qui confronto il tasso, cioè quanto è diventato più veloce o più lento l'aumento. " + ("Per sapere dove i prezzi sono aumentati di più in tutto, scrivi «prezzi» al posto di «inflazione»." if mis == "inflazione" else "Per sapere quale economia è cresciuta di più in tutto, scrivi «PIL» al posto di «crescita»."))
    if classifica_var and da is None:
        if a is not None:
            da = a - 1
            note.append(f"Hai scritto un solo anno: confronto il {a} con l'anno prima.")
        else:
            da = partenza()
    if classifica_var:  # «sceso di meno» parte da chi è salito di più o sceso di meno
        basso = (segno == -1) != basso
        segno = -1 if basso else 1
    elif op == "classifica" and mis in ("inflazione", "crescita"):
        segno = 0
    if a is not None and a > ultimo:
        note.append(f"Il {a} non c'è ancora: uso l'ultimo dato, il {ultimo}.")
        a = ultimo
    if da is not None and da >= (a or ultimo):
        return no(f"L'ultimo dato è del {ultimo}: non posso ancora calcolare che cosa è cambiato dal {da}.", "anni", misure=[mis])

    # 7. parole che non ho usato: se ce ne sono, chiedo conferma
    for _, _, p in geo:
        for w in p:
            r = togli(w, r)
    if "per abitante" in m["nome"] or "ogni 1" in m["nome"]:
        r = re.sub(r"\b(per abitante|a persona|pro capite|a testa)\b", " ", r)
    if "euro" in m["unita"]:
        r = togli("euro", r)
    r = re.sub(rf"\b(?:{SU}|{GIU}|{CAMBIA})\b", " ", r)
    ignorate = [w for w in dict.fromkeys(r.split()) if w not in VUOTE and not w.isdigit() and len(w) > 1]
    ric = {"misura": mis, "op": op, "paesi": paesi[:6], "da": da, "a": a, "basso": basso, "segno": segno, "tasso": tasso,
           "sino": bool(segno and op == "variazione" and len(paesi) == 1 and not re.search(r"\b(quant[oaie]|come|quando|di quanto)\b", q))}
    return {"stato": "conferma" if ignorate else "ok", "ignorate": ignorate, "note": note, "richiesta": ric}


# ---------- fare i conti ----------
def num(x, dec):
    s = f"{abs(x):,.{dec}f}".replace(",", "@").replace(".", ",").replace("@", ".")
    return ("−" if round(x, dec) < 0 else "") + s


def val(x, m):
    return num(x, m["dec"]) + ("%" if m["unita"] == "%" else "" if m["unita"] == "indice" else " " + m["unita"])


def diff(prima, dopo, m):
    """Variazione: in punti per le percentuali e gli indici, in percento per le quantità."""
    if m["unita"] in ("%", "indice"):
        d = round(dopo, 10) - round(prima, 10)
        return d, ("+" if round(d, max(m["dec"], 1)) > 0 else "") + num(d, max(m["dec"], 1)) + " punti"
    d = (dopo / prima - 1) * 100
    return d, ("+" if round(d, 1) > 0 else "") + num(d, 1) + "%"


def lista(x):
    return x[0] if len(x) == 1 else ", ".join(x[:-1]) + " e " + x[-1]


def calcola(ric, anno_oggi=2026):
    m = DATI["misure"][ric["misura"]]
    D = {g: {int(a): v for a, v in s.items()} for g, s in m["dati"].items()}
    nome, dove = (lambda g: PAESI[g][0]), (lambda g: PAESI[g][1])
    op, da, a = ric["op"], ric.get("da"), ric.get("a")
    avvisi, conto = [], []
    if op == "cumulata" and ric["misura"] not in ("inflazione", "crescita"):
        op = "variazione"
    paesi = [g for g in ric["paesi"] if g in D]
    assenti = [nome(g) for g in ric["paesi"] if g not in D]
    if assenti:
        avvisi.append(f"Manca il dato per: {lista(assenti)}.")
    if op == "classifica":
        gruppo = [g for g in D if g != "UE"]
        paesi = paesi or ["IT"]
    else:
        gruppo = paesi
    if not gruppo:
        return {"ok": False, "frase": "Per questi Paesi il dato non c'è."}

    # l'anno finale è l'ultimo che hanno tutti (in classifica: almeno 4 Paesi su 5)
    def coperti(y):
        return sum(y in D[g] for g in gruppo)
    minimo = len(gruppo) if op != "classifica" else 0.8 * len(gruppo)
    comuni = [y for y in sorted({y for g in gruppo for y in D[g]}) if coperti(y) >= minimo]
    if not comuni:
        return {"ok": False, "frase": "Questi Paesi non hanno nemmeno un anno in comune."}

    def vicino(y, chi):
        z = min(comuni, key=lambda c: (abs(c - y), -c))
        if z != y:
            avvisi.append(f"Per il {y} il dato non c'è{' per tutti' if len(gruppo) > 1 else ''}: uso il {z}.")
        return z
    if a is None:
        a = comuni[-1]
        altri = max(max(D[g]) for g in gruppo)
        if altri > a:
            avvisi.append(f"Per alcuni Paesi c'è già il {altri}, ma il confronto usa il {a}, l'ultimo anno {'con abbastanza Paesi' if op == 'classifica' else 'che hanno tutti'}.")
    else:
        a = vicino(a, gruppo)
    if da is not None or op in ("variazione", "cumulata"):
        da = vicino(da if da is not None else a - 5, gruppo)
        if da >= a and op != "quando":
            return {"ok": False, "frase": "Servono due anni diversi, il primo più vecchio del secondo."}
    var = op in ("variazione", "cumulata") or (op == "classifica" and da is not None)
    gruppo = [g for g in gruppo if a in D[g] and (not var or da in D[g])]
    paesi = [g for g in paesi if g in gruppo]

    colonne, righe, frase, altre = [], [], "", []
    v = lambda g, y: D[g][y][0]  # noqa: E731
    pct = lambda x: ("+" if round(x, 1) > 0 else "") + num(x, 1) + "%"  # noqa: E731

    def in_tutto(g):
        """Aumento di tutti gli anni messi insieme; None se manca un anno."""
        f = 1.0
        for y in range(da + 1, a + 1):
            if y not in D[g]:
                return None
            f *= 1 + v(g, y) / 100
        return (f - 1) * 100

    def moltiplica(g, tot):
        return f"{nome(g)}: " + " × ".join(num(1 + v(g, y) / 100, 3) for y in range(da + 1, a + 1)) + f" = {num(1 + tot / 100, 3)}, cioè {pct(tot)}"
    if op == "quando":
        g = paesi[0]
        s = sorted((v(g, y), y) for y in D[g])
        lo, hi = s[0], s[-1]
        pari = lambda x: sorted(y for w, y in s if round(w, m["dec"]) == round(x, m["dec"]))  # noqa: E731
        alto, bassi = pari(hi[0]), pari(lo[0])
        uno, due = ((lo, bassi), (hi, alto)) if ric.get("basso") else ((hi, alto), (lo, bassi))
        n1, n2 = ("più basso", "più alto") if ric.get("basso") else ("più alto", "più basso")
        quando = lambda y: f"nel {y[0]}" if len(y) == 1 else "negli anni " + lista([str(z) for z in y])  # noqa: E731
        frase = f"Il valore {n1} {dove(g)} è {quando(uno[1])}: {val(uno[0][0], m)}."
        altre.append(f"Il {n2} è {quando(due[1])}: {val(due[0][0], m)}. Contano solo gli anni dal {min(D[g])} al {max(D[g])}.")
        conto = [f"Ho messo in ordine i {len(s)} valori annuali {dove(g)}."]
        colonne, righe = ["Anno", m["unita"]], [[str(y), val(v(g, y), m)] for y in sorted(D[g], reverse=True)]
        if len(ric["paesi"]) > 1:
            avvisi.append(f"Questo calcolo vale per un Paese alla volta: ho usato {nome(g)}.")
        paesi, da, a = [g], min(D[g]), max(D[g])
    elif op == "cumulata":
        r = {}
        for g in list(gruppo):
            r[g] = in_tutto(g)
            if r[g] is None:
                del r[g]
                avvisi.append(f"{nome(g)}: mancano degli anni, non posso calcolare il totale.")
                gruppo.remove(g)
        if not r:
            return {"ok": False, "frase": "Mancano gli anni per fare questo conto.", "avvisi": avvisi}
        ord_ = sorted(r, key=lambda g: -r[g])
        cosa = "I prezzi" if ric["misura"] == "inflazione" else "L'economia (PIL, tolta l'inflazione)"
        frase = (f"{cosa} {dove(ord_[0])}: {pct(r[ord_[0]])} in tutto tra il {da} e il {a}." if len(ord_) == 1 else
                 f"{cosa}: di più {dove(ord_[0])}, {pct(r[ord_[0]])} in tutto tra il {da} e il {a}. " + lista([f"{nome(g)} {pct(r[g])}" for g in ord_[1:]]) + ".")
        conto = [moltiplica(g, r[g]) for g in ord_]
        conto.insert(0, "Moltiplico le variazioni di ogni anno, perché gli aumenti si sommano uno sull'altro.")
        colonne, righe = ["Paese", f"In tutto, {da}-{a}"], [[nome(g), pct(r[g])] for g in ord_]
        paesi = ord_
    elif op == "classifica" and var and ric["misura"] in ("inflazione", "crescita") and not ric.get("tasso"):
        r = {g: in_tutto(g) for g in gruppo}
        gruppo = [g for g in gruppo if r[g] is not None]
        paesi = [g for g in paesi if g in gruppo]
        if not gruppo:
            return {"ok": False, "frase": "Mancano gli anni per fare questo conto.", "avvisi": avvisi}
        basso = ric["segno"] == -1 if ric.get("segno") else bool(ric.get("basso"))
        ord_ = sorted(gruppo, key=lambda g: r[g] if basso else -r[g])
        posto = {}
        for i, g in enumerate(ord_):
            posto[g] = posto[ord_[i - 1]] if i and pct(r[ord_[i - 1]]) == pct(r[g]) else i + 1
        primi = [g for g in ord_ if posto[g] == 1]
        su = r[ord_[0]] > 0
        cosa = "i prezzi" if ric["misura"] == "inflazione" else "l'economia"
        verbo = ("sono aumentati" if su else "sono scesi") if ric["misura"] == "inflazione" else ("è cresciuta" if su else "è scesa")
        frase = f"{lista([nome(g) for g in primi])}: qui {cosa} {verbo} di {'più' if su != basso else 'meno'}, {pct(r[ord_[0]])} in tutto tra il {da} e il {a}."
        for g in paesi:
            if g not in primi:
                altre.append(f"{nome(g)}: {pct(r[g])}, {posto[g]}° posto su {len(ord_)}, partendo dall'aumento più {'piccolo' if basso else 'grande'}.")
        if "UE" in D and in_tutto("UE") is not None:
            altre.append(f"Unione europea: {pct(in_tutto('UE'))}.")
        fuori = [nome(g) for g in PAESI if g != "UE" and g not in gruppo]
        if fuori:
            avvisi.append(f"Senza dato, fuori dalla classifica: {lista(fuori)}.")
        conto = ["Per ogni Paese moltiplico le variazioni di ogni anno, perché gli aumenti si sommano uno sull'altro. Poi metto in ordine i risultati."] + [moltiplica(g, r[g]) for g in dict.fromkeys(primi[:1] + paesi)]
        colonne, righe = ["Posto", "Paese", f"In tutto, {da}-{a}"], [[f"{posto[g]}°", nome(g), pct(r[g])] for g in ord_]
        paesi = list(dict.fromkeys(primi[:1] + paesi + (["UE"] if "UE" in D else [])))
    elif op == "classifica":
        chiave = {g: diff(v(g, da), v(g, a), m)[0] if var else v(g, a) for g in gruppo}
        basso = ric.get("segno") == -1 if var and ric.get("segno") else ric.get("basso")
        ord_ = sorted(gruppo, key=lambda g: chiave[g] if basso else -chiave[g])
        testo = lambda g: diff(v(g, da), v(g, a), m)[1] if var else val(v(g, a), m)  # noqa: E731
        posto = {}
        for i, g in enumerate(ord_):
            prec = ord_[i - 1] if i else None
            posto[g] = posto[prec] if prec and testo(prec) == testo(g) else i + 1
        primi = [g for g in ord_ if posto[g] == 1]
        verso = ("scende di più" if basso else "sale di più") if var else ("più basso" if basso else "più alto")
        quando = f"tra il {da} e il {a}" if var else f"nel {a}"
        if var and (chiave[ord_[0]] >= 0 if basso else chiave[ord_[0]] <= 0):
            verso = "sale di meno" if basso else "scende di meno"
        frase = f"{lista([nome(g) for g in primi])}: {'qui il dato ' + verso if var else 'qui il valore è ' + verso}, {testo(primi[0])} {quando}."
        for g in paesi:
            if g not in primi:
                altre.append(f"{nome(g)}: {testo(g)}, {posto[g]}° posto su {len(ord_)}, partendo da chi {('scende' if basso else 'sale') + ' di più' if var else 'ha il valore più ' + ('basso' if basso else 'alto')}.")
        if "UE" in D and a in D["UE"] and (not var or da in D["UE"]):
            altre.append(f"Unione europea: {testo('UE')}.")
        fuori = [nome(g) for g in PAESI if g != "UE" and g not in gruppo]
        if fuori:
            avvisi.append(f"Senza dato, fuori dalla classifica: {lista(fuori)}.")
        conto = [f"Ho messo in ordine {len(ord_)} Paesi dal {'più basso' if basso else 'più alto'}." + (f" Per ognuno: valore del {a} meno valore del {da}." if var and m["unita"] in ("%", "indice") else f" Per ognuno: valore del {a} diviso valore del {da}." if var else "")]
        colonne = ["Posto", "Paese"] + ([str(da), str(a), "Differenza"] if var else [str(a)])
        righe = [[f"{posto[g]}°", nome(g)] + ([val(v(g, da), m), val(v(g, a), m)] if var else []) + [testo(g)] for g in ord_]
        paesi = list(dict.fromkeys(primi[:1] + paesi + (["UE"] if "UE" in D else [])))
    elif op == "variazione":
        r = {g: diff(v(g, da), v(g, a), m) for g in paesi}
        zero = lambda g: not re.search(r"[1-9]", r[g][1])  # noqa: E731
        if len(paesi) == 1:
            g = paesi[0]
            stato = 0 if zero(g) else 1 if r[g][0] > 0 else -1
            poco = abs(r[g][0]) < (0.3 if m["unita"] in ("%", "indice") else 2)
            inizio = (("Sì, ma di poco. " if poco else "Sì. ") if stato == ric["segno"] else "No. ") if ric.get("sino") and ric.get("segno") else ""
            frase = f"{inizio}{dove(g)[0].upper() + dove(g)[1:]} si passa da {val(v(g, da), m) if m['unita'] in ('%', 'indice') else num(v(g, da), m['dec'])} nel {da} a {val(v(g, a), m)} nel {a}: {'quasi nessun cambiamento' if stato == 0 else r[g][1]}."
        else:
            seg = ric.get("segno") or (1 if sum(r[g][0] for g in paesi) > 0 else -1)
            ord_ = sorted(paesi, key=lambda g: -seg * r[g][0])
            p = ord_[0]
            if r[p][1] == r[ord_[1]][1]:
                frase = f"Tra il {da} e il {a} il cambiamento è uguale {dove(p)} e {dove(ord_[1])}: {r[p][1]}." + (" " + lista([f"{nome(g)} {r[g][1]}" for g in ord_[2:]]) + "." if ord_[2:] else "")
            elif seg * r[p][0] <= 0 or zero(p):
                frase = f"Tra il {da} e il {a} il dato non {'sale' if seg > 0 else 'scende'} in nessuno dei Paesi scelti. " + lista([f"{nome(g)} {r[g][1]}" for g in ord_]) + "."
            else:
                frase = f"Il dato {'sale' if seg > 0 else 'scende'} di più {dove(p)}: {r[p][1]} tra il {da} e il {a}. " + lista([f"{nome(g)} {r[g][1]}" for g in ord_[1:]]) + "."
                altri = {}
                for y in (da - 1, da + 1):
                    if y < a and all(y in D[g] for g in ord_):
                        w = max(ord_, key=lambda g: seg * diff(v(g, y), v(g, a), m)[0])
                        if w != p:
                            altri[y] = w
                if altri:
                    avvisi.insert(0, "Il risultato dipende dall'anno di partenza: " + lista([f"dal {y} è di più {dove(w)}" for y, w in altri.items()]) + ".")
            paesi = ord_
        segno_ = "−" if m["unita"] in ("%", "indice") else "÷"
        for g in paesi:
            conto.append(f"{nome(g)}: {num(v(g, a), m['dec'])} {segno_} {num(v(g, da), m['dec'])} = " + (r[g][1] if segno_ == "−" else f"{num(v(g, a) / v(g, da), 3)}, cioè {r[g][1]}"))
        colonne = ["Paese", str(da), str(a), "Differenza"]
        righe = [[nome(g), val(v(g, da), m), val(v(g, a), m), r[g][1]] for g in paesi]
    else:
        ord_ = sorted(paesi, key=lambda g: v(g, a) if ric.get("basso") else -v(g, a))
        if len(ord_) == 1:
            g = ord_[0]
            frase = f"{m['nome']} {dove(g)}: {val(v(g, a), m)} nel {a}."
            if g != "UE" and "UE" in D and a in D["UE"] and m["unita"] in ("%", "euro", "figli", "anni", "tonnellate", "euro per kWh", "euro l'anno", "ogni 100.000", "ogni 1.000"):
                altre.append(f"Nell'Unione europea: {val(v('UE', a), m)}.")
            conto = ["Nessun calcolo: è il numero pubblicato."]
        else:
            p, u = ord_[0], ord_[1]
            if val(v(p, a), m) == val(v(u, a), m):
                frase = f"Nel {a} il valore è uguale {dove(p)} e {dove(u)}: {val(v(p, a), m)}." + (" " + lista([f"{nome(g)} {val(v(g, a), m)}" for g in ord_[2:]]) + "." if ord_[2:] else "")
            else:
                frase = f"Il valore è più {'basso' if ric.get('basso') else 'alto'} {dove(p)}: {val(v(p, a), m)} nel {a}. " + lista([f"{nome(g)} {val(v(g, a), m)}" for g in ord_[1:]]) + "."
            conto = [f"Ho messo a confronto i numeri pubblicati per il {a}."]
        colonne, righe = ["Paese", str(a)], [[nome(g), val(v(g, a), m)] for g in ord_]
        paesi = ord_

    # affidabilità dei numeri usati
    usati = [g for g in (gruppo if op == "classifica" else paesi) if g in D]
    if var or op == "quando":
        rotture = [f"{nome(g)} {y}" for g in usati for y in sorted(D[g]) if da < y <= a and "b" in D[g][y][1]]
        if rotture:
            avvisi.append(f"In mezzo è cambiato il modo di misurare ({', '.join(rotture[:4])}{' e altri' if len(rotture) > 4 else ''}): una parte della differenza può venire da lì.")
    provv = [nome(g) for g in usati if a in D[g] and set(D[g][a][1]) & {"p", "e", "f", "s"}]
    if provv:
        avvisi.append(f"Dato {a} provvisorio o stimato per: {', '.join(provv[:6])}{' e altri' if len(provv) > 6 else ''}. Può essere corretto.")
    if m["verso"] == 0 and (ric.get("basso") is not None) and op == "classifica":
        altre.append("Più alto non vuol dire per forza meglio o peggio.")
    if anno_oggi - a >= 2 and ric.get("a") is None:
        avvisi.append(f"Il dato più recente è del {a}: Eurostat lo pubblica in ritardo.")
    return {"ok": True, "frase": frase, "altre": altre, "conto": conto, "avvisi": list(dict.fromkeys(avvisi)), "colonne": colonne, "righe": righe,
            "serie": [{"id": g, "nome": nome(g), "punti": [[y, D[g][y][0]] for y in sorted(D[g])]} for g in paesi[:4] if g in D],
            "misura": m["nome"], "unita": m["unita"], "dec": m["dec"], "nota": m["nota"], "da": da, "a": a, "op": op,
            "fonte": {"tabella": m["tabella"], "aggiornato": m["aggiornato"], "scaricato": m["scaricato"]}}


def rispondi(domanda, anno_oggi=2026):
    c = capisci(domanda, anno_oggi)
    if c["stato"] == "ok":
        c["risposta"] = calcola(c["richiesta"], anno_oggi)
    return json.dumps(c, ensure_ascii=False)


def ricalcola(richiesta, anno_oggi=2026):
    return json.dumps(calcola(json.loads(richiesta), anno_oggi), ensure_ascii=False)
