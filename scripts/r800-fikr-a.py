#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R800 — data poses fikr-islami-tanawi-1 L01-L12 (docIds 419-430), nettoyées de la livraison IA-4."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r800_pose_lib import pose_lessons, fikr_html, NOTE_FIKR


def lesson(num, titleAr, titleFr, sujet, arabe, secs, retenir):
    """secs: liste de (h2, paragraphe). retenir: liste de items ol."""
    fr = [f"<h1>{titleFr}</h1>",
          f"<p>Leçon {num} du manuel de pensée islamique (kalām) de la première année du cycle secondaire traditionnel. "
          f"{NOTE_FIKR} {sujet}</p>"]
    for h, p in secs:
        fr.append(f"<h2>{h}</h2>")
        fr.append(f"<p>{p}</p>")
    fr.append("<h2>Ce qu'il faut retenir</h2>")
    fr.append("<ol>" + "".join(f"<li>{i}</li>" for i in retenir) + "</ol>")
    return {"docId": f"pdf-mut23h2y-{num + 418:03d}",
            "html": fikr_html(titleAr, f"<p>{arabe}</p>"),
            "htmlFr": "\n".join(fr)}


L = []
L.append(lesson(1, "الفكر الإسلامي وعلاقته بالقضايا الكلامية (تأطير عام)",
    "La pensée islamique et son rapport aux questions théologiques (cadrage général)",
    "Elle définit la pensée islamique et sa porte d'entrée : la théologie dialectique.",
    "الفكر الإسلامي ثمرة تفاعل علماء المسلمين مع العلوم النقلية والعقلية. ومن جملة العلوم المغذية لهذا الفكر علمُ الكلام، وهو امتداد لعلم أصول الدين، نشأ للدفاع عن عقيدة الإسلام بالخطاب العقلي.",
    [("La nature de la pensée islamique",
      "La pensée islamique se définit comme le fruit de l'interaction des savants musulmans avec les sciences transmises (naqliyya) et les sciences rationnelles (ʿaqliyya) : une culture assise sur le Coran et la Sunna et déployée sur le réel. Elle n'est pas une discipline unique mais un champ où ces sciences se répondent. Le cadrage s'achève sur sa fonction sociale : édifier la civilisation, former l'homme droit et garantir l'ordre des valeurs."),
     ("La place de la théologie dialectique",
      "Parmi les sciences qui nourrissent cette pensée figure le ʿilm al-kalām — la théologie dialectique —, prolongement de uṣūl al-dīn, né pour défendre le credo de l'islam par l'argument rationnel. La pensée islamique ne se réduit pas à la théologie, mais la théologie en est une des armes majeures : celle qui forge la maîtrise de l'argument (ḥijāj) et de la preuve (istidlāl). Ce cadrage ouvre tout le programme de l'année.")],
    ["La pensée islamique est le produit de la rencontre des sciences transmises et rationnelles.",
     "Le kalām est l'extension d'uṣūl al-dīn, née pour défendre le credo par la raison.",
     "La théologie est une des armes majeures de la pensée islamique, non sa totalité."]))
L.append(lesson(2, "النقل والعقل في مباحث علم الكلام",
    "La transmission (naql) et la raison (ʿaql) dans les débats de la théologie",
    "Elle établit le rapport méthodique entre le texte révélé et la raison.",
    "علم الكلام يستند إلى النقل استمدادا وإلى العقل برهانا. فإذا تعارض ظاهر المنقول وحكم المعقول فالأصل عند أهل السنة ترجيح النقل، لأن الصحيح من المنقول لا يصادم العقل الصريح، بل يُجاب عنه بالتأويل عند لزومه.",
    [("Les deux instruments",
      "Le kalām s'appuie sur la transmission (naql) comme source des données — ce qui est rapporté — et sur la raison (ʿaql) comme instrument de démonstration et de réfutation. Les deux ne se font pas la guerre : le kalām est leur conciliation méthodique. L'élève retient la répartition des rôles : la raison mesure et organise, le texte fournit la matière crue de la croyance."),
     ("Le cas de l'apparente contradiction",
      "Quand l'apparence du rapporté contredit le verdict de la raison, l'école sunnite donne la préférence au naql : la transmission authentique ne peut contredire la raison claire. Ce qui fait conflit est soit un rapport faible, soit une lecture trop littérale — et ce dernier cas appelle l'interprétation (taʾwīl) quand elle est nécessaire. La leçon installe ainsi la règle de lecture qui traversera tout l'année.")],
    ["Le naql fournit les données de la croyance, l'ʿaql les armes de la démonstration.",
     "La transmission authentique ne contredit pas la raison claire.",
     "En cas d'apparent conflit : préférence au naql, et taʾwīl si nécessaire."]))
