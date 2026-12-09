#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R804 — création de content/books/ulum-hadith-tanawi-3.json : 27 slots depuis la matrice
(docIds pdf-mut23h31-529→555, titres FR matrice, pdfUrl habous)."""
import json, io, re

REPO = "/home/z/my-project/minhaj"
BOOK = "ulum-hadith-tanawi-3"

# titres arabes officiels (livraison IA-4, concordants avec les noms de fichiers du catalogue habous)
TA = {
 1: "الدورات العلمية التكوينية والإدارية والصحية",
 2: "غريب الحديث ومشكله - الجهالة بالراوي",
 3: "رواية سيئ الحفظ",
 4: "أقسام الحديث باعتبار منتهاه",
 5: "أقسام الحديث باعتبار العلو والنزول في الإسناد",
 6: "أقسام الحديث باعتبار تحمله وأدائه",
 7: "الأنشطة والتطبيقات",
 8: "السابق واللاحق - المهمل",
 9: "إنكار الشيخ رواية التلميذ عنه - المسلسل",
 10: "صيغ أداء الحديث (1): السماع والإنباء والعنعنة",
 11: "صيغ أداء الحديث (2): المكاتبة والمناولة",
 12: "صيغ أداء الحديث (3): الوجادة والوصية والإعلام والإجازة",
 13: "الأنشطة والتطبيقات",
 14: "أقسام الحديث باعتبار ضبط أسماء الرواة",
 15: "طبقات الرواة، ومواليدهم، ووفياتهم، وأوطانهم، وأحوالهم",
 16: "الجرح والتعديل",
 17: "معرفة الكنى والأسماء",
 18: "معرفة من اتفقت أسماؤهم",
 19: "الأنشطة والتطبيقات",
 20: "معرفة الأسماء المجردة والمفردة والكنى والألقاب والأنساب",
 21: "آداب الشيخ والطالب",
 22: "شروط التحمل والأداء",
 23: "معرفة صفة كتابة الحديث والرحلة في طلبه وصفة تصنيفه",
 24: "أسباب ورود الحديث",
 25: "الأنشطة والتطبيقات",
 26: "متن نخبة الفكر للحافظ ابن حجر العسقلاني",
 27: "لائحة المصادر والمراجع",
}
TF = {
 1: "Cycles de formation scientifique, administrative et sanitaire",
 2: "Le vocabulaire rare (ġarīb) et obscur du hadith ; l'anonymat du transmetteur",
 3: "La transmission du transmetteur de mémoire faible",
 4: "Les catégories du hadith selon son terme (marfūʿ, mawqūf, maqṭūʿ)",
 5: "Les catégories du hadith selon l'élévation et l'abaissement de la chaîne",
 6: "Les catégories du hadith selon sa réception et sa transmission",
 7: "Activités et applications",
 8: "Le précédent et le subséquent (sābiq/lāḥiq) ; l'omis (muḥmal)",
 9: "Le déni par le maître de la transmission de son étudiant — le musalsal",
 10: "Les formules de transmission du hadith (1) : l'audition (samāʿ), l'information (inbāʾ), la transmission par « ʿan »",
 11: "Les formules de transmission du hadith (2) : la correspondance (mukātaba), la remise (munāwala)",
 12: "Les formules de transmission du hadith (3) : la trouvaille (wijāda), le legs (waṣiyya), l'information (iʿlām), la licence (ijāza)",
 13: "Activités et applications",
 14: "Les catégories du hadith selon l'exactitude des noms des transmetteurs",
 15: "Les générations de transmetteurs : naissances, décès, patries et états",
 16: "La critique des transmetteurs (jarḥ wa-taʿdīl)",
 17: "Les kunya (surnoms) et les noms",
 18: "Les [transmetteurs] aux noms identiques",
 19: "Activités et applications",
 20: "Connaître les noms, surnoms, titres et lignées abstraits et singuliers",
 21: "Les bienséances du maître et de l'étudiant",
 22: "Les conditions de la réception et de la transmission",
 23: "La rédaction du hadith, le voyage en quête [de science] et l'art de le compiler",
 24: "Les circonstances de la formulation du hadith (asbāb wurūd)",
 25: "Activités et applications",
 26: "Le matn Nukhbat al-Fikr du ḥāfiẓ Ibn Ḥajar al-ʿAsqalānī",
 27: "Liste des sources et références",
}

# parse de la matrice : docId, titre, statut, pdfUrl, notes
s = io.open(f"{REPO}/scripts-translate/MATRICE-SOURCES.md", encoding="utf-8").read()
sec = re.search(r"### ulum-hadith-tanawi-3[^\n]*\n\n\|[^\n]*\n\|[^\n]*\n((?:\| ulum-hadith-tanawi-3 \|[^\n]*\n)+)", s).group(1)
rows = []
for ln in sec.strip().splitlines():
    cells = [c.strip() for c in ln.split("|")[1:-1]]
    num, doc, url, note = int(cells[1]), cells[2], cells[5], cells[6]
    rows.append((num, doc, url, note))
assert len(rows) == 27 and rows[0][1] == "pdf-mut23h31-529" and rows[-1][1] == "pdf-mut23h31-555", rows

lessons = []
for num, doc, url, note in rows:
    lessons.append({
        "docId": doc,
        "titleAr": TA[num],
        "titleFr": TF[num],
        "html": "",
        "htmlFr": "",
        "pdfUrl": url,
        "pdfOnly": True,
    })

d = {
    "id": BOOK,
    "subject": "ulum-hadith",
    "level": "tanawi-3",
    "subjectAr": "علوم-الحديث",
    "levelAr": "علوم-الحديث-الثانوي-الثالث",
    "titleAr": "علوم الحديث",
    "titleFr": "Sciences du hadith — 3e secondaire",
    "pdfUrl": None,
    "intro": None,
    "lessons": lessons,
}
io.open(f"{REPO}/content/books/{BOOK}.json", "w", encoding="utf-8").write(
    json.dumps(d, ensure_ascii=False, indent=2) + "\n")
print(f"{BOOK}.json créé : {len(lessons)} leçons (pdf-mut23h31-529 → 555), pdfUrl de la matrice, cas dévié N01 conservé en note")
for num, doc, url, note in rows[:2]:
    print(f"  N{num:02d} {doc} note={note[:60]}")
