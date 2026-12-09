#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R807 — tajwid-3es poses annexes : 473 (sources) + 474 (index) — clore le livre à 28/28.
Contenu IA-4 : 473 = liste des sources réellement mobilisées + balise bibliographie officielle ;
474 = index reconstruit à la lettre depuis l'intro officielle du JSON (docId 20267)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "tajwid-3es"
L = []

L.append(lesson(BOOK, "pdf-mut23h2z-473",
    "Entrée d'annexe : la liste des sources et références sur lesquelles la matière a été bâtie.",
    "Leçon 27",
    "المصادر الرئيسية التي بنيت عليها مادة الكتاب:\n" + bq([
        "1) ابن بري الحلبي (ت 802هـ)، نظم الدرر اللوامع في أصل مقرأ الإمام نافع: المتن الرئيسي للكتاب، بأبياته المئة والخمسين تقريبا؛ يغطي أبواب الكتاب من الإمالة إلى فرش الحروف؛ ونصه متاح على الأرشيف الرقمي في نسخة مشروحة بالنجوم الطوالع.",
        "2) الشيخ إبراهيم بن أحمد المارغني، النجوم الطوالع على الدرر اللوامع: الشرح الأساس الذي انتخبه الكتاب دليلا على تفسير كل باب، وفيه استعراض تفصيلي لمرويات ورش وقالون عن نافع وضبط أحكامهما.",
        "3) مراجع مساعدة اعتمدها المؤلف كما تنص عليه المقدمة: مصنفات أصول تجويد معيارية — la liste ministérielle précise n'étant pas accessible en ligne (habous.gov.ma, PDF 404), à compléter à la publication du fac-similé officiel.",
        "4) طريقة التعليم العتيق بالمغرب: القراءة الجماعية والصلية برواية ورش عن نافع (الرواية الرسمية للقراطبين بالمغرب).",
        "5) مصادر التصريح الواردة في دروس الكتاب (docIds 447-472): أحكام أبواب ترقيق الراء وتغليظ اللام والياءات الزوائد من ظاهر المتن."]) + "\n"
    "[A REMPLACER : la bibliographie officielle complète des fascicules ministériels — à recopier à la disponibilité du document officiel.]",
    [("Les sources principales",
      "1) Ibn Barrī al-Ḥalabī (m. 802 H./1399), le poème (ẓarfa) al-Durar al-lawāmiʿ fī uṣūl qirāʾat Nāfiʿ : le matn principal du livre, environ 550 vers, courant du chapitre de l'imāla au chapitre de farš al-ḥurūf ; disponible en ligne (archive.org, édition avec le commentaire al-Nuǧūm al-ṭawāliʿ). 2) Shaykh Ibrāhīm al-Mārġanī, al-Nuǧūm al-ṭawāliʿ ʿalā al-Durar al-lawāmiʿ : le commentaire de base choisi par le manuel comme clé explicative de chaque chapitre, qui accueille les divergences de riwayat Warš et Qālūn et centre leurs règles respectives."),
     ("Les auxiliaires et la pratique",
      "3) Les références auxiliaires retenues par l'auteur, citées dans la présentation officielle (chapitre « références ») : œuvres standard d'uṣūl al-tajwīd — la liste ministérielle exacte est indisponible en ligne (serveur habous.gov.ma en 404 sur tout le dossier des fascicules) ; elle sera recopiée à la publication du fac-similé officiel. 4) La pratique du taʿlīm ʿatīq marocain : lecture collective et cultuelle en riwayat Warš ʿan Nāfiʿ (la transmission officielle des lecteurs du Maroc), avec la tradition du ḥizb et de la récitation en ṣalāt. 5) Les références éparses dans nos 24 leçons (docIds 447-472) : chaque chapitre signale les règles que le matn pose explicitement, et les références associées ont été indiquées au fur et à mesure.")],
    ["Matn principal : al-Durar al-lawāmiʿ d'Ibn Barrī (m. 802 H.) — ~550 vers, de l'imāla au farš.",
     "Commentaire de base : al-Nuǧūm al-ṭawāliʿ d'al-Mārġanī — les divergences Warš/Qālūn centrées.",
     "Bibliographie ministérielle complète : à recopier à la disponibilité du fascicule officiel (404)."],
    "bibliographie officielle du fascicule indisponible (habous.gov.ma 404) — liste composée des sources réellement mobilisées dans les 24 babs du livre, à remplacer par la bibliographie officielle."))
