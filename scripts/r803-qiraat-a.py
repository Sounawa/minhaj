#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R803 — qiraat-tanawi-3, poses A : pdf-mut23h2x-367 → 374 (leçons 1-8, bays 343-381).
Livraison IA-4 parties 1-2 : bays verbatim consignés, htmlFr structurés."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "qiraat-tanawi-3"
L = []

L.append(lesson(BOOK, "pdf-mut23h2x-367",
    "Elle ouvre le chapitre des écoles des lecteurs au sujet des rāʾ (bays 343-349).",
    "Leçon 1",
    "الأبيات 343-349 :\n" + bq([
        "343 - وَرَقَّقَ وَرْشٌ كُلَّ رَاءٍ وَقَبْلَهَا مُسَكَّنَةً يَاءٌ أَوِ الْكَسْرُ مُوْصَلَا",
        "344 - وَلَمْ يَرَ فَصْلًا سَاكِنًا بَعْدَ كَسْرَةٍ سِوَى حَرْفِ الِاسْتِعْلَاءِ سِوَى الْخَاءِ فَكَمَّلَا",
        "345 - وَفَخَّمَهَا فِي الْأَعْجَمِيِّ وَفِي إِرَمْ وَتَكْرِيرِهَا حَتَّى يُرَى مُتَعَدِّلَا",
        "346 - وَتَفْخِيمُهُ ذِكْرًا وَسِتْرًا وَبَابَهُ لَدَى جِلَّةِ الْأَصْحَابِ أَعْمَرُ أَرْحَلَا",
        "347 - وَفِي شَرَرٍ عَنْهُ يُرَقِّقُ كُلُّهُمْ وَحَيْرَانَ بِالتَّفْخِيمِ بَعْضٌ تَقَبَّلَا",
        "348 - وَفِي الرَّاءِ عَنْ وَرْشٍ سِوَى مَا ذَكَرْتُهُ مَذَاهِبُ شَذَّتْ فِي الْأَدَاءِ تَوَقُّلَا",
        "349 - وَلَا بُدَّ مِنْ تَرْقِيقِهَا بَعْدَ كَسْرَةٍ إِذَا سَكَنَتْ يَا صَاحِ لِلْسَّبْعَةِ الْمَلَا"]),
    [("Le texte du poème (bays 343-349)",
      "Règle de Warsh : tout rāʾ précédée d'un yāʾ quiescent ou d'une kasra est mince (tarqīq). Le rāʾ n'est empêché de mincir que si une lettre d'exaltation (mustaʿlā — toutes sauf la khāʾ) se joint, auquel cas elle est épaissie ; et l'alif entre les deux ne fait pas séparation. Cas épais nominés : le mot d'origine non arabe, Iram, et les répétitions du rāʾ mince ; les mots dhikran, sitran, bābahu épaissis chez la crème des transmetteurs. Dans shararin tous mincissent ; dans ḥayrān certains épaississent."),
     ("La doctrine du chapitre",
      "Verdict du bay 349 : après une kasra, le rāʾ quiescente est mince chez les sept — loi commune. Le chapitre se retient par cas nominés : la lettre d'exaltation commande l'épaisseur, la kasra et le yāʾ quiescent commandent la minceur, et les exceptions restent attachées à leurs chaînes.")],
    ["Warsh : rāʾ après yāʾ quiescent ou kasra → mince (tarqīq).",
     "Lettre d'exaltation (mustaʿlā, sauf khāʾ) jointe → épaissie ; l'alif intercalé ne sépare pas.",
     "Cas nominés : dhikran, sitran, bābahu épaissis ; shararin mince chez tous ; ḥayrān divergent."]))
