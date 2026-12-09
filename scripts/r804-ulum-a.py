#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R804 — ulum-hadith-tanawi-3, poses A : N01-N06 (pdf-mut23h31-529 → 534).
Livraison IA-4 parties 1 : matn Nukhbat al-Fikr consigné (damas.nur.nu × wikisource), htmlFr structurés."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "ulum-hadith-tanawi-3"
L = []

L.append(lesson(BOOK, "pdf-mut23h31-529",
    "Entrée hors-série : les cycles de formation scientifique, administrative et sanitaire joints au dossier du manuel.",
    "Leçon 1",
    "مادة تنظيمية افتتاحية: عرض الدورات العلمية التكوينية والإدارية والصحية المؤطرة لموسم الحج، وعلاقتها بمشروع الإصلاح العلمي وموقع التعليم العتيق فيه. [المحتوى الرسمي في انتظار توفر الوثيقة الرسمية]",
    [("Le document d'encadrement",
      "Cette entrée porte les cycles de formation scientifique, administrative et sanitaire du programme d'encadrement des pèlerins — un document ministériel joint au dossier du livre mais qui ne relève pas du matn de sciences du hadith. Le document exact (programme d'encadrement 1446) n'est pas accessible : le portail habous est hors service et la référence dévie vers un dossier de willenage."),
     ("Sa place dans le livre",
      "Le livre la conserve par exactitude d'intégration : elle ouvre le fascicule officiel sans rapport direct avec la matière (le matn Nukhbat al-Fikr d'Ibn Ḥajar et son commentaire). Valeur doctrinale nulle pour le cours — à recopier du document officiel dès son retour.")],
    ["Entrée hors-série : document ministériel d'encadrement du pèlerinage — hors matn.",
     "Contenu introuvable en ligne (portail habous hors service, référence déviée).",
     "À recopier du document officiel dès son retour."],
    "contenu ministériel introuvable en ligne (pdfUrl dévié, portail 404) — repère posé, à remplacer par le document officiel."))
L.append(lesson(BOOK, "pdf-mut23h31-530",
    "Elle traite le vocabulaire rare et obscur du hadith et l'anonymat du transmetteur.",
    "Leçon 2",
    "قال حفظ: «وَلَا يَجُوزُ تَعَمُّدُ تَغْيِيرِ الْمَتْنِ بِالنَّقْصِ وَالْمُرَادِفِ إِلَّا لِعَالِمٍ بِمَا يُحِيلُ الْمَعَانِي. فَإِنْ خَفِيَ الْمَعْنَى احْتِيجَ إِلَى شَرْحِ الْغَرِيبِ وَبَيَانِ الْمُشْكِلِ. ثُمَّ الْجَهَالَةُ: وَسَبَبُهَا أَنَّ الرَّاوِيَ قَدْ تَكْثُرُ نُعُوتُهُ فَيُذْكَرُ بِغَيْرِ مَا اشْتُهِرَ بِهِ لِغَرَضٍ، وَصَنَّفُوا فِيهِ الْمُوَضِّحَ. وَقَدْ يَكُونُ مُقِلًّا فَلَا يَكْثُرُ الأَخْذُ عَنْهُ، وَصَنَّفُوا فِيهِ الوِحْدَانَ. أَوْ لَا يُسَمَّى اخْتِصَارًا، وَفِيهِ المُبْهَمَاتُ، وَلَا يُقْبَلُ المُبْهَمُ وَلَوْ أُبْهِمَ بِلَفْظِ التَّعْدِيلِ عَلَى الأَصَحِّ. فَإِنْ سُمِّيَ وَانْفَرَدَ وَاحِدٌ عَنْهُ فَمَجْهُولُ الْعَيْنِ، أَوِ اثْنَانِ فَصَاعِدًا وَلَمْ يُوَثَّقْ فَمَجْهُولُ الْحَالِ، وَهُوَ الْمَسْتُورُ.»",
    [("Le vocabulaire rare (ġarīb) et le problème (muškil)",
      "Il n'est pas permis de changer volontairement le texte du hadith par omission ou synonymie, sauf à un savant qui sait ce qui ruine les sens. Dès que le sens se voile, on recourt à l'explication du ġarīb — genre où al-Khaṭṭābī, Abū ʿUbayd et Ibn Qutayba ont composé — et à l'élucidation du muškil (Ibn Fūrak, al-Bukhārī et al-Khaṭīb y œuvrent) : la première porte sur le vocabulaire, la seconde sur le sens."),
     ("L'anonymat du transmetteur (jahāla)",
      "Trois causes : ses surnoms se multiplient et on le cite par autre chose que sa notoriété (genre al-Muwaḍḍiḥ) ; il est trop peu suivi pour qu'on compose sur ses seuls cas (genre al-Wuḥdān d'Ibn Ḥajar) ; ou on le cite sans nom (muḥham — inacceptable même au nom de la taʿdīl, selon le plus juste). Les deux degrés de jahāla nommée : un seul transmetteur le relie = mağhūl al-ʿayn ; deux ou plus sans taṯqīq = mağhūl al-ḥāl, dit al-masṭūr.")],
    ["Ne pas changer le texte volontairement — sinon à un savant qui sait ce qui ruine les sens.",
     "ġarīb = vocabulaire ; muškil = sens — deux genres de compilation dédiés.",
     "jahāla : trois causes ; mağhūl al-ʿayn (un seul voie) ≠ mağhūl al-ḥāl (deux ou plus sans taṯqīq) = al-masṭūr."]))
