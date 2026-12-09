#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R803 — fikr-islami-tanawi-2, fusion B : la partie 3 IA-4 (155-160) remplace/enrichit les
rédactions IA-1 de R802 (mapping IA-4 décalé de 1 : ses L13-L18 = docIds 155-160)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import lesson, bq

BOOK = "fikr-islami-tanawi-2"
L = []

L.append(lesson(BOOK, "pdf-mut23h2r-155",
    "Elle présente ʿAbd ar-Raḥmān Ibn Ḫaldūn, dernier des Grands du manuel.",
    "Leçon 14",
    "عبد الرحمن بن خلدون (ت 808هـ):\n" + bq([
        "ولد بتونس ومات بالقاهرة. من مؤلفاته: المقدمة — المنهج لضبط ما استصحبه الأخبار — وكتاب العبر في التاريخ. أسس علم العمران البشري والاجتماع الإنساني: مسار الدول من النشأة إلى الانحطاط، ومقام العصبية، والانتقال من البداوة إلى الحضارة. وبه ذلك تجاوز الكلام إلى فلسفة التاريخ، فأصبحت الفلسفة الإسلامية نقداً اجتماعياً — وقد أغلق الكتاب على علوم الإنسان."]),
    [("La figure et les contributions",
      "ʿAbd ar-Raḥmān Ibn Ḫaldūn (m. 808 H / 1406), né à Tunis, mort au Caire : le fondateur de la sociologie de la civilisation. Contributions : al-Muqaddima — la méthode pour juger ce qui est recevable dans les récits — et Kitāb al-ʿibar (l'histoire universelle). Doctrine clé : l'examen des dynamiques de civilisation (al-ʿumrān al-basharī) par des lois lisibles — le chemin des dynasties de la naissance à la décadence, le rôle de la cohésion (ʿaṣabiyya), le passage du nomadisme à la vie sédentaire."),
     ("La doctrine de lecture",
      "Ce faisant il franchit le kalām vers une philosophie de l'histoire. Dernier des « Grands » du manuel : avec lui la philosophie islamique cesse d'être parfaitement péripatéticienne et devient critique sociale — le manuel se ferme ainsi sur les sciences de l'homme.")],
    ["Ibn Ḫaldūn (m. 1406) : al-Muqaddima et Kitāb al-ʿibar — fondateur de la science de la civilisation.",
     "Lois lisibles : dynasties de la naissance à la décadence, ʿaṣabiyya, passage nomade/sédentaire.",
     "Avec lui, la philosophie islamique devient critique sociale — le livre se ferme sur les sciences de l'homme."]))
L.append(lesson(BOOK, "pdf-mut23h2r-156",
    "Séance d'activités de consolidation des leçons 1 à 14 (le champ, les écoles, les figures).",
    "Leçon 15",
    "أنشطة تستثمر دروس القوس الأول: المفهوم والخصائص، والأصول، والنشأة، والمدارس، والأصالة والامتداد، والعلاقة بين الحكمة والشريعة، والشخصيات الست.\n"
    "ومن الأنشطة المقترحة في هذه الحصة:\n" + bq([
        "- إسناد العقائد إلى أصحابها (كندي، فارابي، ابن سينا، غزالي، ابن رشد، ابن خلدون).",
        "- الترتيب الزمني للأعلام وتحديد مرحلة كل واحد منهم في النشأة والتطور.",
        "- مقارنة الغزالي وابن رشد في قضية الحكمة والشريعة وترتيب مواقفهما.",
        "- تعريف الفلسفة الإسلامية وذكر خصائصها مع التمثيل، وترتيب المدارس الثلاث بعناوينها."]),
    [("La place de la séance",
      "Séance d'activités : révision des leçons 01-12 (notion et caractéristiques, sources, naissance, écoles, originalité et prolongements, relation ḥikma-sharīʿa) et des six figures : al-Kindī, al-Fārābī, Ibn Sīnā, al-Ġazālī, Ibn Rušd, Ibn Ḫaldūn. Pas de matière nouvelle : identification des doctrines aux auteurs, classement chronologique, comparaison des doctrines."),
     ("Exemples d'activités proposées",
      "Quatre familles d'exercices : rattacher chaque doctrine à son auteur ; ordonner les figures dans la chronologie de la naissance et du développement et situer chacun dans sa phase ; comparer al-Ġazālī et Ibn Rušd sur la question de la sagesse et de la Loi et classer leurs positions ; définir la philosophie islamique avec ses caractéristiques et des exemples, et ordonner les trois écoles avec leurs titres. Les énoncés exacts du fascicule officiel restent indisponibles — la séance est composée de travail.")],
    ["La séance réclasse : doctrines→auteurs, chronologie des figures, comparaison al-Ġazālī/Ibn Rušd.",
     "Aucune matière nouvelle — identification, classement, comparaison.",
     "Les énoncés officiels du fascicule restent à recopier (indisponible)."],
    "les exercices exacts du fascicule habous sont indisponibles (portail hors service) — la séance est composée à partir des chapitres du cours, à remplacer par les énoncés officiels."))
