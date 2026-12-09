#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R806 — fikr-islami-tanawi-3, poses D : leçons 18-23 (72-77)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "fikr-islami-tanawi-3"
BAL = "[النص الرسمي من الكتاب المدرسي في انتظار توفُّره — العرض هنا مؤلَّف تعليميًا مقوَّم بنصوص التراث المعتمدة (الرسالة القشيرية، قواعد الزروق، رسائل الدرقاوي، مقدمة ابن خلدون)]"
L = []

L.append(lesson(BOOK, "pdf-mut23h2p-72",
    "Elle traite l'apport du soufisme sunnite à l'édification d'une vie bonne.",
    "Leçon 18",
    "آثار التصوف في الحياة الطيبة: تزكية القلب قبل الرزق؛ ومن آثارها في الوسطية: مقاومة الغلو والتطرف بالتذكير بأخلاق الشرع. وفي الأسرة والمهنة: الصدق في البيع والشراء، والإتقان في الحرف، والبركة — وهي فرع الخلق الحسن. والحياة الطيبة تكون محصّنة بالإتقان السلوكي.\n" + BAL,
    [("La purification avant la prospérité",
      "L'apport vital : la purification du cœur précède la prospérité. Effets sur la wasaṭiyya : le taṣawwuf combat l'exagération et le durcissement par le rappel des mœurs de la loi — la vie bonne commence dedans, avant de se montrer dehors."),
     ("Les effets sociaux, familiaux et professionnels",
      "Effets sociaux : les zaouïas ont tissé la fraternité locale, la médiation des conflits, la formation des personnes — cellules de cohésion sociale. Effets familiaux et professionnels : sincérité dans le commerce, minutie (itqān) au métier, baraka comme fruit du bon caractère. La vie bonne (al-ḥayāh al-ṭayyiba) ne s'obtient que par les vertus du comportement — le cours relie la doctrine à l'économie morale de la société. Libellé exact à recopier.")],
    ["La purification du cœur précède la prospérité — la vie bonne commence dedans.",
     "Effets sociaux : fraternité, médiation, formation — les zaouïas cellules de cohésion.",
     "Famille et métier : sincérité au commerce, itqān au travail, baraka fruit du caractère."]))
L.append(lesson(BOOK, "pdf-mut23h2p-73",
    "Elle traite l'histoire du soufisme dans la société marocaine — trois phases.",
    "Leçon 19",
    "مراحل التصوف في المجتمع المغربي:\n" + bq([
        "1) المرحلة الأولى (القرن 4هـ-8هـ): دخول الزهد والتصوف مع التأسيس — أبو مدين وابن حرزهم؛",
        "2) المرحلة الثانية (القرن 9هـ-10هـ): أزهى عهوده مع الشاذلية — ابن عطاء الله والجزولي؛",
        "3) المرحلة الثالثة (القرن 12هـ-13هـ): تمام الإتقان مع الدارقاوية.",
        "وامتدت الزوايا من جبال الأطلسين إلى السواحل — رياضة الروح ومجالس العلم."]) + "\n" + BAL,
    [("Trois grandes séquences",
      "Phase 1 (IVe-VIIIe H.) — fondation : le zuhd des premiers maîtres, Abū Madyan de Tlemcen (m. 594 H.) et Ibn Ḥirzihim, l'enracinement de la voie dans les villes et les campagnes. Phase 2 (IXe-Xe H.) — grande floraison shādhilite : les Ḥikam d'Ibn ʿAṭāʾ Allāh et la Jazūla éclairent le Maroc, l'élan se fixe dans les zaouïas rurales et citadines. Phase 3 (XIIe-XIIIe H.) — plein essor de la Darqāwiyya et des voies issues de la branche shādhilo-jazūlite."),
     ("Le tissu social",
      "Les zāwiyas couvrent l'Atlas et le littoral — à la fois pépinières spirituelles et cercles de savoir ; leur rôle historique dans la cohésion rurale est l'objet d'étude principal de la leçon. Doctrine : l'histoire du taṣawwuf marocain est inséparable de celle de l'enseignement et de la solidarité — la zaouïa fut école, refuge et médiatrice. Libellé exact à recopier.")],
    ["Phase 1 (IVe-VIIIe H.) : fondation — Abū Madyan (m. 594 H.), Ibn Ḥirzihim.",
     "Phase 2 (IXe-Xe H.) : floraison shādhilite — Ibn ʿAṭāʾ Allāh, la Jazūla ; phase 3 (XIIe-XIIIe H.) : la Darqāwiyya.",
     "Zaouïas de l'Atlas au littoral : pépinières spirituelles et cercles de savoir — la cohésion rurale."]))
