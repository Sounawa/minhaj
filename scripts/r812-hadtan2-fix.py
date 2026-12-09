#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R812 — ré-oss des leçons 6, 23, 28 de hadith-tanawi-2 après corrections
(0 arabe dans le FR : zbn → racine zābana ; msTrsl → mustarsil ; nom Ḥubs b. Sharāhīl ;
retrait des notes de clôture IA-4 qui avaient fuité dans le FR de la leçon 28)."""
import sys, json, io, importlib.util
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r812_hadtan2_lib import build_lesson, REPO, BOOK


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


A = load("r812_hadtan2_a", "/home/z/my-project/minhaj/scripts/r812-hadtan2-a.py")
D = load("r812_hadtan2_d", "/home/z/my-project/minhaj/scripts/r812-hadtan2-d.py")

parsed = json.load(io.open(f"{REPO}/tr-tmp/r812-parsed.json", encoding="utf-8"))
book = json.load(io.open(f"{REPO}/content/books/{BOOK}.json", encoding="utf-8"))
TITLES = {x["docId"]: (x["titleAr"], x["titleFr"]) for x in book["lessons"]}
SECS = {**A.SECS, **D.SECS}
RETENIR = {**A.RETENIR, **D.RETENIR}

REDONE = []
for n in (6, 23, 28):
    doc = f"pdf-hadtan2-{n}"
    p = parsed[f"pdf-hadtan2-{n:02d}"]
    ta, tf = TITLES[doc]
    built = build_lesson(n, doc, ta, tf, p["ar"], p["fr"], SECS[doc], RETENIR[doc])
    slot = [x for x in book["lessons"] if x["docId"] == doc][0]
    slot["html"], slot["htmlFr"] = built["html"], built["htmlFr"]
    REDONE.append(doc)

io.open(f"{REPO}/content/books/{BOOK}.json", "w", encoding="utf-8").write(
    json.dumps(book, ensure_ascii=False, indent=2) + "\n")
print("ré-oss :", ", ".join(REDONE))
