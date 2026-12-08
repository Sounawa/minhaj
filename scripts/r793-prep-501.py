#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R793 — prep taqtit-tanawi-2 leçon 2 (pdf-mut23h30-501, pp.19-25).

- rendus plein-cadre 200 dpi (niveaux de gris) des 7 pages du slot ;
- sonde pdftotext (le scan compressé peut porter ou non une couche texte) ;
- zooms 600 dpi posés séparément par r793-zooms.py après lecture plein-cadre.
"""
import subprocess
import os
import json
import time

HOME = "/home/z/my-project/minhaj"
PDF = f"{HOME}/content/textbooks-src/taqtit-2-thanawi.pdf"
OUT = "/home/z/my-project/r793/pages"
os.makedirs(OUT, exist_ok=True)

# --- claim local (protocole deux-IA, takeover ~50 min) ---
CLAIMS = "/home/z/my-project/tr-tmp/claims"
os.makedirs(CLAIMS, exist_ok=True)
claim = f"{CLAIMS}/taqtit-tanawi-2--pdf-mut23h30-501.claim.json"
with open(claim, "w", encoding="utf-8") as fh:
    json.dump({"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "trace_id": "r793-main", "ia": "IA-1"}, fh, indent=2)
print("claim posé :", claim)

# --- rendus plein-cadre 200 dpi ---
pages = range(19, 26)
for p in pages:
    png = f"{OUT}/p{p}.png"
    if os.path.exists(png) and os.path.getsize(png) > 0:
        print(f"p{p} déjà rendue")
        continue
    subprocess.run(["pdftoppm", "-f", str(p), "-l", str(p), "-r", "200",
                    "-png", "-gray", PDF, f"{OUT}/tmp-p{p}"], check=True)
    # pdftoppm suffixe le nom ; on renomme en p<p>.png
    for cand in (f"{OUT}/tmp-p{p}-{p:03d}.png", f"{OUT}/tmp-p{p}-{p}.png",
                 f"{OUT}/tmp-p{p}.png"):
        if os.path.exists(cand):
            os.replace(cand, png)
            break
    else:
        raise SystemExit(f"✗ rendu p{p} introuvable")
    print(f"p{p} → {png} ({os.path.getsize(png)} o)")

# --- sonde couche texte ---
try:
    r = subprocess.run(["pdftotext", "-f", "19", "-l", "25", PDF, "-"],
                       capture_output=True, text=True, timeout=120)
    txt = r.stdout.strip()
    print(f"couche texte pp.19-25 : {len(txt)} car extraits")
    open("/home/z/my-project/r793/h3-501-ocr.txt", "w", encoding="utf-8").write(txt)
    print("aperçu :", txt[:200].replace("\n", " ⏎ "))
except Exception as e:
    print("pdftotext indisponible/échec :", e)
