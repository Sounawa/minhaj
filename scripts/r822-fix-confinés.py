#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R822-e — « orphelins CONFINÉS au paragraphe : insertion de » (avec U+202F,
convention R814) juste avant le </p> qui ferme le paragraphe du «.
Idempotent : ne traite que les cas sans autre « » entre l'orphelin et le </p>."""
import json, io, glob

fixed, skipped = 0, 0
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
        stack, orphans = [], []
        for i, ch in events:
            if ch == '«':
                stack.append(i)
            else:
                if stack:
                    stack.pop()
                else:
                    orphans.append(i)
        inserts = []
        for i in stack:
            nxt = next((p for p, _ in events if p > i), None)
            end_p = fr.find('</p>', i)
            if end_p == -1:
                continue
            if nxt is not None and nxt < end_p:
                continue  # non confiné
            inserts.append(end_p)
        if not inserts:
            continue
        chars = list(fr)
        for off, end_p in enumerate(reversed(inserts)):
            # éviter un double » si déjà présent juste avant </p>
            before = ''.join(chars[max(0, end_p - 2):end_p])
            if before.endswith('»'):
                continue
            chars.insert(end_p, '»')
            chars.insert(end_p, '\u202f')
            fixed += 1
        obj['htmlFr'] = ''.join(chars)
        changed += 1
    if changed:
        json.dump(d, io.open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'« orphelins confinés corrigés : {fixed}')
