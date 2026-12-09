#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R805 — taqtit-tanawi-3, poses E : entrées 362-366 (annexes + clôture).
362 : la manzūma d'al-ʿAlamī — INDISPONIBLE EN LIGNE, balise bloquante IA-4 respectée :
aucune version devancée du matn ne sera poussée sans le texte. 365-366 composées."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "taqtit-tanawi-3"
BAL = "[النص الرسمي من الكتاب المدرسي في انتظار توفُّره — العرض العلمي هنا مؤلَّف تعليميًا وفق أصول الميقات المغربي (المراكشي، العلمي)]"
L = []

L.append(lesson(BOOK, "pdf-mut23h2w-362",
    "Entrée du matn poétique de l'année : la manzūma al-Jāmiʿ al-Mufīd d'al-ʿAlamī — texte introuvable en ligne, repère posé.",
    "Leçon 26",
    "نص منظومة «الجامع المفيد على أصول الراصد الجديد» لسيدي محمد (فتحا) بن محمد بن إبراهيم العلمي (ت 1373هـ/1954م):\n"
    "[البحر المنظوم كاملًا غير متوفر إلكترونيًا — تم البحث الموضوعي يوم 09/12/2026 ولم يُعثر إلا على أسماء مشابهة (منظومة التحبير في التجويد ونحوها). لا يُدفع أي نص مترجَّم عن المتن قبل جمعه من الطبعة أو المخطوط.] يُراجع شرحه «تقريب البعيد» للنفس المؤلف — شرحه المرفق في الكتاب المدرسي.",
    [("Le matn poétique de l'année",
      "La manzūma al-Jāmiʿ al-Mufīd ʿalā uṣūl al-Rāṣid al-Jadīd de Sīdī Muḥammad (Fattḥa) ibn Muḥammad ibn Ibrāhīm al-ʿAlamī (m. 1373 H./1954) est le matn poétique complet du comput des éclipses et des croissants — le texte que l'année commente. Il est introuvable en ligne au moment de la vérification (recherche ciblée du 09/12/2026 : seulement des homonymes — la manzūma d'al-Taḥbīrī pour le tajwīd, etc.)."),
     ("La règle d'intégrité",
      "Le matn intégral doit être recueilli de l'édition imprimée ou du manuscrit — avec son auto-commentaire Taqrīb al-baʿīd, joint dans le manuel. Aucune version devancée du matn n'est poussée sans ce texte : dans l'attente, les 24 leçons précédentes fournissent la structure doctrinale complète, et cette entrée sert de repère documenté. La leçon se limitera à la recension du texte dès sa disponibilité.")],
    ["Le matn de l'année : la manzūma al-Jāmiʿ al-Mufīd d'al-ʿAlamī (m. 1373 H./1954).",
     "Texte introuvable en ligne (recherche ciblée 09/12/2026) — à recueillir de l'édition ou du manuscrit.",
     "Règle d'intégrité : aucune version devancée du matn avant le texte recueilli ; structure doctrinale déjà complète dans les leçons."],
    "matn poétique introuvable en ligne (recherche IA-4 ciblée du 09/12/2026, homonymes seulement) — repère posé, BALISE BLOQUANTE : ne pas pousser de version devancée ; recueillir le texte de l'édition imprimée ou du manuscrit avec le Taqrīb al-baʿīd."))
