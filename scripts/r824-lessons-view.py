#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R824-h — vue compressée des 9 leçons à commenter (titres + débuts + fins)."""
import json, io, re

DOCS = ['13135', '13136', '13623', '13624', '13625', '13649', '13740', '13758', '13768']
d = json.load(io.open('content/books/hadith-tanawi-1.json', encoding='utf-8'))
for did in DOCS:
    l = next(x for x in d['lessons'] if str(x.get('docId')) == did)
    fr = l['htmlFr']
    txt = re.sub(r'<[^>]+>', ' ', fr)
    txt = ' '.join(txt.split())
    print(f"\n{'='*22} {did} — {l.get('titleFr','')[:70]} ({len(fr)} car)")
    hs = re.findall(r'<h([1-4])[^>]*>(.*?)</h\1>', fr)
    for lvl, h in hs:
        print(f"  h{lvl}: {re.sub('<[^>]+>','',h)[:90]}")
    print('  DEBUT:', txt[:600])
    print('  FIN  :', txt[-500:])
