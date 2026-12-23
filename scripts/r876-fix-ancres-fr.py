#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R876-A — réparation des gloses ancrées sur des MOTS FRANÇAIS (régression des
# passes S2/S3/S5 de R874-C) : span dont l'ancre est un mot français (fonction,
# élision, mot FR du lexique r874lib) et dont la paire est ABSENTE de l'original
# pré-R871 → span retiré, espaces/parens nettoyés.
# Comparaison des paires : arabe DÉPOURVU de harakat côté original (rasm).
import json, re, subprocess, sys, difflib, os
from pathlib import Path
from collections import Counter
sys.path.insert(0, '/home/z/my-project/scripts')
from r874lib import FRENCH

REPO = Path('/home/z/my-project/minhaj-repo')
BOOKS = REPO / 'content' / 'books'
BASE = '22a7669b88f09ed2d14332a3885748c9edbd45fb'
APPLY = '--apply' in sys.argv
TXT = re.compile(r'<(h[1-6]|p|li|blockquote|td|th)[^>]*>(.*?)</\1>', re.S)
AR_SPAN = re.compile(r'<span[^>]*(?:dir="rtl"|lang="ar")[^>]*>((?:[^<]|<b>|</b>)*?)</span>')
HARAKAT = re.compile(r'[\u064B-\u065F\u0670\u06D6-\u06ED\u0640]')
W_RE = re.compile(r"[A-Za-z\u00C0-\u024F\u1E00-\u1EFF\u02BE\u02BF\u02BC\u20190-9-]+")
FR_FN = set('''de du des le la les un une et ou à a en dans par pour sur qui que aux au ce cet cette ces
son sa ses leur leurs ne pas plus très bien aussi comme tout tous toute toutes autre autres même mêmes
entre vers chez sans sous dont où est sont été être avoir fait faire dit si non oui avec depuis lorsque
afin selon suivant pendant durant alors ainsi donc or ni car mais quand quoi parce jusque lors l d n s j c m t qu'''.split())
ELIDE = re.compile(r"^(?:qu|[dlncsjmtn]|jusqu|lorsqu|puisqu|quoiqu|parce)$")

