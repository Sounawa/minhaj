#!/usr/bin/env python3
# R874-v4 — audit exhaustif indépendant (final) : paires mot à mot, contiguïté,
# articles assimilés avec digraphes, span-parens fix, guillemets tirets, G par scan équilibré,
# CONF par livre (5ep/6ep), whitelist résidu R873, KNOWN_TRANS éligible.
import json, re, sys
from pathlib import Path
from collections import defaultdict, Counter

ROOT = Path('/home/z/my-project/minhaj-repo')
BOOKS = ROOT / 'content' / 'books'
COMMS = ROOT / 'content' / 'commentaires'
OUT = Path('/home/z/my-project/work/r874')
OUT.mkdir(parents=True, exist_ok=True)

AR = re.compile(r'[\u0600-\u06FF\u0750-\u077F]')
HARAKAT = re.compile(r'[\u064B-\u0655\u0670\u0640]')
AR_ONLY = re.compile(r'[^\u0600-\u06FF\u0750-\u077F]+')
SPAN = re.compile(r'<span[^>]*dir="rtl"[^>]*>(.*?)</span>', re.S)
WORD = re.compile(r"[A-Za-z\u00C0-\u00FF\u0100-\u017F\u1E00-\u1EFF\u02BCʾʿ\-]+")
DIAC_TRANS = set('āīūṭḍṣšḥẓʾʿṯḏḫǧĀĪŪṬḌṢŠḤẒṮḎḪǦ')
PH = '\x01'
DASH = '\u2014'
SPACES = ' \t\n\u00A0\u202F\u2009\u200A\u2007\u2060'
CONTIG = set(' \t\n\u00A0\u202F()')

FRENCH = set('''le la les un une des de du au aux à et ou mais donc or ni car que qui quoi dont où ce cet cette ces
son sa ses leur leurs mon ma mes ton ta tes notre nos votre vos il elle ils elles je tu nous vous on y en
dans pour par sur sous avec sans chez vers est sont était étaient été être avoir ont avait avaient
plus moins très bien tout tous toute toutes même aussi comme ainsi alors ensuite puis enfin quand
lorsque si parce pourquoi comment combien quel quelle quels quelles cela ceci ça lui eux se sa
dit dite faire fait in après as es est ses nos vos tes avant entre selon depuis pendant général première deuxième troisième
point points chapitre section page pages exemple exemples mot mots phrase phrases sens terme termes
règle règles méthode méthodes verset versets sourate sourates hadith hadiths partie parties
l'a l'on d'un d'une qu'il qu'elle n'est c'est s'il s'agit peut être cited dite meme
part parts numéro numéros table tables cellule cellules total totals ligne lignes
deux trois quatre cinq six sept huit neuf dix fois Dieu dieu thèmes thème sujets sujet
manuel manuels commentaire commentaires texte textes matière matières notions notion
titre titres auteur auteurs éditeur édition éditions tome tomes volume volumes
page pages suivante suivantes précédente précédentes'''.split())

ACC_FR = set('éèêëàâçîïôûüœæÉÈÊËÀÂÇÎÏÔÛÜŒÆ')
TR_DIGRAPH = {'kh': 'خ', 'sh': 'ش', 'ch': 'ش', 'gh': 'غ', 'th': 'ث', 'dh': 'ذ'}
TR_LETTER = {'ḥ': 'ح', 'ṣ': 'ص', 'ḍ': 'ض', 'ṭ': 'ط', 'ẓ': 'ظ', 'ʿ': 'ع', 'ʾ': 'H', 'ʼ': 'H',
             'ṯ': 'ث', 'ḏ': 'ذ', 'ḫ': 'خ', 'š': 'ش', 'ǧ': 'ج',
             'ā': 'ا', 'ī': 'ي', 'ū': 'و', 'á': 'ا', 'à': 'ا', 'â': 'ا', 'î': 'ي', 'ô': 'و',
             'b': 'ب', 't': 'ت', 'j': 'ج', 'd': 'د', 'r': 'ر', 'z': 'ز', 's': 'س', 'f': 'ف',
             'q': 'ق', 'k': 'ك', 'l': 'ل', 'm': 'م', 'n': 'ن', 'h': 'ه', 'w': 'و', 'y': 'ي', 'g': 'غ'}
