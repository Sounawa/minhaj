#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Minhāj — R814 phase A : normalisation typographique du texte français (htmlFr)
sur tout le corpus (leçons + introductions), hors spans RTL et hors attributs.

Corrections appliquées :
  1. apostrophe droite ' → ’ (nœuds texte français uniquement)
  2. ʿayn/hamza en U+2019 → U+02BF (ʿ) / U+02BE (ʾ) — guidé par le vocabulaire
     du corpus : un jeton contenant ’ n'est réécrit que si la forme ʿ ou ʾ du
     MÊME jeton existe ailleurs dans le corpus (jetons établis sur le texte
     virtuel concaténé, donc à travers les frontières de nœuds et de balises) ;
     les jetons sans contrepartie sont laissés et consignés.
  3. espace / NBSP / &nbsp; avant ; : ! ? » → NNBSP U+202F ; après « → NNBSP
  4. séparateurs ***/** hérités → « — » (césure de vers) ; « … » pour
     mantiq-tanawi-1 et ulum-hadith-tanawi-1 (termes perdus / lacunes consignées)
  5. doubles espaces strictement inter-mots → espace simple

Invocations :
  python3 scripts/normalisation-r814.py --plan    # aperçu des comptes, rien n'écrit
  python3 scripts/normalisation-r814.py --run     # applique et écrit les JSON
"""
import json, os, re, sys

HOME = "/home/z/my-project/minhaj"
BOOKS = os.path.join(HOME, "content", "books")
NB = "\u202f"          # espace fine insécable
RSQ = "\u2019"         # ’ apostrophe courbée
AYN = "\u02bf"         # ʿ
HAM = "\u02be"         # ʾ
SEP_DASH = " — "       # césure de vers / apposition
SEP_DOT = " … "        # terme perdu / lacune consignée
BOOKS_DOT = {"mantiq-tanawi-1", "ulum-hadith-tanawi-1"}
RTL_SPAN = re.compile(r'<span[^>]*dir="rtl"[^>]*>.*?</span>', re.S)
TAG = re.compile(r'<[^>]+>')
# jetons de translittération : lettres latines étendues + demi-anneaux + ’
TOK = re.compile(r'[A-Za-z\u00c0-\u024f\u02bf\u02be\u2019]+(?:-[A-Za-z\u00c0-\u024f\u02bf\u02be\u2019]+)*')


def split_segments(html):
    """(kind, texte) : 'span' span RTL entier, 'tag' balise, 'text' nœud hors span.
    Indices absolus ; les spans couvrent leur contenu interne."""
    events = []
    for m in TAG.finditer(html):
        events.append((m.start(), m.end(), 'tag'))
    for m in RTL_SPAN.finditer(html):
        events.append((m.start(), m.end(), 'span'))
    events.sort(key=lambda e: (e[0], -(e[1] - e[0])))
    segs, pos = [], 0
    for s, e, kind in events:
        if s < pos:
            continue
        if s > pos:
            segs.append(('text', html[pos:s]))
        segs.append((kind, html[s:e]))
        pos = e
    if pos < len(html):
        segs.append(('text', html[pos:]))
    return segs


def text_nodes(html):
    return [t for k, t in split_segments(html) if k == 'text']


def load_all():
    data = {}
    docs = []   # (book, docId, obj, champ)
    for fn in sorted(os.listdir(BOOKS)):
        if not fn.endswith('.json'):
            continue
        d = json.load(open(os.path.join(BOOKS, fn), encoding='utf-8'))
        data[fn] = d
        bid = d['id']
        intro = d.get('intro') or {}
        if isinstance(intro, dict) and (intro.get('htmlFr') or '').strip():
            docs.append((bid, f'{bid}/intro({intro.get("docId")})', intro, 'htmlFr'))
        for l in d.get('lessons', []):
            if (l.get('htmlFr') or '').strip():
                docs.append((bid, f'{bid}/{l["docId"]}', l, 'htmlFr'))
    return data, docs


def virtualize(nodes):
    """Texte virtuel concaténé + bornes de chaque nœud."""
    parts, bounds, pos = [], [], 0
    for n in nodes:
        bounds.append((pos, pos + len(n)))
        parts.append(n)
        pos += len(n)
    return ''.join(parts), bounds


def tok_stream(virtual):
    for m in TOK.finditer(virtual):
        yield m.start(), m.end(), m.group(0)


def build_vocab(docs):
    """Vocabulaire ʿ/ʾ du corpus sur texte virtuel : jeton → (nb_ʿ, nb_ʾ)."""
    vocab = {}
    for _, _, obj, fld in docs:
        virtual, _ = virtualize(text_nodes(obj.get(fld) or ''))
        for _, _, tok in tok_stream(virtual):
            if AYN in tok:
                vocab.setdefault(tok, [0, 0])[0] += 1
            elif HAM in tok:
                vocab.setdefault(tok, [0, 0])[1] += 1
    return vocab


def build_mapping(docs, vocab):
    """Jeton ’ → forme ʿ/ʾ attestée. Retourne (mapping, ambigu, sans, comptes)."""
    counts = {}
    for _, _, obj, fld in docs:
        virtual, _ = virtualize(text_nodes(obj.get(fld) or ''))
        for _, _, tok in tok_stream(virtual):
            if RSQ in tok:
                counts[tok] = counts.get(tok, 0) + 1
    mapping, ambigu, sans = {}, [], []
    for tok in sorted(counts, key=lambda t: -counts[t]):
        c_ayn = vocab.get(tok.replace(RSQ, AYN), [0, 0])[0]
        c_ham = vocab.get(tok.replace(RSQ, HAM), [0, 0])[1]
        if c_ayn and c_ham:
            ambigu.append((tok, c_ayn, c_ham))
            mapping[tok] = tok.replace(RSQ, AYN) if c_ayn >= c_ham else tok.replace(RSQ, HAM)
        elif c_ayn:
            mapping[tok] = tok.replace(RSQ, AYN)
        elif c_ham:
            mapping[tok] = tok.replace(RSQ, HAM)
        else:
            sans.append((tok, counts[tok]))
    return mapping, ambigu, sans, counts


def apply_mapping(nodes, mapping, stats, bid):
    """Réécrit les jetons mappés à travers les nœuds. Chaque édition est répartie
    au prorata entre les nœuds qu'elle traverse (le remplacement est découpé)."""
    if not mapping:
        return nodes
    virtual, bounds = virtualize(nodes)
    edits = []   # (vstart, vend, remplacement)
    for s, e, tok in tok_stream(virtual):
        if RSQ in tok and tok in mapping:
            edits.append((s, e, mapping[tok]))
    if not edits:
        return nodes
    stats.setdefault(bid, {})['ayn_map'] = stats[bid].get('ayn_map', 0) + len(edits)
    out = list(nodes)
    for i, (bs, be) in enumerate(bounds):
        cur = out[i]
        inside = [(s, e, rep) for s, e, rep in edits if s < be and e > bs]
        for s, e, rep in sorted(inside, reverse=True):
            s_loc = max(s, bs) - bs          # début de la part du nœud
            e_loc = min(e, be) - bs          # fin de la part du nœud
            rep_part = rep[max(s, bs) - s : min(e, be) - s]
            cur = cur[:s_loc] + rep_part + cur[e_loc:]
        out[i] = cur
    # garde-fou : la longueur virtuelle doit correspondre exactement aux éditions
    expected = len(virtual) + sum(len(rep) - (e - s) for s, e, rep in edits)
    actual = sum(len(n) for n in out)
    if actual != expected:
        raise RuntimeError(f'{bid} : longueur virtuelle inattendue après mapping '
                           f'({actual} ≠ {expected}) — abandon sans écriture')
    return out


def fix_node(node, bid, stats):
    out = node
    n = out.count("'")
    if n:
        out = out.replace("'", RSQ)
        stats[bid]['apos'] += n
    out, k = re.subn(r'[ \u00a0]+(?=[;:!?»])', NB, out)
    if k:
        stats[bid]['nnbsp'] += k
    out, k = re.subn(r'&nbsp;(?=[;:!?»])', NB, out)
    if k:
        stats[bid]['nnbsp'] += k
    out, k = re.subn(r'«[ \u00a0]+', '«' + NB, out)
    if k:
        stats[bid]['nnbsp_ouv'] += k
    out, k = re.subn(r'«&nbsp;', '«' + NB, out)
    if k:
        stats[bid]['nnbsp_ouv'] += k
    sep = SEP_DOT if bid in BOOKS_DOT else SEP_DASH
    out, k = re.subn(r'(?<!\*)\*{2,3}(?!\*)', sep, out)
    if k:
        stats[bid]['sep'] += k
    out, k = re.subn(r'\*{2,}', sep, out)
    if k:
        stats[bid]['sep'] += k
    out, k = re.subn(r'(?<=\S) {2,}(?=\S)', ' ', out)
    if k:
        stats[bid]['dbl'] += k
    return out


KEYS = ('apos', 'ayn_map', 'nnbsp', 'nnbsp_ouv', 'sep', 'dbl')


def process(mode):
    data, docs = load_all()
    print(f'docs htmlFr : {len(docs)}')
    stats = {}
    mapping, ambigu, sans, counts = {}, [], [], {}
    if mode == 'run':
        vocab = build_vocab(docs)
        mapping, ambigu, sans, counts = build_mapping(docs, vocab)
        print(f'vocabulaire ʿ/ʾ : {len(vocab)} jetons ; mapping ’→ʿ/ʾ : {len(mapping)} jetons '
              f'({sum(counts.get(t, 0) for t in mapping)} occurrences)')
        print(f'ambigus (ʿ ET ʾ attestés, fréquence départagée) : {len(ambigu)}')
        for tok, ca, ch in ambigu[:10]:
            print(f'   {tok!r} : ʿ={ca} ʾ={ch} → {mapping[tok]!r}')
        print(f'sans contrepartie (laissés, à relecture) : {len(sans)} '
              f'({sum(n for _, n in sans)} occurrences)')
        for tok, n in sans[:30]:
            print(f'   {tok!r} ×{n}')

    changed_docs = 0
    for bid, did, obj, fld in docs:
        html = obj.get(fld) or ''
        nodes = text_nodes(html)
        stats.setdefault(bid, {k: 0 for k in KEYS})
        if mode != 'run':
            for n in nodes:
                fix_node(n, bid, stats)
            continue
        # run : 1) ’ droites + NNBSP + *** + doubles espaces par nœud
        new_nodes = [fix_node(n, bid, stats) for n in nodes]
        # 2) mapping ʿ/ʾ à travers les nœuds (sur le texte mis à jour)
        try:
            new_nodes = apply_mapping(new_nodes, mapping, stats, bid)
        except Exception as exc:
            print(f'⚠︎ {did} : mapping abandonné ({exc}) — document inchangé')
            continue
        if new_nodes != nodes:
            # réassembler : remplacer chaque nœud texte dans l'ordre du html
            segs = split_segments(html)
            it = iter(new_nodes)
            out = []
            for kind, txt in segs:
                out.append(next(it) if kind == 'text' else txt)
            obj[fld] = ''.join(out)
            changed_docs += 1

    total = {}
    for bid, s in stats.items():
        for k, v in s.items():
            total[k] = total.get(k, 0) + v
    print('\n=== COMPTES PAR TYPE ===')
    for k in KEYS:
        print(f'{k:12s} : {total.get(k, 0)}')
    print(f'livres touchés : {len(stats)}')
    if mode == 'run':
        print(f'docs modifiés : {changed_docs}')
        for fn, d in data.items():
            path = os.path.join(BOOKS, fn)
            tmp = path + '.tmp'
            with open(tmp, 'w', encoding='utf-8') as fh:
                json.dump(d, fh, ensure_ascii=False, indent=2)
                fh.write('\n')
            os.replace(tmp, path)
        print(f'{len(data)} JSON réécrits (indent=2, ensure_ascii=False)')

    print('\n=== SONDAGES 623/624 (rasm-wa-dabt-5ep) ===')
    d = data.get('rasm-wa-dabt-5ep.json')
    if d:
        for l in d['lessons']:
            if l['docId'] in ('pdf-mut23h39-623', 'pdf-mut23h39-624'):
                t = ' '.join(text_nodes(l['htmlFr']))
                i = t.find('Nāzi')
                j = t.find('iyān')
                print(f"  {l['docId']} Nāzi: {t[max(0,i-40):i+40]!r}")
                print(f"  {l['docId']} iyān: {t[max(0,j-40):j+40]!r}")


if __name__ == '__main__':
    mode = 'run' if '--run' in sys.argv else 'plan'
    print(f'=== normalisation R814 phase A — mode {mode} ===')
    process(mode)
