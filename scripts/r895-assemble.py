#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R895-B — assemblage de la vague 35 : écriture de
# content/commentaires/ulum-hadith-tanawi-1.json (31 entrées : intro 18649
# + 30 leçons) + contre-lecture du fichier final (moteur du builder sur le
# fichier RE-LU du disque).
import json, re, sys, warnings
from pathlib import Path
warnings.filterwarnings('ignore')
REPO = Path('/home/z/my-project/minhaj-repo')
sys.path.insert(0, str(REPO / 'scripts'))
import importlib.util
_spec = importlib.util.spec_from_file_location('bs', REPO / 'scripts' / 'build-site.py')
bs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bs)

SLUG = 'ulum-hadith-tanawi-1'
ENT = json.loads(Path(REPO / 'scripts' / 'r895-entries.json').read_text('utf-8'))


def canon_txt(s):
    # canonisation madda décomposée (tolérance du validateur établi, forme imprimée)
    return str(s).replace(chr(0x622), chr(0x627) + chr(0x653))


# canonisation champ par champ : les cibles verbatim (ordre d'impression du livre)
# ne doivent PAS être retouchées
for e in ENT.values():
    e['resume'] = canon_txt(e.get('resume') or '')
    for n in e.get('notes') or []:
        n['note'] = canon_txt(str(n.get('note') or ''))
    e['points'] = [canon_txt(s) for s in e.get('points') or []]
    for v in e.get('vocabulaire') or []:
        for f in ('ar', 'fr', 'translit'):
            v[f] = canon_txt(v.get(f) or '')
    for f in ('auteur', 'avertissement'):
        if f in e:
            e[f] = canon_txt(e[f])

data = {'livre': SLUG, 'commentaires': {k: ENT[k] for k in sorted(ENT)}}
chemin = REPO / 'content' / 'commentaires' / f'{SLUG}.json'
chemin.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', 'utf-8')
print('écrit', chemin, len(ENT), 'entrées')

# --- contre-lecture : fichier re-lu du disque
back = json.loads(chemin.read_text('utf-8'))
assert back['livre'] == SLUG
assert len(back['commentaires']) == 31, len(back['commentaires'])

bd = json.loads((REPO / 'content' / 'books' / f'{SLUG}.json').read_text('utf-8'))
les = {str(l['docId']): l for l in bd.get('lessons', [])}
intro = bd.get('intro') or {}
if intro.get('docId'):
    les[str(intro['docId'])] = {'docId': str(intro['docId']), 'htmlFr': intro.get('htmlFr') or ''}
assert set(les) == set(back['commentaires']), 'clés ≠ leçons+intro'
rest_total = 0
for doc, e in sorted(back['commentaires'].items()):
    h = les[doc].get('htmlFr') or ''
    _, rest = bs.ancrer_notes(h, e)
    rest_total += len(rest)
    if rest:
        print('SANS ANCRE', doc, [n.get('cible') for n in rest])
print('sans-ancre sur fichier re-lu :', rest_total)

# --- où tombent les ancres ? (bloc du builder contenant la cible)
print('\n--- blocs d’ancrage (aperçu, 1ʳᵉ note par leçon) ---')
_RE_BLOC = re.compile(r'<(p|h[1-6]|li|blockquote)[^>]*>.*?</\1>', re.S | re.I)
manque = 0
for doc, e in sorted(back['commentaires'].items()):
    h = les[doc].get('htmlFr') or ''
    blocs = list(_RE_BLOC.finditer(h))
    normes = [bs._txt_norm(m.group(0)) for m in blocs]
    n0 = (e.get('notes') or [{}])[0]
    cible = bs._txt_norm(str(n0.get('cible') or ''))
    idx = next((j for j, t in enumerate(normes) if cible in t), None)
    if idx is None:
        print(f'  {doc} note0: INTROUVABLE'); manque += 1
    else:
        frag = normes[idx][:55]
        print(f'  {doc} note0: bloc{idx} « {frag}… »')
print('blocs introuvables :', manque)
