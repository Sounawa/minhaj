#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R798 — passe micro p66 : fragments fragiles en résolution quasi-native
(largeur de crop ≤ ~2400 px @600 dpi pour éviter le downscale de lecture)."""
import os
from PIL import Image

PAGES = "/home/z/my-project/r798/pages"
OUT = "/home/z/my-project/r798/zooms"
os.makedirs(OUT, exist_ok=True)

CROPS = [
    ("p66", "obj-left",  0.05, 0.185, 0.50, 0.285),  # fins de lignes 1-3 (علما وهنية…)
    ("p66", "obj-right", 0.55, 0.185, 0.95, 0.285),  # débuts de lignes 2-3 (أن أمي…)
    ("p66", "intro-left",0.05, 0.395, 0.40, 0.437),  # ﴿القرآن العظيم﴾ fin d'intro
    ("p66", "quran-l",   0.05, 0.425, 0.50, 0.515),  # vers 45-46 moitié gauche
    ("p66", "quran-r",   0.50, 0.425, 0.95, 0.515),  # vers 45-46 moitié droite
    ("p66", "qb-left",   0.05, 0.575, 0.52, 0.780),  # prose moitié gauche (الظي، مداركهم، الأكران…)
    ("p66", "qb-right",  0.52, 0.575, 0.95, 0.780),  # prose moitié droite (التناوب…)
    ("p66", "q1",        0.42, 0.840, 0.95, 0.880),  # ما الفرق بين الظل والقية؟
]

for page, name, fx0, fy0, fx1, fy1 in CROPS:
    im = Image.open(f"{PAGES}/hi-{page}.png")
    W, H = im.size
    crop = im.crop((int(fx0 * W), int(fy0 * H), int(fx1 * W), int(fy1 * H)))
    path = f"{OUT}/{name}-{page}.png"
    crop.save(path)
    print(f"{path}  {crop.size[0]}x{crop.size[1]}")
