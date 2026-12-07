# Configuration — Agence NBA Value

| Paramètre | Valeur |
|---|---|
| Bookmaker(s) | 1xBet |
| Bankroll de départ | 50 000 FCFA |
| Devise | FCFA (XOF) |
| Unité (1 u = 1 % de la bankroll) | 500 FCFA |
| Mise max par pari (2 u) | 1 000 FCFA |
| Exposition max par jour (5 u) | 2 500 FCFA |
| Mode | RÉEL |
| Fuseau horaire | UTC+1 (Bénin, heure de Cotonou) |

## Historique des changements
- 2026-12-07 : configuration initiale (mode RÉEL choisi par l'utilisateur ;
  le mode recommandé par défaut était TEST).

## Règles
- Le passage d'un mode à l'autre ne se fait **jamais** sans l'accord explicite de l'utilisateur.
- La bankroll est mise à jour par /bilan (bankroll actuelle = départ + profit cumulé × valeur de l'unité).
- Si la bankroll baisse de 20 % par rapport à son plus haut : pause d'une semaine (skill bankroll).
