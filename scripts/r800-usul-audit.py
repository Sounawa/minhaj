#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R800 — audit du livre usul-fiqh-tanawi-2 (déjà posé 30/30 par IA-3+) contre la compilation md IA-4."""
import json, io, re, sys

d = json.load(io.open("/home/z/my-project/minhaj/content/books/usul-fiqh-tanawi-2.json", encoding="utf-8"))
les = d["lessons"]
rep = []

def w(line):
    rep.append(line); print(line)

w(f"LIVRE: usul-fiqh-tanawi-2 — {len(les)} leçons")
n_fr = sum(1 for x in les if len(x.get("htmlFr", "") or "") > 500)
n_ar = sum(1 for x in les if len(x.get("html", "") or "") > 200)
pdf_only = sum(1 for x in les if x.get("pdfOnly"))
w(f"htmlFr > 500 car : {n_fr}/{len(les)} | html (arabe) > 200 car : {n_ar}/{len(les)} | pdfOnly : {pdf_only}/{len(les)}")

# conventions de la zone R777 (poses IA-3 : FR-seule zéro arabe, h1 présent, tailles)
bad_ar, bad_h1, small = [], [], []
for x in les:
    fr = x.get("htmlFr", "") or ""
    txt = re.sub(r"<[^>]+>", "", fr)
    if re.search(r"[\u0600-\u06FF]", txt):
        bad_ar.append(x["docId"])
    if not fr.lstrip().startswith("<h1>"):
        bad_h1.append(x["docId"])
    if len(fr) < 1000:
        small.append((x["docId"], len(fr)))
w("htmlFr avec arabe hors spans: " + (", ".join(bad_ar) if bad_ar else "aucun — convention FR-seule respectée"))
w("htmlFr sans <h1> en tête: " + (", ".join(bad_h1) if bad_h1 else "aucun"))
w(f"htmlFr < 1000 car: " + (", ".join(f"{a}({b})" for a, b in small) if small else "aucun"))

# signatures : bays du md IA-4 présents dans le JSON posé ?
md = io.open("/home/z/my-project/upload/traductions-completes-usul-fiqh-tanawi-2.md", encoding="utf-8").read()
sigs = ["أَصْلُ الْأَدِلَّةِ الْقُرْآنُ", "مَا كُتِبَ فِي الْمُصْحَفِ", "وَلُغَةُ الْعَرَبِ لَهَا امْتِيَازٌ"]
blob = json.dumps(d, ensure_ascii=False)
for s in sigs:
    w(("OK   signature md→JSON : " if s in blob else "ABSENTE signature md→JSON : ") + s[:50])
# correspondance titres leçons md ↔ JSON (décompte des # LEÇON md)
n_md_les = len(re.findall(r"^# LEÇON", md, re.M))
w(f"rubriques '# LEÇON' dans le md IA-4 : {n_md_les} (le livre compte 30 slots dont 1 annexe لائحة المصادر)")
# échantillon leçon 170 vs md
x170 = [y for y in les if y["docId"] == "pdf-mut23h2s-170"][0]
w("L01/170 titleFr: " + x170["titleFr"][:70])
w("html 170 bays coraniques présents: " + ("oui" if "أَصْلُ الْأَدِلَّةِ" in x170["html"] else "non"))
w("htmlFr 170 commence par: " + x170["htmlFr"][:80].replace("\n", " "))

io.open("/home/z/my-project/minhaj/tr-tmp/r800-usul-audit.txt", "w", encoding="utf-8").write("\n".join(rep) + "\n")
print("\nrapport: tr-tmp/r800-usul-audit.txt")
