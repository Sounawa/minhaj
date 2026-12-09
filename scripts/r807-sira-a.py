#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R807 — sira-3es poses A : 31901-31904 (partie 1 IA-4).
Garbles IA-4 corrigés : « برلنis al-Wāqidī » → attribution propre Ibn Hishām/al-Wāqidī ;
« Il est le remis qui revient vers les siens » → rendu correct d'al-Naṣr 3."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "sira-3es"
BAL = "[النص الرسمي من الكتاب المدرسي في انتظار توفُّره — العرض هنا مؤلَّف تعليميًا مقوَّم بمصادر السيرة المعتمدة (سيرة ابن هشام، الرحيق المختوم، فقه السيرة للغزالي والبوطي، صحيح البخاري ومسلم)]"
L = []

L.append(lesson(BOOK, "31901",
    "Elle traite la conquête de La Mecque : causes, événements, valeurs et desseins.",
    "Leçon 9",
    "مكاسب الدرس: أن أتعرف أسباب فتح مكة وأهم أحداثه؛ أن أدرك قيم عفو النبي ﷺ عن قريش يوم الفتح؛ أن أصون مقاصد الإسلام من الفتح.\n"
    "التمهيد: لما نقضت قريش صلح الحديبية بإعانتها بني بكر على خزاعة حلفاء المسلمين، تجهز النبي ﷺ لدخول مكة، فما هي أسباب الفتح وأحداثه وقيمه؟\n"
    "النصوص: قال تعالى: «إذا جاء نصر الله والفتح ورأيت الناس يدخلون في دين الله أفواجا فسبح بحمد ربك واستغفره إنه كان توابا» (النصر 1-3).\n"
    "التحليل. أولا: أسباب الفتح: نقض قريش للصلح سنة 8هـ؛ وتوبة أبي سفيان وسعيه لترميم العهد؛ ومضي النبي ﷺ في عشرة آلاف من المسلمين في رمضان سنة 8هـ، ودخوله مكة بغير قتال يذكر إلا ما كان من خالد بن الوليد عند الصفا. ثانيا: من وقائع الفتح: إشعال النيران ليلا حتى كانت مكة كالنهار؛ وبيان النبي ﷺ لقريش: «ما تظنون أني فاعل بكم؟» قالوا: خيرا، أخ كريم وابن أخ كريم، فقال: «اذهبوا فأنتم الطلقاء» [سيرة ابن هشام والواقدي — نقل مشهور]. ثالثا: القيم والمقاصد: العفو عند المقدرة؛ وكسر أصنام البيت الحرام فطهرته للتوحيد؛ وظهور أن القوة وسيلة الهدى لا غاية.\n" + BAL,
    [("Les causes et les faits",
      "Objectifs : connaître les causes et les événements de la conquête de La Mecque ; saisir la valeur du pardon prophétique envers Quraysh ; garder les desseins de l'islam dans la conquête. Quand Quraysh rompit le pacte d'al-Ḥudaybiyya en assistant les Banū Bakr contre Khuzāʿa — alliés des musulmans —, le Prophète se prépara à entrer à La Mecque. Texte : la sourate al-Naṣr tout entière (versets 1-3) : « Quand viennent le secours de Dieu et la victoire, et que tu vois les gens entrer dans la religion de Dieu par groupes — célèbre la louange de ton Seigneur et implore Son pardon : Il est le Grand Accueillant au retour »."),
     ("Les valeurs et les desseins",
      "Causes — rupture de la trêve par Quraysh en l'an 8 ; démarche d'Abū Sufyān venu restaurer le pacte à Médine sans succès ; marche de dix mille musulmans en Ramaḍān de l'an 8 et entrée presque sans combat, sauf l'affrontement du secteur de Khālid près d'al-Ṣafā. Faits : les feux allumés la nuit jusqu'à éclairer La Mecque ; scène prophétique célèbre rapportée par la Sīra (Ibn Hishām, al-Wāqidī) : « Que pensez-vous que je vais faire de vous ? — Le bien, frère généreux, fils de frère généreux. — Allez, vous êtes libres » (al-ṭulaqāʾ). Valeurs : le pardon au moment de la puissance ; la purification de la Kaʿba de ses idoles — le but de la conquête est le tawḥīd, non la vengeance ; la force vécue comme chemin de la guidance, non comme fin — le modèle définitif de la victoire de miséricorde. Libellé exact du manuel à recopier.")],
    ["al-Naṣr 1-3 : le texte fondateur de la conquête — louange et demande de pardon après la victoire.",
     "An 8 : rupture du pacte, marche de dix mille en Ramaḍān, entrée presque sans combat.",
     "« Allez, vous êtes libres » — le pardon au moment de la puissance ; la Kaʿba purifiée pour le tawḥīd."]))
