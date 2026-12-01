#!/usr/bin/env python3
"""W67b : recherche de citations dans le cache (texte sans diacritiques)."""
import json, re, sys

d = json.load(open('/home/z/my-project/push-work/minhaj/scripts-translate/quran-cache.json'))

def norm(t):
    t = re.sub(r'[\u064B-\u0652\u0670\u06D6-\u06ED\u0640]', '', t)
    t = re.sub(r'[ٱأإآ]', 'ا', t)
    return re.sub(r' ', '', t)

pats = [p for p in sys.argv[1:]]
for k, s in d.items():
    if not isinstance(s, dict):
        continue
    for n, t in s['ar']:
        tn = norm(t)
        for p in pats:
            if norm(p) in tn:
                print(f'{k}:{n}', t[:100])
