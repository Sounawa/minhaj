#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R802 — fikr-islami-tanawi-2, poses D : leçons rédigées IA-1 (145-148, fondements/naissance/écoles/originalité)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "fikr-islami-tanawi-2"
L = []

L.append(lesson(BOOK, "pdf-mut23h2r-145",
    "Elle traite les fondements de la philosophie islamique et ses sources.",
    "Leçon 4",
    "أصول الفلسفة الإسلامية واستمدادها:\n" + bq([
        "استمدت الفلسفة الإسلامية أصولها من: الوحي الكريم وسنة نبيه صلى الله عليه وسلم؛ وتراث اليونان المنقول بالترجمة (منطق أرسطو وعلومه)؛ والحضارات الأخرى (فارس والهند والنصارى القديم)؛ والكلام الإسلامي الذي نشأ دفاعاً عن العقيدة. فدخل هذا التراث في جهاز عقلاني عربي إسلامي وانتقى منه أهله ما لا يخالف الدين."]),
    [("Les quatre sources",
      "Les fondements de la philosophie islamique se recueillent de quatre sources : le Coran et la sunna — le socle de valeur et de questionnement ; l'héritage grec — la logique et les sciences d'Aristote, portées par le mouvement de traduction ; les autres civilisations — persane, indienne, la philosophie ancienne des chrétiens ; et le kalām islamique, né de la défense de la croyance."),
     ("La doctrine de la réception",
      "Cet héritage est entré dans un appareil rationnel arabe islamique : les savants de la communauté en ont sélectionné ce qui ne contredit pas la religion, et l'ont refondu dans leurs propres questions. La leçon prépare la suivante — la naissance et le développement — en montrant que la source n'est pas la cause : c'est le cadre de croyance qui fait la philosophie islamique.")],
    ["Quatre sources : Coran et sunna, héritage grec, autres civilisations, kalām.",
     "La sélection : ce qui ne contredit pas la religion entre dans l'appareil rationnel arabe.",
     "La source n'est pas la cause — c'est le cadre de croyance qui fait la philosophie."]))
L.append(lesson(BOOK, "pdf-mut23h2r-146",
    "Elle traite la naissance de la philosophie islamique et son développement.",
    "Leçon 5",
    "نشأة الفلسفة الإسلامية وتطورها:\n" + bq([
        "نشأت الفلسفة الإسلامية في العصر العباسي الأول، مع اتصال المسلمين بالحضارات القديمة وحركة الترجمة التي نشطت في عهد المأمون؛ فكانت المعتزلة أول مدرسة فكرية، ثم ظهرت الفلسفة المنظمة على يد الكندي، وأكملها الفارابي وابن سينا، ورد عليها الغزالي، ودافع عنها ابن رشد، ثم جاء ابن خلدون بمثيرة جديدة بالعمران البشري."]),
    [("La naissance",
      "La philosophie islamique naît au premier âge abbasside, avec la mise en contact des musulmans avec les civilisations anciennes et le mouvement de traduction que relance al-Maʾmūn. La muʿtazila est la première école de pensée rationnelle ; puis la philosophie organisée apparaît avec al-Kindī, se complète avec al-Fārābī et Ibn Sīnā, reçoit la critique d'al-Ġazālī, se défend avec Ibn Rušd."),
     ("Le développement",
      "Le développement se lit en deux courbes : la courbe péripatéticienne (al-Kindī → al-Fārābī → Ibn Sīnā → Ibn Rušd), qui structure la métaphysique et la logique ; et la courbe de la critique interne — kalām ašʿarite, la refondation ġazālienne, puis l'apport nouveau d'Ibn Ḫaldūn avec la science de la civilisation humaine (al-ʿumrān al-basharī). La leçon donne la chronologie que les figures détailleront.")],
    ["Naissance : premier âge abbasside, mouvement de traduction (al-Maʾmūn), muʿtazila première école.",
     "Courbe péripatéticienne : al-Kindī → al-Fārābī → Ibn Sīnā → Ibn Rušd.",
     "Courbe critique : kalām ašʿarite, al-Ġazālī, puis Ibn Ḫaldūn et la science de la civilisation."]))
