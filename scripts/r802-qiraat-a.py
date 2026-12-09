#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R802 — qiraat-tanawi-2, poses A : pdf-mut23h2v-282 → 288 (leçons 1-7, bays 183-219).
Nettoyage de la livraison IA-4 parties 1/2 : bays verbatim consignés, htmlFr structurés."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "qiraat-tanawi-2"
L = []

L.append(lesson(BOOK, "pdf-mut23h2v-282",
    "Elle ouvre le chapitre des deux hamza en un seul mot chez l'école de Ḥamza (bays 183-186).",
    "Leçon 1",
    "الأبيات 183-186 :\n" + bq([
        "183 - وَتَسْهِيلُ أُخْرَى هَمْزَتَيْنِ بِكِلْمَةٍ سَمَا وَبِذَاتِ الْفَتْحِ خُلْفٌ لِتَجْمُلَا",
        "184 - وَقُلْ أَلِفًا عَنْ أَهْلِ مِصْرَ تَبَدَّلَتْ لِوَرْشٍ وَفِي بَغْدَادَ يُرْوَى مُسَهَّلَا",
        "185 - وَحَقَّقَهَا فِي فُصِّلَتْ صُحْبَةٌ ءَأَعْ جَمِيٌّ وَالْأُولَى أَسْقِطَنَّ لِتُسْهِلَا",
        "186 - وَهَمْزَةُ أَذْهَبْتُمْ فِي الْأَحْقَافِ شُفِّعَتْ بِأُخْرَى كَمَا دَامَتْ وِصَالًا مُوَصَّلَا"]),
    [("Le texte du poème (bays 183-186)",
      "La loi de l'école de Ḥamza : la seconde de deux hamza successives dans un seul mot s'adoucit (tashīl), sauf les formes où elle s'élide. Le bay 184 donne le premier cas nominé : chez les lecteurs égyptiens de la lignée de Warsh, la seconde hamza devient alif pure — substitution complète — tandis qu'à Bagdad on se contente de l'adoucir. Le bay 185 porte sur fuṣṣilat (aʿjamiyy...) : des compagnons de Ḥamza réalisent les deux hamza, et l'école supprime parfois la première pour adoucir la seconde. Le bay 186 traite la hamza de adhhabtum dans al-Aḥqāf : elle est remplacée par une hamza allogène à la jonction — la jonction prime sur la lettre."),
     ("La doctrine du chapitre",
      "Le tashīl est le geste maison de l'école : adoucir sans éteindre la hamza ; l'élision est rare et toujours nominée. Le chapitre se retient par dictionnaire — chaque forme entre dans un cas cité du poème, et l'élève rattache chaque mot à son site coranique.")],
    ["La seconde hamza d'un même mot s'adoucit chez Ḥamza — l'élision est exception nominée.",
     "Bagdad adoucit ; la lignée égyptienne substitue l'alif pure.",
     "La hamza de adhhabtum suit la loi de la jonction : substitution allogène (al-Aḥqāf)."]))
