#!/usr/bin/env python3
"""W66 : fusion MATRICE-SOURCES (conflit IA-1/IA-3 même jour) — base IA-1 (origin/main) + section IA-3."""
import json, subprocess

CLONE = '/home/z/my-project/push-work/minhaj'
MINE = ['tajwid-3es', 'fiqh-3es', 'tafsir-3es', 'usul-fiqh-tanawi-2',
        'usul-fiqh-tanawi-3', 'tafsir-tanawi-3', 'fikr-islami-tanawi-1']
LOCAL = {
    'tafsir-3es': 'tafsir-3-iadadi_text.pdf',
    'fiqh-3es': 'fiqh-3-iadadi_text.pdf',
    'tafsir-tanawi-3': 'tafsir-3-thanawi_text.pdf',
}

base = subprocess.run(['git', '-C', CLONE, 'show', 'origin/main:scripts-translate/MATRICE-SOURCES.md'],
                      capture_output=True, text=True).stdout
old_title = base.splitlines()[0]
base = base.replace(old_title,
    '# MATRICE-SOURCES — les zones IA-1 (cycle lycée) et IA-3 (cycle secondaire), inventaire du 28 novembre 2026 (IA-2 ajoutera la sienne au même format)')

sec = [
    '',
    '---',
    '',
    '## Zone IA-3 (cycle secondaire) — ajout IA-3 du 28/11/2026',
    '',
    '> Fusion du même jour : la matrice d’IA-1 est conservée telle quelle ; le titre du fichier a été généralisé aux trois zones (format et statuts inchangés). Le compte IA-3 : **166 leçons restantes** (local 50 + bloquee 116). fiqh-3es est achevé depuis le partage (0 restante).',
    '',
    'Méthode d’audit IA-3 (28/11/2026) :',
    '',
    '1. **local** : `git ls-tree origin/main content/textbooks-src/` — tafsir-3-iadadi_text.pdf (= tafsir-3es), fiqh-3-iadadi_text.pdf (= fiqh-3es, achevé), tafsir-3-thanawi_text.pdf (= tafsir-tanawi-3).',
    '2. **archive (item 1_20220304_20220304_2251)** : INJOIGNABLE ce jour (HTTP 429 puis 000, deux tentatives) — sondes à refaire aux tours suivants pour tajwid-3es, usul-fiqh-tanawi-2/3, fikr-islami-tanawi-1 ; l’audit IA-1 n’a pas couvert ces titres.',
    '3. **doublon** : scan des `pdfUrl` des leçons déjà traduites des 64 livres — 0 correspondance exacte (28 + 30 + 30 + 28 urls distinctes).',
    '4. **wayback** : non sondé ce jour (réseau dégradé, cf. IA-1).',
    '',
    '| livre | n° | docId | titre | statut | référence source | notes |',
    '|---|---|---|---|---|---|---|',
]
rows = []
for b in MINE:
    ls = json.load(open(f'{CLONE}/content/books/{b}.json'))['lessons']
    rem = [x for x in ls if not (x.get('htmlFr') or '')]
    if b in LOCAL:
        st, ref, note = 'local', 'content/textbooks-src/' + LOCAL[b], ''
        if b == 'tafsir-3es':
            note = '586-598 jamais transcrites ; 603-606 livrées par IA-3 (W65a-d) ; 607-614 par le propriétaire'
    else:
        st, ref, note = 'bloquee', '—', 'archive.org injoignable (429/000) ce jour ; 0 doublon pdfUrl ; à revérifier'
    for x in rem:
        n = x['docId'].rsplit('-', 1)[-1]
        t = (x.get('titleFr') or '?').replace('|', '/')
        rows.append(f'| {b} | {n} | {x["docId"]} | {t} | {st} | {ref} | {note} |')
sec += rows
merged = base.rstrip() + '\n' + '\n'.join(sec) + '\n'
open(f'{CLONE}/scripts-translate/MATRICE-SOURCES.md', 'w', encoding='utf-8').write(merged)
print('fusion écrite — lignes IA-3:', len(rows), '; total lignes table:', merged.count('\n| '))