AR_LETTER = {'ا': 'ا', 'أ': 'H', 'إ': 'H', 'آ': 'H', 'ء': 'H', 'ؤ': 'H', 'ئ': 'H', 'ٱ': 'ا',
             'ب': 'ب', 'ت': 'ت', 'ة': 'ت', 'ث': 'ث', 'ج': 'ج', 'ح': 'ح', 'خ': 'خ', 'د': 'د',
             'ذ': 'ذ', 'ر': 'ر', 'ز': 'ز', 'س': 'س', 'ش': 'ش', 'ص': 'ص', 'ض': 'ض', 'ط': 'ط',
             'ظ': 'ظ', 'ع': 'ع', 'غ': 'غ', 'ف': 'ف', 'ق': 'ق', 'ك': 'ك', 'ل': 'ل', 'م': 'م',
             'ن': 'ن', 'ه': 'ه', 'و': 'و', 'ي': 'ي', 'ى': 'ا'}
CONF_BASE = {frozenset('ثخ'), frozenset('هح'), frozenset('ذظ')}
CONF_5EP = CONF_BASE | {frozenset('Hع')}
# lettres solaires pour l'article assimilé (avec digraphes)
RE_ART = re.compile(r'^a(l|t|th|d|dh|r|z|s|sh|ṣ|ḍ|ẓ|ṭ|n)-(.+)$')

def eligible_translit(w):
    if has_diac(w):
        return True
    if any(c in ACC_FR for c in w):
        return False
    return True

def tr_skeleton(word):
    raw = word.replace('\u02BC', 'ʾ').replace('\u2019', '').replace("'", '').lower()
    m = RE_ART.match(raw)
    base = m.group(2) if m else raw
    if base.startswith('l-') and len(base) > 3:
        base = base[2:]
    import re as _re2
    base = _re2.sub('([\u0101\u012B\u016B])-', '\\1\u02BE'.replace('\u02BE', chr(0x02BE)), base)
    base = base.replace('-', ' ')
    out, i = [], 0
    while i < len(base):
        two = base[i:i+2]
        if two in TR_DIGRAPH:
            out.append(TR_DIGRAPH[two]); i += 2; continue
        c = base[i]
        if c in TR_LETTER:
            out.append(TR_LETTER[c])
        elif c in 'aeiuéèêëoô':
            pass
        elif c == ' ':
            pass
        elif c == 'c':
            out.append('ك')
        elif c in 'pvx':
            out.append('X')
        else:
            out.append('?')
        i += 1
    if base.endswith('t') and len(base) > 3 and base[-2] in 'aeiouéèê':
        if out and out[-1] == 'ت':
            out.pop()
    return out

SHADDA = chr(0x651)

def _expand_shadda(t):
    out = []
    for c in t:
        if c == SHADDA and out:
            out.append(out[-1])
        else:
            out.append(c)
    return ''.join(out)


def ar_skeleton(ar, strip_art, drop_alef=False, conf=None):
    conf = conf or CONF_BASE
    s = AR_ONLY.sub('', _expand_shadda(ar).replace('ﷲ', 'الله'))
    s = HARAKAT.sub('', s)
    out = [AR_LETTER[c] for c in s if c in AR_LETTER]
    if out and out[-1] == 'ت' and s.endswith('ة'):
        out.pop()
    if strip_art and len(out) >= 2 and out[0] == 'ا' and out[1] == 'ل':
        out = out[2:]
        if out and out[0] == 'H':
            out = out[1:]
        elif drop_alef and out and out[0] == 'ا':
            out = out[1:]
    elif drop_alef and out and out[0] == 'ا':
        out = out[1:]
    if out and out[0] == 'H':
        out = out[1:]
    return out

def collapse(seq):
    r = []
    for c in seq:
        if r and r[-1] == c:
            continue
        r.append(c)
    return r

def _match(a, b, conf):
    if len(a) != len(b):
        return False
    for i, (x, y) in enumerate(zip(a, b)):
        if x == y or x == '?' or y == '?' or frozenset((x, y)) in conf:
            continue
        # tanwīn final : -an/-in/-un du translit <-> alif du rasm (nūran <-> نورا)
        if i == len(a) - 1 and frozenset((x, y)) == frozenset('نا'):
            continue
        return False
    return True

def _match_part(tr, ar, conf):
    tsk = collapse(tr_skeleton(tr))
    for art in (False, True):
        for da in (False, True):
            if _match(tsk, collapse(ar_skeleton(ar, art, da, conf)), conf):
                return True
    return False

