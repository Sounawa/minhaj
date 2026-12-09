#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R803 — qiraat-tanawi-3, poses B : pdf-mut23h2x-375 → 381 (leçons 9-15, bays 384-419)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "qiraat-tanawi-3"
L = []

L.append(lesson(BOOK, "pdf-mut23h2x-375",
    "Elle clôt l'arrêt conforme à la graphie (bays 384-386).",
    "Leçon 9",
    "الأبيات 384-386 :\n" + bq([
        "384 - وَقِفْ وَيْكَأَنَّهْ وَيْكَأَنَّ بِرَسْمِهِ وَبِالْيَاءِ قِفْ رِفْقًا وَبِالْكَافِ حُلِّلَا",
        "385 - وَأَيًّا بأَيًّا مَا شَفَا وَسِوَاهُمَا بِمَا وَبِوَادِي النَمْلِ بِالْيَا سَناً تَلَا",
        "386 - وَفِي مَهْ وَمِمَّهْ قِفْ وَعَمَّهْ لِمَهْ بِمَهْ بِخُلْفٍ عَنِ الْبَزِّيِّ وَادْفَعْ مُجَهِّلَا"]),
    [("Le texte du poème (bays 384-386)",
      "On s'arrête avec waykaʾannahu et waykaʾanna selon le tracé — par le yāʾ on arrête avec douceur, par le kāf on prononce ouvertement. ayyan et ayyā mā (ayyā mā shafā et sa sœur) : par le mīm ; et dans wādī an-naml, par le yāʾ. Dernier cas : dans mah, mimmah, ʿammah, limah — arrêt par le m ou le h selon le tracé, avec divergence rapportée chez al-Bazzī."),
     ("La doctrine du chapitre",
      "Le bāb du rasm se ferme sur la fidélité au tracé ʿuthmānien : quand la lettre écrite porte une autre lettre (tāʾ/hāʾ, yāʾ/nūn, mīm/hāʾ), l'arrêt suit ce que porte le muṣḥaf. L'élève retient les trois couples de lettres et les mots nommés de la clôture.")],
    ["waykaʾannahu/waykaʾanna : arrêt selon le tracé — yāʾ doucement, kāf ouvertement.",
     "ayyan, ayyā mā : par le mīm ; wādī an-naml : par le yāʾ.",
     "mah, mimmah, ʿammah, limah : m ou h selon le tracé (divergence chez al-Bazzī)."]))
L.append(lesson(BOOK, "pdf-mut23h2x-376",
    "Séance d'activités de consolidation de la première période (leçons 1 à 9).",
    "Leçon 10",
    "أنشطة تدعم وتثبت دروس الدورة الأولى: الراءات، اللامات، الوقف على أواخر الكلم، الوقف على مرسوم الخط.\n"
    "ومن الأنشطة المقترحة في هذه الحصة:\n" + bq([
        "- استخراج أحكام الراء (ترقيق، تفخيم) من نماذج مختارة، مع بيان القبلة السابقة أو التالية.",
        "- تطبيق الروم والإشمام على أواخر الكلم المسماة، مع التمييز بين حالتي الضم والكسر.",
        "- العودة إلى المصحف للوقوف على أواخر الكلم المرسومة (تاء/هاء، ياء/نون، ميم/هاء).",
        "- قراءة موقفة لقطع مختارة باتباع رسم الخط عثمانياً."]),
    [("La place de la séance",
      "Fin de la première période : consolidation des rāʾāt, des lāmāt et des deux chapitres de l'arrêt (sur les terminaisons des mots et sur le tracé du muṣḥaf). Le travail se fait à la table de récitation : appliquer rawm et ishmām aux fins nommées, vérifier au facsimilé du muṣḥaf."),
     ("Exemples d'activités proposées",
      "Quatre familles d'exercices : extraire les jugements de la rāʾ (mince ou épaisse) sur des cas nommés en indiquant la lettre qui la précède ou la suit ; appliquer rawm et ishmām aux terminaisons nominées en distinguant ḍamma et kasra ; retourner au muṣḥaf pour l'arrêt sur les fins écrites d'une lettre autre que prononcée (tāʾ/hāʾ, yāʾ/nūn, mīm/hāʾ) ; lecture à l'arrêt de passages choisis suivant le tracé ʿuthmānien. Les énoncés exacts du fascicule restent indisponibles — la séance est composée de travail.")],
    ["La séance relie les quatre bāb de la première période : rāʾ, lām, arrêt des fins, arrêt du rasm.",
     "Vérification systématique au facsimilé du muṣḥaf.",
     "Les énoncés officiels du fascicule restent à recopier (indisponible)."],
    "les exercices exacts du fascicule habous sont indisponibles (portail hors service) — la séance est composée à partir des chapitres du cours, à remplacer par les énoncés officiels."))
