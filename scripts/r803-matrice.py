#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R803 — registre + matrice pour qiraat-tanawi-3 (23 poses) ; fikr2 fusion R803 (notes de fusion)."""
import json, io, re

REPO = "/home/z/my-project/minhaj"
BOOK = "qiraat-tanawi-3"
NOTE = "livrée R803 (21 leçons IA-4 — dernier tiers de la Shāṭibiyya bays 343-444 consigné + 2 séances d'activités composées + notices al-Shāṭibī/Ibn al-Qāṣḥ + 2 annexes repères) — qa-lesson OK"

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

# 2. matrice
mp = f"{REPO}/scripts-translate/MATRICE-SOURCES.md"
s = io.open(mp, encoding="utf-8").read()
lines = s.splitlines()
n_l = 0
for i, ln in enumerate(lines):
    if ln.startswith(f"| {BOOK} |") and " bloquee |" in ln:
        cells = [c.strip() for c in ln.split("|")]
        if len(cells) < 9:
            continue
        cells[5] = "prete"
        cells[7] = NOTE
        lines[i] = "| " + " | ".join(cells[1:8]) + " |"
        n_l += 1
s = "\n".join(lines) + "\n"
assert n_l == 23, f"attendu 23 bascules, obtenu {n_l}"
old = re.search(rf"### {BOOK} — [^\n]*\((\d+) restantes : 0 local, (\d+) bloquee\)", s)
if old:
    s = s.replace(old.group(0), old.group(0).replace(
        f"({old.group(1)} restantes : 0 local, {old.group(2)} bloquee)",
        "(0 restante actionnable ; livrée R803)"))
s = re.sub(rf"(\| {BOOK} \| [^|]+\| 23 \|) bloquee \|", r"\1 prete |", s)
# notes de fusion fikr2 dans les sections
s = s.replace("(0 restante actionnable ; livrée R802)",
              "(0 restante actionnable ; livrée R802 ; fusion R803 des parties 1 et 3 IA-4 — 11 leçons remplacées)")
io.open(mp, "w", encoding="utf-8").write(s)
print(f"matrice : {n_l} ligne(s) → prete (qiraat-tanawi-3)")
