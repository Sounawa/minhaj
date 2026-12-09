#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R804 — ulum-hadith-tanawi-3, poses C : N13-N18 (pdf-mut23h31-541 → 546)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "ulum-hadith-tanawi-3"
L = []

L.append(lesson(BOOK, "pdf-mut23h31-541",
    "Séance d'activités de consolidation de la deuxième période (leçons 8 à 12).",
    "Leçon 13",
    "أنشطة وتطبيقات على دروس السابق واللاحق والمهمل، إنكار الشيخ، المسلسل، وصيغ أداء الحديث الثلاث.\n"
    "ومن الأنشطة المقترحة في هذه الحصة:\n" + bq([
        "- حل مسألتين: تحديد السابق واللاحق من تواريخ الوفاة؛ ورفع الإهمال بتخصيص أحد المتشابهين بالاسم.",
        "- تصنيف عبارات الأداء المعروضة (سمعت، أخبرني، عن، ناولني) وبيان حكم كل واحدة عند المضطرب.",
        "- بحث حديث من حدث ونسي: وصف موقعه من إنكار الشيخ وحكمه.",
        "- أمثلة المسلسل (بالصيغة، باليد، بالمكان) وبيان علة التسلسل في كل مثال."]),
    [("La place de la séance",
      "Deuxième période close : applications sur sābiq/lāḥiq, muḥmal, déni du maître, musalsal et les trois volets des formules d'émission. Le travail se fait sur des chaînes présentées et des formules classées."),
     ("Exemples d'activités proposées",
      "Quatre familles d'exercices : résoudre une double question — déterminer sābiq et lāḥiq d'après les dates de mort, et lever le muḥmal en désignant l'un des homonymes ; classer des formules d'émission présentées (samiʿtu, anbaʾanī, ʿan, nāwalanī) avec le jugement de chacune chez le mudallis ; situer le hadith « man ḥaddaṯa wa-nasiya » dans le dossier du déni du maître et son jugement ; produire des exemples de musalsal (par la formule, par la main, par le lieu) et expliquer la cause de l'accord dans chaque cas. Les énoncés exacts du fascicule restent indisponibles — la séance est composée de travail.")],
    ["La séance applique les dossiers du lien : ordre, homonymes, déni, musalsal, formules.",
     "Exercices sur chaînes présentées et formules classées.",
     "Les énoncés officiels du fascicule restent à recopier (indisponible)."],
    "les exercices exacts du fascicule habous sont indisponibles (portail hors service) — la séance est composée à partir des chapitres du cours, à remplacer par les énoncés officiels."))
