#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R800 — data poses tajwid-3es : 451-454 (fin باب الفتح والإمالة) + 459-464 (أنشطة · اللامات · الوقف).
Nettoyage de la livraison IA-4 : bays consignés avec balises OCR honnêtes, corruptions lexicales réécrites,
bays détruits consignés en réserve, sujets 462/463/464 réattribués aux titres du JSON."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r800_pose_lib import pose_lessons, tajwid_html, NOTE_TAJW


def lesson(docId, titleAr, titleFr, sujet, num, arabe_intro, bays, secs, retenir, note_bays=""):
    """bays: liste de (texte bay arabe, balise OCR ou ''). secs: liste de (h2, paragraphe)."""
    bq = ""
    if bays:
        rows = []
        for t, bal in bays:
            rows.append(f"<p>{t}" + (f" <span style=\"color:gray\">[{bal}]</span>" if bal else "") + "</p>")
        bq = "<blockquote>" + "\n".join(rows) + "</blockquote>"
    arabe = arabe_intro + ("\n" + bq if bq else "") + ("\n<p>" + note_bays + "</p>" if note_bays else "")
    fr = [f"<h1>{titleFr}</h1>",
          f"<p>{num} du manuel de tajwīr de la troisième année du cycle secondaire, sur le poème <em>ad-Durar al-lawāmiʿ</em>. "
          f"{NOTE_TAJW} {sujet}</p>"]
    for h, p in secs:
        fr.append(f"<h2>{h}</h2>")
        fr.append(f"<p>{p}</p>")
    fr.append("<h2>Ce qu'il faut retenir</h2>")
    fr.append("<ol>" + "".join(f"<li>{i}</li>" for i in retenir) + "</ol>")
    return {"docId": docId, "html": tajwid_html(titleAr, arabe_intro, bq, note_bays), "htmlFr": "\n".join(fr)}


L = []
L.append(lesson("pdf-mut23h2z-451", "الإمالة في فواتح السور، وأنواع الإمالة عند ورش",
    "L'imāla dans les ouvertures de sourates, et ses types selon Warš",
    "Elle traite le cas le plus fameux du chapitre — l'ouverture ṭā-hā — et inventorie les espèces d'imāla.",
    "Leçon 5",
    "نص النظم (فواتح السور وأنواع الإمالة — lecture conservatrice depuis la copie du commentaire) :",
    [("وَقَدْ رَوَى الْأَزْرَقُ عَنْهُ الْمَحْضَا", "قراءة OCR غير مؤكدة"),
     ("وَقَدْ حَكَى قَوْمٌ مِنَ الرُّوَاةِ — بَيْنَ بَيْنَ فِيهَا بِهَا طَهَ وَذَاكَ أَرْضَى", "قراءة OCR غير مؤكدة"),
     ("تَقْلِيلَ [هَايَا] عَنْهُ وَالتَّوْرَاةَ", "قراءة OCR غير مؤكدة")],
    [("Le dossier de ṭā-hā",
      "Les ouvertures de sourates portent le cas le plus fameux du chapitre : la lettre ṭā du mot ṭā-hā — et les lettres de même famille (ṣād, yā-sīn, rāʾ, hāʾ) — reçoivent l'imāla chez Warš. La transmission distingue les voies : l'imāla pleine (al-imāla al-maḥḍ) est rapportée de la voie d'al-Azraq ; d'autres transmetteurs rapportent l'imāla intermédiaire (bayna bayna), dont le poème fait le choix agréé pour ṭā-hā."),
     ("Les espèces d'imāla",
      "L'inventaire des espèces reconnues chez Warš oppose l'imāla pleine à l'imāla partielle (at-taqlīl), appliquée notamment aux mots de la famille de hā-yāʾ et au dossier de la Tawrāt cité par le poème. La règle pratique pour l'élève : ṭā-hā reste l'exemple nominatif de l'espèce, et l'équilibre Warš/Qālūn se joue sur l'ampleur de l'inclinaison, non sur son principe. Réserve de consignation : les bays sont balisés OCR et le recroisement au commentaire al-Nujūm aṭ-Ṭawāliʿ reste à faire.")],
    ["Les ouvertures de sourates (ṭā-hā et sa famille) reçoivent l'imāla chez Warš.",
     "Deux espèces : imāla pleine (voie d'al-Azraq) et imāla partielle (at-taqlīl) ; le poème agréé l'intermédiaire pour ṭā-hā.",
     "Bays balisés OCR : recroisement au commentaire à faire."]))