L.append(lesson(BOOK, "pdf-mut23h2r-157",
    "Elle définit la théorie de la connaissance dans la philosophie islamique : notion et objets.",
    "Leçon 16",
    "نظرية المعرفة في الفلسفة الإسلامية — مفهومها وموضوعاتها:\n" + bq([
        "أسئلتها الأم: ما العلم؟ وما طبيعة المعرفة — حسية أو عقلية؟ وكيف تتحقق في النفس؟ وأين تقع قدرة العقل البشري وحدوده؟ فورثت الفلسفة الإسلامية التصميم الأرسطي (انتزاع الصور) ثم أعدت بناءه بنظرية العقول المنزلة: فالمعرفة تلقى بالاستقبال من العقل الفاعل، لا بالانتزاع المحض."]),
    [("Les questions-mères",
      "La théorie de la connaissance (épistémologie) — volet notion et objets. Ses questions : qu'est-ce que le savoir ; de quelle nature est la connaissance — sensible ou intelligible ; comment se produit-elle dans l'âme ; où se placent la capacité et les limites de l'intellect humain."),
     ("L'héritage restructuré",
      "Les philosophes islamiques ont hérité du schéma aristotélicien (abstraction des formes) puis l'ont restructuré par la théorie des intelligences séparées : la connaissance arrive par réception depuis l'Intellect agent plutôt que par pure abstraction. Doctrine de lecture : c'est la question-mère du livre — l'école priorise ensuite la question des sources et des limites (leçon suivante) ; le champ du discours se cherche dans al-Shifāʾ (le livre de l'âme) et les Taʿlīqāt d'Ibn Sīnā.")],
    ["Questions-mères : nature du savoir, sensible/intelligible, formation dans l'âme, capacité et limites de l'intellect.",
     "Schéma aristotélicien (abstraction des formes) restructuré : réception depuis l'Intellect agent.",
     "Le champ du discours : al-Shifāʾ (livre de l'âme), Taʿlīqāt d'Ibn Sīnā."]))
L.append(lesson(BOOK, "pdf-mut23h2r-158",
    "Elle traite les sources de la connaissance et leurs frontières.",
    "Leçon 17",
    "نظرية المعرفة في الفلسفة الإسلامية — مصادرها وحدودها:\n" + bq([
        "المصادر ثلاثة: النقل والشهود (الوحي والخبر الصادق)؛ والعقل (الحضوري الأول، والبرهان، والقياس)؛ والإلهام والكشف — المعرفة القلبية بطريق تطهير النفس. وحدود العقل: أنه بطبيعته مقبول — لا يبلغ حقيقة صفات الله في هوية كونها، ولا خارة الله على الأفراد — والوحي يبلّغ بالضبط حيث ينتهي. وبهذا يعاد قراءة التوازن بين الحكمة والشريعة على المستوى المعرفي."]),
    [("Les trois sources",
      "Le manuel distingue trois sources : la transmission et le témoignage (naql — la révélation et le rapport fiable) ; l'intellect (ʿaql — intuition première, démonstration, syllogisme) ; l'inspiration et le dévoilement (ilhām, kashf — la connaissance venue au cœur par purification, le registre mystique)."),
     ("La frontière de l'intellect",
      "L'intellect est borné par nature : il ne peut atteindre ni la réalité des attributs divins dans leur huwiyya (« essence à soi »), ni la providence de Dieu à l'égard des individus — la révélation communique précisément là où il achève. Doctrine : la frontière épistémique relit l'équilibre ḥikma-sharīʿa (leçon 8) au plan de la connaissance — la coopération des sources, non leur annulation.")],
    ["Trois sources : transmission (naql), intellect (ʿaql : intuition, démonstration, syllogisme), ilhām/kashf.",
     "Frontière : l'intellect n'atteint pas la huwiyya des attributs ni la providence à l'égard des individus.",
     "La révélation communique précisément là où l'intellect achève — l'équilibre ḥikma/sharīʿa relit au plan épistémique."]))