L.append(lesson(BOOK, "pdf-mut23h2x-377",
    "Elle ouvre le grand chapitre des yāʾ de liaison (bays 387-391).",
    "Leçon 11",
    "الأبيات 387-391 :\n" + bq([
        "387 - وَلَيْسَتْ بِلاَمِ الْفِعْلِ يَاءُ إِضَافَةٍ وَمَا هِيَ مِنْ نَفْسِ اْلأُصُولِ فَتُشْكِلَا",
        "388 - وَلكِنَّهَا كالْهَاءِ وَالْكَافِ كُلُّ مَا تَلِيهِ يُرى لِلْهَاءِ وَالْكَافِ مَدْخَلَا",
        "389 - وَفي مِائَتَيْ ياَءٍ وَعَشْرٍ مُنِيفَةٍ وَثِنْتَيْنِ خُلْفُ الْقَوْمِ أَحْكِيهِ مُجْمَلَا",
        "390 - فَتِسْعُونَ مَعْ هَمْزٍ بِفَتْحٍ وَتِسَعُهَا سَما فَتْحُهاَ إَلاَّ مَوَاضِعَ هُمَّلَا",
        "391 - فَأَرْنِي وَتَفْتِنِّي اتَّبِعْنِي سُكُونُهاَ لِكُلٍ وَتَرْحَمْنِي أَكُنْ وَلَقَدْ جَلَا"]),
    [("Le texte du poème (bays 387-391)",
      "Le grand chapitre des yāʾ de liaison (yaʾāt al-iḍāfa) s'ouvre : la yāʾ n'est ni le lām du verbe ni une lettre des racines — elle se comporte comme la hāʾ et le kāf pronominaux : ce qui suit leur règle s'applique à elle. Statistique du poème : deux cent douze yāʾ de liaison dans le Coran, et sur elles deux où les lecteurs ont divergé ; le reste est d'accord. Premier groupe avec hamza : quatre-vingt-dix cas où le fatḥ de la hamza prime, et neuf autres ; exceptions nommées — arnī, taftinī, ittabiʿnī au sukūn chez tous, tarḥamnī et consorts."),
     ("La doctrine du chapitre",
      "La yāʾ de liaison se juge par ce qui la précède et la suit, comme les pronoms : la règle vient de la lettre voisine, non de la yāʾ elle-même. L'élève retient le compte canonique (212, dont 2 divergentes), la primauté du fatḥ de la hamza, et les exceptions sukūn nommées.")],
    ["La yāʾ de liaison suit la règle de la hāʾ et du kāf pronominaux.",
     "212 yāʾ dans le Coran, dont 2 divergentes entre les lecteurs.",
     "90 + 9 cas au fatḥ de la hamza ; exceptions au sukūn : arnī, taftinī, ittabiʿnī, tarḥamnī..."]))
