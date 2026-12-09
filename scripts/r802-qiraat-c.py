#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R802 — qiraat-tanawi-2, poses C : pdf-mut23h2v-296 → 302 (leçons 15-21, bays 262-310)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "qiraat-tanawi-2"
L = []

L.append(lesson(BOOK, "pdf-mut23h2v-296",
    "Elle traite le dāl de « qad » et le tāʾ du féminin au dévoilement et à la fusion (bays 262-269).",
    "Leçon 15",
    "الأبيات 262-269 :\n" + bq([
        "262 - وَقَدْ سَحَبَتْ ذَيْلًا ضَفَا ظَلَّ زَرْنَبٌ جَلَتْهُ صِبَاهُ شَائِقًا وَمُعَلَّلَا",
        "263 - فَأَظْهَرَهَا نَجْمٌ بَدَا دَلَّ وَاضِحًا وَأَدْغَمَ وَرْشٌ ضَرَّ ظَمْآنَ وَامْتَلَا",
        "264 - وَأَدْغَمَ مَرْوٍ وَاكِفٌ ضَيْرَ ذَابِلٍ زَوَى ظِلَّهُ وَغْرٌ تَسَدَّاهُ كَلْكِلَا",
        "265 - وَفِي حَرْفِ زَيَّنَا خِلَافٌ وَمُظْهِرِ هِشَامٌ بِصَادٍ حَرْفِهِ مُتَحَمِّلَا",
        "266 - وَأَبْدَتْ سَنَا ثَغْرٍ صَفَتْ زُرْقُ ظُلْمِهِ جَمَعْنَ وُرُودًا بَارِدًا عَطِرَ الطِّلَا",
        "267 - فَإِظْهَارُهُ دُرٌّ نَمَتْهُ بُدُورُهُ وَأَدْغَمَ وَرْشٌ ظَافِرًا وَمُخْوَلَا",
        "268 - وَأَظْهَرَ كَهْفٌ وَافِرٌ سَيْبُ جُودِهِ زَكِيٌّ وَفِيٌّ عُصْرَةً وَمُحَلِّلَا",
        "269 - وَأَظْهَرَ رَاوِيهِ هِشَامٌ لَهُدِّمَتْ وَفِي وَجَبَتْ خُلْفُ ابْنِ ذَكْوَانَ يُفْتَلَا"]),
    [("Le dāl de qad (bays 262-264)",
      "Le dāl de qad : dévoilé en règle chez les lecteurs nommés ; la fusion est rapportée chez Warsh et d'autres lecteurs — les chaînes nommées la portent. Chaque cas fait une loi : le dévoilement reste la conduite de référence, la fusion une transmission bordée."),
     ("Le tāʾ du féminin (bays 265-269)",
      "Le cas du mot zayyanā porte une divergence avec décision chez Hishām, qui dévoile en se chargeant de la lettre. La série nominée du tāʾ du féminin se dévoile chez les lecteurs cités ; la fusion est rapportée chez Warsh, et le cas de la sourate de la Caverne fait règle ; la transmission de Hishām dévoile, et wajabat fixe la loi chez la chaîne d'Ibn Dhakwān avec divergence rapportée. Doctrine : dévoilement en règle pour les deux motifs — la fusion reste la conduite de quelques voies nommées.")],
    ["Le dāl de qad se dévoile en règle ; fusion rapportée chez Warsh et des chaînes nommées.",
     "zayyanā : divergence avec décision chez Hishām (dévoilement chargé).",
     "Le tāʾ du féminin se dévoile en règle ; wajabat fixe la loi chez la chaîne d'Ibn Dhakwān."]))
