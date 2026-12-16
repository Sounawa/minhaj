#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit couleur WCAG 2.1 du site Minhaj — v8 (Z2-100 « portes de la
bibliothèque » : plaque dorée gravée de l'effectif + calligraphie arabe or
des têtes de cycle ; v7 Z98 « appareil de commentaire »).
Depuis Z2-96/Z2-97 le site n'a plus qu'UNE palette (parchemin, aucun chrome
sombre : le mode nuit a été supprimé en Z2-96, les bandes sombres en Z2-97).
Lit les valeurs réelles de scripts/site-style.css et calcule le ratio de
contraste de chaque paire texte/fond utilisée sur le site.
Critères (skill color-system / WCAG 2.1) :
  - texte corps (18px)        >= 4.5:1 (AA), objectif 7:1 (AAA)
  - petit texte (<18px)       >= 4.5:1 (AA)
  - grand texte / titres      >= 3:1   (AA)
  - bordures et composants UI >= 3:1   (AA non-texte)
"""
import re, sys
from pathlib import Path

_CSS_CANDIDATS = [Path(__file__).resolve().parent.parent / 'scripts' / 'site-style.css',
                  Path('/home/z/my-project/minhaj-clone/scripts/site-style.css'),
                  Path('/home/z/my-project/minhaj/scripts/site-style.css')]
CSS = next(c.read_text(encoding='utf-8') for c in _CSS_CANDIDATS if c.exists())

def luminance(hexc):
    hexc = hexc.strip().lstrip('#')
    if len(hexc) == 3:
        hexc = ''.join(c*2 for c in hexc)
    r, g, b = (int(hexc[i:i+2], 16)/255 for i in (0, 2, 4))
    def lin(c):
        return c/12.92 if c <= 0.04045 else ((c+0.055)/1.055)**2.4
    return 0.2126*lin(r) + .7152*lin(g) + .0722*lin(b)

def ratio(fg, bg):
    l1, l2 = luminance(fg), luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + .05) / (lo + .05)

def extraire_vars(bloc):
    d = {}
    for m in re.finditer(r'--([\w-]+):(?:\s*)(#[0-9a-fA-F]{3,8})', bloc):
        d[m.group(1)] = m.group(2)
    return d

def hexalpha(hexc, fond):
    """convertit #RRGGBBAA sur fond -> hex opaque"""
    hexc = hexc.lstrip('#')
    if len(hexc) == 8:
        a = int(hexc[6:8], 16)/255
        fr, fg_, fb = (int(fond.lstrip('#')[i:i+2], 16) for i in (0, 2, 4))
        r, g, b = (int(hexc[i:i+2], 16) for i in (0, 2, 4))
        return '#%02x%02x%02x' % (round(r*a + fr*(1-a)), round(g*a + fg_*(1-a)), round(b*a + fb*(1-a)))
    return hexc[:7] if len(hexc) > 7 else hexc

m_root = re.search(r':root\{(.*?)\}', CSS, re.S)
V = extraire_vars(m_root.group(1))

MIN = {'corps': 4.5, 'petit': 4.5, 'grand': 3.0, 'ui': 3.0, 'deco': 2.0}
OBJ = {'corps': 7.0, 'petit': 4.5, 'grand': 4.5, 'ui': 3.0, 'deco': 2.0}

EXCEPTIONS = {'bordure --ligne (décorative)', 'bordure --ligne-2'}

# voiles clairs des têtes de cycle (posés par style_cycle(), Z2-97)
VOILES = [('primaire', '#eef0d6', '#4f611d', '#37430f'),
          ('collège', '#f6e3d4', '#9c4a12', '#5e2c0a'),
          ('lycée', '#f3ead8', '#7a5418', '#4a3210')]

sujets = re.findall(r'\[data-sujet="[^"]*"\]\{--sujet:(#[0-9a-f]{6})\}', CSS)
SUJET_MAX = max(sujets, key=luminance)   # pire cas sur parchemin clair

