#!/usr/bin/env python3
"""W72 : pose de tafsir-tanawi-3 242-251 (al-Kahf 56-105, leçons 17-26) + matrice + registre
+ worklog W72. 1 commit (poussé ensuite)."""
import json, subprocess

CLONE = '/home/z/my-project/push-work/minhaj'
MAT = f'{CLONE}/scripts-translate/MATRICE-SOURCES.md'
REG = f'{CLONE}/scripts-ia3/savant-registry-ia3.json'
WL = f'{CLONE}/worklog-ia3.md'
L = []
SRC = 'pilote IA-4 : al-Muḥarrar al-Wajīz éd. DKI 1422 H t.3 (Shamela=Turath 23632)'

d = json.load(open(f'{CLONE}/content/books/tafsir-tanawi-3.json', encoding='utf-8'))
for n in ['242', '243', '244', '245', '246', '247', '248', '249', '250', '251']:
    did = f'pdf-mut23h2u-{n}'
    x = [l for l in d['lessons'] if l['docId'] == did][0]
    assert not x.get('htmlFr') and x.get('pdfOnly'), did
    x['htmlFr'] = open(f'/home/z/my-project/work/w72-tanawi3-{n}.htmlfr.html', encoding='utf-8').read()
    L.append(f'{did}: htmlFr posé ({len(x["htmlFr"])} car)')
