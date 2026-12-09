#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R802 — fikr-islami-tanawi-2, poses E : leçons rédigées IA-1 (155-160 : Ibn Ḫaldūn, activités,
théorie de la connaissance ×2, attributs divins ×2)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "fikr-islami-tanawi-2"
L = []

L.append(lesson(BOOK, "pdf-mut23h2r-155",
    "Elle présente ʿAbd ar-Raḥmān Ibn Ḫaldūn et son apport nouveau : la science de la civilisation.",
    "Leçon 14",
    "عبد الرحمن بن خلدون (ت 808هـ):\n" + bq([
        "ولد بتونس، وله: المقدمة وكتاب العبر. ابتكر علم العمران البشري والاجتماع الإنساني، وراجع آراء المتأخرين من الفلاسفة في قضايا العقل، فجعل التحسس والتجربة دالة على الموضوعات العمرانية، وأضرب مثالاً على الجدل بحدوث العالم بما يجري في العمران والمدن."]),
    [("La figure et les contributions",
      "ʿAbd ar-Raḥmān Ibn Ḫaldūn (m. 808 H / 1406), Tunis : l'auteur de la Muqaddima et du Livre des exemples (Kitāb al-ʿibar). Contribution majeure : il invente la science de la civilisation humaine (ʿilm al-ʿumrān al-basharī) et de la société humaine — une discipline nouvelle qui n'existait pas dans la liste des sciences héritées."),
     ("La doctrine clé",
      "Ibn Ḫaldūn passe en revue les doctrines des philosophes tardifs sur les questions de l'intelligence — et les ramène à la vérification sensible et expérimentale pour les objets de la civilisation : la solidarité (ʿaṣabiyya), la ville et la vie sédentaire, l'État et sa durée. Doctrine de lecture : la critique khaldounienne ferme le cycle du programme — après la métaphysique du Nécessaire, la science du social ; l'apport islamique à la pensée humaine y gagne une discipline nouvelle.")],
    ["Ibn Ḫaldūn (m. 1406) : Muqaddima et Kitāb al-ʿibar — inventeur de la science de la civilisation.",
     "La vérification sensible et expérimentale commande les objets de la civilisation (ʿaṣabiyya, État, ville).",
     "Sa critique clôt le cycle : après la métaphysique, la science du social."]))
L.append(lesson(BOOK, "pdf-mut23h2r-156",
    "Séance d'activités de consolidation des leçons 1 à 14 (le champ, les écoles, les figures).",
    "Leçon 15",
    "أنشطة تدعم وتثبت دروس الوحدتين الأوليين:\n" + bq([
        "- تعريف الفلسفة الإسلامية وذكر خصائصها مع التمثيل.",
        "- بيان أصولها ومصادرها، وإبراز أسباب نشأتها في العصر العباسي.",
        "- ترتيب المدارس الفكرية (المعتزلة، الأشعرية، المتفلسفة، الإشراقية) وبطن دعوة كل مدرسة.",
        "- عرض الأعلام الستة (الكندي، الفارابي، ابن سينا، الغزالي، ابن رشد، ابن خلدون) بآرائهم وكتبهم، وبناء الجدول المقارن بين الغزالي وابن رشد في قضية الحكمة والشريعة."]),
    [("La place de la séance",
      "Cette séance consolide les deux premières unités du livre : la définition du champ (notion, fondements, naissance, écoles, originalité) et les six figures du programme. Le travail porte sur la restitution organisée — définitions avec exemples, causes de la naissance, rang des écoles — et sur la comparaison des positions."),
     ("Exemples d'activités proposées",
      "Quatre familles d'exercices : définir la philosophie islamique et citer ses caractéristiques avec exemples ; exposer les sources et les causes de la naissance à l'âge abbasside ; classer les écoles (muʿtazila, ašʿarisme, péripatéticiens, illumination) avec la thèse de chacune ; présenter les six figures avec leurs doctrines et leurs œuvres, et construire le tableau comparatif al-Ġazālī/Ibn Rušd sur la question de la sagesse et de la Loi. Les énoncés exacts du fascicule officiel restent indisponibles — la séance est composée de travail.")],
    ["La séance consolide les deux premières unités : champ et figures.",
     "Restitution organisée : définitions, causes, rang des écoles.",
     "Tableau comparatif al-Ġazālī/Ibn Rušd : l'exercice central du semestre."],
    "les exercices exacts du fascicule habous sont indisponibles (portail hors service) — la séance est composée à partir des chapitres du cours, à remplacer par les énoncés officiels."))
