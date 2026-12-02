# -*- coding: utf-8 -*-
"""W88 — maj de scripts-translate/MATRICE-SOURCES.md :
- tafsir-3es 621-622 → prete (livrées W88) ;
- tafsir-3es 591-598 → prete (déjà posées par le propriétaire/IA-1 — matrice périmée, constat W88) ;
- usul-fiqh-tanawi-2/3 (30+30 lignes bloquee périmées) → prete (livres clos W80-W87) ;
- compte IA-3 révisé."""
import re, sys

F = '/home/z/my-project/scripts-translate/MATRICE-SOURCES.md'
t = open(F, encoding='utf-8').read()

def set_status(t, doc_id, note):
    # ligne : | livre | N | docId | titre | statut | source | notes |
    pat = re.compile(r'(\|\s*[^|]+\|\s*\d+\s*\|\s*' + re.escape(doc_id) + r'\s*\|\s*[^|]+\|\s*)(local|bloquee)(\s*\|)')
    m = pat.search(t)
    if not m:
        print(f'  !! ligne introuvable pour {doc_id}'); return t, False
    t = pat.sub(lambda mm: mm.group(1) + 'prete' + mm.group(3), t, count=1)
    # ajouter la note en fin de ligne (colonne notes)
    pat2 = re.compile(r'(\|\s*' + re.escape(doc_id) + r'\s*\|[^\n]*)\|\s*$', re.M)
    if pat2.search(t):
        t = pat2.sub(lambda mm: mm.group(1).rstrip() + ' ' + note + ' |', t, count=1)
    else:
        print(f'  !! colonne notes introuvable pour {doc_id}')
    return t, True

n = 0
for num in ('591','592','593','594','595','596','597','598'):
    t, ok = set_status(t, 'pdf-mut23h36-'+num, ' déjà posée par le propriétaire/IA-1 (constat W88 — matrice périmée)'); n += ok
for num in ('621','622'):
    t, ok = set_status(t, 'pdf-mut23h36-'+num, ' livrée W88 (transcription VLM 300 dpi du fascicule tafsir-3-iadadi_text.pdf pp.167-173 croisée à la couche OCR ; réserves au worklog-ia3.md)'); n += ok
# usul-2 / usul-3 : docIds mut23h2s-170..199 / mut23h2p|q-82..111 — par numéro de leçon dans la matrice
for book, rng in (('usul-fiqh-tanawi-2', range(170,200)), ('usul-fiqh-tanawi-3', range(82,112))):
    for i in rng:
        pat = re.compile(r'(\|\s*' + book + r'\s*\|\s*' + str(i) + r'\s*\|[^|\n]*\|[^|\n]*\|\s*)bloquee(\s*\|)')
        if pat.search(t):
            t = pat.sub(lambda mm: mm.group(1) + 'prete' + mm.group(2), t, count=1); n += 1
# compte IA-3
t = t.replace(
    'Le compte IA-3 : **166 leçons restantes** (local 50 + bloquee 116). fiqh-3es est achevé depuis le partage (0 restante).',
    'Le compte IA-3 (révisé le 02/12/2026, W88) : **0 restante actionnable (local)** ; 56 bloquee (tajwid-3es 28, fikr-islami-tanawi-1 28 — archive.org 429, à re-sonder). tafsir-3es (43/43), tafsir-tanawi-3 (29/29), usul-fiqh-tanawi-2 (30/30) et usul-fiqh-tanawi-3 (30/30) sont clos et vérifiés en ligne. Prochaines cibles IA-3 si déblocage : rasm-wa-dabt-5ep (27 local, source locale), rasm-wa-dabt-6ep (29 local, source locale), usul-qiyam-5ep (26 local, source locale). fiqh-3es est achevé depuis le partage (0 restante).')

open(F, 'w', encoding='utf-8').write(t)
print(f'matrice : {n} lignes mises à jour')
