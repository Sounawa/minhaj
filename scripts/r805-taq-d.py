#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R805 — taqtit-tanawi-3, poses D : leçons 18-23 (356-361)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "taqtit-tanawi-3"
BAL = "[النص الرسمي من الكتاب المدرسي في انتظار توفُّره — العرض العلمي هنا مؤلَّف تعليميًا وفق أصول الميقات المغربي (المراكشي، العلمي)]"
L = []

L.append(lesson(BOOK, "pdf-mut23h2w-356",
    "Elle traite la première et la seconde déclinaison du soleil et de la lune.",
    "Leçon 20",
    "ميل الشمس والقمر: الميل الأول (الدليل الأصلي لموضع العنصر عن فلك البروج) والميل الثاني (الدليل التابع لعرضه)؛ ولهما قوانين تستخرج من جداول الأصول، بقواعد الجمع أو النقص بحسب الأرباع وموافقة الأسماء بين الشمال والجنوب.\n" + BAL,
    [("La première et la seconde déclinaison",
      "La première déclinaison (al-mayl al-awwal) : la déclinaison de base du point de l'écliptique — obtenue des tables en fonction de la position sur l'écliptique ; le soleil n'a que celle-ci (sa latitude est nulle). La seconde déclinaison (al-mayl al-thānī) : la variation issue des latitudes propres — spécifiquement lunaire, car la lune s'éloigne de l'écliptique."),
     ("Les règles d'application",
      "Les lois associées : règles d'addition ou de soustraction selon les quadrants (selon le côté nord ou sud et l'hémisphère de l'observateur) et l'accord des noms nord/sud. Ce sont les entrées de la leçon suivante sur l'heure de coucher. Les règles exactes du manuel restent à recopier.")],
    ["mayl awwal : la déclinaison de base de l'écliptique — seule du soleil.",
     "mayl thānī : la variation par latitude propre — spécifique de la lune.",
     "Règles de signe selon les quadrants et les noms nord/sud — entrée des couchers."]))
L.append(lesson(BOOK, "pdf-mut23h2w-357",
    "Elle traite la demi-équation du jour (niṣf al-faḍla) du soleil et de la lune, et l'heure de leur coucher.",
    "Leçon 21",
    "نصف فضلة الشمس والقمر: نصف قوس النهار المعدل بالميل، وتستخرج من معادلات الميل. ووقت الغروب: يستخرج بإضافة ست ساعات (نصف النهار المقوم) إلى نصف الفضلة أو طرحها بحسب اليوم الطويل أو القصير.\n" + BAL,
    [("La demi-équation du jour",
      "niṣf al-faḍla : la moitié de l'écart de l'arc diurne corrigé par la déclinaison — la correction temporelle qui porte l'heure des levers et couchers loin de 6h/18h. Les déclinaisons des deux astres font varier leurs arcs diurnes — d'où la nécessité de cette correction pour localiser le coucher lunaire par rapport au solaire (le point central de tout le dossier)."),
     ("L'heure du coucher",
      "Formule : l'heure du coucher vrai = six heures (demi-jour corrigé) plus ou moins la demi-faḍla selon le jour long ou court. Pour chaque astre, sa propre déclinaison produit sa propre demi-faḍla — et la différence des deux couchers est le séjour cherché. Les formules exactes du commentaire restent à recopier.")],
    ["niṣf al-faḍla : moitié de l'écart de l'arc diurne corrigé par la déclinaison.",
     "Coucher vrai = 6 heures ± la demi-faḍla selon le jour long ou court.",
     "Chaque astre a sa demi-faḍla — la différence des couchers produit le séjour."]))
L.append(lesson(BOOK, "pdf-mut23h2w-358",
    "Elle traite l'amplitude orientale et occidentale du soleil et de la lune (saʿat al-mashriq wa-l-maghrib).",
    "Leçon 22",
    "سعة المشرق: الفرقة الأفقية التي يقع فيها مطلع النجم والكوكب من جهة المشرق عن نقطة مطلع الشمس، وسعة المغرب مثلها في جهة المغرب، تستخرج بالميل وخط العرض.\n" + BAL,
    [("La définition des amplitudes",
      "L'amplitude orientale et occidentale : la distance azimutale mesurée sur l'horizon entre le point de lever du soleil (ou de la lune) et le point est — et pareillement pour le coucher et le point ouest — fonction de la déclinaison et de la latitude du lieu. Ces amplitudes situent les points exacts où se lèvent et se couchent les astres sur l'horizon."),
     ("Leur fonction dans l'observation",
      "Base de l'observateur : le guet (al-raṣd) du croissant se fait selon l'amplitude du coucher lunaire annoncée — c'est ce qui justifie les cartes d'horizon dressées par les comités marocains de visibilité : l'observateur sait à quel azimut guetter. Les lois exactes du manuel restent à recopier.")],
    ["saʿa : la distance azimutale sur l'horizon entre le lever/coucher de l'astre et le point est/ouest.",
     "Fonction de la déclinaison et de la latitude du lieu.",
     "Le guet du croissant se fait selon l'amplitude du coucher lunaire — d'où les cartes d'horizon des comités."]))
