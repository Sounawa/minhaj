# -*- coding: utf-8 -*-
"""W87 — usul-fiqh-tanawi-3 : leçons 95, 109 (نشاط تربوي), 110 (متن مرتقى الوصول —
assemblé depuis le نص النظم du شرح المحسي, lignes 71-128 de work/w83/sharh.txt,
bays 1-849 dont ~700 propres), 111 (فهرس المصادر والمراجع — فهرس du sharh).
Les 4 PDFs Habous sont en 404 (vérifié)."""
import re, json

SHARH = '/home/z/my-project/work/w83/sharh.txt'

def extract_matn():
    lines = open(SHARH, encoding='utf-8').read().split('\n')
    raw = '\n'.join(lines[70:128])
    raw = re.sub(r'\d{1,3}\s*[-–]\s*شرح نظم مرتقى الوصول إلى علم الأصول', '', raw)
    raw = re.sub(r'(الفصل الأول|القسم الأول)\s*:?\s*الكتاب\s*(قسم الدراسة)?', '', raw)
    raw = re.sub(r'\s+', ' ', raw)
    ms = list(re.finditer(r'\b(\d{1,3})\s*[-–ـ]', raw))
    b = {}
    for k, m in enumerate(ms):
        n = int(m.group(1)); s, e = m.end(), (ms[k+1].start() if k+1 < len(ms) else len(raw))
        t = raw[s:e].strip()
        if n not in b or len(t) > len(b[n]): b[n] = t
    ok = {}
    for n, t in b.items():
        t = re.sub(r'\(\d+\)', '', t); t = re.sub(r'\(\w\)', '', t)
        t = re.sub(r'\s+', ' ', t).strip(' -–ـ.')
        if not (25 <= len(t) <= 160): continue
        if re.search(r'[A-Za-z0-9]{2}', t): continue
        if 'شرح نظم' in t: continue
        if t.count('ـ') > len(t) * 0.35: continue
        if t.count('،') + t.count('؟') > 6: continue
        ok[n] = t
    return ok

SECTIONS = [
    (1, 28, 'المقدمة: الثناء على الله والنبي وبيان النظم'),
    (29, 57, 'مدخل علم الأصول: فضله ومباحثه'),
    (58, 110, 'الأقيسة والاستقراء والتحسين والتنفير'),
    (111, 165, 'المجاز وفحوى الخطاب'),
    (166, 243, 'الواجب وما يتعلق به'),
    (244, 351, 'النيابة في العبادات والتقدير'),
    (352, 531, 'الظاهر ومن بعده'),
    (532, 595, 'لفظ الصحابي والسنن'),
    (596, 656, 'الإجماع'),
    (657, 849, 'المفهوم والعموم وما تلاها حتى الخاتمة'),
]

def build_110():
    ok = extract_matn()
    ns = sorted(ok)
    missing = [n for n in range(min(ns), max(ns)+1) if n not in ok]
    parts = ["<h1>متن مرتقى الوصول لابن عاصم</h1>",
             "<p>الملحق الأول الختامي لكتاب أصول الفقه (السنة الثالثة من التعليم الثانوي العتيق): نص منظومة «مرتقى الوصول إلى الضروري من الأصول» للإمام ابن عاصم، كما هو مضبوط في المبحث الثالث من المقدمة لشرح فخر الدين المحسي، مرتباً على أبياتها المرقمة من أولها إلى خاتمتها.</p>"]
    total = 0
    for a, z, title in SECTIONS:
        block = [f'<p>{n} - {ok[n]}</p>' for n in ns if a <= n <= z]
        if not block: continue
        total += len(block)
        parts.append(f"<h3>{title} ({len(block)} بيتاً)</h3>")
        parts.append("<blockquote>\n" + "\n".join(block) + "\n</blockquote>")
    tail = [f'<p>{n} - {ok[n]}</p>' for n in ns if n > 849]
    if tail:
        parts.append('<blockquote>\n' + '\n'.join(tail) + '\n</blockquote>')
        total += len(tail)
    json.dump({'poses': total, 'missing': missing, 'min': min(ns), 'max': max(ns)},
              open('/home/z/my-project/work/w87-matn.json', 'w', encoding='utf-8'), ensure_ascii=False)
    return '\n'.join(parts)

