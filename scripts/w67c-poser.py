#!/usr/bin/env python3
"""W67c : pose de tafsir-3es pdf-mut23h36-588 (al-Shūrā 11-13, 4e leçon) — htmlFr seule (zone R777)
+ matrice ligne 588 → prete + registre IA-3 + worklog W67c. Poussé avec le token fourni par le propriétaire."""
import json

CLONE = '/home/z/my-project/push-work/minhaj'
JSONP = f'{CLONE}/content/books/tafsir-3es.json'
HTML = '/home/z/my-project/work/w67c-l588.htmlfr.html'
DID = 'pdf-mut23h36-588'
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
    L.append('matrice: 588 déjà prete')
else:
    assert '| local |' in ligne, ligne[:120]
    ligne2 = ligne.replace('| local |', '| prete |', 1).replace(
        'tafsir-3-iadadi_text.pdf | 586-598 jamais',
        'tafsir-3-iadadi_text.pdf | livrée W67c (htmlFr 10 995 car, QA PASS) ; 586-598 jamais')
    assert ligne2 != ligne
    m = m.replace(ligne, ligne2)
    open(MAT, 'w', encoding='utf-8').write(m)
    L.append('matrice: 588 local → prete')

WL = f'{CLONE}/worklog-ia3.md'
wl = open(WL, encoding='utf-8').read()
assert 'W67c (2026-11-28)' not in wl, 'W67c déjà consigné'
entree = ('\n- W67c (2026-11-28) : tafsir-3es/pdf-mut23h36-588 (al-Shūrā 11-13, quatrième leçon du livre — '
          'fascicule pdfUrl تفسير_سورة_الشورى_الآيات_11_-_13.pdf ; docId 588 = leçon 4, voir W67a). Zone R777 '
          'fr-seule, pdfOnly conservé. Source : tafsir-3-iadadi_text.pdf pp.27-31 (caches work/t3-p26..31.txt '
          'réutilisés ; p.26 = إعداد قبلي de la leçon 3, réservé pour 589). Restitution : objectifs ×3 (relation des '
          'lois révélées entre elles ; causes de la divergence des gens ; droiture dans l’obéissance) ; tamhīd + '
          'question ×2 membres ; citation des versets 11-13 ; glosses ×2 (كبر على المشركين = صعب وشق عليهم ; '
          'يَجْتَبِي = يصطفي ويختار) ; استخلاص ×2 ; tafsīr أولا « وحدة الشرائع في أصولها » (v.13 : accord de la religion '
          'de Muḥammad ﷺ avec tous les prophètes dans les principes des croyances ; أقيموا الدين = إقامة الإسلام ; '
          'hadith « الأنبياء إخوة لَعَلَّات، أمهاتهم شتى ودينهم واحد » [البخاري : كتاب أحاديث الأنبياء] ; analyse '
          'grammaticale de « أن أقيموا » (نصب/خفض/رفع/مفسرة) ; كبُر على المشركين = صعب الإسلام عليهم ; يجتبي = '
          '[تفسير النسفي: 3/248 (بتصرف)]) ; ثانيا « الدعوة إلى الاستقامة على الدين وعدم التفرق فيه » (v.14 : '
          'التفرق بعد العلم، حسدًا وطلبًا للرياسة [النسفي: 3/248-249 (بتصرف)] ; كَلِمَة سَبَقَتْ = القضاء السابق ; '
          'أورثوا الكتاب = معاصرو ﷺ من اليهود والنصارى ou les Arabes ; v.15 : فاللام بمعنى إلى/أجل, وَاسْتَقِمْ '
          'معطوف أو مستأنف ; وَقُلْ آمَنتُ = إيمان بجميع الكتب [تفسير ابن كثير: 7/195-196] ; أُمِرتُ لأَعْدِلَ = العدل '
          'في الأحكام ou dans l’appel ; لَنا أَعْمالُنا = لا جدال ولا مناظرة ; الله يجمع بيننا يوم القيامة) ; استفاد '
          '×2 (unité des principes des lois depuis Ādam ; obligation de croire en tous les livres) ; تقويم ×3 ; '
          'istithmār = citation d’Ibn ʿAjība [البحر المديد في تفسير القرآن المجيد: 5/205] + 2 questions ; إعداد قبلي '
          '→ v.14-17 (annoncé p.31 : 2 items, expressions restituées داهضة/مشفقون منها/يُمارون — restitution '
          'plausible notée). Versets 42:11-13 (+14-15) vérifiés contre scripts-translate/quran-cache.json. '
          'Découverte : le tafsīr de la leçon 4 couvre réellement v.11-15 (ثانيا sur v.14-15) et la citation p.27 '
          's’étend dans l’OCR jusqu’au v.14-15 ; intitulé retenu « 11-13 » d’après le fascicule et l’intitulé de '
          'citation p.28 [سورة الشورى: 13-11] (titre p.27 OCR « ١١-١٥ » — possible ٥↔٣ dans les deux sens) ; le '
          'débordement du tafsīr sur les versets voisins est le pattern du livre (cf. leçon 5 : titre 14-17, tafsīr '
          '16-19 ; leçon 6 : titre 18-20, tafsīr 20+21+44-45). Réserves : 2 glosses p.28 omises (lemmes garblés) ; '
          'puce استفاد n°2 illisible omise ; clause « والكتاب على هذا القرآن » rendue avec réserve ; intitulé du '
          'chapitre Bukhārī non restitué (rendu générique) ; citation « وَأُمِرْتُ لأَعْدِلَ بَيْنَكُمُ » restituée du '
          'garble p.30 (v.15 canonique). Registre : hand 50. Suivant : tafsir-3es/589 = leçon 3 (al-Shūrā 8-10, '
          'pp.22-25 ; caches t3-p22..25.txt à vérifier), puis 590 = leçon 2 (v.5-7).')
open(WL, 'a', encoding='utf-8').write(entree + '\n')
L.append('worklog: W67c consigné')

import subprocess
g = lambda *a: subprocess.run(['git', '-C', CLONE, *a], capture_output=True, text=True)
g('add', 'content/books/tafsir-3es.json', 'scripts-ia3/savant-registry-ia3.json',
  'scripts-translate/MATRICE-SOURCES.md', 'worklog-ia3.md')
c = g('commit', '-m', 'ia-3: leçon tafsir-3es pdf-mut23h36-588 (al-Shūrā 11-13, quatrième leçon) — htmlFr 10 995 car '
      'QA PASS (0 arabe hors spans rtl ; versets vérifiés quran-cache 42:11-13 ; tafsīr couvre 11-15) ; matrice 588 '
      'local→prete ; registre IA-3 hand 50 ; worklog W67c ; poussé avec token fourni')
L.append('commit: ' + (c.stdout.strip().splitlines()[0] if c.stdout.strip() else '(déjà fait)'))
L.append('HEAD: ' + g('log', '--oneline', '-1').stdout.strip()[:100])
open('/home/z/my-project/work/w67c-pose.log', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L))