L.append(lesson(3, "تعريف علم الكلام وباقي مبادئه العشرة",
    "Définition de la théologie (kalām) et ses autres principes",
    "Elle donne la définition du kalām et son canevas des dix principes.",
    "علم الكلام هو علم يقتدر به على إقامة العقائد الدينية بدفع الشبهات عنها، ويُعرف بمبادئه العشرة التي يستدل بها على أي علم: الحد، الموضوع، الثمرة، الفضل، النسبة، الواضع، الاسم، الاستمداد، حكم الشارع، المسائل.",
    [("La définition",
      "Définition classique : le kalām est la science qui procure la capacité d'établir les croyances religieuses et d'en écarter les objections. La définition porte les deux faces de la discipline : établir (l'argument positif du credo) et repousser (la réfutation des doutes). Elle inscrit la théologie au service de la foi, non à sa place."),
     ("Les dix principes",
      "Le canevas standard que la tradition emploie pour situer une science (al-mabādiʾ al-ʿashara) : sa définition (ḥadd), son objet (mawḍūʿ), son fruit (thamara), son mérite (faḍl), sa position relative aux autres sciences, son fondateur (wāḍiʿ), son nom (ism), ses sources (istimdād), le verdict légal sur son étude (ḥukm al-shāriʿ) et ses questions (masāʾil). L'élève garde ce squelette ; l'année le remplit — les sources (leçons 4-5) et les questions (leçons 14-24) en seront les grandes étapes.")],
    ["Le kalām établit le credo et repousse les objections qui l'atteignent.",
     "Tout science se situe par dix principes : définition, objet, fruit, mérite, fondateur, nom, sources, verdict légal, questions.",
     "Les sources (leçons 4-5) et les questions doctrinales (leçons 14-24) structurent l'année."]))
L.append(lesson(4, "استمداد علم الكلام من القرآن والسنة",
    "Les sources de la théologie (kalām) : le Coran et la Sunna",
    "Elle montre que le kalām puise sa matière première dans la Révélation.",
    "الكتاب والسنة أصل علم الكلام الأول. فالقرآن نفسه توجد فيه أدلة التوحيد والرد على المكذبين، والسنة أسست للحوار بالحكمة. فالكلام ليس علما غريبا عن الوحي بل ناشئ منه ولا يخرج عنه.",
    [("Le Coran argumente déjà",
      "La première source du kalām est le Coran lui-même : le Livre contient les preuves du tawḥīd par l'ordre du créé, les réfutations des négateurs et l'injonction répétée à raisonner. La théologie n'est donc pas une philosophie étrangère plaquée sur la religion : elle naît du texte. Sa matière première est écrite avant d'être formelle."),
     ("La Sunna et le dialogue",
      "La Sunna fonde à son tour la pratique du dialogue : elle contient les réponses prophétiques aux interlocuteurs, avec la sagesse et la bonne exhortation. La doctrine de la leçon : la théologie ne fait que transposer les arguments révélés dans un langage formel — elle ne sort jamais du cercle de la Révélation qui l'a nourrie.")],
    ["Le Coran contient déjà les preuves du tawḥīd et les réfutations des négateurs.",
     "La Sunna fonde la pratique prophétique du dialogue argumenté.",
     "Le kalām naît de la Révélation et n'en sort pas : il en transpose les arguments en langage formel."]))
