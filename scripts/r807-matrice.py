#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R807 — registre + matrice : tajwid-3es annexes (473-474) + création section sira-3es."""
import json, io

REPO = "/home/z/my-project/minhaj"
NOTE_TJ = "livrée R807 (annexes IA-4 : 473 = liste des sources réellement mobilisées + balise bibliographie officielle 404 ; 474 = index reconstruit à la lettre depuis l'intro officielle du JSON, docId 20267) — qa-lesson OK"
NOTE_SR_NEW = "livrée R807 (complétion IA-4, docIds 31901-31919 validés coordinateur — unique dans le repo) ; L17/L19 reconstruites IA-1 (trou de livraison : contenu khutba fusionné sous 31909, L19 absente), L18 khutbat al-widāʿ rebaptisée ; Khālid b. al-Walīd m. 21 H. corrigé (IA-4 : 42 H.) ; Tawba 118 exacte ; compositions ancrées sources fermes (Ibn Hishām, Bukhārī/Muslim, ar-Raḥīq, Fiqh al-sīra) — qa-lesson OK"
NOTE_SR_LEG = "posée avant R800 (ancien gabarit : glosses arabes en spans dir=rtl, sans rubrique retenir — statut historique conservé) ; exemptée des sondes de gabarit du QA (LEGACY r800-qa.py), qa-lesson standard OK"

# 1. registre : +21 (19 sira nouvelles + 2 tajwid annexes)
regp = f"{REPO}/scripts-translate/savant-registry.json"
reg = json.load(io.open(regp, encoding="utf-8"))
reg.setdefault("hand", [])
added = 0
for doc in [str(i) for i in range(31901, 31920)] + ["pdf-mut23h2z-473", "pdf-mut23h2z-474"]:
    if doc not in reg["hand"]:
        reg["hand"].append(doc); added += 1
io.open(regp, "w", encoding="utf-8").write(json.dumps(reg, ensure_ascii=False, indent=2) + "\n")
print(f"registre hand : +{added} → total {len(reg['hand'])}")

# 2. matrice
mp = f"{REPO}/scripts-translate/MATRICE-SOURCES.md"
lines = io.open(mp, encoding="utf-8").read().splitlines()

n_tj = 0
for i, ln in enumerate(lines):
    if ln.startswith("| tajwid-3es |") and (" bloquee |" in ln) and ("473" in ln.split("|")[3] or "474" in ln.split("|")[3]):
        cells = [c.strip() for c in ln.split("|")]
        cells[5] = "prete"
        cells[7] = NOTE_TJ
        lines[i] = "| " + " | ".join(cells[1:8]) + " |"
        n_tj += 1
assert n_tj == 2, f"attendu 2 bascules tajwid, obtenu {n_tj}"
s = "\n".join(lines) + "\n"

# 3. section sira-3es créée en fin de fichier
d = json.load(io.open(f"{REPO}/content/books/sira-3es.json", encoding="utf-8"))
row = ["| livre | n° | docId | titre | statut | référence source | notes |",
       "|---|---|---|---|---|---|---|"]
for n, x in enumerate(d["lessons"], 1):
    note = NOTE_SR_NEW if x["docId"] in {str(i) for i in range(31901, 31920)} else NOTE_SR_LEG
    row.append(f"| sira-3es | {n} | {x['docId']} | {x['titleFr']} | prete | — | {note} |")
section = ("\n### sira-3es — السيرة النبوية — 3e collège (0 restante actionnable ; livre livré R807 — 8 leçons héritées anciennes + 19 complétées sur docIds 31901-31919 validés coordinateur ; fascicule officiel toujours à recueillir)\n\n"
           + "\n".join(row) + "\n")
s = s.rstrip("\n") + "\n" + section
io.open(mp, "w", encoding="utf-8").write(s)
print(f"matrice : tajwid 473-474 → prete ; section sira-3es créée ({len(d['lessons'])} lignes)")