def tr_variants(word):
    """variantes squelette translit : hamza/voyelles muettes, digraphes fendus, marbūṭa, a initial."""
    base = tr_skeleton(word)
    raw = word.replace(chr(0x2BC), 'ʾ').lower().replace(chr(0x2019), '').replace("'", '')
    stems = [base, collapse(base)]
    variants = []
    for stem in stems:
        variants.append(tuple(stem))
        for k3, c in enumerate(stem):
            if c == 'H' or c == 'ا':
                variants.append(tuple(collapse(stem[:k3] + stem[k3+1:])))
        if stem and stem[-1] == 'ت':
            variants.append(tuple(collapse(stem[:-1])))
        # pluriel français -s sur un translit (ḥadīths <-> حديث)
        if raw.endswith('s') and stem and stem[-1] == 'س':
            variants.append(tuple(collapse(stem[:-1])))
        # h final = tāʾ marbūṭa (sunnah <-> سنة)
        if raw.endswith('h') and stem and stem[-1] == 'ه':
            variants.append(tuple(collapse(stem[:-1])))
        if raw.startswith('a') and len(raw) > 2 and raw[1] not in 'aeiu':
            variants.append(tuple(collapse(('ا',) + tuple(stem))))
    # digraphes fendus (Tashīl <-> التسهيل)
    alt = {'sh': ('س', 'ه'), 'th': ('ت', 'ه'), 'kh': ('ك', 'ه'), 'ch': ('س', 'ه'), 'dh': ('د', 'ه')}
    for dg, parts in alt.items():
        if dg in raw:
            m2 = RE_ART.match(raw)
            base2 = m2.group(2) if m2 else raw
            if base2.startswith('l-') and len(base2) > 3:
                base2 = base2[2:]
            base2 = base2.replace('-', ' ')
            sk, k2 = [], 0
            while k2 < len(base2):
                two = base2[k2:k2+2]
                if two in TR_DIGRAPH:
                    sk.extend(parts if two == dg else [TR_DIGRAPH[two]])
                    k2 += 2
                    continue
                c = base2[k2]
                if c in TR_LETTER:
                    sk.append(TR_LETTER[c])
                elif c in 'aeiuéèêëoô ':
                    pass
                elif c == 'c':
                    sk.append('ك')
                else:
                    sk.append('?')
                k2 += 1
            variants.append(tuple(collapse(sk)))
            break
    return list(dict.fromkeys(variants))


def ar_variants(arabic, conf):
    """variantes squelette arabe : article, siège initial, alif muet, marbūṭa, assimilation li/bi."""
    variants = []
    for art in (False, True):
        for da in (False, True):
            base = ar_skeleton(arabic, art, da, conf)
            for b in (base, collapse(base)):
                if not b:
                    continue
                variants.append(tuple(b))
                # alif final muet (subjonctif) après و/ي/ا
                if len(b) >= 2 and b[-1] == 'ا' and b[-2] in ('و', 'ي', 'ا'):
                    variants.append(tuple(b[:-1]))
                # marbūṭa / tāʾ final facultatif
                if b and b[-1] == 'ت':
                    variants.append(tuple(b[:-1]))
                # hamza final facultatif (ʿAṭā <-> عطاء)
                if b and b[-1] == 'H':
                    variants.append(tuple(b[:-1]))
                # li-/bi- assimilés : double lām initiale, puis siège H voisin
                if len(b) >= 2 and b[0] == 'ل' and b[1] == 'ل':
                    b2 = b[1:]
                    variants.append(tuple(b2))
                    if len(b2) >= 2 and b2[1] == 'H':
                        variants.append(tuple(b2[:1] + b2[2:]))
                    if len(b2) >= 3 and b2[1] == 'ل' and b2[2] == 'H':
                        variants.append(tuple(b2[:2] + b2[3:]))
                # siège de hamza en position 1 (wa-ayyāmihi <-> وأيامه, li-aḥkām <-> لأحكام)
                if len(b) >= 2 and b[1] == 'H':
                    variants.append(tuple(b[:1] + b[2:]))
                # voyelle longue en position 1 (wa-l-tanwīr <-> والتنوير, bi-llāhi <-> بالله)
                if len(b) >= 2 and b[1] in ('ا', 'ي', 'و'):
                    variants.append(tuple(b[:1] + b[2:]))
                # cluster الله joint (ʿAbdallāh <-> عبد الله) : l'alif de الله est un seat
                for k4 in range(len(b) - 2):
                    if b[k4] == 'ا' and b[k4+1] == 'ل' and b[k4+2] == 'ل' and k4 > 0 and b[k4-1] not in ('ا', 'ي', 'و'):
                        variants.append(tuple(b[:k4] + b[k4+1:]))
                # siège de hamza avec voyelle longue adjacente (رؤوس)
                for k3, c in enumerate(b):
                    if c == 'H' and 0 < k3 < len(b) - 1:
                        if b[k3-1] in ('ا', 'ي', 'و'):
                            variants.append(tuple(collapse(b[:k3-1] + b[k3:])))
                        if b[k3+1] in ('ا', 'ي', 'و'):
                            variants.append(tuple(collapse(b[:k3+1] + b[k3+2:])))
    return list(dict.fromkeys(variants))


