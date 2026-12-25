#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R887-A — fusion des 31 entrées de la vague 27 (hadith-tanawi-2 : intro muqaddima + 30 leçons)
# + validation complète : ancres (moteur du builder), vocab pair_ok_v2, typographie,
# conventions de glose (1ʳᵉ occurrence par champ), auteur/avertissement.
import json, re, sys, unicodedata, warnings
from pathlib import Path
from collections import Counter
warnings.filterwarnings('ignore')
REPO = Path('/home/z/my-project/minhaj-repo')
sys.path.insert(0, str(REPO / 'scripts'))
import importlib.util
_spec = importlib.util.spec_from_file_location('bs', REPO / 'scripts' / 'build-site.py')
bs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bs)
sys.path.insert(0, '/home/z/my-project/scripts')
from r874libv2 import pair_ok_v2

SLUG = 'hadith-tanawi-2'
OUT = Path(REPO / 'scripts' / 'r888-entries.json')
PARTS = ('a', 'b', 'c', 'd', 'e', 'f', 'g')


def nfc(o):
    s = unicodedata.normalize('NFC', json.dumps(o, ensure_ascii=False))
    s = s.replace(chr(0x622), chr(0x627) + chr(0x653))
    return json.loads(s)


ENT = {}
for part in PARTS:
    p = Path('/home/z/my-project/work/r888') / f'ent-{part}.json'
    d = nfc(json.loads(p.read_text('utf-8')))
    for k, v in d.items():
        assert k not in ENT, f'doublon docId {k}'
        ENT[k] = v
print('entrées fusionnées :', len(ENT), sorted(ENT.keys()))

# auteur/avertissement : repris du fichier commentaires déjà en ligne (tafsir-3es, littéral exact)
src = json.loads((REPO / 'content' / 'commentaires' / 'tafsir-3es.json').read_text('utf-8'))
_first = next(iter(src['commentaires'].values()))
AUTH = _first['auteur'].replace('R883', 'R888').replace('24/12/2026', '25/12/2026')
WARN = _first['avertissement']
for e in ENT.values():
    e['auteur'] = AUTH
    e['avertissement'] = WARN
print('AUTH:', AUTH)
print('WARN:', WARN[:60] + '…')

AR = re.compile(r'[\u0600-\u06FF]')
AR_LETTER = re.compile(r'[\u0621-\u064A]')
TR = re.compile('[āīūṭḍṣšḥẓʾʿṯḏḫǧĀĪŪṬḌṢḤẒ]')

bd = json.loads((REPO / 'content' / 'books' / f'{SLUG}.json').read_text('utf-8'))
les = {str(l['docId']): l for l in bd.get('lessons', [])}
intro = bd.get('intro') or {}
if intro.get('docId'):
    les[str(intro['docId'])] = {'docId': str(intro['docId']), 'htmlFr': intro.get('htmlFr') or '',
                                'titleFr': intro.get('titleFr') or 'Introduction'}
assert set(les) == set(ENT), (set(les) ^ set(ENT))


def fields(e):
    yield 'resume', e.get('resume') or ''
    for i, n in enumerate(e.get('notes') or []):
        yield f'notes[{i}]', str(n.get('note') or '')
    for i, s in enumerate(e.get('points') or []):
        yield f'points[{i}]', str(s)


