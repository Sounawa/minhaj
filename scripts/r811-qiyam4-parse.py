#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R811 — parseur de la livraison IA-4 « usul-qiyam-4ep » (2 fichiers md, docIds 30-54).

Vérifie le mapping docIds ↔ slots du JSON, extrait html (arabe) / htmlFr par leçon,
et dépose le contenu brut parsé dans tr-tmp/qiyam4-ia4.json pour les poses.
"""
import json, io, re, os

REPO = "/home/z/my-project/minhaj"
SRC = "/home/z/my-project/upload"
BOOK = f"{REPO}/content/books/usul-qiyam-4ep.json"

def parse_partie(path):
    txt = io.open(path, encoding="utf-8").read()
    sections = []
    parts = re.split(r"(?m)^# ", txt)
    for part in parts[1:]:
        lines = part.splitlines()
        titre = lines[0].strip()
        m = re.search(r"(?m)^docId (\S+)", part)
        if not m:
            continue
        doc = m.group(1)
        def bloc(tag):
            mm = re.search(r"(?m)^## " + tag + r"[^\n]*\n(.*?)(?=^## |^# |\Z)", part, re.S)
            return mm.group(1).strip() if mm else ""
        sections.append({"titre": titre, "docId": doc, "html": bloc("html \\(arabe\\)"), "htmlFr": bloc("htmlFr")})
    return sections

all_secs = []
for f in ("qiyam4ep-partie1-l30-42.md", "qiyam4ep-partie2-l43-54.md"):
    secs = parse_partie(os.path.join(SRC, f))
    print(f"{f} : {len(secs)} sections")
    all_secs.extend(secs)

d = json.load(io.open(BOOK, encoding="utf-8"))
slots = [L["docId"] for L in d["lessons"]]
parsed_ids = [s["docId"] for s in all_secs]

missing = [x for x in slots if x not in parsed_ids]
extra = [x for x in parsed_ids if x not in slots]
dup = [x for x in parsed_ids if parsed_ids.count(x) > 1]
print(f"slots JSON : {len(slots)} | sections parsées : {len(parsed_ids)}")
print("manquants :", missing or "aucun")
print("hors slots :", extra or "aucun")
print("doublons :", sorted(set(dup)) or "aucun")

by_doc = {s["docId"]: s for s in all_secs}
n_warn = 0
for i, L in enumerate(d["lessons"], 1):
    s = by_doc.get(L["docId"])
    if not s:
        n_warn += 1; continue
    if len(s["html"]) < 50 or len(s["htmlFr"]) < 50:
        print(f"AVERT : slot {i} {L['docId']} contenu court (ar={len(s['html'])}, fr={len(s['htmlFr'])})")

ok = not missing and not extra and not dup and n_warn == 0
print("MAPPING :", "OK" if ok else "ÉCHEC")

out = {s["docId"]: {"titre": s["titre"], "html": s["html"], "htmlFr": s["htmlFr"]} for s in all_secs}
io.open(f"{REPO}/tr-tmp/qiyam4-ia4.json", "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=1))
print(f"tr-tmp/qiyam4-ia4.json déposé ({len(out)} entrées)")
assert ok
