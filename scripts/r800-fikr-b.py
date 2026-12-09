#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R800 — data poses fikr-islami-tanawi-1 L13-L26 (docIds 431-444) + clôture 445/446, nettoyées IA-4."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r800_pose_lib import pose_lessons, fikr_html, NOTE_FIKR


def lesson(num, titleAr, titleFr, sujet, arabe, secs, retenir):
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
L.append(lesson(13, "أنشطة الدعم والتثبيت",
    "Activités de soutien et de consolidation",
    "Séance de révision qui consolide la première moitié du programme.",
    "أنشطة تستثمر ما سبق من دروس الوسط الأول: تأطير الفكر الإسلامي، النقل والعقل، التعريف والمبادئ، الاستمداد، المذاهب الكلامية.",
    [("Une séance de révision, pas de matière nouvelle",
      "Cette séance récapitule la première moitié du parcours : le cadrage général de la pensée islamique, le rapport naql-ʿaql, la définition du kalām et ses dix principes, ses deux sources (Révélation, logique) et le tableau des écoles. Le travail se fait par exercices : identification de l'école à partir de ses thèses, classement des positions, reformulation des définitions."),
     ("Réserve de consignation",
      "Le détail des exercices de la séance appartient au fascicule officiel, indisponible au moment de la consignation : la leçon est posée avec son cadre et son objet, à compléter si les supports du ministère redeviennent accessibles.")],
    ["La séance consolide leçons 1-12 sans matière nouvelle.",
     "Exercices-types : identifier une école à partir de ses thèses, classer des positions.",
     "Le détail des exercices reste une réserve : fascicule officiel indisponible."]))
L.append(lesson(14, "أصول فكر الخوارج",
    "Les fondements de la pensée ḫarijite",
    "Elle présente la troisième école du tableau : origine, doctrine, branches.",
    "الخوارج أول الفرق في الإسلام نشأةً؛ أصول فكرهم: تكفير مرتكب الكبيرة، ولا عرضية أبدا. أصلهم عند حروراء، ثم انقسموا: أزارقة، نجدات، صفرية، إباضية.",
    [("Origine et doctrine",
      "Les Khawārij sont les premiers schismatiques de l'islam : déclenchés par l'arbitrage de Ṣiffīn (37 H) et la sécession de Ḥarūrāʾ, avec la formule « pas de jugement sauf à Dieu ». Leurs fondements doctrinaux : l'excommunication du grand pécheur (takfīr), la licitude de la révolte contre l'imām jugé injuste, la suppression de toute intercession pour les pécheurs. Ils font du grand péché une cause de sortie de l'islam — l'inverse exact de la position ašʿarite (leçon 22)."),
     ("Les branches",
      "Le recensement conservé par al-Baghdādī distingue les branches principales : les Azāriqa (les plus durs — ils déclarent incrédules tous les autres musulmans), les Najdiyya, les Ṣufriyya et les Ibāḍiyya (les plus modérés, survivants notamment à Oman). Intérêt pédagogique de la leçon : les Khawārij sont le premier laboratoire de la division doctrinale du premier siècle, le contre-modèle devant lequel le kalām sunnite s'est construit.")],
    ["Origine : l'arbitrage de Ṣiffīn (37 H) et la sécession de Ḥarūrāʾ.",
     "Trois thèses : takfīr du grand pécheur, révolte licite contre l'imām injuste, pas d'intercession.",
     "Branches : Azāriqa, Najdiyya, Ṣufriyya, Ibāḍiyya — du plus dur au plus modéré."]))
L.append(lesson(15, "موضوعات المذهب الأشعري وقضاياه",
    "Les thèmes et les questions de l'école ašʿarite",
    "Elle donne la clé architecturale de la seconde moitié du manuel.",
    "موضوعات مذهب الأشاعرة نوعان: تجريدية يعني مقدمات، وعقدية تتعلق بالله وصفاته وأفعاله ورسوله وما بعد الموت. هذا التقسيم هو هيكل المواقف.",
    [("Deux familles de questions",
      "Le programme doctrinal de l'école se partage en deux familles. La première, dite tajrīdiyya (« abstraites »), forme les prémisses rationnelles : essence, attributs, possible et nécessaire — c'est la logique théologique, l'outillage. La seconde, dite ʿaqdiyya (« de croyance »), porte directement sur Dieu : Ses attributs (leçon 16), la théorie du taʿalluq (17), les états (18), Sa parole (19), Sa vision (20), puis le Prophète, l'au-delà et l'imamat (leçons 21-24)."),
     ("Le modèle des manuels",
      "Ce partage est copié sur la structure canonique des grands manuels — al-Irshād d'al-Juwaynī puis al-Mawāqif d'al-Ījī. La leçon sert donc de carte : chaque leçon suivante se repère dans l'une des deux familles, et l'élève sait toujours si le débat est un préalable rationnel ou une question de croyance. C'est la clé de lecture de toute la seconde moitié du livre.")],
    ["Deux familles : tajrīdiyya (prémisses rationnelles) et ʿaqdiyya (questions de croyance).",
     "La ʿaqdiyya déroule : attributs, taʿalluq, ḥāl, parole, vision, prophète, au-delà, imamat.",
     "Le partage copie al-Irshād puis al-Mawāqif : c'est la carte de la seconde moitié du manuel."]))
