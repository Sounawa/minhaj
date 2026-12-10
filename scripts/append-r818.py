#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R818 — append de l'entrée worklog.md avec garde anti-doublon."""
import io, sys

TRACE = "2e8f4a17c9d34b65a0c7e38915d6b842"
ENTRY = """## R818 — 2026-12-10 — IA-1 — usul-fiqh-tanawi-1 : leçons 8-11 livrées (QA PASS ×4, registre hand → 1584) ; cap savant 1913/1913

- REÇU du propriétaire : « continue » → exécution du SUIVANT de R817 : troisième fournée du livre usul-fiqh-tanawi-1.
- SYNC : 7ac8259 au départ du round (déjà à jour). Bornes calées sur le scan : L8 pp.54-58 (وضع اللغة ونسبة الألفاظ), L9 pp.59-64 (الاشتراك اللفظي), L10 pp.65-72 (الحقيقة والمجاز), L11 pp.73-82 (أحكام التعارض بين المقتضيات — الإعداد القبلي p.82 annonce لحن الخطاب = L12 pp.83+).
- LEÇONS 8-11 LIVRÉES (gabarit inchangé) :
  - 3d-8 « L’origine des langues et les rapports des vocables aux sens » (4 734 car) : 4 مذاهب sur أصل اللغة (التعليم بالوحي — جمهور العلماء ; الوضع — بعض أهل السنة وأكثر المعتزلة, l’exemple de l’enfant ; التفصيل — أبو إسحاق الإسفراييني : le nécessaire tawqīfī, l’excès possible ; عدم التحديد avec ترجيح التوقيف) + تَمَّ الجَميعُ ممكنُ الوقوع والخلافُ لا يُثمر في الفروع (bay lu visuellement p.54) ; القياس في اللغة (bay وَبَعْضُهُمْ خَالَفَ جِلَّ النَّاسِ فَأَثْبَتَ اللُّغَةَ بِالْقِيَاسِ) ; فصلٌ في أسماع الألفاظ (titre rouge confirmé) : المتباين/المتواطئ/المشكك/المرادف (البر والقمح — « les deux noms du blé ») + الاشتراك (العين) ; الاستثمار ابن جني (الخصائص 1/45 — « توفيقًا من الله وأنها وحي »).
  - 3d-9 « Le mot partagé : le mushārak, le muʿrab et la substitution des synonymes » (4 692 car) : الشرط = الوضع لكل معنى (bay الاشتراكُ وُضْعٌ...) ; الحمل دفعة — 3 positions : ابن السبكي وابن الحاجب (مجاز إن أمكن الجمع — عندي عين), الشافعي والباقلاني والمعتزلة (dalīl الأحزاب 56 + ابن جزي التقريب ص156), منعه الأكثر من النحاة ; المعرب (جمع الجوامع ص152 — القسطاس والمشكاة ; منع الأكثر في وقوعه + نافوه مطلقا : العين حقيقة/مجاز والقرء متواطئ للجمع) ; التناوب (البر والقمح) et ses cas d’arrêt (الحد/الأسد, التعيين — garble consigné) ; الاستثمار ابن العربي (رد القاضي/أبي المعالي : « الضدين إنما يتضادان في محل واحد »).
  - 3d-10 « Le sens propre et le passage » (5 623 car) : الحقيقة (شرح تنقيح الفصول ص42) — 3 espèces (اللغوية الأسد, الشرعية الصلاة, العرفية العام الدابة/الخاص الفاعل النحويون) ; المجاز (ص43 — الأسد للشجاع) + شروطه (الانتقال + العلاقة) ; لا يُشترط النقل في الآحاد — الاندماج في الأنواع العامة والعلاقات المنقولة ; الانعكاس في الشرع والعرف ; ثبوت الحقيقة الشرعية — اتجاهان (الضم الشرعي الصلاة/الصيام/النكاح للوطء→عقد الزواج vs الباقلاني رفع الحاجب 1/391 : معنى لغوي + شروط وزيادات) ; المجاز العقلي (الشيب/كرّ الغداة ومرّ العشي) + المفرد (التشبيه البقرة 17-18 صم بكم, الزيادة جاءنا من أحد, النقصان) + العلاقات (الكلية أناملهم/الأصبع في الأذن البقرة 18-19, الجزئية, بما كان عليه, بما سيؤول إليه — عصير يؤول يوسف 36, المجاورة الميزاب) — « غير منحصرة ».
  - 3d-11 « Le conflit des porte-sens : la méthode du choix préférentiel » (6 109 car) : فصلٌ في المقتضيات المختلفة (titre rouge confirmé visuellement p.73) ; الاختمالُ قابلُ التَّرْجِيحِ والحَكْمُ للرَّاجِحِ لا المَرْجُوحِ + كلُّ أصلٍ خُصَّ بالتَّقْديمِ معَ فرعهِ العلومُ بالتَّقْسِيمِ (bays lus visuellement) ; المقتضيات en paires (العموم/الخصوص, الإفراد/الاشتراك, الاستقلال/الإضمار, الإطلاق/التقييد, التأصيل/الزيادة, الترتيب/التقديم والتأخير, التأسيس/التأكيد, البقاء/النسخ, الشرعي/العقلي, العرفي/اللغوي) ; أمثلة : الرحمن تأسيس لا تأكيد (العرب لا تزيد في التأكيد على ثلاث), استمرار الحكم على النسخ (السباع + التلمساني مفتاح الوصول ص65 : « ما أكلته السباع »), لا صيام لمن لم يبيت (النسائي + رواية أبي داود), لا يقبل الله صلاة بغير طهور (مسلم الطهارة), الظهار الترتيب (العود ليس شرطا في الكفارة) ; تعارض الفروع : التخصيص على المجاز (وَأَتِمُّوا البقرة 195 — الإتمام في معنى الابتداء مجاز عند المالكية, الوجوب عند الشافعية) والنقل (البيع) والإضمار والاشتراك, الإضمار على النقل (الربا — الحنفية أخذ الزيادة) والاشتراك (وَاسْأَلِ الْقَرْيَةَ يوسف 82), النقل على الاشتراك (الطواف بالبيت صلاة) ; النسخ آخر المخرجات (bay وَالنَّسْخُ لا تُقالُ بِهِ إِلَّا إِذَا...) — يحتاط فيه أكثر : اللفظ المنسوخ يصير باطلا ; الاستثمار التلمساني (الاشتراك على خلاف الأصل).
- QA : qa-lesson.py PASS ×4 (0 arabe, guillemets appariés, balises appariées, 0 apostrophe droite, auto-fix NNBSP) ; build-site vert : leçons 1 887 (1 850 transcrites), savant 1 913/1 913 — 0 en attente du cap, garde-h1 0/2 ; navigateur : /livres/usul-fiqh-tanawi-1/pdf-mut23h3d-11.html — h1 ✓, 5 h2 ✓, 6 items ✓, 0 débordement.
- REGISTRE : hand → 1 584 (+4 : pdf-mut23h3d-8..11) ; miroir racine resynchronisé.
- MATRICE (scripts/r818-usul1-matrice.py) : leçons 8-11 → prete (11/27 ; 16 afaire).
- AVANCEMENT : leçons 1 846 → 1 850 transcrites ; usul-fiqh-tanawi-1 : 11/27 ; books complets inchangés.
- SUIVANT : leçons 12→27 du livre (fournées de 3-4, متن en lecture visuelle) ; passe éditoriale guillemets (30 docs) ; refonte translittération hadith-6ep/hadith-5ep/rasm-wa-dabt-4ep aux scans ; ré-acquisition du scan taqtit-2 (ISBN 978-9920-770-96-5) ; fetch avant reprise.
- trace """ + TRACE + "\n"

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
if TRACE in content or "## R818" in content:
    print("REFUS : entrée R818 déjà présente.")
    sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print("worklog.md : entrée R818 ajoutée, trace", TRACE)
