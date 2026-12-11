#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Minhāj — vérification mécanique des versets coraniques cités dans le corpus (v2).

Alignement par fenêtre de sourate : chaque citation entre ornements ﴿ ﴾ est
localisée dans la chaîne normalisée de sa sourate (ancres n-grammes internes →
fenêtre locale → ratio difflib). Une citation verbatim atteint ≥ 0,95.

ATTENTION — un score bas n'est PAS une faute automatiquement :
- le cache (Tanzil) est en Ḥafṣ, le corpus cite souvent en Warš (canon des
  écoles marocaines) — p. ex. 18:10 Warš « وَرْبَطْنَا عَلَىٰ قُلُوبِهِمْ إِذْ
  قَامُوا » n'existe pas dans le Ḥafṣ ;
- le rasm uthmani du cache épelle صَلَوٰة là où les leçons écrivent صَلَاة ;
- les ornements ﴿ ﴾ servent aussi aux phrases du livre lui-même (objectifs,
  consignes de transcription, citations abrégées d'Ibn ʿAṭiyya…) ;
- les lectures illisibles (zoom/bande/couche) sont CONSIGNÉES dans le htmlFr
  comme provenance, à côté du verset retenu au canon — elles sont destinées
  à rester illisibles.

Un score < 0,85 appelle donc un TRIAGE manuel (comme fait à R829) : il a
confirmé que la traduction livrée ne porte aucun verset déformé. Sortie :
interne/audit-versets.json. --patcher : remplacement canon des citations
déformées identifiables (sim ≥ 0,80) — à n'employer qu'après triage.
"""
import json, re, glob, sys, collections, difflib

CACHE = '/home/z/my-project/minhaj/scripts-translate/quran-cache.json'
BOOKS = '/home/z/my-project/minhaj/content/books/*.json'
OUT = '/home/z/my-project/minhaj/interne/audit-versets.json'
SEUIL = 0.85          # sous cette similarité, la citation est « déformée »
SEUIL_PATCH = 0.80

def normaliser(t):
    # plis d'abord : ٱ (U+0671) et ٰ (U+0670) sont HORS de la plage 0621-064A
    # et seraient supprimés par le filtre de lettres s'ils n'étaient pas pliés
    t = t.replace('ٱ', 'ا').replace('\u0670', 'ا')
    t = t.replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ء', 'ا')
    t = re.sub(r'[^\u0621-\u064A]', '', t)
    t = t.replace('ى', 'ي').replace('ة', 'ه')
    t = re.sub('ا+', 'ا', t)  # effondrement des suites d'alefs (آ = ءا dans le cache)
    return t

cache = json.load(open(CACHE, encoding='utf-8'))
sourate_str, sourate_brut, index = {}, {}, collections.defaultdict(set)
for s, b in cache.items():
    brut = ' '.join(txt for n, txt in b['ar'])
    sourate_brut[int(s)] = brut
    ns = normaliser(brut)
    sourate_str[int(s)] = ns
    for i in range(len(ns) - 4):
        index[ns[i:i+5]].add(int(s))
print(f'canon : {sum(len(v) for v in sourate_str.values())} caractères normalisés en 114 sourates')

def meilleur_alignement(nq, s):
    """(score, début_fenêtre) de la meilleure fenêtre de nq dans la sourate s."""
    ns = sourate_str[s]
    if not nq:
        return 0.0, 0
    pos = ns.find(nq)
    if pos >= 0:
        return 1.0, pos
    # ancres : tous les 5-grammes échantillonnés de la citation (interne inclus)
    # — une citation dont UN mot diffère du canon garde ses autres ancres
    cands = []
    pas = max(1, (len(nq) - 4) // 10 or 1)
    for i in range(0, max(1, len(nq) - 4), pas):
        ancre = nq[i:i+5]
        for m in re.finditer(re.escape(ancre), ns):
            cands.append(max(0, m.start() - i))   # position estimée du début de nq
        if len(cands) > 40:
            break
    if not cands:
        return 0.0, 0
    best, best_j = 0.0, 0
    for j in set(cands):
        fen = ns[j:j + len(nq) + 25]
        r = difflib.SequenceMatcher(None, nq, fen).ratio()
        if r > best:
            best, best_j = r, j
    return best, best_j

# extraction : appariement alterné des ornements — dans chaque champ, le
# premier ornement rencontré ouvre, le suivant ferme (jamais imbriqués) ;
# le corpus mélange les conventions ﴿…﴾ et ﴾…﴿ selon les livres
tag = re.compile(r'<[^>]+>|&[a-z]+;|&#[0-9]+;')
orn = re.compile(r'﴿|﴾')
arabe_lettres = re.compile(r'[\u0621-\u064A]')

def extraire_citations(t):
    pos = [(m.start(), m.group(0)) for m in orn.finditer(t)]
    out = []
    i = 0
    while i + 1 < len(pos):
        a, b = pos[i], pos[i+1]
        raw = t[a[0]+1:b[0]]
        out.append(raw)
        i += 2
    return out

def nettoyer_capture(raw):
    t = tag.sub(' ', raw)
    t = t.replace('…', ' ').strip()
    if not t:
        return None
    lettres = len(arabe_lettres.findall(t))
    if lettres < 6 or lettres < 0.6 * len(t.replace(' ', '')):
        return None   # pas une citation coranique (texte entre guillemets, markup…)
    return t
resultats = []
for f in sorted(glob.glob(BOOKS)):
    d = json.load(open(f, encoding='utf-8'))
    slug = f.split('/')[-1][:-5]
    zones = [(l.get('docId'), c, l.get(c) or '') for l in d.get('lessons', []) for c in ('html', 'htmlFr')]
    for did, champ, t in zones:
        for raw in extraire_citations(t):
            q = nettoyer_capture(raw)
            if q is None:
                continue
            nq = normaliser(q)
            if len(nq) < 6:
                continue
            cand = collections.Counter()
            for i in range(0, max(1, len(nq) - 4), max(1, (len(nq) - 4) // 8 or 1)):
                for s in index.get(nq[i:i+5], ()):
                    cand[s] += 1
            meilleur_s, score, pos = None, 0.0, 0
            for s, _ in cand.most_common(6):
                r, j = meilleur_alignement(nq, s)
                if r > score:
                    meilleur_s, score, pos = s, r, j
            resultats.append({
                'livre': slug, 'docId': str(did), 'champ': champ, 'citation': q,
                'canon': f'{meilleur_s}' if meilleur_s else None,
                'sim': round(score, 3), 'corrompue': meilleur_s is None or score < SEUIL,
            })

n_cor = sum(1 for r in resultats if r['corrompue'])
print(f'citations : {len(resultats)} | déformées (sim < {SEUIL}) : {n_cor}')
par_livre = collections.Counter(r['livre'] for r in resultats if r['corrompue'])
for k, v in par_livre.most_common():
    print(f'  {k}: {v}')
distrib = collections.Counter()
for r in resultats:
    distrib['≥0.95' if r['sim'] >= 0.95 else '0.85-0.95' if r['sim'] >= SEUIL else '0.6-0.85' if r['sim'] >= 0.6 else '<0.6'] += 1
print('distribution :', dict(distrib))

json.dump(resultats, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('rapport :', OUT)

if '--patcher' in sys.argv:
    corr = [r for r in resultats if r['corrompue'] and r['sim'] >= SEUIL_PATCH and r['canon']]
    print(f'patch candidats (sim ≥ {SEUIL_PATCH}) : {len(corr)}')
    for f in sorted(glob.glob(BOOKS)):
        d = json.load(open(f, encoding='utf-8'))
        slug = f.split('/')[-1][:-5]
        if slug not in {r['livre'] for r in corr}:
            continue
        change = False
        for l in d.get('lessons', []):
            for c in ('html', 'htmlFr'):
                t = l.get(c) or ''
                t0 = t
                for r in corr:
                    if r['livre'] != slug or str(l.get('docId')) != r['docId'] or c != r['champ'] or 'patch' in r:
                        continue
                    s = int(r['canon'])
                    nq = normaliser(r['citation'])
                    score, j = meilleur_alignement(nq, s)
                    if score < SEUIL_PATCH:
                        continue
                    # fenêtre canon brute couvrant l'alignement : délimite par bornes de mots
                    ns = sourate_str[s]
                    fin_n = j + len(nq)
                    # étend aux bornes de versets (espaces du texte brut)
                    brut = sourate_brut[s]
                    # retrouve le fragment brut : on prend les mots du brut dont le cumul normalisé couvre [j, fin_n]
                    mots = brut.split(' ')
                    cum, dej, de_mots, fin_mots = 0, 0, 0, 0
                    k = 0
                    while k < len(mots):
                        lm = len(normaliser(mots[k]))
                        if cum >= j and de_mots == 0 and (cum + lm) > j:
                            de_mots = k
                        if cum + lm >= fin_n:
                            fin_mots = k + 1
                            break
                        cum += lm
                        k += 1
                    fragment = ' '.join(mots[de_mots:fin_mots]).strip()
                    if len(normaliser(fragment)) < len(nq) * 0.5:
                        continue
                    cite = '﴾' + r['citation'] + '﴿'
                    neuf = '﴾' + fragment + '﴿'
                    if cite in t:
                        t = t.replace(cite, neuf)
                        r['patch'] = fragment
                        change = True
                if t != t0:
                    l[c] = t
        if change:
            open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
            print('patché :', slug)
    json.dump(resultats, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('patchs consignés dans', OUT)