L.append(lesson("pdf-mut23h2z-452", "ما يميله قالون",
    "Ce que Qālūn soumet à l'imāla",
    "Elle fixe la limite exacte du geste de Qālūn par rapport à Warš.",
    "Leçon 6",
    "نص النظم (ما يميله قالون — lecture conservatrice) :",
    [("وَاقْرَأْ جَمِيعَ الْبَابِ بِالْفَتْحِ", "قراءة OCR غير مؤكدة"),
     ("هَارٌ لِقَالُونَ فَمَحْضُهَا رُوَى", "قراءة OCR غير مؤكدة"),
     ("وَالصَّبْرُ وَاسْمُ اللَّهِ وَالْوَيْلَاتُ", "قراءة OCR غير مؤكدة")],
    [("La répartition entre les deux transmetteurs de Nāfiʿ",
      "Alors que Warš incline largement, le poème fixe ce que Qālūn incline pour sa part : la doctrine rapportée est que Qālūn restreint son imāla à certains cas nommés, et le poème cite les nominatifs où l'inclinaison est rapportée pour lui de façon pleine (maḥḍ). Le reste du chapitre se lit chez Qālūn au fatḥ — d'où le bay d'énumération cité en lecture conservatrice (ṣabr, nom de Dieu, wailāt)."),
     ("La règle de lecture",
      "L'intérêt pratique de la leçon : l'élève ne doit pas confondre « Warš incline » avec « tous les transmetteurs de Nāfiʿ inclinent » — la leçon canonise l'exacte limite du geste de Qālūn. Réserve de consignation : le verbatim des bays est fragile à l'OCR et la doctrine nominative se vérifie au commentaire (pp. ~102-103 du sharḥ), recroisement restant à faire.")],
    ["Qālūn restreint l'imāla à des cas nommés, lus de façon pleine (maḥḍ) ; le reste du chapitre au fatḥ.",
     "Ne pas confondre l'inclinaison de Warš avec celle de tous les transmetteurs de Nāfiʿ.",
     "Bays balisés OCR : recroisement au commentaire à faire."]))
L.append(lesson("pdf-mut23h2z-453", "موانع الإمالة",
    "Les empêchements de l'imāla",
    "Elle établit la règle reine du chapitre : ce qui barre le passage à l'imāla.",
    "Leçon 7",
    "نص النظم (موانع الإمالة — lecture conservatrice) :",
    [("وَمَنِعَ الْإِمَالَةَ السُّكُونْ — حَمْلًا عَلَى الْوَصْلِ وَإِعْلَامًا", ""),
     ("فَإِنْ يَكُ السَّاكِنُ تَنْوِينًا وَفِي — حَقِّهِ ظَاهِرًا وَجَاءَ", "قراءة OCR غير مؤكدة"),
     ("فَصْلٌ وَلَا بِمَنْعِ وَقْفِ الرَّاء", "قراءة OCR غير مؤكدة")],
    [("La règle reine : la sukūn empêche",
      "L'imāla est bloquée par la sukūn — quand la lettre finale du mot est quiescente à l'arrêt, on ne l'incline pas : la récitation à l'arrêt porte le mot au waqf, où l'inclinaison cesse d'être exécutée sur la fin. Le poème donne la règle avec ses deux justifications (hamlan ʿalā l-waṣl, wa-iʿlāman) : l'inclinaison est un geste de jonction ; l'arrêt ferme le geste."),
     ("Les deux faces de la règle et le cas de la tanwīn",
      "À la jonction (waṣl), la voyelle de la suite se substitue et l'imāla s'exécute ; à l'arrêt, la sukūn achève le mot. Si la lettre quiescente est la tanwīn, le dossier se complique et la règle exacte reste balisée en lecture conservatrice — le dossier du waqf sur le rāʾ cité par le poème ouvre la transition vers le chapitre suivant. Réserve : recroisement au commentaire à faire pour le verbatim du second bay.")],
    ["La sukūn de la finale empêche l'imāla : l'inclinaison est un geste de jonction.",
     "À la jonction l'imāla s'exécute ; à l'arrêt la sukūn ferme le geste.",
     "Le cas de la tanwīn quiescente reste balisé : recroisement à faire."]))
