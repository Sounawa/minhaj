#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R885 — extraction du texte plain de l'intro + 30 leçons de fiqh-3es
# (cibles de notes : fragments copiés du plain, un bloc à la fois).
import json, re
from html.parser import HTMLParser
from pathlib import Path

REPO = Path('/home/z/my-project/minhaj-repo')
OUT = Path('/home/z/my-project/work/r885')
OUT.mkdir(parents=True, exist_ok=True)

d = json.loads((REPO / 'content/books/fiqh-3es.json').read_text('utf-8'))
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


def plain(h):
    p = P()
    p.feed(h)
    p.close()
    t = ''.join(p.out)
    t = re.sub(r'[ \t ]+', ' ', t)
    t = '\n'.join(x.strip() for x in t.split('\n'))
    t = re.sub(r'\n{2,}', '\n', t)
    return t.strip()


out = []
intro = d.get('intro') or {}
if intro.get('docId'):
    out.append(f"########## INTRO — {intro['docId']} — {intro.get('titleFr', '')}\n")
    out.append(plain(intro.get('htmlFr') or ''))
    out.append('')
for i, l in enumerate(les, 1):
    h = l.get('htmlFr') or ''
    out.append(f"########## LEÇON {i} — {l['docId']} — {l.get('titleFr', '')}\n")
    out.append(plain(h))
    out.append('')
txt = '\n'.join(out)
(OUT / 'lecons-plain.txt').write_text(txt, 'utf-8')
print('chars:', len(txt))
for i, l in enumerate(les, 1):
    (OUT / f'l{i:02d}-plain.txt').write_text(plain(l.get('htmlFr') or ''), 'utf-8')
if intro.get('docId'):
    (OUT / 'l00-plain.txt').write_text(plain(intro.get('htmlFr') or ''), 'utf-8')
print('docIds:', [intro.get('docId')] + [l['docId'] for l in les])
