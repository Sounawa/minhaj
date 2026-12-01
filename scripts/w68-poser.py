#!/usr/bin/env python3
"""W68 : pose de tafsir-3es pdf-mut23h36-589 (al-Shūrā 8-10, 3e leçon) — htmlFr seule (zone R777)
+ matrice ligne 589 → prete + registre IA-3 + worklog W68. Poussé avec le token fourni par le propriétaire."""
import json

CLONE = '/home/z/my-project/push-work/minhaj'
JSONP = f'{CLONE}/content/books/tafsir-3es.json'
HTML = '/home/z/my-project/work/w68-l589.htmlfr.html'
DID = 'pdf-mut23h36-589'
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
    L.append('matrice: 589 déjà prete')
else:
    assert '| local |' in ligne, ligne[:120]
    ligne2 = ligne.replace('| local |', '| prete |', 1).replace(
        'tafsir-3-iadadi_text.pdf | 586-598 jamais',
        'tafsir-3-iadadi_text.pdf | livrée W68 (htmlFr 8 335 car, QA PASS) ; 586-598 jamais')
    assert ligne2 != ligne
    m = m.replace(ligne, ligne2)
    open(MAT, 'w', encoding='utf-8').write(m)
    L.append('matrice: 589 local → prete')

WL = f'{CLONE}/worklog-ia3.md'
wl = open(WL, encoding='utf-8').read()
assert 'W68 (2026-11-28)' not in wl, 'W68 déjà consigné'
entree = ('\n- W68 (2026-11-28) : tafsir-3es/pdf-mut23h36-589 (al-Shūrā 8-10, troisième leçon du livre — '
          'fascicule pdfUrl سورة_الشورى_الآيات_8-10.pdf ; docId 589 = leçon 3, décalage W67a). Zone R777 '
          'fr-seule, pdfOnly conservé. Source : tafsir-3-iadadi_text.pdf pp.22-26 (caches work/t3-p22..25.txt '
          'réutilisés + p.26 déjà lu en W67c). Restitution : objectifs ×3 (évidence du recours à Dieu seul en cas '
          'de divergence ; تَوَكُّل وإنابة vers Dieu seul ; سَنْ remettre toutes les choses) ; tamhīd + question '
          '(garblée p.22, reconstruction partielle : à qui recourir ? pourquoi ? quelles paroles dans la relation du '
          'musulman à son Seigneur ?) ; citation des versets 8-10 ; glosses p.23 : restituée يَذْرَؤُكُمْ = يَخْلُقُكُمْ '
          'نسلا بعد نسل (lemme du v.11 — indice d’extension) ; استخلاص ×2 ; tafsīr أولا « الحكم له وحده » (v.10 : '
          'فَحُكْمُهُ إِلَى اللَّهِ = الشأن العقلي والثواب المحقق ; ou les litiges → arbitrage auprès du Prophète ﷺ, '
          'cf. al-Nisāʾ 58 تَحْكُمُوا بِالْعَدْلِ [vérifié au cache] ; fin : ذاك الله يحيي الموتى [القرطبي: 7/16 '
          '(بتصرف)]) ; ثانيا « استحقاق الله عز وجل الولاء والثناء » — **découverte : le tafsīr de la leçon 3 couvre '
          'réellement v.11-12** (فَاطِرُ السماوات = خالقهما على غير مثال سابق ; أزواجا = الإناث أو الأصناف ; '
          'يَذْرَؤُكُمْ = يخلقكم نسلا بعد نسل/يكثركم, analysis du pronom, al-Zamakhsharī « المنبع والمعدن للبث '
          'والتكثير » ; ليس كمثله شيء : الكاف زائدة selon الجمهور vs الطبري, « مثلك لا يبخل » al-Zamakhsharī ; '
          'مَقَالِيد = مفاتيح ou خزائن ; يبسط الرزق [تفسير ابن كثير: 7/194]) — même pattern de débordement que la '
          'leçon 4 (588). استفاد ×4 ; تقويم ×3 (2 restituées) ; istithmār = v.11 ليس كمثله شيء وهو السميع البصير '
          '[الشورى: 11 — intitulé OCR « 9 », citation = v.11 confirmée] + consigne d’extraction des attributs de '
          'Dieu avec remplissage d’un tableau (garblé, omis) ; إعداد قبلي → v.11-13 (p.26 : 2 items — expressions '
          'restituées كَبُرَ عَلَى الْمُشْرِكِينَ / يَجْتَبِي / يُنِيبُ [بغيا OCR ambigu, v.14 possible, non restitué] ; '
          'استنتاج تكامل الشرائع). Versets 42:8-12 vérifiés contre scripts-translate/quran-cache.json. Réserves : '
          'question du tamhīd reconstruite partiellement (garble lourd) ; ligne tafsīr أولا garblée omise (début de '
          'la phrase du القُرْطُبِي) ; 2-3 glosses p.23 omises (« تتنفح بو سع », « لجز سيا ») ; puce استفاد n°4 et '
          'question تقويم n°2 illisibles omises ; tableau du استثمار omis (2 lignes garbage). Registre : hand 51. '
          'Suivant : tafsir-3es/590 = leçon 2 (al-Shūrā 5-7, fascicule تفسير_سورة_الشورى_الآيات_5_إلى_7.pdf ; '
          'caches t3-p18..21.txt à vérifier), puis 591-598, 616-622.')
open(WL, 'a', encoding='utf-8').write(entree + '\n')
L.append('worklog: W68 consigné')

import subprocess
g = lambda *a: subprocess.run(['git', '-C', CLONE, *a], capture_output=True, text=True)
g('add', 'content/books/tafsir-3es.json', 'scripts-ia3/savant-registry-ia3.json',
  'scripts-translate/MATRICE-SOURCES.md', 'worklog-ia3.md')
c = g('commit', '-m', 'ia-3: leçon tafsir-3es pdf-mut23h36-589 (al-Shūrā 8-10, troisième leçon) — htmlFr 8 335 car '
      'QA PASS (0 arabe hors spans rtl ; versets vérifiés quran-cache 42:8-12 ; tafsīr couvre 8-12) ; matrice 589 '
      'local→prete ; registre IA-3 hand 51 ; worklog W68 ; poussé avec token fourni')
L.append('commit: ' + (c.stdout.strip().splitlines()[0] if c.stdout.strip() else '(déjà fait)'))
L.append('HEAD: ' + g('log', '--oneline', '-1').stdout.strip()[:100])
open('/home/z/my-project/work/w68-pose.log', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L))
