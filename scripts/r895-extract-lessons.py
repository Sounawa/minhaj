#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R895 — extraction du texte plain de l'intro (présentation, 18649) + 30 leçons
# de ulum-hadith-tanawi-1 (Manẓūma al-Bayqūniyya, comm. d'al-Zarqānī)
# (cibles de notes : fragments copiés du plain, un bloc à la fois).
import json, re
from html.parser import HTMLParser
from pathlib import Path

REPO = Path('/home/z/my-project/minhaj-repo')
OUT = Path('/home/z/my-project/work/r895')
OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'plain').mkdir(exist_ok=True)

d = json.loads((REPO / 'content/books/ulum-hadith-tanawi-1.json').read_text('utf-8'))
les = d['lessons']


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.skip += 1
        if tag in ('p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li', 'blockquote',
                   'tr', 'div', 'ul', 'ol', 'table'):
            self.out.append('\n')

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.skip = max(0, self.skip - 1)
        if tag in ('p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li', 'blockquote', 'tr', 'div'):
            self.out.append('\n')

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def plain(html):
    p = P()
    p.feed(html or '')
    t = ''.join(p.out)
    t = re.sub(r'[ \t\u00a0]+', ' ', t)
    t = re.sub(r' ?\n ?', '\n', t)
    t = re.sub(r'\n{2,}', '\n', t)
    return t.strip()


units = []
intro = d.get('intro') or {}
if intro.get('docId'):
    units.append((str(intro['docId']), intro.get('titleFr') or 'Introduction',
                  plain(intro.get('htmlFr') or '')))
for l in les:
    units.append((str(l['docId']), l.get('titleFr') or '', plain(l.get('htmlFr') or '')))

for doc, titre, t in units:
    f = OUT / 'plain' / f'{doc}.txt'
    f.write_text(f'### {titre}\n\n{t}\n', 'utf-8')
print('extraits :', len(units), 'unités →', OUT / 'plain')
print('total plain :', sum(len(t) for _, _, t in units), 'caractères')
