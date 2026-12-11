#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R825b — append worklog.md avec garde anti-doublon."""
import io, sys

TRACE = "f3a9c2e18b74d506a9c1e8b3d47f2609"
ENTRY = f"""## R825b — 2026-12-11 — IA-1 — mission commentaires : tafsir-tanawi-1 COMPLET (31/31) — compteur 175/1950

- CONTINUATION du même tour : livre suivant après usul-fiqh-tanawi-1 — le manuel de tafsīr de première année secondaire ancien : al-Muḥarrar al-wajīz d'Ibn ʿAṭiyya, fil de la sourate an-Naḥl (128 versets) + présentation du manuel + index des figures + index des sources.
- LIVRAISON : content/commentaires/tafsir-tanawi-1.json créé — 31 commentaires v2 organiques en trois lots (scripts/r825-comt-lotA.py leçons 1-11 : présentation, versets 1-4, 5-9, 10-14, 15-23, 24-29, 30-35, 36-40, 51-58, 57-59, 41-44 ; scripts/r825-comt-lotB.py leçons 12-22 : 45-50, 75-77, 78-80, 81-85, 60-62, 63-67, 68-70, 71-74, 86-89, verset 90, 91-93 ; scripts/r825-comt-lotC.py leçons 23-31 : 94-97, 98-103, 104-109, 110-114, 115-119, 120-124, 125-128, index des figures, index des sources).
- GARDE : aucun hadith ni verset ni numéro ajouté hors des leçons ; les occasions de révélation (le serment du mécréant v. 39, la mutilation de Ḥamza à Uḥud v. 125-127, le serment d'at-Ṭākhir), les lectures (a-wa-lam taraw au tāʾ), les arbitrages du fil (perte OCR de l'abeille, tronçons restaurés par la glose, spans NON coraniques signalés) cités tels que les leçons les portent ; les trois sens du waḥy (abeilles, mère de Moïse, Zakariyyā) repris du commentaire de la leçon 13631 ; les débats rendus sans tranchage au-delà du manuel.
- VÉRIFICATIONS : couverture 31/31 vérifiée contre les docIds du livre ; compteur build 144 → 175/1950 (mode les-deux) — +31 exactement ; JSON valide ; build-site vert (1 995 pages).
- AVANCEMENT COMMENTS : hadith-3es 29, hadith-5ep 29, hadith-tanawi-1 30, hadith-tanawi-3 29, usul-fiqh-tanawi-1 27, tafsir-tanawi-1 31 = 175/1950 ; restants 1 775 — lot suivant proposé : faraid-tanawi-1 puis les livres tanawi restants.
- SUIVANT : fetch avant reprise ; commentaires faraid-tanawi-1 ; scans bloqués inchangés.
- trace {TRACE}
"""

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
if TRACE in content or "## R825b" in content:
    print("REFUS : entrée R825b déjà présente.")
    sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print("worklog.md : entrée R825b ajoutée, trace", TRACE)
