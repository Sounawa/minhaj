#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R803 — qiraat-tanawi-3, poses C : pdf-mut23h2x-382 → 389 (leçons 16-23 : zawāʾid, activités 2,
notices biographiques, annexes composées)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "qiraat-tanawi-3"
L = []

L.append(lesson(BOOK, "pdf-mut23h2x-382",
    "Elle ouvre le dernier bāb des uṣūl : les yāʾ pléonastiques (bays 420-425).",
    "Leçon 16",
    "الأبيات 420-425 :\n" + bq([
        "420 - وَدُونَكَ يَاءَاتٍ تُسَمَّى زَوَائِدَا لأَنْ كُنَّ عَنْ خَطِّ المَصَاحِفِ مَعْزِلَا",
        "421 - وَتَثْبُتُ في الْحَالَيْنَ دُرَّا لَوَامِعاَ بِخُلْفٍ وَأُولَى النَّمْلِ حَمْزَةُ كَمَّلَا",
        "422 - وَفِي الْوَصْلِ حَمَّادٌ شَكُورٌ إِمَامُهُ وَجُمْلَتُهاَ سِتُونَ وَاثْنَانِ فَاعْقِلَا",
        "423 - فَيَسْرِي إِلى الدَّاعِ الْجَوَارِ المُنَادِ يَهْـ ـدِيَنْ يُؤْتِيَنْ مَعْ أَنْ تُعَلِّمَنِي وِلَا",
        "424 - وَأَخَّرْتَنِي الإِسْراَ وَتَتَّبِعَنْ سَما وَفي الْكَهْفِ نَبْغِيْ يَأْتِ فِي هُودَ رُفِّلَا",
        "425 - سَماَ وَدُعَاءِيْ فِي جَنَا حُلْوِ هَدْيِهِ وَفي اتَّبِعُونِيْ أَهْدِكُمْ حَقُّهُ بَلَا"]),
    [("Le texte du poème (bays 420-425)",
      "Les yāʾ dites pléonastiques (zawāʾid) sont ainsi nommées parce qu'absentes du tracé des muṣḥaf. Elles s'établissent dans les deux états (jonction et arrêt) ou dans l'un seulement, avec divergences nommées ; la première de la sourate des fourmis est stipulée par Ḥamza ; au waṣl, Ḥammād Shukr est l'imam de leur conduite. Statistique du poème : soixante-deux yāʾ au total — le nombre canonique. Séries nommées : yasrī, ad-dāʿi al-jawār, al-munādī, yahdiyanī, tuʾtīnī, an tuʿallimanī, akhkhartanī (al-Isrāʾ), tattabiʿan, nabghī (al-Kahf), dans Hūd — séries perlées ; duʿāʾī dans la douceur de son guide, ittabiʿūnī ahdikum."),
     ("La doctrine du chapitre",
      "Les zawāʾid sont l'inverse des yaʾāt al-iḍāfa : celles-ci sont écrites et divergent dans la lecture ; celles-là ne sont pas écrites et se prononcent selon les voies. L'élève retient le compte canonique (62), la règle des deux états, et les séries nominées qui en font la carte.")],
    ["zawāʾid : yāʾ prononcées mais absentes du tracé des muṣḥaf.",
     "Elles s'établissent aux deux états ou à l'un ; 62 yāʾ — le compte canonique.",
     "Au waṣl, Ḥammād Shukr est l'imam ; séries : yasrī, yahdiyanī, akhkhartanī, ittabiʿūnī..."]))