L.append(lesson(BOOK, "pdf-mut23h2x-368",
    "Elle poursuit le chapitre des rāʾ — l'empire du mustaʿlā et le verdict épistémologique (bays 350-355).",
    "Leçon 2",
    "الأبيات 350-355 :\n" + bq([
        "350 - وَمَا حَرْفُ الِاسْتِعْلَاءِ بَعْدُ فَرَاءُهُ لِكُلِّهِمُ التَّفْخِيمُ فِيهَا تَذَلَّلَا",
        "351 - وَيَجْمَعُهَا قِظْ خُصَّ ضَغْطٌ وَخُلْفُهُمْ بِفِرْقٍ جَرَى بَيْنَ الْمَشَايِخِ سَلْسَلَا",
        "352 - وَمَا بَعْدَ كَسْرٍ عَارِضٍ أَوْ مُفَصَّلٌ فَفَخِّمْ فَهَذَا حُكْمُهُ مُتَبَذِّلَا",
        "353 - وَمَا بَعْدَهُ كَسْرٌ أَوِ الْيَاءَ فَمَا لَهُمْ بِتَرْقِيقِهِ نَصٌّ وَثِيقٌ فَيَمْثُلَا",
        "354 - وَمَا لِقِيَاسٍ فِي الْقِرَاءَةِ مَدْخَلٌ فَدُونَكَ مَا فِيهِ الرِّضَا مُتَكَفِّلَا",
        "355 - وَتَرْقِيقُهَا مَكْسُورَةً عِنْدَ وَصْلِهِمْ وَتَفْخِيمُهَا فِي الْوَقْفِ أَجْمَعُ أَشْمُلَا"]),
    [("Le texte du poème (bays 350-355)",
      "Tout rāʾ suivie d'une lettre d'exaltation est épaissie chez tous les lecteurs — le mustaʿlā prime toujours ; leur recueil est le mot qāf, ṭāʾ, ẓāʾ (qiṭẓ), et la divergence ne vaut que pour les cas nommés par le poème. Le rāʾ après une kasra accidentelle ou séparée : épaississement selon la règle. Le rāʾ suivie d'une kasra ou d'un yāʾ : les lecteurs n'ont pas de texte ferme pour la mincir. Verdict épistémologique du bay 354 : « il n'y a pas de place pour l'analogie dans la lecture » — la qirāʾa ne se raisonne pas, elle se reçoit de la chaîne."),
     ("La règle de la kasra mouvante et doctrine",
      "Le bay 355 récapitule : à la jonction, la rāʾ kasrée est mince ; à l'arrêt elle est épaissie — loi inclusive. Doctrine de la leçon : le mustaʿlā prime toujours, la kasra mouvante change l'effet selon la jonction ou l'arrêt, et la base épistémique est la transmission, non la conjecture.")],
    ["Rāʾ suivie de mustaʿlā (qiṭẓ) : épaissie chez tous — l'empire du mustaʿlā.",
     "Kasra accidentelle ou séparée après rāʾ → épaississement.",
     "Bay 354 : pas d'analogie en qirāʾa — la lecture se reçoit ; kasra mouvante : mince au waṣl, épaisse au waqf."]))
L.append(lesson(BOOK, "pdf-mut23h2x-369",
    "Elle clôt le chapitre des rāʾ (bays 356-358).",
    "Leçon 3",
    "الأبيات 356-358 :\n" + bq([
        "356 - وَلَكِنَّهَا فِي وَقْفِهِمْ مَعَ غَيْرِهَا تُرَقَّقُ بَعْدَ الْكَسْرِ أَوْ مَا تَمَيَّلَا",
        "357 - أَوِ الْيَاءُ تَأْتِيْ بِالسُّكُونِ وَرَوْمُهُمْ كَمَا وَصْلِهِمْ فَابْلُ الذَّكَاءِ مُصَقَّلَا",
        "358 - وَفِيمَا عَدَا هَذَا الَّذِي قَدْ وَصْفَتُهُ عَلَى الْأَصْلِ بِالتَّفْخِيمِ كُنْ مُتَعَمِّلَا"]),
    [("Le texte du poème (bays 356-358)",
      "À l'arrêt, en présence d'une autre lettre après (non isolée), le rāʾ est mince après kasra, ou si elle est inclinée (imāla), ou si un yāʾ quiescent la précède ; leur rawm suit le même régime que leur jonction. Tout le reste, non décrit dans le chapitre, revient à la règle-mère : l'épaississement."),
     ("La doctrine du chapitre",
      "Le chapitre des rāʾ donne la conclusion épistémologique de l'année : quand la règle n'est pas écrite par le poème, la base est l'épaississement ; les exceptions s'apprennent par chaîne, non par conjecture. L'élève relie la rāʾ à ce qui la précède (kasra, yāʾ, mustaʿlā) et au régime d'arrêt (isolée ou non).")],
    ["À l'arrêt non isolée : mince après kasra, imāla ou yāʾ quiescent précédent.",
     "Le rawm suit le régime de la jonction.",
     "Règle-mère : tout ce qui n'est pas décrit revient au tafkhīm."]))