L.append(lesson(BOOK, "pdf-mut23h2v-283",
    "Elle poursuit le chapitre par le mot-test āmantum et les substitutions qui l'accompagnent (bays 187-191).",
    "Leçon 2",
    "الأبيات 187-191 :\n" + bq([
        "187 - وَفِي نُونَ فِي أَنْ كَانَ شَفَّعَ حَمْزَةٌ وَشُعْبَةُ أَيْضًا وَالدِّمَشْقِيْ مُسَهِّلا",
        "188 - وَفِي آلِ عِمْرَانَ عَنِ ابْنِ كَثِيرِهِمْ يُشَفَّعُ أَنْ يُؤْتَى إِلَى مَا تَسَهَّلَا",
        "189 - وَطَهَ وَفِي الْأَعْرَافِ وَالشُّعَرَاءِ بِهَا ءَآمَنْتُمْ لِلْكُلِّ ثَالِثًا ابْدِلَا",
        "190 - وَحَقَّقَ ثَانٍ صُحْبَةٌ وَلِقُنْبُلٍ بِإِسْقَاطِهِ الْأُولَى بِطَهَ تُقُبَّلَا",
        "191 - وَفِي كُلِّهَا حَفْصٌ وَأَبْدَلَ قُنْبُلٌ فِي الْأَعْرَافِ مِنْهَا الْوَاوَ وَالْمُلْكِ مُوْصِلَا"]),
    [("Le texte du poème (bays 187-191)",
      "Ḥamza adoucit également dans la forme « in kāna » et dans ansām ; Shuʿba fait de même, de même le Damascène. Dans Āl ʿImrān, la chaîne d'Ibn Kathīr fait adoucir « an yuʾtā ». Le bay 189 fixe la règle générale du mot āmantum : dans ṭā-hā, al-Aʿrāf et ash-Shuʿarāʾ, le troisième élément (la seconde hamza) est remplacé — la substitution prime pour tous. Le bay 190 : une seconde troupe de compagnons la réalise ; Qunbul supprime la première dans ṭā-hā. Le bay 191 : Ḥafṣ généralise à tous ces sites ; Qunbul y remplace par la wāw dans al-Aʿrāf et la joint au mot al-mulk."),
     ("La doctrine du chapitre",
      "Dans le mot āmantum, l'élève retient l'aiguillage par sourate : chaque site coranique a sa conduite — substitution du troisième élément en règle, réalisation chez une troupe, suppression de la première chez Qunbul, et cas de la wāw chez ce dernier. La leçon montre que le chapitre des deux hamza d'un seul mot se garde par dictionnaire plus que par formule générale.")],
    ["Ḥamza et Shuʿba adoucissent dans « in kāna » et ansām ; Ibn Kathīr adoucit dans Āl ʿImrān.",
     "āmantum (ṭā-hā, al-Aʿrāf, ash-Shuʿarāʾ) : le troisième élément est remplacé chez tous.",
     "Qunbul : suppression de la première dans ṭā-hā, remplacement par la wāw dans al-Aʿrāf."]))
L.append(lesson(BOOK, "pdf-mut23h2v-284",
    "Elle traite la hamza de liaison entre un lām quiescent et la hamza d'interrogation (bays 192-196).",
    "Leçon 3",
    "الأبيات 192-196 :\n" + bq([
        "192 - وَإِنْ هَمْزُ وَصْلٍ بَيْنَ لَامٍ مُسَكَّنٍ وَهَمْزَةِ الْاسْتِفْهَامِ فَامْدُدْهُ مُبْدِلَا",
        "193 - فَلِلْكُلِّ ذَا أَوْلَى وَيَقْصُرُهُ الَّذِي يُسَهِّلُ عَنْ كُلٍّ كَآلَانَ مُثِّلَا",
        "194 - وَلَا مَدَّ بَيْنَ الْهَمْزَتَيْنِ هُنَا وَلَا بِحَيْثُ ثَلَاثٌ يَتَّفِقْنَ تَنَزَّلَا",
        "195 - وَأَضْرُبُ جَمْعَ الْهَمْزَتَيْنِ ثَلَاثَةٌ ءَأَنْذَرْتَهُمْ أَمْ لَمْ أَئِنَّا أَءُنْزِلَا",
        "196 - وَمَدُّكَ قَبْلَ الْفَتْحِ وَالْكَسْرِ حُجَّةٌ بِهَا لُذُّ وَقَبْلَ الْكَسْرِ خُلْفٌ لَهُ وَلَا"]),
    [("Le texte du poème (bays 192-196)",
      "Quand une hamza de liaison tombe entre un lām quiescent et la hamza d'interrogation, on allonge — la hamza est remplacée par sa voyelle de support : la prolongation est obligatoire pour tous. Le bay 193 oppose celui qui adoucit : chez lui la prolongation abrège, comme dans ālāna. Le bay 194 : pas de prolongation entre les deux hamza à ces sites, ni là où trois hamza se réunissent. Le bay 195 donne le trépied mémoriel du chapitre : a-andhartahum, am lam, aʾinnā — trois modèles d'une même loi. Le bay 196 : la prolongation avant l'ouverture et la kasra fait preuve ; avant la kasra, la divergence est rapportée."),
     ("La doctrine du chapitre",
      "L'arrangement des hamza est un jeu de trois positions : supprimer, adoucir, substituer une lettre de prolongation. Le poème en tire des énoncés brefs — l'élève retient d'abord les trois modèles du bay 195, puis la portée de la prolongation avant fatḥa et kasra.")],
    ["Lām quiescent + hamza de liaison + hamza d'interrogation : prolongation obligatoire pour tous.",
     "Trois modèles mémoriels : a-andhartahum, am lam, aʾinnā.",
     "Pas de prolongation entre deux hamza ni au site de trois hamza ; avant la kasra, divergence rapportée."]))
