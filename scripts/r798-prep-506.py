#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R798 — prep taqtit-tanawi-2 leçon 7 (pdf-mut23h30-506, pp.66-69 + borne p70).

- rendus plein-cadre 200 dpi (niveaux de gris) des 4 pages du slot + p70 (sonde de borne) ;
- sonde pdftotext (le scan compressé est sans couche texte, contrôle négatif attendu).
"""
import subprocess, os

HOME = "/home/z/my-project/minhaj"
PDF = f"{HOME}/content/textbooks-src/taqtit-2-thanawi.pdf"
OUT = "/home/z/my-project/r798/pages"
os.makedirs(OUT, exist_ok=True)

for p in range(66, 71):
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

probe = subprocess.run(["pdftotext", "-f", "66", "-l", "70", PDF, "-"],
                       capture_output=True, text=True)
print("sonde pdftotext p66-70 :", len(probe.stdout.strip()), "car (attendu ~0)")