L.append(lesson(BOOK, "pdf-mut23h2x-370",
    "Elle traite le chapitre des lām, complet en une leçon (bays 359-364).",
    "Leçon 4",
    "الأبيات 359-364 :\n" + bq([
        "359 - وَغَلَّظَ وَرْشٌ فَتْحَ لَامٍ لِصَادِهَا أَوِ الطَّاءِ أَوْ لِلظَّاءِ قَبْلُ تَنَزُّلَا",
        "360 - إِذَا فُتِحَتْ أَوْ سُكِّنَتْ كَصَلَاتِهِمْ وَمَطْلَعِ أَيْضًا ثُمَّ ظَلَّ وَيُوصِلَا",
        "361 - وَفِي طَالَ خُلْفٌ مَعْ فَصَالٍ وَعِنْدَمَا يُسَكَّنُ وَقْفًا وَالْمُفَخَّمُ فُضِّلَا",
        "362 - وَحُكْمُ ذَوَاتِ الْيَاءِ مِنْهَا كَهَذِهِ وَعِنْدَ رُءُوسِ الْآيِ تَرْقِيقُهَا اعْتَلَا",
        "363 - وَكُلٌّ لَدَى اسْمِ اللهِ مِنْ بَعْدِ كَسْرَةٍ يُرَقِّقُهَا حَتَى يَرُوقَ مُرَتَّلَا",
        "364 - كَمَا فَخَّمُوهُ بَعْدَ فَتْحٍ وَضَمَّةٍ فَتَمَّ نِظَامُ الشَّمْلِ وَصْلاً وَفَيْصَلَا"]),
    [("Le texte du poème (bays 359-364)",
      "Doctrine de Warsh : le lām s'épaissit quand il suit sa ṣād, ṭāʾ ou ẓāʾ quiescente, à l'ouverture comme à la quiescence — cas nommés : ṣalātihim, maṭlaʿ, ẓalla. Divergence dans ṭāla ; à l'arrêt l'épaissie est préférée. Les lām issues du yāʾ (dhawāt al-yāʾ) suivent le même geste ; aux têtes des versets la minceur l'emporte. Le lām du Nom de Dieu après kasra : mince chez tous ; après ouverture ou ḍamma : épaissi."),
     ("La doctrine du chapitre",
      "Le bāb des lām se referme sur son verdict (bay 364) : le système complet embrasse la jonction et l'arrêt. L'élève retient le trio d'empire (ṣād, ṭāʾ, ẓāʾ), la règle du Nom de Dieu, et la primauté de la minceur aux têtes de versets.")],
    ["Warsh : lām épaissie après ṣād/ṭāʾ/ẓāʾ quiescente, ouverte ou quiescente (ṣalātihim, maṭlaʿ, ẓalla).",
     "Lām du Nom de Dieu : mince après kasra, épaissie après fatḥa et ḍamma.",
     "Lām d'origine yāʾ : même geste ; aux têtes de versets, la minceur l'emporte."]))
L.append(lesson(BOOK, "pdf-mut23h2x-371",
    "Elle ouvre le chapitre de l'arrêt sur les fins de mots — rawm et ishmām (bays 365-370).",
    "Leçon 5",
    "الأبيات 365-370 :\n" + bq([
        "365 - وَالاِسْكَانُ أَصْلُ الْوَقْفِ وَهْوَ اشْتِقَاقُهُ مِنَ الْوَقْفِ عَنْ تَحْرِيكِ حَرْفٍ تَعَزَّلَا",
        "366 - وَعِنْدَ أَبِي عَمْرٍو وَكُوفِيِّهِمْ بِهِ مِنَ الرَّوْمِ وَالإِشْمَامِ سَمْتٌ تَجَمَّلَا",
        "367 - وَأَكْثَرُ أَعْلاَمِ الْقُرَانِ يَرَاهُما لِسَائِرِهِمْ أَوْلَى الْعَلاَئِقِ مِطْوَلاَ",
        "368 - وَرَوْمُكَ إِسْمَاعُ المُحَرَّكِ وَاقِفًا بِصَوْتٍ خَفِيٍّ كُلَّ دَانٍ تَنَوَّلَا",
        "369 - وَالاِشْمَامُ إِطْبَاقُ الشِّفَاهِ بُعَيْدَ مَا يُسَكَّنُ لاَ صَوْتٌ هُنَاكَ فَيَصْحَلَا",
        "370 - وَفِعْلُهُماَ في الضَّمِّ وَالرَّفْعِ وَارِدٌ وَرَوْمُكَ عِنْدَ الْكَسْرِ وَالْجَرِّ وُصِّلَا"]),
    [("Le texte du poème (bays 365-370)",
      "La quiescence (iskān) est la règle-mère de l'arrêt — son nom vient de l'arrêt du mouvement de la lettre. Chez Abū ʿAmr et les Kūfiens : deux gestes loués à l'arrêt — le rawm et l'ishmām —, que la plupart des maîtres du Coran estiment plus convenables pour tous les lecteurs que leurs opposés. Définitions : le rawm est faire entendre la voyelle à l'arrêt d'une voix discrète ; l'ishmām est fermer les lèvres juste après la quiescence, sans aucun son. Leur emploi : rawm et ishmām aux ḍamma et rafʿ ; le rawm seul à la kasra et au jarr."),
     ("La doctrine du chapitre",
      "L'arrêt n'est pas un simple silence : il a ses gestes mesurés. L'élève retient les deux définitions du poème (le rawm = voyelle à peine audible ; l'ishmām = fermeture des lèvres sans son) et la table des voyelles : deux gestes au ḍamm/rafʿ, un seul à la kasra/jarr.")],
    ["iskān = règle-mère de l'arrêt ; rawm et ishmām = gestes loués chez Abū ʿAmr et les Kūfiens.",
     "rawm : la voyelle s'entend d'une voix discrète ; ishmām : les lèvres se ferment sans son.",
     "Deux gestes au ḍamm et rafʿ ; le rawm seul à la kasra et au jarr."]))
