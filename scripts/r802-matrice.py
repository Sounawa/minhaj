#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R802 — registre + matrice pour les 56 poses (fikr-islami-tanawi-2, qiraat-tanawi-2 → 28/28 chacun)."""
import json, io, re

REPO = "/home/z/my-project/minhaj"
BOOKS = {
    "fikr-islami-tanawi-2": "livrée R802 (13 leçons IA-4 réattribuées par titre — mapping IA-4 décalé de 1 — et 15 rédigées IA-1 + 2 annexes repères) — arabe = composition de travail balisée, qa-lesson OK",
    "qiraat-tanawi-2": "livrée R802 (26 leçons IA-4 bays ash-Shāṭibiyya consignés + 2 séances d'activités composées + 2 annexes repères) — qa-lesson OK ; énoncés et bibliographie à recopier du fascicule",
}

# 1. registre
regp = f"{REPO}/scripts-translate/savant-registry.json"
reg = json.load(io.open(regp, encoding="utf-8"))
reg.setdefault("hand", [])
added = []
for book in BOOKS:
    d = json.load(io.open(f"{REPO}/content/books/{book}.json", encoding="utf-8"))
    for x in d["lessons"]:
        if len(x.get("htmlFr", "") or "") > 200 and x["docId"] not in reg["hand"]:
            reg["hand"].append(x["docId"]); added.append(x["docId"])
io.open(regp, "w", encoding="utf-8").write(json.dumps(reg, ensure_ascii=False, indent=2) + "\n")
print(f"registre hand : +{len(added)} → total {len(reg['hand'])}")

# 2. matrice : lignes détaillées (bloquee → prete)
mp = f"{REPO}/scripts-translate/MATRICE-SOURCES.md"
s = io.open(mp, encoding="utf-8").read()
lines = s.splitlines()
n_l = 0
for i, ln in enumerate(lines):
    for book, note in BOOKS.items():
        if ln.startswith(f"| {book} |") and " bloquee |" in ln:
            cells = [c.strip() for c in ln.split("|")]
            if len(cells) < 9:
                continue  # ligne de synthèse (pas une ligne détaillée)
            # ['', book, N, docId, titre, statut, pdfUrl, note, '']
            cells[5] = "prete"
            cells[7] = note
            lines[i] = "| " + " | ".join(cells[1:8]) + " |"
            n_l += 1
s = "\n".join(lines) + "\n"
assert n_l == 56, f"attendu 56 bascules, obtenu {n_l}"

# 3. notes de fusion des sections de livre
for book, note in BOOKS.items():
    old = re.search(rf"### {book} — [^\n]*\((\d+) restantes : 0 local, (\d+) bloquee\)", s)
    if old:
        s = s.replace(old.group(0), old.group(0).replace(
            f"({old.group(1)} restantes : 0 local, {old.group(2)} bloquee)",
            f"(0 restante actionnable ; livrée R802)"))
        print(f"note de section mise à jour : {book}")
# compteurs globaux bloquee des en-têtes du livre dans la vue d'ensemble
for book in BOOKS:
    s = re.sub(rf"(\| {book} \| [^|]+\| 28 \|) bloquee \|", r"\1 prete |", s)
io.open(mp, "w", encoding="utf-8").write(s)
print(f"matrice : {n_l} ligne(s) → prete")
