#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R804 — ulum-hadith-tanawi-3, poses D : N19-N24 (pdf-mut23h31-547 → 552)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "ulum-hadith-tanawi-3"
L = []

L.append(lesson(BOOK, "pdf-mut23h31-547",
    "Séance d'activités de consolidation de la troisième période (leçons 14 à 18).",
    "Leçon 19",
    "أنشطة وتطبيقات على دروس ضبط أسماء الرواة، طبقات الرواة، الجرح والتعديل، الكنى والأسماء، من اتفقت أسماؤهم.\n"
    "ومن الأنشطة المقترحة في هذه الحصة:\n" + bq([
        "- توزيع المصطلحات على أجناسها: متفق ومفترق، مؤتلف ومختلف، متشابه، مجرد، مفردة، لقب.",
        "- ترتيب مراتب الجرح والتعديل من أسوأها إلى أسهلها، ومن أرفعها إلى أدناها.",
        "- بحث كنية معروفة (أبو هريرة، أبو عبد الله...) وبيان موضوعها في أحد الدفوف التسعة.",
        "- مناقشة قاعدة تقديم الجرح على التعديل المبيَّن على المشهور التفرد."]),
    [("La place de la séance",
      "Troisième période close : applications sur muttafiq/muʾtalif/mutašābih, ṭabaqāt, jarḥ wa-taʿdīl, kunā et les homonymes. Le travail se fait sur des noms présentés et des échelons classés."),
     ("Exemples d'activités proposées",
      "Quatre familles d'exercices : ranger les termes dans leurs genres (muttafiq/muftariq, muʾtalif/muḫtalif, mutašābih, muğarrada, mufrada, laqab) ; ordonner les échelons du jarḥ et du taʿdīl du pire au léger et du plus haut au plus bas ; rechercher une kunya connue (Abū Hurayra, Abū ʿAbd Allāh...) et la situer dans l'un des neuf dossiers ; discuter la règle de préséance du jarḥ motivé sur le taʿdīl. Les énoncés exacts du fascicule restent indisponibles — la séance est composée de travail.")],
    ["La séance consolide la science des hommes : genres, échelons, kunya, préséance du jarḥ.",
     "Exercices sur noms présentés et échelons classés.",
     "Les énoncés officiels du fascicule restent à recopier (indisponible)."],
    "les exercices exacts du fascicule habous sont indisponibles (portail hors service) — la séance est composée à partir des chapitres du cours, à remplacer par les énoncés officiels."))
L.append(lesson(BOOK, "pdf-mut23h31-548",
    "Elle traite les noms abstraits et singuliers, les kunya, les titres et les lignées.",
    "Leçon 20",
    "قال حفظ في الخاتمة: «وَمَعْرِفَةُ الأَسْمَاءِ الْمُجَرَّدَةِ وَالْمُفْرَدَةِ وَالْكُنَى وَالأَلْقَابِ وَالأَنْسَابِ، وَتَقَعُ إِلَى الْقَبَائِلِ وَالأَوْطَانِ بِلَادًا أَوْ ضِيَاعًا أَوْ سِكَكًا أَوْ مُجَاوَرَةً، وَإِلَى الصَّنَائِعِ وَالْحِرَفِ، وَيَقَعُ فِيهَا الاتِّفَاقُ وَالاشْتِبَاهُ كَالأَسْمَاءِ، وَقَدْ تَقَعُ أَلْقَابًا. وَمَعْرِفَةُ أَسْبَابِ ذَلِكَ، وَمَعْرِفَةُ الْمَوَالِي مِنْ أَعْلَى وَمِنْ أَسْفَلِ بِالرِّقِ أَوْ بِالْحِلْفِ، وَمَعْرِفَةُ الإِخْوَةِ وَالأَخَوَاتِ.»",
    [("Les noms, titres et lignées",
      "De la khātima : la connaissance des noms abstraits (muğarrada — seuls sans père ni lignée), singuliers (mufrada — d'un seul nom portés), les kunya, les titres honorifiques (alqāb) et les lignées (ansāb). Les ansāb se rattachent aux tribus et aux patries (villes, villages, ruelles ou voisinage), aux métiers et aux professions — et il s'y produit comme dans les noms : accord et confusion ; certains ansāb deviennent des titres."),
     ("Les dossiers complémentaires",
      "La connaissance des raisons de ces attributions ; la connaissance des clients (mawālī) — des deux sortes, rapportés d'en haut ou par en bas selon l'esclavage ou le pacte (ḥilf) ; la connaissance des frères et sœurs (al-iḫwān wa-l-aḫawāt) — la parenté des transmetteurs complète le registre des hommes. Doctrine : le nom est une carte — tribu, patrie, métier, clientèle y laissent leur trace ; la lecture des noms réclame ces dossiers.")],
    ["muğarrada (sans père), mufrada (un seul nom), kunya, laqab, nasab.",
     "Les ansāb se rattachent aux tribus, patries, métiers — accord et confusion comme dans les noms.",
     "Compléments : causes des attributions, mawālī (esclavage ou pacte), frères et sœurs."]))
