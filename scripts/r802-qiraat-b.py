#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R802 — qiraat-tanawi-2, poses B : pdf-mut23h2v-289 → 295 (leçons 8-14, bays 220-261)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "qiraat-tanawi-2"
L = []

L.append(lesson(BOOK, "pdf-mut23h2v-289",
    "Elle clôt le chapitre du hamza unique par son dictionnaire de cas nominés (bays 220-225).",
    "Leçon 8",
    "الأبيات 220-225 :\n" + bq([
        "220 - وَمُؤْصَدَةٌ أَوْصَدَتْ يُشْبِهُ كُلُّهُ تَخَيَّرَهُ أَهْلُ الْأَدَاءِ مُعَلِّلَا",
        "221 - وَبَارِئِكُمْ بِالْهَمْزِ حَالَ سُكُونِهِ وَقَالَ ابْنُ غَلْبُونٍ بِيَاءٍ تَبَدَّلَا",
        "222 - وَوَالاَهُ فِي بِئْرٍ وَفِي بِئْسَ وَرْشُهُمْ وَفِي الذِّئْبِ وَرْشٌ وَالْكِسَائِي فَأَبْدَلَا",
        "223 - وَفِي لُؤْلُؤٍ فِي الْعُرْفِ وَالنُّكْرِ شُعْبَةٌ وَيَأْلِتْكُمُ الدُّورِي وَالْإِبْدَالُ يُجْتَلَا",
        "224 - وَوَرْشٌ لِئَلَّا وَالنَّسِيءُ بِيَائِهِ وَأَدْغَمَ فِي يَاءِ النَّسِيءِ فَثَقَّلَا",
        "225 - وَإِبْدَالُ أُخْرَى الْهَمْزَتَيْنِ لِكُلِّهِمْ إِذَا سَكَنَتْ عَزْمٌ كَآدَمَ أُوهِلَا"]),
    [("Les cas nominés (bays 220-225)",
      "Le mot du sceau (muʾṣada / awṣadat) se lit de la manière allégée par toute l'école — les lettres de la lecture y ressemblent, et les gens de l'adāʾ l'ont choisie. bāriʾakum garde sa hamza à la quiescence ; Ibn Ġalbūn la substitue par un yāʾ. Warsh réalise la hamza dans biʾr et biʾsa ; dans adh-dhiʾb, Warsh et al-Kisāʾī la substituent — la voyelle du mot règle la lettre de substitution. Pour luʾluʾ, Shuʿba la réalise dans le sens commun et le nom propre ; ad-Dūrī la convertit dans yaʾtikum. Warsh substitue la hamza par le yāʾ dans laʾallā et an-nasīʾ, et fusionne dans le yāʾ de an-nasīʾ avec appui. Le bay 225 pose une seconde substitution valable chez tous : quand une ʿazm quiescente précède — comme ādam."),
     ("La doctrine du chapitre",
      "Liste nominale plus règle du rang : le hamza ne garde sa pleine force qu'à la première place du mot ; à la quiescence, l'école choisit entre réalisation, substitution et fusion selon la voie et la voyelle. Le dictionnaire du poème — muʾṣada, bāriʾakum, biʾr, biʾsa, adh-dhiʾb, luʾluʾ, yaʾtikum, laʾallā, an-nasīʾ, ādam — fait la clef de la leçon.")],
    ["muʾṣada : lecture allégée choisie par toute l'école ; bāriʾakum garde la hamza (Ibn Ġalbūn : yāʾ).",
     "Warsh substitue dans adh-dhiʾb, laʾallā, an-nasīʾ ; réalise dans biʾr et biʾsa.",
     "Quand une ʿazm quiescente précède, la seconde hamza se substitue chez tous (ādam)."]))
