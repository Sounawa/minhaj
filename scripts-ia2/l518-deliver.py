#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Z2-82 — livraison leçon 19 taqtit-tanawi-2 (pdf-mut23h30-518, faǧr pp.155-163)."""
import json

REPO = "/home/z/my-project/minhaj"
DOC = "pdf-mut23h30-518"
FR = open("/home/z/my-project/scripts/l518-fr.html", encoding="utf-8").read().strip()

# 1) JSON de contenu
p = f"{REPO}/content/books/taqtit-tanawi-2.json"
d = json.load(open(p, encoding="utf-8"))
L = d["lessons"][18]
assert L["docId"] == DOC, f"docId inattendu: {L['docId']}"
if (L.get("htmlFr") or "").strip():
    print("htmlFr déjà présent (brouillon de cette session) — remplacement")
    assert "تسع" in FR, "garde-fou"
L["htmlFr"] = FR
# correction typographique du titre (apostrophe droite -> U+2019)
L["titleFr"] = L["titleFr"].replace("l'aube", "l’aube")
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("JSON ok — htmlFr:", len(FR), "car | titleFr:", L["titleFr"])

# 2) registre racine : réparation (513, 516, 517 jamais ajoutés) + 518
p2 = f"{REPO}/scripts-translate/savant-registry.json"
r2 = json.load(open(p2, encoding="utf-8"))
added = []
for doc in ("pdf-mut23h30-513", "pdf-mut23h30-516", "pdf-mut23h30-517", DOC):
    if doc not in r2["hand"]:
        r2["hand"].append(doc)
        added.append(doc)
json.dump(r2, open(p2, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("racine hand:", len(r2["hand"]), "ajouts:", added)

# 3) registre IA-2 : réparation (513, 516) + 518
p3 = f"{REPO}/scripts-ia2/savant-registry-ia2.json"
r3 = json.load(open(p3, encoding="utf-8"))
added2 = []
for doc in ("pdf-mut23h30-513", "pdf-mut23h30-516", DOC):
    key = f"taqtit-tanawi-2/{doc}"
    if key not in r3["hand"]:
        r3["hand"].append(key)
        added2.append(doc)
json.dump(r3, open(p3, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("ia2 hand:", len(r3["hand"]), "ajouts:", added2)

# 4) matrice : ligne 19 -> prete + compteur 11 -> 10
mp = f"{REPO}/scripts-translate/MATRICE-SOURCES.md"
t = open(mp, encoding="utf-8").read()
old_hdr = "taqtit-tanawi-2 — التوقيت (taqṭīṭ) — 2e secondaire (11 restantes : 11 local, 0 bloquee) — compteur R844 (IA-2 relais : 517 livré)"
old_row = None
for line in t.splitlines():
    if line.startswith("| taqtit-tanawi-2 | 19 | pdf-mut23h30-518 |"):
        old_row = line
        break
assert old_row, "ligne 19 introuvable"
new_row = ("| taqtit-tanawi-2 | 19 | pdf-mut23h30-518 | Le calcul de la part de l'aube (faǧr) "
 "| prete | content/textbooks-src/taqtit-2-thanawi.pdf pp.155-163 | livrée Z2-82 relais (mandat utilisateur "
 "« va l aider elle est trop lente » ; htmlFr "
 f"{len(FR)} car, qa-lesson PASS officiel) ; "
 "pipeline : pages 155-163 déjà transcrites VLM par la session R844 (pg/p155-163.json) + lectures natives "
 "400-1200 dpi (14 crops) + 16 contrôles arithmétiques SANS DIVERGENCE (46°.52′+109°=155°.52′ ; ÷2=77°.56′ ; "
 "−46°.52′=31°.04′ ; 9,99030+9,71268=19,70298 ; −9,90747=9,79551 ; ÷2=9,89775 → 52°.12′ ; ×2=104°.24′ ; "
 "180°−104°.24′=75°.36′ ; ÷15=5س02′24″ ; +41′24″=5س43′48″ ; تقويم 120°.33′→59°.27′→3س57′48″) ; "
 "arbitrages : beyts du matn complets (p.155) arbitrés sur le beyt 600 dpi de la leçon 18 ; فصل الدائر "
 "(أهداف) consigné tel qu'imprimé (lection فضل الدائر) ; النَّظْم (استخلاص) contre النَّظَام du VLM ; "
 "[الزيادة من حل العقدة لمحمد مكرار ص:31] tel qu'imprimé (conforme leçon 9) ; تسعَ عشَرَةَ درجة (leçon naturelle) "
 "contre passe OCR عَشَرَةَ (10° improbable) ; اللَيْث بن سَعْد contre OCR اللبث ; وعليًا contre وغيلًا ; "
 "لا خلاف contre لخلاف ; مراطهن consigné (le Ṣaḥīḥ porte مراطهن) ; بابت consigné (lection بات) ; "
 "بالليلة 1200 dpi (yāʾ médial pointé au-dessus, graphie maghrébine de l'imprimé) ; فَانْجُ (impératif du matn) "
 "contre OCR فأنجَ ; بقيَ contre بيَق ; citations «وَاِنْجُ مَا سَبَقْ» et «وَاِطْرَحْ بِقَيْفٍ...» arbitrées sur le matn ; "
 "beyt cité de segments pointés dans la règle consigné (اِجْعَلْ تَمَامَ الاِرْتِفَاعِ . . . . *** . . . . وَقُطْ فِي الْفَجْرِ . . . . . . .) ; "
 "[الْبَقَرَة:186] tel qu'imprimé (numérotation reçue : 187) ; حذّاق contre OCR حدائق ; أحيانا contre أحبانا ; "
 "اخترتَه/النشاط contre كافأت/الشاط ; مهات tel qu'imprimé (lecture pixel incertaine) ; معتبرة contre معتزرة ; "
 "للفجر contre للأجر ×2 ; الإعداد القبلي استثمار contre استمعار ; bannière الخطّ الأبيض من الخطّ الأسود p.160 consignée ; "
 "titleFr apostrophe droite corrigée (l’aube) ; compteur 11 → 10 restantes (519-528)")
t = t.replace(old_row, new_row) if old_row else t
new_hdr = "taqtit-tanawi-2 — التوقيت (taqṭīṭ) — 2e secondaire (10 restantes : 10 local, 0 bloquee) — compteur Z2-82 (IA-2 relais : 518 livré)"
if old_hdr in t:
    t = t.replace(old_hdr, new_hdr)
else:
    assert new_hdr in t, "en-tête compteur introuvable (ni ancien ni nouveau)"
open(mp, "w", encoding="utf-8").write(t)
print("matrice ok — compteur 10 restantes")
