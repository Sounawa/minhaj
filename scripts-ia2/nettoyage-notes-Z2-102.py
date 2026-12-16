#!/usr/bin/env python3
"""Z2-102 — nettoyage des notes de production internes restées dans le
texte public (suite de Z2-86). Trois champs seulement, remplacements
littéraux exacts, aucune resérialisation JSON (diff minimal)."""
import json, pathlib, sys

RACINE = pathlib.Path('/home/z/my-project/minhaj-clone')
FICHIER = RACINE / 'content/books/hadith-tanawi-2.json'

REMP = [
    # L5 — chapeau : numéro de pose interne (livre de comptes, pas de la provenance)
    (", pose R845 au gabarit R816 ; les passages",
     " ; les passages"),
    # L5 — réserves : clause de journal de production (balise retirée, compteur)
    (" ; balise A-REMPLACER retirée (19 → 18).</p>",
     ".</p>"),
    # L6 — chapeau : même convention de pose interne
    (", pose R851 au gabarit R816 ; les passages",
     " ; les passages"),
    # L6 — réserves : clause de journal (composition remplacée, compteur, cf. Z2-89)
    (" ; composition IA-4 remplacée par la transcription intégrale (restait sans plage de pages imprimées, cf. Z2-89) — compteur compositions 18 → 17.</p>",
     ".</p>"),
]

raw = FICHIER.read_text(encoding='utf-8')
for ancien, nouveau in REMP:
    n = raw.count(ancien)
    assert n == 1, f"attendu 1 occurrence, trouvé {n} : {ancien[:60]!r}"
    raw = raw.replace(ancien, nouveau)
FICHIER.write_text(raw, encoding='utf-8')

# contrôle : JSON toujours valide, plus aucun marqueur interne
d = json.loads(FICHIER.read_text(encoding='utf-8'))
marqueurs = ('A-REMPLACER', 'au gabarit', 'cf. Z2-', 'compteur compositions', 'IA-4 remplacée')
residus = []
for idx, l in enumerate(d['lessons'], 1):
    for k in ('html', 'htmlFr'):
        v = l.get(k) or ''
        for m in marqueurs:
            if m in v:
                residus.append(f'L{idx}.{k}: {m}')
print('JSON valide —', len(d['lessons']), 'leçons')
print('résidus:', residus or 'AUCUN')
# vérifier que les tailles ont juste diminué des clauses retirées
for idx, attendu in ((4, None), (5, None)):
    v = d['lessons'][idx]['htmlFr']
    print(f'L{idx+1} htmlFr {len(v)} car — fin: …{v[-90:]}')
