#!/usr/bin/env python3
"""W85-poser : pose les leçons usul-fiqh-tanawi-3 leçons 95, 109, 110, 111 (annexes de clôture).
Mêmes portes QA que W82. Usage : --dry | --write"""
import json, re, sys, importlib.util

_dir = '/home/z/my-project/scripts'
spec = importlib.util.spec_from_file_location('w87_cont', f'{_dir}/w87-cont.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
ALL = m.LESSONS_W87

PATH = 'content/books/usul-fiqh-tanawi-3.json'
EXP = {
    'pdf-mut23h2q-95': '14_.', 'pdf-mut23h2q-109': '28_.',
    'pdf-mut23h2q-110': '299AB71.', 'pdf-mut23h2q-111': 'C5DD1.',
}
AR = re.compile(r'[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]')
NONLATIN = re.compile(r'[\u0370-\u08FF\u0900-\u097F\u0E00-\u0E7F\u10A0-\u10FF\u3000-\u9FFF\uAC00-\uD7AF]')
MARKERS = re.compile(r'TODO|XXX|\u3010|\u3011|____|undefined|NaN')
TAGS = re.compile(r'</?([a-zA-Z0-9]+)[^>]*>')

def check_tags(s):
    stack = []
    for mm in TAGS.finditer(s):
        t, name = mm.group(0), mm.group(1).lower()
        if name in ('br', 'img', 'hr'):
            continue
        if t.startswith('</'):
            if not stack or stack[-1] != name:
                return f'fermeture inattendue </{name}>'
            stack.pop()
        else:
            stack.append(name)
    return None if not stack else f'balises non fermées: {stack}'

def main(write):
    problems = []
    raw = open('/home/z/my-project/' + PATH, encoding='utf-8').read()
    data = json.loads(raw)
    if json.dumps(data, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else '') != raw:
        problems.append('round-trip JSON différent')
    for L in ALL:
        if L['docId'] not in EXP:
            problems.append(f"{L['docId']} hors carte"); continue
        hits = [l for l in data['lessons'] if l['docId'] == L['docId']]
        if len(hits) != 1:
            problems.append(f"{L['docId']}: {len(hits)} occurrences"); continue
        pdf = (hits[0].get('pdfUrl') or '').rsplit('/', 1)[-1]
        if not pdf.startswith(EXP[L['docId']]):
            problems.append(f"{L['docId']}: pdfUrl {pdf!r} ≠ {EXP[L['docId']]}")
        for field, txt in (('html', L['html']), ('htmlFr', L['htmlFr'])):
            if MARKERS.search(txt):
                problems.append(f"{L['docId']}/{field}: marqueur")
            err = check_tags(txt)
            if err:
                problems.append(f"{L['docId']}/{field}: {err}")
        if AR.search(L['htmlFr']):
            problems.append(f"{L['docId']}/htmlFr: arabe présent")
        mm = NONLATIN.search(L['htmlFr'])
        if mm:
            problems.append(f"{L['docId']}/htmlFr: non-latin {mm.group(0)!r} U+{ord(mm.group(0)):04X}")
        if not AR.search(L['html']):
            problems.append(f"{L['docId']}/html: aucun arabe")
        if len(L['htmlFr']) < 2300:
            problems.append(f"{L['docId']}/htmlFr trop court: {len(L['htmlFr'])}")
        # annexe sans bays (aucun blockquote) : le check pollution ne s'applique pas
        if '<blockquote>' in L['html']:
            for bq in re.findall(r'<p>([^<]*)</p>', L['html']):
                if 'التحليل والعرض' in bq or 'شرح نظم مرتقى' in bq or re.search(r'\(\d+\)', bq):
                    problems.append(f"{L['docId']}/html: pollution de bay: {bq[:60]!r}")
    if problems:
        print('QA FAIL:')
        for p in problems:
            print('  -', p)
        raise SystemExit(1)
    if not write:
        for L in ALL:
            print(f"{L['docId']}: html {len(L['html'])} | htmlFr {len(L['htmlFr'])}")
        print('QA PASS (dry) —', len(ALL), 'leçons ; JSON intact.')
        return
    for L in ALL:
        l = next(x for x in data['lessons'] if x['docId'] == L['docId'])
        l['html'] = L['html']
        l['htmlFr'] = L['htmlFr']
    out = json.dumps(data, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else '')
    open('/home/z/my-project/' + PATH, 'w', encoding='utf-8').write(out)
    print(f"ÉCRIT {PATH} — {len(ALL)} leçons posées (95, 109, 110, 111).")

if __name__ == '__main__':
    main(write=('--write' in sys.argv))
