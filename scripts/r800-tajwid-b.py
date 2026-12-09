#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R800 — data poses tajwid-3es : 465-467 (yāʾāt) + 468-472 (farš al-ḥurūf · activités · ābiāt maqarrara).
Nettoyage IA-4 : bays balisés honnêtes, corruptions lexicales réécrites (« testiculaire », « surail », etc.)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r800_pose_lib import pose_lessons, tajwid_html, NOTE_TAJW


def lesson(docId, titleAr, titleFr, sujet, num, arabe_intro, bays, secs, retenir, note_bays=""):
    bq = ""
    if bays:
        rows = []
        for t, bal in bays:
            rows.append(f"<p>{t}" + (f" <span style=\"color:gray\">[{bal}]</span>" if bal else "") + "</p>")
        bq = "<blockquote>" + "\n".join(rows) + "</blockquote>"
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
L.append(lesson("pdf-mut23h2z-465", "ياءات الإضافة",
    "Les yāʾ de liaison (yāʾāt al-iḍāfa)",
    "Elle ouvre le chapitre des yāʾ par la yāʾ du locuteur et sa répartition entre les transmetteurs.",
    "Leçon 19",
    "نص النظم (الياءات للإضافة — lecture conservatrice) :",
    [("سَكَّنَ قَالُونٌ مِنَ الْيَاءَاتِ", "قراءة OCR غير مؤكدة"),
     ("وَيَاءَ أَوْزِعَنِي مَعًا وَفِي إِلَى — وَيَاءَ مَحْيَايَ وَوَرْشٌ اصْطَفَى", "قراءة OCR غير مؤكدة"),
     ("وَلِيُؤْمِنُوا بِي", "قراءة OCR غير مؤكدة")],
    [("La yāʾ du locuteur",
      "Première porte du chapitre des yāʾ : le ya relatif (yāʾ al-iḍāfa, le ya du locuteur). Règle de répartition : Qālūn assourdit certains ya du pronom selon une liste nominée — c'est le munkhaf chez lui — là où Warš les fait vivre (le choix de la subsistance du ya selon le site). Cas nominés du poème : le ya de awziʿ-nī, celui de maḥyāya, puis le dossier li-yuʾminū bī."),
     ("La doctrine du chapitre",
      "Le ya de locuteur est le cas le plus disputé du chapitre — la dispute n'est jamais gratuite : chaque transmetteur marque son territoire par la présence ou l'absence du ya à la jonction, et l'arrêt clôt tout. Réserve : les bays sont balisés OCR et le recroisement au commentaire al-Nujūm aṭ-Ṭawāliʿ (pp. ~122-125) reste à faire.")],
    ["Qālūn assourdit certains ya du locuteur (munkhaf) ; Warš les fait vivre selon le site.",
     "Cas nominés : awziʿ-nī, maḥyāya, li-yuʾminū bī.",
     "L'arrêt clôt la question du ya : la dispute ne vaut qu'à la jonction."]))
L.append(lesson("pdf-mut23h2z-466", "الياءات الزوائد عند نافع",
    "Les yāʾ pléonastiques (zawāʾid) selon Nāfiʿ",
    "Elle traite les ya ajoutées à la jonction, la marque la plus célèbre de la voie de Nāfiʿ.",
    "Leçon 20",
    "نص النظم (زوائد الياءات عند نافع — lecture conservatrice) :",
    [("لِنَافِعٍ زَوَائِدُ فِي الْوَصْلِ", ""),
     ("أُولَاهُنَّ دِينُ مُنْ أَتْبَعَكِ يَاءْ", "قراءة OCR غير مؤكدة"),
     ("وَالْمُهْتَدِ الْإِسْرَاءَ وَالْكَهْفِ", "قراءة OCR غير مؤكدة")],
    [("Les ya ajoutées",
      "L'entrée du dossier des ya ajoutées (zawāʾid al-yāʾāt), la marque la plus célèbre de la voie de Nāfiʿ : des ya non écrites qui s'ajoutent à la jonction dans des sites nommés un à un. Première fournée nominative du poème : le ya dans le site dīn (« man attabaʿa-ki »), le ya du muhtad (al-Isrāʾ et al-Kahf), taʿallamna, ātānī, aqdūna, al-juwāra... (liste nominative à recroiser)."),
     ("La règle pratique",
      "Ces ya n'existent qu'à la jonction ; à l'arrêt elles tombent — c'est la règle qui traverse tout le dossier. Doctrine : la loi fait chanter la ligne qurrāʾienne — l'élève apprend la fournée par cœur avec ses versets d'ancrage ; la portée de l'exercice est de marquer l'accent warshī sans indice du rasm (la lettre n'est pas écrite). Réserve : la liste nominale exacte se vérifie au commentaire, recroisement à faire.")],
    ["Zawāʾid : des ya non écrites ajoutées à la jonction — la marque célèbre de Nāfiʿ.",
     "Sites nominés un à un (dīn, muhtad, taʿallamna, ātānī...) ; à l'arrêt les ya ajoutées tombent.",
     "L'accent warshī se marque sans indice du rasm : mémorisation nominative obligatoire."]))