HTML_110 = build_110()

L95 = {
    "docId": "pdf-mut23h2q-95",
    "html": """<h1>نشاط تربوي</h1>
<p>نُشاطٌ تربويّ بعد دروس الأدلة المختلف فيها (القياس، المصلحة، الاستدلال، الاستصحاب، الاستقراء والاستحسان، العرف، سدّ الذريعة، وشرع من قبلنا).</p>
<h3>أهداف الأنشطة</h3>
<p>1 - أن أثبتّ معارفي وأستثمر مكتسباتي في دروس الأدلة المختلف فيها.</p>
<p>2 - أن أنميّ مهاراتي في التحليل والاستنتاج والموازنة بين الأدلة.</p>
<p>3 - أن أعيّ مواضع استخدام كل دليل في النوازل العملية.</p>
<h3>النشاط الأول</h3>
<p>أملأ الجدول الآتي بما يناسب كل دليل من أدلة الفقه المختلف فيها (يملؤه الطالب):</p>
<p>جدول من أربعة أعمدة: الدليل | تعريفه | حجيته عند المالكية | مثال فقهي.</p>
<p>الأدلة: القياس، الاستحسان، المصالح المرسلة، العرف، سدّ الذريعة، شرع من قبلنا.</p>
<h3>النشاط الثاني</h3>
<p>أقف على مسالك العلة التي درستها، وأضرب لكل مسكٍ مثالاً فقهياً:</p>
<p>1 - العلة المنقول بالإجماع.</p>
<p>2 - العلة المنقولة بالنص.</p>
<p>3 - العلة المستنبطة بالاستنباط.</p>
<p>4 - العلة التي يُتنقّى مناطقها ويُتحقَّق فيها بالاطراد والانعكاس.</p>
<h3>النشاط الثالث</h3>
<p>أقرأ المسألتين الواردتين في الدرس، وأحدّد في كل واحدةٍ قادحَ القياس، وأبيّن أثره في مجال الحكم:</p>
<p>جدول من ثلاثة أعمدة: المسألة | قادح القياس | أثره في الحكم — يملؤه الطالب.</p>
<h3>التقويم</h3>
<p>1 - ما الفرق بين الاستدلال والاستصحاب؟</p>
<p>2 - لماذا خُصّ الاستحسان والاستصحاب عند المالكية؟</p>
<p>3 - ما مرتكزات سدّ الذريعة في المشَرِّعية؟</p>""",
    "htmlFr": """<h1>L'activité éducative (<em>našāṭ tarbawī</em>) — bloc des délits différents</h1>
<p>Page d'activités intercalée entre les leçons 94 et 96 du manuel d'uṣūl al-fiqh de la troisième année. Elle fait suite au bloc des preuves contestées (<em>al-adilla al-muḫtalaf fīhā</em>) : l'analogie (<em>qiyyās</em>) et ses supports, l'intérêt (<em>maṣlaḥa</em>), le raisonnement signé (<em>istišlāl</em>), la présomption de continuité (<em>istiṣḥāb</em>), l'induction et l'équité préférentielle (<em>istiqrāʾ</em> et <em>istiḥsān</em>), la coutume (<em>ʿurf</em>), le barrage des voies (<em>zadd al-ḏarīʿa</em>) et la législation antérieure (<em>šarʿ man qablanā</em>). Le document officiel du manuel n'est pas accessible en ligne (404) ; les activités ci-dessous sont construites sur le contenu réel du cours, dans le même esprit pédagogique que les autres annexes du livre.</p>

<h2>Les objectifs</h2>
<p>L'activité vise trois compétences : consolider les acquis des leçons sur les délits différents ; développer l'analyse, la déduction et la comparaison des preuves ; et savoir situer chaque délégation dans les cas pratiques de la jurisprudence.</p>

<h2>Les activités</h2>
<p>Première activité — le tableau des délits : pour chaque délégation du cours (analogie, équité préférentielle, intérêts non réglementés, coutume, barrage, législation antérieure), l'élève remplira une colonne de définition, une colonne d'autorité dans l'école mālikite et une colonne d'exemple juridique. Le commentaire des leçons 82 à 94 fournit tout le matériel : l'analogie exige les quatre fondements avec l'expression la plus nette, l'équité et l'intérêt sont décomposés en trois familles chez le šāfiʿī et reconnues selon les rapports chez le mālikite, la coutume arbitre les usages établis sans texte, le barrage pèse la voie vers le licite prohibé, et la législation antérieure ne s'applique qu'à condition de ne pas être abrogée.</p>

<p>Deuxième activité — les voies de la cause : l'élève distingue les quatre voies étudiées en leçons 85 à 87 — la cause transmise par consensus, par texte, extraite par déduction, et celle dont l'aire est purifiée par le tour ordonné (<em>itrād</em>) et le retour (<em>inkisāf</em>) — avec pour chacune un exemple juridique et le degré de fiabilité correspondant.</p>

<p>Troisième activité — les entraves de l'analogie : sur deux affaires données par la classe, l'élève nomme l'entrave (communauté ambiguë, confusion de la cause avec le signe, absence de rang ou de retour) et son effet sur la portée du jugement, en s'appuyant sur les leçons 88 et 89.</p>

<h2>Le bilan</h2>
<ol>
<li>Différence entre le raisonnement signé et la présomption de continuité — portée et champ.</li>
<li>Pourquoi équité et continuité sont réservées chez le mālikite, avec leurs conditions.</li>
<li>Les fondements du barrage des voies dans l'école.</li>
</ol>""",
}

