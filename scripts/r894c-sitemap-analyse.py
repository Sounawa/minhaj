#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R894c — analyse complète du sitemap du nouveau portail."""
import re, ssl, urllib.request, urllib.parse
from collections import Counter

CTX = ssl.create_default_context(); CTX.check_hostname = False; CTX.verify_mode = ssl.CERT_NONE
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64)"}
req = urllib.request.Request("https://www.habous.gov.ma/sitemap.xml", headers=UA)
with urllib.request.urlopen(req, timeout=60, context=CTX) as r:
    xml = r.read().decode("utf-8", "replace")
locs = re.findall(r"<loc>([^<]+)</loc>", xml)
print(f"total locs: {len(locs)}")

dec = [urllib.parse.unquote(u) for u in locs]
mots = Counter()
for u in dec:
    for seg in u.split("/")[3:]:
        for w in seg.split("-"):
            mots[w] += 1

interet = ["عتيق", "تعليم", "الكتب", "المدرسية", "دروس", "كتب", "مكتبة", "الرقمية", "أرجوزة", "عمدة", "البيان", "الرسم", "الضبط", "قرآن", "القرآن", "حديث", "فقه", "تفسير", "توحيد", "pdf", "PDF", "تحفيظ"]
print("\n== occurrence des mots-clés dans les URLs ==")
for w in interet:
    c = sum(1 for u in dec if w in u)
    if c: print(f"  {w:<12} {c}")

print("\n== URLs parlantes (عتيق / تعليم / كتب / مكتبة) ==")
seen = set(); n = 0
for u, d in zip(locs, dec):
    if any(w in d for w in ["عتيق", "تعليم", "الكتب", "مكتبة", "درس"]):
        if d not in seen:
            seen.add(d)
            print(f"  - {d[:150]}")
            n += 1
            if n > 60: break
if n == 0:
    print("  (aucune)")

print("\n== structure de 1er niveau ==")
top = Counter()
for d in dec:
    seg = d.split("/")
    if len(seg) > 3:
        top[seg[3]] += 1
for k, v in top.most_common(30):
    print(f"  {v:>5}  /{k[:80]}")
