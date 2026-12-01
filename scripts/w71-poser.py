#!/usr/bin/env python3
"""W71 : pose de tafsir-tanawi-3 233-241 (al-Kahf 25-55, leçons 8-16) + complétion de 232
(v.22-24, pilote IA-4 leçon 08) + matrice + registre + worklog W71. 1 commit, poussé ensuite."""
import json, subprocess

CLONE = '/home/z/my-project/push-work/minhaj'
MAT = f'{CLONE}/scripts-translate/MATRICE-SOURCES.md'
REG = f'{CLONE}/scripts-ia3/savant-registry-ia3.json'
WL = f'{CLONE}/worklog-ia3.md'
L = []
SRC = 'pilote IA-4 : al-Muḥarrar al-Wajīz éd. DKI 1422 H t.3 (Shamela=Turath 23632)'

d = json.load(open(f'{CLONE}/content/books/tafsir-tanawi-3.json', encoding='utf-8'))
for n in ['232', '233', '234', '235', '236', '237', '238', '239', '240', '241']:
    did = f'pdf-mut23h2u-{n}'
    x = [l for l in d['lessons'] if l['docId'] == did][0]
    fr = open(f'/home/z/my-project/work/w71-tanawi3-{n}.htmlfr.html', encoding='utf-8').read()
    if n == '232':
        assert 'limitée au commentaire du verset 21' in x['htmlFr']
        x['htmlFr'] = fr
        L.append(f'{did}: htmlFr remplacé (fusion v.21 W69 + v.22-24 pilote 08) — {len(fr)} car, note publique retirée')
    else:
        assert not x.get('htmlFr') and x.get('pdfOnly'), did
        x['htmlFr'] = fr
        L.append(f'{did}: htmlFr posé ({len(fr)} car)')