L.append(lesson(BOOK, "pdf-mut23h31-542",
    "Elle traite les catégories du hadith selon l'exactitude des noms des transmetteurs.",
    "Leçon 14",
    "قال حفظ: «ثُمَّ الرُّوَاةُ إِنِ اتَّفَقَتْ أَسْمَاؤُهُمْ وَأَسْمَاءُ آبَائِهِمْ فَصَاعِدًا، وَاخْتُلِفَتْ أَشْخَاصُهُمْ: فَهُوَ الْمُتَّفِقُ وَالْمُفْتَرِقُ. وَإِنِ اتَّفَقَتِ الأَسْمَاءُ خَطًّا وَاخْتَلَفَتْ نُطْقًا: فَهُوَ الْمُؤْتَلِفُ وَالْمُخْتَلِفُ. وَإِنِ اتَّفَقَتِ الأَسْمَاءُ وَاخْتَلَفَتِ الآبَاءُ، أَوْ بِالْعَكْسِ: فَهُوَ الْمُتَشَابِهُ، وَكَذَا إِنْ وَقَعَ الاتِّفَاقُ فِي الاسْمِ وَاسْمِ الأَبِ وَالاخْتِلافُ فِي النِّسْبَةِ. وَيَتَرَكَّبُ مِنْهُ وَمِمَّا قَبْلَهُ أَنْوَاعٌ: مِنْهَا أَنْ يَحْصُلَ الاتِّفَاقُ أَوِ الاشْتِبَاهُ إِلَّا فِي حَرْفٍ أَوْ حَرْفَيْنِ، أَوْ بِالتَّقْدِيمِ وَالتَّأْخِيرِ أَوْ نَحْوَ ذَلِكَ.»",
    [("Les trois paires de genres",
      "al-muttafiq wa-l-muftariq : les noms et les ascendants s'accordent, les personnes diffèrent — des homonymes à lignée commune portant le même nom, fils du même. al-muʾtalif wa-l-muḫtalif : les noms s'accordent à l'écrit mais divergent à la prononciation — cas fameux des transmetteurs dont la forme écrite se confond. al-mutašābih : les noms s'accordent et les pères diffèrent, ou l'inverse ; de même si l'accord porte sur le nom et le père et la divergence sur la lignée (nasab)."),
     ("Les sous-genres composés",
      "Quand l'accord ou la confusion n'existent qu'en une ou deux lettres, ou par avance ou recul dans l'ordre des noms. Le genre fut compilé par al-Khaṭīb. Doctrine : l'exactitude des noms est la porte de la discipline des chaînes — confondre deux transmetteurs est l'erreur classique des mémorisants ; les registres (al-Mizzī, Taḥdhīb al-kamāl ; Ibn Ḥajar, Taḥdhīb al-taḥdhīb) en sont les instruments.")],
    ["muttafiq/muftariq : noms et ascendants identiques, personnes différentes.",
     "muʾtalif/muḫtalif : accord à l'écrit, divergence à la prononciation ; mutašābih : noms identiques, pères différents (ou l'inverse).",
     "Sous-genres : une à deux lettres de différence, avance/recul des noms — compilé par al-Khaṭīb."]))
L.append(lesson(BOOK, "pdf-mut23h31-543",
    "Elle traite les générations de transmetteurs : naissances, décès, patries et états.",
    "Leçon 15",
    "قال حفظ في الخاتمة: «وَمِنَ الْمُهِمِّ: مَعْرِفَةُ طَبَقَاتِ الرُّوَاةِ وَمَوَالِيدِهِمْ وَوَفَيَاتِهِمْ وَبُلْدَانِهِمْ وَأَحْوَالِهِمْ تَعْدِيلًا وَتَجْرِيحًا وَجَهَالَةً.»",
    [("La connaissance des ṭabaqāt",
      "De la khātima du matn : la connaissance des strates (ṭabaqāt) des transmetteurs — leurs naissances, leurs décès, leurs patries et leurs états en termes de validation, de critique et de jahāla — est du nombre des choses importantes. Les ṭabaqāt : les générations des transmetteurs — celle des grands Compagnons (comme Abū Bakr), puis leurs suivants, puis leurs élèves, etc."),
     ("La valeur du dossier",
      "La connaissance des ṭabaqāt est précieuse : elle contrôle les rencontres possibles entre maître et disciple documentées par les dates. Le genre fut compilé par Ibn Saʿd (al-Ṭabaqāt al-kubrā), al-Bukhārī (son Histoire), Ibn Ḥibbān et Ibn Ḥajar lui-même (Taḥdhīb al-taḥdhīb) — la base de la science des hommes (rijāl). Doctrine : les dates sont le contrôle du lien — sans elles, la chaîne ne se vérifie pas.")],
    ["ṭabaqāt : les générations — naissances, décès, patries, états (taʿdīl, jarḥ, jahāla).",
     "Elles contrôlent les rencontres maître-disciple documentées par les dates.",
     "Compilateurs : Ibn Saʿd, al-Bukhārī, Ibn Ḥibbān, Ibn Ḥajar (Taḥdhīb al-taḥdhīb)."]))