L.append(lesson(BOOK, "pdf-mut23h2w-363",
    "Entrée du lexique des termes d'astronomie et de calcul des temps.",
    "Leçon 27",
    "كشاف المصطلحات الفلكية والميقاتية — مفاتيح الأبواب كما وردت في الدروس:\n" + bq([
        "- العلامة: القيمة الأصلية المقررة في الأصول يضاف إليها ما انقضى من الأيام والسنون.",
        "- الحركة الوسطية: مقدار تقدم الكوكب في يومه المحسوب، والمراكش: البحر.",
        "- مركز الشمس: الفرق بين الأوج والموضع الوسطي.",
        "- الدليل: القيمة الزاوية التي تفصل بين الموضعين الوسطي والحقيقي.",
        "- المقوم: القيمة المعدلة، والمقوم الحقيقي: مجموع الأدلة المطبق على الموضع الوسطي.",
        "- البعد المطلق: الفرق العددي بين موقعي الشمس والقمر الحقيقيين دون اعتبار الجهة.",
        "- العرض: بعد القمر عن فلك البروج شمالًا أو جنوبًا.",
        "- قوس النور، قوس الرؤية، قوس المكث: أقسام الرؤية الثلاثة.",
        "- الميل: الهبوط عن طريق العدل، والسعة: الفرقة الأفقية، وفضلة النهار: زيادة قوس النهار على نصف الفلك."]) + "\n" + BAL,
    [("La fonction du lexique",
      "Le lexique regroupe les entrées des notions centrales du cours — al-ʿalāma, la ḥaraka wasaṭiyya, le markaz, le dalīl, le muqawwam, al-buʿd al-muṭlaq, al-ʿarḍ, les trois arcs de visibilité (al-nūr, al-ruʾya, al-makath), al-mayl, al-saʿa, al-faḍla — telles que le manuel les définit, regroupées par ordre d'apparition dans les leçons."),
     ("L'usage pédagogique",
      "Le lexique sert la révision de fin d'année : chaque terme renvoie à la leçon qui l'a déployé, et les définitions ci-dessus sont celles mêmes du cours — le contrôle de cohérence du vocabulaire entre les leçons. Le lexique exact du manuel (avec ses propres formulations) sera recopié lors de sa disponibilité.")],
    ["Lexique des termes centraux — dans l'ordre d'apparition des leçons.",
     "Définitions ci-dessus : celles mêmes du cours — le contrôle de cohérence du vocabulaire.",
     "Le lexique exact du manuel sera recopié dès sa disponibilité."],
    "lexique exact du fascicule indisponible (404) — repère composé des définitions des leçons du cours, à remplacer par le lexique officiel."))
L.append(lesson(BOOK, "pdf-mut23h2w-364",
    "Entrée des notices biographiques : al-Marrākushī et al-ʿAlamī.",
    "Leçon 28",
    "ترجمة أبو علي الحسن بن علي بن عمر المراكشي (ت نحو 660هـ/1262م): عالم فلك مغربي، صاحب «جامع المبادئ والغايات في علم الميقات» — سوم الميقات الغربي، تغطي الآلات وإجراءات التعديل؛ وهو المصدر الأساسي للكتاب.\n"
    "وترجمة سيدي محمد (فتحا) بن محمد بن إبراهيم العلمي (ت 1373هـ/1954م): آخر كبار حساباء الميقات المغاربة في القرن العشرين، صاحب منظومة «الجامع المفيد على أصول الراصد الجديد» وشرحها «تقريب البعيد» — خاتمة تقليد الميقات الحديث؛ وهو الذي وقع عليه متن السنة.\n"
    "وقد اشترك الأمران في الربط بين الحساب والرصد، واختلفا في الوسائل: الجداول اليدوية عند المراكشي، والجداول المرصدية الحديثة (الراصد الجديد) عند العلمي.\n" + BAL,
    [("Abū ʿAlī al-Ḥasan ibn ʿAlī al-Marrākushī (m. ≈ 660 H./1262)",
      "Astronome du Maroc almohade, auteur du Jāmiʿ al-mabādī wa-l-ghāyāt fī ʿilm al-mīqāt — la somme du comput du mīqāt occidental, couvrant les instruments et les procédés de la taʿdīl. La date de sa mort est rapportée autour de 660 H. (1262) dans les notices usuelles. C'est la source principale du manuel : le bāb de la taʿdīl de son Jāmiʿ fournit la doctrine et le vocabulaire."),
     ("Sīdī Muḥammad (Fattḥa) al-ʿAlamī (m. 1373 H./1954) et le rapprochement",
      "Dernier grand computiste marocain du XXe siècle, auteur du poème al-Jāmiʿ al-Mufīd ʿalā uṣūl al-Rāṣid al-Jadīd et de son auto-commentaire Taqrīb al-baʿīd — l'achèvement de la tradition du mīqāt moderne ; c'est à lui que le matn de l'année est emprunté, sur la base de l'observatoire moderne (al-Rāṣid al-Jadīd). Les deux auteurs partagent le lien du calcul à l'observation ; ils diffèrent par les moyens : les tables manuelles chez al-Marrākushī, les tables observatoires modernes (al-Rāṣid al-Jadīd) chez al-ʿAlamī.")],
    ["al-Marrākushī (m. ≈ 660 H.) : le Jāmiʿ al-mabādī — la somme du mīqāt occidental, source principale.",
     "al-ʿAlamī (m. 1373 H./1954) : al-Jāmiʿ al-Mufīd + Taqrīb al-baʿīd — l'achèvement du mīqāt moderne.",
     "Commun : le lien calcul-observation. Différent : tables manuelles vs tables observatoires modernes."]))