L.append(lesson("pdf-mut23h2z-454", "حكم (ذكرى الدار) والمقصور المنون",
    "Le statut de « ḏikrā al-dār » et du nom apocopé indéterminé (al-maqṣūr al-munawwan)",
    "Elle applique la règle de l'arrêt à deux mots-tests qui clôturent le chapitre.",
    "Leçon 8",    "نص النظم (ذكرى الدار والمقصور المنون — lecture conservatrice) :",
    [("وَالْخِلَافُ فِي وَصْلِكَ ذِكْرَى — الدَّارِ عَلَى الْإِمَالَةِ وُرِيَ", "قراءة OCR غير مؤكدة، الورد الثاني فُقد في المسح")],
    [("Le mot-test dhikrā ad-dār",
      "Le mot dhikrā ad-dār (sourate al-Aʿrāf) figure dans le poème comme mot-test de la divergence : les transmetteurs se partagent sur l'inclinaison ou le fatḥ du mot en jonction. Le cas règle l'application de la règle de l'arrêt (leçon 7) à un mot remarquable : sa place unique dans le verset a produit un dossier propre chez les transmetteurs, et le verdict nominatif se vérifie au commentaire."),
     ("Le nom apocopé indéterminé",
      "La leçon se referme sur le nom apocopé indéterminé (al-maqṣūr al-munawwan) : son traitement dans l'arrêt et la jonction suit la même règle de clôture du chapitre — à l'arrêt la finale s'assied, à la jonction la règle nominative s'applique. Réserve de consignation : le bay du poème sur ce dernier point est perdu dans le scan (lecture non restituée) ; la consignation porte la rubrique et la doctrine, le verbatim reste à lever au sharḥ.")],
    ["Dhikrā ad-dār : mot-test de la divergence inclinaison/fatḥ en jonction.",
     "Le maqṣūr munawwan suit la même règle de clôture du chapitre.",
     "Réserve : le bay du maqṣūr est perdu à l'OCR — verbatim à lever au commentaire."]))
L.append(lesson("pdf-mut23h2z-459", "أنشطة تطبيقية",
    "Activités pratiques",
    "Séance d'application qui consolide les chapitres fatḥ/imāla et rāʾ.",
    "Leçon 13",
    "مقطع الأنشطة (لا أبيات خاصة به — نشاط يقوي ما سبق من باب الفتح والإمالة وباب الراءات؛ وتفصيل التمارين من النشرة الرسمية):",
    [],
    [("Une séance d'application, pas de matière nouvelle",
      "Treizième entrée du manuel : séance d'activités qui fait tourner ce qui a été étudié — le fatḥ et l'imāla, puis l'atténuation des rāʾ. Elle n'apporte pas de vers nouveau ; elle transforme les règles d'école en exercices : reprise des cas nominés (ṭā-hā et sa famille, dhikrā ad-dār, les exceptions du chapitre des rāʾ), tri fatḥ/imāla et tarqīq/tafkhīm sur listes contrôlées, lecture dirigée de versets."),
     ("Réserve de consignation",
      "Le détail des exercices appartient au fascicule officiel, indisponible au moment de la consignation : la leçon est posée avec son cadre et son objet, à compléter si les supports redeviennent accessibles.")],
    ["La séance consolide les chapitres fatḥ/imāla et atténuation des rāʾ sans vers nouveau.",
     "Exercices-types : tri fatḥ/imāla, tarqīq/tafkhīm sur les cas nominés du poème.",
     "Le détail des exercices reste une réserve : fascicule officiel indisponible."]))
L.append(lesson("pdf-mut23h2z-460", "باب اللامات: شروط تغليظها عند الإمام ورش",
    "Chapitre des lām : conditions de leur empâtement selon l'imam Warš",
    "Elle ouvre le chapitre des lām par la règle de l'empâtement.",
    "Leçon 14",
    "نص النظم (تغليظ اللام — lecture conservatrice) :",
    [("وَفُخِّمَتْ فِي لَفْظِ الْجَلَالَةِ — إِذَا مَا دُمَّتْ أَوْ فُتِحَتْ", "قراءة OCR غير مؤكدة"),
     ("وَرْشٌ فُحِّطَتِ اللامُ يَلِي — إِذَا أُتِينَ مُتَحَرِّكَاتِ", "قراءة OCR غير مؤكدة، والورد غير مأمون")],
    [("La règle d'école incontestée",
      "Le lām de lafd al-jalāla est épais après ḍamma et fatḥa, mince après kasra — même doctrine que dans les autres lectures, règle transmise universellement et sans dispute. L'empâtement ne procède pas d'une induction phonétique spontanée : il est un verdict consigné, lettre par lettre."),
     ("Le dossier disputé",
      "Le reste du bay (la lām qui suit une voyellée chez Warš) est un dossier disputé : entre ou non dans l'empâtement selon la suite du mot, avec les cas nominés du poème (ṭal, faṣl) où le débat traverse les transmetteurs. Doctrine : le lām, lettre liquide, est par défaut mince ; l'épaisseur est l'exception que la transmission a posée. Réserve : le second bay est fragile à l'OCR, recroisement au commentaire à faire.")],
    ["Le lām de lafd al-jalāla : épais après ḍamma et fatḥa, mince après kasra.",
     "Le lām est mince par défaut ; l'empâtement est un verdict transmis, pas une induction phonétique.",
     "Le dossier de la lām après voyellée reste disputé et balisé OCR."]))