L.append(lesson(16, "مذهب الأشاعرة في الصفات",
    "La doctrine ašʿarite des attributs divins",
    "Elle expose la doctrine des sept attributs de sens et ses deux principes.",
    "الأشاعرة تثبت لله سبع صفات معاني: القدرة، الإرادة، العلم، الحياة، السمع، البصر، الكلام. ويضيف بعضهم البقاء. وتثبت أيضا التنزيه عن الحلول والاتحاد والجهة والمكان.",
    [("Les sept attributs de sens",
      "La doctrine ašʿarite affirme sept attributs de sens (ṣifāt al-maʿānī) : la puissance, la volonté, la science, la vie, l'ouïe, la vue et la parole ; certains maîtres y ajoutent la permanence (baqāʾ) comme huitième. Ces attributs sont réels et distincts de l'essence sans lui être autre : le principe de la différenciation sans altérité absolue — ni la dissolution muʿtazilite des attributs dans l'essence, ni la réplication des littéralistes."),
     ("La transcendance",
      "Les attributs s'affirment avec la négation de toute forme indue (tanzīh) : ni incarnation, ni union, ni direction, ni lieu. La leçon oppose la position ašʿarite aux muʿtazilites (attributs réduits à l'essence) et au littéralisme anthropomorphiste (attributs pris corporellement). Doctrine de lecture : affirmer et transcender ensemble — c'est l'équilibre même de la voie.")],
    ["Sept attributs de sens affirmés réels : puissance, volonté, science, vie, ouïe, vue, parole (baqāʾ parfois ajouté).",
     "Deux principes : attributs distincts de l'essence sans lui être autre ; tanzīh absolu.",
     "L'école s'oppose aux muʿtazilites (réduction à l'essence) et aux anthropomorphistes."]))
L.append(lesson(17, "نظرية التعلق عند الأشاعرة",
    "La théorie de l'implication (taʿalluq) selon les ašʿarites",
    "Elle expose comment les attributs agissent sans se multiplier.",
    "التعلق: تعلق الصفة بموضوعها من غير أن تكون هي عين الحقيقة الثابتة على الحقيقة. ظهرت هذه النظرية ضد نظرية التأثير عند المعتزلة. وتعتبر من دقائق المتكلمين.",
    [("Le problème et la solution",
      "Comment les attributs agissent-ils sans provoquer leur multiplication sur l'essence divine ? La théorie du taʿalluq (l'« implication » ou l'« attachement ») répond : un attribut a une portée sur les objets — la science s'attache à tout le connaissable, la puissance et la volonté s'attachent à l'acte — sans se diviser ni se répliquer. L'attribut reste un ; ce qui se diversifie, c'est son implication sur ses objets."),
     ("Une dispute intra-école",
      "Née contre les muʿtazilites et leur idée d'un effet direct de l'essence, la théorie classe les implications en éternelles et survenantes. Elle divise aussi l'école elle-même : une partie des ašʿarites l'accueille avec des réserves, et les tardifs la discutent longuement dans les commentaires d'al-Mawāqif. Doctrine de lecture : un sommet du kalām tardif — abstrait, mais indispensable pour lire Sharḥ al-Mawāqif et ce qui le suit.")],
    ["Le taʿalluq : la portée de l'attribut sur ses objets, sans division ni réplication de l'attribut.",
     "Implications éternelles et survenantes ; née contre le muʿtazilisme.",
     "Théorie disputée à l'intérieur même de l'école — clé des commentaires tardifs."]))
