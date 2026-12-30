#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R893 — validateur de lot
# Lot a = vague 33, livre ulum-quran-2es (muqaddima, 18643, 19057, 19058).
# Lot c = vague 33, livre ulum-quran-2es (leçons 19158, 19175, 19177).
# Lot h = vague 33, livre ulum-quran-2es (leçons 19288, 19289). : python3 r893-ent-validate.py <a|b|c|d|...>
# Vérifie gabarit v2, cibles verbatim (8-25 mots), clés @@…@@ au lexique, gloses à la 1ʳᵉ
# occurrence par champ, typographie, zéro arabe ni ligature ﷺ hors cibles. Exit 1 si erreur.
import json, re, sys, unicodedata
from pathlib import Path

REPO = Path('/home/z/my-project/minhaj-repo')
WORK = Path('/home/z/my-project/work/r893')
LOTS = {
    'a': ['muqaddima', '18643', '19057', '19058'],
    'b': ['19059', '19061', '19147', '19157'],
    'c': ['19158', '19175', '19177'],
    'd': ['19178', '19179', '19226', '19259'],
    'e': ['19260', '19261', '19271', '19273'],
    'f': ['19274', '19276', '19280', '19283'],
    'g': ['19284', '19285', '19286', '19287'],
    'h': ['19288', '19289'],
}
AR = re.compile(r'[\u0600-\u06FF]')
TR = re.compile('[āīūṭḍṣšḥẓʾʿṯḏḫǧĀĪŪṬḌṢḤẒ]')

lot = sys.argv[1] if len(sys.argv) > 1 else ''
if lot not in LOTS:
    print('lot ?', lot); sys.exit(2)
exp = LOTS[lot]
p = REPO / 'scripts' / f'r893-ent-{lot}.json'
if not p.exists():
    print('FICHIER ABSENT :', p); sys.exit(1)

# lecture RAW sans normalisation : les cibles sont copiées verbatim du plain
# (l'ordre d'impression des piles de diacritiques doit être préservé au caractère
# près pour l'ancrage du builder) ; les autres champs sont NFC-isés par r893-add.py.
s = p.read_text('utf-8')
d = json.loads(s)
errs, warn = [], []

if set(d) != set(exp):
    errs.append(f'CLÉS: attendu {sorted(exp)} ≠ {sorted(d)}')

lex = json.load(open(WORK / 'lexique-aggregat.json', encoding='utf-8'))
BAN = set(json.load(open(WORK / 'ban-list.json', encoding='utf-8')))


def wc(t):
    # compte de mots post-gloses : chaque @@clé@@ devient 1 mot arabe
    return len(re.sub(r'@@[^@]+@@', ' اا', t).split())


def fields(e):
    yield 'resume', e.get('resume') or ''
    for i, n in enumerate(e.get('notes') or []):
        yield f'notes[{i}]', str(n.get('note') or '')
    for i, s in enumerate(e.get('points') or []):
        yield f'points[{i}]', str(s)


