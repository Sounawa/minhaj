"""W63 : pose de fiqh-2es/pdf-23 (leçon 23 du manuel, pp.183-189).
- slot pdf-23 inséré AVANT 12164 (après pdf-22)
- registre fait foi : état vérifié (append si absent)
- registre IA-3 : + 'fiqh-2es/pdf-23'
- worklog-ia3.md : entrée de session W63
- QA : 0 arabe dans htmlFr, marqueurs, ordre json
"""
import json, re

CLONE = '/home/z/my-project/push-work/minhaj'
L23 = '/home/z/my-project/work/f2-l23'

html_fr = open(f'{L23}/part1.html', encoding='utf-8').read()
html_ar = open(f'{L23}/ar.html', encoding='utf-8').read()

assert not re.search(r'[\u0600-\u06FF]', html_fr), 'arabe dans htmlFr !'
for m in ('TODO', 'XXX', '【', 'undefined', 'NaN'):
    assert m not in html_fr, f'marqueur {m} !'
assert len(html_fr) > 12000, f'htmlFr trop court: {len(html_fr)}'
assert re.search(r'[\u0600-\u06FF]', html_ar)
print(f'QA préalable PASS — htmlFr {len(html_fr)} car, htmlAr {len(html_ar)} car')

CHEMIN_JSON = f'{CLONE}/content/books/fiqh-2es.json'
with open(CHEMIN_JSON, encoding='utf-8') as f:
    livre = json.load(f)

ids = [x['docId'] for x in livre['lessons']]
assert 'pdf-23' not in ids, 'R623 : slot pdf-23 déjà présent !'
assert ids[-4:] == ['pdf-21', 'pdf-22', '12164', '12431'], f'ordre inattendu: {ids[-5:]}'

