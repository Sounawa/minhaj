#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R806 — fikr-islami-tanawi-3, poses E : leçons 24-27 (78-81).
L24 (kutub) : retirés de la liste IA-4 les titres invérifiables (« شرح ابن خلدون للسالم »,
« التنصية والتوسية ») — marqués à recopier du manuel ; titres fermes conservés."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "fikr-islami-tanawi-3"
BAL = "[النص الرسمي من الكتاب المدرسي في انتظار توفُّره — العرض هنا مؤلَّف تعليميًا مقوَّم بنصوص التراث المعتمدة (الرسالة القشيرية، قواعد الزروق، رسائل الدرقاوي، مقدمة ابن خلدون)]"
L = []

L.append(lesson(BOOK, "pdf-mut23h2p-78",
    "Elle traite les ouvrages des soufis et leurs écrits sur le tasawwuf — la bibliothèque de la discipline.",
    "Leçon 24",
    "من كتب الصوفيين ومصنفاتهم:\n" + bq([
        "- رسالة القشيري (م 465هـ) — باب العقائد والمعاملات والأحوال والمقامات؛",
        "- إحياء علوم الدين للغزالي — المجد في العبادات، ثم المعاملات والمهلكات والمنجيات؛",
        "- الأحكام العطائية لابن عطاء الله — الحكمة الجامعة لقواعد الطريق؛",
        "- عوارف المعارف للسهروردي — آداب السلوك للمبتدئين؛",
        "- قواعد التصوف لزروق — القواعد المنهجية للطريق المغربي؛",
        "- دلائل الخيرات للجزولي — الصلاة على النبي ﷺ؛",
        "- راسائل الدرقاوي — تربية المريد بالحكم العملية؛",
        "- المرشد المعين لابن عاشر — جمع الفقه والتصوف في متن واحد."]) + "\n" + BAL,
    [("La bibliothèque de la discipline",
      "Pierres angulaires de la formation du genre : la Risāla d'al-Qushayrī (m. 465 H.) — doctrines et adab des aḥwāl et maqāmāt ; l'Iḥyāʾ de Ghazālī — la somme intégrale ; les Ḥikam d'Ibn ʿAṭāʾ Allāh — la sagesse condensée des voies ; les ʿAwārif al-maʿārif d'al-Suhrawardī — les adab du chemin pour les débutants ; les Qawāʿid de Zarrūq — le manuel de tous les Maghrébins."),
     ("Le volet maghrébin",
      "Maghreb : Dalāʾil al-khayrāt d'al-Jazūlī (le texte de la prière sur le Prophète le plus répandu), les Rasā'il al-darqāwiyya (la pédagogie pratique du murīd), et la Murshid al-muʿīn d'Ibn ʿĀshir (le matn qui joint le fiqh et la voie). La liste officielle du manuel — avec ses propres choix d'éditeurs — reste à transcrire ; les titres ci-dessus sont les fermes de la discipline, cités dans les leçons du cours.")],
    ["Piliers orientaux : Risāla qushayriyya, Iḥyāʾ de Ghazālī, Ḥikam d'Ibn ʿAṭāʾ Allāh, ʿAwārif de Suhrawardī.",
     "Piliers maghrébins : Qawāʿid de Zarrūq, Dalāʾil al-khayrāt de la Jazūla, Rasā'il de la Darqāwiyya, Murshid al-muʿīn d'Ibn ʿĀshir.",
     "La liste officielle exacte du manuel reste à transcrire."],
    "liste officielle des ouvrages non disponible (fascicule 404) — liste composée des titres fermes cités dans les leçons du cours ; deux titres de la livraison IA-4 non vérifiables (le « commentaire d'Ibn Khaldūn » et le « Tanṣīṣa wa-tawṣīya » attribué à Ibn ʿAṭāʾ Allāh, titres arabes à recopier du manuel s'il les porte) retirés, à recopier du manuel s'il les porte."))
L.append(lesson(BOOK, "pdf-mut23h2p-79",
    "Séance d'activités et d'applications — analyse de textes, production écrite, projet de terrain.",
    "Leçon 25",
    "أنشطة واستثمار:\n" + bq([
        "- تحليل نصوص مختارة من تراث التصوف السني — مقتطفات من الرسالة القشيرية وراسائل الدرقاوي؛",
        "- تأليف: كتابة فقرة عن أثر التزكية في حياة الإنسان المعاصر؛",
        "- مشروع: زيارة أو مسح بسيط لزاوية محلية أو مجلس للذكر؛",
        "- تقويم: أسئلة موائمة لأهداف كل درس من دروس السنة."]),
    [("Le déroulé type de la séance",
      "Analyse de textes — extraits choisis de la Risāla qushayriyya et des Rasā'il darqāwiyya (traduction et commentaire) ; production écrite — conception d'un paragraphe sur l'effet de la tazkiya dans la vie contemporaine ; projet de terrain — visite ou enquête sur une zaouïa locale ou un cercle de dhikr."),
     ("Le cadage de l'évaluation",
      "Questions d'évaluation alignées sur les objectifs de chaque leçon de l'année : définir, distinguer (maqām/ḥāl, muʿjiza/karāma), situer (les quatre aᶜlām), appliquer (les critères du shaykh authentique). Les énoncés officiels du fascicule restent indisponibles — la séance est composée de travail.")],
    ["Analyse : extraits de la Risāla et des Rasā'il — traduction et commentaire.",
     "Production : un paragraphe sur l'effet de la tazkiya aujourd'hui ; projet : zaouïa locale ou majlis al-dhikr.",
     "Évaluation : définir, distinguer, situer, appliquer — alignée sur les objectifs de chaque leçon."],
    "énoncés officiels des activités indisponibles (fascicule 404) — déroulé composé d'après les chapitres du cours, à remplacer par les énoncés officiels."))
