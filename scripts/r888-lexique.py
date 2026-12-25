#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R887 — lexique des unités de hadith-tanawi-2 (intro + 30 leçons)
# (formes arabes du livre lui-même, validées pair_ok_v2) pour poser
# les gloses « phonétique + arabe » et alimenter le vocabulaire.
import json, re, sys
from pathlib import Path
from collections import defaultdict, Counter
warnings_filters = None
import warnings
warnings.filterwarnings('ignore')
sys.path.insert(0, '/home/z/my-project/scripts')
from r874libv2 import pair_ok_v2

REPO = Path('/home/z/my-project/minhaj-repo')
WORK = Path('/home/z/my-project/work/r888')
d = json.loads((REPO / 'content/books/hadith-tanawi-2.json').read_text('utf-8'))

ARTEFACTS = ()


def lesson_lexicon(html):
    lex = defaultdict(Counter)
    for m in re.finditer(r'([A-Za-z\u00C0-\u024F\u1E00-\u1EFF\u02BE\u02BF\u02BC\u2019-]{2,45})'
                         r'[\s\u00a0]*(?:</em>)?\s*(?:<em>\s*)?(?:\(\s*)?'
                         r'<span[^>]*>([^<]*[\u0600-\u06FF][^<]*)</span>\s*\)?', html):
        w, ar = m.group(1), m.group(2)
        ar = re.sub(r'^[()«»\s]+|[()«»\s]+$', '', ar.strip())
        if ar and pair_ok_v2(w, ar):
            lex[w][ar] += 1
    for m in re.finditer(r'([A-Za-z\u00C0-\u024F\u1E00-\u1EFF\u02BE\u02BF\u02BC\u2019-]{2,45})'
                         r'\s*\(([\u0600-\u06FF][^()]{1,40})\)', html):
        w, ar = m.group(1), m.group(2).strip()
        if pair_ok_v2(w, ar):
            lex[w][ar] += 1
    return {w: c.most_common(1)[0][0] for w, c in lex.items()}


out = {}
units = [('intro', d.get('intro') or {})] + [(f'l{i}', l) for i, l in enumerate(d['lessons'], 1)]
for key, u in units:
    html = u.get('htmlFr') or ''
    lex = lesson_lexicon(html)
    for w in list(lex):
        ar = lex[w]
        if any(a in ar for a in ARTEFACTS):
            del lex[w]
    doc = str(u.get('docId'))
    out[doc] = lex

(WORK / 'lexique-lecons.json').write_text(
    json.dumps(out, ensure_ascii=False, indent=1), 'utf-8')

glob = defaultdict(Counter)
for doc, lex in out.items():
    for w, ar in lex.items():
        glob[w][ar] += 1
agg = {w: c.most_common(1)[0][0] for w, c in glob.items()}
(WORK / 'lexique-aggregat.json').write_text(
    json.dumps(agg, ensure_ascii=False, indent=1, sort_keys=True), 'utf-8')
print('per-doc:', {k: len(v) for k, v in out.items()})
print('AGGREGAT:', len(agg), 'mots')
