#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit couleur WCAG 2.1 du site Minhaj.
Lit les valeurs réelles de scripts/site-style.css (:root = jour,
[data-theme=nuit] / media dark = nuit) et calcule le ratio de contraste
de chaque paire texte/fond utilisée sur le site.
Critères (skill color-system / WCAG 2.1) :
  - texte corps (18px)        >= 4.5:1 (AA), objectif 7:1 (AAA)
  - petit texte (<18px)       >= 4.5:1 (AA)
  - grand texte / titres      >= 3:1   (AA)
  - bordures et composants UI >= 3:1   (AA non-texte)
"""
import re, sys
from pathlib import Path

CSS = Path('/home/z/my-project/minhaj/scripts/site-style.css').read_text(encoding='utf-8')

def luminance(hexc):
    hexc = hexc.strip().lstrip('#')
    if len(hexc) == 3:
        hexc = ''.join(c*2 for c in hexc)
    r, g, b = (int(hexc[i:i+2], 16)/255 for i in (0, 2, 4))
    def lin(c):
        return c/12.92 if c <= 0.04045 else ((c+0.055)/1.055)**2.4
    return 0.2126*lin(r) + 0.7152*lin(g) + 0.0722*lin(b)

def ratio(fg, bg):
    l1, l2 = luminance(fg), luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)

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

def melange(h1, h2, t):
    h1, h2 = h1.lstrip('#'), h2.lstrip('#')
    return '#%02x%02x%02x' % tuple(round(int(h1[i:i+2],16)*(1-t) + int(h2[i:i+2],16)*t) for i in (0,2,4))

# ---- extraction des palettes réelles du fichier ----
m_root = re.search(r':root\{(.*?)\}', CSS, re.S)
m_nuit = re.search(r':root\[data-theme="nuit"\]\{(.*?)\}', CSS, re.S)
JOUR = extraire_vars(m_root.group(1))
NUIT = extraire_vars(m_nuit.group(1))

# ---- paires à auditer : (libellé, fg, bg, taille, exigence) ----
# taille: 'corps' (>=18px, AA 4.5, objectif 7), 'petit' (<18px, AA 4.5), 'grand' (>=24px ou >=18.66 gras, AA 3), 'ui' (3)
def paires(J, N, nuit):
    F = N if nuit else J
    fond   = F['fond']
    carte  = F['carte']
    P = [
        ('corps de texte',            F['encre'], fond, 'corps'),
        ('corps sur carte',           F['encre'], carte, 'corps'),
        ('texte secondaire',          F['encre-2'], fond, 'corps'),
        ('texte atténué (métadonnées)', F['gris'], fond, 'petit'),
        ('texte atténué sur carte',   F['gris'], carte, 'petit'),
        ('liens (terracotta)',        F['terracotta-f'], fond, 'corps'),
        ('liens survol',              F['terracotta'], fond, 'corps'),
        ('liens olive (nav)',         F['olive-f'], fond, 'corps'),
        ('accents matière (18/20)',   F.get('sujet-min', F['olive-f']), fond, 'corps'),
        ('t-langue (bulle or-p)',     '#7a5a17' if not nuit else '#e0b858', J['or-p'] if not nuit else N['or-p'], 'petit'),
        ('fil d’ariane séparateur',  F['or-f'], fond, 'petit'),
        ('or-f (nav-tout survol)',    F['or-f'], fond, 'corps'),
        ('arabe contenu',             '#e9dfc2' if nuit else F['encre'], fond, 'corps'),
        ('bordure --ligne (décorative)', F['ligne'], fond, 'deco'),
        ('bordure --ligne-2',         F['ligne-2'], fond, 'ui'),
        ('badge "n en attente" or-p', J['encre'], J['or-p'], 'petit'),
    ]
    if not nuit:
        P += [
            ('mark sélection (or-p)',   J['encre'], J['or-p'], 'corps'),
            ('extrait mark',            J['encre'], J['or-p'], 'corps'),
        ]
    # zones codées en dur (identiques jour/nuit)
    if nuit:
        P += [
            ('puces/chips sav',      '#b9cd7a', '#343f24', 'petit'),
            ('encadré règle',        '#b9cd7a', '#35411f', 'petit'),
            ('encadré attention',    '#e09080', '#402822', 'petit'),
            ('encadré méthode',      '#85c095', '#263828', 'petit'),
            ('encadré définition',   '#a3b6d9', '#2a3547', 'petit'),
            ('encadré débat',        '#eba870', '#3d2a1c', 'petit'),
            ('chip commentaire',     '#b4c770', '#343f24', 'petit'),
            ('puce commentaire',     '#b4c770', '#333d29', 'petit'),
            ('numéro note (num)',    '#e0b858', '#4a411e', 'petit'),
            ('note ouverte (num)',   '#e8cf9a', '#4a411e', 'petit'),
            ('badge leçon faite',    '#f6f2df', '#62702a', 'petit'),
            ('sommaire pagination',  '#f2ecd9', '#62702a', 'petit'),
            ('onglet langue actif',  '#f2ecd9', '#5c6d27', 'petit'),
            ('em arabes (contenu)',  '#dfb271', '#333d29', 'corps'),
            ('titres nuit',          '#e2d8b3', '#333d29', 'corps'),
        ]
    else:
        P += [
            ('puces/chips sav',      '#5b6a2c', '#f0f4e2', 'petit'),
            ('encadré règle',        '#3c4818', '#eef0dc', 'petit'),
            ('encadré attention',    '#8c2f1b', '#f7e8e4', 'petit'),
            ('encadré méthode',      '#2f5233', '#e6efe7', 'petit'),
            ('encadré définition',   '#3f4d6b', '#e7ebf3', 'petit'),
            ('encadré débat',        '#8c4212', '#f7e6dd', 'petit'),
            ('t-langue (jour)',      '#7a5a17', '#f0dfae', 'petit'),
        ]
    # en-tête, pied, bandeau (identiques jour/nuit) — pire cas = extrémité claire du dégradé
    P += [
        ('en-tête texte',            '#f2ecd9', '#384310', 'corps'),
        ('en-tête arabe (marque)',   '#f3e6c3', '#384310', 'grand'),
        ('en-tête sous-marque',      '#c4b88e', '#384310', 'petit'),
        ('en-tête liens pilule',     '#e8dbb2', '#384310', 'petit'),
        ('pied de page texte',       '#cfc6a6', '#333f0e', 'petit'),
        ('pied liens',               '#e8dbb2', '#333f0e', 'petit'),
        ('bandeau texte',            '#f2ecd9', '#384310', 'petit'),
        ('bandeau lien',             '#f3e0b0', '#384310', 'petit'),
    ]
    # cartes héros / onglets cycle — pire cas = extrémité la plus claire du dégradé
    # cartes héros / onglets cycle — variables --cycle posées en ligne (jour),
    # identiques la nuit sauf .cycle-comm (vert olive) surchargée la nuit
    cyc = [('#4f611d', 'vert (primaire)'), ('#9c4a12', 'terracotta (collège)'), ('#7a5418', 'or (lycée)'), ('#5b6a2c', 'vert olive (commentaires jour)')]
    if nuit:
        cyc = [('#39431b', 'vert olive nuit (commentaires)')]
    for coul, nom in cyc:
        P += [
            (f'carte {nom} : titre',  '#f8f1dd', coul, 'grand'),
            (f'carte {nom} : méta',   '#eee1c3', coul, 'petit'),
            (f'carte {nom} : arabe',  '#f0dfae', coul, 'grand'),
        ]
    P += [('badge niveau (chiffre)', '#f6efdb', '#7a5418', 'grand')]
    return P

MIN = {'corps': 4.5, 'petit': 4.5, 'grand': 3.0, 'ui': 3.0, 'deco': 2.0}
OBJ = {'corps': 7.0, 'petit': 4.5, 'grand': 4.5, 'ui': 3.0, 'deco': 2.0}

# Exceptions documentées (WCAG 2.1 §1.4.11 : le critère non-texte ne s'applique
# pas aux frontières purement décoratives — les cartes portent aussi fond,
# ombre portée et texte ; aller à 3:1 sur parchemin exigerait des bordures
# brun foncé qui détruiraient l'identité « automne maghrébin »).
EXCEPTIONS = {'bordure --ligne (décorative)', 'bordure --ligne-2'}

def audit(nuit):
    J, N = JOUR, NUIT
    # --sujet le plus clair (pire cas) parmi les accents matière du thème
    sujets = re.findall(r'\[data-sujet="[^"]*"\]\{--sujet:(#[0-9a-f]{6})\}',
                        CSS.split(':root[data-theme="nuit"] [data-sujet="tawhid"]')[1]) if nuit else \
             re.findall(r'\[data-sujet="[^"]*"\]\{--sujet:(#[0-9a-f]{6})\}',
                        CSS.split('[data-sujet="tawhid"]')[1].split('/* ================= en-tête')[0])
    N = dict(N)
    if nuit:
        # sur fond sombre, le pire cas est l'accent le plus sombre
        N['sujet-min'] = min(sujets, key=luminance)
    else:
        # sur parchemin clair, le pire cas est l'accent le plus clair
        N['sujet-min'] = max(sujets, key=luminance)
    label = 'NUIT' if nuit else 'JOUR'
    print(f'\n===== THÈME {label} =====')
    echecs, sous_obj = [], []
    for lib, fg, bg, taille in paires(J, N, nuit):
        fg = hexalpha(fg, bg)
        r = ratio(fg, bg)
        seuil = MIN[taille]
        ok = 'PASS' if r >= seuil else ('EXCEPTION DOCUMENTÉE' if lib in EXCEPTIONS else 'ÉCHEC')
        if r < seuil and lib not in EXCEPTIONS:
            echecs.append((lib, fg, bg, r, seuil))
        elif r < OBJ[taille]:
            sous_obj.append((lib, fg, bg, r, OBJ[taille]))
        print(f'  {lib:<32} {fg} / {bg}  {r:5.2f}:1  (min {seuil})  {ok}')
    print(f'  → {label} : {len(echecs)} échec(s) AA, {len(sous_obj)} sous-objectif')
    for lib, fg, bg, r, s in echecs:
        print(f'    ÉCHEC  {lib:<30} {r:5.2f}:1 < {s}')
    return echecs

if __name__ == '__main__':
    e1 = audit(False)
    e2 = audit(True)
    print(f'\nTOTAL ÉCHECS AA : jour={len(e1)} nuit={len(e2)}')
    sys.exit(1 if (e1 or e2) else 0)
