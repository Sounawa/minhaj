#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R815 — pose intégrale de la leçon officielle pdf-mut23h2t-202 (الدرس 1 : أسماء الله الحُسنى)
   depuis la lecture visuelle directe du scan officiel usul-qiyam-5ep (pages imprimées 10-14,
   PDF 9-13), recroisée : lectures IA-1 directes (p009-p014) + zooms composés (mosA-mosG)
   + consolidation OCR multi-passes (tr-A) + vérification Tanzil du muṣḥaf.
   Convention « page authentique transcrit » (cf. 201 posée R813).
"""
import json, io

REPO = "/home/z/my-project/minhaj"
PATH = f"{REPO}/content/books/usul-qiyam-5ep.json"

ATT_AR = ("[النصّ منقول حرفيًّا من الكتاب الرسمي الممسوح محليًّا: الصفحات المطبوعة 10-14 "
          "(الممسوح الصفحات 9-13)، الطبعة الأولى 1447هـ/2026م، ردمك 978-9920-481-31-1؛ "
          "الآيات ومصادرها منقولة كما طُبعت، ومن بينها مرجعان مطبوعان [الإسراء: 109] و[لقمان: 26] "
          "المطابقة لمصحفها [الإسراء: 110] و[لقمان: 27]؛ الفروق الدقيقة مُسجَّلة في سجلّ الجلسة — "
          "منقول من المصدر]")

AR_HTML = f"""<h1>أسماء الله الحُسنى</h1>
<p>{ATT_AR}</p>
<h2>أهداف الدرس</h2>
<p>1. أن أتعرَّفَ معنى أسماءِ اللهِ الحُسنى.
2. أن أستنتِجَ خصائصَ أسماءِ اللهِ الحُسنى.
3. أن أتَّمثلَ آثارَ أسماءِ اللهِ الحُسنى الإيمانيةَ والسُّلوكيةَ.</p>
<h2>تمهيد</h2>
<p>لذِكْرِ اللهِ وَدُعَائِهِ فَوَائِدُ كَثِيرَةٌ فِي تَغْذِيَةِ الأَرْوَاحِ، وَجِلَاءِ القُلُوبِ، وَاسْتِخْضَارِ مُرَاقَبَةِ اللهِ تَعَالَى وَالعَيْشِ فِي رِحَابِهِ. وَأَفْضَلُ مَا يَتَذَكَّرُ بِهِ العَبْدُ مَوْلَاهُ وَيَدْعُو بِهِ أَسْمَاءُ اللهِ الحُسْنَى؛ نَظَرًا لَآثَارِهَا فِي تَقْوِيَةِ الإِيمَانِ وَتَهْذِيبِ السَّلُوكِ.</p>
<p>فَمَا المَقْصُودُ بِأَسْمَاءِ اللهِ الحُسْنَى؟ وَمَا خَصَائِصُهَا؟ وَمَا آثَارُهَا الإِيمَانِيَّةُ وَالسُّلُوكِيَّةُ؟</p>
<h2>النصوص الشرعية</h2>
<p>1. قالَ اللهُ تَعَالَى: ﴿وَلِلَّهِ الْأَسْمَاءُ الْحُسْنَى فَادْعُوهُ بِهَا﴾ [الأعراف: 180].
2. قالَ اللهُ تَعَالَى: ﴿قُلِ ادْعُوا اللَّهَ أَوِ ادْعُوا الرَّحْمَٰنَ أَيًّا تَدْعُوا فَلَهُ الْأَسْمَاءُ الْحُسْنَى﴾ [الإسراء: 109].
3. عَنْ أَبِي هُرَيْرَةَ رَضِيَ اللهُ عَنْهُ: أَنَّ رَسُولَ اللهِ ﷺ قَالَ: «إِنَّ لِلَّهِ تِسْعَةً وَتِسْعِينَ اسْمًا مِائَةً إِلَّا وَاحِدًا، مَنْ أَحْصَاهَا دَخَلَ الْجَنَّةَ» [صحيح البخاري].</p>
<h2>التهويد</h2>
<p><strong>الشَّرح:</strong> — <strong>الحَسَنُ</strong>: بَلِيغٌ فِي الحُسْنَى غَايَتُهُ. — <strong>فَادْعُوهُ بِهَا</strong>: فَاطْلُبُوا مِنْهُ بِأَسْمَائِهِ. — <strong>أَحْصَاهَا</strong>: عَدَّهَا وَحَفِظَهَا وَآمَنَ بِمُفَاضِلِهَا وَعَمِلَ بِهَا.</p>
<p><strong>استخلاص المضامين:</strong> أَسْتَخْلِصُ مِنَ النَّصُوصِ عَدَدَ أَسْمَاءِ اللهِ الحُسْنَى وَفَضْلَهَا وَجَزَاءَ مَنْ أَحْصَاهَا.</p>
<h2>التحليل</h2>
<p>اِشْتَمَلَ الدَّرْسُ عَلَى مَا يَأْتِي:</p>
<p><strong>أَوَّلًا: تَعْرِيفُ أَسْمَاءِ اللهِ الحُسْنَى</strong></p>
<p>أَسْمَاءُ اللهِ الحُسْنَى: هِيَ الأَسْمَاءُ الَّتِي سَمَّى اللهُ تَعَالَى بِهَا نَفْسَهُ فِي كِتَابِهِ أَوْ فِي سُنَّةِ رَسُولِهِ ﷺ، وَسُمِّيَتْ بِالحُسْنَى لِأَنَّهَا حَسَنَةٌ فِي الأَسْمَاءِ وَالقُلُوبِ؛ فَإِنَّهَا تَدُلُّ عَلَى تَوْحِيدِهِ، وَكَرَمِهِ، وَجُودِهِ، وَرَحْمَتِهِ، وَإِفْضَالِهِ [تفسير القرطبي: 7/326].</p>
<p>وَمِنْ أَسْمَاءِ اللهِ الحُسْنَى مَا وَرَدَ فِي آخِرِ سُورَةِ الحَشْرِ، كَمَا تَبِينُ الخَطَّاطَةَ جَانِبَهُ.</p>
<p>[شكل: مُخَطَّطٌ دَائِرِيٌّ مِرْكَزُهُ «مِنْ أَسْمَاءِ اللهِ الحُسْنَى» وَيُحِيطُ بِهِ أَسْمَاءٌ فِي دَوَائِرَ: المَلِك، المَالِك، القَيُّوم، السَّلَام، المُؤْمِن، الخَالِق، البَارِئ، الوَاسِع، الرَّحِيم، الغَنِي، العَزِيز]</p>
<p><strong>ثَانِيًا: مِنْ خَصَائِصَ أَسْمَاءِ اللهِ الحُسْنَى</strong></p>
<p>• أَسْمَاءُ اللهِ كُلُّهَا حُسْنَى؛ لِأَنَّهَا تَضَمَّنَتْ كُلَّ مَعَانِي الجَلَالِ وَالجَمَالِ وَالكَمَالِ.
• إِنَّهَا تَوْقِيفِيَّةٌ لَا اجْتِهَادَ فِيهَا، فَلَا تُثْبَتُ إِلَّا بِنَصٍّ أَوْ إِجْمَاعٍ عَلَى الصَّحِيحِ.
• إِنَّهَا غَيْرُ مَحْصُورَةٍ فِي عَدَدٍ مَعْيِنٍ، فَلَيْسَتْ سَبْعَةٌ وَتِسْعِينَ فَقَطْ، كَمَا هُوَ ظَاهِرٌ مِنَ الحَدِيثِ: «إِنَّ لِلَّهِ تِسْعَةً وَتِسْعِينَ اسْمًا، مِائَةً إِلَّا وَاحِدًا، مَنْ أَحْصَاهَا دَخَلَ الْجَنَّةَ»؛ فَالمَقْصُودُ مِنَ الحَدِيثِ لَيْسَ حَصْرَ أَسْمَاءِ اللهِ الحُسْنَى فِي تِسْعَةٍ وَتِسْعِينَ، وَإِنَّمَا حَصْرُ الثَّوَابِ لِهَذَا العَدَدِ مِنْ أَسْمَاءِ اللهِ الحُسْنَى الوَارِدَةِ فِي حَدِيثِ التَّرْغِيبِ، وَبَيَانُ أَنَّ هَذِهِ الأَسْمَاءَ هِيَ الَّتِي يُشْرَعُ الدُّعَاءُ بِهَا، كَمَا جَاءَ فِي قَوْلِهِ سُبْحَانَهُ: ﴿وَلِلَّهِ الْأَسْمَاءُ الْحُسْنَى فَادْعُوهُ بِهَا﴾ [الأعراف: 180].
وَعَلَيْهِ فَيَجُوزُ أَنْ تَكُونَ لَهُ أَسْمَاءُ زَائِدَةٌ عَلَيْهَا؛ إِذْ لَا يُنْتَهَى إِلَى أَسْمَائِهِ؛ لِأَنَّ مَدَّهُ وَفَوَائِدَهُ غَيْرُ مَنْتَهِيَةٍ، كَمَا قَالَ سُبْحَانَهُ فِي كِتَابِهِ الكَرِيمِ: ﴿وَلَوْ أَنَّمَا فِي الْأَرْضِ مِنْ شَجَرَةٍ أَقْلَامٌ وَالْبَحْرُ يَمُدُّهُ مِنْ بَعْدِهِ سَبْعَةُ أَبْحُرٍ مَّا نَفِدَتْ كَلِمَاتُ اللَّهِ﴾ [لقمان: 26] [غير مقروء جزئيًّا: القرطبي، ص: 10].</p>
<p>وَأَسْمَاءُ اللهِ تَعَالَى نَوْعَانِ:</p>
<p>• نَوْعٌ يَخْتَصُّ بِهِ اللهِ تَعَالَى وَلَا يُسَمَّى بِهِ غَيْرُهُ، مِثْلُ: اللهُ، والرَّحْمَن، والرَّحِيم، والغَفَّار، والمُتَعَالِي، والصَّمَد، والسَّلَام.
• وَنَوْعٌ يَجُوزُ أَنْ يُسَمَّى بِهِ غَيْرُهُ، كَقَوْلِنَا: عَالِمٌ وَقَادِرٌ، وَحَكِيمٌ، وَمُنْتَكِم، وَسَمِيعٌ، وَبَصِير.</p>
<p><strong>ثَالِثًا: آثَارُ أَسْمَاءِ اللهِ الحُسْنَى الإِيمَانِيَّةُ وَالسُّلُوكِيَّةُ</strong></p>
<p>مِنْ آثَارِ فَهْمِ مَعَانِي أَسْمَاءِ اللهِ الحُسْنَى الإِيمَانِيَّةُ وَالسُّلُوكِيَّةُ مَا يَأْتِي:</p>
<p>1. مِنَ الآثَارِ الإِيمَانِيَّةِ:</p>
<p>• مَعْرِفَةُ اللهِ تَعَالَى وَمَحْبَتُهُ وَالتَّوَكُّلُ عَلَيْهِ وَالخَوْفُ مِنْ عَذَابِهِ وَرَجَاءُ رَحْمَتِهِ، وَغَيْرُ ذَلِكَ مِمَّا يُثْمِرُ إِيمَانًا قَوْلِيًّا وَحَيَاةً طَيِّبَةً.
• تَقْدِيسُ اللهِ تَعَالَى وَعَدَمُ التَّشْبِيهِ بِمَا لَا تَجْوُزُ التَّشْبِيهُ بِهِ مِنْ أَسْمَائِهِ الحُسْنَى، مِثْلُ «الرَّحَمَنِ وَالرَّحِيمِ».
• حُسْنُ الظَّنِّ بِاللهِ تَعَالَى وَالثَّقَةُ بِهِ سُبْحَانَهُ.
• الاِلْتِجَاءُ إِلَى اللهِ تَعَالَى وَدُعَاؤُهُ بِأَسْمَائِهِ الحُسْنَى فَقَوْلِهِ سُبْحَانَهُ: ﴿وَلِلَّهِ الْأَسْمَاءُ الْحُسْنَى فَادْعُوهُ بِهَا﴾ [الأعراف: 180].</p>
<p>2. مِنَ الآثَارِ السُّلُوكِيَّةِ:</p>
<p>• الصَّبْرُ عَلَى الاِبْتِلَاءِ وَالمَصَائِبِ الَّتِي تَنْزُلُ بِالْعَبْدِ، بِاسْتِخْضَارِ مَعَانِي أَسْمَاءِ اللهِ تَعَالَى، مِثْلُ: الصَّبُورِ، وَالحَكِيمِ، وَالغَفُورِ.
• حَرْصُ المُسْلِمِ عَلَى أَنْ يَسْلُمَ النَّاسُ مِنْ ظُلْمِهِ وَضَرِّهِ، مِنْ خِلَالِ اسْتِخْضَارِ مَعَانِي اسْمِ اللهِ «السَّلَامِ»، فَالْمُسْلِمُ مَنْ سَلِمَ المُسْلِمُونَ مِنْ لِسَانِهِ وَيَدِهِ.
• شُكْرُ اللهِ تَعَالَى، ثُمَّ شُكْرُ الوَالِدَيْنِ، وَكُلُّ مَنْ أَحْسَنَ إِلَيْكَ، بِاسْتِخْضَارِ مَعَانِي اسْمِ اللهِ «الشَّكُورِ».</p>
<p>وَهَكَذَا يُسْتَخْضِرُ المُؤْمِنُ مَعَانِي أَسْمَاءِ اللهِ الحُسْنَى، وَيَحْرَصُ عَلَى التَّخَلُّقِ بِهَا، تَحْقِيقًا لِحَيَاةٍ طَيِّبَةٍ، وَمِنْ أَفْضَلِ ذَلِكَ: أَنْ يُحْسِنَ إِلَى عِبَادِ اللهِ بِمِثْلِ مَا أُحْسِنَ بِهِ إِلَيْهِ، وَيُنْعِمُ عَلَيْهِمْ بِمِثْلِ مَا أَنْعَمَ بِهِ عَلَيْهِ، قَالَ اللهُ تَعَالَى: ﴿فَأَمَّا الْيَتِيمَ فَلَا تَقْهَرْ (9) وَأَمَّا السَّائِلَ فَلَا تَنْهَرْ (10) وَأَمَّا بِنِعْمَةِ رَبِّكَ فَحَدِّثْ﴾ [الضحى: 9-11].</p>
<p>أَيْ: عَامِلِ النَّاسَ بِمِثْلِ مَا عَامَلَكَ، فَإِنَّا وَجَدْنَاكَ عَائِلًا فَأَعْتِنَاكَ، وَحَدِّثِ النَّاسَ بِمَا أَنْعَمَا بِهِ عَلَيْكَ مِنْ هَدَايَا لَكَ، فَإِنَّا وَجَدْنَاكَ ضَالًّا فَهَدَيْنَاكَ) [إشارةُ النَّعارِفِ والأحوال، للعزِّ بن عبدِ السلام، ص: 42 بِتَصَرُّفِ].</p>
<h2>التقويم</h2>
<p>1. أَبِيِّنُ مَعْنَى أَسْمَاءِ اللهِ الحُسْنَى.
2. أُبْرِزُ أَهَمَّ خَصَائِصَ أَسْمَاءِ اللهِ الحُسْنَى.
3. كَيْفَ أَقْوِي إِيمَانِي وَأَهْدِي سُلُوكِي مِنْ خِلَالِ مَعَانِي أَسْمَاءِ اللهِ الحُسْنَى؟</p>
<h2>توظيف المكتسبات</h2>
<p>أَبْحَثُ عَنِ مَعَانِي أَسْمَاءِ اللهِ الحُسْنَى الآتِيَةِ، وَأَبِيِّنُ كَيْفَ اتَّخَلَّقْتُ بِهَا — مُوَظِّفًا مَكْتَسَبَاتِي السَّابِقَةَ — مِنْ خِلَالِ النَّمُوذَجِ الآتِي:</p>
<table>
<tr><th>أسماء الله الحسنى</th><th>كيف اتَّخَلَّقْ بها</th></tr>
<tr><td>الغَفَّار – السِّتَّار – العَفُوَّ</td><td>أَرْجُو مِنَ اللهِ تَعَالَى مَغْفِرَةً لِذُنُوبِي، وَأَسْتُرُ عُيُوبَ النَّاسِ، وَأَغْفُرُ عَمَّنْ أَسَاءَ إِلَيَّ.</td></tr>
<tr><td>الرَّحِيمُ</td><td></td></tr>
<tr><td>الصَّبُورُ</td><td></td></tr>
<tr><td>الغَنِيُّ</td><td></td></tr>
<tr><td>الكريمُ</td><td></td></tr>
</table>
<h2>الإعداد القبلي</h2>
<p>أَطْلُعُ عَلَى الدَّرْسِ القَادِمِ وَأُنْجِزُ الآتِيَ:</p>
<p>1. أَبْحَثُ عَنْ مَفْهُومِ غَلُوِّ الْهِمَّةِ، وَمَظَاهِرِهِ.
2. أَبْحَثُ عَنِ نَمَاذِجَ يُقْتَدَى بِهَا فِي عَلُوِّ الْهِمَّةِ.</p>
"""

ATT_FR = ("[Leçon retranscrite mot à mot du livre officiel scanné localement : pages imprimées 10 à 14 "
          "(pages 9 à 13 du scan), première édition 1447 h./2026, ISBN 978-9920-481-31-1. Les versets "
          "coraniques et leurs références sont transcrits tels qu’imprimés ; deux références imprimées "
          "(al-Isrāʾ : 109 et Luqmān : 26) correspondent en réalité au muṣḥaf à al-Isrāʾ : 110 et "
          "Luqmān : 27 — écarts consignés dans le registre de la session. — Transcrit de la source]")

FR_HTML = f"""<h1>Les plus beaux noms de Dieu (al-asmāʾ al-ḥusnā)</h1>
<p>{ATT_FR}</p>
<h2>Objectifs de la leçon</h2>
<p>1. Que je reconnaisse le sens des plus beaux noms de Dieu.
2. Que j’en déduise les caractéristiques des plus beaux noms de Dieu.
3. Que je m’inspire de leurs effets sur la foi et le comportement.</p>
<h2>Mise en route</h2>
<p>Le rappel de Dieu et son invocation offrent d’immenses bienfaits : ils nourrissent les âmes, purifient les cœurs et installent la vigilance constante envers Dieu et la vie sous Sa protection. La meilleure chose par laquelle le serviteur se souvient de son Seigneur et l’invoque, ce sont les plus beaux noms de Dieu — vu leur effet sur le renforcement de la foi et la discipline du comportement.</p>
<p>Qu’entend-on donc par les plus beaux noms de Dieu ? Quelles sont leurs caractéristiques ? Quels sont leurs effets sur la foi et le comportement ?</p>
<h2>Textes de référence</h2>
<p>1. Dieu (exalté) a dit : « À Dieu appartiennent les plus beaux noms : invoquez-Le par eux » (al-Aʿrāf : 180).
2. Dieu (exalté) a dit : « Dis : invoquez Dieu, ou invoquez le Tout Miséricordieux : quel que soit celui que vous invoquez, à Lui appartiennent les plus beaux noms » (al-Isrāʾ : 109, conforme au muṣḥaf : al-Isrāʾ : 110).
3. D’après Abū Hurayra (que Dieu l’agrée), le Messager de Dieu (que la paix et la bénédiction soient sur lui) a dit : « Dieu a quatre-vingt-dix-neuf noms, cent moins un : quiconque les énumère entre au Paradis » (Ṣaḥīḥ al-Bukhārī).</p>
<h2>Préparation de la pensée</h2>
<p><strong>Explication :</strong> — <strong>al-ḥasan</strong> : parvenu à l’extrême de la beauté. — <strong>« invoquez-Le par eux »</strong> : demandez-Lui par Ses noms. — <strong>« quiconque les énumère »</strong> : les compte, les mémorise, croit à leur excellence supérieure et agit en conséquence.</p>
<p><strong>Extraction des contenus :</strong> Je tire des textes le nombre des plus beaux noms de Dieu, leur mérite et la récompense de qui les énumère.</p>
<h2>Analyse</h2>
<p>La leçon porte sur ce qui suit :</p>
<p><strong>Premièrement : la définition des plus beaux noms de Dieu</strong></p>
<p>Les plus beaux noms de Dieu sont les noms par lesquels Dieu (exalté) s’est nommé Lui-même dans Son Livre ou dans la sunna de Son Messager (que la paix et la bénédiction soient sur lui) ; ils sont dits « beaux » (ḥusnā) parce qu’ils sont beaux pour les noms comme pour les cœurs : ils attestent Son unicité, Sa générosité, Sa libéralité, Sa miséricorde et Sa faveur supérieure (tafsīr al-Qurṭubī : 7/326).</p>
<p>Parmi les plus beaux noms de Dieu figurent ceux cités à la fin de la sourate al-Ḥashr, comme le montre le schéma ci-contre.</p>
<p>[Schéma : diagramme circulaire dont le centre est « parmi les plus beaux noms de Dieu », entouré de noms dans des cercles : al-Malik, al-Mālik, al-Qayyūm, al-Salām, al-Muʾmin, al-Khāliq, al-Bāriʾ, al-Wāsiʿ, al-Raḥīm, al-Ghanī, al-ʿAzīz]</p>
<p><strong>Deuxièmement : certaines caractéristiques des plus beaux noms de Dieu</strong></p>
<p>• Tous les noms de Dieu sont beaux : ils embrassent toutes les significations de majesté, de beauté et de perfection.
• Ils sont donnés par la Révélation et ne relèvent pas de l’effort d’interprétation : ils ne s’établissent que par un texte ou par un consensus sur le texte authentique.
• Ils ne sont pas limités à un nombre connu : ce ne sont pas quatre-vingt-dix-neuf seulement, comme il ressort du hadith : « Dieu a quatre-vingt-dix-neuf noms, cent moins un : quiconque les énumère entre au Paradis » ; le hadith ne signifie pas que les plus beaux noms de Dieu se réduisent à quatre-vingt-dix-neuf, mais que la récompense mentionnée concerne ce nombre de noms, ceux qui sont rapportés dans le hadith d’incitation, et qu’ils sont précisément ceux par lesquels il est légiféré d’invoquer Dieu, comme le dit le verset : « À Dieu appartiennent les plus beaux noms : invoquez-Le par eux » (al-Aʿrāf : 180).
Il est donc possible que Dieu ait des noms au-delà de ceux-là ; car on ne saurait épuiser la liste de Ses noms : Son éloge et Ses grâces sont sans fin, comme le dit le verset : « Si tous les arbres de la terre devenaient des calames, et si l’océan, après lui, se grossissait de sept autres océans, les paroles de Dieu ne s’épuiseraient pas » (Luqmān : 26, conforme au muṣḥaf : Luqmān : 27) [partiellement illisible : al-Qurṭubī, p. 10].</p>
<p>Les noms de Dieu (exalté) sont de deux sortes :</p>
<p>• Des noms qui Lui sont propres et qu’on ne donne à nul autre, comme : Dieu, al-Raḥmān, al-Raḥīm, al-Ghaffār, al-Mutaʿālī, al-Ṣamad, al-Salām.
• Des noms qu’il est permis de donner à un autre : comme « savant » (ʿālim), « puissant » (qādir), « sage » (ḥakīm), « vengeur » (muntaqim), « auditif » (samīʿ), « voyant » (baṣīr).</p>
<p><strong>Troisièmement : les effets des plus beaux noms de Dieu sur la foi et le comportement</strong></p>
<p>Parmi les effets de la compréhension des significations des plus beaux noms de Dieu sur la foi et le comportement, voici :</p>
<p>1. Les effets sur la foi :</p>
<p>• La connaissance de Dieu (exalté), Son amour, la confiance en Lui, la crainte de Son châtiment et l’espérance en Sa miséricorde, et tout ce qui produit une foi verbale et une vie bonne.
• La sanctification de Dieu (exalté) et l’absence de comparaison avec ce qu’il est interdit de Lui comparer parmi Ses plus beaux noms, comme « al-Raḥmān » et « al-Raḥīm ».
• La bonne opinion de Dieu (exalté) et la confiance en Lui.
• Le refuge auprès de Dieu (exalté) et Son invocation par Ses plus beaux noms, comme le dit le verset : « À Dieu appartiennent les plus beaux noms : invoquez-Le par eux » (al-Aʿrāf : 180).</p>
<p>2. Les effets sur le comportement :</p>
<p>• La patience dans l’épreuve et les malheurs qui s’abattent sur le serviteur, en installant les significations des noms de Dieu (exalté), comme al-Ṣabūr (le Patient), al-Ḥakīm (le Sage) et al-Ghafūr (le Grand Pardonneur).
• Le souci que les gens soient à l’abri de son injustice et de son agression, en installant la signification du nom de Dieu « al-Salām (le Salut) » : « le musulman est celui dont les musulmans sont à l’abri, de sa langue et de sa main ».
• La gratitude envers Dieu (exalté), puis envers les parents et tout celui qui vous a fait du bien, en installant la signification du nom de Dieu « al-Shakūr (le Très Reconnaissant) ».</p>
<p>Ainsi le croyant installe les significations des plus beaux noms de Dieu et s’applique à les adopter comme qualités, en réalisation d’une vie bonne ; et parmi le meilleur de cela : faire du bien aux serviteurs de Dieu à l’instar de ce qui lui a été fait de bien, leur accorder les grâces à l’instar de celles qui lui ont été accordées. Dieu (exalté) a dit : « Quant à l’orphelin, ne le brime pas ; et quant au mendiant, ne le repousse pas ; et quant à la grâce de ton Seigneur, proclame-la » (al-Ḍuḥā : 9-11).</p>
<p>C’est-à-dire : traite les gens comme tu as été traité — nous t’avons trouvé démuni et nous nous sommes occupé de toi ; annonce aux gens les faveurs que Nous t’avons accordées à titre de dons — nous t’avons trouvé égaré et nous t’avons guidé) [Ishārat al-naʿārif wa-l-aḥwāl, de al-ʿIzz b. ʿAbd al-Salām, p. 42, avec adaptation].</p>
<h2>Évaluation</h2>
<p>1. J’expose le sens des plus beaux noms de Dieu.
2. Je mets en valeur les principales caractéristiques des plus beaux noms de Dieu.
3. Comment puis-je fortifier ma foi et orienter mon comportement à travers les significations des plus beaux noms de Dieu ?</p>
<h2>Mobilisation des acquis</h2>
<p>Je recherche les significations des plus beaux noms de Dieu ci-dessous et j’expose comment je les adopte comme qualités — en mobilisant mes acquis antérieurs — selon le modèle suivant :</p>
<table>
<tr><th>Les plus beaux noms de Dieu</th><th>Comment les adopte-t-on comme qualités</th></tr>
<tr><td>al-Ghaffār – al-Sittār – al-ʿAfuww</td><td>J’espère de Dieu (exalté) le pardon de mes fautes, je couvre les défauts des gens et je pardonne à celui qui m’a lésé.</td></tr>
<tr><td>al-Raḥīm</td><td></td></tr>
<tr><td>al-Ṣabūr</td><td></td></tr>
<tr><td>al-Ghanī</td><td></td></tr>
<tr><td>al-Karīm</td><td></td></tr>
</table>
<h2>Préparation de la leçon à venir</h2>
<p>Je me renseigne sur la prochaine leçon et j’accomplis ce qui suit :</p>
<p>1. Je recherche le concept de l’élévation de l’ambition (ġuluww al-himma) et ses manifestations.
2. Je recherche des modèles à imiter dans l’élévation de l’ambition.</p>
<p><strong>Ce qu’il faut retenir :</strong></p>
<p>1. Les plus beaux noms de Dieu sont les noms par lesquels Dieu s’est nommé Lui-même dans Son Livre et la sunna de Son Messager ; ils attestent majesté, beauté et perfection.
2. Ils sont donnés par la Révélation, non limités à quatre-vingt-dix-neuf, et il est légiféré d’invoquer Dieu par eux.
3. Leur connaissance produit la foi verbale, la vie bonne et le comportement vertueux : patience dans l’épreuve, abstention de l’injustice, gratitude envers Dieu, les parents et les bienfaiteurs.</p>
"""

d = json.load(io.open(f"{PATH}", encoding="utf-8"))
target = [x for x in d["lessons"] if x["docId"] == "pdf-mut23h2t-202"]
assert len(target) == 1, "slot 202 introuvable"
l = target[0]
l["html"] = AR_HTML
l["htmlFr"] = FR_HTML
io.open(PATH, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
print("202 posée : html", len(AR_HTML), "o — htmlFr", len(FR_HTML), "o — balise A REMPLACER restante ?", "A REMPLACER" in l["html"])
