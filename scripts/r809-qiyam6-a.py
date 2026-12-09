#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R809 — pose A : usul-qiyam-6ep, intro (475) + leçons 476-487 (IA-4 nettoyée).

Nettoyage IA-1 : balises arabes honnêtes (convention taqtit/fikr), mentions françaises
honnêtes, corrections factuelles loguées, rubrique « Ce qu'il faut retenir » (3 items),
réserve de consignation. Aucune invention de contenu.
"""
import json, io, sys

sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r809_qiyam_lib import *  # noqa

BOOK = f"{REPO}/content/books/usul-qiyam-6ep.json"
d = json.load(io.open(BOOK, encoding="utf-8"))
ia4 = json.load(io.open(f"{REPO}/tr-tmp/qiyam6-ia4.json", encoding="utf-8"))
intro = d["intro"]

SRC_HINT = "(portail des Habous hors service, copie locale absente)"
AR_HINT = "يُستبدل من أصل الفصل الوزاري عند توفّره"
FR_HINT = "depuis l'exemplaire papier dès disponibilité"

logs = []
def pose_lecon(doc, corrections, retenir_items):
    s = ia4[doc]
    L = next(x for x in d["lessons"] if x["docId"] == doc)
    ar = clean_ar(s["html"], AR_HINT)
    fr = clean_fr(s["htmlFr"], FR_HINT)
    for old, new in corrections:
        if old in ar:
            ar = ar.replace(old, new)
        elif old in fr:
            fr = fr.replace(old, new)
        else:
            raise AssertionError(f"[{doc}] correction introuvable : {old[:70]}")
        logs.append(f"[{doc}] {old[:44]}… → {new[:44]}…")
    html = f"<h1>{L['titleAr']}</h1>\n{HEAD_AR_LECON}\n{ar}"
    frf = (f"<h1>{L['titleFr']}</h1>\n{head_fr_lecon(SRC_HINT)}\n{fr}\n"
           f"<p>{RESERVES_LECON}</p>\n{retenir(retenir_items)}")
    pose_lesson(d, doc, html, frf)

# -------------------------------------------------------------- 475 : intro
L1 = next(x for x in d["lessons"] if x["docId"] == "pdf-mut23h2z-475")
html = intro["html"]
frf = intro["htmlFr"] + "\n" + retenir([
    "Les valeurs occupent dans la šarīʿa islamique un rang éminent : elles ont dans le Coran et la Sunna des fondements qui rassemblent leurs ramifications et mettent de l'ordre dans leur dispersion.",
    "Ces fondements sont tantôt explicites, avec l'ordre de s'en parer, tantôt allusifs, avec l'effort de les réaliser à travers les commandements et les interdits de Dieu Très-Haut.",
    "Le livre, à la suite des quatrième et cinquième années, expose ces valeurs — de foi, de conduite et d'esthétique — leurs manifestations et leurs effets sur l'individu et la société, pour la réalisation de la vie bonne.",
])
assert "A REMPLACER" not in html and "ﷺ" not in html
pose_lesson(d, "pdf-mut23h2z-475", html, frf)
logs.append("[pdf-mut23h2z-475] corps = présentation canonique du JSON (intro docId 22192) reprise telle quelle + rubrique retenir")

# -------------------------------------------------------------- 476 : الوحدة والاعتصام بالثوابت
pose_lecon("pdf-mut23h2z-476", [
    ("Thématiques ordonnées à la communauté par le verset ?", "Ce que le verset a ordonné à la communauté ?"),
], [
    "L'unité est un fondement de la religion : le verset 103 d'Āl ʿImrān ordonne de s'accrocher tous ensemble à la corde de Dieu et de ne pas se diviser, rappelant la concorde après l'inimitié.",
    "Les constantes — croyance saine, grands cultes de l'islam, grandes valeurs — sont le lien de l'unité ; au-dessus d'elles varient moyens et coutumes selon les intérêts.",
    "Le hadith de l'édifice : le croyant pour le croyant est comme l'édifice dont une partie soutient l'autre ; la dispersion livre la société à l'adversaire.",
])

# -------------------------------------------------------------- 477 : الصلاة
pose_lecon("pdf-mut23h2z-477", [
    ("ما مقصودون الصلاة من الآيتين؟", "ما المقصودان من الصلاة في الآيتين؟"),
    ("ordonnance du temps", "l'ordonnancement du temps"),
    ("Quelles finalités des deux versets ?", "Quelles finalités la prière tient-elle des deux versets ?"),
], [
    "Première finalité de la prière : la liaison avec Dieu — « accomplis la prière pour Ma mention » (Ṭā 14).",
    "Finalités de conduite et purificatrice : elle écarte de l'énormité et du blâmable (al-ʿAnkabūt 45) et expie ce qui est entre elle et le vendredi tant que les grands péchés sont évités (Muslim).",
    "Ses manifestations : recueillement et humilité, ordonnancement du temps, concorde en un seul rang à la mosquée.",
])

# -------------------------------------------------------------- 478 : الحياء
pose_lecon("pdf-mut23h2z-478", [
    ("الحياء: خلق يكتسب به صاحبه حمل النفس على ترك القبيح، ويحفظ منه من مقابح الأقوال والأفعال",
     "الحياء: خلق يضمره صاحبه فيحمله على ترك القبيح، ويحفظ منه من مقابح الأقوال والأفعال"),
    ("امتدح به عبده وابنه صاحب مدين التي مشت به", "امتدح حال ابنة شيخ مدين التي مشت به"),
    ("sauvegardee", "sauvegardée"),
    ("refus des demandes insolentes et du badinage de scandale", "le refus de l'importunité sur les gens et du badinage qui glisse vers le grave"),
], [
    "La pudeur est une branche de la foi et un signe du cœur vivant : « la pudeur n'amène que du bien » (les deux Ṣaḥīḥs).",
    "Le verset 25 de la sourate 28 loue la jeune fille de Madyan : marche pudique et parole bien placée — bienséance alliée à l'intelligence.",
    "Ses manifestations : baisse du regard, parole sans obscénité, couverture de la nudité, retenue en secret comme en public — c'est force et choix, non faiblesse ni peur.",
])

# -------------------------------------------------------------- 479 : الأخوة الإيمانية
pose_lecon("pdf-mut23h2z-479", [
    ("والستر عليه دون الاسقاع", "والستر عليه دون إفشاء"),
    ("أن أوصال المؤمنين كلها تتشد بعضها بعضا", "أن أعضاء المؤمنين يتشد بعضها بعضا"),
    ("فإن هدم صف واحدا هد المجموع", "فإذا هدم صفٌ هدَّ المجموع"),
    ("l'invoquer en absence", "l'invoquer en son absence"),
], [
    "La foi seule établit la fraternité entre ceux que le sang ne réunit pas : « les croyants ne sont que frères » (al-Ḥuǧurāt 10).",
    "Droits du frère : aimer pour lui ce qu'on s'aime, le secourir, le préserver sans médisance, l'invoquer en son absence.",
    "L'édifice du hadith : les membres des croyants se soutiennent ; si un rang tombe, l'ensemble s'écroule.",
])

# -------------------------------------------------------------- 480 : حب الوطن
pose_lecon("pdf-mut23h2z-480", [
    ("«ما أطيبك من بلد وأحبك إلي، ولولا أن أهلك أخرجوني منك ما خرجت» رواه الترمذي وصححه",
     "«والله إنك لخير أرض الله وأحب أرض الله إلى الله، ولولا أن أهلك أخرجوني منك ما خرجت» رواه الترمذي وقال: حديث صحيح"),
    ("le Prophète dit à La Mecque qu'elle est pour lui la meilleure terre et la plus aimée, et qu'il n'en serait pas sorti si ses gens ne l'en avaient pas chassé",
     "le Prophète dit à La Mecque : « par Dieu, tu es la meilleure des terres de Dieu et la plus aimée des terres de Dieu à Dieu — et si mes gens ne m'en avaient pas expulsé, je n'en serais pas sorti »"),
    ("sens originel dans la nature des prophètes, non contraire au tawḥīd", "un sens originel planté dans la nature des prophètes, non contraire au tawḥīd"),
    ("le plus grand lieu en rang", "la plus grande terre en rang"),
], [
    "L'amour de la patrie est licite : Ibrāhīm invoque pour son pays la sécurité et la préservation (Ibrāhīm 35) ; le Prophète aimait La Mecque entre toutes les terres (al-Tirmidhī, sahih).",
    "L'émigration fut obéissance à Dieu, non haine de la terre : le Prophète en fut chassé alors qu'elle lui était la plus chère.",
    "Faces pratiques : invocation pour la sécurité du pays, soin des équipements publics, quête du savoir pour le servir, œuvre pour son bien, réconciliation des siens, mémoire de son histoire.",
])

# -------------------------------------------------------------- 481 : المذهب المالكي
pose_lecon("pdf-mut23h2z-481", [
    ("وقد امتاز مذهبه بلمسة العمل بعمل أهل المدينة، وبإمكانية المسائل على عامة الناس بحسب أحوالهم",
     "وقد امتاز مذهبه بتعديله بالعمل بأهل المدينة، وبسهولة المسائل على عامة الناس بحسب أحوالهم"),
    ("وسبك به قضاؤهم وإفتاؤهم ومدارسهم", "وسلك به قضاؤهم وافتاؤهم ومدارسهم"),
    ("وسط اتساع اختلاف الأجنسة والأعراف", "وسط اتساع اختلاف الأجناس والأعراف"),
    ("وبين إقرارها بحرمة الاجتهاد", "وبين إقرارها بحرية الاجتهاد"),
    ("tissant sa justice, sa fatwa et ses écoles", "tissant son jugement, sa fatwa et ses écoles"),
], [
    "Mālik b. Anas (m. 179), imam de la cité de l'hégire et auteur du Muwaṭṭaʾ ; son école tient compte de la pratique des Médinois et des conditions des gens.",
    "L'école malikite est devenue au Maroc l'école officielle durant des siècles : unité de la fatwa, du jugement et de la référentialité religieuse.",
    "L'attachement à l'école n'exclut pas l'effort d'interprétation : le Livre et la Sunna demeurent la mesure, le divergent mujtahid demeurant excusable.",
])

# -------------------------------------------------------------- 482 : الزكاة
pose_lecon("pdf-mut23h2z-482", [
    ("تجلياتها: دفعها طيبة بها النفس على وجهها، واجتلاب بركتها، وإيصالها لمستحقيها دون منّ",
     "تجلياتها: طيبة النفس ووجهها الحسن بالعطاء، واجتلاب بركتها، وإيصالها لمستحقيها دون منّ"),
    ("وقوام الاقتصاد بالتداول لا بالاحتكار", "وقيام الاقتصاد بالتداول لا بالاحتكار"),
], [
    "La zakāt est un pilier de l'islam (hadith des cinq) : elle purifie l'âme de l'avarice et accroît le bien (al-Tawba 103).",
    "Dans les biens un droit fixé pour le mendiant et le déshérité (al-Ḏāriyāt 19) — elle est le droit du pauvre avant d'être un don libre.",
    "Ses effets : bénédiction du bien, extinction des besoins, rapprochement des cœurs, circulation des richesses contre l'accaparement.",
])

# -------------------------------------------------------------- 483 : القناعة والتعفف
pose_lecon("pdf-mut23h2z-483", [
    ("القناعة ترك المسلم التطلع لما لدى غيره تعليما رب الشخص عليه بالفضل مع نصيبه من الكسب المشروع",
     "القناعة ترك التطلع لما لدى غيره، تعليمًا من رب العباد بالفضل، مع نصيب من الكسب المشروع"),
    ("كرم متبادل وطبقة وتلاوم بلا حقد", "كرم متبادل وتعاون وتلاطف بلا حقد"),
    ("libéralité réciproque dans la société sans haine", "libéralité réciproque, entraide et douceur dans la société sans haine"),
], [
    "Le contentement : agréer son partage avec l'effort pour le licite (al-Nisāʾ 32) ; la pudeur (taʿaffuf) : se tenir loin de la mendicité et de la convoitise.",
    "Le contentement n'est pas l'arrêt du travail : la part est conditionnée à l'acquisition licite.",
    "La vraie richesse est celle de l'âme : « mais la richesse, c'est la richesse de l'âme » (les deux Ṣaḥīḥs).",
])

# -------------------------------------------------------------- 484 : محبة الخير للناس
pose_lecon("pdf-mut23h2z-484", [
    ("محبة الخير للناس ثمرة كالإيمان", "محبة الخير للناس ثمرة كمال الإيمان"),
    ("تجلياتها: نيل محبة العباد بالاجتماع عليهم، والإيثار عند الحاجة", "تجلياتها: المبادرة إلى الخير للناس، والإيثار عند الحاجة"),
    ("Manifestations : se gagner l'affection en réunissant sur soi les gens, les préférer au besoin", "Manifestations : initier le bien à l'égard des gens, les préférer au besoin"),
    ("la miséricorde se répand et rarefie les haines", "la miséricorde se répand et les haines se raréfient"),
], [
    "L'amour du bien pour les gens signe la perfection de la foi : « nul d'entre vous n'a la foi tant qu'il n'aime pour son frère ce qu'il aime pour lui-même » (les deux Ṣaḥīḥs).",
    "Les Anṣār sont loués par Dieu : ils ont préféré autrui à eux-mêmes même dans leur besoin (al-Ḥašr 9).",
    "Ses manifestations : initier le bien, secourir l'affligé, se réjouir de la réussite d'autrui sans envie — le plus haut étant l'amour de leur guidance par le conseil sincère.",
])

# -------------------------------------------------------------- 485 : العدل والمساواة
pose_lecon("pdf-mut23h2z-485", [
    ("والحديث بشر العادلين بالمنابر النور عند الله، وأولهم العدولون في حكمهم وأهليهم وما ولاة الأمور عليهم",
     "والحديث بشّر العادلين بالمنابر من نور عند الله، والذين يعادلون في حكمهم وأهلهم وما ولّوه"),
    ("البغي عن أعظم أضداد العدل، بأن نظلم الناس ونتعدى عليهم", "والبغي هو أعظم أضداد العدل: أن نظلم الناس ونتعدى عليهم"),
    ("برك في عمره", "بركة في عمره"),
    ("bénédiction dans l'âge de l'individu", "bénédiction dans la vie de l'individu"),
], [
    "Dieu commande la justice et la bienfaisance et interdit l'énormité, le blâmable et l'injustice (al-Naḥl 90).",
    "Les justes auront, auprès de Dieu, des pupitres de lumière : justes dans leur jugement, leur famille et leur charge (Muslim).",
    "La justice : rendre chaque droit à son titulaire à la maison et à l'école ; l'égalité : nulle préférence sinon par la piété et l'œuvre.",
])

# -------------------------------------------------------------- 486 : أنشطة (1)
doc = "pdf-mut23h2z-486"
s = ia4[doc]
L = next(x for x in d["lessons"] if x["docId"] == doc)
ar = clean_ar(s["html"], AR_HINT)
fr = clean_fr(s["htmlFr"], "à recopier de l'exemplaire papier dès disponibilité — aucun énoncé inventé")
html = f"<h1>{L['titleAr']}</h1>\n{HEAD_AR_ANACHITA}\n{ar}"
frf = f"<h1>{L['titleFr']}</h1>\n{HEAD_FR_ANACHITA}\n{fr}\n<p>Réserves de consignation : les énoncés exacts des exercices et des situations vivent dans le fascicule papier ; le cadre livré ne comporte aucun énoncé inventé — la séance est à compléter depuis l'original ministériel.</p>\n{retenir([
    'La séance évalue le premier ensemble : unité et constantes, prière et finalités, pudeur, fraternité de foi, amour de la patrie, école malikite, zakāt, contentement et pudeur, amour du bien, justice et égalité.',
    'Méthode : rappel des textes fondateurs et de leurs termes, situations à la balance des valeurs, texte bref réunissant deux valeurs, petit projet de classe.',
    'Les énoncés exacts du fascicule papier restent à recopier — aucun énoncé inventé.',
])}"
pose_lesson(d, doc, html, frf)
logs.append("[pdf-mut23h2z-486] leçon d'activités : cadre seulement, 0 énoncé inventé")

# -------------------------------------------------------------- 487 : العقيدة الأشعرية والتصوف السني
pose_lecon("pdf-mut23h2z-487", [
    ("بلا مبالغة تبلغ حد الإله البشري ولا خرافة", "بلا مبالغة تبلغ حد التأله ولا خرافة"),
    ("وتنفيذ التصوف السني ما تجاوز حد الشريعة من أقوال وأحوال وأوهام، فلا يلحق بأهل السنة من أغال فيه ولا من جرده عن العبادات وأهم العلوم",
     "وينفصل التصوف السني عما تجاوز حد الشريعة من أقوال وأحوال وأوهام، فلا يُلحق بأهل السنة من أغال فيه ولا من جرده عن العبادات والعلوم"),
    ("le soufisme sunnite exclut ce qui excède la Loi parmi dires, états et illusions — n'est pas attaché aux sunnites qui en exagère ni qui le dépouille des cultes et des sciences",
     "le soufisme sunnite se sépare de ce qui excède la Loi parmi dires, états et illusions — ne sont pas comptés parmi les sunnites ceux qui y versent l'excès ni ceux qui le dépouillent des cultes et des sciences"),
], [
    "Le credo ašʿarite (al-Ašʿarī, m. 324) : engagement des textes de la révélation sans déformation ni annulation, avec la transcendance divine — voie médiane, credo généralisé des Maghrébins (parmi ses maîtres : al-Juwaynī, al-Ghazālī).",
    "Le soufisme sunnite : purification des âmes et des mœurs sur la méthode des anciens, joignant la garde du Livre et de la Sunna à la purification de l'intérieur ; drapeaux : al-Junayd (m. 298), al-Ghazālī (m. 505), et au Maroc Zarrūq.",
    "Il exclut aussi bien l'excès au-delà de la Loi que le dépouillement des cultes et des sciences.",
])

# -------------------------------------------------------------- écriture
save_book(d, BOOK)
n_done = sum(1 for x in d["lessons"] if (x.get("htmlFr") or "").strip())
print(f"poses A : slots remplis jusqu'ici = {n_done}/25")
for l in logs:
    print(" ", l)
