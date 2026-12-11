#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Minhāj — audit Warš des citations coraniques du corpus (canon obligatoire).

Canon : interne/quran-warsh.json — muṣḥaf Warš extrait de mushaf-mauri
(mushaf.ma ; indexMuhammadi comme table sourate/verset — la table de l'app).
Chaque citation ﴿ ﴾ du corpus est alignée sur le canon Warš ; le Ḥafṣ
(scripts-translate/quran-cache.json) sert uniquement à identifier les
citations écrites à la Ḥafṣ-style.

Buckets :
- conforme    : sim_w ≥ 0.95 (déjà Warš)
- a_convertir : 0.80 ≤ sim_w < 0.95 (lettres à aligner sur le rasm Warš)
  OU sim_h ≥ 0.95 (verbatim Ḥafṣ → orthographe à convertir)
- hors        : sim_w < 0.80 et sim_h < 0.95 — ornements non coraniques,
  consignes de provenance, abréviations d'auteurs (triage manuel R829)
Sortie : interne/audit-warsh.json + résumé console.
"""
import json, re, glob, collections, difflib

CANON_W = '/home/z/my-project/minhaj/interne/quran-warsh.json'
CANON_H = '/home/z/my-project/minhaj/scripts-translate/quran-cache.json'
BOOKS = '/home/z/my-project/minhaj/content/books/*.json'
OUT = '/home/z/my-project/minhaj/interne/audit-warsh.json'
SEUIL_CONF = 0.95
SEUIL_CONV = 0.80

def normaliser(t):
    # plis de lettres hors plage avant le filtre
    t = t.replace('\u06D2', 'ي').replace('\u06CC', 'ي')   # yeh barree / farsi → ي
    t = t.replace('ٱ', 'ا').replace('\u0670', 'ا')
    t = t.replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ء', 'ا')
    t = re.sub(r'[^\u0621-\u064A]', '', t)
    t = t.replace('ى', 'ي').replace('ة', 'ه')
    t = re.sub('ا+', 'ا', t)
    return t

def nettoyer_mushaf(t):
    """muṣḥaf vocalisé → présentation conventionnelle : wasla اِ۬→ٱ, tatweel
    et signes muṣḥaf (iṣbāʿ, stops) retirés, ornements ﴿n﴾ retirés."""
    t = re.sub(r'ا[َُِ]?[\u06D6-\u06ED\u06DF-\u06E8]+', 'ٱ', t)
    t = re.sub(r'[\u06D6-\u06ED\u06DF-\u06E8]', '', t)     # stops/iṣbāʿ restants
    t = t.replace('\u0640', '')                             # tatweel
    t = re.sub(r'﴿[^﴾]*﴾|﴾[^﴿]*﴿', ' ', t)                  # numéros de versets
    return re.sub(r'\s+', ' ', t).strip()

# canons
W = json.load(open(CANON_W, encoding='utf-8'))
H = json.load(open(CANON_H, encoding='utf-8'))
w_str = {int(s): normaliser(' '.join(x[2] for x in b['ayat'])) for s, b in W.items()}
w_voc = {int(s): [nettoyer_mushaf(x[1]) for x in b['ayat']] for s, b in W.items()}
h_str = {}
for s, b in H.items():
    h_str[int(s)] = normaliser(' '.join(t for n, t in b['ar']))

def build_index(strings):
    idx = collections.defaultdict(set)
    for s, ns in strings.items():
        for i in range(len(ns) - 4):
            idx[ns[i:i+5]].add(s)
    return idx

idx_w, idx_h = build_index(w_str), build_index(h_str)

def aligner(nq, strings, idx):
    cand = collections.Counter()
    pas = max(1, (len(nq) - 4) // 8 or 1)
    for i in range(0, max(1, len(nq) - 4), pas):
        for s in idx.get(nq[i:i+5], ()):
            cand[s] += 1
    ms, score, pos = None, 0.0, 0
    for s, _ in cand.most_common(6):
        ns = strings[s]
        j2 = ns.find(nq)
        if j2 >= 0:
            return 1.0, s, j2
        cands = []
        pas2 = max(1, (len(nq) - 4) // 10 or 1)
        for i in range(0, max(1, len(nq) - 4), pas2):
            for m in re.finditer(re.escape(nq[i:i+5]), ns):
                cands.append(max(0, m.start() - i))
            if len(cands) > 40:
                break
        for j in set(cands):
            r = difflib.SequenceMatcher(None, nq, ns[j:j + len(nq) + 25]).ratio()
            if r > score:
                ms, score, pos = s, r, j
    return score, ms, pos

# extraction des citations (deux conventions d'ornements, purge HTML)
tag = re.compile(r'<[^>]+>|&[a-z]+;|&#[0-9]+;')
orn = re.compile(r'﴿|﴾')
arabe_lettres = re.compile(r'[\u0621-\u064A]')

def extraire_citations(t):
    pos = [(m.start()) for m in orn.finditer(t)]
    return [t[pos[i]+1:pos[i+1]] for i in range(0, len(pos) - 1, 2)]

def nettoyer_capture(raw):
    t = tag.sub(' ', raw)
    t = t.replace('…', ' ').strip()
    if not t:
        return None
    lettres = len(arabe_lettres.findall(t))
    if lettres < 6 or lettres < 0.6 * len(t.replace(' ', '')):
        return None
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
            sw, s_w, pos_w = aligner(nq, w_str, idx_w)
            sh, s_h, _ = aligner(nq, h_str, idx_h)
            if sw >= SEUIL_CONF or sh >= SEUIL_CONF:
                cat = 'conforme' if sw >= SEUIL_CONF else 'a_convertir'
            elif sw >= SEUIL_CONV or sh >= SEUIL_CONV:
                cat = 'a_convertir'
            else:
                cat = 'hors'
            frag = ''
            if s_w is not None and sw >= SEUIL_CONV:
                # fenêtre muṣḥaf vocalisée correspondant à la position
                ns = w_str[s_w]
                # retrouve l'āyah contenant pos_w
                acc = 0
                for k, xs in enumerate(w_str[s_w].split('\0')):
                    pass
                frag = '(fenêtre posée au patch)'
            resultats.append({
                'livre': slug, 'docId': str(did), 'champ': champ, 'citation': q,
                'sim_w': round(sw, 3), 'sourate_w': s_w, 'sim_h': round(sh, 3), 'sourate_h': s_h,
                'categorie': cat,
            })

n = collections.Counter(r['categorie'] for r in resultats)
print('citations :', len(resultats), '|', dict(n))
par = collections.Counter(r['livre'] for r in resultats if r['categorie'] != 'conforme')
print('non-conformes par livre :')
for k, v in par.most_common():
    print(f'  {k}: {v}')
json.dump(resultats, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('rapport :', OUT)
print('\n— échantillon a_convertir :')
for r in [x for x in resultats if x['categorie'] == 'a_convertir'][:12]:
    print(f"  [{r['sourate_w']}] w={r['sim_w']} h={r['sim_h']} ({r['livre']}/{r['docId']}/{r['champ']})")
    print(f"    {r['citation'][:110]!r}")
