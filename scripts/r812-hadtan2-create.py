#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R812 — création des 28 slots de content/books/hadith-tanawi-2.json
(docIds provisoires pdf-hadtan2-1 → 28, zéro-padding de la livraison IA-4 normalisé ;
titres IA-4 avec corrections IA-1 consignées au worklog : L9 المراطلة → المُراطَبة
[العرايا والمُراطَبات du Muwaṭṭaʾ], L4 jâʾiḥa → jaʾiḥa en FR).
Retire la clé « unpublished » (le livre devient publié avec 28 leçons posées)."""
import json, io, re

REPO = "/home/z/my-project/minhaj"
BOOK = "hadith-tanawi-2"
PATH = f"{REPO}/content/books/{BOOK}.json"

parsed = json.load(io.open(f"{REPO}/tr-tmp/r812-parsed.json", encoding="utf-8"))

TITLE_FIXES_AR = {"pdf-hadtan2-09": ("المراطلة والمبادلة", "المُراطَبة والمبادلة")}
TITLE_FIXES_FR = {"pdf-hadtan2-04": ("La jâʾiḥa (calamité)", "La jaʾiḥa (calamité)"),
                  "pdf-hadtan2-09": ("La murāṭala et la mubādala", "La murāṭaba et la mubādala")}

d = json.load(io.open(PATH, encoding="utf-8"))
assert d["lessons"] == [], "refus : des slots existent déjà"
keys = sorted(parsed.keys(), key=lambda s: int(re.sub(r"\D", "", s)))
assert len(keys) == 28, len(keys)

lessons = []
for k in keys:
    p = parsed[k]
    n = int(k.rsplit("-", 1)[1])           # pdf-hadtan2-01 → 1 (suffixe après le dernier tiret)
    doc = f"pdf-hadtan2-{n}"
    ta, tf = p["titleAr"], p["titleFr"]
    if k in TITLE_FIXES_AR:
        ta = ta.replace(*TITLE_FIXES_AR[k])
    if k in TITLE_FIXES_FR:
        tf = tf.replace(*TITLE_FIXES_FR[k])
    lessons.append({"docId": doc, "titleAr": ta, "titleFr": tf, "html": "", "htmlFr": ""})

d["lessons"] = lessons
d.pop("unpublished", None)
io.open(PATH, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
print(f"{BOOK}.json : {len(lessons)} slots créés ({lessons[0]['docId']} → {lessons[-1]['docId']}) ; clé « unpublished » retirée")
for l in (lessons[0], lessons[8], lessons[-1]):
    print(f"  {l['docId']} | {l['titleAr'][:40]} | {l['titleFr'][:50]}")