L.append(lesson(BOOK, "pdf-mut23h2v-297",
    "Elle traite le lām de « hal » et de « bal » puis l'accord des lecteurs sur la fusion des voisines (bays 270-276).",
    "Leçon 16",
    "الأبيات 270-276 :\n" + bq([
        "270 - أَلَا بَلْ وَهَلْ تَرْوِي ثَنَا ظَعْنِ زَيْنَبٍ سَمِيرَ نَوَاهَا طِلْحُ ضُرٍّ وَمُبْتَلَا",
        "271 - فَأَدْغَمَهَا رَاوٍ وَأَدْغَمَ فَاضِلٌ وَقُورٍ ثَنَاهُ سَرُّ تَيْمًا وَقَدْ حَلَا",
        "272 - وَبَلْ فِي النِّسَاءِ خَلَّادُهُمْ بِخِلَافِهِ وَفِي هَلْ تَرَى الْإِدْغَامُ حُبًّا وَحُمِّلَا",
        "273 - وَأَظْهِرْ لَدَى وَاعٍ نَبِيلٍ ضَمَانُهُ وَفِي الرَّعْدِ هَلْ وَاسْتَوْفِ لَا زَاجِرًا هَلَا",
        "274 - وَلَا خُلْفَ فِي الْإِدْغَامِ إِذْ ذَلَّ ظَالِمٌ وَقَدْ تَيَّمَتْ دَعْدٌ وَسِيمًا تَبَتَّلَا",
        "275 - وَقَامَتْ تُرِيهِ دُمْيَةٌ طِيْبُ وَصْفِهَا وَقُلْ بَلْ وَهَلْ رَاهَا لَبِيبٌ وَيُعْقِلَا",
        "276 - وَمَا أَوْلُ الْمِثْلَيْنِ فِيهِ مُسَكَّنٌ فَلَا بُدَّ مِنْ إِدْغَامِهِ مُتَمَثِّلَا"]),
    [("Le lām de hal et bal (bays 270-273)",
      "Le lām de hal et de bal : fusion rapportée par des chaînes nommées — bal dans an-Nisāʾ tranche pour les khallād selon la divergence, hal dans ar-Raʿd fixe le dévoilement, et l'accomplissement n'y est pas empêché. Doctrine : le lām de ces deux particules se dévoile en règle — la fusion reste une conduite de voies nommées."),
     ("L'accord sur les voisines quiescentes (bays 274-276)",
      "L'accord des lecteurs tombe sur les voisins articulatoires quiescents : partout où la lettre entrante est quiescente, la fusion est la loi commune sans partage — y compris pour le couple de mots identiques dont la première lettre est quiescente. Le bāb s'ouvre ainsi sur le principe unanime qui servira de fond aux cas nommés suivants.")],
    ["Le lām de hal et bal se dévoile en règle ; fusions rapportées chez des chaînes nommées.",
     "bal dans an-Nisāʾ (khallād) et hal dans ar-Raʿd : cas fixés.",
     "Lettre entrante quiescente : fusion unanime — principe commun du bāb (bay 274-276)."]))
L.append(lesson(BOOK, "pdf-mut23h2v-298",
    "Première moitié des lettres de voisinage articulatoire (bays 277-281).",
    "Leçon 17",
    "الأبيات 277-281 :\n" + bq([
        "277 - وَإِدْغَامُ بَاءِ الْجَزْمِ فِي الْفَاءِ قَدْ رَسَا حَمِيدًا وَخَيِّرْ فِي يَتُبْ قَاصِدًا وَلَا",
        "278 - وَمَعْ جَزْمِهِ يَفْعَلْ بِذَلِكَ سَلَّمُوا وَنَخْسِفْ بِهِمْ رَاعُوا وَشَذًّا تَثَقُّلَا",
        "279 - وَعُذْتُ عَلَى إِدْغَامِهِ وَنَبَذْتُهَا شَوَاهِدُ حَمَّادٍ وَأَوْرِثْتُمُوا حَلَا",
        "280 - لَهُ شَرْعُهُ وَالرَّاءُ جَزْمًا بِلَامِهَا كَوَاصِبِرْ لِحُكْمِ طَالَ بُالْخُلْفُ يَذْبُلَا",
        "281 - وَيَاسِينَ أَظْهِرْ عَنْ فَتًى حَقُّهُ بَدَا وَنُونَ وَفِيهِ الْخُلْفُ عَنْ وَرْشِهِمْ خَلَا"]),
    [("Les paires nommées (bays 277-281)",
      "Les lettres de voisinage articulatoire font l'objet de paires nommées : le bāʾ du jussif fusionne dans le fāʾ chez Ḥamza, avec une alternative dans yatub ; avec son jussif, yafʿal se lit de la même manière ; nakhshif bihim et la conduite attendue ; ʿūdhtu sur la fusion, avec des témoins de Ḥammād devant lesquels certains refusent ; le rāʾ du jussif dans son lām avec divergence rapportée ; et dans Yā-Sīn, le dévoilement fait règle — divergence rapportée de Warsh."),
     ("La doctrine du chapitre",
      "Chaque paire de voisines fait une loi : le poème nomme le mot, la conduite et la chaîne. L'élève retient le principe du voisinage articulatoire — deux lettres proches par le point d'émission tendent à la fusion — mais les cas nommés du poème règlent chaque site, avec leurs divergences attestées.")],
    ["Le bāʾ du jussif fusionne dans le fāʾ chez Ḥamza ; alternative dans yatub.",
     "ʿūdhtu : fusion soutenue — témoins de Ḥammād devant lesquels certains refusent.",
     "Dans Yā-Sīn le dévoilement fait règle — divergence rapportée de Warsh."]))
