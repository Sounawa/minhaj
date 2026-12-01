#!/usr/bin/env python3
"""W76 : assemblage du champ arabe (html) des leçons pdf-1..19 de fiqh-2es
depuis les transcriptions VLM verbatim des pages du manuel fiqh-2-iadadi_text.pdf.
Gabarit = celui des leçons fiqh-2es déjà posées par W64 (pdf-20..28) :
<div> + h2 sections (نص الدرس: متن الرسالة / الفهم (الشرح) / … / الإعداد القبلي), sans h1 ni أهداف."""
import json, re, os

V = '/tmp/tanawi3-fq/v2'
OUT = '/home/z/my-project/work/w76'
CLONE = '/home/z/my-project/push-work/minhaj'
os.makedirs(OUT, exist_ok=True)

# bornes PDF EXACTES : débuts marqués « الدرس N » dans le scan (vérifiés p.118/127/135/145/153)
PAGES = {1: [6, 7] + list(range(10, 19)),  # 8-9 = كفايات/توزيع (admin)
         4: list(range(34, 42)),          # le متن الخلطة p.42-43 va à pdf-5 (htmlFr pdf-4 sans khaliṭān)
         5: [42, 43] + list(range(44, 50))}
BORNES = [(1, 6, 19), (2, 20, 27), (3, 27, 34), (4, 34, 44), (5, 44, 50),
          (6, 50, 57), (7, 57, 62), (8, 62, 73), (9, 73, 81), (10, 81, 89),
          (11, 89, 96), (12, 96, 103), (13, 103, 111), (14, 111, 118),
          (15, 118, 127), (16, 127, 135), (17, 135, 145), (18, 145, 153),
          (19, 153, 171)]

# titres de section réels du gabarit fiqh (incl. garbles VLM observés)
TITRES_OK = ('أهداف', 'تمهيد', 'متن', 'نص الدرس', 'الفهم', 'الشرح', 'التقويم', 'الاستثمار',
             'الإعداد', 'المُقْتَلِي', 'النشاط', 'الاشتغال', 'لغة', 'أصطلاحا', 'المسائل',
             'المسألة', 'التحليل', 'التعليل', 'الفصل', 'أحكام', 'الخصائص', 'المقاصد',
             'الاستثناء', 'النائبة', 'النقب', 'خلاصة', 'النتيجة', 'ملخص', 'التثبيت', 'التدريب')

def est_titre(h):
    """'## X' est un vrai titre si X (avant ':' éventuel) correspond au gabarit fiqh."""
    s = h.strip().rstrip(':').strip()
    if not s: return False
    head = s.split(':')[0].strip()
    return any(t in head for t in TITRES_OK) or (':' not in s and len(s.split()) <= 6)

def section_kind(h):
    h2 = h.strip().rstrip(' ،,:؛.').strip()
    if 'متن' in h2 or 'نص الدرس' in h2 or h2.strip() in ('النص','نص'): return 'matn'
    if 'شرح' in h2 or 'الفهم' in h2: return 'comm'
    if re.search(r'أول[اى]|ثاني[اى]|ثالث[اى]|رابع[اى]|أخص|مسألة|مسائل|أحكام|التحليل|الفصل', h2): return 'sub'
    if 'تقويم' in h2 or 'تمرين' in h2 or 'نشاط' in h2 or 'استثمار' in h2 or 'إتقان' in h2 or 'استخلاص' in h2: return 'acts'
    if 'لغة' in h2 or 'معاني' in h2 or 'المفردات' in h2 or 'المعجم' in h2: return 'gloss'
    if 'إعداد' in h2: return 'next'
    if 'أهداف' in h2: return 'aims'
    if 'آي' in h2: return 'verses'
    return 'h'

def paras_of(lines):
    items, prose = [], []
    for ln in lines:
        s = ln.strip()
        if not s: continue
        if re.match(r'^[٠-٩\d]+\s*[-–‑ـ.)]', s) or s.startswith('•'):
            items.append(s)
        else:
            prose.append(s)
    return items, prose

