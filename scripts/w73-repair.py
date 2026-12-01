#!/usr/bin/env python3
"""W73-fix : régénère le corps htmlFr des leçons 226-251 depuis les pilotes IA-4
(suppression des paras parasites « htmlFr (français pur…) », rappel de titre, vides ;
reconstruction propre h2 Les versets / h2 Le commentaire). Tête et ligne finale conservés."""
import json, re, glob

CLONE = '/home/z/my-project/push-work/minhaj'
UP = '/home/z/my-project/upload'
OUT = '/home/z/my-project/work/fix73'
import os
os.makedirs(OUT, exist_ok=True)

SPUR = {'htmlFr (français pur, zéro caractère arabe)'}
def paras_html(path):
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

FILES = {}
for p in sorted(glob.glob(f'{UP}/ia4-pilote-tafsir-tanawi-3-lecon*.md')):
    b = os.path.basename(p)
    num = int(re.search(r'lecon-?(\d+)', b).group(1))
    FILES[num] = p

d = json.load(open(f'{CLONE}/content/books/tafsir-tanawi-3.json', encoding='utf-8'))
nfix = 0
for num in range(1, 27):  # mapping réel vérifié : pilote N = docId N+224 (pilote 1 = 1-5 → 226 ; pilote 18 = 56-58 → 242)
    did = f'pdf-mut23h2u-{num + 224}'
    x = [l for l in d['lessons'] if l['docId'] == did][0]
    h = x['htmlFr']
    # tête = tout avant le premier <h2> ; fin = dernier <p> (Exégèse de la sourate al-Kahf (versets …))
    i_h2 = h.index('<h2>')
    head = h[:i_h2]
    i_fin = h.rindex('<p>Exégèse de la sourate <em>al-Kahf</em> (versets')
    fin = h[i_fin:]
    paras = paras_html(FILES[num])
    keep = []
    for p in paras:
        if p in SPUR: continue
        if not p: continue
        if re.match(r'^Sourate al-Kahf\s*:\s*les versets\b', p): continue
        keep.append(p)
    assert keep, did
    assert keep[0] != 'htmlFr', did
    # premier para = bloc des versets ; le reste = commentaire (blocs de versets intercalés conservés)
    body = (f'<h2>Les versets</h2>\n<p>{keep[0]}</p>\n\n'
            f'<h2>Le commentaire (<em>tafsīr</em>)</h2>\n\n'
            + '\n\n'.join(f'<p>{p}</p>' for p in keep[1:]) + '\n')
    new = head + body + '\n' + fin
    assert 'htmlFr (français pur' not in new, did
    assert '<p>Sourate al-Kahf' not in new, did
    assert new.count('<h2>') == 2, (did, new.count('<h2>'))
    x['htmlFr'] = new
    open(f'{OUT}/{did}.htmlfr.html', 'w', encoding='utf-8').write(new)
    nfix += 1
    print(did, 'réparé', len(new), 'car, h2:', re.findall(r'<h2>(.*?)</h2>', new))

json.dump(d, open(f'{CLONE}/content/books/tafsir-tanawi-3.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('total réparées:', nfix)
