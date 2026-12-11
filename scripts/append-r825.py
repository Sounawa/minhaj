#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R825 — append worklog.md avec garde anti-doublon."""
import io, sys

TRACE = "e1b7d34a92c8560f4d1e9b7c3a28f540"
ENTRY = f"""## R825 — 2026-12-11 — IA-1 — mission commentaires : usul-fiqh-tanawi-1 COMPLET (27/27) — compteur 144/1950

- CONTINUATION (demande « continue ») : livre suivant après hadith-tanawi-3 — le manuel d'uṣūl de première année (manẓūma Marṭaqī al-Wuṣūl d'Ibn ʿĀṣim, commentaires Ibn Ǧuzayy + al-Raǧraǧī/al-Šāṭibī/al-Qarāfī/Ibn Ǧinnī/al-Subkī/Ibn al-ʿArabī/al-Bāǧī/Ibn al-Ḥāǧib/al-Šuhšuwārī/al-Tilimsānī selon les leçons).
- SYNC : origin/main = 292769c (CI R824b), arbre propre.
- LIVRAISON : content/commentaires/usul-fiqh-tanawi-1.json créé — 27 commentaires v2 organiques (resume + notes ciblées au standard P+O + points), en deux lots (scripts/r825-comu-lot1.py leçons 1-9 : prologue du poème, présentation de la manẓūma, utilité et emprunts de la science, termes épistémiques, preuves et arguments, induction/analogie, statut avant la Loi, origine des langues, mot partagé ; scripts/r825-comu-lot2.py leçons 10-27 : ḥaqīqa/maǧāz, conflit des porte-sens, ton du discours, mafhūm conforme/contraire, cinq statuts, catégories de l'obligation, mandūb/maḥẓūr/makrūh/mubāḥ, statut rituel et sa pluralité, six attributs de l'acte, accomplissement/rattrapage, maqāṣid, niyya et ruses, fins des prescriptions, conditions de l'assujetti, catégories des droits, dix actes, activités finales).
- GARDE : aucun hadith ni verset ni numéro ajouté hors des leçons ; les positions des écoles (Abū Ḥanīfa/Mālik/al-Šāfiʿī sur le concept contraire ; deux écoles du sens propre légal ; les deux orientations du débordement) citées telles que les leçons les portent ; les débats rendus sans tranchage au-delà du manuel ; les exemples (Ibn Ǧarīr sur al-Baqara, Abū Lahab, le calame levé sur trois) repris du texte des leçons.
- VÉRIFICATIONS : couverture 27/27 vérifiée contre les docIds du livre ; compteur build 117 → 144/1950 (mode les-deux) — +27 exactement ; JSON valide ; build-site vert (1 995 pages).
- AVANCEMENT COMMENTS : hadith-3es 29, hadith-5ep 29, hadith-tanawi-1 30, hadith-tanawi-3 29, usul-fiqh-tanawi-1 27 = 144/1950 ; restants 1 806 — lot suivant proposé : tafsir-tanawi-1 (leçons numérotées) puis faraid-tanawi-1.
- SUIVANT : fetch avant reprise ; commentaires tafsir-tanawi-1 ; scans bloqués inchangés (taqtit-2, usul-fiqh refonte L27 + vérif L24-26, translittérations).
- trace {TRACE}
"""

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
if TRACE in content or "## R825" in content:
    print("REFUS : entrée R825 déjà présente.")
    sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print("worklog.md : entrée R825 ajoutée, trace", TRACE)
