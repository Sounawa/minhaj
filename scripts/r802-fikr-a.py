#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R802 — fikr-islami-tanawi-2, poses A : les 6 leçons IA-4 de la partie 2, réattribuées PAR TITRE
(le mapping IA-4 était décalé de 1 : son « L07-L12 » correspond aux docIds 149-154)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "fikr-islami-tanawi-2"
L = []

L.append(lesson(BOOK, "pdf-mut23h2r-149",
    "Elle pose la question-cadre de tout le manuel : la relation entre la sagesse et la Loi.",
    "Leçon 8",
    "السؤال الجامع في هذا الكتاب: ما العلاقة بين الحكمة والشريعة؟\n" + bq([
        "لا تعارض بين الحكمة والشريعة؛ جعل ابن رشد الحكمة أخت الشريعة ورفيقتها، فكل واحد من العلمين يستهدف الحقيقة، والحقيقة لا تخالف الحقيقة بل تجيلها وتوافقها."]),
    [("La question-cadre du manuel",
      "La relation entre la sagesse (ḥikma) et la Loi (sharīʿa) traverse tout le livre. La ligne que la leçon retient — et qui est celle d'Ibn Rushd dans Faṣl al-maqāl — est qu'il n'y a pas de conflit entre les deux : « la vérité ne s'oppose pas à la vérité, elle lui ressemble et s'y accorde ». La shariʿa commande d'étudier la philosophie à ceux qui en ont la capacité, car la philosophie n'est que la recherche achevée de ce que la réflexion peut établir."),
     ("La doctrine pédagogique",
      "La philosophie n'est pas une présence étrangère dans la civilisation islamique : l'une ne supplante pas l'autre, et l'habile est celui qui sait garder les deux langages à leur place respective. Cette position ouvre la lecture des figures qui suivent — chaque philosophe du programme sera lu à l'aune de cette question.")],
    ["ḥikma et sharīʿa ne se contredisent pas : la vérité ressemble à la vérité.",
     "Ibn Rushd (Faṣl al-maqāl) : la shariʿa commande la philosophie à qui a la capacité.",
     "La question-cadre traverse tout le manuel et guide la lecture des figures."]))
L.append(lesson(BOOK, "pdf-mut23h2r-150",
    "Elle présente Abū Yūsuf al-Kindī, premier philosophe musulman de droit propre.",
    "Leçon 9",
    "أبو يوسف يعقوب بن إسحاق الكندي (ت نحو 252هـ):\n" + bq([
        "سمي فيلسوف العرب، من ميسور بغداد، اتصل بحركة الترجمة مباشرة. من مؤلفاته: الفلسفة الأولى. له نظرية في الحد الأعلى وأدلة على أن العالم حادث وأن الله وحده سبب له."]),
    [("La figure et les contributions",
      "Abū Yūsuf al-Kindī (m. c. 252 H / 866), le « philosophe des Arabes » : origine kūfienne, milieu abbasside, mise en rapport direct avec le mouvement de traduction. Contributions : les premières traductions-ajoutées de Platon et d'Aristote, l'ouvrage principal (Fī al-falsafa al-ūlā), l'intégration de la médecine et de la géométrie dans le système."),
     ("La doctrine clé",
      "Le monde est créé (ḥadath) et non éternel — position de filiation scripturaire qu'il argumente par l'impossibilité d'un infini actuel ; Dieu est la cause première du devenir. Doctrine de lecture : première philosophie musulmane de droit propre — al-Kindī ne traduit pas, il pense.")],
    ["al-Kindī (m. 866) : « philosophe des Arabes », lié au mouvement de traduction.",
     "Le monde est créé (ḥadath) : l'infini actuel est impossible — Dieu, cause première.",
     "Première philosophie musulmane de droit propre : il pense plus qu'il ne traduit."]))
L.append(lesson(BOOK, "pdf-mut23h2r-151",
    "Elle présente Abū Naṣr al-Fārābī, le Second Maître et fondateur de la philosophie politique islamique.",
    "Leçon 10",
    "أبو نصر محمد بن محمد الفارابي (ت 339هـ):\n" + bq([
        "الملقب المعلم الثاني، ولد بفاراب وسكن بغداد ودمشق وحلب. من كتبه: المدينة الفاضلة، السياسة المدنية، إحصاء العلوم. وضع نسقا من المفارقات التي تصدر عن الواجب الوجود، ومذهبه أن الفلسفة واحدة مع اختلاف الأسماء."]),
    [("La figure et les contributions",
      "Abū Naṣr al-Fārābī (m. 339 H / 950), « le Second Maître » : originaire de Fārāb (Turkestan), vivant entre Bagdad, Damas et Alep. Nommé ainsi par la tradition parce que son œuvre logique prolonge celle d'Aristote, « le Premier ». Contributions : le système des intelligences séparées qui émanent du Premier ; la cité vertueuse (al-Madīna al-fāḍila) comme site de la félicité collective ; la classification des sciences (Iḥṣāʾ al-ʿulūm) ; les écrits sur la musique."),
     ("La doctrine clé",
      "La philosophie est une seule, indépendante des noms des auteurs — position d'unité de la tradition péripatéticienne en tant que ligne. Son rôle : treillis sur lequel Ibn Sīnā monte ; sa cité vertueuse fonde la philosophie politique islamique, et sa classification des sciences fixe le plan des savoirs pour des siècles.")],
    ["al-Fārābī (m. 950) : « Second Maître », son œuvre logique prolonge celle d'Aristote.",
     "Le système des intelligences émanées ; la cité vertueuse comme site de la félicité.",
     "La philosophie est une seule, indépendante des noms des auteurs."]))
