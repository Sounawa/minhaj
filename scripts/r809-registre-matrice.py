#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R809 — registre + matrice : usul-qiyam-6ep livré (25 docIds → hand ; 25 lignes → prete)."""
import json, io, re

REPO = "/home/z/my-project/minhaj"
NOTE_R6 = ("livrée R809 (leçons IA-4 nettoyées : armature officielle de la matière selon l'introduction "
           "du livre ; versets recroisés IA-1 sur le corpus Tanzil — 58 citations vérifiées ; hadiths "
           "recroisés — آية المنافق وإن صام وصلى confirmée dans les deux Ṣaḥīḥs, من لا يرحم, hadith de "
           "La Mecque et الثقلين reformulés aux versions attestées ; ~40 garbles arabe/français corrigés ; "
           "énoncés des activités non inventés, balises arabes honnêtes — fascicule ministériel "
           "invérifiable, portail habous hors service, copie locale absente) — qa-lesson OK")

# 1. registre : +25 (475-499)
regp = f"{REPO}/scripts-translate/savant-registry.json"
reg = json.load(io.open(regp, encoding="utf-8"))
reg.setdefault("hand", [])
added = 0
for n in range(475, 500):
    doc = f"pdf-mut23h2z-{n}"
    if doc not in reg["hand"]:
        reg["hand"].append(doc); added += 1
io.open(regp, "w", encoding="utf-8").write(json.dumps(reg, ensure_ascii=False, indent=2) + "\n")
print(f"registre hand : +{added} → total {len(reg['hand'])}")
assert added == 25, f"attendu +25, obtenu +{added}"

# 2. matrice : 25 lignes usul-qiyam-6ep bloquee → prete + note ; en-tête de section mis à jour
mp = f"{REPO}/scripts-translate/MATRICE-SOURCES.md"
txt = io.open(mp, encoding="utf-8").read()
lines = txt.splitlines()

n_flipped = 0
for i, ln in enumerate(lines):
    if ln.startswith("| usul-qiyam-6ep |") and " | bloquee | " in ln:
        cells = [c.strip() for c in ln.split("|")]
        # ["", livre, n°, docId, titre, statut, référence, notes, ""]
        cells[5] = "prete"
        cells[7] = cells[7].rstrip() + " ; " + NOTE_R6
        lines[i] = "| " + " | ".join(cells[1:8]) + " |"
        n_flipped += 1
assert n_flipped == 25, f"attendu 25 bascules, obtenu {n_flipped}"

sec = "### usul-qiyam-6ep — أصول القيم — 6ᵉ primaire (25 restantes : 0 local, 25 bloquee)"
assert sec in lines, "en-tête de section 6ep introuvable"
lines[lines.index(sec)] = "### usul-qiyam-6ep — أصول القيم — 6ᵉ primaire (0 restante : 25 prete, 0 bloquee)"

io.open(mp, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(f"matrice : {n_flipped} lignes rasm… → prete ; en-tête de section mis à jour")
