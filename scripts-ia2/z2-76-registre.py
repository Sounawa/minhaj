#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Z2-76 — registres + matrice pour la leçon 12 taqtit-tanawi-2."""
import json

REPO = "/home/z/my-project/repo-minhaj"
DOC = "pdf-mut23h30-511"

# 1) registre racine (scripts-translate/savant-registry.json) : += 510 (réparation Z2-75) + 511
p = f"{REPO}/scripts-translate/savant-registry.json"
d = json.load(open(p, encoding="utf-8"))
for doc in ("pdf-mut23h30-510", DOC):
    if doc not in d["hand"]:
        d["hand"].append(doc)
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("racine hand:", len(d["hand"]))

# 2) registre IA-2 (scripts-ia2/savant-registry-ia2.json) : += taqtit-tanawi-2/pdf-mut23h30-511
p2 = f"{REPO}/scripts-ia2/savant-registry-ia2.json"
d2 = json.load(open(p2, encoding="utf-8"))
key = f"taqtit-tanawi-2/{DOC}"
if key not in d2["hand"]:
    d2["hand"].append(key)
json.dump(d2, open(p2, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("ia2 hand:", len(d2["hand"]))

# 3) matrice (scripts-translate/MATRICE-SOURCES.md)
mp = f"{REPO}/scripts-translate/MATRICE-SOURCES.md"
t = open(mp, encoding="utf-8").read()
old_row = None
for line in t.splitlines():
    if line.startswith("| taqtit-tanawi-2 | 12 | pdf-mut23h30-511 |"):
        old_row = line
        break
assert old_row, "ligne 12 introuvable dans la matrice"
new_row = ("| taqtit-tanawi-2 | 12 | pdf-mut23h30-511 | Le calcul des parts du coucher (maġrib) et du lever (šurūq) "
 "| prete | content/textbooks-src/taqtit-2-thanawi.pdf pp.106-116 | livrée Z2-76 relais (htmlFr 59 590 car après auto-fix, "
 "qa-lesson PASS officiel : 52 guillemets appariés, 17 types de balises appariés, 0 arabe hors spans ; "
 "arithmétique recalculée SANS DIVERGENCE : 90±8°.51′ → 81°.09′/98°.51′ ; 98°.51′→6س35′24″−08′→6س27′24″ ; "
 "81°.09′→5س24′36″+10′→5س34′36″ ; 6°.51′→00س27′24″+14′→00س41′24″ ; غرينتش 7س08′48″ وجبرا 7س09′ / 6س16′ ; "
 "تقويم 110°.05′→7س20′20″) ; bornes CONFIRMÉES au sondage : bannière الدرس 12 p.106, الإعداد القبلي p.116 seul porteur "
 "de la fin, أنشطة {8-12} + الدرس 13 ouvrent p.117 ; matn en PROSE cité [مرقاة الحساب في عمل التوقيت بالأنساب محمد العلمي ص: ٥] ; "
 "tableau EoT (جدول دقائق تعديل الزمن معادلة الوقت) 31×12 consigné ligne à ligne, 4 lectures concordantes, convention vérifiée = −équation du temps standard sur les 12 mois ; "
 "arbitrages consignés : bannière محتوى (coquille, فهرس/portail حصتي), موافقة, يجتمع (réserve يجمع), ضوعفت (waw au pixel, réserve ضعفت), "
 "وقتها/وقتهما, فهي المدة (pixel contre فهو الزمان du VLM), بتصويرهما, البد tel qu'imprimé, بالضبط (réserve بالنبط pixel), المحول (contre المصول), "
 "وإين tel qu'imprimé, ق×12 ligne الأيام consignée, فبراير 29 = +13 (2 zooms contre 1 lecture pleine), يونيو 25-26 = +2 ; "
 "règles p.110 tranchées au pixel : غروب (droite, نصف قوس النهار +10′) / شروق (gauche, نصف قوس الليل −08′) corroborées par l'exemple p.111 ; "
 "source réelle : livre officiel التوقيت من منظومة عمدة أهل الثبت (وزارة الأوقاف, édition 2022, ISBN 978-9920-770-96-5) acquis R792 ; "
 "bornes فهرس المحتويات p.219, offset PDF=imprimé 0 vérifié R792 ; à revalider à l'extraction")
t = t.replace(old_row, new_row)
t = t.replace("### taqtit-tanawi-2 — التوقيت (taqṭīṭ) — 2e secondaire (18 restantes : 18 local, 0 bloquee)",
              "### taqtit-tanawi-2 — التوقيت (taqṭīṭ) — 2e secondaire (17 restantes : 17 local, 0 bloquee)")
t = t.replace("| taqtit-tanawi-2 | التوقيت (taqṭīṭ) — 2e secondaire | 19 | local |",
              "| taqtit-tanawi-2 | التوقيت (taqṭīṭ) — 2e secondaire | 17 | local |")
open(mp, "w", encoding="utf-8").write(t)
print("matrice OK (ligne 12 → prete ; en-têtes 17 restantes ; tableau de tête 19 → 17)")

# contrôle: compteur JSON
book = json.load(open(f"{REPO}/content/books/taqtit-tanawi-2.json", encoding="utf-8"))
n = sum(1 for L in book["lessons"] if not (L.get("htmlFr") or "").strip())
print("leçons sans texte restantes:", n)
