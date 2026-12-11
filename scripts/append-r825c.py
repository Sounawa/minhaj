#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R825c — append worklog.md avec garde anti-doublon."""
import io, sys

TRACE = "8d5c40b7a29e6f13c4b8d7e2a95f1306"
ENTRY = f"""## R825c — 2026-12-11 — IA-1 — mission commentaires : taqtit-tanawi-2 8/8 livrées commentées — compteur 183/1950 ; diagnostic sparse-checkout consigné

- CONTINUATION du même tour : lot suivant — taqtit-tanawi-2, dont la délivrance a avancé en parallèle (livres/taqtit-tanawi-2/** au sparse-checkout, 29 slots au JSON) : 8 leçons AVEC texte (pdf-mut23h30-500 à 507), 21 toujours vides (508-528 — scan toujours bloqué, l'entrée sparse /content/textbooks-src/taqtit-2-thanawi.pdf ne pointe pas vers un fichier présent dans l'arbre de travail).
- LIVRAISON : content/commentaires/taqtit-tanawi-2.json créé — 8 commentaires v2 organiques (scripts/r825-comtk.py) sur les 8 leçons livrées : manẓūma ʿUmdat ahl ath-thabt de l'astronome al-ʿIlmī auto-glossée (Ḥall al-ʿuqda) — double registre des méthodes, opérations sur les tables logarithmiques (extraction de racine, caractéristique négative), lecture par croisement, nombre baīnī et sa table par ordres de grandeur, sinus mabsūṭ/mankūs et réciproque (règle du décalage « le zéro ne nuit pas »), ẓill (tangente) directe/inversée et ad-dafātiq, bloc d'activités hors manẓūma (atelier du cercle aux points هـ/ي), calcul du degré du soleil et du tableau des mois agricoles (variante أسموسها/أسماءها consignée).
- GARDE : aucun nombre ni règle ajouté hors des leçons ; les exemples (0,0834 → 0,2888 ; (310)×(4) → 192 ; 0,47712 → baīnī 0) repris du texte ; les réserves de consignation (أسموسها) et les conventions d'affichage (tableau RTL posé LTR) citées telles que la leçon les porte.
- DIAGNOSTIC consigné : la copie de travail est en SPARSE-CHECKOUT (core.sparseCheckout=true ; pattern : /content/books/**, /scripts-translate/**, /worklog*.md, /interne/**, /content/commentaires/**, /scripts/**, /savant-registry.json, /content/manifest.json, /content/agent-queue.json, 2 PDF textbooks-src, /livres/taqtit-tanawi-2/**, /livres/hadith-3es/**, /scripts-ia2|ia3 registres) — site/ et le miroir racine sont générés par le CI et ne sont pas extraits localement ; vérifications live via raw.githubusercontent.com/<commit-sha> pour éviter le cache CDN GitHub Pages (lecture de la page du commit, puis du live une fois le cache écoulé).
- VÉRIFICATIONS : compteur build 175 → 183/1950 (mode les-deux) — +8 exactement ; JSON valide ; build-site vert (1 995 pages) ; live vérifié : livres/tafsir-tanawi-1/13596.html porte le commentaire (marque R825b ×1, commit 4f5da39).
- AVANCEMENT COMMENTS : hadith-3es 29, hadith-5ep 29, hadith-tanawi-1 30, hadith-tanawi-3 29, usul-fiqh-tanawi-1 27, tafsir-tanawi-1 31, taqtit-tanawi-2 8 = 183/1950 ; restants 1 767 — lot suivant proposé : faraid-tanawi-1 puis les livres tanawi restants ; taqtit-tanawi-2 à compléter (21) dès un scan retrouvé.
- SUIVANT : fetch avant reprise ; commentaires faraid-tanawi-1 ; scans bloqués : 21 leçons taqtit-2 (508-528), refonte L27 usul-fiqh + vérif L24-26, translittérations.
- trace {TRACE}
"""

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
if TRACE in content or "## R825c" in content:
    print("REFUS : entrée R825c déjà présente.")
    sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print("worklog.md : entrée R825c ajoutée, trace", TRACE)