L.append(lesson(BOOK, "pdf-mut23h2v-290",
    "Elle traite le transfert de la voyelle de la hamza à la quiescente précédente (bays 226-234).",
    "Leçon 9",
    "الأبيات 226-234 :\n" + bq([
        "226 - وَحَرِّكْ لِوَرْشٍ كُلَّ سَاكِنٍ آخِرٍ صَحِيحٍ بِشَكْلِ الْهَمْزِ وَاحْذِفْهُ مُسْهِلَا",
        "227 - وَعَنْ حَمْزَةٍ فِي الْوَقْفِ خُلْفٌ وَعِنْدَهُ رَوَى خَلَفٌ فِي الْوَصْلِ سَكْتًا مُقَلَّلَا",
        "228 - وَيَسْكُتُ فِي شَيْءٍ وَشَيْئًا وَبَعْضُهُمْ لَدَى اللَّامِ لِلتَّعْرِيفِ عَنْ حَمْزَةٍ تَلَا",
        "229 - وَشَيْءٌ وَشَيْئًا لَمْ يَزِدْ وَلِنَافِعٍ لَدَى يُونُسَ آلَانَ بِالنَّقْلِ نُقِّلَا",
        "230 - وَقُلْ عَادًا الْأُولَى بِإِسْكَانِ لَامِهِ وَتَنْوِينُهُ بِالْكَسْرِ كَاسِيهِ ظَلَّلَا",
        "231 - وَأَدْغَمَ بَاقِيهِمْ وَبِالنَّقْلِ وَصْلُهُمْ وَبَدْؤُهُمْ وَالْبَدْءُ بِالْأَصْلِ فُضِّلَا",
        "232 - لِقَالُونَ وَالْبَصْرِيِّ وَتُهْمَزُ وَاوُهُ لِقَالُونَ حَالَ النَّقْلِ بَدْءًا وَمَوْصِلَا",
        "233 - وَتَبْدَا بِهَمْزِ الْوَصْلِ فِي النَّقْلِ كُلِّهِ إِنْ كُنْتَ مُعْتَدًّا بِعَارِضِهِ فَلَا",
        "234 - وَنَقْلُ رِدًا عَنْ نَافِعٍ وَكِتَابِيَّهْ بِالْإِسْكَانِ عَنْ وَرْشٍ أَصَحُّ تَقَبِّلَا"]),
    [("Le texte du poème (bays 226-234)",
      "Chez Warsh, toute quiescente originale qui précède une hamza reçoit la voyelle de la hamza, et la hamza est supprimée avec adoucissement — c'est le naql, l'opération qui allège le mot. Le chapitre a ses bordures : chez Ḥamza, deux conduites à l'arrêt, et Khalaf rapporte le silence à la jonction ; certains rapportent le naql devant le lām de définition. Le mot ālāna se lit au naql selon Nāfiʿ dans al-Anbiyāʾ. Le mot ʿād al-ūlā : son lām est assourdi, son tanwīn porté par la kasra ; les autres lecteurs fusionnent et joignent au naql, l'origine restant préférée au commencement de la lecture. La wāw se hamzé chez Qālūn et al-Baṣrī ; Qālūn la hamzé au naql, au commencement comme à la jonction. Le poème commence par la hamza de liaison dans tout le naql, sauf si l'on s'appuie sur sa voyelle accidentelle. Le naql est un rejet chez Nāfiʿ et son scribe ; l'assourdissement selon Warsh est plus correct à accepter."),
     ("La doctrine du chapitre",
      "Le naql n'a d'empire que là où le mot le supporte — les exceptions du poème sont bordées mot par mot. La doctrine : la voyelle voyage de la hamza à la quiescente précédente, la hamza disparaît, et le mot gagne en légèreté ; le commencement et la jonction règlent les conduites.")],
    ["Warsh : la quiescente précédente prend la voyelle de la hamza, la hamza disparaît (naql).",
     "ālāna (al-Anbiyāʾ) au naql selon Nāfiʿ ; l'origine reste préférée au commencement.",
     "La hamza de liaison s'emploie dans tout le naql, sauf appui sur la voyelle accidentelle."]))