L.append(lesson("pdf-mut23h2z-467", "ما انفرد به قالون وما انفرد به ورش من الياءات الزوائد",
    "Les yāʾ pléonastiques propres à Qālūn et à Warš",
    "Elle clôt le chapitre des ya ajoutées par les exclusivités de chaque transmetteur.",
    "Leçon 21",
    "نص النظم (زوائد الياءات: انفراد قالون وورش — lecture conservatrice) :",
    [("وَأَحْرُفُ ثَلَاثَةٍ فِي الْفَجْرِ", ""),
     ("وَزَادَ قَالُونُ لَهُ إِنْ تَرَنِّي", "قراءة OCR غير مؤكدة"),
     ("وَوَرْشُ الدَّاعِ يَاءُ مُعَادِعَانِ", "قراءة OCR غير مؤكدة"),
     ("وَأَنْ يُكَذِّبُونَ قَالَ يُنْقِذُونْ", ""),
     ("وَالْوَادِ فِي الْفَجْرِ وَفِي التَّنَادِي — فَهَذِهِ فَإِنْ وَصَلْتَ زِدْتَهَا", ""),
     ("لَكِنْ وَقْفٌ فِي آتَانِي", "قراءة OCR غير مؤكدة")],
    [("Les exclusivités de chaque transmetteur",
      "Clôture des ya ajoutées : les fournées propres de Warš et de Qālūn au plus nommé. Cas consignés : les trois mots d'al-Fajr ; l'ajout propre de Qālūn sur un site nominé ; les deux ya de l'évocation warshie (daʿā...), le mot yukadhdhibūna et sa compagnie, le site al-wād dans al-Fajr et al-tanādī."),
     ("Le verdict de clôture",
      "Quand survient la jonction, on ajoute ; mais à l'arrêt le ya ajouté tombe — le poème le fixe sur le site ātānī (« waqfun fī ātānī »). Doctrine d'école : l'ensemble des ḥurūf az-ziyāda forme le lexique clos du chapitre — l'élève le tient par énumération nominale, et la dispute entre Warš et Qālūn dans ces sites est la marque de fabrique de chaque chaîne. Réserve : la liste nominale exacte des mots est balisée bay par bay ; le recroisement du commentaire (pp. ~125-128) est indispensable, le poème condense ici une vingtaine de sites coraniques fragiles à l'OCR.")],
    ["Chaque transmetteur a ses exclusivités : trois mots d'al-Fajr, l'ajout propre de Qālūn, les sites warshis.",
     "À la jonction on ajoute ; à l'arrêt le ya ajouté tombe (verdict sur ātānī).",
     "Lexique clos des ḥurūf az-ziyāda : mémorisation nominale bay par bay, recroisement indispensable."]))
L.append(lesson("pdf-mut23h2z-468", "باب فرش الحروف المفردة (1)",
    "Chapitre du déploiement des lettres isolées (1)",
    "Elle ouvre le dernier chapitre : les lectures mot par mot hors des grands systèmes.",
    "Leçon 22",
    "نص النظم (فرش الحروف المفردة — lecture conservatrice) :",
    [("الْقَوْلُ فِي فَرْشِ حُرُوفٍ مُفْرَدَةْ — قَرَأَ وَهُوَ وَهِيَ بِالْإِسْكَانْ", ""),
     ("وَمِنْهُ ذَاكَ فَهُوَ فَهِيَ لَهُوْ — وَفِي بُيُوتٍ وَالْبُيُوتُ الْبَاءْ", "قراءة OCR غير مؤكدة"),
     ("وَاخْتَلَسَ الْعَيْنَ لَدَى نِعْمَا — وَهَا يَهْدِي ثُمَّ خَا صِمُونْ", "قراءة OCR غير مؤكدة")],
    [("Le tapis des lettres isolées",
      "Entrée du dernier chapitre, farš al-ḥurūf al-mufrada — le déploiement des lettres isolées, où la lecture est assise mot par mot, hors des grands chapitres. Première fournée nominée : huwa, hiya et lahu lus à l'iskān (ḥurūf assourdis), puis le dossier des mots buyūt/buʾūt et le bay de la bāʾ."),
     ("L'ikhtilās et la doctrine",
      "L'ikhtilās (le saisissement furtif de la voyelle) de la lettre ʿayn dans niʿmā, et la suite nominative (yahdī, khāṣimūn) reçoivent leur verdict. Doctrine d'école : après les grands systèmes (imāla, rāʾ, lām, arrêt, ya), le poème recueille le reste — les accidents de lecture qui ne font pas chapitre — dans ce recueil à mémoriser nominativement ; chaque mot est un verdict transmis, non une règle déductible.")],
    ["Farš al-ḥurūf : les lectures mot par mot hors des grands chapitres.",
     "Première fournée : huwa, hiya, lahu à l'iskān ; buyūt ; ikhtilās de la ʿayn dans niʿmā.",
     "Chaque mot est un verdict transmis à mémoriser, non une règle déductible."]))
