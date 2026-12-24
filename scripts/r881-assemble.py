#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R881-B — assemblage de la vague 21 : écriture de
# content/commentaires/tafsir-1es.json (30 entrées) + vérification
# du bloc d'ancrage de chaque note (relecture cible → bloc) + contre-lecture
# du fichier final (moteur du builder sur le fichier RE-LU du disque).
import json, re, sys, warnings
from pathlib import Path
warnings.filterwarnings('ignore')
REPO = Path('/home/z/my-project/minhaj-repo')
sys.path.insert(0, str(REPO / 'scripts'))
import importlib.util
_spec = importlib.util.spec_from_file_location('bs', REPO / 'scripts' / 'build-site.py')
bs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bs)

SLUG = 'tafsir-1es'
ENT = json.loads(Path('/home/z/my-project/scripts/r881-entries.json').read_text('utf-8'))

data = {'livre': SLUG, 'commentaires': {k: ENT[k] for k in sorted(ENT)}}
chemin = REPO / 'content' / 'commentaires' / f'{SLUG}.json'
chemin.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', 'utf-8')
print('écrit', chemin, len(ENT), 'entrées')

# --- contre-lecture : fichier re-lu du disque
back = json.loads(chemin.read_text('utf-8'))
assert back['livre'] == SLUG
assert len(back['commentaires']) == 30, len(back['commentaires'])

bd = json.loads((REPO / 'content' / 'books' / f'{SLUG}.json').read_text('utf-8'))
les = {l['docId']: l for l in bd.get('lessons', [])}
assert set(les) == set(back['commentaires']), 'clés ≠ leçons'
rest_total = 0
for doc, e in sorted(back['commentaires'].items()):
    h = les[doc].get('htmlFr') or ''
    _, rest = bs.ancrer_notes(h, e)
    rest_total += len(rest)
    if rest:
        print('SANS ANCRE', doc, [n.get('cible') for n in rest])
print('sans-ancre sur fichier re-lu :', rest_total)

# --- où tombent les ancres ? (bloc du builder contenant la cible)
print('\n--- blocs d’ancrage (aperçu) ---')
_RE_BLOC = re.compile(r'<(p|h[1-6]|li|blockquote)[^>]*>.*?</\1>', re.S | re.I)
for doc, e in sorted(back['commentaires'].items()):
    h = les[doc].get('htmlFr') or ''
    blocs = list(_RE_BLOC.finditer(h))
    normes = [bs._txt_norm(m.group(0)) for m in blocs]
    for i, n in enumerate(e.get('notes') or []):
        cible = bs._txt_norm(str(n.get('cible') or ''))
        idx = next((j for j, t in enumerate(normes) if cible in t), None)
        if idx is None:
            print(f'  {doc} note{i}: INTROUVABLE')
        else:
            frag = normes[idx][:60]
            print(f'  {doc} note{i}: bloc{idx} « {frag}… »')
