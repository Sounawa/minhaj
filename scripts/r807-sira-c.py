#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R807 — sira-3es poses C : 31909-31912 — RECONSTRUCTIONS.
La livraison IA-4 a fusionné le contenu de la khutbat al-widāʿ sous le docId 31909
(intitulé Kaʿb) et perdu L19 (les délégations). Traitement :
- 31909 (Kaʿb) : composé sur les faits fermes (Ibn Hishām, Bukhārī/Muslim, al-Tawba 118) ;
- 31910 (khutba) : bloc IA-4 rebaptisé, garble « верnacular » retiré ;
- 31911 (délégations) : composé sur les faits fermes (Sīra, Muslim, ar-Raḥīq) ;
- 31912 : bloc IA-4 (activités 17-19)."""
import sys
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r802_lib import pose_lessons, lesson, bq

BOOK = "sira-3es"
BAL = "[النص الرسمي من الكتاب المدرسي في انتظار توفُّره — العرض هنا مؤلَّف تعليميًا مقوَّم بمصادر السيرة المعتمدة (سيرة ابن هشام، الرحيق المختوم، فقه السيرة للغزالي والبوطي، صحيح البخاري ومسلم)]"
L = []

L.append(lesson(BOOK, "31909",
    "Elle traite le repentir de Kaʿb b. Mālik : leçons et enseignements.",
    "Leçon 17",
    "مكاسب الدرس: أن أستوعب قصة توبة كعب بن مالك رضي الله عنه تفصيلا؛ أن أستخلص التوجيهات القرآنية؛ أن أتسلق معنى الصدق في الفرص الصعبة.\n"
    "التمهيد: منع المسلمون من الكلام إلى كعب وصاحبيه زمنا، ثم جاء الفرج من السماء — من أعظم قصص التوبة في السيرة. ما سياقها؟ وما العبر منها؟\n"
    "النصوص: قال تعالى: «وعلى الثلاثة الذين خلفوا حتى إذا ضاقت عليهم الأرض بما رحبت وضاقت بأنفسهم وظنوا أن لا ملجأ من الله إلا إليه ثم تاب عليهم ليتوبوا إن الله هو التواب الرحيم» (التوبة 118).\n"
    "التحليل. أولا: قصة التساهل: رجع كعب وصاحباها - مرار بن الأشيم وهلال بن أمية - عن تبوك بغير عذر قوي، وصدقا في الذات فأماطا اللباس. ثانيا: المقاطعة الخمسون ليلة: نهى النبي ﷺ عن مخاطبتهما؛ ونزل كعب عن بقية أقاربه في صمتهما؛ فكان صدقه هو أسرع طريق الفرج، حيث قال صاحبا مرار وهلال: عند رسول الله ﷺ نصيب، وكعب خير مادام صدقا. ثالثا: الفرج: تاب النبي ﷺ عن كعب يوم الجمعة، ونزل التوبة في قوله تعالى «ثم تاب عليهم ليتوبوا»، فقال كعب: لما نظرت في جمال الإسلام بعد ما جاز الخمسون ليلة أتيت رسول الله ﷺ، فعرف عني أن ذاكرتي وقعت أن الله تاب علي، فسجد شكرا. والدرس: الصدق في الدنيا طمأنينة، وصدق العمل في الدين طريق التوبة — وليس المرء إلا بصدقه وكذبه.\n" + BAL,
    [("La faute et la vérité",
      "Objectifs : saisir l'histoire du repentir de Kaʿb b. Mālik dans le détail ; en tirer les orientations coraniques ; grimper au sens de la sincérité dans les situations difficiles. Kaʿb et ses deux compagnons (Murāra b. al-Rabīʿ, Hilāl b. Umayya) restèrent en arrière de Tabūk sans excuse ferme ; et la vérité fut la première marche du retour — ils déclarèrent franchement leur dilator, quand les hypocrites montaient leurs excuses fausses."),
     ("Le boycott et le pardon",
      "Cinquante nuits : le Prophète interdit aux musulmans de leur parler ; la terre se resserre sur eux — « ils pensèrent qu'il n'y avait pas de refuge de Dieu sinon vers Lui » (al-Tawba 118) ; le verset du pardon descend — « puis Il les a reçus en repentance, pour qu'ils se repentent : Dieu est le Grand Accueillant au retour, le Miséricordieux ». Kaʿb le raconte lui-même (Ṣaḥīḥ al-Bukhārī, Ṣaḥīḥ Muslim) : à la nouvelle de l'acceptation, il se prosterne en action de grâces — le plus grand récit de tawba de la Sīra. Valeurs : la sincérité envers soi et envers le guide est la porte de la délivrance ; l'âme qui aime la vérité traverse l'épreuve sans se dévoyer. Libellé exact du manuel à recopier — le titre ci-dessus suit l'intitulé de la matière.")],
    ["al-Tawba 118 : « puis Il les a reçus en repentance » — le verset du pardon des trois délaissés.",
     "Cinquante nuits de boycott — la terre se resserre, aucun refuge sinon vers Lui.",
     "La sincérité de Kaʿb : la porte de la délivrance — prosternation de grâces (Bukhārī, Muslim)."],
    "le contenu du libellé exact du manuel est indisponible (fascicule 404) — la leçon est composée sur les sources fermes (Ibn Hishām, Bukhārī/Muslim, al-Tawba 118) ; la livraison IA-4 avait rangé ici le texte de la khutbat al-widāʿ, déplacé en leçon 18 (docId 31910)."))
L.append(lesson(BOOK, "31910",
    "Elle traite le pèlerinage d'adieu et le sermon d'adieu : rites, charte prophétique, portée universelle.",
    "Leçon 18",
    "مكاسب الدرس: أن أعرف مناسك حجة الوداع ووقائعه؛ أن أحفظ مضمون الخطبة الوداعية؛ أن أربط مضامينها بقيم كونية.\n"
    "التمهيد: في السنة العاشرة حج النبي ﷺ حجة واحدة، وخطب خطة العمر — فما مناسكها؟ وما مضمون الخطبة الوداعية؟\n"
    "النصوص: من تلبيته ﷺ في الحج: «لبيك اللهم لبيك، لبيك لا شريك لك لبيك، إن الحمد والنعمة لك والملك، لا شريك لك». ومفتتح خطبته بعرفات: «أما بعد، أيها الناس، استمعوا، فلعلي لا ألقاكم بعد عامي هذا». ومن صحيح خطبته الواردة في صحيح مسلم (كتاب الحج): «إن دماءكم وأموالكم عليكم حرام كحرمة يومكم هذا في شهركم هذا في بلدكم هذا»؛ «ألا إن كل شيء من أمر الجاهلية تحت قدمي هاتين: دماء الجاهلية موضوعة، وإن أول دم أضع من دمائنا دم ربيعة بن الحارث... وربا الجاهلية موضوع، وأول ربا أضع ربانا، ربا عباس بن عبد المطلب فإنه موضوع كله»؛ «فاتقوا الله في النساء، فإنكم أخذتموهن بأمان الله، واستحللتم فروجهن بكلمة الله»؛ «وقد تركت فيكم ما لن تضلوا بعده إن اعتصمتم به: كتاب الله» — وفي رواية الترمذي: «ما إن تمسكتم به لن تضلوا بعده أبدا: كتاب الله وسنة نبيه».\n"
    "التحليل. أولا: وقائع الحجة: نزوله ﷺ بمكة في بداية ذي الحجة سنة عشر؛ وتعليم المناسك قولا وفعلا؛ وتثبيت حرمة الزمان والمكان بسؤال: «أي يوم هذا؟ أي شهر؟ أي بلد؟» قالوا: يوم الحج الأكبر، شهر حرام، بلد حرام. ثانيا: مقاصد الخطبة: تحريم الدماء والأموال والأعراض؛ ووضع مظالم الجاهلية: الثارات والربا والنسيء؛ والوصية بالنساء؛ والتعصم بالكتاب والسنة. ثالثا: صفتها وثيقة إنسانية: إعلانها كرامة الإنسان بلا استثناء، وحلها موضع الثأر والربا، وسبقها الإعلانات الحديثة بأربعة عشر قرنا. القيم: القضاء على الجاهلية أساس عصر الرشد؛ والتعصم بالوحيين صمام الأمة.\n" + BAL,
    [("Les rites et les faits",
      "Objectifs : connaître les rites et les événements du pèlerinage d'adieu ; retenir le contenu du grand sermon (khuṭbat al-widāʿ) ; le rapprocher des chartes universelles. An 10 : l'unique hajj du Prophète depuis l'Hégire ; il y délivra le « sermon d'adieu ». Textes : le talbiya « Réponds-moi, ô Dieu... », et la formule inaugurale : « Après quoi, ô gens, écoutez : peut-être ne vous rencontrerai-je plus après cette année »."),
     ("Les articles de la charte prophétique",
      "La substance authentiquement rapportée (Ṣaḥīḥ Muslim, livre du hajj) : sacralité du sang, des biens et de l'honneur (« vos sangs et vos biens vous sont sacrés comme est sacré ce jour, en ce mois, en ce pays ») ; abolition des usages de la jāhiliyya — les vendettas et l'usure (« tout sang [versé] sous la jāhiliyya est mis à terre... tout intérêt usuraire est aboli, et le premier que j'abolis est l'usure d'al-ʿAbbās b. ʿAbd al-Muṭṭalib ») ; recommandation aux hommes au sujet des femmes (« craignez Dieu à leur égard : vous les avez prises par la sécurité de Dieu ») ; legs de la pure guidance (« je vous ai laissé de quoi vous préserver de l'égarement si vous vous y cramponnez : le Livre de Dieu » — avec l'adjonction de la Sunna selon la transmission rapportée par al-Tirmidhī)."),
     ("La portée universelle",
      "Faits : arrivée du Prophète à La Mecque au début de dhū l-ḥijja ; enseignement des rites ; les demandes-confirmations qui scellèrent chaque terme (« Quel est ce jour ? Quel mois ? Quelle terre ? »). Le sermon proclame la dignité de l'humain sans exception, abolit le lieu des vendettas et de l'usure, et précède les déclarations modernes de quatorze siècles ; l'universalité du message « ô gens » fait de la khutba une charte humaine avant l'heure. Valeurs : la fin de la jāhiliyya fonde l'âge de la maturité ; le cramponnement au Livre et à la Sunna est la garantie de l'Umma. Libellé exact du manuel à recopier.")],
    ["Talbiya du hajj d'adieu — « peut-être ne vous rencontrerai-je plus après cette année ».",
     "Charte (Muslim, Livre du hajj) : sangs, biens, honneurs sacrés ; vendettas et usure abolies ; égards aux femmes.",
     "Legs : le Livre — et la Sunna selon al-Tirmidhī ; la khutba précède les chartes modernes de quatorze siècles."]))
L.append(lesson(BOOK, "31911",
    "Elle traite les délégations du Prophète aux rois et les missionnaires de la nouvelle religion.",
    "Leçon 19",
    "مكاسب الدرس: أن أعرف بعوث رسول الله ﷺ إلى ملوك عصره؛ أن أتعرف المنادي الذين أرسلهم إلى الأقطار؛ أن أستنسب من سياسة الاتصال بالعالم.\n"
    "التمهيد: بعد سنة الوفود بدأ الرسول ﷺ يرسل كتبه إلى ملوك العالم، ويبعث المنادي إلى الأقطار — فما مضمون هذه المراسلات؟ وما أثرها؟\n"
    "النصوص: قال تعالى: «يا أيها الناس إنا خلقناكم من ذكر وأنثى وجعلناكم شعوبا وقبائل لتعارفوا إن أكرمكم عند الله أتقاكم» (الحجرات 13). ومن رسائله ﷺ إلى هرقل عظيم الروم: «من عبد عيسى بن مريم إلى عبد الله هرقل عظيم الروم...» [صحيح البخاري، في كتاب المغازي].\n"
    "التحليل. أولا: الكتب إلى الملوك: هرقل عظيم الروم؛ وكسرى عظيم الفرس - ممزقا الكتاب؛ والمقوقس جباسة مصر؛ والحارث بن أبي شمر الغساني؛ وباذان صاحب صنعاء - أسلم وهو أستقبل النبي ﷺ بالإسلام. ثانيا: المنادي: بعثهم إلى الأقطار يبللون الناس الدين؛ ومنهم معاذ بن جبل وأبو موسى الأشعري إلى اليمن، وقال ﷺ لمعاذ: «إنك تنزل قوما من أهل الكتاب... ادعهم إلى شهادة أن لا إله إلا الله وأن رسول الله... فإنهم أطاعوا لذلك، علمهم أن الله افترض عليهم خمس صلوات... ثم أن الله افترض عليهم صدقة تأخذ من غنيهم وترد على فقيرهم» [صحيح مسلم]. ثالثا: الدروس: الأمانة في التبليغ؛ وتربية البعثات على العلم والرق؛ وحكمة التدبير السياسي - انفتاح العالم على الدعوة من باب الملفات والتخطيط.\n" + BAL,
    [("Les lettres aux rois",
      "Objectifs : connaître les délégations du Prophète aux rois de son temps ; identifier les missionnaires envoyés aux provinces ; tirer les leçons de la politique d'ouverture. La Sīra rapporte les lettres à Héraclius de Byzance, à Khosroès de Perse — qui déchira la lettre, à Muqawqis d'Égypte, à al-Ḥārith b. Abī Shimar al-Ghassānī, et à Badhān, gouverneur de Sanaʿa — qui embrassa l'islam. La lettre à Héraclius est rapportée par al-Bukhārī : « d'Abdallāh Muḥammad à Héraclius, le grand des Romains — viens à une parole commune... »."),
     ("Les missionnaires et les leçons",
      "Les missionnaires envoyés aux provinces pour instruire les gens dans la religion ; parmi eux Muʿādh b. Jabal et Abū Mūsā al-Ashʿarī au Yémen — le Prophète lui donne la méthode (Ṣaḥīḥ Muslim) : « Tu viendras bientôt chez des gens du Livre... appelle-les d'abord au témoignage... s'ils répondent, enseigne-leur que Dieu leur a prescrit cinq prières... puis une aumône prélevée sur leurs riches pour leurs pauvres ». Leçons : la fidélité de la transmission ; la formation des missionnaires au savoir et à la douceur ; la sagesse de l'ouverture au monde — la dāwa s'adresse aux peuples par les traités et les lettres avant tout. Libellé exact du manuel à recopier — le titre ci-dessus suit la structure de la matière.")],
    ["Les lettres aux rois : Héraclius, Khosroès (qui la déchira), Muqawqis, al-Ghassānī, Badhān (converti).",
     "Les missionnaires : Muʿādh et Abū Mūsā au Yémen — méthode graduelle (Muslim : tawḥīd, prière, aumône).",
     "Leçons : fidélité de la transmission, douceur, ouverture au monde par les lettres et les traités."],
    "le libellé exact du manuel est indisponible (fascicule 404) et la livraison IA-4 a perdu cette leçon (fusionnée avec le contenu de la khutbat al-widāʿ sous le docId 31909) — leçon composée sur les sources fermes (Bukhārī, Muslim, ar-Raḥīq al-makhtūm), titre à recopier du fascicule."))
L.append(lesson(BOOK, "31912",
    "Séance d'activités de consolidation des leçons 17 à 19.",
    "Leçon 20",
    "أنشطة على الدروس 17-19:\n" + bq([
        "- مقارنة جدولية بنود خطبة الوداع وبنود الإعلان العالمي لحقوق الإنسان؛",
        "- تحضير مشهد تمثيلي لقصة كعب بن مالك (التجربة النفسية للصدق تحت المقاطعة)؛",
        "- الاستقصاء حول بعوث: حدد مهمة رسول النبي ﷺ معاذ إلى اليمن."]) + "\n" + BAL,
    [("Le déroulé de la séance",
      "Activités sur les leçons 17-19 : tableau comparatif des articles du sermon d'adieu et de la déclaration universelle des droits de l'homme (article par article : sang, biens, honneur, égalité, égards aux femmes) ; préparation d'une scénette : l'expérience intérieure de Kaʿb sous le boycott social — mise en jeu de la décision du ṣidq ; recherche encadrée sur les délégations : la mission de Muʿādh au Yémen — ses instructions prophétiques (le hadith rapporté par Muslim : « Tu viendras bientôt chez des gens du Livre... appelle-les au témoignage... puis les cinq prières... puis l'aumône prélevée sur leurs riches pour leurs pauvres »). Les exercices exacts du manuel restent à transcrire du fascicule (indisponible).")],
    ["Tableau comparatif : khutbat al-widāʿ / déclaration universelle — article par article.",
     "Scénette : Kaʿb sous le boycott — la décision du ṣidq mise en jeu.",
     "Recherche : la mission de Muʿādh au Yémen et ses instructions (Muslim)."],
    "énoncés officiels indisponibles (fascicule 404) — déroulé composé d'après les chapitres du cours, à remplacer par les énoncés officiels."))

pose_lessons(BOOK, L)