L.append(lesson("pdf-mut23h2z-469", "فرش الحروف (2)",
    "Le déploiement des lettres (farš al-ḥurūf) (2)",
    "Elle traite les yāʾ à l'intérieur du tapis et la règle d'atelier du poème.",
    "Leçon 23",
    "نص النظم (ياءات الفرش والموصول — lecture conservatrice) :",
    [("وَمِنَ الْمَوْصُولِ لَفْظًا — مِنْهُ وَإِنْ ضَعِفَهُ الْقِيَاسُ", ""),
     ("فَخُذْ وَفَاقَهُ وَخُذْ خِلَافَهُ — تِسْعًا تَثْتَ فِي الْخَطِّ ثَابِتَاتِ", "قراءة OCR غير مؤكدة"),
     ("وَلِيَ فِيهَا مِنْ مَعِيّ فِي الظِّلَّةَ — رَبِّي بِمُصِلَاتِ خِلَافٍ فَصِلَا", "قراءة OCR غير مؤكدة")],
    [("La morale d'atelier",
      "« Prends l'accord, prends la divergence » — là où les transmetteurs s'accordent et se divisent, le texte (le rasm) est le repère. La règle d'atelier du poème : neuf lettres fixes dans le tracé ancrent la leçon (bay balisé), puis les mots nominés (bi-ḥaqq ẓilla, rabbī, muṣilāt) reçoivent leur verdict."),
     ("Le classement des ya ajoutées",
      "Dans ce tapis, les ya ajoutées des leçons 20-21 sont rangées dans leur cas concret — l'accent mis sur l'exactitude à la lettre près, parce qu'une lettre de plus est un fait d'école transmis, pas une équivalence. Réserve : les bays sont balisés OCR, recroisement au commentaire à faire.")],
    ["« Prends l'accord, prends la divergence » : le rasm est le repère entre les transmetteurs.",
     "Neuf lettres fixes dans le tracé ancrent la leçon ; les mots nominés reçoivent leur verdict.",
     "Une lettre de plus est un fait d'école transmis, jamais une équivalence."]))
L.append(lesson("pdf-mut23h2z-470", "فرش الحروف (3)",
    "Le déploiement des lettres (farš al-ḥurūf) (3)",
    "Elle achève le chapitre et le poème : derniers verdicts et sceau.",
    "Leçon 24",
    "نص النظم (ختام الفرش وختمة المتن — lecture conservatrice) :",
    [("قَالُونَ حَيْثُ جَاءَ فِي الْقُرْآنِ — وَلِيَ أَيْضًا مِثْلَهُ ثُمَّ هُوْ", "قراءة OCR غير مؤكدة"),
     ("وَفِي النِّسَاءِ لَا تَعْدُوا ثَا — إِذْ مَا اخْتُلِسَ فِي الْكُلِّ", "قراءة OCR غير مؤكدة"),
     ("وَسَكِّنِ الرَّاءَ الَّتِي فِي التَّوْبَةِ", "الورد الثاني فُقد في المسح"),
     ("وَنُونَ تَأْمُنَا وَبِالْإِخْفَاءِ — أَخَذَهُ لَهُ أُولُو الْأَدَاءْ", "قراءة OCR غير مؤكدة"),
     ("وَهَهُنَا انْتَهَى كَلَامِي — فَالْحَمْدُ للهِ عَلَى مَا أَنْعَمَا", "")],
    [("Les derniers verdicts",
      "Fin du chapitre et du poème. Derniers verdicts nominés : le rāʾ d'at-Tawba assourdi (le bay se perd dans le scan — réserve), le nūn de nūn taʾmanā lu à l'ikhfāʾ pour les « maîtres de l'adāʾ » — les lettres reines du canon warshī —, et le dossier complet des mots d'an-Nisāʾ avec l'ikhtilās général."),
     ("Le sceau du poème",
      "Le poème se referme sur sa bénédiction : « ici finit mon dire ; louange à Dieu pour le bienfait de Son accomplissement » (wa-hahunā ntahā kalāmī). Doctrine d'école : le farš ferme le livre parce qu'il a tout rangé — la lecture est désormais en règle jusqu'au dernier mot mémorisé ; l'élève qui a retenu le poème a fait le tour complet de l'école de Warš.")],
    ["Derniers verdicts : le rāʾ d'at-Tawba assourdi (bay perdu — réserve), le nūn de nūn taʾmanā à l'ikhfāʾ.",
     "Le dossier d'an-Nisāʾ et l'ikhtilās général achèvent le tapis.",
     "Sceau : « ici finit mon dire » — le poème boucle la formation complète de l'école de Warš."]))
