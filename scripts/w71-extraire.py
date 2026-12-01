#!/usr/bin/env python3
"""W71 : extrait les htmlFr des 10 pilotes IA-4 (leçons 8-17 al-Kahf) et génère 9 leçons
(233-241) + la FUSION du complément v.22-24 sur 232 (complète la réserve W69)."""
import re, json, os

UP = '/home/z/my-project/upload'
OUT = '/home/z/my-project/work'
CLONE = '/home/z/my-project/push-work/minhaj'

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

NUM = {8:'huitième',9:'neuvième',10:'dixième',11:'onzième',12:'douzième',
       13:'treizième',14:'quatorzième',15:'quinzième',16:'seizième'}
VER = {233:('versets 25 à 27','25-27'),234:('versets 28 et 29','28-29'),
       235:('versets 30 et 31','30-31'),236:('versets 32 à 35','32-35'),
       237:('versets 36 à 43','36-43'),238:('versets 44 et 45','44-45'),
       239:('versets 46 à 48','46-48'),240:('versets 49 à 52','49-52'),
       241:('versets 53 à 55','53-55')}
PP = {233:'pp. 509-511',234:'pp. 512-514',235:'pp. 514-515',236:'pp. 515-517',
      237:'pp. 517-519',238:'pp. 518-520',239:'pp. 519-521',240:'pp. 521-524',241:'pp. 523-525'}
FILES = {233:'ia4-pilote-tafsir-tanawi-3-lecon-09-alkahf-vv25-27.md',
         234:'ia4-pilote-tafsir-tanawi-3-lecon-10-alkahf-vv28-29.md',
         235:'ia4-pilote-tafsir-tanawi-3-lecon-11-alkahf-vv30-31.md',
         236:'ia4-pilote-tafsir-tanawi-3-lecon-12-alkahf-vv32-35.md',
         237:'ia4-pilote-tafsir-tanawi-3-lecon-13-alkahf-vv36-43.md',
         238:'ia4-pilote-tafsir-tanawi-3-lecon-14-alkahf-vv44-45.md',
         239:'ia4-pilote-tafsir-tanawi-3-lecon-15-alkahf-vv46-48.md',
         240:'ia4-pilote-tafsir-tanawi-3-lecon-16-alkahf-vv49-52.md',
         241:'ia4-pilote-tafsir-tanawi-3-lecon-17-alkahf-vv53-55.md'}

made = []
for n, ln in FILES.items():
    lesson = int(n) - 225
    paras = paras_html(f'{UP}/{ln}')
    if paras[0].startswith('Sourate al-Kahf'):
        paras = paras[1:]              # retire la ligne de titre du pilote
    body = '\n\n'.join(f'<p>{p}</p>' for p in paras)
    body = body.replace('<p>', '<h2>Les versets</h2>\n<p>', 1)
    i = body.index('<p>', body.index('</h2>') + 5)
    body = body[:i] + '<h2>Le commentaire (<em>tafsīr</em>)</h2>\n' + body[i:]
    vt, code = VER[int(n)]
    intro = (f'<h1>Exégèse de la sourate <em>al-Kahf</em>, {vt}</h1>\n'
             '<dl>\n<dt></dt>\n<dd>\n\n</dd>\n</dl>\n\n'
             f'<p>Exégèse de la sourate <em>al-Kahf</em>, {vt}, à travers le <em>Muḥarrar</em> '
             f'<em>al-Wajīz</em> d’Ibn ʿAṭiyya (tome 3, {PP[int(n)]}, édition Dār al-Kutub al-ʿIlmīya, 1422 H), '
             f'pour la troisième année de l’enseignement secondaire traditionnel — {NUM[lesson]} leçon ({lesson}).</p>\n\n')
    fin = f'\n<p>Exégèse de la sourate <em>al-Kahf</em> (versets&nbsp;&nbsp;: {code})</p>\n'
    doc = f'{intro}{body}{fin}'
    p = f'{OUT}/w71-tanawi3-{n}.htmlfr.html'
    open(p, 'w', encoding='utf-8').write(doc)
    made.append((f'pdf-mut23h2u-{n}', p, len(doc)))

# ---- fusion 232 : v.21 (existant) + v.22-24 (pilote lecon08) ----
d = json.load(open(f'{CLONE}/content/books/tafsir-tanawi-3.json', encoding='utf-8'))
x = [l for l in d['lessons'] if l['docId'] == 'pdf-mut23h2u-232'][0]
old = x['htmlFr']
assert 'Note' in old and 'limitée au commentaire du verset 21' in old
v21 = old.split('<h2>Les versets</h2>')[1].split('<h2>Le commentaire')[0].strip()
comm21 = old.split('<h2>Le commentaire')[1].split('<p><em>Note')[0].strip()
comm21 = comm21.split('</h2>', 1)[1].strip()  # retire le résidu de balise du split
p08 = paras_html(f'{UP}/ia4-pilote-tafsir-tanawi-3-lecon08.md')
assert not p08[0].startswith('Sourate al-Kahf')
v22_24 = p08[0]
comm22_24 = '\n\n'.join(f'<p>{p}</p>' for p in p08[1:])
doc232 = (
    '<h1>Exégèse de la sourate <em>al-Kahf</em>, versets 21 à 24</h1>\n'
    '<dl>\n<dt></dt>\n<dd>\n\n</dd>\n</dl>\n\n'
    '<p>Exégèse de la sourate <em>al-Kahf</em>, versets 21 à 24, à travers le <em>Muḥarrar</em> '
    '<em>al-Wajīz</em> d’Ibn ʿAṭiyya (tome 3, pp. 506-509, édition Dār al-Kutub al-ʿIlmīya, 1422 H), '
    'pour la troisième année de l’enseignement secondaire traditionnel — septième leçon (7).</p>\n\n'
    '<h2>Les versets</h2>\n\n'
    f'<p>{v21}</p>\n\n'
    f'<p>{v22_24}</p>\n\n'
    '<h2>Le commentaire (<em>tafsīr</em>)</h2>\n\n'
    f'{comm21}\n\n{comm22_24}\n'
    '\n<p>Exégèse de la sourate <em>al-Kahf</em> (versets&nbsp;&nbsp;: 21-24)</p>\n')
p232 = f'{OUT}/w71-tanawi3-232.htmlfr.html'
open(p232, 'w', encoding='utf-8').write(doc232)
made.append(('pdf-mut23h2u-232 (fusion)', p232, len(doc232)))

for did, p, ln in made:
    print(did, ln, os.path.basename(p))