L.append(lesson(BOOK, "pdf-mut23h2v-291",
    "Elle ouvre le chapitre de l'arrêt de Ḥamza et Hishām sur le hamza (bays 235-238).",
    "Leçon 10",
    "الأبيات 235-238 :\n" + bq([
        "235 - وَحَمْزَةُ عِنْدَ الْوَقْفِ سَهَّلَ هَمْزَهُ إِذَا كَانَ وَسْطًا أَوْ تَطَرَّفَ مَنْزِلَا",
        "236 - فَأَبْدِلْهُ عَنْهُ حَرْفَ مَدٍّ مُسَكِّنًا وَمِنْ قَبْلِهِ تَحْرِيكُهُ قَدْ تَنَزَّلَا",
        "237 - وَحَرِّكْ بِهِ مَا قَبْلَهُ مُتَسَكِّنًا وَأَسْقِطْهُ حَتَّى يَرْجِعَ اللَّفْظُ أَسْهَلَا",
        "238 - سِوَى أَنَّهُ مِنْ بَعْدِ مَا أَلِفٌ جَرَى يُسَهِّلُهُ مَهْمَا تَوَسَّطَ مَدْخَلَا"]),
    [("Le texte du poème (bays 235-238)",
      "Chez Ḥamza à l'arrêt, la hamza est adoucie (tashīl) qu'elle soit médiale ou finale. Les gestes disponibles se trient : substitution par une lettre de prolongation quiescente (alif, wāw, yāʾ) selon la voyelle précédente ; ou transfert de la voyelle à la lettre précédente avec suppression totale de la hamza — jusqu'à ce que le mot revienne au plus léger. Le bay 238 borde une exception : quand la hamza suit un alif, Ḥamza l'adoucit quelle que soit sa position médiale."),
     ("La doctrine du chapitre",
      "À l'arrêt, la hamza perd le droit d'être pleine : l'école choisit entre l'adoucir, la substituer ou la supprimer selon l'aspect du mot. L'élève retient la gradation des gestes et l'exception de l'alif précédent.")],
    ["Ḥamza à l'arrêt : la hamza médiale ou finale s'adoucit.",
     "Deux gestes : substitution par lettre de prolongation, ou transfert de la voyelle avec suppression.",
     "Exception bordée : après un alif, Ḥamza adoucit quelle que soit la position."]))
