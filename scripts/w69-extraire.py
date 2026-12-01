#!/usr/bin/env python3
"""W69 : extrait les htmlFr des 8 pilotes IA-4 (upload/) et génère 12 fichiers harmonisés
au registre du site (format leçon 615). tanawi-3 : docIds 226-232 ; 3es : 616-620."""
import re, json, os

UP = '/home/z/my-project/upload'
OUT = '/home/z/my-project/work'
CLONE = '/home/z/my-project/push-work/minhaj'

def section3(path):
    t = open(path, encoding='utf-8').read()
    s = t.split('## 3.')[1].split('## 4.')[0]
    return s.strip()

def join_paras(txt):
    """joint les lignes d'un même paragraphe (les pilotes plient les lignes)."""
    paras, cur = [], []
    for ln in txt.split('\n'):
        if ln.strip() == '':
            if cur: paras.append(' '.join(x.strip() for x in cur)); cur = []
        else:
            cur.append(ln.strip())
    if cur: paras.append(' '.join(x.strip() for x in cur))
    return paras

def fix_registre(fr):
    r = [
        ('paix et bénédictions sur lui', 'que la prière et la paix de Dieu soient sur lui'),
        ('paix sur lui', 'que la paix soit sur lui'),
        ('al-Zamakhshari', 'al-Zamakhsharī'),
        ('Ibn Juzayy al-Kalbī', 'Ibn Juzayy'),
        ('ʿAlī ibn Abī Ṭābib, que Dieu soit satisfait d’eux, a chargé chez ʿUthmān son frère ʿAqīl d’une mission',
         'ʿAlī ibn Abī Ṭālib — que Dieu l’agrée — a chargé son frère ʿAqīl d’une mission chez ʿUthmān'),
        ('ʿAlī ibn Abī Ṭābib, que Dieu soit satisfait d\'eux, a chargé chez ʿUthmān son frère ʿAqīl d\'une mission',
         'ʿAlī ibn Abī Ṭālib — que Dieu l’agrée — a chargé son frère ʿAqīl d’une mission chez ʿUthmān'),
    ]
    for a, b in r:
        fr = fr.replace(a, b)
    return fr

# ---------- 1) tafsir-tanawi-3 : leçons 1-7 ----------
NUM = {1:'première',2:'deuxième',3:'troisième',4:'quatrième',5:'cinquième',6:'sixième',7:'septième'}
VER = {1:('versets 1 à 5','1-5'),2:('versets 6 à 9','6-9'),3:('versets 10 à 12','10-12'),
       4:('versets 13 à 16','13-16'),5:('versets 17 à 18','17-18'),6:('versets 19 à 20','19-20'),
       7:('verset 21','21-24')}
PP = {1:'pp. 494-496',2:'pp. 496-498',3:'pp. 498-500',4:'pp. 500-502',5:'pp. 502-505',
      6:'pp. 505-506',7:'pp. 506-507'}
made = []
for n in range(1, 8):
    paras = join_paras(section3(f'{UP}/ia4-pilote-tafsir-tanawi-3-lecon0{n}.md'))
    assert paras, n
    fr = fix_registre('\n\n'.join(f'<p>{p}</p>' for p in paras))
    # remplace le 1er <p> (versets) par h2 + p
    fr = fr.replace('<p>', '<h2>Les versets</h2>\n<p>', 1)
    fr = fr.replace('<h2>Les versets</h2>\n<p>', '<h2>Les versets</h2>\n<p>', 1)
    # insère h2 commentaire avant le 2e <p>
    i = fr.index('<p>', fr.index('</h2>') + 5)
    fr = fr[:i] + '<h2>Le commentaire (<em>tafsīr</em>)</h2>\n' + fr[i:]
    intro = (f'<h1>Exégèse de la sourate <em>al-Kahf</em>, {VER[n][0]}</h1>\n'
             '<dl>\n<dt></dt>\n<dd>\n\n</dd>\n</dl>\n\n'
             f'<p>Exégèse de la sourate <em>al-Kahf</em>, {VER[n][0]}, à travers le <em>Muḥarrar</em> '
             f'<em>al-Wajīz</em> d’Ibn ʿAṭiyya (tome 3, {PP[n]}, édition Dār al-Kutub al-ʿIlmīya, 1422 H), '
             f'pour la troisième année de l’enseignement secondaire traditionnel — {NUM[n]} leçon ({n}).</p>\n\n')
    fin = (f'\n<p>Exégèse de la sourate <em>al-Kahf</em> (versets&nbsp;&nbsp;: {VER[n][1]})</p>\n')
    note = ''
    if n == 7:
        note = ('\n<p><em>Note&nbsp;: cette leçon est pour l’instant limitée au commentaire du verset 21&nbsp;; '
                'la suite (versets 22-24) sera ajoutée prochainement.</em></p>\n')
    doc = f'{intro}{fr}{note}{fin}'
    p = f'{OUT}/w69-tanawi3-{225+n}.htmlfr.html'
    open(p, 'w', encoding='utf-8').write(doc)
    made.append((f'pdf-mut23h2u-{225+n}', p, len(doc)))

