---
description: Juste avant le début des matchs - relève la cote de clôture de référence et calcule le CLV
---
À lancer juste avant le début de chaque match (skill `clv`). $ARGUMENTS

0. Délègue le relevé à `line-watcher` (mode clôture).
1. Pour chaque pari du jour non annulé dans `data/bets.csv` dont `cote_cloture` est vide :
   relève la cote de référence (Pinnacle, sinon consensus) **même côté, même ligne**, les
   deux côtés, et calcule la cote no-vig de clôture avec `python scripts/value.py` ou un
   calcul Python (jamais de tête) : `python -c "c1=...;c2=...;print(round(1/((1/c1)/((1/c1)+(1/c2))),3))"`.
2. CLV = cote_prise / cote_cloture − 1 (calcul Python). Remplis `cote_cloture` et `clv`.
3. Si la ligne a bougé, note-le dans `FICHE.md` (section « Clôture »).
4. Affiche un tableau : pari | cote prise | cote de clôture | CLV.
