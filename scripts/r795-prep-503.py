#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R795 — prep taqtit-tanawi-2 leçon 4 (pdf-mut23h30-503, pp.37-45).

- claim + rendus plein-cadre 200 dpi (niveaux de gris) des 9 pages du slot ;
- sonde pdftotext (le scan compressé est sans couche texte, contrôle négatif attendu).
"""
import subprocess, os, json, time

HOME = "/home/z/my-project/minhaj"
PDF = f"{HOME}/content/textbooks-src/taqtit-2-thanawi.pdf"
OUT = "/home/z/my-project/r795/pages"
os.makedirs(OUT, exist_ok=True)

CLAIMS = "/home/z/my-project/tr-tmp/claims"
os.makedirs(CLAIMS, exist_ok=True)
claim = f"{CLAIMS}/taqtit-tanawi-2--pdf-mut23h30-503.claim.json"
with open(claim, "w", encoding="utf-8") as fh:
    json.dump({"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "trace_id": "r795-main", "ia": "IA-1"}, fh, indent=2)
print("claim posé :", claim)

for p in range(37, 46):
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

probe = subprocess.run(["pdftotext", "-f", "37", "-l", "45", PDF, "-"],
                       capture_output=True, text=True)
print("sonde pdftotext p37-45 :", len(probe.stdout.strip()), "car (attendu ~0)")