L.append(lesson(BOOK, "pdf-mut23h2p-80",
    "Entrée de clôture : la liste des sources et références du manuel.",
    "Leçon 26",
    "لائحة المصادر والمراجع — [المحتوى الرسمي في انتظار توفر الكتاب المدرسي الرسمي]\n"
    "ومن مصادر هذا العمل: الرسالة القشيرية، وإحياء علوم الدين للغزالي، والأحكام العطائية، وعوارف المعارف، وقواعد التصوف لزروق، ودلائل الخيرات للجزولي، وراسائل الدرقاوي، والمرشد المعين لابن عاشر — إضافة إلى مصادر التعليم المغربي الرسمية.",
    [("La bibliographie officielle",
      "Cette entrée porte la liste officielle des sources et références du manuel de Pensée islamique (soufisme) de la troisième année. Le portail officiel étant hors service et la copie du fascicule absente des dépôts vérifiés, le contenu exact de la bibliographie (pages finales du livre) reste à recopier du fascicule dès son retour."),
     ("Les sources déclarées du cours",
      "Les sources déclarées par la livraison de travail sont les classiques cités en leçons : la Risāla qushayriyya, l'Iḥyāʾ de Ghazālī, les Ḥikam, les ʿAwārif, les Qawāʿid de Zarrūq, les Dalāʾil, les Rasā'il darqāwiyya, la Murshid d'Ibn ʿĀshir — plus les sources pédagogiques ministérielles. Les éditions exactes restent à recopier du fascicule.")],
    ["Entrée de clôture : bibliographie officielle du manuel — à recopier du fascicule (404).",
     "Sources déclarées : les classiques cités en leçons — Qushayrī, Ghazālī, Ibn ʿAṭāʾ Allāh, Suhrawardī, Zarrūq, Jazūlī, Darqāwī, Ibn ʿĀshir.",
     "Éditions exactes à recopier du fascicule officiel."],
    "contenu de la bibliographie non disponible (fascicule 404) — repère posé, à recopier du fascicule officiel."))
L.append(lesson(BOOK, "pdf-mut23h2p-81",
    "Entrée de clôture : l'index des thèmes du manuel.",
    "Leçon 27",
    "فهرس الموضوعات — ترتيب أبواب الكتاب كما في هذا العمل:\n" + bq([
        "- المقدمة: التصوف الإسلامي على طريقة الإمام الجنيد.",
        "- أصول العلم (2-5): التصوف وعلمه، المبادئ العشرة (الحده، موضوعه، مسائله، فضله، نسبته، مستمده، حكمه، أسماؤه، واضعه، من ألف فيه).",
        "- المصادر والخصائص (6-7): الكتاب والسنة والسلف والمصنفات؛ التأسيس والوسطية والجمع والعمل والأخلاق.",
        "- التزكية والأعلام (8-13): التخلية والتحلية والتجلية؛ أعلام المشرق والمغرب؛ الجنيد والغزالي والزروق والدرقاوي.",
        "- البنية والمجتمع (14-19): الأحوال والمقامات، الأولياء والكرامات، الشيخ والمريد، الثوابت المغربية، الحياة الطيبة، التاريخ.",
        "- الأثر والمدارس (20-23): الإنسان الرباني، الوسطية، الزوايا، التربية.",
        "- الخواتم (24-27): الكتب، الأنشطة، المصادر، الفهرس."]),
    [("La carte du livre",
      "L'index des thèmes reflète la marche de l'année : l'introduction (le choix de Junayd), les fondements de la science (le soufisme et sa science, les dix principes), les sources et les caractéristiques, la purification et les figures (takhliya/taḥliya/tajallī, les quatre aᶜlām du manuel), la structure de la voie (aḥwāl/maqāmāt, awliyāʾ/karāmāt, shaykh/murīd), le cadre marocain (constantes, vie bonne, histoire), l'impact (insān rabbānī, wasaṭiyya, zaouïas, éducation), et les annexes (livres, activités, sources, index)."),
     ("L'usage de l'index",
      "L'index sert la navigation de révision : chaque thème renvoie à sa leçon du cours, et la structure ci-dessus est celle même du livre — le sommaire exact du fascicule sera comparé lors de sa disponibilité pour confirmer l'ordre.")],
    ["Index : intro → fondements (dix principes) → sources/caractéristiques → tazkiya/aᶜlām → structure de la voie → cadre marocain → impact → annexes.",
     "Chaque thème renvoie à sa leçon du cours — la structure du livre.",
     "Sommaire exact à confirmer avec le fascicule officiel."],
    "index officiel non disponible (fascicule 404) — repère composé d'après la structure du livre, à confirmer avec le fascicule officiel."))

pose_lessons(BOOK, L)
