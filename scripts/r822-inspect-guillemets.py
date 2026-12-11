#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R822 — inspecte le contexte des guillemets droits dans les htmlFr (impairs + échantillons)."""
import json, io, sys

def text_spans(fr):
    """retourne [(pos_dans_fr, char)] du texte hors balises + état balise"""
    out = []
    depth = 0
    for i, ch in enumerate(fr):
        if ch == '<':
            depth += 1
        elif ch == '>':
            depth = max(0, depth - 1)
        elif depth == 0:
            out.append((i, ch))
    return out

TARGETS = [
    ('fiqh-1es', '11443'), ('fiqh-tanawi-1', '11970'), ('hadith-tanawi-1', '12925'),
    ('mantiq-tanawi-1', '16146'), ('tafsir-tanawi-1', '13527'), ('tafsir-tanawi-1', '13587'),
    ('taqtit-tanawi-3', 'pdf-mut23h2w-340'),
    ('fiqh-1ep', '11371'), ('hadith-1ep', '12800'), ('faraid-tanawi-2', '16111'),
]

books = {}
for b in set(x[0] for x in TARGETS):
    books[b] = json.load(io.open(f'/home/z/my-project/minhaj/content/books/{b}.json', encoding='utf-8'))

for book, did in TARGETS:
    d = books[book]
    objs = []
    if d.get('intro') and str(d['intro'].get('docId')) == did:
        objs.append(d['intro'])
    for l in d.get('lessons', []):
        if str(l.get('docId')) == did:
            objs.append(l)
    for obj in objs:
        fr = obj.get('htmlFr') or ''
        spans = text_spans(fr)
        # état « » au fil du texte (profondeur 0/1)
        level = 0
        print(f'=== {book}/{did} — {obj.get("titleFr","")[:44]}')
        n = 0
        for pos, ch in spans:
            if ch == '«':
                level += 1
            elif ch == '»':
                level = max(0, level - 1)
            elif ch == '"':
                n += 1
                lo = max(0, pos - 70)
                ctx = fr[lo:pos].rsplit('>', 1)[-1] + '␣' + fr[pos + 1:pos + 60].split('<')[0]
                inspan = ' [DANS «»]' if level > 0 else ' [hors «»]'
                print(f'  {n:3d}{inspan}: ...{" ".join(ctx.split())[:110]}')
        if n == 0:
            print('  (aucun ")')
        # « » non appariés
        o, c = sum(1 for _, ch in spans if ch == '«'), sum(1 for _, ch in spans if ch == '»')
        if o != c:
            print(f'  !! «:{o} »:{c} NON APPARIÉS')
