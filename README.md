# Agence NBA Value

Un projet Claude Code : un **superviseur** (`CLAUDE.md`) et **8 sous-agents** qui cherchent
chaque soir des paris NBA à **value positive chez 1xBet**. Priorité aux Over/Under,
puis totaux d'équipe, totaux 1re mi-temps, handicaps et props joueurs.

> ⚠️ Aucun modèle ne garantit de gain. Ne misez que ce que vous pouvez vous permettre de perdre.

## Principe
La value ne vient pas d'une « intuition » du modèle : elle vient de l'écart entre la cote de
1xBet et le **prix sans marge** des bookmakers les plus précis (Pinnacle / consensus). Les
infos fraîches et le modèle statistique servent à confirmer ou ajuster ce prix.

## Installation (sur votre ordinateur)
1. Python 3.10+ (https://www.python.org/downloads/) et Node.js 18+ (https://nodejs.org/).
2. Claude Code installé, puis dans ce dossier :
   ```
   claude mcp add --scope project playwright -- npx @playwright/mcp@latest
   npx playwright install chromium
   ```
   (le fichier `.mcp.json` est déjà présent : la première commande n'est utile que s'il manque).
3. Lancer `claude` dans ce dossier et accepter le serveur MCP `playwright`.
4. Test : `python scripts/value.py scripts/example_inputs.json`

## Commandes
| Commande | Rôle |
|---|---|
| `/slate` | pipeline complet (6 phases) → `FICHE.md` |
| `/slate-rapide` | odds-scout + injury-news + value-calculator (moins coûteux) |
| `/cotes` | coller une capture / un texte de cotes 1xBet |
| `/check` | 30-45 min avant un match : MAINTENIR ou ANNULER |
| `/cloture` | juste avant le match : cote de clôture et CLV |
| `/bilan` | le lendemain : résultats, ROI, CLV |

## Horaires conseillés (UTC+1, Bénin)
| Heure | Action |
|---|---|
| 20 h - 21 h | `/slate` (ou `/slate-rapide`) |
| 0 h 30 - 3 h (selon les matchs) | `/check` 30-45 min avant chaque match, puis `/cloture` juste avant le coup d'envoi |
| Le lendemain matin | `/bilan` |

💡 Conseil : mettez des **alarmes sur votre téléphone** pour ces horaires (la plupart des matchs
NBA commencent entre 1 h et 4 h du matin, heure du Bénin).

## Arborescence
```
CLAUDE.md                 superviseur
.mcp.json                 serveur Playwright (navigateur)
.claude/agents/           8 sous-agents
.claude/skills/           nba-value, bankroll, clv
.claude/commands/         slate, slate-rapide, cotes, check, cloture, bilan
.claude/settings.json     permissions
scripts/value.py          calculateur (Python standard)
scripts/example_inputs.json
data/config.md            bookmaker, bankroll, mode
data/bets.csv             historique des paris
data/runs/AAAA-MM-JJ/     rapports des agents, inputs.json, FICHE.md, BILAN.md
```
