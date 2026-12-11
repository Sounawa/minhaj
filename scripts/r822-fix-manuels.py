#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R822 — correction manuelle des 8 docs à guillemets droits résiduels (idempotent).
- 11443 : supprimer le " orphelin puis conversion consciente de l'imbrication
- 12925 : insérer le " fermant manquant après « Généreux, précieux, cher... »
- 13527 : insérer le " fermant manquant avant « Les mécréants dirent alors »
- 13587 : insérer le " fermant manquant avant le » final de la première occurrence du verset
- pdf-20 : conversion directe (18 " appariés en ordre de lecture)
- 16146 : «« doublé → « ; “ ” interne ; » fermant après [Sharh...]
- 11970 : reformuler la mention du caractère dans la note du traducteur
- taqtit-340 : " = secondes d'arc → ″ (hors balises) ; minute ʿ entre chiffres → ′
Conversion : " à profondeur « » > 0 → “ ” ; " hors span → « ». Parité paire exigée."""
import json, io, re

BOOKS = '/home/z/my-project/minhaj/content/books'

def text_quotes(fr):
    depth, n = 0, 0
    for ch in fr:
        if ch == '<':
            depth += 1
        elif ch == '>':
            depth = max(0, depth - 1)
        elif depth == 0 and ch == '"':
            n += 1
    return n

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

def convert(fr):
    chars = list(fr)
    depth_tag, fq = 0, 0
    inside, outside = [], []
    for i, ch in enumerate(fr):
        if ch == '<':
            depth_tag += 1
        elif ch == '>':
            depth_tag = max(0, depth_tag - 1)
        elif depth_tag == 0:
            if ch == '«':
                fq += 1
            elif ch == '»':
                fq = max(0, fq - 1)
            elif ch == '"':
                (inside if fq > 0 else outside).append(i)
    if len(inside) % 2 or len(outside) % 2:
        return None, len(inside), len(outside)
    for k, p in enumerate(inside):
        chars[p] = '“' if k % 2 == 0 else '”'
    for k, p in enumerate(outside):
        chars[p] = '«' if k % 2 == 0 else '»'
    return ''.join(chars), len(inside), len(outside)

def load(book):
    return json.load(io.open(f'{BOOKS}/{book}.json', encoding='utf-8'))

def save(book, d):
    json.dump(d, io.open(f'{BOOKS}/{book}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

def get(d, did):
    if d.get('intro') and str(d['intro'].get('docId')) == did:
        return d['intro']
    for l in d.get('lessons', []):
        if str(l.get('docId')) == did:
            return l
    raise SystemExit(f'docId {did} introuvable')

report = []

# --- 11443
d = load('fiqh-1es'); obj = get(d, '11443'); fr = obj['htmlFr']
if text_quotes(fr) == 15:
    n2 = '1099)." Ibn ʿUmar dit'
    assert n2 in fr, '11443 : motif introuvable'
    fr = fr.replace(n2, '1099). Ibn ʿUmar dit', 1)
    new, ni, no = convert(fr)
    assert new is not None, '11443 parité'
    obj['htmlFr'] = new
    save('fiqh-1es', d)
    report.append(f'11443 : orphelin supprimé + converti (inside {ni}, outside {no})')
else:
    report.append('11443 : déjà corrigé')

# --- 12925
d = load('hadith-tanawi-1'); obj = get(d, '12925'); fr = obj['htmlFr']
if text_quotes(fr) == 17:
    n1 = 'Généreux, précieux, cher...'
    assert n1 in fr, '12925 : motif cher... introuvable'
    fr = fr.replace(n1, n1 + '"', 1)
    new, ni, no = convert(fr)
    assert new is not None, '12925 parité'
    obj['htmlFr'] = new
    save('hadith-tanawi-1', d)
    report.append(f'12925 : " fermant inséré + converti (inside {ni}, outside {no})')
else:
    report.append('12925 : déjà corrigé')

# --- 13527
d = load('tafsir-tanawi-1'); obj = get(d, '13527'); fr = obj['htmlFr']
if text_quotes(fr) == 7:
    n1 = ']\u202f? Les mécréants'
    assert n1 in fr, '13527 : motif mécréants introuvable'
    fr = fr.replace(n1, ']\u202f?" Les mécréants', 1)
    new, ni, no = convert(fr)
    assert new is not None, '13527 parité'
    obj['htmlFr'] = new
    save('tafsir-tanawi-1', d)
    report.append(f'13527 : " fermant inséré + converti (inside {ni}, outside {no})')
else:
    report.append('13527 : déjà corrigé')

# --- 13587
d = load('tafsir-tanawi-1'); obj = get(d, '13587'); fr = obj['htmlFr']
if text_quotes(fr) == 5:
    n1 = 'Omniscient et Omnipotent.\u202f»'
    assert n1 in fr, '13587 : motif Omnipotent introuvable'
    fr = fr.replace(n1, 'Omniscient et Omnipotent."\u202f»', 1)
    new, ni, no = convert(fr)
    assert new is not None, '13587 parité'
    obj['htmlFr'] = new
    save('tafsir-tanawi-1', d)
    report.append(f'13587 : " fermant inséré + converti (inside {ni}, outside {no})')
else:
    report.append('13587 : déjà corrigé')

# --- pdf-20
d = load('hadith-2es'); obj = get(d, 'pdf-20'); fr = obj['htmlFr']
if text_quotes(fr) == 18:
    new, ni, no = convert(fr)
    assert new is not None, 'pdf-20 parité'
    obj['htmlFr'] = new
    save('hadith-2es', d)
    report.append(f'pdf-20 : converti (inside {ni}, outside {no})')
else:
    report.append('pdf-20 : déjà corrigé')

# --- 16146
d = load('mantiq-tanawi-1'); obj = get(d, '16146'); fr = obj['htmlFr']
if text_quotes(fr) == 1 and '<p>«« Sachez' in fr:
    fr = fr.replace('<p>«« Sachez', '<p>« Sachez', 1)
    n1 = 'causé par la perception de choses étranges'
    assert n1 in fr, '16146 : motif perception introuvable'
    fr = fr.replace(n1, 'causé par “la perception de choses étranges', 1)
    fr = fr.replace('la perception absolue..."', 'la perception absolue...”', 1)
    n2 = '[Sharh al-Bunani sur Mattan al-Salam, p. 70]</p>'
    assert n2 in fr, '16146 : motif Sharh introuvable'
    fr = fr.replace(n2, '[Sharh al-Bunani sur Mattan al-Salam, p. 70] »</p>', 1)
    o, cq = count_q(fr)
    assert o == cq == 2, f'16146 : « {o} != » {cq}'
    obj['htmlFr'] = fr
    save('mantiq-tanawi-1', d)
    report.append('16146 : «« → «, citation interne en courbes, » fermant inséré')
else:
    report.append('16146 : déjà corrigé ou état inattendu')

# --- 11970
d = load('fiqh-tanawi-1'); obj = get(d, '11970'); fr = obj['htmlFr']
if text_quotes(fr) == 1:
    n1 = '(un " fermant sans ouvrant'
    assert n1 in fr, '11970 : motif note introuvable'
    fr = fr.replace(n1, '(un guillemet droit fermant sans ouvrant', 1)
    assert text_quotes(fr) == 0
    obj['htmlFr'] = fr
    save('fiqh-tanawi-1', d)
    report.append('11970 : mention du caractère reformulée (0 " restant)')
else:
    report.append('11970 : déjà corrigé')

# --- taqtit-340
d = load('taqtit-tanawi-3'); obj = get(d, 'pdf-mut23h2w-340'); fr = obj['htmlFr']
if text_quotes(fr) == 15:
    chars, depth = [], 0
    for ch in fr:
        if ch == '<':
            depth += 1
        elif ch == '>':
            depth = max(0, depth - 1)
        elif depth == 0 and ch == '"':
            chars.append('″')
            continue
        chars.append(ch)
    fr2 = ''.join(chars)
    fr2 = re.sub(r'(?<=\d)ʿ(?=\d)', '′', fr2)
    obj['htmlFr'] = fr2
    save('taqtit-tanawi-3', d)
    report.append('taqtit-340 : 15 " → ″ (hors balises), minutes ʿ → ′ entre chiffres')
else:
    report.append('taqtit-340 : déjà corrigé')

print('\n'.join(report))
print('--- vérification finale ---')
for book, did in [('fiqh-1es', '11443'), ('hadith-tanawi-1', '12925'), ('tafsir-tanawi-1', '13527'),
                  ('tafsir-tanawi-1', '13587'), ('hadith-2es', 'pdf-20'), ('mantiq-tanawi-1', '16146'),
                  ('fiqh-tanawi-1', '11970'), ('taqtit-tanawi-3', 'pdf-mut23h2w-340')]:
    d = json.load(io.open(f'{BOOKS}/{book}.json', encoding='utf-8'))
    obj = get(d, did)
    fr = obj['htmlFr']
    o, cq = count_q(fr)
    print(f'{book}/{did} — ": {text_quotes(fr)} | «: {o} »: {cq} | len: {len(fr)}')