P = [
    # ---- fondations ----
    ('corps de texte',              V['encre'], V['fond'], 'corps'),
    ('corps sur carte',             V['encre'], V['carte'], 'corps'),
    ('texte secondaire',            V['encre-2'], V['fond'], 'corps'),
    ('texte atténué (métadonnées)', V['gris'], V['fond'], 'petit'),
    ('texte atténué sur carte',     V['gris'], V['carte'], 'petit'),
    ('liens (terracotta)',          V['terracotta-f'], V['fond'], 'corps'),
    ('liens survol',                V['terracotta'], V['fond'], 'corps'),
    ('liens olive (nav)',           V['olive-f'], V['fond'], 'corps'),
    ('accents matière (pire cas)',  SUJET_MAX, V['fond'], 'corps'),
    ('mark sélection (or-p)',       V['encre'], V['or-p'], 'corps'),
    ('badge « n en attente » or-p', V['encre'], V['or-p'], 'petit'),
    ('fil d’ariane séparateur',     V['or-f'], V['fond'], 'petit'),
    ('bordure --ligne (décorative)', V['ligne'], V['fond'], 'deco'),
    ('bordure --ligne-2',           V['ligne-2'], V['fond'], 'ui'),
    # ---- en-tête (parchemin, Z2-97) ----
    ('en-tête marque arabe',        '#3c4818', '#f3e9d2', 'grand'),
    ('en-tête sous-marque',         '#6b5d43', '#f3e9d2', 'petit'),
    ('en-tête liens pilule',        '#4c5d1f', '#f3e9d2', 'petit'),
    # ---- héros ----
    ('héros surline',               '#9c4a12', '#f2e7cf', 'petit'),
    ('héros titre arabe (or dégradé, stop le plus clair)', '#9c7619', '#f2e7cf', 'grand'),
    ('héros titre arabe (or dégradé, stop le plus sombre)', '#6b4f10', '#f2e7cf', 'grand'),
    ('héros sous-titre',            '#614f38', '#f2e7cf', 'corps'),
    ('stat chiffre (or dégradé, stop le plus clair)', '#a9821f', '#fffcf3', 'grand'),
    ('livre titre arabe (or dégradé, stop le plus clair)', '#a9821f', '#fffcf3', 'grand'),
    ('stat étiquette',              '#6b5d43', '#fffcf3', 'petit'),
    ('compte progression',          '#6b5d43', '#f2e7cf', 'petit'),
    ('compte progression fort',     '#3c4818', '#f2e7cf', 'petit'),
    ('statut recherche',            '#6e6046', '#f2e7cf', 'petit'),
    ('lien avancement (héros)',     '#9c4a12', '#f2e7cf', 'petit'),
    # ---- têtes de cycle (voile clair + épine, Z2-97) ----
    ('carte t-ar (titre arabe)',    '#35420f', V['carte'], 'grand'),
    ('carte t-fr (sous-titre)',     '#614f38', V['carte'], 'petit'),
    ('chip (fond-2)',               '#614f38', V['fond-2'], 'petit'),
    ('chip-sujet (pire cas)',       SUJET_MAX, V['carte-2'], 'petit'),
    ('badge niveau (chiffre)',      '#f6efdb', '#7a5418', 'grand'),
    ('pn sommaire (bouton olive)',  '#f2ecd9', '#4c5d1f', 'petit'),
    # ---- bulles éditoriales (jour) ----
    ('puces/chips sav',             '#5b6a2c', '#f0f4e2', 'petit'),
    ('encadré règle',               '#3c4818', '#eef0dc', 'petit'),
    ('encadré attention',           '#8c2f1b', '#f7e8e4', 'petit'),
    ('encadré méthode',             '#2f5233', '#e6efe7', 'petit'),
    ('encadré définition',          '#3f4d6b', '#e7ebf3', 'petit'),
    ('encadré débat',               '#8c4212', '#f7e6dd', 'petit'),
    ('t-langue (bulle or-p)',       '#7a5a17', '#f0dfae', 'petit'),
    # ---- pied + bandeau 404 (parchemin, Z2-97) ----
    ('pied de page texte',          '#6b5d43', '#f3e9d2', 'petit'),
    ('pied liens',                  '#9c4a12', '#f3e9d2', 'petit'),
    ('bandeau 404 texte',           '#5c5218', '#f2e7cf', 'petit'),
    ('bandeau 404 lien',            '#9c4a12', '#f2e7cf', 'petit'),
    # ---- appareil de commentaire (Z98) ----
    ('badge ancre numérotée',       '#7a5a17', '#f0dfae', 'petit'),
    ('badge ancre ouverte',         '#fffdf6', '#8a651c', 'petit'),
    ('pastille carte (chiffre)',    '#fffdf6', '#8a651c', 'petit'),
    ('texte carte en marge',        '#2b2113', '#fffcf3', 'petit'),
    ('étiquette carte (contenu)',   '#3f4d6b', '#e7ebf3', 'petit'),
    ('étiquette carte (règle)',     '#3c4818', '#eef1e4', 'petit'),
    ('étiquette carte (débat)',     '#8c4212', '#f7e6dd', 'petit'),
    ('étiquette carte (piège)',     '#a33a3a', '#fbeaea', 'petit'),
    ('étiquette carte (méthode)',   '#3f7a46', '#eef4ee', 'petit'),
    ('étiquette carte (langue)',    '#7a5a17', '#f0dfae', 'petit'),
    ('essentiel résumé',            '#2b2113', '#faf3e1', 'petit'),
    ('comm avertissement',          '#7c3a12', '#f6e3d8', 'petit'),
    ('vocab en-têtes',              '#6b5d43', '#faf3e1', 'petit'),
    ('vocab translittération',      '#614f38', '#fffcf3', 'petit'),
    ('fiche savante dt (Z2-103)',   '#3c4818', '#faf3e1', 'petit'),
    ('encadré réponse (Z2-103)',    '#3c4818', '#eef1e0', 'petit'),
    ('médaillon matn (Z2-103)',     '#fffdf6', '#8a651c', 'petit'),
]
# paires par cycle : titre/méta/arabe/compte sur voile ; médaille et nav ouverte
for nom, voile, coul, prof in VOILES:
    P += [
        (f'cycle {nom} : titre',    '#2b2113', voile, 'grand'),
        (f'cycle {nom} : méta',     '#6b5d43', voile, 'petit'),
        (f'cycle {nom} : arabe',    prof, voile, 'grand'),
        (f'cycle {nom} : compte',   prof, '#fffcf3', 'petit'),
        (f'cycle {nom} : plaque effectif (or-p)', prof, '#f0dfae', 'petit'),
        (f'cycle {nom} : arabe or (stop clair)', '#9c7619', voile, 'grand'),
        (f'cycle {nom} : arabe or (stop sombre)', '#6b4f10', voile, 'grand'),
        (f'cycle {nom} : médaille', '#ffffff', coul, 'grand'),
    ]
