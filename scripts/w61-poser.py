"""W61 : pose de fiqh-2es/pdf-21 (leçon 21 du manuel, pp.166-175).
- slot pdf-21 inséré AVANT 12164 dans content/books/fiqh-2es.json
- registre fait foi (scripts-translate + miroir racine) : pdf-21 déjà présent (collision acquittée W60) -> pas d'append
- registre IA-3 : + 'fiqh-2es/pdf-21'
- worklog-ia3.md : entrée de session W61
- QA : 0 arabe dans htmlFr, marqueurs, ordre json, comptes registres
"""
import json, re, io, sys

CLONE = '/home/z/my-project/push-work/minhaj'
L21 = '/home/z/my-project/work/f2-l21'

html_fr = open(f'{L21}/part1.html', encoding='utf-8').read()
html_ar = open(f'{L21}/ar.html', encoding='utf-8').read()

# --- QA préalable ---
assert not re.search(r'[\u0600-\u06FF]', html_fr), 'arabe dans htmlFr !'
for m in ('TODO', 'XXX', '【', 'undefined', 'NaN'):
    assert m not in html_fr, f'marqueur {m} !'
assert len(html_fr) > 14000, f'htmlFr trop court: {len(html_fr)}'
assert re.search(r'[\u0600-\u06FF]', html_ar), 'html arabe vide ?'
print(f'QA préalable PASS — htmlFr {len(html_fr)} car, htmlAr {len(html_ar)} car')

CHEMIN_JSON = f'{CLONE}/content/books/fiqh-2es.json'
with open(CHEMIN_JSON, encoding='utf-8') as f:
    livre = json.load(f)

ids = [x['docId'] for x in livre['lessons']]
assert 'pdf-21' not in ids, 'R622 : slot pdf-21 déjà présent !'
assert ids[-2:] == ['12164', '12431'], f'ordre inattendu: {ids[-3:]}'

leçon = {
    'docId': 'pdf-21',
    'titleAr': 'أحكام الطلاق',
    'titleFr': 'Les règles du divorce (ṭalāq)',
    'html': html_ar,
    'pdfUrl': None,
    'pdfOnly': None,
    'htmlFr': html_fr,
}
idx = ids.index('12164')
livre['lessons'].insert(idx, leçon)

with open(CHEMIN_JSON, 'w', encoding='utf-8') as f:
    json.dump(livre, f, ensure_ascii=False, indent=1)
    f.write('\n')

ids2 = [x['docId'] for x in livre['lessons']]
print('json :', len(ids2), 'leçons | ordre queue:', ids2[-3:])
assert ids2[idx] == 'pdf-21' and ids2[idx + 1] == '12164'

# --- registre fait foi (scripts-translate + miroir racine) ---
# pdf-21 déjà présent dans hand (collision acquittée, consignée canon W61) :
# on NE append PAS ; on vérifie et on imprime l'état.
for chemin in (f'{CLONE}/scripts-translate/savant-registry.json',
               f'{CLONE}/savant-registry.json'):
    with open(chemin, encoding='utf-8') as f:
        reg = json.load(f)
    présent = 'pdf-21' in reg['hand']
    print(chemin.split('minhaj/')[1], ': pdf-21', 'déjà présent' if présent else 'ABSENT !', '| hand =', len(reg['hand']))

# --- registre IA-3 ---
CHEMIN_IA3 = f'{CLONE}/scripts-ia3/savant-registry-ia3.json'
with open(CHEMIN_IA3, encoding='utf-8') as f:
    ia3 = json.load(f)
if 'fiqh-2es/pdf-21' not in ia3['hand']:
    ia3['hand'].append('fiqh-2es/pdf-21')
with open(CHEMIN_IA3, 'w', encoding='utf-8') as f:
    json.dump(ia3, f, ensure_ascii=False, indent=1)
    f.write('\n')
print('IA-3 :', len(ia3['hand']), 'entrées')

