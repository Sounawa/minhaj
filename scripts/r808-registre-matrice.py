#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R808 — registre + matrice : rasm-wa-dabt-6ep livré (29 docIds → hand ; 29 lignes → prete)."""
import json, io, re

REPO = "/home/z/my-project/minhaj"
NOTE_R6 = ("livrée R808 (leçons IA-4 nettoyées : règles du rasm d'après Bahjat al-naẓar éd. Maʿkūl 2022 et tradition "
           "maghrébine ; exemples coraniques vérifiés IA-4 sur le rasm ʿuthmānī (Tanzil) et recroisés IA-1 ; garbles "
           "français L06/L07 corrigés, iʿrāb al-ʿAlaq 18 corrigé, artefact L28 nettoyé ; bays du matn et recensements "
           "officiels balisés honnêtement — fascicule local scan 130 p. sans couche texte : à consigner) — qa-lesson OK")

# 1. registre : +29 (652-680)
regp = f"{REPO}/scripts-translate/savant-registry.json"
reg = json.load(io.open(regp, encoding="utf-8"))
reg.setdefault("hand", [])
added = 0
for n in range(652, 681):
    doc = f"pdf-mut23h3a-{n}"
    if doc not in reg["hand"]:
        reg["hand"].append(doc); added += 1
io.open(regp, "w", encoding="utf-8").write(json.dumps(reg, ensure_ascii=False, indent=2) + "\n")
print(f"registre hand : +{added} → total {len(reg['hand'])}")
assert added == 29, f"attendu +29, obtenu +{added}"

# 2. matrice : 29 lignes rasm6 → prete + note ; en-tête de section mis à jour
mp = f"{REPO}/scripts-translate/MATRICE-SOURCES.md"
txt = io.open(mp, encoding="utf-8").read()
lines = txt.splitlines()

n_flipped = 0
for i, ln in enumerate(lines):
    if ln.startswith("| rasm-wa-dabt-6ep |") and " | local | " in ln:
        cells = [c.strip() for c in ln.split("|")]
        # ["", livre, n°, docId, titre, statut, référence, notes, ""]
        cells[5] = "prete"
        cells[7] = cells[7] + " ; " + NOTE_R6
        lines[i] = "| " + " | ".join(cells[1:8]) + " |"
        n_flipped += 1
assert n_flipped == 29, f"attendu 29 bascules, obtenu {n_flipped}"

s = "\n".join(lines)
s = s.replace(
    "### rasm-wa-dabt-6ep — الرسم والضبط — 6ᵉ primaire (fin) (29 restantes : 29 local, 0 bloquee)",
    "### rasm-wa-dabt-6ep — الرسم والضبط — 6ᵉ primaire (fin) (0 restante actionnable ; livre livré R808 — 29 leçons IA-4 nettoyées, bays du matn et recensements officiels à consigner du fascicule local scan sans couche texte)")

# le compte de la ligne récapitulative d'en-tête reste inchangé (convention des vagues)
io.open(mp, "w", encoding="utf-8").write(s + "\n")
print(f"matrice : 29 lignes rasm6 → prete ; en-tête de section mis à jour")