L.append(lesson(BOOK, "pdf-mut23h31-549",
    "Elle traite les bienséances du maître et de l'élève — la face éthique de la transmission.",
    "Leçon 21",
    "قال حفظ في الخاتمة: «وَمَعْرِفَةُ آدَابِ الشَّيْخِ وَالطَّالِبِ».\n"
    "وتفصيلها من النزهة: أن ينوي الشيخ نفع الأمة علما؛ وأن يسمع محفوظا غير مبتدع ولا متعنت؛ وأن يفيد المسلمين ولا يبخل عليهم بعلمه؛ وأن يحفظ آداب المجلس، ويضبط ما يقول.\n"
    "وللطالب: أن يحسن الأدب مع شيخه قولا وفعلا، وأن يلزم مجالس السماع، ولا يشغب فيها، وأن يكتب ما سمعه تاما ويعتني بالتقييد والضبط، وأن لا يدع الاستفادة لحياء أو تكبر، وأن يذاكر بمحفوظه ليرسخ في ذهنه، وأن يرشد غيره لما سمعه.",
    [("Les bienséances du maître",
      "Sa première règle est l'intention — n'enseigner que pour l'utilité de la communauté ; il transmet ce qu'il a mémorisé sans afféterie ni entêtement ; il ne thésaurise pas sa science aux croyants ; il garde le protocole du cercle (majlis) et est soigneux dans ce qu'il rapporte."),
     ("Les bienséances de l'élève et doctrine",
      "Respect absolu du maître en parole et en action ; assiduité aux séances d'écoute sans y faire de bruit ; écriture complète de ce qu'il entend avec soin de la notation et de la rigueur ; ne laisser passer aucune utilité par pudeur ou orgueil ; réviser son mémorisé pour qu'il demeure ferme dans l'esprit ; et guider les autres vers ce qu'il a appris. Al-Ağurrī, al-Khaṭīb (al-Kifāya) et al-Nawawī (Taqrīb) ont déployé cette éthique — le matn la rappelle comme la porte de la maîtrise.")],
    ["Maître : intention pour la communauté, mémorisé sans entêtement, générosité, protocole du majlis.",
     "Élève : respect, assiduité, écriture complète, ni pudeur ni orgueil, révision, guidance d'autrui.",
     "L'éthique déployée par al-Ağurrī, al-Khaṭīb (al-Kifāya) et al-Nawawī — la porte de la maîtrise."]))
L.append(lesson(BOOK, "pdf-mut23h31-550",
    "Elle traite les conditions de la réception et de l'émission — l'âge et l'aptitude.",
    "Leçon 22",
    "من النزهة: «الأصح اعتبار سن التحمل بالتمييز، هذا في السماع. وقد جرت عادة المحدثين بإحضارهم الأطفال في مجالس الحديث ويكتبون لهم أنهم حضروا، ولابد لهم في مثل ذلك من إجازة المسمع. والأصح في سن الطالب بنفسه أن يتأهل لذلك. ويصح تحمل الكافر أيضا إذا أداه بعد إسلامه، وكذا الفاسق من باب أولى إذا أداه بعد توبته وثبوت عدالته. وأما الأداء فلا اختصاص له بزمن معين بل يقيد بالاحتياج والتأهل لذلك.»",
    [("L'âge de la réception (taḥammul)",
      "Le plus juste est de mesurer l'âge de l'écoute par la capacité de distinction (tamyīz). Coutume instaurée des savants du hadith : on amenait les enfants aux séances et l'on attestait leur présence — à condition de la licence du maître-écoutant (musmiʿ). S'agissant de l'élève lui-même : le plus juste est qu'il ait atteint l'aptitude. La réception est aussi valide pour le non-musulman dès qu'il émet après sa conversion, et à plus forte raison pour le pécheur après son repentir et l'établissement de son intégrité."),
     ("L'émission (adāʾ) et doctrine",
      "Pas d'âge déterminé : la mesure est le besoin concret et l'aptitude du transmetteur. Certains ont fixé cinquante ans, d'autres n'ont pas interdit à quarante — al-Shāfiʿī et Mālik ont transmis avant. La règle est l'utilité, non l'âge. Doctrine : la capacité de distinction commande la réception ; l'aptitude et le besoin commandent l'émission — l'âge est une mesure souple.")],
    ["Taḥammul : l'âge se mesure par la capacité de distinction (tamyīz) ; enfants aux séances avec licence du musmiʿ.",
     "Réception valide du non-musulman après conversion et du pécheur repenti à intégrité établie.",
     "Adāʾ : pas d'âge fixe — besoin et aptitude ; al-Shāfiʿī et Mālik ont transmis avant la barre fixée par certains."]))