L.append(lesson(BOOK, "pdf-mut23h2v-292",
    "Elle poursuit l'arrêt de Ḥamza et Hishām — substitution, fusion et la position de Hishām (bays 239-244).",
    "Leçon 11",
    "الأبيات 239-244 :\n" + bq([
        "239 - وَيُبْدِلُهُ مَهْمَا تَطَرَّفَ مِثْلُهُ وَيَقْصُرُ أَوْ يَمْضِي عَلَى الْمَدِّ أَطْوَلَا",
        "240 - وَيُدْغَمُ فِيهِ الْوَاوُ وَالْيَاءُ مُبْدَلَا إِذَا زِيدَتَا مِنْ قَبْلُ حَتَّى يُفَصَّلَا",
        "241 - وَيُسْمِعُ بَعْدَ الْكَسْرِ وَالضَّمِّ هَمْزَهُ لَدَى فَتْحِهِ يَاءً وَوَاوًا مُحَوَّلَا",
        "242 - وَفِي غَيْرِ هَذَا بَيْنَ بَيْنَ وَمِثْلُهُ يَقُولُ هِشَامٌ مَا تَطَرَّفَ مُسْهِّلَا",
        "243 - وَرِئْيًا عَلَى إِظْهَارِهِ وَإِدْغَامِهِ وَبَعْضٌ بِكَسْرِ الْهَاءِ لِيَاءٍ تَحَوَّلَا",
        "244 - كَقَوْلِكَ أَنْبِئْهُمْ وَنَبِّئْهُمْ وَقَدْ رَوَى أَنَّهُ بِالْخَطِّ كَانَ مُسَهِّلَا"]),
    [("Le texte du poème (bays 239-244)",
      "La hamza finale se substitue, avec choix entre l'abréviation et la prolongation la plus longue selon la règle. La wāw et le yāʾ substitués fusionnent quand elles sont ajoutées, jusqu'à complète distinction. Après kasra ou ḍamma la hamza s'entend, et à son ouverture elle se convertit en yāʾ ou wāw — geste retourné. Dans le reste du cas, la conduite est médiane ; Hishām adoucit la hamza finale. Pour rīʾan : réalisation ou fusion de la hamza ; certains convertissent en yāʾ par la kasra de la hāʾ. Les exemples : anbiʾhum, nabbiʾhum — et la transmission qui adoucit selon l'écriture de la copie."),
     ("La doctrine du chapitre",
      "Hishām distingue selon la place de la hamza : l'adoucissement est sa signature quand la hamza termine le mot. La leçon aligne la gradation des gestes de l'arrêt — substituer, fusionner, entendre, convertir — et le rôle de la voyelle qui commande la lettre de substitution.")],
    ["Hamza finale : substitution avec choix entre abrègement et prolongation longue.",
     "La wāw et le yāʾ ajoutées fusionnent jusqu'à complète distinction.",
     "Hishām adoucit la hamza finale ; rīʾan se lit en réalisation ou en fusion."]))
L.append(lesson(BOOK, "pdf-mut23h2v-293",
    "Elle clôt l'arrêt de Ḥamza et Hishām — rasm, ajout d'lettres, rawm et ishmām (bays 245-254).",
    "Leçon 12",
    "الأبيات 245-254 :\n" + bq([
        "245 - فَفِي الْيَاءِ يَلِيْ وَالْوَاوِ وَالْحَذْفِ رَسْمُهُ وَالْأَخْفَشُ بَعْدَ الْكَسْرِ وَالضَّمِّ أَبْدَلَا",
        "246 - بِيَاءٍ وَعَنْهُ الْوَاوُ فِي عَكْسِهِ وَمَنْ حَكَى فِيهِمَا كَالْيَاءِ وَكَالْوَاوِ أَعْضَلَا",
        "247 - وَمُسْتَهْزِئُونَ الْحَذْفُ فِيهِ وَنَحْوُهُ وَضَمٌّ وَكَسْرٌ قَبْلُ قِيلَ وَأُخْمِلَا",
        "248 - وَمَا فِيهِ يُلْفَى وَاسِطًا بِزَوَائِدٍ دَخَلْنَ عَلَيْهِ فِيهِ وَجْهَانِ أُعْمِلَا",
        "249 - كَمَا هَا وَيَا وَاللَّامِ وَالْبَاءِ وَنَحْوُهَا وَلَامَاتِ تَعْرِيفٍ لِمَنْ قَدْ تَأَمَّلَا",
        "250 - وَأَشْمِمْ وَرُمْ فِيمَا سِوَى مُتَبَدِّلٍ بِهَا حَرْفَ مَدٍّ وَاعْرِفِ الْبَابَ مَحْفِلَا",
        "251 - وَمَا وَاوٍ أَصْلِيٌّ تَسَكَّنَ قَبْلَهُ أَوِ الْيَاءَ فَعَنْ بَعْضٍ بِالْإِدْغَامِ حُمِّلَا",
        "252 - وَمَا قَبْلَهُ التَّحْرِيكُ أَوْ أَلِفٌ مُحَرَّكَةٌ طَرَفًا فَالْبَعْضُ بِالرَّوْمِ سَهَّلَا",
        "253 - وَمَنْ لَمْ يَرُمْ وَاعْتَدَّ مَحْضًا سُكُونَهُ وَأَلْحَقَ مَفْتُوحًا فَقَدْ شَذَّ مُوغِلَا",
        "254 - وَفِي الْهَمْزِ أَنْحَاءٌ وَعِنْدَ نُحَاتِهِ يُضِيءُ سَنَاهُ كُلَّمَا اسْوَدَّ الْأَلْيَلَا"]),
    [("Le texte du poème (bays 245-250)",
      "La hamza se règle selon le rasm après yāʾ, wāw et dans la suppression ; al-Akhfash la substitue après kasra et ḍamma en yāʾ, et en wāw dans le cas inverse — divergences rapportées. Dans mustahziʾūna, la suppression est rapportée, avec ḍamma et kasra antérieures. La hamza médiale emportée d'lettres ajoutées — hāʾ, yāʾ, lām, bāʾ et les lām de définition — admet deux lectures. Instruction du bay 250 : le rawm et l'ishmām ne s'appliquent qu'à la hamza non substituée par une lettre de prolongation — retenir le chapitre dans son ensemble."),
     ("Le texte du poème (bays 251-254) et doctrine",
      "Pour une wāw ou un yāʾ originale quiescente devant la hamza : certains la fusionnent ; quand la voyelle ou un alif mobile précède, certains adoucissent avec le rawm ; celui qui n'a pas le rawm traite la fermeture pure — et qui rattachait l'ouvert à la fermeture faisait un cas étranger. Verdict du bay 254 : le chapitre du hamza a des strates, et chez ceux qui l'étudient la lumière de sa science s'accroît quand les thèmes s'assemblent. Doctrine : le rawm et l'ishmām commandent la fin du mot — l'élève les tient pour des gestes d'arrêt, non des gestes de jonction.")],
    ["La hamza suit le rasm après yāʾ, wāw et suppression ; al-Akhfash substitue après kasra et ḍamma.",
     "Hamza médiale portée d'lettres ajoutées (hāʾ, yāʾ, lām, bāʾ) : deux lectures.",
     "rawm et ishmām : réservés à la hamza non substituée — verdict des bays 250-253."]))
