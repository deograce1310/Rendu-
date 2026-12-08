#!/usr/bin/env python3
"""
Agence NBA Value — calculateur de value (Python standard uniquement).

Usage :
    python scripts/value.py data/runs/AAAA-MM-JJ/inputs.json
    python scripts/value.py scripts/example_inputs.json --out /chemin/sortie.json

Principe :
  1. Prix de référence = cote sans marge (no-vig) des bookmakers précis (Pinnacle / consensus).
  2. Proba ajustée = proba de référence + ajustement (infos fraîches), plafonné à ±4 points
     sauf info majeure confirmée.
  3. Le modèle (pace × efficacité, loi normale) CONFIRME la direction ; il ne remplace jamais
     le prix de référence.
  4. Value = proba ajustée × cote de MON bookmaker − 1 ≥ 3 %.
Aucun modèle ne garantit de gain.
"""
import argparse
import json
import math
import os
import sys

# ---------------------------------------------------------------- constantes
SEUIL_EDGE = 0.03            # EV minimale
AJUST_MAX = 0.04             # ajustement max de la proba de référence (sans info majeure)
AJUST_MAX_MAJEURE = 0.08     # plafond absolu même avec info majeure confirmée
ECART_MODELE_MAX = 0.10      # désaccord modèle/marché toléré sans info nouvelle
KELLY_FRACTION = 0.25
MISE_MAX_U = 2.0
EXPO_JOUR_MAX_U = 5.0
MAX_PARIS_PAR_MATCH = 2
SEUIL_A = 0.06               # edge mini pour la confiance A
MOUVEMENT_CONTRE_MAX = 0.02  # v2 : proba de référence qui a baissé de plus de 2 pts → marché contre nous
# v2 : profils de prudence (choisi dans inputs.json → "profil"), voir data/config.md
PROFILS = {
    "standard": {"seuil_edge": 0.03, "mise_max_u": 2.0, "expo_jour_max_u": 5.0},
    "prudent":  {"seuil_edge": 0.04, "mise_max_u": 1.0, "expo_jour_max_u": 3.0},
}
AVANTAGE_DOMICILE = 1.25     # points de marge
ECART_TYPES = {"total": 12.5, "team_total": 9.0, "total_1mt": 8.0, "spread": 11.0}
PART_1MT_DEFAUT = 0.50       # part du total marquée en 1re mi-temps (modifiable dans inputs.json)
LIGUE_ORTG_DEFAUT = 115.0

PRIORITE_MARCHE = {"total": 1, "team_total": 2, "total_1mt": 3, "spread": 4, "prop": 5}
NOMS_MARCHE = {"total": "Total match", "team_total": "Total équipe", "total_1mt": "Total 1re MT",
               "spread": "Handicap", "prop": "Prop joueur"}


# ---------------------------------------------------------------- maths
def phi(x):
    """Fonction de répartition de la loi normale centrée réduite."""
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def no_vig(c1, c2):
    """Proba sans marge de l'issue 1 : (1/c1) / ((1/c1) + (1/c2))."""
    i1, i2 = 1.0 / c1, 1.0 / c2
    return i1 / (i1 + i2), (i1 + i2 - 1.0)


def kelly_unites(p, c):
    """Mise Kelly fractionnée en unités (1 u = 1 % de la bankroll)."""
    f = (p * c - 1.0) / (c - 1.0)
    return max(0.0, f * KELLY_FRACTION * 100.0)


def clamp(x, lo, hi):
    return max(lo, min(hi, x))


