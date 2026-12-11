#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R824-k — vues compressées hadith-tanawi-3 (tous les 29)."""
import json, io, re, sys

d = json.load(io.open('content/books/hadith-tanawi-3.json', encoding='utf-8'))
lo, hi = int(sys.argv[1]), int(sys.argv[2])
for l in d['lessons'][lo:hi]:
    did = str(l.get('docId'))
    fr = l.get('htmlFr', '') or ''
    txt = ' '.join(re.sub(r'<[^>]+>', ' ', fr).split())
    n = len(txt)
    print(f"\n{'='*20} {did} — {l.get('titleFr','')[:75]} ({n} car)")
    hs = re.findall(r'<h([1-4])[^>]*>(.*?)</h\1>', fr)
    htxt = ' | '.join(f"h{lv}:{re.sub('<[^>]+>','',h)[:55]}" for lv, h in hs[:14])
    print('  ', htxt)
    print('  DEB:', txt[:420])
    print('  M1 :', txt[n//5:n//5+500])
    print('  M2 :', txt[n//2:n//2+500])
    print('  FIN:', txt[-380:])
