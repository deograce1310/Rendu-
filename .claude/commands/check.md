---
description: 30-45 min avant un match - revérifie statuts et cotes, verdict MAINTENIR ou ANNULER
---
À lancer 30-45 minutes avant chaque match. $ARGUMENTS (optionnel : match visé)

1. Lis `FICHE.md` du jour et les paris du jour dans `data/bets.csv`.
2. Lance EN PARALLÈLE `late-news` (dernier rapport officiel + compositions) et `line-watcher`.
   Pour chaque pari dont le match commence dans moins de 2 h :
   - statuts des joueurs (rapport officiel NBA le plus récent + 1 autre source, avec heure) ;
   - cote 1xBet actuelle (site, Playwright ou capture demandée) et cote de référence actuelle.
3. Relance `python scripts/value.py` sur `inputs.json` mis à jour si une cote ou un statut a changé.
4. Les paris « après /check » (confiance C) ne passent en « oui » que si le statut du joueur est
   confirmé et l'edge toujours ≥ seuil. Verdict par pari : **MAINTENIR** (edge toujours ≥ 3 %, pas de mauvaise nouvelle) ou **ANNULER**.
5. Ajoute une section « /check HH:MM » à `FICHE.md` : pari, cote actuelle, statut, verdict.
   Pour un pari annulé, mets `resultat` = `annule` dans `data/bets.csv`.
