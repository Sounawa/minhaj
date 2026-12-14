#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose du htmlFr de la leçon 22 (pdf-mut23h30-521) + registre hand."""
import json

BOOK = 'content/books/taqtit-tanawi-2.json'
DOC = 'pdf-mut23h30-521'
SRC = '/home/z/my-project/work-taq2/l521.htmlfr.html'
REG = 'scripts-translate/savant-registry.json'

htmlfr = open(SRC).read().strip()

book = json.load(open(BOOK))
hit = 0
for L in book['lessons']:
    if L.get('docId') == DOC:
        assert not (L.get('htmlFr') or '').strip(), f'{DOC} déjà posé !'
        L['htmlFr'] = htmlfr
        hit += 1
assert hit == 1
json.dump(book, open(BOOK, 'w'), ensure_ascii=False, indent=2)
print(f'POSE OK : {DOC} -> htmlFr {len(htmlfr)} car')

reg = json.load(open(REG))
hand = reg.get('hand', [])
if DOC not in hand:
    hand.append(DOC)
    reg['hand'] = hand
    json.dump(reg, open(REG, 'w'), ensure_ascii=False, indent=2)
    print(f'REGISTRE : {DOC} ajouté au hand (n={len(hand)})')

book2 = json.load(open(BOOK))
L2 = [L for L in book2['lessons'] if L['docId'] == DOC][0]
assert L2['htmlFr'] == htmlfr
fr_ok = sum(1 for L in book2['lessons'] if (L.get('htmlFr') or '').strip())
print(f'BOOK : {fr_ok}/{len(book2["lessons"])} leçons remplies')
