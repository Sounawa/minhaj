#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R796 — zooms 600 dpi des zones fragiles (pdf-mut23h30-504, pp.46-54)."""
import subprocess, os
from PIL import Image

HOME = "/home/z/my-project/minhaj"
PDF = f"{HOME}/content/textbooks-src/taqtit-2-thanawi.pdf"
OUT = "/home/z/my-project/r796/zooms"
TMP = "/home/z/my-project/r796/pages600"
os.makedirs(OUT, exist_ok=True)
os.makedirs(TMP, exist_ok=True)

# (page, x0, y0, x1, y1, nom) — coordonnées en 200 dpi, ×3 pour 600 dpi
REGIONS = [
    (46, 110, 780, 1080, 1060, "p46-matn-l1-5"),
    (46, 110, 3160 // 3, 1080, 1320, "p46-matn-l6-10"),
    (46, 110, 290, 1080, 560, "p46-objectifs+tamhid"),
    (48, 110, 1120, 1080, 1440, "p48-qacida-bas"),
    (49, 110, 120, 1080, 650, "p49-qacida-suite"),
    (50, 110, 580, 1080, 1070, "p50-qacida-2"),
    (51, 110, 110, 1080, 570, "p51-box"),
    (52, 110, 930, 1080, 1060, "p52-sin-cos"),
    (54, 110, 260, 1080, 840, "p54-quote"),
    (47, 110, 260, 1080, 650, "p47-charh"),
]


def render(p):
    png = f"{TMP}/p{p}.png"
    if not os.path.exists(png):
        subprocess.run(["pdftoppm", "-f", str(p), "-l", str(p), "-r", "600",
                        "-png", "-gray", PDF, f"{TMP}/t{p}"], check=True)
        for cand in (f"{TMP}/t{p}-{p:03d}.png", f"{TMP}/t{p}-{p}.png", f"{TMP}/t{p}-0{p}.png"):
            if os.path.exists(cand):
                os.replace(cand, png)
                break
        else:
            raise SystemExit(f"✗ rendu 600dpi p{p} introuvable")
    return png


for page, x0, y0, x1, y1, name in REGIONS:
    src = render(page)
    im = Image.open(src)
    k = im.width / 1190  # 600/200
    box = (int(x0 * k), int(y0 * k), int(x1 * k), int(y1 * k))
    crop = im.crop(box)
    out = f"{OUT}/{name}.png"
    crop.save(out)
    print(name, crop.size, os.path.getsize(out), "o")
