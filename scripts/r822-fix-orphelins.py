#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R822-b — correctifs d'orphelins « » : 12925 (paire interne mal formée + » manquant),
16146 («« doublé avec NNBSP + citation interne + » externe). Idempotent."""
import json, io

BOOKS = '/home/z/my-project/minhaj/content/books'

def count_q(fr):
    depth = o = c = 0
    for ch in fr:
        if ch == '<':
            depth += 1
        elif ch == '>':
            depth = max(0, depth - 1)
        elif depth == 0:
            if ch == '«':
                o += 1
            elif ch == '»':
                c += 1
    return o, c

def get(d, did):
    if d.get('intro') and str(d['intro'].get('docId')) == did:
        return d['intro']
    for l in d.get('lessons', []):
        if str(l.get('docId')) == did:
            return l
    raise SystemExit(f'docId {did} introuvable')

def load(book):
    return json.load(io.open(f'{BOOKS}/{book}.json', encoding='utf-8'))

def save(book, d):
    json.dump(d, io.open(f'{BOOKS}/{book}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

# --- 12925 : « interne → “ ” et » externe manquant
d = load('hadith-tanawi-1'); obj = get(d, '12925'); fr = obj['htmlFr']
n1 = 'après«\u202fSon frère\u202f»'
if n1 in fr:
    fr = fr.replace(n1, 'après\u202f“Son frère”', 1)
    n2 = 'aux gens. Numéro Al-Muwatta'
    assert n2 in fr, '12925 : motif Numéro introuvable'
    fr = fr.replace(n2, 'aux gens. » Numéro Al-Muwatta', 1)
    obj['htmlFr'] = fr
    save('hadith-tanawi-1', d)
    print('12925 : paire interne → “ ”, » externe inséré')
else:
    print('12925 : motif interne absent — déjà corrigé ?')
o, c = count_q(fr)
print(f'12925 : « {o} » {c}')

# --- 16146 : «« doublé (NNBSP) + “ ” interne + » externe
d = load('mantiq-tanawi-1'); obj = get(d, '16146'); fr = obj['htmlFr']
if '««' in fr and fr.count('"') - fr.count('&quot;') >= 0:
    fr = fr.replace('««', '«', 1)
    n1 = 'causé par la perception de choses étranges'
    assert n1 in fr, '16146 : motif perception introuvable'
    fr = fr.replace(n1, 'causé par “la perception de choses étranges', 1)
    fr = fr.replace('la perception absolue..."', 'la perception absolue...”', 1)
    n2 = '[Sharh al-Bunani sur Mattan al-Salam, p. 70]</p>'
    assert n2 in fr, '16146 : motif Sharh introuvable'
    fr = fr.replace(n2, '[Sharh al-Bunani sur Mattan al-Salam, p. 70] »</p>', 1)
    obj['htmlFr'] = fr
    save('mantiq-tanawi-1', d)
    print('16146 : «« → «, “ ” interne, » externe inséré')
else:
    print('16146 : déjà corrigé ou état inattendu')
o, c = count_q(fr)
print(f'16146 : « {o} » {c} | ": {fr.count(chr(34))}')