L.append(lesson(5, "استمداد علم الكلام من علم المنطق والقواعد العقلية",
    "Les sources de la théologie (kalām) : la logique et les règles rationnelles",
    "Elle établit comment la logique est devenue l'outil standard de la théologie.",
    "استمد الكلام من قواعد العقل والمنطق أدواتِه في عرض الأدلة والبراهين، كحد المحدود وقسم الأقسام وترتيب البرهان. ومن جيل الجويني سنة 478 صاحب المنطق هواية علم الكلام، حتى تحولت صناعة العلم.",
    [("De la suspicion à l'outil",
      "La deuxième source du kalām est la logique et les règles rationnelles. D'abord suspecte parce que d'importation grecque, la logique devient à partir d'al-Juwaynī (m. 478 H) puis d'al-Ghazālī l'outil standard des mutakallimūn : la définition, la division et le syllogisme s'habillent désormais en arabe doctrinal pour ordonner les preuves de l'existence de Dieu et de Ses attributs. La « fabrication » du savoir théologique change d'échelle."),
     ("La logique, balance et non contenu",
      "La doctrine de la leçon est équilibrée : la logique est une balance (mīzān) — elle ne produit pas le contenu de la foi, elle en garantit la forme argumentative. Définir, diviser, démontrer : trois gestes que l'élève retrouvera dans toute dissertation théologique scolaire. La source rationnelle sert le texte, elle ne le remplace pas.")],
    ["La logique, d'abord suspecte, devient l'outil standard des théologiens à partir d'al-Juwaynī et d'al-Ghazālī.",
     "Définition, division, syllogisme : le triple geste formel du kalām scolaire.",
     "La logique est une balance qui garantit la forme de l'argument, non le contenu de la foi."]))
L.append(lesson(6, "علم الكلام والمذاهب الكلامية",
    "La théologie (kalām) et les écoles théologiques",
    "Elle dresse le tableau des écoles que l'année va traverser.",
    "من مباحث علم الكلام عرض المذاهب الكلامية: أهل السنة من الأشاعرة والماتريدية، والمعتزلة بأصولهم الخمسة، والخوارج وفرقهم.",
    [("Le tableau des écoles",
      "La leçon classe le champ théologique : d'un côté les écoles sunnites — l'ašʿarisme, école la plus répandue en Orient comme en Occident musulman, et le maturīdisme en Transoxiane — fondées sur la conciliation du naql et de l'ʿaql ; de l'autre les écoles adverses — le muʿtazilisme avec ses cinq principes et la pensée ḫarijite avec ses courants. Le recensement des écoles (les maqālāt) d'ash-Shahrastānī et d'al-Baghdādī en conserve le tableau."),
     ("La trajectoire de l'année",
      "La leçon prépare le programme : l'école ašʿarite (leçons 7-11), l'école muʿtazilite (leçon 12), la pensée ḫarijite (leçon 14), puis les grandes questions doctrinales traitées du point de vue ašʿarite (leçons 15-24). Doctrine de lecture : une école n'est pas un dogme figé mais une lignée de figures, d'ouvrages et de méthodes — on la reconnaît à ses thèses caractéristiques.")],
    ["Deux grandes familles : les écoles sunnites (ašʿarisme, maturīdisme) et leurs adversaires (muʿtazilisme, ḫarijisme).",
     "Chaque école se reconnaît à ses thèses caractéristiques, pas à un dogme figé.",
     "L'année suit l'ordre : ašʿarisme (7-11), muʿtazilisme (12), ḫarijisme (14), grandes questions (15-24)."]))
