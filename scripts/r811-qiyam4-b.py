#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R811 — pose B : usul-qiyam-4ep, leçons 43-54 (IA-4 nettoyée)."""
import json, io, sys

sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r809_qiyam_lib import *  # noqa

BOOK = f"{REPO}/content/books/usul-qiyam-4ep.json"
d = json.load(io.open(BOOK, encoding="utf-8"))
ia4 = json.load(io.open(f"{REPO}/tr-tmp/qiyam4-ia4.json", encoding="utf-8"))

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

pose_lecon("pdf-mut23h2o-43", [
    ("وعلى المجتمع: بيئة نظيفة تعفو مكانتها عن الأمراض", "وعلى المجتمع: بيئة نظيفة تحفظ أفرادها من الأمراض"),
    ("au siwāk et au fil", "au siwāk et à la brosse"),
], [
    "« Et purifie tes vêtements et fuis la souillure » (al-Muddaṯṯir 4-5) ; « la propreté est de la foi » (Muslim).",
    "Les traits de la fiṭra — siwāk, coupe des ongles, taille de la moustache, épilation de l'aisselle — regard pratique sur la propreté du corps.",
    "Purification étendue : vêtements sans odeur ni taches, propreté de la maison, du quartier et de la classe.",
])

pose_lecon("pdf-mut23h2o-44", [
    ("واعتباره الرسالة الأخيرة محيا واهتدى بها", "واعتبر الرسالة الأخيرة منهاجًا واهتدى بها"),
    ("واجتناب المسلمين الحروب العقائدية مع بني الرسالات السماوية تحت حكم الشرع", "واجتناب المسلمين الحروب العقائدية مع أهل الرسالات السماوية فيما يحكم به الشرع"),
    ("vie par la dernière révélation", "il considère la dernière révélation comme un guide et vit selon elle"),
    ("évitant aux musulmans les guerres doctrinales avec les peuples des livres sous les statuts de la Loi", "écartant des musulmans les guerres doctrinales avec les gens des révélations célestes dans ce que gouverne la Loi"),
    ("la sagesse de cette partage entre messagers", "la sagesse de cette répartition entre les messagers"),
], [
    "« Chacun croit en Dieu, Ses anges, Ses livres et Ses messagers, sans distinguer entre aucun de Ses messagers » (al-Baqara 285) : foi aux Livres et aux Messagers sans discrimination.",
    "La Tora à Mūsā, les Psaumes à Dāwūd, l'Évangile à ʿĪsā, le Coran sceau et gardien — les messagers protégés dans la transmission, leurs miracles confirmant leur appel.",
    "Effets : respect des livres divins, mémorisation et méditation du Coran, amour des prophètes sans discrimination, honnêteté religieuse envers les autres révélations.",
])

pose_lecon("pdf-mut23h2o-45", [
    ("من يعلم بالكلامة الحسنة", "من يعلم بالكلمة الحسنة"),
    ("فالله معود لإعطائه عطاء الرفيق لا عطاء العنيف", "فالله يعطي الرفيق ما لا يعطي العنيف"),
], [
    "« Appelle au chemin de ton Seigneur par la sagesse et la belle exhortation » (al-Naḥl 125) ; « Dieu est Doux et aime la douceur en toute affaire » (les deux Ṣaḥīḥs).",
    "« La douceur n'habite pas une chose sans la parer, et n'en est pas arrachée sans la déshonorer » (Muslim) — grande règle prophétique.",
    "Manifestations : douceur aux parents, au petit, au serviteur et à l'animal ; gradation dans la réforme — la douceur rassemble et la violence divise.",
])

