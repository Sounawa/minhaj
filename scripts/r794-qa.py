#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R794 — QA de la leçon 3 taqtit-tanawi-2 (pdf-mut23h30-502)."""
import json, re, sys

BOOK = "/home/z/my-project/minhaj/content/books/taqtit-tanawi-2.json"
h = [l for l in json.load(open(BOOK, encoding="utf-8"))["lessons"]
     if l["docId"] == "pdf-mut23h30-502"][0]["htmlFr"]
plain = re.sub(r"<[^>]+>", "", h)

checks = [
    ("h1 unique", h.count("<h1>") == 1),
    ("lesson-meta + badge", 'class="lesson-meta"' in h and "Leçon 3 / 29" in h),
    ("position imprimé pp.26-36", "26 à 36" in h),
    ("bayt du matn consigné", "وَرَاعَ مَا يُذْعَوْنَهُ البَيَانِي" in h),
    ("attribution العلائمة telle qu'imprimée", "العلائمة" in h),
    ("gloses راعِ/البَياني", "اعتبر ولا حفظ" in h and "على يسار كل نسبة" in h),
    ("istikhlāṣ : question du bayt", "De quoi le poète parle-t-il dans le bayt" in plain),
    ("définition quinaire log 34", "1,53148" in h),
    ("trois parties + grades abrogés", "jarrād" in plain and "400 parties" in plain and "abrogée" in plain),
    ("troisième partie = « seconde » du tawqīt", "ils ont considéré la troisième comme seconde" in plain),
    ("structure pages 1-149 / page 21 (950-999)", "finissant à 149" in plain and "(950)" in h and "(999)" in h),
    ("chiffre excédentaire 0-9", "ceux de 0 à 9" in plain),
    ("étoile (*) du 1413 + tables marginales", "(*)" in h and "1413" in plain and "marginales" in plain),
    ("particularités imprimées consignées", "لا تنقدي الثلاثة" in h and "جيتنّا" in h and "يازرها" in h and "نجبر" in h),
    ("règle a : entrée sous (N)", "sous la lettre (N)" in plain),
    ("exemples 310/314", "log 310 = 2,49136" in plain and "2,49693" in h),
    ("règle c : quatre-cinq rangs", "quatre rangs" in plain and "3105 au lieu de 3104" in plain),
    ("exemples 3104/31047", "3,49192" in h and "3,49206" in h),
    ("règle e : recherche inverse", "dès que nous le trouvons" in plain and "sous le chiffre (0)" in plain),
    ("exemples 152 et 1566", "152" in h and "1566" in plain and "1̄,19485" in h),
    ("1566 → 0,1566 (caractéristique négative)", "0,1566" in plain),
    ("partie des arcs : 90°, DEGRE, pp.140-184", "(90°)" in h and "DEGRE" in h and "140" in plain and "184" in plain),
    ("60′ / 60″", "(60′)" in h and "(60″)" in h),
    ("légende Sin/Tang/Ctg/Cos", "Cotangente" in h and "le logarithme ombrique du complément" in plain),
    ("squelette de page 0-44/45-89", "0° à 44°" in plain and "45° à 89°" in plain),
    ("règle arc : haut/bas de table", "au haut de la table si le degré est moindre que la moitié du quart (45°)" in plain),
    ("exemples sin 15°35′ / tan 74°24′", "1̄,42917" in h and "0,55408" in h and "74° 24′" in h),
    ("exemples arcs inverses 23°04′ / 66°50′", "1̄,59307" in h and "23° 04′" in h and "66° 50′" in h and "0,36865" in h),
    ("taqwīm : Cos–Tang, différence, 876 et 49° 50′", "Cos – Tang" in plain and "876" in h and "49° 50′" in h),
    ("taqwīm : table des trois arcs", "15° 30′" in h and "29° 49′" in h and "60° 10′" in h and "1̄,42690" in h and "0,24148" in h),
    ("cohérence interne notée", "compense exactement l'ombre" in plain.replace("’", "'")),
    ("istithmār : tableau à compléter", "206" in h and "3,40535" in h and "1̄,77112" in h and "27467" in h and "36° 20′" in h),
    ("iʿdād : 3 items baīnī", "la fonction du nombre baīnī et sa nature" in plain),
    ("0 placeholder indéfini", all(x not in h for x in ("undefined", "NaN", "TODO", "XXX", "【"))),
    ("0 émoji", all(ord(c) < 0x1F000 for c in h)),
    ("spans RTL appariés", h.count('<span dir="rtl" lang="ar">') == h.count("</span>")),
]
fails = 0
for name, ok in checks:
    print(("PASS  " if ok else "FAIL  ") + name)
    fails += 0 if ok else 1
print(f"\n{len(checks)-fails}/{len(checks)} PASS, {fails} FAIL")
sys.exit(1 if fails else 0)
