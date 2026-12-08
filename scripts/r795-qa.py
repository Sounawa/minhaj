#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R795 — QA de la leçon 4 taqtit-tanawi-2 (pdf-mut23h30-503)."""
import json, re, sys

BOOK = "/home/z/my-project/minhaj/content/books/taqtit-tanawi-2.json"
h = [l for l in json.load(open(BOOK, encoding="utf-8"))["lessons"]
     if l["docId"] == "pdf-mut23h30-503"][0]["htmlFr"]
plain = re.sub(r"<[^>]+>", "", h)
plain = plain.replace("’", "'")
h_norm = h.replace("’", "'")

checks = [
    ("h1 unique", h.count("<h1>") == 1),
    ("lesson-meta + badge 4/29", 'class="lesson-meta"' in h and "Leçon 4 / 29" in h),
    ("position imprimé pp.37-45", "37 à 45" in h),
    ("4 vers du matn translittérés + consignés", "wa-rāʿa mā yadhghūnahu l-bayānī" in h and "فِي الجِزْءِ الأَوَّلِ كَذَا فِي الثَّانِي" in h),
    ("vers 2/3/4 consignés", "فَاهْمِدْ" in h and "أَوْ جَانِبِ الحَطِّ وَيُسَمَّى السَّالِبَا" in h and "تَقَامُهُ لَدَى التَّصْرِيفِ" in h),
    ("variantes p37/p27 consignées", "يَذْغُونَهُ" in h and "يُذْعَوْنَهُ" in h),
    ("glosses دَلْ/ارسم تَمَامَه", "من جهة الرفع أو الحط" in h and "ارسم تَمَامَه" in h),
    ("istikhlāṣ 2 items", "la notion du nombre baīnī" in h_norm and "règle du traitement dans le nombre baīnī" in h_norm),
    ("définition baīnī", "placé à la gauche des tables logarithmiques" in plain),
    ("3 noms (bayānī/mumayyiz/dāll)", "al-bayānī" in h and "al-mumayyiz" in h and "ad-dāll" in h),
    ("مراعة : positif/négatif par les vers", "فِي جِهَةِ الرَّفْعِ وَيُدْعَى مُوجِبًا" in h and "أَوْ جَانِبِ الحَطِّ وَيُسَمَّى السَّالِبَا" in h),
    ("logarithme de l'unité = zéro", "logarithme de l'unité est le zéro" in plain or "l'unité est le zéro" in plain),
    ("mécanisme des fractions (inversion)", "inversé la soustraction dans les deux nombres baīnī" in plain and "le baīnī seul négatif" in plain),
    ("signe (-) au-dessus", "signe de la négativité, qui est (-)" in plain),
    ("table entiers 1-1000 (0,47712 → 3,47712)", "0,47712" in h and "3,47712" in h and "9999" in h),
    ("table fractions (1̄,53148 → 4̄,90309)", "1̄,53148" in h and "2̄,95424" in h and "3̄,97772" in h and "4̄,90309" in h),
    ("2ᵉ partie : 4 lignes + rayon 10^10", "les quatre lignes planes" in plain and "10000000000" in h and "dix mille millions" in plain),
    ("conversion +10 (onze/neuf)", "au-dessus de un positif on place onze" in plain),
    ("2ᵉ partie log(r)=10", "le logarithme du rayon devint dix" in plain),
    ("multiplication : règle + 2 exemples", "se change en addition des logarithmes" in plain and "3,34143" in h and "2̄,49136" in h and "1,83279" in h and "3̄,49136" in h and "2,46982" in h and "1̄,96118" in h),
    ("division : règle 2 cas + 4 exemples", "La division se change en soustraction" in plain and "4,44228" in h and "1̄,30103" in h and "2̄,30103" in h and "3̄,30103" in h),
    ("racine : règle + exemple 45°30′", "se change en bipartition" in plain and "2̄,85324" in h and "1̄,92662" in h and "0,8445" in h and "45° 30′" in h),
    ("وصلبه عشرة consigné tel quel", "وقلبه عشرة" in h),
    ("tableau synthèse + note Idrīs al-ʿIlmī", "la multiplication = l'addition" in plain and "la division = la soustraction" in plain and "la racine = la bipartition" in plain and "إدريس العلمي ص: 17 بتصرف" in h),
    ("taqwīm 3 items + tableau 4 lignes", "éclaircis le sens du nombre baīnī" in plain and "171" in h and "23300" in h and "0,00657" in h and "81757" in h),
    ("istithmār 3 opérations", "3̄,49136 avec 2,46982" in plain and "1,07918 de 1̄,55315" in plain and "1̄,48896 par 2" in plain),
    ("iʿdād 3 items mabsūṭ/mankūs", "mabsūṭ) et inversé (mankūs)" in plain),
    ("0 placeholder indéfini", all(x not in h for x in ("undefined", "NaN", "TODO", "XXX", "【"))),
    ("0 émoji", all(ord(c) < 0x1F000 for c in h)),
    ("spans RTL appariés", h.count('<span dir="rtl" lang="ar">') == h.count("</span>")),
    ("cohérence arithmétique des exemples (recalcul)", all([
        round(2195 * 0.031, 6) == 68.045,
        round(0.0031 * 295, 6) == 0.9145,
        round(676 / 3380, 10) == 0.2,
        int(0.1329 / 0.0000048) == 27687,
        round(0.6 / 30, 10) == 0.02,
        round(0.06 / 30, 10) == 0.002,
        round(10 ** (0.92662 - 1), 4) == 0.8445,
    ])),
]
fails = 0
for name, ok in checks:
    print(("PASS  " if ok else "FAIL  ") + name)
    fails += 0 if ok else 1
print(f"\n{len(checks)-fails}/{len(checks)} PASS, {fails} FAIL")
sys.exit(1 if fails else 0)