L.append(lesson(BOOK, "pdf-mut23h2x-372",
    "Elle poursuit le chapitre de l'arrêt — les exclusions du rawm (bays 371-375).",
    "Leçon 6",
    "الأبيات 371-375 :\n" + bq([
        "371 - وَلَمْ يَرَهُ في الْفَتْحِ وَالنَّصْبِ قَارِئٌ وَعِنْدَ إِمَامِ النَّحْوِ في الْكُلِّ أُعْمِلَا",
        "372 - وَمَا نُوِّعَ التَّحْرِيكُ إِلاَّ لِلاَزِمٍ بِنَاءً وَإِعْرَاباً غَداَ مُتَنَقِّلَا",
        "373 - وَفي هَاءِ تَأْنِيثٍ وَمِيمِ الْجَمِيعِ قُلْ وَعَارِضِ شَكْلٍ لَمْ يَكُوناَ لِيَدْخُلَا",
        "374 - وَفي الْهَاءِ لِلإِضْمَارِ قَوْمٌ أَبَوْهُمَا وَمِنْ قَبْلِهِ ضَمٌّ أَوِ الْكَسْرُ مُثِّلَا",
        "375 - أَوُ امَّاهُمَا وَاوٌ وَيَاءٌ وَبَعْضُهُمْ يُرَى لَهُمَا فِي كُلِّ حَالٍ مُحَلِّلَا"]),
    [("Le texte du poème (bays 371-375)",
      "Aucun lecteur n'admet le rawm au fatḥ et au naṣb — chez l'imam de la grammaire (Sībawayh) il est admis partout. La règle sous-jacente : la voyelle n'est multipliée que pour ce qui est nécessaire — construction constante ou flexion variable. Sont exclus du rawm : le tāʾ du féminin marbūṭa, le mīm du pluriel, et toute vocalisation accidentelle. Cas de la hāʾ pronominal : certains refusent rawm et ishmām quand la ḍamma ou la kasra la précède, ou quand une wāw ou un yāʾ la précède ; d'autres les admettent en tout état."),
     ("La doctrine du chapitre",
      "Le rawm n'est pas un geste libre : il s'attache au nécessaire (lāzim) et s'abstient de l'accidentel. L'élève retient la table des exclusions — fatḥa/naṣb, tāʾ marbūṭa, mīm du pluriel, vocalisation accidentelle — et la divergence sur la hāʾ pronominal.")],
    ["Pas de rawm au fatḥ et au naṣb (Sībawayh l'admet partout).",
     "La voyelle n'est multipliée que pour le nécessaire — constant ou variable.",
     "Exclusions : tāʾ marbūṭa, mīm du pluriel, vocalisation accidentelle ; hāʾ pronominal divergent."]))