L.append(lesson(BOOK, "pdf-mut23h2v-285",
    "Elle clôt le chapitre des deux hamza en un seul mot par ses sept sites unanimes (bays 197-201).",
    "Leçon 4",
    "الأبيات 197-201 :\n" + bq([
        "197 - وَفِي سَبْعَةٍ لَا خُلْفَ عَنْهُ بِمَرْيَمَ وَفِي حَرْفَيِ الْأَعْرَافِ وَالشُّعَرَاءِ الْعُلَا",
        "198 - أَئِنَّكَ آئِفْكًا مَعًا فَوْقَ صَادِهَا وَفِي فُصِّلَتْ حَرْفٌ وَبِالْخُلْفِ سُهِّلَا",
        "199 - وَآئِمَّةً بِالْخُلْفِ قَدْ مَدَّ وَحْدَهُ وَسَهِّلْ سَمَا وَصْفًا وَفِي النَّحْوِ أُبْدِلَا",
        "200 - وَمَدُّكَ قَبْلَ الضَّمِّ لَبَّى حَبِيبُهُ بِخُلْفِهِمَا بَرَّا وَجَاءَ لِيَفْصِلَا",
        "201 - وَفِي آلِ عِمْرَانَ رُوِّيَ لِهِشَامِهِمْ كَحَفْصٍ وَفِي الْبَاقِي كَقَالُونَ وَاعْتَلَا"]),
    [("Le texte du poème (bays 197-201)",
      "Sept endroits sont sans partage dans Maryam, plus les deux recueils d'al-Aʿrāf et d'ash-Shuʿarāʾ. Les mots nommés : aʾinnaka et aʾifkan ensemble au-dessus de la lettre ṣād ; dans fuṣṣilat, un cas rapporté adouci en seconde transmission. Dans āʾimmatan, la prolongation est rapportée seule ; l'adoucissement l'accompagne en description, et dans le cas voisin on substitue. La prolongation avant le ḍamm a été acceptée à l'unanimité — Labbay, compagnon de Ḥamza, l'a transmise dans les deux rangs. Dans Āl ʿImrān, la loi se lit chez Hishām comme chez Ḥafṣ, et dans le reste comme chez Qālūn."),
     ("La doctrine du chapitre",
      "Verdict de clôture : le chapitre des deux hamza d'un seul mot se garde par dictionnaire — un prénom de sourate, un nom de lecteur, un geste. L'élève relie chaque mot à son site et à sa conduite, car la règle générale se plie au détail des transmissions.")],
    ["Sept sites unanimes dans Maryam, plus al-Aʿrāf et ash-Shuʿarāʾ.",
     "La prolongation avant le ḍamm est transmise à l'unanimité (Labbay).",
     "Chez Hishām : Āl ʿImrān se lit comme Ḥafṣ, le reste comme Qālūn."]))
