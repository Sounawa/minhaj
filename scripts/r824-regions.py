#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R824-e — régions précises pour finir le diagnostic (arguments: book did start len)."""
import json, io, sys

jobs = [
    ('hadith-3es', 'pdf-mut23h2x-406', 13900, 3000),   # début du bloc annoncé cité
    ('hadith-tanawi-1', '12990', 1972, 1100),           # fin de la citation d'Umar II
    ('hadith-tanawi-1', '12990', 5660, 900),            # fin de la citation d'Umar I
    ('hadith-tanawi-1', '13135', 1781, 900),            # fin du hadith d'Ibn Muhayriẓ
    ('hadith-tanawi-1', '13135', 12106, 1000),          # fin de la citation de Judāma
    ('hadith-tanawi-3', 'pdf-mut23h2n-8', 45400, 1600), # bloc arabe complet
]
for book, did, start, ln in jobs:
    d = json.load(io.open(f'content/books/{book}.json', encoding='utf-8'))
    l = next(x for x in d['lessons'] if str(x.get('docId')) == did)
    fr = l['htmlFr']
    print(f"\n{'='*16} {book}/{did} [{start}:{start+ln}]")
    print(fr[start:start + ln].replace('\n', ' '))
