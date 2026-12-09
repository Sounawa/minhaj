#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R811 — QA de la livraison IA-4 nettoyée (usul-qiyam-4ep ajouté au standard r800).

Pour chaque leçon posée : passage qa-lesson.py (auto-fix typographique), sondes
spécifiques, ré-injection de la version corrigée dans le JSON. Rapport final.
Extension R811 : BOOKS + 13e livre usul-qiyam-4ep ; même gabarit de marker avec
exemption de l'intro (page authentique du livre, docId pdf-mut23h2n-30).
"""
import json, io, subprocess, re, sys, os

REPO = "/home/z/my-project/minhaj"
QADIR = f"{REPO}/tr-tmp/qa"
os.makedirs(QADIR, exist_ok=True)

BOOKS = ("fikr-islami-tanawi-1", "tajwid-3es", "fikr-islami-tanawi-2", "qiraat-tanawi-2", "qiraat-tanawi-3", "ulum-hadith-tanawi-3", "taqtit-tanawi-3", "fikr-islami-tanawi-3", "sira-3es", "rasm-wa-dabt-6ep", "usul-qiyam-6ep", "usul-qiyam-5ep", "usul-qiyam-4ep")
MARKER_BOOKS = ("fikr-islami-tanawi-1", "tajwid-3es", "fikr-islami-tanawi-2", "qiraat-tanawi-2", "rasm-wa-dabt-6ep", "usul-qiyam-6ep", "usul-qiyam-5ep", "usul-qiyam-4ep")
MARKER_EXEMPT = {"usul-qiyam-6ep": {"pdf-mut23h2z-475"}, "usul-qiyam-5ep": {"pdf-mut23h2t-200"}, "usul-qiyam-4ep": {"pdf-mut23h2n-30"}}  # intros = pages authentiques

results = {}
tot_ok, tot_fail = 0, 0
for slug in BOOKS:
    path = f"{REPO}/content/books/{slug}.json"
    d = json.load(io.open(path, encoding="utf-8"))
    n_ok, n_fail, fails = 0, 0, []
    for x in d["lessons"]:
        fr = x.get("htmlFr", "") or ""
        ar = x.get("html", "") or ""
        if len(fr) <= 200:
            continue  # slot non fourni (consigné)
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
        # sondes spécifiques
        txt = re.sub(r"<[^>]+>", "", fr)
        probs = []
        LEGACY = {"15416", "15424", "15637", "15644", "15651", "15655", "15770", "15794"}
        if not fr.lstrip().startswith("<h1>"): probs.append("pas de h1")
        if re.search(r"[\u0600-\u06FF]", txt) and x["docId"] not in LEGACY: probs.append("arabe hors spans")
        if len(fr) < 600: probs.append(f"trop court ({len(fr)})")
        if "faut retenir" not in fr and x["docId"] not in LEGACY: probs.append("pas de rubrique retenir")
        if fr.count("«") != fr.count("»"): probs.append("guillemets désappariés")
        if slug in MARKER_BOOKS and "A REMPLACER" not in ar and doc not in MARKER_EXEMPT.get(slug, set()):
            probs.append("pas de marker arabe honnête")
        if probs:
            fails.append((doc, "sondes: " + ", ".join(probs)))
        x["htmlFr"] = fr
    io.open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
    results[slug] = (n_ok, n_fail, fails)
    tot_ok += n_ok; tot_fail += n_fail

for slug, (n_ok, n_fail, fails) in results.items():
    print(f"{slug} : {n_ok} OK / {n_fail} FAIL")
    for doc, why in fails:
        print(f"   FAIL {doc} : {why}")
print()
print(f"==== QA TOTAL : {tot_ok} OK / {tot_fail} FAIL sur {len(BOOKS)} livres ====")
sys.exit(1 if tot_fail else 0)
