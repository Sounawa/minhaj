#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R824-c — segment ciblé autour de chaque orphelin : du guillemet précédent au suivant."""
import json, io, re

o = json.load(io.open('interne/r824-guillemets-frais.json', encoding='utf-8'))
docs = {}
for e in o:
    docs.setdefault((e['book'], e['did']), e)

for (book, did), e in docs.items():
    d = json.load(io.open(f'content/books/{book}.json', encoding='utf-8'))
    l = next(x for x in d['lessons'] if str(x.get('docId')) == did)
    fr = l[e['field']]
    pos = [m.start() for m in re.finditer(r'«|»', fr)]
    for kind, positions in (('OPEN', e['open_orph']), ('CLOSE', e['close_orph'])):
        for p, _c in positions:
            i = pos.index(p)
            a = pos[i - 1] if i > 0 else max(0, p - 400)
            b = pos[i + 1] if i + 1 < len(pos) else min(len(fr), p + 400)
            a = max(0, a - 80)
            b = min(len(fr), b + 80)
            seg = fr[a:b].replace('\n', ' ')
            print(f"\n===== {book}/{did} {kind} @ {p} (préc {pos[i-1] if i>0 else '—'}, suiv {pos[i+1] if i+1<len(pos) else '—'})")
            print(seg[:900])
            print('…' if b - a > 900 else '')
