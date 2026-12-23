#!/usr/bin/env python3
# R876 — scan des dégâts de titres : spans arabes absents de l'original (pré-R871)
# ancrés sur des mots français (fonction ou mot courant), dans h1-h6 de 64 livres.
import json, re, subprocess, sys
from pathlib import Path
from collections import Counter

REPO = Path('/home/z/my-project/minhaj-repo')
BOOKS = REPO / 'content' / 'books'
BASE = subprocess.run(['git', '-C', str(REPO), 'rev-parse', '98f6dfb4^'],
                      capture_output=True, text=True).stdout.strip()
AR_SPAN = re.compile(r'<span[^>]*dir="rtl"[^>]*>([^<]*)</span>|<span[^>]*lang="ar"[^>]*>([^<]*)</span>')

def titres(h):
    out = []
    for m in re.finditer(r'<h([1-6])[^>]*>(.*?)</h\1>', h, re.S):
        out.append((m.group(1), m.group(0)))
    return out

FR_FN = set('''de du des le la les un une et ou à a en dans par pour sur qui que aux au ce cet cette ces
son sa ses leur leurs ne pas plus très bien aussi comme tout tous toute toutes autre autres même mêmes
entre vers chez sans sous dont où est sont été être avoir fait faire dit si non oui avec pour depuis
lorsque afin selon suivant pendant durant alors ainsi donc or ni car mais lorsque quand quoi dont
d l n s j c m t qu jusque lors puisque quoique parce'''.split())

tot = Counter()
rows = []
for bp in sorted(BOOKS.glob('*.json')):
    slug = bp.stem
    cur = json.loads(bp.read_text('utf-8'))
    old_raw = subprocess.run(['git', '-C', str(REPO), 'show', f'{BASE}:content/books/{bp.name}'],
                             capture_output=True)
    try:
        old = json.loads(old_raw.stdout.decode('utf-8'))
    except Exception:
        continue
    old_les = {l.get('docId'): (l.get('htmlFr') or '') for l in old.get('lessons', [])}
    old_intro = old.get('intro') or {}
    if old_intro.get('docId'):
        old_les[old_intro['docId']] = old_intro.get('htmlFr') or ''
    docs = list(cur.get('lessons', []))
    if (cur.get('intro') or {}).get('docId'):
        docs.append(cur['intro'])
    for l in docs:
        h = l.get('htmlFr') or ''
        oh = old_les.get(l.get('docId'), '')
        old_ts = {t for _, t in titres(oh)}
        for lvl, bloc in titres(h):
            if bloc in old_ts:
                continue  # identique à l'original : convention
            spans = list(AR_SPAN.finditer(bloc))
            if not spans:
                continue
            plain = re.sub(r'<[^>]+>', '', bloc)
            # mot français juste avant chaque span (hors balise)
            for sm in spans:
                before = bloc[:sm.start()]
                wm = re.search(r'([A-Za-zÀ-ÿ\u2019\u02BC\u02BE\u02BF-]+)[\s«(;]*$', before)
                w = (wm.group(1) if wm else '').strip().lower()
                w = re.sub(r"^[dlncsjmqt]’$", 'ELIDE', w)
                w_core = re.sub(r"^(qu|[dlncsj]|jusqu|lorsqu|puisqu|quoiqu)’", '', w)
                bad = (w in FR_FN) or w == 'ELIDE' or (w_core in FR_FN and w_core)
                if bad:
                    ar = sm.group(1) or sm.group(2) or ''
                    rows.append((slug, l.get('docId'), 'h' + lvl, w, ar.strip()[:30]))
                    tot['fr_word_glossed'] += 1
print(f'BASE={BASE}')
print(f'TOTAL spans sur mot FR dans titres modifiés : {tot["fr_word_glossed"]}')
byw = Counter(w for _, _, _, w, _ in rows)
print('par mot FR :', byw.most_common(20))
bybook = Counter(s for s, _, _, _, _ in rows)
print('par livre :', bybook.most_common(15))
print()
for r in rows[:40]:
    print('  ', r)
json.dump([{'livre': s, 'doc': d, 'lvl': lv, 'mot': w, 'ar': a} for s, d, lv, w, a in rows],
          open('/home/z/my-project/scripts/r876-titres-rows.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
