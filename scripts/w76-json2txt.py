#!/usr/bin/env python3
"""W76 : convertir les refine-p-NN.json (lectures VLM réussies) en vlm-p-NN.txt — répare le bug
d'écriture de la tournée 2 (ligne cp bash insérée dans le bloc python → SyntaxError)."""
import json, glob, os, re, shutil

V = '/tmp/tanawi3-fq/v2'
SEED = '/home/z/my-project/work/w76-vlm'
n_ok = n_bad = 0
for f in sorted(glob.glob(f'{V}/refine-p-*.json')):
    m = re.search(r'refine-p-(\d+)\.json', f)
    n = m.group(1)
    try:
        d = json.load(open(f, encoding='utf-8'))
        t = d.get('answer') or d.get('choices', [{}])[0].get('message', {}).get('content') or ''
    except Exception as e:
        t = 'ERR ' + str(e)
    if not t or len(t) < 120 or t.startswith('ERR') or re.search(r'Actually|transcribe', t):
        n_bad += 1
        print(f'p.{n}: json inutilisable ({len(t)} car)')
        continue
    open(f'{V}/vlm-p-{n}.txt', 'w', encoding='utf-8').write(t)
    shutil.copy(f'{V}/vlm-p-{n}.txt', f'{SEED}/vlm-p-{n}.txt')
    n_ok += 1
print(f'convertis: {n_ok}, inutilisables: {n_bad}')
