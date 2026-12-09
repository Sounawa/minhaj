#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R806 — fikr-islami-tanawi-3, poses A : leçons 1-5 (55-59).
L01 = intro OFFICIELLE du manuel (texte réel extrait du champ intro du JSON) ;
L02-L05 = IA-4, compositions ancrées Qushayrī/Ibn Khaldūn, balisées honnêtement."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "fikr-islami-tanawi-3"
BAL = "[النص الرسمي من الكتاب المدرسي في انتظار توفُّره — العرض هنا مؤلَّف تعليميًا مقوَّم بنصوص التراث المعتمدة (الرسالة القشيرية، قواعد الزروق، رسائل الدرقاوي، مقدمة ابن خلدون)]"
L = []

L.append(lesson(BOOK, "pdf-mut23h2p-55",
    "Présentation officielle du manuel (texte réel du livre — champ intro du JSON).",
    "Leçon 1",
    "الحمد لله رب العالمين، والصلاة والسلام على النبي الأمين، وعلى آله وأصحابه أجمعين، وعلى من تبعهم بإحسان إلى يوم الدين.\n"
    "أبناءنا التلاميذ، بناتنا التلميذات: يسعدنا أن نقدم لكم كتاب مادة الفكر الإسلامي للسنة الثالثة من التعليم الثانوي العتيق، الذي يتناول موضوع «التصوف الإسلامي» على طريقة الإمام أبي القاسم الجنيد البغدادي (ت: 298هـ)، الذي يعتبر ثابتا من الثوابت الدينية للمملكة المغربية، وقد حرصنا على تأسيس المادة المعرفية للكتاب على أهم مصادر التصوف التي تبين نصاعته، وإشراقه، وصفاءه، وقوته، وتبرز سر انتشاره وامتداده في العالم، وبذلنا وسعنا في اعتماد عيون تراث التصوف الإسلامي بما يقتضيه المقام.\n"
    "وعززنا بناءه العلمي المتين بدعائم تربوية وتعليمية، تقريبًا لمضمون التصوف الإسلامي لأبنائنا، مراعين ما تم اكتسابه من معارف سابقة في الفكر الإسلامي خاصة، والعلوم الأخرى عامة.\n"
    "وبناء الدروس: عنوان، أهداف، تمهيد، نص انطلاق، شروح، تحليل، تقويم، استثمار، إعداد قبلي.",
    [("Le livre et son objet",
      "La présentation officielle du manuel (texte réel du livre) : la matière Pensée islamique de la troisième année traite du « soufisme islamique » à la manière de l'imam Abū l-Qāsim al-Ǧunayd al-Baġdādī (m. 298 H.) — considéré comme une constante religieuse du Royaume du Maroc. La matière de savoir du livre est fondée sur les sources les plus importantes du soufisme, qui en manifestent la limpidité, l'éclat, la pureté et la force, et le secret de sa diffusion dans le monde ; les fleurons de l'héritage soufi sont puisés conformément à ce qu'exige le propos."),
     ("L'assise pédagogique",
      "L'édifice scientifique est consolidé par des assises éducatives et pédagogiques, tenant compte des acquis antérieurs de la matière et des autres sciences. La structure de chaque leçon : titre, objectifs, tamhīd problématisant, texte de départ, explications, analyse, évaluation, exploitation (istiṯmār), préparation préalable — le gabarit d'apprentissage de toute l'année.")],
    ["Objet du livre : le soufisme islamique à la manière de Junayd (m. 298 H.) — constante religieuse du Royaume.",
     "Fondé sur les sources majeures du taṣawwuf — limpidité, éclat, pureté, force.",
     "Gabarit des leçons : titre, objectifs, tamhīd, texte de départ, analyse, évaluation, istiṯmār, préparation."]))
