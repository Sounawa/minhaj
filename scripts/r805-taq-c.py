#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R805 — taqtit-tanawi-3, poses C : leçons 11-17 (349-355)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "taqtit-tanawi-3"
BAL = "[النص الرسمي من الكتاب المدرسي في انتظار توفُّره — العرض العلمي هنا مؤلَّف تعليميًا وفق أصول الميقات المغربي (المراكشي، العلمي)]"
L = []

L.append(lesson(BOOK, "pdf-mut23h2w-349",
    "Elle traite la latitude vraie de la lune et l'équation de la position visible (parallaxe).",
    "Leçon 13",
    "استخراج عرض القمر الحقيقي (بعده عن فلك البروج) وما ينتج عنه من تعديل الموقع المرئي للقمر لاختلاف ارتفاعه عن الأفق بحسب خط العرض.\n"
    "والثوابت: أقصى عرض للقمر نحو خمس درجات (ثلاثمائة دقيقة)، والانكس (المنظر) القمري كبير، يبلغ قرابة درجة عند الأفق.\n" + BAL,
    [("La latitude vraie de la lune",
      "La latitude vraie (ʿarḍ al-qamar al-ḥaqīqī) : l'écart nord ou sud de l'écliptique, variable jusqu'à environ 5 degrés (300 minutes) — la lune ne marche pas sur la voie du soleil mais oscille de part et d'autre. Cette latitude change la géométrie de la visibilité : un croissant loin de l'écliptique ne se comporte pas comme un croissant proche."),
     ("La position visible et la parallaxe",
      "La position observée diffère de la longitude calculée : la parallaxe lunaire — forte, jusqu'à environ un degré à l'horizon — et la latitude déplacent l'image réelle de la lune. Le commentaire d'al-ʿAlamī formule la réduction miqātiyya correspondante, proche de la correction de parallaxe moderne — d'où le muqawwam marsūd : la position réellement vue de la lune au coucher. Doctrine : ce que l'œil voit n'est pas ce que la table donne — la leçon enseigne à passer de l'une à l'autre. La formule exacte du commentaire reste à recopier.")],
    ["ʿarḍ ḥaqīqī : l'écart nord/sud de l'écliptique, jusqu'à ~5 degrés.",
     "Parallaxe lunaire forte : jusqu'à ~1 degré à l'horizon — elle déplace l'image réelle.",
     "muqawwam marsūd : la position réellement vue au coucher — le pont de la table à l'œil."]))
L.append(lesson(BOOK, "pdf-mut23h2w-350",
    "Séance d'activités de consolidation de la première période (leçons 3 à 13).",
    "Leçon 14",
    "أنشطة تطبيقية لاستثمار دروس الباب الأول (من المدخل إلى عرض القمر المرئي) ودعمها: تدريبات حسابية تراكمية.\n"
    "ومن الأنشطة المقترحة في هذه الحصة:\n" + bq([
        "- عمليات ستينية كاملة: جمع وطرح وضرب مواضع فلكية مع التحقق من الرتب.",
        "- استخراج قيم جداول بتعديل ما بين السطرين لمداخل معينة.",
        "- حساب أوائل شهور على العلامة، وتحديد أيام الأسبوع بأقسام الأربعة.",
        "- سلسلة كاملة: موضع وسطي، مركز، دليل، موضع حقيقي، بعد مطلق، ساعة الاجتماع."]),
    [("La place de la séance",
      "Première période close : activités pratiques cumulées sur l'arithmétique sexagésimale, l'interpolation, les débuts d'années, les mouvements moyens, les équations solaire et lunaire, la distance absolue, l'heure de conjonction et la latitude."),
     ("Exemples d'activités proposées",
      "Quatre familles d'exercices : opérations sexagésimales complètes (addition, soustraction, multiplication de positions avec vérification des rangs) ; extraction de valeurs de table par interpolation entre deux lignes pour des entrées données ; calcul des débuts de mois sur la ʿalāma et détermination des jours de semaine par le reste de la division par 7 ; et la chaîne complète — position moyenne, markaz, dalīl, position vraie, distance absolue, heure de conjonction — sur un cas donné. Les énoncés exacts du fascicule restent indisponibles — la séance est composée de travail.")],
    ["La séance relie les outils de la première période en une chaîne de calcul complète.",
     "Exercices : opérations sexagésimales, interpolation, ʿalāma, chaîne position→conjonction.",
     "Les énoncés officiels du fascicule restent à recopier (indisponible)."],
    "les exercices exacts du fascicule habous sont indisponibles (portail hors service) — la séance est composée à partir des chapitres du cours, à remplacer par les énoncés officiels."))