L.append(lesson(BOOK, "pdf-mut23h2v-299",
    "Deuxième moitié des lettres de voisinage articulatoire (bays 282-285).",
    "Leçon 18",
    "الأبيات 282-285 :\n" + bq([
        "282 - وَحِرْمِيُّ نَصْرٍ صَادَ مَرْيَمَ مَنْ يُرِدْ ثَوَابَ لَبِثْتَ الْفَرْدَ وَالْجَمْعُ وَصَّلَا",
        "283 - وَطَاسِينَ عِنْدَ الْمِيمِ فَازَ اتَّخَذْتُمْ أَخَذْتُمْ وَفِي الْإِفْرَادِ عَاشِرَ دَغْفُلَا",
        "284 - وَفِي ارْكَبْ هُدًى بَرٌّ قَرِيبٌ بِخُلْفِهِمْ كَمَا ضَاعَ جَاءَ يَلْهَثْ لَهُ دَارِ جُهَّلَا",
        "285 - وَقَالُونَ ذُو خُلْفٍ وَفِي الْبَقَرَةِ فَقُلْ يُعَذِّبْ دَنَا بِالْخُلْفُ جُودًا وَمُوبِلَا"]),
    [("Les cas nommés (bays 282-285)",
      "Le mot de Maryam (ḥirmiyy) où le singulier se lit comme le pluriel par chaîne ; dans ṭā-sīn-mīm, les formes ittakhadhtum et akhadhtum, plus le cas du singulier avec une chaîne rapportée ; arkab hudā avec division rapportée, comme ḍāʿa jāʾa yalhath. Verdict final : divergence de Qālūn, et dans al-Baqara la chaîne est rapportée avec générosité."),
     ("La doctrine du chapitre",
      "Le bāb se referme comme une guirlande : chaque paire de voisines fait loi. La doctrine générale du voisinage articulatoire s'éprouve dans le détail des cas — le poème ne laisse aucun site sans son énoncé, et la mémoire des chaînes fait partie de la maîtrise du bāb.")],
    ["ḥirmiyy (Maryam) : le singulier se lit comme le pluriel par chaîne.",
     "ṭā-sīn-mīm : ittakhadhtum et akhadhtum, avec le cas du singulier.",
     "arkab hudā : division rapportée, comme ḍāʿa jāʾa yalhath — verdict de Qālūn."]))