L.append(lesson(BOOK, "pdf-mut23h31-531",
    "Elle traite la transmission du transmetteur de mémoire faible — et ses leçons voisines (bidʿa, wahm).",
    "Leçon 3",
    "قال حفظ: «ثُمَّ سُوءُ الْحِفْظِ: إِنْ كَانَ لَازِمًا فَهُوَ الشَّاذُّ عَلَى رَأْيٍ، أَوْ طَارِئًا فَالْمُخْتَلِطُ. وَمَتَى تُوبِعَ سَيِّئُ الْحِفْظِ بِمُعْتَبَرٍ، وَكَذَا الْمَسْتُورُ وَالْمُرْسَلُ وَالْمُدَلَّسُ: صَارَ حَدِيثُهُمْ حَسَنًا لَا لِذَاتِهِ بَلْ بِالْمَجْمُوعِ.» ومن بابه قوله: «ثُمَّ الْبِدْعَةُ: إِمَّا بِمُكَفِّرٍ أَوْ بِمُفَسِّقٍ. فَالْأَوَّلُ: لَا يَقْبَلُ صَاحِبَهَا الْجُمْهُورُ، وَالثَّانِي: يُقْبَلُ مَنْ لَمْ يَكُنْ دَاعِيَةً فِي الأَصَحِّ، إِلَّا أَنْ يَرْوِيَ مَا يُقَوِّي بِدْعَتَهُ فَيُرَدُّ عَلَى الْمُخْتَارِ.» وقبلها: «ثُمَّ الْوَهْمُ: إِنِ اطُّلِعَ عَلَيْهِ بِالْقَرَائِنِ وَجَمْعِ الطُّرُقِ: فَالْمُعَلَّلُ.»",
    [("Le cas du faible de mémoire (sūʾ al-ḥifẓ)",
      "Deux cas : si le défaut est habituel (lāzim), ses hadiths relèvent selon une opinion du chapitre du shādh — refusés ; s'il n'est qu'accidentel (ṭāriʾ), on entre dans le dossier du muḫtaliṭ (le confus). Règle de la règle : quand le mauvais mémorisant, le masṭūr, le mursil et le mudallis sont suivis par un témoin fiable, leur hadith devient ḥasan — non en lui-même, mais par l'ensemble des voies."),
     ("Les dossiers voisins du matn",
      "La bidʿa : si elle mène au takfīr du transmetteur, la majorité n'accepte pas ; si au fisq, on accepte du non-prédicateur, sauf ce qui renforce sa bidʿa — verdict explicité par al-Jawzajānī, maître d'al-Nasāʾī. Le waḥm découvert par indices et compilation des voies = hadith muʿallal (leçon voisine). Doctrine : la transmission se juge sur l'état du transmetteur et sur le concours des voies — jamais sur une voie isolée faible.")],
    ["Faible mémoire habituel → dossier du shādh (une opinion) ; accidentel → muḫtaliṭ.",
     "Suivi d'un témoin fiable : hadith ḥasan — par l'ensemble des voies, non en soi.",
     "bidʿa : takfīr → refus de la majorité ; fisq → accepté du non-prédicateur, sauf ce qui renforce sa bidʿa."]))
