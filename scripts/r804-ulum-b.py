#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R804 — ulum-hadith-tanawi-3, poses B : N07-N12 (pdf-mut23h31-535 → 540)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "ulum-hadith-tanawi-3"
L = []

L.append(lesson(BOOK, "pdf-mut23h31-535",
    "Séance d'activités de consolidation de la première période (leçons 2 à 6).",
    "Leçon 7",
    "أنشطة وتطبيقات على دروس غريب الحديث ومشكله، رواية سيئ الحفظ، أقسام الحديث باعتبار منتهاه وباعتبار العلو والنزول والتحمل والأداء.\n"
    "ومن الأنشطة المقترحة في هذه الحصة:\n" + bq([
        "- إسناد كل مصطلح إلى بابه: غريب، مشكل، جهالة، شاذ، مختلط، مرفوع، موقوف، مقطوع، أثر، مسند.",
        "- تمييز مجهول العين ومجهول الحال (المستور) في مسانيد معروضة على الطلبة.",
        "- ترتيب صيغ الأداء الثماني على مراتبها مع بيان سبب التقديم.",
        "- استخراج قسم العلو أو النزول من سند مختار وبيان نوعه (موافقة، بدل، مساوة، مصافحة)."]),
    [("La place de la séance",
      "Fin de la première période : applications sur le ġarīb et le muškil, sur le faible de mémoire, et sur les trois dossiers des catégories du hadith — le terme (marfūʿ/mawqūf/maqṭūʿ), l'élévation et l'abaissement, la réception et l'émission. Le travail s'appuie sur les textes du matn consignés dans les leçons."),
     ("Exemples d'activités proposées",
      "Quatre familles d'exercices : rattacher chaque terme à son dossier (ġarīb, muškil, jahāla, shādh, muḫtaliṭ, marfūʿ, mawqūf, maqṭūʿ, aṯar, musnad) ; distinguer mağhūl al-ʿayn et mağhūl al-ḥāl (al-masṭūr) sur des chaînes présentées ; ordonner les huit formules d'émission selon leurs rangs avec la raison de chaque rang ; extraire d'une chaîne choisie son espèce d'ʿulūw (muwāfaqa, badal, musāwā, muṣāfaḥa) ou de nuzūl. Les énoncés exacts du fascicule restent indisponibles — la séance est composée de travail.")],
    ["La séance relie les dossiers du matn de la première période.",
     "Exercices : termes→dossiers, deux degrés de jahāla, rang des formules, espèces d'ʿulūw/nuzūl.",
     "Les énoncés officiels du fascicule restent à recopier (indisponible)."],
    "les exercices exacts du fascicule habous sont indisponibles (portail hors service) — la séance est composée à partir des chapitres du cours, à remplacer par les énoncés officiels."))
L.append(lesson(BOOK, "pdf-mut23h31-536",
    "Elle traite deux dossiers jumeaux : le précédent et le subséquent (sābiq/lāḥiq), et l'omis (muḥmal).",
    "Leçon 8",
    "قال حفظ: «وَإِنِ اشْتَرَكَ اثْنَانِ عَنْ شَيْخٍ وَتَقَدَّمَ مَوْتُ أَحَدِهِمَا فَهُوَ السَّابِقُ وَاللَّاحِقُ. وَإِنْ رَوَى عَنْ اثْنَيْنِ مُتَّفِقَيِ الِاسْمِ وَلَمْ يَتَمَيَّزَا، فَبِاخْتِصَاصِهِ بِأَحَدِهِمَا يَتَبَيَّنُ الْمُهْمَلُ.»",
    [("Le précédent et le subséquent (sābiq wa-l-lāḥiq)",
      "Quand deux transmetteurs partagent un même maître et que le décès de l'un précède celui de l'autre : celui qui meurt d'abord est le sābiq, l'autre le lāḥiq. Le rang se mesure par la mort, non par la naissance — la règle des chaînes documente la rencontre, et la mort fixe l'ordre."),
     ("L'omis (muḥmal)",
      "Un hadith transmis d'après deux homonymes sans que le transmetteur les distingue : c'est en précisant lequel des deux qu'il a entendu qu'on lève l'ambiguïté. Le muḥmal constitue une énigme des chaînes ; le matn en fait loi : l'attribution à l'un des homonymes éclaire le négligé. Doctrine : les deux dossiers se résolvent par précision — dates pour l'ordre, désignation pour les homonymes.")],
    ["sābiq/lāḥiq : deux disciples d'un même maître — l'ordre se fixe par la mort.",
     "muḥmal : transmission de deux homonymes non distingués — la désignation lève l'ambiguïté.",
     "Les deux dossiers se résolvent par précision : dates et désignation."]))
