#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R806 — fikr-islami-tanawi-3, poses B : leçons 6-11 (60-65)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "fikr-islami-tanawi-3"
BAL = "[النص الرسمي من الكتاب المدرسي في انتظار توفُّره — العرض هنا مؤلَّف تعليميًا مقوَّم بنصوص التراث المعتمدة (الرسالة القشيرية، قواعد الزروق، رسائل الدرقاوي، مقدمة ابن خلدون)]"
L = []

L.append(lesson(BOOK, "pdf-mut23h2p-60",
    "Elle traite les sources du soufisme islamique.",
    "Leçon 6",
    "مصادر التصوف الإسلامي: الكتاب والسنة أولا؛ فالقرآن أصل كل علم، ومن آياته المؤسسة: قوله تعالى «إني أنا الله لا إله إلا أنا فاعبدني وأقم الصلاة لذكري» (طه 14)، وقوله «قد أفلح من زكاها» (الشمس 9)، وآيات المحبة والخوف والرضا. والسنة: أحاديث الإخلاص والتقوى والمحاسبة، وسيرة رسول الله ﷺ في زهده وعبادته ومعاملته. ثم أقوال السلف وأعمالهم؛ ثم مصنفات أعلام التصوف.\n" + BAL,
    [("Le Livre et la Sunna",
      "Les sources du soufisme islamique. D'abord le Livre : le Coran est l'origine de toute science, et parmi ses versets instituant le taṣawwuf : « Moi, Je suis Dieu ; point de divinité sinon Moi — adore-Moi et accomplis la ṣalāt pour Mon rappel » (Ṭā-Hā 14) et « Prospère celui qui la purifie » (al-Shams 9), outre les versets de l'amour, de la crainte et de l'agrément. Puis la Sunna : les hadiths de l'ikhlāṣ, de la taqwā, de l'examen de conscience (muḥāsaba), et la biographie prophétique elle-même — son zuhd, son culte, ses mœurs."),
     ("Les paroles des prédécesseurs et les traités",
      "Troisième source : les paroles et les actes des prédécesseurs (al-salaf) — les générations de droiture dont les maîtres rapportent les états ; quatrième : les traités des maîtres du taṣawwuf — la chaîne des sources complète la matière du cours (leçon 24 donne la bibliothèque). Doctrine : le taṣawwuf ne sort pas de sa source — toute discipline de voie se teste à son ancrage coranique et sunnite.")],
    ["Coran : Ṭā-Hā 14 (adoration et rappel), al-Shams 9 (prospère celui qui purifie), versets de l'amour, de la crainte, de l'agrément.",
     "Sunna : ikhlāṣ, taqwā, muḥāsaba, la biographie prophétique — zuhd, culte, mœurs.",
     "Puis les salaf, puis les traités des maîtres — la chaîne des sources complète."]))
L.append(lesson(BOOK, "pdf-mut23h2p-61",
    "Elle traite les caractéristiques propres du soufisme islamique.",
    "Leçon 7",
    "خصائص التصوف الإسلامي:\n" + bq([
        "1) التأسيس على القرآن والسنة دون غيرهما؛",
        "2) الوسطية بين الغلو والجفاء؛",
        "3) الجمع بين الشريعة والحقيقة — فلا حقيقة تنقض شريعة ولا شريعة بلا حقيقة؛",
        "4) التزكية قبل العلم النظري: العمل قبل العلم الخالي؛",
        "5) الأخلاقي أولا — فأول ثمرة الصوفية خلق حسن."]) + "\n" + BAL,
    [("Les cinq caractéristiques",
      "Premièrement : l'établissement sur le Coran et la Sunna eux deux seuls — toute voie qui s'en écarte est sortie de la voie. Deuxièmement : la wasaṭiyya — le juste milieu entre l'excès (ghuluww) et le dessèchement (jafāʾ), ni engloutissement dans les formes ni effacement des actes. Troisièmement : l'assemblage de la sharīʿa et de la ḥaqīqa selon la règle classique — pas de ḥaqīqa qui renverse la sharīʿa, et pas de sharīʿa sans ḥaqīqa : les états ne valent que sous la loi."),
     ("Le primat de la purification et de l'éthique",
      "Quatrièmement : le primat de la tazkiya sur le savoir — l'œuvre précède la science nue : une connaissance qui ne purifie pas reste de la théorie. Cinquièmement : le primat éthique — le premier fruit de la voie est le noble caractère (khuluq ḥasan) : la voie se mesure d'abord à ce qu'elle change dans la conduite. Composition standard du manuel — libellé exact à recopier.")],
    ["Fondation sur le Coran et la Sunna seuls — hors de là, hors de la voie.",
     "wasaṭiyya entre ghuluww et jafāʾ ; sharīʿa et ḥaqīqa s'assemblent, jamais ne s'opposent.",
     "tazkiya avant la théorie ; premier fruit : le noble caractère."]))
