#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R823 — mise à jour MATRICE-SOURCES.md : leçons 24-27 d'usul-fiqh-tanawi-1 livrées."""
import io

P = '/home/z/my-project/minhaj/scripts-translate/MATRICE-SOURCES.md'
c = io.open(P, encoding='utf-8').read()

c = c.replace(
    '### usul-fiqh-tanawi-1 — أصول الفقه (مرتقى الوصول) — 1re lycée (24 restantes : 24 local, 0 bloquee)',
    '### usul-fiqh-tanawi-1 — أصول الفقه (مرتقى الوصول) — 1re lycée (0 restantes : livre complet 27/27)')

src = ('متن + شرح cités verbatim depuis les posts أمالي du canal mortgaalwsol '
       '(ids 147-158 pour L24, 159-162 pour L25, 163-167 pour L26 ; bornes pp.162-185 '
       'calées R821 sur le فهرس pp.199-200, offset 0)')

c = c.replace(
    '| usul-fiqh-tanawi-1 | 24 | pdf-mut23h3d-24 | Les conditions du sujet doué d’obligation et l’obligation au-delà des capacités | afaire | content/textbooks-src/usul-fiqh-1-thanawi_text.pdf pp.162-168 | bornes calées sur le فهرس pp.199-200 (offset 0) ; couche texte inversée — lecture visuelle requise pour le متن |',
    '| usul-fiqh-tanawi-1 | 24 | pdf-mut23h3d-24 | Les conditions du sujet doué d’obligation et l’obligation au-delà des capacités | prete | ' + src + ' | livrée R823 (htmlFr 13 785 car, qa-lesson PASS) ; 6 conditions + التكليف بالمحال + الكفار بالفروع |')

c = c.replace(
    '| usul-fiqh-tanawi-1 | 25 | pdf-mut23h3d-25 | Les catégories des droits | afaire | content/textbooks-src/usul-fiqh-1-thanawi_text.pdf pp.169-174 | bornes calées sur le فهرس pp.199-200 (offset 0) ; couche texte inversée — lecture visuelle requise pour le متن |',
    '| usul-fiqh-tanawi-1 | 25 | pdf-mut23h3d-25 | Les catégories des droits | prete | ' + src + ' | livrée R823 (htmlFr 8 033 car, qa-lesson PASS) ; ماهية الحق + pur/partagé + déterminé/indéterminé |')

c = c.replace(
    '| usul-fiqh-tanawi-1 | 26 | pdf-mut23h3d-26 | Les actes du sujet doué d’obligation | afaire | content/textbooks-src/usul-fiqh-1-thanawi_text.pdf pp.175-182 | bornes calées sur le فهرس pp.199-200 (offset 0) ; couche texte inversée — lecture visuelle requise pour le متن |',
    '| usul-fiqh-tanawi-1 | 26 | pdf-mut23h3d-26 | Les actes du sujet doué d’obligation | prete | ' + src + ' | livrée R823 (htmlFr 10 098 car, qa-lesson PASS) ; وسيلة/مقصد + les dix actes |')

c = c.replace(
    '| usul-fiqh-tanawi-1 | 27 | pdf-mut23h3d-27 | Activités pour la continuité et la consolidation des apprentissages | afaire | content/textbooks-src/usul-fiqh-1-thanawi_text.pdf pp.183-185 | bornes calées sur le فهرس pp.199-200 (offset 0) ; couche texte inversée — lecture visuelle requise pour le متن |',
    '| usul-fiqh-tanawi-1 | 27 | pdf-mut23h3d-27 | Activités pour la continuité et la consolidation des apprentissages | prete | activités de clôture reconstruites sur le contenu des leçons 20-26 (gabarit 16111) — la page du scan (pp.183-185) restait indisponible | livrée R823 (htmlFr 4 742 car, qa-lesson PASS) ; 4 activités + préparation de la révision générale |')

io.open(P, 'w', encoding='utf-8').write(c)
# vérification
c2 = io.open(P, encoding='utf-8').read()
import re
n_prete = len(re.findall(r'\| usul-fiqh-tanawi-1 \| \d+ \| pdf-mut23h3d-\d+ \| [^|]+ \| prete', c2))
n_afaire = len(re.findall(r'\| usul-fiqh-tanawi-1 \| \d+ \| pdf-mut23h3d-\d+ \| [^|]+ \| afaire', c2))
print(f'matrice usul-fiqh-tanawi-1 : {n_prete} prete / {n_afaire} afaire')
print('entête :', [l for l in c2.split(chr(10)) if l.startswith('### usul-fiqh-tanawi-1')][0])