L.append(lesson(BOOK, "pdf-mut23h31-537",
    "Elle traite le déni du maître et le musalsal.",
    "Leçon 9",
    "قال حفظ: «وَإِنْ جَحَدَ مَرْوِيَّهُ جَزْمًا: رُدَّ، أَوِ احْتِمَالًا: قُبِلَ فِي الأَصَحِّ. وَفِيهِ: حَدِيثُ »مَنْ حَدَّثَ وَنَسِيَ«. وَإِنِ اتَّفَقَ الرُّوَاةُ فِي صِيَغِ الأَدَاءِ أَوْ غَيْرَهَا مِنَ الْحَالَاتِ فَهُوَ الْمُسَلْسَلُ.»",
    [("Le déni du maître (inkār al-shaykh)",
      "Si le maître nie fermement avoir dit ce que le disciple lui attribue, le récit est rejeté ; si son déni n'est que probable, il est admis selon le plus juste. Al-Khaṭīb a traité ce dossier ; le matn y attache le hadith de celui qui transmet puis oublie (« man ḥaddaṯa wa-nasiya »). La sagesse du droit : que personne ne croie que l'oubli n'affecte pas le plus grand des maîtres."),
     ("Le musalsal",
      "La chaîne où les transmetteurs s'accordent — soit dans les formules de transmission (tous disent « samiʿtu », ou « anbaʾanī »), soit dans un autre état : mêmes gestes (le musalsal de la main, transmis de main en main), mêmes lieux, mêmes âges des transmetteurs, ou paroles identiques. Doctrine : le déni juge la fiabilité du lien ; le musalsal, à l'inverse, en marque l'insistance — deux instruments d'examen des chaînes.")],
    ["Déni fermé du maître → rejet ; déni probable → accepté selon le plus juste.",
     "Le matn y attache le hadith de celui qui transmet puis oublie.",
     "musalsal : accord des transmetteurs dans la formule ou l'état — main en main, lieux, âges, paroles."]))
L.append(lesson(BOOK, "pdf-mut23h31-538",
    "Elle détaille les trois formules les plus hautes : le samāʿ, l'inbāʾ, la transmission par « ʿan ».",
    "Leçon 10",
    "[المرجع: قول حفظ: «وَصِيَغُ الأَدَاءِ: سَمِعْتُ وَحَدَّثَنِي، ثُمَّ أَخْبَرَنِي، وَقَرَأْتُ عَلَيْهِ، ثُمَّ قُرِئَ عَلَيْهِ وَأَنَا أَسْمَعُ، ثُمَّ أَنْبَأَنِي...» — انظر الدرس 6.]\n"
    "وتفصيل الصيغ الثلاث الأولى: السماع وهو أعلى المراتب؛ والإنباء المقارب له؛ والعنعنة وهي أضعف الصيغ إذا لم يكن معها تدليس، ومن قواعدها: تُقبل من الثقات، وعند المضطرب يلزم صريح السماع.",
    [("Le samāʿ et l'inbāʾ",
      "al-samāʿ : le disciple entend directement le maître — la plus haute formule (« samiʿtu » ou « ḥaddathanī », la deuxième plus explicite selon certains). al-inbāʾ (« anbaʾanī ») : quasi équivalente du samāʿ — l'information directe."),
     ("La transmission par « ʿan » (al-ʿanʿana)",
      "La formule la plus faible, sauf quand elle ne cache pas de tadlīs (l'occultation du maillon) — dans ce cas elle atteste le lien direct. Règles d'usage : admise des maîtres de fiabilité avérée (comme al-Zuhrī, Ibn Sirīn), tandis que chez le mudallis il faut la formule explicite du samāʿ pour que le récit tienne. Doctrine : la valeur d'une formule se mesure à ce qu'elle garantit du lien — et le tadlīs en est la mesure du risque.")],
    ["samāʿ : la plus haute formule — le disciple entend directement.",
     "inbāʾ : quasi équivalent du samāʿ ; ʿan : la plus faible, admise sans tadlīs chez les thiqāt.",
     "Chez le mudallis : la formule explicite du samāʿ est exigée."]))
