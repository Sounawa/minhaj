#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R792-c — zooms de vérification leçon 1 (pp.12-18), bandes 600 dpi."""
import subprocess
import sys
import os

PDF = "/home/z/my-project/minhaj-repo/content/textbooks-src/taqtit-2-thanawi.pdf"
OUT = "/home/z/my-project/r792/l1-zoom"
os.makedirs(OUT, exist_ok=True)

# (page, y0, y1) en fractions de la hauteur — bandes à vérifier
BANDS = [
    (12, 0.00, 0.14, "titre-medaillon"),
    (12, 0.42, 0.97, "poeme-p12"),
    (13, 0.00, 0.30, "gloses-istikhlās"),
    (13, 0.55, 1.00, "beytes-re-cites"),
    (15, 0.00, 0.35, "beyte-walahu-tariq"),
    (15, 0.45, 1.00, "tableau-turuq"),
    (16, 0.00, 0.45, "lugharitm-def"),
    (16, 0.55, 1.00, "beyte-fuhaka"),
    (17, 0.00, 0.35, "taqwa-im"),
    (17, 0.30, 0.72, "ramshani-quote"),
    (17, 0.60, 1.00, "i3dad-qabli-17"),
    (18, 0.00, 1.00, "i3dad-qabli-18"),
]

for page, y0, y1, tag in BANDS:
    base = f"{OUT}/p{page}-{tag}"
    png = f"{OUT}/full-p{page}.png"
    if not os.path.exists(png):
        subprocess.run(["pdftoppm", "-f", str(page), "-l", str(page), "-r", "600",
                        "-png", "-gray", PDF, f"{OUT}/full-p{page}"], check=True)
        png = f"{OUT}/full-p{page}-{page:03d}.png" if os.path.exists(f"{OUT}/full-p{page}-{page:03d}.png") else png
    # crop via PIL
    from PIL import Image
    im = Image.open(png)
    w, h = im.size
    crop = im.crop((0, int(y0 * h), w, int(min(y1, 1.0) * h)))
    # si la bande est trop large pour le VLM, découpe en tranches de 2400px de haut
    ch = crop.size[1]
    if ch > 2600:
        n = (ch + 2399) // 2400
        for k in range(n):
            piece = crop.crop((0, k * 2400, crop.size[0], min((k + 1) * 2400, ch)))
            piece.save(f"{base}-{k}.png")
            print(f"p{page} {tag} tranche {k} -> {base}-{k}.png")
    else:
        crop.save(f"{base}.png")
        print(f"p{page} {tag} -> {base}.png")
