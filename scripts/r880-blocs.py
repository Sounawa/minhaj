#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R880 — aperçu des blocs (p/h/li/blockquote) de chaque leçon de sira-3es :
# un bloc par ligne, pour choisir des cibles de notes ancrées au littéral.
import json, re
from pathlib import Path

REPO = Path('/home/z/my-project/minhaj-repo')
OUT = Path('/home/z/my-project/work/r880')

d = json.loads((REPO / 'content/books/sira-3es.json').read_text('utf-8'))
RE_BLOC = re.compile(r'<(p|h[1-6]|li|blockquote)[^>]*>.*?</\1>', re.S | re.I)

lines = []
for i, l in enumerate(d['lessons'], 1):
    h = l.get('htmlFr') or ''
    lines.append(f'===== LEÇON {i} — {l["docId"]} — {l.get("titleFr","")}')
    for j, m in enumerate(RE_BLOC.finditer(h)):
        tag = m.group(1)
        t = re.sub(r'<[^>]+>', '', m.group(0))
        t = re.sub(r'\s+', ' ', t).strip()
        lines.append(f'  [{j}][{tag}] {t}')
    lines.append('')
(OUT / 'blocs-apercu.txt').write_text('\n'.join(lines), 'utf-8')
print('blocs-apercu.txt écrit,', len(lines), 'lignes')
