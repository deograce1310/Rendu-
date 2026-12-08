---
description: Version économique de la soirée - odds-scout + injury-news + value-calculator seulement
---
Version rapide et moins coûteuse du pipeline. $ARGUMENTS

1. Lis `data/config.md` ; crée/réutilise `data/runs/AAAA-MM-JJ/`. Liste de tâches (TodoWrite).
2. Lance EN PARALLÈLE `line-watcher` (relevé Pinnacle), `odds-scout` et `injury-news`.
3. Remplis les stats (étape 4) puis lance `python scripts/value.py <inputs.json> --seuils` et
   donne-moi tout de suite la **liste de contrôle** (cote 1xBet minimale par pari) — avant 21 h.
   Garde ensuite uniquement les paris pour lesquels je confirme une cote 1xBet ≥ minimum (capture /cotes).
4. Pour ces matchs, remplis les stats de `inputs.json` toi-même avec **au maximum 2 recherches
   par match** (pace/ORtg/DRtg saison sur NBA.com/stats ou Basketball-Reference) ; sinon, pas
   de pari sur les totaux de ce match.
5. Vers 22 h 30 : `line-watcher` (2e relevé, règle « marché contre nous ») puis `value-calculator`.
   Pas de devils-advocate : revérifie toi-même la cote 1xBet et les statuts (1 recherche chacun).
   Profil et règles v2 : voir CLAUDE.md.
6. Rédige `FICHE.md` (mention « version rapide »), ajoute les paris dans `data/bets.csv`,
   donne les heures de /check et /cloture (UTC+1). Rappel : aucun modèle ne garantit de gain.
