#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R797 — mesure du profil vertical de pixels sombres (200 dpi) pour caler les zooms."""
from PIL import Image
import numpy as np

BASE = "/home/z/my-project/r797/pages"
for page in (55, 56, 57, 58, 61):
    im = Image.open(f"{BASE}/p{page}.png").convert("L")
    a = np.asarray(im)
    dark = (a < 140).sum(axis=1)  # pixels sombres par ligne
    h = a.shape[0]
    print(f"--- p{page} ({a.shape[1]}x{h}) ---")
    inband = False
    start = 0
    for y in range(h):
        if dark[y] > 40 and not inband:
            inband, start = True, y
        elif dark[y] <= 40 and inband:
            inband = False
            if y - start > 12:
                print(f"  bande y={start}-{y} (h={y-start}, maxdark={dark[start:y].max()})")
    if inband:
        print(f"  bande y={start}-{h} (fin de page)")