L.append(lesson(BOOK, "pdf-mut23h2v-286",
    "Elle ouvre le chapitre des deux hamza en deux mots — suppression de la première quand elles s'accordent (bays 202-208).",
    "Leçon 5",
    "الأبيات 202-208 :\n" + bq([
        "202 - وَأَسْقَطَ الْأُولَى فِي اتِّفَاقِهِمَا مَعًا إِذَا كَانَتَا مِنْ كِلْمَتَيْنِ فَتَى الْعُلَا",
        "203 - كَجَاءَ أَمْرُنَا مِنَ السَّمَاءِ إِنَّ أَوْلِيَا أُولَئِكَ أَنْوَاعُ اتِّفَاقٍ تَجَمَّلَا",
        "204 - وَقَالُونُ وَالْبَزِّيُّ فِي الْفَتْحِ وَافَقَا وَفِي غَيْرِهِ كَالْيَاءِ وَكَالْوَاوِ سَهَّلَا",
        "205 - وَبِالسُّوءِ إِلَّا أَبْدَلَا ثُمَّ أَدْغَمَا وَفِيهِ خِلَافٌ عَنْهُمَا لَيْسَ مُقْفَلَا",
        "206 - وَالْأُخْرَى كَمَدٍّ عِنْدَ وَرْشٍ وَقُنْبُلٍ وَقَدْ قِيلَ مَحْضُ الْمَدِّ عَنْهَا تَبَدَّلَا",
        "207 - وَفِي هَؤُلَاءِ إِنْ وَالْبِغَاءِ إِنْ لِوَرْشِهِمْ بِيَاءٍ خَفِيفِ الْكَسْرِ بَعْضُهُمْ تَلَا",
        "208 - وَإِنْ حَرْفُ مَدٍّ قَبْلَ هَمْزٍ مُغَيَّرٍ يَجُزْ قَصْرُهُ وَالْمَدُّ مَا زَالَ أَعْدَلَا"]),
    [("Le texte du poème (bays 202-208)",
      "Lorsque les deux hamza de même nature appartiennent à deux mots, le groupe des lecteurs supprime la première — comme dans jaʾa amrunā, min as-samāʾi in, awliyāʾa ulāʾika : autant d'accords du même genre. Qālūn et al-Bazzī s'accordent dans la forme ouverte et adoucissent ailleurs, comme pour celles précédées de yāʾ ou de wāw — sauf bi-s-sūʾi, où ils substituent puis fusionnent, avec divergence rapportée. La hamza restante se lit comme une prolongation chez Warsh et Qunbul — substitution par la pure prolongation rapportée chez certains. Chez Warsh, aux cas hāʾulāʾi in et al-bighāʾi in, certains adoucissent avec un yāʾ léger de kasra. Si une lettre de prolongation précède la hamza changée, son abrègement passe, et la prolongation demeure."),
     ("La doctrine du chapitre",
      "En deux mots, la première hamza est plus faible — la chaîne des lecteurs la rabat. Le poème répartit les gestes entre suppression (accord de nature), adoucissement (Qālūn, al-Bazzī hors de l'ouverture) et substitution par la prolongation (Warsh, Qunbul) ; l'élève relie chaque geste à ses transmetteurs.")],
    ["Deux hamza de même nature en deux mots : la première est supprimée chez tous (jaʾa amrunā...).",
     "Qālūn et al-Bazzī : accord à l'ouverture, adoucissement ailleurs, substitution puis fusion dans bi-s-sūʾi.",
     "Warsh et Qunbul lisent la hamza restante comme une prolongation."]))
L.append(lesson(BOOK, "pdf-mut23h2v-287",
    "Elle clôt le chapitre des deux hamza en deux mots quand leurs natures diffèrent (bays 209-213).",
    "Leçon 6",
    "الأبيات 209-213 :\n" + bq([
        "209 - وَتَسْهِيلُ الْأُخْرَى فِي اخْتِلَافِهِمَا سَمَا تَفِيءُ إِلَى مَعْ جَاءَ أُمَّةً أُنْزِلَا",
        "210 - نَشَاءُ أَصَبْنَا وَالسَّمَاءِ أَوِ ائْتِنَا فَنَوْعَانِ قُلْ كَالْيَاءِ وَكَالْوَاوِ سُهِّلَا",
        "211 - وَنَوْعَانِ مِنْهَا أُبْدِلَا مِنْهُمَا وَقُلْ يَشَاءُ إِلَى كَالْيَاءِ أَقْيِسُ مَعْدِلَا",
        "212 - وَعَنْ أَكْثَرِ الْقُرَّاءِ تُبْدَلُ وَاوُهَا وَكُلٌّ بِهَمْزِ الْكُلِّ يَبْدَا مُفَصِّلَا",
        "213 - وَالْإِبْدَالُ مَحْضٌ وَالْمُسَهَّلُ بَيْنَ مَا هُوَ الْهَمْزُ وَالْحَرْفُ الَّذِي مِنْهُ أُشْكِلَا"]),
    [("Le texte du poème (bays 209-213)",
      "Lorsque les deux hamza diffèrent de nature — des voyelles différentes — l'école de Ḥamza adoucit la seconde : tafīʾu ilā, jāʾa ummatun, nashāʾu aṣabnā, as-samāʾi awi-ʾtinā. Deux types d'adoucissement : vers le yāʾ ou vers la wāw selon la voyelle appelée — le yāʾ étant ici la forme la plus conforme (al-aqyas). Le wāw est remplacé chez la plupart des lecteurs, et chacun commence par la hamza du mot isolé. Verdict du bay 213 : l'ibdāl est une substitution pure — la hamza devient une lettre de prolongation ; le tashīl est l'adoucissement qui laisse la hamza exister en demi-force, entre la hamza et la lettre de prolongation dont elle est issue."),
     ("La doctrine du chapitre",
      "Deux gestes, deux niveaux : l'ibdāl abolit la hamza en la remplaçant ; le tashīl la réduit sans la supprimer. Le chapitre entier des deux hamza — d'un seul mot et de deux mots — se referme sur cette gradation, qui est la clef de lecture de tout le bāb.")],
    ["Deux hamza de natures différentes en deux mots : la seconde s'adoucit (tafīʾu ilā, jāʾa ummatun...).",
     "Deux types : vers le yāʾ ou vers la wāw selon la voyelle ; le yāʾ est le plus conforme.",
     "ibdāl = substitution pure ; tashīl = réduction en demi-force — la gradation qui clôt le bāb."]))
