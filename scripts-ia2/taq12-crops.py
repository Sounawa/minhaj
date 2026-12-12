#!/usr/bin/env python3
"""Cultures ciblées (zooms) pour adjudication leçon 12 — taqtit-tanawi-2.
Pages 200 dpi 1734x2206. Chaque crop agrandi x1.6 si petit."""
import sys
from PIL import Image

BASE = "/home/z/my-project/pdf-work/t12"

def crop(page, name, box, scale=1.6):
    im = Image.open(f"{BASE}/hi-p{page}-{page}.png")
    c = im.crop(box)
    w, h = c.size
    if w * h < 900000:
        c = c.resize((int(w*scale), int(h*scale)), Image.LANCZOS)
    out = f"{BASE}/z-{name}.png"
    c.save(out)
    print(out, c.size)

# p106 — bannière + objectifs
crop(106, "banniere", (0, 120, 1734, 400))
# p106 — تمهيد
crop(106, "tamhid", (60, 620, 1700, 1000))
# p106 — matn cadre
crop(106, "matn", (60, 1000, 1700, 1900))
# p107 — الفهم (glosses)
crop(107, "fahm", (60, 120, 1734, 560))
# p107 — استخلص + تعرف
crop(107, "istikhl", (60, 560, 1734, 1050))
# p107 — règle cadre
crop(107, "qaida1", (60, 1050, 1734, 1750))
# p107 — أمثلة start
crop(107, "amthila-start", (60, 1750, 1734, 2206))
# p108 — tableau 1 (moitié droite = النهار, moitié gauche = الليل)
crop(108, "t1-right", (860, 120, 1734, 950))
crop(108, "t1-left", (0, 120, 900, 950))
# p108 — 2- شرعيتين + defs table
crop(108, "defs", (0, 950, 1734, 2206))
# p109 — figures + paragraph top
crop(109, "p109-top", (0, 120, 1734, 1150))
# p109 — paragraph bottom
crop(109, "p109-bot", (0, 1150, 1734, 2206))
# p110 — 2 rules side by side
crop(110, "p110-rules", (0, 120, 1734, 1000))
# p110 — long conversion rule
crop(110, "p110-conv", (0, 1000, 1734, 1800))
# p110 — د أمثلة
crop(110, "p110-d", (0, 1800, 1734, 2206))
# p111 — left sub-table (الشروق) + right sub-table (الغروب)
crop(111, "t111-left", (0, 120, 880, 2100), scale=1.4)
crop(111, "t111-right", (850, 120, 1734, 2100), scale=1.4)
# p112 — EoT header + left half cols
crop(112, "eot-head", (0, 120, 1734, 560))
crop(112, "eot-left", (0, 400, 900, 2100), scale=1.4)
crop(112, "eot-right", (830, 400, 1734, 2100), scale=1.4)
# p113 — continuation table + boxes
crop(113, "p113-top", (0, 120, 1734, 800))
crop(113, "p113-mid", (0, 750, 1734, 1350))
crop(113, "p113-bot", (0, 1300, 1734, 2206))
# p114 — tableau 1
crop(114, "t114-a", (0, 120, 1734, 950))
# p114 — tableau 2
crop(114, "t114-b", (0, 950, 1734, 2206), scale=1.4)
# p115 — plan + تقويم
crop(115, "p115-plan", (0, 120, 1734, 1000))
crop(115, "p115-taq", (0, 1000, 1734, 2206))
# p116 — استثمار table + إعداد
crop(116, "p116-ist", (0, 120, 1734, 1500))
crop(116, "p116-iq", (0, 1450, 1734, 2206))
print("OK")
