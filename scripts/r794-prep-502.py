#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R794 — prep taqtit-tanawi-2 leçon 3 (pdf-mut23h30-502, pp.26-36).

- rendus plein-cadre 200 dpi (niveaux de gris) des 11 pages du slot ;
- sonde pdftotext (le scan compressé est sans couche texte, contrôle négatif attendu).
"""
import subprocess, os, json, time

HOME = "/home/z/my-project/minhaj"
PDF = f"{HOME}/content/textbooks-src/taqtit-2-thanawi.pdf"
OUT = "/home/z/my-project/r794/pages"
os.makedirs(OUT, exist_ok=True)

CLAIMS = "/home/z/my-project/tr-tmp/claims"
os.makedirs(CLAIMS, exist_ok=True)
claim = f"{CLAIMS}/taqtit-tanawi-2--pdf-mut23h30-502.claim.json"
with open(claim, "w", encoding="utf-8") as fh:
    json.dump({"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "trace_id": "r794-main", "ia": "IA-1"}, fh, indent=2)
print("claim posé :", claim)

for p in range(26, 37):
    png = f"{OUT}/p{p}.png"
    if os.path.exists(png) and os.path.getsize(png) > 0:
        print(f"p{p} déjà rendue")
        continue
    subprocess.run(["pdftoppm", "-f", str(p), "-l", str(p), "-r", "200",
                    "-png", "-gray", PDF, f"{OUT}/tmp-p{p}"], check=True)
    for cand in (f"{OUT}/tmp-p{p}-{p:03d}.png", f"{OUT}/tmp-p{p}-{p}.png",
                 f"{OUT}/tmp-p{p}.png"):
        if os.path.exists(cand):
            os.replace(cand, png)
            break
    else:
        raise SystemExit(f"✗ rendu p{p} introuvable")
    print(f"p{p} → {png} ({os.path.getsize(png)} o)")

r = subprocess.run(["pdftotext", "-f", "26", "-l", "36", PDF, "-"],
                   capture_output=True, text=True, timeout=120)
print("couche texte pp.26-36 :", len(r.stdout.strip()), "car (0 attendu)")
