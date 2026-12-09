#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R805 — taqtit-tanawi-3, poses A : entrées 337-341 (front-matière + leçons 1-3).
Livraison IA-4 parties 1 : compositions pédagogiques fondées sur la science mīqāt marocaine
(al-Marrākushī, al-ʿAlamī) — matn poétique introuvable en ligne, aucune bay inventée.
Balises IA-4 [A REMPLACER] remplacées par balise arabe honnête + notes leçon."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "taqtit-tanawi-3"
BAL = "[النص الرسمي من الكتاب المدرسي في انتظار توفُّره — العرض العلمي هنا مؤلَّف تعليميًا وفق أصول الميقات المغربي (المراكشي، العلمي)]"
L = []

L.append(lesson(BOOK, "pdf-mut23h2w-337",
    "Entrée de front-matière : la grille de répartition hebdomadaire et périodique des leçons sur l'année.",
    "Leçon 1",
    "جدول التوزيع الأسبوعي والدوري لدروس التوقيت عبر السنة الدراسية — توزيع الثلاث والعشرين درسًا وحصتَي الأنشطة على فصلين:\n" + bq([
        "- الفصل الأول (من مدخل التعديل إلى عرض القمر المرئي): الدروس من المدخل إلى عرض القمر الحقيقي ومقومه، ثم أنشطة لاستثمار التعلمات ودعمها.",
        "- الفصل الثاني (من عرض القمر المرئي إلى أوجه الحكم): دروس رؤية الهلال من قوس الرؤية إلى أوجه الحكم، ثم أنشطة ختامية تراكمية.",
        "- الخواتم: منظومة الجامع المفيد، كشاف المصطلحات، تراجم الأعلام، فهارس المصادر والمحتويات."]) + "\n" + BAL,
    [("La grille de l'année",
      "L'entrée porte la grille ministérielle de répartition hebdomadaire et périodique : les 23 leçons de la matière et les deux séances d'activités se distribuent sur deux périodes. La première couvre la chaîne du calcul (de l'introduction à la taʿdīl jusqu'à la latitude visible de la lune) ; la seconde couvre le dossier de la visibilité du croissant (de l'arc de vision aux critères du jugement). Les annexes (la manzūma, le lexique, les biographies, les index) ferment l'année."),
     ("La logique de la progression",
      "La progression suit exactement la marche du calcul du compitiste : d'abord les outils (arithmétique sexagésimale, interpolation), puis les positions moyennes et leurs équations, puis les grandeurs visibles, enfin le jugement — la leçon-couronne sur la visibilité du croissant, qui est l'objet pratique du taqṭīṭ au Maroc (les débuts de Ramaḍān et de Shawwāl). La grille exacte du fascicule reste à recopier dès son retour.")],
    ["Grille : 23 leçons + 2 séances d'activités en deux périodes + annexes.",
     "Période 1 = la chaîne du calcul ; période 2 = le dossier de la visibilité du croissant.",
     "La grille exacte du fascicule officiel reste à recopier (indisponible)."],
    "grille ministérielle exacte indisponible (fascicule 404) — repère composé d'après la structure du livre, à recopier du fascicule officiel."))