L.append(lesson(18, "نظرية الحال عند الأشاعرة",
    "La théorie de l'état modal (ḥāl) selon les ašʿarites",
    "Elle expose la théorie des « états » et ses limites.",
    "الحال صفة تدل على المعنى في موضوعه بلا لفظ منها هو هو/لا هو هو، وهي صورة بين العدم والوجود، أمثال العلم في العلم. وأبو هاشم الجبائي أول من وصفها، وبعض الأشاعرة قبلوها.",
    [("La théorie des états",
      "La théorie des « états » (aḥwāl, singulier ḥāl), conçue par Abū Hāshim al-Jubbāʾī (le fils du maître d'al-Ašʿarī) et accueillie par certains ašʿarites : un état est une qualification réelle du sujet qui n'est ni l'essence, ni un attribut distinct, ni l'absence pure — une qualification « intermédiaire » entre l'existence et le néant, comme l'« être savant » par rapport au savant. La théorie veut sauver l'attribution sans répliquer les entités."),
     ("Mesure et réserve",
      "L'école traditionnelle l'accueille de façon mesurée : al-Ījī et les tardifs la reconsidèrent, et la leçon signale donc une dispute intra-école. Doctrine de lecture : théorie obstinément compliquée — le manuel la cible par l'expédient de l'exemple (la science, l'« être savant ») plutôt que par la démonstration ; l'élève doit en retenir la fonction (sauver l'attribution) plus que l'ingénierie conceptuelle.")],
    ["Le ḥāl : qualification intermédiaire entre essence, attribut distinct et absence (conçue par Abū Hāshim al-Jubbāʾī).",
     "Fonction : sauver l'attribution sans répliquer les entités.",
     "Accueillie avec mesure — dispute intra-école documentée par al-Ījī et les tardifs."]))
L.append(lesson(19, "كلام الله عند الأشاعرة",
    "La parole de Dieu selon les ašʿarites",
    "Elle expose la doctrine de la parole éternelle et du Coran récité.",
    "كلام الله عند الأشاعرة صفة قديمة معنوية، ليست عبارة عن حروف ولا أصوات: هي المعنى القائم بالذات. والقرآن عبارة عن كلام الله المنزل بلفظ الغارم.",
    [("La parole de l'essence",
      "La parole de Dieu selon les ašʿarites est un attribut éternel et unique, dit « parole du soi » (kalām nafsī) : distincte des lettres et des sons, non successive, non divisible. Ce que l'on entend et écrit n'est pas la parole elle-même mais son expression. La doctrine protège l'éternité de l'attribut tout en rendant compte du texte révélé dans le temps."),
     ("Le Coran récité et la polémique",
      "Le Coran lu et récité est l'« expression » (ʿibāra) par laquelle la parole éternelle se reflète dans les langues humaines. Conséquence polémique : pour l'école, la parole éternelle n'est pas créée — contre le muʿtazilisme, qui déclare créé le Coran considéré comme suite de lettres et de sons ; les lettres et les sons, eux, sont créés comme accidents des organes et des instruments. Doctrine du manuel : harmonie entre l'éternité de la parole et la contingence de sa textualisation.")],
    ["La parole éternelle (kalām nafsī) : attribut non composé de lettres ni de sons.",
     "Le Coran récité est l'expression de cette parole ; lettres et sons sont créés.",
     "Contre le muʿtazilisme : l'attribut n'est pas créé — seule sa textualisation l'est."]))
L.append(lesson(20, "مسألة رؤية الله عند الأشاعرة",
    "La vision de Dieu (ruʾyat Allāh) selon les ašʿarites",
    "Elle expose la doctrine de la vision dans l'au-delà.",
    "رؤية الله جائزة في ذاتها وفي العقل، وواقعة في الآخرة للمؤمنين بلا كيف ولا جهة ولا تخيل، ومستحيلة في الدنيا.",
    [("Possible, et réalisée dans l'au-delà",
      "La vision de Dieu est réellement possible : la raison n'interdit pas de voir Dieu si Dieu daigne se faire voir — la réfutation de l'objection muʿtazilite (« l'immortel ne peut être vu ») fait partie de l'argumentaire classique de l'école. Elle se produira le jour du Jugement, réservée aux croyants, sans modalité (bilā kayf), sans direction, sans image ni distance : la vue perçoit sans localiser."),
     ("Impossible en ce bas-monde",
      "L'autre face de la doctrine : la vision est impossible en ce monde d'ici-bas — position commune à l'école contre les excès de certains groupes. Doctrine de lecture : un privilège eschatologique, jamais une description anthropomorphe. La leçon associe à la doctrine ses preuves scripturaires et sa logique : possible par la toute-puissance, réalisée dans l'au-delà, refusée dans la demeure basse.")],
    ["La vision de Dieu est possible et réalisée dans l'au-delà, réservée aux croyants.",
     "Sans modalité, direction, image ni distance : la vue perçoit sans localiser.",
     "Impossible en ce bas-monde — contre le muʿtazilisme qui la nie tout entière."]))
