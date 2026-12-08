#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R793 — zooms 600 dpi des passages critiques de la leçon 2 (pp.19-25).

Bandes (page, y0, y1 en fractions de hauteur, tag) — coupées en tranches
≤ 2600 px de haut pour rester lisibles côté VLM.
"""
import subprocess, os
from PIL import Image

PDF = "/home/z/my-project/minhaj/content/textbooks-src/taqtit-2-thanawi.pdf"
OUT = "/home/z/my-project/r793/zooms"
os.makedirs(OUT, exist_ok=True)

BANDS = [
    (19, 0.50, 0.82, "matn-bayt"),          # attribution + bayt du matn
    (20, 0.34, 0.70, "regle-tajdir"),       # box règle du tajdīr (caractéristique)
    (20, 0.70, 1.00, "exemple-256"),        # exemple 1 : تريد جذز العدد 256 + table
    (21, 0.07, 0.44, "exemple-0834"),       # steps 1-4 (نفوس/نقلب الحاصل)
    (22, 0.19, 0.40, "regle-darb"),         # box règle multiplication
    (22, 0.55, 0.97, "exemple-sin"),        # exemple 2 : header + steps 3-5 (نصف القطر)
    (23, 0.15, 0.33, "regle-qisma"),        # box règle division
    (23, 0.60, 0.90, "exemple-fes"),        # header تصام عرض فاس + steps 2-3
    (25, 0.16, 0.44, "kharazmi-haut"),      # citation al-Khwārizmī (haut)
    (25, 0.42, 0.62, "kharazmi-bas"),       # citation (bas) + renvoi source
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