leçon = {
    'docId': 'pdf-23',
    'titleAr': 'العيوب والتمليك والتخيير فيه',
    'titleFr': 'Les défauts (ʿuyūb), le tamlīk et le takhyīr',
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
print('json :', len(ids2), 'leçons | ordre queue:', ids2[-5:])
assert ids2[idx] == 'pdf-23' and ids2[idx + 1] == '12164'

for chemin in (f'{CLONE}/scripts-translate/savant-registry.json',
               f'{CLONE}/savant-registry.json'):
    with open(chemin, encoding='utf-8') as f:
        reg = json.load(f)
    avant = len(reg['hand'])
    if 'pdf-23' not in reg['hand']:
        reg['hand'].append('pdf-23')
        with open(chemin, 'w', encoding='utf-8') as f:
            json.dump(reg, f, ensure_ascii=False, indent=1)
            f.write('\n')
    print(chemin.split('minhaj/')[1], ': pdf-23', 'déjà présent' if 'pdf-23' in reg['hand'] else '+ajouté', '| hand =', avant, '->', len(reg['hand']))

CHEMIN_IA3 = f'{CLONE}/scripts-ia3/savant-registry-ia3.json'
with open(CHEMIN_IA3, encoding='utf-8') as f:
    ia3 = json.load(f)
if 'fiqh-2es/pdf-23' not in ia3['hand']:
    ia3['hand'].append('fiqh-2es/pdf-23')
with open(CHEMIN_IA3, 'w', encoding='utf-8') as f:
    json.dump(ia3, f, ensure_ascii=False, indent=1)
    f.write('\n')
print('IA-3 :', len(ia3['hand']), 'entrées')

ENTRÉE = """
## W63 — 2026-11-27 — IA-3 — fiqh-2es : LEÇON 23 CRÉÉE (pdf-23, « العيوب والتمليك والتخيير فيه », pp.183-189) — quatrième leçon du bloc pp.159-224

- ÉTAT AU DÉBUT : origin/main = 534b3bd0 (CI après R784 hadith-tanawi-3 + compteurs dynamiques) — pseudo-rollback diagnostiqué puis écarté (hash court identique) ; clone re-fait (blobless sparse, content/books + scripts-translate + scripts-ia3 + worklog fetchés).
- LECTURE RÉELLE pp.183-189 (150 dpi ×7 pages + 600 dpi + ~30 microcrops via scripts/w63-micro.py, TESSDATA sur work/tessdata persistant) : htmlAr ~6 1xx car + htmlFr ~16 0xx car, QA double porte PASS (0 arabe, 0 marqueur), structure conforme (h1 → objectifs ×4 → تمهيد → متن → glosses ×4 → استخلاص ×2 → التحليل 3 axes → مقاصد → تقويم ×2 → استثمار (Mudawwana M89) → إعداد → pdf-24).
- TRANCHAGES W63 (shamela 11373/116+117 téléchargées par curl = témoin texte intégral + OCR 600 dpi) : (1) متن = الرسالة باب في النكاح والطلاق : « الجذام والبرص وداء الفرج » (ordre confirmé), « ورجع به على أبيها » EXACT (variante عليها écartée), « رُبْعُ دِينَارٍ » (150dpi ردع écarté), « والمفقود يضرب له أجل أربع سنين من يوم ترفع ذلك » (canon ترفع ; OCR ترك écarté), « تعتد كعدة الميت » (150dpi تفتت كعدة البيت écarté), « يناكح المملكة خاصة فيما فوق الواحدة » ✓, « ثم لا تُكرَهُ له فيها » (canon sens ; témoins impriment نكرة harakat perdues — réserve) ; (2) term التخيير confirmé par objectifs OCR (150dpi « التحخير » = misread) ; titleAr tranché par أهداف : « العيوب والتمليك والتخيير فيه » (bandeau calligraphique non OCR-able — réserve) ; (3) glosses ×4 : المعتَّرِض / المفقود (150dpi المعقوص écarté) / المُلَكَة / المُخَيَّرَة (« اختاريني أو اختاري نفسك » OCR ×2 — réserve) ; (4) Mudawwana : M107 « العيوب المانعة من المعاشرة الزوجية » ✓ officiel, M108 (شرطان, badge seul), M89 ✓ verbatim « المتفق عليه بين الزوجين » + تمارس ; (5) hadiths : عمر « أيما رجل تزوج امرأة وبها جنون أو جذام أو برص فمسها فلها الصداق كاملا » [الموطأ كتاب النكاح باب ما جاء في الصداق والعيوب] ; عائشة تخيير أزواج النبي [صحيح مسلم كتاب الطلاق باب: بيان أن تخيير امرأته لا يكون طلاقا إلا بالنِّيَّة] + الأحزاب 28-29 (badge garblé tranché) ; عمر « قضى في المعتَّرِض أن يؤجل سنة » ; (6) règles tranchées : صلاحيته تنتهي بانتهاء المجلس (réserve OCR), « ففي الواحدة لا مناكرة له عليها وما زاد على الواحدة فله أن يناكحها », المخيَّرة العدد/النفس, « فهي جانية » + « مكنته من نفسها » (réserve OCR مُكَنَّتَة), « كابن عمها أو الحاكم », « أقل الصداق الشرعي وهو ربع دينار » ; (7) مقاصد verbatim (« على البيان والرضا » — réserve) ; (8) إعداد « الإيلاء والظهار واللعان » → pdf-24 pp.190-198.
- POSE : json → slot pdf-23 inséré AVANT 12164 ; registre fait foi vérifié (append si absent) ; registre IA-3 → fiqh-2es/pdf-23 (37 entrées) ; compteur corpus attendu après CI : 1304/1808 ; documents savants 1368/1872.
- SUIVANT : pdf-24 (pp.190-198 الإيلاء والظهار واللعان) … pdf-28 (pp.218-224) — 5 slots à créer ; procédure identique (REPRISE-W62 + canon-pdf23-W63).
"""
with open(f'{CLONE}/worklog-ia3.md', 'a', encoding='utf-8') as f:
    f.write(ENTRÉE)
print('worklog-ia3 : +', len(ENTRÉE), 'car (entrée W63)')
print('POSE OK')
