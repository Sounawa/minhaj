#!/usr/bin/env python3
"""W74 : ré-injecte les fichiers QA-auto-fixés dans le JSON (source de vérité) + matrice note."""
import json, glob, os

CLONE = '/home/z/my-project/push-work/minhaj'
d = json.load(open(f'{CLONE}/content/books/tafsir-tanawi-3.json', encoding='utf-8'))
n = 0
for f in sorted(glob.glob('/home/z/my-project/work/fix74/*.htmlfr.html')):
    did = os.path.basename(f).replace('.htmlfr.html', '')
    x = [l for l in d['lessons'] if l['docId'] == did][0]
    x['htmlFr'] = open(f, encoding='utf-8').read()
    n += 1
json.dump(d, open(f'{CLONE}/content/books/tafsir-tanawi-3.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(f're-posées (QA-fixées): {n}')
