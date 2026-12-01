#!/usr/bin/env python3
"""W70 : pose de tafsir-3es pdf-mut23h36-590 (al-Shūrā 5-7, 2e leçon) — htmlFr seule (zone R777)
+ matrice ligne 590 → prete + registre IA-3 + worklog W70. Poussé ensuite avec le token fourni."""
import json

CLONE = '/home/z/my-project/push-work/minhaj'
JSONP = f'{CLONE}/content/books/tafsir-3es.json'
HTML = '/home/z/my-project/work/w70-l590.htmlfr.html'
DID = 'pdf-mut23h36-590'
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
    L.append('matrice: 590 déjà prete')
else:
    assert '| local |' in ligne, ligne[:120]
    ligne2 = ligne.replace('| local |', '| prete |', 1).replace(
        'tafsir-3-iadadi_text.pdf | 586-598 jamais',
        'tafsir-3-iadadi_text.pdf | livrée W70 (htmlFr 10 466 car, QA PASS) ; 586-598 jamais')
    assert ligne2 != ligne
    m = m.replace(ligne, ligne2)
    open(MAT, 'w', encoding='utf-8').write(m)
    L.append('matrice: 590 local → prete')

WL = f'{CLONE}/worklog-ia3.md'
wl = open(WL, encoding='utf-8').read()
assert 'W70 (2026-11-28)' not in wl, 'W70 déjà consigné'
entree = ('\n- W70 (2026-11-28) : tafsir-3es/pdf-mut23h36-590 (al-Shūrā 5-7, deuxième leçon du livre — fascicule '
          'pdfUrl تفسير_سورة_الشورى_الآيات_5_إلى_7.pdf ; docId 590 = leçon 2, décalage W67a). Zone R777 fr-seule, '
          'pdfOnly conservé. Source : tafsir-3-iadadi_text.pdf pp.17-21 (OCR neuf via w65-ocr.py 17-20, réutilisée '
          'p.21 ; pp.18-20 manquants au recyclage, p.17 jamais OCRée — la tête de la leçon 2 est p.17, pas p.18 : '
          'la leçon 2 s\'étend pp.17-21). Restitution : objectifs ×3 ; tamhīd ; citation v.5-7 ; glosses ×2 '
          '(أُمَّ الْقُرَى = مكة [restituée du garble « ا ليم : مكة », lemme certain du v.7 ; السَّعِير = النار '
          'الموقدة, certain]) ; استخلاص ×2 ; tafsīr أولا الغاية من الوحي (v.7 : قرآن عربي [تفسير القرطبي: 6/16] ; '
          'لِتنذر أم القرى + مَجاز مرسل + فضل مكة hadith « ولولا أنك أخرجت منك ما خلقت » [سنن الترمذي؛ أبواب '
          'المناقب؛ باب في فضل مكة]) ; ثانيا المقصد من اختلاف الناس في الإيمان — **découverte : le tafsīr de la '
          'leçon 2 couvre réellement v.8-9** (ولو شاء الله لجعلهم أمة واحدة + السجدة 13 + يونس 99 + [التحرير '
          'والتنوير (بتصرف): 39/25 — référence douteuse, volume 39 > 24 volumes de l\'éd. standard, consignée '
          'telle quelle] ; Ibn ʿAṭiyya « قرَّى تعالى تسلية نبيه » [تفسير ابن عطية: 27/5 — avec الحسرة/الشؤم '
          'restitué du garble] ; أَمِ اتَّخَذُوا = الأم منقطعة [تفسير ابن كثير: 7/193] ; يوم الجمع = يوم القيامة, '
          'نظيره التغابن [التغابن — restitution plausible du garble « اتعاءن », v.64:9 vérifié au cache]) ; '
          'استفاد ×5 ; تقويم ×3 (2 restituées) ; istithmār = hadith des deux livres d\'ʿAbd Allāh b. ʿAmr '
          '[سنن الترمذي؛ أبواب القدر؛ باب ما جاء في أن الله كتب كتابا لأهل الجنة وأهل النار] + 2 questions — la '
          'citation coranique finale du hadith restituée en fragment (garble : «…من عباده فريقا في الجنة وفريقا '
          'في السعير», v.7 fin) ; إعداد قبلي → v.8-10 (item 2 seul restitué ; item 1 lemmes illisibles omis). '
          'Versets 42:5-8 + 64:9 + 32:13 + 10:99 vérifiés contre quran-cache.json. Réserves : glose أُمَّ القرى '
          'restituée du garble ; référence al-Taḥrīr wa-l-Tanwīr « 39/25 » douteuse consignée telle quelle ; '
          'citation Ibn ʿAṭiyya avec الحسرة/الشؤم partiellement reconstruite ; fin du hadith des deux livres '
          '(نبذ الكتابين + citation coranique) restituée en fragment ; item 1 de l\'إعداد قبلي omis (lemmes '
          'illisibles). Registre : hand 64. Suivant : tafsir-3es/591 = leçon 1 du livre (al-Shūrā 1-4 '
          'probable ; pp.13-16 à OCRer), puis 592-598, puis l\'audit doublons الشورى + 621-622 (rédactions) '
          'selon le pilote tahrim IA-4.')
open(WL, 'a', encoding='utf-8').write(entree + '\n')
L.append('worklog: W70 consigné')

import subprocess
g = lambda *a: subprocess.run(['git', '-C', CLONE, *a], capture_output=True, text=True)
g('add', 'content/books/tafsir-3es.json', 'scripts-ia3/savant-registry-ia3.json',
  'scripts-translate/MATRICE-SOURCES.md', 'worklog-ia3.md')
c = g('commit', '-m', 'ia-3: leçon tafsir-3es pdf-mut23h36-590 (al-Shūrā 5-7, deuxième leçon) — htmlFr 10 466 car '
      'QA PASS (0 arabe hors spans rtl ; versets vérifiés quran-cache 42:5-8 ; tafsīr couvre 5-9) ; matrice 590 '
      'local→prete ; registre IA-3 hand 64 ; worklog W70 ; poussé avec token fourni')
L.append('commit: ' + (c.stdout.strip().splitlines()[0] if c.stdout.strip() else str(c.stderr[:100])))
L.append('HEAD: ' + g('log', '--oneline', '-1').stdout.strip()[:100])
open('/home/z/my-project/work/w70-pose.log', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L))
