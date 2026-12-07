---
name: bankroll
description: Gestion de bankroll de l'Agence NBA Value - unité, Kelly 1/4, plafonds par pari, par jour et par match, pause après -20 %, point mort. À utiliser pour toute question de mise.
---
# Gestion de la bankroll

Paramètres dans `data/config.md` (bankroll de départ 50 000 FCFA → 1 u = 500 FCFA).

## Unité
1 u = **1 % de la bankroll actuelle** (recalculée par /bilan).

## Mise Kelly fractionnée
    f = (p × c − 1) / (c − 1) × 0,25        (fraction de la bankroll)
    mise en u = f × 100

## Plafonds
- **2 u** maximum par pari.
- **5 u** maximum par jour : au-delà, toutes les mises sont réduites proportionnellement.
- **2 paris corrélés** maximum par match.
- **Pas de combinés. Pas de rattrapage** (ne jamais augmenter les mises après une perte).

## Stop
- Si la bankroll baisse de **20 %** par rapport à son plus haut : **pause d'une semaine**
  (les fiches continuent en mode TEST pour suivre le CLV, sans mise réelle).

## Point mort
À la cote 1,91 (−110), il faut gagner **52,4 %** des paris (1 / 1,91) pour être à l'équilibre.
Plus généralement : point mort = 1 / cote.

Rappel : aucun modèle ne garantit de gain ; ne misez que ce que vous pouvez vous permettre de perdre.