L.append(lesson(BOOK, "pdf-mut23h2w-351",
    "Elle traite la latitude visible de la lune, la distance corrigée et l'arc de lumière avec ses minutes.",
    "Leçon 15",
    "استكمال الحساب المرئي: عرض القمر المرئي بعد التصحيح، والبعد المعدل بين الشمس والقمر بعد جميع التعديلات، وقوس النور (فرقة ارتفاع الشمس والقمر وقت رؤية الهلال) ودقائقه.\n" + BAL,
    [("Le calcul visible se referme",
      "Trois grandeurs : la latitude corrigée de la lune ; la distance corrigée (al-buʿd al-muʿaddal) — le nouvel écart soleil-lune après toutes les corrections ; puis l'arc de lumière (qaws al-nūr) — l'écart en hauteur entre les deux astres au moment de l'observation — et ses minutes."),
     ("Les témoins physiques du croissant",
      "Ces grandeurs sont les témoins physiques directs du croissant : l'arc de lumière approxime la largeur du croissant ; sa faiblesse fait l'invisibilité, sa force la rend certaine. Les tables du commentaire fournissent les seuils associés aux latitudes observées au Maroc. Doctrine : la chaîne du calcul aboutit ici à des grandeurs que l'observateur peut comparer à ce que le ciel montre — le pont du calcul à l'observation. Les seuils exacts du commentaire restent à recopier.")],
    ["Trois grandeurs : latitude corrigée, distance corrigée, arc de lumière et ses minutes.",
     "qaws al-nūr approxime la largeur du croissant — sa faiblesse fait l'invisibilité.",
     "Le pont du calcul à l'observation : les seuils du commentaire par latitude."]))
L.append(lesson(BOOK, "pdf-mut23h2w-352",
    "Elle traite les quatre piquets (al-awtād al-arbaʿa) — les pivots de la grille du calcul.",
    "Leçon 16",
    "الأوتاد الأربعة: نقاط فلكية أربع لتخطيط الموقع: الوتد الأول رأس الحمل، والوتد الثاني غاية الجدي، والوتد الثالث زوال الميزان، والوتد الرابع غاية السرطان — وهي مداخل البروج الأربعة الفلكية المقررة في حساب الظل والمنازل عند المراكشي.\n" + BAL,
    [("Les quatre pivots de l'écliptique",
      "Les quatre piquets (al-awtād al-arbaʿa) sont les quatre points pivots de la grille du calcul : le premier au rās al-ḥamal (l'entrée du Bélier — l'équinoxe), le deuxième à ghāyat al-jadī (l'entrée du Capricorne — le solstice d'hiver), le troisième au zawāl al-mīzān (l'entrée de la Balance — l'équinoxe d'automne), le quatrième à ghāyat al-saraṭān (l'entrée du Cancer — le solstice d'été). Ils marquent les quatre quartiers de l'écliptique."),
     ("Leur fonction dans le calcul",
      "Dans la tradition miqāt marocaine (le vocabulaire d'al-Marrākushī), les awtād sont les pivots autour desquels s'organisent le calcul des maisons (manāzil) et de l'ombre — et les tables des déclinaisons s'y rapportent : chaque position de l'écliptique se rapporte au quartier du piquet qui la contient. Ils préparent la leçon suivante sur les grandeurs du Dixième. La définition exacte du manuel reste à recopier.")],
    ["awtād : les quatre entrées cardinales de l'écliptique — Bélier, Capricorne, Balance, Cancer.",
     "Équinoxes et solstices : les quatre quartiers de la grille du calcul.",
     "Ils organisent les maisons et l'ombre — et l'ordre des tables de déclinaison."]))
