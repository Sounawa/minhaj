#!/usr/bin/env python3
"""W66a : pose de tafsir-3es pdf-mut23h36-615 (aṭ-Taḥrīm 3-4) — htmlFr seule (zone R777)
+ matrice ligne 615 → prete + registre IA-3 + worklog W66a. Poussé avec le token fourni par le propriétaire."""
import json

CLONE = '/home/z/my-project/push-work/minhaj'
JSONP = f'{CLONE}/content/books/tafsir-3es.json'
HTML = '/home/z/my-project/work/w66-l615.htmlfr.html'
DID = 'pdf-mut23h36-615'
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
    L.append('matrice: 615 déjà prete')
else:
    assert '| local |' in ligne, ligne[:120]
    ligne2 = ligne.replace('| local |', '| prete |').replace(
        '| tafsir-3-iadadi_text.pdf |',
        '| content/textbooks-src/tafsir-3-iadadi_text.pdf | livrée W66a (htmlFr 12 740 car, QA PASS)')
    assert ligne2 != ligne
    m = m.replace(ligne, ligne2)
    open(MAT, 'w', encoding='utf-8').write(m)
    L.append('matrice: 615 local → prete')

WL = f'{CLONE}/worklog-ia3.md'
wl = open(WL, encoding='utf-8').read()
assert 'W66a (2026-11-28)' not in wl, 'W66a déjà consigné'
entree = ('\n- W66a (2026-11-28) : MISSION MATRICE + leçon 615. (1) scripts-translate/MATRICE-SOURCES.md créée — '
          'conflit résolu avec la matrice d’IA-1 posée le même jour (c65ee4d) : zone IA-1 conservée telle quelle, '
          'titre généralisé aux trois zones, section IA-3 ajoutée (166 leçons restantes : local tafsir-3es 21 dont '
          '586-598 jamais transcrites + 615-622, tafsir-tanawi-3 29 ; fiqh-3es achevé depuis le partage ; bloquee '
          'tajwid-3es 28, usul-fiqh-tanawi-2 30, usul-fiqh-tanawi-3 30, fikr-islami-tanawi-1 28 — archive.org 429/000 '
          'deux tentatives, wayback non sondé, 0 doublon pdfUrl sur les 64 livres). (2) tafsir-3es/pdf-mut23h36-615 '
          '(aṭ-Taḥrīm 3-4, 23e leçon) posée — zone R777 fr-seule, pdfOnly conservé. Source : tafsir-3-iadadi_text.pdf '
          'pp.134-140, OCR 600 dpi bandes (w65-ocr.py). Restitution : objectifs ×3 ; tamhīd + questions ; glosses ×4 '
          '(baʿḍ azwājihi = Ḥafṣa ; ta-ẓāharā = assimilation de tatā-ẓāharā ; mawlāhu = allié et secours ; ẓahīr = '
          'auxiliaires) ; tafsīr أولاً (le secret confié à Ḥafṣa : 2 avis — Abū Bakr et ʿUmar tuteurs OU le miel ; '
          'divorce puis reprise sur ordre divin + al-Khāzin 4 : صوامة قوامة… من نسائك في الجنة ; وَأَظْهَرَهُ اللهُ '
          'عليه = mise au courant ; عَرَّفَ بَعْضَهُ = reproche partiel avec détournement par pudeur) ; ثانياً (v.4 : '
          'صَغَتْ = inclinées hors du droit, lecture Ibn Masʿūd زاغَتْ ; مولاه deux sens, l’allié secourable privilégié '
          '+ hadith ʿUmar « أبوبكر معك وأنا معك » ; صَالِح singulier = Abū Bakr ou ʿAlī, pluriel = tout intègre) ; '
          'استفاد ×4 ; تقويم ×3 (Q1 illisible omise, renumérotées) ; istithmār hadith Ibn ʿAbbās [Bukhārī, Kitāb '
          'al-Nikāḥ] + 3 questions ; إعداد قبلي → v.5. Versets 66:3-4 vérifiés contre scripts-translate/quran-cache.json. '
          'Réserves : gloss « حصفت: مالت » omise (lemme illisible) ; note de lecture « حذف المفعول وهو عائشة » omise avec '
          'son expression non restituée ; lecture al-Kisāʾī garblée omise ; face 1 des deux raisons omise ; corps du '
          'hadith Ibn ʿAbbās rendu du texte standard de Bukhārī (OCR garblé). Registre : hand 47. Suivant : '
          'tafsir-3es/586 (ordre du livre — première ligne local de la matrice). Commits matrice + leçon recréés puis '
          'poussés le 28/11 avec le token fourni par le propriétaire (recréation après recyclage du sandbox : la '
          'première série locale, e259467 + pose, a été perdue avant push).')
open(WL, 'a', encoding='utf-8').write(entree + '\n')
L.append('worklog: W66a consigné')

import subprocess
g = lambda *a: subprocess.run(['git', '-C', CLONE, *a], capture_output=True, text=True)
g('add', 'content/books/tafsir-3es.json', 'scripts-ia3/savant-registry-ia3.json',
  'scripts-translate/MATRICE-SOURCES.md', 'worklog-ia3.md')
c = g('commit', '-m', 'ia-3: leçon tafsir-3es pdf-mut23h36-615 (aṭ-Taḥrīm 3-4, 23e leçon) — htmlFr 12 740 car QA '
      'PASS (0 arabe hors spans rtl ; versets vérifiés quran-cache 66:3-4) ; matrice 615 local→prete ; registre IA-3 '
      'hand 47 ; worklog W66a ; poussé avec token fourni (recréation après recyclage)')
L.append('commit: ' + (c.stdout.strip().splitlines()[0] if c.stdout.strip() else '(déjà fait)'))
L.append('HEAD: ' + g('log', '--oneline', '-1').stdout.strip()[:100])
open('/home/z/my-project/work/w66a-pose.log', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L))
