#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R824-d — contexte brut étendu [p-1300, p+120] autour de chaque orphelin."""
import json, io, re, sys

o = json.load(io.open('interne/r824-guillemets-frais.json', encoding='utf-8'))
docs = []
for e in o:
    for kind, positions in (('OPEN', e['open_orph']), ('CLOSE', e['close_orph'])):
        for p, _c in positions:
            docs.append((e['book'], e['did'], e['field'], kind, p))

lo, hi = int(sys.argv[1]), int(sys.argv[2])
for book, did, field, kind, p in docs[lo:hi]:
    d = json.load(io.open(f'content/books/{book}.json', encoding='utf-8'))
    l = next(x for x in d['lessons'] if str(x.get('docId')) == did)
    fr = l[field]
    a = max(0, p - 1300)
    seg = fr[a:p + 120]
    print(f"\n{'='*20} {book}/{did} {kind} @{p}")
    print('…' + seg.replace('\n', ' ') + ' ◆◆◆')