L.append(lesson(BOOK, "pdf-mut23h2w-353",
    "Elle traite la déclinaison du Dixième, sa hauteur limite et la hauteur du pôle de l'écliptique.",
    "Leçon 17",
    "قوانين الميل: ميل العاشر لدرجة الوسط الفلكية، وغاية ارتفاع العاشر (في المرتعة — زوال النهار)، وارتفاع قطب فلك البروج.\n" + BAL,
    [("Les trois grandeurs de la leçon",
      "1) La déclinaison du Dixième (mayl al-ʿāshir) : la déclinaison d'un point donné de l'écliptique pour un degré de moyenne — les tables la donnent par degrés. 2) La hauteur limite du Dixième (ghāyat irtifāʿ al-ʿāshir) : l'altitude maximale atteinte à la culmination méridienne. 3) La hauteur du pôle de l'écliptique (irtifāʿ quṭb falak al-burūj) : l'altitude du pôle propre de l'écliptique — qui varie selon la latitude d'observation ; de là toutes les hauteurs des points de l'écliptique utilisées dans la visibilité."),
     ("Leur fonction",
      "Ces grandeurs préparent les leçons de l'arc de vision et suivantes : la déclinaison commande l'heure du coucher, la hauteur limite commande la culmination, le pôle de l'écliptique commande la transformation des longitudes en hauteurs selon le lieu. Les lois de la table du manuel restent à recopier.")],
    ["mayl al-ʿāshir : la déclinaison d'un point de l'écliptique — table par degrés.",
     "ghāyat irtifāʿ : l'altitude maximale à la culmination ; quṭb falak al-burūj : le pôle propre de l'écliptique selon le lieu.",
     "Elles commandent couchers, culminations et hauteurs — l'armature des leçons suivantes."]))
L.append(lesson(BOOK, "pdf-mut23h2w-354",
    "Elle traite le point de coucher de la lune, l'arc de vision (qaws al-ruʾya) et sa position.",
    "Leçon 18",
    "الجزء الذي يغرب معه القمر: درجة فلك البروج الغاربة مع غروب القمر في الأفق الغربي. وقوس الرؤية: القوس من الفلك الأعظم الواصل بين الشمس والقمر وقت الرؤية. ومقامها: الموضع الذي توجد فيه هذه القوس من مدار القمر.\n" + BAL,
    [("Le point de coucher lunaire",
      "Le degré de l'écliptique qui se couche avec la lune à l'horizon occidental — fonction de la longitude lunaire vraie et de l'ascension oblique du lieu. Il situe le coucher de la lune sur la même carte que le coucher du soleil."),
     ("L'arc de vision — la grandeur centrale du jugement",
      "L'arc de vision (qaws al-ruʾya) : l'arc du grand cercle qui relie le soleil et la lune au moment de la visibilité du croissant — la distance angulaire totale, combinant longitude et latitude. Sa position (maqām) : le lieu qu'occupe cet arc sur l'orbite lunaire. Le croissant devient visible lorsque cet arc dépasse le seuil que les compitistes ont mesuré et que le commentaire précise. La mesure exacte du commentaire reste à recopier.")],
    ["Point de coucher lunaire : le degré de l'écliptique qui se couche avec la lune.",
     "qaws al-ruʾya : l'arc du grand cercle soleil-lune au moment de l'observation — longitude + latitude.",
     "La grandeur centrale du jugement : au-dessus du seuil, la visibilité devient possible."]))
L.append(lesson(BOOK, "pdf-mut23h2w-355",
    "Elle traite la distance d'équivalence (buʿd al-siwā) et l'arc de séjour (qaws al-makath).",
    "Leçon 19",
    "بعد السواء: الفرق بين موقعي الشمس والقمر في المستوى المائل بعد التعديل الكامل. وقوس المكث: القوس التي يمكثها القمر بعد غروب الشمس قبل غروبه هو.\n" + BAL,
    [("La distance d'équivalence",
      "al-buʿd al-siwā : l'écart corrigé final soleil-lune dans le plan oblique — l'aboutissement de la chaîne des corrections précédentes. C'est la distance qui vaut à l'heure du jugement, toutes corrections faites."),
     ("L'arc de séjour — l'argument majeur",
      "qaws al-makath : l'arc que la lune parcourt entre le coucher du soleil et son propre coucher — la durée angulaire du séjour du croissant au-dessus de l'horizon occidental. Le séjour est l'argument majeur de la tradition : le croissant devient plausible quand la lune reste plus que quelques minutes au-delà du coucher solaire — seuil mesuré par les compitistes marocains. La valeur exacte du commentaire reste à recopier.")],
    ["buʿd al-siwā : l'écart corrigé final dans le plan oblique — toutes corrections faites.",
     "qaws al-makath : l'arc du séjour de la lune après le coucher solaire.",
     "Le séjour au-delà du coucher : l'argument majeur de la tradition pour la visibilité."]))

pose_lessons(BOOK, L)