L.append(lesson(21, "زيادة الإيمان ونقصانه",
    "L'accroissement et la diminution de la foi",
    "Elle traite la nature de la foi et sa variation selon les écoles.",
    "الإيمان عند أهل السنة: تصديق بالقلب، وقول باللسان، وعمل بالجوارح — يزيد بالطاعة وينقص بالمعصية. وقد خالف أبو حنيفة في جعل العمل خارجا من معنى الإيمان.",
    [("La foi qui croît et décroît",
      "Doctrine sunnite classique, dans la formulation des ashāb al-ḥadīth que la leçon retient : la foi est attestation du cœur (taṣdīq), confession de la langue et œuvre des membres — elle croît par l'obéissance et décroît par la désobéissance. La question opposait déjà les écoles : le ḫarijite exclut de la foi le pécheur grave ; le muʿtazilite le met au statut intermédiaire ; les sunnites le gardent dans le cercle de la foi tant qu'il n'a pas renié."),
     ("La nuance ḥanafite",
      "Nuance canonique : l'imām Abū Ḥanīfa réservait la foi à la seule attestation-confession, plaçant l'œuvre hors de la définition de la foi (sans en nier le devoir). La fin de la leçon rappelle cette divergence de définition sans en tirer de rupture : la discussion est d'école, non de religion. L'élève retient la triple formule sunnite et les trois positions sur le pécheur grave.")],
    ["La foi sunnite : attestation du cœur, confession de la langue, œuvre des membres — croît et décroît.",
     "Trois positions sur le grand pécheur : sortie (ḫarijites), intermédiaire (muʿtazilites), persistance avec foi diminuée (sunnites).",
     "Abū Ḥanīfa : la foi = attestation-confession, l'œuvre hors définition — divergence de définition sans rupture."]))
L.append(lesson(22, "موقف الأشاعرة من مسألة التكفير",
    "La position ašʿarite sur l'excommunication (takfīr)",
    "Elle fixe la doctrine de l'école sur le sort du grand pécheur.",
    "الأشاعرة لا يكفّرون صاحب الكبيرة بل هو مؤمن عاص، عرضة لمغفرة الله أو لعقوبته. وأعمال الجوارح عندهم من تمام الإيمان.",
    [("Le croyant pécheur",
      "Position ašʿarite : on ne déclare pas incrédule le musulman qui commet le grand péché ; il reste « croyant pécheur » (muʾmin ʿāṣī), exposé au pardon divin ou à la sanction, et promis à la sortie finale du feu s'il est puni. Le grand péché ne fait pas sortir de l'islam — doctrine qui s'oppose au ḫarijisme (excommunication immédiate) et au muʿtazilisme (statut intermédiaire hors de la foi)."),
     ("Le versant pratique",
      "La leçon tire les conséquences pratiques : la sauvegarde du sang musulman (on ne déclare pas incrédule à la légère), la retenue dans les verdicts, le jugement laissé à Dieu seul. Avec la leçon 21, elle forme le couple foi-takfīr du credo ašʿarite : la foi varie, l'excommunication exige une cause majeure — l'élève distingue péché, innovation et incrédulité.")],
    ["Le grand pécheur reste croyant : exposé au pardon ou à la sanction, promis à la sortie du feu.",
     "Contre le ḫarijisme (takfīr immédiat) et le muʿtazilisme (statut hors de la foi).",
     "Conséquences : sauvegarde du sang, retenue dans les verdicts, jugement à Dieu seul."]))