L.append(lesson(BOOK, "pdf-mut23h2r-159",
    "Elle traite les attributs de Dieu au regard de la philosophie.",
    "Leçon 18",
    "صفات الله تعالى في الفلسفة الإسلامية:\n" + bq([
        "صفات الله عند الفلاسفة: العلم، والقدرة، والحياة، والإرادة، والكلام… — وهي ذاتها التي يعرضها الكلام، لكن معالجة بالطريقة البرهانية. وغاية الجهد الفلسفي: تنزيه الصفات — إثباتها في أعلى نقاء، وطرد التشبيه المجرد والنفي الجاف للحقائق. فالفلسفة والكلام يلتقيان هنا ظاهرة — مادة واحدة ولغتان. والسلمنة على البابين: التمثيل الحسي الظاهر، والسلبية البحتة التي تُفرغ الخطاب."]),
    [("Les attributs au regard de la philosophie",
      "Science, puissance, vie, volonté, parole — les mêmes attributs que le kalām expose, mais traités selon la méthode démonstrative. Le geste philosophique : réduire les attributs à de pures perfections et les affirmer dans la plus haute pureté (tanzīh), écartant toute assimilation et toute négation sèche de la réalité des attributs."),
     ("Le point de contact et les deux bords",
      "La leçon fait le point de contact : kalām et falsafa se rencontrent ici visiblement — même matière, deux langages. Doctrine : éviter les deux bords — l'anthropomorphisme naïf et le pur négativisme qui vide le discours. Les écoles se partagent la mise en œuvre : états vides chez les muʿtazilites, affirmation sans comment chez les ašʿarites, attributs rapportés à l'essence chez les philosophes.")],
    ["Les attributs (science, puissance, vie, volonté, parole...) : même matière que le kalām, méthode démonstrative.",
     "Le geste philosophique : le tanzīh — ni assimilation ni négation sèche.",
     "Éviter les deux bords : anthropomorphisme naïf et négativisme pur."]))
L.append(lesson(BOOK, "pdf-mut23h2r-160",
    "Elle traite l'attribut par excellence : l'existence.",
    "Leçon 19",
    "صفات الله سبحانه وتعالى في الفلسفة الإسلامية — الوجود:\n" + bq([
        "عند ابن سينا القسمة الكبرى: الله واجب الوجود، وسواه ممكن الوجود — ممكن لا يكون إلا بغيره. والدليل يقوم على النظر في الأشياء ذاتها دون الحركة. ثم المدرسة المتأخرة المسمية بالتوحيد الوجودي: الوجود واحد بالذات ومختلف بالمراتب — وهي إشارة تُقرأ في حدود العناية، وقد أثارت المشكل عندهم مع مدارس الحدود بين الخالق والمخلوق. والدليل الكلامي: النظر في الأكوان وما فيها من الأعراض والنظام — والطريقان يتلاقيان في النتيجة."]),
    [("Le grand partage avicennien",
      "L'attribut par excellence : l'existence. Chez Ibn Sīnā : Dieu est l'Être nécessaire (wājib al-wujūd), et tout le reste n'existe que possible (mumkin) — un possible qui n'a l'être que par lui. La preuve se construit sur la considération des choses elles-mêmes, sans recours au mouvement ; la contingence du monde devient l'image même de la nécessité divine."),
     ("L'école tardive et les deux voies",
      "L'école tardive dite de l'unité de l'être : l'existence est une en soi, différenciée seulement par rang — position signalée par la livraison de travail et qui fait problème avec la théologie jalouse des frontières (ḥudūd) entre Créateur et créé. Les théologiens, eux, affirment l'existence de Dieu par la considération des corps et de ce qu'ils portent d'accidents et d'ordre — et les deux voies convergent dans la conclusion. Doctrine de lecture : sommet ontologique du livre, à manier sans bavardage ; la leçon servira plus tard pour refléter la fin dernière de l'âme (la saʿāda).")],
    ["Ibn Sīnā : le Nécessaire et le possible — le possible n'a l'être que par un autre.",
     "La preuve se passe du mouvement ; l'école tardive de l'unité de l'être : existence une, différenciée par rang — position discutée face aux ḥudūd.",
     "Voie ontologique et voie de l'harmonie convergent — sommet ontologique du livre."]))

import json, io
P = "/home/z/my-project/minhaj/content/books/fikr-islami-tanawi-2.json"
d = json.load(io.open(P, encoding="utf-8"))
by_id = {x["docId"]: x for x in d["lessons"]}
for le in L:
    cur = by_id[le["docId"]]
    assert len(cur.get("htmlFr", "") or "") > 200, f"{le['docId']} : slot R802 attendu, absent"
    cur["html"], cur["htmlFr"] = le["html"], le["htmlFr"]
io.open(P, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
print(f"R803 fusion B : {len(L)} leçon(s) remplacée(s) — {', '.join(le['docId'] for le in L)}")
