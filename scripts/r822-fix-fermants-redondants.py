#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R822-f — » orphelins immédiatement précédés d'une ” fermante : suppression du »
redondant (fermeture double de la même citation). Idempotent. Ne touche QUE les
» orphelins (aucun « ouvert) dont le caractère significatif précédent est ”."""
import json, io, glob

fixed = 0
docs_touched = []
for path in sorted(glob.glob('/home/z/my-project/minhaj/content/books/*.json')):
    book = path.rsplit('/', 1)[-1][:-5]
    d = json.load(io.open(path, encoding='utf-8'))
    docs = []
    if d.get('intro'):
        docs.append(d['intro'])
    docs.extend(d.get('lessons', []))
    changed = 0
    for obj in docs:
        fr = obj.get('htmlFr') or ''
        if '»' not in fr:
            continue
        depth_tag = 0
        stack, orphans = [], []
        for i, ch in enumerate(fr):
            if ch == '<':
                depth_tag += 1
            elif ch == '>':
                depth_tag = max(0, depth_tag - 1)
            elif depth_tag == 0 and ch in '«»':
                if ch == '«':
                    stack.append(i)
                else:
                    if stack:
                        stack.pop()
                    else:
                        orphans.append(i)
        if not orphans:
            continue
        chars = list(fr)
        # suppression de droite à gauche pour garder les positions
        for i in reversed(orphans):
            j = i - 1
            while j >= 0 and chars[j] in '\u202f\u00a0 \n\t':
                j -= 1
            if j >= 0 and chars[j] == '”':
                del chars[i]     # le » redondant (le NNBSP précédent est conservé)
                fixed += 1
                changed += 1
        if changed:
            obj['htmlFr'] = ''.join(chars)
            docs_touched.append(f'{book}/{obj.get("docId")}')
    if changed:
        json.dump(d, io.open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'» redondants après ” supprimés : {fixed} dans {len(docs_touched)} docs')
for t in docs_touched:
    print('  ', t)
