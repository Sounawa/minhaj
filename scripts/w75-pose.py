#!/usr/bin/env python3
"""W75 : pose du champ arabe (html) des 26 leçons 226-251 dans le JSON + matrice + registre + worklog.
Exécuter APRÈS w75-assemble.py (fichiers work/w75/<did>-ar.html) — pose seulement les leçons QA-vertes."""
import json, glob, os, re, sys

CLONE = '/home/z/my-project/push-work/minhaj'
W = '/home/z/my-project/work/w75'
MAT = f'{CLONE}/scripts-translate/MATRICE-SOURCES.md'
REG = f'{CLONE}/scripts-ia3/savant-registry-ia3.json'
WL = f'{CLONE}/worklog-ia3.md'
ONLY = {s for s in sys.argv[1:]}  # docIds optionnels à poser (sinon tous les QA-verts)

d = json.load(open(f'{CLONE}/content/books/tafsir-tanawi-3.json', encoding='utf-8'))
posed = []
for f in sorted(glob.glob(f'{W}/pdf-mut23h2u-*-ar.html')):
    did = os.path.basename(f).replace('-ar.html', '')
    if ONLY and did not in ONLY: continue
    x = [l for l in d['lessons'] if l['docId'] == did][0]
    html = open(f, encoding='utf-8').read()
    if '[?' in html or 'EMPTY' in html or 'ERR ' in html:
        print('SKIP (QA):', did); continue
    txt = re.sub(r'<[^>]+>', '', html)
    if re.search(r'[A-Za-z]{2,}', txt):
        print('SKIP (latin):', did); continue
    if len(html) < 1200:
        print('SKIP (court):', did); continue
    x['html'] = html
    posed.append(did)
json.dump(d, open(f'{CLONE}/content/books/tafsir-tanawi-3.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'posées: {len(posed)} — ' + ' '.join(p.replace("pdf-mut23h2u-","") for p in posed))

if posed:
    m = open(MAT, encoding='utf-8').read()
    n = 0
    for did in posed:
        num = did.replace('pdf-mut23h2u-', '')
        i = m.index(did); j = m.index('\n', i)
        ligne = m[m.rindex('\n', 0, i) + 1:j]
        if 'W75 : arabe' in ligne: continue
        parts = [p.strip() for p in ligne.split('|')]
        parts[6] = ((parts[6] + ' ; ') if parts[6] else '') + 'W75 : arabe transcrit du fascicule (VLM verbatim IA-3)'
        m = m.replace(ligne, '| ' + ' | '.join(parts[1:7]) + ' |')
        n += 1
    open(MAT, 'w', encoding='utf-8').write(m)
    print(f'matrice: {n} notes')

    r = json.load(open(REG, encoding='utf-8'))
    k = 0
    for did in posed:
        tag = f'tafsir-tanawi-3/{did}'
        if tag not in r['hand']:
            r['hand'].append(tag); k += 1
    json.dump(r, open(REG, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(f'registre: +{k} (hand {len(r["hand"])})')

    wl = open(WL, encoding='utf-8').read()
    if 'W75 (2026-11-29)' not in wl:
        entree = ('\n- W75 (2026-11-29) : mission utilisateur « traiter la découverte » = production du champ arabe (html) des 26 leçons '
                  'coraniques 226-251 de tafsir-tanawi-3, vides depuis les poses W70-W72 (le site rendait ces leçons sans texte arabe). '
                  'Pipeline : fascicule versionné (offset PDF=imprimé=0, vérifié sur le pied de page p.10) → 191 pages rendues 150 dpi → '
                  'transcription VLM verbatim (prompt « ## sections + [?] ») → assemblage scripts/w75-assemble.py (squelette calqué sur '
                  'les leçons de tafsir-tanawi-2 : h1=titleAr + dl + intro « (الدرس N) » + أهداف الدرس ul + تمهيد + الآيــات + الشرح + '
                  'تثبيت ; tanawi-2 laisse le bloc الآيــات vide, production W75 plus complète) → QA par leçon (balises appariées, 0 latin, '
                  '0 [?], sections versets+commentaire présentes, verset A du range présent, ≥1200 car) → pose. Doctrine API : le '
                  'parallélisme 4 ouvriers a déclenché des rejets instantanés (166 pages EMPTY) ; relance séquentielle avec retries ×3 + '
                  'backoff (w75-worker2.sh). Réserves de lecture consignées si [?] résiduels. Prochaines étapes : finir les pages restantes, '
                  'puis tafsir-3es/591, audit doublons الشورى, 621-622.')
        open(WL, 'a', encoding='utf-8').write(entree + '\n')
        print('worklog W75 consigné')
