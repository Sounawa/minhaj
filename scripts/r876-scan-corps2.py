#!/usr/bin/env python3
# R876 — scan v2 : span dont le mot PRÉCÉDENT est un mot français (fonction,
# élision ou mot FR du lexique r874lib) et paire absente de l'original pré-R871.
import json, re, subprocess, sys
from pathlib import Path
from collections import Counter
sys.path.insert(0, '/home/z/my-project/scripts')
from r874lib import FRENCH

REPO = Path('/home/z/my-project/minhaj-repo')
BOOKS = REPO / 'content' / 'books'
BASE = '22a7669b88f09ed2d14332a3885748c9edbd45fb'
AR_SPAN = re.compile(r'<span[^>]*(?:dir="rtl"|lang="ar")[^>]*>((?:[^<]|<b>|</b>)*)</span>')
FR_FN = set('''de du des le la les un une et ou à a en dans par pour sur qui que aux au ce cet cette ces
son sa ses leur leurs ne pas plus très bien aussi comme tout tous toute toutes autre autres même mêmes
entre vers chez sans sous dont où est sont été être avoir fait faire dit si non oui avec depuis lorsque
afin selon suivant pendant durant alors ainsi donc or ni car mais quand quoi parce jusque lors l d n s j c m t qu'''.split())
ELIDE = re.compile(r"^(?:qu|[dlncsjmtn]|jusqu|lorsqu|puisqu|quoiqu|parce)$")
TR_CHAR = re.compile(r"[āīūṭḍṣšḥẓʾʿṯḏḫǧĀĪŪṬḌṢḤẒ]")
TXT = re.compile(r'<(h[1-6]|p|li|blockquote|td|th)[^>]*>(.*?)</\1>', re.S)

def norm_txt(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip()

def looks_translit(w):
    return bool(TR_CHAR.search(w))

def anchor_pairs(bloc):
    """paires (mot_ancre_avant_norm, arabe_norm)."""
    out = []
    for sm in AR_SPAN.finditer(bloc):
        ar = norm_txt(sm.group(1)).strip('() ')
        if not ar: continue
        before = norm_txt(bloc[:sm.start()])
        words = re.findall(r"[A-Za-z\u00C0-\u024F\u1E00-\u1EFF\u02BE\u02BF\u02BC\u20190-9-]+", before)
        wb = words[-1].lower() if words else ''
        out.append((wb, ar))
    return out

ELIDE_HEADS = {'d','l','n','c','s','j','m','t','qu','jusqu','lorsqu','puisqu','quoiqu','parce'}
def is_fr(w):
    if not w: return False
    w2 = w.lower()
    if ELIDE.match(w2) or w2 in FR_FN or w2 in FRENCH: return True
    if looks_translit(w2): return False
    if "\u2019" in w2:
        head, _, core = w2.partition("\u2019")
        if head in ELIDE_HEADS and (not core or core in FR_FN or core in FRENCH):
            return True
    return False

tot = Counter(); rows = []
for bp in sorted(BOOKS.glob('*.json')):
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
    for l in docs:
        h = l.get('htmlFr') or ''
        oh = old_les.get(l.get('docId'), '')
        old_pairs = set()
        for _, ob in TXT.findall(oh):
            for wb, ar in anchor_pairs(ob):
                old_pairs.add((wb, ar))
        for bm in TXT.finditer(h):
            for wb, ar in anchor_pairs(bm.group(0)):
                if wb and is_fr(wb) and (wb, ar) not in old_pairs:
                    rows.append((bp.stem, l.get('docId'), wb, ar[:30], norm_txt(bm.group(0))[:80]))
                    tot['spans'] += 1
print('TOTAL spans ancrés sur mot FR, absents de l original :', tot['spans'])
print('par arabe :', Counter(r[3] for r in rows).most_common(12))
print('par mot :', Counter(r[2] for r in rows).most_common(12))
print('par livre :', Counter(r[0] for r in rows).most_common(10))
print()
for r in rows[:20]:
    print('  ', r[0], r[1], '|', r[2], '→', r[3], '|', r[4])
json.dump([{'livre': r[0], 'doc': r[1], 'mot': r[2], 'ar': r[3], 'ctx': r[4]} for r in rows],
          open('/home/z/my-project/scripts/r876-corps2-rows.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
