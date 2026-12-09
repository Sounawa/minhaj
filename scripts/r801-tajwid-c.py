#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R801 — poses tajwid-3es partie 1 (447-450), nettoyage de la livraison IA-4 part. 1/6.
Matière de bonne facture (matn numéroté confirmé par shāmela + sharḥ cité) : bays consignés
en blockquote, sharḥ en prose, htmlFr structuré au format R777 avec réserves IA-4 conservées."""
import sys, json, io
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r800_pose_lib import pose_lessons, MARKER, NOTE_TAJW

d = json.load(io.open("/home/z/my-project/minhaj/content/books/tajwid-3es.json", encoding="utf-8"))
TITLES = {x["docId"]: (x["titleAr"], x["titleFr"]) for x in d["lessons"]}


def lesson(docId, sujet, num, arabe, secs, retenir, reserve=""):
    titleAr, titleFr = TITLES[docId]
    fr = [f"<h1>{titleFr}</h1>",
          f"<p>{num} du manuel de tajwīr de la troisième année du cycle secondaire, sur le poème <em>ad-Durar al-lawāmiʿ</em> "
          f"(numérotation des bays confirmée au croisement ash-Shāmila adh-dhahabiyya 25300, 262 bays). "
          f"{NOTE_TAJW} {sujet}</p>"]
    for h, p in secs:
        fr.append(f"<h2>{h}</h2>")
        fr.append(f"<p>{p}</p>")
    if reserve:
        fr.append(f"<p>Réserves de consignation : {reserve}</p>")
    fr.append("<h2>Ce qu'il faut retenir</h2>")
    fr.append("<ol>" + "".join(f"<li>{i}</li>" for i in retenir) + "</ol>")
    html = f"<h1>{titleAr}</h1>\n<p>{MARKER}</p>\n{arabe}"
    return {"docId": docId, "html": html, "htmlFr": "\n".join(fr)}


def bq(rows):
    return "<blockquote>" + "".join(f"<p>{t}</p>" for t in rows) + "</blockquote>"


L = []
# L01 — 447 : définition du fatḥ et de l'imāla
L.append(lesson("pdf-mut23h2z-447",
    "Elle pose les fondements : définitions, espèces, statut linguistique, causes et typologie des lectures.",
    "Leçon 1",
    "Verse-titre du chapitre (ad-Durar al-lawāmiʿ) :\n" + bq([
        "القول في المفتوح والممالِ ... وشرح ما فيه من الأقوال"]) +
    "\nDu début du commentaire (an-Nujūm aṭ-Ṭawāliʿ, pp. 89-90) :\n" + bq([
        "« ذكر في هذا الباب ثلاثة أشياء ترجم لها بهذا البيت وهي : ما يفتح، وما يمال من الألفات يعني من غير خلاف، وما في بعض الممال من الخلاف... »",
        "« والإمالة لغة التعويج، يقال : أملت الوجه ونحوه إذا عوجته عن استقامته، وتنقسم في الاصطلاح إلى قسمين : كبرى وصغرى؛ فالكبرى أن تقرب الفتحة من الكسرة والألف من الياء... والصغرى هي ما بين الفتح المتوسط والإمالة المحضة، ولهذا يقال لها بين بين وبين اللفظين... وتسمى التقليل، وقد يطلق عليها لفظ الإضجاع أيضاً... »"]),
    [("La définition de l'ouverture (al-fatḥ) et ses deux espèces",
      "L'ouverture se divise en intense (shadīd) et moyenne (mutawassiṭ). L'ouverture intense est l'extrémité de l'écartement de la bouche sur la lettre : on l'appelle l'enflement (at-tafkhīm) ; elle est interdite dans la récitation du Coran, car elle ne fait pas partie de la langue des Arabes et ne se rencontre que chez les non-Arabes. L'ouverture moyenne se situe entre l'ouverture intense et l'inclinaison moyenne : c'est celle qu'emploient les lecteurs qui pratiquent l'ouverture."),
     ("La définition de l'inclinaison (al-imāla) et ses deux espèces",
      "Dans la langue, al-imāla signifie l'incurvation : on dit amaltu al-wajh (« j'ai incliné le visage ») lorsqu'on le détourne de son aplomb. Dans l'usage technique, elle se divise en grande (kubrā) et petite (ṣuġrā). La grande imāla rapproche la fatḥa de la kasra et l'alif du yāʾ : c'est elle qui est visée quand on dit « l'inclinaison » sans autre précision ; on l'appelle aussi l'aplatissement (al-baṭḥ) et le couchage (al-iḍjāʿ). La petite imāla se situe entre l'ouverture moyenne et la grande : on l'appelle « entre-deux » (bayna bayn), l'atténuation (at-taqlīl), et le terme al-iḍjāʿ peut aussi s'y appliquer. On a nommé « inclinaison » cet ensemble parce que, dans les deux espèces, l'alif est incurvé hors de son aplomb phonique et détourné vers le point d'articulation du yāʾ."),
     ("Le statut linguistique des deux lectures",
      "L'ouverture et l'inclinaison sont deux parlers arabo-authentiques par lesquels le Coran est descendu et avec lesquels il se lit. L'enflement relève du parler du Hedjaz ; l'inclinaison relève du parler de Tamīm, Asad et Qays. Seuls divergent les doctes sur le point de savoir si l'ouverture est l'origine et l'inclinaison sa dérivation, ou si chacune est origine. La majorité retient la première thèse, pour deux raisons : tout ce qui s'incline peut aussi se prononcer avec l'ouverture, l'inverse n'étant pas vrai ; et l'ouverture n'a besoin d'aucune cause, alors que l'inclinaison exige toujours une cause."),
     ("Les cinq causes de l'inclinaison chez Warš",
      "Les causes de l'imāla chez Warš sont au nombre de cinq : la conversion (inqilāb) de l'alif du yāʾ ; sa ressemblance avec l'alif converti du yāʾ ; la kasra effective placée après l'alif ; la graphie (rasm) de l'alif par la lettre yāʾ dans le muṣḥaf ; enfin l'inclinaison en raison d'une inclinaison voisine (al-imāla li-l-imāla). Le commentateur ramène toutes ces causes au yāʾ et à la kasra, et note que la finalité première de l'inclinaison est l'harmonisation des sons : la prononciation du yāʾ et de la kasra se fait en position basse, celle de la fatḥa et de l'alif en position haute — l'inclinaison uniformise l'émission."),
     ("Les trois sortes de lecture",
      "Au regard de l'ouverture et de l'inclinaison, la lecture est de trois sortes : une lecture qui ouvre tout et n'incline rien — celle du lecteur mecquois ; une lecture qui incline peu, avec des endroits nommés — celle de Qālūn ; et une lecture qui incline beaucoup — celle de Warš par la voie d'al-Azraq. Une réserve est consignée sur la notation (ḍabṭ) de l'inclinaison dans les copies maghrébines : la convention exacte du manuel ministériel reste à contrôler au retour du fascicule.")],
    ["L'ouverture intense (tafkhīm d'ouverture) est interdite dans la récitation : elle n'appartient pas à la langue des Arabes.",
     "Deux espèces d'imāla : grande (kubrā — fatḥa vers kasra, alif vers yāʾ) et petite (ṣuġrā, dite bayna bayn ou taqlīl).",
     "L'ouverture et l'inclinaison sont deux parlers authentiques ; la majorité fait de l'ouverture l'origine.",
     "Cinq causes chez Warš, toutes ramenées au yāʾ et à la kasra ; trois sortes de lecture : mecquoise (tout ouvert), Qālūn (peu), Warš-Azraq (beaucoup)."],
    "annexe sur la notation (ḍabṭ) de l'imāla : le segment du md IA-4 (point sous la lettre, couleurs vert/rouge de l'édition de Salīm Rabīʿ) est une convention d'édition — à revalider sur le fascicule officiel avant de la présenter comme convention du manuel."))
# L02 — 448 : imāla des attachées à yāʾ
L.append(lesson("pdf-mut23h2z-448",
    "Elle pose le principe de l'inclinaison chez Warš pour les alif attachées à la yāʾ, ses exemples nominés et ses deux lieux de désaccord.",
    "Leçon 2",
    "Du matn (bays 147-149) :\n" + bq([
        "147 — أمال ورش من ذوات الياءِ // ذا الراء في الأفعال والأسماء",
        "148 — نحو رأى بشرى وتترى واشترى // ويتوارى والنصارى والقرى",
        "149 — والخلف عنه في أُريكَهُمْ وما // لا راءَ فيهِ كاليتامى ورمى"]) +
    "\nNote de croisement : ash-Shāmila adh-dhahabiyya lit أُرِيكَهُمْ au bay 149 ; le commentaire vise le mot أَرَأَيْكُمْ — variante consignée.\n" +
    "Du commentaire (an-Nujūm aṭ-Ṭawāliʿ, pp. 91-94) :\n" + bq([
        "« والخلف عنه في أرأيكم أي الخلاف عن ورش ثابت في أرأيكم فله فيها وجهان : التقليل كسائر ذوات الراء وهو المشهور من طريق الأزرق، والفتح وهو رواية أكثر المصريين... والوجهان في الشاطبية ونص عليهما ابن شريح ورجح التقليل، وقطع الداني في التيسير وابن غلبون، وكل الوجهين مقروء به والمقدم التقليل »"]),
    [("Le principe : ce que Warš incline parmi les attachées à la yāʾ",
      "Warš incline, parmi les alif attachées à la yāʾ, celles qui comportent la rāʾ — dans les verbes comme dans les noms (bay 147). Par « attachées à la yāʾ », il vise tout alif terminal qui s'appuie sur une yāʾ, que cette lettre en soit la racine ou une lettre d'appoint de féminisation. Sont exclus d'emblée : les lettres attachées à la wāw (statut dit plus loin), l'alif du double marqueur et l'alif du duel — aucune inclinaison dans ces deux derniers. Le critère de reconnaissance : si la yāʾ apparaît au duel ou à l'attachement du passé, l'alif vient d'elle ; si la wāw apparaît, il en vient (exemples du commentateur : ṣafwān, salwān ; les paires verbales « il a suffi / tu as suffi », « il a échappé / tu as échappé »)."),
     ("Les sept exemples du bay 148 et l'alif d'appoint du féminin",
      "Le bay 148 énumère : quatre alif converties de la yāʾ (raʾā, tuḥrā, tattarā, ishtarā) et trois lettres d'appoint du féminin (bušrā, tattarā, an-Naṣārā). Pour raʾā, la racine est une yāʾ mue, et comme le mot est rattaché à la catégorie de la rāʾ par son futur, une troisième cause s'y ajoute : l'inclinaison en raison d'une inclinaison voisine, mention exprès d'ad-Dānī et d'ash-Shāṭibī. L'alif d'appoint du féminin couvre cinq schèmes ; elle s'incline bien qu'appoint, par ressemblance avec l'alif convertie — elle revient à la yāʾ au duel et à l'adjonction de la tāʾ. Le commentateur relève donc chez le versificateur deux des causes (conversion et ressemblance)."),
     ("Les deux lieux de désaccord",
      "Premier lieu : a-raʾaykum — les deux conduites y sont établies : l'atténuation, comme pour tout le chapitre de la rāʾ (voie la plus répandue d'al-Azraq), et l'ouverture, transmise par la plupart des Égyptiens ; les deux manières figurent dans la Shāṭibiyya, Ibn Shurayḥ préfère l'atténuation, de même ad-Dānī (at-Taysīr) et Ibn Ġalbūn : les deux se récitent, avec préférence pour l'atténuation. Second lieu : tout ce qui est dépourvu de rāʾ parmi les attachées à la yāʾ — verbes convertis (ramā, dʿā, ʿaṣā, hadā, jāʾa, amarā, khalaqa, walā), noms convertis (siyāsati, siyāsatī, ḥayātuhum, tuṣyā...), lettres d'appoint (al-yatāmā, al-kawāhā, as-sumārā, ad-dunyā) ; les exclamations dont l'alif vient du yāʾ du locuteur, et la prononciation à la pause de certains mots, relèvent aussi du dossier."),
     ("Bilan et figures de madd",
      "Les particules (ḥattā, ʿalā, ilā) ne s'inclinent pas — les particules n'ont pas de part à l'inclinaison par elles-mêmes —, le commentateur en excepte une seule (qui tient lieu de phrase) : ce segment reste balisé à verrouiller dans le md [R2]. Au total, hors catégorie de la rāʾ, Warš par al-Azraq est transmis avec deux conduites — ouverture ou atténuation — toutes deux récitées, l'atténuation restant en référence. À la rencontre du madd de substitution avec la paire ouverture/atténuation, quatre figures seulement sont admises : court sur l'ouverture, moyen sur l'atténuation, long sur l'ouverture puis sur l'atténuation ; le court avec l'atténuation et le moyen avec l'ouverture sont exclus.")],
    ["Warš incline les alif attachées à la yāʾ qui comportent la rāʾ — verbes et noms.",
     "S'excluent : attachées à la wāw, alif du double marqueur, alif du duel.",
     "Deux lieux de désaccord : a-raʾaykum (atténuation préférée) et tout le hors-rāʾ (ouverture ou atténuation, atténuation en référence).",
     "Quatre figures de madd à la rencontre du madd de substitution — deux combinaisons exclues."],
    "R1 liste des sites du hors-rāʾ sourate par sourate (p. 92 du commentaire), mot à mot à revérifier ; R2 le segment des particules exceptées (pp. 92-93) ; R3 milieu de la p. 94 non servi par les fenêtres de lecture OCR."))
# L03 — 449 : noms des lettres en tête de sourates
L.append(lesson("pdf-mut23h2z-449",
    "Elle traite l'inclinaison des noms des lettres de l'alphabet aux ouvertures de sourates — cinq lettres, divergence des lecteurs.",
    "Leçon 3",
    "Du matn (bays 156-160) :\n" + bq([
        "156 — وَرَا وَهَا يَا ثُمَّ حَا وَطَا // وَبَعْضُهُمْ حَا مَعَ هَا يَا فَتْحَا",
        "157 — وَكُلُّ مَا لَهُ بِهِ أَتَيْنَا مِنَ الإِمَالَةِ فَبَيْنَ بَيْنَا",
        "158 — وَقَدْ رَوَى الْأَزْرَقُ عَنْهُ المَحْضَا // فِيهَا بِهَا طَهْ وَذَاكَ أَرْضَى",
        "159 — وَاقْرَأْ جَمِيعَ الْبَابِ بِالْفَتْحِ سِوَى // هَارٍ لِقَالُونَ فَمَحْضَهَا رَوَى",
        "160 — وَقَدْ حَكَى قَوْمٌ مِنَ الرُّوَاةِ // تَقْلِيلَ الْهَا يَا عَنْهُ وَالتَّوْرَاة"]) +
    "\nNotes de croisement : variante ash-Shāmila adh-dhahabiyya au premier hémistiche du bay 156 (« ثُمَّ هَا طَهَ وَحَا ») — consignée ; libellé des bays 159-160 confirmé par ash-Shāmila (thahabi.org/book/25300, p. 17), concordant avec le scan — l'hésitation antérieure de la livraison est levée.\n" +
    "Du commentaire (an-Nujūm aṭ-Ṭawāliʿ, p. 100) :\n" + bq([
        "« تكلم في هذا البيت على إمالة الألف في أسماء حروف الهجاء الواقعة في فواتح السور وهي خمسة اختلف القراء في إمالتها وفتحها، أولها : را من أول يونس وهود ويوسف وإبراهيم والحجر ومن أول الرعد، ثانيها : ها من فاتحة مريم وطه، ثالثها : يا من أول مريم ويس، رابعها : حا من حم في السور السبع، خامسها : طا من طه »"]),
    [("Les cinq lettres",
      "Le versificateur traite l'inclinaison de l'alif dans les noms des lettres de l'alphabet qui figurent aux ouvertures de sourates. Elles sont au nombre de cinq, et les lecteurs ont divergé sur leur ouverture ou leur inclinaison : la lettre rāʾ (débuts de Yūnus, Hūd, Yūsuf, Ibrāhīm, al-Ḥijr, et premier verset d'ar-Raʿd) ; la lettre hāʾ (ouvertures de Maryam et Ṭā-Hā) ; la lettre yāʾ (débuts de Maryam et Yā-Sīn) ; la lettre ḥāʾ (Ḥā-Mīm des sept sourates) ; la lettre ṭāʾ (Ṭā-Hā)."),
     ("Ce que le poème fixe",
      "Warš incline quatre de ces cinq lettres : le rāʾ des ouvertures mentionnées, le hā-yāʾ de Maryam et le ḥāʾ de Ḥā-Mīm des sept sourates se lisent avec le couchage (atténuation) — le rāʾ est coordonné aux alif en -āʾ traitées au bay précédent. Le cas du ṭāʾ de Ṭā-Hā et du rāʾ reste porté par une variante de lecture du segment (consignée [W2]) : la majorité des transmetteurs nāfiʿiens y est sur l'ouverture. Le bay 157 règle tout ce qui n'est pas nommé : une transmission d'inclinaison existante se lit à l'atténuation. Le bay 159 et le bay 160 appuient : sauf le dossier du hāʾ transmis à Qālūn avec l'imāla pleine, tout le chapitre se lit à l'ouverture ; et certains transmetteurs ont rapporté l'atténuation du hā-yāʾ et du mot « la Thora »."),
     ("La justification de l'inclinaison des noms de lettres",
      "On fait « courir » les alif des noms de lettres comme les alif converties du yāʾ : ces noms désignent des lettres qui composent des mots, et l'alif des noms y est très majoritairement convertie du yāʾ — sa racine n'étant que rarement un alif originel. Par cette fréquence, on les fait courir comme ce dont l'origine est le yāʾ.")],
    ["Cinq lettres aux ouvertures de sourates : rāʾ (six débuts), hāʾ (Maryam, Ṭā-Hā), yāʾ (Maryam, Yā-Sīn), ḥāʾ (sept sourates), ṭāʾ (Ṭā-Hā).",
     "Warš incline quatre des cinq ; le bay 157 renvoie toute transmission d'imāla à l'atténuation.",
     "L'alif des noms de lettres court comme les converties du yāʾ, par fréquence de conversion."],
    "commentaire des bays 158-160 (pp. 101-102 : l'imāla pleine transmise par al-Azraq, la transmission à Qālūn, le mot al-Tawrāt) non servi par les fenêtres OCR — à compléter ; segment W2 du bay 156 (syntaxe du scan) à revérifier."))
# L04 — 450 : rasm balyāʾ · alif avant rāʾ kasrée · kāfirīn
L.append(lesson("pdf-mut23h2z-450",
    "Elle traite les deux grands sièges restants du désaccord : ce qui est tracé en yāʾ, et les alif placées devant une rāʾ kasrée.",
    "Leçon 4",
    "Du matn (bays 150, 153-155) :\n" + bq([
        "150 — وفي الذي رسم بالياء عدا // حتى زكى منكم إلى على لدى",
        "153 — والألفات اللائ قبل الراء // مخفوضةً في آخر الأسماء",
        "154 — كالدار والأبرار والفجار // والجار لكن فيه خلف جارِ",
        "155 — والكافرين مع كافرينَ // بالياء والخلفُ بجبارينَ"]) +
    "\nDu commentaire (an-Nujūm aṭ-Ṭawāliʿ, pp. 93, 99-100) :\n" + bq([
        "ص 93 « ذكر في هذا البيت الأصل الثاني مما في إمالته خلاف لورش، وهو كل ألف متطرفة مجهول أصلها ومنقلبة عن واو ورسمت في المصاحف ياء، وهذا هو المراد بقوله (وفي الذي رسم بالياء) »",
        "ص 99-100 « قوله الناظم (مخفوضة) حال من الراء، فيستفاد منه القيد الثاني وهو أن تكون الراء مكسورة كسرة إعراب، ويلزم منه أن تكون الراء متطرفة وهو القيد الأول... والقيد الثالث وهو اتصال الراء بالألف... (الكافرين مع كافرين بالياء) أي واقرأ لورش الكافرين مع كافرين بالإضجاع يعني بالتقليل إذا كان كل منهما بالياء، سواء كان منصوبًا أو مجرورًا... (والخلف بجبارين) أي الخلاف عن ورش من طريق الأزرق ثابت في جبارين بالعود والشعراء »"]),
    [("Ce qui est tracé en yāʾ (bay 150)",
      "Le bay 150 pose le second grand siège du désaccord : tout alif terminal dont la racine est incertaine et qui est convertie de la wāw, tracée en yāʾ dans les muṣḥafs. S'y rattachent aussi les mots de question (quand, vers, comment) et les noms propres étrangers arabizés (Mūsā, ʿĪsā, Yaḥyā), dont la racine ne relève pas des schèmes du féminin en fʿāl — le commentateur note que certains les y ont rattachés après arabisation. Cinq mots tracés en yāʾ sont exceptés d'aucune inclinaison : trois particules (ḥattā, ilā, ʿalā), un nom (ladā) et un verbe (zakā, dans « a purifié parmi vous », an-Nūr) — pour ladā, tracé en alif dans Yūsuf sans divergence, la signification et l'analyse restent balisées [segment à revérifier] ; l'argument des particules est déjà établi : elles n'ont aucune part à l'inclinaison par elles-mêmes."),
     ("Les alif placées devant une rāʾ kasrée (bays 153-155)",
      "Trois conditions se lisent dans « baissée à la fin des noms » : la rāʾ est terminale (la kasra flexionnelle ne se conçoit qu'en fin de nom) ; elle porte précisément la kasra flexionnelle (les kasra non-flexionnelles s'excluent) ; elle est attachée à l'alif. Trois des quatre exemples du versificateur restent sans divergence chez Warš (ad-dār, al-abrār, al-fujjār) et leurs alter ego (al-fāsiqūn, aṭ-ṭāhirūn, ar-rāḥīn, al-awṣāb...). Peu importe qu'un pronom s'attache à la rāʾ (ḥimāraka, madārisuhum) : au regard du nom, la rāʾ reste terminale. Peu importe aussi que la lettre précédant la rāʾ soit plate ou élevée."),
     ("Le point de fracture : jār, al-kāfirīn, jabbārīn",
      "La quatrième occurrence — jār — est le point de fracture : atténuation selon la voie la plus répandue d'al-Azraq, ouverture selon une transmission nombreuse ; les deux manières figurent dans la Shāṭibiyya et se récitent, l'atténuation préférée en référence. Le commentateur relève la révision du versificateur : la formule primitive posait la divergence « dans les deux voisins », il s'en est dédit pour « le voisin », la marque du duel ne s'adjoint pas au singulier. Pour al-kāfirīn (bay 155) : l'alif s'incline lorsque le mot est avec la yāʾ — défini comme indéfini, accusatif comme génitif — sous la concomitance de deux kasra ; l'argument ne vaut pas pour ses homologues, la récurrence coranique du mot appelant la facilité par l'inclinaison. Dans jabbārīn, la divergence est établie — atténuation tranchée par ad-Dānī, ouverture défendue par d'autres, les deux rapportées dans la Shāṭibiyya — et avec la wāw (al-kāfirūn), aucune inclinaison.")],
    ["Bay 150 : tout alif terminal racine incertaine convertie de la wāw et tracée en yāʾ s'incline — cinq mots exceptés (ḥattā, ilā, ʿalā, ladā, zakā).",
     "Bays 153-155, trois conditions : rāʾ terminale, kasra flexionnelle, rāʾ attachée à l'alif.",
     "jār et jabbārīn sont les lieux de fracture : les deux conduites se récitent, atténuation préférée ; avec la wāw, aucune inclinaison."],
    "volet ذوات الواو du titre (bay du jazar « واقرأ ذوات الواو بالإضجاع ») non servi par les fenêtres OCR — à compléter au commentaire (~p. 100) ; relectures IA-4 prévues : pp. 95-98 (détail des converties de la wāw tracées en yāʾ et amorce du bay 151), terme exact des œuvres d'ad-Dānī citées pour le bay 155, mécanique des deux kasra (p. 100) ; occurrences de jabbārīn citées par le commentaire sous un libellé fragmené (« al-ʿUd ») et ash-Shuʿarāʾ — à recroiser sur un muṣḥaf."))

pose_lessons("tajwid-3es", L)
