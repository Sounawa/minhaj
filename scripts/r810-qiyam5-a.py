#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R810 — pose A : usul-qiyam-5ep, intro (200) + التوزيع (201) + leçons 202-213 (IA-4 nettoyée).

Conventions r809 : balises arabes honnêtes (« — A REMPLACER »), mentions françaises
honnêtes, corrections factuelles loguées, rubrique « Ce qu'il faut retenir » (3 items).
Intro 200 : corps canonique du JSON (intro docId 22185) — la copie IA-4 omettait la
table des matières malgré son annotation « verbatim » (ratio 0,78), on préfère l'original.
التوزيع 201 : cadre honnête seulement — AUCUNE répartition déduite proposée.
"""
import json, io, sys

sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r809_qiyam_lib import *  # noqa

BOOK = f"{REPO}/content/books/usul-qiyam-5ep.json"
d = json.load(io.open(BOOK, encoding="utf-8"))
ia4 = json.load(io.open(f"{REPO}/tr-tmp/qiyam5-ia4.json", encoding="utf-8"))
intro = d["intro"]

SRC_HINT = "(scan local content/textbooks-src/usul-qiyam-5ep.pdf, sans couche texte)"
AR_HINT = "يُقابَل بالفصل الوزاري ويُستبدل نصُّه عند توفّره"
FR_HINT = "depuis le fascicule officiel (scan local acquis 29/11, sans couche texte)"

logs = []
def pose_lecon(doc, corrections, retenir_items):
    s = ia4[doc]
    L = next(x for x in d["lessons"] if x["docId"] == doc)
    ar = clean_ar(s["html"], AR_HINT)
    fr = clean_fr(s["htmlFr"], "depuis le fascicule officiel dès extraction")
    for old, new in corrections:
        if old in ar:
            ar = ar.replace(old, new)
        elif old in fr:
            fr = fr.replace(old, new)
        else:
            raise AssertionError(f"[{doc}] correction introuvable : {old[:70]}")
        logs.append(f"[{doc}] {old[:40]}… → {new[:40]}…")
    html = f"<h1>{L['titleAr']}</h1>\n{HEAD_AR_LECON}\n{ar}"
    frf = (f"<h1>{L['titleFr']}</h1>\n{head_fr_lecon(SRC_HINT)}\n{fr}\n"
           f"<p>{RESERVES_LECON}</p>\n{retenir(retenir_items)}")
    pose_lesson(d, doc, html, frf)

# -------------------------------------------------------------- 200 : intro
html = intro["html"]
frf = intro["htmlFr"] + "\n" + retenir([
    "Le manuel relie l'apprenant, dès les premières étapes de l'étude, aux fondements des valeurs de foi (īmāniyya), morales (ḫuluqiyya), sociales (iǧtimāʿiyya) et esthétiques (ǧamāliyya) que renferment le Livre de Dieu et la Sunna de Son Prophète.",
    "Armature des leçons : objectifs cognitifs, habilitaires et comportementaux ; mise en route ; assise textuelle par versets et hadiths ; gloses lexicales ; questions d'aide ; exposé et analyse ; questions d'évaluation.",
    "L'espéré du livre : affermir le lien au Coran et à la Sunna par mémorisation, compréhension et œuvre, pour hériter la rectitude et la parure des stations de la certitude.",
])
assert "A REMPLACER" not in html
pose_lesson(d, "pdf-mut23h2t-200", html, frf)
logs.append("[pdf-mut23h2t-200] corps = présentation canonique du JSON (intro docId 22185) ; copie IA-4 rejetée (omission de la table des matières malgré l'annotation « verbatim », ratio 0,78)")

# -------------------------------------------------------------- 201 : التوزيع (cadre honnête seulement)
doc = "pdf-mut23h2t-201"
L = next(x for x in d["lessons"] if x["docId"] == doc)
ar_cadre = ("<p>يرتب هذا الكشفُ دروسَ المادة على السنة الدراسية بوحدتيها من قيم الكتاب، وسوقَي أنشطة "
            "التقويم والدعم، على تفصيل الكشف الرسمي بالأسابيع والساعات — المُستبدَل من الفصل الوزاري "
            "عند توفّره دون أي اقتراح مُستدلّ.</p>")
fr_cadre = ("<p>Le présent tableau répartit les leçons de la matière sur l'année scolaire — ses deux "
            "ensembles de valeurs et ses deux séances d'activités — selon le tableau officiel, semaine "
            "par semaine. Aucune répartition déduite n'est proposée ici : le tableau officiel reste à "
            "recopier depuis le fascicule (scan local sans couche texte).</p>")
html = f"<h1>{L['titleAr']}</h1>\n{HEAD_AR_TAWZIH}\n{ar_cadre}"
frf = f"<h1>{L['titleFr']}</h1>\n{HEAD_FR_TAWZIH}\n{fr_cadre}\n{retenir([
    'La page du livre porte la répartition hebdomadaire et périodique des leçons établie par le ministère pour l\'organisation de l\'année scolaire.',
    'Le tableau officiel, semaine par semaine, reste à recopier depuis le fascicule (scan local sans couche texte) — aucune répartition déduite n\'est proposée.',
    'L\'enseignant s\'y règle pour les deux ensembles de leçons et les deux séances d\'activités du livre.',
])}"
pose_lesson(d, doc, html, frf)
logs.append("[pdf-mut23h2t-201] التوزيع : cadre honnête seulement, tableau déduit par IA-4 NON intégré (consigne IA-4 : « ne pas l'intégrer avant vérification »)")

# -------------------------------------------------------------- 202 : أسماء الله الحسنى
pose_lecon("pdf-mut23h2t-202", [
    ("الإلحاد: الميل عن صراطها بحرفها عن مواضعها أو سبها", "الإلحاد: الميل عن حقها في الأسماء بألفاظ لا تليق بها أو سبّها"),
], [
    "À Dieu les beaux noms : « invoquez-Le par eux et délaissez ceux qui dévient dans Ses noms » (al-Aʿrāf 180).",
    "« Dieu a quatre-vingt-dix-neuf noms, cent moins un ; quiconque les recense entre au Paradis » (les deux Ṣaḥīḥs) — recenser : mémoriser, comprendre, mettre en œuvre.",
    "Connaître les noms est la plus noble connaissance : elle éduque l'adoration par crainte et amour et préserve des déviations.",
])

# -------------------------------------------------------------- 203 : علو الهمة
pose_lecon("pdf-mut23h2t-203", [
    ("أن يعالج نفسه على الاستعانة بالله وترك العجز", "أن يربّي نفسه على الاستعانة بالله وترك العجز"),
    ("والصبر على المشاق دون اليأس وأعظم القعود عن العمل", "والصبر على المشاق دون يأس، والبعد عن القعود عن العمل"),
    ("انطلاقه في عالم العظائم بدل الصغائر والقناعة الدائمة بعون الله", "انطلاقه في عالم العظائم بدل الصغائر، وثقته الدائمة بعون الله"),
], [
    "La noblesse d'aspiration : l'effort sincère vers les grandes œuvres licites — mémoriser le Coran, quêter le savoir, servir la religion.",
    "« Consulte-les… puis quand tu as résolu, place ta confiance en Dieu » (Āl ʿImrān 159) ; « mets ton zèle à ce qui te profite… et ne fais pas acte d'impuissance » (Muslim).",
    "Ses effets : le passage des menus soins aux grandes œuvres, la certitude de l'aide divine, une élite animant la société aux projets utiles.",
])

# -------------------------------------------------------------- 204 : التكافل
pose_lecon("pdf-mut23h2t-204", [
    ("وأسبابه الإبلاغ عن الحاجات والاستعداد لسدها", "ومبادرته بالإبلاغ عن الحاجات والاستعداد لسدها"),
    ("appel aux besoins et préparation à les combler", "l'initiative du signalement des besoins et l'apprêt à les combler"),
], [
    "La solidarité : le fort pour le faible, le riche pour le pauvre — « les croyants et croyantes sont alliés les uns des autres » (al-Tawba 71).",
    "L'analogie du corps : si un membre se plaint, tout le corps se joint à sa veillée et sa fièvre (les deux Ṣaḥīḥs).",
    "Ses formes : garde de l'orphelin, nourriture du pauvre, visite du malade, œuvres de bienfaisance et habous, zakāt régulière.",
])

# -------------------------------------------------------------- 205 : التنظيم والتخطيط
pose_lecon("pdf-mut23h2t-205", [
    ("وسياسة المواعيد على النظام", "وضبط المواعيد على النظام"),
    ("حسه بجدية المواطن وإنتاجه ونظمه المحكم كما جاء في نظم المجتمع الأول", "حس المواطن بجدية العمل، وإنتاجه، ونظامه المحكم كما جاء في نظم المجتمع الأول"),
    ("le sens du sérieux du citoyen, sa production et ses règles comme dans la société première", "le sens du sérieux du citoyen, sa production et son ordre ferme"),
], [
    "L'organisation et la planification sont une mentalité islamique : concertation puis résolution avec confiance en Dieu, préparation de la force.",
    "L'hégire fut un plan serré : guide loué, ʿAlī couché dans la couche du Prophète, vivres préparés chez Asmāʾ (rapporté par les auteurs de la sīra).",
    "Ses manifestations : ordre du temps, plan avec alternative, préparation des examens, gradation des tâches, rigueur des rendez-vous.",
])

# -------------------------------------------------------------- 206 : الرحمن الرحيم السلام الحليم
pose_lecon("pdf-mut23h2t-206", [
    ("والحليم تمهل العظيم بكونه لا يعجل بالعقوبة رغم كمال قدرته؛ ما يدعو المسلم لترك الجزع والاستثمار في رحمة الله",
     "والحليم لا يعجل بالعقوبة رغم كمال قدرته؛ ما يدعو المسلم لترك الجزع والرجاء في رحمة الله"),
    ("invitant à fuir l'affolement et à investir dans la miséricorde divine", "invitant à fuir l'affolement et à espérer en la miséricorde divine"),
], [
    "Quatre noms : al-Raḥmān — miséricorde englobant toute créature ; al-Raḥīm — miséricorde pour les croyants ; al-Salām — exempt de tout défaut, dispensateur de paix ; al-Ḥalīm — qui ne s'empresse pas de punir malgré Sa puissance.",
    "Adorer par les noms : miséricorde aux créatures à l'imitation du Miséricordieux, diffusion de la paix, magnanimité sous le pouvoir, espérance dans le pardon.",
    "Effets : douceur du cœur, amabilité des mœurs, société où la sécurité déborde et où l'on pardonne les travers.",
])

# -------------------------------------------------------------- 207 : الجد في العمل وإتقانه
pose_lecon("pdf-mut23h2t-207", [
    ("فيديولوجيا الإسلام جعلت العمل عبادة؛ فماذا يريد الله من عملك؟", "جعل الإسلام العملَ عبادة؛ فماذا يريد الله من عملك؟"),
    ("الإتقان: المحكم لحبك الشيء بتفصيل صالح حتى كماله", "الإتقان: إحكام الشيء وتتميمه على أحسن وجه"),
    ("نظرة الرب: العمل المراقب عند الله لا عند الناس فقط", "نظرة الرب: أن العمل واقعٌ عند الله لا عند الناس فقط"),
    ("الجد في الإسلام نظره للعمل على أنه عبادة يصير بها فاعلها عاملا يعلم الله عمله — شرف العمل لا قبحه؛ والإتقان كمال العمل يتكلم الله محبته — فالرسول علمنا أن الإتقان محبوب إلهي وليس عادات",
     "الجد في الإسلام نظرٌ للعمل على أنه عبادة يعلم اللهُ عملَ فاعلها — شرفُ العمل لا قبحه؛ والإتقان كمال العمل أحبّه الله — فالرسول علّمنا أن الإتقان محبوب إلهي وليس عادة"),
    ("نيل سعته بإرضاء عمله مراقبة الله", "نيل سعته بإحسان عمله ومراقبة الله له"),
    ("la perfection est l'achèvement de l'œuvre dont Dieu aime la perfection", "la perfection est l'achèvement de l'œuvre — Dieu en aime la perfection"),
    ("plaisir doublé par la satisfaction de la surveillance divine", "le succès par l'agrément de son œuvre sous la surveillance divine"),
], [
    "« Œuvrez — Dieu verra votre œuvre, Son messager et les croyants aussi » (al-Tawba 105) : l'œuvre est devant Dieu, non devant les gens seuls.",
    "« Dieu aime que quiconque d'entre vous fait une œuvre la perfectionne » (al-Bayhaqī, Šuʿab al-īmān).",
    "Manifestations : sincérité en tout, devoirs à leur temps, étude diligente, refus de la fraude aux examens et au négoce, entraînement sérieux au métier d'avenir.",
])

# -------------------------------------------------------------- 208 : التعاون على البر والتقوى
pose_lecon("pdf-mut23h2t-208", [
    ("والنبي بين بشراء الله لمن كان في حاجة أخيه", "وبشّر النبي صلى الله عليه وسلم من كان في حاجة أخيه بأن الله في حاجته"),
    ("والتمازج بلا تفوق ولا كسل", "والاجتهاد بلا تفوق ولا كسل"),
    ("le Prophète a annoncé l'achat par Dieu de qui est au besoin de son frère", "l'annonce prophétique : Dieu est au besoin de qui est au besoin de son frère"),
], [
    "« Coopérez dans le bien et la piété et ne coopérez pas au péché et à l'injustice » (al-Māʾida 2) — la règle de la licéité de l'entraide.",
    "« Qui est au besoin de son frère, Dieu est à son besoin » (les deux Ṣaḥīḥs).",
    "Ses formes : entraide scolaire, partage des tâches à la maison, travail collectif aux mosquées et institutions, secours mutuel dans les épreuves et le logement.",
])

# -------------------------------------------------------------- 209 : سعة الصدر وسلامته
pose_lecon("pdf-mut23h2t-209", [
    ("وروي في الصحيحين أن النبي صلى الله عليه وسلم أهله أهل الطائف يوم هجموه",
     "وروي في الصحيحين أن النبي صلى الله عليه وسلم عاين أهل الطائف فآذوه يوم هجموه"),
    ("سعة الصدر أعظم صدور تمام النبوة", "سعة الصدر من أعلام تمام النبوة"),
    ("سعة صدره لا تلين فيه ولا جبن بل ثبات مع التروي في الحق", "سعة صدره لا ضعف فيها ولا جبن، بل ثبات مع التروي في الحق"),
    ("الصبر على مواقف أبناء جلدتنا", "الصبر على أذى الناس"),
    ("راحة القلب وأمان يتناوب فيه بدينه", "راحة القلب والأمان في دينه"),
    ("recherche de leur bienfait", "recherche de ce qui fait leur bien"),
], [
    "« C'est par miséricorde de Dieu que tu fus doux avec eux » (Āl ʿImrān 159) : la douceur retient les gens autour du guidage.",
    "Au Ṭāʾif, l'ange des montagnes propose d'écraser les deux masses : « j'espère plutôt que Dieu fera sortir de leurs reins qui adorera Dieu seul sans rien Lui associer » (les deux Ṣaḥīḥs).",
    "La largeur d'esprit n'est ni faiblesse ni lâcheté : fermeté avec réflexion sur le vrai, patience sur les fautes des gens, voile sur les erreurs des amis et voisins.",
])

# -------------------------------------------------------------- 210 : العليم الرقيب السميع البصير
pose_lecon("pdf-mut23h2t-210", [
    ("﴿إِنَّهُ هُوَ السَّمِيعُ الْبَصِيرُ﴾، وقال", "﴿إِنَّهُ هُوَ السَّمِيعُ الْبَصِيرُ﴾ (الإسراء 1)، وقال"),
    ("حسن الظن بالله والتوكل على علمه الشامل وحفظ الدعاء وعدم خيانة العين واليد والسر في الخلوات والحرص على الصدق مع النفس قبل الناس",
     "حسن الظن بالله، والتوكل على علمه الشامل، والحفظ في الدعاء، وعدم خيانة العين واليد والسر في الخلوات، والحرص على الصدق مع النفس قبل الناس"),
], [
    "« Craignez Dieu… Dieu est sur vous Vigilant » (al-Nisāʾ 1) : science enveloppante, vigilance constante, ouïe et vue absolues à qui rien n'échappe.",
    "L'excellence : « adorer Dieu comme si tu Le voyais — si tu ne Le vois pas, Lui te voit » (les deux Ṣaḥīḥs, hadith de Jibrīl).",
    "Ses effets : la conscience de la surveillance divine — non la peur des regards des gens — préserve de petits et grands péchés, en secret comme en public.",
])

# -------------------------------------------------------------- 211 : البذل والعطاء
pose_lecon("pdf-mut23h2t-211", [
    ("منازل البر لا تنال حتى تقود النفقة من المحبوبات", "منازل البر لا تُنال حتى تُنفق من المحبوبات"),
    ("وحقيقة السخاء لا النظرة لكمية المال", "وحقيقة السخاء ليست في النظرة لكمية المال"),
    ("نقاء ماله ونفسه من الشح ودخول رحمتهم برحمة الله", "نقاء ماله ونفسه من الشح، ونيل رحمته برحمة الله"),
    ("وجود أدواته مع الفقير لا الاستغناء", "ومجالسة الفقير بلا استغناء"),
], [
    "« Vous n'atteindrez pas la piété avant de dépenser de ce que vous aimez » (Āl ʿImrān 92).",
    "Les pieux nourrissent le pauvre, l'orphelin et le captif « pour la face de Dieu, sans désirer salaire ni gratitude » (al-Insān 8-9).",
    "« L'aumône ne diminue jamais une fortune » (Muslim) : le don porte sur le bien, le temps et l'effort — habous, prêt, présent aux proches.",
])

# -------------------------------------------------------------- 212 : التنافس في الخير
pose_lecon("pdf-mut23h2t-212", [
    ("ولا حسد أسود لاكن بالتمني لمثل فضلهم بعيدا عن الرغبة في زواله", "ولا حسد أسود، لكن بالتمني لمثل فضلهم بعيدًا عن الرغبة في زواله"),
    ("les pieux dans la délice, sur les lits regardant, reconnaissant à leurs visages l'éclat de la délice",
     "les pieux dans le bonheur, sur les lits regardant, reconnaissant à leurs visages l'éclat du bonheur"),
    ("ce qui mène à la délice éternelle", "ce qui mène à la félicité éternelle"),
], [
    "« Et c'est à cela que doivent rivaliser les rivaux » (al-Muṭaffifīn 26) ; « hâtez-vous vers un pardon de votre Seigneur » (al-Ḥadīd 21).",
    "« Point d'envie sinon en deux » : la fortune consumée dans le vrai, la sagesse appliquée et enseignée (les deux Ṣaḥīḥs).",
    "L'émulation licite : désirer pour soi une faveur pareille sans souhaiter sa disparition chez autrui — c'est la ġibṭa, non l'envie noire.",
])

# -------------------------------------------------------------- 213 : طلاقة الوجه
pose_lecon("pdf-mut23h2t-213", [
    ("وترك العبوس والداخلة بملامح متجمدة أو متكلفة", "وترك العبوس والدخول بملامح متجمدة أو متكلفة"),
], [
    "« Quand vous êtes salués d'une salutation, saluez d'une meilleure ou rendez-la » (al-Nisāʾ 86).",
    "« Ton sourire au visage de ton frère t'est une aumône » (al-Tirmidhī d'Abū Dharr, qu'il a rendu bon).",
    "La sérénité du visage : faible coût, haut prix — elle répand les bonnes manières et fait fondre la rudesse.",
])

# -------------------------------------------------------------- écriture
save_book(d, BOOK)
n_done = sum(1 for x in d["lessons"] if (x.get("htmlFr") or "").strip())
print(f"poses A (5ep) : slots remplis = {n_done}/26")
for l in logs:
    print(" ", l)
