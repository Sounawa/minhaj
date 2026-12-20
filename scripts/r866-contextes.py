#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R866 — Contexte détaillé de chaque catégorie de findings pour décision DUR vs convention
import json, os, re

ROOT = "/home/z/my-project/minhaj-repo/content/books"
books = sorted(f for f in os.listdir(ROOT) if f.endswith(".json"))

def ctx(v, pos, w=110):
    s = v[max(0, pos-w):pos+w].replace("\n", " ")
    return s

for fn in books:
    b = json.load(open(f"{ROOT}/{fn}", encoding="utf-8"))
    docs = ([b["intro"]] if b.get("intro") else []) + b.get("lessons", [])
    for d in docs:
        if not d: continue
        did = d.get("docId", "?")
        for field in ("html", "htmlFr"):
            v = d.get(field) or ""
            if not v: continue
            # E) badges vides
            for m in re.finditer(r"\[[^\[\]]*[:：]\s*\]", v):
                print(f"E_BADGE {fn} {did} {field}: {ctx(v, m.start())!r}")
            # E) doubles crochets
            for m in re.finditer(r"\]\]|\[\[", v):
                print(f"DBL_CROCH {fn} {did} {field}: {ctx(v, m.start())!r}")
        # F2) p vides (htmlFr)
        h = d.get("htmlFr") or ""
        for m in re.finditer(r"<p(?:\s[^>]*)?>\s*(?:&nbsp;)?\s*</p>", h):
            print(f"P_VIDE {fn} {did} htmlFr: {ctx(h, m.start())!r}")
        # I) h1 multiples
        nh = len(re.findall(r"<h1[ >]", h))
        if nh > 1:
            for m in re.finditer(r"<h1[ >]", h):
                print(f"H1_MULT {fn} {did}: #{m.start()} {ctx(h, m.start())!r}")
        # B2) spans RTL déséquilibrés (htmlFr)
        for m in re.finditer(r'<span[^>]*dir="rtl"[^>]*>(.*?)</span>', h, flags=re.S):
            so, sc = m.group(1).count("«"), m.group(1).count("»")
            if so != sc:
                inner = m.group(1)[:160].replace("\n", " ")
                print(f"SPAN_RTL {fn} {did}: {so}«/{sc}» inner={inner!r}")
