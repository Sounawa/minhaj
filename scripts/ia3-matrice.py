#!/usr/bin/env python3
"""W66 : génération de scripts-translate/MATRICE-SOURCES.md (zone IA-3, cycle secondaire).
Statuts par leçon restante : local / archive / doublon / bloquee / prete."""
import json, subprocess, urllib.parse

CLONE = '/home/z/my-project/push-work/minhaj'
MINE = ['tajwid-3es', 'fiqh-3es', 'tafsir-3es', 'usul-fiqh-tanawi-2',
        'usul-fiqh-tanawi-3', 'tafsir-tanawi-3', 'fikr-islami-tanawi-1']
LOCAL = {  # manuels versionnés dans content/textbooks-src/ (ls-tree origin/main)
    'tafsir-3es': 'tafsir-3-iadadi_text.pdf',
    'fiqh-3es': 'fiqh-3-iadadi_text.pdf',
    'tafsir-tanawi-3': 'tafsir-3-thanawi_text.pdf',
}
ITEM = 'https://archive.org/download/1_20220304_20220304_2251/'

# 1) re-tentative archive.org (métadonnées collection)
r = subprocess.run(['curl', '-sS', '-m', '20', '-o', '/home/z/my-project/work/aorg-files.json',
                    '-w', '%{http_code}', 'https://archive.org/metadata/1_20220304_20220304_2251'],
                   capture_output=True, text=True)
ia_code = r.stdout.strip()
ia_ok = False
names = []
if ia_code == '200':
    try:
        d = json.load(open('/home/z/my-project/work/aorg-files.json'))
        names = [f['name'] for f in d.get('files', []) if f['name'].lower().endswith('.pdf')]
        ia_ok = True
    except Exception:
        pass
print('archive.org:', ia_code, 'pdfs:', len(names))

# 2) inventaire complet des leçons (tous livres) pour le scan doublon
all_books = {}
for slug in MINE:
    d = json.load(open(f'{CLONE}/content/books/{slug}.json'))
    all_books[slug] = d['lessons']
# doublon : pdfUrls de mes 4 livres sans manuel local
missing = [b for b in MINE if b not in LOCAL]
url_of_missing = {}
for b in missing:
    url_of_missing[b] = sorted({(x.get('pdfUrl') or '') for x in all_books[b] if x.get('pdfUrl')})
doubles = {}  # b -> [(livre, docId)]
if url_of_missing:
    import os
    for fn in os.listdir(f'{CLONE}/content/books'):
        if not fn.endswith('.json') or fn[:-5] in MINE:
            continue
        try:
            dl = json.load(open(f'{CLONE}/content/books/{fn}'))['lessons']
        except Exception:
            continue
        for b, urls in url_of_missing.items():
            for x in dl:
                if (x.get('htmlFr') or '') and x.get('pdfUrl') in urls:
                    doubles.setdefault(b, []).append((fn[:-5], x['docId']))
for b in missing:
    print(b, 'urls:', len(url_of_missing[b]), 'doublons:', len(doubles.get(b, [])))

# 3) fichier matrice
head = [
    '# MATRICE-SOURCES — l’état des sources par leçon restante (zone IA-3, cycle secondaire)',
    '',
    '> Créée par IA-3 le 2026-11-28 (mission « matrice des sources »). Une ligne par leçon RESTANTE de mes 7 manuels.',
    '> Les autres zones (IA-1 lycée, IA-2 préparatoire) ajoutent leurs lignes au même format sans le modifier.',
    '> Statuts : **local** = manuel versionné dans `content/textbooks-src/` ; **archive** = téléchargeable depuis l’item',
    '> archive.org `1_20220304_20220304_2251` ; **doublon** = `pdfUrl` strictement identique à une leçon déjà traduite',
    '> (renvoi de référence, doctrine `GARDE-DOUBLON`) ; **bloquee** = introuvable ce tour (tentatives en notes) ;',
    '> **prete** = `htmlFr` livrée (leçon transcrite).',
    '> Inventaire : `content/books/*.json` (source de vérité) ; manuels : `git ls-tree origin/main content/textbooks-src/`.',
    '',
    '| livre | n° | docId | titre | statut | référence source | notes |',
    '|---|---|---|---|---|---|---|',
]
lines = list(head)
n_head = len(head)
tot = 0
for b in MINE:
    ls = all_books[b]
    rem = [x for x in ls if not (x.get('htmlFr') or '')]
    tot += len(rem)
    if b in LOCAL:
        ref, st, note = LOCAL[b], 'local', ''
    else:
        dl = doubles.get(b, [])
        refdl = ' ; '.join(f'{s}/{i}' for s, i in dl[:3]) + ('…' if len(dl) > 3 else '')
        if dl:
            ref, st = refdl, 'doublon'
            note = 'pdfUrl identique à des leçons déjà traduites'
        elif ia_ok:
            # chercher un fichier archive.org correspondant (slug heuristique)
            pat = b.replace('-tanawi', '').replace('-2', '').replace('-3', '').replace('-1', '')
            hits = [n for n in names if pat in n.lower()] if pat else []
            st = 'archive' if hits else 'bloquee'
            ref = hits[0] if hits else '—'
            note = 'fichier collection archive.org' if hits else 'archive.org joignable mais aucun fichier correspondant trouvé'
        else:
            st, ref = 'bloquee', '—'
            note = ('archive.org injoignable ce tour (HTTP ' + ia_code + ') — revérifier ; '
                    'habous.gov.ma fermé ; pas de doublon pdfUrl détecté')
    for x in rem:
        n = x['docId'].rsplit('-', 1)[-1]
        t = (x.get('titleFr') or '?').replace('|', '/')
        lines.append(f'| {b} | {n} | {x["docId"]} | {t} | {st} | {ref} | {note} |')
# comptes rendus (haut du fichier)
head.insert(10, f'> Nombre de leçons restantes (zone IA-3) : **{tot}** — local : '
            + ', '.join(f'{b} {len([x for x in all_books[b] if not (x.get("htmlFr") or "")])}' for b in MINE if b in LOCAL)
            + ' ; sources à retrouver : ' + ', '.join(b for b in MINE if b not in LOCAL) + '.')
head.insert(11, '')
lines = head + lines[n_head:]
out = f'{CLONE}/scripts-translate/MATRICE-SOURCES.md'
open(out, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('matrice écrite:', out, '-', tot, 'leçons')