L.append(lesson(BOOK, "pdf-mut23h2x-378",
    "Elle poursuit les yāʾ de liaison — les séries au fatḥ (bays 392-398).",
    "Leçon 12",
    "الأبيات 392-398 :\n" + bq([
        "392 - ذَرُونِيَ وَادْعُونِيْ اذْكُرُونِيَ فَتْحُهاَ دَوَاءٌ وَأَوْزِعْنِي مَعاً جَادَ هُطَّلَا",
        "393 - لِيَبْلُوَنِي مَعْهُ سَبِيلِي لِنَافِعٍ وَعَنْهُ وَلِلْبصْرِي ثَمَانٌ تُنُخِّلَا",
        "394 - بِيُوسُفَ إِنيِّ الأَوَّلاَنِ وَلِيْ بِها وَضَيْفِْي وَيَسِّرْ لِيْ وَدُونِيْ تَمَثَّلَا",
        "395 - وَيَاءَانِ في اجْعَلْ لِي وَأَرْبَعٌ إِذْ حَمَتْ هُدَاهاَ وَلكِنِّي بِهاَ اثْناَنِ وُكِّلَا",
        "396 - وَتَحْتِي وَقُلْ في هُودَ إِنِّي أَرَاكُمُو وَقُلْ فَطَرَنْ في هُودَ هَادِيِهِ أَوْصَلَا",
        "397 - وَيَحْزُنُنِيْ حِرْمِيُّهُمْ تَعِدَانِنِي حَشَرْتَنِيَ أَعْمى تَأْمُرُونِيَ وَصَّلاَ",
        "398 - أَرَهَطِي سَمَا مَوْلىً وَمَالِي سَمَا لِوىً لَعَلِّي سَمَا كُفْؤًا مَعِي نَفْرُ الْعُلَا"]),
    [("Le texte du poème (bays 392-398)",
      "Séries au fatḥ retenu : dharūnī, udʿūnī, udhkurūnī, awziʿnī ; huit cas chez Nāfiʿ et le Baṣrien : liyabluwanī, sabīlī, et dans Yūsuf les deux premières occurrences de innī, lī bihā, ḍayfī, yassir lī, dūnī. Deux yāʾ dans ijʿal lī ; quatre au fatḥ protégé, deux confiées dans lākinnī ; taḥtī, et dans Hūd innī arākumū, faṭaranī avec son guide. Série de Maryam : yaḥzununī, taʿidāninī, ḥashartanī aʿmā, taʾmurūnī. Clôture : arahṭī, mawlāya, mālī, laʿallī."),
     ("La doctrine du chapitre",
      "Les séries se mémorisent par listes nommées — chaque cas porte son site coranique et sa conduite. L'élève retient la méthode : le poème avance par familles (avec hamza, sans hamza, avec ḍamm, avec sukūn) et la répétition des séries fait la maîtrise.")],
    ["Séries au fatḥ : dharūnī, udʿūnī, udhkurūnī, awziʿnī — et les huit cas de Nāfiʿ et du Baṣrien.",
     "Maryam : yaḥzununī, taʿidāninī, ḥashartanī aʿmā, taʾmurūnī.",
     "La maîtrise se fait par familles du poème et répétition des listes."]))
L.append(lesson(BOOK, "pdf-mut23h2x-379",
    "Troisième volet des yāʾ de liaison (bays 399-404).",
    "Leçon 13",
    "الأبيات 399-404 :\n" + bq([
        "399 - عِمَادٌ وَتَحْتَ النَّمْلِ عِنْدِيَ حُسْنُهُ إِلَى دُرِّهِ بِالْخُلْفِ وَافَقَ مُوهَلَا",
        "400 - وثِنْتَانِ مَعْ خَمْسِينَ مَعْ كَسْرِ هَمْزَةٍ بِفتْحٍ أُولِي حُكْمٍ سِوَى مَا تَعَزَّلَا",
        "401 - بَنَاتِيْ وَأَنْصَارِيْ عِبَادِيْ وَلَعْنَتِيْ وَمَا بَعْدَهُ إِنْ شَاءَ بِالْفَتْحِ أُهْمِلَا",
        "402 - وَفِي إِخْوَتِيْ وَرْشٌ يَدِيْ عَنْ أُولِيْ حِمَى وَفِي رُسُلِي أَصْلٌ كَسَا وَافِيَ الْمُلَا",
        "403 - وَأُمِّيْ وَأَجْرِيْ سُكِّنَا دِينُ صُحْبَةٍ دُعَاءِيْ وَآباءِيْ لِكُوفٍ تَجَمَّلَا",
        "404 - وَحُزْنِيْ وَتَوْفِيقِيْ ظِلاَلٌ وَكُلُّهُمْ يُصَدِّقْنِيَ أَنْظِرْنِيْ وَأَخَّرْتَنِي إِلَى"]),
    [("Le texte du poème (bays 399-404)",
      "Cas de ʿimād et taḥta an-naml (ʿindī), dont la beauté se suit jusqu'à sa perle, avec divergence rapportée. Règle pivot : cinquante-deux cas où, la hamza étant à la kasra, la yāʾ reste au fatḥ — sauf exceptions isolées. Série au fatḥ : banātī, anṣārī, ʿibādī, laʿnatī — et ce qui suit « in shāʾa » laissé au fatḥ. ikhwatī et yadī chez Warsh d'après les premiers de la ḥimā ; rusulī d'après l'origine. ummī et ajrī quiescentes ; duʿāʾī et ābāʾī chez les Kūfiens. ḥuznī et tawfīqī ; yuṣaddiqnī, anẓirnī, akhkhartanī — la série se referme."),
     ("La doctrine du chapitre",
      "La règle pivot du bay 400 (52 cas au fatḥ avec hamza kasrée) structure la leçon : autour d'elle s'ordonnent les séries nominées et leurs exceptions par lecteur. L'élève retient le chiffre, les séries, et les lecteurs attachés à chaque conduite.")],
    ["52 cas où la hamza kasrée laisse la yāʾ au fatḥ — règle pivot du bāb.",
     "Séries : banātī, anṣārī, ʿibādī, laʿnatī ; ikhwatī/yadī chez Warsh ; ummī/ajrī quiescentes.",
     "duʿāʾī et ābāʾī : conduite kūfienne nommée."]))