L.append(lesson(BOOK, "pdf-mut23h2p-62",
    "Elle traite la science du soufisme et la purification de l'âme : takhliya, taḥliya, tajallī.",
    "Leçon 8",
    "التخلية: تخليص النفس من الرذائل كالحسد والكبر والرياء والشح والغضب. والتحلية: تحليتها بالفضائل كالإخلاص والتواضع والصبر والشكر والرضا. والتجلية: كشف ما وراء الحجاب بالمجاهدة والمراقبة حتى ينكشف للقلب نور الحضرة؛ وهو مقام ليس بالسعي ولكن بالمواهب، بعد التخلية والتحلية.\n" + BAL,
    [("Takhliya — le dépouillement",
      "Les trois opérations de la purification. La takhliya : le vidage de l'âme de ses vices — envie, orgueil, ostentation, avarice, colère — chacun a sa cure propre et son exercice de sevrage : c'est le travail négatif qui ouvre la voie."),
     ("Taḥliya et tajallī",
      "La taḥliya : l'ornement — sincérité, humilité, patience, gratitude, agrément — l'âme se revêt des qualités de la proximité. La tajallī : le dévoilement proprement dit — après le sevrage et l'ornement, le cœur peut être illuminé des lumières de la Présence, non par acquisition mais par don (mawhiba) — la fin reçue, non conquise. L'ordre est canonique : le tajallī ne se présente qu'au cœur délesté et orné — jamais avant le travail. Libellé exact à recopier.")],
    ["takhliya : vidage des vices — envie, orgueil, ostentation, avarice, colère.",
     "taḥliya : ornement des vertus — ikhlāṣ, humilité, patience, gratitude, agrément.",
     "tajallī : don reçu après le travail — l'ordre takhliya → taḥliya → tajallī est canonique."]))
L.append(lesson(BOOK, "pdf-mut23h2p-63",
    "Elle traite les grandes figures du soufisme en Orient et au Maghreb et ses écoles.",
    "Leçon 9",
    "أعلام التصوف في المشرق: إبراهيم بن أدهم، والحسن البصري، وربيعة العدوية، وذو النون المصري، وإبراهيم الخواص، والجنيد البغدادي. وفي المغرب: ابن عربي، وعبد العزيز التباع، وابن حرزهم، وأبو مدين الغوث، وابن مشيش، وأبو الحسن الشاذلي، ثم زاوية الجزولية ودارقاوة ومدرسة زروق. ومن أعلام المعاصرين: أحمد العلوي ومحمد البوزيدي.\n" + BAL,
    [("Les figures de l'Orient",
      "Orient (machriq) : Ibrāhīm ibn Adham (le roi devenu zāhid), al-Ḥasan al-Baṣrī (le patriarche du zuhd basrien), Rābiʿa al-ʿAdawiyya (l'amour divin pur), Dhū l-Nūn al-Miṣrī (le premier systématicien des stations), Ibrāhīm al-Khawwāṣ, puis le collecteur suprême : Junayd al-Baghdādī (leçon 10)."),
     ("Les figures et les écoles du Maghreb",
      "Maghreb : Ibn ʿArabī (al-shaykh al-akbar), ʿAbd al-ʿAzīz al-Tabbāʿ (Rabat), Ibn Ḥirzihim, Abū Madyan de Tlemcen (m. 594 H.), Ibn Mashīsh, Abū l-Ḥasan al-Shādhilī (fondateur de la grande branche nord-africaine), puis les zaouïas — la Jazūla (Dalāʾil al-khayrāt), la Darqāwiyya, et la voie de Zarrūq. Époque contemporaine : Aḥmad al-ʿAlawī (la ʿAlawiyya issue de la Darqāwiyya) et Muḥammad al-Būʿazīzī. La carte complète montre : le Maghreb n'a pas reçu le taṣawwuf passivement — il a produit ses propres chaînes. Libellé exact à recopier.")],
    ["Orient : Ibn Adham, al-Baṣrī, Rābiʿa, Dhū l-Nūn, al-Khawwāṣ, Junayd.",
     "Maghreb : Ibn ʿArabī, al-Tabbāʿ, Ibn Ḥirzihim, Abū Madyan (m. 594 H.), Ibn Mashīsh, al-Shādhilī — puis Jazūla, Darqāwiyya, Zarrūq.",
     "Contemporains : al-ʿAlawī, al-Būʿazīzī — le Maghreb producteur de chaînes vivantes."]))
