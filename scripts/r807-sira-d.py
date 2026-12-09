#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R807 — sira-3es poses D : 31913-31919 (partie 4 IA-4).
Corrections : Khālid b. al-Walīd m. 21 H. (l'IA-4 écrivait 42 H. — erreur), « أستنتج »
à la place des garbles, translittérations propres."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "sira-3es"
BAL = "[النص الرسمي من الكتاب المدرسي في انتظار توفُّره — العرض هنا مؤلَّف تعليميًا مقوَّم بمصادر السيرة المعتمدة (سيرة ابن هشام، الرحيق المختوم، فقه السيرة للغزالي والبوطي، صحيح البخاري ومسلم)]"
L = []

L.append(lesson(BOOK, "31913",
    "Elle traite le décès du Prophète ﷺ et ses recommandations.",
    "Leçon 21",
    "مكاسب الدرس: أن أعرف حادثة وفاة النبي ﷺ وسياقها؛ أن أحفظ وصاياه الأخيرة؛ أن أعتقد خلود الهدي النبوي بعد الرحيل.\n"
    "التمهيد: في ربيع الأول من السنة الحادية عشرة شكا النبي ﷺ وجعه أياما، ثم توفاه الله إليه، فكانت أعظم فاجعة حلت بالأمة. فكيف كانت وقائع وفاته؟ وما وصاياه الأخيرة لأمته؟\n"
    "النصوص: قال تعالى: «إنك ميت وإنهم ميتون» (الزمر 30)؛ وقوله سبحانه: «وما محمد إلا رسول قد خلت من قبله الرسل أفإن مات أو قتل انقلبتم على أعقابكم ومن ينقلب على عقبيه فلن يضر الله شيئا وسيجزي الله الشاكرين» (آل عمران 144). ومن وصاياه في مرضه: «الصلاة الصلاة، ما ملكت أيمانكم» [في كتب السيرة والسنن بأسانيد معتبرة]. وكان آخر كلامه عند أم المؤمنين عائشة رضي الله عنها: «اللهم اغفر لي وارحمني وألحقني بالرفيق الأعلى» [صحيح البخاري].\n"
    "التحليل. أولا: وقائع رحله ﷺ: ابتدأ مرضه في أواخر صفر سنة 11هـ، واشتد عليه الوجع، وأمر أبا بكر أن يصلي بالناس، ولم يزل به الوجع حتى توفاه الله وهو مستند إلى صدر أم المؤمنين عائشة رضي الله عنها، يوم الاثنين لاثنتي عشرة ليلة خلت من ربيع الأول. ثانيا: موقف الصحابة: أنكر عمر الخبر أول الأمر، وأثبت أبو بكر الصديق الموقف وقال للناس: «من كان يعبد محمدا فإن محمدا قد مات، ومن كان يعبد الله فإن الله حي لا يموت»، وتلا آية آل عمران 144. ثالثا: وصاياه: الحفاظ على الصلاة؛ والإحسان إلى الضعفاء والمماليك؛ والتعصم بالكتاب والسنة اللذين تركهما في الأمة. القيم: خلود هدي النبي ﷺ في أمته إلى يوم الدين؛ وثبات المؤمن عند الكروب العظام.\n" + BAL,
    [("Les faits du départ",
      "Objectifs : connaître les faits du décès prophétique et son contexte ; retenir les dernières recommandations ; croire à la pérennité de la guidance prophétique après le départ. Au début de rabīʿ al-awwal de l'an 11, le Prophète sentit son mal quelques jours, puis Dieu lui reprit son âme — la plus grande épreuve qu'ait connue la communauté. Textes : al-Zumar 30 (« tu es mortel et eux aussi sont mortels ») et Āl ʿImrān 144, le verset qu'Abū Bakr récita après la nouvelle. Recommandations durant le mal : « La prière, la prière, et [la bonté envers] ce que possèdent vos mains droites » (transmise dans la Sīra et les Sunan). La dernière formulation auprès d'ʿĀʾisha — rapportée par al-Bukhārī : « Ô Dieu, pardonne-moi, fais-moi miséricorde, et joins-moi à la compagnie suprême (al-rafīq al-aʿlā) »."),
     ("L'attitude des compagnons et les valeurs",
      "Le mal commence fin ṣafar an 11 ; la prière est assurée par Abū Bakr sur ordre du Prophète ; le jour du départ est un lundi, le 12 rabīʿ al-awwal, tandis qu'il était appuyé contre la poitrine de la Mère des croyants. Attitude des compagnons : ʿUmar refuse d'abord la nouvelle ; Abū Bakr la fixe par la fermeté de la certitude : « Celui qui adorait Muḥammad : Muḥammad est mort. Celui qui adore Dieu : Dieu est le Vivant qui ne meurt point », puis il récite le verset. Recommandations : le soin de la prière, la bonté envers les faibles et les serviteurs, le cramponnement au Livre et à la Sunna laissés à la communauté. Valeurs : la guidance prophétique dure jusqu'au Jour du Jugement ; la fermeté du croyant dans les grandes afflictions. Libellé exact à recopier.")],
    ["al-Zumar 30 et Āl ʿImrān 144 : les versets du départ — récités par Abū Bakr.",
     "Fin ṣafar an 11 : le mal ; lundi 12 rabīʿ al-awwal, appuyé contre la poitrine d'ʿĀʾisha ; « al-rafīq al-aʿlā » (Bukhārī).",
     "« Celui qui adorait Muḥammad : Muḥammad est mort » — la fermeté qui sauve la communauté."]))
L.append(lesson(BOOK, "31914",
    "Elle traite la beauté de la constitution prophétique et la perfection de son caractère.",
    "Leçon 22",
    "مكاسب الدرس: أن أتعرف جمال خلق النبي ﷺ كما ورد في كتب الشمائل؛ أن أتأمل كمال خلقه؛ أن أعمل على الاقتداء بشمائله في حياتي.\n"
    "التمهيد: اجتمع في رسول الله ﷺ جمال الخلقة وكمال الخلق، حتى قال الله له: «وإنك لعلى خلق عظيم» (القلم 4). فما كانت صفة خلقته؟ وما أبرز أخلاقه؟\n"
    "النصوص: قال تعالى: «وإنك لعلى خلق عظيم» (القلم 4). ومن نص الشمائل المحمدية للإمام الترمذي، بوصف الحسن بن علي رضي الله عنهما: «كان ربعة، لا بالطويل البائن ولا بالقصير... إذا مشى تكفأ تكفؤا كأنما ينحط من صبب»، ومن وصف علي رضي الله عنه: «كان واسع الجبين، أزج الحاجبين، أسيل أنفا، لم تكن له شنية».\n"
    "التحليل. أولا: جمال الخلقة: متوسط القامة (ربعة)؛ وسعة الجبين؛ وأزجية الحاجبين؛ واستقامة الأنف؛ والرزانة في المشي كأنه ينحط من صبب. ثانيا: كمال الخلق: الصدق والأمانة حتى عرف قبل البعثة بالصادق الأمين؛ والحلم والعفو؛ والجود؛ والتواضع، فكان يخدم في بيته ويخصف نعله ويرقع ثوبه؛ وحسن العشرة مع أهله وصحبه؛ وقد شهد له ربه: «وإنك لعلى خلق عظيم». ثالثا: الأثر والقيمة: كان خلقه العظيم سببا لهداية كثيرين؛ وما يزال الاقتداء بشمائله سبيلا إلى مكارم الأخلاق ورضا الله تعالى.\n" + BAL,
    [("La beauté de la forme",
      "Objectifs : connaître la beauté de la constitution prophétique telle qu'elle figure dans les ouvrages de shamāʾil ; méditer la perfection de son caractère ; travailler à imiter ses qualités. Le Prophète réunit la beauté de la forme et la perfection du caractère, jusqu'à l'adresse divine : « tu es sur un caractère immense » (al-Qalam 4). Les descriptions des Shamāʾil muḥammadiyya d'al-Tirmidhī : d'après al-Ḥasan b. ʿAlī — d'étoffe moyenne (rubʿa), ni grand au point de dominer ni petit, marchant penché en avant comme s'il descendait d'une hauteur ; d'après ʿAlī — large de front, sourcils arqués et longs, nez droit « ascendant »."),
     ("La perfection du caractère et son effet",
      "La beauté corporelle : taille moyenne, largeur du front, sourcils en arc, nez axial, gravité de la démarche. La perfection morale : la véracité et la fiabilité — dès avant la mission il reçut le titre d'al-ṣādiq al-amīn (le véridique, le fidèle) ; la douceur et le pardon ; la générosité ; l'humilité — il servait lui-même dans sa maison, ravaudait sa sandale et rapiéçait son vêtement ; l'excellence du commerce avec ses proches et ses compagnons. La récompense divine : « tu es sur un caractère immense ». Effet et valeur : son grand caractère fut cause de guidance pour beaucoup ; l'imitation de ses shamāʾil demeure le chemin vers les nobles caractères et la satisfaction de Dieu. Libellé exact à recopier.")],
    ["al-Qalam 4 : « tu es sur un caractère immense » — la forme et le caractère réunis.",
     "Shamāʾil d'al-Tirmidhī : rubʿa (taille moyenne), front large, démarche grave — descriptions d'al-Ḥasan et d'ʿAlī.",
     "al-ṣādiq al-amīn avant la mission ; il servait chez lui, ravaudait sa sandale — l'humilité au sommet."]))
L.append(lesson(BOOK, "31915",
    "Séance d'activités de consolidation des leçons 21 et 22.",
    "Leçon 23",
    "أنشطة تراكمية على الدرسين 21 و 22:\n" + bq([
        "- تحليل نص صحيح الشمائل المحمدية واستخلاص بوصفه الجمالي والإنساني؛",
        "- نقاش قيمي: كيف يتعزز الإيمان في لحظات الرحيل؟",
        "- نشاط إغناء: مقارنة موقف الصحابة عند أبي بكر مع آية آل عمران 144؛",
        "- عملية كتابة: مقالا عن «أثر خلق نبيك اليوم»."]) + "\n" + BAL,
    [("Le déroulé de la séance",
      "Activités de synthèse : analyse d'un texte authentique des Shamāʾil muḥammadiyya avec extraction de son portrait esthétique et moral ; discussion de valeurs : comment la foi se renforce-t-elle à l'heure du départ du guide ? ; mise en regard du couple Abū Bakr / Āl ʿImrān 144 ; écriture : rédaction d'un article « l'effet du caractère de ton prophète aujourd'hui ». Les exercices exacts du manuel restent à transcrire du fascicule (indisponible).")],
    ["Analyse des Shamāʾil : portrait esthétique et moral.",
     "Discussion : la foi à l'heure du départ du guide — Abū Bakr et Āl ʿImrān 144.",
     "Écriture : « l'effet du caractère de ton prophète aujourd'hui »."],
    "énoncés officiels indisponibles (fascicule 404) — déroulé composé d'après les chapitres du cours, à remplacer par les énoncés officiels."))
L.append(lesson(BOOK, "31916",
    "Séance d'ateliers d'accompagnement en préparation à l'examen unifié (échelle nationale).",
    "Leçon 24",
    "ورشات مراجعة شاملة للسنة:\n" + bq([
        "- ترتيب الخط الزمني الكامل للمرحلة المدنية (الهجرة إلى الوفاة)؛",
        "- توظيف السرديات الدروس الستة عشر الماضية؛",
        "- محاكاة لنموذج امتحان وطني: أسئلة تحريرية، أسئلة موضوعية، كتابة مقالية حول القيم النبوية."]) + "\n" + BAL,
    [("La révision générale",
      "Ateliers de révision générale de l'année : ordre chronologique complet de la période médinoise (de l'Hégire au décès) ; rappel des seize leçons parcourues — de l'évaluation diagnostique aux shamāʾil ; charte des valeurs de chaque leçon."),
     ("La simulation de l'examen",
      "Simulation d'examen national : questions de rédaction, sujets objectifs, composition sur les valeurs prophétiques ; méthodologie d'examen (gestion du temps, planification des réponses). Contenu exact du manuel à transcrire (fascicule indisponible).")],
    ["Chronologie médinoise complète : de l'Hégire au décès.",
     "Rappel des seize leçons et de leurs valeurs.",
     "Simulation : rédaction, sujets objectifs, composition sur les valeurs prophétiques."],
    "contenu officiel des ateliers indisponible (fascicule 404) — repère composé d'après les chapitres du cours, à remplacer par le contenu officiel."))
L.append(lesson(BOOK, "31917",
    "Entrée d'annexe : notices biographiques des figures de la matière (tarājim).",
    "Leçon 25",
    "تراجم مختصرة للأعلام الواردة في المادة:\n" + bq([
        "١) أم المؤمنين عائشة بنت أبي بكر الصديق (ت 58هـ) — بطلتة الإفك، وصاحبة الفقه والعلم والرواية؛",
        "٢) أم المؤمنين أم سلمة هند بنت أبي أمية (ت 65هـ) — صاحبة المشورة يوم الحديبية؛",
        "٣) أبو بكر الصديق (ت 13هـ) — أول الراشدين، وصاحب الخطبة يوم الوفاة؛",
        "٤) عثمان بن عفان ذو النورين (ت 35هـ) — جامع المصحف؛",
        "٥) علي بن أبي طالب (ت 40هـ) — بطل خيبر، وباب دار العلم؛",
        "٦) جعفر بن أبي طالب (ت 8هـ) — الطيار، شهيد مؤتة؛",
        "٧) خالد بن الوليد (ت 21هـ) — سيف الله المسلول؛",
        "٨) كعب بن مالك الأنصاري (ت 50هـ) — صاحب التوبة، وشاعر الأبيات الرائية؛",
        "٩) معاذ بن جبل (ت 18هـ) — أمين الأمة العلم، وأرسل إلى اليمن؛",
        "١٠) أبو سفيان صخر بن حرب (ت 32هـ) — بعد إسلامه من أهل الفتح المصلحين."]) + "\n" + BAL,
    [("Les notices",
      "Notices biographiques courtes des figures présentes dans la matière : la Mère des croyants ʿĀʾisha bint Abī Bakr (m. 58 H.) — héroïne de l'ifk, faqīha et grande rapporteuse de hadiths ; Umm Salama Hind bint Abī Umayya (m. 65 H.) — la sage conseillère d'al-Ḥudaybiyya ; Abū Bakr al-Ṣiddīq (m. 13 H.) — premier calife bien guidé, auteur de la formule du jour du décès prophétique ; ʿUthmān b. ʿAffān ḏū l-nūrayn (m. 35 H.) — assembleur du muṣḥaf ; ʿAlī b. Abī Ṭālib (m. 40 H.) — héros de Khaybar ; Jaʿfar b. Abī Ṭālib (m. 8 H.) — al-Ṭayyār, martyr de Muʾta ; Khālid b. al-Walīd (m. 21 H.) — l'épée dégainée de Dieu ; Kaʿb b. Mālik al-Anṣārī (m. 50 H.) — protagoniste du repentir et poète ; Muʿādh b. Jabal (m. 18 H.) — le fidèle de la science, envoyé au Yémen ; Abū Sufyān Ṣakhr b. Ḥarb (m. 32 H.) — après sa conversion, du camp de Quraysh aux jours de la conquête."),
     ("La correction documentée",
      "Le livrable IA-4 portait la mort de Khālid b. al-Walīd en 42 H. : corrigé en 21 H. (la date standard des sources — al-Iṣāba, les dictionnaires biographiques). Les notices officielles du manuel seront recopiées à leur disponibilité (fascicule 404).")],
    ["ʿĀʾisha (58 H.), Umm Salama (65 H.), Abū Bakr (13 H.), ʿUthmān (35 H.), ʿAlī (40 H.).",
     "Jaʿfar (8 H.), Khālid (21 H. — corrigé du livrable IA-4 qui portait 42 H.), Kaʿb (50 H.), Muʿādh (18 H.), Abū Sufyān (32 H.).",
     "Chaque notice : la scène du cours où la figure apparaît."],
    "notices officielles du manuel indisponibles (fascicule 404) — notices composées sur les données biographiques fermes ; correction IA-1 : mort de Khālid b. al-Walīd fixée à 21 H. contre 42 H. dans le livrable IA-4."))
L.append(lesson(BOOK, "31918",
    "Entrée d'annexe : la liste des sources et références du livre.",
    "Leçon 26",
    "المصادر المرجعية لدروسنا:\n" + bq([
        "١) سيرة ابن هشام؛",
        "٢) الرحيق المختوم للمباركفوري؛",
        "٣) فقه السيرة النبوية لمحمد الغزالي؛",
        "٤) فقه السيرة للسيد محمد سعيد رمضان البوطي؛",
        "٥) الروض الأنف للسهيلي؛",
        "٦) صحيح البخاري وصحيح مسلم؛",
        "٧) الشمائل المحمدية للترمذي؛",
        "٨) نور اليقين للخضري؛",
        "٩) الإصابة في تمييز الصحابة لابن حجر."]) + "\n" + BAL,
    [("La bibliographie",
      "Références des leçons — celles citées au fil des textes : la Sīra d'Ibn Hishām ; al-Raḥīq al-makhtūm d'al-Mubārakfūrī ; Fiqh al-sīra al-nabawiyya de Muḥammad al-Ghazālī ; Fiqh al-sīra de Muḥammad Saʿīd Ramaḍān al-Būṭī ; al-Rawḍ al-unuf d'al-Suhaylī ; Ṣaḥīḥ al-Bukhārī et Ṣaḥīḥ Muslim ; les Shamāʾil muḥammadiyya d'al-Tirmidhī ; Nūr al-yaqīn d'al-Khuḍarī ; al-Iṣāba fī tamyīz al-ṣaḥāba d'Ibn Ḥajar."),
     ("Le repère officiel",
      "La liste officielle du manuel sera ajustée quand elle sera disponible (fascicule 404) — la liste ci-dessus est celle des ouvrages réellement mobilisés dans la matière.")],
    ["Piliers : Sīra d'Ibn Hishām, ar-Raḥīq, les deux Fiqh al-sīra (al-Ghazālī, al-Būṭī).",
     "Hadith : al-Bukhārī, Muslim ; shamāʾil : al-Tirmidhī.",
     "Biographie : al-Iṣāba d'Ibn Ḥajar ; nūr al-yaqīn d'al-Khuḍarī — liste officielle à recopier."],
    "liste officielle indisponible (fascicule 404) — liste des ouvrages réellement cités dans la matière, à ajuster sur la bibliographie officielle."))
L.append(lesson(BOOK, "31919",
    "Entrée de clôture : la couverture du livre.",
    "Leçon 27",
    "الصفحة الأخيرة مخصصة للغلاف: العنوان، والسلسلة، والمستوى، والشعار، وأسماء المؤلفين، ودار النشر.",
    [("La couverture",
      "Dernière page réservée à la couverture : titre, collection, niveau, logo, auteurs, maison d'édition — éléments à reproduire depuis le document officiel (fascicule 404).")],
    ["Couverture : titre, collection, niveau, logo, auteurs, maison d'édition.",
     "Éléments officiels à recopier depuis le document officiel."],
    "éléments officiels de la couverture indisponibles (fascicule 404) — repère posé, à remplacer par la page de couverture officielle."))

pose_lessons(BOOK, L)
