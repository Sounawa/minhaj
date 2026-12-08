#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R793 — micro-crops d'arbitrage (1200/600 dpi) pour deux points délicats."""
import subprocess, os
from PIL import Image

PDF = "/home/z/my-project/minhaj/content/textbooks-src/taqtit-2-thanawi.pdf"
OUT = "/home/z/my-project/r793/zooms"
os.makedirs(OUT, exist_ok=True)


def band(page, y0, y1, tag, dpi=600, x0=0.0, x1=1.0):
    png = f"{OUT}/hi-p{page}.png"
    if not os.path.exists(png):
        subprocess.run(["pdftoppm", "-f", str(page), "-l", str(page), "-r", str(dpi),
                        "-png", "-gray", PDF, f"{OUT}/hi-p{page}"], check=True)
        for cand in (f"{OUT}/hi-p{page}-{page:03d}.png", f"{OUT}/hi-p{page}-{page}.png"):
            if os.path.exists(cand):
                os.replace(cand, png)
                break
    im = Image.open(png)
    w, h = im.size
    crop = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
    dest = f"{OUT}/p{page}-{tag}.png"
    crop.save(dest)
    print(f"p{page} {tag} -> {dest} ({crop.size})")


# p20 lignes 6-7 du box règle : « ثلاثة سالبة » + « فكم تقسم »
band(20, 0.575, 0.695, "micro-diacritiques", dpi=1200)
# p19 glose الجذر complète (bas de page)
band(19, 0.79, 0.975, "micro-glose-judhur")
