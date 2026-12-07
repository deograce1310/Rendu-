---
description: Version économique de la soirée - odds-scout + injury-news + value-calculator seulement
---
Version rapide et moins coûteuse du pipeline. $ARGUMENTS

1. Lis `data/config.md` ; crée/réutilise `data/runs/AAAA-MM-JJ/`. Liste de tâches (TodoWrite).
2. Lance EN PARALLÈLE `odds-scout` et `injury-news`.
3. Garde uniquement les matchs où 1xBet est en retard sur le marché de référence.
4. Pour ces matchs, remplis les stats de `inputs.json` toi-même avec **au maximum 2 recherches
   par match** (pace/ORtg/DRtg saison sur NBA.com/stats ou Basketball-Reference) ; sinon, pas
   de pari sur les totaux de ce match.
5. Lance `value-calculator`. Pas de devils-advocate : à la place, revérifie toi-même la cote
   1xBet et les statuts de chaque pari retenu (1 recherche chacun).
6. Rédige `FICHE.md` (mention « version rapide »), ajoute les paris dans `data/bets.csv`,
   donne les heures de /check et /cloture (UTC+1). Rappel : aucun modèle ne garantit de gain.
