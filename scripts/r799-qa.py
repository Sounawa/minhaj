#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R799 — QA structurelle de la leçon 8 pdf-mut23h30-507 (modèle r798-qa.py)."""
import re, sys

H = open("/home/z/my-project/r799/l08-r799.html", encoding="utf-8").read()
checks = []


def ck(name, cond):
    checks.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name)


# squelette
ck("h1 = titleFr", H.startswith("<h1>Le calcul du degré du soleil et de sa distance à l’équinoxe le plus proche</h1>"))
ck("lesson-meta 3 dt", H.count("<dt>") == 3)
ck("badge Leçon 8 / 29", '<p class="lesson-badge">Leçon 8 / 29</p>' in H)
ck("bornes pp.70-78 + sondage", "pages 70 à 78" in H and "الدرس 8" in H and "الإعداد القبلي" in H and "الدرس 9" not in H.replace("الدرس القادم", ""))
ck("annonce leçon 9 (titre)", "استخراج الميل الجزيئي للشمس ومعرفة عرض البلد وصوله" in H)
# objectifs (z01 : أَهْدَاف الدَّرْس, diacrités)
ck("titre أَهْدَاف الدَّرْس", "أَهْدَاف الدَّرْس" in H)
ck("3 objectifs diacrités", "أَنْ أَتْعَرّف عَلى دَرْجَةِ الشّمْس" in H and "أَنْ أَدْرِكَ الخُطُواتِ العَمَلِيّة" in H and "أَنْ أَتْدَرّب عَلى قَاعِدَة" in H)
# tahhîd
ck("tamhîd : أوقاتها réserve", "أو قانتها" in H and "أوقاتها" in H)
ck("tamhîd : dates Rabat", "13 rajab 1443" in H and "15 février 2022" in H and "2 فبراير 2333 فلاحية" in H and "de 311" in H)
# matn prose + réserves
ck("matn : citation intégrale", "إذا علمت الشمس في أي برج هي" in H and "فيكون هو بعد الدرجة" in H)
ck("matn : quatre ثلاثة", H.count("ثلاثة الجدي") >= 2 and "ثلاثة الحمل" in H and "ثلاثة السرطان" in H and "ثلاثة الميزان" in H)
ck("matn : réf حل المقدة réserve", "[حل المقدة عن مقاصد المدة ص: 64]" in H and "حل العقدة عن مقاصد العمدة" in H)
# charh
ck("charh : 4 trimestres", "برج الجدي والدلو والحوت" in H and "برج الحمل والثور والجوزاء" in H and "برج السرطان والأسد والسنبلة" in H and "برج الميزان والعقرب والقوس" in H)
ck("istikhlâs : المقاصمين réserve", "استخلاص المقاصمين" in H and "استخلاص المقاصدين" in H)
# taḥlîl 1
ck("طريقتان + لا خصارها réserve", "المحقّة" in H and "لا خصارها" in H and "لِخِصارِها" in H and "لِاِخْتِصارِها" in H)
ck("وتمكت réserve", "وتمكت" in H and "وتَمُكُث" in H)
ck("الملتقب réserve + الانقلاب", "الملتقب" in H and "الانقلاب" in H and "corroborée par la légende de la figure de la page 75" in H)
ck("تناها/التنقصان réserves", "تناها" in H and "تَناهى" in H and "التنقصان" in H and "التناقص" in H)
ck("réf Khwârizmî ص:127 + réserve", "[مقاطيع العلم لأبي عبد الله محمد الخوارزمي ص: 127]" in H and "مقاطيع العلوم" in H)
ck("vers Zākūr ×2 (tableaux)", "al-ǧaddīi wa-d-dalwi wa-ḥūtin wa-ḥamalin" in H and "thulūra wa-ǧawzā sarṭāna lā tamal" in H and "wa-l-ussadu s-sunbalatu l-mīzān" in H and "yurwāǧā bānū" in H)
ck("bayt ستة الحمل", "wa-nsabu ilā ach-chamāli sattatun ḥamalun" in H and "awwaluhā wa-l-ǧaddīi mā faḍlu" in H and "مَا فَضْلُ" in H)
ck("12 signes comptés (7+5)", "en porte sept" in H and "le second cinq" in H)
ck("figure p72 + réf بلحاج ص32", "د. الاستواء" in H and "23 °26′" in H and "[علوم التوقيت والهندسة الفلكية الكروية لعبد الواحد بلحاج ص: 32]" in H and "الاعتدال الخريفي." in H)
# qâʿida 1 + jadwal
ck("qâʿida 1 : 13 jours + أسه glossé", "13 يوما- وهي ما يتقدم به الشهر الميلادي" in H and "أسه (أي: الأيام الماضية من الشهر الفلاحي قبل دخول الشمس إلى برجه)" in H)
ck("qâʿida 1 : الأسبوع réserve + vers", "الأسبوع الاثني عشر" in H and "الأسماء الاثني عشر" in H and "فُـزُوجَ وَرْحَجَ وَطْبَطْ" in H and "وَيْطَعَ عَلَى الشُّهُور قَسْطُوا" in H)
ck("qâʿida 1 : فد عليه réserve", "فد عليه ثلاثين" in H and "ajoute-lui trente" in H)
ck("qâʿida 1 : clauses finales + تساوى", "درج الدرجة الأدنى برج ذلك الشهر" in H and "درج البرج الذي يلي برج ذلك الشهر" in H and "فالشمس في آخر برجها" in H)
ck("jadwal : titre réserve + 12 mois", "وأسموسها" in H and "وأسماءها" in H and H.count("<td>le mois</td>") == 1)
ck("jadwal : lettres/valeurs", "ز = 7" in H and "و = 6" in H and "ح = 8" in H and "ط = 9" in H and "ي = 10" in H)
ck("jadwal : شتنبر ي=9 réserve", "ي = 9" in H and "la lettre <span dir=\"rtl\" lang=\"ar\">ي</span> d’abjad vaut 10" in H)
ck("jadwal : signes astronomiques", "le Verseau</td>" in H and "les Poissons</td>" in H and "le Capricorne</td>" in H)
# amthila 1 (3 cas)
ck("exemples 1 : 23/10/4 الحوت", "23 fibrayir milādī" in H and "10 − 6 = 4" in H and "برج الحوت" in H)
ck("exemples 1 : 36/23/35/26 الأسد", "5 + 31 = 36" in H and "36 − 13 = 23" in H and "35 − 9 = 26" in H and "برج الأسد" in H)
ck("exemples 1 : 2/32/26 الدلو", "2 + 30 = 32" in H and "32 − 6 = 26" in H and "برج الدلو" in H)
# taḥlîl 2
ck("تعريف + ملاصقة", "ملاصقة" in H and "وهذا رسم توضيحي" in H)
ck("figure p75 + réf بلحاج ص39", "[علوم التوقيت والهندسة الفلكية الكروية لعبد الواحد بلحاج ص: 39]" in H and "الانقلاب الشتوي (و) أو الصيفي (ص)" in H)
ck("carte بَعد : légende 4 lettres", "ش: شمالي، ج: جنوبي، ص: صاعد، هـ: هابط" in H and "الانقلاب الصيفي / السرطان ش هـ / 90" in H and "الانقلاب الشتوي / الجدي ج ص / 90" in H)
ck("carte : 12 secteurs cohérents", "الحمل ش ص 0" in H and "الميزان ج هـ 0" in H and "basculement" in H)
ck("qâʿida 2 : 90°", "تسعين (90°) درجة" in H and "فما قطعت" in H)
# amthila 2 (5 items + table 5 lignes)
ck("exemples 2 : 5 items + الدلجة réserve", "الدلجة" in H and "lexicalement opaque" in H and "a — jour 15 fibrayir" in H and "e — jour 29 uktūbir" in H)
ck("divergence د 2°/25° documentée", "الدلجة 2°" in H and "25° من برج السرطان" in H and "divergence interne de l’imprimé" in H)
ck("tableau 2 : 34/8/69/65/36", "90° − 56° = 34°" in H and "= 69°" in H and "90° − 25° = 65°" in H and "= 36°" in H)
ck("calculs recalculés 2", "26 + 30 = 56, 90 − 56 = 34 ✓" in H and "30 + 30 + 9 = 69 ✓" in H and "30 + 6 = 36 ✓" in H)
# taqwîm / istithmâr
ck("taqwîm : 08 أكتوبر + 28 غشت", "08 uktūbir milādī" in H and "28 ġusht milādī" in H)
ck("istithmâr : يُرافق + أبريل + عرض البلد", "يُرافق التلميذ(ة)" in H and "أبريل" in H and "عرض البلد" in H)
# ateliers
ck("ateliers : تأطير/خطة العمل", "تأطير النشاط" in H and "خطة العمل" in H)
ck("ateliers : réserve بتنتبع", "بتنتبع" in H and "يتتبّع" in H)
ck("ateliers : النشاط المتعلق بإعداد ملف", "النشاط المتعلق بإعداد ملف" in H)
ck("ateliers : troncature réserve", "paraît tronquée à l’impression" in H)
# iʿdâd
ck("iʿdâd : 3 items leçon 9", "الميل" in H and "الميل الجزيئي" in H and "وفوائدها" in H)
# typographie
txt = re.sub(r'<span dir="rtl" lang="ar">.*?</span>', '', H, flags=re.S)
ck("0 arabe hors spans", not re.search(r'[\u0600-\u06FF]', txt))
ck("guillemets appariés", H.count('«') == H.count('»'))
ck("tables : 6 tableaux", H.count('<table') == 6 == H.count('</table>'))
ck("h2 : 9 sections", H.count('<h2>') == 9)

fails = [n for n, ok in checks if not ok]
print(f"\nr799-qa : {len(checks) - len(fails)}/{len(checks)} PASS" + (f" — FAILS: {fails}" if fails else ""))
sys.exit(1 if fails else 0)