L.append(lesson(23, "القضاء والقدر عند المذاهب الكلامية",
    "Le décret et la prédestination (qaḍāʾ et qadar) dans les écoles théologiques",
    "Elle traite la création des actes humains et la théorie de l'acquisition.",
    "القضاء والقدر عند الأشاعرة: الله خالق الأفعال كلها، والعبد مكتسب لها بقدرته الحادثة؛ فلا جبر ولا تفويض. والأفعال ترجع لمشيئة الله.",
    [("La position médiane",
      "Le décret (qaḍāʾ) et la mesure (qadar) selon l'école : Dieu est le seul Créateur de tous les actes, les siens et ceux des serviteurs. Les hommes « acquièrent » (kasb) leurs actes par la puissance temporelle qui les accompagne — la théorie du kasb, fondement de la voie depuis al-Ašʿarī. Elle évite les deux excès : pas de déterminisme absolu à la manière des Jabriyya (l'homme marionnette), pas de création autonome à la manière des Qadariyya et des muʿtazilites (l'homme créateur de ses actes)."),
     ("La responsabilité",
      "La volonté divine reste la portée de tout acte ; le serviteur est jugé sur la direction de son acquisition — mérite ou démérite lui reviennent, la création reste à Dieu. Doctrine du manuel : les œuvres sont attribuées à la fois à Dieu en création et à l'homme en acquisition — c'est le « bon usage » de la théorie, que les leçons 16-17 (attributs, implication) ont déjà outillé. La leçon compare enfin les positions des écoles sur le même dossier.")],
    ["Dieu crée tous les actes ; l'homme acquiert le sien par sa puissance temporelle (kasb).",
     "Deux excès évités : jabr (déterminisme) et tafwīḍ (délégation-créeation autonome).",
     "Mérite et démérite reviennent à l'homme, la création reste à Dieu."]))
L.append(lesson(24, "مسألة الإمامة",
    "La question de l'imamat",
    "Elle traite le statut de l'imamat dans le credo sunnite.",
    "الإمامة عند أهل السنة قيادة شرعية في أمور الدين والدنيا، ليست من أصول العقيدة التي يجب الاعتقاد بها كالنبوة؛ بل يجب على الأمة إقامتها ووجودها.",
    [("Une fonction, non un article de foi",
      "Position sunnite : l'imamat est une fonction légale d'intérêt public — gouverner les affaires de religion et de vie commune — et non un dogme du credo, à l'inverse de la théologie šiʿite chez qui l'imamat est un principe de la foi. Nature : il est obligatoire pour la communauté d'élire l'imām et de faire exister l'institution, mais la méconnaissance de l'imamat ne fait pas sortir de la foi."),
     ("Nécessité et mesure",
      "Doctrine du manuel : l'imamat est à la religion ce que le pouvoir est à la cité — nécessaire, mais administratif ; la foi demeure un lien direct entre l'homme et Dieu. La leçon situe le débat dans la famille ʿaqdiyya du programme (leçon 15) comme question d'ordre communautaire, et rappelle les conditions classiques de l'imām sans en dérouler la polémique šiʿite.")],
    ["L'imamat : fonction légale d'intérêt public, obligatoire pour la communauté, non article du credo.",
     "Contre la théologie šiʿite qui en fait un principe de foi.",
     "L'imamat est à la religion ce que le pouvoir est à la cité : nécessaire, administratif."]))
L.append(lesson(25, "اعتماد المغاربة العقيدة الأشعرية ثابتا من الثوابت الدينية",
    "Le credo ašʿarite, constante religieuse des Marocains",
    "Elle clôt le manuel sur l'enracinement historique de l'école au Maroc.",
    "العقيدة الأشعرية عند المغاربة عقيدة راسخة من ثوابت الدين، حافظوها عبر مجالسات العلم ومنظومة الجوهر والسنوسية. ومن أسباب الثبات: التعالق بالدليل والتربية.",
    [("Un enracinement historique",
      "Le point culminant du manuel : l'ašʿarisme comme constante religieuse marocaine. Les rivaux doctrinaux y ont rarement survécu : l'éducation familiale, la mosquée et l'école coranique ont transmis la ʿaqīda par les petits credos versifiés — al-Jawharat at-tawḥīd d'al-Laqānī, la Sanūsiyya — si bien que la croyance est devenue une habitude stabilisée plutôt qu'un choix théorique. C'est la réussite de la transmission."),
     ("La cause de la stabilité",
      "La cause de la stabilité : l'alliance de la démonstration (le kalām et ses preuves) et de la formation (tarbiyya) — la doctrine transmise par la mémoire coranique autant que par l'argument. Doctrine de lecture de la leçon : la survie de l'école au Maroc est un cas de réussite civilisationnelle ; le manuel invite aussi à mesurer la distance entre le credo reçu par habitude et la compréhension doctrinale pleine — d'où le retour nécessaire aux preuves et aux manuels des leçons 9-11.")],
    ["L'ašʿarisme marocain : constante transmise par la famille, la mosquée et l'école coranique.",
     "Vecteurs : les petits credos versifiés (Jawharat at-tawḥīd, Sanūsiyya) mémorisés.",
     "Cause de la stabilité : alliance de la démonstration et de la formation (tarbiyya)."]))
