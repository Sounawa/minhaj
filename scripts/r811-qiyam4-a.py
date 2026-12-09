#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R811 — pose A : usul-qiyam-4ep, intro (30) + leçons 31-42 (IA-4 nettoyée).

Nettoyage IA-1 : balises arabes honnêtes (convention taqtit/fikr), mentions françaises
honnêtes, corrections factuelles loguées, rubrique « Ce qu'il faut retenir » (3 items),
réserve de consignation. Aucune invention de contenu.
"""
import json, io, sys

sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r809_qiyam_lib import *  # noqa

BOOK = f"{REPO}/content/books/usul-qiyam-4ep.json"
d = json.load(io.open(BOOK, encoding="utf-8"))
ia4 = json.load(io.open(f"{REPO}/tr-tmp/qiyam4-ia4.json", encoding="utf-8"))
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

# -------------------------------------------------------------- 30 : intro
L1 = next(x for x in d["lessons"] if x["docId"] == "pdf-mut23h2n-30")
html = intro["html"]
frf = intro["htmlFr"] + "\n" + retenir([
    "Les valeurs occupent dans la šarīʿa islamique un rang élevé : elles ont dans le Coran et la Sunna des fondements qui rassemblent leurs ramifications et mettent de l'ordre dans leur dispersion.",
    "Ces fondements sont tantôt énoncés explicitement, avec l'ordre de s'en parer, tantôt visés allusivement, avec l'effort de les réaliser à travers les commandements et les interdits de Dieu Très-Haut — d'où la nécessité de sonder les textes pour dégager ces valeurs et les classer en valeurs de foi, de conduite et d'esthétique.",
    "À la suite des quatrième et cinquième années, le livre expose ces valeurs, leurs manifestations, leurs finalités et leurs effets sur l'individu et la société pour la réalisation de la vie bonne, avec des activités éducatives qui aident l'apprenant à construire, affermir et mobiliser ses apprentissages.",
])
assert "A REMPLACER" not in html and "ﷺ" not in html
pose_lesson(d, "pdf-mut23h2n-30", html, frf)
logs.append("[pdf-mut23h2n-30] corps = présentation canonique du JSON (intro docId 22184) reprise telle quelle + rubrique retenir")

# -------------------------------------------------------------- 31 : مراتب الدين
pose_lecon("pdf-mut23h2o-31", [], [
    "La religion compte trois degrés ordonnés dans le hadith de Jibrīl (les deux Ṣaḥīḥs) : l'islam, la foi et l'excellence.",
    "L'islam est l'acte des membres en cinq piliers ; la foi le pacte du cœur en six piliers ; l'excellence la perfection des deux — adorer Dieu comme si tu Le voyais.",
    "Qui atteint l'excellence a sa foi accomplie et son islam parfait.",
])

# -------------------------------------------------------------- 32 : الصبر
pose_lecon("pdf-mut23h2o-32", [], [
    "La patience retient l'âme de l'affolement, la porte à l'obéissance et l'éloigne du péché — trois degrés : dans l'obéissance, loin du péché, sous les décrets douloureux.",
    "« Cherchez secours dans la patience et la prière » (al-Baqara 153) ; aux patients : prières de leur Seigneur, miséricorde et guidée (al-Baqara 155-157).",
    "Étonnante l'affaire du croyant : gratitude dans l'aisance, patience dans l'épreuve — tout est bien (Muslim).",
])

# -------------------------------------------------------------- 33 : بر الوالدين (1)
pose_lecon("pdf-mut23h2o-33", [
    ("trois fois pour l'agrandissement de l'affaire", "répété trois fois pour en marquer la gravité"),
], [
    "Dieu joint la bienfaisance envers les parents à Son adoration directe et interdit la moindre nuisance : ne leur dis pas « uf » (al-Isrāʾ 23-24).",
    "« Déshonoré, déshonoré, déshonoré » : qui atteint ses parents à la vieillesse sans entrer au Paradis par eux (Muslim) — les accompagner au grand âge est une immense occasion.",
    "Manifestations : obéissance au convenable, service, dépense au besoin, douceur de parole, invocation pour eux vivants et défunts.",
])

# -------------------------------------------------------------- 34 : الطهارة (1)
pose_lecon("pdf-mut23h2o-34", [], [
    "La purification est de la foi : « la purification est la moitié de la foi » (Muslim) ; « Dieu aime les pénitents et aime les purifiés » (al-Baqara 222).",
    "Elle est double : purification du corps, du vêtement et du lieu, et purification du cœur de la rancune, de l'envie et de l'orgueil.",
    "Effets : santé du corps et agrément du Seigneur ; dans la société : mosquées et âmes nobles que parfume la purification.",
])

# -------------------------------------------------------------- 35 : الإيمان بالله تعالى
pose_lecon("pdf-mut23h2o-35", [
    ("من الشرك والخرافة والخرافات والوثنيات بأنواعها", "من الشرك والخرافات والوثنيات بأنواعها"),
], [
    "La foi en Dieu est l'assentiment catégorique à Son existence, Son unicité, la perfection de Ses attributs et Sa transcendance — Dieu en a témoigné pour Lui-même avec Ses anges et les savants (Āl ʿImrān 18).",
    "La sourate de la Sincérité en fixe le sommaire : Un dans Son essence, l'Assistance vers qui tendent tous les besoins, exempt d'enfant, de parent et de semblable.",
    "Effets : adoration de Dieu seul, crainte de Lui seul, fermeté du cœur ; une civilisation menée par l'unicité au lieu des idoles et des passions.",
])

# -------------------------------------------------------------- 36 : الصدق
pose_lecon("pdf-mut23h2o-36", [
    ("tout le monde appelle une sécurité où les gens vivent", "la société appelle de ses vœux une sécurité où les gens vivent"),
    ("leurs querelles rarefient", "leurs querelles se raréfient"),
], [
    "« Soyez avec les véridiques » (al-Tawba 119) ; « tenez-vous à la véracité — elle guide vers la piété et la piété guide vers le Paradis » (les deux Ṣaḥīḥs).",
    "Le mensonge guide vers la perversité et la perversité vers le Feu — le moindre mensonge ouvre une chaîne ténébreuse, la moindre vérité une chaîne lumineuse.",
    "Manifestations : témoignage vrai, promesses tenues, aveu de l'erreur, refus de la fraude — quand les gens se disent vrai, leurs relations se redressent.",
])

# -------------------------------------------------------------- 37 : بر الوالدين (2)
pose_lecon("pdf-mut23h2o-37", [
    ("ثانيا قبل الجهاد الكبير", "ثانيا قبل الجهاد في سبيل الله"),
    ("avant le grand jihād", "avant l'effort dans le chemin de Dieu"),
    ("baiser de son front et de sa main", "baiser de sa tête et de sa main"),
], [
    "« Rends grâce à Moi et à tes parents » (Luqmān 14) : gratitude envers Dieu et les parents d'un seul tenant.",
    "Ordre du hadith (les deux Ṣaḥīḥs) : la prière en son temps, puis la piété filiale, puis l'effort dans le chemin de Dieu.",
    "Manifestations envers la mère : douceur, patience à ses demandes, baiser de sa tête et de sa main, service dans sa vieillesse comme elle a servi tout-petit.",
])

# -------------------------------------------------------------- 38 : الطهارة (2)
pose_lecon("pdf-mut23h2o-38", [
    ("آثارها على الفرد: استئذان ربه لدخول مقام الصلاة بطهر كامل", "آثارها على الفرد: استحقاق دخول مقام الصلاة بطهر كامل"),
    ("طهارة جماعية تنأى بالمصلين عن أوساخ العادة", "طهارة جماعية تنأى المصلين عن أوساخ العادة"),
    ("ni aumône de détournement", "ni aumône d'un bien mal acquis (ġulūl)"),
    ("des saletés de l'habitude", "des saletés ordinaires"),
], [
    "La Loi conditionne la prière à la purification : les quatre piliers des ablutions du verset 6 d'al-Māʾida, et le lavage total de la janāba.",
    "« Dieu n'agrée ni prière sans purification ni aumône d'un bien mal acquis » (Muslim) — propreté apparente liée à la propreté intérieure.",
    "Pratique : ablutions avant chaque prière, ordre légal des piliers, refus du gaspillage de l'eau.",
])

# -------------------------------------------------------------- 39 : الإيمان بالملائكة
pose_lecon("pdf-mut23h2o-39", [
    ("ثابت نصت عليه الآية وعده النبي صلى الله عليه وسلم من ستة أركان", "ثابت نصت عليه الآية وعدّه النبي صلى الله عليه وسلم من ستة أركان"),
    ("pourquoi les scribes anges dissuadent du péché", "pourquoi les anges scribes dissuadent du péché"),
], [
    "Les anges ne désobéissent point à ce que Dieu leur commande et font ce qui leur est ordonné — créés de lumière, porteurs de fonctions : Jibrīl à la révélation, Mīkāʾīl à la pluie et la subsistance, Isrāfīl au souffle de la Trompe, les scribes à la garde des œuvres.",
    "La foi en eux est un pilier du hadith de Jibrīl ; qui les renie s'est égaré d'un égarement lointain (al-Nisāʾ 136).",
    "Effets : pudeur devant les scribes en secret comme en public, surveillance intérieure générale qui guide les œuvres vers le bien.",
])

# -------------------------------------------------------------- 40 : القول الحسن
pose_lecon("pdf-mut23h2o-40", [
    ("والقول الصادق اللطيف عند الاختبار مع الخصوم", "والقول الصادق اللطيف عند الخصومة"),
    ("والتلطف بالخطيب والمتعلم", "والتلطف في الخطاب والمكاتبة"),
    ("douceur au conférencier et à l'élève", "douceur dans le discours et la correspondance"),
    ("propos vrai et doux dans l'épreuve avec les adversaires", "propos vrai et doux dans la dispute avec les adversaires"),
], [
    "« Et dites aux gens du bien » (al-Baqara 83) ; « que celui qui croit au Jour Dernier dise du bien ou se taise » (les deux Ṣaḥīḥs).",
    "La belle parole convient à la situation : tendresse au petit, bienséance envers le grand, honneur à l'hôte — l'ordre est général à tous les gens.",
    "La bonne parole est une aumône ; le frein de langue : si tu parles, du bien ; sinon, le silence.",
])

# -------------------------------------------------------------- 41 : صلة الرحم
pose_lecon("pdf-mut23h2o-41", [
    ("السؤال عن العم والخال والأعمام", "السؤال عن العم والعمات والخال والخالات"),
    ("شجرة عائلة متآلفة تسند الظعيفة والأيتام", "شجرة عائلة متآلفة تسند الضعيفة والأيتام"),
    ("qui porte la veuve et l'orphelin", "qui soutient les faibles et les orphelins"),
], [
    "« Craignez Dieu par qui vous vous interrogez et les liens du sein » (al-Nisāʾ 1) ; « le trancheur de lien n'entrera pas au Paradis » (les deux Ṣaḥīḥs).",
    "La liaison des proches des deux côtés étend la subsistance et la bénédiction ; le Coran compte ceux qui relient parmi les gens des biens (al-Raʿd 21).",
    "Pratique : visite du malade, nouvelles des oncles et des tantes, invitations familiales, refus des brouilles d'héritage.",
])

# -------------------------------------------------------------- 42 : أنشطة (1)
doc = "pdf-mut23h2o-42"
s = ia4[doc]
L = next(x for x in d["lessons"] if x["docId"] == doc)
ar = clean_ar(s["html"], AR_HINT)
fr = clean_fr(s["htmlFr"], "à recopier de l'exemplaire papier dès disponibilité — aucun énoncé inventé")
html = f"<h1>{L['titleAr']}</h1>\n{HEAD_AR_ANACHITA}\n{ar}"
frf = f"<h1>{L['titleFr']}</h1>\n{HEAD_FR_ANACHITA}\n{fr}\n<p>Réserves de consignation : les énoncés exacts des exercices et des situations vivent dans le fascicule papier ; le cadre livré ne comporte aucun énoncé inventé — la séance est à compléter depuis l'original ministériel.</p>\n{retenir([
    'La séance évalue le premier ensemble : rangs de religion, patience, piété filiale (1), purification (1), foi en Dieu, véracité, piété filiale (2), purification (2), foi aux anges, belle parole, liens de parenté.',
    "Méthode : rappel des textes légaux et de leurs termes-clés, situations à construire et justifier selon les enseignements de la Loi, activité d'intégration réunissant valeurs de foi et valeurs morales et sociales.",
    'Les énoncés exacts du fascicule papier restent à recopier — aucun énoncé inventé.',
])}"
pose_lesson(d, doc, html, frf)
logs.append("[pdf-mut23h2o-42] leçon d'activités : cadre seulement, 0 énoncé inventé")

# -------------------------------------------------------------- écriture
save_book(d, BOOK)
n_done = sum(1 for x in d["lessons"] if (x.get("htmlFr") or "").strip())
print(f"poses A : slots remplis jusqu'ici = {n_done}/25")
for l in logs:
    print(" ", l)