L.append(lesson(BOOK, "pdf-mut23h2p-64",
    "Elle traite l'imam Ǧunayd al-Baġdādī — l'axe du manuel.",
    "Leçon 10",
    "أبو القاسم الجنيد بن محمد البغدادي (161هـ-298هـ): إمام التصوف السني، صاحب «التوحيد»؛ من أقواله: «التصوف أن تحيا بالحق وتموت بالحق»، ومنها: الدخول في كل خلق سنّي والخروج من كل خلق دنيّ. ألف الرسائل في التصوف، ومن طريقته: التزام الشرع في كل أحوال السلوك، وانتشر منظومه في قواعد العلم.\n" + BAL,
    [("Le maître de la voie",
      "Abū l-Qāsim Junayd ibn Muḥammad al-Baghdādī (161-298 H.) : l'imam du soufisme sunnite de Bagdad, le « maître de la voie » (shaykh al-ṭāʾifa). Doctrine : le taṣawwuf est une tenue devant le Vrai dans la vie et dans la mort — vivre par la vérité et mourir par elle ; sa définition canonique (leçon 2) est rappelée ici comme pierre d'angle."),
     ("L'héritage",
      "Son héritage : ses Epîtres (Rasā'il) rassemblées par ses disciples — méthodes de compagnonnage (ṣuḥba) fondées sur l'engagement à la loi ; l'école junaydienne ensemence toutes les voies ultérieures, jusqu'aux écoles maghrébines de ce manuel. Le titre du livre (« le soufisme islamique à la manière de Junayd ») dit ce choix : un taṣawwuf fidèle à la mesure, où la sharīʿa commande le ṣulūk. Libellé exact à recopier.")],
    ["Junayd (161-298 H.) : imam du taṣawwuf sunnite — shaykh al-ṭāʾifa.",
     "« Vivre par le Vrai et mourir par le Vrai » — définition canonique rappelée comme pierre d'angle.",
     "Ses Rasā'il : ṣuḥba fondée sur l'engagement à la loi — l'école qui ensemence toutes les voies."]))
L.append(lesson(BOOK, "pdf-mut23h2p-65",
    "Elle traite l'imam Abū Ḥāmid al-Ġazālī.",
    "Leçon 11",
    "أبو حامد محمد الغزالي الطوسي (450هـ-505هـ): حجة الإسلام؛ أنعم العودة إلى التصوف من ضبابية العلم والفلسفة، فكانت سنة 489هـ بداية انقطاعه للتصوف، وقد اعتزل نحو عشر سنين بين الشام والقدس ثم رجع إلى نيسابور. كتب: إحياء علوم الدين، وكيمياء السعادة، والمنقذ من الضلال.\n" + BAL,
    [("Le chemin de la conversion intérieure",
      "Šaykh Abū Ḥāmid Muḥammad al-Ghazālī al-Ṭūsī (450-505 H.), Hujjat al-islām : le renoncement de 489 H., une retraite d'environ dix ans à Damas puis à Jérusalem, et le retour à Nishapur — le chemin de la conversion intérieure depuis la tourmente du savoir et de la philosophie."),
     ("L'héritage décisif",
      "L'Iḥyāʾ ʿulūm al-dīn (la régénération des sciences de la religion — la somme où le fiqh est réveillé par la réforme de l'intérieur), Kīmiyāʾ al-saʿāda (en persan : l'alchimie du bonheur), et al-Munqidh min al-ḍalāl (son témoignage biographique : pourquoi le seul chemin qui le sauva fut la voie des soufis). Ghazālī fait passer le taṣawwuf du cercle des initiés au droit commun de la vie musulmane — le registre que le manuel mobilise. Libellé exact à recopier.")],
    ["Ghazālī (450-505 H.) : le renoncement de 489 H., dix ans de retraite (Damas, Jérusalem), retour à Nishapur.",
     "Œuvres : Iḥyāʾ ʿulūm al-dīn, Kīmiyāʾ al-saʿāda, al-Munqidh min al-ḍalāl.",
     "Son apport : le taṣawwuf passe au droit commun de la vie musulmane — fiqh réveillé par l'intérieur."]))

pose_lessons(BOOK, L)