L.append(lesson(BOOK, "pdf-mut23h31-544",
    "Elle traite la balance du droit des hommes : la critique (jarḥ) et la réhabilitation (taʿdīl).",
    "Leçon 16",
    "قال حفظ: «وَمَرَاتِبُ الْجَرْحِ: وَأَسْوَؤُهَا الْوَصْفُ بِأَفْعَلَ، كَأَكْذَبِ النَّاسِ، ثُمَّ دَجَّالٌ أَوْ وَضَّاعٌ أَوْ كَذَّابٌ. وَأَسْهَلُهَا: لَيِّنٌ، أَوْ سَيِّئُ الْحِفْظِ، أَوْ فِيهِ مَقَالٌ. وَمَرَاتِبُ التَّعْدِيلِ: وَأَرْفَعُهَا الْوَصْفُ بِأَفْعَلَ: كَأَوْثَقِ النَّاسِ، ثُمَّ مَا تَأَكَّدَ بِصِفَةٍ أَوْ صِفَتَيْنِ: كَثِقَةٍ ثِقَةٍ، أَوْ ثِقَةٍ حَافِظٍ. وَأَدْنَاهَا مَا أَشْعَرَ بِالْقُرْبِ مِنْ أَسْهَلِ التَّجْرِيحِ: كَشَيْخٍ. وَتُقْبَلُ التَّزْكِيَةُ مِنْ عَارِفٍ بِأَسْبَابِهَا، وَلَوْ مِنْ وَاحِدٍ عَلَى الأَصَحِّ. وَالْجَرْحُ مُقَدَّمٌ عَلَى التَّعْدِيلِ إِنْ صَدَرَ مُبَيَّنًا مِنْ عَارِفٍ بِأَسْبَابِهِ، فَإِنْ خَلَا عَنِ التَّعْدِيلِ: قُبِلَ مُجْمَلًا عَلَى الْمُخْتَارِ.»",
    [("Les degrés du jarḥ et du taʿdīl",
      "Degrés du jarḥ : le pire, la forme du superlatif (« le plus grand menteur des hommes »), puis « dağğāl », « faiseur de mensonges » (waḍḍāʿ), « menteur » (kadhdhāb) ; le plus léger : « souple » (layyin), « mauvaise mémoire », « il y a un propos sur lui ». Degrés du taʿdīl : le plus haut, le superlatif (« le plus digne de confiance des hommes »), puis le redoublement d'attributs (« thiqa thiqa », « thiqa ḥāfiẓ ») ; le plus bas, ce qui approche du jarḥ léger : « vieil homme » (shaykh)."),
     ("Les règles de fond",
      "La tazkiya est reçue d'un connaisseur de ses causes, même d'un seul selon le plus juste ; le jarḥ a préséance sur le taʿdīl quand il vient d'un connaisseur explicite de ses raisons ; sans justification, le taʿdīl seul tenu est admis globalement — le choix du matn. Doctrine : la balance des hommes a ses échelons nommés ; le jarḥ motivé prime — la prudence du droit des chaînes.")],
    ["jarḥ du pire au léger : superlatif, dağğāl, waḍḍāʿ, kadhdhāb — puis layyin, faible mémoire, propos.",
     "taʿdīl du plus haut au léger : superlatif, thiqa thiqa / thiqa ḥāfiẓ — puis shaykh.",
     "Tazkiya d'un connaisseur (même un seul) ; jarḥ motivé : préséance ; taʿdīl nu : admis globalement."]))
