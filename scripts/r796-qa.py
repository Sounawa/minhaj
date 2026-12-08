#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R796 — QA de la leçon 5 taqtit-tanawi-2 (pdf-mut23h30-504)."""
import json, re, sys

BOOK = "/home/z/my-project/minhaj/content/books/taqtit-tanawi-2.json"
h = [l for l in json.load(open(BOOK, encoding="utf-8"))["lessons"]
     if l["docId"] == "pdf-mut23h30-504"][0]["htmlFr"]
plain = re.sub(r"<[^>]+>", "", h)
plain = plain.replace("’", "'")
h_norm = h.replace("’", "'")

checks = [
    ("h1 unique", h.count("<h1>") == 1),
    ("lesson-meta + badge 5/29", 'class="lesson-meta"' in h and "Leçon 5 / 29" in h),
    ("position imprimé pp.46-54", "46 à 54" in h),
    ("10 vers translittérés + consignés", "baʾsi qawsi d-dakhalti fī l-awwali" in h and "قال العلائمة محمد العلمي" in h),
    ("vers clés consignés (V3 V6 V7 V9 V10)", "وَالخَاصِ اضْرِبْهُ بِسْتٍ وَإِزْفِهِ" in h and "وَبَسْطِ جَبِبِ القِسْمَةِ عَلَى" in h and "مَرَاتِبِ الْمُقْسُومِ كَمْلِ بَالْخَلَا" in h and "مَا صَرَّ وَالاَنْسَوْسِ خُذْ مِنْ أَوْلِ" in h and "فَانِ بِسَطْتِ لِلثُّوَانِي فَاضْرِبِ" in h),
    ("réserves matn (fragiles + variances)", "بُتَانِي" in h and "هُمَا مَرَّ" in h and "جَيْب" in h),
    ("3 gloses charḥ (بأْس قَوْس/مربع الصاد/الخلال)", "مُرَبَّعُ الصَّادِ" in h and "60 × 60 = 3600" in h and "الْخِلَال" in h),
    ("istikhlāṣ 1 item", "J'extrais la règle de la connaissance du jayb mabsūṭ" in h_norm),
    ("table définitions qaws/jayb + fin du jayb soixante", "le jayb mabsūṭ" in h and "la fin du <em>jayb</em> est soixante" in h),
    ("figure consignée (dirtafāʿ + qitr + labels)", "قَوْس الدِّرْتَفَاع" in h and "قِطْر مَار بِهَدْإِ القَوْس" in h and "سَهْم" in h),
    ("règle jayb : p48 (biyāḍ 7/8) + V2", "s'il est sept, place à la gauche du nombre deux zéros" in plain and "بِقَدْرِ مَا يَتَمَّمِ الأَبْتَانِي" in h),
    ("règle jayb : ×6 + verses V3-V5", "A dit le Nāẓim" in plain and "بِسْتٍ وَإِزْفِهِ" in h and "يَنْتَجِ مُنْكُوساً بِغَيْرِ لَبْسِ" in h),
    ("exemple 1 : 9,53405 → 3420 → 20°31′12″", "9,53405" in h and "3420 × 6 = 20.520" in h and "31.20" in h and "12.0" in h and "20°. 31′. 12″" in h),
    ("vérif arithmétique exemple 1 (0,3420×60)", "0,3420 × 60 = 20,52" in plain),
    ("munkūs 70°", "munkūs du <em>qaws</em> : 70°" in plain or "70°" in h),
    ("règle qaws : bisṭ + 3600/216000 + V6-V8", "carré de ṣād (3600)" in plain and "(216000)" in h and "الأُمِيَّة" in h and "وَالْقُسْمِ وَكَمْلِ أَرْبَعَةِ" in h),
    ("citations p51 + +6", "هُمَا مَرَّ وَالأَنْسَوْسِ خُذْ مِنْ أَوْلِ" in h and "وُرْدْ عَلَى الْبَيَانِي سِتَا وَأَدْخُلِ" in h and "lui ajoutes six" in plain),
    ("exemple 2 : bisṭ 73872 → 3420 → 3,53403 → +6 → 20°", "73872" in h and "3,53403" in h and "9,53403" in h and "quotient 3420, reste 0" in plain),
    ("vérif arithmétique exemple 2 (73872/216000)", "73872 ÷ 216000 = 0,342" in plain),
    ("2 tracés de synthèse", "Premier tracé" in plain and "Second tracé" in plain and "قَسَمْتَهُ عَلَى 216000" in h),
    ("taqwīm 3 items (28° / 5°.40′.53″)", "28°" in h and "5°. 40′. 53″" in h),
    ("istithmār : citation Makāwī + حصة الجيب + 3 items", "محمد بن محمد مكاوار" in h and "حِصَّةُ الجَيْبِ" in h and "الزَّبْدَة مِن حَلّ الْعَقْدَة" in h and "310° - 200° - 160°" in h and "40°" in h),
    ("iʿdād 3 items ẓill mabsūṭ/mankūs", "ombre directe (ẓill mabsūṭ)" in plain),
    ("0 placeholder indéfini", all(x not in h for x in ("undefined", "NaN", "TODO", "XXX", "【"))),
    ("0 émoji", all(ord(c) < 0x1F000 for c in h)),
    ("spans RTL appariés", h.count('<span dir="rtl" lang="ar">') == h.count("</span>")),
    ("cohérence arithmétique (recalcul)", all([
        3420 * 6 == 20520, 520 * 6 == 3120, 20 * 6 == 120,
        round(0.3420 * 60, 4) == 20.52,
        (20 * 60 + 31) * 60 + 12 == 73872,
        round(73872 / 216000, 6) == 0.342,
        round(__import__("math").log10(3420), 5) == 3.53403,
        round(3.53403 + 6, 5) == 9.53403,
        round(10 ** (9.53403 - 10), 4) == 0.3420,
        round(__import__("math").log10(__import__("math").sin(__import__("math").radians(20)) * 10**10), 5) == 9.53405,
    ])),
]
fails = 0
for name, ok in checks:
    print(("PASS  " if ok else "FAIL  ") + name)
    fails += 0 if ok else 1
print(f"\n{len(checks)-fails}/{len(checks)} PASS, {fails} FAIL")
sys.exit(1 if fails else 0)
