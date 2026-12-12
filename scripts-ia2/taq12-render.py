#!/usr/bin/env python3
"""Rendu des pages de la leçon 12 de taqtit-tanawi-2 (bornage + corps)."""
import subprocess, os
PDF = "/home/z/my-project/src-pdfs/taqtit-2-thanawi-original.pdf"
OUT = "/home/z/my-project/pdf-work/t12"
os.makedirs(OUT, exist_ok=True)
# bornage: pp.104-118 en 100 dpi ; corps: 106-116 en 160 dpi
jobs = []
for p in range(104, 119):
    jobs.append((p, 100))
for p in range(106, 117):
    jobs.append((p, 160))
for p, dpi in jobs:
    out = f"{OUT}/p{p:03d}-{dpi}.png"
    if os.path.exists(out):
        continue
    subprocess.run(["pdftoppm", "-f", str(p), "-l", str(p), "-r", str(dpi),
                    "-png", PDF, out[:-4]], check=True)
print("OK", len(jobs))
