#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R824-i — extraits de la section d'analyse ( milieu ) pour ancrer les notes."""
import json, io, re

DOCS = ['13135', '13136', '13623', '13624', '13625', '13649', '13740', '13758', '13768']
d = json.load(io.open('content/books/hadith-tanawi-1.json', encoding='utf-8'))
for did in DOCS:
    l = next(x for x in d['lessons'] if str(x.get('docId')) == did)
    fr = l['htmlFr']
    txt = ' '.join(re.sub(r'<[^>]+>', ' ', fr).split())
    n = len(txt)
    print(f"\n{'='*22} {did} ({n} car)")
    print('M1:', txt[n // 5:n // 5 + 900])
    print('M2:', txt[2 * n // 5:2 * n // 5 + 900])
