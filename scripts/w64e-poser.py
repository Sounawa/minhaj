"""W64e : pose de fiqh-2es/pdf-28 (leçon 28 الإرضاع والحضانة والنفقة, pp.218-224) — DERNIÈRE leçon."""
import json, re

CLONE = '/home/z/my-project/push-work/minhaj'
L28 = '/home/z/my-project/work/f2-l28'

html_fr = open(f'{L28}/part1.html', encoding='utf-8').read()
html_ar = open(f'{L28}/ar.html', encoding='utf-8').read()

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
assert 'pdf-28' not in ids, 'slot pdf-28 déjà présent !'
assert ids[-4:] == ['pdf-26', 'pdf-27', '12164', '12431'], f'ordre inattendu: {ids[-5:]}'

leçon = {
    'docId': 'pdf-28',
    'titleAr': 'الإرضاع والحضانة والنفقة',
    'titleFr': 'L’allaitement, la garde et la pension alimentaire',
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
print('json :', len(ids2), 'entrées | queue:', ids2[-9:])
assert ids2[idx] == 'pdf-28' and ids2[idx + 1] == '12164'

for chemin in (f'{CLONE}/scripts-translate/savant-registry.json',
               f'{CLONE}/savant-registry.json'):
    with open(chemin, encoding='utf-8') as f:
        reg = json.load(f)
    if 'pdf-28' not in reg['hand']:
        reg['hand'].append('pdf-28')
        with open(chemin, 'w', encoding='utf-8') as f:
            json.dump(reg, f, ensure_ascii=False, indent=1)
            f.write('\n')
    print(chemin.split('minhaj/')[1], ':', 'présent' if 'pdf-28' in reg['hand'] else '+ajouté')

CHEMIN_IA3 = f'{CLONE}/scripts-ia3/savant-registry-ia3.json'
with open(CHEMIN_IA3, encoding='utf-8') as f:
    ia3 = json.load(f)
if 'fiqh-2es/pdf-28' not in ia3['hand']:
    ia3['hand'].append('fiqh-2es/pdf-28')
with open(CHEMIN_IA3, 'w', encoding='utf-8') as f:
    json.dump(ia3, f, ensure_ascii=False, indent=1)
    f.write('\n')
print('IA-3 :', len(ia3['hand']), 'entrées')

ENTRÉE = """
- W64e — pdf-28 « الإرضاع والحضانة والنفقة » (pp.218-224) CRÉÉE — DERNIÈRE leçon du manuel (28/28) : source restaurée après recyclage sandbox : work/fiqh2.pdf disparu → identifié = fiqh-2-iadadi_text.pdf (content/textbooks-src, 228 p, offset 1:1 vérifié p.206/212/218) ; texte extrait par couche pdftotext (work/tl-p218..224.txt, plus propre que tesseract) ; متن الرسالة : المرأة ترضع ولدها في العصمة إلا أن تكون شاذة + لا ترضع إن أنت أحد آخر لرضاعها + للمطلقة رضاع ولدها على أبيه وأن تأخذ أخرى إن شاءت + الحضانة لأم ولد بعد الطلاق حتى الفطام ونكاح الأنثى ودخول بها + تنقضي بالحدث والموت + تحول للجدة ثم للخالة فذوي الرحم فولي الولد (tail réserve) + لا مال لهم على الذكور حتى يختلموا ولا سمانة + على الأناث حتى ينكحن + لا نفقة لمن سوى هؤلاء وإن اتسع فعليه خدم روحته + كفن الزوجة ابن القاسم/سحنون (réserves OCR) ; glosses العصمة/اتسع ; أجرة الرضاع ; حكم الحضانة فرض (القصص/آل عمران/البقرة — réserves) ; ترتيب المستحقين (الأم→الجدة لأمها→الخالة→الجد→...) ; مدة الحضانة ; النفقة : الزوجة/الوالدان/الأولاد (البقرة 233 + الإسراء — réserves) ; الاستثمار مختصر خليل ص421 (شروط نفقة الزوجة — réserve) ; PAS d'إعداد القبلي (dernière leçon, suit فهرس المراجع p.231) ; slot AVANT 12164 ; registres fait foi vérifiés ; IA-3 → fiqh-2es/pdf-28 (42).
"""
with open(f'{CLONE}/worklog-ia3.md', 'a', encoding='utf-8') as f:
    f.write(ENTRÉE)
print('worklog-ia3 : entrée W64e')
print('POSE OK — fiqh-2es 28/28')
