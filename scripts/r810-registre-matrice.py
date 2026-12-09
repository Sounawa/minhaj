#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R810 — registre + matrice : usul-qiyam-5ep livré (26 docIds → hand ; 26 lignes → prete)."""
import json, io, re

REPO = "/home/z/my-project/minhaj"
NOTE_R5 = ("livrée R810 (leçons IA-4 nettoyées : armature officielle de la matière selon l'introduction "
           "du livre ; versets recroisés IA-1 sur le corpus Tanzil ; hadiths recroisés — الثقلين reformulé "
           "aux versions attestées al-Tirmidhī « حسن صحيح » + clausule مسلم de Zayd b. Arqam, lieu corrigé "
           "عودة حجة الوداع, لا يشكر الله attribution rétablie Abū Dāwūd/Aḥmad ṣaḥīḥ ; ~40 garbles "
           "arabe/français corrigés ; copie IA-4 de l'intro rejetée au profit de la présentation canonique "
           "docId 22185 (table des matières omise chez IA-4 malgré l'annotation verbatim) ; التوزيع posé en "
           "cadre honnête sans tableau déduit ; index — entrée أدب الطاعة والبر retirée (aucune leçon du "
           "livre ne la porte) ; énoncés des activités non inventés, balises arabes honnêtes — fascicule à "
           "confronter depuis le scan local sans couche texte) — qa-lesson OK")

# 1. registre : +26 (200-225)
regp = f"{REPO}/scripts-translate/savant-registry.json"
reg = json.load(io.open(regp, encoding="utf-8"))
reg.setdefault("hand", [])
added = 0
for n in range(200, 226):
    doc = f"pdf-mut23h2t-{n}"
    if doc not in reg["hand"]:
        reg["hand"].append(doc); added += 1
io.open(regp, "w", encoding="utf-8").write(json.dumps(reg, ensure_ascii=False, indent=2) + "\n")
print(f"registre hand : +{added} → total {len(reg['hand'])}")
assert added == 26, f"attendu +26, obtenu +{added}"

# 2. matrice : 26 lignes usul-qiyam-5ep local → prete + note ; en-tête de section mis à jour
mp = f"{REPO}/scripts-translate/MATRICE-SOURCES.md"
txt = io.open(mp, encoding="utf-8").read()
lines = txt.splitlines()

n_flipped = 0
for i, ln in enumerate(lines):
    if ln.startswith("| usul-qiyam-5ep |") and " | local | " in ln:
        cells = [c.strip() for c in ln.split("|")]
        cells[5] = "prete"
        cells[7] = cells[7].rstrip() + " ; " + NOTE_R5
        lines[i] = "| " + " | ".join(cells[1:8]) + " |"
        n_flipped += 1
assert n_flipped == 26, f"attendu 26 bascules, obtenu {n_flipped}"

sec = "### usul-qiyam-5ep — أصول القيم — 5ᵉ primaire (24 restantes : 24 local, 0 bloquee)"
assert sec in lines, "en-tête de section 5ep introuvable"
lines[lines.index(sec)] = "### usul-qiyam-5ep — أصول القيم — 5ᵉ primaire (0 restante : 26 prete, 0 bloquee)"

io.open(mp, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(f"matrice : {n_flipped} lignes usul-qiyam-5ep → prete ; en-tête de section mis à jour")
