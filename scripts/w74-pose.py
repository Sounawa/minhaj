#!/usr/bin/env python3
"""W74 : worklog + notes matrice (226-232 re-raccordés) + commit + push."""
import subprocess, json

CLONE = '/home/z/my-project/push-work/minhaj'
WL = f'{CLONE}/worklog-ia3.md'
MAT = f'{CLONE}/scripts-translate/MATRICE-SOURCES.md'

# worklog W74 : déjà consigné lors de la première exécution (idempotent)


m = open(MAT, encoding='utf-8').read()
n = 0
for did, pil in [(f'pdf-mut23h2u-{225 + p}', p) for p in range(1, 7)] + [('pdf-mut23h2u-232', '7+8')]:
    i = m.index(did)
    j = m.index('\n', i)
    ligne = m[m.rindex('\n', 0, i) + 1:j]
    if 'W74 : corps re-raccordé au pilote' in ligne: continue
    parts = [p.strip() for p in ligne.split('|')]
    parts[6] = ((parts[6] + ' ; ') if parts[6] else '') + f'W74 : corps re-raccordé au pilote {pil} (mapping résolu sur les §1 des pilotes IA-4)'
    m = m.replace(ligne, '| ' + ' | '.join(parts[1:7]) + ' |')
    n += 1
open(MAT, 'w', encoding='utf-8').write(m)
print(f'matrice: {n} notes ajoutées')

g = lambda *a: subprocess.run(['git', '-C', CLONE, *a], capture_output=True, text=True)
g('add', 'content/books/tafsir-tanawi-3.json', 'scripts-translate/qa-lesson.py',
  'scripts-translate/MATRICE-SOURCES.md', 'worklog-ia3.md')
c = g('commit', '-m', 'fix-ia3 W74: vérification exhaustive des 29 pilotes IA-4 (tafsir-tanawi-3) — mapping réel résolu sur les §1 '
      '(pilotes 1-6→226-231, 7+8 fusionnés→232, 9-27→233-251, 28-29→252-254) ; correction du décalage W73 sur 226-232 (corps re-raccordés au '
      'bon pilote, 232 = fusion 7+8) ; 252-254 : champ arabe htmlAr→html (clé inconnue du gabarit) ; QA ×29 + auto-fix réinjecté ; verifier '
      '29/29 OK (w74-verif.py) ; qa-lesson.py : contrôle dur n°5 parasites d\'extraction ; champ arabe vide 226-251 consigné (cycle W75)')
print(c.stdout.strip()[:200] or c.stderr[:200])
