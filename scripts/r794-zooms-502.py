#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R794 — zooms 600 dpi des passages critiques de la leçon 3 (pp.26-36)."""
import subprocess, os
from PIL import Image

PDF = "/home/z/my-project/minhaj/content/textbooks-src/taqtit-2-thanawi.pdf"
OUT = "/home/z/my-project/r794/zooms"
os.makedirs(OUT, exist_ok=True)

BANDS = [
    (26, 0.50, 0.88, "matn-bayt"),       # attribution + bayt + gloses راع/البايني
    (28, 0.06, 0.32, "structure-p21"),   # fin structure: 950-999, chiffre excédentaire, *
    (29, 0.07, 0.34, "regle-45"),        # règle 4-5 rangs (نجبر/فنلقي)
    (30, 0.32, 0.52, "regle-inverse"),   # règle recherche inverse (هـ)
    (31, 0.08, 0.50, "exemple-19485"),   # exemple 1̄,19485 → 1566
    (31, 0.62, 0.97, "partie-arc"),      # التعريف بالجزء الثالث (pages 140-184)
    (33, 0.27, 0.62, "exemples-arcs"),   # sin 15°35' / tan 74°24' (valeurs)
    (35, 0.66, 0.97, "istithmar-table"), # intro istithmār + tableau à compléter
]

for page, y0, y1, tag in BANDS:
    png = f"{OUT}/full-p{page}.png"
    if not os.path.exists(png):
        subprocess.run(["pdftoppm", "-f", str(page), "-l", str(page), "-r", "600",
                        "-png", "-gray", PDF, f"{OUT}/full-p{page}"], check=True)
        for cand in (f"{OUT}/full-p{page}-{page:03d}.png", f"{OUT}/full-p{page}-{page}.png"):
            if os.path.exists(cand):
                os.replace(cand, png)
                break
    im = Image.open(png)
    w, h = im.size
    crop = im.crop((0, int(y0 * h), w, int(min(y1, 1.0) * h)))
    ch = crop.size[1]
    base = f"{OUT}/p{page}-{tag}"
    if ch > 2600:
        n = (ch + 2599) // 2600
        for k in range(n):
            piece = crop.crop((0, k * 2600, w, min((k + 1) * 2600, ch)))
            piece.save(f"{base}-{k}.png")
            print(f"p{page} {tag} tranche {k} -> {base}-{k}.png ({piece.size})")
    else:
        crop.save(f"{base}.png")
        print(f"p{page} {tag} -> {base}.png ({crop.size})")