L.append(lesson(BOOK, "pdf-mut23h31-532",
    "Elle traite les catégories du hadith selon son terme — marfūʿ, mawqūf, maqṭūʿ.",
    "Leçon 4",
    "قال حفظ: «ثُمَّ الإِسْنَادُ: إِمَّا أَنْ يَنْتَهِيَ إِلَى النَّبِيِّ -صَلَّى اللَّهُ عَلَيْهِ وَسِلَّمَ- تَصْرِيحًا أَوْ حُكْمًا: مِنْ قَوْلِهِ أَوْ فِعْلِهِ أَوْ تَقْرِيرِهِ. أَوْ إِلَى الصَّحَابِيِّ كَذَلِكَ، وَهُوَ مَنْ لَقِيَ النَّبِيَّ مُؤْمِنًا بِهِ وَمَاتَ عَلَى الإِسْلَامِ، وَلَوْ تَخَلَّلَتْ رِدَّةٌ فِي الأَصَحِّ. أَوْ إِلَى التَّابِعِيِّ: وَهُوَ مَنْ لَقِيَ الصَّحَابِيَّ كَذَلِكَ. فَالأَوَّلُ: الْمَرْفُوعُ، وَالثَّانِي: الْمَوْقُوفُ، وَالثَّالِثُ: الْمَقْطُوعُ، وَمَنْ دُونَ التَّابِعِيِّ فِيهِ مِثْلُهُ، وَيُقَالُ لِلأَخِيرَيْنِ: الأَثَرُ. وَالْمُسْنَدُ: مَرْفُوعُ صَحَابِيٍّ بِسَنَدٍ ظَاهِرُهُ الاتِّصَالُ.»",
    [("Les trois pôles du terme",
      "L'isnād aboutit soit au Prophète (paix et salut sur lui) explicitement ou par règle (parole, acte ou approbation) — c'est le marfūʿ ; soit au Compagnon — celui qui a rencontré le Prophète en croyant en lui et est mort musulman, même si une rétraction s'est interposée, selon le plus juste — c'est le mawqūf ; soit au tābiʿī — qui a rencontré le Compagnon de même — c'est le maqṭūʿ. Sous le tābiʿī la même règle vaut ; les deux derniers s'appellent ensemble al-aṯar."),
     ("La notion sœur : le musnad",
      "Le musnad est le marfūʿ d'un Compagnon à la chaîne apparemment continue. Le mot porte deux sens dans l'usage : le hadith lui-même, ou le livre qui rassemble ces chaînes Compagnon par Compagnon — genre du Musnad de l'imam Aḥmad. Doctrine : le terme de la chaîne distribue la matière en trois dossiers nets ; la définition du Compagnon (rencontre + mort musulman) en est la clé.")],
    ["marfūʿ : au Prophète, explicitement ou par règle (parole, acte, approbation).",
     "mawqūf : au Compagnon (rencontre + mort musulman, même après une rétraction selon le plus juste) ; maqṭūʿ : au tābiʿī — les deux derniers = al-aṯar.",
     "musnad : marfūʿ d'un Compagnon à chaîne apparemment continue — hadith ou livre (Musnad d'Aḥmad)."]))