# ---------------------------------------------------------------- modèle
def projeter_match(m, ligue_ortg):
    """Retourne la projection {pts_dom, pts_ext, total, marge, pace} ou None si stats absentes."""
    st = m.get("stats")
    if not st or "domicile" not in st or "exterieur" not in st:
        return None
    d, e = st["domicile"], st["exterieur"]
    aj = m.get("ajustements", {}) or {}
    pace = (d["pace"] + e["pace"]) / 2.0 + aj.get("pace", 0.0)
    eff_d = d["ortg"] + e["drtg"] - ligue_ortg
    eff_e = e["ortg"] + d["drtg"] - ligue_ortg
    # avantage du terrain réparti pour donner +1,25 pt de marge sans toucher au total
    pts_d = pace * eff_d / 100.0 + AVANTAGE_DOMICILE / 2.0 + aj.get("points_domicile", 0.0)
    pts_e = pace * eff_e / 100.0 - AVANTAGE_DOMICILE / 2.0 + aj.get("points_exterieur", 0.0)
    return {"pace": pace, "pts_domicile": pts_d, "pts_exterieur": pts_e,
            "total": pts_d + pts_e, "marge_domicile": pts_d - pts_e}


def proba_modele(marche, proj, part_1mt):
    """Proba du modèle pour chaque côté du marché + projection utilisée."""
    t, ligne = marche["type"], float(marche["ligne"])
    if t == "prop":
        if "projection" not in marche or "ecart_type" not in marche:
            return None, None
        mu, sd = float(marche["projection"]), float(marche["ecart_type"])
    else:
        if proj is None:
            return None, None
        sd = ECART_TYPES[t]
        if t == "total":
            mu = proj["total"]
        elif t == "total_1mt":
            mu = proj["total"] * part_1mt
        elif t == "team_total":
            mu = proj["pts_" + marche["equipe"]]
        elif t == "spread":
            # ligne = handicap de l'équipe à domicile (ex. -4.5) ; domicile couvre si marge + ligne > 0
            mu = proj["marge_domicile"]
            p_dom = 1.0 - phi((-ligne - mu) / sd)
            return {"domicile": p_dom, "exterieur": 1.0 - p_dom}, mu
        else:
            return None, None
    p_over = 1.0 - phi((ligne - mu) / sd)
    return {"over": p_over, "under": 1.0 - p_over}, mu


def cotes_cotes(marche):
    t = marche["type"]
    return ("domicile", "exterieur") if t == "spread" else ("over", "under")


