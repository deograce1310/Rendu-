---
name: clv
description: Closing Line Value (CLV) - calcul, relevé de la cote de clôture et interprétation. Juge principal du système à court terme. À utiliser pour /cloture et /bilan.
---
# CLV — Closing Line Value

    CLV = cote prise / cote de clôture − 1

- **Cote de clôture** = cote de référence (Pinnacle de préférence, sinon consensus) relevée
  juste avant le début du match, **même côté, même ligne**. Si la ligne a bougé (ex. 224,5 →
  226,5), le noter et utiliser la cote no-vig de clôture sur la ligne la plus proche, en le signalant.
- CLV > 0 : on a battu le marché de clôture (bon signe, même si le pari perd).
- CLV < 0 : le marché est allé contre nous.

## Interprétation
- À court terme, les résultats (gagné/perdu) sont surtout du bruit : le **CLV est le juge
  principal** du système.
- Un **CLV moyen positif sur 100+ paris** = vrai avantage probable.
- CLV moyen négatif après 100 paris : le système n'a pas d'avantage → revoir la méthode.

## Enregistrement
Colonnes `cote_cloture` et `clv` de `data/bets.csv` (remplies par /cloture), CLV arrondi à 4 décimales.