L.append(lesson(BOOK, "pdf-mut23h31-533",
    "Elle traite les catégories du hadith selon l'élévation et l'abaissement de la chaîne.",
    "Leçon 5",
    "قال حفظ: «فَإِنْ قَلَّ عَدَدُهُ: فَإِمَّا أَنْ يَنْتَهِيَ إِلَى النَّبِيِّ، أَوْ إِلَى إِمَامٍ ذِي صِفَةٍ عَلِيَّةٍ كَشُعْبَةَ. فَالأَوَّلُ: الْعُلُوُّ الْمُطْلَقُ، وَالثَّانِي: النِّسْبِيُّ. وَفِيهِ الْمُوَافَقَةُ: وَهِيَ الْوُصُولُ إِلَى شَيْخِ أَحَدِ الْمُصَنِّفِينَ مِنْ غَيْرِ طَرِيقِهِ. وَفِيهِ الْبَدَلُ: وَهُوَ الْوُصُولُ إِلَى شَيْخِ شَيْخِهِ كَذَلِكَ. وَفِيهِ الْمُسَاوَاةُ: وَهِيَ اسْتِوَاءُ عَدَدِ الإِسْنَادِ مِنَ الرَّاوِي إِلَى آخِرِهِ مَعَ إِسْنَادِ أَحَدِ الْمُصَنِّفِينَ. وَفِيهِ الْمُصَافَحَةُ: وَهِيَ الاسْتِوَاءُ مَعَ تِلْمِيذِ ذَلِكَ الْمُصَنِّفِ. وَيُقَابِلُ الْعُلُوَّ بِأَقْسَامِهِ: النُّزُولُ.» ومن بابه: «فَإِنْ تَشَارَكَ الرَّاوِي وَمَنْ رَوَى عَنْهُ فِي السِّنِّ وَاللُّقِيِّ فَهُوَ الأَقْرَانُ، وَإِنْ رَوَى كُلٌّ مِنْهُمَا عَنِ الآخَرِ فَالْمُدْبَجُ، وَإِنْ رَوَى عَمَّنْ دُونَهُ فَالأَكَابِرُ عَنِ الأَصَاغِرِ، وَمِنْهُ الآبَاءُ عَنِ الأَبْنَاءِ، وَفِي عَكْسِهِ كَثْرَةٌ، وَمِنْهُ مَنْ رَوَى عَنْ أَبِيهِ عَنْ جَدِّهِ.»",
    [("L'élévation (ʿulūw) et ses dossiers",
      "Quand la chaîne est courte : si elle remonte au Prophète = ʿulūw muṭlaq (élévation absolue) ; si elle ne remonte qu'à un imam d'attribut éminent comme Shuʿba = ʿulūw nisbī. Sous-dossiers : la muwāfaqa (atteindre le maître d'un compilateur par autre chemin que le sien), le badal (atteindre le maître de son maître), la musāwā (parité du nombre de maillons avec une chaîne du compilateur), la muṣāfaḥa (parité avec le disciple de ce compilateur). Le nuzūl en est le miroir : plus les maillons, plus la chaîne descend."),
     ("Les rapports de rang entre transmetteurs",
      "L'aqrān (deux transmetteurs de même âge se rencontrant), le mudbaj (qui transmettent l'un de l'autre), al-akābir ʿan al-aṣāġir (les grands transmettant des petits — le père du fils et le fils du père, y compris la chaîne père-grand-père). Doctrine : l'élévation est une qualité recherchée ; ses espèces s'ordonnent par rapport à la chaîne d'un compilateur — et chaque espèce a son opposé dans le nuzūl.")],
    ["Chaîne courte aboutissant au Prophète = ʿulūw muṭlaq ; à un imam éminent (Shuʿba) = ʿulūw nisbī.",
     "Espèces : muwāfaqa, badal, musāwā, muṣāfaḥa — toutes rapportées à la chaîne d'un compilateur.",
     "aqrān, mudbaj, akābir ʿan aṣāġir : les rapports de rang ; le nuzūl est l'opposé de l'ʿulūw."]))
