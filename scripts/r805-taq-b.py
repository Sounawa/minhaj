#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R805 — taqtit-tanawi-3, poses B : leçons 4-10 (342-348)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "taqtit-tanawi-3"
BAL = "[النص الرسمي من الكتاب المدرسي في انتظار توفُّره — العرض العلمي هنا مؤلَّف تعليميًا وفق أصول الميقات المغربي (المراكشي، العلمي)]"
L = []

L.append(lesson(BOOK, "pdf-mut23h2w-342",
    "Elle traite le calcul des débuts des années et des mois arabes par la méthode du signe (ḥisāb al-ʿalāma).",
    "Leçon 6",
    "استخراج أوائل الأعوام العربية (القمية) وأوائل شهورها بحساب العلامة؛ والعلامة عند أهل الميقات موضع فلكي أو قيمة محددة تضاف إليها الأيام والسنون المنقضية فيقسم الحاصل على عدد أيام الأسبوع فيبقى الباقي وهو المطلوب.\n"
    "والقواعد الثابتة: السنة القمرية 354 يومًا (و355 في الكبيسة)، وفي دورة الثلاثين سنة إحدى عشرة كبيسة وتسع عشرة تامة؛ و354 مقسومة على سبعة فضله أربعة، فتتقدم أوائل الأعوام كل سنة أربعة أيام في الأسبوع.\n" + BAL,
    [("Le principe du signe (ʿalāma)",
      "Le calcul par la méthode du signe : depuis une valeur canonique de référence inscrite dans les tables (la ʿalāma — le signe), on ajoute les jours écoulés des années et des mois, puis on divise le total par 7 — le reste donne le jour de la semaine du premier du mois (al-fātiḥ). L'année lunaire compte 354 jours (ou 355 en année kabīsa), avec 11 années kabīsa par cycle de 30 ans."),
     ("Les règles dérivées et la question vive",
      "Règle de la semaine : 354 divisé par 7 laisse un reste de 4 — les débuts des années avancent donc de 4 jours de semaine chaque année du cycle. Le résidu du cycle détermine en outre si un mois donné sera tāmm (30 jours) ou nāqiṣ (29). De là le taqṭīṭ des débuts de Ramaḍān et de Shawwāl — la question vive du Maroc : le calcul préparatoire fournit le cadre, et le jugement de visibilité (leçon 22) tranche l'observation. Les valeurs exactes de la ʿalāma d'al-ʿAlamī restent à recopier des tables du manuel.")],
    ["ʿalāma : valeur canonique + jours écoulés, division par 7 — le reste donne le jour du fātiḥ.",
     "354 jours (355 en kabīsa) ; 11 kabīsa par cycle de 30 ; avance de 4 jours de semaine par an.",
     "Le calcul prépare les débuts de Ramaḍān/Shawwāl ; le jugement de visibilité tranche."]))
L.append(lesson(BOOK, "pdf-mut23h2w-343",
    "Elle traite l'extraction des mouvements moyens du soleil et de la lune, et du centre du soleil.",
    "Leçon 7",
    "استخراج حركتي الشمس والقمر (الوسطيتين) ومركز الشمس من جداول الأصول؛ والمركز: زاوية ما بين الأوج والموضع الوسطي، وهي أصل في التعديل.\n" + BAL,
    [("Les mouvements moyens et le centre",
      "Chaque astre a un mouvement moyen (ḥaraka wasaṭiyya) par jour, rapporté dans les tables des uṣūl. Le centre (markaz) est l'écart angulaire entre l'apogée (awj) et la position moyenne — la grandeur de base de l'anomalie, qui commande toute l'équation. La séquence du calcul : relever dans la table le mouvement de l'astre pour le nombre de jours écoulés depuis l'origine canonique (la ʿalāma), ajouter son point d'origine, puis former le markaz du soleil — préalable à toute équation."),
     ("La place de la leçon dans la chaîne",
      "C'est la deuxième étape du schéma régulateur : les positions moyennes sont la matière première que les équations des leçons suivantes corrigeront. Doctrine : le moyen court uniformément — c'est sa régularité même qui le rend calculable ; l'équation réintroduira l'inégalité réelle du mouvement.")],
    ["Mouvement moyen : le pas quotidien de l'astre, relevé dans les tables des uṣūl.",
     "markaz : écart entre l'apogée et la position moyenne — la base de l'anomalie.",
     "Séquence : jours écoulés depuis la ʿalāma → mouvement moyen → markaz du soleil."]))
