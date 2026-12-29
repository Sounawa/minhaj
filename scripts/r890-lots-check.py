#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R890 — contre-validation indépendante des 8 lots ent-*.json avant fusion.
import json, re, sys, unicodedata
from pathlib import Path
from collections import Counter

REPO = Path('/home/z/my-project/minhaj-repo')
WORK = Path('/home/z/my-project/work/r890')
SLUG = 'rasm-wa-dabt-5ep'
LEX = json.load(open(WORK / 'lexique-aggregat.json', encoding='utf-8'))
bd = json.loads((REPO / 'content' / 'books' / f'{SLUG}.json').read_text('utf-8'))
les = {str(l['docId']): l for l in bd['lessons']}
intro = bd.get('intro') or {}
if intro.get('docId'):
    les[str(intro['docId'])] = intro

def nfc(o):
    s = unicodedata.normalize('NFC', json.dumps(o, ensure_ascii=False))
    s = s.replace(chr(0x622), chr(0x627) + chr(0x653))
    return json.loads(s)

AR = re.compile(r'[\u0600-\u06FF]')
TR = re.compile('[āīūṭḍṣšḥẓʾʿṯḏḫǧĀĪŪṬḌṢḤẒ]')

ENT = {}
for part in 'abcdefgh':
    p = REPO / 'scripts' / f'r890-ent-{part}.json'
    if not p.exists():
        print('!! lot absent :', p)
        continue
    d = nfc(json.loads(p.read_text('utf-8')))
    for k, v in d.items():
        assert k not in ENT, f'doublon {k}'
        ENT[k] = v

missing = set(les) - set(ENT)
extra = set(ENT) - set(les)
print('entrées :', len(ENT), '| manquantes :', sorted(missing) or '—', '| en trop :', sorted(extra) or '—')

errs = Counter()
det = []
for doc, e in sorted(ENT.items()):
    plain = (WORK / 'plain' / f'{doc}.txt').read_text('utf-8')
    lines = [ln for ln in plain.split('\n') if ln and not ln.startswith('### ')]
    # gabarit
    w_r = len((e.get('resume') or '').split())
    if not (25 <= w_r <= 75):
        errs['resume'] += 1; det.append((doc, f'RESUME {w_r} mots'))
    nn = len(e.get('notes') or [])
    if not (3 <= nn <= 5):
        errs['notes_nb'] += 1; det.append((doc, f'NNOTES {nn}'))
    for i, n in enumerate(e.get('notes') or []):
        wn = len(str(n.get('note') or '').split())
        if not (35 <= wn <= 90):
            errs['note_len'] += 1; det.append((doc, f'NOTE[{i}] {wn} mots'))
        if not n.get('cible'):
            errs['cible_vide'] += 1; det.append((doc, f'CIBLE VIDE [{i}]'))
    np = len(e.get('points') or [])
    if not (3 <= np <= 6):
        errs['points_nb'] += 1; det.append((doc, f'NPOINTS {np}'))
    nv = len(e.get('vocabulaire') or [])
    if not (8 <= nv <= 13):
        errs['vocab_nb'] += 1; det.append((doc, f'NVOCAB {nv}'))
    # cibles : sous-chaîne d'une ligne
    for i, n in enumerate(e.get('notes') or []):
        c = str(n.get('cible') or '')
        if c and not any(c in ln for ln in lines):
            errs['cible'] += 1; det.append((doc, f'CIBLE[{i}] introuvable: {c[:70]}'))
    # champs sans arabe + typographie
    for fname, txt in [('resume', e.get('resume') or '')] + \
                      [(f'note{i}', str(n.get('note') or '')) for i, n in enumerate(e.get('notes') or [])] + \
                      [(f'point{i}', str(s)) for i, s in enumerate(e.get('points') or [])]:
        if AR.search(txt):
            errs['arabe'] += 1; det.append((doc, f'ARABE {fname}'))
        if "'" in txt:
            errs['apos'] += 1; det.append((doc, f'APOS {fname}'))
        if '—' in txt:
            errs['tiret'] += 1; det.append((doc, f'TIRET {fname}'))
        if txt.count('«') != txt.count('»'):
            errs['guil'] += 1; det.append((doc, f'GUIL {fname}: {txt[:50]}'))
        if re.search(r'[ \t]{2,}', txt):
            errs['dblsp'] += 1; det.append((doc, f'DBSP {fname}'))
        if '<' in txt or '>' in txt:
            errs['html'] += 1; det.append((doc, f'HTML {fname}'))
        prof = 0
        for ch in txt:
            if ch == '(':
                prof += 1
                if prof > 1:
                    errs['paren'] += 1; det.append((doc, f'PAREN {fname}: {txt[:60]}'))
                    break
            elif ch == ')':
                prof = max(0, prof - 1)
    # clés @@ dans lexique
    for fname, txt in [('resume', e.get('resume') or '')] + \
                      [(f'note{i}', str(n.get('note') or '')) for i, n in enumerate(e.get('notes') or [])] + \
                      [(f'point{i}', str(s)) for i, s in enumerate(e.get('points') or [])]:
        for m in re.finditer(r'@@([^@]+)@@', txt):
            if m.group(1) not in LEX:
                errs['clé'] += 1; det.append((doc, f'CLÉ ABSENTE {fname}: {m.group(1)}'))
    # vocab translit dans lexique + typo
    for i, v in enumerate(e.get('vocabulaire') or []):
        tr = v.get('translit') or ''
        fr = v.get('fr') or ''
        if tr not in LEX:
            errs['vocab_clé'] += 1; det.append((doc, f'VOCAB CLÉ {tr}'))
        if "'" in fr or '—' in fr:
            errs['vocab_typo'] += 1; det.append((doc, f'VTYPO {tr}'))
    # gloses : tout mot diacritique non glossé à la 1ʳᵉ occurrence par champ
    for fname, txt in [('resume', e.get('resume') or '')] + \
                      [(f'note{i}', str(n.get('note') or '')) for i, n in enumerate(e.get('notes') or [])] + \
                      [(f'point{i}', str(s)) for i, s in enumerate(e.get('points') or [])]:
        # remplace les marqueurs pour simuler la passe
        t2 = re.sub(r'@@[^@]+@@', ' XAR ', txt)
        seen = set()
        for m in re.finditer(r'(?<![\w\u0600-\u06FF])([A-Za-z\u00C0-\u024F\u1E00-\u1EFF\u02BC\u02BE\u02BF\u2019-]{3,45})', t2):
            w = m.group(1)
            if not TR.search(w):
                continue
            wl = w.lower()
            if wl in seen:
                continue
            seen.add(wl)
            if 'XAR' not in t2[m.end():m.end() + 12]:
                errs['sans_glose'] += 1; det.append((doc, f'GLOSE {fname}: {w}'))

print('notes :', sum(len(e.get('notes') or []) for e in ENT.values()),
      '| points :', sum(len(e.get('points') or []) for e in ENT.values()),
      '| vocab :', sum(len(e.get('vocabulaire') or []) for e in ENT.values()))
print('ERREURS :', dict(errs) or 'AUCUNE')
for d in det[:100]:
    print('  ', d)
sys.exit(1 if errs or missing else 0)