L.append(lesson(BOOK, "pdf-mut23h2x-380",
    "Quatrième volet — les yāʾ au ḍamm de la hamza et le lām de définition (bays 405-410).",
    "Leçon 14",
    "الأبيات 405-410 :\n" + bq([
        "405 - وَذُرِّيَّتِي يَدْعُونَنِيْ وَخِطَابُهُ وَعَشْرٌ يَلِيهَا الْهَمْزُ بِالضَّمِّ مُشْكَلَا",
        "406 - فَعَنْ نَافِعٍ فَافْتَحْ وَأَسْكِنْ لِكُلِّهِمْ بِعَهْدِي وَآتُونِي لتَفْتَحَ مُقْفَلَا",
        "407 - وَفِي اللاَّمِ لِلتَّعْرِيفِ أَرْبَعُ عَشْرَةٍ فَإِسْكَانُهَا فَاشٍ وَعَهْدِيَ فِي عُلَا",
        "408 - وَقُلْ لِعِبَادِيْ كَانَ شَرْعاً وَفِي النِّدَا حِمًى شَاعَ آيَاتِيْ كَمَا فَاحَ مَنْزِلَا",
        "409 - فَخَمْسَ عِبَادِي اعْدُدْ وَعَهْدِيْ أَرَادَنِيْ وَرَبِّي الَّذِي آتَانِ آياتِيَ الْحُلَا",
        "410 - وَأَهْلَكَنِيْ مِنْهَا وَفِي صَادَ مَسَّنِي مَعَ الأَنَبِيَا رَبِّيْ فِي الاَعْرَافِ كَمَّلَا"]),
    [("Le texte du poème (bays 405-410)",
      "dhurriyyatī, yadʿūnanī, khiṭābuhu — et dix cas où la hamza suivante au ḍamm rend la conduite problématique : chez Nāfiʿ on ouvre, chez tous on quiesce — sauf ʿahdī et ātūnī dont l'ouverture est verrouillée. Dans le lām de définition, quatorze cas dont le sukūn se répand ; ʿahdī au sommet. qul li-ʿibādī fait loi établie ; dans l'appel la série des āyātī fleurit. Cinq ʿibādī comptés, ʿahdī, arādanī, rabbī alladhī ātāni avec ses signes ; ahlakanī, massanī dans Ṣād avec al-anbiyāʾ ; rabbī dans al-Aʿrāf — le compte est complet."),
     ("La doctrine du chapitre",
      "Le ḍamm de la hamza introduit la seule grande rupture de conduite du bāb : Nāfiʿ ouvre, les autres quiescent — avec ses verrouillages nominés. Le lām de définition a ses quatorze cas au sukūn. L'élève retient la répartition par lecteur et les exceptions verrouillées.")],
    ["Hamza suivante au ḍamm : Nāfiʿ ouvre, tous quiescent — sauf ʿahdī et ātūnī (ouverture verrouillée).",
     "Lām de définition : quatorze cas au sukūn.",
     "Séries de clôture : cinq ʿibādī, rabbī alladhī ātāni, massanī (Ṣād), rabbī (al-Aʿrāf)."]))
