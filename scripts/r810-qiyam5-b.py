#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R810 — pose B : usul-qiyam-5ep, leçons 214-225 (IA-4 nettoyée).

Hadiths recroisés : الثقلين reformulé aux versions attestées (al-Tirmidhī « حسن صحيح » +
clausule مسلم de Zayd b. Arqam, lieu = عودة حجة الوداع et non يوم عرفة/خطبة الوداع) ;
« لا يشكر الله من لا يشكر الناس » attribution rétablie (Abū Dāwūd, Aḥmad — ṣaḥīḥ) ;
« من لا يرحم » côté 6ep déjà corrigé en R809. Index 225 : entrée « أدب الطاعة والبر »
retirée (aucune leçon de ce livre ne la porte — drift IA-4, logué).
"""
import json, io, sys

sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r809_qiyam_lib import *  # noqa

BOOK = f"{REPO}/content/books/usul-qiyam-5ep.json"
d = json.load(io.open(BOOK, encoding="utf-8"))
ia4 = json.load(io.open(f"{REPO}/tr-tmp/qiyam5-ia4.json", encoding="utf-8"))

SRC_HINT = "(scan local content/textbooks-src/usul-qiyam-5ep.pdf, sans couche texte)"
AR_HINT = "يُقابَل بالفصل الوزاري ويُستبدل نصُّه عند توفّره"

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

pose_lecon("pdf-mut23h2t-215", [
    ("وحقوقه على أممته", "وحقوقه على أمته"),
    ("1) اذكر أربعة من حقوق النبي على أمسته.", "1) اذكر أربعة من حقوق النبي صلى الله عليه وسلم على أمته."),
    ("لماذا تجعل تعظيم النبي لم يعني الغلو فيه وفوق بيان الله؟", "لماذا لا يعني تعظيم النبي صلى الله عليه وسلم الغلو فيه المتجاوز لحد الله؟"),
    ("وترجمة ثقافتها لعظمة رسالتها الصامتة", "وترجمة عظمة رسالته في ثقافتها"),
    ("saionalité de la foi et obtention de l'amour de Dieu", "l'affermissement dans la foi et l'obtention de l'amour de Dieu"),
    ("traduction de sa grandeur dans sa culture", "la traduction de la grandeur de sa mission dans la culture"),
    ("le Doux, le Miséricordieux : attributs réunis dans le prophète : tendresse et grâce aux croyants",
     "le Doux, le Miséricordieux : attributs réunis dans le Prophète — tendresse et compassion pour les croyants"),
], [
    "La glorification du Prophète est une obligation de foi : « nul d'entre vous n'a la foi tant que je ne lui suis plus cher que son père, son fils et tous les hommes » (les deux Ṣaḥīḥs).",
    "Ses droits : croire en sa mission, l'aimer au-dessus de tout, suivre sa sunna et son exemple (al-Aḥzāb 21), prier et saluer sur lui (al-Aḥzāb 56).",
    "Le glorifier avec les bienséances qu'il a enseignées : mention noble sans voie d'exagération menant à l'association ni rabaissage de sa mission.",
])

pose_lecon("pdf-mut23h2t-216", [
    ("فماذا يعطي العفو أجرا؟", "فما أجر العفو؟"),
    ("جزاء العفو على الله اعتمادا فمن عفا وأصلح فأجره على الله", "جزاء العفو على الله: فمن عفا وأصلح فأجره على الله"),
    ("ورفق الحديث في زياد الله للعبد عزا في الدنيا والآخرة", "وبشّر الحديث بزيادة الله للعبد عزًّا في الدنيا والآخرة"),
    ("عزة روحية وثقة بالجراء الإلهي", "عزة روحية وثقة بالجزاء الإلهي"),
    ("Son salaire incombe à Dieu, confiance — « qui pardonne et réforme, son salaire incombe à Dieu »",
     "son salaire incombe à Dieu — « qui pardonne et réforme, son salaire incombe à Dieu »"),
    ("le hadith augmente au serviteur la puissance ici-bas et dans l'au-delà", "le hadith annonce l'accroissement de puissance du serviteur ici-bas et dans l'au-delà"),
], [
    "« Qui pardonne et réforme — son salaire incombe à Dieu » (al-Šūrā 40) ; « prends le pardon, ordonne le convenable, détourne-toi des ignorants » (al-Aʿrāf 199).",
    "« Dieu n'accroît à un serviteur par un pardon que de la puissance » (Muslim) — le pardon est le caractère des forts, sous la capacité, non l'impuissance.",
    "Manifestations : pardonner sans priver le fautif de son droit licite s'il persiste, renoncer à la vengeance naïve et à la vaine dispute, ne pas s'arrêter aux petites fautes.",
])

pose_lecon("pdf-mut23h2t-217", [
    ("فكان عض يديه ومناديا بالويل", "فكان يعض يديه ومناديا بالويل"),
    ("والسوء كنافخ الكير يضرمك بشراره", "والسوء كنافخ الكير تتأذى بشراره"),
    ("والتزين بأخلاق الرفقة الصالحة قبل قبولها", "والتحلي بأخلاق الرفقة الصالحة"),
    ("apparition d'une génération droite aimée transmettant ses valeurs à la sienne",
     "apparition d'une génération droite et aimée qui transmet ses valeurs à celle qui la suit"),
], [
    "« Un homme est sur la religion de son intime — que chacun regarde qui il intimise » (Abū Dāwūd, al-Tirmidhī).",
    "Le hadith du musc et du soufflet de forge (les deux Ṣaḥīḥs) : la bonne compagnie laisse sa trace bonne même sans donner, la mauvaise brûle ou sent mauvais.",
    "Le verset 27-29 d'al-Furqān : le regret de l'injuste qui se mord les mains d'avoir pris un intime qui l'a égaré du rappel.",
])

pose_lecon("pdf-mut23h2t-218", [
    ("ويتبع الاقتداء بالنماذج العالية", "وفيه الاقتداء بالنماذج العالية"),
    ("فالاعتراف مفتاح العبادة الخاصة", "فشكر الخلق مدخل شكر الخالق"),
    ("دون التحذير والحسد", "دون تحذير منه ولا حسد"),
    ("«لا يشكر الله من لا يشكر الناس» رواه أبو داود والترمذي", "«لا يشكر الله من لا يشكر الناس» رواه أبو داود وأحمد"),
    ("ne remercie pas Dieu qui ne remercie pas les gens", "qui ne remercie pas les gens n'a pas remercié Dieu"),
    ("sans mise en garde ni envie", "sans avertissement médisant ni envie"),
    ("reconnaissance de la diversité sans imitation ni suivi", "reconnaissance de la différence sans imitation ni dépendance"),
], [
    "« Y a-t-il pour salaire de la bienfaisance sinon la bienfaisance ? » (al-Raḥmān 60) ; « vous avez eu un bel exemple en Ibrāhīm et ceux qui étaient avec lui » (al-Mumtaḥana 4).",
    "« Qui ne remercie pas les gens n'a pas remercié Dieu » (Abū Dāwūd, Aḥmad — ṣaḥīḥ) : la reconnaissance envers les gens est la voie du remerciement de Dieu.",
    "Manifestations : louer le bienfaiteur — père, maître, ami, camarade —, avouer la supériorité du supérieur sans envie, reconnaître son propre tort, invoquer le bien pour le bienfaiteur.",
])

pose_lecon("pdf-mut23h2t-219", [
    ("يوم عرفة أو في خطبة الوداع: «إني تارك فيكم الثقلين: كتاب الله وعترتي أهل بيتي — ما إن تمسكتم بهما لن تضلوا بعدي أبدا، وأذكركم الله في أهل بيتي» رواه مسلم من حديث زيد بن أرقم",
     "في عودة حجة الوداع: «إني تارك فيكم ما إن تمسكتم به لن تضلوا بعدي: كتاب الله وعترتي أهل بيتي» رواه الترمذي وقال: حسن صحيح، وقوله: «أذكركم الله في أهل بيتي» في حديث مسلم من حديث زيد بن أرقم"),
    ("وسرد سيرهم المثلى كعلي وفاطمة والحسن والحسين وأمنا خديجة وصديق وأمير المؤمنين عمر وعثمان",
     "وسرد سيرهم المثلى كعلي وفاطمة والحسن والحسين وأمنا خديجة وأبي بكر الصديق وعمر وعثمان رضي الله عنهم"),
    ("le hadith reçu par Muslim de Zayd b. Arqam : à ʿArafa ou au sermon d'adieu : « je vous laisse les deux poids : le Livre de Dieu et ma descendance, ma famille — tant que vous y tiendrez vous ne vous égarerez jamais après moi, et je vous rappelle Dieu au sujet de ma famille »",
     "au retour du pèlerinage d'adieu : « je vous laisse ce à quoi vous ne vous égarerez jamais après moi si vous vous y tenez : le Livre de Dieu et ma descendance, ma famille » — reçu par al-Tirmidhī qui l'a dit bon et sain ; sa parole « je vous rappelle Dieu au sujet de ma famille » figure au Ṣaḥīḥ Muslim de Zayd b. Arqam"),
    ("le Véridique, le commandeur des croyants ʿUmar et ʿUthmān", "le Véridique Abū Bakr, les commandeurs des croyants ʿUmar et ʿUthmān"),
    ("les séances de prières et d'anniversaires restent vivantes", "les assemblées de prières et les mawlids restent vivantes"),
], [
    "« Dis — je ne vous demande pour elle d'autre salaire que l'affection pour la parenté » (al-Šūrā 23) ; « n'insultez pas mes compagnons » (les deux Ṣaḥīḥs).",
    "Les deux poids : le Livre de Dieu et la famille du Prophète — article de foi sunnite et constante reconnue au Maroc, sans excès ni dépouillement.",
    "L'amour se traduit : invoquer la miséricorde pour eux, raconter leurs vies exemplaires, s'instruire de leur adoration, renoncer aux disputes où ils ont divergé.",
])

pose_lecon("pdf-mut23h2t-220", [
    ("أن يعلم مبدأ العالم لتحديد أن اعتذاره مقبول أو رفض", "أن يعلم كيف يحدد مقبولَ اعتذاره أو مرفوضًا"),
    ("حقن دماءه واستقبال التكافل بين أفراده المدى الطويل", "حقن دماءه وسلام التكافل بين أفراده على المدى الطويل"),
    ("purification de ses degrés et sauvegarde de ses bonnes actions au jour du besoin",
     "la purification de son tort et la sauvegarde de ses bonnes actions au jour du besoin"),
    ("préservation des sangs et reprise de la solidarité entre ses membres sur longue durée",
     "la préservation des sangs et la continuité de la solidarité entre ses membres"),
], [
    "« Ceux qui, ayant commis la turpitude ou s'étant fait tort, se souviennent de Dieu et implorent le pardon… et ne persistent pas » (Āl ʿImrān 135).",
    "Le hadith de la libération (al-Bukhārī) : se faire absoudre aujourd'hui, avant le jour où il n'y aura ni dinar ni dirham — les bonnes actions du lésant seront prises selon son tort.",
    "Manifestations : excuses immédiates, restitution par l'acte, acceptation des excuses sincères, nulle persistance en se moquant du châtiment différé.",
])

pose_lecon("pdf-mut23h2t-221", [
    ("بإجر عظيم", "بأجر عظيم"),
    ("sans demi-mesure injuste", "sans égalisation injuste"),
    ("la révélation des torts dignes de pardon et du droit", "l'ouverture d'un visage de faveur entre adversaires pour amener la réconciliation"),
], [
    "« Sauf chez qui commande une aumône, le convenable ou la réconciliation entre les gens… Nous lui donnerons un grand salaire » (al-Nisāʾ 114).",
    "« La réconciliation des relations, car leur corruption est le rasoir » — elle rase la religion, non les cheveux seuls (Abū Dāwūd, al-Tirmidhī).",
    "Manifestations : médiation avec sagesse et voies légales, réunion des cœurs par faveur sans égalisation injuste, cession du droit superflu, abstention de la calomnie.",
])

pose_lecon("pdf-mut23h2t-222", [
    ("ولا نهار السائل لوجهي الفرائض الرحمانية", "ولا نهار السائل، وجهين من وجوه الفرائض الرحمانية"),
    ("فتخفيف هموم الآخرين يقع الله في كفيلك يوم المحشر", "فتخفيف هموم الآخرين جعل الله كفيلا له يوم المحشر"),
    ("والجلوس مع المحتاج للكلام والحضن", "والجلوس مع المحتاج للعزاء والكلام الطيب"),
    ("ومسح دمعة الصغير والتهدئة على جريح المريض", "ومسح دمعة الصغير وتلطيف جريح المريض"),
    ("ارتباط حراري بين الأفراد", "ارتباط قلبي بين الأفراد"),
    ("s'asseoir avec le nécessiteux pour la parole et l'étreinte", "s'asseoir avec le nécessiteux pour la parole de réconfort"),
    ("essuyer la larme du petit et apaiser le malade blessé", "essuyer la larme du petit et adoucir la blessure du malade"),
    ("et Dieu, pour le soulagement de la peine d'un croyant, rend la garantie — Lui-même soulagera celui-ci d'une peine du jour de la Résurrection, selon le hadith",
     "et Dieu fait Lui-même le garant du soulagement de la peine d'un croyant — Il soulagera celui-ci d'une peine du jour de la Résurrection, selon le hadith"),
], [
    "« Pour l'orphelin, ne l'accable pas ; pour le mendiant, ne le repousse pas ; quant au bienfait de ton Seigneur, raconte-le » (al-Ḍuḥā 9-11).",
    "« Qui soulage un croyant d'une peine de ce monde, Dieu le soulage d'une peine du jour de la Résurrection » (les deux Ṣaḥīḥs).",
    "Manifestations : une bonne parole légère, la présence auprès de l'affligé, l'essuyage de la larme, le petit présent, le visage serein qui annonce le bien.",
])

# -------------------------------------------------------------- 214 + 223 : أنشطة (1) et (2)
for doc, n_unite in (("pdf-mut23h2t-214", "premier"), ("pdf-mut23h2t-223", "second")):
    s = ia4[doc]
    L = next(x for x in d["lessons"] if x["docId"] == doc)
    ar = clean_ar(s["html"], "تُستبدل من النسخة الورقية للفصل الوزاري عند توفّرها")
    fr = clean_fr(s["htmlFr"], "à recopier de l'exemplaire papier dès disponibilité — aucun énoncé inventé")
    html = f"<h1>{L['titleAr']}</h1>\n{HEAD_AR_ANACHITA}\n{ar}"
    if n_unite == "premier":
        items = [
            "La séance évalue le premier ensemble : beaux noms de Dieu, noblesse d'aspiration, solidarité, organisation et planification, noms de miséricorde et de paix, ardeur au travail, coopération dans le bien, largeur d'esprit, noms de science et de vigilance, libéralité et don, émulation dans le bien, sérénité du visage.",
            "Méthode : rappel des textes fondateurs et de leurs termes, situations à la balance des valeurs, texte bref réunissant un beau nom et une valeur de conduite, petit projet de classe.",
            "Les énoncés exacts du fascicule papier restent à recopier — aucun énoncé inventé.",
        ]
    else:
        items = [
            "La séance évalue le second ensemble : glorifier le Prophète et remplir ses droits, pardon et indulgence, bon compagnonnage, reconnaissance des mérites d'autrui, amour de la famille du Prophète et de ses compagnons, excuses, réconciliation entre les gens, réconfort des cœurs.",
            "Méthode du premier ensemble : rappel des textes et de leurs termes, situations à la balance des valeurs, texte réunissant deux valeurs de la fraternité de foi, projet de classe reliant l'élève à la vie de la famille du Prophète et de ses compagnons.",
            "Les énoncés exacts du fascicule papier restent à recopier — aucun énoncé inventé.",
        ]
    frf = (f"<h1>{L['titleFr']}</h1>\n{HEAD_FR_ANACHITA}\n{fr}\n"
           f"<p>Réserves de consignation : les énoncés exacts des exercices et des situations vivent dans le fascicule papier ; le cadre livré ne comporte aucun énoncé inventé — la séance est à compléter depuis l'original ministériel.</p>\n{retenir(items)}")
    pose_lesson(d, doc, html, frf)
    logs.append(f"[{doc}] leçon d'activités ({n_unite} ensemble) : cadre seulement, 0 énoncé inventé")

# -------------------------------------------------------------- 224 : فهرس المصادر والمراجع
doc = "pdf-mut23h2t-224"
s = ia4[doc]
L = next(x for x in d["lessons"] if x["docId"] == doc)
ar = clean_ar(s["html"], "يُستبدل من المذكرة الوزارية الرسمية عند توفّرها")
fr = clean_fr(s["htmlFr"], "à substituer par les éditions de la note ministérielle dès disponibilité")
html = f"<h1>{L['titleAr']}</h1>\n{HEAD_AR_MASADIR}\n{ar}"
frf = (f"<h1>{L['titleFr']}</h1>\n{HEAD_FR_MASADIR}\n{fr}\n"
       f"{retenir([
           'Textes fondateurs : muṣḥaf marocain (Warš de Nāfiʿ), Ṣaḥīḥ al-Bukhārī (m. 256), Ṣaḥīḥ Muslim (m. 261), Jāmiʿ al-Tirmidhī (m. 279), Sunan Abī Dāwūd (m. 275).',
           "Šuʿab al-īmān d'al-Bayhaqī (m. 458) pour la perfection dans l'œuvre ; la Sīra d'Ibn Hishām (m. 218) pour le plan de l'hégire.",
           'La liste ministérielle exacte (éditions, pages) reste à confronter et à substituer depuis la note officielle — la liste livrée sert de sources de travail assurées.',
       ])}")
pose_lesson(d, doc, html, frf)

# -------------------------------------------------------------- 225 : فهرس الموضوعات
doc = "pdf-mut23h2t-225"
s = ia4[doc]
L = next(x for x in d["lessons"] if x["docId"] == doc)
ar = clean_ar(s["html"], "يُقابَل بفهرس الفصل الوزاري عند توفّر الأصل")
fr = clean_fr(s["htmlFr"], "à confronter dès disponibilité du fascicule")
OLD_AR = "<p>أدب الطاعة والبر: أداب تطبيقها في الحياة اليومية للأسرة والمدرسة.</p>"
OLD_FR = "<p>Bienséance de l'obéissance et de la piété filiale : pratiques de la vie quotidienne familiale et scolaire.</p>"
assert OLD_AR in ar, "entrée أدب الطاعة والبر (AR) introuvable au فهرس"
assert OLD_FR in fr, "entrée FR introuvable au فهرس"
ar = ar.replace(OLD_AR, "")
fr = fr.replace(OLD_FR, "")
logs.append("[pdf-mut23h2t-225] فهرس : entrée « أدب الطاعة والبر » retirée (aucune leçon de ce livre ne la porte — drift IA-4)")
html = f"<h1>{L['titleAr']}</h1>\n{HEAD_AR_FAHRES}\n{ar}"
frf = (f"<h1>{L['titleFr']}</h1>\n{HEAD_FR_FAHRES}\n{fr}\n"
       f"{retenir([
           "L'index couvre les deux ensembles de valeurs du livre et les deux séances d'activités.",
           'Il reprend la constante marocaine de l\'amour de la famille du Prophète et de ses compagnons, constante de foi sunnite.',
           "L'index imprimé officiel reste à confronter dès la disponibilité du fascicule.",
       ])}")
pose_lesson(d, doc, html, frf)

# -------------------------------------------------------------- écriture
save_book(d, BOOK)
n_done = sum(1 for x in d["lessons"] if (x.get("htmlFr") or "").strip())
print(f"poses B : livre usul-qiyam-5ep rempli = {n_done}/26")
for l in logs:
    print(" ", l)
