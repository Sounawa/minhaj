#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R822 — audit typographique des htmlFr : apostrophes droites, guillemets droits,
« » non appariés. Sort la liste des docs à corriger (passe éditoriale)."""
import json, glob, io, sys

SUSPECTS = []
for path in sorted(glob.glob('/home/z/my-project/minhaj/content/books/*.json')):
    book = path.rsplit('/', 1)[-1][:-5]
    d = json.load(io.open(path, encoding='utf-8'))
    docs = []
    if d.get('intro'):
        docs.append(('intro', d['intro'], d['intro'].get('docId')))
    for l in d.get('lessons', []):
        docs.append((l.get('docId'), l, l.get('docId')))
    for did, obj, _ in docs:
        fr = obj.get('htmlFr') or ''
        if not fr:
            continue
        # texte hors balises : retirer tout <...> (attributs exclus du comptage)
        text = ''
        depth = 0
        for ch in fr:
            if ch == '<':
                depth += 1
            elif ch == '>':
                depth = max(0, depth - 1)
            elif depth == 0:
                text += ch
        n_ap = text.count("'")                     # apostrophe droite U+0027
        n_dq = text.count('"')                     # guillemet droit U+0022
        n_o, n_c = text.count('«'), text.count('»')  # guillemets français
        if n_ap or n_dq or n_o != n_c:
            SUSPECTS.append({
                'book': book, 'doc': str(did), 'title': obj.get('titleFr') or obj.get('titleAr') or '?',
                'ap': n_ap, 'dq': n_dq, 'o': n_o, 'c': n_c,
            })

print(f'docs suspects : {len(SUSPECTS)}')
for s in SUSPECTS:
    print(f"  {s['book']}/{s['doc']} — {s['title'][:44]} — apos:{s['ap']} dq:{s['dq']} «:{s['o']} »:{s['c']}")
json.dump(SUSPECTS, io.open('/home/z/my-project/minhaj/tr-tmp/r822-guillemets-audit.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('audit → tr-tmp/r822-guillemets-audit.json')