L.append(lesson(BOOK, "31902",
    "Elle traite la sécurisation des abords de La Mecque : Ḥunayn, Ṭāʾif, le partage des butins.",
    "Leçon 10",
    "مكاسب الدرس: أن أتعرف غزوتي حنين والطائف وغايتهما؛ أن أدرك حكمة النبي ﷺ في تأمين محيط البيت الحرام؛ أن أقترب من فضل الأنصار.\n"
    "التمهيد: بعد الفتح اجتمع هوازن وثقيف لقتال المسلمين بحواف مكة، فكيف تعامل رسول الله ﷺ مع الخطر الجديد؟ وما حكمته في إدارة قلوب الأنصار؟\n"
    "النصوص: قال تعالى: «لقد نصركم الله في مواطن كثيرة ويوم حنين إذ أعجبتكم كثرتكم فلم تغن عنكم شيئا وضاقت عليكم الأرض بما رحبت ثم وليتم مدبرين...» (التوبة 25-26).\n"
    "التحليل. أولا: غزوة حنين (شوال 8هـ): لقاء المسلمين هوازن وثقيفا بوادي حنين؛ وثبات النبي ﷺ والعباس ينادي بالمهاجرين والأنصار؛ وهزيمة المشركين. ثانيا: حصار الطائف وانصرافه وحكمة تركه. ثالثا: قسم غنائم حنين واستمالة قلوب قريش بالنوافل [«المؤلفة قلوبهم»]، وأجوبته للأنصار: «ألا ترضون أن يذهب الناس بالشاء والبعير وترجعون إلى رحالكم برسول الله؟... لولا الهجرة لكنت امرءا من الأنصار» [صحيح البخاري]. قيم الدرس: رجاحة العلاج القلبي للأمم، ووعظ القرآن من خطورة الغرور بالكثرة.\n" + BAL,
    [("Ḥunayn et Ṭāʾif",
      "Objectifs : connaître les expéditions de Ḥunayn et de Ṭāʾif et leur finalité ; saisir la sagesse de la sécurisation des abords du Sanctuaire ; honorer le mérite des Anṣār. Après la conquête, Hawāzin et Thaqīf se rassemblèrent aux abords de La Mecque pour combattre — voilà le nouveau danger. Texte : le passage d'al-Tawba (25-26) qui corrige le prestige du nombre : à Ḥunayn « le grand nombre vous enorgueillit, et il ne vous servit de rien... puis Dieu fit descendre Sa quiétude sur Son messager et sur les croyants »."),
     ("Le partage et les cœurs",
      "La bataille de Ḥunayn (Shawwāl de l'an 8) : l'embuscade dans la vallée, la fermeté du Prophète et l'appel d'al-ʿAbbās aux Muhājirīn et Anṣār, puis la victoire ; le siège de Ṭāʾif et la retraite sage devant la forteresse ; le partage des butins et les dons aux cœurs ralliés (al-muʾallafa qulūbuhum : les chefs mecquois) ; réponse prophétique aux Anṣār attristés, rapportée par al-Bukhārī : « Ne vous contentez-vous pas que les gens partent avec brebis et chameaux, et que vous regagniez vos foyers avec le Messager de Dieu ?... Sans l'Hégire, j'aurais été un homme des Anṣār ». Valeurs : l'art de guérir les cœurs des nations ; le rappel coranique que le nombre ne sauve pas sans la sakīna. Libellé exact à recopier.")],
    ["al-Tawba 25-26 : le nombre ne sauve pas — la sakīna descend sur le Prophète et les croyants.",
     "Ḥunayn (Shawwāl an 8) : embuscade, fermeté prophétique, victoire ; Ṭāʾif : siège puis retraite sage.",
     "Les dons aux cœurs ralliés et la réponse aux Anṣār — l'art de guérir les cœurs des nations."]))