L.append(lesson(BOOK, "pdf-mut23h2v-300",
    "Elle pose les règles communes du nūn quiescent et du tanwīn chez les sept lecteurs (bays 286-290).",
    "Leçon 19",
    "الأبيات 286-290 :\n" + bq([
        "286 - وَكُلُّهُمُ التَّنْوِينَ وَالنُّونَ أَدْغَمُوا بِلَا غُنَّةٍ فِي اللَّامِ وَالرَّا لِيَجْمُلَا",
        "287 - وَكُلٌّ بِيَنْمُو أَدْغَمُوا مَعَ غُنَّةٍ وَفِي الْوَاوِ وَالْيَاءِ دُونَهَا خَلَفٌ تَلَا",
        "288 - وَعِنْدَهُمَا لِلْكُلِّ أَظْهِرْ بِكِلْمَةٍ مَخَافَةَ إِشْبَاهِ الْمُضَاعَفِ أَثْقَلَا",
        "289 - وَعِنْدَ حُرُوفِ الْحَلْقِ لِلْكُلِّ أُظْهِرَا أَلَا هَاجَ حُكْمٌ عَمَّ خَالِيهِ غُفَّلَا",
        "290 - وَقَلْبُهُمَا مِيمًا لَدَى الْبَاءِ وَأَخْفِيَا عَلَى غُنَّةٍ عِنْدَ الْبَوَاقِي لِيَكْمُلَا"]),
    [("Le texte du poème (bays 286-290)",
      "La loi commune des sept lecteurs pour le nūn quiescent et le tanwīn : fusion sans nasalisation dans le lām et le rāʾ — unanimité ; fusion avec ġunna dans les lettres dites yarmalūn, avec divergence rapportée dans la wāw et le yāʾ ; dévoilement devant une lettre identique du même mot, de peur de confondre avec la géminée ; dévoilement devant les lettres de la gorge — règle partagée ; conversion en mīm devant le bāʾ, et dissimulation (ikhfāʾ) devant le reste des lettres, avec ġunna."),
     ("La doctrine du chapitre",
      "La règle est assimilée d'une traite chez les sept lecteurs ; les disputes ne portent que sur les deux cas nommés — la wāw et le yāʾ du groupe yarmalūn. L'élève retient le carré complet : fusion sèche, fusion nasalée, dévoilement, conversion, dissimulation — chacun commandé par la lettre qui suit.")],
    ["lām et rāʾ : fusion sans ġunna — unanimité des sept.",
     "yarmalūn : fusion avec ġunna (divergence rapportée sur wāw et yāʾ).",
     "Identique du même mot et lettres de la gorge : dévoilement ; bāʾ : conversion en mīm ; le reste : ikhfāʾ avec ġunna."]))
L.append(lesson(BOOK, "pdf-mut23h2v-301",
    "Elle ouvre le grand bāb de l'imāla chez Ḥamza et al-Kisāʾī (bays 291-295).",
    "Leçon 20",
    "الأبيات 291-295 :\n" + bq([
        "291 - وَحَمْزَةُ مِنْهُمْ وَالْكِسَائِيُّ بَعْدَهُ أَمَالَا ذَوَاتِ الْيَاءِ حَيْثُ تَأَصَّلَا",
        "292 - وَتَثْنِيَةُ الْأَسْمَاءِ تَكْشِفُهَا وَإِنْ رَدَدْتَ إِلَيْكَ الْفِعْلَ صَادَفْتَ مَنْهَلَا",
        "293 - هَدَى وَاشْتَرَاهُ وَالْهَوَى وَهُدَاهُمْ وَفِي أَلِفِ التَّأْنِيثِ فِي الْكُلِّ مَيَّلَا",
        "294 - وَكَيْفَ جَرَتْ فَعْلَى فَفِيهَا وُجُودُهَا وَإِنْ ضُمَّ أَوْ يُفْتَحْ فَعَالَى فَحَصِّلَا",
        "295 - وَفِي اسْمٍ فِي الْاسْتِفْهَامِ أَنَّى وَفِي مَتَى مَعًا وَعَسَى أَيْضًا أَمَالَا وَقُلْ بَلَى"]),
    [("Le texte du poème (bays 291-295)",
      "Les deux inclinateurs sont Ḥamza et al-Kisāʾī : ils inclinent les alifs issus du yāʾ là où il est originel (aṣāla). Le test du duel : le féminin des noms au duel lève le yāʾ originel ; et chez le verbe, là où le passé portait un yāʾ, on incline. Les mots d'école nommés : hadā, ishtarāhu, al-hawā, hudāhum — et l'inclinaison de l'alif du féminin chez tous. La règle de la forme verbale fait l'objet du bay 294 (kayfa jarat faʿlā), avec les cas du ḍamm et de l'ouverture. Les mots d'interrogation annā, matā, ʿasā sont inclinés par les deux maîtres."),
     ("La doctrine du chapitre",
      "L'imāla est le geste d'école koufien par excellence chez les deux lecteurs ; les instruments phonétiques — duel, passé — restaurent le yāʾ originel qui commande l'inclinaison. L'élève retient le test de l'origine : si la yāʾ ressort au duel ou au passé, l'alif s'incline.")],
    ["Deux inclinateurs : Ḥamza et al-Kisāʾī — l'imāla des alifs d'origine yāʾ.",
     "Test du duel et du passé : là où la yāʾ ressort, l'alif s'incline (hadā, ishtarāhu...).",
     "Mots d'interrogation inclinés : annā, matā, ʿasā."]))