L.append(lesson(BOOK, "pdf-mut23h2p-74",
    "Elle traite le soufisme et l'édification de l'homme spirituel (al-insān al-rabbānī).",
    "Leçon 20",
    "الإنسان الرباني: من رجعت عليه صفات الربوبية بمعرفة الله ومحبته وعبادته وحضور القلب؛ وهو الإنسان الكامل الغاية: من تأدّب بآداب الشريعة في الظاهر وشهد الحق في الباطن، فجمع بين حفظ الظاهر وتزكية الباطن. وبناؤه يكون بالتعلم والتدرب والمجاهدة، وبعد الصبر والمراقبة يجد الثمرة في الإخلاص.\n" + BAL,
    [("La définition de l'insān rabbānī",
      "L'insān rabbānī : celui que caractérisent les qualités du Seigneur — qui scrute Dieu par la connaissance, l'amour, l'adoration, la présence du cœur ; le haut bout du chemin, l'être accompli. Il se définit par le couplage : extérieurement les convenances de la sharīʿa, intérieurement le témoignage (mushāhada) du Vrai — l'alliance de la garde (ḥifẓ) et de la purification (tazkiya) est la station supérieure."),
     ("Sa construction",
      "Sa construction se fait par : l'apprentissage (taʿallum), l'exercice (tadrīb), le combat spirituel (mujāhada) ; le fruit arrive avec la patience (ṣabr) et la vigilance (murāqaba) — un fruit qui ne se trouve pas dans l'incomplet. Le manuel pose la question anthropologique directement : construire l'homme de demain sur ce socle — la leçon relie la doctrine soufie à l'éducation citoyenne. Libellé exact à recopier.")],
    ["insān rabbānī : connaissance, amour, adoration, présence du cœur — l'être accompli.",
     "Le couplage : convenances de la sharīʿa dehors, mushāhada du Vrai dedans.",
     "Construction : taʿallum, tadrīb, mujāhada — fruit après ṣabr et murāqaba."]))
L.append(lesson(BOOK, "pdf-mut23h2p-75",
    "Elle traite l'apport du soufisme au renforcement du juste milieu et de la modération.",
    "Leçon 21",
    "الوسطية والاعتدال: من صفات الأمة الوسطى — قال تعالى «وكذلك جعلناكم أمة وسطا» (البقرة 143). ودور التصوف: محاربة الغلو بالتزكية، والجفاء بالروحية، والتفرق بتيار الأخوة؛ وقاعدة أهل الطريق الوسطية: ما ورد به الشرع أعطاه الغيث، وما لم يرد به لم يشرع المشى إليه.\n" + BAL,
    [("L'Umma du centre et le rôle du taṣawwuf",
      "Juste milieu (wasaṭiyya) et modération (iʿtidāl) : les attributs de l'Umma du centre (al-Baqara 143). Rôle du taṣawwuf : combattre l'excès par la purification, le dessèchement par la vie spirituelle, la dispersion par le courant de la fraternité — le cœur rassemble ce que le détail divise."),
     ("La règle d'or et l'actualité",
      "Règle d'or de la voie modérée : ce qu'institue la sharīʿa, l'élan le suit ; ce qu'elle n'institue pas, le blâme le retient — la foi se retire de tout ce que la loi n'a pas validé. Le manuel articule cela aux dangers contemporains (extrémismes) : le taṣawwuf est une géographie d'équilibre religieux — la purification préventive des dérives. Libellé exact à recopier.")],
    ["al-Baqara 143 : l'Umma du centre — wasaṭiyya et iʿtidāl.",
     "Rôle du taṣawwuf : contre l'excès la tazkiya, contre le dessèchement la spiritualité, contre la dispersion la fraternité.",
     "Règle d'or : ce que la sharīʿa institue est suivi — ce qu'elle n'institue pas est blâmé."]))
