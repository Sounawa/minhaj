#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R799 — matrice ligne 8 taqtit-tanawi-2 → prete + compteurs recalés (modèle r798-matrice.py)."""
import io

P = "/home/z/my-project/minhaj/scripts-translate/MATRICE-SOURCES.md"
s = io.open(P, encoding="utf-8").read()

old_hdr = "| taqtit-tanawi-2 | التوقيت (taqṭīṭ) — 2e secondaire | 22 | local |"
new_hdr = "| taqtit-tanawi-2 | التوقيت (taqṭīṭ) — 2e secondaire | 21 | local |"
assert s.count(old_hdr) == 1, "en-tête introuvable"
s = s.replace(old_hdr, new_hdr)

old_sec = "### taqtit-tanawi-2 — التوقيت (taqṭīṭ) — 2e secondaire (22 restantes : 22 local, 0 bloquee)"
new_sec = "### taqtit-tanawi-2 — التوقيت (taqṭīṭ) — 2e secondaire (21 restantes : 21 local, 0 bloquee)"
assert s.count(old_sec) == 1, "section introuvable"
s = s.replace(old_sec, new_sec)

old_l = ("| taqtit-tanawi-2 | 8 | pdf-mut23h30-507 | Le calcul du degré du soleil et de sa distance à l'équinoxe le plus proche | local | "
         "content/textbooks-src/taqtit-2-thanawi.pdf pp.70-78 | bornes calées sur le فهرس p.219 (R793, mise à jour R792 restée locale)")
new_l = ("| taqtit-tanawi-2 | 8 | pdf-mut23h30-507 | Le calcul du degré du soleil et de sa distance à l'équinoxe le plus proche | prete | "
         "content/textbooks-src/taqtit-2-thanawi.pdf pp.70-78 | livrée R799 (htmlFr 44 812 car, qa-lesson + QA spécifique 54/54 PASS, arithmétique 17/17 OK) ; "
         "bornes calées sur le فهرس p.219 (R793) et CONFIRMÉES à la lecture : bannière الدرس 8 p.70, الإعداد القبلي seul porteur de la fin p.78, الدرس 9 ouvre p.79 "
         "(sondage image) ; matn en PROSE du Ḥall (non versifié) ; source réelle : livre officiel التوقيت من منظومة عمدة أهل الثبت (وزارة الأوقاف, édition 2022, ISBN 978-9920-770-96-5) acquis R792 ; "
         "bornes فهرس المحتويات p.219, offset PDF=imprimé 0 vérifié R792 ; à revalider à l'extraction")
assert s.count(old_l) == 1, "ligne 8 introuvable"
s = s.replace(old_l, new_l)

io.open(P, "w", encoding="utf-8").write(s)
print("matrice : ligne 8 → prete, compteurs 22 → 21")
