#!/usr/bin/env python3
"""W65d : pose de tafsir-3es pdf-mut23h36-606 (al-Shūrā 48-50) — htmlFr seule (zone R777)."""
import json, re, subprocess

CLONE = '/home/z/my-project/push-work/minhaj'
JSONP = f'{CLONE}/content/books/tafsir-3es.json'
HTML = '/home/z/my-project/work/w65-l606.htmlfr.html'
DID = 'pdf-mut23h36-606'
LOG = '/home/z/my-project/work/w65d-pose.log'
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
entree = ('\n- W65d (2026-11-28) : tafsir-3es pdf-mut23h36-606 (al-Shūrā 48-50, quatorzième leçon) posée — zone R777 '
          '« traduction seule » : htmlFr posé, sans html, pdfOnly conservé. Source : tafsir-3-iadadi_text.pdf pp.80-84, '
          'OCR 600 dpi bandes. Restitution : objectifs ×3 (types du waḥy ; vertus du Coran ; guidance par le Coran et la '
          'sunna), tamhīd + questions (voies de la révélation), glosses ×3 (waḥyan = information en secret ; min warāʾ '
          'ḥijāb = entendre sans voir le locuteur ; rūḥan = le Coran le puissant), tafsīr أولاً طرق الوحي (v.51 : trois '
          'modes — ange [prophètes] ; derrière un voile [Mūsā et Muḥammad ﷺ la nuit de l\'isrāʾ] ; direct [prophètes, '
          'awlīyāʾ, création : Naml/Naḥl 68 abeille, songes]) + hadith al-Ḥāriṯ b. Hišām (Bukhārī, Kitāb badʾ al-waḥy) + '
          'lecture de Nāfiʿ (rafʿ) vs les autres (naṣb) ; ثانياً القرآن روح وهدى (v.52-53 : rūḥ = Coran ; double but — '
          'grâce et preuve de prophétie ; objection sur l\'āmāna avant la mission ; laḥīd ﷺ génération ; parallèle '
          'Fuṣṣilat ; ṣirāṭ mustaqīm = islam ; Abū Ḥayyān, Baḥr al-muḥīṭ 9/352). استفاد ×4, taqwīm ×3, istithmār '
          '(résumé de toute la sourate en tableau), préparation préalable : premier verset d\'al-Ṭalāq (fiqh mālikite, '
          'statut du divorce). Réserves : le bloc de versets du manuel ne montre à l\'OCR que 51-53 (v.49-50 déjà cités '
          'dans la leçon 605 ; titre officiel 48-50 conservé) ; définitions des modes 1er-2e de la révélation partielles '
          'dans l\'OCR ; fin du hadith de ʿĀʾiša (front en sueur) restituée d\'après le texte standard de Bukhārī ; note '
          'qirāʾa restituée partiellement. Registre IA-3 : hand += tafsir-3es/pdf-mut23h36-606. Suivant : 607 '
          '(al-Ṭalāq, premier verset — déjà posée par le propriétaire).')
if 'W65d (2026-11-28)' not in wl:
    open(WL, 'a', encoding='utf-8').write(entree + '\n')
    L.append('worklog: W65d consigné')
else:
    L.append('worklog: W65d déjà présent')

g = lambda *a: subprocess.run(['git', '-C', CLONE, *a], capture_output=True, text=True)
g('add', 'content/books/tafsir-3es.json', 'scripts-ia3/savant-registry-ia3.json', 'worklog-ia3.md')
p = g('pull', '--rebase', 'origin', 'main')  # sans changements non commités → OK ; sinon on rebasera après commit
L.append('pull(1): ' + (p.stdout.strip().splitlines()[-1] if p.stdout.strip() else (p.stderr.strip().splitlines()[-1] if p.stderr.strip() else '(rien)')))
c = g('commit', '-m', 'IA-3 : W65d — tafsir-3es pdf-mut23h36-606 (al-Shūrā 48-50, quatorzième leçon) posée : '
      'htmlFr seule (zone R777 traduction seule, sans html, pdfOnly conservé) ; source tafsir-3-iadadi_text.pdf pp.80-84 '
      'OCR 600 dpi bandes ; tafsīr أولاً طرق الوحي (v.51 : ange/voile/direct + hadith Bukhārī + qirāʾa Nāfiʿ) et '
      'ثانياً القرآن روح وهدى (v.52-53, Fuṣṣilat, Abū Ḥayyān 9/352) ; istithmār (résumé de la sourate) ; registre IA-3 '
      'hand + worklog W65d ; réserves consignées (bloc 51-53, hadith restitué du standard)')
L.append('commit: ' + (c.stdout.strip().splitlines()[0] if c.stdout.strip() else '(déjà fait)'))
if g('pull', '--rebase', 'origin', 'main').returncode != 0:
    rb = g('pull', '--rebase', 'origin', 'main')
    L.append('pull(2): ' + (rb.stdout.strip().splitlines()[-1] if rb.stdout.strip() else rb.stderr.strip().splitlines()[-1]))
p = g('push', 'origin', 'main')
out = (p.stdout.strip().splitlines()[-1] if p.stdout.strip() else p.stderr.strip().splitlines()[-1] if p.stderr.strip() else '(rien)')
L.append('push: ' + out)
h = g('log', '--oneline', '-1').stdout.strip()
L.append('HEAD: ' + h[:90])

open(LOG, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('écrit:', LOG)