# ---------------------------------------------------------------- évaluation
def evaluer(data):
    ligue = float(data.get("ligue_moyenne_ortg", LIGUE_ORTG_DEFAUT))
    part_1mt = float(data.get("part_1mt", PART_1MT_DEFAUT))
    prof = {**PROFILS["standard"], **PROFILS.get(data.get("profil", "standard"), {})}
    seuil, mise_max, expo_max = prof["seuil_edge"], prof["mise_max_u"], prof["expo_jour_max_u"]
    mode_reel = str(data.get("mode", "TEST")).upper().startswith("R")
    retenus, ecartes, checklist = [], [], []

    for m in data.get("matchs", []):
        nom_match = m.get("nom") or f"{m['exterieur']} @ {m['domicile']}"
        proj = projeter_match(m, ligue)
        # v2 : joueurs majeurs incertains au niveau du match → tous ses paris en confiance C
        incertains_match = m.get("joueurs_incertains", [])
        candidats = []
        for mk in m.get("marches", []):
            t = mk["type"]
            k1, k2 = cotes_cotes(mk)
            ref, bk = mk.get("reference", {}), mk.get("bookmaker", {})
            base = {"match": nom_match, "match_id": m.get("id", nom_match), "type": t,
                    "marche": NOMS_MARCHE.get(t, t) + (f" ({mk['equipe']})" if mk.get("equipe") else "")
                    + (f" — {mk['joueur']} {mk.get('stat', '')}".rstrip() if mk.get("joueur") else ""),
                    "ligne": mk["ligne"], "heure": m.get("heure_utc1", "")}
            if not all(isinstance(ref.get(k), (int, float)) and ref[k] > 1 for k in (k1, k2)):
                ecartes.append({**base, "selection": "-", "raison": "cote de référence manquante (2 côtés requis)"})
                continue
            p1, marge_ref = no_vig(ref[k1], ref[k2])
            p_ref = {k1: p1, k2: 1.0 - p1}
            p_mod, mu = proba_modele(mk, proj, part_1mt)

            info_maj = bool(mk.get("info_majeure"))
            info_nouv = info_maj or bool(mk.get("info_nouvelle"))
            plafond = AJUST_MAX_MAJEURE if info_maj else AJUST_MAX
            # ajustement exprimé pour le côté 1 (over / domicile) ; inversé pour le côté 2
            aj = clamp(float(mk.get("ajustement_proba", 0.0)), -plafond, plafond)

            hist = mk.get("historique_reference") or []
            premier = hist[0] if hist else None

            def mouvement_contre(sel):
                """v2 : le marché de référence a-t-il bougé contre la sélection depuis le 1er relevé ?"""
                if not premier or not all(isinstance(premier.get(k), (int, float)) for k in (k1, k2)):
                    return None
                l0, l1 = float(premier.get("ligne", mk["ligne"])), float(mk["ligne"])
                if l0 != l1:
                    favorable = {"over": l1 > l0, "under": l1 < l0,
                                 "domicile": l1 < l0, "exterieur": l1 > l0}[sel]
                    return None if favorable else f"ligne {l0:g} → {l1:g}"
                q1, _ = no_vig(premier[k1], premier[k2])
                q0 = q1 if sel == k1 else 1.0 - q1
                if p_ref[sel] - q0 < -MOUVEMENT_CONTRE_MAX:
                    return f"proba de référence {q0:.1%} → {p_ref[sel]:.1%}"
                return None

            for sel, autre, signe in ((k1, k2, 1.0), (k2, k1, -1.0)):
                ligne_aff = mk["ligne"] if not (t == "spread" and sel == "exterieur") else -float(mk["ligne"])
                row = {**base, "selection": sel, "ligne": ligne_aff,
                       "cote_reference_novig": round(1.0 / p_ref[sel], 3),
                       "source_reference": ref.get("source", "?"),
                       "marge_reference": round(marge_ref, 4)}
                # v2 : filtres indépendants de la cote 1xBet (servent aussi à la liste de contrôle)
                blocage = None
                if p_mod is not None:
                    if p_mod[sel] < 0.5:
                        blocage = "modèle dans l'autre sens (projection opposée à la sélection)"
                    elif abs(p_mod[sel] - p_ref[sel]) > ECART_MODELE_MAX and not info_nouv:
                        blocage = "modèle trop éloigné du marché sans info nouvelle → le modèle a probablement tort"
                elif t in ("total", "team_total", "total_1mt"):
                    blocage = "pas de projection modèle pour un total (stats manquantes)"
                mc = mouvement_contre(sel)
                if blocage is None and mc:
                    blocage = f"le marché de référence a bougé contre ce pari ({mc})"
                p_adj = clamp(p_ref[sel] + signe * aj, 0.01, 0.99)
                incertain = bool(mk.get("joueur_incertain")) or bool(incertains_match)
                if blocage is None:
                    checklist.append({**row, "cote_min": round((1.0 + seuil) / p_adj, 2),
                                      "projection": None if mu is None else round(mu, 1),
                                      "confiance_max": "C" if incertain else "A/B",
                                      "incertains": mk.get("joueurs_incertains_marche") or incertains_match})
                c = bk.get(sel)
                if not isinstance(c, (int, float)) or c <= 1:
                    ecartes.append({**row, "raison": "cote 1xBet manquante → demander une capture (/cotes)"})
                    continue
                ev = p_adj * c - 1.0
                pts = p_adj - 1.0 / c
                row.update({"cote": c, "bookmaker": bk.get("nom", "?"), "proba_reference": round(p_ref[sel], 4),
                            "proba": round(p_adj, 4), "edge": round(ev, 4), "edge_pts": round(pts, 4),
                            "projection": None if mu is None else round(mu, 1),
                            "proba_modele": None if p_mod is None else round(p_mod[sel], 4),
                            "joueur_incertain": incertain,
                            "correlation": mk.get("correlation_groupe", m.get("id", nom_match)),
                            "notes": mk.get("notes", "")})
                if ev < seuil:
                    ecartes.append({**row, "raison": f"edge {ev:+.1%} < seuil {seuil:.0%}"})
                    continue
                if blocage:
                    ecartes.append({**row, "raison": blocage})
                    continue
                if row["joueur_incertain"]:
                    conf = "C"
                elif ev >= SEUIL_A:
                    conf = "A"
                else:
                    conf = "B"
                row["confiance"] = conf
                row["mise_u"] = min(mise_max, kelly_unites(p_adj, c))
                # v2 : en mode RÉEL, un pari C ne se joue qu'après confirmation du statut au /check
                row["jouer"] = "après /check" if (conf == "C" and mode_reel) else "oui"
                candidats.append(row)

        # un seul côté par marché (sécurité) puis max 2 paris (corrélés) par match
        candidats.sort(key=lambda r: (-r["edge"], PRIORITE_MARCHE.get(r["type"], 9)))
        vus, garde = set(), []
        for r in candidats:
            cle = (r["type"], r["marche"], str(abs(float(r["ligne"]))))
            if cle in vus:
                ecartes.append({**r, "raison": "autre côté du même marché déjà retenu"})
                continue
            vus.add(cle)
            if len(garde) >= MAX_PARIS_PAR_MATCH:
                ecartes.append({**r, "raison": "max 2 paris corrélés par match"})
                continue
            garde.append(r)
        retenus.extend(garde)

    # plafond journalier : réduction proportionnelle
    total_u = sum(r["mise_u"] for r in retenus)
    facteur = 1.0 if total_u <= expo_max else expo_max / total_u
    bankroll = float(data.get("bankroll", 0) or 0)
    for r in retenus:
        r["mise_u"] = math.floor(r["mise_u"] * facteur * 100) / 100.0  # arrondi par défaut : jamais > plafond
        r["mise_devise"] = round(r["mise_u"] * bankroll / 100.0) if bankroll else None
    retenus = [r for r in retenus if r["mise_u"] >= 0.1]
    retenus.sort(key=lambda r: (PRIORITE_MARCHE.get(r["type"], 9), -r["edge"]))
    checklist.sort(key=lambda r: (r["heure"], PRIORITE_MARCHE.get(r["type"], 9)))
    return retenus, ecartes, facteur, checklist, prof