L.append(lesson(7, "المذهب الأشعري وأصوله",
    "L'école ašʿarite et ses fondements",
    "Elle présente le fondateur de l'école et ses cinq principes.",
    "الأشعري أبو الحسن علي بن إسماعيل (ت 324 هـ) مولود بالبصرة. نشأ معتزليا على يد الجبائي، ثم رجع عن الاعتزال فألف الإبانة ومقالات الإسلاميين واللمع. أصول مذهبه: إثبات الصفات، والكسب، ورؤية الله، وزيادة الإيمان ونقصانه، والمنزلة بين المنزلتين.",
    [("Le fondateur",
      "Abū al-Ḥasan al-Ašʿarī (v. 873-935, Bassora) est élevé dans le muʿtazilisme sous l'imām al-Jubbāʾī, puis rompt publiquement vers 912-915 et fonde sa voie : l'adhésion au naql munie de l'arme rationnelle. Ses livres pivots : al-Ibāna (le testament de son retour à la voie des traditionnistes), les Maqālāt al-islāmiyyīn (le recensement des écoles) et al-Lumaʿ (le catéchisme doctrinal de l'école)."),
     ("Les fondements de l'école",
      "Les principes caractéristiques de la voie ašʿarite : l'affirmation réelle des attributs divins ; la théorie de l'acquisition (kasb) de l'acte humain ; la vision de Dieu dans l'au-delà ; la foi qui croît et décroît avec l'attestation et l'œuvre ; la position intermédiaire du grand pécheur (entre la foi et l'incrédulité, sans l'excommunication). La voie se définit comme médiane entre le littéralisme anthropomorphiste et l'interprétation radicale des muʿtazilites.")],
    ["Al-Ašʿarī quitte le muʿtazilisme et fonde une voie médiane armée par la raison.",
     "Trois livres pivots : al-Ibāna, les Maqālāt, al-Lumaʿ.",
     "Cinq thèses caractéristiques : attributs réels, kasb, vision de Dieu, foi croissante, position intermédiaire du grand pécheur."]))
L.append(lesson(8, "المذهب الأشعري ومدارسه في المشرق والمغرب",
    "L'école ašʿarite et ses courants en Orient et au Maghreb",
    "Elle trace la géographie de l'école jusqu'à son ancrage marocain.",
    "انتشر المذهب الأشعري في اتجاهين: مشرقي بنظامه العراقي والنيسابوري، ومغاربي بعد وصوله إلى المغرب عبر تلاميذ الجويني والقبائل المتصوفة. وأصبح في المغرب عقيدة رسمية متوارثة.",
    [("Le courant oriental",
      "L'ašʿarisme rayonne d'abord en Orient : Bagdad et Nishapur portent les disciples directs du fondateur, qui y forgent la méthode et les grands manuels. Le courant oriental est la matrice doctrinale : c'est de lui que partent les manuels qui circulent ensuite vers l'Occident musulman."),
     ("Le courant maghrébin et l'ancrage marocain",
      "L'école arrive au Maghreb plus tard, transmise aux savants almoravides puis mérinides par les grandes chaînes nishapuriennes, et s'installe durablement à Fès avec les générations de savants sunnites. Elle devient le credo officiel du monde sunnite maghrébin. Doctrine de la leçon : l'école n'a pas de centre unique — deux lignées parallèles se rejoignent sur la même liste de maîtres et la même doctrine, si bien que l'appartenance se mesure aux thèses, non à la géographie.")],
    ["Deux courants : oriental (Bagdad, Nishapur — la matrice) et maghrébin (transmission aux savants almoravides puis mérinides).",
     "L'ancrage final est marocain : l'école devient le credo du Maghreb sunnite, installée à Fès.",
     "L'appartenance à l'école se reconnaît aux thèses partagées, pas à un centre géographique unique."]))
