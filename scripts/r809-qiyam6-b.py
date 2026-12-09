#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R809 — pose B : usul-qiyam-6ep, leçons 488-499 (IA-4 nettoyée)."""
import json, io, sys

sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r809_qiyam_lib import *  # noqa

BOOK = f"{REPO}/content/books/usul-qiyam-6ep.json"
d = json.load(io.open(BOOK, encoding="utf-8"))
ia4 = json.load(io.open(f"{REPO}/tr-tmp/qiyam6-ia4.json", encoding="utf-8"))

SRC_HINT = "(portail des Habous hors service, copie locale absente)"
AR_HINT = "يُستبدل من أصل الفصل الوزاري عند توفّره"

logs = []
def pose_lecon(doc, corrections, retenir_items):
    s = ia4[doc]
    L = next(x for x in d["lessons"] if x["docId"] == doc)
    ar = clean_ar(s["html"], AR_HINT)
    fr = clean_fr(s["htmlFr"], "depuis l'exemplaire papier dès disponibilité")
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

pose_lecon("pdf-mut23h2z-488", [
    ("وأن يعد ما تقدمه الروح من عبودية", "وأن يستشعر ما يهديه الصيام من روح العبودية لله"),
    ("شرع الله الصيام على خلفاء من سائر العبادات التي تتكلف بدن أو مال",
     "شرع الله الصيام من بين العبادات التي تتكلف بدنًا أو مالًا"),
    ("الجنة: الوقاية كالجن من كالدرع", "الجنة: الوقاية، كالجنِّ ما يُجنّ به كالدرع"),
    ("dire l'adoration qu'il confère", "sentir l'esprit d'adoration qu'il édifie"),
], [
    "La plus grande finalité du jeûne : la piété — « afin que vous craigniez » (al-Baqara 183).",
    "Finalités purificatrice et préventive : pardon de ce qui est passé pour qui jeûne par foi et espoir de la récompense, et « le jeûne est une protection » (les deux Ṣaḥīḥs).",
    "Ses effets : pureté du corps et dressage de l'âme ; dans la société : unanimité sur une adoration datée, fraternité des tables et prières de nuit.",
])

pose_lecon("pdf-mut23h2z-489", [
    ("le squelette de l'hypocrite", "le signe de l'hypocrite"),
    ("l'apaissement des cœurs", "l'apaisement des cœurs"),
], [
    "Dieu ordonne de rendre les dépôts à leurs ayants droit et de juger avec justice (al-Nisāʾ 58) — l'amāna est la base de l'ordre social.",
    "Le hadith lie trahison de l'amāna, mensonge et rupture de promesse : les trois grands signes de l'hypocrisie (les deux Ṣaḥīḥs).",
    "Champs de l'amāna : biens et dépôts, secrets confiés, charges et responsabilités — de la confiance en l'homme dépend la paix des cœurs.",
])

pose_lecon("pdf-mut23h2z-490", [
    ("النصيحة صمام الدين", "النصيحة عين الدين"),
    ("l'offre d'affection sincère", "l'expression d'une affection sincère"),
    ("ses destinaires", "ses destinataires"),
    ("l'affection du bien en étant la matière", "l'affection du bien en est la matière"),
    ("la mutualisation du bien", "l'échange du bienfaisant conseil"),
], [
    "« La religion c'est la naṣīḥa » — pour Dieu, Son livre, Son messager, les guides des musulmans et leur masse (Muslim).",
    "Le verset 71 d'al-Tawba fait des croyants des alliés commandant le convenable et interdisant le blâmable — la naṣīḥa en est la voie.",
    "Bienséances du conseiller : sincérité pour Dieu, douceur, absence de blessure, retenue au doute sur l'utilité du conseil.",
])

pose_lecon("pdf-mut23h2z-491", [
    ("وحد النبي صلى الله عليه وسلم المسلم حقا", "حدّ النبي صلى الله عليه وسلم المسلمَ حقًّا"),
    ("occupation de leurs membres à rénover et œuvrer", "permettant à ses membres de bâtir et d'œuvrer"),
    ("en tous ses degrés : tous les rangs et racines de la Loi", "tous ensemble : tous les rangs de la Loi et ses racines"),
], [
    "« Entrez tous dans la paix » (al-Baqara 208) : l'ordre de concorde garant des sangs et des biens, à l'écart des pas du Diable.",
    "« Le musulman est celui dont les musulmans sont saufs de sa langue et de sa main » (les deux Ṣaḥīḥs).",
    "Faces de la diffusion de la paix : salutation, absence d'hostilité de langue et de main, non-nuisance du voisin — au plus large, justice et coopération au bien.",
])