json.dump(d, open(f'{CLONE}/content/books/tafsir-tanawi-3.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

r = json.load(open(REG, encoding='utf-8'))
for n in ['233', '234', '235', '236', '237', '238', '239', '240', '241']:
    tag = f'tafsir-tanawi-3/pdf-mut23h2u-{n}'
    if tag not in r['hand']:
        r['hand'].append(tag)
json.dump(r, open(REG, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
L.append(f'registre IA-3: hand {len(r["hand"])}')

m = open(MAT, encoding='utf-8').read()
NOTES = {'232': 'complétée W71 ({SRC} pp.507-509 ; leçon v.21-24 maintenant complète, note PARTIEL retirée)',
         '233': 'livrée W71 ({SRC} pp.509-511 ; htmlFr 11 375 car, QA PASS)',
         '234': 'livrée W71 ({SRC} pp.512-514 ; htmlFr 11 325 car, QA PASS)',
         '235': 'livrée W71 ({SRC} pp.514-515 ; htmlFr 4 896 car, QA PASS)',
         '236': 'livrée W71 ({SRC} pp.515-517 ; htmlFr 8 643 car, QA PASS)',
         '237': 'livrée W71 ({SRC} pp.517-519 ; htmlFr 11 428 car, QA PASS)',
         '238': 'livrée W71 ({SRC} pp.518-520 ; htmlFr 4 302 car, QA PASS)',
         '239': 'livrée W71 ({SRC} pp.519-521 ; htmlFr 5 955 car, QA PASS)',
         '240': 'livrée W71 ({SRC} pp.521-524 ; htmlFr 13 768 car, QA PASS)',
         '241': 'livrée W71 ({SRC} pp.523-525 ; htmlFr 5 973 car, QA PASS)'}
for n, note in NOTES.items():
    did = f'pdf-mut23h2u-{n}'
    i = m.index(did)
    j = m.index('\n', i)
    ligne = m[m.rindex('\n', 0, i) + 1:j]
    parts = [p.strip() for p in ligne.split('|')]
    note = note.replace('{SRC}', SRC)
    if n == '232':
        assert parts[5] == 'prete' and 'PARTIEL' in parts[6], ligne[:130]
        parts[6] = note
        m = m.replace(ligne, '| ' + ' | '.join(parts[1:7]) + ' |')
        L.append(f'matrice {did}: note PARTIEL retirée, complétion consignée')
    else:
        assert parts[5] == 'local', ligne[:130]
        parts[5] = 'prete'
        parts[6] = note
        m = m.replace(ligne, '| ' + ' | '.join(parts[1:7]) + ' |')
        L.append(f'matrice {did}: local → prete')
open(MAT, 'w', encoding='utf-8').write(m)

wl = open(WL, encoding='utf-8').read()
assert 'W71 (2026-11-28)' not in wl
entree = ('\n- W71 (2026-11-28) : **intégration des 10 pilotes IA-4 suivants (leçons 8-17 al-Kahf, '
          'fournis par l\'utilisateur)** — tafsir-tanawi-3 à 16/29 transcrites. **232 complétée** : le pilote '
          'leçon 08 (v.22-24, pp.507-509) correspond exactement à la réserve W69 — fusion v.21 (W69) + v.22-24, '
          'note publique et réserve matrice PARTIEL retirées, h1/intro harmonisés « versets 21 à 24 », QA PASS. '
          '**233-241 posées** (al-Kahf 25-55, leçons 8-16 du livre) : htmlFr IA-4 formatés (h1/dl/intro — leçon N '
          '— /h2 Les versets /h2 Le commentaire (tafsīr) /ligne finale), versets cités par blocs du Muḥarrar '
          'conservés dans l\'ordre du texte (12 : v.35 ; 13 : v.40-43 ; 14 : v.45 ; 16 : rien d\'intercalé ; '
          '17 : rien) ; QA PASS ×10 (0 arabe). Versets 18:22-55 vérifiés au cache (22, 25, 26, 29, 31, 35, 38, '
          '40, 44, 45, 46, 49, 50, 51, 55). Découpes IA-4 assumées et déclarées : leçons 12-17 recouvrent des '
          'blocs joints du Muḥarrar (35-39, 40-44, 45-48, 51-54, 55-57) — bornes exactes pp. 509-525 consignées '
          'par leçon aux notes matrice. Limites IA-4 consignées (sections 4 des pilotes) : shawāhid poétiques '
          'rendus au plus près mais approximatifs (Ruʾba, al-Rabīʿ b. Ḍabʿ, Durayd, Abū Kabīr al-Hudhalī, '
          'al-Nābigha) ; identités de lecteurs/transmetteurs à confirmer (al-Zahrāwī, Abū ʿAlī, Abū Ḥātim, '
          'Salām, al-Fayyāḍ b. Ghazwān, Ṭalḥa b. Sulaymān, al-Musayyabī, Hārūn, Shayba, Shibl, Abū Ḥaywa, '
          'Ibn Waththāb…) ; « aṣbiri bihi » (leçon 09) coquille probable pour بصر به/بصِّر به — translittération '
          'laissée telle quelle ; « بنصب الباء » (leçon 10) inintelligible, non traduit ; « من الجن » (leçon 16, '
          'p.522) probablement fautif pour « من الجنة » ; gloses du maṣrif « المعدل والمرغ » incertaines '
          '(leçon 17) ; onomastique démoniaque de Mujāhid graphie incertaine ; « بخلاف » d\'Abū ʿAmr non '
          'explicité. Registre : hand 72. Reste du livre : leçons 17-29 (al-Kahf 56-101, docIds 242-254) '
          'en attente de pilotes IA-4. Suivant : tafsir-3es/591 (leçon 1, al-Shūrā 1-4 probable, pp.13-16 '
          'à OCRer), puis audit doublons الشورى + 621-622 (rédactions) selon le pilote tahrim.')
open(WL, 'a', encoding='utf-8').write(entree + '\n')
L.append('worklog: W71 consigné')

g = lambda *a: subprocess.run(['git', '-C', CLONE, *a], capture_output=True, text=True)
g('add', 'content/books/tafsir-tanawi-3.json', 'scripts-ia3/savant-registry-ia3.json',
  'scripts-translate/MATRICE-SOURCES.md', 'worklog-ia3.md')
c = g('commit', '-m', 'ia-3: tafsir-tanawi-3 leçons 233-241 (al-Kahf 25-55, leçons 8-16) + 232 complétée '
      '(v.22-24) — pilotes IA-4 intégrés, htmlFr formatés, QA PASS x10 (versets vérifiés quran-cache 18:22-55) ; '
      'matrice 233-241 local→prete + note 232 (leçon complète) ; registre IA-3 hand 72 ; worklog W71 ; '
      'poussé avec token fourni')
L.append('commit: ' + (c.stdout.strip().splitlines()[0] if c.stdout.strip() else str(c.stderr[:100])))
open('/home/z/my-project/work/w71-pose.log', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L))
