#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R802 — fikr-islami-tanawi-2, poses C : leçons rédigées IA-1 (142-144, ouverture du livre) + annexes (168-169).
« fais le toi simplement » : matière du cours de philosophie islamique, niveau 2e secondaire, rédigée
au format du livre ; arabe = composition de travail balisée."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "fikr-islami-tanawi-2"
L = []

L.append(lesson(BOOK, "pdf-mut23h2r-142",
    "Elle ouvre le livre : la place de la philosophie islamique dans la formation du lycéen.",
    "Leçon 1",
    "مقدمة الكتاب:\n" + bq([
        "يقتدي هذا الكتاب بجعل الفكر الإسلامي - الفلسفة الإسلامية - مقرراً للسنة الثانية من التعليم الثانوي؛ يعرّف الطالب بمفهوم الفلسفة الإسلامية وخصائصها، وبأصولها ومدارسها، وبأعلامها الكبار من الكندي إلى ابن خلدون، وبالقضايا المركزية: المعرفة، وصفات الله، وأفعاله، والنفس، والحرية، والقيم، ثم بأثر هذه الفلسفة في الفكر الإنساني."]),
    [("L'objet du livre",
      "Le manuel est consacré à la philosophie islamique : notion et caractéristiques, fondements et sources, naissance et développement, écoles, originalité et prolongements — puis les grandes figures (al-Kindī, al-Fārābī, Ibn Sīnā, al-Ġazālī, Ibn Rušd, Ibn Ḫaldūn), et les questions centrales : la théorie de la connaissance, les attributs et les actes de Dieu, l'âme, la liberté et la responsabilité, les valeurs et le bonheur."),
     ("La visée pédagogique",
      "La visée est double : donner au lycéen les repères d'une histoire de la philosophie musulmane — du VIIIe au XIVe siècle, avec sa postérité — et l'entraîner au dialogue raisonné entre la révélation et l'intelligence. La question-cadre du livre est posée dès l'ouverture : la relation entre la sagesse et la Loi ; elle guide toutes les leçons du programme.")],
    ["Le livre couvre : notion, sources, écoles, six figures, questions centrales, apport mondial.",
     "La visée : repères historiques et entraînement au dialogue entre révélation et intelligence.",
     "La question-cadre — ḥikma et sharīʿa — guide toutes les leçons."]))
L.append(lesson(BOOK, "pdf-mut23h2r-143",
    "Elle présente la répartition hebdomadaire et périodique du cours.",
    "Leçon 2",
    "التوزيع الأسبوعي والدوري:\n" + bq([
        "يجري المقرر على مدة السنة على النحو الآتي: الوحدة الأولى: مفهوم الفلسفة الإسلامية وأصولها ومدارسها؛ الوحدة الثانية: الأعلام الكبار (الكندي، الفارابي، ابن سينا، الغزالي، ابن رشد، ابن خلدون) والأنشطة الداعمة؛ الوحدة الثالثة: نظرية المعرفة؛ الوحدة الرابعة: صفات الله وأفعاله؛ الوحدة الخامسة: النفس والحرية؛ الوحدة السادسة: القيم والسعادة والأثر العام للفلسفة الإسلامية."]),
    [("La répartition périodique",
      "Le cours se répartit sur l'année en unités périodiques : la première unité porte sur la notion, les fondements et les écoles ; la deuxième sur les grandes figures et la séance d'activités ; les unités suivantes sur la théorie de la connaissance, les attributs et les actes de Dieu, l'âme et la liberté, puis les valeurs, le bonheur et l'apport général de la philosophie islamique."),
     ("La répartition hebdomadaire",
      "La répartition hebdomadaire suit les unités : chaque leçon occupe une semaine, la séance d'activités de consolidation venant entre les deux moitiés du programme. L'élève y lit la carte du cours : la progression va de la définition du champ aux figures, puis des figures aux questions philosophiques elles-mêmes, pour finir sur l'apport de la discipline.")],
    ["Six unités périodiques : notion, figures, connaissance, attributs et actes, âme et liberté, valeurs.",
     "Une leçon par semaine ; la séance d'activités sépare les deux moitiés.",
     "La progression : du champ aux figures, des figures aux questions, puis à l'apport."],
    "la répartition officielle exacte (nombre de séances par unité) se recopie du fascicule dès son retour — la structure d'unités ci-dessus reflète la table du livre."))
