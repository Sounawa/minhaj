#!/usr/bin/env python3
"""W75 scan : pages portant latin ou [?], par leçon — pour cibler les re-lectures."""
import re, glob, sys

BORNES = [(226,10,17),(227,17,23),(228,23,29),(229,29,37),(230,37,44),(231,44,50),
          (232,50,58),(233,58,65),(234,65,73),(235,73,79),(236,79,87),(237,87,96),
          (238,96,102),(239,102,110),(240,110,118),(241,118,125),(242,125,132),
          (243,132,142),(244,142,150),(245,150,157),(246,157,165),(247,165,171),
          (248,171,179),(249,179,188),(250,188,195),(251,195,201)]
def lesson(p):
    for n,a,b in BORNES:
        if a<=p<b: return n
    return 0

V='/tmp/tanawi3/v2'
want = set(int(x) for x in sys.argv[1:]) if len(sys.argv)>1 else set(range(10,201))
pages={}
for f in glob.glob(f'{V}/vlm-p-*.txt'):
    p=int(re.search(r'vlm-p-(\d+)',f).group(1))
    if p not in want: continue
    t=open(f,encoding='utf-8').read()
    lat=re.findall(r'[A-Za-zÀ-ÿ]{2,}', t)
    k=t.count('[?')
    if lat or k:
        pages.setdefault(lesson(p),[]).append((p,lat[:8],k))
for n in sorted(pages):
    for p,lat,k in pages[n]:
        tag=f'latin={",".join(lat)}' if lat else ''
        print(f'leçon {n} ({225+n}) p.{p}: [?]={k} {tag}')
