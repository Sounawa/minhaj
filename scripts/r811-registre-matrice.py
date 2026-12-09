#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R811 — registre + matrice : usul-qiyam-4ep livré (25 docIds → hand ; 25 lignes → prete)."""
import json, io, re

REPO = "/home/z/my-project/minhaj"
NOTE_R4 = ("livrée R811 (leçons IA-4 nettoyées : armature officielle de la matière selon l'introduction "
           "du livre ; versets recroisés IA-1 sur le corpus Tanzil — 25/25 conformes ; hadiths recroisés — "
           "إكرام ذي الشيبة reformulé à la version attestée Abū Dāwūd ; ~30 garbles arabe/français corrigés "
           "par les poses ; intro posée depuis la présentation canonique docId 22184 ; énoncés des activités "
           "non inventés, balises arabes honnêtes — fascicule à confronter, aucune copie locale du 4ᵉ) — "
           "qa-lesson OK")

# 1. registre : +25 (pdf-mut23h2n-30 + pdf-mut23h2o-31..54)
regp = f"{REPO}/scripts-translate/savant-registry.json"
reg = json.load(io.open(regp, encoding="utf-8"))
reg.setdefault("hand", [])
docs = ["pdf-mut23h2n-30"] + [f"pdf-mut23h2o-{n}" for n in range(31, 55)]
added = 0
for doc in docs:
    if doc not in reg["hand"]:
        reg["hand"].append(doc); added += 1
io.open(regp, "w", encoding="utf-8").write(json.dumps(reg, ensure_ascii=False, indent=2) + "\n")
print(f"registre hand : +{added} → total {len(reg['hand'])}")
assert added == 25, f"attendu +25, obtenu +{added}"

# 2. matrice : 25 lignes usul-qiyam-4ep bloquee → prete + note ; en-tête de section mis à jour
mp = f"{REPO}/scripts-translate/MATRICE-SOURCES.md"
txt = io.open(mp, encoding="utf-8").read()
lines = txt.splitlines()

n_flipped = 0
for i, ln in enumerate(lines):
    if ln.startswith("| usul-qiyam-4ep |") and " | bloquee | " in ln:
        cells = [c.strip() for c in ln.split("|")]
        cells[5] = "prete"
        cells[7] = cells[7].rstrip() + " ; " + NOTE_R4
        lines[i] = "| " + " | ".join(cells[1:8]) + " |"
        n_flipped += 1
assert n_flipped == 25, f"attendu 25 bascules, obtenu {n_flipped}"

sec = "### usul-qiyam-4ep — أصول القيم — 4ᵉ primaire (25 restantes : 0 local, 25 bloquee)"
assert sec in lines, "en-tête de section 4ep introuvable"
lines[lines.index(sec)] = "### usul-qiyam-4ep — أصول القيم — 4ᵉ primaire (0 restante : 25 prete, 0 bloquee)"

io.open(mp, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(f"matrice : {n_flipped} lignes usul-qiyam-4ep → prete ; en-tête de section mis à jour")