L.append(lesson(BOOK, "pdf-mut23h2w-338",
    "Entrée de front-matière : le schéma régulateur des grandes étapes de la taʿdīl.",
    "Leçon 2",
    "خطاطة ناظمة لمراحل عملية التعديل الكبرى — من الأصول إلى الموقع المرئي للقمر وقت الغروب:\n" + bq([
        "1. جداول الأصول (العلامة، الحركات الوسطيتين).",
        "2. مركز الشمس وحركتا الشمس والقمر الوسطيتان.",
        "3. مقوم الشمس الحقيقي ورد الزمن الوسطي إلى الحقيقي.",
        "4. أدلة طول القمر الخمسة ومقوم القمر الحقيقي والبعد المطلق.",
        "5. ساعة الاجتماع وجزؤها، عرض القمر الحقيقي والمرئي.",
        "6. البعد المعدل وقوس النور وقوس الرؤية وقوس المكث.",
        "7. الميول والسعات والارتفاع — ثم أوجه الحكم بإمكانية الرؤية."]) + "\n" + BAL,
    [("La chaîne complète du calcul",
      "Le schéma régulateur déploie la chaîne complète de la taʿdīl en sept étapes : les tables de base (uṣūl — la ʿalāma et les mouvements moyens) ; le centre du soleil et les mouvements moyens ; l'équation vraie du soleil et le retour du temps moyen au temps vrai ; les cinq preuves lunaires jusqu'à l'équation vraie de la lune et la distance absolue ; l'heure de la conjonction et la latitude lunaire ; les grandeurs de synthèse (distance corrigée, arcs de lumière, de vision, de séjour) ; enfin les déclinaisons, amplitudes et hauteurs qui alimentent le jugement de visibilité."),
     ("La fonction du schéma",
      "Le schéma est la carte de navigation de l'année : chaque leçon s'y rattache à son rang, et le lycéen voit d'un seul regard où il se trouve dans le calcul. Au stade du jugement final, la chaîne se relit en sens inverse : chaque critère de la leçon 22 renvoie à l'une des étapes du schéma. Le schéma exact du manuel reste à recopier dès son retour.")],
    ["Sept étapes : uṣūl → mouvements moyens → équations solaire et lunaire → conjonction → arcs de synthèse → grandeurs d'horizon → jugement.",
     "Carte de navigation : chaque leçon à son rang, relue en sens inverse au moment du jugement.",
     "Le schéma exact du manuel reste à recopier (indisponible)."],
    "schéma exact du manuel indisponible (fascicule 404) — repère composé d'après la chaîne du calcul du manuel, à recopier du fascicule officiel."))
L.append(lesson(BOOK, "pdf-mut23h2w-339",
    "Elle introduit la science de la taʿdīl — la correction des positions calculées.",
    "Leçon 3",
    "التعديل في اصطلاح أهل الميقات: تقويم المواضع الفلكية المحسوبة بالجداول (الأصول) لتطابق الواقع المرئي؛ وهو عملهم اليومي في استخراج مواضع الشمس والقمر والكواكب لاستجلاء أحوالها. وقد ألف فيه المراكشي في باب التعديل من جامعه، والعلمي في تقريبه.\n" + BAL,
    [("La définition de la taʿdīl",
      "La taʿdīl (correction) chez les compitistes (ahl al-mīqāt) : l'ajustement des positions célestes calculées à partir des tables (uṣūl) pour les faire coïncider avec le réel observé — c'est le geste quotidien du computiste pour extraire les positions du soleil, de la lune et des planètes. La taʿdīl n'est pas une correction d'erreur : elle est le passage du modèle moyen (uniforme) au modèle visible (réel)."),
     ("Les deux pôles et les sources",
      "La science a deux pôles : l'aspect opératoire (l'arithmétique sexagésimale qui fait vivre les tables) et l'aspect théorique (ʿilm al-hayʾa — la doctrine des sphères qui explique pourquoi les équations sont nécessaires). Les sources de l'année : le bāb de la taʿdīl du Jāmiʿ al-mabādī wa-l-ghāyāt d'al-Marrākushī — la somme du mīqāt occidental —, et l'approche d'al-ʿAlamī (al-Jāmiʿ al-Mufīd et son auto-commentaire Taqrīb al-baʿīd) qui produit les tables modernes (al-Rāṣid al-Jadīd) sur lesquelles le manuel travaille.")],
    ["taʿdīl : ajuster les positions calculées (uṣūl) au réel observé — passage du moyen au visible.",
     "Deux pôles : opératoire (arithmétique sexagésimale) et théorique (ʿilm al-hayʾa).",
     "Sources : le bāb de la taʿdīl du Jāmiʿ d'al-Marrākushī ; al-Jāmiʿ al-Mufīd d'al-ʿAlamī et son Taqrīb al-baʿīd."]))