L.append(lesson(BOOK, "pdf-mut23h2v-288",
    "Elle ouvre le chapitre du hamza unique — substitution et liste des cas (bays 214-219).",
    "Leçon 7",
    "الأبيات 214-219 :\n" + bq([
        "214 - إِذَا سَكَنَتْ فَاءً مِنَ الْفِعْلِ هَمْزَةٌ فَوَرْشٌ يُرِيهَا حَرْفَ مَدٍّ مُبَدِّلَا",
        "215 - سِوَى جُمْلَةِ الْإِيوَاءِ وَالْوَاوُ عَنْهُ إِنْ تَفَتَّحَ إِثْرَ الضَّمِّ نَحْوُ مُؤَجَّلَا",
        "216 - وَيُبْدَلُ لِلسُّوسِيِّ كُلُّ مُسَكَّنٍ مِنَ الْهَمْزِ مَدًّا غَيْرَ مَجْزُومٍ أَمْهِلَا",
        "217 - تَسُوءُ وَنَشَأَ سِتُّ وَعَشَرَ يَشَأَ وَمَعْ يُهَيِّئُ وَنَنْسَأْهَا يُنَبِّئُ تَكَمَّلَا",
        "218 - وَهَيِّئْ وَأَنْبِئْهُمْ وَنَبِّئْ بِأَرْبَعٍ وَأَرْجِئْ مَعًا وَاقْرَأْ ثَلَاثًا فَحَصِّلَا",
        "219 - وَتُؤْوِي وَتُؤْوِيهِ أَخَفُّ بِهَمْزِهِ وَرِئْيًا بِتَرْكِ الْهَمْزِ يُشْبِهُ الامْتِلَا"]),
    [("Le texte du poème (bays 214-219)",
      "Doctrine-mère : quand la hamza est la fāʾ du verbe quiescente, Warsh la substitue par une lettre de prolongation selon sa voyelle — wāw après ḍamma, yāʾ après kasra. Exception : la famille de l'iʾwāʾ garde la hamza ; la wāw substituée apparaît seulement quand la voyelle qui suit est une ḍamma, comme muʾajjala. Chez as-Sūsī, toute hamza quiescente pure est remplacée par la prolongation — sauf au jussif. Les bays 217-218 closent le dictionnaire des mots à lire : dix-sept noms et verbes nommés (tasūʾu, nashaʾa, yashaʾ, hayyiʾ, anbiʾhum, nabbiʾ, arjiʾ...) avec la conduite propre à chacun. Le bay 219 ajoute tuʾwī et tuʾwīhi à l'allégement, et rīʾan en laissant la hamza, semblable au remplissement."),
     ("La doctrine du chapitre",
      "Le hamza unique a deux destins — réalisation ou substitution selon la voie ; le poème donne la liste maîtresse des cas. L'élève retient d'abord la loi de la fāʾ quiescente chez Warsh, puis le dictionnaire clos du poème, mot par mot.")],
    ["Warsh substitue la hamza fāʾ quiescente par une lettre de prolongation selon sa voyelle.",
     "Exception : la famille de l'iʾwāʾ garde la hamza ; as-Sūsī substitue toute quiescente pure hors jussif.",
     "Dix-sept mots nommés closent le dictionnaire du chapitre (tasūʾu, hayyiʾ, anbiʾhum...)."]))

pose_lessons(BOOK, L)