L.append(lesson(BOOK, "pdf-mut23h2x-383",
    "Deuxième volet des zawāʾid (bays 426-431).",
    "Leçon 17",
    "الأبيات 426-431 :\n" + bq([
        "426 - وَإِنْ تَرَنِيْ عَنْهُمْ تُمِدُّونَنِيْ سَماَ فَرِيقاً وَيَدْعُ الدَّاعِ هَاكَ جَناً حَلَا",
        "427 - وَفي الْفَجْرِ بِالْوَادِيْ دَناَ جَرَيَانُهُ وَفي الْوَقْفِ بِالْوَجْهَيْنِ وَافَقَ قُنْبُلاَ",
        "428 - وَأَكْرَمَنِيْ مَعْهُ أَهَانَنِ إِذْ هَدَى وَحَذْفُهُمَا لِلْمَازِنِيْ عُدَّ أَعْدَلَا",
        "429 - وَفي النَّمْلِ آتانِيْ وَيُفْتَحُ عَنْ أُوِلِيْ حِمىً وَخِلافُ الْوَقْفِ بَيْنَ حُلاً عَلَا",
        "430 - وَمَعْ كَالْجَوَابِ الْبَادِ حَقٌّ جَناَهُماَ وَفي الْمُهْتَدِ الإِسْرَا وَتَحْتُ أَخُو حُلَا",
        "431 - وَفي اتَّبَعَنْ فِي آلِ عِمْرَانَ عَنْهُمَا وَكِيدُونِ فِي الأَعْرَافَ حَجَّ لِيُحْمَلَا"]),
    [("Le texte du poème (bays 426-431)",
      "Cas : in taranī ʿanhum, tumiddūnanī — conduites partagées ; yadʿu ad-dāʿi — parure. Le wādī de al-Fajr où son flux s'approche ; à l'arrêt les deux voies s'accordent chez Qunbul. akramanī et ahānanī quand il a guidé — leur suppression est la plus juste chez le Māzinī. ātānī dans les fourmis, ouverte d'après les premiers de la ḥimā — divergence d'arrêt claire. kal-jawābi al-bād, al-muhtadī (al-Isrāʾ), taḥtu — frères de parure ; ittabaʿan dans Āl ʿImrān des deux, kīdūnī dans al-Aʿrāf."),
     ("La doctrine du chapitre",
      "Le poème avance par séries : chaque mot porte son site et sa conduite, et les lecteurs nommés (Qunbul, al-Māzinī) règlent les exceptions. L'élève retient les cas de suppression (akramanī, ahānanī chez le Māzinī) et la règle des deux états appliquée mot par mot.")],
    ["in taranī, tumiddūnanī, yadʿu ad-dāʿi : conduites partagées.",
     "akramanī et ahānanī : suppression chez le Māzinī — la plus juste.",
     "ātānī (an-Naml) ouverte d'après les premiers de la ḥimā ; kīdūnī (al-Aʿrāf) portée."]))
L.append(lesson(BOOK, "pdf-mut23h2x-384",
    "Troisième volet des zawāʾid (bays 432-437).",
    "Leçon 18",
    "الأبيات 432-437 :\n" + bq([
        "432 - بِخُلْفٍ وَتُؤْتُونِيْ بِيُوسُفَ حَقُّهُ وَفي هُودَ تَسْأَلْنِيْ حَوَارِيْهِ جَمَّلَا",
        "433 - وَتُخْزُونِ فِيهاَ حَجَّ أَشْرَكْتُمُونِ قَدْ هَدَانِ اتَّقُونِ يَا أُولِي اخْشَوْنِ مَعْ وَلَا",
        "434 - وَعَنْهُ وَخَافُونِ وَمَنْ يَتَّقِيْ زَكاَ بِيُوسُفَ وَافَى كَالصَّحِيحَ مُعَلَّلَا",
        "435 - وَفِي المُتَعَالِي دُرُّهُ وَالتَّلاًقِ وَالتْـ ـنَادِ دَرَا بَاغِيهِ بِالْخُلْفِ جُهِّلَا",
        "436 - وَمَعْ دَعْوَةَ الدَّاعِ دَعَانِي حَلاَ جَنا وَلَيْسَا لِقَالُونٍ عَنِ الْغُرِّ سُبَّلَا",
        "437 - نَذِيرِيْ لِوَرْشٍ ثُمَّ تُرْدِينِ تَرْجُمُو نِ فَاعْتَزِلُونِ سِتَّةٌ نُذُرِي جَلَا"]),
    [("Le texte du poème (bays 432-437)",
      "tuʾtūnī dans Yūsuf — son droit ; tasʾalnī dans Hūd — compagnon embelli ; tukhzūnī parmi elles ; ashraṭumūnī (ashraktumūnī), qad hadānī, ittaqūnī yā ulī al-ikhtiwān — série. khāfūnī et man yattaqī : conforme au texte sain, chaîne portée. al-mutaʿālī — sa perle ; at-talāqī, at-tanādī — divergence rapportée. daʿwatu ad-dāʿi, daʿānī — parure cueillie ; laysā pour Qālūn d'après les lumineux. nadhīrī chez Warsh, turdīnī, tarjumūn, iʿtazilūnī — les six de nudhūrī brillent."),
     ("La doctrine du chapitre",
      "La série des cas en -nī se déroule par sites coraniques : Yūsuf, Hūd, al-Aʿrāf, al-Muʾminūn... L'élève retient la méthode des séries et les lecteurs nommés (Qālūn, Warsh) qui portent les exceptions.")],
    ["tuʾtūnī (Yūsuf), tasʾalnī (Hūd), tukhzūnī : la série en -nī se déroule par sites.",
     "qad hadānī, ittaqūnī, khāfūnī : conforme au texte sain.",
     "nadhīrī chez Warsh ; laysā pour Qālūn — exceptions de lecteurs nommés."]))