def _match_part2(tr_word, ar_word, conf):
    for tv in tr_variants(tr_word):
        for av in ar_variants(ar_word, conf):
            if _match(list(tv), list(av), conf):
                return True
    return False


def pair_ok(translit, arabic, conf=None):
    conf = conf or CONF_BASE
    # noms de lettres (Ṭā-Hā <-> طه, dād <-> ض) : ar 1-2 lettres
    ar_only = re.sub(r'[^\u0600-\u06FF ]+', '', arabic).strip()
    if ar_only and len(ar_only.split()) == 1:
        ask = collapse(ar_skeleton(ar_only, True, conf=conf))
        if len(ask) <= 2:
            base = collapse(tr_skeleton(translit))
            stripped = [c for c in base if c not in ('ا', 'ي', 'و', 'H')]
            if stripped == ask or base == ask or collapse(stripped) == ask:
                return True
    tr_parts = [p for p in translit.split() if p]
    ar_parts = [p for p in arabic.split() if p]
    if len(tr_parts) == 1 and len(ar_parts) > 1 and '-' in translit:
        tp = [p for p in translit.split('-') if p]
        if len(tp) == len(ar_parts):
            tr_parts = tp
    if len(tr_parts) > 1 and len(tr_parts) == len(ar_parts):
        if all(_match_part2(t, a, conf) for t, a in zip(tr_parts, ar_parts)):
            return True
    for tv in tr_variants(translit):
        for av in ar_variants(arabic, conf):
            if _match(list(tv), list(av), conf):
                return True
    return False


def anchor_match(translit, ar_skel_set, conf=None):
    conf = conf or CONF_BASE
    for tv in tr_variants(translit):
        for sk in ar_skel_set:
            if _match(list(tv), list(sk), conf):
                return sk
    return None




KNOWN_TRANS = Counter()


def key_known(k):
    return KNOWN_TRANS.get(k, 0) >= 2


# ---------------- extraction ----------------
def to_plain(html):
    """html -> texte plat ; chaque span ar devient PHnPH ; renvoie (plain, spans)."""
    spans = []
    def sub_span(m):
        spans.append(m.group(1))
        return f'{PH}{len(spans)-1}{PH}'
    plain = SPAN.sub(sub_span, html)
    plain = re.sub(r'<[^>]+>', '', plain)
    plain = plain.replace('&nbsp;', chr(0xA0)).replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
    return plain, spans


def words_iter(plain):
    for m in WORD.finditer(plain):
        w = m.group(0).strip('-')
        if w:
            yield m.start(), m.end(), w


def has_diac(w):
    return any(c in DIAC_TRANS for c in w)


def norm(w):
    return w.lower().replace(chr(0x2019), '').replace(chr(0x2BC), chr(0x2BE))


def key_of(w):
    """clé de première occurrence : sans article."""
    k = norm(w)
    m = re.match(r'^a(l|t|th|d|dh|r|z|s|sh|ṣ|ḍ|ẓ|ṭ|n)-(.+)$', k)
    if m:
        return m.group(2)
    if k.startswith('l-') and len(k) > 3:
        return k[2:]
    return k


def gloss_after(plain, end):
    m = re.match(r'[\s' + chr(0xA0) + '()' + chr(0x2019) + chr(0x202F) + ']{0,3}'
                 + re.escape(PH) + r'(\d+)' + re.escape(PH), plain[end:end+8])
    return int(m.group(1)) if m else None