# ---------------------------------------------------------------- affichage
def tableau(lignes, cols):
    larg = [max(len(h), *(len(str(l[i])) for l in lignes)) if lignes else len(h) for i, (h, _) in enumerate(cols)]
    sep = "+" + "+".join("-" * (w + 2) for w in larg) + "+"
    out = [sep, "| " + " | ".join(h.ljust(w) for (h, _), w in zip(cols, larg)) + " |", sep]
    for l in lignes:
        out.append("| " + " | ".join(str(v).ljust(w) for v, w in zip(l, larg)) + " |")
    out.append(sep)
    return "\n".join(out)


def main():
    # console Windows : forcer l'UTF-8 pour les accents et les flèches
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    ap = argparse.ArgumentParser(description="Calcul de value NBA (no-vig, modèle, Kelly 1/4).")
    ap.add_argument("inputs", help="chemin de inputs.json")
    ap.add_argument("--out", help="fichier JSON de sortie (défaut : value_output.json à côté de inputs.json)")
    ap.add_argument("--seuils", action="store_true",
                    help="liste de contrôle : cote 1xBet minimale par pari candidat (sans cote 1xBet)")
    args = ap.parse_args()

    with open(args.inputs, encoding="utf-8") as f:
        data = json.load(f)
    retenus, ecartes, facteur, checklist, prof = evaluer(data)

    if args.seuils:
        print(f"\n=== Liste de contrôle 1xBet — {data.get('date', '?')} — profil {data.get('profil', 'standard')} "
              f"(edge mini {prof['seuil_edge']:.0%}) ===")
        cols = [("Heure", 0), ("Match", 0), ("Marché", 0), ("Sélection", 0), ("Ligne", 0), ("Proj.", 0),
                ("Réf no-vig", 0), ("Cote 1xBet MINI", 0), ("Confiance max", 0)]
        lignes = [[r["heure"], r["match"], r["marche"], r["selection"], r["ligne"],
                   "-" if r["projection"] is None else r["projection"], f"{r['cote_reference_novig']:.3f}",
                   f"{r['cote_min']:.2f}", r["confiance_max"]] for r in checklist]
        print(tableau(lignes, cols) if lignes else "Aucun candidat : rien à vérifier sur 1xBet.")
        print("Si la cote 1xBet est ≥ la cote MINI : envoyer une capture (/cotes) pour validation.")
        sortie = args.out or os.path.join(os.path.dirname(os.path.abspath(args.inputs)), "checklist.json")
        with open(sortie, "w", encoding="utf-8") as f:
            json.dump(checklist, f, ensure_ascii=False, indent=2)
        print(f"Liste enregistrée : {sortie}")
        return 0

    mode = data.get("mode", "TEST")
    devise = data.get("devise", "")
    print(f"\n=== Agence NBA Value — {data.get('date', '?')} — mode {mode} ===")
    if mode.upper() == "TEST":
        print("*** PARIS FICTIFS — NE PAS JOUER ***")
    cols = [("Match", 0), ("Marché", 0), ("Sélection", 0), ("Ligne", 0), ("Cote", 0), ("Réf no-vig", 0),
            ("Proj.", 0), ("P ajustée", 0), ("Edge EV", 0), ("Edge pts", 0), ("Mise", 0), ("Conf.", 0), ("Jouer", 0)]
    lignes = [[r["match"], r["marche"], r["selection"], r["ligne"], f"{r['cote']:.2f}",
               f"{r['cote_reference_novig']:.3f}", "-" if r["projection"] is None else r["projection"],
               f"{r['proba']:.1%}", f"{r['edge']:+.1%}", f"{r['edge_pts']:+.1%}",
               f"{r['mise_u']:.2f} u" + (f" ({r['mise_devise']:.0f} {devise})" if r["mise_devise"] else ""),
               r["confiance"], r["jouer"]] for r in retenus]
    if lignes:
        print(tableau(lignes, cols))
    else:
        print("Aucun pari aujourd'hui (aucune sélection ne passe les seuils).")
    if facteur < 1.0:
        print(f"Plafond {prof['expo_jour_max_u']:g} u/jour atteint : mises réduites ×{facteur:.2f}.")
    print(f"Exposition totale : {sum(r['mise_u'] for r in retenus):.2f} u")

    if ecartes:
        print(f"\nÉcartés ({len(ecartes)}) :")
        for e in ecartes:
            ed = f" edge {e['edge']:+.1%}" if "edge" in e else ""
            print(f"  - {e['match']} | {e['marche']} {e['selection']} {e['ligne']}{ed} → {e['raison']}")
    print("\nRappel : aucun modèle ne garantit de gain.")

    sortie = args.out or os.path.join(os.path.dirname(os.path.abspath(args.inputs)), "value_output.json")
    with open(sortie, "w", encoding="utf-8") as f:
        json.dump({"date": data.get("date"), "mode": mode, "facteur_plafond": round(facteur, 4),
                   "exposition_u": round(sum(r["mise_u"] for r in retenus), 2),
                   "retenus": retenus, "ecartes": ecartes}, f, ensure_ascii=False, indent=2)
    print(f"Résultats enregistrés : {sortie}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
