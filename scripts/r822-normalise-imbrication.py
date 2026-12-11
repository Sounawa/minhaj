#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R822-d — normalisation de l'imbrication : tout « ouvert alors qu'un « est déjà
actif (profondeur ≥ 2) → “ ; son » apparié → ” (convention des leçons livrées, R739).
Idempotent : ne touche que les paires bien formées à profondeur ≥ 2.
Garde-fou : par document, le nombre de marqueurs transformés est pair et le
comptage « == » est inchangé après transformation (les imbriqués sortent des comptes)."""
import json, io, glob

total_docs, total_marks = 0, 0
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
        if '«' not in fr:
            continue
        depth_tag = 0
        events = []
        for i, ch in enumerate(fr):
            if ch == '<':
                depth_tag += 1
            elif ch == '>':
                depth_tag = max(0, depth_tag - 1)
            elif depth_tag == 0 and ch in '«»':
                events.append((i, ch))
        # paires imbriquées : niveau de chaque « dans la pile
        stack = []
        curly = []      # positions à transformer
        for i, ch in events:
            if ch == '«':
                stack.append(i)
            else:
                if stack:
                    p = stack.pop()
                    if len(stack) >= 1:   # la paire (p, i) est à profondeur ≥ 2
                        curly.append(p)
                        curly.append(i)
        if not curly:
            continue
        chars = list(fr)
        for k, p in enumerate(curly):
            chars[p] = '“' if k % 2 == 0 else '”'
        new = ''.join(chars)
        # garde-fou : longueur inchangée ; comptes « == » identiques avant/après
        o_b, c_b = fr.count('«'), fr.count('»')
        o_a, c_a = new.count('«'), new.count('»')
        assert len(new) == len(fr) and (o_b - len(curly) // 2) == o_a and (c_b - len(curly) // 2) == c_a
        obj['htmlFr'] = new
        total_docs += 1
        total_marks += len(curly)
        changed += 1
    if changed:
        json.dump(d, io.open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'imbrication normalisée : {total_docs} docs, {total_marks} marqueurs → “ ”')