L.append(lesson(BOOK, "pdf-mut23h2w-344",
    "Elle traite l'équation vraie du soleil et le retour du temps corrigé au temps vrai.",
    "Leçon 8",
    "الموقع الحقيقي للشمس: موضعها المرئي في الفلك، يستخرج بتعديل موضعها الوسطي بالمقوم (الدليل) الذي يدل على فرق الموقعين. ورد الزمن المقوم له الوسطي إلى الزمن الحقيقي: إضافة الفرق أو نقصه بحسب أرباع الدائرة.\n" + BAL,
    [("L'équation vraie du soleil",
      "Le lieu vrai du soleil est sa position visible réelle — obtenue en corrigeant sa position moyenne par l'équation (al-dalīl : la valeur angulaire qui sépare la position moyenne de la position vraie, lue dans les tables en fonction du markaz). Le soleil moyen court uniformément, le soleil vrai irrégulièrement — l'équation réintroduit cette inégalité."),
     ("Le retour du temps (radd al-zamān)",
      "Seconde opération : ramener le temps moyen au temps vrai (radd al-zamān al-muqawwam li-l-ḥaqīqī) — l'équivalent astronomique marocain de l'équation du temps moderne : la différence s'ajoute ou se retranche selon les quadrants. Doctrine : les deux opérations sont inséparables — la position vraie du soleil commande l'heure vraie du coucher, et sans coucher solaire vrai, tout le dossier du croissant s'effondre. Les coefficients de la table du manuel restent à recopier.")],
    ["dalīl solaire : l'écart moyen-vrai, lu en fonction du markaz.",
     "radd al-zamān : temps moyen → temps vrai — l'équation du temps marocaine (addition/retrait selon les quadrants).",
     "La position vraie du soleil commande l'heure vraie du coucher — base de tout le dossier du croissant."]))
L.append(lesson(BOOK, "pdf-mut23h2w-345",
    "Elle traite les trois premières preuves de la longitude lunaire (adillat ṭūl al-qamar).",
    "Leçon 9",
    "أدلة طول القمر، وهي القيم المقررة لفرق موقع القمر الوسطي عن المرئي: الدليل الأول (مرتبط بمركز الشمس)، والثاني (مرتبط بمركز القمر وفضله)، والالثالث (مرتبط ببعد القمر عن الشمس).\n" + BAL,
    [("La multiplication des corrections lunaires",
      "Le mouvement lunaire, très irrégulier, exige des corrections multipliées : chaque dalīl est une équation partielle. Le premier est rattaché au markaz solaire ; le deuxième à l'anomalie lunaire propre (le markaz du cœur et son excès) ; le troisième à l'élongation lune-soleil — l'écart angulaire entre les deux astres, l'équivalent dans ce système de l'évection ptolémaïque."),
     ("La somme algébrique",
      "La somme algébrique des preuves constitue l'équation totale de la lune — plus forte que celle du soleil, reflétant la plus grande irrégularité du mouvement lunaire. Doctrine : le système des cinq dalīl est le cœur technique du livre — là où la tradition marocaine a stabilisé ses coefficients à la minute près. Les tables et coefficients d'al-ʿAlamī restent à recopier.")],
    ["dalīl : équations partielles de la longitude lunaire — trois premières liées au soleil, à l'anomalie, à l'élongation.",
     "Somme algébrique = équation totale de la lune, plus forte que celle du soleil.",
     "Le système des cinq dalīl : le cœur technique du livre."]))