L.append(lesson(BOOK, "pdf-mut23h2x-385",
    "Dernier volet des zawāʾid et clôture de tous les uṣūl de la Shāṭibiyya (bays 438-444).",
    "Leçon 19",
    "الأبيات 438-444 :\n" + bq([
        "438 - وَعِيدِيْ ثَلاَثٌ يُنْقِذُونِ يُكَذِّبُو نِ قَالَ نَكِيرِيْ أَرْبَعٌ عَنْهُ وُصِّلَا",
        "439 - فَبَشِّرْ عِبَادِي افْتَحْ وَقِفْ سَاكِناً يَدا وَوَاتَّبِعُونِي حَجَّ في الزُّخْرُفِ الْعَلَا",
        "440 - وَفي الْكَهْفِ تَسْأَلْنِيْ عَنِ الْكُلِّ يَاؤُهُ عَلَى رَسْمِهِ وَالْحَذْفُ بِالْخُلْفِ مُثِّلَا",
        "441 - وَفي نَرْتَعِيْ خُلْفٌ زَكاَ وَجَمِيعُهُمْ بِالإِثْبَاتِ تَحْتَ النَّمْلِ يَهْدِيَنِي تَلَا",
        "442 - فَهذِي أُصُولُ الْقَوْمِ حَالَ اطِّرَادِهاَ أَجَابَتْ بِعَوْنِ اللهِ فَانْتَظَمَتْ حُلَا",
        "443 - وَإِنِّي لأَرْجُوهُ لِنَظْمِ حُرُوفِهِمْ نَفَائِسَ أَعْلاَقٍ تُنَفِّسُ عُطَّلاَ",
        "444 - سَأَمِضي عَلَى شَرْطِي وَبِاللهِ أَكْتَفِي وَماَ خَابَ ذُو جِدٍّ إِذَا هُوَ حَسْبَلَا"]),
    [("Le texte du poème (bays 438-441)",
      "Cas finaux : ʿīdī (trois occurrences), yunqidhūnī, yukadhdhibūnī, qāla nakīrī (quatre). fabashshir ʿibādī au fatḥ et arrêt quiescent ; ittabiʿūnī dans az-Zukhruf ; tasʾalnī dans l'Antre — sa yāʾ pour tous selon son tracé, la suppression rapportée par divergence. nartaʿī divergence rapportée ; dans taḥta an-naml : yahdiyanī pour tous, avec établissement (ithbāt)."),
     ("Les bays d'adieu (442-444) et doctrine",
      "Puis les trois bays d'adieu du poème : « Voici les fondements des maîtres dans leur continuité — ils ont répondu par le secours de Dieu et se sont ordonnés en parure ; j'espère que ce collier de leurs lettres offrira des joyaux qui ouvrent la voie aux négligés ; je poursuivrai selon ma condition, me suffisant de Dieu — jamais ne perd l'homme sérieux quand Il est sa suffisance. » Le bāb des zawāʾid ferme les 444 bays du Ḥirz al-Amānī : toute la série des uṣūl de l'année est couverte.")],
    ["ʿīdī (×3), yunqidhūnī, yukadhdhibūnī, qāla nakīrī (×4) : cas finaux.",
     "tasʾalnī (al-Kahf) : yāʾ pour tous selon le tracé, suppression divergente ; yahdiyanī (taḥta an-naml) établie chez tous.",
     "Bays 442-444 : adieu du poème — les 444 bays de la Shāṭibiyya se referment sur les uṣūl."]))
