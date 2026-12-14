#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose du htmlFr de la leçon 21 (pdf-mut23h30-520) dans content/books/taqtit-tanawi-2.json
+ inscription au registre hand de scripts-translate/savant-registry.json."""
import json, sys

BOOK = 'content/books/taqtit-tanawi-2.json'
DOC = 'pdf-mut23h30-520'
SRC = '/home/z/my-project/work-taq2/l520.htmlfr.html'
REG = 'scripts-translate/savant-registry.json'

htmlfr = open(SRC).read().strip()

# 1. pose
book = json.load(open(BOOK))
hit = 0
for L in book['lessons']:
    if L.get('docId') == DOC:
        assert not (L.get('htmlFr') or '').strip(), f'{DOC} déjà posé !'
        L['htmlFr'] = htmlfr
        hit += 1
assert hit == 1, f'docId {DOC} trouvé {hit} fois'
json.dump(book, open(BOOK, 'w'), ensure_ascii=False, indent=2)
print(f'POSE OK : {DOC} -> htmlFr {len(htmlfr)} car')

# 2. registre hand
reg = json.load(open(REG))
hand = reg.get('hand', [])
if DOC not in hand:
    hand.append(DOC)
    reg['hand'] = hand
    json.dump(reg, open(REG, 'w'), ensure_ascii=False, indent=2)
    print(f'REGISTRE : {DOC} ajouté au hand (n={len(hand)})')
else:
    print(f'REGISTRE : {DOC} déjà présent (n={len(hand)})')

# 3. re-lecture de contrôle
book2 = json.load(open(BOOK))
L2 = [L for L in book2['lessons'] if L['docId'] == DOC][0]
assert L2['htmlFr'] == htmlfr
fr_ok = sum(1 for L in book2['lessons'] if (L.get('htmlFr') or '').strip())
print(f'BOOK : {fr_ok}/{len(book2["lessons"])} leçons remplies')