L.append(lesson(BOOK, "pdf-mut23h2r-152",
    "Elle présente Abū ʿAlī Ibn Sīnā — Avicenne, la figure centrale du programme.",
    "Leçon 11",
    "أبو علي الحسين بن عبد الله ابن سينا (ت 428هـ):\n" + bq([
        "ولد ببخارى، وله من المؤلفات: الشفاء، الإشارات والتنبيهات، القانون في الطب. نظرية الواجب والممكن: كل ما سوى الله فهو ممكن الوجود، والله واجب الوجود، ودليله لا يحتاج إلى الحركة."]),
    [("La figure et les contributions",
      "Abū ʿAlī Ibn Sīnā — Avicenne (m. 428 H / 1037), Boukhara : la plus haute figure de la tradition connue en Occident. Contributions : al-Shifāʾ (encyclopédie), al-Ishārāt wa-t-tanbīhāt (le testament de l'école), le Canon de la médecine (al-Qānūn fī ṭ-ṭibb)."),
     ("La doctrine clé",
      "La répartition de l'être en Nécessaire (wājib al-wujūd, qui est Dieu) et possible (mumkin, qui est tout le reste) — argument métaphysique qui devient la cellule mère de toute la philosophie islamique postérieure. La preuve du Nécessaire se fait sans recours au mouvement (différence avec Aristote) : le possible suppose un nécessaire par une chaîne causale finie. Doctrine de lecture : l'homme qui a changé la face de l'ontologie — après lui, Dieu n'est plus Dieu-moteur mais Être nécessaire.")],
    ["Ibn Sīnā (m. 1037) : al-Shifāʾ, al-Ishārāt, le Canon de la médecine.",
     "L'être se répartit en Nécessaire (Dieu) et possible (tout le reste).",
     "La preuve du Nécessaire se passe du mouvement — après lui, Dieu est Être nécessaire."]))
L.append(lesson(BOOK, "pdf-mut23h2r-153",
    "Elle présente Abū Ḥāmid al-Ġazālī, la Preuve de l'islam et l'examinateur des philosophes.",
    "Leçon 12",
    "أبو حامد محمد بن محمد الغزالي (ت 505هـ):\n" + bq([
        "ولد بطوس، وله: إحياء علوم الدين، تهافت الفلاسفة، مقاصد الفلاسفة. أحقن الإسلام من هراطقة ألفاظ الطبيعيين: أورد مسائل اختلِفت فيها الفلاسفة، وبعضها يستوجب التكفير، كقولهم بقدم العالم وبأنه لا يك علم الله تعالى إلا بالكليات."]),
    [("La trajectoire en deux temps",
      "Abū Ḥāmid al-Ghazālī (m. 505 H / 1111), Ṭūs : la « Preuve de l'islam ». Trajectoire en deux temps : d'abord le commentateur fidèle des philosophes (Maqāṣid al-falāsifa, distillation claire d'Ibn Sīnā) ; puis l'examinateur : Tahāfut al-falāsifa — vingt questions où les philosophes sont jugés, trois d'entre elles amenant le reproche grave (éternité du monde, science divine limitée aux universaux, négation de la résurrection corporelle)."),
     ("Les contributions et la doctrine",
      "Contributions majeures : la révision épistémologique du scepticisme (al-Munqidh), la refondation du savoir religieux (Iḥyāʾ ʿulūm ad-dīn). Doctrine : les philosophes se trompent par extrapolation — quand ils portent la certitude des lois naturelles au plan de Dieu. Position nuancée : al-Ghazālī n'interdit pas la philosophie — il disqualifie ses prétentions métaphysiques.")],
    ["al-Ghazālī (m. 1111) : Maqāṣid (commentateur) puis Tahāfut (examinateur).",
     "Trois questions graves : éternité du monde, science divine, résurrection corporelle.",
     "Il n'interdit pas la philosophie — il disqualifie ses prétentions métaphysiques."]))
L.append(lesson(BOOK, "pdf-mut23h2r-154",
    "Elle présente Abū al-Walīd Ibn Rušd — Averroès, le Grand Commentateur et défenseur de la philosophie.",
    "Leçon 13",
    "أبو الوليد محمد بن أحمد ابن رشد (ت 595هـ):\n" + bq([
        "قاضي قرطبة، وله: فصل المقال، تهافت التهافت، تلخيص كتب أرسطوطاليس. أحكم الجواب على تهافت الغزالي ودافع عن الفلسفة: فإنها واجبة لمن قدها الإطلاق، ولا تعارض بينها وبين الشرع."]),
    [("La trajectoire et les contributions",
      "Abū al-Walīd Ibn Rushd — Averroès (m. 595 H / 1198), Cordoue : le « Grand Commentateur ». Trajectoire : médecin, juge de Cordoue puis Séville, au service d'al-Manṣūr. Contributions : les commentaires de presque tout Aristote (petits, moyens, grands), le Faṣl al-maqāl (harmonie sagesse-Loi), le Tahāfut at-tahāfut (réfutation point par point d'al-Ghazālī, au nom d'une philosophie qui, explique-t-il, n'a jamais nié la résurrection ni limité la science divine)."),
     ("La doctrine clé",
      "La philosophie est obligatoire pour qui peut pratiquer la déduction ; la révélation ne se contredit jamais à l'intelligence ; les divergences apparentes se résolvent par l'interprétation. Le débat Ghazālī-Ibn Rushd est le sommet du manuel : deux génies, une question.")],
    ["Ibn Rushd (m. 1198) : commentaires d'Aristote, Faṣl al-maqāl, Tahāfut at-tahāfut.",
     "La philosophie est obligatoire pour qui peut déduire ; la révélation ne contredit pas l'intelligence.",
     "Le débat Ghazālī-Ibn Rushd : sommet du manuel — deux génies, une question."]))

pose_lessons(BOOK, L)
