#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R884 — lexique des unités de tafsir-tanawi-3 (intro + 29 leçons)
# (formes arabes du livre lui-même, validées pair_ok_v2) pour poser
# les gloses « phonétique + arabe » et alimenter le vocabulaire.
import json, re, sys, warnings
from pathlib import Path
from collections import defaultdict, Counter
warnings.filterwarnings('ignore')
sys.path.insert(0, '/home/z/my-project/scripts')
from r874libv2 import pair_ok_v2

REPO = Path('/home/z/my-project/minhaj-repo')
d = json.loads((REPO / 'content/books/tafsir-tanawi-3.json').read_text('utf-8'))

ARTEFACTS = ('يَفْنَى الْمَاءُ', 'لِي تُحْصَى', 'لَا تَنَازَعُ',
             'يا أمير المؤمنين', 'يَا')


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
    # filtre des artefacts d'impression connus
    for w in list(lex):
        ar = lex[w]
        if any(a in ar for a in ARTEFACTS):
            del lex[w]
    doc = u.get('docId')
    out[doc] = lex
    print(f"=== {key} {doc} ({len(lex)} paires)")

Path('/home/z/my-project/work/r884/lexique-lecons.json').write_text(
    json.dumps(out, ensure_ascii=False, indent=1), 'utf-8')

# agrégat global par mot
glob = defaultdict(Counter)
for doc, lex in out.items():
    for w, ar in lex.items():
        glob[w][ar] += 1
agg = {w: c.most_common(1)[0][0] for w, c in glob.items()}
Path('/home/z/my-project/work/r884/lexique-aggregat.json').write_text(
    json.dumps(agg, ensure_ascii=False, indent=1, sort_keys=True), 'utf-8')
print('AGGREGAT:', len(agg), 'mots')
for w in sorted(agg):
    print(f"   {w} -> {agg[w]}")
