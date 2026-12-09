#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R812 — registre + matrice + miroir : hadith-tanawi-2 livré (28 docIds → hand 1572 ;
28 lignes matrice → prete ; miroir racine savant-registry.json resynchronisé du fait foi)."""
import json, io, re, shutil

REPO = "/home/z/my-project/minhaj"
NOTE_H2 = ("livrée R812 (leçons IA-4 nettoyées : armature officielle du composant الحديث 2ᵉ secondaire "
           "ancrée sur le Muwaṭṭaʾ riwāya Yaḥyā b. Yaḥyā al-Laythī et le commentaire al-Zarqānī ; balises "
           "de travail IA-4 conservées et fermées « — A REMPLACER » ; ~40 garbles corrigés IA-1, traduction "
           "intégrale IA-1, rubrique retenir ; docIds provisoires pdf-hadtan2-1→28 — numérotation officielle "
           "du coordinateur à venir ; confrontation au scan local hadith-2-thanawi_text.pdf 200 p. à faire) "
           "— qa-lesson OK")

# 1. registre fait foi : +28 (pdf-hadtan2-1 → 28)
regp = f"{REPO}/scripts-translate/savant-registry.json"
reg = json.load(io.open(regp, encoding="utf-8"))
reg.setdefault("hand", [])
added = 0
for n in range(1, 29):
    doc = f"pdf-hadtan2-{n}"
    if doc not in reg["hand"]:
        reg["hand"].append(doc); added += 1
io.open(regp, "w", encoding="utf-8").write(json.dumps(reg, ensure_ascii=False, indent=2) + "\n")
print(f"registre fait foi : +{added} → total {len(reg['hand'])}")
assert added == 28, f"attendu +28, obtenu {added}"

# 2. miroir racine : copie octet pour octet du fait foi
rootp = f"{REPO}/savant-registry.json"
shutil.copyfile(regp, rootp)
check = json.load(io.open(rootp, encoding="utf-8"))
print(f"miroir racine resynchronisé : hand {len(check['hand'])}")
assert open(regp, "rb").read() == open(rootp, "rb").read(), "miroir ≠ fait foi"

# 3. matrice : nouvelle section hadith-tanawi-2 (28 lignes prete) en fin de fichier
mp = f"{REPO}/scripts-translate/MATRICE-SOURCES.md"
txt = io.open(mp, encoding="utf-8").read()
assert "### hadith-tanawi-2" not in txt, "section déjà présente"

parsed = json.load(io.open(f"{REPO}/tr-tmp/r812-parsed.json", encoding="utf-8"))
rows = []
for n in range(1, 29):
    p = parsed[f"pdf-hadtan2-{n:02d}"]
    rows.append(f"| hadith-tanawi-2 | {n} | pdf-hadtan2-{n} | {p['titleAr']} | prete | — | {NOTE_H2} |")

section = ("\n### hadith-tanawi-2 — الحديث — 2e secondaire (0 restante actionnable ; livre livré R812 — 28 slots créés et complétés "
           "sur docIds provisoires pdf-hadtan2-1→28 ; armature officielle du composant الحديث sur la plateforme drousseï ; "
           "scan local hadith-2-thanawi_text.pdf (200 p., couche texte) acquis pour la confrontation des sélections et libellés ; "
           "leçon 29 officielle « دعم وتثبيت » sans contenu IA-4 — séance de révision, non créée)\n\n"
           "| livre | n° | docId | titre | statut | référence source | notes |\n"
           "|---|---|---|---|---|---|---|\n" + "\n".join(rows) + "\n")
txt = txt.rstrip("\n") + "\n" + section
io.open(mp, "w", encoding="utf-8").write(txt)
print(f"matrice : section hadith-tanawi-2 ajoutée (28 lignes prete)")