L.append(lesson(BOOK, "pdf-mut23h2w-340",
    "Elle traite les quatre opérations de l'arithmétique sexagésimale — la base de toute l'année.",
    "Leçon 4",
    "العمليات الأربع (الجمع والطرح والضرب والقسمة) في الحساب الستيني، أي الحساب على قاعدة الستين كما في الدرجات والدقائق والثواني والثوالث؛ مع القاعدة أن الستين من كل مرتبة تساوي واحدة من المرتبة الأعلى.\n"
    "ومثال الجمع: 25 درجة 30 دقيقة 15 ثانية + 40 درجة 40 دقيقة 50 ثانية = 66 درجة 11 دقيقة 5 ثوانٍ.\n"
    "ومثال الطرح: 120 درجة 45 دقيقة 30 ثانية − 65 درجة 50 دقيقة 45 ثانية = 54 درجة 54 دقيقة 45 ثانية، والمرجع بالاقتراض من المرتبة الأعلى.\n" + BAL,
    [("La base 60 et les opérations",
      "L'astronomie du taqṭīṭ travaille en base 60 : un degré (daraja) = 60 minutes (daqīqa), une minute = 60 secondes (thāniya), une seconde = 60 tierces (thālitha). Les quatre opérations s'y conduisent comme dans le système décimal ordinaire, à cela près que la retenue vaut 60 et non 10 : addition et soustraction directes avec alignement des colonnes de même rang ; multiplication et division avec transfert de rangs. La clef de l'habileté : tout report supérieur ou égal à 60 devient une unité du rang supérieur."),
     ("Exemples travaillés",
      "Addition : 25°30'15\" + 40°40'50\" = 66°11'5\" — les 65 secondes deviennent 1 minute 5 secondes, les 71 minutes deviennent 1 degré 11 minutes. Soustraction : 120°45'30\" − 65°50'45\" = 54°54'45\" — par emprunt aux rangs supérieurs (les 30 secondes empruntent une minute : 90\" − 45\" = 45\" ; les 44 minutes empruntent un degré : 104' − 50' = 54'). Ces deux exemples sont le gabarit de tous les calculs de l'année.")],
    ["Base 60 : degré, minute, seconde, tierce — la retenue vaut 60, non 10.",
     "Addition 25°30'15\" + 40°40'50\" = 66°11'5\" ; soustraction par emprunt : 120°45'30\" − 65°50'45\" = 54°54'45\".",
     "La clef : tout report ≥ 60 devient une unité du rang supérieur."]))
L.append(lesson(BOOK, "pdf-mut23h2w-341",
    "Elle traite l'interpolation entre les deux lignes — la première opération technique de l'année.",
    "Leçon 5",
    "التعديل لما بين السطرين: استخراج قيمة الجدول لمدخل واقع بين صفين من صفوفه؛ وذلك بضرب فضل المدخل في فضل الصفين وقسمة الحاصل على الفضل بين المدخلين، ثم إلحاق الحاصل بقيمة الصف الأعلى.\n"
    "ومثال: جدول على كل عشر درجات، قيمة الثلاثين 2 درجة 10 دقائق، وقيمة الأربعين 2 درجة 30 دقيقة، والمدخل 34 درجة: فضله أربعة، والنسبة أربعة أخماس، والفضلة عشرون دقيقة، فالحاصل ثماني دقائق، والقيمة المطلوبة 2 درجة 18 دقيقة.\n" + BAL,
    [("La règle de l'interpolation",
      "Les tables des uṣūl donnent les valeurs par pas fixes (par exemple chaque degré). Quand la donnée d'entrée tombe entre deux lignes, on calcule la valeur intermédiaire proportionnellement : multiplier l'excédent de l'entrée par l'écart des valeurs des deux lignes, diviser par l'écart des entrées, et ajouter le quotient à la valeur de la ligne supérieure. C'est la règle qui fait vivre les tables sans les calculer à l'infini — l'équivalent, dans la tradition marocaine, de l'interpolation linéaire moderne."),
     ("Exemple travaillé",
      "Table à pas de 10 degrés : la valeur à 30° est 2°10', celle à 40° est 2°30'. Pour l'entrée 34° : l'excédent est 4, la proportion 4/10, l'écart des valeurs 20 minutes — le quotient est 8 minutes, et la valeur cherchée est 2°18'. Doctrine : l'interpolation est l'opération la plus fréquente de l'année — chaque entrée de table entre deux lignes la réclame.")],
    ["Interpolation : excédent × écart des valeurs ÷ écart des entrées, ajouté à la ligne supérieure.",
     "Exemple : à 34° d'une table à pas 10 (2°10' à 30°, 2°30' à 40°) → 2°18'.",
     "L'opération la plus fréquente de l'année — chaque entrée entre deux lignes la réclame."]))

pose_lessons(BOOK, L)
