#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R876-D — insertion des 19 entrées de la vague 16 dans les fichiers commentaires
# + validation complète : ancres (moteur du builder), vocab pair_ok_v2, typographie,
# conventions de glose (1ʳᵉ occurrence par champ), garde-fous.
import json, re, sys, unicodedata, warnings, html as H
from pathlib import Path
from collections import Counter
warnings.filterwarnings('ignore')
REPO = Path('/home/z/my-project/minhaj-repo')
sys.path.insert(0, str(REPO / 'scripts'))
import importlib.util
_spec = importlib.util.spec_from_file_location('bs', REPO / 'scripts' / 'build-site.py')
bs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bs)
sys.path.insert(0, '/home/z/my-project/scripts')
from r874libv2 import pair_ok_v2

ENT = json.loads(unicodedata.normalize('NFC',
        Path('/home/z/my-project/scripts/r876-entries.json').read_text('utf-8')))
AR = re.compile(r'[\u0600-\u06FF]')
AR_LETTER = re.compile(r'[\u0621-\u064A]')
TR = re.compile(r'[āīūṭḍṣšḥẓʾʿṯḏḫǧĀĪŪṬḌṢḤẒ]')
WARN = ("Ce commentaire est un guide de lecture du manuel ; en cas de divergence "
        "d’expression, le manuel et sa traduction savante font foi.")

books = {}
for slug in ('taqtit-tanawi-2', 'hadith-1es'):
    d = json.loads((REPO / 'content' / 'books' / f'{slug}.json').read_text('utf-8'))
    les = {l['docId']: l for l in d.get('lessons', [])}
    i = d.get('intro') or {}
    if i.get('docId'): les[i['docId']] = i
    books[slug] = les

def fields(e):
    yield 'resume', e.get('resume') or ''
    for i, n in enumerate(e.get('notes') or []):
        yield f'notes[{i}]', str(n.get('note') or '')
    for i, s in enumerate(e.get('points') or []):
        yield f'points[{i}]', str(s)

errs = Counter(); details = []
for doc, e in ENT.items():
    slug = 'taqtit-tanawi-2' if doc.startswith('pdf-') else 'hadith-1es'
    lesson = books[slug].get(doc)
    if lesson is None:
        errs['doc_absent'] += 1; continue
    h = lesson.get('htmlFr') or ''
    # avertissement standard
    if (e.get('avertissement') or '').strip() != WARN:
        errs['avert'] += 1
    # ancres — moteur du builder
    _, restantes = bs.ancrer_notes(h, e)
    if restantes:
        errs['sans_ancre'] += len(restantes)
        for n in restantes:
            details.append((doc, 'ANCRE', str(n.get('cible'))[:80]))
    # typographie
    for fname, txt in fields(e):
        if '—' in txt: errs['tiret'] += 1; details.append((doc, 'TIRET', fname))
        if "'" in txt: errs['apostrophe_droite'] += 1; details.append((doc, 'APOS', fname))
        if txt.count('«') != txt.count('»'): errs['guillemets'] += 1; details.append((doc, 'GUIL', fname))
        if re.search(r'[ \t]{2,}', txt): errs['doubles_espaces'] += 1; details.append((doc, 'DBSP', fname))
        # gloses : chaque translit diacritique doit avoir de l'arabe à sa 1ʳᵉ occurrence
        seen_w = set()
        for m in re.finditer(r'(?<![\w\u0600-\u06FF])(['
                r'A-Za-z\u00C0-\u024F\u1E00-\u1EFF\u02BC\u02BE\u02BF\u2019-]{3,45})', txt):
            w = m.group(1)
            if not TR.search(w): continue
            wl = w.lower()
            if wl in seen_w: continue
            if wl in ('mālikite', 'mālikites'):
                continue
            seen_w.add(wl)
            after = txt[m.end():m.end() + 25]
            before = txt[max(0, m.start() - 25):m.start()]
            if not AR.search(after) and not AR.search(before):
                errs['sans_glose'] += 1; details.append((doc, 'GLOSE', f'{fname}: {w}'))
    # vocabulaire : paires validées
    for i, v in enumerate(e.get('vocabulaire') or []):
        ar, tr = v.get('ar') or '', v.get('translit') or ''
        if not (ar and tr and v.get('fr')):
            errs['vocab_incomplet'] += 1; details.append((doc, 'VOCAB', str(i)))
            continue
        if H.escape(ar) != ar and '&' in ar: pass
        if not AR_LETTER.search(ar):
            errs['vocab_ar_non_arabe'] += 1; details.append((doc, 'VAR', str(i)))
        elif not pair_ok_v2(tr, ar):
            errs['vocab_paire_ko'] += 1; details.append((doc, 'VPAIR', f'{tr}|{ar}'))
print('ERREURS :', dict(errs))
for d in details[:40]: print('  ', d)
