#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R807 — sira-3es poses B : 31905-31908 (partie 2 IA-4)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "sira-3es"
BAL = "[النص الرسمي من الكتاب المدرسي في انتظار توفُّره — العرض هنا مؤلَّف تعليميًا مقوَّم بمصادر السيرة المعتمدة (سيرة ابن هشام، الرحيق المختوم، فقه السيرة للغزالي والبوطي، صحيح البخاري ومسلم)]"
L = []

L.append(lesson(BOOK, "31905",
    "Elle traite l'expédition de Tabūk : leçons du don et de l'émulation dans le bien.",
    "Leçon 13",
    "مكاسب الدرس: أن أتعرف أسباب غزوة تبوك وسياقها؛ أن أستلهم معاني البذل والتسابق إلى الخيرات؛ أن أستنبط أهم التوجيهات القرآنية من سورة التوبة.\n"
    "التمهيد: تحركت القوى البيزنطية والمتحالفة معها عند الحدود الشمالية لشبه الجزيرة، فجهز النبي ﷺ أكبر جيش إسلامي في السنة التاسعة للهجرة، وقد سميت هذه الغزوة غزوة العسرة لشدة الحر والفاقة والمشقة. فما مضمونها؟ وما الدروس المستفادة منها؟\n"
    "النصوص: قال تعالى: «انفروا خفافا وثقالا وجاهدوا بأموالكم وأنفسكم في سبيل الله ذلكم خير لكم إن كنتم تعلمون» (التوبة 41)؛ وقوله: «فرح المخلفون بمقعدهم خلاف رسول الله وكرهوا أن يجاهدوا بأموالهم وأنفسهم في سبيل الله...» (التوبة 81). وروى مسلم عن أبي هريرة أن النبي ﷺ قال يوم تبوك: «من جهز غازيا في سبيل الله فقد غزا، ومن خلف غازيا في أهله بخير فقد غزا» [صحيح مسلم وصحيح البخاري بمعناه].\n"
    "التحليل. أولا: الأسباب والتحضير: أنباء تجهيز الروم وغسان؛ وتجهيز ثلاثين ألف مقاتل؛ وسابقية الصديق رضي الله عنه في الإنفاق: جاء بماله كله وقال للنبي ﷺ: أبقيت لأهلي الله ورسوله؛ وتصدق عثمان بثلاثمائة بعير بأقتابها وأحلاسها [روايات مشهورة في السيرة]. ثانيا: الأحداث: المسير في شدة العسرة؛ وعجز المنافقين ومثلهم في سورة التوبة؛ وبقية رسول الله ﷺ تبوك عشرين يوما ثم انصرف لعدم ظهور العدو. ثالثا: الدروس: البذل ذروة الإيمان التطبيقي؛ والتنافس في الأجر قبل الفتنة؛ وخذلان المخلفين في القرآن؛ وسياسة السلطة الإسلامية في تأمين الحدود.\n" + BAL,
    [("Les causes et la préparation",
      "Objectifs : connaître les causes et le contexte de l'expédition de Tabūk ; tirer les sens du don (badhl) et de l'émulation dans les bonnes œuvres ; déduire les orientations coraniques de la sourate al-Tawba. Le grand bruit byzantin et de ses alliés arabes aux frontières nord amène le Prophète à lever la plus grande armée de toujours (an 9) — l'expédition dite de l'épreuve (al-ʿusra) pour la chaleur, la disette et la fatigue. Textes fondateurs : al-Tawba 41 « Partez légers et lourds, luttez de vos biens et de vos personnes... » et 81 sur les délaissés restés à l'arrière ; hadith rapporté par Muslim (et al-Bukhārī en substance) : celui qui équipe un combattant a lui-même combattu, et celui qui garde sa famille en bien a combattu."),
     ("Les faits et les leçons",
      "Causes et préparation : les informations sur la concentration romaine-ghassanide ; la mobilisation de trente mille ; l'exemple d'Abū Bakr qui apporte tous ses biens (« j'ai laissé pour ma famille Dieu et son messager ») et le don de ʿUthmān (trois cents chameaux équipés selon les récits reçus) — l'émulation mise en miroir. Faits : la marche dans la gêne ; la dénonciation coranique des conciliabules des hypocrites ; séjour de vingt jours à Tabūk sans ennemi apparent puis retour. Leçons : le don comme sommet pratique de la foi ; l'urgence de l'obéissance avant l'épreuve ; la stigmatisation scripturaire des délaissés ; la dimension géopolitique — sécuriser les confins du nord. Libellé exact à recopier.")],
    ["al-Tawba 41 et 81 : partir légers et lourds — et le grief contre les délaissés.",
     "An 9 : trente mille mobilisés, l'expédition de l'épreuve (al-ʿusra) ; Abū Bakr donne tout, ʿUthmān équipe trois cents chameaux.",
     "Vingt jours à Tabūk sans ennemi ; leçons : badhl sommet de la foi, émulation, sécurité des confins."]))