L.append(lesson(BOOK, "pdf-mut23h2x-386",
    "Séance d'activités de consolidation de la seconde période (leçons 11 à 19).",
    "Leçon 20",
    "أنشطة تدعم وتثبت دروس الدورة الثانية: ياءات الإضافة وياءات الزوائد وخاتمة أصول القصيدة.\n"
    "ومن الأنشطة المقترحة في هذه الحصة:\n" + bq([
        "- تدوين قائمة مختارة من ياءات الإضافة (212) بأحكامها عند السبعة، وتصنيفها بالفتح والسكون والضم.",
        "- استخراج ياءات الزوائد (62) وبيان حالتي الوصل والوقف في نماذج مختارة.",
        "- قراءة الأبيات الختامية (442-444) وبيان موقعها من الخاتمة.",
        "- تلاوة ختامية للقصيدة بحضور المجموعة، مع بيان البوابات السبع المتداولة في العام."]),
    [("La place de la séance",
      "Seconde séance d'activités : consolidation des deux chapitres de la fin — les deux cent douze yāʾ de liaison et les soixante-deux yāʾ pléonastiques — et clôture du cursus de qirāʾāt de l'année. Le travail culmine dans la récitation finale du matn complet en présence, avec identification des cas nommés."),
     ("Exemples d'activités proposées",
      "Quatre familles d'exercices : dresser une liste choisie de yāʾ de liaison avec leurs jugements chez les sept et les classer par fatḥ, sukūn et ḍamm ; extraire des zawāʾid et montrer les deux états (jonction et arrêt) sur des cas choisis ; lire les bays d'adieu (442-444) et situer leur rôle dans la clôture du poème ; récitation finale de la Shāṭibiyya en présence du groupe, avec rappel des sept bāb de l'année. Les énoncés exacts du fascicule restent indisponibles — la séance est composée de travail.")],
    ["La séance consolide les deux chapitres finaux : 212 yāʾ de liaison et 62 zawāʾid.",
     "Récitation finale du matn complet — l'exercice-couronnement de l'année.",
     "Les énoncés officiels du fascicule restent à recopier (indisponible)."],
    "les exercices exacts du fascicule habous sont indisponibles (portail hors service) — la séance est composée à partir des chapitres du cours, à remplacer par les énoncés officiels."))
L.append(lesson(BOOK, "pdf-mut23h2x-387",
    "Elle donne les notices biographiques des deux savants du livre : ash-Shāṭibī et Ibn al-Qāṣḥ.",
    "Leçon 21",
    "ترجمة الإمام أبي القاسم الشاطبي (ت 590هـ) صاحب النظم، وترجمة الشارح أبي البقاء علي بن عثمان بن القاصح (ت 801هـ) صاحب «سراج القارئ المبتدي وتذكار المقرئ المنتهي»:\n" + bq([
        "الشاطبي: أندلسي، إمام في القراءات، عالم بالنحو والفروض، نظم حرز الأماني ووجه التهاني لتحقيق الطرق السبع - وهو الشاطبية المعروف، في نحو أربعمائة وأربع وأربعين بيتاً.",
        "ابن القاصح: أندلسي أيضاً، قرأ وأعطى، وصنف شرحاً ممتازاً للشاطبية سماه سراج القارئ المبتدي وتذكار المقرئ المنتهي - وهو الشارح المعتتمد في هذا المقرر."]),
    [("Abū l-Qāsim al-Shāṭibī (m. 590 H)",
      "Le poète du Ḥirz al-Amānī wa-wajh at-tahāniyya, dit la Shāṭibiyya — près de 444 bays (dits aussi 1173 par un autre décompte du poème élargi) qui fixent les lectures des sept imams selon leurs uṣūl. Grammairien, lecteur et prosateur andalou, il est le pôle vers lequel toute la discipline des qirāʾāt remonte dans ce cursus : chaque bāb de l'année se rapporte à son poème."),
     ("Abū l-Baqāʾ Ibn al-Qāṣḥ (m. 801 H) et doctrine de la double notice",
      "Son glossateur : Abū l-Baqāʾ ʿAlī ibn ʿUthmān Ibn al-Qāṣḥ, auteur du commentaire Ṣirāj al-qāriʾ al-mubtadī wa-tadhkār al-muqriʾ al-muntahī — la lampe du lecteur débutant et le mémorial du récitant achevé. C'est ce commentaire qui guide l'année, selon l'intro officielle du manuel. Doctrine de la double notice : le manuel clôt par ses deux savants — le poète et le commentateur — pour ancrer la mémoire du cours dans ses auteurs. Les détails exacts (dates, villes, chaînes détaillées) restent à recopier du fascicule officiel.")],
    ["al-Shāṭibī (m. 590 H) : auteur du Ḥirz al-Amānī (la Shāṭibiyya) — les lectures des sept en poème.",
     "Ibn al-Qāṣḥ (m. 801 H) : auteur du Ṣirāj al-qāriʾ — le commentaire qui guide l'année.",
     "La double notice clôt le manuel : le poète et le commentateur ancrent la mémoire du cours."],
    "détails exacts des notices (dates, villes, chaînes détaillées) à recopier du fascicule officiel (404) — la livraison de travail indique le décompte des bays (444 bays du ḥirz ; 1173 selon un autre décompte du poème élargi) sans trancher."))
