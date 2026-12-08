#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R798 — QA structurelle du bloc d'activités pdf-mut23h30-506 (modèle r797-qa.py).

Sondes : squelette (h1, meta, badge), sections h2, tableaux imprimés
(cellules clés), citation (Furqān 45-46, Ibn ʿĀshūr, référence), ateliers,
réserves documentées, arabe hors spans, guillemets appariés.
"""
import re, sys

H = open("/home/z/my-project/r798/l07-r798.html", encoding="utf-8").read()
checks = []


def ck(name, cond):
    checks.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name)


# squelette
ck("h1 = titleFr du registre", H.startswith("<h1>Activités de valorisation et de consolidation des acquis {leçons 1 à 6}</h1>"))
ck("lesson-meta 3 dt", H.count("<dt>") == 3)
ck("badge Leçon 7 / 29", '<p class="lesson-badge">Leçon 7 / 29</p>' in H)
ck("bornes pp.66-69 dans meta", "pages 66 à 69" in H and "الدرس 7" in H and "الإعداد التقبلي" in H)
# sections
for s in ("Les objectifs des activités", "La première activité", "La deuxième activité",
          "La troisième activité", "La préparation (<em>al-iʿdād al-qablī</em>)"):
    ck(f"h2 {s[:40]}", f"<h2>{s}" in H)
ck("5 h2", H.count("<h2>") == 5)
# objectifs
ck("objectifs : 3 items", "أَهْدَاف الأَنْشِطَة" in H and "travail collectif participatif" in H)
ck("réserve وَهَنِيَّةً", "وَهَنِيَّةً" in H and "lection possible" in H)
ck("réserve أُمي / أُميِّز", "أُمي" in H and "أُميِّز" in H)
# activité 1 — citation
ck("intro Ibn ʿĀshūr", "قال الطاهر بن عاشور رحمه الله في معرض تفسيره" in H)
ck("renvoi imprimé القرآن العظيم + réserve", "الْقُرْآنِ الْعَظِيمِ" in H and "aucune ouverture coranique standard" in H)
ck("v45 texte intégral", "مَدَّ الظِّلَّ وَلَوْ لَا شَاءَ لَجَعَلَهُ سَاكِنًا ثُمَّ جَعَلْنَا الشَّمْسَ عَلَيْهِ دَلِيلًا" in H)
ck("v46 texte intégral", "ثُمَّ قَبَضْنَاهُ إِلَيْنَا كَبْفًا يَسِيرًا" in H)
ck("médaillons (45) (46) + [الفرقان: 45 – 46]", "(45)" in H and "(46)" in H and "[الفرقان: 45 – 46]" in H)
ck("référence التحرير والتنوير جز 19 ص: 43", "[التحرير والتنوير جز 19 ص: 43]" in H)
ck("prose : قبضناه glosé", "قَبَضْنَاهُ" in H and "واقع بعد المد" in H)
ck("prose : après le مد", "نعمة معرفة أوقات النهار" in H)
ck("réserves prose (مدار كهم، الأكوان، انفتق، البرودة)",
   "مدار كهم" in H and "الأكوان" in H and "انفتق" in H and "البرد" in H and "التناوب" in H)
# questions
ck("4 questions", "أقرأ النص وأجيب عن الآتي" in H and "القِيَاءِ" in H and "بنو عيهما" in H)
ck("réserve القِيَة", "القِيَة" in H)
ck("figure consignée (ط، هـ، ي)", "طهـ" in H and "ي" in H and "rectangle du <em>jayb</em>" in H)
# activité 2 — tables
ck("consigne أ الجداول اللوغاريتمية", "أدخل إلى الجداول اللوغاريتمية" in H)
ck("t1 colonnes", "القوس" in H and "النسبة الجيبية" in H and "تمام النسبة الجيبية" in H and "النسبة الظلية" in H and "تمام النسبة الظلية" in H)
ck("t1 données imprimées", ">25°<" in H and ">9,51447<" in H and ">9,14714<" in H and ">0,56442<" in H)
ck("t1 : 4 lignes de données", H.count("<tr>") == 14)  # 3 tables : 5 + 2 (étiquettes en 1re colonne) + 7 = 14 tr
ck("t2 données", ">812<" in H and ">4738<" in H and ">0,03<" in H and ">2,47857<" in H and ">1,99564<" in H)
ck("vérifs hors imprimé 301/99", "logarithme décimal de 301 vaut 2,47857" in H and "celui de 99 vaut 1,99564" in H)
ck("consigne ب 3 opérations", "أضرب 715 في 88" in H and "أقسم 0,6 على 0,3" in H and "أحسب جذر العدد 2025" in H)
ck("résultats vérifiés", "62 920" in H and "0,30103" in H and "1,65321" in H)
# activité 3 — ateliers
ck("titre عمل الورشات", "عمل الورشات" in H)
ck("colonnes الاعتماد/التنفيذ", "الاعتماد" in H and "التنفيذ ومراحل الإنجاز" in H)
ck("4 ateliers + valeurs", "28°" in H and "°56′.22″.55" in H and "5°.22′." in H and "32.58′.12″" in H)
ck("signe ص d'interligne documenté", "signe d’interligne" in H and "ص" in H)
ck("outils (plumes…)", "plumes — feuilles — calculatrice — les tables logarithmiques" in H)
ck("convergence istithmār leçon 6 (20°)", "12 ÷ tangente(20°) = 32,9697" in H)
# iʿdād
ck("iʿdād : 2 items leçon 8", "خطوات استخراج درجة الشمس" in H and "قاعدة معرفة بعد درجة الشمس" in H)
ck("annonce leçon 8", "استخراج درجة الشمس وبعدها عن أقرب الاعتدالين" in H)
# typographie
ck("0 arabe hors spans", re.sub(r'<span dir="rtl" lang="ar">.*?</span>', '', H, flags=re.S).count('\u0600') == 0
   and not re.search(r'[\u0600-\u06FF]', re.sub(r'<span dir="rtl" lang="ar">.*?</span>', '', H, flags=re.S)))
ck("guillemets appariés", H.count('«') == H.count('»'))
ck("0 apostrophe droite", "'" not in H.replace("l’", "").replace("’", "") or "'" not in H)
ck("aucune balise non fermée suspecte", H.count('<table') == H.count('</table>') == 3 and H.count('<tr>') == H.count('</tr>'))

fails = [n for n, ok in checks if not ok]
print(f"\nr798-qa : {len(checks) - len(fails)}/{len(checks)} PASS" + (f" — FAILS: {fails}" if fails else ""))
sys.exit(1 if fails else 0)
