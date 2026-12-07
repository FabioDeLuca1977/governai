# Richieste di verifica

Le notizie proposte dalle persone con il modulo «Una notizia da verificare» (`.github/ISSUE_TEMPLATE/notizia.yml`)
arrivano qui come `issue-<numero>.md`, ma solo dopo che una persona del progetto ha applicato l'etichetta `analisi-approvata`.
Le importa `python sistema/analizza_richiesta.py --importa-issue`.

L'attività quotidiana di Claude ne prepara la bozza in `notizie/bozze/` e poi sposta il file in `fatte/`.
