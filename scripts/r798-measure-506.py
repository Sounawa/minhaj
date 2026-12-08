#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R798 — mesure des bandes de texte (profil de pixels sombres par ligne)
pour pp.66-68 : chaque bande = bloc continu de lignes sombres."""
import numpy as np
from PIL import Image

PAGES = "/home/z/my-project/r798/pages"

for p in (66, 67, 68):
    im = Image.open(f"{PAGES}/p{p}.png").convert("L")
    a = np.asarray(im, dtype=np.uint8)
    dark = (a < 128).sum(axis=1)          # pixels sombres par ligne
    H = a.shape[0]
    rows = dark > 20
    # bandes continues (gap > 12 lignes = séparation)
    bands, start = [], None
    gap = 0
    for i, v in enumerate(rows):
        if v:
            if start is None:
                start = i
            gap = 0
        else:
            if start is not None:
                gap += 1
                if gap > 12:
                    bands.append((start, i - gap))
                    start, gap = None, 0
    if start is not None:
        bands.append((start, H - 1))
    print(f"--- p{p} (H={H}) ---")
    for s, e in bands:
        print(f"  {s/H:.3f}-{e/H:.3f}  (y {s}-{e})")
