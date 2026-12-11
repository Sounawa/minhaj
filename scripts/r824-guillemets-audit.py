#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R824 — audit positionnel des guillemets « » dans tous les htmlFr du corpus.
Appariement séquentiel : un « attend un » ; signale les orphelins avec contexte."""
import json, io, re, glob

def scan(text):
    """Retourne (open_orph, close_orph) — listes de positions absolues."""
    open_orph, close_orph = [], []
    stack = []
    for m in re.finditer(r'«|»', text):
        p, ch = m.start(), m.group(0)
        if ch == '«':
            stack.append(p)
        else:
            if stack:
                stack.pop()
            else:
                close_orph.append(p)
    open_orph = stack
    return open_orph, close_orph

def ctx(text, p, w=110):
    a = max(0, p - w)
    return text[a:p + w].replace('\n', ' ')

out = []
for path in sorted(glob.glob('content/books/*.json')):
    book = path.split('/')[-1][:-5]
    d = json.load(io.open(path, encoding='utf-8'))
    for l in d.get('lessons', []):
        for field in ('htmlFr',):
            fr = l.get(field)
            if not fr:
                continue
            oo, co = scan(fr)
            if oo or co:
                out.append({
                    'book': book, 'did': str(l.get('docId')), 'field': field,
                    'title': (l.get('titleFr') or '')[:60],
                    'open_orph': [[p, ctx(fr, p)] for p in oo],
                    'close_orph': [[p, ctx(fr, p)] for p in co],
                })
json.dump(out, io.open('interne/r824-guillemets-frais.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('docs avec orphelins :', len(out))
for e in out:
    print(f"{e['book']}/{e['did']} ({e['field']}) — « orph: {len(e['open_orph'])} » orph: {len(e['close_orph'])}")