def assemble(pages):
    secs = []
    cur = ('p', '', [])
    for p in pages:
        n = f'{p:03d}'
        try:
            t = open(f'{V}/vlm-p-{n}.txt', encoding='utf-8').read()
        except FileNotFoundError:
            continue
        for ln in t.split('\n'):
            s = ln.strip()
            if not s: continue
            if s.startswith('## '):
                c = s[3:].strip()
                # item numéroté marqué '## ' par le VLM → item de la section courante
                if re.match(r'^[٠-٩\d]+\s*[-–‑ـ.)]', c):
                    cur[2].append(c); continue
                # glosse de vers 'mot: explication' → prose de la section courante
                if ':' in c and not est_titre(c):
                    cur[2].append(c); continue
                if cur[2] or cur[0] != 'p': secs.append(cur)
                cur = (section_kind(c), c.strip(), [])
            else:
                if re.fullmatch(r'[٠-٩\d]{1,3}', s): continue
                cur[2].append(s)
    if cur[2]: secs.append(cur)

    body = []
    for kind, head, lines in secs:
        items, prose = paras_of(lines)
        if kind in ('title',) or not lines: continue
        if kind == 'aims':          # gabarit W64 : les objectifs ne sont pas posés
            continue
        if kind == 'matn':
            body.append('<h2>نص الدرس: متن الرسالة</h2>')
            if prose: body.append('<p>' + ' '.join(prose) + '</p>')
            if items: body.append('<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>')
        elif kind == 'next':
            body.append('<h2>الإعداد القبلي</h2>')
            if prose: body.append('<p>' + ' '.join(prose) + '</p>')
            if items: body.append('<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>')
        elif kind == 'gloss':
            body.append(f'<h2>{head}</h2>')
            if items: body.append('<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>')
            if prose: body.append('<p>' + ' '.join(prose) + '</p>')
        elif kind == 'sub':
            body.append(f'<h2>{head}</h2>')
            if prose: body.append('<p>' + ' '.join(prose) + '</p>')
            if items: body.append('<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>')
        elif kind in ('comm', 'intro'):
            body.append(f'<h2>{head}</h2>')
            if prose: body.append('<p>' + ' '.join(prose) + '</p>')
            if items: body.append('<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>')
        elif kind == 'acts':
            body.append(f'<h2>{head}</h2>')
            if prose: body.append('<p>' + ' '.join(prose) + '</p>')
            if items: body.append('<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>')
        elif kind == 'verses':
            body.append(f'<h2>{head}</h2>')
            if prose: body.append('<p>' + ' '.join(prose) + '</p>')
        else:
            if head: body.append(f'<h2>{head}</h2>')
            if prose: body.append('<p>' + ' '.join(prose) + '</p>')
            if items: body.append('<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>')
    return '<div>\n' + '\n'.join(body) + '\n</div>\n'

d = json.load(open(f'{CLONE}/content/books/fiqh-2es.json', encoding='utf-8'))
ok, ko = [], []
for did_num, a, b in BORNES:
    did = f'pdf-{did_num}'
    x = [l for l in d['lessons'] if l['docId'] == did][0]
    pages = PAGES.get(did_num, list(range(a, b)))
    body = assemble(pages)
    html = body
    errs = []
    if '[?' in html: errs.append(f'[?] présents ({html.count("[?")})')
    txt_no_tags = re.sub(r'<[^>]+>', '', html)
    lat = re.findall(r'[A-Za-z]{2,}', txt_no_tags)
    if lat: errs.append('latin: ' + ','.join(lat[:6]))
    for t_, o_, c_ in [('p', '<p>', '</p>'), ('h2', '<h2>', '</h2>'),
                       ('ul', '<ul>', '</ul>'), ('li', '<li>', '</li>'), ('div', '<div>', '</div>')]:
        if html.count(o_) != html.count(c_): errs.append(f'<{t_}> non appariées')
    if len(html) < 1000: errs.append(f'trop court ({len(html)})')
    if 'EMPTY' in html or 'ERR ' in html or 'ERREUR' in html: errs.append('EMPTY/ERR')
    h2s = re.findall(r'<h2>(.*?)</h2>', html)
    if not any('متن' in s for s in h2s): errs.append('section متن absente')
    if not any(('شرح' in s or 'الفهم' in s) for s in h2s): errs.append('section شرح absente')
    if errs:
        ko.append(f'{did}: ' + ' ; '.join(errs))
    else:
        ok.append(did)
    open(f'{OUT}/{did}-ar.html', 'w', encoding='utf-8').write(html)
    print(did, len(html), 'car —', 'OK' if not errs else 'KO: ' + '; '.join(errs))
print(f'\nRESULTAT: {len(ok)} OK / {len(ko)} KO')
for k in ko: print('  ', k)
