#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R792-0 — réapplication du correctif R790 (régression badge IA-3).

IA-3 (pushes W100 32cad652 / W101 b037d59a) a réintroduit depuis sa copie
périmée les deux revendications hadith-tanawi-3/pdf-mut23h2n-27 et -28
dans scripts-ia3/savant-registry-ia3.json — les pages rendues 27/28
affichent à nouveau « Par IA-3 ». Retrait des DEUX entrées périmées
uniquement (les revendications légitimes 645/646 de W100/W101 conservées).
"""
import json
import os

HOME = "/home/z/my-project/minhaj-repo"
REG = f"{HOME}/scripts-ia3/savant-registry-ia3.json"
STALE = {
    "hadith-tanawi-3/pdf-mut23h2n-27",
    "hadith-tanawi-3/pdf-mut23h2n-28",
}

d = json.load(open(REG, encoding="utf-8"))
before = len(d["hand"])
present = [h for h in d["hand"] if h in STALE]
d["hand"] = [h for h in d["hand"] if h not in STALE]
d["note"] = d.get("note", "") + (
    " ⚠︎ R792-0 : les revendications hadith-tanawi-3/pdf-mut23h2n-27 et -28 "
    "sont PÉRIMÉES (leçons reposées et corrigées par IA-1 R787/R788) — ne les "
    "réintroduire sous aucun prétexte : fetch obligatoire avant tout push (R109)."
)
tmp = REG + ".tmp"
with open(tmp, "w", encoding="utf-8") as fh:
    json.dump(d, fh, ensure_ascii=False, indent=2)
    fh.write("\n")
os.replace(tmp, REG)
d2 = json.load(open(REG, encoding="utf-8"))
assert not (STALE & set(d2["hand"])), "revendication périmée encore présente"
print(f"✓ retirées : {present} — hand {before} → {len(d2['hand'])}")