L.append(lesson(9, "أعلام المذهب الأشعري في المشرق ومناهجهم",
    "Les figures de l'ašʿarisme en Orient et leurs méthodes",
    "Elle présente les trois grandes figures orientales de l'école.",
    "من أعلام المشرق: القاضي الباقلاني (ت 403 هـ) صاحب الإعجاز والإنساف، والجويني إمام الحرمين (ت 478 هـ) صاحب الإرشاد والعقيدة النظامية، والغزالي (ت 505 هـ) صاحب الاقتصاد والإحياء.",
    [("Trois étapes orientales",
      "Al-Qāḍī al-Bāqillānī (m. 403 H), premier théologien de stature après le fondateur, forge l'argumentaire de l'école (al-Insāf, at-Tamhīd). Imām al-Ḥaramayn al-Juwaynī (m. 478 H) la systématise dans al-Irshād et al-ʿAqīda an-Niẓāmiyya et forme la génération suivante. Al-Ghazālī (m. 505 H), avec al-Iqtiṣād fī al-iʿtiqād et le reste de son œuvre, rééquilibre doctrine et pratique et ramène le kalām vers la vérité du cœur."),
     ("Une méthode commune",
      "Les trois figures partagent la méthode : dialectique ordonnée, usage assumé de la logique, recours mesuré au taʾwīl quand le texte le requiert. La leçon enseigne ainsi à lire chaque théologien à sa place dans la chaîne : fondateur de l'argumentaire, systématicien, équilibriste. L'élève associe à chaque nom son livre pivot et sa contribution distincte.")],
    ["Al-Bāqillānī forge l'argumentaire, al-Juwaynī systématise, al-Ghazālī rééquilibre doctrine et spiritualité.",
     "Al-Irshād et al-Iqtiṣād sont les manuels pivots de la systématisation.",
     "Méthode commune : dialectique ordonnée, logique assumée, taʾwīl mesuré."]))
L.append(lesson(10, "أعلام المذهب الأشعري في الغرب الإسلامي ومناهجهم",
    "Les figures de l'ašʿarisme en Occident musulman et leurs méthodes",
    "Elle présente les figures occidentales de l'école et leur lien avec le mālikisme.",
    "من أعلام الغرب: ابن تومرت (ت 524 هـ) مؤسس دولة الموحدين صاحب المرشدة، والقاضي عياض (ت 544 هـ) صاحب الشفا، والقاضي أبو بكر ابن العربي (ت 543 هـ) صاحب الأواسم.",
    [("Les porte-drapeaux de l'Occident",
      "La voie arrive en Occident par al-Andalus et Fès. Ses porte-drapeaux : Ibn Tūmart (m. 524 H), le mahdī des Almohades, auteur d'al-Murshida et de petits textes dogmatiques célèbres, qui fait du credo ašʿarite le programme de son État ; le Qāḍī ʿIyāḍ (m. 544 H), auteur d'ash-Shifāʾ sur les droits du Prophète et grand défenseur de l'ʿaqīda sunnite ; le Qāḍī Abū Bakr ibn al-ʿArabī (m. 543 H), dont al-ʿAwāṣim est la critique rigoureuse des innovations à la lumière sunnite."),
     ("Doctrine et fiqh mālikite",
      "La méthode propre de l'Occident : un accouplement étroit de la doctrine ašʿarite et du fiqh mālikite. La leçon en tire la doctrine de lecture : le kalām au Maghreb n'est pas un exercice académique — c'est la ligne de défense de la communauté sunnite, portée par les juristes autant que par les théologiens. L'élève associe chaque figure occidentale à son œuvre pivot et à son rôle (programme d'État, défense du Prophète, critique des innovations).")],
    ["Trois figures : Ibn Tūmart (programme d'État), le Qāḍī ʿIyāḍ (ash-Shifāʾ), Ibn al-ʿArabī (al-ʿAwāṣim).",
     "La méthode occidentale marie le credo ašʿarite au fiqh mālikite.",
     "Au Maghreb, le kalām est la ligne de défense communautaire, non un exercice académique."]))