pose_lecon("pdf-mut23h2z-492", [
    ("أهل الولاية والاعتبار", "أهل الولاية والأمر"),
    ("والاعتناء بشعائر الدين حراسة وإقامة كالجوامع والمحاريب والتأذين على رؤوس الأشهاد",
     "والاعتناء بشعائر الدين حراسةً وإقامةً، كالجوامع والمحاريب، والإذان الجهر على رؤوس الأشهاد"),
], [
    "Le verset 59 d'al-Nisāʾ ordonne l'obéissance à Dieu, au Messager et aux dépositaires de l'autorité, et de rapporter le litige à Dieu et au Messager.",
    "L'obéissance est conditionnée à la conformité à la Loi : « point d'écoute ni d'obéissance dans la désobéissance » (les deux Ṣaḥīḥs).",
    "La Commanderie des croyants au Maroc : garde de la religion et de ses constantes (credo ašʿarite, école malikite, soufisme sunnite) et soin des rites — unité de la référentialité religieuse.",
])

pose_lecon("pdf-mut23h2z-493", [
    ("وومغفرة الذنوب", "ومغفرة الذنوب"),
    ("صفاء النفس ورجعها كيوم ولدت", "صفاء النفس ورجوعه كيوم ولدته أمه"),
], [
    "Grande finalité du ḥaǧǧ : la servitude pure — « Me voici, ô Dieu, me voici » — dans un rassemblement d'utilités religieuses et d'ici-bas (al-Ḥaǧǧ 27-28).",
    "Éducation de la conduite : ni mauvaise parole, ni péché, ni dispute dans le pèlerinage (al-Baqara 197).",
    "Annonce du hadith : qui accomplit le pèlerinage sans mauvaise parole ni péché revient comme au jour où sa mère l'a mis au monde (al-Bukhārī).",
])

pose_lecon("pdf-mut23h2z-494", [
    ("ومن جملة الشهود على الناس ما يتيه بأصل الاعتدال: لا الجفاء عن الرحمة بالدين ولا الإغراق فيه حتى يكلف نفسه فوق طاقته — وقد ذم النبي صلى الله عليه وسلم المتنطعين وبشر بهلاك عمق التكلف",
     "ومن جملة الشهادة على الناس القيام على أصل الاعتدال: لا الجفاء حتى تُترك الرحمة بالدين، ولا الإغراق فيه حتى يُكلَّف النفس فوق طاقتها — وقد ذم النبي صلى الله عليه وسلم المتنطعين وبشّر بهلاكهم"),
    ("سلامته من الهلاك المديد والوسواس", "سلامته من الهلاك والوسواس"),
    ("الوسط: الخيار والعدل المتجنب عن طرفي الإفراط والتفريط", "الوسط: الخيار والعدل، منزّل بين طرفي الإفراط والتفريط"),
    ("la médianité découle la témoignage sur les gens", "le témoignage sur les gens découle de la médianité"),
    ("ni la sécheresse sans miséricorde", "ni la sécheresse dénuée de miséricorde"),
], [
    "« Ainsi Nous avons fait de vous une communauté médiane » (al-Baqara 143) : le milieu désigne chez les anciens le choisi et le plus juste entre deux bords.",
    "« Périssent les outranciers » (Muslim) : blâme de l'affectation qui impose à l'âme au-delà de sa capacité.",
    "Champs de la médianité : croyance sans excès ni carence, adoration sans lassitude ni abandon, relations sans dissipation ni avarice, parole sans rudesse ni fadeur feinte.",
])

pose_lecon("pdf-mut23h2z-495", [
    ("«من لا يرحم الناس لا يرحمه الله»", "«من لا يرحم لا يرحمه الله»"),
    ("والثاني حذر من سلم الرحمة يحرمانه", "والثاني حذر من سلب الرحمة: فمحرومها محروم"),
    ("رحمة الله به في الآخرة لإرثه بينه وبين الناس في الدنيا", "رحمة الله به في الآخرة لرحمته للناس في الدنيا"),
    ("en héritage de celle d'ici-bas", "en retour de sa miséricorde d'ici-bas"),
    ("la haine rarefie", "les haines se raréfient"),
], [
    "Les croyants : durs contre les incrédules, miséricordieux entre eux (al-Fatḥ 29) — la force et la miséricorde s'équilibrent.",
    "« Les miséricordieux, le Tout-Miséricordieux les prend en miséricorde » (Abū Dāwūd, al-Tirmidhī) ; « qui ne prend pas les gens en miséricorde, Dieu ne le prend pas en miséricorde » (les deux Ṣaḥīḥs).",
    "Manifestations : tendresse au petit, respect du grand, secours à l'affligé, douceur au serviteur et à l'animal.",
])

pose_lecon("pdf-mut23h2z-496", [
    ("ولا يراد تشريفه عليها لعموم", "ولا يراد إظهارها للعموم"),
    ("الاستئذان: التأهب بدخول بيت الغير بعد سؤال الإذن والسلام", "الاستئذان: طلب الإذن قبل دخول بيت الغير مع السلام"),
    ("وحذر حديث الجار من أذية الجار", "وحذّر الحديث من أذية الجار"),
    ("وترك اقتفاء الآثار خلف الغيب", "وترك اقتفاء آثار الناس في الغيبة"),
    ("réserve des frontières entre familles", "la préservation des frontières entre familles"),
    ("apaissement des foyers", "l'apaisement des foyers"),
], [
    "Le verset 27 d'al-Nūr interdit d'entrer dans les demeures d'autrui avant demande d'entrée et salut ; « la demande d'entrée n'est instituée qu'à cause du regard ».",
    "« Ne vous espionnez pas » (al-Ḥuǧurāt 12) : suivre les défauts des gens et tendre l'oreille sont interdits.",
    "Bienséances : demander trois fois puis se retirer, saluer les occupants, baisser le regard aux portes, ne pas interroger pour embarrasser sur les secrets d'autrui.",
])