L.append(lesson(BOOK, "pdf-mut23h2p-56",
    "Elle introduit le soufisme (ṭṣawwuf) et la science du soufisme : lexique et définitions.",
    "Leçon 2",
    "التصوف لغة: مخفف من صوف، وأهله يتسمون بالصوفية. واصطلاحًا كما قال الجنيد: الدخول في كل خلق سنّي والخروج من كل خلق دنيّ. وعرفه بعضهم: صفاء السرائر من علائق البشر. وعلم التصوف: العلم الذي يبحث في أحوال القلوب ومقامات السالكين إلى الله تعالى؛ وموضوعه الله تعالى من حيث تزكية القلوب إليه؛ وفضله شريف لأنه يتصل بأشرف المعارف.\n" + BAL,
    [("Le mot et le terme",
      "Le taṣawwuf — les maîtres le rattachent au ṣūf (la laine) dont les premiers cheminants portaient la robe, d'où le nom de ṣūfiyya. En technique, la définition de Junayd qui est l'axe du manuel : « entrer dans tout caractère noble et sortir de tout caractère vil » ; d'autres : la pureté des intérieurs dégagée des attaches humaines — la libération de l'asservissement de la nature basse."),
     ("La science du soufisme",
      "La science du taṣawwuf est celle qui examine les états des cœurs et les stations des cheminants vers Dieu. Son sujet : Dieu en tant que cible de la purification des cœurs vers Lui ; sa noblesse tient à la noblesse de son objet — c'est la méthode par laquelle l'homme se débarrasse des défauts et s'orne des vertus pour parvenir à l'état de l'approche (qurb). Composition ancrée sur les dībājas canoniques de la discipline (Qushayrī, ʿAwārif) — le libellé exact du manuel reste à recopier.")],
    ["taṣawwuf : de ṣūf (la laine) — définition de Junayd : entrer dans tout caractère noble, sortir de tout caractère vil.",
     "Science du soufisme : les états des cœurs et les stations des cheminants vers Dieu.",
     "Sujet : Dieu cible de la purification des cœurs — noblesse du savoir attachée à la noblesse de l'objet."]))
L.append(lesson(BOOK, "pdf-mut23h2p-57",
    "Les dix principes de la science du soufisme (1) : ḥadd, mawḍūʿ, masāʾil, faḍl.",
    "Leçon 3",
    "المبادئ العشرة — الجزء الأول: الحد، والموضوع، والمسائل، والفضل.\n"
    "حده: كما قال الجنيد، الدخول في كل خلق سنّي والخروج من كل خلق دنيّ. وموضوعه: القلب وأحواله، فهو مجال هذه العلم. ومسائله: التطهير والتحلية والتجلية، والأحوال والمقامات، وكشف المنازل والوقفات. وفضله: الاتصال بأشرف المعارف، لأنه يعني تزكية القلوب إلى الله.\n" + BAL,
    [("Les dix principes — première tranche",
      "La grille des dix principes (al-mabādī al-ʿashara) ouvre par quatre entrées : la définition (ḥadd) — celle que fixe le verbe de Junayd, adopter tout caractère noble après délaissement du vil ; le sujet (mawḍūʿ) — le cœur et ses états, l'organe de la science ; les questions (masāʾil) — les procédures de dépouillement (takhliya), d'ornement (taḥliya), de dévoilement (tajallī), les états et les stations, l'exposé des demeures du chemin et des arrêts ; l'excellence (faḍl) — la connexion avec le savoir le plus noble, car elle concerne la purification des cœurs vers Dieu."),
     ("La méthode de la grille",
      "Ce découpage est le format standard du muqaddima des sciences religieuses — celui de la Muqaddima d'Ibn Khaldūn et des dībājas de la discipline ; le manuel le détaille avec textes de départ et analyse. Les trois tranches suivantes (leçons 4-5) complètent la grille jusqu'à la carte complète de la science. Libellé exact du manuel à recopier.")],
    ["Dix principes ; première tranche : ḥadd, mawḍūʿ, masāʾil, faḍl.",
     "Sujet : le cœur et ses états ; questions : takhliya, taḥliya, tajallī, aḥwāl/maqāmāt, demeures du chemin.",
     "Format standard du muqaddima — Ibn Khaldūn et les dībājas de la discipline."]))
