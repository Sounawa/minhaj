#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R812 — parseur de la livraison IA-4 hadith-tanawi-2 (2 fichiers md, leçons 1-28).

Format md : « === docId pdf-hadtan2-NN | titleAr ... | titleFr ... === » puis
« ## AR » (html arabe) puis « ## FR » (html français). Sortie : tr-tmp/r812-parsed.json
{docId: {num, docId_brut, titleAr, titleFr, ar, fr}} + rapport de mapping.
"""
import io, json, re, sys

SRC = ["/home/z/my-project/upload/hadithtanawi2-partie1.md",
       "/home/z/my-project/upload/hadithtanawi2-partie2.md"]
OUT = "/home/z/my-project/minhaj/tr-tmp/r812-parsed.json"

HEAD = re.compile(r"^===\s*docId\s+(\S+)\s*\|\s*titleAr\s+(.*?)\s*\|\s*titleFr\s+(.*?)\s*===\s*$")
SEC = re.compile(r"^##\s+(AR|FR)\s*$")

parsed, order, errors = {}, [], []
for path in SRC:
    cur = None
    mode = None
    buf = {"AR": [], "FR": []}
    for raw in io.open(path, encoding="utf-8"):
        ln = raw.rstrip("\n")
        if ln.startswith("# ") or ln.startswith("#") and not ln.startswith("##") or ln.startswith("===>"):
            continue  # en-têtes et notes de clôture de la livraison (hors matière ; « ## AR/FR » préservés)
        m = HEAD.match(ln)
        if m:
            if cur:
                parsed[cur["docId"]]["ar"] = "\n".join(buf["AR"]).strip()
                parsed[cur["docId"]]["fr"] = "\n".join(buf["FR"]).strip()
            doc, ta, tf = m.group(1), m.group(2), m.group(3)
            cur = {"docId": doc, "titleAr": ta, "titleFr": tf, "ar": "", "fr": ""}
            parsed[doc] = cur
            buf = {"AR": [], "FR": []}
            mode = None
            continue
        if cur is None:
            continue
        s = SEC.match(ln)
        if s:
            mode = s.group(1)
            continue
        if mode:
            buf[mode].append(ln)
    if cur and (buf["AR"] or buf["FR"]):
        parsed[cur["docId"]]["ar"] = "\n".join(buf["AR"]).strip()
        parsed[cur["docId"]]["fr"] = "\n".join(buf["FR"]).strip()

keys = sorted(parsed.keys(), key=lambda d: int(re.sub(r"\D", "", d)))
for i, d in enumerate(keys, 1):
    parsed[d]["num"] = i
    order.append(d)
    if not parsed[d]["ar"] or not parsed[d]["fr"]:
        errors.append(f"{d}: AR={len(parsed[d]['ar'])}o FR={len(parsed[d]['fr'])}o (bloc manquant)")

print(f"leçons parsées : {len(keys)}")
print("ordre :", ", ".join(order[:4]), "...", order[-1])
for d in keys:
    p = parsed[d]
    print(f"  {p['num']:>2} {d} | {p['titleAr'][:44]} | {p['titleFr'][:48]} | AR {len(p['ar'])}o FR {len(p['fr'])}o")
if errors:
    print("ERREURS :"); [print(" ", e) for e in errors]; sys.exit(1)
io.open(OUT, "w", encoding="utf-8").write(json.dumps(parsed, ensure_ascii=False, indent=2) + "\n")
print(f"écrit : {OUT}")
