#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R798 — matrice ligne 7 taqtit-tanawi-2 → prete + compteurs recalés (modèle r793-matrice.py)."""
import io

P = "/home/z/my-project/minhaj/scripts-translate/MATRICE-SOURCES.md"
s = io.open(P, encoding="utf-8").read()

# compteurs
old_hdr = "| taqtit-tanawi-2 | التوقيت (taqṭīṭ) — 2e secondaire | 23 | local |"
new_hdr = "| taqtit-tanawi-2 | التوقيت (taqṭīṭ) — 2e secondaire | 22 | local |"
assert s.count(old_hdr) == 1, "en-tête introuvable"
s = s.replace(old_hdr, new_hdr)

old_sec = "### taqtit-tanawi-2 — التوقيت (taqṭīṭ) — 2e secondaire (23 restantes : 23 local, 0 bloquee)"
new_sec = "### taqtit-tanawi-2 — التوقيت (taqṭīṭ) — 2e secondaire (22 restantes : 22 local, 0 bloquee)"
assert s.count(old_sec) == 1, "section introuvable"
s = s.replace(old_sec, new_sec)

# ligne 7
old_l = ("| taqtit-tanawi-2 | 7 | pdf-mut23h30-506 | Activités de valorisation et de consolidation des acquis {leçons 1 à 6} | local | "
         "content/textbooks-src/taqtit-2-thanawi.pdf pp.66-69 | bornes calées sur le فهرس p.219 (R793, mise à jour R792 restée locale)")
new_l = ("| taqtit-tanawi-2 | 7 | pdf-mut23h30-506 | Activités de valorisation et de consolidation des acquis {leçons 1 à 6} | prete | "
         "content/textbooks-src/taqtit-2-thanawi.pdf pp.66-69 | livrée R798 (htmlFr 23 321 car, qa-lesson + QA spécifique 45/45 PASS, arithmétique 15/15) ; "
         "bornes calées sur le فهرس p.219 (R793) et CONFIRMÉES à la lecture : bannière الدرس 7 p.66, الإعداد التقبلي seul porteur de la p.69, الدرس 8 ouvre p.70 "
         "(sondage image 5 pages) ; bornes calées sur le فهرس p.219 (R793, mise à jour R792 restée locale)")
assert s.count(old_l) == 1, "ligne 7 introuvable"
s = s.replace(old_l, new_l)

io.open(P, "w", encoding="utf-8").write(s)
print("matrice : ligne 7 → prete, compteurs 23 → 22")