L.append(lesson(BOOK, "pdf-mut23h2p-58",
    "Les dix principes (2) : nisba (relation), mustamad (origine), ḥukm (statut).",
    "Leçon 4",
    "الجزء الثاني: النسبة، والمستمد، والحكم.\n"
    "نسبته إلى غيره من العلوم: يخرج من الكتاب والسنة كما يخرج الفقه، ومن اللغة، وله صلة بالفلسفة من حيث التفكير وعلم الكلام من حيث الاعتقاد. ومستمده: الكتاب والسنة أولا، ثم أقوال أعلامه كالجنيد والغزالي والقشيري وزروق. وحكمه عند أهله: فرض عين باعتبار تزكية القلوب الواجبة، ومن العلماء من حكم بفضليته مع لزوم أصل التطهير.\n" + BAL,
    [("La relation (nisba) et l'origine (mustamad)",
      "Deuxième tranche. La relation : le soufisme sort du Livre et de la Sunna comme le fiqh — sa matière y est puisée et ses règles adossées aux textes révélés ; il a aussi des ponts avec la langue dans la lecture des textes, avec la philosophie comme méthode de réflexion, avec le kalām en matière de croyance. L'origine : ses sources — le Coran et la Sunna en tête, puis les dits des maîtres : Junayd, Ghazālī, Qushayrī, Zarrūq (l'auteur des Qawāʿid)."),
     ("Le statut (ḥukm)",
      "Statut chez les siens : obligation individuelle (farḍ ʿayn) du côté de la purification des cœurs — tout musulman est tenu de la tazkiya de son âme ; certains savants le rangent au rang du méritoire mais l'obligation de l'assainissement de l'âme demeure en tous les cas. Doctrine du manuel : la tazkiya n'est pas un supplément pieux — c'est un devoir personnel dont la voie est encadrée par la sharīʿa. Libellé exact à recopier.")],
    ["nisba : sort du Livre et de la Sunna comme le fiqh ; ponts avec la langue, la philosophie, le kalām.",
     "mustamad : Coran et Sunna en tête, puis les dits des maîtres (Junayd, Ghazālī, Qushayrī, Zarrūq).",
     "ḥukm : farḍ ʿayn comme purification obligatoire — au minimum une obligation d'assainissement de l'âme."]))
L.append(lesson(BOOK, "pdf-mut23h2p-59",
    "Les dix principes (3) : noms de la science, fondateur, écrivains — la grille complète.",
    "Leçon 5",
    "الجزء الثالث — تمت المبادئ العشرة: أسماؤه، وواضعه، ومن ألّف فيه.\n"
    "من أسمائه: علم الأحوال، علم القلوب، وعند المتأخرين: علم الكشف، علم الأخلاق. وواضعه ومن جمعه: أبو القاسم القشيري في رسالته، وأبو حامد الغزالي في إحيائه، والسهروردي في عوارفه، وزروق في قواعده. ومن ألّف فيه: أعلام المشرق والمغرب منذ القرون الأولى — وقد قاموا بالتأليف في الرسائل والمصنفات حتى صاروا مكتبة العلم.\n" + BAL,
    [("Noms, fondateur, écrivains — la grille bouclée",
      "Troisième tranche, qui complète les dix : les noms de la science — science des états (ʿilm al-aḥwāl), science des cœurs (ʿilm al-qulūb), chez les tardifs science du dévoilement (kashf) et science des mœurs (akhlāq) ; son fondateur et ses compilateurs — le chemin d'Abū l-Qāsim al-Qushayrī avec sa Risāla (forme princeps de la discipline), l'Iḥyāʾ de Ghazālī (la somme où le fiqh est réveillé par la réforme de l'intérieur), les ʿAwārif de Suhrawardī, et au Maghreb la chaîne des maîtres jusqu'à Zarrūq et ses Qawāʿid."),
     ("La carte complète de la discipline",
      "Les écrivains : tous les auteurs de traités et d'épîtres depuis les premiers siècles — leurs œuvres forment la bibliothèque de la science (la leçon 24 détaille les titres). Avec ce volet, la grille des dix principes est bouclée : l'élève garde la carte complète de la discipline — définition, sujet, questions, excellence, relation, origine, statut, noms, fondateur, écrivains. Libellé exact à recopier.")],
    ["Noms : ʿilm al-aḥwāl, ʿilm al-qulūb ; chez les tardifs : kashf, akhlāq.",
     "Fondateurs-compilateurs : Qushayrī (Risāla), Ghazālī (Iḥyāʾ), Suhrawardī (ʿAwārif), Zarrūq (Qawāʿid).",
     "Grille des dix principes bouclée — la carte complète de la science du taṣawwuf."]))

pose_lessons(BOOK, L)