for doc, e in sorted(d.items()):
    plain_f = WORK / 'plain' / f'{doc}.txt'
    lines = [l for l in plain_f.read_text('utf-8').splitlines() if l.strip() and not l.startswith('###')]
    n_notes = len(e.get('notes') or [])
    if not (3 <= n_notes <= 5):
        errs.append(f'{doc} NNOTES {n_notes}')
    if not (3 <= len(e.get('points') or []) <= 4):
        errs.append(f'{doc} NPOINTS {len(e.get("points") or [])}')
    w = wc(e.get('resume') or '')
    if not (25 <= w <= 75):
        errs.append(f'{doc} RLONG {w}')
    for i, n in enumerate(e.get('notes') or []):
        if not n.get('cible'):
            errs.append(f'{doc} notes[{i}] SANS CIBLE'); continue
        c = n['cible']
        if not any(c in l for l in lines):
            errs.append(f'{doc} notes[{i}] CIBLE HORS PLAIN: {c[:60]!r}')
        wm = wc(c)
        if not (8 <= wm <= 25):
            errs.append(f'{doc} notes[{i}] CIBLE {wm} MOTS (8-25)')
        wm = wc(str(n.get('note') or ''))
        if not (35 <= wm <= 90):
            errs.append(f'{doc} notes[{i}] NLONG {wm}')
    for i, s2 in enumerate(e.get('points') or []):
        if wc(s2) < 8:
            errs.append(f'{doc} points[{i}] COURT')
        if wc(s2) > 25:
            warn.append(f'{doc} points[{i}] LONG {wc(s2)}')
    vocab = e.get('vocabulaire') or []
    if len(vocab) != 8:
        errs.append(f'{doc} NVOCAB {len(vocab)}')
    seen_tr = set()
    for v in vocab:
        tr, fr = v.get('translit') or '', str(v.get('fr') or '')
        if not tr or not fr:
            errs.append(f'{doc} VOCAB INCOMPLET {v}')
        if tr not in lex:
            errs.append(f'{doc} VOCAB HORS LEXIQUE {tr!r}')
        if tr in seen_tr:
            errs.append(f'{doc} VOCAB DOUBLON {tr}')
        seen_tr.add(tr)
        if AR.search(fr) or '\uFDFA' in fr or AR.search(tr) or '\uFDFA' in tr:
            errs.append(f'{doc} VOCAB ARABE {tr}')
        if tr in BAN:
            errs.append(f'{doc} VOCAB CLÉ BANNIE {tr}')
        if "'" in fr:
            errs.append(f'{doc} VOCAB APOSTROPHE DROITE {tr}')
    for fname, txt in fields(e):
        if AR.search(txt) or '\uFDFA' in txt:
            errs.append(f'{doc} {fname} ARABE PRÉSENT')
        if "'" in txt:
            errs.append(f'{doc} {fname} APOSTROPHE DROITE')
        if '—' in txt or '–' in txt:
            errs.append(f'{doc} {fname} TIRET')
        if re.search(r'[ \t]{2,}', txt):
            errs.append(f'{doc} {fname} DOUBLE ESPACE')
        if '<' in txt or '>' in txt:
            errs.append(f'{doc} {fname} HTML')
        if txt.count('«') != txt.count('»'):
            errs.append(f'{doc} {fname} GUILLEMETS')
        prof = 0
        for ch in txt:
            if ch == '(':
                prof += 1
                if prof > 1:
                    errs.append(f'{doc} {fname} PARENS IMBRIQUÉES'); break
            elif ch == ')':
                prof = max(0, prof - 1)
        # gloses : 1ʳᵉ occurrence par champ de chaque mot diacritique → marqueur collé
        marks = list(re.finditer(r'@@([^@]+)@@', txt))
        for m in marks:
            before = txt[:m.start()].rstrip()
            last = re.split(r'[\s«»()]', before)[-1] if before else ''
            if not TR.search(last):
                errs.append(f'{doc} {fname} MARQUEUR ORPHELIN @@{m.group(1)}@@')
            if m.group(1) not in lex:
                errs.append(f'{doc} {fname} CLÉ HORS LEXIQUE @@{m.group(1)}@@')
            if m.group(1) in BAN:
                errs.append(f'{doc} {fname} CLÉ BANNIE @@{m.group(1)}@@')
        seen_w = set()
        for m in re.finditer(r'(?<![\w\u0600-\u06FF])([A-Za-z\u00C0-\u024F\u1E00-\u1EFF\u02BC\u02BE\u02BF\u2019-]{2,45})', txt):
            w2 = m.group(1)
            if not TR.search(w2):
                continue
            wl = w2.lower()
            if wl in seen_w:
                continue
            seen_w.add(wl)
            end = m.end()
            following = txt[end:end + 2]
            if not following.startswith('@@'):
                errs.append(f'{doc} {fname} SANS GLOSE 1ʳᵉ OCC: {w2} (…{txt[max(0, end-15):end+12]!r})')

print(f'--- lot {lot} : {len(d)} entrées ---')
for w2 in warn:
    print('WARN', w2)
if errs:
    print(f'ERREURS {len(errs)} :')
    for x in errs[:40]:
        print('  ', x)
    sys.exit(1)
print('PASS : gabarit v2, cibles verbatim, lexique, gloses 1ʳᵉ occurrence, typographie')
