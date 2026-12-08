---
name: nba-value
description: Formules de l'Agence NBA Value - cote sans marge (no-vig), edge en EV et en points de proba, modèle pace × efficacité avec loi normale, plafonds d'ajustement. À utiliser pour toute évaluation de value sur un pari NBA.
---
# Calcul de value NBA

Tous les calculs sont faits par `scripts/value.py` : **aucun chiffre de tête**.

## 1. Prix de référence sans marge (no-vig)
Pour un marché à deux issues de cotes c1 et c2 (Pinnacle ou consensus) :

    p1 = (1/c1) / ((1/c1) + (1/c2))        p2 = 1 − p1
    marge du bookmaker = (1/c1) + (1/c2) − 1

Cote « fair » = 1 / p.

## 2. Proba ajustée
    p_ajustée = p_référence + ajustement

- Ajustement uniquement pour une **info fraîche** (publiée après le dernier mouvement de ligne).
- Plafond **±4 points** (0,04) ; jusqu'à ±8 points seulement pour une **info majeure confirmée**
  (ex. star OUT confirmée après la ligne) — champ `info_majeure: true`.

## 3. Edge
    edge (EV)       = p_ajustée × cote_1xBet − 1          → seuil ≥ 3 %
    edge (points)   = p_ajustée − 1 / cote_1xBet

## 4. Modèle (confirmation de la direction)
    pace         = (pace_A + pace_B) / 2  (+ ajustement)
    efficacité_A = ORtg_A + DRtg_B − moyenne_ligue
    points_A     = pace × efficacité_A / 100  (+ ajustements)
    avantage terrain : +1,25 pt de marge pour l'équipe à domicile (réparti ±0,625, total inchangé)

Loi normale, écarts-types : **total 12,5 ; team total 9 ; 1re MT 8 ; spread 11**.
P(Over) = 1 − Φ((ligne − projection) / σ), Φ calculée avec `math.erf`.
Total 1re MT = total projeté × `part_1mt` (0,50 par défaut).

## 5. Règles de décision
- Totaux : la projection doit être **du même côté** que la sélection, sinon écarté.
- Si |p_modèle − p_référence| > 10 points **sans info nouvelle** → le modèle a probablement
  tort → écarté.
- Le modèle seul ne crée jamais de value : la value vient de l'écart entre 1xBet et le prix
  de référence.

## 6. Format d'entrée
Voir `scripts/example_inputs.json`. Types de marché : `total`, `team_total` (`equipe`:
`domicile`/`exterieur`), `total_1mt`, `spread` (ligne = handicap de l'équipe à domicile ;
côtés `domicile`/`exterieur`), `prop` (`projection`, `ecart_type`).

## 7. Règles v2 (2026-12-08) appliquées par le script
- `profil` dans `inputs.json` : `standard` (edge ≥ 3 %, 2 u, 5 u/jour) ou `prudent`
  (edge ≥ 4 %, 1 u, 3 u/jour). Le profil actif est dans `data/config.md`.
- `historique_reference` (relevés Pinnacle précédents) : si la ligne ou la proba de référence
  a bougé **contre** la sélection (> 2 points), le pari est écarté.
- `joueurs_incertains` (au niveau du match) : tous les paris du match passent en confiance C ;
  en mode RÉEL, colonne « Jouer » = « après /check ».
- `--seuils` : liste de contrôle des paris candidats avec la **cote 1xBet minimale**
  = (1 + seuil) / proba ajustée, sans avoir besoin des cotes 1xBet.