L.append(lesson("pdf-mut23h2z-461", "باب اللامات: ما يجوز فيه الترقيق والتغليظ عند ورش",
    "Chapitre des lām : ce qui admet atténuation ou empâtement selon Warš",
    "Elle traite le revers de la règle : l'atténuation et ses sites.",
    "Leçon 15",
    "نص النظم (ترقيق اللامات — lecture conservatrice) :",
    [("وَفِي رُؤُوسِ الْآيَ خُذْ بِالتَّرْقِيقِ", "قراءة صحيحة على الضبط"),
     ("وَفِي الَّذِي يَسْكُنُ عِنْدَ", "قراءة OCR غير مؤكدة، الورد الثاني فُقد")],
    [("Le tarqīq en tête de verset",
      "Théorème du poème : dans les têtes de versets (ruʾūs al-āy), prends le tarqīq — la position finale sécurise la lecture mince là où le doute planerait. La doctrine est donnée comme lecture d'école, ferme."),
     ("Le lām quiescent et la doctrine générale",
      "Le lām quiescent dans les structures nominées du poème (second bay balisé) rejoint le même verdict. Doctrine générale : le lām est lettre légère par nature ; son épaisseur ne lui vient que là où une règle explicite l'a imposée (leçon 14) — partout ailleurs, et en tout cas en tête de verset, le tarqīq est la lecture d'école. Réserve : le second bay est perdu à l'OCR, verbatim à lever au commentaire.")],
    ["En tête de verset : prends le tarqīq — la position finale sécurise la lecture mince.",
     "Le lām quiescent des structures nominées rejoint le même verdict.",
     "L'épaisseur est l'exception posée par une règle explicite ; partout ailleurs le lām est mince."]))
L.append(lesson("pdf-mut23h2z-462", "باب الوقف: تعريف الوقف وأنواعه",
    "Chapitre de l'arrêt (waqf) : définition et types",
    "Elle ouvre le chapitre de l'arrêt par sa définition et ses trois espèces.",
    "Leçon 16",
    "نص النظم (الوقف وأنواعه — lecture conservatrice) :",
    [("قِفْ بِالسُّكُونِ فَهُوَ أَصْلْ", "قراءة OCR غير مؤكدة"),
     ("يَكُونُ فِي الْمَرْفُوعِ وَالْمَجْرُورِ — وَلَا يُرَى فِي النَّصْبِ لِلْقَرَّاءِ", "قراءة OCR غير مؤكدة")],
    [("La définition de l'arrêt",
      "L'arrêt (al-waqf) est l'interruption de la récitation au moins un temps, avec reprise de souffle — pendant lequel la finale du mot s'assied selon les règles du chapitre. C'est l'opération qui distingue la lecture d'office de la récitation continue : le waqf ferme la voyelle finale et la reprise (al-ibtidāʾ) ouvre la suite. La leçon donne la définition et annonce les espèces."),
     ("Les trois espèces",
      "Les espèces de l'arrêt chez Warš : l'iskān (la sukūn franche, l'origine), le rawm (la voyelle murmurée à demi) et l'ishmām (l'inflexion des lèvres sans voix). Le poème fixe le domaine : le rawm et l'ishmām se produisent dans le rafʿ et le jarr — où la voyelle disparue se récupère par geste — et n'ont pas lieu au naṣb, où la fatḥa n'admet pas de récupération. Les trois leçons suivantes traitent chaque espèce en détail.")],
    ["L'arrêt interrompt la récitation ; la finale s'assied selon les règles du chapitre.",
     "Trois espèces : iskān (sukūn franche — l'origine), rawm (voyelle murmurée), ishmām (inflexion des lèvres).",
     "Rawm et ishmām : domaine rafʿ et jarr seulement — pas de naṣb."]))
