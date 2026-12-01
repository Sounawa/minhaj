#!/usr/bin/env python3
"""W74-fix : mapping réel pilotes→leçons (résolu empiriquement sur les §1 des pilotes) :
  pilotes 1-6 → 226-231 ; pilotes 7+8 fusionnés → 232 (vv.21-24) ; pilotes 9-27 → 233-251 ;
  pilotes 28 → 252, 29 → 253+254. Régénère les corps htmlFr depuis les pilotes IA-4
  (même logique que w73-repair) + corrige le champ arabe de 252-254 (htmlAr → html)."""
import json, re, glob, os

CLONE = '/home/z/my-project/push-work/minhaj'
UP = '/home/z/my-project/upload'
OUT = '/home/z/my-project/work/fix74'
os.makedirs(OUT, exist_ok=True)

SPUR = {'htmlFr (français pur, zéro caractère arabe)'}

def paras_pilot(path):
    t = open(path, encoding='utf-8').read()
    s = t.split('## 3.')[1].split('## 4.')[0].strip()
    paras, cur = [], []
    for ln in s.split('\n'):
        if ln.strip() == '':
            if cur: paras.append(' '.join(x.strip() for x in cur)); cur = []
        else:
            cur.append(ln.strip())
    if cur: paras.append(' '.join(x.strip() for x in cur))
    return paras

def clean(paras):
    keep = []
    for p in paras:
        if p in SPUR or not p: continue
        if re.match(r'^Sourate al-Kahf\s*:\s*les versets\b', p): continue
        keep.append(p)
    assert keep, path
    return keep

FILES = {}
for p in sorted(glob.glob(f'{UP}/ia4-pilote-tafsir-tanawi-3-lecon*.md')):
    num = int(re.search(r'lecon-?(\d+)', os.path.basename(p)).group(1))
    FILES[num] = p
assert len(FILES) == 27, len(FILES)

MAP = {n: n + 225 for n in range(1, 7)}          # pilotes 1-6 → 226-231
MAP.update({n: n + 224 for n in range(9, 28)})   # pilotes 9-27 → 233-251
SPECIAL_232 = (7, 8)                             # fusion → 232

def body_from(keeps):
    """keeps = liste de listes de paras (une par pilote fusionné) ; paras[0] = bloc versets."""
    verses = '\n'.join(f'<p>{k[0]}</p>' for k in keeps)
    comm = '\n\n'.join(f'<p>{p}</p>' for k in keeps for p in k[1:])
    return (f'<h2>Les versets</h2>\n{verses}\n\n'
            f'<h2>Le commentaire (<em>tafsīr</em>)</h2>\n\n{comm}\n')

d = json.load(open(f'{CLONE}/content/books/tafsir-tanawi-3.json', encoding='utf-8'))
L = []
for num in sorted(MAP):
    did = f'pdf-mut23h2u-{MAP[num]}'
    x = [l for l in d['lessons'] if l['docId'] == did][0]
    h = x['htmlFr']
    head = h[:h.index('<h2>')]
    fin = h[h.rindex('<p>Exégèse de la sourate <em>al-Kahf</em> (versets'):]
    body = body_from([clean(paras_pilot(FILES[num]))])
    new = head + body + '\n' + fin
    assert 'htmlFr (français pur' not in new and '<p>Sourate al-Kahf' not in new and new.count('<h2>') == 2, did
    x['htmlFr'] = new
    open(f'{OUT}/{did}.htmlfr.html', 'w', encoding='utf-8').write(new)
    L.append(f'{did} ← pilote {num} ({len(new)} car)')

# 232 = pilotes 7+8 fusionnés
did = 'pdf-mut23h2u-232'
x = [l for l in d['lessons'] if l['docId'] == did][0]
h = x['htmlFr']
head = h[:h.index('<h2>')]
fin = h[h.rindex('<p>Exégèse de la sourate <em>al-Kahf</em> (versets'):]
body = body_from([clean(paras_pilot(FILES[7])), clean(paras_pilot(FILES[8]))])
new = head + body + '\n' + fin
assert 'htmlFr (français pur' not in new and new.count('<h2>') == 2, did
x['htmlFr'] = new
open(f'{OUT}/{did}.htmlfr.html', 'w', encoding='utf-8').write(new)
L.append(f'{did} ← pilotes 7+8 fusionnés ({len(new)} car)')

# 252-254 : champ arabe = html (convention du site), pas htmlAr
for n in (252, 253, 254):
    did = f'pdf-mut23h2u-{n}'
    x = [l for l in d['lessons'] if l['docId'] == did][0]
    ar = x.pop('htmlAr', '')
    if not x.get('html') and ar:
        x['html'] = ar
        L.append(f'{did}: htmlAr → html ({len(ar)} car)')
    assert x.get('html'), did

json.dump(d, open(f'{CLONE}/content/books/tafsir-tanawi-3.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open('/home/z/my-project/work/w74-fix.log', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L))
