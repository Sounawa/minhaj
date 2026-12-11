#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R824b — append worklog.md avec garde anti-doublon."""
import io, sys

TRACE = "c47f90b2a16d83e5f9b7c2d64a08e317"
ENTRY = f"""## R824b — 2026-12-11 — IA-1 — mission commentaires : hadith-tanawi-3 COMPLET (29/29) — compteur 117/1950

- CONTINUATION du même tour (demande « continue ») : le livre suivant après hadith-tanawi-1.
- LIVRAISON : content/commentaires/hadith-tanawi-3.json créé — 29 commentaires v2 organiques (resume + notes ciblées au standard P+O + points), ancrés aux sentences du Muwaṭṭaʾ et aux rubriques des leçons (scripts/r824-com3-lot1.py leçons 1-15 : qirāḍ en 4 volets, musāqāt, kirāʾ al-arḍ, šufʿa en 2 volets, qaḍāʾ, šahāda, les 3 volets du rahn, taʿdī/ḏamān, iḥyāʾ al-mawāt ; scripts/r824-com3-lot2.py leçons 16-29 : eaux et qisma, irtifāq, ḍamān al-mawāshī, istisnāʿ/ḥawāla/ḥimāla, vices cachés, nuḥūl proscrits et permis, iʿtiṣār, ʿumrā, luqaṭa, ḍālla, waṣīya en 2 volets, liste des sources).
- GARDE : aucun hadith ni numéro ni page ajouté hors des leçons ; les arbitrages de lecture (فَأَشْهَدْهُ/فَأُشِهِدْ لَهُ, ضَامِنٌ لِلْجَمَلِ, الْمُتَرَاهِنِينَ…) cités comme la leçon les porte ; les débats rendus sans tranchage au-delà du manuel.
- VÉRIFICATIONS : compteur build 88 → 117/1950 (mode les-deux) — +29 exactement ; JSON commentaires valides ; build-site vert (1 995 pages) ; hadith-tanawi-3 : 29/29 — LIVRE COMPLET au commentaire.
- AVANCEMENT COMMENTS : hadith-3es 29, hadith-5ep 29, hadith-tanawi-1 30, hadith-tanawi-3 29 = 117/1950 ; restants 1 833 — lot suivant proposé : usul-fiqh-tanawi-1 (27) ou tafsir-tanawi-1.
- SUIVANT : fetch avant reprise ; commentaires livre suivant ; scans bloqués inchangés.
- trace {TRACE}
"""

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
if TRACE in content or "## R824b" in content:
    print("REFUS : entrée R824b déjà présente.")
    sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print("worklog.md : entrée R824b ajoutée, trace", TRACE)