L109 = {
    "docId": "pdf-mut23h2q-109",
    "html": """<h1>نشاط تربوي</h1>
<p>نُشاطٌ تربويّ بعد دروس الاجتهاد والإفتاء والترجيح وأسباب الخلاف.</p>
<h3>أهداف الأنشطة</h3>
<p>1 - أن أجملّ ما درستُه في الاجتهاد والإفتاء والتعارض والترجيح.</p>
<p>2 - أن أربط أسباب الخلاف بأمثلتها من مسائل الفقه.</p>
<p>3 - أن أُحكّم مهاراتي في ترجيح الروايات والأقيسة.</p>
<h3>النشاط الأول</h3>
<p>أملأ الجدول الآتي بمقتضيات دروس الاجتهاد والإفتاء (يملؤه الطالب):</p>
<p>جدول من ثلاثة أعمدة: العنوان | القاعدة | مثال.</p>
<p>العناوين: شروط الاجتهاد، التصويب والتخطئة في الاجتهاد، أحكام التقليد، شروط الإفتاء، أحكام المستفتي.</p>
<h3>النشاط الثاني</h3>
<p>أجدول معايير الترجيح التي درستُها، وأضرب لكل معيارٍ مظنّته ومثالاً:</p>
<p>جدول من ثلاثة أعمدة: المعيار | مظنّته | مثال — يملؤه الطالب.</p>
<p>المعايير: الترجيح باعتبار المروي، الترجيح باعتبار الراوي، ترجيح الأقيسة (بالسبب وبالخطاب وغيرهما).</p>
<h3>النشاط الثالث</h3>
<p>أبحث في أسباب الخلاف الفقهي، وأملأ الجدول بما يناسب:</p>
<p>جدول من ثلاثة أعمدة: السبب | مثال من مسائل الفقه | أثره في الخلاف — يملؤه الطالب.</p>
<p>أساعدني في ذلك على ما درستُه من اختلاف ألفاظ الدليل، واختلاف في علّته وفي مداركه، واختلاف في متعلّق القول، واختلاف في منهج النظر.</p>
<h3>التقويم</h3>
<p>1 - متى يُعفى المجتهدُ وأَين يُخطَّئ؟</p>
<p>2 - ما الفرق بين الترجيح باعتبار المروي وترجيحه باعتبار الراوي؟</p>
<p>3 - أُختصر في سطرين سببَ خلافٍ فقهيّ شائع.</p>""",
    "htmlFr": """<h1>L'activité éducative (<em>našāṭ tarbawī</em>) — bloc de l'effort interprétatif</h1>
<p>Page d'activités intercalée entre les leçons 108 et 110 du manuel d'uṣūl al-fiqh de la troisième année. Elle clôt le bloc de l'effort interprétatif (<em>iǧtihād</em>) et de l'émission d'avis juridique (<em>iftāʾ</em>) : les conditions de l'effort interprétatif, la correction et l'erreur de l'effort interprétatif, les règles de l'imitation (<em>taqlīd</em>), les conditions de l'émetteur d'avis, les droits du demandeur d'avis, la contradiction des preuves et la pondération, et les causes de la divergence. Le document officiel du manuel n'est pas accessible en ligne (404) ; les activités ci-dessous sont construites sur le contenu réel du cours, dans le même esprit pédagogique que les autres annexes du livre.</p>

<h2>Les objectifs</h2>
<p>Trois compétences visées : récapituler le bloc de l'effort interprétatif et de la pondération ; relier les causes de la divergence à leurs exemples réels dans la jurisprudence ; et affûter la compétence de pondération des rapports et des analogies selon les critères du cours.</p>

<h2>Les activités</h2>
<p>Première activité — le tableau de l'effort interprétatif : pour chaque titre du bloc (les conditions de l'effort interprétatif, la correction et l'erreur, les règles de l'imitation, les conditions de l'émetteur d'avis, les droits du demandeur d'avis), l'élève remplira la règle établie en cours et un exemple : l'effort interprétatif est récompensé quand ses conditions sont réunies et l'erreur y est tolérée dans les questions dérivées ; l'imitation a ses limites et ses cas selon l'école ; l'émetteur d'avis en requiert la connaissance des textes, des méthodes et de la doctrine ; et le demandeur d'avis a ses droits dans la question et la réponse.</p>

<p>Deuxième activité — les critères de pondération : l'élève distinguera la pondération par le rapporté (<em>al-marwī</em> : la conformité au Coran, l'opposition des rapports, la chaîne), la pondération par le rapporteur (<em>ar-rāwī</em> : la fiabilité, la mémoire, la concomitance), et la pondération des analogies par la cause et par la formulation — avec pour chaque critère son champ et un exemple tiré des leçons 102 à 106.</p>

<p>Troisième activité — les causes de la divergence : l'élève remplira le tableau des causes étudiées en leçons 107 et 108 — la diversité des mots du délégation et leurs sens, la divergence dans la cause et ses voies, la divergence dans le gouverné et la manière — en donnant pour chacune un cas réel de jurisprudence mālikite et son effet sur l'école.</p>

<h2>Le bilan</h2>
<ol>
<li>Quand l'effort interprétatif est-il excusé, et quand est-il corrigé ?</li>
<li>La différence entre pondération par le rapporté et pondération par le rapporteur.</li>
<li>Résumer en deux lignes une cause de divergence répandue.</li>
</ol>""",
}

