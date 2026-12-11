#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R824 — append worklog.md avec garde anti-doublon."""
import io, sys

TRACE = "a92c4d18e57b06f3c8d2e41b7a93f586"
ENTRY = f"""## R824 — 2026-12-11 — IA-1 — reste-pour-tout-finir : résidu « » orphelins SOLDÉ (0) + mission commentaires avancée (88/1950)

- REÇU du propriétaire : « il te reste quoi pour tout finir et continue ».
- SYNC : origin/main = 714a373 (CI R823), arbre propre. Matrice : 0 leçon afaire — tout le corpus déclaré est livré.
- RÉSIDU « » ORPHELINS SOLDÉ : audit positionnel frais (scripts/r824-guillemets-audit.py — appariement séquentiel, la QA ne comptait que les totaux) → 17 docs / 23 guillemets orphelins (interne/r824-guillemets-frais.json). Diagnostic un à un (scripts/r824-segments.py, r824-context.py, r824-probe.py — les ancres portaient des U+202F fins) puis 30 patches exacts (scripts/r824-fix2.py + patch final hadith-tanawi-3) sur 10 livres : hadith-3es (bloc des questions citées ouvert), hadith-tanawi-1 (12990 : 4 citations de hadiths refermées + interne curly ; 13135 : récits d'Abū Saʿīd et de Judāma refermés avant l'appareil ; 13625 : discours indirect dépourvu du » parasite), hadith-tanawi-3 (les 6 guillemets arabes en ordre VISUEL »…« convertis en ordre LOGIQUE «…» + l'ouvrant du bloc « corps » ajouté), mantiq-tanawi-1 ×4 (citations d'al-Lūḥ, d'al-Banānī et du verset ouvertes à leur vrai début), qiraat-tanawi-1 ×3 (prière et gloses traduites ouvertes dans leurs cellules ; » parasite après la queue ḍafā retiré), sira-2es (citation d'al-Tārīkh al-islāmī ouverte), tafsir-2es (citation externe d'Ibn Kathīr reconstruite, verset interne curly), tafsir-tanawi-1 (corps de verset absent → note conventionnelle [verset reproduit en image dans le manuel]), taqtit-tanawi-1 (rangée 3 du mathn réordonnée col1↔col3 — ordre logique du poème — et » final parasite retiré), ulum-quran-2es (gloses d'Ījāz al-bayān et de Gharāʾib al-Qurʾān ouvertes). RE-AUDIT : 0 orphelin dans tout le corpus. Build vert (1 995 pages).
- MISSION COMMENTAIRES (le vrai reste — IA-1 zone propre content/commentaires/) : 79 → 88/1950. hadith-tanawi-1 COMPLÉTÉ : 30/30 (9 manquantes rédigées en format v2 organique — resume + notes ciblées au standard P+O + points — ancrées aux textes et aux rubriques des leçons : 13135 isolement, 13136 deuil, 13623/13624 allaitement, 13625 mutʿa, 13649 illicites du mariage, 13740 divorce avant consommation et du malade, 13758 sources, 13768 index des figures ; garde : lacune d'az-Zubayr signalée non comblée, « conditions grammaticales » etc. cités du texte) — scripts/r824-commentaires.py.
- CE QUI RESTE POUR TOUT FINIR (consigné) : (1) commentaires pédagogiques 1862/1950 restants — longue mission multi-tours, lot suivant proposé : hadith-tanawi-3 (30) puis les livres tanawi ; (2) 171 leçons primaire IA-2 (hadith-5ep fini, hadith-6ep 28, usul-qiyam-4/5/6ep 25/26/25, rasm-wa-dabt-5/6ep 29/29) + 409 secondaire IA-3 — HORS ZONE IA-1 (PROTOCOLE-TROIS-IA §2 : livres en lecture seule pour IA-1) ; (3) chantier 70 leçons sans intertitre h2 — zones IA-2/IA-3, hors zone ; (4) scans bloqués : taqtit-tanawi-2 (21 leçons, ISBN 978-9920-770-96-5), refonte L27 usul-fiqh + vérification L24-26, refontes translittération hadith-6ep/hadith-5ep/rasm-wa-dabt-4ep — dès un accès retrouvé ; (5) mode d'affichage leçon/commentaire déjà réglable au build (--mode-commentaires).
- VÉRIFICATIONS : audit positionnel 0 orphelin ; commentaires hadith-tanawi-1 30/30, compteur build 88/1950 (mode les-deux) ; build-site vert : pages 1 995, savant 1929 en 4 fichiers ; JSON commentaires valides.
- SUIVANT : (1) commentaires hadith-tanawi-3 (30 leçons) puis livre suivant ; (2) fetch avant reprise ; (3) refontes scans au retour des sources.
- trace {TRACE}
"""

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
if TRACE in content or "## R824" in content:
    print("REFUS : entrée R824 déjà présente.")
    sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print("worklog.md : entrée R824 ajoutée, trace", TRACE)
