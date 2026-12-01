#!/usr/bin/env python3
"""W72 : extrait les htmlFr des 10 pilotes IA-4 (leçons 18-27 al-Kahf) et génère les leçons 242-251."""
import os

UP = '/home/z/my-project/upload'
OUT = '/home/z/my-project/work'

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

NUM = {17:'dix-septième',18:'dix-huitième',19:'dix-neuvième',20:'vingtième',21:'vingt-et-unième',
       22:'vingt-deuxième',23:'vingt-troisième',24:'vingt-quatrième',25:'vingt-cinquième',26:'vingt-sixième'}
VER = {242:('versets 56 à 58','56-58'),243:('versets 59 à 64','59-64'),244:('versets 65 à 72','65-72'),
       245:('versets 73 à 77','73-77'),246:('versets 78 à 81','78-81'),247:('versets 82 à 84','82-84'),
       248:('versets 85 à 91','85-91'),249:('versets 92 à 97','92-97'),250:('versets 98 à 101','98-101'),
       251:('versets 102 à 105','102-105')}
PP = {242:'pp. 524-526',243:'pp. 526-529',244:'pp. 528-531',245:'pp. 530-534',246:'pp. 532-536',
      247:'pp. 536-538',248:'pp. 537-541',249:'pp. 541-544',250:'pp. 543-545',251:'pp. 544-546'}
FILES = {242:'ia4-pilote-tafsir-tanawi-3-lecon-18-alkahf-vv56-58.md',
         243:'ia4-pilote-tafsir-tanawi-3-lecon-19-alkahf-vv59-64.md',
         244:'ia4-pilote-tafsir-tanawi-3-lecon-20-alkahf-vv65-72.md',
         245:'ia4-pilote-tafsir-tanawi-3-lecon-21-alkahf-vv73-77.md',
         246:'ia4-pilote-tafsir-tanawi-3-lecon-22-alkahf-vv78-81.md',
         247:'ia4-pilote-tafsir-tanawi-3-lecon-23-alkahf-vv82-84.md',
         248:'ia4-pilote-tafsir-tanawi-3-lecon-24-alkahf-vv85-91.md',
         249:'ia4-pilote-tafsir-tanawi-3-lecon-25-alkahf-vv92-97.md',
         250:'ia4-pilote-tafsir-tanawi-3-lecon-26-alkahf-vv98-101.md',
         251:'ia4-pilote-tafsir-tanawi-3-lecon-27-alkahf-vv102-105.md'}

for n, ln in FILES.items():
    lesson = int(n) - 225
    paras = paras_html(f'{UP}/{ln}')
    if paras[0].startswith('Sourate al-Kahf'):
        paras = paras[1:]
    body = '\n\n'.join(f'<p>{p}</p>' for p in paras)
    body = body.replace('<p>', '<h2>Les versets</h2>\n<p>', 1)
    i = body.index('<p>', body.index('</h2>') + 5)
    body = body[:i] + '<h2>Le commentaire (<em>tafsīr</em>)</h2>\n' + body[i:]
    vt, code = VER[n]
    intro = (f'<h1>Exégèse de la sourate <em>al-Kahf</em>, {vt}</h1>\n'
             '<dl>\n<dt></dt>\n<dd>\n\n</dd>\n</dl>\n\n'
             f'<p>Exégèse de la sourate <em>al-Kahf</em>, {vt}, à travers le <em>Muḥarrar</em> '
             f'<em>al-Wajīz</em> d’Ibn ʿAṭiyya (tome 3, {PP[n]}, édition Dār al-Kutub al-ʿIlmīya, 1422 H), '
             f'pour la troisième année de l’enseignement secondaire traditionnel — {NUM[lesson]} leçon ({lesson}).</p>\n\n')
    fin = f'\n<p>Exégèse de la sourate <em>al-Kahf</em> (versets&nbsp;&nbsp;: {code})</p>\n'
    doc = f'{intro}{body}{fin}'
    p = f'{OUT}/w72-tanawi3-{n}.htmlfr.html'
    open(p, 'w', encoding='utf-8').write(doc)
    print(f'pdf-mut23h2u-{n}', len(doc), os.path.basename(p))
