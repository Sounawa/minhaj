#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R877 — lexique des leçons de ulum-hadith-tanawi-3 (formes arabes du livre
# lui-même, validées pair_ok_v2) pour poser les gloses « phonétique + arabe ».
import json, re, sys, warnings
from pathlib import Path
from collections import defaultdict, Counter
warnings.filterwarnings('ignore')
sys.path.insert(0, '/home/z/my-project/scripts')
from r874libv2 import pair_ok_v2

REPO = Path('/home/z/my-project/minhaj-repo')
d = json.loads((REPO / 'content/books/ulum-hadith-tanawi-3.json').read_text('utf-8'))

def lesson_lexicon(html):
    lex = defaultdict(Counter)
    # word <span>(AR)</span> | <em>word</em> <span>AR</span> | word (AR)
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
for i, l in enumerate(d['lessons'], 1):
    lex = lesson_lexicon(l.get('htmlFr') or '')
    out[l['docId']] = lex
    print(f"=== LEÇON {i} {l['docId']} ({len(lex)} paires)")
    for w in sorted(lex):
        print(f"   {w} -> {lex[w]}")
Path('/home/z/my-project/work/r877/lexique-lecons.json').write_text(
    json.dumps(out, ensure_ascii=False, indent=1), 'utf-8')
