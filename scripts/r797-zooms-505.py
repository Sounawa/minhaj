#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R797 — zooms 600 dpi des zones fragiles, taqtit-tanawi-2 leçon 6 (pp.55-63).

Recadrages en px 200 dpi, convertis ×3 pour pdftoppm -r 600 -x -y -W -H.
Zones : p55 bannière + matn (2), p56 matn-fin + charḥ, p57 tableau + figure,
p58 règle (2), p61 passage bayānī ; p64 lue à 200 dpi (borne sup).
"""
import subprocess, os

HOME = "/home/z/my-project/minhaj"
PDF = f"{HOME}/content/textbooks-src/taqtit-2-thanawi.pdf"
OUT = "/home/z/my-project/r797/zooms"
os.makedirs(OUT, exist_ok=True)

# (page, nom, x, y, w, h)  — en pixels 200 dpi
ZONES = [
    (55, "banniere",   90, 100, 970, 165),
    (55, "matn-haut", 100, 915, 990, 275),
    (55, "matn-bas",  100, 1180, 990, 255),
    (56, "matn-fin",  100, 145, 1010, 325),
    (56, "charh",     615, 550, 450, 480),
    (57, "tableau",   125, 130, 960, 500),
    (57, "figure",    615, 635, 500, 530),
    (58, "regle-a",   125, 170, 960, 480),
    (58, "regle-b",   125, 640, 960, 600),
    (61, "bayani",    125, 550, 960, 300),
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
