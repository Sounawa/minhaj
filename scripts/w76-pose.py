#!/usr/bin/env python3
"""W76 : pose du champ arabe (html) des leçons pdf-1..19 de fiqh-2es dans le JSON + registre + worklog.
Exécuter APRÈS w76-assemble.py (fichiers work/w76/pdf-N-ar.html) — pose seulement les leçons QA-vertes."""
import json, glob, os, re, sys

CLONE = '/home/z/my-project/push-work/minhaj'
W = '/home/z/my-project/work/w76'
MAT = f'{CLONE}/scripts-translate/MATRICE-SOURCES.md'
REG = f'{CLONE}/scripts-ia3/savant-registry-ia3.json'
WL = f'{CLONE}/worklog-ia3.md'
ONLY = {s for s in sys.argv[1:]}  # docIds optionnels à poser (sinon tous les QA-verts)

d = json.load(open(f'{CLONE}/content/books/fiqh-2es.json', encoding='utf-8'))
posed = []
for f in sorted(glob.glob(f'{W}/pdf-*-ar.html')):
    did = os.path.basename(f).replace('-ar.html', '')
    if ONLY and did not in ONLY: continue
    x = [l for l in d['lessons'] if l['docId'] == did][0]
    if (x.get('html') or '').strip():
        print('SKIP (déjà rempli):', did); continue
    html = open(f, encoding='utf-8').read()
    if '[?' in html or 'EMPTY' in html or 'ERR ' in html or 'ERREUR' in html:
        print('SKIP (QA):', did); continue
    txt = re.sub(r'<[^>]+>', '', html)
    if re.search(r'[A-Za-z]{2,}', txt):
        print('SKIP (latin):', did); continue
    if len(html) < 1000:
        print('SKIP (court):', did); continue
    x['html'] = html
    posed.append(did)
json.dump(d, open(f'{CLONE}/content/books/fiqh-2es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'posées: {len(posed)} — ' + ' '.join(posed))

if posed:
    m = open(MAT, encoding='utf-8').read()
    n = 0
    for did in posed:
        if did not in m: continue   # la matrice IA-3 n'a pas de section fiqh-2es (leçons IA-1/W64)
        i = m.index(did); j = m.index('\n', i)
        ligne = m[m.rindex('\n', 0, i) + 1:j]
        if 'W76 : arabe' in ligne: continue
        parts = [p.strip() for p in ligne.split('|')]
        if len(parts) > 6:
            parts[6] = ((parts[6] + ' ; ') if parts[6] else '') + 'W76 : arabe transcrit du fascicule (VLM verbatim IA-3)'
            m = m.replace(ligne, '| ' + ' | '.join(parts[1:7]) + ' |')
            n += 1
    open(MAT, 'w', encoding='utf-8').write(m)
    print(f'matrice: {n} notes')

    r = json.load(open(REG, encoding='utf-8'))
    k = 0
    for did in posed:
        tag = f'fiqh-2es/{did}'
        if tag not in r['hand']:
            r['hand'].append(tag); k += 1
    json.dump(r, open(REG, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(f'registre: +{k} (hand {len(r["hand"])})')

    wl = open(WL, encoding='utf-8').read()
    if 'W76 (2026-11-30)' not in wl:
        entree = ('\n- W76 (2026-11-30) : extension de la couche arabe au livre fiqh-2es (W74 avait vu le champ vide pour pdf-1..19 ; '
                  'pdf-20..28 déjà remplies par W64). Source : content/textbooks-src/fiqh-2-iadadi_text.pdf (236 p., manuel du cycle '
                  'traditionnel « الطور الإعدادي العتيق », source رسالة ابن أبي زيد + شرح كفاية الطالب + حاشية العدوي ; offset PDF≈imprimé '
                  'vérifié p.206=الإحداد). Cartographie des bornes par pdftotext (titres + أهداف) : pdf-1 p.6, pdf-3 p.27, pdf-10 p.81, '
                  'pdf-11 p.89, pdf-13 p.103, pdf-14 p.111, pdf-15 p.118, pdf-16 p.127, pdf-19 p.153 ; interpolations pdf-2 ~15, pdf-4 ~34, '
                  'pdf-5 ~43, pdf-6 ~50, pdf-7 ~57, pdf-8 ~62, pdf-9 ~73, pdf-12 ~96, pdf-17 ~133, pdf-18 ~145, pdf-19 → ~171. Pipeline '
                  'w76-refine.sh (300 dpi, prompt fiqh, garde q-score, 2 ouvriers) → w76-assemble.py (gabarit W64 calqué : <div> + h2 '
                  '« نص الدرس: متن الرسالة / الفهم (الشرح) / … / الإعداد القبلي », sans h1 ni أهداف ; QA fiqh : متن+شرh présents, 0 latin, '
                  '0 [?], balises, ≥1000 car) → w76-pose.py. ATTENTION : le متن الرسالة transcrit du scan doit être croisé avec le canon '
                  '(Turath, الرسالة) avant pose — le متن est un texte canonique ; réserves de lecture si divergence. Prochaines étapes : '
                  'vagues 2-3 (pp.57-170), spots VLM de bornes, cross-check Turath du متن, pose par lots.')
        open(WL, 'a', encoding='utf-8').write(entree + '\n')
        print('worklog W76 consigné')