def run_glossed(plain, end):
    """le mot ouvre un run multi-mots dont un mot ultérieur est immédiatement glosé ?"""
    seg = plain[end:end+80]
    m = re.match(r'[\s' + chr(0xA0) + '()]{0,2}([A-Za-z\u00C0-\u1EFFʾʿ\-]+(?:[\s' + chr(0xA0) + ']+[A-Za-z\u00C0-\u1EFFʾʿ\-]+){0,3})[\s' + chr(0xA0) + ']{0,2}'
                 + re.escape(PH) + r'(\d+)' + re.escape(PH), seg)
    return bool(m)


def contiguous_chain(plain, pos, max_words=5):
    """mots latin consécutifs avant pos, séparés uniquement par espaces/parens."""
    ws = []
    cur = pos
    for _ in range(max_words):
        j = cur - 1
        while j >= 0 and plain[j] in CONTIG:
            j -= 1
        if j < 0:
            break
        m = None
        for mm in WORD.finditer(plain[:j + 1]):
            if mm.end() == j + 1:
                m = mm
                break
            if mm.end() > j + 1:
                break
        if not m:
            break
        w = m.group(0).strip('-')
        if not w or not re.match(r'^[A-Za-z\u00C0-\u1EFFʾʿ\u02BC\-]+$', w):
            break
        ws.append(w)
        cur = m.start()
    ws.reverse()
    return ws


def preceding_words(plain, pos, n=8, window=140):
    ws = []
    for s, e, w in words_iter(plain):
        if e <= pos:
            if pos - e <= window and re.match(r'^[A-Za-z\u00C0-\u1EFFʾʿ\u02BC\-]+$', w):
                ws.append((e, w))
            if len(ws) > n:
                ws = ws[-n:]
        else:
            break
    return ws


# ---------------- A tirets ----------------
RE_BLOCK_OPEN = re.compile(r'<(?:p|li|h[1-6]|dt|dd|td|th|caption|blockquote)\b[^>]*>', re.I)

def dash_protected(html, i):
    td_start = html.rfind('<td', 0, i)
    th_start = html.rfind('<th', 0, i)
    cell = max(td_start, th_start)
    if cell >= 0:
        close = html.find('</td>', cell) if td_start >= th_start else html.find('</th>', cell)
        if close > i:
            inner = re.sub(r'<[^>]+>', '', html[html.find('>', cell)+1:close]).strip()
            if inner == DASH:
                return True
    j = i - 1
    while j >= 0 and html[j] in SPACES:
        j -= 1
    if j >= 0 and html[j] in '[«“':
        return True
    # tiret suivi d'un guillemet fermant (typographie du tirage)
    if re.match(r'[\s\u00A0\u202F]{0,3}[»”"]', html[i+1:i+6]):
        return True
    k = j
    while k >= 0:
        c = html[k]
        if c == '>':
            lt = html.rfind('<', 0, k)
            if lt >= 0:
                tag = html[lt:k+1]
                if RE_BLOCK_OPEN.match(tag):
                    return True
                k = lt - 1
                continue
            return False
        if c in SPACES:
            k -= 1
            continue
        return False
    return False

# ---------------- D / F / H / I ----------------
RE_MAIDA = re.compile(r"\b[MT]ā[ʾʿ'\u2019\u02BC]{0,1}ida", re.I)
RE_AP3 = re.compile(r"['\u2019\u02BCʾʿ]{3,}")
RE_EM_BROKEN_MID = re.compile(r'[A-Za-z\u00C0-\u1EFFʾʿ]</em>[A-Za-z\u00C0-\u1EFFʾʿ]')
RE_EM_NESTED = re.compile(r'<em><em>')
RE_EM_EMPTY = re.compile(r'<em>\s*</em>')
RE_EM_ADJ = re.compile(r'[A-Za-z\u00C0-\u1EFF]<em>[A-Za-z\u00C0-\u1EFF]')
RE_SPAN_MID_L = re.compile(r'[A-Za-z\u00C0-\u1EFF]<span[^>]*dir="rtl"')
RE_SPAN_MID_R = re.compile(r'</span>[A-Za-z\u00C0-\u1EFF]')
RE_LABEL = re.compile(r'\b[a-h]\)|\b\d{1,2}\)')

def top_level_parens(plain):
    """renvoie liste (start, end, inner) des régions parenthésées de niveau 1 + sous-paires."""
    regions = []
    depth = 0
    start = -1
    for i, c in enumerate(plain):
        if c == '(':
            if depth == 0:
                start = i
            depth += 1
        elif c == ')':
            if depth == 1:
                regions.append((start, i, plain[start+1:i]))
            if depth > 0:
                depth -= 1
    return regions

