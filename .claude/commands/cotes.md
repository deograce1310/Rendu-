---
description: Extraire les cotes 1xBet d'une capture d'écran ou d'un texte collé dans le dossier du jour
---
L'utilisateur colle une capture d'écran ou un texte de cotes de son bookmaker (1xBet). $ARGUMENTS

1. Lis attentivement l'image ou le texte. Extrais pour chaque match : équipes, heure,
   marché (total, total équipe, 1re MT, handicap, prop), ligne, cotes des deux côtés.
2. Si un chiffre est illisible ou ambigu, **ne devine pas** : écris « ILLISIBLE » et demande
   une nouvelle capture.
3. Ajoute le résultat (avec l'heure de la capture, UTC+1) dans
   `data/runs/AAAA-MM-JJ/cotes-1xbet.md` sous forme de tableau, sans effacer l'existant.
4. Mets à jour les blocs `bookmaker` correspondants dans `data/runs/AAAA-MM-JJ/inputs.json`
   s'il existe.
5. Affiche le tableau extrait et demande-moi de confirmer qu'il est correct.