L.append(lesson(11, "الانتصار للمذهب الأشعري في كتب أشاعرة المشرق والمغرب",
    "La défense de l'école ašʿarite dans les ouvrages des ašʿarites d'Orient et d'Occident",
    "Elle dresse la bibliothèque de la défense de l'école.",
    "إن أدب الانتصار كما نشاهد في المواقف للإيجي في المشرق، والرسالة السنوسية وشرح أم البراهين في المغرب.",
    [("La bibliothèque de la défense en Orient",
      "L'ašʿarisme se juge et se déploie dans ses livres. En Orient : al-Mawāqif d'al-Ījī et sa chaîne de commentaires (dont celui d'ash-Sharīf al-Jurjānī) — le mīzān par excellence du kalām tardif, où chaque thèse est pesée, défendue et opposée à l'adversaire. La leçon y fait entrer l'élève comme dans un tribunal doctrinal."),
     ("La bibliothèque de la défense en Occident",
      "En Occident : la ʿAqīda as-Sanūsiyya d'Ibn Yūsuf as-Sanūsī (m. 895 H) et son livret Umm al-Barāhīn — « la Mère des preuves » — étudiés et commentés jusqu'à nos jours dans le réseau des écoles du Maghreb, ainsi que les Ḥawāshī sur le Jawhar at-Tawḥīd d'al-Laqānī. Doctrine de la leçon : la défense de l'école se fait texte par texte ; chaque ouvrage cité est à la fois une preuve et un manuel, et c'est par eux que la voie s'est transmise vivante.")],
    ["En Orient : al-Mawāqif d'al-Ījī et ses commentaires, balance du kalām tardif.",
     "En Occident : la Sanūsiyya et Umm al-Barāhīn, plus les commentaires du Jawharat at-tawḥīd.",
     "La défense de l'école se fait livre par livre : chaque texte cité est preuve et manuel à la fois."]))
L.append(lesson(12, "المذهب الاعتزالي وأصوله",
    "L'école muʿtazilite et ses fondements",
    "Elle présente l'école adverse principale et ses cinq principes.",
    "المعتزلة أصحاب واصل بن عطاء (ت 131 هـ) وعمرو بن عبيد، عند الحسن البصري. أصولهم الخمسة: التوحيد، والعدل، والمنزلة بين المنزلتين، والوعد والوعيد، والأمر بالمعروف والنهي عن المنكر.",
    [("Naissance de l'école",
      "L'école muʿtazilite naît à Bassora au IIe siècle de l'Hégire : le geste de Wāṣil ibn ʿAṭāʾ (m. 131 H), qui se sépara du cercle de son maître al-Ḥasan al-Baṣrī — d'où le nom d'« école de la séparation » (muʿtazila). ʿAmr ibn ʿUbayd en est l'autre figure fondatrice. L'école devient au IIIe siècle la théologie officielle de Bagdad sous al-Maʾmūn, avant son recul."),
     ("Les cinq principes",
      "Ses cinq principes canoniques (al-uṣūl al-khamsa) : le tawḥīd absolu (négation des attributs distincts de l'essence) ; la justice divine (al-ʿadl : Dieu ne crée pas les actes des hommes et ne fait pas le mal) ; la position intermédiaire du grand pécheur (ni croyant ni incrédule) ; la promesse et la menace (la sanction promet obligatoirement) ; l'ordre du bien et l'interdiction du mal (par la force s'il le faut). Doctrine de lecture : la théologie sunnite se comprend en tension vivante avec cette école — les Maqālāt d'al-Ašʿarī lui consacrent leur premier livre.")],
    ["L'école naît de la séparation de Wāṣil ibn ʿAṭāʾ d'avec le cercle d'al-Ḥasan al-Baṣrī (m. 131 H).",
     "Cinq principes : tawḥīd, ʿadl, manzila bayna l-manzilatayn, promesse et menace, ordre du bien.",
     "Le sunnisme se définit en tension avec cette école : c'est l'adversaire doctrinal majeur."]))

pose_lessons("fikr-islami-tanawi-1", L)