L.append(lesson(BOOK, "31906",
    "Elle traite ʿUthmān b. ʿAffān : mérites et vertus.",
    "Leçon 14",
    "مكاسب الدرس: أن أعرف مناقب عثمان بن عفان رضي الله عنه؛ أن أتدبر بزار الهجرة الثانية والجهاد بالمال؛ أن أقتفي شيمه في الحياء والكرم.\n"
    "التمهيد: يُعرفُ عثمان بن عفان رضي الله عنه بألقاب الشهادة: ذو النورين، وجامع المصحف، وأحد العشرة المبشرين بالجنة. فما أبرز فضائله ومناقبه؟\n"
    "النصوص: قال النبي ﷺ لعثمان: «ما ضر عثمان ما عمل بعد اليوم» [رواه الترمذي وغيره، في ثناء الوحي عليه بعد إنفاقه في جيش العسرة]. وأحاديث الجمع في مصحف واحد.\n"
    "التحليل. أولا: ميلاده وقبوله الإسلام مبكرا بدعوة أبي بكر، وهجرته الأولى إلى الحبشة والثانية إلى المدينة. ثانيا: مناقبه: البشري بالجنة؛ وزيجتيه النبويتان (ذو النورين)؛ ونفقته في الجهاد والمجتمع؛ وجمع القرآن في مصحف واحد بين يدي الأمة. ثالثا: شيمه: الحياء، والإنصاف، والبر، والاتزان في الحياة الإسلامية.\n" + BAL,
    [("Les mérites",
      "Objectifs : connaître les mérites de ʿUthmān b. ʿAffān — que Dieu l'agrée ; méditer la valeur de la deuxième émigration et du combat par les biens ; imiter ses manières — pudeur et générosité. Figure aux titres singuliers : ḏū l-nūrayn (l'homme des deux lumières — il épousa Ruqayya puis Umm Kulṯūm, filles du Prophète), collecteur du muṣḥaf unifié, et l'un des dix annoncés au Paradis. Conversion précoce grâce à l'appel d'Abū Bakr ; deux émigrations (Abyssinie, Médine)."),
     ("Les vertus et l'œuvre capitale",
      "Le mot prophétique après son financement de l'armée de l'épreuve : « rien de ce que fera ʿUthmān après ce jour ne peut lui nuire » (rapporté par al-Tirmidhī et d'autres). Munificence : l'armée de Tabūk, le puits de Rūma racheté pour la communauté, le négoce au bénéfice commun. Œuvre capitale : l'unification du muṣḥaf, fondement de l'unité liturgique de l'Umma. Caractères : ḥayāʾ (pudeur), justice, bonté, équilibre. La leçon est placée à la suite de Tabūk, dont il fut l'un des donateurs. Libellé exact à recopier.")],
    ["ʿUthmān : ḏū l-nūrayn, collecteur du muṣḥaf, l'un des dix annoncés au Paradis.",
     "Conversion précoce par Abū Bakr ; deux émigrations ; financement de l'armée de l'épreuve — « rien de ce que fera ʿUthmān après ce jour ne peut lui nuire ».",
     "Puits de Rūma, unification du muṣḥaf — l'unité liturgique de l'Umma ; pudeur, justice, équilibre."]))
