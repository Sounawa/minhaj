#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R895 — résolution des formes arabes manquantes du lexique de gloses :
# index des tokens arabes du livre (couches html + htmlFr) + squelettes →
# candidates validées pair_ok_v2. Entrée : clés @@…@@ des r895-ent-* et
# translits de vocabulaire. Sortie : lexique-complet.json.
import json, re, sys, warnings
from pathlib import Path
from collections import defaultdict, Counter
warnings.filterwarnings('ignore')
sys.path.insert(0, '/home/z/my-project/scripts')
import r874lib as L
import r874libv2 as V
from r874lib import norm, ar_skeleton, collapse

REPO = Path('/home/z/my-project/minhaj-repo')
WORK = Path('/home/z/my-project/work/r895')
d = json.loads((REPO / 'content/books/ulum-hadith-tanawi-1.json').read_text('utf-8'))

AR = re.compile(r'[\u0600-\u06FF]')
by_skel = defaultdict(Counter)
units = [d.get('intro') or {}] + list(d['lessons'])
for u in units:
    txt = re.sub(r'<[^>]+>', ' ', (u.get('html') or '') + ' ' + (u.get('htmlFr') or ''))
    for tok in re.split(r'[\s\u00A0«»()؛،,.:!?﴿﴾\[\]\u2014\u2013]+', txt):
        if not AR.search(tok):
            continue
        sk = tuple(collapse(ar_skeleton(tok, False)))
        if len(sk) >= 2:
            by_skel[sk][tok] += 1

# --- collecte des clés demandées par les lots
need = set()
for f in sorted((REPO / 'scripts').glob('r895-ent-*.json')):
    try:
        dd = json.loads(f.read_text('utf-8'))
    except Exception as e:
        print('!! illisible', f, e)
        continue
    for k, e in dd.items():
        for txt in [e.get('resume') or ''] + [str(n.get('note') or '') for n in e.get('notes') or []] + [str(s) for s in e.get('points') or []]:
            for m in re.finditer(r'@@([^@]+)@@', txt):
                need.add(m.group(1))
        for v in e.get('vocabulaire') or []:
            need.add(v.get('translit') or '')
need.discard('')
print('clés demandées :', len(need))

lex = json.load(open(WORK / 'lexique-aggregat.json', encoding='utf-8'))
out = {}
for w in sorted(need):
    if lex.get(w):
        out[w] = lex[w]
        continue
    cands = []
    for tv in V.tr_variants_v2(w):
        sk = tuple(collapse(list(tv)))
        c = by_skel.get(sk)
        if c:
            for tok, n in c.most_common(8):
                if V.pair_ok_v2(w, tok):
                    cands.append((n, tok))
    cands.sort(reverse=True)
    out[w] = cands[0][1] if cands else None
    if not out[w]:
        print(f'SANS FORME: {w!r}')
    else:
        print(f'{w!r:28} → {out[w]!r}   candidates: {cands[:3]}')

json.dump(out, open(WORK / 'lexique-complet.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1, sort_keys=True)
n_none = sum(1 for v in out.values() if not v)
print('couverts :', len(out) - n_none, '/', len(out), '— sans forme :', n_none)