L.append(lesson(BOOK, "pdf-mut23h2x-388",
    "Entrée de clôture : la liste officielle des sources et références du manuel.",
    "Leçon 22",
    "لائحة المصادر والمراجع — [المحتوى الرسمي في انتظار توفر الكتاب المدرسي الرسمي]",
    [("La bibliographie officielle",
      "Cette entrée porte la liste officielle des sources et références du manuel de qirāʾāt de la troisième année. Le portail officiel étant hors service et la copie du fascicule absente des dépôts vérifiés, le contenu exact de la bibliographie reste à recopier du fascicule dès son retour. Les sources déclarées du cours par la livraison de travail sont : le matn al-Hirz al-Amānī d'ash-Shāṭibī (le dernier tiers du poème, bays 343-444) avec le commentaire Ṣirāj al-Qāriʾ d'Ibn al-Qāṣḥ (m. 801 H), qui forme la matière des leçons 1 à 21.")],
    ["Entrée de clôture : bibliographie officielle du manuel.",
     "Sources déclarées : al-Hirz al-Amānī (bays 343-444) + Ṣirāj al-Qāriʾ (Ibn al-Qāṣḥ, m. 801 H).",
     "Contenu exact à recopier du fascicule officiel dès son retour."],
    "contenu de la bibliographie non disponible (fascicule 404) — repère posé, à recopier du fascicule officiel."))
L.append(lesson(BOOK, "pdf-mut23h2x-389",
    "Entrée de clôture : l'index des thèmes du manuel.",
    "Leçon 23",
    "هذا الفهرس:\n" + bq([
        "- باب مذاهبهم في الراءات (الدروس 1-3، الأبيات 343-358)",
        "- باب اللامات (4، الأبيات 359-364)",
        "- باب الوقف على أواخر الكلم (5-6، الأبيات 365-375)",
        "- باب الوقف على مرسوم الخط (7-9، الأبيات 376-386)",
        "- أنشطة الدعم والتثبيت (10)",
        "- ياءات الإضافة (11-15، الأبيات 387-419)",
        "- ياءات الزوائد وخاتمة أصول القصيدة (16-19، الأبيات 420-444)",
        "- أنشطة الدعم والتثبيت (20) وتراجم الأعلام (21) ولائحة المصادر والمراجع (22)"]),
    [("L'index des thèmes",
      "Le présent index reflète la structure du manuel — le dernier tiers de la Shāṭibiyya, bays 343-444 : les écoles au sujet des rāʾ, le chapitre des lām, l'arrêt sur les terminaisons des mots (rawm et ishmām), l'arrêt conforme au tracé du muṣḥaf — première période ; les yāʾ de liaison et les yāʾ pléonastiques avec la clôture des uṣūl du poème — seconde période ; deux séances d'activités encadrent les deux moitiés, la notice des deux savants couronne le livre, et la bibliographie le referme."),
     ("Lecture de l'index",
      "La progression suit le poème d'ash-Shāṭibī dans l'ordre de ses bāb, chaque chapitre traité sur ses bays numérotés avec ses cas nommés et ses divergences de chaînes. L'index sert de carte de révision : l'élève y retrouve la série des bāb, le rang des leçons et les comptes canoniques (212 yāʾ de liaison, 62 zawāʾid).")],
    ["L'index reflète le dernier tiers de la Shāṭibiyya (bays 343-444), bāb par bāb.",
     "Première période : rāʾ, lām, arrêts ; seconde : yāʾ de liaison, zawāʾid, clôture des uṣūl.",
     "Comptes canoniques à retenir : 212 yāʾ de liaison, 62 zawāʾid."]))

pose_lessons(BOOK, L)