L.append(lesson(BOOK, "pdf-mut23h2v-294",
    "Séance d'activités de consolidation des chapitres 1 à 12 (les deux hamza, le hamza unique, le naql, l'arrêt).",
    "Leçon 13",
    "أنشطة تدعم وتثبت دروس الأبواب السابقة: الهمزتان من كلمة ومن كلمتين، الهمز المفرد، نقل حركة الهمزة، وقف حمزة وهشام على الهمز.\n"
    "ومن الأنشطة المقترحة في هذه الحصة:\n" + bq([
        "- استخراج حكم الهمزتين من كلمة ومن كلمتين في نماذج مختارة، مع تسمية القارئ والطريق.",
        "- تمييز الإبدال والتسهيل والإسقاط في قائمة كلمات مسيطر عليها.",
        "- تطبيق نقل حركة الهمزة على الألفاظ التي أوتردت في الدرس، ومنها: آلان.",
        "- قراءة موقفة على الهمز لدى حمزة وهشام، مع بيان أثر السكون في الاختيار."]),
    [("La place de la séance",
      "Cette séance consolide les chapitres de la première moitié de l'année : les deux hamza d'un seul mot et de deux mots, le hamza unique, le transfert de la voyelle de la hamza, et l'arrêt de Ḥamza et Hishām. Le travail porte sur l'identification des gestes (tashīl, ibdāl, isqāṭ) sur des listes contrôlées, puis sur leur application à des versets."),
     ("Exemples d'activités proposées",
      "La séance propose quatre familles d'exercices : extraire la conduite des deux hamza sur des cas nommés en nommant lecteur et voie ; distinguer ibdāl, tashīl et isqāṭ sur une liste de mots ; appliquer le naql aux mots du cours — dont ālāna ; lire à l'arrêt sur le hamza chez Ḥamza et Hishām en montrant l'effet du silence sur le choix du geste. Les énoncés exacts du fascicule officiel restent indisponibles — la séance est composée de travail.")],
    ["La séance relie les quatre bāb de la première moitié de l'année.",
     "Trois gestes à identifier : tashīl, ibdāl, isqāṭ — sur listes contrôlées.",
     "Les énoncés officiels du fascicule restent à recopier (indisponible)."],
    "les exercices exacts du fascicule habous sont indisponibles (portail hors service) — la séance est composée à partir des chapitres du cours, à remplacer par les énoncés officiels."))
