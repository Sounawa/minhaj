#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R795 — zooms 600 dpi pour l'arbitrage lettre à lettre de la leçon 4."""
import subprocess, os

HOME = "/home/z/my-project/minhaj"
PDF = f"{HOME}/content/textbooks-src/taqtit-2-thanawi.pdf"
OUT = "/home/z/my-project/r795/zooms"
os.makedirs(OUT, exist_ok=True)

# (page, y0, y1, x0, x1 en fractions de page, nom)
CROPS = [
    (37, 0.55, 0.92, 0.05, 0.95, "p37-matn-bayts"),
    (38, 0.10, 0.42, 0.45, 0.95, "p38-charh-glosses"),
    (39, 0.20, 0.60, 0.05, 0.95, "p39-verse-paragraphe"),
    (39, 0.55, 0.95, 0.05, 0.95, "p39-fraction-long"),
    (40, 0.08, 0.42, 0.05, 0.95, "p40-table1"),
    (40, 0.36, 0.62, 0.05, 0.95, "p40-table2"),
    (40, 0.60, 0.95, 0.05, 0.95, "p40-paragraphe-fin"),
    (41, 0.22, 0.62, 0.05, 0.95, "p41-verse+explication"),
    (41, 0.55, 0.85, 0.05, 0.95, "p41-regle+exemples"),
    (42, 0.10, 0.42, 0.05, 0.95, "p42-regle-qisma"),
    (42, 0.42, 0.78, 0.05, 0.95, "p42-exemples-ittihad"),
    (42, 0.68, 0.90, 0.05, 0.95, "p42-exemples-tikhalf"),
    (43, 0.12, 0.35, 0.05, 0.95, "p43-regle-jadhr"),
    (43, 0.35, 0.72, 0.05, 0.95, "p43-division+etapes"),
    (44, 0.08, 0.90, 0.05, 0.95, "p44-tableau-synth"),
]
for page, y0, y1, x0, x1, name in CROPS:
    png = f"{OUT}/{name}.png"
    if os.path.exists(png) and os.path.getsize(png) > 0:
        print(name, "déjà"); continue
    W, H = 1653, 2339  # 200 dpi A4-ish; on rend 600 puis on rogne
    subprocess.run(["pdftoppm", "-f", str(page), "-l", str(page), "-r", "600",
                    "-png", "-gray", PDF, f"{OUT}/tmp-full-{page}"], check=True)
    src = None
    for cand in (f"{OUT}/tmp-full-{page}-{page:03d}.png",
                 f"{OUT}/tmp-full-{page}-{page}.png",
                 f"{OUT}/tmp-full-{page}-0{page}.png"):
        if os.path.exists(cand):
            src = cand; break
    if src is None:
        raise SystemExit(f"rendu p{page} introuvable")
    try:
        from PIL import Image
        im = Image.open(src)
        w, h = im.size
        box = (int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))
        im.crop(box).save(png)
        print(name, "->", os.path.getsize(png), "o")
    finally:
        os.remove(src)