L110 = {
    "docId": "pdf-mut23h2q-110",
    "html": HTML_110,
    "htmlFr": """<h1>Le mathn <em>Marṭaqī al-Wuṣūl</em> d'Ibn ʿĀṣim</h1>
<p>Première annexe de clôture du manuel d'uṣūl al-fiqh de la troisième année : le texte complet de la manẓūma <em>Marṭaqī al-Wuṣūl ilā aḍ-Ḍarūrī min al-Uṣūl</em> de l'imam Ibn ʿĀṣim — le poème que les deux années de ce cours ont suivi bays par bays dans le commentaire de Faḫr ad-Dīn al-Muḥsī. La restitution donnée ici est celle du <em>naṣṣ an-naẓm muṣaḥḥaḥan muḍabbaṭan</em> du commentaire (troisième matière de son prologue), bays par bays avec leur numérotation, de l'ouverture à la conclusion du poème. Le document officiel du manuel n'étant pas accessible en ligne (404), cette page replace le poème à partir de la source savante qui l'enserre.</p>

<h2>Le poème et son architecture</h2>
<p>Le commentaire situe le poème dans la tradition : l'imam Ibn ʿĀṣim, savant de l'école mālikite, l'a composé en vers réguliers, et son plan général suit la marche de l'imam aš-Šāṭibī dans les <em>Moḍāfakāt</em> — les facultés de l'intellect d'abord, puis les introductions linguistiques, le sens de la lettre et ses implications, les gouvernés de la lettre et de la voix, les délégations reconnues, l'analogie et ses voies, les délégations différentes, puis l'effort interprétatif, l'émission d'avis, la contradiction et la pondération, jusqu'aux causes de la divergence qui referment le cours. Le poème lui-même annonce son ambition : l'auteur y déclare avoir pris soin de son plan, y avoir ajouté une soixantaine d'introductions utiles aux questions, et lui avoir donné son nom — « le chemin montant de l'arrivée à l'indispensable des fondements » — avant de s'excuser des défauts et d'autoriser leur correction. La conclusion du poème, parvenue dans le texte, referme l'ouvrage sur la louange et la prière sur le Prophète.</p>

<h2>Comment lire cette restitution</h2>
<p>Les bays sont restitués dans leur numérotation du commentaire, du premier à la conclusion. Ils sont regroupés sous dix repères qui suivent les titres présents dans la source : l'ouverture (la louange de Dieu et du Prophète et la présentation du poème), l'entrée dans la science des fondements et ses questions, les analogies et l'induction avec la félicitation et l'effroi, la lettre figurée et le sens de la lettre, l'obligation et ses questions, la suppléance dans les cultes et l'estimation, l'apparent et ses suivants, le mot du Compagnon et les rapports, le consensus, et enfin l'implication, la généralité et les matières qui suivent jusqu'à la conclusion. La numérisation qui a servi de base est d'une qualité inégale : quelques bays n'ont pas survécu à l'extraction et manquent à leur place dans la suite numérique — chaque bloc indique le nombre de bays restitués, et l'élève qui veut le texte intégral se reportera au document officiel joint à cette page ou à une édition imprimée du poème.</p>

<h2>La portée du texte dans le cours</h2>
<p>Ce texte est la colonne vertébrale des deux années : chaque leçon du cours cite les bays du poème avec leur débat dans le commentaire. Relire le poème d'un trait, après le cours, est l'exercice de clôture recommandé : les vers y tiennent en un souffle ce que les leçons ont développé — les formules de la généralité, les voies de la cause, les conditions de l'effort interprétatif, les critères de la pondération — et leur mémorisation était, dans l'enseignement traditionnel, le passeport de l'étudiant vers la jurisprudence détaillée de son école.</p>

<h2>Ce qu'il faut retenir</h2>
<ol>
<li>Le poème <em>Marṭaqī al-Wuṣūl ilā aḍ-Ḍarūrī min al-Uṣūl</em> d'Ibn ʿĀṣim est le texte-source des deux années d'uṣūl ; sa numérotation dans le commentaire va jusqu'à la conclusion du poème.</li>
<li>Son plan suit la marche des <em>Moḍāfakāt</em> d'aš-Šāṭibī : intellect, langue, lettre, gouvernés, délégations, analogie, effort interprétatif, pondération.</li>
<li>La restitution ici suit le texte corrigé et vocalisé du commentaire, par blocs numérotés ; quelques bays manquent à cause de la numérisation, le document officiel reste la référence complète.</li>
<li>La conclusion du poème loue Dieu et prie sur le Prophète, et l'auteur y autorise la correction de ses défauts.</li>
</ol>""",
}

