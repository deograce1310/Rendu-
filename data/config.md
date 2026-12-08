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
| Profil de prudence | **prudent** (edge ≥ 4 %, 1 u max par pari = 500 FCFA, 3 u max par jour = 1 500 FCFA) |
| Fuseau horaire | UTC+1 (Bénin, heure de Cotonou) |

## Historique des changements
- 2026-12-07 : configuration initiale (mode RÉEL choisi par l'utilisateur ;
  le mode recommandé par défaut était TEST).

- 2026-12-08 : passage au profil **prudent** après le bilan du 7 décembre (règles v2). Retour au
  profil standard possible après 50 paris réels avec CLV moyen > 0, avec l'accord de l'utilisateur.

- 2026-12-08 : **mode sans capture** — l'utilisateur ne fournit plus de captures 1xBet ; il joue
  seulement si la cote 1xBet est ≥ la cote minimale de la liste de contrôle.

## Règles
- Le passage d'un mode à l'autre ne se fait **jamais** sans l'accord explicite de l'utilisateur.
- La bankroll est mise à jour par /bilan (bankroll actuelle = départ + profit cumulé × valeur de l'unité).
- Si la bankroll baisse de 20 % par rapport à son plus haut : pause d'une semaine (skill bankroll).
