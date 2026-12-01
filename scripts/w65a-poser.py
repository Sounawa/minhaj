#!/usr/bin/env python3
"""W65a : pose de tafsir-3es pdf-mut23h36-603 (al-Shūrā 37-40) — htmlFr seule (zone R777)."""
import json, re, subprocess, sys, os

CLONE = '/home/z/my-project/push-work/minhaj'
JSONP = f'{CLONE}/content/books/tafsir-3es.json'
HTML = '/home/z/my-project/work/w65-l603.htmlfr.html'
DID = 'pdf-mut23h36-603'
LOG = '/home/z/my-project/work/w65a-pose.log'
L = []

fr = open(HTML, encoding='utf-8').read()
L.append(f'htmlFr: {len(fr)} car')

# sanity pré-pose (mêmes règles que la QA)
ARABE = re.compile(r'[\u0600-\u06FF]')
BALISE_RTL = re.compile(r'<([a-z]+)[^>]*dir="rtl"[^>]*>.*?</\1>', re.S)
hors = BALISE_RTL.sub(' ', fr)
frag = [f for f in ARABE.findall(hors) if f.strip()]
L.append(f'arabe hors balise rtl: {len(frag)} {frag[:5] if frag else ""}')
for m in ('TODO', 'XXX', '【', 'undefined', 'NaN', '|---'):
    if m in fr:
        L.append(f'!! marqueur {m}')
MD = re.compile(r'(^|\n)#{1,4}\s')
if MD.search(fr.replace(' *** ', ' ')):
    L.append('!! markdown résiduel')
assert not frag, 'arabe hors balise — corriger avant pose'

d = json.load(open(JSONP, encoding='utf-8'))
x = [l for l in d['lessons'] if l['docId'] == DID][0]
assert x.get('htmlFr') in (None, ''), f'{DID} a déjà htmlFr ({len(x["htmlFr"] or "")})'
assert x.get('pdfOnly'), f'{DID} pas pdfOnly ?'
x['htmlFr'] = fr
json.dump(d, open(JSONP, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
L.append(f'{DID}: htmlFr posé ({len(fr)} car) — pdfOnly conservé, html absent (zone R777)')

# registre IA-3 (restitution manuelle à partir de l'OCR → bucket hand)
REG = f'{CLONE}/scripts-ia3/savant-registry-ia3.json'
r = json.load(open(REG, encoding='utf-8'))
tag = f'tafsir-3es/{DID}'
if tag not in r['hand']:
    r['hand'].append(tag)
    json.dump(r, open(REG, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
L.append(f'registre IA-3: {tag} ajouté (hand)')

# worklog
WL = f'{CLONE}/worklog-ia3.md'
wl = open(WL, encoding='utf-8').read()
entree = ('\n- W65a (2026-11-27) : tafsir-3es pdf-mut23h36-603 (al-Shūrā 37-40, onzième leçon) posée — zone R777 '
          '« traduction seule » : htmlFr posé, sans html, pdfOnly conservé (pattern fr-seul 599-614). '
          'Source : tafsir-3-iadadi_text.pdf pp.63-69, OCR 600 dpi par bandes (scripts/w65-ocr.py, tessdata_best ara restauré). '
          'Restitution : objectifs ×3, tamhīd + questions guides, glosses ×3, tafsīr (al-Nasafī 3/258-259 : limites de la riposte, '
          '« سمى العقوبة باسم الذنب » ; Ibn Kathīr 7/212 : les trois catégories — muqtaṣid/sābiq/ẓālim — et le verset 42 ; '
          'le pardon supérieur à la riposte + les deux aspects de la louange de la riposte ; l\'interdiction de l\'injustice) ; '
          'Taqwīm ×3 ; istithmār Ibn ʿAǧība 5/226 (les quatre degrés du pardon, verset 43 « ʿazm al-umūr ») ; '
          'préparation préalable vers 41-43. Réserves : titre de la deuxième section du tafsīr dérivé du contenu (OCR p.67 sans titre), '
          'glosses reconstruites des fragments lisibles. Registre IA-3 : hand += tafsir-3es/pdf-mut23h36-603. '
          'Suivant : 604 (al-Shūrā 41-43, pp.69-73).')
if 'W65a (2026-11-27)' not in wl:
    open(WL, 'a', encoding='utf-8').write(entree + '\n')
    L.append('worklog: W65a consigné')
else:
    L.append('worklog: W65a déjà présent')

# git : add + pull --rebase + commit + push
g = lambda *a: subprocess.run(['git', '-C', CLONE, *a], capture_output=True, text=True)
g('add', 'content/books/tafsir-3es.json', 'scripts-ia3/savant-registry-ia3.json', 'worklog-ia3.md')
s = g('status', '--porcelain').stdout.strip()
L.append('status: ' + (s if s else '(rien)'))
g('pull', '--rebase', 'origin', 'main')
c = g('commit', '-m', 'IA-3 : W65a — tafsir-3es pdf-mut23h36-603 (al-Shūrā 37-40, onzième leçon) posée : '
      'htmlFr 12,4k car seule (zone R777 traduction seule, sans html, pdfOnly conservé) ; source tafsir-3-iadadi_text.pdf '
      'pp.63-69 OCR 600 dpi bandes (w65-ocr.py, tessdata_best restauré) ; tafsīr al-Nasafī 3/258-259 + Ibn Kathīr 7/212 '
      '(trois catégories, v.42) ; istithmār Ibn ʿAǧība 5/226 (quatre degrés du pardon, v.43) ; registre IA-3 hand + worklog W65a ; '
      'réserves consignées')
L.append('commit: ' + c.stdout.strip().splitlines()[0] if c.stdout.strip() else 'commit: (déjà fait)')
p = g('push', 'origin', 'main')
L.append('push: ' + (p.stdout.strip().splitlines()[-1] if p.stdout.strip() else p.stderr.strip().splitlines()[-1] if p.stderr.strip() else '(rien)'))
h = g('log', '--oneline', '-1').stdout.strip()
L.append('HEAD: ' + h)

open(LOG, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('écrit:', LOG)