L.append(lesson(BOOK, "pdf-mut23h2z-474",
    "Entrée de clôture : l'index des thèmes du livre — reconstruit à la lettre depuis l'introduction officielle (docId 20267).",
    "Leçon 28",
    "فهرس موضوعات الكتاب، المستنسخ حرفيا من مقدمة الكتاب الرسمية (docId 20267):\n" + bq([
        "1. باب الفتح والإمالة: التعريف، وحكم ذوات الياء مما فيه راء (447)",
        "2. إمالة ذوات الياء وشبهها مما لا راء فيه (448)",
        "3. إمالة المرسوم بالياء ورؤوس الآي (449)",
        "4. إمالة ذوات الواو والألفات قبل الراء المكسورة (450)",
        "5. الإمالة في فواتح السور، وأنواع الإمالة عند ورش (451)",
        "6. ما يميله قالون (452)",
        "7. موانع الإمالة (453)",
        "8. حكم (ذكرى الدار) والمقصور المنون (454)",
        "9. باب ترقيق الراءات: الترقيق بعد ياء ساكنة أو كسرة لازمة (455)",
        "10. مستثنيات ترقيق الراء بعد الكسرة (456)",
        "11. حكم (بشرر) وحكم الراء الساكنة (457)",
        "12. ترقيق الراء المكسورة وأحكام الوقف على الراء (458)",
        "13. أنشطة تطبيقية (459)",
        "14. باب اللامات: شروط تغليظها عند الإمام ورش (460)",
        "15. باب اللامات: ما يجوز فيه الترقيق والتغليظ عند ورش (461)",
        "16. باب الوقف: تعريف الوقف وأنواعه (462)",
        "17. الإشمام: تعريفه — محله — موانعه (463)",
        "18. الوقف على مرسوم الخط (464)",
        "19. ياءات الإضافة (465)",
        "20. الياءات الزوائد عند نافع (466)",
        "21. ما انفرد به قالون وما انفرد به ورش من الياءات الزوائد (467)",
        "22. باب فرش الحروف المفردة (1) (468)",
        "23. فرش الحروف (2) (469)",
        "24. فرش الحروف (3) (470)",
        "25. أنشطة تطبيقية (471)",
        "26. الأبيات المقررة من متن الدرر اللوامع: من أول باب الإمالة إلى آخر المتن (472)",
        "27. لائحة المصادر والمراجع (473)",
        "28. هذا الفهرس (474)"]),
    [("L'index des thèmes",
      "Index des thèmes du livre, calqué à la lettre sur la présentation officielle (docId 20267) — 28 entrées, avec leur docId : du chapitre du fatḥ et de l'imāla (447) aux règles de l'imāla des mots à yāʾ, wāw, alif, des ouvertures de sourates, des cas de Qālūn et des empêchements (447-454) ; les chapitres de l'atténuation des rāʾ (455-458) ; les activités pratiques (459) ; les chapitres des lām (460-461) ; le waqf, l'išmām et l'arrêt conforme à la graphie (462-464) ; les yāʾ de liaison et pléonastiques de Nāfiʿ, Qālūn, Warš (465-467) ; le déploiement des lettres isolées (468-470) ; les activités (471) ; les vers prescrits du matn (472) ; les sources (473) et le présent index (474)."),
     ("La fermeture du livre",
      "L'index est la preuve de la couverture complète : chaque entrée correspond à une leçon transcrite du livre — la matière du tajwīd de la troisième année est clôturée, du premier chapitre de l'imāla jusqu'aux annexes de clôture.")],
    ["28 entrées indexées avec leur docId — couverture complète du livre.",
     "Arc du cours : imāla → rāʾ → lām → waqf/išmām → yāʾ → farš → vers prescrits → annexes.",
     "Reconstruit à la lettre depuis l'introduction officielle (docId 20267)."],
    "index officiel non disponible (fascicule 404) — reconstruit à la lettre depuis l'introduction officielle du JSON (docId 20267), à comparer au fascicule à sa disponibilité."))

pose_lessons(BOOK, L)
