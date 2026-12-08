---
description: Pipeline complet de la soirée NBA (6 phases, tous les agents) et fiche finale
---
Lance le pipeline complet de l'Agence NBA Value pour la soirée du jour (date UTC+1). $ARGUMENTS

1. Lis `data/config.md` et `CLAUDE.md`. Crée `data/runs/AAAA-MM-JJ/` si besoin ; liste les
   rapports déjà présents pour les réutiliser.
2. Crée une liste de tâches (TodoWrite) avec les 6 phases et mets-la à jour au fil de l'eau.
3. **Phase 0** — `line-watcher` (1er relevé Pinnacle). **Phase 1** — lance EN PARALLÈLE (un seul message, plusieurs appels Agent) :
   `odds-scout`, `injury-news`, `schedule-fatigue`. Ensuite, établis la liste des matchs intéressants.
   Si des cotes 1xBet manquent, demande-moi une capture (/cotes) et continue avec le reste.
   Dès que références + stats sont prêtes : `python scripts/value.py <inputs.json> --seuils` →
   donne-moi la **liste de contrôle 1xBet** (avant 21 h).
4. **Phase 2** — EN PARALLÈLE, sur les matchs intéressants seulement : `stats-modeler`,
   `matchup-analyst`, `props-hunter`.
5. Fusionne dans `data/runs/AAAA-MM-JJ/inputs.json` les ajustements validés (tranche les
   contradictions : info la plus récente et la plus officielle, sinon écarte).
6. **Phase 3** — `line-watcher` (2e relevé, ≥ 3 h après le 1er) puis `value-calculator`. **Phase 4** — `devils-advocate` sur les paris retenus.
   Applique les verdicts (RÉDUIRE = mise divisée par 2 ; ÉCARTER = retiré).
7. **Phase 5** — rédige `FICHE.md` (format dans CLAUDE.md ; titre « PARIS FICTIFS — NE PAS
   JOUER » en mode TEST) et affiche-la.
8. **Phase 6** — ajoute chaque pari maintenu dans `data/bets.csv` (mode depuis config ;
   `cote_cloture`, `clv`, `resultat`, `profit_u` vides).
9. Termine par les heures de /check et /cloture (UTC+1) et le rappel : aucun modèle ne garantit de gain.
