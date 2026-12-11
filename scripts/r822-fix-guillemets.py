#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R822 — passe typographique : guillemets droits " du texte FR (hors balises, hors attributs).
- " à l'intérieur d'un span « ... » → guillemets courbes imbriqués “ ” (convention R739)
- " hors span → paire « » française
Garde-fous : parité paire par span et hors spans ; longueur inchangée ; 0 " après.
Docs à parité impaire : laissés pour traitement manuel."""
import json, io, glob

def convert(fr):
    """retourne (nouvelle_chaine, n_spans, n_outside) ou (None, span_odd, out_odd)"""
    chars = list(fr)
    depth = 0            # profondeur balises
    fq = 0               # profondeur « »
    cur = []
    spans = []
    outside = []
    for i, ch in enumerate(fr):
        if ch == '<':
            depth += 1
        elif ch == '>':
            depth = max(0, depth - 1)
        elif depth == 0:
            if ch == '«':
                if cur:
                    spans.append(cur)
                cur = []
                fq += 1
            elif ch == '»':
                if cur:
                    spans.append(cur)
                cur = []
                fq = max(0, fq - 1)
            elif ch == '"':
                (cur if fq > 0 else outside).append(i)
    if cur:
        spans.append(cur)
    odd = [len(s) for s in spans if len(s) % 2] + ([len(outside)] if len(outside) % 2 else [])
    if odd:
        return None, odd, len(outside)
    for s in spans:
        for k, p in enumerate(s):
            chars[p] = '“' if k % 2 == 0 else '”'
    for k, p in enumerate(outside):
        chars[p] = '«' if k % 2 == 0 else '»'
    return ''.join(chars), sum(len(s) for s in spans), len(outside)

BOOKS = {}
fixed_docs, skipped, errors = [], [], []
for path in sorted(glob.glob('/home/z/my-project/minhaj/content/books/*.json')):
    book = path.rsplit('/', 1)[-1][:-5]
    d = json.load(io.open(path, encoding='utf-8'))
    changed = 0
    docs = []
    if d.get('intro'):
        docs.append(d['intro'])
    docs.extend(d.get('lessons', []))
    for obj in docs:
        fr = obj.get('htmlFr') or ''
        if not fr or '"' not in fr:
            continue
        new, odd, n_out = convert(fr)
        if new is None:
            skipped.append(f"{book}/{obj.get('docId')} — parités impaires {odd} (hors:{n_out})")
            continue
        if len(new) != len(fr):
            errors.append(f"{book}/{obj.get('docId')} : longueur changée !")
            continue
        # résiduels : ne compter que le texte hors balises (les attributs HTML gardent leurs ")
        t_depth, resid = 0, 0
        for ch in new:
            if ch == '<':
                t_depth += 1
            elif ch == '>':
                t_depth = max(0, t_depth - 1)
            elif t_depth == 0 and ch == '"':
                resid += 1
        if resid:
            errors.append(f"{book}/{obj.get('docId')} : {resid} quotes residuels dans le texte")
            continue
        obj['htmlFr'] = new
        fixed_docs.append(f"{book}/{obj.get('docId')}")
        changed += 1
    if changed:
        json.dump(d, io.open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        BOOKS[book] = changed

print(f"docs corrigés : {len(fixed_docs)} dans {len(BOOKS)} livres")
for b, n in sorted(BOOKS.items()):
    print(f"  {b} : {n}")
print(f"skipped (parité impaire → manuel) : {len(skipped)}")
for s in skipped:
    print(f"  {s}")
print(f"erreurs : {errors}")