L.append(lesson(BOOK, "pdf-mut23h2r-147",
    "Elle présente les écoles de la philosophie islamique.",
    "Leçon 6",
    "مدارس الفلسفة الإسلامية:\n" + bq([
        "تنقسم مدارس الفكر الفلسفي الإسلامي إلى: المعتزلة (أول من حمل العقل وأثقلوه في التوحيد والعدل والوعيد)؛ والأشعرية (اعتدلوا بين العقل والنقل)؛ والمتفلسفة (المشيئة التي حملت منطق أرسطو في حدود الإسلام، من الكندي إلى ابن رشد)؛ والإشراقية التي أسسها شهاب الدين السهروردي بنور المقاربات؛ والتصوف الفلسفي الذي مثله ابن عربي بحدوث الوجود ومراتب الوحدانية."]),
    [("Le recensement des écoles",
      "Les écoles de la pensée philosophique islamique se répartissent : la muʿtazila — la première école, qui charge le rationnel dans les questions de l'unicité, de la justice et de la promesse ; l'ašʿarisme — qui modère entre l'intelligence et la tradition ; les péripatéticiens (al-mutafalsifa) — qui portent la logique d'Aristote dans les limites de l'islam, d'al-Kindī à Ibn Rušd ; l'école de l'illumination (ishrāq), fondée par Shahāb ad-Dīn as-Suhrawardī sur la lumière et la hiérarchie des lumières ; et le soufisme philosophique, dont Ibn ʿArabī est la figure avec la doctrine de l'existence et des degrés de l'unicité."),
     ("La doctrine de la carte",
      "Cette carte des écoles prépare la lecture des figures : le lycéen sait où situer chaque auteur, quelle place l'intelligence y occupe, et quel dialogue chaque école établit avec le texte révélé. Doctrine du manuel : l'unité de la philosophie islamique ne vient pas de l'école mais de la question — la relation entre la sagesse et la Loi traverse toutes les écoles nommées.")],
    ["Cinq courants : muʿtazila, ašʿarisme, péripatéticiens, illumination, soufisme philosophique.",
     "Chaque école se distingue par la place de l'intelligence et son dialogue avec le texte révélé.",
     "L'unité vient de la question-cadre — ḥikma et sharīʿa — qui traverse toutes les écoles."]))
L.append(lesson(BOOK, "pdf-mut23h2r-148",
    "Elle traite l'originalité de la philosophie islamique et ses prolongements.",
    "Leçon 7",
    "أصالة الفلسفة الإسلامية وامتداداتها:\n" + bq([
        "الفلسفة الإسلامية ليست نقلاً عن اليونان؛ فأصالتها تظهر في: اتخاذ الوحي مرجعاً أعلى، وإدخال مسائل لم تعرفها الفلسفة القديمة (صفات الله، أفعاله، النبوءة، المعاد)، واستعمال لغة عربية فلسفية، وتوزيع العلوم وتأليفها؛ وامتداداتها: إلى علوم الدين (كلام، فقه، أصول)، وإلى الغرب اللاتيني، وإلى الفكر الإسلامي المعاصر."]),
    [("L'originalité",
      "La philosophie islamique n'est pas une copie du patrimoine grec. Son originalité apparaît en quatre traits : le texte révélé comme référence suprême au-dessus de toute autorité rationnelle ; l'introduction de questions que l'antiquité n'a pas connues — les attributs de Dieu, ses actes, la prophétie, le retour ; l'usage d'une langue philosophique arabe forgée pour l'occasion ; l'organisation et la composition des sciences dans un système propre."),
     ("Les prolongements",
      "Les prolongements se mesurent en trois directions : les sciences religieuses — kalām, fiqh, principes — qui ont absorbé ses instruments ; l'Occident latin, qui reçoit sa métaphysique et son aristotélisme par les traductions ; et la pensée islamique contemporaine, qui la relit aux lumières de la modernité. La leçon clôt ainsi l'unité d'ouverture et ouvre la série des figures.")],
    ["Quatre traits d'originalité : le révélé comme référence suprême, questions nouvelles, langue arabe, système des sciences.",
     "Questions propres : attributs de Dieu, ses actes, prophétie, retour.",
     "Prolongements : sciences religieuses, Occident latin, pensée contemporaine."]))

pose_lessons(BOOK, L)
