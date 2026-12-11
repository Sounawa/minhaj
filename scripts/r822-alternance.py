#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R822 — alternance des " dans les docs impairs : label O/F attendu + contexte court."""
import json, io

TARGETS = [('hadith-tanawi-1', '12925'), ('tafsir-tanawi-1', '13527'),
           ('tafsir-tanawi-1', '13587'), ('fiqh-tanawi-1', '11970'),
           ('mantiq-tanawi-1', '16146')]
books = {b: json.load(io.open(f'/home/z/my-project/minhaj/content/books/{b}.json', encoding='utf-8'))
         for b in set(x[0] for x in TARGETS)}
for book, did in TARGETS:
    d = books[book]
    objs = []
    if d.get('intro') and str(d['intro'].get('docId')) == did:
        objs.append(d['intro'])
    objs.extend(l for l in d.get('lessons', []) if str(l.get('docId')) == did)
    for obj in objs:
        fr = obj.get('htmlFr') or ''
        depth = 0
        marks = []
        for i, ch in enumerate(fr):
            if ch == '<':
                depth += 1
            elif ch == '>':
                depth = max(0, depth - 1)
            elif depth == 0 and ch in '"«»':
                marks.append((i, ch))
        print(f'========== {book}/{did} — {sum(1 for _,c in marks if c=="\"")} " parmi {len(marks)}')
        for k, (p, ch) in enumerate(marks):
            if ch != '"':
                continue
            # marqueur « » précédent le plus proche
            prev = next((c for pp, c in reversed(marks[:k]) if c in '«»'), '-')
            lo = ' '.join(fr[max(0, p-80):p].split())[-70:]
            hi = ' '.join(fr[p+1:p+80].split())[:70]
            print(f'  @{p} après[{prev}]: […{lo}] ␣[{hi}]')