L.append(lesson(BOOK, "31907",
    "Elle traite la mosquée al-Ḍirār et le message de la mosquée dans l'islam.",
    "Leçon 15",
    "مكاسب الدرس: أن أتعرف حادثة مسجد الضرار في سياقها؛ أن أستوعب دور المسجد في الإسلام؛ أن أستنبط مضامين آيات سورة التوبة.\n"
    "التمهيد: أثناء انصراف جيش تبوك نزل نبأ عن مسجد أقيم للإضرار بمسجد قباء، فكيف تعامل الوحي والنبي ﷺ مع هذه المغطاة النفاقية؟ وما الدور الأثري للمسجد في بناء مجتمع الإسلام؟\n"
    "النصوص: قال تعالى: «والذين اتخذوا مسجدا ضرارا وكفرا وتفريقا بين المؤمنين وإرصادا لمن حارب الله ورسوله من قبل...» (التوبة 107)؛ «لا تقم فيه أبدا لمسجد أسس على التقوى من أول يوم أحق أن تقوم فيه...» (التوبة 108).\n"
    "التحليل. أولا: سياق الضرار: ثقافة النفاق بقباء؛ وإرسال النفاقيين أبا عامر الراهب الذين سعوا للتفريق بالمقربة من قباء؛ وإهلاكه بنيانهم بأمره ﷺ. ثانيا: العبر الإيمانية في الآيات: التضليل في رداء العبادة؛ وحدود العمل الفارق للجماعة. ثالثا: رسالة المسجد بوجه عام: منبر للصلاة والتعلم؛ مركز العدل والتشاور؛ موضع السياسة الشرعية بالمعروف؛ رمز الوحدة الجماعية. القيم: تطهير دور العبادة من كل أوكار الانحراف.\n" + BAL,
    [("L'affaire dans son contexte",
      "Objectifs : connaître l'affaire de la mosquée al-Ḍirār dans son contexte ; saisir la fonction de la mosquée dans l'islam ; déduire le contenu des versets d'al-Tawba. Au retour de Tabūk, une nouvelle parvient : bâtiment « mosquée » dressé en face de Qubāʾ pour nuire — comment le Coran et le Prophète traitèrent cette couvée de l'hypocrisie ? Textes : al-Tawba 107 (ceux qui fondèrent une mosquée pour le tort, l'incrédulité, la division des croyants, en embuscade de ceux qui combattirent Dieu et Son messager auparavant) et 108 (tu n'y prendras jamais position — une mosquée fondée dès le premier jour sur la piété mérite bien davantage qu'on s'y tienne debout)."),
     ("Le message de la mosquée",
      "Contexte : les hypocrites commandités par Abū ʿĀmir « le moine » ; projet de rivalité avec Qubāʾ ; jugement : démolition ordonnée par le Prophète. Enseignements : la ruse qui se drape de la piété ; les limites de l'innovation qui disperse la communauté ; la validité des actes selon leur fin. Le message universel de la mosquée : mihrāb de la prière et de l'instruction ; tribune du droit et de la consultation ; siège de l'ordre du bien ; symbole de l'unité de l'Umma. Valeur-clef : purifier le lieu de culte de toute colonie de déviance. Libellé exact à recopier.")],
    ["al-Tawba 107-108 : la mosquée du tort contre la mosquée fondée sur la piété dès le premier jour.",
     "Commanditaire : Abū ʿĀmir « le moine » ; jugement : démolition ordonnée par le Prophète.",
     "La mosquée : prière et instruction, droit et consultation, ordre du bien, unité de l'Umma."]))
L.append(lesson(BOOK, "31908",
    "Séance d'activités de consolidation des leçons 13 à 15.",
    "Leçon 16",
    "أنشطة تراكمية على الدروس 13-15:\n" + bq([
        "- قراءة وتحليل مقطع من سورة التوبة في آيات تبوك؛",
        "- تقديم «نجاح عثمان»: دراسة حالة البذل والتجارة الناجحة؛",
        "- بناء جدول مصنف للمسجد: من مصلاها إلى مدرسها؛",
        "- مناظرة بقاعدة: بأي مقصد يبنى مسجد؟"]) + "\n" + BAL,
    [("Le déroulé de la séance",
      "Activités de synthèse sur les leçons 13-15. Propositions style-miroir : analyse guidée d'un passage d'al-Tawba (versets sur Tabūk — approximativement 41 à 90) avec cartographie des catégories croyants/hypocrites ; étude de cas « la réussite de ʿUthmān » : croisement du négoce fructueux et de la disposition généreuse ; construction d'un « tableau de la mosquée » par équipes : ses fonctions de prière, d'enseignement, d'arbitrage."),
     ("Le débat didactique",
      "Débat : à quelles fins une mosquée est-elle construite ? — avec référence aux versets 107-108 (le dessein fonde le jugement). Les exercices exacts du manuel restent à transcrire du fascicule (indisponible).")],
    ["Analyse d'al-Tawba (versets de Tabūk) : cartographie croyants/hypocrites.",
     "Étude de cas « la réussite de ʿUthmān » ; tableau des fonctions de la mosquée.",
     "Débat : à quelles fins une mosquée est-elle construite ? (Tawba 107-108)."],
    "énoncés officiels indisponibles (fascicule 404) — déroulé composé d'après les chapitres du cours, à remplacer par les énoncés officiels."))

pose_lessons(BOOK, L)
