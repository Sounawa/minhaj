#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R803 — fikr-islami-tanawi-2, fusion A : la partie 1 IA-4 (142, 144-147) remplace/enrichit les
rédactions IA-1 de R802 — la matière IA-4 (source primaire, ancrée sources) fait le cœur ;
143 garde sa pose R802 (IA-4 n'y apporte rien au-delà)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "fikr-islami-tanawi-2"
L = []

L.append(lesson(BOOK, "pdf-mut23h2r-142",
    "Elle ouvre le livre : la philosophie islamique comme maison de sagesse à trois apports.",
    "Leçon 1",
    "مقدمة الكتاب:\n" + bq([
        "تعرض مقدمة الكتاب الفلسفة الإسلامية بيتاً للحكمة شيد عند مفترق ثلاثة أعطاء: الوحي الذي يدعو إلى التأمل في الأفاق والأنفس، وجهد تفكير علماء المسلمين، والتراث الإنساني السابق. وتضع المتعلم في مرصاده: فالفلسفة الإسلامية ليست الفلسفة اليونانية معرَّبة، ولا خصمة للدين — بل ثمرة حضارة حملت فكرها إلى القمة ووفية لمرجعها من القيم."]),
    [("La maison de sagesse",
      "L'entrée du manuel présente la philosophie islamique comme une maison de sagesse bâtie à la croisée de trois apports : la Révélation — qui appelle à contempler les horizons et les âmes ; l'effort de pensée des savants musulmans ; l'héritage humain antérieur. Le manuel place d'emblée l'apprenant dans son orientation : la philosophie islamique n'est ni la philosophie grecque arabisée, ni un adversaire de la religion."),
     ("La visée du livre",
      "Elle est le fruit d'une civilisation qui a porté sa pensée au sommet tout en restant fidèle à son référentiel de valeurs. La question-cadre du livre — la relation entre la sagesse et la Loi — est posée dès cette ouverture et guide toutes les leçons : notion, fondements, écoles, six figures, questions centrales et apport mondial.")],
    ["La philosophie islamique : maison de sagesse bâtie sur la Révélation, l'effort des savants, l'héritage humain.",
     "Ni la philosophie grecque arabisée ni un adversaire de la religion — fruit d'une civilisation fidèle à ses valeurs.",
     "La question-cadre ḥikma/sharīʿa s'annonce dès l'introduction."]))
L.append(lesson(BOOK, "pdf-mut23h2r-144",
    "Elle définit la notion de philosophie islamique et ses caractéristiques.",
    "Leçon 3",
    "مفهوم الفلسفة الإسلامية وخصائصها:\n" + bq([
        "الفلسفة الإسلامية طائفة من التفكير العميق الذي نشأت به العقلية الإسلامية، من خلال توظيف الوحي مع التراث الإنساني، فأفادت منها عالماً أصيلاً غير مضمخ. ومن خصائصها: عالميتها — فهي تفكر للإنسان لا لأمة؛ واقترانها بالوحي — فالحكمة ذات استمداد نصي؛ واعتمادها المنهج البرهاني؛ ومزجها للحِكم: النظرية والعملية والنفسية (تزكية النفس). فلا تطابق بين «الفلسفة الإسلامية» و«الفلسفة العالَمية» — إنها جهاز تفكير موافق لمرجعها."]),
    [("La définition",
      "La philosophie islamique est la pensée profonde par laquelle la rationalité islamique s'est constituée, née de la mise en œuvre du texte révélé avec l'héritage humain — la science grecque notamment —, aboutissant à un monde de savoir original, non annexé."),
     ("Les quatre caractéristiques",
      "Le manuel en met quatre en avant : l'universalité — elle pense pour l'homme et non pour une nation ; la liaison avec la Révélation — la sagesse a un ancrage scripturaire ; la méthode démonstrative (burhān) ; et l'articulation de plusieurs sagesses — spéculative, pratique et de purification de l'âme. Doctrine de lecture : ne pas identifier « philosophie islamique » à « philosophie profane » — c'est un dispositif de pensée adéquat à son référentiel.")],
    ["Définition : pensée profonde née de la rencontre du révélé et de l'héritage — un savoir original, non annexé.",
     "Quatre caractéristiques : universalité, liaison à la Révélation, méthode burhān, articulation des sagesses (spéculative, pratique, purification).",
     "Philosophie islamique ≠ philosophie profane : un dispositif de pensée adéquat à son référentiel."]))
L.append(lesson(BOOK, "pdf-mut23h2r-145",
    "Elle traite les fondements de la philosophie islamique et ses sources.",
    "Leçon 4",
    "أصول الفلسفة الإسلامية واستمدادها:\n" + bq([
        "استمدت الفلسفة الإسلامية من ثلاثة أصول: الوحي — الكتاب والسنة — الذي يعيد الدعوة إلى التأمل في الأفاق والأنفس؛ والعقلية الإسلامية نفسها: الفقه والكلام والآداب ساحة تشكلت فيها الأسئلة؛ والتراث الإنساني المنقول، وعلى رأسه الفلسفة اليونانية — أفلاطون وأرسطو — الذي صار بيت الحكم في عهد المأمون بوابته، فناقشه مسلمون وطولوه ولم ينقلوه فقط. والمعيار: قدرة الفلسفة على استبدال الأدوات الموروثة بأدوات أصيلة."]),
    [("Les trois puits",
      "Les sources de la philosophie islamique : la Révélation — Coran et sunna — dont l'appel répété à la contemplation des horizons et des âmes pose la légitimité de penser le monde ; l'intelligence musulmane elle-même — le fiqh, le kalām et les lettres comme terrain où les questions se sont formées ; l'héritage humain transmis, au premier rang la philosophie grecque — Platon et Aristote — dont Bayt al-Ḥikma (l'ère d'al-Maʾmūn) fit la porte."),
     ("La doctrine de la réception",
      "Les penseurs musulmans ont critiqué cet héritage, l'ont prolongé, et ne l'ont pas simplement recopié. Doctrine : l'aune d'une philosophie est sa capacité à remplacer les outils hérités par des outils propres — ce qui prépare la leçon sur la naissance et le développement.")],
    ["Trois sources : la Révélation, l'intelligence musulmane (fiqh, kalām, lettres), l'héritage humain transmis.",
     "Bayt al-Ḥikma (al-Maʾmūn) : la porte du patrimoine grec.",
     "L'aune : remplacer les outils hérités par des outils propres — critiqué et prolongé, non recopié."]))
L.append(lesson(BOOK, "pdf-mut23h2r-146",
    "Elle traite la naissance de la philosophie islamique et son développement en cinq temps.",
    "Leçon 5",
    "نشأة الفلسفة الإسلامية وتطورها:\n" + bq([
        "نشأت الفلسفة الإسلامية وتطورت على خمس مراحل: تأسيساً بحركة الترجمة في بيت الحكم في عهد المأمون (القرن الثالث الهجري)؛ وإخراجاً أصيلاً مع الكندي؛ وذروة شرقية مع الفارابي (ت 339هـ) وابن سينا (ت 428هـ)؛ ثم طور التصحيح النقدي مع الغزالي (ت 505هـ) — تابعهم في الفنون وناقدهم في عشرين مسألة (تهافت الفلاسفة)؛ وذروة غربية في الأندلس والمغرب مع ابن باجة وابن طفيل وابن رشد (ت 595هـ). ويدور الأخير في الدرس على ابن خلدون — دورية مشهورة."]),
    [("Les cinq temps",
      "Fondation : le grand effort de traduction de Bayt al-Ḥikma sous al-Maʾmūn (IIIe siècle H) offre le patrimoine grec aux lecteurs arabes. Production propre : al-Kindī compose une philosophie musulmane de plein titre. Apogée oriental : al-Fārābī (m. 339 H) et Ibn Sīnā (m. 428 H) fixent l'échelle des systèmes. Révision critique : al-Ġazālī (m. 505 H), continuateur pour les disciplines, critique sur vingt questions (Tahāfut). Apogée occidental : le renouveau en Andalus puis Maghreb — Ibn Bājja, Ibn Ṭufayl, Ibn Rušd (m. 595 H)."),
     ("La périodisation",
      "Le manuel ne pousse pas la fin au-delà d'Ibn Ḫaldūn — périodisation classique. Doctrine de lecture : la chronologie en cinq temps est la carte de l'unité ; la courbe péripatéticienne (al-Kindī → al-Fārābī → Ibn Sīnā → Ibn Rušd) et la courbe de la critique interne s'y lisent en même temps.")],
    ["Cinq temps : fondation (Bayt al-Ḥikma), al-Kindī, apogée oriental, revision ġazālienne, apogée occidental.",
     "Ibn Bājja, Ibn Ṭufayl, Ibn Rušd : la courbe andalouse-maghrébine.",
     "La périodisation s'arrête à Ibn Ḫaldūn — carte classique du cours."]))
L.append(lesson(BOOK, "pdf-mut23h2r-147",
    "Elle présente les écoles de la philosophie islamique.",
    "Leçon 6",
    "مدارس الفلسفة الإسلامية:\n" + bq([
        "من مدارس الفلسفة الإسلامية: المدرسة المشائية (المنشائية) — مدرسة الكندي والفارابي وابن سينا وابن رشد، الوارثة لمنهج أرسطو؛ والمدرسة الإشراقية التي أسسها شهاب الدين السهروردي المقتول (ت 587هـ) — حكمة نورية شرقية؛ والحكمة العرفانية التي تمزج النظر بسالك تطهير النفس، وقديتها صدر الدين الشيرازي (الملا صدرا). فهذه الثلاثة ليست عصبيات بل برامج — التقليد الواحد يلعب بثلاثة أجهزة."]),
    [("Les trois écoles du manuel",
      "L'école péripatéticienne (mashshāʾiyya) — celle des Grands Quatre : al-Kindī, al-Fārābī, Ibn Sīnā, Ibn Rušd, héritière de la méthode d'Aristote ; l'école de l'illumination (ishrāq), fondée par Shahāb ad-Dīn as-Suhrawardī al-maqtūl (m. 587 H) — une sagesse de lumière orientale ; la sagesse gnosophique (al-ḥikma al-ʿirfāniyya) qui fusionne spéculation et voie de purification, dont Ṣadr ad-Dīn ash-Shīrāzī (Mullā Ṣadrā) est la figure."),
     ("La doctrine de la carte",
      "Ces trois lignes ne forment pas des sectes mais des programmes : la même tradition se joue de trois instruments. Doctrine de lecture : la carte prépare la lecture des figures — le lycéen sait où situer chaque auteur et quel dialogue chaque école établit avec le texte révélé ; la question-cadre du livre traverse toutes les écoles nommées.")],
    ["Trois écoles : mashshāʾiyya (les Grands Quatre), ishrāq (as-Suhrawardī, m. 587 H), ḥikma ʿirfāniyya (Mullā Ṣadrā).",
     "Trois lignes, pas des sectes : des programmes — la même tradition à trois instruments.",
     "La question-cadre ḥikma/sharīʿa traverse toutes les écoles."]))

import json, io
P = "/home/z/my-project/minhaj/content/books/fikr-islami-tanawi-2.json"
d = json.load(io.open(P, encoding="utf-8"))
by_id = {x["docId"]: x for x in d["lessons"]}
n = 0
for le in L:
    cur = by_id[le["docId"]]
    assert len(cur.get("htmlFr", "") or "") > 200, f"{le['docId']} : slot R802 attendu, absent"
    cur["html"], cur["htmlFr"] = le["html"], le["htmlFr"]
    n += 1
io.open(P, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
print(f"R803 fusion A : {n} leçon(s) remplacée(s) — {', '.join(le['docId'] for le in L)}")
