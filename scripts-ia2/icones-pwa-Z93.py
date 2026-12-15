#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Z2-93 — Génère les icônes PWA du Minhaj (192 et 512 px) depuis le dessin
du favicon : carré olive arrondi, losange or, point central olive.
Sortie : icone-192.png, icone-512.png (racine du dépôt)."""
from PIL import Image, ImageDraw

OLIVE = (51, 62, 20, 255)      # #333e14
OR = (232, 207, 154, 255)      # #e8cf9a

def icone(taille, chemin):
    img = Image.new('RGBA', (taille, taille), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # carré olive arrondi (rx=7 sur viewBox 32)
    d.rounded_rectangle([0, 0, taille - 1, taille - 1], radius=round(7 * taille / 32), fill=OLIVE)
    # losange or : rect 12x12 centré tourné de 45° -> demi-diagonale 6*sqrt(2)
    demi = 6 * 2 ** 0.5 * taille / 32
    c = taille / 2
    d.polygon([(c, c - demi), (c + demi, c), (c, c + demi), (c - demi, c)], fill=OR)
    # point central olive (r=2.6 sur 32)
    rp = 2.6 * taille / 32
    d.ellipse([c - rp, c - rp, c + rp, c + rp], fill=OLIVE)
    img.save(chemin)
    print(chemin, taille, 'px')

icone(192, 'icone-192.png')
icone(512, 'icone-512.png')
