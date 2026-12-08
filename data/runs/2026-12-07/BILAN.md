# Bilan du 2026-12-07 (rédigé le 2026-12-08, 13 h UTC+1)

## 1. Paris réels
**Aucun pari enregistré** : les cotes 1xBet n'ont jamais été obtenues (pages en chargement
infini depuis le serveur, pas de capture reçue). Profit réel : 0. CLV : non mesurable (pas de /cloture).

## 2. Scores finaux (Basketball-Reference)
| Match | Score | Total | 1re MT | Ligne Pinnacle 22:57 | Projection modèle | Statuts clés |
|---|---|---|---|---|---|---|
| MIA @ IND | 110-138 | 248 | 144 (ligne 120) | 235,5 | 232,1 | **Giannis forfait (Did Not Dress)** |
| CHA @ TOR | 111-117 | 228 | 114 (ligne 106,5) | 208,5 | 216,3 | Coby White a joué |
| GSW @ NOP | 120-119 | 239 | 110 (ligne 114) | 235 | 226,7 | **Curry a joué (30 min)** |
| BKN @ CHI | 118-91 | 209 | 116 (ligne 117,5) | 228,5 | 235,1 | Powell OUT |

## 3. Liste de contrôle « papier » (cote 1xBet supposée = cote minimale, 0,75 u chacun)
| Pari | Résultat | Profit papier |
|---|---|---|
| MIA@IND Total Under 235,5 @ 2,02 | PERDU (248) | −0,75 u |
| CHA@TOR 1re MT Over 106,5 @ 1,99 | GAGNÉ (114) | +0,74 u |
| CHA@TOR Charlotte Over 101,5 @ 2,11 | GAGNÉ (111) | +0,83 u |
| GSW@NOP Warriors −3 @ 2,05 | PERDU (+1) | −0,75 u |
| GSW@NOP 1re MT Under 114 @ 2,07 | GAGNÉ (110) | +0,80 u |
| **Total** | 3 G – 2 P | **+0,88 u (papier)** |
⚠️ Résultat purement fictif (les cotes 1xBet réelles étaient inconnues) et 5 paris = du hasard.

Décisions d'écartement qui étaient justes : Bulls −3 (marché parti contre, Powell OUT → Bulls
battus de 27) ; Total Warriors Under 118,5 (GSW 120).

## 4. Ce qui n'a pas marché
| Problème | Cause | Correction (v2) |
|---|---|---|
| Aucune cote 1xBet | site non lisible depuis le serveur ; capture demandée trop tard | **liste de contrôle** `value.py --seuils` envoyée avant 21 h |
| Forfait de Giannis non vu | pas de /check ; pari Under non marqué « dépend d'une star » | agent **late-news** ; `joueurs_incertains` → confiance C → jouer seulement après /check |
| Modèle peu fiable | stats de saison seules, sans absences ni forme récente : bon sens sur 1 total sur 4 ; erreur 16,5 pts contre 13,9 pour le marché | modèle = **veto seulement**, stats pondérées + absences ; suivi `data/suivi-modele.csv` |
| Pas de CLV | pas de /cloture, un seul relevé Pinnacle par phase | agent **line-watcher** (relevés à heures fixes, règle « marché contre nous ») |
| Collecte lente / sources bloquées | WebFetch ne joint pas les sites ; nba.com 403 | méthodes testées (curl PDF officiel, Chromium Pinnacle et Basketball-Reference) écrites dans les agents |
| Bilan manuel | pas d'agent dédié | agent **results-auditor** pour /bilan |

## 5. Rétro-test des règles v2 sur cette soirée
Avec le profil prudent et les stars incertaines déclarées, les 5 paris passent en **confiance C**
(« jouer après /check »). Le /check aurait vu le forfait de Giannis et la présence de Curry avant
de miser. Le 1re MT Under 114 de GSW@NOP est écarté (ligne montée 113 → 114 : marché contre).

## 6. Conclusion
Rien n'a été perdu, mais rien ne pouvait être joué : le goulot d'étranglement est la cote 1xBet.
Échantillon trop petit pour juger le système. Le juge restera le CLV sur 100+ paris.
Aucun modèle ne garantit de gain.