def norm_txt(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip()

def ar_core(s):
    s = norm_txt(s).strip()
    s = re.sub(r'^[()«»\s]+|[()«»\s]+$', '', s)
    return s

def strip_ar(s):
    return HARAKAT.sub('', ar_core(s))

ELIDE_HEADS = {'d','l','n','c','s','j','m','t','qu','jusqu','lorsqu','puisqu','quoiqu','parce'}
def is_fr(w):
    if not w: return False
    w2 = w.lower()
    if ELIDE.match(w2): return True
    if w2 in FR_FN or w2 in FRENCH: return True
    if "\u2019" in w2:
        head, _, core = w2.partition("\u2019")
        if head in ELIDE_HEADS:
            if not core or core in FR_FN or core in FRENCH:
                return True
    return False

def clean_spacing(h):
    # garde la typographie du tirage : AUCUNE compaction espace-avant-ponctuation.
    # Seuls les artéfacts de retrait (doubles espaces, parens vides) sont nettoyés.
    h = re.sub(r'[ \t\u00a0]{2,}', ' ', h)
    h = re.sub(r'\(\s+\)', '', h)
    h = re.sub(r'«\s{2,}', '« ', h)
    return h

stats = Counter()
rows = []
ONLY = [x.strip() for x in os.environ.get('R876_BOOK', '').split(',') if x.strip()]
for bp in sorted(BOOKS.glob('*.json')):
    if ONLY and bp.stem not in ONLY:
        continue
    cur = json.loads(bp.read_text('utf-8'))
    old_raw = subprocess.run(['git', '-C', str(REPO), 'show', f'{BASE}:content/books/{bp.name}'],
                             capture_output=True)
    try:
        old = json.loads(old_raw.stdout.decode('utf-8'))
    except Exception:
        continue
    old_les = {l.get('docId'): (l.get('htmlFr') or '') for l in old.get('lessons', [])}
    oi = old.get('intro') or {}
    if oi.get('docId'): old_les[oi['docId']] = oi.get('htmlFr') or ''
    docs = list(cur.get('lessons', []))
    ci = cur.get('intro') or {}
    if ci.get('docId'): docs.append(ci)
    changed = False
    for l in docs:
        h = l.get('htmlFr') or ''
        if '<span' not in h: continue
        oh = old_les.get(l.get('docId'), '')
        # paires de l'original PAR BLOC (protection des conventions au bon endroit)
        old_blocks = []   # (plain_sans_spans, [(wb, ar), ...])
        exact_idx = {}
        for om in TXT.finditer(oh):
            ob = om.group(0)
            opairs = []
            for sm in AR_SPAN.finditer(ob):
                ar = strip_ar(sm.group(1))
                if not ar: continue
                words = W_RE.findall(norm_txt(ob[:sm.start()]))
                wb = words[-1].lower() if words else ''
                opairs.append((wb, ar))
            plain = norm_txt(re.sub(r'<[^>]+>', ' ', AR_SPAN.sub(' ', ob)))
            old_blocks.append((plain, opairs))
            exact_idx.setdefault(plain, set()).update(opairs)
        doc_pairs = set(p for _, ps in old_blocks for p in ps)
        buckets = {}
        for plain, opairs in old_blocks:
            k = len(plain) // 60
            buckets.setdefault(k, []).append((plain, opairs))
        bp_cache = {}
        def block_pairs(bloc):
            plain = norm_txt(re.sub(r'<[^>]+>', ' ', AR_SPAN.sub(' ', bloc)))
            if plain in bp_cache: return bp_cache[plain]
            res = exact_idx.get(plain)
            if res is None:
                k = len(plain) // 60
                best, ratio = None, 0.0
                for kk in (k-1, k, k+1):
                    for oplain, opairs in buckets.get(kk, []):
                        if abs(len(oplain) - len(plain)) > 120: continue
                        sm_ = difflib.SequenceMatcher(None, plain, oplain)
                        if sm_.real_quick_ratio() < 0.92 or sm_.quick_ratio() < 0.92: continue
                        r = sm_.ratio()
                        if r > ratio: ratio, best = r, opairs
                        if r >= 0.995: break
                res = set(best) if (best and ratio >= 0.92) else doc_pairs
            bp_cache[plain] = res
            return res
        def repl(sm, bloc=None):
            ar = strip_ar(sm.group(1))
            raw_ar = ar_core(sm.group(1))
            # garde QUOTES + DATA : citations longues/ponctuées du tirage, listes
            # de chiffres, temps calculés (س, ′, ″), ellipses de citation — jamais des gloses.
            pure_ar = re.sub(r'[\u064B-\u065F\u0670\u0640]', '', raw_ar)
            is_pure_words = bool(re.fullmatch(r'[\u0621-\u064A\uFDFD\u200f ]+', pure_ar.strip()))
            if (not is_pure_words
                    or len(raw_ar.split()) > 5
                    or any(c in raw_ar for c in ('\u00ab', '\u00bb', ':', '\u061b'))
                    or raw_ar.rstrip().endswith(('...', '\u2026'))):
                stats['quote_kept'] += 1
                return sm.group(0)
            words = W_RE.findall(norm_txt(bloc[:sm.start()]))
            wb = words[-1].lower() if words else ''
            if not is_fr(wb):
                return sm.group(0)
            if (wb, ar) in bp_pairs:
                return sm.group(0)  # convention de l'original, au bon bloc
            stats['removed'] += 1
            rows.append((bp.stem, l.get('docId'), wb, raw_ar[:30]))
            return ''
        h2 = h
        for bm in TXT.finditer(h):
            bloc = bm.group(0)
            if '<span' not in bloc:
                continue
            bp_pairs = block_pairs(bloc)
            def repl_b(sm, bloc=bloc):
                return repl(sm, bloc)
            nb = AR_SPAN.sub(repl_b, bloc)
            if nb != bloc:
                h2 = h2.replace(bloc, nb, 1)
        if h2 != h:
            h2 = clean_spacing(h2)
            if h2.count('(') != h2.count(')') and h.count('(') == h.count(')'):
                stats['paren_guard_abort'] += 1
                h2 = h
            else:
                l['htmlFr'] = h2
                changed = True
    if changed and APPLY:
        txt = json.dumps(cur, ensure_ascii=False, indent=2)
        if not txt.endswith('\n'): txt += '\n'
        bp.write_text(txt, 'utf-8')
        stats['books_written'] += 1
print('removed spans :', stats['removed'])
print('paren guards  :', stats['paren_guard_abort'])
print('books written :', stats.get('books_written', 0), '(dry-run)' if not APPLY else '')
print('par arabe :', Counter(r[3] for r in rows).most_common(10))
print('par mot :', Counter(r[2] for r in rows).most_common(10))
json.dump([{'livre': r[0], 'doc': r[1], 'mot': r[2], 'ar': r[3]} for r in rows],
          open('/home/z/my-project/scripts/r876-removed-rows.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
