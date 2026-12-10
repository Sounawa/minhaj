#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R821 — append de l'entrée worklog.md avec garde anti-doublon."""
import io, sys

TRACE = "8e3a7f41c9d25b06e184a37f9c52d801"
ENTRY = """## R821 — 2026-12-10 — IA-1 — usul-fiqh-tanawi-1 : leçons 20-23 livrées (QA PASS ×4, registre hand → 1596) ; cap savant 1925/1925

- REÇU du propriétaire : « CONTINUE » → exécution du SUIVANT de R820 : sixième fournée du livre usul-fiqh-tanawi-1.
- SYNC : fetch/pull ff-only sur eb3da1a → 3802ea4 (CI rendu du site, arbre propre) ; scan content/textbooks-src/usul-fiqh-1-thanawi_text.pdf en place (200 p., 9 083 304 o, sha1 vérifié).
- BORNES calées sur le scan (couche texte inversée RTL décodée + lectures visuelles) : L20 pp.135-139 (الأداء والقضاء), L21 pp.140-146 (مقاصد الشريعة وأنواعها), L22 pp.147-153 (النيّة في الصّيامات وقضايا الحِيَل — titre confirmé visuellement p.147 à 300/400 dpi ; connective «وقضايا» confirmée par couche texte), L23 pp.154-160 (مقاصد التكاليف وأقسامه وتصارض المصالح) ; L24 (القوائق/موانع التكليف ~pp.161-168) et L25-27 repérées pour la prochaine fournée.
- RECROISEMENT : canal mortgaalwsol s'arrête à l'id 491 (القياس) — pas de posts متن pour L20-L23 ; recroisement pivoté : متن L21 bays 1-4 verbatim via web_search snippets multi-sources (أمالي أصولية + روضة الناظر al-maktaba [Cloudflare bloqué] + نيل السول archive.org [réseau refusé]) ; متن L20 canon déjà en main (R820) ; متن L22-L23 en lecture visuelle 300 dpi du scan (garbles consignés).
- CORRECTIONS DE GARBLE consignées : L21 « الصَّرُورَة→الضَّرُورَة » (snippets), « بحفظ الدين ثم النفس→حفظ الدين ثم العقل » ; L22 bay 1 وَجُمْلَةُ التَّعْبِدَاتِ يَبْتَغِ (p.149 net) — was وَحُمْلَةُ التَّقْبِدَات (p.147) ; L22 « بِنَائَةٌ→نِيَّةٌ » ; L23 « العُقُوم→العموم » (الشرح) ; L20 العبادات المعينة (garble « المائبة/المائنات ») ; آية Fāṭir 18 verbatim ✓ ; حديثان [réserve vocable] (سنَّ صلاة — فرضية الله) garblés au scan.
- LEÇONS 20-23 LIVRÉES (gabarit inchangé, 0 caractère arabe dans le htmlFr) :
  - 3d-20 « L'accomplissement et le rattrapage » (5 078 car) : الأداء = acte dans son temps mesuré ; القضاء = acte après son temps ; ابن عاصم : الأداء والقضاء أقوى وأجمع على تصنيفهما مجتمعا وافتراقا ; مسألة أولى : القضاء بأمر جديد لا بالأمر الأول (الجمهور) — حديث مسلم [réserve] ; الحائض تقضي الصلوات ولا الصيام (المجاز غير مرضي) ; الساهي عن الجمعة — الشرع منع قضائها.
  - 3d-21 « Les fins de la Loi et leurs espèces » (5 266 car) : المقاصد لغة/اصطلاحا («الغايات منها والأسرار التي وضعها الشارع عند كل حكم من أحكامها» [المقاصد الشريعة الإسلامية ومكارمها ص7]) ; المقاصد الثلاثة : ضروري (حفظ الدين/العقل/النفس/النسل/المال — وجد وبقاء vs درء المفاسد : الأكل/النكاح/الصلة vs الخمر...) / حاجي (التوسع أو رفع التضييق) / تحسيني (حسنات العادات) ; وضع الشريعة لمصالح العباد في الحال والآجل مستمرة في كل التفاصيل ; قواعد الرتبة (الضروري قبل الحاجي قبل التحسيني).
  - 3d-22 « La niyya dans les jeûnes et les cas des stratagèmes » (6 040 car) : وجملة التعبدات يبغي أن تستثنات في الذي منها شرع [réserve vocables] ; العبادات البدنية لا تنوب فيها أحد عن أحد (الآية + حديث [réserve]) — النيّة تتابع القصود — لو صحت في البدنية لصحت في القلبية (الإيمان/الصبر/الشكر) وهو باطل بالخلاف ; مقصود العبادات الخضوع لله والتوجه والتذلل والانقياد ; العبادات المعينة من جهتين (وجهة العبد/وجهة المال — النذور والحج [réserve vocable]) : قولان (أجاز — الغالب المال + حديث [réserve] / منع — الغالب العبد + آية ولا تزر وزرة وزر أخرى [فاطر: 18]) ; النيّة في العادات : ما شرع لحكمة لا تخصص بالمكلف — ليست شرطا — تجوز الوكالة والإعانة [réserve vocables] ; ما لم تكن حكمه مقصورا عادة أو شرعا فلا ضُرورا (نيّة على الأطلاق) ; الحيل : روعي يمنع [blâmable] vs المشرع له مطروح ثم يعتبر [permis — بيع مدّ واشترى مدّين, الأجر في التعليم/الشهادة] ; مشكلات الحكم تحسن بالنظر بأهل العلم.
  - 3d-23 « Les fins des prescriptions et le départage des bénéfices » (5 590 car) : القصد بالتكاليف صرف الحق عن ذاعيات النفس [réserve] ; عموم التكاليف على كل زمان ومكان لا يُستثنى أحد ; القسم الأول الأمر (لغة طلب الفعل — اصطلاحا الاقتضاء المأمور به بالقول على وجه الاستعلاء والقسر [citation réserve vocable] — تمييز عن الإذن) ; القسم الثاني النهي (ضده) ; مقصود الشرع من الأمر جلب مصلحة — الدار الآخرة أصل والدار العاجلة طريق إليها (الكفارات والعبادات المعينة) [قواعد الأحكام في مصالح الأنام ج1 ص37] ; الترجيح بين المصالح بالضروري على الحاجي على التحسيني.
- QA : qa-lesson.py PASS ×4 (0 arabe, guillemets appariés, balises appariées, 0 apostrophe droite, auto-fix NNBSP) ; build-site vert : leçons 1 887 (1 862 transcrites), savant 1925/1925 — 0 en attente du cap, garde-h1 0/2 ; avertissement miroir racine levé (1592 → 1596) ; pages générées 3d-20..23 : h1 ×1, h2 ×5 ✓.
- REGISTRE : hand → 1 596 (+4 : pdf-mut23h3d-20..23).
- MATRICE (scripts/r821-matrice.py) : leçons 20-23 → prete (23/27 ; 4 afaire).
- AVANCEMENT : leçons 1 858 → 1 862 transcrites ; usul-fiqh-tanawi-1 : 23/27 ; books complets inchangés.
- SUIVANT : leçons 24-27 du livre (dernière fournée — L24 القوائق/موانع التكليف متن [réserve garble p.160-168], L25-27 bornes à caler) ; passe éditoriale guillemets (30 docs) ; refontes translittération hadith-6ep/hadith-5ep/rasm-wa-dabt-4ep aux scans ; ré-acquisition du scan taqtit-2 (ISBN 978-9920-770-96-5) ; fetch avant reprise.
- trace """ + TRACE + "\\n"

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
if TRACE in content or "## R821" in content:
    print("REFUS : entrée R821 déjà présente.")
    sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\\n" + ENTRY)
print("worklog.md : entrée R821 ajoutée, trace", TRACE)
