#!/usr/bin/env python3
"""W67a : pose de tafsir-3es pdf-mut23h36-586 (al-Shūrā 18-20, 6e leçon) — htmlFr seule (zone R777)
+ matrice ligne 586 → prete + registre IA-3 + worklog W67a. Poussé avec le token fourni par le propriétaire."""
import json

CLONE = '/home/z/my-project/push-work/minhaj'
JSONP = f'{CLONE}/content/books/tafsir-3es.json'
HTML = '/home/z/my-project/work/w67-l586.htmlfr.html'
DID = 'pdf-mut23h36-586'
L = []

fr = open(HTML, encoding='utf-8').read()
L.append(f'htmlFr: {len(fr)} car')

d = json.load(open(JSONP, encoding='utf-8'))
x = [l for l in d['lessons'] if l['docId'] == DID][0]
assert x.get('pdfOnly'), f'{DID} pas pdfOnly ?'
if not x.get('htmlFr'):
    x['htmlFr'] = fr
    json.dump(d, open(JSONP, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    L.append(f'{DID}: htmlFr posé — pdfOnly conservé, html absent (zone R777)')
else:
    L.append(f'{DID}: htmlFr déjà posé ({len(x["htmlFr"])} car)')

REG = f'{CLONE}/scripts-ia3/savant-registry-ia3.json'
r = json.load(open(REG, encoding='utf-8'))
tag = f'tafsir-3es/{DID}'
if tag not in r['hand']:
    r['hand'].append(tag)
    json.dump(r, open(REG, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    L.append(f'registre IA-3: {tag} ajouté (hand {len(r["hand"])})')
else:
    L.append(f'registre IA-3: {tag} déjà présent')

MAT = f'{CLONE}/scripts-translate/MATRICE-SOURCES.md'
m = open(MAT, encoding='utf-8').read()
assert m.count(DID) == 1, f'ligne matrice {DID}: {m.count(DID)} occurrences'
i = m.index(DID)
j = m.index('\n', i)
ligne = m[m.rindex('\n', 0, i) + 1:j]
if '| prete |' in ligne:
    L.append('matrice: 586 déjà prete')
else:
    assert '| local |' in ligne, ligne[:120]
    ligne2 = ligne.replace('| local |', '| prete |', 1).replace(
        'tafsir-3-iadadi_text.pdf | 586-598 jamais',
        'tafsir-3-iadadi_text.pdf | livrée W67a (htmlFr 7 857 car, QA PASS) ; 586-598 jamais')
    assert ligne2 != ligne
    m = m.replace(ligne, ligne2)
    open(MAT, 'w', encoding='utf-8').write(m)
    L.append('matrice: 586 local → prete')

WL = f'{CLONE}/worklog-ia3.md'
wl = open(WL, encoding='utf-8').read()
assert 'W67a (2026-11-28)' not in wl, 'W67a déjà consigné'
entree = ('\n- W67a (2026-11-28) : tafsir-3es/pdf-mut23h36-586 (al-Shūrā 18-20, sixième leçon du livre — le fascicule '
          'pdfUrl سورة_الشورى_الآيات_18-20.pdf est aligné sur le titre ; ATTENTION : les docIds 586-590 sont DÉCALÉS '
          'par rapport à l’ordre des leçons du livre : 590=leçon 2 (v.5-7), 589=leçon 3 (v.8-10), 588=leçon 4 (v.11-13), '
          '587=leçon 5 (v.14-17), 586=leçon 6 (v.18-20) ; la règle « ordre des docIds » du PARTAGE ne correspond pas à '
          'l’ordre pédagogique en tête de livre). Zone R777 fr-seule, pdfOnly conservé. Source : '
          'tafsir-3-iadadi_text.pdf pp.37-40 (leçon 7 démarre p.41), OCR 600 dpi bandes (w65-ocr.py) + OCR fin glosses '
          '(w67-fin.py). Repérage des pages : leçons 3-4 pp.22-31, leçon 5 pp.32-36 (إعداد قبلي → v.18-20 en p.36), '
          'leçon 6 pp.37-40. Restitution : objectifs ×3 (fondement de la rétribution ; sagesse du report du décret au '
          'jour de la Résurrection ; gratitude pour la douceur divine) ; tamhīd + question ; glosses ×2 (ḥartha '
          'l-ākhirah = œuvre pour l’au-delà ; musfiqīna = craignent) ; استخلاص ×2 ; tafsīr أولا « الجزاء من جنس العمل » '
          '(v.20 : حَرْث = œuvre, emprunt à la moisson de la terre ; مضاعفة de la rétribution + [فاطر: 30] « وَتَزِيدُهُم '
          'مِن فَضْلِهِ » ; hadith Ubayy b. Kaʿb « بشّر هذه الأمة بالسناء والرفعة والنصر والتمكين... » [مسند الإمام '
          'أحمد]) ; ثانيا « الحكمة من تأجيل الفصل » (v.21 : « أَمْ » interrogative d’incrimination ; شركاء = idoles ou '
          'démons ; البحيرة والسائبة والوصيلة ; وَلَوْلَا كَلِمَةُ الْفَصْلِ = décret antérieur + v.44 [tafsīr d’al-Bayḍāwī '
          '5/80]) ; استفاد ×3 ; تقويم ×3 ; istithmār hadith Anas « مَن كانت الآخرة همّه... » [Tirmidhī, صفة القيامة '
          'والرقائق والورع] + 2 questions ; إعداد قبلي → v.21-24. Versets 42:18-20 (+21, +44) vérifiés contre '
          'scripts-translate/quran-cache.json (Hafṣ). Réserves : glosses « المصطلحات » de p.38 illisibles — 2 lemmes '
          'omis dont celui glosé « أطيب بقاع الجنات » ; tête de la question du tamhīd garblée (question restituée sur sa '
          'queue lisible) ; citation al-Bayḍāwī tronquée (queue non restituée) ; référence hadith « [مسند الإمام...] '
          'restaurée en أحمد (token OCR coupé) ; expressions de l’إعداد قبلي p.40 illisibles → item omis (1 question '
          'conservée). Registre : hand 48. Suivant : tafsir-3es/587 = leçon 5 (al-Shūrā 14-17, pp.32-36 déjà OCRées '
          'pp.33-36).')
open(WL, 'a', encoding='utf-8').write(entree + '\n')
L.append('worklog: W67a consigné')

import subprocess
g = lambda *a: subprocess.run(['git', '-C', CLONE, *a], capture_output=True, text=True)
g('add', 'content/books/tafsir-3es.json', 'scripts-ia3/savant-registry-ia3.json',
  'scripts-translate/MATRICE-SOURCES.md', 'worklog-ia3.md')
c = g('commit', '-m', 'ia-3: leçon tafsir-3es pdf-mut23h36-586 (al-Shūrā 18-20, sixième leçon) — htmlFr 7 857 car QA '
      'PASS (0 arabe hors spans rtl ; versets vérifiés quran-cache 42:18-20) ; matrice 586 local→prete ; registre IA-3 '
      'hand 48 ; worklog W67a (découverte : docIds 586-590 décalés vs ordre du livre) ; poussé avec token fourni')
L.append('commit: ' + (c.stdout.strip().splitlines()[0] if c.stdout.strip() else '(déjà fait)'))
L.append('HEAD: ' + g('log', '--oneline', '-1').stdout.strip()[:100])
open('/home/z/my-project/work/w67a-pose.log', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L))
