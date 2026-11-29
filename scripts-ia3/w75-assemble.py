#!/usr/bin/env python3
"""W75 : assemblage du champ arabe (html) des 26 leçons coraniques 226-251 de tafsir-tanawi-3
depuis les transcriptions VLM verbatim des pages du fascicule (offset PDF=imprimé=0).
Structure calquée sur le squelette des leçons de tafsir-tanawi-2 (h1 + dl + intro + h3 sections),
mais complétée : versets et شرح intégraux (tanawi-2 laisse le bloc الآيــات vide)."""
import json, re, glob, os

V = '/tmp/tanawi3/v2'
OUT = '/home/z/my-project/work/w75'
CLONE = '/home/z/my-project/push-work/minhaj'
os.makedirs(OUT, exist_ok=True)

# bornes PDF (=imprimées) des 26 leçons ; la 26e s'arrête à 201 (أنشطة = 252, W73)
BORNES = [(226, 10, 17), (227, 17, 23), (228, 23, 29), (229, 29, 37), (230, 37, 44),
          (231, 44, 50), (232, 50, 58), (233, 58, 65), (234, 65, 73), (235, 73, 79),
          (236, 79, 87), (237, 87, 96), (238, 96, 102), (239, 102, 110), (240, 110, 118),
          (241, 118, 125), (242, 125, 132), (243, 132, 142), (244, 142, 150), (245, 150, 157),
          (246, 157, 165), (247, 165, 171), (248, 171, 179), (249, 179, 188), (250, 188, 195),
          (251, 195, 201)]

AR_DIG = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')

def section_kind(h):
    h2 = h.strip()
    if 'سورة الكهف' in h2: return 'title'
    if 'أهداف' in h2: return 'aims'
    if 'تمهيد' in h2 or 'مهيد' in h2: return 'intro'
    if 'آي' in h2: return 'verses'      # الآيــات / ورد الآيات
    if 'شرح' in h2 or 'الفهم' in h2: return 'comm'
    if re.search(r'أول[اى]|ثاني[اى]|ثالث[اى]|رابع[اى]', h2): return 'sub'
    if 'تثبيت' in h2 or 'استخلاص' in h2 or 'أنشطة' in h2 or 'إتقان' in h2: return 'acts'
    if 'لغات' in h2 or 'معاني' in h2 or 'المفردات' in h2: return 'gloss'
    return 'h'

def paras_of(lines):
    """Groupe les lignes d'une section : items numérotés → liste ; sinon un bloc par section."""
    items, prose = [], []
    for ln in lines:
        s = ln.strip()
        if not s: continue
        if re.match(r'^[٠-٩\d]+\s*[-–‑ـ]', s) or s.startswith('•'):
            items.append(s)
        else:
            prose.append(s)
    return items, prose

def assemble(did_num, pages):
    chunks = []
    for p in pages:
        n = f'{p:03d}'
        t = open(f'{V}/vlm-p-{n}.txt', encoding='utf-8').read()
        chunks.append((p, t))

    secs = []          # (kind, header, lines)
    cur = ('p', '', [])
    for p, t in chunks:
        for ln in t.split('\n'):
            s = ln.strip()
            if not s: continue
            if s.startswith('## '):
                if cur[2] or cur[0] != 'p': secs.append(cur)
                cur = (section_kind(s[3:]), s[3:].strip(), [])
            else:
                # pied de page : numéro seul
                if re.fullmatch(r'[٠-٩\d]{1,3}', s): continue
                cur[2].append(s)
    if cur[2]: secs.append(cur)

    body, qa_notes = [], []
    for kind, head, lines in secs:
        items, prose = paras_of(lines)
        if kind == 'title' or not lines: continue
        if kind == 'aims' or kind == 'acts' or kind == 'gloss':
            if head: body.append(f'<h3>{head}</h3>')
            if items: body.append('<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>')
            if prose: body.append('<p>' + ' '.join(prose) + '</p>')
        elif kind == 'sub':
            body.append(f'<h4>{head}</h4>')
            if items: body.append('<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>')
            if prose: body.append('<p>' + ' '.join(prose) + '</p>')
        elif kind == 'verses':
            body.append(f'<h3>{head}</h3>')
            # une ligne par vers (۞) sinon un bloc
            for ln in lines:
                if '۞' in ln:
                    body.append('<p>' + ln.strip() + '</p>')
            if not any('۞' in ln for ln in lines):
                body.append('<p>' + ' '.join(x.strip() for x in lines) + '</p>')
        elif kind == 'comm' or kind == 'intro':
            if head: body.append(f'<h3>{head}</h3>')
            if prose: body.append('<p>' + ' '.join(prose) + '</p>')
            if items: body.append('<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>')
        else:
            body.append(f'<h3>{head}</h3>')
            if prose: body.append('<p>' + ' '.join(prose) + '</p>')
            if items: body.append('<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>')
    return '\n'.join(body) + '\n'

