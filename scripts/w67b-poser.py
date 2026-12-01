#!/usr/bin/env python3
"""W67b : pose de tafsir-3es pdf-mut23h36-587 (al-Shūrā 14-17, 5e leçon) — htmlFr seule (zone R777)
+ matrice ligne 587 → prete + registre IA-3 + worklog W67b. Poussé avec le token fourni par le propriétaire."""
import json

CLONE = '/home/z/my-project/push-work/minhaj'
JSONP = f'{CLONE}/content/books/tafsir-3es.json'
HTML = '/home/z/my-project/work/w67b-l587.htmlfr.html'
DID = 'pdf-mut23h36-587'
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
    L.append('matrice: 587 déjà prete')
else:
    assert '| local |' in ligne, ligne[:120]
    ligne2 = ligne.replace('| local |', '| prete |', 1).replace(
        'tafsir-3-iadadi_text.pdf | 586-598 jamais',
        'tafsir-3-iadadi_text.pdf | livrée W67b (htmlFr 9 813 car, QA PASS) ; 586-598 jamais')
    assert ligne2 != ligne
    m = m.replace(ligne, ligne2)
    open(MAT, 'w', encoding='utf-8').write(m)
    L.append('matrice: 587 local → prete')

WL = f'{CLONE}/worklog-ia3.md'
wl = open(WL, encoding='utf-8').read()
assert 'W67b (2026-11-28)' not in wl, 'W67b déjà consigné'
entree = ('\n- W67b (2026-11-28) : tafsir-3es/pdf-mut23h36-587 (al-Shūrā 14-17, cinquième leçon du livre — '
          'fascicule pdfUrl سورة_الشورى_الآيات_14-17.pdf ; docId 587 = leçon 5 malgré l’ordre des docIds, voir '
          'W67a). Zone R777 fr-seule, pdfOnly conservé. Source : tafsir-3-iadadi_text.pdf pp.32-36 (OCR 600 dpi '
          'bandes déjà fait au W65, caches work/t3-p32..36.txt réutilisés). Restitution : objectifs ×3 (méthode du '
          'Coran pour invalider la vérité des disputants ; proximité de l’Heure et position des croyants ; conviction '
          'de l’avènement de l’Heure) ; tamhīd + question ×3 membres ; citation des versets 14-17 ; glosses ×2 '
          '(yaḥājjūna = disputent et se querellent ; dāḥiḍah = vide et fugace) ; استخلاص ×2 ; tafsīr أولا « إبطال حجة '
          'المجادلين في دين الله » (v.16 : يجادلون المؤمنين في دين الإسلام — كفار قريش ou les Juifs ; الضمير renvoie à '
          'Dieu, la religion ou Muḥammad ﷺ ; داهضة = زاهقة باطلة ; غضب وعذاب + citation Ibn ʿAbbās et Mujāhid [تفسير '
          'ابن كثير: 7/196]) ; ثانيا « تأكيد صدق القرآن وتحذير المكذبين من عذاب النار » (v.17 : الكتاب = جنس الكتاب، '
          'بالحق = بالواجب أو متضمنا الحق ; الميزان = العدل (ابن عباس) ou الميزان المعروف ; lien Livre/balance-Heure = '
          'l’Heure est le jour du décompte ; لعل الساعة قريب = بالتذكير ; v.18 : يستعجلها استهزاء وتعجيز ; المؤمنون '
          'مشفقون مخافة تفريطهم ; v.19 : النسفي 3/250-251 — لطيف = إيصال المنافع وصرف البلاء من وجه يلطف إدراكه + بر '
          'بعباده + 4 قوال ; الرزق = الزائد على المضمون، ما تقوم به الحياة ; القوي العزيز = الباهر القدرة المنيع) ; '
          'استفاد ×5 ; تقويم ×3 ; istithmār = 3 citations (الشورى 18 ; Saba 29 — identifié par le cache '
          '« وَيَقُولُونَ مَتَىٰ هَٰذَا الْوَعْدُ » ; al-Ḥajj 47 — mapping OCR vérifié sur le texte canonique du cache) + '
          '2 questions ; إعداد قبلي → v.18-20 (annoncé en p.36 pour la leçon 6, déjà livrée en 586). Versets '
          '42:14-17 (+18) vérifiés contre scripts-translate/quran-cache.json ; Saba 29 et al-Ḥajj 47 vérifiés '
          'canoniques via le cache (script scripts/w67b-grep.py). Réserves : citation p.32 possible jusqu’au v.19 '
          '(intitulé 14-17 retenu, le v.18-19 déjà cités in extenso dans 586) ; 3e glose p.33 illisible omise ; ligne '
          'tafsīr أولا garblée omise ; citation du madarik dans la glose de الرزق non restituée (la glose rendue sans '
          'elle) ; 3e citation du استثمار (intitulé garblé [س:15]) non restituée → omise ; tête de la question du '
          'tamhīd partiellement restituée ; expressions de l’إعداد قبلي p.36 illisibles → item omis. Registre : '
          'hand 49. Suivant : tafsir-3es/588 = leçon 4 (al-Shūrā 11-13, pp.26-31 déjà OCRées).')
open(WL, 'a', encoding='utf-8').write(entree + '\n')
L.append('worklog: W67b consigné')

import subprocess
g = lambda *a: subprocess.run(['git', '-C', CLONE, *a], capture_output=True, text=True)
g('add', 'content/books/tafsir-3es.json', 'scripts-ia3/savant-registry-ia3.json',
  'scripts-translate/MATRICE-SOURCES.md', 'worklog-ia3.md')
c = g('commit', '-m', 'ia-3: leçon tafsir-3es pdf-mut23h36-587 (al-Shūrā 14-17, cinquième leçon) — htmlFr 9 813 car '
      'QA PASS (0 arabe hors spans rtl ; versets vérifiés quran-cache 42:14-17 ; Saba 29 et al-Ḥajj 47 canoniques) ; '
      'matrice 587 local→prete ; registre IA-3 hand 49 ; worklog W67b ; poussé avec token fourni')
L.append('commit: ' + (c.stdout.strip().splitlines()[0] if c.stdout.strip() else '(déjà fait)'))
L.append('HEAD: ' + g('log', '--oneline', '-1').stdout.strip()[:100])
open('/home/z/my-project/work/w67b-pose.log', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L))
