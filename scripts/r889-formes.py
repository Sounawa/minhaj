#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R889 — résolution des formes arabes manquantes du lexique de gloses :
# index des tokens arabes du livre (couche html) + squelettes → candidates
# validées pair_ok_v2. Sortie : lexique-complet.json (lexique + compléments).
import json, re, sys, warnings
from pathlib import Path
from collections import defaultdict, Counter
warnings.filterwarnings('ignore')
sys.path.insert(0, '/home/z/my-project/scripts')
import r874lib as L
import r874libv2 as V
from r874lib import norm, ar_skeleton, collapse

REPO = Path('/home/z/my-project/minhaj-repo')
WORK = Path('/home/z/my-project/work/r889')
d = json.loads((REPO / 'content/books/qiraat-tanawi-2.json').read_text('utf-8'))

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

missing = json.load(open(WORK / 'missing.txt', encoding='utf-8')) if (WORK / 'missing.txt').exists() else []
lex = json.load(open(WORK / 'lexique-aggregat.json', encoding='utf-8'))
WORDS = ['idghām', 'idġām', 'ḥāʾ', 'ash-Shāṭibī', 'ikrāhihinna', 'ansārī', 'āniyatun',
         'iḏ', 'ummatun', 'awi-ʾtinā', 'ulāʾika', 'bi-s-sūʾi', 'hāʾulāʾi', 'aʾifkan',
         'āʾimmatan', 'adhhabtum', 'ansām', 'arjiʾ', 'rīʾan', 'muʾṣada', 'luʾluʾ',
         'a-andhartahum', 'wajabat', 'ittakhadhtum', 'akhadhtum', 'arkab', 'yalhath',
         'maḥyāya', 'mishkāh', 'awṣānī', 'yuwārī', 'mūsā', 'wajhaha', 'laykaha',
         'ḥāqa', 'jarat', 'ishtarāhu', 'ruʾyāya', 'imāla', 'rawm', 'Labbay', 'Qunbul',
         'an-Najm', 'iḍjāʿ', 'muʾṣada', 'nashaʾa', 'sāriʿū', 'al-miḥrāb', 'tammīm']

out = {}
for w in WORDS:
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
    print(f'{w!r:24} → {out[w]!r}   candidates: {cands[:4]}')

json.dump(out, open(WORK / 'lexique-complet.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1, sort_keys=True)
n_none = sum(1 for v in out.values() if not v)
print('résolus :', len(out) - n_none, '/', len(out), '— sans forme :', n_none)
