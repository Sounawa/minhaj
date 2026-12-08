#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R798 — zooms 600 dpi du bloc d'activités (pp.66-69, pdf-mut23h30-506).

Recalibrage à la R797 : les coordonnées sont des FRACTIONS de la page rendue
(la 200 dpi fait 1734x2207), multipliées par les dimensions réelles du rendu
600 dpi — jamais de pixels absolus devinés.
"""
import subprocess, os
from PIL import Image

HOME = "/home/z/my-project/minhaj"
PDF = f"{HOME}/content/textbooks-src/taqtit-2-thanawi.pdf"
PAGES = "/home/z/my-project/r798/pages"
OUT = "/home/z/my-project/r798/zooms"
os.makedirs(OUT, exist_ok=True)

# (page, nom, x0, y0, x1, y1) — fractions de page (mesurées r798-measure-506)
CROPS = [
    (66, "obj",      0.14, 0.185, 0.95, 0.315),   # أهداف الأنشطة
    (66, "quote-a",  0.05, 0.385, 0.95, 0.585),   # citation Ibn ʿĀshūr (haut)
    (66, "quote-b",  0.05, 0.580, 0.95, 0.790),   # citation Ibn ʿĀshūr (bas)
    (66, "questions",0.18, 0.800, 0.95, 0.915),   # أقرأ النص + q1-q2
    (67, "q34",      0.18, 0.085, 0.95, 0.150),   # questions 3-4
    (67, "fig",      0.22, 0.185, 0.78, 0.525),   # figure + étiquettes
    (67, "tbl1",     0.07, 0.655, 0.95, 0.885),   # الجدول الأول
    (67, "tbl1-intro",0.14, 0.460, 0.95, 0.655),  # النشاط الثاني + أدخل + label
    (68, "tbl2",     0.07, 0.100, 0.95, 0.215),   # label + الجدول الثاني
    (68, "b-items",  0.10, 0.210, 0.95, 0.355),   # ب- + 3 opérations
    (68, "act3-a",   0.07, 0.355, 0.95, 0.615),   # النشاط الثالث (haut tableau)
    (68, "act3-b",   0.07, 0.610, 0.95, 0.925),   # tableau (bas)
]

for p in (66, 67, 68):
    png = f"{PAGES}/hi-p{p}.png"
    if not (os.path.exists(png) and os.path.getsize(png) > 0):
        subprocess.run(["pdftoppm", "-f", str(p), "-l", str(p), "-r", "600",
                        "-png", "-gray", PDF, f"{PAGES}/hi-tmp-p{p}"], check=True)
        for cand in (f"{PAGES}/hi-tmp-p{p}-{p:03d}.png", f"{PAGES}/hi-tmp-p{p}-{p}.png",
                     f"{PAGES}/hi-tmp-p{p}-0{p}.png"):
            if os.path.exists(cand):
                os.replace(cand, png)
                break

for p, name, fx0, fy0, fx1, fy1 in CROPS:
    im = Image.open(f"{PAGES}/hi-p{p}.png")
    W, H = im.size
    box = (int(fx0 * W), int(fy0 * H), int(fx1 * W), int(fy1 * H))
    crop = im.crop(box)
    path = f"{OUT}/{name}-p{p}.png"
    crop.save(path)
    print(f"{path}  {crop.size[0]}x{crop.size[1]}")