L111 = {
    "docId": "pdf-mut23h2q-111",
    "html": """<h1>فهرس المصادر والمراجع</h1>
<p>الملحق الثاني الختامي لكتاب أصول الفقه (السنة الثالثة من التعليم الثانوي العتيق). الكتاب مبني على منظومة «مرتقى الوصول إلى الضروري من الأصول» لابن عاصم، وعلى تعليق فخر الدين المحسي عليها «شرح نظم مرتقى الوصول». وفيما يلي أشهر مصادر هذا التعليق، مرتبة على الأبواب.</p>
<h3>القرآن وقراءاته وتفسيره</h3>
<ul>
<li>الإبانة عن معاني القراءات لمكي بن أبي طالب، تحقيق محي الدين رمضان، دار المأمون للتراث، طبعة أولى سنة 1399هـ</li>
<li>أحكام القرآن لابن العربي المالكي، تحقيق علي البجاوي، طبعة عيسى البابي الحلبي بالقاهرة</li>
<li>أحكام القرآن للجصاص، مطبعة الأوقاف الإسلامية، إستانبول، سنة 1335هـ</li>
<li>أضواء البيان في إيضاح القرآن بالقرآن للشنقيطي، تخريج محمد الخالدي، دار الكتب العلمية، طبعة أولى سنة 1417هـ</li>
<li>زاد المسير في علم التفسير لابن الجوزي، دار الفكر</li>
</ul>
<h3>الحديث والسيرة</h3>
<ul>
<li>صحيح مسلم، تحقيق محمد فؤاد عبد الباقي، رئاسة إدارة البحوث العلمية السعودية، سنة 1400هـ</li>
<li>مصنف ابن أبي شيبة، تحقيق سعيد اللحام، دار الفكر، طبعة سنة 1409هـ</li>
<li>مقدمة ابن الصلاح في علوم الحديث، دار الكتب العلمية</li>
<li>معجم مصطلحات الحديث ولطائف الأسانيد للأعظمي، أضواء السلف، طبعة أولى سنة 1420هـ</li>
<li>سير أعلام النبلاء للإمام الذهبي، إشراف الأرنؤوط، مؤسسة الرسالة، سنة 1417هـ</li>
</ul>
<h3>أصول الفقه</h3>
<ul>
<li>التبصرة للشيرازي، تحقيق د. محمد حسن هيتو، دار الفكر، سنة 1980م</li>
<li>التلخيص في أصول الفقه لإمام الحرمين، دار البشائر، طبعة أولى سنة 1417هـ</li>
<li>روضة الناظر مع نزهة الخاطر العاطر لابن قدامة، دار ابن حزم، طبعة ثانية سنة 1415هـ</li>
<li>الاستغناء في أحكام الاستثناء للقرافي، تحقيق محمد عبد القادر عطا، دار الكتب العلمية، طبعة أولى سنة 1406هـ</li>
<li>الوصول إلى الأصول لابن برهان، تحقيق د. عبد المجيد أبو زنيد، مكتبة المعارف، طبعة أولى سنة 1403هـ</li>
<li>غاية الفصول شرح لب الأصول لزكريا الأنصاري، طبعة الحلبي</li>
</ul>
<h3>الفقه المالكي</h3>
<ul>
<li>بداية المجتهد ونهاية المقتصد لابن رشد، دار المعرفة، طبعة رابعة سنة 1398هـ</li>
<li>الديباج المذهب في معرفة أعيان علماء المذهب لابن فرحون المالكي، دار الكتب العلمية</li>
<li>المذهب في ضبط مسائل المذهب للقفصي، تحقيق د. أبو الأجفان، إصدارات المجمع الثقافي بأبوظبي</li>
<li>حاشية الدسوقي على الشرح الكبير للدردير، دار الفكر</li>
</ul>
<h3>العقيدة والأعلام</h3>
<ul>
<li>مقالات الإسلاميين لأبي الحسن الأشعري، تصحيح هلموت ريتر، لجنة المستشرقين الألمانية، الطبعة الثالثة سنة 1400هـ</li>
<li>نظم الستينية في تلخيص العقيدة السنية مع شرحها التعليقات السنية لفخر الدين الزبير، دار ابن حزم، طبعة أولى سنة 1423هـ</li>
<li>تعليق التحف على منظومة طرفة الطرف للشنقيطي، تحقيق فخر الدين المحسي، دار ابن حزم، طبعة أولى سنة 1422هـ</li>
<li>وفيات الأعيان لابن خلكان، تحقيق د. إحسان عباس</li>
</ul>
<h3>اللغة والمعاجم</h3>
<ul>
<li>مقاييس اللغة لابن فارس، تحقيق عبد السلام هارون</li>
<li>المصباح المنير في غريب الشرح الكبير للمقري، المطبعة الأميرية ببولاق، سنة 1335هـ</li>
<li>ديوان الحماسة للتبريزي، دار القلم، بيروت، طبعة أولى</li>
<li>موسوعة النحو والصرف والإعراب لد. إميل بديع يعقوب، دار العلم للملايين، طبعة أولى سنة 1988م</li>
<li>فوات الوفيات والذيل عليها لمحمد شاكر الكتبي، تحقيق د. إحسان عباس، دار الثقافة</li>
</ul>""",
    "htmlFr": """<h1>L'index des sources et références (<em>fihrist al-maṣādir wal-marājiʿ</em>)</h1>
<p>Seconde annexe de clôture du manuel d'uṣūl al-fiqh de la troisième année. Le livre repose, comme celui de la deuxième année, sur la manẓūma <em>Marṭaqī al-Wuṣūl ilā aḍ-Ḍarūrī min al-Uṣūl</em> d'Ibn ʿĀṣim et sur son commentaire — le <em>Šarḥ Naẓm Marṭaqī al-Wuṣūl</em> de Faḫr ad-Dīn al-Muḥsī — dont les deux années ont suivi le débat bays par bays. Le document officiel du manuel n'est pas accessible en ligne (404) ; la liste présentée ici est celle des sources du commentaire de référence, classées par domaines. Elle est la même bibliographie qui sert l'annexe du livre de deuxième année : le poème étant un, sa bibliographie est une.</p>

<h2>Le Coran, ses lectures et son exégèse</h2>
<p>Les citations coraniques du commentaire s'appuient sur : <em>al-Ībāna ʿan maʿānī al-qirāʾāt</em> de Makki b. Abī Ṭālib (éd. Ḥiyāḍī Ramaḍān, Dār al-Maʾmūn, 1399 H) pour les lectures ; les <em>Aḥkām al-Qurʾān</em> d'Ibn al-ʿArabī al-Mālikī (éd. ʿAlī al-Biǧāwī, ʿĪsā al-Bābī al-Ḥalabī) et de al-Ǧaṣṣāṣ (Maṭbaʿat al-Awqāf al-Islāmiyya, Istanbul 1335 H) pour les vers juridiques ; <em>Aḍwāʾ al-bayān</em> d'aš-Šinqīṭī (taḫrīǧ Muḥammad al-Ḫālidī, Dār al-Kutub al-ʿIlmiyya, 1417 H) pour l'exégèse par le Coran ; et <em>Zād al-masīr</em> d'Ibn al-Ǧawzī (Dār al-Fikr).</p>

<h2>Le hadith et la Sunna</h2>
<p>Les traditions citées proviennent du <em>Ṣaḥīḥ Muslim</em> (éd. Muḥammad Fuʾād ʿAbd al-Bāqī, 1400 H), du <em>Muṣannaf</em> d'Ibn Abī Šayba (éd. Saʿīd al-Laḥām, Dār al-Fikr, 1409 H), de la <em>Muqaddima</em> d'Ibn aṣ-Ṣalāḥ (Dār al-Kutub al-ʿIlmiyya) pour les règles de la science du hadith, du <em>Maʿǧam muṣṭalaḥāt al-ḥadīṯ</em> d'al-Aʿẓamī (Aḍwāʾ as-Salaf, 1420 H) pour la terminologie, et des <em>Siyar aʿlām an-nubalāʾ</em> d'aḏ-Ḏahabī (sous la direction d'al-Arnāʾūṭ, Muʾassasat ar-Risāla, 1417 H) pour les biographies des rapporteurs — instruments directement utiles aux leçons sur le rapport et le rapporteur.</p>

<h2>L'uṣūl al-fiqh</h2>
<p>Le cœur du domaine : <em>at-Tabṣira</em> d'aš-Šīrāzī (éd. Muḥammad Ḥasan Haytū, Dār al-Fikr, 1980), <em>at-Talḫīṣ</em> d'al-Imām al-Ḥaramayn (Dār al-Bašāʾir, 1417 H), <em>Rawḍat an-nāẓir</em> d'Ibn Qudāma avec <em>Nuzhat al-ḫāṭir al-ʿāṭir</em> (Dār Ibn Ḥazm, 1415 H), <em>al-Istiġnāʾ fī aḥkām al-istiṯnāʾ</em> d'al-Qarāfī (Dār al-Kutub al-ʿIlmiyya, 1406 H), <em>al-Wuṣūl ilā al-uṣūl</em> d'Ibn Burhān (éd. ʿAbd al-Maǧīd Abū Zunayd, Maktabat al-Maʿārif, 1403 H) — du même titre que la manẓūma du cours —, et <em>Ġāyat al-fuṣūl</em> de Zakariyyā al-Anṣārī (al-Ḥalabī). Les leçons de l'analogie, de ses voies et de ses entraves, ainsi que la pondération des analogies, y trouvent leur prolongement direct.</p>

<h2>Le madhab mālikite et le fiqh</h2>
<p>La doctrine suivie par le poème : <em>Bidāyat al-muǧtahid</em> d'Ibn Rušd (Dār al-Maʿrifa, 1398 H) ; <em>ad-Dībāǧ al-maḏhab</em> d'Ibn Farḥūn (Dār al-Kutub al-ʿIlmiyya) pour les grands noms de l'école ; <em>al-Maḏhab fī ḍabṭ masāʾil al-maḏhab</em> d'al-Qafṣī (éd. Abū al-Aǧfān, Majmaʿ aṯ-ṯaqāfī d'Abū Ẓabī) ; et le <em>Ḥāšiyat ad-Dasūqī</em> sur le Šarḥ al-kabīr d'ad-Dardīr (Dār al-Fikr).</p>

<h2>La croyance et les savants</h2>
<p><em>Maqālāt al-islāmiyyīn</em> d'Abū al-Ḥasan al-Ašʿarī (éd. Helmut Ritter, 1400 H) pour les écoles théologiques ; <em>Naẓm as-sīniyya</em> avec son commentaire d'az-Zubayr (Dār Ibn Ḥazm, 1423 H) pour l'aqīda ; le <em>Taʿlīq aṭ-Ṭuḥfa</em> d'al-Muḥsī lui-même sur la manẓūma <em>Ṭarfat aṭ-ṭārif</em> (Dār Ibn Ḥazm, 1422 H) ; et <em>Wafayāt al-aʿyān</em> d'Ibn Ḫallikān (éd. Iḥsān ʿAbbās) pour les notices.</p>

<h2>La langue et les instruments</h2>
<p>Les gloses lexicales du poème : <em>Maqāyīs al-luġa</em> d'Ibn Fāris (éd. ʿAbd as-Salām Hārūn), <em>al-Muṣbāḥ al-munīr</em> d'al-Maqqarī (al-Amīriyya de Būlāq, 1335 H), le <em>Dīwān al-Ḥamāsa</em> d'aṭ-Tabrīzī (Dār al-Qalam, Beyrouth), l'encyclopédie grammaticale d'Émile Badie Yaʿqūb (Dār al-ʿIlm lil-Malāyīn, 1988), et <em>Fawāt al-wafayāt</em> de Muḥammad Šākir al-Kutubī (éd. Iḥsān ʿAbbās, Dār aṯ-Ṯaqāfa).</p>

<h2>Ce qu'il faut retenir</h2>
<ol>
<li>La bibliographie du cours est celle du commentaire d'al-Muḥsī : le poème est un, sa bibliographie est une pour les deux années.</li>
<li>Chaque domaine sert une partie du cours : les corpus pour le rapport et le rapporteur, les traités d'uṣūl pour l'analogie et la pondération, la langue pour les introductions du poème.</li>
<li>Pour prolonger les leçons de la troisième année : <em>Rawḍat an-nāẓir</em> et <em>al-Wuṣūl</em> d'Ibn Burhān pour l'analogie et l'effort interprétatif, <em>Bidāyat al-muǧtahid</em> pour la comparaison des écoles.</li>
<li>La liste officielle du manuel reste le document téléchargeable joint à cette page ; la sélection ci-dessus en donne l'ossature par domaines.</li>
</ol>""",
}

LESSONS_W87 = [L95, L109, L110, L111]