L.append(lesson(BOOK, "pdf-mut23h2r-157",
    "Elle définit la théorie de la connaissance dans la philosophie islamique : notion et objet.",
    "Leçon 16",
    "نظرية المعرفة في الفلسفة الإسلامية - مفهومها وموضوعها:\n" + bq([
        "المعرفة عندهم: وصول صورة المعلوم إلى العقل بطريق صحيح. وأنواعها: التصور (تعقل الماهية) والتصديق (الحكم على القضايا). وموضوع النظر في المعرفة: بحث أدوات الوصول إليها وأسبابها، والوقوف على الثقة بها."]),
    [("La notion",
      "Dans la philosophie islamique, la connaissance est l'arrivée de l'image du connu à l'intelligence par une voie sûre. Elle se divise en deux espèces : la conception (taṣawwur) — saisir l'essence d'une chose — et l'assentiment (taṣdīq) — juger d'une proposition par oui ou par non."),
     ("L'objet de la théorie",
      "La théorie de la connaissance a pour objet de rechercher les instruments par lesquels la connaissance s'atteint, ses causes, et de s'arrêter sur la confiance qu'elle mérite — la question de la certitude. Les écoles divergent sur les réponses : la leçon suivante donnera les sources et les limites admises par chacune.")],
    ["La connaissance : l'image du connu parvenue à l'intelligence par une voie sûre.",
     "Deux espèces : conception (l'essence) et assentiment (le jugement).",
     "L'objet de la théorie : instruments, causes, degré de confiance — la question de la certitude."]))
L.append(lesson(BOOK, "pdf-mut23h2r-158",
    "Elle traite les sources de la connaissance et leurs limites selon les écoles.",
    "Leçon 17",
    "نظرية المعرفة في الفلسفة الإسلامية - مصادرها وحدودها:\n" + bq([
        "مصادر المعرفة عندهم: الحس، والعقل، والخبر (الخبر الصادق: الوحي)، وقعدها وقعدها الشهود الوجداني في العرفان. ولكل مصدر حدوده: الحس على المقدرات المتغيرة، والعقل على المطلقات والقضايا العقلية، والخبر على الغيبيات. والفلاسفة جعلوا العقل قاضياً، والأشاعرة جعلوا النقل معقولاً في الركن في الغيبيات، والإشراقيون قعدوا بقلب النور الوجداني."]),
    [("Les sources",
      "Les sources de la connaissance dans la philosophie islamique : les sens (al-ḥiss), l'intelligence (al-ʿaql), la transmission — le rapport vrai qui est la révélation (al-khabar), et le témoignage de la présence mystique (ash-shuhūd al-wijdānī) chez les écoles de l'illumination et du soufisme. Chaque source a ses limites : les sens portent sur les quantités changeantes ; l'intelligence sur les universaux et les jugements rationnels ; la transmission sur les réalités cachées (ghaybiyyāt)."),
     ("Les positions des écoles",
      "Les écoles se partagent la primauté : les philosophes font de l'intelligence le juge ; les ašʿarites font de la transmission une source rationnellement recevable, décisive dans les réalités cachées ; les ishrāqīnes font passer le cœur par la lumière de la présence. Doctrine du manuel : la philosophie islamique n'annule aucune source — elle règle leur coopération, et la certitude se juge selon l'objet : sensible, rationnel ou révélé.")],
    ["Quatre sources : sens, intelligence, révélation (khabar), témoignage de présence.",
     "Limites : sens sur le changeant, intelligence sur les universaux, transmission sur les cachées.",
     "Primauté disputée : ʿaql (philosophes), naql recevable (ašʿarites), lumière de la présence (ishrāq)."]))