L.append(lesson(BOOK, "pdf-mut23h2w-359",
    "Elle traite la hauteur de la lune au-dessus de l'horizon occidental au coucher du soleil.",
    "Leçon 23",
    "استخراج ارتفاع القمر عن الأفق الغربي وقت غروب الشمس، عبر تراكيب الأرصاد السابقة؛ وهو مقدار حاسم في الرؤية.\n" + BAL,
    [("La hauteur de la lune au coucher solaire",
      "L'aboutissement direct de toutes les leçons : si la lune se trouve à quelques degrés au-dessus de l'horizon quand le soleil se couche, c'est la condition spatiale directe du croissant. La combinaison de la longitude lunaire vraie, de sa latitude, des déclinaisons, des amplitudes et du séjour produit cette hauteur."),
     ("Le seuil de la tradition",
      "Tradition marocaine : les comités attendent une hauteur critique (fixée par le commentaire en unités sexagésimales) avant de prononcer la possibilité de la vision — en dessous, la règle est l'impossibilité. Le seuil exact du commentaire reste à recopier. Doctrine : cette hauteur est le dernier maillon calculable avant le jugement de la leçon suivante.")],
    ["La condition spatiale directe : la lune au-dessus de l'horizon quand le soleil se couche.",
     "Produite par longitude vraie + latitude + déclinaisons + amplitudes + séjour.",
     "Hauteur critique : au-dessus, la possibilité ; en dessous, l'impossibilité."]))
L.append(lesson(BOOK, "pdf-mut23h2w-360",
    "Leçon-couronne : les critères complets du jugement sur la possibilité de la visibilité du croissant.",
    "Leçon 24",
    "قوانين الفصل في إمكان رؤية الهلال من عدمه: جمع شروط الرؤية المحصلة من الدروس السابقة: ساعة الاجتماع وجزؤها، والبعد المعدل، وقوس النور، والسعة، والارتفاع؛ وحدودها المقررة.\n" + BAL,
    [("La synthèse de toute la chaîne",
      "Conditions retenues par la tradition alamienne : l'heure de la conjonction et sa fraction, la distance corrigée lune-soleil, l'arc de vision et l'arc de lumière, l'amplitude du coucher, la hauteur de la lune au coucher du soleil, et le séjour après le coucher. Chaque critère a son seuil (ḥadd) dans le commentaire d'al-ʿAlamī : en dessous, l'invisibilité est prononcée ; au-dessus, la possibilité."),
     ("La fonction sociale du jugement",
      "La règle alimente les décisions du ministère des Habous pour les débuts de Ramaḍān et des mois lunaires au Maroc — le calcul prépare, l'observation tranche, le jugement oriente. Travail de la séance : appliquer la règle complète à deux dates de l'année scolaire. Les seuils précis — le cœur inédit du commentaire — restent à recopier.")],
    ["Le jugement réunit tous les critères : conjonction, distance corrigée, arcs, amplitude, hauteur, séjour.",
     "Chaque critère a son seuil (ḥadd) — en dessous l'invisibilité, au-dessus la possibilité.",
     "Le calcul prépare, l'observation tranche, le jugement oriente — les décisions des débuts de mois au Maroc."]))
L.append(lesson(BOOK, "pdf-mut23h2w-361",
    "Séance d'activités de clôture de la seconde période (leçons 15 à 24).",
    "Leçon 25",
    "أنشطة ختامية تراكمية على دروس الباب الثاني: من عرض القمر المرئي إلى أوجه الحكم، بحساب كامل لتاريخ محدد.\n"
    "ومن الأنشطة المقترحة في هذه الحصة:\n" + bq([
        "- الحساب الكامل لتاريخ محدد: من الأصول إلى الحكم، بإسقاط كل مرحلة على الخطاطة الناظمة.",
        "- جمع مقاييس الرؤية في لوح واحد: قوس الرؤية، قوس النور، المكث، الارتفاع — مع حدودها.",
        "- تطبيق أوجه الحكم على تاريخين من السنة الدراسية بقراءة الحدود من الجدول.",
        "- ربط القرار الميقاتي بالرصد: أين يرصد؟ بأي سعة؟ في أي ارتفاع؟"]),
    [("La place de la séance",
      "Clôture de la seconde période : activités cumulatives — le calcul intégral d'une date donnée, de l'équation solaire au jugement final sur le croissant, en consultant toutes les lois vues."),
     ("Exemples d'activités proposées",
      "Quatre familles d'exercices : le calcul complet d'une date donnée, chaque étape projetée sur le schéma régulateur de la leçon 2 ; rassembler les mesures de visibilité en un seul tableau (arc de vision, arc de lumière, séjour, hauteur) avec leurs seuils ; appliquer les critères du jugement à deux dates de l'année scolaire en lisant les seuils de la table ; et relier la décision miqātiyya à l'observation — où observer, à quelle amplitude, à quelle hauteur. Les énoncés exacts du fascicule restent indisponibles — la séance est composée de travail.")],
    ["La séance couronne l'année : le calcul intégral d'une date jusqu'au jugement.",
     "Tableau des mesures de visibilité avec leurs seuils — l'outil de décision.",
     "Les énoncés officiels du fascicule restent à recopier (indisponible)."],
    "les exercices exacts du fascicule habous sont indisponibles (portail hors service) — la séance est composée à partir des chapitres du cours, à remplacer par les énoncés officiels."))

pose_lessons(BOOK, L)