L.append(lesson(BOOK, "pdf-mut23h2v-302",
    "Elle traite l'imāla des alifs écrits yāʾ dans le muṣḥaf (bays 296-302).",
    "Leçon 21",
    "الأبيات 296-302 :\n" + bq([
        "296 - وَمَا رَسَمُوا بِالْيَاءِ غَيْرَ لَدَى وَمَا زَكَى وَإِلَى مِنْ بَعْدُ حَتَّى وَقُلْ عَلَى",
        "297 - وَكُلُّ ثُلَاثِيٍّ يَزِيدُ فَإِنَّهُ مُمَالٌ كَزَكَّاهَا وَأَنْجَى مَعَ ابْتَلَى",
        "298 - وَلَكِنَّ أَحْيَا عَنْهُمَا بَعْدَ وَاوِهِ وَفِيمَا سَوَاهُ لِلْكِسَائِيِّ مُيِّلَا",
        "299 - وَرُءْيَايَ وَالرُّءْيَا وَمَرْضَاتِ كَيْفَمَا أَتَى وَخَطَايَا مِثْلُهُ مُتَقَبَّلَا",
        "300 - وَمَحْيَاهُمُو أَيْضًا وَحَقَّ تُقَاتِهِ وَفِي قَدْ هَدَانِي لَيْسَ أَمْرُكَ مُشْكِلَا",
        "301 - وَفِي الْكَهْفِ أَنْسَانِي وَمِنْ قَبْلُ جَاءَ مَنْ عَصَانِي وَأَوْصَانِي بِمَرْيَمَ يُجْتَلَا",
        "302 - وَفِيهَا وَفِي طَاسِينَ آتَانِيَ الَّذِي أَذَعْتُ بِهِ حَتَّى تَضَوَّعَ مَنْدَلَا"]),
    [("Le texte du poème (bays 296-302)",
      "Les alifs écrits yāʾ dans le muṣḥaf s'inclinent chez les deux maîtres — la liste closée du poème : ladā, zakā, ilā, baʿdu, ḥattā, ʿalā. Tout verbe trilitère auquel s'ajoute une lettre voit sa finale inclinée : zakkāhā, anjā, ibtalā — sauf les cas rapportés. Le verbe aḥyā fait exception après sa wāw chez les deux ; dans le reste, al-Kisāʾī incline. La famille miroir de la vision : ruʾyāya, ar-ruʾyā, marḍāti — comme khaṭāyā. Suivent maḥyāhum, ḥaqqa tuqātihi, qad hadānī, ansānī (al-Kahf), ʿaṣānī, awṣānī (Maryam) — et dans Maryam et ṭā-sīn-mīm, le site ātānī (adhaʿtu)."),
     ("La doctrine du chapitre",
      "L'inclinaison tombe sur les mots dont l'alif est mué en yāʾ — la liste se tient par la mémoire verbale. Le poème distingue la règle (tout trilitère augmenté s'incline) de ses exceptions nominées (aḥyā après wāw), et borde chaque cas par son site coranique.")],
    ["Les alifs écrits yāʾ s'inclinent : ladā, zakā, ilā, baʿdu, ḥattā, ʿalā — hors exception.",
     "Tout trilitère augmenté s'incline ; aḥyā après sa wāw échappe chez les deux.",
     "Cas nommés : ruʾyāya, maḥyāhum, hadānī, ansānī, ʿaṣānī, awṣānī, ātānī."]))

pose_lessons(BOOK, L)
