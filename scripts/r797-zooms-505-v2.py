#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R797 — zooms 600 dpi v2, coordonnées MESURées par profil de pixels (r797-measure.py).

Pages 1734x2207 px en 200 dpi ; recadrages ×3 pour -r 600.
9 zooms : p55 matn ×2, p56 matn-fin + charḥ, p57 tableau + figure,
p58 fragments-bas, p61 bayānī ; p64 lue à 200 dpi ensuite.
"""
import subprocess, os

HOME = "/home/z/my-project/minhaj"
PDF = f"{HOME}/content/textbooks-src/taqtit-2-thanawi.pdf"
OUT = "/home/z/my-project/r797/zooms2"
os.makedirs(OUT, exist_ok=True)

# (page, nom, x, y, w, h)  — en pixels 200 dpi (page 1734x2207)
ZONES = [
    (55, "matn-haut", 120, 1300, 1500, 390),   # attribution + V1-V4
    (55, "matn-bas",  120, 1690, 1500, 310),   # V5-V8
    (56, "matn-fin",  120, 190,  1500, 310),   # V9-V12 + bas de cadre
    (56, "charh",     900, 640,  750,  520),   # colonne الشرح
    (57, "tableau",   150, 200,  1450, 690),   # tableau types du ẓill
    (57, "figure",    900, 1030, 740,  750),   # figure droite (الأصابع)
    (58, "frag-bas",  120, 1000, 1500, 920),   # V3-V4 + charḥ final + fragments gras
    (61, "bayani",    120, 950,  1500, 700),   # passage البيني / ستة
]

for page, nom, x, y, w, h in ZONES:
    png = f"{OUT}/p{page}-{nom}.png"
    if os.path.exists(png) and os.path.getsize(png) > 0:
        print(f"p{page}-{nom} déjà rendue")
        continue
    subprocess.run(["pdftoppm", "-f", str(page), "-l", str(page), "-r", "600",
                    "-png", "-gray",
                    "-x", str(x * 3), "-y", str(y * 3),
                    "-W", str(w * 3), "-H", str(h * 3),
                    PDF, f"{OUT}/tmp-{page}-{nom}"], check=True)
    for cand in (f"{OUT}/tmp-{page}-{nom}-{page:03d}.png",
                 f"{OUT}/tmp-{page}-{nom}-{page}.png",
                 f"{OUT}/tmp-{page}-{nom}-0{page}.png"):
        if os.path.exists(cand):
            os.replace(cand, png)
            break
    else:
        raise SystemExit(f"✗ zoom p{page}-{nom} introuvable")
    print(f"p{page}-{nom} zoom ({os.path.getsize(png)} o)")