L.append(lesson(BOOK, "pdf-mut23h31-539",
    "Elle détaille les deux modes écrits de la licence : la correspondance (mukātaba) et la remise (munāwala).",
    "Leçon 11",
    "[المرجع: قول حفظ: «...ثُمَّ نَاوَلَنِي، ثُمَّ شَافَهَنِي، ثُمَّ كَتَبَ إِلَيَّ... وَاشْتَرَطُوا فِي صِحَّةِ الْمُنَاوَلَةِ اقْتِرَانَهَا بِالإِذْنِ بِالرِّوَايَةِ وَهِيَ أَرْفَعُ أَنْوَاعِ الإِجَازَةِ.» — الدرس 6.]\n"
    "وتفصيل المكاتبة (الإرسال بالكتاب) والمناولة (التسليم المباشر بالإذن).",
    [("La mukātaba",
      "Le maître envoie son livre au disciple par écrit — al-Khaṭīb l'a traitée. Elle équivaut à l'inbāʾ si le maître autorise le récit d'après l'écrit ; sans l'autorisation, le livre reste un document, non une voie."),
     ("La munāwala",
      "La remise directe : le maître donne le texte de main en main, licencié pour la transmission — accompagnée de l'autorisation (idhn), c'est, dans le matn, le plus haut rang de l'ijāza. La remise non accompagnée reste sans effet : le droit exige que la remise soit consciente — sinon rien ne distingue le hadith pris du livre d'un hadith volé. Doctrine : les modes écrits passent par l'autorisation explicite — la conscience du geste est la condition du lien.")],
    ["mukātaba : livre envoyé — équivaut à l'inbāʾ avec autorisation.",
     "munāwala + idhn : le plus haut rang de l'ijāza.",
     "Remise sans autorisation : sans effet — la remise doit être consciente."]))
L.append(lesson(BOOK, "pdf-mut23h31-540",
    "Elle détaille les modes faibles de la transmission licenciée : wijāda, waṣiyya, iʿlām, ijāza et ses degrés.",
    "Leçon 12",
    "[المرجع: قول حفظ: «وَكَذَا اشْتَرَطُوا الإِذْنَ فِي الوِجَادَةِ وَالْوَصِيَّةِ بِالْكِتَابِ وَفِي الإِعْلاَمِ، وَإِلَّا فَلَا عِبْرَةَ بِذَلِكَ، كَالإِجَازَةِ الْعَامَّةِ وَلِلْمَجْهُولِ وَلِلْمَعْدُومِ عَلَى الأَصَحِّ فِي جَمِيعِ ذَلِكَ.» — الدرس 6.]\n"
    "وتفصيل الوجادة، والوصية بالكتاب، والإعلام، ومراتب الإجازة.",
    [("La wiğāda, la waṣiyya et l-iʿlām",
      "al-wiğāda : trouver un texte d'un maître sans avoir entendu ni reçu — admise par certains, refusée par d'autres ; selon le matn elle exige l'autorisation pour être valide. al-waṣiyya : le legs du livre — le maître légue son texte au disciple qui s'en autorise. al-iʿlām : la notification — le maître apprend au disciple que tel texte est le sien ; même règle."),
     ("L'ijāza et ses degrés",
      "La licence : la plus haute jointe à la remise (munāwala) ; l'ijāza générale, la licence faite au mağhūl (l'inconnu) et au maʿdūm (l'être non né) sont sans effet selon le plus juste. Doctrine commune du dossier : aucune transmission ne compte si elle n'est pas licenciée et appréhendée — les modes faibles ne valent que par l'autorisation du maître.")],
    ["wiğāda : trouvaille — valide avec l'autorisation ; waṣiyya : legs du livre ; iʿlām : notification.",
     "ijāza : la plus haute jointe à la munāwala ; générale, à l'inconnu, à l'être non né : sans effet.",
     "Doctrine du dossier : licenciée et appréhendée — sinon rien ne compte."]))

pose_lessons(BOOK, L)