def diff_pattern(w1, ar_clean, conf):
    """classe le mismatch : fin(-1/+1), début, substitution, longueur."""
    tsk = collapse(tr_skeleton(w1))
    ask = collapse(ar_skeleton(ar_clean, True))
    if not tsk or not ask:
        return 'vide'
    if len(tsk) == len(ask):
        diffs = [(i, x, y) for i, (x, y) in enumerate(zip(tsk, ask)) if not (x == y or x == '?' or y == '?' or frozenset((x, y)) in conf)]
        if len(diffs) == 1 and diffs[0][2] == 'ا' and diffs[0][0] == len(tsk)-1:
            return 'alif-fin'
        return f'sub-{len(diffs)}'
    if len(ask) == len(tsk) + 1 and ask[-1] == 'ا' and tsk[-1] == ask[-2]:
        return 'alif-fin'
    if len(ask) == len(tsk) + 1:
        return 'ar+1'
    if len(tsk) == len(ask) + 1:
        return 'tr+1'
    return f'len{len(tsk)}-{len(ask)}'


def audit_html(html, doc_key, doc_label, ar_skel_set, conf):
    defects = []
    def add(cls, detail, ctx=''):
        defects.append({'class': cls, 'doc': doc_key, 'label': doc_label,
                        'detail': detail, 'ctx': ctx.replace('\n', ' ')[:200]})

    plain, spans = to_plain(html)

    # A — tirets (hors spans ar)
    html_n = html.replace('&nbsp;', '\u00A0').replace('&NBSP;', '\u00A0')
    span_ranges = [m.span() for m in SPAN.finditer(html_n)]
    for m in re.finditer(re.escape(DASH), html_n):
        i = m.start()
        if any(s <= i < e for s, e in span_ranges):
            continue
        if dash_protected(html_n, i):
            continue
        add('A-tiret', 'tiret cadratin hors convention', html_n[max(0, i-90):i+60])

    # B/E — mots translit sans glose après eux (1re occurrence du document, clé sans article)
    first_seen = {}
    for s, e, w in words_iter(plain):
        wl = norm(w)
        if wl in FRENCH or len(wl) < 3:
            continue
        if not (has_diac(w) or (wl in KNOWN_TRANS)):
            continue
        k = key_of(w)
        if k in first_seen:
            continue
        first_seen[k] = s
        if gloss_after(plain, e) is not None:
            continue
        if run_glossed(plain, e):
            continue
        if has_diac(w):
            cls = 'B1-diag-connu' if (wl in KNOWN_TRANS or key_known(k)) else ('B2-diag-ancré' if anchor_match(w, ar_skel_set, conf) else 'B3-residu')
        else:
            cls = 'E1-nu-connu' if wl in KNOWN_TRANS else 'B3-residu'
        if cls == 'B3-residu':
            continue
        add(cls, f'« {w} » sans arabe adjacent', plain[max(0, s-60):min(len(plain), e+60)])

    # C — paires translit->arabe immédiates (contiguïté exigée)
    for i, ar in enumerate(spans):
        pos = plain.find(f'{PH}{i}{PH}')
        if pos < 0 or not re.search(r'[\u0621-\u064A\u066E-\u06D3]', HARAKAT.sub('', ar)):
            continue
        # contiguïté : chars entre fin du mot et début du span
        ws = contiguous_chain(plain, pos)
        ws = [w for w in ws if re.match(r'^[A-Za-z\u00C0-\u1EFFʾʿ\u02BC\-]+$', w)]
        if not ws:
            continue
        w1 = ws[-1]
        if norm(w1) in FRENCH or len(w1) < 2 or any(c in ACC_FR for c in w1) or not (has_diac(w1) or norm(w1) in KNOWN_TRANS):
            continue  # span-citation du tirage, pas une glose de terme
        ok = False
        for k in (1, 2, 3, 4):
            if len(ws) < k:
                continue
            combo = ' '.join(ws[-k:])
            if pair_ok(combo, ar, conf):
                ok = True
                break
        # glose de phrase : le span multi-mots commence par la translittération de w1
        if not ok and len(ar.split()) >= 2:
            first_ar = ar.split()[0]
            if pair_ok(w1, first_ar, conf):
                ok = True
        if ok:
            continue
        ar_clean = HARAKAT.sub('', ar)
        pat = diff_pattern(w1, ar_clean, conf)
        add(f'C-{pat}', f'« {w1} » ↔ « {ar_clean} »', plain[max(0, pos-90):pos+30])

    # E2 — orphelin après l'arabe dans la même parenthèse (niveau 1)
    for st, en, inner in top_level_parens(plain):
        if PH not in inner:
            continue
        tail = inner[inner.rfind(PH):]
        tail_after = re.split(re.escape(PH) + r'\d+' + re.escape(PH), tail)[-1]
        for wm in WORD.finditer(tail_after):
            w = wm.group(0).strip('-')
            wl = norm(w)
            if len(wl) < 4 or wl in FRENCH:
                continue
            if has_diac(w) or wl in KNOWN_TRANS:
                add('E2-orphan-paren', f'« {w} » après l\'arabe dans la même parenthèse',
                    plain[st:en+1][:110])

    # D — variantes Māʾida de la sourate
    for m in RE_MAIDA.finditer(plain):
        t = m.group(0)
        if norm(t) != 'mā-ida':
            add('D-maida', f'variante : « {t} »', plain[max(0, m.start()-40):m.end()+40])

    # F — 3+ apostrophes
    for m in RE_AP3.finditer(plain):
        add('F-apostrophes', f'apostrophes ×{len(m.group(0))}', plain[max(0, m.start()-40):m.end()+40])

    # G — sous-parenthèses dans régions parenthésées (avec arabe ou chiffres)
    for st, en, inner in top_level_parens(plain):
        for sub in re.finditer(r'\(([^()]{1,80})\)', inner):
            subc = sub.group(1)
            has_ar = bool(AR.search(HARAKAT.sub('', subc)))
            is_num = bool(re.match(r'^\s*(\d{1,3}|[ivxlcdm]{1,5})\s*$', subc, re.I))
            if has_ar or is_num:
                add('G-imbriques', f'sous-parens « ({subc[:44]}) »',
                    plain[max(0, st-30):en+40])

    # I2 — span ar scindant un mot latin
    for rex in (RE_SPAN_MID_L, RE_SPAN_MID_R):
        for m in rex.finditer(html):
            add('I2-span-midword', 'span ar au milieu d\'un mot latin', html[max(0, m.start()-50):m.end()+50])

    # H — ems cassés
    for rex, name in ((RE_EM_BROKEN_MID, 'em cassé milieu de mot'), (RE_EM_NESTED, 'em imbriqué'),
                      (RE_EM_EMPTY, 'em vide'), (RE_EM_ADJ, 'em collé au mot voisin')):
        for m in rex.finditer(html):
            add('H-ems', name, html[max(0, m.start()-60):m.end()+60])

    # I — parens déséquilibrés par paragraphe
    for para in re.split(r'</p>|<br[^>]*>', html):
        txt = re.sub(r'<[^>]+>', '', para)
        if not txt.strip():
            continue
        if RE_LABEL.search(txt):
            continue
        if AR.search(txt) and not re.search(r'[a-zA-Zāīūṭḍṣšḥẓ]{4}', txt):
            continue
        o, c = txt.count('('), txt.count(')')
        if o != c:
            add('I-parens', f'{o}« ( » / {c}« ) »', txt.strip()[:130])
    return defects

# ---------------- K — vocabulaires structurés ----------------
def audit_vocab_pairs():
    defects = []
    for f in sorted(COMMS.glob('*.json')):
        d = json.load(open(f, encoding='utf-8'))
        for docid, c in (d.get('commentaires') or {}).items():
            for v in (c.get('vocabulaire') or []):
                if not isinstance(v, dict):
                    continue
                ar = v.get('ar') or ''
                if not ar or not AR.search(ar):
                    continue
                for trkey in ('tr', 'translit'):
                    tr = v.get(trkey) or ''
                    if tr and not pair_ok(tr, ar, CONF_5EP):
                        defects.append({'class': 'K-vocab-comment', 'doc': f'{f.stem}:{docid}',
                                        'label': f'vocab[{trkey}]',
                                        'detail': f'« {tr} » ↔ « {HARAKAT.sub("", ar)} »',
                                        'ctx': json.dumps({k: v.get(k) for k in ("ar", "tr", "translit", "fr")}, ensure_ascii=False)[:180]})
    return defects

