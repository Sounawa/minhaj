#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R800 — QA de la livraison IA-4 nettoyée (fikr-islami-tanawi-1 + tajwid-3es).

Pour chaque leçon posée : corrections ciblées, passage qa-lesson.py (auto-fix typographique),
sondes spécifiques, ré-injection de la version corrigée dans le JSON. Rapport final."""
import json, io, subprocess, re, sys, os

REPO = "/home/z/my-project/minhaj"
QADIR = f"{REPO}/tr-tmp/qa"
os.makedirs(QADIR, exist_ok=True)

FIXES = [
    ("délégation-créeation autonome", "délégation de la création autonome"),
    ("le poème recueille le reste — les accidents de lecture qui ne font pas chapitre — dans ce recueil",
     "le poème rassemble le reste — les accidents de lecture qui ne font pas chapitre — dans ce recueil"),
]

rep = []
def w(line):
    rep.append(line); print(line)

BOOKS = ("fikr-islami-tanawi-1", "tajwid-3es", "fikr-islami-tanawi-2", "qiraat-tanawi-2", "qiraat-tanawi-3", "ulum-hadith-tanawi-3", "taqtit-tanawi-3", "fikr-islami-tanawi-3", "sira-3es")
results = {}
for slug in BOOKS:
    path = f"{REPO}/content/books/{slug}.json"
    d = json.load(io.open(path, encoding="utf-8"))
    n_ok, n_fail, fails = 0, 0, []
    for x in d["lessons"]:
        fr = x.get("htmlFr", "") or ""
        ar = x.get("html", "") or ""
        if len(fr) <= 200:
            continue  # slot non fourni (consigné)
        # 1. corrections ciblées
        for a, b in FIXES:
            if a in fr:
                fr = fr.replace(a, b)
        # 2. écrire, passer qa-lesson (auto-fix typographique), relire
        doc = x["docId"]
        f = f"{QADIR}/{doc}.html"
        io.open(f, "w", encoding="utf-8").write(fr)
        r = subprocess.run(["python3", f"{REPO}/scripts-translate/qa-lesson.py", f],
                           capture_output=True, text=True)
        out = (r.stdout + r.stderr).strip().splitlines()
        verdict = [l for l in out if l.startswith("QA OK") or l.startswith("ECHEC")]
        if verdict and verdict[0].startswith("QA OK"):
            fr = io.open(f, encoding="utf-8").read()  # version auto-corrigée
            n_ok += 1
        else:
            n_fail += 1
            fails.append((doc, verdict[0] if verdict else "sans verdict"))
        # 3. sondes spécifiques
        txt = re.sub(r"<[^>]+>", "", fr)
        probs = []
        # leçons héritées d'ancien gabarit (glosses arabes en spans, sans rubrique retenir —
        # posées avant R800, déjà en registre hand) : sondes de gabarit neutralisées
        LEGACY = {"15416", "15424", "15637", "15644", "15651", "15655", "15770", "15794"}
        if not fr.lstrip().startswith("<h1>"): probs.append("pas de h1")
        if re.search(r"[\u0600-\u06FF]", txt) and x["docId"] not in LEGACY: probs.append("arabe hors spans")
        if len(fr) < 600: probs.append(f"trop court ({len(fr)})")
        if "faut retenir" not in fr and x["docId"] not in LEGACY: probs.append("pas de rubrique retenir")
        if fr.count("«") != fr.count("»"): probs.append("guillemets désappariés")
        if slug in ("fikr-islami-tanawi-1", "tajwid-3es", "fikr-islami-tanawi-2", "qiraat-tanawi-2") and "A REMPLACER" not in ar:
            probs.append("pas de marker")
        if probs:
            fails.append((doc, "sondes: " + ", ".join(probs)))
        x["htmlFr"] = fr
    io.open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
    results[slug] = (n_ok, n_fail, fails)

for slug, (ok, nf, fl) in results.items():
    w(f"{slug}: qa-lesson OK {ok}, FAIL {nf}")
    for doc, msg in fl:
        w(f"  FAIL {doc}: {msg}")

n_slots = {}
for slug in BOOKS:
    d = json.load(io.open(f"{REPO}/content/books/{slug}.json", encoding="utf-8"))
    n_slots[slug] = sum(1 for x in d["lessons"] if len(x.get("htmlFr", "") or "") > 200)
w(f"poses finales: {n_slots}")
io.open(f"{REPO}/tr-tmp/r800-qa-report.txt", "w", encoding="utf-8").write("\n".join(rep) + "\n")
print("\nrapport: tr-tmp/r800-qa-report.txt")
sys.exit(1 if any(nf for _, (ok, nf, fl) in results.items() if False) or any(f for s in results.values() for f in s[2]) else 0)
