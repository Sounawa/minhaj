#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R807 — extension de sira-3es.json : 19 entrées L09-L24 + تراجم + مصادر + غلاف.
DocIds 31901-31919 (plage IA-4, validée coordinateur : unique dans le repo, espace
numérique cohérent). Titres L18/L19 composés (l'IA-4 a fusionné le contenu khutba
sous L17 et perdu L19) — marqués dans les notes leçon."""
import json, io, sys

PATH = "content/books/sira-3es.json"
NEW = [
    ("31901", "فتح مكة: قيم ومقاصد", "La conquête de La Mecque : valeurs et desseins"),
    ("31902", "تأمين محيط مكة", "La sécurisation des abords de La Mecque (Ḥunayn et Ṭāʾif)"),
    ("31903", "أنشطة لتعزيز التعلمات ودعمها (الدرسان 9 و 10)", "Activités de renforcement et de consolidation (leçons 9-10)"),
    ("31904", "ورشات داعمة استعدادا للامتحان الموحد على صعيد المؤسسة", "Ateliers d'accompagnement en préparation à l'examen unifié (établissement)"),
    ("31905", "غزوة تبوك: دروس في البذل والتنافس في الخير", "L'expédition de Tabūk : leçons du don et de l'émulation dans le bien"),
    ("31906", "عثمان بن عفان رضي الله عنه: فضائل ومناقب", "ʿUthmān b. ʿAffān (que Dieu l'agrée) : mérites et vertus"),
    ("31907", "مسجد الضرار ورسالة المسجد في الإسلام", "La mosquée al-Ḍirār et le message de la mosquée dans l'islam"),
    ("31908", "أنشطة لتعزيز التعلمات ودعمها (من الدرس 13 إلى 15)", "Activités de renforcement et de consolidation (leçons 13-15)"),
    ("31909", "توبة كعب بن مالك: دروس وعبر", "Le repentir de Kaʿb b. Mālik : leçons et enseignements"),
    ("31910", "حجة الوداع والخطبة الوداعية", "Le pèlerinage d'adieu et le sermon d'adieu"),
    ("31911", "بعوث الرسول ﷺ إلى الملوك والمنادي", "Les délégations du Prophète aux rois et les missionnaires"),
    ("31912", "أنشطة لتعزيز التعلمات ودعمها (من الدرس 17 إلى 19)", "Activités de renforcement et de consolidation (leçons 17-19)"),
    ("31913", "وفاة النبي صلى الله عليه وسلم ووصاياه", "Le décès du Prophète ﷺ et ses recommandations"),
    ("31914", "جمال خلقة النبي صلى الله عليه وسلم وكمال خلقه", "La beauté de la constitution prophétique et la perfection de son caractère"),
    ("31915", "أنشطة لتعزيز التعلمات ودعمها (الدرسان 21 و 22)", "Activités de renforcement et de consolidation (leçons 21-22)"),
    ("31916", "ورشات داعمة استعدادا للامتحان الموحد على الصعيد الوطني", "Ateliers d'accompagnement en préparation à l'examen unifié (national)"),
    ("31917", "تراجم الأعلام", "Notices biographiques des figures de la matière"),
    ("31918", "لائحة المصادر والمراجع", "Liste des sources et références"),
    ("31919", "غلاف الكتاب", "Couverture du livre"),
]

d = json.load(io.open(PATH, encoding="utf-8"))
have = {x["docId"] for x in d["lessons"]}
added = 0
for doc, tar, tfr in NEW:
    if doc in have:
        print(f"SKIP {doc} présent"); continue
    d["lessons"].append({"docId": doc, "titleAr": tar, "titleFr": tfr, "html": "", "htmlFr": ""})
    added += 1
io.open(PATH, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
print(f"sira-3es : +{added} entrées → {len(d['lessons'])} leçons")
