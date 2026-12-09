# Fiche du 2026-12-08 — mode RÉEL (version rapide, profil prudent)

## Aucun pari aujourd'hui
Relevé de 17:16 UTC+1 : les 16 sélections possibles (totaux, totaux d'équipe, handicaps des
2 matchs) ont un edge **négatif** chez 1xBet par rapport au prix Pinnacle sans marge
(de −2,6 % à −8,0 %). 1xBet n'est en retard sur le marché sur aucun marché. Seuil : +4 %.

| Match (UTC+1) | Meilleure sélection | Cote 1xBet | Cote juste (no-vig Pinnacle) | Edge |
|---|---|---|---|---|
| Celtics @ Hawks (01:10) | Hawks +5,5 | 1,875 | ~1,94 | −2,6 % |
| Spurs @ Grizzlies (03:40) | Spurs −8,5 | 1,945 | ~2,00 | −2,7 % |

Détail : `value_output.json`, `odds-scout.md`.

## Joueurs incertains (Memphis, rapport officiel 11:15 AM ET)
Jerami Grant, Ty Jerome, Cedric Coward (Questionable) ; Scotty Pippen Jr. (Questionable).
Prochain rapport vers 23:00 UTC+1. Si l'un d'eux est déclaré OUT et que 1xBet ne bouge pas
alors que Pinnacle bouge, une value peut apparaître → **revérification programmée à 23:15 UTC+1**.
Celtics @ Hawks : aucun joueur majeur incertain.

## /check et /cloture
Pas de pari → pas de /check ni de /cloture nécessaires, sauf si la revérification de 23:15 trouve un pari.

Aucun modèle ne garantit de gain. Ne misez que ce que vous pouvez vous permettre de perdre.

---
## Revérification 23:16 UTC+1 — toujours AUCUN PARI
Rapport officiel 05:15 PM ET (23:15 UTC+1, `rapport-officiel-05h15PM-ET.txt`) :
- **Ty Jerome (MEM) : OUT** (était Questionable). Grant, Coward, Pippen Jr. : toujours Questionable.
- Hawks : Rafael Castro Questionable (two-way, sans impact). Boston : rien.

Marché : Pinnacle a intégré le forfait (SAS@MEM total 219,5 → 217 ; Spurs −8,5 → −9,5) et
**1xBet aussi** (total 217,5 ; Spurs −9,5 ; total Grizzlies 105,5 → 103,5). Pas de retard de 1xBet.

| Match | Meilleure sélection | Cote 1xBet | Edge |
|---|---|---|---|
| Spurs @ Grizzlies (03:40) | Spurs −9,5 | 1,93 | −0,4 % |
| Celtics @ Hawks (01:10) | Hawks +5,5 | 1,905 | −1,3 % |
Totaux d'équipe Celtics 110,5 et Grizzlies 103,5 : pas de ligne Pinnacle identique → non évaluables.

**Conclusion : aucun pari ce soir.** Pas de /check ni de /cloture nécessaires.
Aucun modèle ne garantit de gain. Ne misez que ce que vous pouvez vous permettre de perdre.

---
## Revérification 01:00 UTC+1 (demandée par l'utilisateur) — toujours AUCUN PARI
- Rapport officiel 07:00 PM ET (01:00 UTC+1) : Jerome OUT ; Grant, Coward, Pippen Jr. toujours Questionable.
- Celtics @ Hawks : plus en avant-match chez 1xBet (match en cours) → non évaluable.
- Spurs @ Grizzlies (03:40) : meilleure option Total Grizzlies Over 103,5 @ 1,936 → −1,5 % ;
  Grizzlies +9,5 @ 1,977 → −1,6 %. Tous les marchés négatifs (`value_output-0100.json`).