# -------------------------------------------------------------- 497 : أنشطة (2)
doc = "pdf-mut23h2z-497"
s = ia4[doc]
L = next(x for x in d["lessons"] if x["docId"] == doc)
ar = clean_ar(s["html"], AR_HINT)
fr = clean_fr(s["htmlFr"], "à recopier de l'exemplaire papier dès disponibilité — aucun énoncé inventé")
html = f"<h1>{L['titleAr']}</h1>\n{HEAD_AR_ANACHITA}\n{ar}"
frf = f"<h1>{L['titleFr']}</h1>\n{HEAD_FR_ANACHITA}\n{fr}\n<p>Réserves de consignation : les énoncés exacts des exercices et des situations vivent dans le fascicule papier ; le cadre livré ne comporte aucun énoncé inventé — la séance est à compléter depuis l'original ministériel.</p>\n{retenir([
    'La séance évalue le second ensemble : finalités du jeûne, fidélité et responsabilité, conseil sincère, sécurité et paix, Commanderie des croyants, pèlerinage, médianité et modération, miséricorde mutuelle, respect de la vie privée.',
    'Méthode du premier ensemble : rappel des textes et de leurs termes, situations à la balance des valeurs, texte bref réunissant deux valeurs, petit projet de classe.',
    'Les énoncés exacts du fascicule papier restent à recopier — aucun énoncé inventé.',
])}"
pose_lesson(d, doc, html, frf)
logs.append("[pdf-mut23h2z-497] leçon d'activités : cadre seulement, 0 énoncé inventé")

# -------------------------------------------------------------- 498 : المصادر والمراجع
doc = "pdf-mut23h2z-498"
s = ia4[doc]
L = next(x for x in d["lessons"] if x["docId"] == doc)
ar = clean_ar(s["html"], "يُستبدل من المذكرة الوزارية الرسمية عند توفّرها")
fr = clean_fr(s["htmlFr"], "à substituer par les éditions de la note ministérielle dès disponibilité")
html = f"<h1>{L['titleAr']}</h1>\n{HEAD_AR_MASADIR}\n{ar}"
frf = (f"<h1>{L['titleFr']}</h1>\n{HEAD_FR_MASADIR}\n{fr}\n"
       f"{retenir([
           'Textes fondateurs : muṣḥaf marocain (Warš de Nāfiʿ), Ṣaḥīḥ al-Bukhārī (m. 256), Ṣaḥīḥ Muslim (m. 261), Jāmiʿ al-Tirmidhī (m. 279), Sunan Abī Dāwūd (m. 275).',
           "Références de la tradition marocaine : le Muwaṭṭaʾ de Mālik (m. 179), Iḥyāʾ ʿulūm al-dīn d'al-Ghazālī (m. 505), Šarāʾiʿ al-taṣawwuf de Zarrūq al-Fāsī (m. 899).",
           'La liste ministérielle exacte (éditions, pages) reste à confronter et à substituer depuis la note officielle — la liste livrée sert de sources de travail assurées.',
       ])}")
pose_lesson(d, doc, html, frf)

# -------------------------------------------------------------- 499 : فهرس الموضوعات
doc = "pdf-mut23h2z-499"
s = ia4[doc]
L = next(x for x in d["lessons"] if x["docId"] == doc)
ar = clean_ar(s["html"], "يُقابَل بفهرس الفصل الوزاري عند توفّر الأصل")
fr = clean_fr(s["htmlFr"], "à confronter dès disponibilité du fascicule")
html = f"<h1>{L['titleAr']}</h1>\n{HEAD_AR_FAHRES}\n{ar}"
frf = (f"<h1>{L['titleFr']}</h1>\n{HEAD_FR_FAHRES}\n{fr}\n"
       f"{retenir([
           "L'index couvre les deux ensembles de valeurs du livre et les deux séances d'activités.",
           'Il reprend les constantes religieuses marocaines : Commanderie des croyants, école malikite, credo ašʿarite et soufisme sunnite.',
           "L'index imprimé officiel reste à confronter dès la disponibilité du fascicule.",
       ])}")
pose_lesson(d, doc, html, frf)

# -------------------------------------------------------------- écriture
save_book(d, BOOK)
n_done = sum(1 for x in d["lessons"] if (x.get("htmlFr") or "").strip())
print(f"poses B : livre usul-qiyam-6ep rempli = {n_done}/25")
for l in logs:
    print(" ", l)