# nav cycle active : pilule pleine --nav-coul, pire cas = couleur la plus claire
nav_claire = max([c for _, _, c, _ in VOILES], key=luminance)
P.append(('nav cycle active', '#f6efdb', nav_claire, 'petit'))

echecs, sous_obj = [], []
print('===== PORTES DE LA BIBLIOTHÈQUE SUR PARCHEMIN CONTINU (v8, Z2-100) =====')
for lib, fg, bg, taille in P:
    fg = hexalpha(fg, bg)
    r = ratio(fg, bg)
    seuil = MIN[taille]
    ok = 'PASS' if r >= seuil else ('EXCEPTION DOCUMENTÉE' if lib in EXCEPTIONS else 'ÉCHEC')
    if r < seuil and lib not in EXCEPTIONS:
        echecs.append((lib, fg, bg, r, seuil))
    elif r < OBJ[taille]:
        sous_obj.append((lib, fg, bg, r, OBJ[taille]))
    print(f'  {lib:<34} {fg} / {bg}  {r:5.2f}:1  (min {seuil})  {ok}')
print(f'  → {len(P)} paires : {len(echecs)} échec(s) AA, {len(sous_obj)} sous-objectif')
for lib, fg, bg, r, s in echecs:
    print(f'    ÉCHEC  {lib:<32} {r:5.2f}:1 < {s}')
sys.exit(1 if echecs else 0)
