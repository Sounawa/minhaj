#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R806 — fikr-islami-tanawi-3, poses C : leçons 12-17 (66-71).
L12 Darqāwī : html ar de l'IA-4 corrompu (« الخليجة على الدمام ») — réécrit proprement
sur les faits fermes (1160-1239 H./1746-1823, Rasā'il, chaîne via ʿAlī al-Jamal)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "fikr-islami-tanawi-3"
BAL = "[النص الرسمي من الكتاب المدرسي في انتظار توفُّره — العرض هنا مؤلَّف تعليميًا مقوَّم بنصوص التراث المعتمدة (الرسالة القشيرية، قواعد الزروق، رسائل الدرقاوي، مقدمة ابن خلدون)]"
L = []

L.append(lesson(BOOK, "pdf-mut23h2p-66",
    "Elle traite le shaykh Aḥmad Zarrūq — le pivot maghrébin.",
    "Leçon 12",
    "أبو العباس أحمد بن أحمد زروق البرنوصي الفاسي (846هـ-899هـ): إمام الشاذلية في المغرب، صاحب «قواعد التصوف» التي أعّد فيها تأصيل الطريقة الشاذلية الزروقية. ومن سنن تأصيله: الجمع بين الفقه والتصوف جمعًا منهجيًا — فلا تصوف بلا فقه ولا فقه بلا حال.\n" + BAL,
    [("Le pivot maghrébin",
      "Abū l-ʿAbbās Aḥmad ibn Aḥmad al-Barnūsī al-Fāsī, dit Zarrūq (846-899 H.) : imam de la Shādhiliyya au Maroc puis en Libye (Misrata), où il est enterré. Son œuvre principale : les Qawāʿid al-taṣawwuf (les règles du soufisme), le manuel canonique des règles de voie maghrébines — chaque qāʿida est une maxime de conduite (ṣulūk)."),
     ("La règle de l'assemblage",
      "Nombre de ses Qawāʿid portent la règle de l'assemblage sharīʿa/ḥaqīqa : la connaissance du taṣawwuf n'est valable que dans la mesure où elle est guidée par le fiqh — pas de taṣawwuf sans fiqh, et pas de fiqh sans état (ḥāl). L'exigence que le manuel transpose au discours scolaire. Zarrūq est la preuve historique que le taṣawwuf sunnite, dès le XVe siècle, est chez lui au Maroc. Libellé exact à recopier.")],
    ["Zarrūq (846-899 H.) : imam de la Shādhiliyya au Maroc puis à Misrata (Libye).",
     "Qawāʿid al-taṣawwuf : le manuel canonique des règles de voie maghrébines.",
     "Règle maîtresse : le taṣawwuf guidé par le fiqh — pas de voie hors de la loi."]))
L.append(lesson(BOOK, "pdf-mut23h2p-67",
    "Elle traite le shaykh al-ʿArabī al-Darqāwī — la voie populaire.",
    "Leçon 13",
    "العربي بن أحمد الدرقاوي (1160هـ-1239هـ/1823م): مؤسس الطريقة الدرقاوية الشاذلية، من قبيلة بني زروال، وأخذ عن الشيخ علي الجمل العماري؛ رسائله «راسائل الدرقاوي» مشهورة بتحضير المريد وتنقيته وتوجيهه إلى الإخلاص واليقين. ومن نوادر قوله في التربية: التأكد على الذكر والفقر والصدق.\n" + BAL,
    [("Le fondateur de la Darqāwiyya",
      "Al-ʿArabī ibn Aḥmad al-Darqāwī (1160-1239 H. / 1746-1823), du douar des Beni Zerwal, élève de ʿAlī al-Jamal al-ʿAmrānī : fondateur de la Darqāwiyya, la branche shādhilite qui essaima au Maghreb et au Machreq. Ses lettres : les Rasā'il al-darqāwiyya — recueil d'enseignements aux disciples, fameux par leur ton direct et leur exigence de sincérité ; la « petite épître » est le texte que chaque murīd apprend en premier."),
     ("La voie du fuqara",
      "Sa voie : le dhikr (parole de rappel), la sérénité et l'effacement du moi, la pauvreté (faqr) assumée comme honneur — la Darqāwiyya reste aujourd'hui l'une des grandes chaînes vivantes du taṣawwuf sunnite, dont est issue la ʿAlawiyya du XXe siècle (leçon 9). Les précisions régionales exactes du manuel (douars, circonscriptions) restent à recopier — elles peuvent varier selon l'édition.")],
    ["al-Darqāwī (1160-1239 H./1746-1823) : fondateur de la Darqāwiyya, élève de ʿAlī al-Jamal.",
     "Rasā'il al-darqāwiyya : enseignements directs aux disciples — la « petite épître » en premier.",
     "Voie du dhikr, de la sérénité et du faqr — une grande chaîne vivante, mère de la ʿAlawiyya."]))
L.append(lesson(BOOK, "pdf-mut23h2p-68",
    "Elle traite les états spirituels (aḥwāl) et les stations (maqāmāt) — listes canoniques de Qushayrī.",
    "Leçon 14",
    "المقامات أبواب المجاهدة: التوبة، والورع، والزهد، والفقر، والصبر، والشكر، والتوكل، والرضا — وقد ضرب المتأخرون إليها المحبة والمعرفة. والمقام مكسب يقتضيه السالك بمجاهدة، فمن مصادر التزكية. أما الأحوال فمواهب لا مكاسب: القبض، والبسط، والخوف، والرجاء، والشوق، والأنس، والاطمئنان، والمشاهدة، واليقين. وقد فرق القشيري بينهما: المقام يحصل بإحراز، والحال يُصبّ من الله — لا يقدر عليه السالك.\n" + BAL,
    [("Les stations (maqāmāt) — le prix de l'effort",
      "Les maqāmāt : stations de la mujāhada (l'effort) — la série classique selon Qushayrī : tawba (retour), waraʿ (scrupule), zuhd (détachement), faqr (pauvreté), ṣabr (patience), shukr (gratitude), tawakkul (confiance), riḍā (agrément) ; les tardifs y ajoutent maḥabba (amour) et maʿrifa (connaissance). La maqām s'acquière par acharnement — elle est le prix de la purification (muktasab)."),
     ("Les états (aḥwāl) — la grâce descendue",
      "Les aḥwāl au contraire sont des dons (mawāhib) que Dieu déverse : qabḍ (resserrement), basṭ (expansion), khawf (crainte), rajāʾ (espérance), shawq (désir ardent), uns (intimité), iṭmiʾnān (sérénité), mushāhada (vision), yaqīn (certitude). La distinction canonique de Qushayrī : la maqām est acquis par l'effort, le ḥāl est grâce descendue — le cheminant ne peut le produire, seulement l'accueillir. Libellé exact à recopier.")],
    ["maqāmāt (Qushayrī) : tawba, waraʿ, zuhd, faqr, ṣabr, shukr, tawakkul, riḍā — acquis par l'effort.",
     "aḥwāl : qabḍ, basṭ, khawf, rajāʾ, shawq, uns, iṭmiʾnān, mushāhada, yaqīn — dons de Dieu.",
     "Distinction canonique : la maqām est muktasab, le ḥāl est descendu — nul ne le produit."]))
L.append(lesson(BOOK, "pdf-mut23h2p-69",
    "Elle traite les saints (awliyāʾ) et les grâces extraordinaires (karāmāt).",
    "Leçon 15",
    "أولياء الله: قال تعالى «ألا إن أولياء الله لا خوف عليهم ولا هم يحزنون * الذين آمنوا وكانوا يتقون» (يونس 62-63). والولي: من حفظ شريعة الله وعمل بها. والكرامة: أمر خارق للعادة يظهر على يد الولي من غير ادعاء، فمن ادعى كرامة فقد أخذ عنها. والكرامة حق، ومنها كرامة القلوب — بل أعلاها.\n" + BAL,
    [("Les awliyāʾ — les proches de Dieu",
      "Le verset d'ancrage : « les proches de Dieu, nulle crainte sur eux ni tristesse ; ceux qui ont cru et ont été pieux » (Yūnus 62-63) — la définition est dans le verset lui-même : foi et piété. Le walī est celui qui garde la loi et l'accomplit ; la walāya est le fruit de la proximité par l'obéissance, non un titre que l'on se donne."),
     ("Les karāmāt — faveurs, non prétentions",
      "La karāma : un extraordinaire qui apparaît par les mains d'un walī sans prétention prophétique — le prophète a le muʿjiza (signe de vérité prophétique), le walī la karāma (faveur discrète) ; quiconque prétend la karāma par soi-même est déchu — c'est un canal de la grâce, non un droit ni un spectacle. Forme haute de la tradition : la karāma du cœur (l'intériorité purifiée) est supérieure aux karāmāt sensibles. Structure de cours inspirée du bāb al-karāmāt de la Risāla qushayriyya — libellé exact à recopier.")],
    ["Yūnus 62-63 : le walī = celui qui croit et craint — la walāya par l'obéissance, pas un titre.",
     "karāma : faveur extraordinaire chez le walī, sans prétention — le muʿjiza est propre au prophète.",
     "La plus haute karāma : celle du cœur purifié, au-delà des prodiges sensibles."]))
L.append(lesson(BOOK, "pdf-mut23h2p-70",
    "Elle traite le maître spirituel (shaykh) et le disciple (murīd).",
    "Leçon 16",
    "الشيخ: من كملت طريقه واقتدى بالشرع في تعليمه ومعاملته؛ والمريد: المعتمد على الشيخ لبلوغه الطريق. وشروط الشيخ: العلم، والتقوى، والإخلاص، والإذن المأذون به عن من قبله. وشروط المريد: إخلاص النية، واستعداد القلب، وإقامة الأدب مع الشيخ والإخوان. وعقد العهد: الاعتماد والأدب مع الشيخ على سلسلة متصلة بالنبي ﷺ.\n" + BAL,
    [("Les conditions du shaykh",
      "Le shaykh : celui dont la voie s'est accomplie et qui conduit sa guidance selon la loi. Conditions : science, taqwā, ikhlāṣ, et la permission (idhn) — l'autorisation donnée par son propre maître dans la chaîne. Le manuel insiste sur la distinction maître/charlatan : celui qui dépasse la Loi n'est pas shaykh — la guidance qui s'affranchit de la sharīʿa est dévoiement, non voie."),
     ("Les conditions du murīd et le pacte",
      "Conditions du murīd : sincérité d'intention, disponibilité du cœur, tenue de l'adab envers le maître et les frères. Le pacte (ʿahd) : engagement sur une chaîne remontante au Prophète ﷺ — la chaîne remontante est la garantie de continuité de l'enseignement depuis la source. Doctrine : l'adab précède la voie — sans discipline de relation, le savoir et l'état ne se transmettent pas. Libellé exact à recopier.")],
    ["shaykh : voie accomplie + guidance selon la loi — conditions : science, taqwā, ikhlāṣ, idhn de sa propre chaîne.",
     "murīd : intention sincère, cœur disponible, adab envers le maître et les frères.",
     "ʿahd : engagement sur une chaîne remontante au Prophète ﷺ — celui qui dépasse la Loi n'est pas shaykh."]))
L.append(lesson(BOOK, "pdf-mut23h2p-71",
    "Elle traite le soufisme sunnite comme constante religieuse au Maroc.",
    "Leçon 17",
    "ثوابت المغرب الدينية: العقيدة الأشعرية، والمذهب المالكي، والتصوف الجنيد السني، وتزكية القلوب. كان التصوف الرفيق الدائم للمذهب على مر قرون المملكة — من الجزولة إلى الدارقاوية. واليوم: المجالس العلمية، ومجالس الذكر، والصيانة الملكية للشأن الديني.\n" + BAL,
    [("La constante religieuse",
      "Le soufisme sunnite fait partie des constantes religieuses du Royaume : ʿaqīda ashʿarite, madhhab mâlikite, taṣawwuf junaydien sunnite — les termes de l'édifice religieux marocain, aux côtés de la tazkiya comme discipline. Le titre même du livre (« le soufisme islamique à la manière de Junayd ») inscrit la matière dans ce cadre."),
     ("L'histoire et l'actualité",
      "Histoire : le taṣawwuf accompagne le fiqh à travers les siècles du Royaume, des cercles de la Jazūla (Dalāʾil al-khayrāt) jusqu'au grand essaimage des voies maghrébines — il n'a en général pas constitué la frange mais la sève du religieux marocain. Aujourd'hui : les conseils scientifiques, les majālis al-dhikr publics, l'encadrement royal de la chose religieuse — l'institutionnalisation de la constante. Libellé exact à recopier.")],
    ["Constantes religieuses du Royaume : ashʿarisme, mâlikisme, taṣawwuf junaydien sunnite, tazkiya.",
     "Le taṣawwuf accompagne le fiqh depuis des siècles — sève, non frange, du religieux marocain.",
     "Aujourd'hui : conseils scientifiques, majālis al-dhikr, encadrement royal."]))

pose_lessons(BOOK, L)