L.append(lesson(BOOK, "pdf-mut23h31-551",
    "Elle traite la forme de l'écriture du hadith, du voyage en sa quête et de l'art de le compiler.",
    "Leçon 23",
    "قال حفظ في الخاتمة: «وَصِفَةِ كِتَابَةِ الْحَدِيثِ وَعَرْضِهِ وَسَمَاعِهِ وَإِسْمَاعِهِ وَالرِّحْلَةِ فِيهِ وَتَصْنِيفِهِ إِمَّا عَلَى الْمَسَانِيدِ أَوِ الأَبْوَابِ أَوِ الْعِلَلِ أَوِ الأَطْرَافِ.»\n"
    "من النزهة: الكتابة أن يكتبه مبينا مفسرا ويشكل المشكل منه وينقطه، ويكتب الساقط في الحاشية اليمنى ما دام في السطر بقية وإلا ففي اليسرى. والرحلة: يبتدئ بحديث أهل بلده فيستوعبه ثم يرحل فيحصل ما ليس عنده، واعتناؤه بتكثير المسموع أولى من تكثير الشيوخ.",
    [("L'écriture et la présentation",
      "Transcrire en rendant explicite, en vocalisant ce qui est confus et en le ponctuant ; l'omission se reporte en marge de droite tant que la ligne a de l'espace, sinon à gauche. La présentation (ʿarḍ) : confronter avec le maître-écoutant ou un homme fiable, ou avec soi-même peu à peu. L'écoute et la lecture : s'abstenir de ce qui gêne — transcription, bavardage ou somnolence."),
     ("Le voyage et la composition",
      "Le voyage (riḥla) : on commence par épuiser le hadith de ses gens du pays, puis on voyage pour acquérir ce qui manque — mieux vaut s'employer à multiplier le contenu écouté qu'à multiplier les maîtres. La composition (taṣnīf) : quatre plans — par chaînes (masānīd : rassembler chaque Compagnon, par ancienneté ou alphabet), par chapitres juridiques (abwāb : regrouper selon les sujets, se limiter de préférence au solide), par défauts (ʿilal : noter le texte avec ses voies et les divergences des transmetteurs), par extrémités (aṭrāf : rappeler le segment qui renvoie au reste). Doctrine : la graphie du hadith est une discipline technique — elle prépare la rencontre fiable.")],
    ["Écriture : explicite, vocalisé, ponctué — omissions en marge droite puis gauche.",
     "ʿarḍ : confrontation avec le musmiʿ, un fiable, ou soi-même progressivement.",
     "riḥla : le pays d'abord puis l'ailleurs — le contenu écouté vaut mieux que le nombre de maîtres ; taṣnīf : masānīd, abwāb, ʿilal, aṭrāf."]))
L.append(lesson(BOOK, "pdf-mut23h31-552",
    "Elle traite la connaissance de la circonstance du hadith (asbāb wurūd) — et la clôture du matn.",
    "Leçon 24",
    "قال حفظ في الخاتمة: «وَمَعْرِفَةُ سَبَبِ الْحَدِيثِ، وَقَدْ صَنَّفَ فِيهِ بَعْضُ شُيُوخِ القَاضِي أَبِي يَعْلَى بْنِ الْفَرَّاءِ. وَصَنَّفُوا فِي غَالِبِ هَذِهِ الأَنْوَاعِ، وَهِيَ نَقْلٌ مَحْضٌ ظَاهِرَةُ التَّعْرِيفِ مُسْتَغْنِيَةٌ عَنِ التَّمْثِيلِ، وَحَصْرُهَا مُتَعَسِّرٌ فَلْتُرَاجَعْ لَهَا مَبْسُوطَاتُهَا. وَاللَّهُ الْمُوَفِّقُ وَالْهَادِي لَا إِلَهَ إِلَّا هُوَ.»",
    [("La circonstance du hadith (sabab al-ḥadīth)",
      "Le dernier genre de la khātima : la connaissance de la circonstance du hadith (asbāb wurūd) — à quelle occasion le Prophète (paix et salut sur lui) a dit ce qu'il a dit. Le matn signale le compilateur de ce genre : un disciple des maîtres du juge Abū Yaʿlā ibn al-Farrāʾ (al-Ḥanbalī) — dont al-Samʿānī et Ibn al-Jawzī rapportent l'œuvre."),
     ("La clôture du matn",
      "Verdict final : tous ces genres, presque sans exception, ont reçu leurs compilations dédiées ; ils sont de simple transmission (naql maḥḍ), manifestes dans leurs définitions et dispensés d'exemples — leur recensement exhaustif est difficile : il faut revenir à leurs exposés détaillés. Le matn se referme : « Dieu est celui qui donne la réussite et qui guide ; il n'y a d'autre dieu que Lui. » Doctrine : la circonstance donne au hadith son contexte de mise en œuvre — dernier maillon de la science des chaînes.")],
    ["asbāb wurūd : à quelle occasion le Prophète a dit ce qu'il a dit.",
     "Compilateur du genre : un disciple des maîtres du juge Abū Yaʿlā ibn al-Farrāʾ.",
     "Clôture du matn : genres compilés, naql maḥḍ, définitions manifestes — recensement difficile, revenir aux exposés."]))

pose_lessons(BOOK, L)