pose_lecon("pdf-mut23h2o-46", [
    ("فعاد القضاء قليلا والخير كثيرا", "فعاد الخصام قليلًا والخير كثيرًا"),
    ("والتغاضي عن زلات الجوار المعتادة لا التكبير بهاماتها", "والتغاضي عن زلات الجوار المعتادة، لا التكبير بها مَهَمًّا"),
    ("وسلامة اسمه من القيل والقال", "وسلامة سمعته من القيل والقال"),
], [
    "Jibrīl n'a cessé de recommander le voisin au point que le Prophète crut qu'il le ferait héritier (les deux Ṣaḥīḥs) ; « que celui qui croit au Jour Dernier honore son voisin ».",
    "Le voisin vient dans le verset 36 d'al-Nisāʾ après les parents et avant les proches et les orphelins — rang exceptionnel parmi les droits.",
    "Pratique : écarter toute nuisance, présents, partage, visite du malade et du voisin en fête, réconciliation avec esprit de fraternité.",
])

pose_lecon("pdf-mut23h2o-47", [
    ("transmettez le bien avec Sa permission et écartez-le des langues", "invitation à diffuser le bien, ne fût-ce qu'un seul verset"),
    ("ومسؤولية الأسرة شبابها عن المحتويات الملوثة على الأجهزة", "ومسؤولية الأسرة على شبابها عن المحتويات الملوثة على الأجهزة"),
], [
    "« Ceux qui aiment que la turpitude circule parmi les croyants ont un châtiment douloureux ici-bas et dans l'au-delà » (al-Nūr 19) ; « ne médissez pas les uns des autres » (al-Ḥuǧurāt 12).",
    "La pollution morale : médisance, calomnie, rumeurs, obscénité de la parole et des images, abreuvage des yeux d'interdits — sa protection est un devoir.",
    "Responsabilités : ne lire ni partager ce qui est laid, conseiller les responsables des médias, veiller au contenu des écrans — et diffuser l'utile : « transmettez de moi, même un verset » (al-Bukhārī).",
])

pose_lecon("pdf-mut23h2o-48", [
    ("le bienfaisant sauvé au Paradis, l'injuste répondu", "le bienfaisant admis au Paradis, le fauteur de mal traité selon ce qu'il a mérité"),
], [
    "« Toute âme goûtera la mort... vous ne serez payés qu'au jour de la Résurrection » (Āl ʿImrān 185) — foi au Jour dernier : mort, résurrection, compte, Paradis et Feu.",
    "Foi au décret : chez Dieu les clefs de l'invisible ; nulle feuille ne tombe sans qu'Il le sache (al-Anʿām 59) — tout advient par Sa science, Sa décision et Sa sagesse.",
    "Effets : préparation par la bonne action et le repentir, agrément des décrets sans angoisse, œuvre avec confiance sans désespoir ni paresse.",
])

pose_lecon("pdf-mut23h2o-49", [
    ("والكبر محذور شددا: منع الحديث الثاني الجنة على من في قلبه مثقال ذرة منه", "والكبر محذور شديد: حرم الحديث الثاني الجنة على من في قلبه مثقال ذرة منه"),
    ("وظهور أخوة بلا جبروت إدارة من الأكبر للأصغر", "وظهور أخوة بلا استعلاء من الأكبر على الأصغر"),
    ("l'orgueil est un hajj d'entrée au Feu — selon le second texte, une poussière en est le barrage du Paradis", "l'orgueil est un grave péril : le second texte interdit le Paradis à qui porte dans le cœur le poids d'un atome d'orgueil"),
    ("fraternité sans arrogance administrative du grand vers le petit", "fraternité sans arrogance du grand envers le petit"),
], [
    "« Les serviteurs du Tout-Miséricordieux marchent sur terre avec douceur et, quand les ignorants les interpellent, ils disent : paix » (al-Furqān 63).",
    "« Qui s'humilie pour Dieu, Dieu l'élève » ; « n'entrera au Paradis qui porte dans le cœur le poids d'un atome d'orgueil » (Muslim).",
    "Manifestations : reconnaître la faveur à qui de droit, accepter l'avis d'ami, d'adversaire et de plus jeune, renoncer à l'ostentation et à la bousculade pour les places.",
])