L.append(lesson(BOOK, "pdf-mut23h2w-346",
    "Elle achève les preuves lunaires par les quatrième et cinquième dalīl.",
    "Leçon 10",
    "إتمام أدلة القمر بالدليلين الرابع والخامس، وهما تعديلات تقرر قيمة معينة تزيد أو تنقص على حسب محل القمر من مداره.\n" + BAL,
    [("Les quatrième et cinquième preuves",
      "Corrections complémentaires : elles ajoutent ou retranchent une valeur déterminée selon la position de la lune dans son orbite — les variations annuelles et les réductions de termes. Totalisées aux trois premières, elles donnent l'équation totale de la lune (al-muqawwam) qui servira à la leçon suivante."),
     ("La précision de la tradition",
      "Les savants du mīqāt marocain avaient stabilisé ces coefficients à la minute près ; la suite de l'année applique cette équation totale à la position moyenne pour obtenir la longitude vraie de la lune. Doctrine : la précision des coefficients n'est pas un raffinement de scribe — c'est ce qui a permis aux comités de visibilité de préparer leurs grilles avec confiance.")],
    ["dalīl 4 et 5 : variations annuelles et réductions de termes selon la position lunaire.",
     "Total des cinq dalīl = al-muqawwam — l'équation totale appliquée à la position moyenne.",
     "Coefficients stabilisés à la minute près par la tradition marocaine."]))
L.append(lesson(BOOK, "pdf-mut23h2w-347",
    "Elle traite l'équation vraie totale de la lune et la distance absolue (buʿd muṭlaq).",
    "Leçon 11",
    "مقوم القمر الحقيقي: جمع الأدلة وتطبيقها على المحل الوسطي فينتج المحل الحقيقي. والبعد المطلق: الفرقة العددية بين موقعي الشمس والقمر المرئيين على الدرجات، دون اعتبار جهة التقدم أو التأخر.\n" + BAL,
    [("L'équation vraie totale de la lune",
      "La somme des cinq dalīl appliquée à la position moyenne produit la longitude vraie de la lune — la donnée maîtresse de l'année. C'est la troisième étape du schéma régulateur achevée : la position lunaire est enfin calculable à chaque instant."),
     ("La distance absolue (al-buʿd al-muṭlaq)",
      "L'écart numérique en degrés sexagésimaux entre les positions vraies du soleil et de la lune, sans égard au sens (que la lune devance ou suive le soleil). C'est le premier produit utilisable des huit leçons précédentes : la distance soleil-lune vraie au coucher du soleil sera l'une des entrées décisives du jugement sur le croissant (leçon 22). Doctrine : de la position moyenne à la distance vraie — l'année a déjà traversé la moitié de la chaîne.")],
    ["Somme des cinq dalīl appliquée à la position moyenne = longitude vraie de la lune.",
     "buʿd muṭlaq : écart en degrés entre les positions vraies du soleil et de la lune, sans égard au sens.",
     "Premier produit utilisable — entrée décisive du jugement du croissant (leçon 22)."]))
L.append(lesson(BOOK, "pdf-mut23h2w-348",
    "Elle traite l'heure de la conjonction (sāʿat al-ijtimāʿ) et sa fraction.",
    "Leçon 12",
    "استخراج ساعة الاجتماع: وهي لحظة اقتران الشمس والقمر في الطول؛ والجزء من الساعة: ما يحتاجه القمر ليغيب بعد الشمس بالفرق الموجود بينهما، يستخرج بقسمة البعد المطلق على حركة القمر في الساعة.\n" + BAL,
    [("L'heure de la conjonction",
      "L'instant où le soleil et la lune s'accouplent en longitude — le vrai début astronomique du mois lunaire. La conjonction n'est pas le croissant : c'est le moment du calcul à partir duquel se mesure tout le reste."),
     ("La fraction de l'heure (juzʾ al-sāʿa)",
      "Le temps que la lune, après la conjonction, met à se coucher après le soleil — obtenu en divisant la distance absolue par la vitesse horaire de la lune (le taux de mouvement). C'est une des entrées fondamentales du jugement de visibilité : un croissant n'apparaît que si le séjour lunaire après le coucher solaire dépasse un seuil que la tradition a mesuré. Les valeurs exactes du manuel restent à recopier.")],
    ["sāʿat al-ijtimāʿ : l'accouplement soleil-lune en longitude — le vrai début astronomique du mois.",
     "juzʾ al-sāʿa : distance absolue ÷ vitesse horaire lunaire — le temps de séjour après le coucher solaire.",
     "Un croissant n'apparaît que si le séjour dépasse le seuil mesuré par la tradition."]))

pose_lessons(BOOK, L)
