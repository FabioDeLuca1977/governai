# Bozze di verifica

Qui l'attività quotidiana di Claude scrive le verifiche nuove o riverificate, un file per notizia: `<id>.yaml`.
Una bozza **non è pubblicata**: nel sito compare solo il titolo, come «in verifica», senza giudizio.

## Come diventa pubblica

1. Quando la bozza arriva su GitHub, il flusso `.github/workflows/notizie.yml` apre una issue «[Bozza notizia] …».
2. Una persona del progetto legge la bozza e, se serve, corregge il file.
3. Poi applica alla issue l'etichetta `notizia-approvata`: `notizie/approva.py` controlla la bozza e la sposta in `notizie/notizie.yaml`.
   Con `notizia-respinta` la bozza va in `respinte/`.

L'AI non scrive mai direttamente in `notizie/notizie.yaml`.

## Com'è fatta una bozza

Gli stessi campi di una scheda di `notizie/notizie.yaml`, più tre campi che restano solo nella bozza:

```yaml
id: esempio-notizia            # lettere minuscole, cifre e trattini; per una riverifica, lo stesso id della scheda
tipo: notizia                  # notizia | spiegazione
titolo: "La frase come circola"
tema: Fisco
data: "2026-12-08"
riverifica: "2027-03-08"       # facoltativo: entro quando ricontrollare (di norma 90 giorni)
giudizio: fuorviante           # vero | in_parte | fuorviante | falso | non_verificabile | troppo_semplice
in_breve: >-
  Tre o quattro frasi semplici.
fatti:
  - testo: "Un fatto."
    fonte: "Ente, documento, data"
    link: https://...
    tipo: verificare           # solo se manca la fonte primaria; stima se è un calcolo
manca: ["..."]
punti_di_vista:
  - {chi: "Scuola o approccio", testo: "..."}
valori: [EQU, RIS]
proposte: [01-P9]
domande: ["..."]
da_verificare: ["..."]
fonti:
  - [https://..., "Nome della fonte"]

# solo nella bozza
motivo: "Perché la verifichiamo: richiesta issue #12, notizia molto condivisa, fonte cambiata, scadenza"
richiesta: "notizie/richieste/issue-12.md"
controllo:                     # scritto dal secondo agente, indipendente da chi ha scritto la bozza
  esito: concorda              # concorda | concorda_con_correzioni | non_concorda
  note: "Che cosa ha controllato, che cosa ha corretto, dove non è d'accordo."
```

`python notizie/approva.py --controlla` dice se ogni bozza è pronta.