L.append(lesson(BOOK, "pdf-mut23h2r-144",
    "Elle définit la notion de philosophie islamique et ses caractéristiques.",
    "Leçon 3",
    "مفهوم الفلسفة الإسلامية وخصائصها:\n" + bq([
        "الفلسفة الإسلامية كل تفكير فلسفي عاش في ظل الإسلام وبتثقافته العربية، واستمد موضوعاته ومسائله من الوحي والتراثين الفلسفيين، وسار في حدود العقيدة الإسلامية. فمن خصائصها: أنها فلسفة ثقافية ذات أصل وحَيّ، وأنها ارتبطت بنص الوحي وعلوم اللغة، وأنها فلسفة توحيدية تجعل العقل في خدمة الحق، وأنها استوعبت العلوم القديمة وأدخلتها في جهازها."]),
    [("La définition",
      "La philosophie islamique est toute réflexion philosophique qui a vécu à l'ombre de l'islam et de sa culture arabe, qui a tiré ses objets et ses questions du texte révélé comme des héritages philosophiques antérieurs, et qui s'est déroulée dans les limites de la croyance islamique. Ce n'est ni un transfert du patrimoine grec ni un simple commentaire de la théologie : c'est une philosophie de droit propre."),
     ("Les caractéristiques",
      "Quatre caractéristiques se dégagent du cours : c'est une philosophie culturelle à origine et à langue — le patrimoine arabe-islamique ; elle est liée au texte révélé et aux sciences de la langue ; elle est théocentrique, l'intelligence restant au service du vrai révélé ; elle a absorbé les sciences anciennes — logique, médecine, mathématiques, astronomie — en les faisant passer dans son propre appareil. La leçon donne ainsi la boussole des suivantes : naissance, écoles, figures et questions.")],
    ["Définition : réflexion philosophique sous l'islam, nourrie du texte révélé et des héritages, dans les limites de la croyance.",
     "Quatre caractéristiques : ancrage culturel et linguistique, lien au texte, théocentrisme, absorption des sciences.",
     "Ce n'est ni un transfert du grec ni un commentaire de théologie — une philosophie de droit propre."]))
L.append(lesson(BOOK, "pdf-mut23h2r-168",
    "Entrée de clôture : la liste officielle des sources et références du manuel.",
    "Leçon 27",
    "لائحة المصادر والمراجع — [المحتوى الرسمي في انتظار توفر الكتاب المدرسي الرسمي]",
    [("La bibliographie officielle",
      "Cette entrée porte la liste officielle des sources et références du manuel de philosophie islamique de la deuxième année. Le portail officiel étant hors service et la copie du fascicule absente des dépôts vérifiés, le contenu exact de la bibliographie reste à recopier du fascicule dès son retour. Les sources déclarées par la livraison de travail sont : ash-Shifāʾ d'Ibn Sīnā, sīrat al-ʿulamāʾ (le Fihrist d'Ibn an-Nadīm, Taʾrīkh al-ḥukamāʾ d'Ibn al-Qifṭī), Faṣl al-maqāl d'Ibn Rushd et la Muqaddima d'Ibn Ḫaldūn.")],
    ["Entrée de clôture : bibliographie officielle du manuel.",
     "Sources déclarées du cours : ash-Shifāʾ, Fihrist d'Ibn an-Nadīm, Taʾrīkh al-ḥukamāʾ d'Ibn al-Qifṭī, Faṣl al-maqāl, Muqaddima d'Ibn Ḫaldūn.",
     "Contenu exact à recopier du fascicule officiel dès son retour."],
    "contenu de la bibliographie non disponible (fascicule 404) — repère posé, à recopier du fascicule officiel."))
L.append(lesson(BOOK, "pdf-mut23h2r-169",
    "Entrée de clôture : l'index des thèmes du manuel.",
    "Leçon 28",
    "فهرس الموضوعات:\n" + bq([
        "- المفهوم والخصائص، الأصول والاستمداد، النشأة والتطور، المدارس (الدروس 3-6)",
        "- أصالة الفلسفة الإسلامية وامتداداتها؛ العلاقة بين الحكمة والشريعة (7-8)",
        "- الأعلام: الكندي، الفارابي، ابن سينا، الغزالي، ابن رشد، ابن خلدون؛ أنشطة الدعم والتثبيت (9-15)",
        "- نظرية المعرفة: مفهومها وموضوعها، مصادرها وحدودها (16-17)",
        "- صفات الله وأفعاله (18-20)؛ النفس والإنسان؛ الحرية والمسؤولية (21-22)",
        "- القيم والأخلاق: القيم الاجتماعية، الفضيلة، السعادة (23-25)؛ الأثر في الفكر الإنساني (26)"]),
    [("L'index des thèmes",
      "Le présent index reflète la structure du manuel : la définition du champ (notion, fondements, naissance, écoles, originalité), la question-cadre de la sagesse et de la Loi, les six figures du programme encadrées par la séance d'activités, puis les questions centrales — théorie de la connaissance, attributs et actes de Dieu, âme et liberté, valeurs et bonheur — et l'apport de la philosophie islamique à la pensée humaine."),
     ("Lecture de l'index",
      "La progression va du champ aux figures, des figures aux questions philosophiques, pour finir sur le legs mondial. L'index sert de carte de révision : l'élève y retrouve la série des unités et le rang des leçons.")],
    ["L'index reflète la progression : champ, figures, questions, legs.",
     "Les six figures sont encadrées par la séance d'activités.",
     "Les questions centrales occupent la seconde moitié du livre."]))

pose_lessons(BOOK, L)