pose_lecon("pdf-mut23h2o-50", [
    ("وقال: «إن من إجلال الله إكرام ذي الشيبة المسلم، إذا كان الشيخ لا يدخل في الغلو ولا ينتهك حرمات الله» رواه أبو داود وصححه",
     "وقال: «إن من إجلال الله إكرام ذي الشيبة المسلم، وإكرام حامل القرآن لا يغالِ فيه ولا ينحرف عنه، وإكرام ذي السلطان المقسط» رواه أبو داود وصححه غير واحد من أهل العلم"),
    ("وإكرام الشيخ الشيبة من إجلال الله تعالى نفسه — بشرط استقامته على الدين وعدم تجاوزه حرمات الله — كما في الحديث الثاني",
     "وإكرام الشيخ الشيبة من إجلال الله تعالى نفسه، معه إكرام حامل القرآن المستقيم وذي السلطان المقسط — كما في الحديث الثاني"),
    ("et, reçu par Abū Dāwūd et authentifié : faire partie de l'exaltation de Dieu, c'est honorer le vieillard musulman à barbe blanche, lorsque le vieux n'entre pas dans l'excès ni ne viole les sacralités de Dieu",
     "et, reçu par Abū Dāwūd et authentifié par plus d'un savant : faire partie de l'exaltation de Dieu — honorer le vieillard musulman, honorer le porteur du Coran qui n'y verse pas d'excès ni ne s'en écarte, et honorer le dirigeant juste"),
    ("sous condition de sa rectitude et de son respect des sacralités — second hadith",
     "avec, à ses côtés, le porteur du Coran qui n'y verse pas d'excès et le dirigeant juste — second hadith"),
    ("وتنفيذ توجيهاتهم بالحسنى", "وتنفيذ توجيهاتهم بالمعروف"),
    ("et suivre leurs orientations", "et suivre leurs orientations avec bienséance"),
    ("honorer les organisateurs de la générosité, les personnes âgées et dépendantes, et s'occuper des grands savants et de ceux qui les servent",
     "honorer les personnes âgées et les vieillards et en prendre soin, et s'occuper des grands savants et de ceux qui les servent"),
], [
    "« N'est pas des nôtres qui ne prend pas en pitié notre petit et ne connaît pas l'honneur de notre grand » (al-Tirmidhī).",
    "Faire partie de l'exaltation de Dieu : honorer le vieillard musulman, le porteur du Coran qui n'y verse pas d'excès et le dirigeant juste (Abū Dāwūd).",
    "Pratique : le faire asseoir et écouter avec bienséance, le préférer dans le conseil et la nourriture, patience avec sa lenteur, le protéger de l'insulte.",
])

pose_lecon("pdf-mut23h2o-51", [
    ("النظافة الشخصية بيئيا — لا بقع سوداء ولا رماد على ملابسك وأغراضك وحقيبتك", "النظافة الشخصية والبيئية — لا بقع ولا أوساخ على ملابسك وأغراضك وحقيبتك"),
    ("pas de taches sombres ni de cendres sur vêtements, affaires et sacs", "ni taches ni salissures sur tes vêtements, tes affaires et ton sac"),
    ("sa terre cultivée, ses eaux, ses arbres sont une promesse aux serviteurs croyants s'ils la peuplent bien", "sa terre, ses arbres et ses eaux sont une grâce pour Ses serviteurs s'ils la cultivent avec droiture"),
    ("ومن استصلحها فقد اهتدى بقوله", "ومن أصلحها فقد امتثل قوله"),
], [
    "« Ne corrompez pas la terre après son amendement » (al-Aʿrāf 56) ; la corruption terrestre et marine suit les œuvres des mains (al-Rūm 41).",
    "« La foi compte soixante-dix et quelques branches — la plus basse : l'écart de la nuisance du chemin » (les deux Ṣaḥīḥs) : règle universelle de protection du bien public.",
    "Pratique : détritus à leur place, eau et électricité rationnées, plantation et soin des arbustes, préservation des animaux et des plantes.",
])

