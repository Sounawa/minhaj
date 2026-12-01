#!/usr/bin/env python3
"""W81-poser : pose les leçons W81 — usul-fiqh-tanawi-2 leçon 184 + usul-fiqh-tanawi-3 leçons 82-94/96-100.
Mêmes portes QA que W80 + contrôle scripts non-latins dans htmlFr (Cyrillique/CJK/Grec/Arabe).
Usage : --dry | --write"""
import json, re, sys, importlib.util

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

_dir = '/home/z/my-project/scripts'
A = load('w81_cont_a', f'{_dir}/w81-cont-a.py').LESSONS_W81A
B = load('w81_cont_b', f'{_dir}/w81-cont-b.py').LESSONS_W81B
C = load('w81_cont_c', f'{_dir}/w81-cont-c.py').LESSONS_W81C
D = load('w81_cont_d', f'{_dir}/w81-cont-d.py').LESSONS_W81D

BOOKS = {
    'usul-fiqh-tanawi-2': ('content/books/usul-fiqh-tanawi-2.json',
        {'pdf-mut23h2s-184': '15_'}),
    'usul-fiqh-tanawi-3': ('content/books/usul-fiqh-tanawi-3.json', {
        'pdf-mut23h2p-82': '153211', 'pdf-mut23h2p-83': '2B9361', 'pdf-mut23h2p-84': '3_',
        'pdf-mut23h2p-85': '4-82791', 'pdf-mut23h2p-86': '53C0C1', 'pdf-mut23h2q-87': '6-F1CF1',
        'pdf-mut23h2q-88': '7_', 'pdf-mut23h2q-89': '8-CB781', 'pdf-mut23h2q-90': '9AA4C1',
        'pdf-mut23h2q-91': '10_', 'pdf-mut23h2q-92': '11_', 'pdf-mut23h2q-93': '12BE871',
        'pdf-mut23h2q-94': '13A6FD1', 'pdf-mut23h2q-96': '15206A1', 'pdf-mut23h2q-97': '16_',
        'pdf-mut23h2q-98': '17D10E1', 'pdf-mut23h2q-99': '1879081', 'pdf-mut23h2q-100': '19_'}),
}

AR = re.compile(r'[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]')
NONLATIN = re.compile(r'[\u0370-\u08FF\u0900-\u097F\u0E00-\u0E7F\u10A0-\u10FF\u3000-\u9FFF\uAC00-\uD7AF]')
MARKERS = re.compile(r'TODO|XXX|\u3010|\u3011|____|undefined|NaN')
TAGS = re.compile(r'</?([a-zA-Z0-9]+)[^>]*>')

def check_tags(s):
    stack = []
    for m in TAGS.finditer(s):
        t, name = m.group(0), m.group(1).lower()
        if name in ('br', 'img', 'hr'):
            continue
        if t.startswith('</'):
            if not stack or stack[-1] != name:
                return f'fermeture inattendue </{name}> (pile: {stack[-3:]})'
            stack.pop()
        else:
            stack.append(name)
    return None if not stack else f'balises non fermées: {stack}'

def main(write):
    ALL = A + B + C + D
    problems = []
    payload = {}  # book -> (path, raw, data, [lessons])
    for book, (path, exp) in BOOKS.items():
        raw = open('/home/z/my-project/' + path, encoding='utf-8').read()
        data = json.loads(raw)
        rt = json.dumps(data, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else '')
        if rt != raw:
            problems.append(f'{book}: round-trip JSON différent du fichier source')
        payload[book] = (path, raw, data, exp)
    for L in ALL:
        book = 'usul-fiqh-tanawi-2' if L['docId'].startswith('pdf-mut23h2s') else 'usul-fiqh-tanawi-3'
        path, raw, data, exp = payload[book]
        hits = [l for l in data['lessons'] if l['docId'] == L['docId']]
        if len(hits) != 1:
            problems.append(f"{L['docId']}: {len(hits)} occurrences dans {book}"); continue
        pdf = (hits[0].get('pdfUrl') or '').rsplit('/', 1)[-1]
        if not pdf.startswith(exp[L['docId']]):
            problems.append(f"{L['docId']}: pdfUrl {pdf!r} ≠ attendu {exp[L['docId']]}")
        for field, txt in (('html', L['html']), ('htmlFr', L['htmlFr'])):
            if MARKERS.search(txt):
                problems.append(f"{L['docId']}/{field}: marqueur")
            err = check_tags(txt)
            if err:
                problems.append(f"{L['docId']}/{field}: {err}")
        if AR.search(L['htmlFr']):
            problems.append(f"{L['docId']}/htmlFr: arabe présent")
        m = NONLATIN.search(L['htmlFr'])
        if m:
            problems.append(f"{L['docId']}/htmlFr: caractère non-latin {m.group(0)!r} U+{ord(m.group(0)):04X}")
        if not AR.search(L['html']):
            problems.append(f"{L['docId']}/html: aucun arabe (intro seule attendue)")
        if len(L['htmlFr']) < 2500:
            problems.append(f"{L['docId']}/htmlFr trop court: {len(L['htmlFr'])}")
    if problems:
        print('QA FAIL:')
        for p in problems:
            print('  -', p)
        raise SystemExit(1)
    if not write:
        for L in ALL:
            print(f"{L['docId']}: html {len(L['html'])} | htmlFr {len(L['htmlFr'])}")
        print('QA PASS (dry) —', len(ALL), 'leçons ; JSON intacts.')
        return
    for book, (path, raw, data, exp) in payload.items():
        # pose simple : chaque docId vers son livre d'après le préfixe
        for L in ALL:
            b = 'usul-fiqh-tanawi-2' if L['docId'].startswith('pdf-mut23h2s') else 'usul-fiqh-tanawi-3'
            if b != book:
                continue
            l = next(x for x in data['lessons'] if x['docId'] == L['docId'])
            l['html'] = L['html']
            l['htmlFr'] = L['htmlFr']
        out = json.dumps(data, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else '')
        open('/home/z/my-project/' + path, 'w', encoding='utf-8').write(out)
        print(f"ÉCRIT {book} — posé.")
    print('OK —', len(ALL), 'leçons (pdfOnly conservés).')

if __name__ == '__main__':
    main(write=('--write' in sys.argv))