L.append(lesson(BOOK, "pdf-mut23h31-534",
    "Elle traite les catégories du hadith selon son mode de réception et d'émission — et les conditions des modes licenciés.",
    "Leçon 6",
    "قال حفظ: «وَصِيَغُ الأَدَاءِ: سَمِعْتُ وَحَدَّثَنِي، ثُمَّ أَخْبَرَنِي، وَقَرَأْتُ عَلَيْهِ، ثُمَّ قُرِئَ عَلَيْهِ وَأَنَا أَسْمَعُ، ثُمَّ أَنْبَأَنِي، ثُمَّ نَاوَلَنِي، ثُمَّ شَافَهَنِي، ثُمَّ كَتَبَ إِلَيَّ، ثُمَّ عَنْ، وَنَحْوُهَا. وَأَطْلَقُوا الْمُشَافَهَةَ فِي الإِجَازَةِ الْمُتَلَفَّظُ بِهَا، وَالْمُكَاتَبَةُ فِي الإِجَازَةِ الْمَكْتُوبِ بِهَا. وَاشْتَرَطُوا فِي صِحَّةِ الْمُنَاوَلَةِ اقْتِرَانَهَا بِالإِذْنِ بِالرِّوَايَةِ، وَهِيَ أَرْفَعُ أَنْوَاعِ الإِجَازَةِ. وَكَذَا اشْتَرَطُوا الإِذْنَ فِي الوِجَادَةِ وَالْوَصِيَّةِ بِالْكِتَابِ وَفِي الإِعْلاَمِ، وَإِلَّا فَلَا عِبْرَةَ بِذَلِكَ، كَالإِجَازَةِ الْعَامَّةِ وَلِلْمَجْهُولِ وَلِلْمَعْدُومِ، عَلَى الأَصَحِّ فِي جَمِيعِ ذَلِكَ.» ومن تمامه: «وَإِنَ اتَّفَقَ الرُّوَاةُ فِي صِيَغِ الأَدَاءِ أَوْ غَيْرَهَا مِنَ الْحَالَاتِ فَهُوَ الْمُسَلْسَلُ.»",
    [("Les formules d'émission",
      "Les huit formules, par ordre décroissant de valeur : « j'ai entendu » (samāʿ) et « m'a transmis » (taḥdīṯ) — les plus hautes ; « m'a informé » (aḫbarnī) et « j'ai lu devant lui » (qirāʾa) ; « on a lu devant lui pendant que j'écoutais » ; « m'a renseigné » (anbaʾanī) ; « m'a remis le livre » (nāwalanī) ; « m'a instruit de vive voix » (šāfahanī) ; « m'a écrit » (kataba ilayya) ; et le simple « de la part de » (ʿan) — le plus faible. Le musalsal : la chaîne où les transmetteurs s'accordent dans la formule ou une autre circonstance."),
     ("Les conditions des modes licenciés",
      "La munāwala n'est valide qu'accompagnée de l'autorisation — c'est le plus haut rang de l'ijāza ; la wiğāda (trouvaille), la waṣiyya (legs du livre) et l-iʿlām (notification) sont sans force sans elle. L'ijāza générale, celle au mağhūl et celle au maʿdūm (l'être non encore né) sont sans valeur selon le plus juste. Doctrine : aucune transmission ne compte si elle n'est pas licenciée et appréhendée — la formule d'émission mesure la valeur du lien.")],
    ["Huit formules d'émission par ordre de valeur — du samāʿ au simple ʿan.",
     "munāwala + autorisation = le plus haut rang de l'ijāza ; wiğāda, waṣiyya, iʿlām sans autorisation : sans force.",
     "Ijāza générale, à l'inconnu, à l'être non né : sans valeur — le musalsal s'accorde dans la formule ou l'état."]))

pose_lessons(BOOK, L)