L.append(lesson(26, "أنشطة الدعم والتثبيت",
    "Activités de soutien et de consolidation",
    "Séance de révision finale qui consolide la seconde moitié du programme.",
    "أنشطة لاستثمار المسائل الكلامية التي درست في النصف الثاني: مذهب الصفات، التعلق، الحال، الكلام، الرؤيا، الإيمان، التكفير، القضاء والقدر، الإمامة.",
    [("Une séance de révision, pas de matière nouvelle",
      "Séance d'activités finale du manuel : elle transforme le programme doctrinal de la seconde moitié — attributs (16), implication (17), états (18), parole (19), vision (20), foi (21), takfīr (22), décret et acquisition (23), imamat (24), constante marocaine (25) — en exercices d'application : identification des thèses propres à chaque école, rédaction d'arguments, classement des positions."),
     ("Réserve de consignation",
      "Comme pour la première séance d'activités (leçon 13), le détail des exercices appartient au fascicule officiel, indisponible au moment de la consignation : la leçon est posée avec son cadre et son objet, à compléter si les supports redeviennent accessibles.")],
    ["La séance consolide les leçons 15-25 sans matière nouvelle.",
     "Exercices-types : thèses propres à chaque école, rédaction d'arguments, classement.",
     "Le détail des exercices reste une réserve : fascicule officiel indisponible."]))

# Clôture : 445 مصادر et 446 فهرس — entrées sans doctrine, posées avec réserves honnêtes
L.append({"docId": "pdf-mut23h2y-445",
          "html": "<h1>المصادر والمراجع</h1>\n<p>" + "[نص مؤقت — يُستبدل بقائمة المصادر من الكتاب الرسمي عند عودة المصادر — A REMPLACER]</p>\n<p>هذا المكان مخصص لمصادر الكتاب ومراجعه.</p>",
          "htmlFr": "<h1>Sources et références</h1>\n<p>Entrée de clôture du manuel : la liste des sources et références. Le texte officiel du manuel étant indisponible (portail habous hors service), cette liste n'a pas pu être recopiée : réserve de consignation, à remplir dès le retour des supports officiels. Les sources doctrinales effectivement mobilisées par le programme sont documentées leçon par leçon : al-Lumaʿ et les Maqālāt d'al-Ašʿarī, al-Irshād d'al-Juwaynī, al-Mawāqif d'al-Ījī, al-Milal wa-n-niḥal d'ash-Shahrastānī, al-Farq bayn al-firaq d'al-Baghdādī, la Sanūsiyya et Umm al-Barāhīn, le Jawharat at-tawḥīd et ses commentaires.</p>\n<h2>Ce qu'il faut retenir</h2>\n<ol><li>L'entrée reste une réserve : la liste officielle est à recopier du fascicule.</li><li>Les sources doctrinales mobilisées par le programme sont citées leçon par leçon.</li></ol>"})
L.append({"docId": "pdf-mut23h2y-446",
          "html": "<h1>هذا الفهرس</h1>\n<p>" + "[نص مؤقت — يُستبدل بفهرس الكتاب الرسمي عند عودة المصادر — A REMPLACER]</p>\n<p>فهرس موضوعات الكتاب وفق تسلسل دروسه من الدرس الأول إلى الدرس السادس والعشرين.</p>",
          "htmlFr": "<h1>Le présent index</h1>\n<p>Entrée de clôture du manuel : l'index des sujets, qui suit l'ordre des leçons de la première (le cadrage et les sources du kalām) à la vingt-sixième (la séance de consolidation finale). Le programme se repère par les titres des leçons du livre : pensée islamique et kalām (1-6), école ašʿarite (7-11), muʿtazilisme et ḫarijisme (12, 14), grandes questions doctrinales (15-24), constante marocaine et consolidations (25, 13, 26).</p>\n<h2>Ce qu'il faut retenir</h2>\n<ol><li>L'index suit l'ordre des 26 leçons du manuel.</li><li>La matière détaillée de chaque entrée est portée par la leçon correspondante.</li></ol>"})

pose_lessons("fikr-islami-tanawi-1", L)
