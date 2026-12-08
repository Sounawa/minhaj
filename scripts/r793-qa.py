#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R793 — QA de la leçon 2 taqtit-tanawi-2 (pdf-mut23h30-501) + re-contrôle de la leçon 1 corrigée."""
import json
import re
import sys

HOME = "/home/z/my-project/minhaj"
BOOK = f"{HOME}/content/books/taqtit-tanawi-2.json"
les = {l["docId"]: l for l in json.load(open(BOOK, encoding="utf-8"))["lessons"]}
h = les["pdf-mut23h30-501"]["htmlFr"]
h1 = les["pdf-mut23h30-500"]["htmlFr"]
plain = re.sub(r"<[^>]+>", "", h)  # texte épuré des balises (contrôles de matière)

checks = [
    ("h1 unique", h.count("<h1>") == 1),
    ("lesson-meta", 'class="lesson-meta"' in h),
    ("badge Leçon 2 / 29", "Leçon 2 / 29" in h),
    ("position imprimé pp.19-25", "19 à 25" in h),
    ("réserve الأنساب/الجداول signalée", "sans restauration" in h),
    ("matn-table ×9 (bayt + 3 ex. tajdhīr + 4 ex. + taqwīm)", h.count('class="matn-table"') == 9),
    ("bayt du matn consigné", "الجَذْرُ تَنْصِيفٌ" in h and "طَرْحَ مَقْسُومِ عَلَيْهِ" in h),
    ("attribution العلائمة telle qu'imprimée", "العلائمة" in h),
    ("gloses charḥ (الجذر + النسبة)", "ضُرِبَ بمِثْلِهِ" in h and "النِّسْبَةُ اللوغاريتمِيَّةْ" in h),
    ("réserve للنسبة/للتسعة consignée", "graphie ambiguë" in plain and "de neuf" in plain),
    ("istikhlāṣ 2 items", "J’extrais la définition du tajdhīr" in plain),
    ("règle tajdhīr : paires jusqu'à 3 rangs", "3̄,40824" in h and "0,00256" in h),
    ("règle : caractéristique paire/impaire", "impaire, tu lui ajoutes une unité négative" in plain),
    ("« فكم تقسم » consigné tel qu'imprimé", "فكم تقسم" in h and "tu la divises" in plain),
    ("convention de la barre expliquée", "barre suscrite" in plain),
    ("exemple a : √256 en 4 étapes", "2,40824 ÷ 2 = 1,20412" in h and "256 est" in plain),
    ("exemple b : √0,0834 en 6 étapes", "2̄,92117 ÷ 2 = 1̄,46058" in h and "0,2888" in h),
    ("exemple c : √sin 30° avec pose", "1̄,84948" in h and "retenues" in plain and "0,7071" in h),
    ("vérification moderne sin 30°", "sin 30° vaut 0,5" in plain),
    ("règle multiplication : bayt cité", "وَجَمْعُ بِنِسْبَتِيهِ *** ضَرْبٌ" in h),
    ("exemple 5×45", "0,69897 + 1,65321" in h and "225" in h),
    ("exemple sinus × inclinaison max", "9,59954" in h and "19,29851" in h and "11° 28′" in h),
    ("نصف الوتر adjudiqué (2 instances)", h.count("نصف الوتر") == 2),
    ("règle division : bayt cité", "وَقَسْمٌ طَرْحَ مَقْسُومِ عَلَيْهِ" in h),
    ("exemple 600÷15", "2,77815 − 1,17609 = 1,60206" in h and "40" in h),
    ("exemple Fès : التصام conservé", "التَّصَام" in h and "jiba at-tamām" in plain),
    ("exemple Fès : 17° 59′", "19,40778 − 9,91823 = 9,48955" in h and "17° 59′" in h),
    ("note de vérification Fès", "0,8289" in plain and "0,3086" in plain),
    ("taqwīm : table 4 colonnes", "2̄,30103" in h and "4,79879" in h and "1̄,77815" in h),
    ("taqwīm : 3 exercices", "racine du nombre 225" in plain and "715 par 88" in plain and "0,6 par 30" in plain),
    ("istithmār al-Khwārizmī cité", "al-Khwārizmī" in plain and "jibr" in plain.lower() or "al-jabr wal-muqābala" in plain),
    ("source Mukhtaṣar p. 16-18", "p. 16-18" in plain),
    ("exercice de résolution", "Je résous l’équation que le texte renferme" in plain),
    ("iʿdād qablī : 3 items + الخُماسي", "logarithme quinaire" in plain and "الخُماسي" in h),
    ("matn du cours qui vient", "matn du cours qui vient" in plain),
    ("0 placeholder indéfini", all(x not in h for x in ("undefined", "NaN", "TODO", "XXX", "【"))),
    ("0 émoji", all(ord(c) < 0x1F000 or c in "ﷺ" for c in h)),
    ("spans RTL appariés", h.count('<span dir="rtl" lang="ar">') == h.count("</span>")),
    ("leçon 1 corrigée : 0 arabe nu hors span", re.sub(r'<span dir="rtl" lang="ar">[^<]*</span>', "", h1).count("فهرس") == 0
     and re.search(r"فهرس|التوقيت", re.sub(r'<span dir="rtl" lang="ar">[^<]*</span>', "", h1)) is None),
]
fails = 0
for name, ok in checks:
    print(("PASS  " if ok else "FAIL  ") + name)
    fails += 0 if ok else 1
print(f"\n{len(checks)-fails}/{len(checks)} PASS, {fails} FAIL")
sys.exit(1 if fails else 0)
