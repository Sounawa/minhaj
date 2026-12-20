#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R866 — Verdicts fins :
#  V1) cohérence des guillemets par profondeur (citation multi-paragraphes légitime ?)
#  V2) les 17 U+2019 de hadith-tanawi-2 : où ?
#  V3) convention titleFr corpus : ' droit vs U+2019 vs U+02BC
#  V4) fautes réelles de ]] : paragraphe déséquilibré contenant ]]
import json, os, re

ROOT = "/home/z/my-project/minhaj-repo/content/books"
books = sorted(f for f in os.listdir(ROOT) if f.endswith(".json"))

print("V1) Profondeur des guillemets (fr nodes) — anomalies = profondeur négative ou résiduelle")
bad = 0
for fn in books:
    b = json.load(open(f"{ROOT}/{fn}", encoding="utf-8"))
    docs = ([b["intro"]] if b.get("intro") else []) + b.get("lessons", [])
    for d in docs:
        if not d: continue
        h = d.get("htmlFr") or ""
        if not h.strip(): continue
        depth = 0
        for ch in re.sub(r"<[^>]+>", "", re.sub(r'<span[^>]*dir="rtl"[^>]*>.*?</span>', "", h, flags=re.S)):
            if ch == "«": depth += 1
            elif ch == "»":
                depth -= 1
                if depth < 0:
                    print(f"   NEG {fn} {d['docId']}"); bad += 1; depth = 0
        if depth != 0:
            print(f"   RESIDU {fn} {d['docId']} profondeur={depth}"); bad += 1
print(f"   -> {bad} anomalies de profondeur")

print()
print("V2) U+2019 dans htmlFr de hadith-tanawi-2 (nœuds texte)")
b = json.load(open(f"{ROOT}/hadith-tanawi-2.json", encoding="utf-8"))
docs = ([b["intro"]] if b.get("intro") else []) + b.get("lessons", [])
for d in docs:
    if not d: continue
    h = d.get("htmlFr") or ""
    if not h: continue
    t = re.sub(r"<[^>]+>", "", re.sub(r'<span[^>]*(?:dir="rtl"|lang="ar")[^>]*>.*?</span>', "\x01", h, flags=re.S))
    for m in re.finditer("\u2019", t):
        s = t[max(0, m.start()-45):m.start()+45].replace("\n", " ").replace("\x00", "").replace("\x01", "⟦AR⟧")
        print(f"   {d['docId']}: …{s}…")

print()
print("V3) titleFr : recensement codepoints apostrophe")
import collections
cnt = collections.Counter()
book_titles = collections.Counter()
for fn in books:
    b = json.load(open(f"{ROOT}/{fn}", encoding="utf-8"))
    for k in ("title", "titleFr"):
        v = b.get(k)
        if isinstance(v, str) and "'" in v or (v and "\u2019" in v or v and "\u02BC" in v):
            if "'" in v: book_titles["droite"] += 1
            if "\u2019" in v: book_titles["U2019"] += 1
            if "\u02BC" in v: book_titles["U02BC"] += 1
    docs = ([b["intro"]] if b.get("intro") else []) + b.get("lessons", [])
    for d in docs:
        if not d: continue
        v = d.get("titleFr") or ""
        if "'" in v: cnt["droite"] += 1
        if "\u2019" in v: cnt["U2019"] += 1
        if "\u02BC" in v: cnt["U02BC"] += 1
print(f"   leçons titleFr : {dict(cnt)}")
print(f"   titres de livres : {dict(book_titles)}")

print()
print("V4) ]] dans paragraphes à crochets DÉSÉQUILIBRÉS (seules vraies fautes)")
bad2 = 0
for fn in books:
    b = json.load(open(f"{ROOT}/{fn}", encoding="utf-8"))
    docs = ([b["intro"]] if b.get("intro") else []) + b.get("lessons", [])
    for d in docs:
        if not d: continue
        for field in ("html", "htmlFr"):
            v = d.get(field) or ""
            if not v: continue
            for i, p in enumerate(re.split(r"(?=<p[ >])", v)):
                if "]]" in p or "[[" in p:
                    net = p.count("[") - p.count("]")
                    if net != 0:
                        pp = re.sub(r"<[^>]+>", "", p)[:140].replace("\n", " ")
                        print(f"   {fn} {d['docId']} {field} p{i} net={net}: {pp}")
                        bad2 += 1
print(f"   -> {bad2} paragraphes fautifs")
