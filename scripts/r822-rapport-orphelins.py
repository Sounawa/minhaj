#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R822-c — rapport des « » non appariés : position de l'orphelin, contexte,
et candidat d'insertion (fin du paragraphe) si la citation est confinée au paragraphe."""
import json, io, glob

rows = []
for path in sorted(glob.glob('/home/z/my-project/minhaj/content/books/*.json')):
    book = path.rsplit('/', 1)[-1][:-5]
    d = json.load(io.open(path, encoding='utf-8'))
    docs = []
    if d.get('intro'):
        docs.append(('intro', d['intro']))
    docs.extend(('lesson', l) for l in d.get('lessons', []))
    for kind, obj in docs:
        fr = obj.get('htmlFr') or ''
        if not fr:
            continue
        depth = 0
        stack = []          # positions des « non fermés
        orphans = []        # » sans « ouvert
        events = []         # (pos, ch)
        for i, ch in enumerate(fr):
            if ch == '<':
                depth += 1
            elif ch == '>':
                depth = max(0, depth - 1)
            elif depth == 0 and ch in '«»':
                events.append((i, ch))
        for i, ch in events:
            if ch == '«':
                stack.append(i)
            else:
                if stack:
                    stack.pop()
                else:
                    orphans.append((i, ch))
        if not stack and not orphans:
            continue
        did = str(obj.get('docId'))
        title = (obj.get('titleFr') or obj.get('titleAr') or '?')[:36]
        # candidates pour chaque « orphelin : fin du paragraphe si aucun autre « » entre
        cands = []
        for i in stack:
            nxt = next((p for p, c in events if p > i), None)
            end_p = fr.find('</p>', i)
            clean = (end_p != -1) and (nxt is None or nxt > end_p)
            ctx = ' '.join(fr[i:i + 90].split())[:80]
            cands.append((i, end_p, clean, ctx))
        rows.append({'book': book, 'did': did, 'kind': kind, 'title': title,
                     'open_orph': [(i, e, cl, c) for i, e, cl, c in cands],
                     'close_orph': [(i, ' '.join(fr[max(0, i - 90):i].split())[-70:]) for i, _ in orphans]})

print(f'docs avec « » non appariés : {len(rows)}')
for r in rows:
    print(f"== {r['book']}/{r['did']} [{r['kind']}] {r['title']}")
    for i, e, cl, ctx in r['open_orph']:
        print(f"   « orphelin @{i} — fin </p> @{e} — confiné:{cl} — …{ctx}")
    for i, ctx in r['close_orph']:
        print(f"   » orphelin @{i} — …{ctx}")
json.dump(rows, io.open('/home/z/my-project/minhaj/tr-tmp/r822-orphelins.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