L.append(lesson(BOOK, "pdf-mut23h2x-373",
    "Elle ouvre l'arrêt conforme à la graphie du muṣḥaf (bays 376-380).",
    "Leçon 7",
    "الأبيات 376-380 :\n" + bq([
        "376 - وَكُوفِيُّهُمْ وَالْمَازِنِيُّ وَنَافِعٌ عُنُوا بِاتَّبَاعِ الْخَطِّ فِي وَقْفِ الاِبْتِلَا",
        "377 - وَلاِبْنِ كَثِيٍر يُرْتَضَى وَابْنِ عَامِرٍ وَمَا اخْتَلَفُوا فِيهِ حَرٍ أَنْ يُفَصَّلَا",
        "378 - إِذَا كُتِبَتْ بِالتَّاءِ هَاءُ مُؤَنَّثٍ فَبِالْهَاءِ قِفْ حَقَّا رِضًى وَمُعَوِّلَا",
        "379 - وَفي اللاَّتَ مَعْ مَرْضَاتِ مَعْ ذَاتَ بَهْجَةٍ وَلاَتَ رِضًى هَيْهَاتَ هَادِيِه رُفِّلَا",
        "380 - وَقِفْ يَا أَبَهْ كُفْؤًا دَنَا وَكَأَيِّنِ الْـ وُقُوفُ بِنُونٍ وَهْوَ بِالْيَاءِ حُصِّلَا"]),
    [("Le texte du poème (bays 376-380)",
      "Les Kūfiens, Abū ʿAmr al-Māzinī et Nāfiʿ attachent un soin particulier à suivre le tracé du muṣḥaf dans leurs arrêts ; chez Ibn Kathīr et Ibn ʿĀmir cela est aussi agréé, sans divergence entre eux qui vaille d'être détaillée. Règle : quand le tāʾ du féminin est écrite tāʾ (maftūḥa), on s'arrête avec le hāʾ. Mots nommés : al-lāta, marḍāta, dhāta bahja, lāta riḍā, hayhāta — et yā ab, arrêté équitablement, wa-ka-ayyin dont l'arrêt se fait par la nūn alors qu'il est tracé par yāʾ."),
     ("La doctrine du chapitre",
      "Quand la lettre écrite porte une autre lettre, l'arrêt se règle sur ce que porte le muṣḥaf : la graphie commande l'arrêt. L'élève retient la liste des lecteurs attachés au tracé et les mots nommés du poème.")],
    ["Suivre le tracé du muṣḥaf à l'arrêt : Kūfiens, al-Māzinī, Nāfiʿ — et Ibn Kathīr, Ibn ʿĀmir.",
     "Tāʾ du féminin écrite tāʾ → arrêt avec le hāʾ.",
     "Mots nommés : al-lāta, marḍāta, hayhāta ; wa-ka-ayyin arrêté par la nūn malgré sa graphie en yāʾ."]))
L.append(lesson(BOOK, "pdf-mut23h2x-374",
    "Elle poursuit l'arrêt conforme à la graphie (bays 381-383).",
    "Leçon 8",
    "الأبيات 381-383 :\n" + bq([
        "381 - وَمَالِ لَدَى الْفُرْقَانِ وَالْكَهْفِ وَالنِّسَا وَسَالَ عَلَى مَا حَجَّ وَالْخُلْفُ رُتِّلَا",
        "382 - وَيَا أَيُّهَا فَوْقَ الدُّخَانِ وَأَيُّهَا لَدَى النُّورِ وَالرِّحْمنِ رَافَقْنَ حُمَّلاَ",
        "383 - وَفي الْهَا عَلَى الإِتْبَاعِ ضَمَّ ابْنُ عَامِرٍ لَدَى الْوَصْلِ وَالْمَرْسُومِ فِيهِنَّ أَخْيَلَا"]),
    [("Le texte du poème (bays 381-383)",
      "Cas de mālī dans al-Furqān, al-Kahf et an-Nisāʾ : arrêt conforme au tracé, avec divergence rapportée sur la suite. yā ayyuhā dans ad-Dukhān, et ayyuhā dans an-Nūr et ar-Raḥmān : harmonisés avec les porteurs du texte. La hāʾ qui suit : Ibn ʿĀmir la prononce avec ḍamm à la jonction, conformément au tracé dans tous ces cas."),
     ("La doctrine du chapitre",
      "La fidélité au tracé ʿuthmānien commande l'arrêt jusqu'au détail des lettres : mālī s'arrête par le yāʾ du tracé, ayyuhā selon sa graphie, et la hāʾ reçoit sa voyelle du tracé chez Ibn ʿĀmir. Doctrine : l'écrit règle l'oral — la copie du muṣḥaf fait partie de la discipline du lecteur.")],
    ["mālī (al-Furqān, al-Kahf, an-Nisāʾ) : arrêt conforme au tracé.",
     "yā ayyuhā (ad-Dukhān, an-Nūr, ar-Raḥmān) : harmonisé avec le texte.",
     "Ibn ʿĀmir : hāʾ prononcée avec ḍamm à la jonction, selon le tracé."]))

pose_lessons(BOOK, L)
