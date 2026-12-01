#!/usr/bin/env python3
"""W65b : pose de tafsir-3es pdf-mut23h36-604 (al-Shūrā 41-43) — htmlFr seule (zone R777)."""
import json, re, subprocess, os

CLONE = '/home/z/my-project/push-work/minhaj'
JSONP = f'{CLONE}/content/books/tafsir-3es.json'
HTML = '/home/z/my-project/work/w65-l604.htmlfr.html'
DID = 'pdf-mut23h36-604'
LOG = '/home/z/my-project/work/w65b-pose.log'
L = []

fr = open(HTML, encoding='utf-8').read()
L.append(f'htmlFr: {len(fr)} car')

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

REG = f'{CLONE}/scripts-ia3/savant-registry-ia3.json'
r = json.load(open(REG, encoding='utf-8'))
tag = f'tafsir-3es/{DID}'
if tag not in r['hand']:
    r['hand'].append(tag)
    json.dump(r, open(REG, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
L.append(f'registre IA-3: {tag} ajouté (hand)')

WL = f'{CLONE}/worklog-ia3.md'
wl = open(WL, encoding='utf-8').read()
entree = ('\n- W65b (2026-11-28) : tafsir-3es pdf-mut23h36-604 (al-Shūrā 41-43, douzième leçon) posée — zone R777 '
          '« traduction seule » : htmlFr posé, sans html, pdfOnly conservé (pattern fr-seul). '
          'Source : tafsir-3-iadadi_text.pdf pp.70-74, OCR 600 dpi bandes (p.70 refaite après recyclage : le stub du cache '
          'était vide). Restitution : objectifs ×3 (condition et sort des injustes, conformité à la Loi), tamhīd + questions, '
          'glosses ×3 (al-maḫraǧ, khāšiʿīna, yanẓurūna min ṭarfin ḫafī — reconstruites du commentaire, entrées du الشرح p.71 '
          'partiellement illisibles), tafsīr أولاً أحوال الضالين (v.44 cité + Anʿām 27-28 + v.45 وُضِحَ الخشوع والنظر الخفي '
          'avec قولان, استبعد ابن عطية والزمخشري), ثانياً الخاسرون حقيقة (fin du v.45 « وقال الذين آمنوا إن الخاسرين… » '
          'identifiée, Ibn Kathīr 7/215 avec adaptation, « فعدموا لذتهم » = privés de leur jouissance ; at-Tabarī 21/555 '
          'sur الهداية والإضلال), Taqwīm ×3, istithmār Ibn ʿAǧība (العناية السابقة/الغواية اللاحقة ; fin de citation légèrement '
          'tronquée : fragment OCR illisible), préparation préalable 44-47 (sagesse de la subsistance v.47). '
          'Réserves : référence OCR p.71 illisible (« تقس النسة 135973 ») omise ; glosses et titres de sections dérivés du '
          'commentaire. Registre IA-3 : hand += tafsir-3es/pdf-mut23h36-604. Suivant : 605 (al-Shūrā 44-47, pp.74-78).')
if 'W65b (2026-11-28)' not in wl:
    open(WL, 'a', encoding='utf-8').write(entree + '\n')
    L.append('worklog: W65b consigné')
else:
    L.append('worklog: W65b déjà présent')

g = lambda *a: subprocess.run(['git', '-C', CLONE, *a], capture_output=True, text=True)
g('add', 'content/books/tafsir-3es.json', 'scripts-ia3/savant-registry-ia3.json', 'worklog-ia3.md')
s = g('status', '--porcelain').stdout.strip()
L.append('status: ' + (s if s else '(rien)'))
g('pull', '--rebase', 'origin', 'main')
c = g('commit', '-m', 'IA-3 : W65b — tafsir-3es pdf-mut23h36-604 (al-Shūrā 41-43, douzième leçon) posée : '
      'htmlFr seule (zone R777 traduction seule, sans html, pdfOnly conservé) ; source tafsir-3-iadadi_text.pdf pp.70-74 '
      'OCR 600 dpi bandes ; tafsīr أولاً أحوال الضالين (v.44 + Anʿām 27-28 + v.45 قولان) et ثانياً الخاسرون حقيقة '
      '(fin v.45 identifiée, Ibn Kathīr 7/215 ; at-Tabarī 21/555) ; istithmār Ibn ʿAǧība ; registre IA-3 hand + worklog W65b ; '
      'réserves consignées')
L.append('commit: ' + (c.stdout.strip().splitlines()[0] if c.stdout.strip() else '(déjà fait)'))
p = g('push', 'origin', 'main')
out = (p.stdout.strip().splitlines()[-1] if p.stdout.strip() else p.stderr.strip().splitlines()[-1] if p.stderr.strip() else '(rien)')
L.append('push: ' + out)
h = g('log', '--oneline', '-1').stdout.strip()
L.append('HEAD: ' + h[:100])

open(LOG, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('écrit:', LOG)
