#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R824-b — trace d'appariement par doc : tous les guillemets avec mini-contextes."""
import json, io, re

o = json.load(io.open('interne/r824-guillemets-frais.json', encoding='utf-8'))
books = {}
for e in o:
    books.setdefault(e['book'], []).append((e['did'], e['field']))

for book, docs in books.items():
    d = json.load(io.open(f'content/books/{book}.json', encoding='utf-8'))
    for did, field in docs:
        l = next(x for x in d['lessons'] if str(x.get('docId')) == did)
        fr = l[field]
        print(f"\n========== {book}/{did}")
        pos = [m.start() for m in re.finditer(r'«|»', fr)]
        for i, p in enumerate(pos):
            c = fr[max(0, p - 70):p].replace('\n', ' ')
            nxt = fr[p:p + 70].replace('\n', ' ')
            ch = fr[p]
            print(f"  [{i}] {p} {ch} | …{c[-60:]} ◆ {nxt[:60]}…")