errs = Counter()
details = []
for doc, e in sorted(ENT.items()):
    lesson = les[doc]
    h = lesson.get('htmlFr') or ''
    if not e.get('resume') or not e.get('notes') or not e.get('points'):
        errs['champ_manquant'] += 1
    n_notes = len(e.get('notes') or [])
    if not (3 <= n_notes <= 5):
        errs['notes_nombre'] += 1
        details.append((doc, 'NNOTES', str(n_notes)))
    if not (3 <= len(e.get('points') or []) <= 6):
        errs['points_nombre'] += 1
        details.append((doc, 'NPOINTS', str(len(e.get('points') or []))))
    for i, n in enumerate(e.get('notes') or []):
        w = len(str(n.get('note') or '').split())
        if not (35 <= w <= 90):
            errs['note_longueur'] += 1
            details.append((doc, 'NLONG', f'notes[{i}] {w} mots'))
    w_r = len(str(e.get('resume') or '').split())
    if not (25 <= w_r <= 75):
        errs['resume_longueur'] += 1
        details.append((doc, 'RLONG', f'{w_r} mots'))
    # ancres — moteur du builder
    _, restantes = bs.ancrer_notes(h, e)
    if restantes:
        errs['sans_ancre'] += len(restantes)
        for n in restantes:
            details.append((doc, 'ANCRE', str(n.get('cible'))[:90]))
    # typographie
    for fname, txt in fields(e):
        if '—' in txt:
            errs['tiret'] += 1; details.append((doc, 'TIRET', fname))
        if "'" in txt:
            errs['apostrophe_droite'] += 1; details.append((doc, 'APOS', fname))
        if txt.count('«') != txt.count('»'):
            errs['guillemets'] += 1; details.append((doc, 'GUIL', f'{fname}: {txt[:60]}'))
        if re.search(r'[ \t]{2,}', txt):
            errs['doubles_espaces'] += 1; details.append((doc, 'DBSP', fname))
        if '<' in txt or '>' in txt:
            errs['html_dans_champ'] += 1; details.append((doc, 'HTML', f'{fname}: {txt[:60]}'))
        prof = 0
        for ch in txt:
            if ch == '(':
                prof += 1
                if prof > 1:
                    errs['parentheses_imbriqees'] += 1
                    details.append((doc, 'PAREN', f'{fname}: {txt[:70]}'))
                    break
            elif ch == ')':
                prof = max(0, prof - 1)
        # gloses : chaque translit diacritique doit avoir de l'arabe à la 1ʳᵉ occurrence
        seen_w = set()
        for m in re.finditer(r'(?<![\w\u0600-\u06FF])([A-Za-z\u00C0-\u024F\u1E00-\u1EFF\u02BC\u02BE\u02BF\u2019-]{3,45})', txt):
            w = m.group(1)
            if not TR.search(w):
                continue
            wl = w.lower()
            if wl in seen_w:
                continue
            seen_w.add(wl)
            after = txt[m.end():(m.end() + 25)]
            lim = m.start() - 25
            before = txt[(lim if lim > 0 else 0):m.start()]
            if not AR.search(after) and not AR.search(before):
                errs['sans_glose'] += 1
                details.append((doc, 'GLOSE', f'{fname}: {w}'))
    # vocabulaire : paires validées
    for i, v in enumerate(e.get('vocabulaire') or []):
        ar, tr = v.get('ar') or '', v.get('translit') or ''
        if not (ar and tr and v.get('fr')):
            errs['vocab_incomplet'] += 1; details.append((doc, 'VOCAB', str(i)))
            continue
        if not AR_LETTER.search(ar):
            errs['vocab_ar_non_arabe'] += 1; details.append((doc, 'VAR', f'{tr}|{ar}'))
        elif not pair_ok_v2(tr, ar):
            errs['vocab_paire_ko'] += 1; details.append((doc, 'VPAIR', f'{tr}|{ar}'))
        for f2 in ('ar', 'translit', 'fr'):
            s = str(v.get(f2) or '')
            if '—' in s or "'" in s:
                errs['vocab_typo'] += 1; details.append((doc, 'VTYPO', f'{f2}:{s[:40]}'))

n_notes_tot = sum(len(e.get('notes') or []) for e in ENT.values())
n_vocab_tot = sum(len(e.get('vocabulaire') or []) for e in ENT.values())
print('notes :', n_notes_tot, '| vocab :', n_vocab_tot, 'paires')
print('ERREURS :', dict(errs) or 'AUCUNE')
for d in details[:120]:
    print('  ', d)
if len(details) > 120:
    print(f'  … et {len(details) - 120} autres')

OUT.write_text(json.dumps(ENT, ensure_ascii=False, indent=1), 'utf-8')
print('écrites dans', OUT)
sys.exit(1 if errs else 0)
