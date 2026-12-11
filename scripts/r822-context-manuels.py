#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R822 — contextes COMPLETS des 8 docs manuels (texte hors balises, ±230 car)."""
import json, io

TARGETS = [
    ('fiqh-1es', '11443'), ('fiqh-tanawi-1', '11970'), ('hadith-2es', 'pdf-20'),
    ('hadith-tanawi-1', '12925'), ('mantiq-tanawi-1', '16146'),
    ('tafsir-tanawi-1', '13527'), ('tafsir-tanawi-1', '13587'),
    ('taqtit-tanawi-3', 'pdf-mut23h2w-340'),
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
        # texte hors balises avec positions d'origine
        marks = []  # (pos_fr, char)
        depth = 0
        for i, ch in enumerate(fr):
            if ch == '<':
                depth += 1
            elif ch == '>':
                depth = max(0, depth - 1)
            elif depth == 0:
                marks.append((i, ch))
        txt = ''.join(ch for _, ch in marks)
        pos_of = [p for p, _ in marks]
        print(f'========== {book}/{did}')
        for q in range(len(txt)):
            if txt[q] == '"' or (txt[q] in '«»' and (book, did) in [
                ('fiqh-tanawi-1','11970'), ('mantiq-tanawi-1','16146'), ('hadith-tanawi-1','12925')]):
                lo, hi = max(0, q - 150), min(len(txt), q + 150)
                ctx = txt[lo:hi].replace('\n', ' ')
                print(f'  [{txt[q]}] @{pos_of[q]}: {" ".join(ctx.split())}')
                print('  ---')
