#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R801 — registre + matrice pour la complétion IA-4 (tajwid-3es 447-450, 455-458 = 8 poses).
Bascule les 8 lignes bloquee (notées « non fournies » au R800) → prete avec note R801."""
import json, io, re

REPO = "/home/z/my-project/minhaj"
POSES = [f"pdf-mut23h2z-{n:03d}" for n in (447, 448, 449, 450, 455, 456, 457, 458)]

# 1. registre
regp = f"{REPO}/scripts-translate/savant-registry.json"
reg = json.load(io.open(regp, encoding="utf-8"))
reg.setdefault("hand", [])
added = [d for d in POSES if d not in reg["hand"]]
reg["hand"].extend(added)
io.open(regp, "w", encoding="utf-8").write(json.dumps(reg, ensure_ascii=False, indent=2) + "\n")
print(f"registre hand : +{len(added)} → total {len(reg['hand'])}")

# 2. matrice
mp = f"{REPO}/scripts-translate/MATRICE-SOURCES.md"
s = io.open(mp, encoding="utf-8").read()
n_prete = 0
for doc in POSES:
    pat = re.compile(r"(\| tajwid-3es \| \d+ \| " + doc +
                     r" \| [^|]+\|) bloquee \| ([^|]+) \| IA-4 n'a pas fourni cette leçon \(livraison partielle 09/12/2026\) ; archive\.org injoignable \(000\) ce jour — à re-sonder \|")
    s2 = pat.sub(lambda m: m.group(1) + " prete | " + m.group(2) +
                 " | livrée R801 (complétion de la livraison IA-4 : leçon fournie dans les parties 1/3) — composition balisée [A REMPLACER] + htmlFr format R777, qa-lesson OK ; bays balisés OCR, recroisement au commentaire à faire |", s)
    if s2 != s:
        n_prete += 1; s = s2
assert n_prete == 8, f"attendu 8 bascules, obtenu {n_prete}"

# 3. note de fusion IA-3 mise à jour (compteurs bloquee 10 → 2)
old = ("**0 restante actionnable (local)** ; 10 bloquee (tajwid-3es 447-450, 455-458, 473-474 — non fournies par la livraison "
       "partielle IA-4 du 09/12/2026, archive.org 000, à re-sonder). Mise à jour R800 : fikr-islami-tanawi-1 est livré 28/28 et "
       "tajwid-3es 18/28 (nettoyage de la livraison IA-4, compositions balisées [A REMPLACER], QA ok).")
new = ("**0 restante actionnable (local)** ; 2 bloquee (tajwid-3es 473-474, annexes non fournies par IA-4 — archive.org 000, à re-sonder). "
       "Mises à jour R800-R801 : fikr-islami-tanawi-1 est livré 28/28 et tajwid-3es 26/28 (R800 : 18 leçons ; R801 : complétion "
       "447-450 et 455-458 depuis les parties 1/3 d'IA-4 — compositions balisées [A REMPLACER], QA ok).")
assert s.count(old) == 1, "note fusion R800 introuvable"
s = s.replace(old, new)
io.open(mp, "w", encoding="utf-8").write(s)
print(f"matrice : {n_prete} ligne(s) → prete ; note de fusion mise à jour (2 bloquee restantes)")
