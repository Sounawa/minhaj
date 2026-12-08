#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R797 — prep taqtit-tanawi-2 leçon 6 (pdf-mut23h30-505, pp.55-63).

- rendus plein-cadre 200 dpi (niveaux de gris) des 9 pages du slot ;
- sonde pdftotext (le scan compressé est sans couche texte, contrôle négatif attendu).
"""
import subprocess, os

HOME = "/home/z/my-project/minhaj"
PDF = f"{HOME}/content/textbooks-src/taqtit-2-thanawi.pdf"
OUT = "/home/z/my-project/r797/pages"
os.makedirs(OUT, exist_ok=True)

for p in range(55, 64):
    png = f"{OUT}/p{p}.png"
    if os.path.exists(png) and os.path.getsize(png) > 0:
        print(f"p{p} déjà rendue")
        continue
    subprocess.run(["pdftoppm", "-f", str(p), "-l", str(p), "-r", "200",
                    "-png", "-gray", PDF, f"{OUT}/tmp-p{p}"], check=True)
    for cand in (f"{OUT}/tmp-p{p}-{p:03d}.png", f"{OUT}/tmp-p{p}-{p}.png",
                 f"{OUT}/tmp-p{p}-0{p}.png"):
        if os.path.exists(cand):
            os.replace(cand, png)
            break
    else:
        raise SystemExit(f"✗ rendu p{p} introuvable")
    print(f"p{p} rendue ({os.path.getsize(png)} o)")

probe = subprocess.run(["pdftotext", "-f", "55", "-l", "63", PDF, "-"],
                       capture_output=True, text=True)
print("sonde pdftotext p55-63 :", len(probe.stdout.strip()), "car (attendu ~0)")
