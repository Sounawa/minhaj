#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R802 — fikr-islami-tanawi-2, poses B : les 7 leçons IA-4 des parties 4-5, réattribuées PAR TITRE
(le « L19-L24 » d'IA-4 correspond aux docIds 161-166, sa « L25 » au docId 167)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "fikr-islami-tanawi-2"
L = []

L.append(lesson(BOOK, "pdf-mut23h2r-161",
    "Elle traite les actes de Dieu selon le dialogue de la philosophie et du kalām.",
    "Leçon 20",
    "أفعال الله تعالى:\n" + bq([
        "الخلق، والإيجاد، والرزق، والإحياء، والإماتة. تلتقي الفلسفة والكلام: أن لله صفة الإيجاد؛ فالفلاسفة يقولون الإصدار، والمتكلمون يقولون الخلق — اختلاف لفظ قد يخفي موافقة: أن كل شيء منه تعالى."]),
    [("Le recensement du manuel",
      "Les actes de Dieu recensés par la leçon : la création, la génération, la subsistance (rizq), la vivification et la mort. Le débat scolaire : kalām et falsafa se retrouvent sur le fait que Dieu est responsable de ces œuvres — les philosophes disent « l'émanation » (émettre de l'acte pur), les mutakallimūn disent « la création » — divergence de vocabulaire qui peut cacher une harmonie : l'un dit la production et l'autre la causalité, le discours se recouvre dans la conclusion commune que tout vient de Lui."),
     ("La doctrine",
      "L'agencement philosophico-théologique tient en une phrase : Dieu crée librement selon sa sagesse ; l'existence du monde n'est jamais un hasard. La leçon prépare les thèmes qui suivent — l'âme, la liberté — où le même dialogue des langages se poursuit.")],
    ["Cinq actes recensés : création, génération, subsistance, vivification, mort.",
     "émanation (philosophes) / création (mutakallimūn) : vocabulaires qui se recouvrent.",
     "Dieu crée librement selon sa sagesse — l'existence du monde n'est pas un hasard."]))
L.append(lesson(BOOK, "pdf-mut23h2r-162",
    "Elle traite l'âme et l'être humain selon le schéma avicennien.",
    "Leçon 21",
    "النفس عند ابن سينا ثلاثة أنواع:\n" + bq([
        "النفس النامية (النمو والتغذية والتوالد)، والنفس الحيوانية (الإدراك والحركة والشهوة)، والنفس الناطقة (العقل والإرادة). والإنسان جوهر مفارق واحد، والنفس الناطقة تفارق الجسم في ثبوتها."]),
    [("Le schéma des trois âmes",
      "L'âme et l'être humain, volet le plus lu du manuel. Schéma avicennien : trois âmes — l'âme végétative (croissance, nutrition, reproduction), l'âme animale (perception, mouvement, appétits), l'âme parlée (nafs nāṭiqa : l'intelligence et la volonté rationnelle). L'homme est une unité : une seule âme, dont les degrés se tiennent, unie à un corps."),
     ("La doctrine de l'immortalité rationnelle",
      "L'âme parlée est substance indépendante du corps — substance, pas accident, preuve par la pensée qui n'a pas d'organe. Doctrine liée à la leçon suivante : si l'âme est capable de nouveauté, elle est capable de responsabilité — la leçon sur l'âme fonde celle sur la liberté.")],
    ["Trois âmes : végétative, animale, parlée — l'homme en est l'unité.",
     "L'âme parlée est substance indépendante du corps (preuve : la pensée sans organe).",
     "Âme capable de nouveauté → capable de responsabilité : pont vers la leçon suivante."]))
L.append(lesson(BOOK, "pdf-mut23h2r-163",
    "Elle traite la liberté et la responsabilité dans la philosophie islamique.",
    "Leçon 22",
    "الحرية والمسؤولية:\n" + bq([
        "يقرر الفيلسوف المسلم أن الإنسان ذو اختيار وذو مسؤولية في أفعاله — خلاف ما في أصول الجبرية ومنعهم القرائية؛ والتوفيق بينهما: يخلق الله الفعل ولا يبطل اختيار العبد، وعلى الكسب الذي هو الاختيار الواقع بين الاضطرار والاستقلال."]),
    [("La position de l'école",
      "Liberté et responsabilité. La position de la philosophie islamique, conforme à la ligne sunnite : l'homme possède une volonté (irāda) réelle, pensée comme choix (ikhtiyār) — opposée à la fois aux Jabriyya (qui nient l'initiative humaine) et à l'autonomie des Qadariyya (qui nient l'emprise divine)."),
     ("La réconciliation et la conséquence",
      "La réconciliation est celle du kasb : Dieu crée l'acte sans anéantir le choix du serviteur. Conséquence : la responsabilité morale et légale — l'homme répondra devant Dieu de ses actes. Doctrine du manuel : la liberté n'est pas l'indépendance ontologique — c'est la portée effective de l'humain sur son chemin.")],
    ["L'homme a une volonté réelle : ni le déterminisme des Jabriyya ni l'autonomie des Qadariyya.",
     "Le kasb : Dieu crée l'acte sans anéantir le choix du serviteur.",
     "La liberté n'est pas l'indépendance ontologique — c'est la portée effective du choix."]))
L.append(lesson(BOOK, "pdf-mut23h2r-164",
    "Elle ouvre le triptyque des valeurs : les valeurs sociales.",
    "Leçon 23",
    "القيم الاجتماعية في الفلسفة الإسلامية تدور على:\n" + bq([
        "العدل رأسي القيم، والرحمة، والتعاون، والإيثار. تنظم العلاقات بين أفراد المجتمع، وتشدها إلى الغاية الاجتماعية التي بيَّنها الفارابي في المدينة الفاضلة."]),
    [("Le recensement",
      "Première leçon du triptyque d'éthique : les valeurs sociales, qui règlent la vie en commun. Les valeurs qui gouvernent le rapport aux autres : la justice (ʿadl) comme socle, la miséricorde (raḥma), la coopération (taʿāwun), l'altruisme (īthār) — chaque valeur adossée à des textes et animée par la théorie de la cité vertueuse d'al-Fārābī."),
     ("La doctrine",
      "Les valeurs ne sont pas un artifice passager : l'ordre social repose sur elles, et le bien de soi et celui du groupe s'articulent jusqu'à leur perfection dans la Madīna fāḍila. La leçon prépare le passage de la valeur sociale à la vertu personnelle (leçon suivante).")],
    ["Quatre valeurs sociales : justice (socle), miséricorde, coopération, altruisme.",
     "Chaque valeur est adossée à des textes et animée par la cité vertueuse.",
     "L'ordre social repose sur les valeurs — bien de soi et bien du groupe s'articulent."]))
L.append(lesson(BOOK, "pdf-mut23h2r-165",
    "Elle traite la vertu comme entraînement de l'âme.",
    "Leçon 24",
    "الفضيلة في الفلسفة الإسلامية:\n" + bq([
        "أن تكون العادة العقلية مسيطرة على الشهوة — الاعتدال بين الإفراط والتفريط. وفضائل الأنفس أربعة أساسية: الحكمة، والشجاعة، والعفة، والعدالة، ولها مواضع من أجزاء النفس."]),
    [("La définition recueillie et islamisée",
      "La vertu (faḍīla) : la définition aristotélicienne recueillie et islamisée — la vertu est l'habitude de l'âme qui établit la part rationnelle en tête sur la part passionnelle, la mesure (iʿtidāl) entre l'excès et le défaut. Le schéma des vertus fondamentales (sagesse, courage, tempérance, justice) correspond aux trois parts de l'âme (leçon 21) et à leurs équilibres."),
     ("La doctrine de l'entraînement",
      "La vertu n'est pas une posture mais un entraînement — elle s'acquiert, s'entretient et se perd ; c'est ce que les manuels d'éthique islamique (comme le Tahdhīb al-akhlāq de Miskawayh) codifient. La leçon relie ainsi la psychologie (trois âmes) à l'éthique (quatre vertus) et à la doctrine du bonheur (leçon suivante).")],
    ["La vertu : habitude de l'âme où la raison domine la passion — mesure entre excès et défaut.",
     "Quatre vertus fondamentales : sagesse, courage, tempérance, justice.",
     "La vertu est un entraînement : elle s'acquiert, s'entretient, se perd (Miskawayh)."]))
L.append(lesson(BOOK, "pdf-mut23h2r-166",
    "Elle traite le bonheur — couronnement du triptyque des valeurs.",
    "Leçon 25",
    "السعادة عند فلاسفة الإسلام:\n" + bq([
        "نهاية الكمال الإنساني، في الدنيا بالاعتدال وضبط النفس وفي اجتماع الحياة الفاضلة، وفي الآخرة بالقرب من الله تعالى — مقاربة الفارابي في المدينة الفاضلة ومقاربة الغزالي في تزكية النفس."]),
    [("Le bonheur, fin de la perfection humaine",
      "Le bonheur (saʿāda) — couronnement de la leçon et du manuel. Idée scolaire : le bonheur est la fin de la perfection humaine, se déclinant en deux volets : le bonheur d'ici-bas (harmonie sociale dans la cité vertueuse) et le bonheur de l'au-delà (la connaissance de Dieu et la proximité)."),
     ("Les deux approches et la doctrine",
      "Chez al-Fārābī la félicité est à la fois politique et métaphysique ; chez al-Ghazālī elle est le fruit de la purification de l'âme (tazkiya). Doctrine : le bonheur n'est pas le plaisir — il se forme dans une éthique de la mesure, couronnée par l'amour de la révélation, la traversée des épreuves entrant dans son prix.")],
    ["Le bonheur est la fin de la perfection humaine : ici-bas (cité vertueuse) et au-delà (proximité de Dieu).",
     "al-Fārābī : félicité politique et métaphysique ; al-Ghazālī : fruit de la tazkiya.",
     "Le bonheur n'est pas le plaisir — il se forme dans l'éthique de la mesure."]))
L.append(lesson(BOOK, "pdf-mut23h2r-167",
    "Elle traite l'apport de la philosophie islamique à la pensée humaine.",
    "Leçon 26",
    "أثر الفلسفة الإسلامية في الفكر الإنساني:\n" + bq([
        "للفلسفة الإسلامية أثر كبير في الفكر الإنساني: نقلت العلوم إلى أوروبا وغذت النهضة الأوروبية، وكان ابن سينا وابن رشد مرجعين في المدارس اللاتينية حتى القرن السادس عشر."]),
    [("Le legs en trois volets",
      "La philosophie islamique irrigue trois volets de la pensée humaine. Premièrement, l'Occident médiéval : par les traductions latines du XIIe siècle (Tolède), Avicenne et Averroès deviennent des références obligées des écoles latines — la métaphysique du Nécessaire nourrit le thomisme, le commentaire aristotélicien avicennien et averroïque façonne la scolastique. Deuxièmement, le renouveau scientifique européen : les écrits médicaux (le Canon) et optiques passent dans le circuit universitaire jusqu'au XVIe siècle."),
     ("La doctrine de lecture",
      "Troisièmement, la pensée islamique moderne et contemporaine : les philosophes du XXe siècle, du Caire à Fès, relient le patrimoine aux questions de la modernité. Doctrine de lecture : la philosophie islamique n'est pas une page tournée — c'est une artère vivante de la pensée mondiale.")],
    ["Trois volets du legs : Occident médiéval, renouveau scientifique, pensée contemporaine.",
     "Avicenne et Averroès, références des écoles latines ; le Canon dans les universités jusqu'au XVIe siècle.",
     "La philosophie islamique est une artère vivante de la pensée mondiale."]))

pose_lessons(BOOK, L)
