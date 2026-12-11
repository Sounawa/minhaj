#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Minhāj — audit Warš au niveau MOT (lexique du canon Warš).

Canon : interne/quran-warsh.json (couche « nu » = rasm Warš en lettres seules).
Un mot de citation est CONFORME si sa forme normalisée figure dans le lexique ;
sinon on essaie des variantes canoniques connues (suppression d'un alef — le
trait Warš dominant —, substitution ى→ي, و→ؤ, ة↔ه) : si UNE variante unique
existe, le mot est À CONVERTIR vers la forme du canon (vocalisée si la
citation est vocalisée). Les mots sans variante = hors lexique (phrases du
livre, consignes, noms propres — pas des versets).

Sortie : interne/audit-warsh-mots.json (liste de patches candidats, par
livre/docId/champ, avec contexte citation).
"""
import json, re, glob, collections

CANON_W = '/home/z/my-project/minhaj/interne/quran-warsh.json'
BOOKS = '/home/z/my-project/minhaj/content/books/*.json'
OUT = '/home/z/my-project/minhaj/interne/audit-warsh-mots.json'

SMALL = re.compile(r'[\u064B-\u065F\u0670\u06D6-\u06ED\u06DF-\u06E8\u0640]')

def norm_mot(w):
    """normalisation rasm d'un mot : signes retirés, plis hamza/alef, ۂ→ي."""
    w = SMALL.sub('', w)
    w = w.replace('\u06D2', 'ي').replace('\u06CC', 'ي')
    w = w.replace('ٱ', 'ا').replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ء', 'ا')
    w = re.sub(r'[^\u0621-\u064A]', '', w)
    w = w.replace('ة', 'ه')
    w = re.sub('ا+', 'ا', w)
    return w

# ---- lexique canon + formes canoniques (nu et vocalisée nettoyée)
W = json.load(open(CANON_W, encoding='utf-8'))
lexique = {}          # forme normalisée -> forme canonique « nu » (telle quelle)
voc_par_norm = {}     # forme normalisée -> forme vocalisée nettoyée (si unique)
SMALL_V = re.compile(r'[\u06D6-\u06ED\u06DF-\u06E8]')

def net_voc(t):
    t = re.sub(r'ا[َُِ]?[\u06D6-\u06ED\u06DF-\u06E8]+', 'ٱ', t)
    t = SMALL_V.sub('', t)
    t = t.replace('\u0640', '')
    t = re.sub(r'﴿[^﴾]*﴾|﴾[^﴿]*﴿', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()

for s, b in W.items():
    for a, voc, nu in b['ayat']:
        for w in nu.split():
            n = norm_mot(w)
            if len(n) >= 2:
                lexique.setdefault(n, w)
        # formes vocalisées : alignement par mot du voc nettoyé
        vn = net_voc(voc)
        for w in vn.split():
            n = norm_mot(w)
            if len(n) >= 2:
                voc_par_norm.setdefault(n, collections.Counter())[w] += 1
voc_unique = {k: c.most_common(1)[0][0] for k, c in voc_par_norm.items() if len(c) == 1}
print('lexique :', len(lexique), 'mots | formes vocalisées uniques :', len(voc_unique))

# ---- variantes canoniques tolérées
def variantes(n):
    out = []
    for i, c in enumerate(n):
        if c == 'ا' and i > 0:
            out.append(n[:i] + n[i+1:])          # suppression d'un alef interne
    out.append(n.replace('ى', 'ي'))              # ى → ي (rasm Warš)
    out.append(n.replace('و', 'ؤ', 1))           # و → ؤ (كفؤا)
    if 'ه' in n:
        out.append(n.replace('ه', 'ة'))          # ه → ة
    if 'ت' in n:
        out.append(n.replace('ت', 'ة', 1))
    return [v for v in out if v in lexique and v != n]

# ---- extraction des citations
tag = re.compile(r'<[^>]+>|&[a-z]+;|&#[0-9]+;')
orn = re.compile(r'﴿|﴾')
arabe_lettres = re.compile(r'[\u0621-\u064A]')

def extraire_citations(t):
    pos = [m.start() for m in orn.finditer(t)]
    return [t[pos[i]+1:pos[i+1]] for i in range(0, len(pos) - 1, 2)]

def nettoyer_capture(raw):
    t = tag.sub(' ', raw)
    t = t.replace('…', ' ').replace('..', ' ').strip()
    if not t:
        return None
    lettres = len(arabe_lettres.findall(t))
    if lettres < 6 or lettres < 0.6 * len(t.replace(' ', '')):
        return None
    return t

patches = []
for f in sorted(glob.glob(BOOKS)):
    d = json.load(open(f, encoding='utf-8'))
    slug = f.split('/')[-1][:-5]
    zones = [(l.get('docId'), c, l.get(c) or '') for l in d.get('lessons', []) for c in ('html', 'htmlFr')]
    for did, champ, t in zones:
        for raw in extraire_citations(t):
            q = nettoyer_capture(raw)
            if q is None:
                continue
            vocalise = bool(re.search(r'[\u064B-\u0652]', q))
            mots = re.findall(r'[\u0621-\u0671\u06D2\u06CC\u0640\u064B-\u065F\u0670]+', q)
            vus = set()
            for w in mots:
                n = norm_mot(w)
                if len(n) < 3 or n in vus:
                    continue
                vus.add(n)
                if n in lexique:
                    continue
                vs = variantes(n)
                if len(vs) == 1:
                    canon_n = vs[0]
                    forme = voc_unique.get(canon_n) if vocalise else lexique.get(canon_n)
                    if not forme:
                        forme = lexique.get(canon_n)
                    patches.append({
                        'livre': slug, 'docId': str(did), 'champ': champ,
                        'mot': w, 'normalise': n, 'canon_normalise': canon_n,
                        'remplacement': forme, 'vocalise': vocalise,
                        'citation': q[:120],
                    })
                elif len(vs) > 1:
                    patches.append({
                        'livre': slug, 'docId': str(did), 'champ': champ,
                        'mot': w, 'normalise': n, 'canon_normalise': vs,
                        'remplacement': None, 'vocalise': vocalise,
                        'citation': q[:120], 'ambigu': True,
                    })

n = collections.Counter((p['livre'], bool(p.get('ambigu'))) for p in patches)
print('mots à examiner :', len(patches))
par = collections.Counter(p['livre'] for p in patches if not p.get('ambigu'))
print('par livre (univoques) :')
for k, v in par.most_common():
    print(f'  {k}: {v}')
pairs = collections.Counter((p['mot'], p['remplacement'] or str(p['canon_normalise'])) for p in patches if not p.get('ambigu'))
print('\npaires mot → forme canon (fréquence) :')
for (m, r), c in pairs.most_common(30):
    print(f'  {m!r} → {r!r} ×{c}')
json.dump(patches, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('rapport :', OUT)
