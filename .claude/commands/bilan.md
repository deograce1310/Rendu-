---
description: Le lendemain - scores finaux, résultats, profit, CLV, ROI ; critères de passage TEST → RÉEL
---
Bilan des paris (par défaut : la veille, UTC+1). $ARGUMENTS

0. Délègue la collecte et le diagnostic à `results-auditor` (scores, paris réels ET liste de
   contrôle papier, CLV, `data/suivi-modele.csv`, ce qui n'a pas marché), puis vérifie son travail.
1. Pour chaque pari de `data/bets.csv` sans `resultat` : cherche le **score final** (NBA.com,
   ESPN — 2 sources ; box score pour les props et la 1re MT). Résultat : `gagne`, `perdu`,
   `rembourse` (push) ou `annule`.
2. `profit_u` = mise_u × (cote_prise − 1) si gagné ; −mise_u si perdu ; 0 si remboursé/annulé.
   Fais les calculs avec Python (`python -c ...`), jamais de tête. Mets à jour `data/bets.csv`.
3. Statistiques (Python, depuis `data/bets.csv`), séparées par mode TEST / RÉEL :
   nombre de paris, taux de réussite, profit (u et FCFA), **ROI** = profit / total misé,
   **CLV moyen** ; détail **par marché** et **par confiance A/B/C**.
4. Bankroll actuelle et plus haut historique ; si baisse ≥ 20 % depuis le plus haut → pause
   d'une semaine (skill `bankroll`).
5. En mode TEST : indique si les critères de passage en RÉEL sont remplis :
   **au moins 100 paris ET CLV moyen > 0 ET ROI ≥ 0**. Ne **jamais** passer en RÉEL sans mon accord.
6. Écris `data/runs/AAAA-MM-JJ/BILAN.md` et affiche le résumé.
   Rappel : aucun modèle ne garantit de gain.