L.append(lesson("pdf-mut23h2z-471", "أنشطة تطبيقية",
    "Activités pratiques",
    "Séance d'activités de fin de volume.",
    "Leçon 25",
    "مقطع الأنشطة النهائية (لا أبيات جديدة — نشاط يقيّم مجموع الكتاب؛ وتفصيل التمارين من النشرة الرسمية):",
    [],
    [("Une séance d'application, pas de matière nouvelle",
      "Vingt-cinquième entrée : séance d'activités de fin de volume. Elle fait tourner l'ensemble : fatḥ/imāla, atténuation et empâtement des rāʾ, des lām, règles de l'arrêt (iskān, rawm, ishmām), ya relative et ajoutées, lettres isolées du farš. Pas de matière nouvelle — la séance transforme le poème en matrice d'examen."),
     ("Réserve de consignation",
      "Le détail des exercices appartient au fascicule officiel, indisponible au moment de la consignation : matrice d'examen à compléter après récupération des supports officiels.")],
    ["La séance fait tourner tous les chapitres du poème sans matière nouvelle.",
     "Le poème devient matrice d'examen : chaque règle retrouve ses cas nominés.",
     "Le détail des exercices reste une réserve : fascicule officiel indisponible."]))
L.append(lesson("pdf-mut23h2z-472", "الأبيات المقررة من متن الدرر اللوامع: من أول باب الإمالة إلى آخره",
    "Les vers prescrits du matn ad-Durar al-lawāmiʿ : du début du chapitre de l'imāla à sa fin",
    "Elle recense les passages du poème que l'élève doit porter en mémoire.",
    "Leçon 26",
    "بنية الحفظ (مقرر الأبيات — ستة أبواب بالترتيب):",
    [],
    [("Recenser, pas apprendre",
      "Dernière leçon : la liste des vers prescrits. Son objet n'est pas d'apprendre mais de recenser — les passages du poème ad-Durar al-lawāmiʿ que l'élève doit porter en mémoire. Le programme est mesurable : six chapitres, six blocs de vers, couverts par les leçons précédentes du livre."),
     ("Les six blocs du programme",
      "Dans l'ordre : le chapitre du fatḥ et de l'imāla (de « al-qawl fī l-maftūḥi wa-l-mumāl » jusqu'à la clôture dhikrā ad-dār) ; le chapitre de l'atténuation des rāʾ (de « al-qawl fī t-tarqīq li-r-rāʾāt ») ; le chapitre des lām (« al-qawl fī t-taghliẓ li-l-lāmāt ») ; le chapitre de l'arrêt (espèces ishmām, rawm, iskān) ; le chapitre des yāʾ (yāʾāt al-iḍāfa et zawāʾid) ; le chapitre du farš (« al-qawl fī farš ḥurūfin mufrada ») jusqu'au sceau « wa-hahunā ntahā kalāmī ». Réserve : le décompte exact de vers par leçon reste à ancrer au commentaire — ne pas figer un nombre sans validation.")],
    ["La leçon recense les passages prescrits du poème ad-Durar al-lawāmiʿ.",
     "Six chapitres prescrits : imāla, rāʾ, lām, arrêt, yāʾ, farš — jusqu'au sceau « wa-hahunā ntahā kalāmī ».",
     "Réserve : décompte de vers par leçon à ancrer au commentaire avant de figer un nombre."]))

pose_lessons("tajwid-3es", L)