# -------------------------------------------------------------- 52 : أنشطة (2)
doc = "pdf-mut23h2o-52"
s = ia4[doc]
L = next(x for x in d["lessons"] if x["docId"] == doc)
ar = clean_ar(s["html"], AR_HINT)
fr = clean_fr(s["htmlFr"], "à recopier de l'exemplaire papier dès disponibilité — aucun énoncé inventé")
html = f"<h1>{L['titleAr']}</h1>\n{HEAD_AR_ANACHITA}\n{ar}"
frf = f"<h1>{L['titleFr']}</h1>\n{HEAD_FR_ANACHITA}\n{fr}\n<p>Réserves de consignation : les énoncés exacts des exercices et des situations vivent dans le fascicule papier ; le cadre livré ne comporte aucun énoncé inventé — la séance est à compléter depuis l'original ministériel.</p>\n{retenir([
    "La séance évalue le second ensemble : purification (3), foi aux Livres et aux Messagers, douceur et bienveillance, bienfaisance envers le voisin, préservation de l'environnement de la pollution morale, foi au Jour dernier et au décret, humilité, respect des aînés, préservation de la beauté de la création.",
    "Méthode du premier ensemble : rappel des textes légaux, prises de position justifiées selon les enseignements, activité d'intégration réunissant foi, mœurs, société et environnement.",
    "Les énoncés exacts du fascicule papier restent à recopier — aucun énoncé inventé.",
])}"
pose_lesson(d, doc, html, frf)
logs.append("[pdf-mut23h2o-52] leçon d'activités : cadre seulement, 0 énoncé inventé")

# -------------------------------------------------------------- 53 : مصادر
doc = "pdf-mut23h2o-53"
s = ia4[doc]
L = next(x for x in d["lessons"] if x["docId"] == doc)
ar = clean_ar(s["html"], "يُستبدل من المذكرة الوزارية الرسمية عند توفّرها")
fr = clean_fr(s["htmlFr"], "à substituer par les éditions de la note ministérielle dès disponibilité")
html = f"<h1>{L['titleAr']}</h1>\n{HEAD_AR_MASADIR}\n{ar}"
frf = (f"<h1>{L['titleFr']}</h1>\n{HEAD_FR_MASADIR}\n{fr}\n"
       f"{retenir([
           "Textes fondateurs : muṣḥaf marocain (Warš de Nāfiʿ), Ṣaḥīḥ al-Bukhārī (m. 256), Ṣaḥīḥ Muslim (m. 261), Jāmiʿ al-Tirmidhī (m. 279), Sunan Abī Dāwūd (m. 275).",
           "Hadiths majeurs du livre : hadith de Jibrīl, l'œuvre la plus aimée de Dieu, la véracité, la moitié de la foi, étonnante affaire du croyant, piété filiale, fiṭra, douceur, humilité, « transmettez de moi, même un verset ».",
           "La liste ministérielle exacte (éditions, pages) reste à confronter et à substituer depuis la note officielle — la liste livrée sert de sources de travail assurées.",
       ])}")
pose_lesson(d, doc, html, frf)

# -------------------------------------------------------------- 54 : فهرس الموضوعات
doc = "pdf-mut23h2o-54"
s = ia4[doc]
L = next(x for x in d["lessons"] if x["docId"] == doc)
ar = clean_ar(s["html"], "يُقابَل بفهرس الفصل الوزاري عند توفّر الأصل")
fr = clean_fr(s["htmlFr"], "à confronter dès disponibilité du fascicule")
html = f"<h1>{L['titleAr']}</h1>\n{HEAD_AR_FAHRES}\n{ar}"
frf = (f"<h1>{L['titleFr']}</h1>\n{HEAD_FR_FAHRES}\n{fr}\n"
       f"{retenir([
           "L'index couvre les vingt-deux leçons du livre : valeurs de foi, morales, sociales et esthétiques, et les deux séances d'activités.",
           "Chaque thème est résumé par sa clé de leçon — preuve, manifestations et effets sur l'individu et la société.",
           "L'index imprimé officiel reste à confronter dès la disponibilité du fascicule.",
       ])}")
pose_lesson(d, doc, html, frf)

# -------------------------------------------------------------- écriture
save_book(d, BOOK)
n_done = sum(1 for x in d["lessons"] if (x.get("htmlFr") or "").strip())
print(f"poses B : livre usul-qiyam-4ep rempli = {n_done}/25")
for l in logs:
    print(" ", l)
