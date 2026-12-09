#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R800 — registre + matrice pour la livraison IA-4 nettoyée (fikr1 28 + tajwid 18 = 46 poses).
Ajoute les docIds posés au registre hand ; bascule les lignes matrice bloquee → prete avec note
de livraison ; consigne les 10 slots tajwid non fournis (IA-4 livraison partielle)."""
import json, io, re

REPO = "/home/z/my-project/minhaj"

POSES = [f"pdf-mut23h2y-{n:03d}" for n in range(419, 447)] \
      + [f"pdf-mut23h2z-{n:03d}" for n in (451, 452, 453, 454, 459, 460, 461, 462, 463, 464,
                                           465, 466, 467, 468, 469, 470, 471, 472)]
NON_FOURNIS = [f"pdf-mut23h2z-{n:03d}" for n in (447, 448, 449, 450, 455, 456, 457, 458, 473, 474)]

# 1. registre hand
regp = f"{REPO}/scripts-translate/savant-registry.json"
reg = json.load(io.open(regp, encoding="utf-8"))
reg.setdefault("hand", [])
added = [d for d in POSES if d not in reg["hand"]]
reg["hand"].extend(added)
io.open(regp, "w", encoding="utf-8").write(json.dumps(reg, ensure_ascii=False, indent=2) + "\n")
print(f"registre hand : +{len(added)} docId(s) → total {len(reg['hand'])}")

# 2. matrice : bascule des lignes
mp = f"{REPO}/scripts-translate/MATRICE-SOURCES.md"
s = io.open(mp, encoding="utf-8").read()
n_prete, n_note = 0, 0
for doc in POSES:
    pat = re.compile(r"(\| (?:tajwid-3es|fikr-islami-tanawi-1) \| \d+ \| " + doc +
                     r" \| [^|]+\|) bloquee \| ([^|]+) \| archive\.org injoignable \(429/000\) ce jour ; 0 doublon pdfUrl ; à revérifier \|")
    def repl(m, doc=doc):
        return (m.group(1) + " prete | " + m.group(2) + " | livrée R800 — nettoyage de la livraison IA-4 "
                "(composition de travail [A REMPLACER] + htmlFr structuré au format R777, qa-lesson OK) "
                + ("; bays balisés OCR, recroisement au commentaire al-Nujūm aṭ-Ṭawāliʿ à faire" if doc.startswith("pdf-mut23h2z") else "")
                + " |")
    s2 = pat.sub(repl, s)
    if s2 != s:
        n_prete += 1; s = s2
for doc in NON_FOURNIS:
    pat = re.compile(r"(\| tajwid-3es \| \d+ \| " + doc +
                     r" \| [^|]+\|) bloquee \| ([^|]+) \| archive\.org injoignable \(429/000\) ce jour ; 0 doublon pdfUrl ; à revérifier \|")
    s2 = pat.sub(lambda m: m.group(1) + " bloquee | " + m.group(2) +
                 " | IA-4 n'a pas fourni cette leçon (livraison partielle 09/12/2026) ; archive.org injoignable (000) ce jour — à re-sonder |", s)
    if s2 != s:
        n_note += 1; s = s2
print(f"matrice : {n_prete} ligne(s) → prete, {n_note} ligne(s) notées non fournies")
assert n_prete == 46, f"attendu 46 bascules, obtenu {n_prete}"
assert n_note == 10, f"attendu 10 notes, obtenu {n_note}"

# 3. note de fusion IA-3 (ligne 269) mise à jour
old = ("**0 restante actionnable (local)** ; 56 bloquee (tajwid-3es 28, fikr-islami-tanawi-1 28 — archive.org 429, à re-sonder). "
       "tafsir-3es (43/43), tafsir-tanawi-3 (29/29), usul-fiqh-tanawi-2 (30/30) et usul-fiqh-tanawi-3 (30/30) sont clos et vérifiés en ligne.")
new = ("**0 restante actionnable (local)** ; 10 bloquee (tajwid-3es 447-450, 455-458, 473-474 — non fournies par la livraison "
       "partielle IA-4 du 09/12/2026, archive.org 000, à re-sonder). Mise à jour R800 : fikr-islami-tanawi-1 est livré 28/28 et "
       "tajwid-3es 18/28 (nettoyage de la livraison IA-4, compositions balisées [A REMPLACER], QA ok). "
       "tafsir-3es (43/43), tafsir-tanawi-3 (29/29), usul-fiqh-tanawi-2 (30/30 — audité R800 contre la compilation IA-4 : conforme) "
       "et usul-fiqh-tanawi-3 (30/30) sont clos et vérifiés en ligne.")
assert s.count(old) == 1, "note fusion introuvable"
s = s.replace(old, new)
io.open(mp, "w", encoding="utf-8").write(s)
print("note de fusion IA-3 mise à jour")
