#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R805 — registre + matrice pour taqtit-tanawi-3 (30 poses)."""
import json, io, re

REPO = "/home/z/my-project/minhaj"
BOOK = "taqtit-tanawi-3"
NOTE = "livrée R805 (livre complet — IA-4 : compositions pédagogiques fondées sur la science miqāt marocaine, matn poétique d'al-ʿAlamī introuvable en ligne, aucune bay inventée ; 24 leçons + 2 séances composées + annexes posées, 365-366 composées IA-1) — qa-lesson OK"

# 1. registre
regp = f"{REPO}/scripts-translate/savant-registry.json"
reg = json.load(io.open(regp, encoding="utf-8"))
reg.setdefault("hand", [])
added = 0
d = json.load(io.open(f"{REPO}/content/books/{BOOK}.json", encoding="utf-8"))
for x in d["lessons"]:
    if len(x.get("htmlFr", "") or "") > 200 and x["docId"] not in reg["hand"]:
        reg["hand"].append(x["docId"]); added += 1
io.open(regp, "w", encoding="utf-8").write(json.dumps(reg, ensure_ascii=False, indent=2) + "\n")
print(f"registre hand : +{added} → total {len(reg['hand'])}")

# 2. matrice : 30 lignes bloquee → prete
mp = f"{REPO}/scripts-translate/MATRICE-SOURCES.md"
s = io.open(mp, encoding="utf-8").read()
lines = s.splitlines()
n_l = 0
for i, ln in enumerate(lines):
    if ln.startswith(f"| {BOOK} |") and " bloquee |" in ln:
        cells = [c.strip() for c in ln.split("|")]
        if len(cells) < 8:
            continue
        cells[5] = "prete"
        cells[7] = NOTE
        lines[i] = "| " + " | ".join(cells[1:8]) + " |"
        n_l += 1
s = "\n".join(lines) + "\n"
assert n_l == 30, f"attendu 30 bascules, obtenu {n_l}"
m = re.search(rf"### {BOOK} — [^\n]*\((\d+) restantes : 0 local, (\d+) bloquee\)", s)
if m:
    s = s.replace(m.group(0), m.group(0).replace(
        f"({m.group(1)} restantes : 0 local, {m.group(2)} bloquee)",
        "(0 restante actionnable ; livre livré R805 ; matn poétique d'al-ʿAlamī et fascicule officiel toujours à recueillir)"))
io.open(mp, "w", encoding="utf-8").write(s)
print(f"matrice : {n_l} ligne(s) → prete ({BOOK})")
