#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R799 — zooms 600 dpi ciblés leçon 8 (pdf-mut23h30-507, pp.70-78).

Coordonnées en fraction de page (gauche, haut, droite, bas), calées sur les
rendus 200 dpi lus au préalable ; rendu 600 dpi dans r799/zooms/.
"""
import subprocess, os

PDF = "content/textbooks-src/taqtit-2-thanawi.pdf"
OUT = "/home/z/my-project/r799/zooms"
os.makedirs(OUT, exist_ok=True)

# (page, nom, L, T, R, B) — fractions 0..1
CROPS = [
    (70, "z01-p70-ahdaf",      0.06, 0.13, 0.97, 0.33),  # encadré objectifs + titre latéral
    (70, "z02-p70-tamhid",     0.06, 0.35, 0.97, 0.56),  # تمهيد (dates Rabat, 2333?)
    (70, "z03-p70-matn",       0.06, 0.58, 0.97, 0.85),  # المتن : 2 vers + réf
    (71, "z04-p71-lakhsara",   0.06, 0.52, 0.97, 0.72),  # طرق+لا خصارها+استخلاص
    (72, "z05-p72-intiqalab",  0.06, 0.06, 0.97, 0.25),  # الانقلاب صيفي/شتوي + مقاطيع
    (72, "z06-p72-vers-zakur", 0.06, 0.25, 0.97, 0.46),  # vers Ibn Zākūr ×2
    (72, "z07-p72-figure",     0.10, 0.44, 0.93, 0.99),  # figure sphère + légende
    (73, "z08-p73-qacida1",    0.06, 0.10, 0.97, 0.55),  # القاعدة 1 complète
    (73, "z09-p73-jadwal",     0.06, 0.60, 0.97, 0.75),  # جدول الشهور الفلاحية
    (75, "z10-p75-figures",    0.06, 0.14, 0.97, 0.95),  # figures + légendes p75
    (76, "z11-p76-qacida2",    0.06, 0.10, 0.97, 0.30),  # القاعدة 2 + الدلجة
    (77, "z12-p77-taqwim",     0.06, 0.50, 0.97, 0.92),  # التقويم + الاستثمار
    (78, "z13-p78-warchat",    0.06, 0.06, 0.97, 0.62),  # tableau atelier + consigne
    (78, "z14-p78-icdad",      0.06, 0.62, 0.97, 0.85),  # الإعداد القبلي
]

for page, name, l, t, r, b in CROPS:
    hi = f"/home/z/my-project/r799/hi/p{page}.png"
    if not os.path.exists(hi):
        import glob
        os.makedirs("/home/z/my-project/r799/hi", exist_ok=True)
        subprocess.run(["pdftoppm", "-f", str(page), "-l", str(page), "-r", "600",
                        "-png", PDF, f"/home/z/my-project/r799/hi/p{page}"], check=True)
        cand = glob.glob(f"/home/z/my-project/r799/hi/p{page}-*.png")
        hi = cand[0]
    from PIL import Image
    im = Image.open(hi)
    W, H = im.size
    box = (int(l * W), int(t * H), int(r * W), int(b * H))
    im.crop(box).save(f"{OUT}/{name}.png")
    print(f"{name}.png : {box[2]-box[0]}x{box[3]-box[1]}")
print("zooms OK")