# ---------- 2) tafsir-3es : leçons 24-28 (616-620) ----------
TA = {616:('verset 5','5','vingt-quatrième',24,'p. 391'),
      617:('versets 6 à 7','6-7','vingt-cinquième',25,'pp. 391-392'),
      618:('verset 8','8','vingt-sixième',26,'p. 392'),
      619:('versets 9 à 10','9-10','vingt-septième',27,'pp. 392-393'),
      620:('versets 11 à 12','11-12','vingt-huitième',28,'p. 393')}
for did, (vt, code, numl, n, pp) in TA.items():
    s = open(f'{UP}/ia4-pilote-tafsir-3es-tahrim.md', encoding='utf-8').read()
    m = re.search(r'## htmlFr proposé — leçon \d+[^#]*?docId pdf-mut23h36-' + str(did) + r'\)?\s*\n(.*?)(?=\n## htmlFr proposé|\Z)', s, re.S)
    assert m, did
    body = m.group(1)
    body = body.split('\n## ')[0]
    body = body.replace('<section class="lecon" data-doc="' + f'pdf-mut23h36-{did}' + '">', '')
    body = body.replace('</section>', '')
    body = re.sub(r'<h3>[^<]*</h3>\s*', '', body)
    body = re.sub(r'<p class="ref-passage">.*?</p>\s*', '', body, flags=re.S)
    body = body.replace('<h4>Le verset</h4>', '<h2>Le verset</h2>')
    body = body.replace('<h4>Les versets</h4>', '<h2>Les versets</h2>')
    body = body.replace('<h4>Le commentaire</h4>', '<h2>Le commentaire (<em>tafsīr</em>)</h2>')
    # joint les <p> pliés
    segs = re.split(r'\n(?=<)', body.strip())
    segs = [re.sub(r'\n\s*', ' ', x).strip() for x in segs]
    body = '\n\n'.join(x for x in segs if x)
    body = fix_registre(body)
    intro = (f'<h1>Exégèse de la sourate <em>al-Taḥrīm</em>, {vt}</h1>\n'
             '<dl>\n<dt></dt>\n<dd>\n\n</dd>\n</dl>\n\n'
             f'<p>Exégèse de la sourate <em>al-Taḥrīm</em>, {vt}, à travers le <em>Tashīl</em> li-ʿ<em>ulūm</em> '
             f'<em>al-tanzīl</em> d’Ibn Juzayy (vol. 2, {pp}, édition al-Arqam), pour la troisième année de '
             f'l’enseignement collégial traditionnel — {numl} leçon ({n}).</p>\n\n')
    fin = f'\n<p>Exégèse de la sourate <em>al-Taḥrīm</em> (versets&nbsp;&nbsp;: {code})</p>\n'
    doc = f'{intro}{body.strip()}\n{fin}'
    p = f'{OUT}/w69-3es-{did}.htmlfr.html'
    open(p, 'w', encoding='utf-8').write(doc)
    made.append((f'pdf-mut23h36-{did}', p, len(doc)))

for did, p, ln in made:
    print(did, ln, os.path.basename(p))
