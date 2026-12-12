#!/usr/bin/env python3
"""Micro-crops ultra-zoom (x3 sur zones deja serrees) pour mots fragiles L12."""
from PIL import Image
BASE = "/home/z/my-project/pdf-work/t12/"

def crop(page, name, box, scale=3.0):
    im = Image.open(f"{BASE}hi-p{page}-{page}.png")
    c = im.crop(box)
    w, h = c.size
    c = c.resize((int(w*scale), int(h*scale)), Image.LANCZOS)
    c.save(f"{BASE}m-{name}.png")
    print(name, c.size)

# p106 — titre de bannière (mot suspect) — bande du titre
crop(106, "titre", (300, 170, 1450, 340), 3.0)
# p106 — تمهيد : ligne 2 (ولمعرفة/ومعرفة + استخراج)
crop(106, "tam-l2", (900, 700, 1700, 830), 3.0)
# p106 — questions finales (3 lignes)
crop(106, "questions", (200, 830, 1700, 1000), 3.0)
# p107 — cadre règle : lignes 1-2 (فزد/فقد + موافقة/مواقعة)
crop(107, "reg-l1", (150, 1090, 1700, 1250), 3.0)
# p107 — cadre règle : lignes 3-4 (يبق + ضوعفت)
crop(107, "reg-l2", (150, 1250, 1700, 1450), 3.0)
# p107 — يتضمن/يشمل هذا الدرس + أولا الشمسيتين
crop(107, "itatim", (150, 1450, 1700, 1700), 3.0)
print("OK")