json.dump(d, open(f'{CLONE}/content/books/tafsir-tanawi-3.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

r = json.load(open(REG, encoding='utf-8'))
for n in ['242', '243', '244', '245', '246', '247', '248', '249', '250', '251']:
    tag = f'tafsir-tanawi-3/pdf-mut23h2u-{n}'
    if tag not in r['hand']:
        r['hand'].append(tag)
json.dump(r, open(REG, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
L.append(f'registre IA-3: hand {len(r["hand"])}')

m = open(MAT, encoding='utf-8').read()
NOTES = {'242': 'livrée W72 ({SRC} pp.524-526 ; htmlFr 6 299 car, QA PASS)',
         '243': 'livrée W72 ({SRC} pp.526-529 ; htmlFr 13 111 car, QA PASS)',
         '244': 'livrée W72 ({SRC} pp.528-531 ; htmlFr 7 382 car, QA PASS)',
         '245': 'livrée W72 ({SRC} pp.530-534 ; htmlFr 15 437 car, QA PASS)',
         '246': 'livrée W72 ({SRC} pp.532-536 ; htmlFr 10 589 car, QA PASS)',
         '247': 'livrée W72 ({SRC} pp.536-538 ; htmlFr 10 627 car, QA PASS)',
         '248': 'livrée W72 ({SRC} pp.537-541 ; htmlFr 11 390 car, QA PASS)',
         '249': 'livrée W72 ({SRC} pp.541-544 ; htmlFr 13 321 car, QA PASS)',
         '250': 'livrée W72 ({SRC} pp.543-545 ; htmlFr 5 661 car, QA PASS)',
         '251': 'livrée W72 ({SRC} pp.544-546 ; htmlFr 5 497 car, QA PASS — v.106 hors fascicule, signalé)'}
for n, note in NOTES.items():
    did = f'pdf-mut23h2u-{n}'
    i = m.index(did)
    j = m.index('\n', i)
    ligne = m[m.rindex('\n', 0, i) + 1:j]
    parts = [p.strip() for p in ligne.split('|')]
    assert parts[5] == 'local', ligne[:130]
    parts[5] = 'prete'
    parts[6] = note.replace('{SRC}', SRC)
    m = m.replace(ligne, '| ' + ' | '.join(parts[1:7]) + ' |')
    L.append(f'matrice {did}: local → prete')
open(MAT, 'w', encoding='utf-8').write(m)

wl = open(WL, encoding='utf-8').read()
assert 'W72 (2026-11-28)' not in wl
entree = ('\n- W72 (2026-11-28) : **intégration des 10 pilotes IA-4 suivants (leçons 18-27 al-Kahf, '
          'fournis par l\'utilisateur)** — tafsir-tanawi-3 à **26/29 transcrites**. **242-251 posées** '
          '(al-Kahf 56-105, leçons 17-26 du livre) : htmlFr IA-4 formatés (h1/dl/intro — leçon N — /h2 Les '
          'versets /h2 Le commentaire (tafsīr) /ligne finale), blocs de versets intercalés conservés dans '
          'l\'ordre du Muḥarrar (242 : rien intercalé ; 243 : rien ; 244 : rien ; 245 : rien ; 246 : v.79 et '
          'v.80-81 ; 247 : v.83-84 ; 248 : v.87-91 ; 249 : v.96-97 ; 250 : v.101 ; 251 : rien) ; QA PASS ×10 '
          '(0 arabe) ; versets 18:56-105 vérifiés au cache (56, 58, 60, 65, 74, 78, 82, 83, 85, 92, 96, 98, '
          '101, 102, 105). Découpes IA-4 assumées et déclarées : blocs joints du Muḥarrar (55-57, 58-60, '
          '61-65, 66-73, 74-78, 80-82, 83-86, 96-100, 101-106) — bornes pp. 524-546 consignées aux notes '
          'matrice par leçon. **Le v.106 est hors fascicule** (l\'index s\'arrête au v.105) : signalé dans la '
          'note matrice 251, à réutiliser éventuellement ailleurs. Troncatures d\'affichage Shamela signalées '
          'et contournées (pp. 525, 539, 543, 544 : texte établi sur Turath, recroisé aux raccords). Limites '
          'IA-4 au worklog : shawāhid poétiques approximatifs (al-Aʿshā, al-Farazdaq, Laylā al-Akhyaliyya, '
          'ʿAntara, Abū Dhū\'ayb, Tūbbaʿ, wāfirs et kāmils anonymes) ; identités à confirmer (Nūf al-Bikālī, '
          'Abū l-Faḍl al-Jawharī, Abū Shujāʿ, ʿUmar mawlā Ghafra, Abū al-Sammāl, Kaʿb al-Aḥbār…) ; leçons '
          'transmises difficiles rendues prudemment (« فحملا بغير قول إلى مقصد أمه », « غرفة », tripartition '
          'de Mujāhid نسيانا/شرطا/عمدا, « ولوكلوه », « فإنه تهدا؟؟؟ » supposé اهتدى, éloge déplacé après « '
          'الخضر مات » retranscrit tel quel, chaîne « بخلاف » non résolue) ; récits apocryphes rapportés avec '
          'le jugement d\'Ibn ʿAṭiyya (poisson de la Source de la Vie, ḥadīth du mirage « لا صحة له », 70 '
          'prophètes). Registre : hand 83. **Reste du livre : leçons 27-29 = 3 entrées NON coraniques** '
          '(252 أنشطة التثبيت والدعم, 253 فهرس الأعلام, 254 فهرس المصادر والمراجع) — ne proviennent pas du '
          'Muḥarrar mais du fascicule (PDF habous hors service) : en attente de texte (archive.org ou copie '
          'locale), docIds 252-254 restés pdfOnly. Suivant : tafsir-3es/591 (leçon 1, pp.13-16 à OCRer), '
          'audit doublons الشورى + 621-622 (rédactions) selon le pilote tahrim.')
open(WL, 'a', encoding='utf-8').write(entree + '\n')
L.append('worklog: W72 consigné')

g = lambda *a: subprocess.run(['git', '-C', CLONE, *a], capture_output=True, text=True)
g('add', 'content/books/tafsir-tanawi-3.json', 'scripts-ia3/savant-registry-ia3.json',
  'scripts-translate/MATRICE-SOURCES.md', 'worklog-ia3.md')
c = g('commit', '-m', 'ia-3: tafsir-tanawi-3 leçons 242-251 (al-Kahf 56-105, leçons 17-26) — pilotes IA-4 '
      'intégrés, htmlFr formatés, QA PASS x10 (versets vérifiés quran-cache 18:56-105 ; v.106 hors fascicule '
      'signalé) ; matrice 242-251 local→prete ; registre IA-3 hand 83 ; worklog W72 ; poussé avec token fourni')
L.append('commit: ' + (c.stdout.strip().splitlines()[0] if c.stdout.strip() else str(c.stderr[:100])))
open('/home/z/my-project/work/w72-pose.log', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L))
