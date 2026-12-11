#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R822 — dump précis : chaque " et le texte jusqu'au suivant (70 car max)."""
import json, io, sys

TARGETS = [
    ('fiqh-1es', '11443'), ('hadith-2es', 'pdf-20'), ('hadith-tanawi-1', '12925'),
    ('mantiq-tanawi-1', '16146'), ('tafsir-tanawi-1', '13527'), ('tafsir-tanawi-1', '13587'),
]
books = {}
for b in set(x[0] for x in TARGETS):
    books[b] = json.load(io.open(f'/home/z/my-project/minhaj/content/books/{b}.json', encoding='utf-8'))

for book, did in TARGETS:
    d = books[book]
    objs = []
    if d.get('intro') and str(d['intro'].get('docId')) == did:
        objs.append(d['intro'])
    objs.extend(l for l in d.get('lessons', []) if str(l.get('docId')) == did)
    for obj in objs:
        fr = obj.get('htmlFr') or ''
        depth = 0
        seq = []  # (pos, 'q'|'«'|'»', char)
        for i, ch in enumerate(fr):
            if ch == '<':
                depth += 1
            elif ch == '>':
                depth = max(0, depth - 1)
            elif depth == 0 and ch in '"«»':
                seq.append((i, ch))
        print(f'========== {book}/{did} — {len(seq)} marqueurs')
        for k in range(len(seq)):
            p, ch = seq[k]
            nxt = seq[k + 1][0] if k + 1 < len(seq) else p + 90
            between = ' '.join(fr[p + 1:min(p + 1 + 90, nxt)].split())[:80]
            before = ' '.join(fr[max(0, p - 45):p].split())[-45:]
            print(f"  {k:2d} {ch} avant:[…{before}] puis:[{between}]")