L.append(lesson(BOOK, "31903",
    "Séance d'activités de consolidation des leçons 9 et 10.",
    "Leçon 11",
    "أنشطة تراكيبية على الدرسين 9 و 10:\n" + bq([
        "- وثيقة خريطة مواقع حنين والطائف؛",
        "- قراءة موجهة على سورة التوبة 25-29؛",
        "- أسئلة: اكتشف آثار العفو يوم الفتح على إسلام أهل مكة؛",
        "- حدد أوجه الحكمة في قسم الغنائم؛",
        "- مشروع مصغر: تقديم عرض شفهي حول «من القوة إلى الرحمة: فتح مكة نموذجا»."]) + "\n" + BAL,
    [("Le déroulé de la séance",
      "Activités de consolidation des leçons 9 et 10. Propositions cohérentes avec le style du manuel : carte des théâtres de Ḥunayn et Ṭāʾif à légender ; lecture guidée des versets al-Tawba 25-29 avec extraction des mécanismes de la sakīna ; questions d'analyse : les effets du pardon du jour de la conquête sur l'entrée des Mecquois dans l'islam en foules (al-Naṣr 2) ; la sagesse du partage des butins et le ralliement des cœurs."),
     ("Le mini-projet",
      "Mini-projet : exposé oral « De la force à la miséricorde : la conquête de La Mecque comme modèle » — l'élève relie les valeurs du cours (pardon, tawḥīd, mesure de la force) à un exposé structuré. Les énoncés exacts du manuel restent à transcrire du fascicule (indisponible).")],
    ["Carte des théâtres de Ḥunayn et Ṭāʾif à légender ; lecture guidée d'al-Tawba 25-29.",
     "Analyse : le pardon de la conquête et l'entrée des Mecquois en foules (al-Naṣr 2).",
     "Mini-projet : « De la force à la miséricorde : la conquête de La Mecque comme modèle »."],
    "énoncés officiels indisponibles (fascicule 404) — déroulé composé d'après les chapitres du cours, à remplacer par les énoncés officiels."))
L.append(lesson(BOOK, "31904",
    "Séance d'ateliers d'accompagnement en préparation à l'examen unifié (échelle de l'établissement).",
    "Leçon 12",
    "ورشات إعدادية للامتحان الموحد المؤسسي:\n" + bq([
        "- مراجعة منهجية لدروس الفترة الأولى (الإفك، الحديبية، أم سلمة، كتب النبي ﷺ للملوك، خيبر ومؤتة، فتح مكة، حنين)؛",
        "- تمارين محاكية للنموذج الامتحاني: استخراج القيم من النصوص، والإجابة الموضوعية، وترتيب الوقائع في الزمان والمكان."]) + "\n" + BAL,
    [("La révision méthodique",
      "Ateliers de préparation à l'examen unifié au niveau de l'établissement : révision méthodique des leçons de la première période — l'affaire de l'ifk, al-Ḥudaybiyya, Umm Salama, les lettres du Prophète aux rois, Khaybar et Muʾta, la conquête de La Mecque, Ḥunayn."),
     ("Le format d'entraînement",
      "Format d'entraînement à l'épreuve : extraction des valeurs d'un texte de sīra, question de synthèse, ordre chronologique des événements ; conseils de méthode (fiches, cartes mentales). Le contenu précis du manuel reste à transcrire (fascicule indisponible).")],
    ["Révision : ifk, Ḥudaybiyya, Umm Salama, lettres aux rois, Khaybar/Muʾta, conquête, Ḥunayn.",
     "Entraînement : extraction des valeurs, synthèse, chronologie.",
     "Méthode : fiches et cartes mentales — contenu exact à transcrire."],
    "contenu officiel des ateliers indisponible (fascicule 404) — repère composé d'après les chapitres du cours, à remplacer par le contenu officiel."))

pose_lessons(BOOK, L)