L.append(lesson(BOOK, "pdf-mut23h2p-76",
    "Elle traite les foyers du soufisme et ses zaouïas au Maroc.",
    "Leçon 22",
    "مراكز التصوف في المغرب: الزاوية الشاذلية، والزاوية الجزولية، والزاوية الدرقاوية، والزاوية الناصرية بتامكروت، والزاوية الكتانية بفاس، وامتداد الطريقة العلوية. ومن أشهر مراكزها فاس ومكناس وتامكروت والقصر الكبير.\n" + BAL,
    [("Les grandes maisons",
      "Grandes maisons que le manuel met en carte : la voie shādhilite (fondateur Abū l-Ḥasan al-Shādhilī), la Jazūla (rurale, Dalāʾil al-khayrāt), la Darqāwiyya (Bani Zarwāl et branches), la ʿAlawiyya issue de la Darqāwiyya (Aḥmad al-ʿAlawī, XXe siècle), la Nāṣiriyya de Tamgrūt (extension saharienne), la Kattāniyya de Fès."),
     ("La cartographie des centres",
      "Centres principaux : Fès et ses milieux, Meknès, Tamgrūt, Ksar el-Kébir — la carte des zaouïas suit le réseau des voies. La liste exacte des zaouïas du manuel reste à transcrire dès sa disponibilité. Doctrine : la géographie soufie du Maroc est une géographie de l'enseignement — chaque zaouïa est à la fois lieu de dhikr, école et foyer d'entraide. Libellé exact à recopier.")],
    ["Grandes maisons : Shādhiliyya, Jazūla, Darqāwiyya, ʿAlawiyya, Nāṣiriyya (Tamgrūt), Kattāniyya (Fès).",
     "Centres : Fès, Meknès, Tamgrūt, Ksar el-Kébir — la carte suit le réseau des voies.",
     "Chaque zaouïa : lieu de dhikr, école et foyer d'entraide — la liste exacte à transcrire du manuel."]))
L.append(lesson(BOOK, "pdf-mut23h2p-77",
    "Elle traite l'éducation spirituelle : ses moyens et ses finalités.",
    "Leçon 23",
    "التربية الصوفية وسائلها: الذكر بأنواعه (اللساني والقلبي)، والمجالس، والخلوات المنضبطة، والصحبة، والرعاية اليومية؛ ومن أدواتها السماع المأذون به. ومقاصدها: تزكية النفس، وتهذيب الأخلاق، وغرس معرفة الله ومحبته، وإعداد الجيل الحافظ لأمر الله.\n" + BAL,
    [("Les moyens de l'éducation soufie",
      "Ses moyens : le dhikr (rituel de rappel, de langue et de cœur), les majālis (assemblées), les retraites encadrées (khalwa), la ṣuḥba (compagnonnage), l'écoute canonique (samāʿ autorisé), le soin quotidien. Chaque moyen a sa règle : le dhikr sous l'autorité du shaykh, la khalwa sous surveillance, le samāʿ sous le critère de la loi."),
     ("Les finalités et les limites",
      "Ses finalités : purification de l'âme, polissage des mœurs, enracinement de la connaissance de Dieu et de l'amour divin, formation d'une génération qui garde l'ordre d'Allah. Les limites sont posées : pas de dépassement de la loi, pas d'engagement sans shaykh — l'éducation soufie est une pédagogie encadrée, non une improvisation émotionnelle. Libellé exact à recopier.")],
    ["Moyens : dhikr (langue et cœur), majālis, khalwa encadrée, ṣuḥba, samāʿ autorisé, soin quotidien.",
     "Chaque moyen a sa règle : dhikr sous l'autorité du shaykh, khalwa surveillée, samāʿ jugé à la loi.",
     "Finalités : tazkiya, mœurs, connaissance et amour de Dieu, génération gardienne de l'ordre divin."]))

pose_lessons(BOOK, L)