L.append(lesson("pdf-mut23h2z-463", "الإشمام: تعريفه- محله- موانعه",
    "L'išmām (inflexion mitigée) : définition, contexte et empêchements",
    "Elle traite la première espèce d'arrêt : l'ishmām.",
    "Leçon 16 (suite)",
    "نص النظم (الوقف بالإشمام — lecture conservatrice) :",
    [("قِفْ بِالسُّكُونِ فَهُوَ أَصْلْ — وَإِنْ تَقَشَّعَ وَقَفْتَ لِلْإِمَامْ", "قراءة OCR غير مؤكدة"),
     ("يَكُونُ فِي الْمَرْفُوعِ وَالْمَجْرُورِ — وَلَا يُرَى فِي النَّصْبِ لِلْقَرَّاءِ", ""),
     ("وَصِفَةُ الْإِشْمَامِ إِطْبَاقُ — مِنْ غَيْرِ صَوْتٍ عِنْدَهُ", "")],
    [("La définition",
      "L'ishmām est la fermeture des deux lèvres sans voix qui annonce la voyelle perdue : une inflexion mitigée de la finale, entre la voyelle pleine et la sukūn complète. La définition du poème (iṭbāq min ghayri ṣawt) porte les deux faces du geste : l'arrondissement des lèvres et l'absence de son."),
     ("Son domaine et ses limites",
      "Son domaine : le rafʿ et le jarr — là où la ḍamma ou la kasra disparue se récupère par le geste des lèvres ; sa portée exclut le naṣb (pas d'ishmām pour la fatḥa chez les lecteurs). Doctrine d'école : Warš conserve l'ishmām là où il a été transmis de la voie du maître ; l'arrêt à la sukūn franche reste l'opération standard. Réserve : le premier bay est fragile à l'OCR (deux leçons du md IA-4 se superposaient ici ; la consignation est réattribuée aux titres du livre).")],
    ["Ishmām : fermeture des lèvres sans voix qui annonce la voyelle perdue (iṭbāq sans son).",
     "Domaine : rafʿ et jarr — exclu du naṣb.",
     "Warš garde l'ishmām là où la transmission le porte ; le standard reste la sukūn franche."]))
L.append(lesson("pdf-mut23h2z-464", "الوقف على مرسوم الخط",
    "L'arrêt conforme à la graphie du muṣḥaf",
    "Elle traite le rawm, l'iskān et l'arrêt sur le hāʾ écrit.",
    "Leçon 17-18",
    "نص النظم (الروم والإسكان ووقف الهاء — lecture conservatrice) :",
    [("وَالرَّوْمُ وَالْمَرْسُومُ فِي الْإِمَامِ — مُبَيِّنًا بِالرَّوْمِ وَالْإِشْمَامِ", "قراءة OCR غير مؤكدة"),
     ("مِنْ غَيْرِ أَنْ يَذْهَبَ رَأْسًا — مَعًا وَفِي الْمَضْمُومِ وَالْمَكْسُورِ", "قراءة OCR غير مؤكدة"),
     ("وَالْفَتْحُ لِلْخِفَّةِ وَالْخَفَاءِ", "قراءة OCR غير مؤكدة"),
     ("يَكُونُ فِي الْمَضْمُومِ وَالْمَرْفُوعِ — فِي هَاءِ تَأْنِيثٍ وَشَكْلٍ عَارِضْ", "قراءة OCR غير مؤكدة"),
     ("وَمَا مِنَ الْهَاءَاتِ تَاءً أَبْدِلَا", "")],
    [("Le rawm et l'iskān",
      "Le rawm voit la voyelle morte à moitié prononcée — sans que le son disparaisse complètement — dans le ḍamm et le kasr ; la fatḥa n'admet pas de rawm (légèreté et dissimulation), et l'ishmām le double par le geste des lèvres. Le rawm est l'intermédiaire parfait entre voyelle pleine et sukūn, exécuté à l'arrêt ; l'iskān est l'arrêt sans mélange — exécution complète. Les trois visages de l'arrêt se répartissent selon le site du mot."),
     ("L'arrêt sur le hāʾ",
      "La clôture du chapitre : le hāʾ se lit à l'arrêt selon la voyelle de sa suite ; et quand il est hāʾ de féminin ou hāʾ d'état, la règle prend ses voies de recouvrement (ḍamma, kasra, ou les deux selon la graphie du muṣḥaf — d'où le titre « l'arrêt conforme à la graphie »). La loi fatale du poème : aucun hāʾ ne se change en tāʾ à l'arrêt chez celui qui suit la voie reçue. Réserve : les bays sont balisés OCR et le recroisement au commentaire reste à faire.")],
    ["Rawm : voyelle murmurée à demi dans le ḍamm et le kasr ; pas de rawm pour la fatḥa.",
     "Les trois visages de l'arrêt (iskān, rawm, ishmām) se répartissent selon le site du mot.",
     "Le hāʾ s'arrête selon la graphie du muṣḥaf ; aucun hāʾ ne se change en tāʾ."]))

pose_lessons("tajwid-3es", L)