d = json.load(open(f'{CLONE}/content/books/tafsir-tanawi-3.json', encoding='utf-8'))
ok, ko = [], []
for did_num, a, b in BORNES:
    did = f'pdf-mut23h2u-{did_num}'
    x = [l for l in d['lessons'] if l['docId'] == did][0]
    titleAr = x['titleAr'].strip()
    m = re.search(r'(\d+)\s*-\s*(\d+)', titleAr)
    A, B_ = int(m.group(1)), int(m.group(2))
    lesson_no = did_num - 225
    body = assemble(did_num, range(a, b))
    intro = (f'<p>تفسير سورة الكهف، الآيات ({A} - {B_})، من كتاب التفسير من خلال المحرر الوجيز '
             f'في تفسير الكتاب العزيز لابن عطية، للسنة الثالثة من التعليم الثانوي العتيق '
             f'(الدرس {lesson_no}).</p>')
    html = (f'<h1>{titleAr}</h1>\n<dl>\n<dt></dt>\n<dd>\n\n</dd>\n</dl>\n'
            f'{intro}\n{body}')
    # QA
    errs = []
    if '[?' in html: errs.append(f'[?] présents ({html.count("[?")})')
    txt_no_tags = re.sub(r'<[^>]+>', '', html)
    lat = re.findall(r'[A-Za-z]{2,}', txt_no_tags)
    if lat: errs.append('latin: ' + ','.join(lat[:6]))
    for t_, o_, c_ in [('p', '<p>', '</p>'), ('h3', '<h3>', '</h3>'), ('h4', '<h4>', '</h4>'),
                       ('ul', '<ul>', '</ul>'), ('li', '<li>', '</li>')]:
        if html.count(o_) != html.count(c_): errs.append(f'<{t_}> non appariées')
    if len(html) < 1200: errs.append(f'trop court ({len(html)})')
    if 'EMPTY' in html or 'ERR ' in html: errs.append('EMPTY/ERR')
    # sections obligatoires : versets + commentaire
    if '<h3>' not in html: errs.append('aucune section h3')
    has_verses = any('الآي' in s for s in re.findall(r'<h3>(.*?)</h3>', html))
    has_comm = any(('شرح' in s or 'الفهم' in s or 'التفسير' in s or 'التفصيل' in s) for s in re.findall(r'<h[34]>(.*?)</h[34]>', html))
    if not has_verses: errs.append('section versets absente')
    if not has_comm: errs.append('section commentaire absente')
    # les versets du range doivent apparaître (chiffres arabes-indiques ou latins)
    # format de marqueur du fascicule : [NN] (crochets, numérotation du fascicule lui-même)
    if (str(A).translate(AR_DIG) not in html and f'({A})' not in html
            and f' {A} ' not in html and f'[{A}]' not in html):
        errs.append(f'verset {A} absent')
    if errs:
        ko.append(f'{did}: ' + ' ; '.join(errs))
    else:
        ok.append(did)
    open(f'{OUT}/{did}-ar.html', 'w', encoding='utf-8').write(html)
    print(did, len(html), 'car —', 'OK' if not errs else 'KO: ' + '; '.join(errs))
print(f'\nRESULTAT: {len(ok)} OK / {len(ko)} KO')
for k in ko: print('  ', k)