L.append(lesson(BOOK, "pdf-mut23h2v-295",
    "Elle ouvre le bāb de l'iẓhār et de l'idghām et traite le ḏāl de « iḏ » (bays 255-261).",
    "Leçon 14",
    "الأبيات 255-258 (مقدمة الباب) ثم 259-261 (ذال إذ) :\n" + bq([
        "255 - سَأَذْكُرُ أَلْفَاظًا تَلِيهَا حُرُوفُهَا بِالْإِظْهَارِ وَالْإِدْغَامِ تُرْوَى وَتُجْتَلَا",
        "256 - فَدُونَكَ إِذْ فِي بَيْتِهَا وَحُرُوفُهَا وَمَا بَعْدُ بِالتَّقْيِيدِ قُدْهُ مُذَلَّلَا",
        "257 - سَأُسَمِّي وَبَعْدَ الْوَاوِ تَسْمُو حُرُوفُ مَنْ تَسَمَّى عَلَى سِيمَا تَرُوقُ مُقَبَّلَا",
        "258 - وَفِي دَالِ قَدْ أَيْضًا وَتَاءِ مُؤَنَّثٍ وَفِي هَلْ وَبَلْ فَاحْتَلْ بِذِهْنِكَ أَحْيَلَا",
        "259 - نَعَمْ إِذْ تَمَشَّتْ زَيْنَبٌ صَالَ دَلُّهَا سَمِيَّ جَمَالٌ وَاصِلًا مَنْ تَوَصَّلَا",
        "260 - فَإِظْهَارُهَا أَجْرَى دَوَامَ نَسِيمِهَا وَأَظْهَرَ رَيَّا قَوْلِهِ وَاصِفٌ جَلَا",
        "261 - وَأَدْغَمَ ضَنْكًا وَاصِلٌ تُومَ دُرِّهِ وَأَدْغَمْ مُوْلَى وُجْدُهُ دَائِمٌ وَلَا"]),
    [("La déclaration du bāb (bays 255-258)",
      "Le poème annonce les motifs du chapitre : le mot iḏ, les lettres après le wāw, le dāl de qad, le tāʾ du féminin, hal et bal — chacun sera nommé et restreint. L'ouverture pose la méthode du bāb : chaque mot sera suivi des conduites des lecteurs, dévoilement ou fusion, selon les chaînes."),
     ("Le cas du ḏāl de iḏ (bays 259-261)",
      "Le dévoilement est la règle continue chez les lecteurs nommés — la transmission dit que Zaynab au paspaisé du dévoilement, comme la brise qui court sans interruption ; la fusion est rapportée chez des transmetteurs nommés, l'un la fuse dans les attaches, l'autre la fuse de façon constante. Doctrine : le ḏāl de iḏ se dévoile en règle — la fusion reste une transmission de spécialistes, bordée par ses chaînes.")],
    ["Le bāb annonce ses motifs : iḏ, les lettres après wāw, qad, le tāʾ du féminin, hal et bal.",
     "Le ḏāl de iḏ se dévoile en règle — fusion rapportée chez des transmetteurs nommés.",
     "Méthode du bāb : chaque mot suivi des conduites dévoilement/fusion selon les chaînes."]))

pose_lessons(BOOK, L)