L.append(lesson(BOOK, "pdf-mut23h2x-381",
    "Cinquième volet — clôture du grand chapitre des yāʾ de liaison (bays 411-419).",
    "Leçon 15",
    "الأبيات 411-419 :\n" + bq([
        "411 - وَسَبْعٌ بِهَمْزِ الْوَصْلِ فَرْدًا وَفَتْحُهُمْ أَخِيْ مَعَ إِنِّيْ حَقَّهُ لَيْتَنِيْ حَلَا",
        "412 - وَنَفْسِيْ سَمَا ذِكْرِيْ سَمَا قَوْمِيَ الرِّضَا حَمِيدُ هُدىً بَعْدِيْ سَمَا صَفْوُهُ وِلاَ",
        "413 - وَمَعْ غَيْرِ هَمْزٍ فِي ثَلاَثيِنَ خُلْفُهُمْ وَمَحْيايَ جِيْ بالْخُلْفِ وَالْفَتْحُ خُوِّلَا",
        "414 - وَعَمَّ عُلاً وَجْهِيْ وَبَيْتِيْ بِنُوحِ عَنْ لِوىً وَسِوَاهُ عُدَّ أَصْلاً لِيُحْفَلَا",
        "415 - وَمَعْ شُرَكَاءِيْ مِنْ وَرَاءِيْ دَوَّنُوا وَلِيْ دِينِ عَنْ هَادٍ بِخُلْفٍ لَهُ الْحُلَا",
        "416 - مَمَاتِيْ أَتَى أَرْضِيْ صِرَاطِيْ ابْنُ عَامِرٍ وَفِي النَّمْلِ مَالِي دُمْ لِمَنْ رَاقَ نَوْفَلَا",
        "417 - وَلِيْ نَعْجَةٌ مَا كَانَ لِيْ اثْنَيْنِ مَعْ مَعِيْ ثَمَانٌ عُلاً وَالظُّلَّةُ الثَّانِ عَنْ جِلَا",
        "418 - وَمَعْ تُوْمِنُوا لِي يُؤْمِنُوا بِيْ جَاوَيَا عِبَادِيَ صِفْ وَالْحَذْفُ عَنْ شَاكِرٍ دَلَا",
        "419 - وَفَتْحُ وَلِيْ فِيهَا لِوَرْشٍ وَحَفْصِهِمْ وَمَالِيَ فِي يَاسِيْنَ سَكِّنْ فَتَكْمُلَا"]),
    [("Le texte du poème (bays 411-419)",
      "Sept cas singuliers avec hamzat al-waṣl : akhī avec innī, laytanī — le fatḥ fixé. nafsī, dhikrī, qawmī ar-riḍā, ḥamīdun hudā, baʿdī — les éminents nommés. Trente cas sans hamza où les lecteurs divergent ; maḥyāya et le fatḥ accordé. Loi générale : ʿammā ʿulan, wajhī, baytī dans Nūḥ ; le reste compte comme origine. shurakāʾī, warāʾī, li-dīnī — parures nommées. mamātī, ardī, ṣirāṭī chez Ibn ʿĀmir ; mālī dans an-Naml avec le ḍamm pour qui l'agrée. li-naʿjatin mā kāna lī, ithnayn avec maʿī ; huit cas éminents ; aẓ-ẓullatu-th-thānī. tūminū lī, yuʾminū lī, jāwayā, ʿibādī — et l'omission chez Shākir. Fatḥ de walī chez Warsh et Ḥafṣ ; mālī dans Yā-Sīn quiescent — le bāb des yāʾ de liaison se clôt après ses deux cent douze cas."),
     ("La doctrine du chapitre",
      "La clôture du bāb achève la carte des 212 yāʾ : familles avec hamzat al-waṣl, sans hamza, et exceptions nominées par lecteur. Doctrine : le compte canonique du poème est la garantie de complétude — l'élève sait que rien n'échappe à l'une des familles traversées en cinq leçons.")],
    ["Sept cas avec hamzat al-waṣl au fatḥ fixé (akhī, laytanī, nafsī...).",
     "Trente cas sans hamza divergents ; walī au fatḥ chez Warsh et Ḥafṣ ; mālī (Yā-Sīn) quiescent.",
     "Clôture du bāb : les 212 yāʾ réparties en cinq leçons — la complétude du compte garantit la carte."]))

pose_lessons(BOOK, L)
