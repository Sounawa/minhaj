#!/usr/bin/env python3
"""W65c : pose de tafsir-3es pdf-mut23h36-605 (al-Shūrā 44-47) — htmlFr seule (zone R777)."""
import json, re, subprocess

CLONE = '/home/z/my-project/push-work/minhaj'
JSONP = f'{CLONE}/content/books/tafsir-3es.json'
HTML = '/home/z/my-project/work/w65-l605.htmlfr.html'
DID = 'pdf-mut23h36-605'
LOG = '/home/z/my-project/work/w65c-pose.log'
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
entree = ('\n- W65c (2026-11-28) : tafsir-3es pdf-mut23h36-605 (al-Shūrā 44-47, treizième leçon) posée — zone R777 '
          '« traduction seule » : htmlFr posé, sans html, pdfOnly conservé. Source : tafsir-3-iadadi_text.pdf pp.75-79, '
          'OCR 600 dpi bandes. Restitution : objectifs ×2 (l\'objectif 1 du manuel est illisible sur l\'OCR p.74-75 et n\'est '
          'pas restitué ; les deux conservés renumérotés), tamhīd + questions (réponse à l\'appel de Dieu, manifestations de '
          'la puissance dans la répartition de la descendance), glosses ×2 (« lā maradda lahu », « yahab »), tafsīr أولاً '
          'الدعوة إلى الاستجابة (v.47 : استجيبوا… لا مرد له = nul retour ni échappatoire ; وما لكم من منكر = ni refuge ni '
          'dénégation, œuvres consignées) ; ثانياً تفرد الله بالخلق والمشيئة والتصرف (v.49-50 cités dans le commentaire, '
          'Ibn Kathīr 7/216 : quatre catégories ; préférence des femelles, Waṯṯila b. al-Asqaʿ, révélation au sujet des '
          'prophètes Šuʿayb/Lūṭ/Ibrāhīm/Muḥammad/Yaḥyā, apparent = pour tous ; al-Ṭabarī 21/1558 : ʿalīm qadīr). '
          'Taqwīm ×3, istithmār (devoir d\'expression sur v.49-50 avec les plus beaux noms de Dieu), préparation préalable '
          '48-50 (types de la révélation, v.48). Réserves : objectif 1 non restitué (OCR illisible) ; bloc de comparaison '
          'p.76-77 illisible omis (al-Ṭabarī/Nasafī sur des versets parallèles ?) et la citation [التسهيل : 135] perceptible '
          'mais sa phrase non restituée ; le commentaire cite les v.49-50 bien que la leçon soit titrée 44-47 (transition du '
          'manuel vers la leçon 14). Registre IA-3 : hand += tafsir-3es/pdf-mut23h36-605. Suivant : 606 (al-Shūrā 48-50, '
          'pp.~80-84).')
if 'W65c (2026-11-28)' not in wl:
    open(WL, 'a', encoding='utf-8').write(entree + '\n')
    L.append('worklog: W65c consigné')
else:
    L.append('worklog: W65c déjà présent')

g = lambda *a: subprocess.run(['git', '-C', CLONE, *a], capture_output=True, text=True)
g('add', 'content/books/tafsir-3es.json', 'scripts-ia3/savant-registry-ia3.json', 'worklog-ia3.md')
s = g('status', '--porcelain').stdout.strip()
L.append('status: ' + (s if s else '(rien)'))
p = g('pull', '--rebase', 'origin', 'main')
L.append('pull: ' + (p.stdout.strip().splitlines()[-1] if p.stdout.strip() else (p.stderr.strip().splitlines()[-1] if p.stderr.strip() else '(rien)')))
c = g('commit', '-m', 'IA-3 : W65c — tafsir-3es pdf-mut23h36-605 (al-Shūrā 44-47, treizième leçon) posée : '
      'htmlFr seule (zone R777 traduction seule, sans html, pdfOnly conservé) ; source tafsir-3-iadadi_text.pdf pp.75-79 '
      'OCR 600 dpi bandes ; tafsīr أولاً الدعوة إلى الاستجابة (v.47) et ثانياً تفرد الله بالخلق (v.49-50, Ibn Kathīr 7/216 ; '
      'at-Tabarī 21/1558) ; istithmār (plus beaux noms) ; registre IA-3 hand + worklog W65c ; réserves consignées '
      '(objectif 1 illisible, bloc comparatif omis)')
L.append('commit: ' + (c.stdout.strip().splitlines()[0] if c.stdout.strip() else '(déjà fait)'))
p = g('push', 'origin', 'main')
out = (p.stdout.strip().splitlines()[-1] if p.stdout.strip() else p.stderr.strip().splitlines()[-1] if p.stderr.strip() else '(rien)')
L.append('push: ' + out)
h = g('log', '--oneline', '-1').stdout.strip()
L.append('HEAD: ' + h[:90])

open(LOG, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('écrit:', LOG)