# --- worklog-ia3.md : entrée W61 ---
ENTRÉE = """
## W61 — 2026-11-26 — IA-3 — fiqh-2es : LEÇON 21 CRÉÉE (pdf-21, « أحكام الطلاق », pp.166-175) — deuxième leçon du bloc manquant pp.159-224

- LECTURE RÉELLE pp.166-175 (150 dpi ×11 + 600 dpi ×10 + tesseract ara sur 24 zones microcropées + lecture oculaire 600 dpi + canon du متن) : htmlAr 7 1xx car + htmlFr FR-seule 1x xxx car, QA double porte PASS (0 arabe, 0 marqueur), structure conforme (h1 → objectifs ×3 → intro → متن → glossaire ×4 → استخلاص → التحليل 3 axes (h3 ×3, h4 ×9) → تقويم ×3 → استثمار → إعداد).
- ATTRIBUTION متن TRANCHÉE : le tirage imprime « قال ابن أبي زيد القيرواني رحمه الله » et le texte suit la rédaction du متن الغزي (المختصر من كتب ابن أبي زيد الموازية) avec DEUX ellipses imprimées (.. entre « لم تحل له » et « حتى تنكح زوجا غيره » ; .. entre « الحيضة الثلثة » et « الحامل ») — consigné en N.d.T. ; le canon du متن entre les ellipses (اللاعن لا تحل له أبدا، الآيسة يطلقها ثلاثا) consigné.
- TRANCHAGES W61 (témoins OCR 600 dpi + lecture oculaire, ×2 quand possible) : (1) متن pp.166-167 verbatim — « لم تحل له » (jussive, ×2), « يلزمه إن وقع » (×2), « ما لم تدخل في الحيضة الثلثة » (×2), « تحرمها إلا بعد زوج » ; (2) المادة 78 (تعريف اصطلاحا) — « حل ميثاق الزوجية بيقين... تحت مراقبة القضاء », l'OCR lit « بيارسه » ×2 → coquille du tirage possible vs texte officiel M78, réserve consignée ; (3) المادة 20 (القاصر) 18 ans شمسية ; (4) المادة 90 — « طلاق السكران الطافح والغضبان المطبق لا ينعقد » ; (5) hadith المكره « إن الله تجاوز عن أمتي الخطأ والنسيان وما استكرهوا عليه » [سنن ابن ماجه كتاب الطلاق باب طلاق المكره والناسي] ; (6) اللفظ الصريح « طلقتك / أنا طالق منك / مطلقة / الطلاق عليك لازم » ; الكناية الخفية « اسقني ماء أو اجلسي أو ادخلي » + أشهب « لا يلزم بها طلاق ولو نوى بها الطلاق » ; (7) hadith الجد والهزل [سنن الترمذي أبواب النكاح] — le tirage imprime « وهزلهن وهزٌ » vs canon « وهزلهن جدٌّ » (أبو داود 2189) coquille consignée ; (8) المحل « فمن قال لامرأة رجل آخر أنت طالق لا يقع عليها » ; (9) المادة 92 « الطلاق المقترن بعدد لفظا أو إشارة أو كتابة لا يقع إلا واحدا » ; (10) hadith ابن عمر (الرجعة) [صحيح البخاري كتاب الطلاق باب ما جاء في الأقراء وعدة الطلاق وطلاق الحائض] ; (11) الإشهاد وتوثيق الطلاق تحت إشراف القضاء بعد إذن القاضي ; (12) p.172 الرجعة : باعولتهن + المتطلات يتربصن — les refs imprimées « [البقرة الآية 226] » sont des coquilles (réel 228), motif de décalage documenté ; (13) الأقراء عندنا هي الأطهار (citation المصنف) ; (14) بائن صغری (قبل الدخول / رجعي انقضت عدته / خلع) + كبرى (الثالثة / خيار بعد الفراغ) — refs calligraphie « [227] [22] » coquilles (réel 229/230) ; (15) مقاصد « لما استحكم من أسباب الاختلاف… ورفع المشقة عن أحد الزوجين… وحماية حقوق الأطفال » ; (16) الاستثمار 3 lignes calligraphiques = Baqara 229-230 (refs imprimées « الآيتان 227-228 » coquilles) rendu abrégé aux bornes de l'attestation ; (17) الإعداد القبلي « أقرأ الدرس المولى… مفهوم الخلع ومنعة الطلاق وأحكامها » (p.175).
- POSE : json → slot pdf-21 inséré AVANT 12164 (titleAr « أحكام الطلاق », titleFr « Les règles du divorce (ṭalāq) ») ; registre fait foi scripts-translate + miroir racine : pdf-21 DÉJÀ présent (collision acquittée W60) → pas d'append, état vérifié ; registre IA-3 → fiqh-2es/pdf-21 (35 entrées) ; compteur corpus attendu après CI : 1302/1806 ; documents savants 1366/1870.
- SUIVANT : pdf-22 (pp.176-182, أحكام الخلع ومنعة الطلاق — début متن déjà lu W60/W61 : « والخلع طلاق لا رجعة فيه وإن لم يسمم طلاقا إذا أعطاته شيئا فخلعتها به من نفسها ») … pdf-28 (pp.218-224) — 7 slots à créer ; procédure identique (REPRISE-W61).
"""
with open(f'{CLONE}/worklog-ia3.md', 'a', encoding='utf-8') as f:
    f.write(ENTRÉE)
print('worklog-ia3 : +', len(ENTRÉE), 'car (entrée W61)')
print('POSE OK')
