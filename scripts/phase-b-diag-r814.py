#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Diagnostic phase B R814 — balises non appariées, h1 manquants, span mixte,
guillemets non appariés, mots doublés, ponctuation résiduelle."""
import json, os, re

BOOKS = '/home/z/my-project/minhaj/content/books'
TAGS = ('h1', 'h2', 'h3', 'h4', 'p', 'dl', 'dt', 'dd', 'ul', 'ol', 'li', 'strong', 'em',
        'table', 'thead', 'tbody', 'tr', 'td', 'th', 'blockquote', 'sup', 'sub', 'small', 'span', 'div')

def docs_all():
    for fn in sorted(os.listdir(BOOKS)):
        if not fn.endswith('.json'):
            continue
        d = json.load(open(f'{BOOKS}/{fn}', encoding='utf-8'))
        bid = d['id']
        intro = d.get('intro') or {}
        if isinstance(intro, dict) and (intro.get('htmlFr') or '').strip():
            yield bid, f'{bid}/intro({intro.get("docId")})', intro, 'htmlFr'
        for l in d.get('lessons', []):
            if (l.get('htmlFr') or '').strip():
                yield bid, f'{bid}/{l["docId"]}', l, 'htmlFr'

print('=== 1. BALISES NON APPARIÉES ===')
for bid, did, obj, fld in docs_all():
    html = re.sub(r'<!--.*?-->', '', obj[fld], flags=re.S)
    for tag in TAGS:
        o = len(re.findall(rf'<{tag}[\s>]', html))
        c = len(re.findall(rf'</{tag}>', html))
        if o != c:
            # contexte : dernière ouverture sans fermeture
            depth = 0; last_open = -1
            for m in re.finditer(rf'<{tag}[\s>]|</{tag}>', html):
                if m.group(0).startswith('</'):
                    depth -= 1
                else:
                    depth += 1
                    if depth == 2:
                        last_open = m.start(); break
            ctx = html[last_open:last_open+160] if last_open >= 0 else '?'
            print(f'{did} : <{tag}> {o}/{c} | ctx: {ctx[:130]!r}')

print()
print('=== 2. H1 MANQUANTS ===')
for bid, did, obj, fld in docs_all():
    if did.split('/')[-1].startswith('intro'):
        continue
    html = obj[fld]
    if '<h1' not in html:
        print(f'{did} : début = {html[:140]!r}')

print()
print('=== 3. SPAN dir=rtl SANS lang=ar ===')
for bid, did, obj, fld in docs_all():
    for m in re.finditer(r'<span([^>]*)>', obj[fld]):
        at = m.group(1)
        if ('dir="rtl"' in at) != ('lang="ar"' in at):
            print(f'{did} : attrs = {at!r}')

print()
print('=== 4. GUILLEMETS NON APPARIÉS (30) ===')
for bid, did, obj, fld in docs_all():
    h = re.sub(r'<!--.*?-->', '', obj[fld], flags=re.S)
    t = re.sub(r'<[^>]+>', '', h).replace('&nbsp;', '\u00a0')
    if t.count('«') != t.count('»'):
        print(f'{did} : «={t.count("«")} »={t.count("»")}')

print()
print('=== 5. MOTS DOUBLÉS (contextes) ===')
n = 0
for bid, did, obj, fld in docs_all():
    h = re.sub(r'<!--.*?-->', '', obj[fld], flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', h).replace('&nbsp;', ' ')
    t = re.sub(r'\s+', ' ', t)
    for m in re.finditer(r'([\w\u00c0-\u024f\u02bf\u02be\u2019]{5,})( \1){1,}', t):
        n += 1
        if n <= 50:
            print(f'{did} : …{t[max(0,m.start()-40):m.end()+40]}…')
print('total mots doublés :', n)

print()
print('=== 6. PONCTUATION RÉSIDUELLE (espace simple avant ;:!?) ===')
for bid, did, obj, fld in docs_all():
    h = re.sub(r'<!--.*?-->', '', obj[fld], flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', h).replace('&nbsp;', '\u00a0')
    t = re.sub(r'\s+', ' ', t)
    for m in re.finditer(r'[ ][;:!?]', t):
        if n < 200:
            print(f'{did} : …{t[max(0,m.start()-50):m.start()+20]}…')
            n += 1
