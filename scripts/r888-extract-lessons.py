#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R887 — extraction du texte plain de l'intro + 30 leçons de hadith-tanawi-2
# (cibles de notes : fragments copiés du plain, un bloc à la fois).
import json, re
from html.parser import HTMLParser
from pathlib import Path

REPO = Path('/home/z/my-project/minhaj-repo')
OUT = Path('/home/z/my-project/work/r888')
OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'plain').mkdir(exist_ok=True)

d = json.loads((REPO / 'content/books/hadith-tanawi-2.json').read_text('utf-8'))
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


index = []
intro = d.get('intro') or {}
if intro.get('docId'):
    t = plain(intro.get('htmlFr') or '')
    (OUT / 'plain' / f"{intro['docId']}.txt").write_text(t, 'utf-8')
    index.append({'doc': str(intro['docId']), 'kind': 'intro',
                  'title': intro.get('titleFr', ''), 'chars': len(t)})
for i, l in enumerate(les, 1):
    h = l.get('htmlFr') or ''
    t = plain(h)
    (OUT / 'plain' / f"{l['docId']}.txt").write_text(t, 'utf-8')
    index.append({'doc': str(l['docId']), 'kind': 'lesson', 'n': i,
                  'title': l.get('titleFr', ''), 'chars': len(t)})

(OUT / 'index.json').write_text(json.dumps(index, ensure_ascii=False, indent=1) + '\n', 'utf-8')
print(f'{len(index)} documents extraits')
for x in index:
    print(f"  {x['doc']:>8} l{x.get('n','-'):>2} {x['chars']:>6} car  {x['title'][:70]}")