L.append(lesson(BOOK, "pdf-mut23h2w-365",
    "Entrée de clôture : la liste des sources et références du manuel.",
    "Leçon 29",
    "فهرس المصادر والمراجع — [المحتوى الرسمي في انتظار توفر الكتاب المدرسي الرسمي]\n"
    "ومن مصادر هذا العمل: جامع المبادئ والغايات في علم الميقات للمراكشي (باب التعديل)، ومنظومة الجامع المفيد على أصول الراصد الجديد للعلمي وشرحه تقريب البعيد، وجداول الراصد الجديد المقررة في الكتاب.",
    [("La bibliographie officielle",
      "Cette entrée porte la liste officielle des sources et références du manuel de taqṭīṭ de la troisième année. Le portail officiel étant hors service et la copie du fascicule absente des dépôts vérifiés, le contenu exact de la bibliographie reste à recopier du fascicule dès son retour."),
     ("Les sources déclarées du cours",
      "Les sources déclarées par la livraison de travail sont : le Jāmiʿ al-mabādī wa-l-ghāyāt d'al-Marrākushī (son bāb de la taʿdīl) — la doctrine et le vocabulaire ; la manzūma al-Jāmiʿ al-Mufīd d'al-ʿAlamī et son auto-commentaire Taqrīb al-baʿīd — le matn et le commentaire de l'année ; et les tables du Rāṣid al-Jadīd — l'instrument calculatoire du manuel. Les éditions exactes restent à recopier du fascicule.")],
    ["Entrée de clôture : bibliographie officielle du manuel — à recopier du fascicule (404).",
     "Sources déclarées : Jāmiʿ al-mabādī d'al-Marrākushī ; al-Jāmiʿ al-Mufīd + Taqrīb al-baʿīd d'al-ʿAlamī ; tables du Rāṣid al-Jadīd.",
     "Éditions exactes à recopier du fascicule officiel."],
    "contenu de la bibliographie non disponible (fascicule 404) — repère posé, à recopier du fascicule officiel."))
L.append(lesson(BOOK, "pdf-mut23h2w-366",
    "Entrée de clôture : la table des matières du manuel.",
    "Leçon 30",
    "فهرس المحتويات — ترتيب أبواب الكتاب كما في هذا العمل:\n" + bq([
        "- التوزيع الأسبوعي والدوري للدروس.",
        "- خطاطة ناظمة لأهم مراحل التعديل.",
        "- الباب الأول (1-12): مدخل التعديل، العمليات الستينية، التعديل لما بين السطرين، العلامة، الحركات والمركز، مقوم الشمس ورد الزمن، أدلة طول القمر الخمسة، المقوم الحقيقي والبعد المطلق، ساعة الاجتماع وجزؤها، عرض القمر الحقيقي، أنشطة الاستثمار.",
        "- الباب الثاني (13-25): العرض المرئي، قوس النور، الأوتاد الأربعة، ميل العاشر، الجزء الغارب وقوس الرؤية، بعد السواء وقوس المكث، الميولان، نصف الفضلة وأوقات الغروب، السعة، الارتفاع، أوجه الحكم، أنشطة الاستثمار.",
        "- الخواتم: منظومة الجامع المفيد، كشاف المصطلحات، تراجم الأعلام، فهرس المصادر، فهرس المحتويات."]),
    [("La carte du livre",
      "La table des matières reflète la marche de l'année : les deux entrées de front-matière (la grille de répartition et le schéma régulateur), le premier bāb (leçons 3 à 12 : outils et chaîne du calcul — de l'introduction à la taʿdīl jusqu'à la latitude vraie), le second bāb (leçons 13 à 23 : le dossier de la visibilité — de la latitude visible au jugement), et les annexes (la manzūma, le lexique, les biographies, les index)."),
     ("L'usage de la table",
      "La table sert la navigation de révision : chaque titre renvoie à sa leçon du cours, et la structure ci-dessus est celle même du livre — les titres officiels du fascicule seront comparés lors de sa disponibilité pour confirmer l'ordre exact.")],
    ["Table des matières : front-matière, bāb 1 (calcul), bāb 2 (visibilité), annexes.",
     "Chaque titre renvoie à sa leçon du cours — la structure du livre.",
     "Ordre exact à confirmer avec le fascicule officiel dès son retour."],
    "table officielle non disponible (fascicule 404) — repère composé d'après la structure du livre, à confirmer avec le fascicule officiel."))

pose_lessons(BOOK, L)