L.append(lesson(BOOK, "pdf-mut23h31-545",
    "Elle traite la connaissance des kunya et des noms — les neuf dossiers de la khātima.",
    "Leçon 17",
    "قال حفظ في الخاتمة: «وَمِنَ الْمُهِمِّ مَعْرِفَةُ كُنَى الْمُسَمِّينَ وَأَسْمَاءِ الْمُكَنِّينَ، وَمَنِ اسْمُهُ كُنْيَتُهُ، وَمَنِ اخْتُلِفَ فِي كُنْيَتِهِ، وَمَنْ كَثُرَتْ كُنَاهُ أَوْ نُعُوتُهُ، وَمَنْ وَافَقَتْ كُنْيَتُهُ اسْمَ أَبِيهِ أَوْ بِالْعَكْسِ، أَوْ كُنْيَتُهُ كُنْيَةُ زَوْجَتِهِ، وَمَنْ نُسِبَ إِلَى غَيْرِ أَبِيهِ، أَوْ إِلَى غَيْرِ مَا يَسْبِقُ إِلَى الْفَهْمِ، وَمَنِ اتَّفَقَ اسْمُهُ وَاسْمُ أَبِيهِ وَجَدِّهِ، أَوِ اسْمُ شَيْخِهِ وَشَيْخُ شَيْخِهِ فَصَاعِدًا، وَمَنِ اتَّفَقَ اسْمُ شَيْخِهِ وَالرَّاوِي عَنْهُ.»",
    [("Les neuf dossiers de la khātima",
      "Les kunya des nommés et les noms des surnommés ; celui dont le nom est sa kunya ; celui dont la kunya est disputée ; celui dont les kunya ou les surnoms se multiplient ; celui dont la kunya correspond au nom de son père ou l'inverse ; celui dont la kunya égale la kunya de son épouse ; celui rapporté à autre que son père ou à ce qui n'est pas d'abord compris ; celui dont le nom, celui du père et du grand-père s'accordent, ou le nom de son maître et du maître de son maître ; celui dont le nom du maître et du transmetteur d'après lui s'accordent."),
     ("Le genre et ses compilateurs",
      "La kunya est l'appellation « Abū... » (père de...) — le genre fut compilé par Muslim ibn al-Ḥağğāğ (al-Kunā wa-l-asmāʾ) et al-Nasāʾī — base de l'identification des transmetteurs. Doctrine : la kunya n'est pas un ornement : elle distingue les personnes là où les noms se confondent.")],
    ["Neuf dossiers : kunya/noms, nom=kunya, kunya disputée, multiplication, kunya=nom du père, kunya de l'épouse, attribution à autrui, noms alignés, maître et disciple.",
     "La kunya = l'appellation « Abū... » — compilée par Muslim (al-Kunā wa-l-asmāʾ) et al-Nasāʾī.",
     "Elle distingue les personnes là où les noms se confondent."]))
L.append(lesson(BOOK, "pdf-mut23h31-546",
    "Elle complète le dossier des homonymes : ceux dont les noms s'accordent alors que leurs personnes diffèrent.",
    "Leçon 18",
    "[المرجع: مباحث باب المتفق والمفترق والمتشابه — الدرس 14.]\n"
    "واستكمال معرفة من اتفقت أسماؤهم وأسماء آبائهم واختلاف أشخاصهم، وتطبيقات على رجال القراءات ورجال الحديث المشهورين.",
    [("Le dossier spécial des homonymes",
      "Complément de la leçon 14 : la connaissance de ceux dont les noms s'accordent totalement (ascendants compris) alors que leurs personnes diffèrent — le cas typique des homonymes de la chaîne des qurrāʾ (les deux Warsh, les Ḥafṣ...). Le muttafiq-muftariq (même nom, même père, autres personnes) est le genre auquel Ibn Ḥajar consacre son propre recueil."),
     ("La règle pédagogique",
      "L'élève apprend à ne pas fusionner deux transmetteurs — erreur classique des mémorisants. Application : distinguer les noms des lignées en consultant les registres (al-Mizzī, Taḥdhīb al-kamāl ; Ibn Ḥajar, Taḥdhīb al-taḥdhīb) — la technique de la discipline des chaînes. Doctrine : l'homonymie se résout par le registre — dates, patries, chaînes, maîtres ; la fusion est le premier piège du débutant.")],
    ["Homonymes totaux (noms + ascendants) : le cas des qurrāʾ — les deux Warsh, les Ḥafṣ.",
     "Ibn Ḥajar a consacré au genre son propre recueil.",
     "La résolution passe par les registres : dates, patries, chaînes, maîtres — jamais la fusion."]))

pose_lessons(BOOK, L)