L.append(lesson(BOOK, "pdf-mut23h2r-159",
    "Elle traite les attributs de Dieu dans la philosophie islamique : la question et les positions.",
    "Leçon 18",
    "صفات الله تعالى في الفلسفة الإسلامية:\n" + bq([
        "المسألة الكبرى: كيف نثبت صفات الله تعالى بلا تشبيه ولا تعطيل؟ فالمتصوفة القديمة وقفوا عند نفيها على حصر الصفات بثبوت الله ونفي النقص، والمعتزلة جعلت الأحوال أعداً، وأثبت الأشعرة ما أثبته القرآن والسنة بلا كيفية، والفلاسفة بحثوا في صفات الوجود والوحدانية والعلم والإرادة والقدرة."]),
    [("La question et les positions",
      "La question majeure : comment affirmer les attributs de Dieu sans assimilation (tashbīh) ni vacuité (taʿṭīl) ? Les muʿtazilites traitent les attributs comme des états vides ; les ašʿarites affirment ce que le Coran et la sunna affirment sans chercher le comment ; les philosophes raisonnent sur les attributs d'existence, d'unicité, de science, de volonté et de puissance en les rapportant à la pure essence."),
     ("La doctrine",
      "La doctrine du manuel : la voie sûre affirme les attributs tels que la révélation les porte, en gardant l'unicité — ni assimilation ni vacuité. Les philosophes musulmans ont enrichi la discussion : la connaissance de Dieu y devient un exercice de pure raison sur l'être nécessaire, et la théologie y gagne ses concepts d'essence et d'attributs. La leçon suivante détaillera l'attribut de l'existence.")],
    ["La question : affirmer les attributs sans tashbīh ni taʿṭīl.",
     "Positions : états vides (muʿtazila), affirmation sans comment (ašʿarisme), attributs rapportés à l'essence (philosophes).",
     "La voie sûre : ce que la révélation porte, en gardant l'unicité."]))
L.append(lesson(BOOK, "pdf-mut23h2r-160",
    "Elle traite l'attribut de l'existence et les preuves de l'existence de Dieu.",
    "Leçon 19",
    "صفات الله سبحانه وتعالى في الفلسفة الإسلامية - الوجود:\n" + bq([
        "الواجب الوجود هو الله تعالى؛ فكل ما سواه ممكن الوجود، لا يلزم وجوده وجوده، ولذاته إلا بغيره. ودليل الفلاسفة: الدائرة الممكنة لا تلزم إلا بواجب الوجود جل وعلا، والدليل يقوم على النظر في الأشياء ذاتها دون الحركة. وأثبت المتكلمون الوجود بالنظر في الأكوان والأبدان وما فيها من الحوار والنظمة."]),
    [("L'attribut de l'existence",
      "L'Être nécessaire (wājib al-wujūd) est Dieu — tout ce qui n'est pas Lui est possible d'existence : son existence ne découle pas de son essence, elle lui vient d'un autre. La preuve des philosophes : la chaîne des possibles ne se termine que par un Nécessaire — et l'argument se construit sur la considération des choses elles-mêmes, sans recours au mouvement (différence d'avec Aristote)."),
     ("Les preuves des théologiens et la doctrine",
      "Les théologiens affirment l'existence de Dieu par la considération des corps et de ce qu'ils portent d'accidents et d'ordre — l'argument de l'harmonie et de la structure. Doctrine du manuel : les deux voies convergent — l'un ne réfute pas l'autre ; la philosophie islamique unifie l'ontologie (le Nécessaire d'Ibn Sīnā) et la théologie de l'harmonie, et c'est cette unification que les écoles suivantes discuteront.")],
    ["L'Être nécessaire est Dieu ; tout autre est possible — l'existence lui vient d'un autre.",
     "La preuve philosophique : la chaîne des possibles s'arrête au Nécessaire, sans recours au mouvement.",
     "La preuve théologique : l'ordre et l'accident des corps — les deux voies convergent."]))

pose_lessons(BOOK, L)
