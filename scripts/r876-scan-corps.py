#!/usr/bin/env python3
# R876 — scan corpus complet : spans arabes ABSENTS de l'original (pré-R871)
# dont un voisin immédiat (avant ou après) est un mot français fonctionnel.
# Comparaison par BLOC (p/h1-h6/li/blockquote) : paire (mot_ancre, arabe).
import json, re, subprocess
from pathlib import Path
from collections import Counter

REPO = Path('/home/z/my-project/minhaj-repo')
BOOKS = REPO / 'content' / 'books'
BASE = '22a7669b88f09ed2d14332a3885748c9edbd45fb'
AR_SPAN = re.compile(r'<span[^>]*(?:dir="rtl"|lang="ar")[^>]*>((?:[^<]|<b>|</b>)*)</span>')
BLOC = re.compile(r'<(h[1-6]|p|li|blockquote|td|th)[^>]*>(.*?)</\1>', re.S)
FR_FN = set('''de du des le la les un une et ou à a en dans par pour sur qui que aux au ce cet cette ces
son sa ses leur leurs ne pas plus très bien aussi comme tout tous toute toutes autre autres même mêmes
entre vers chez sans sous dont où est sont été être avoir fait faire dit si non oui avec depuis lorsque
afin selon suivant pendant durant alors ainsi donc or ni car mais quand quoi parce que jusque lors
l d n s j c m t qu'''.split())
ELIDE = re.compile(r"^(?:qu|[dlncsjmtn]|jusqu|lorsqu|puisqu|quoiqu|parce|lors)$")

def norm_txt(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip()

def pairs(bloc):
    """paires (mot_voisin_norm, arabe_norm) des spans du bloc."""
    out = []
    for sm in AR_SPAN.finditer(bloc):
        ar = norm_txt(sm.group(1)).strip('() ')
        if not ar:
            continue
        before = norm_txt(bloc[:sm.start()])
        after = norm_txt(bloc[sm.end():])
        wb = before.split()[-1] if before.split() else ''
        wa = after.split()[0] if after.split() else ''
        out.append((wb.lower(), wa.lower(), ar))
    return out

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
        # paires originales de TOUT le doc (les blocs bougeant peu)
        old_pairs = set()
        for _, ob in BLOC.findall(oh):
            for wb, wa, ar in pairs(ob):
                old_pairs.add((wb, ar)); old_pairs.add((wa, ar))
        for bm in BLOC.finditer(h):
            for wb, wa, ar in pairs(bm.group(0)):
                bad_b = wb and (wb in FR_FN or ELIDE.match(wb)) and (wb, ar) not in old_pairs
                bad_a = wa and (wa in FR_FN or ELIDE.match(wa)) and (wa, ar) not in old_pairs
                if bad_b or bad_a:
                    rows.append((bp.stem, l.get('docId'), wb or '«', wa or '»', ar[:28],
                                 norm_txt(bm.group(0))[:70]))
                    tot['spans'] += 1
print('TOTAL spans suspects (corps+titres) :', tot['spans'])
byar = Counter(r[4] for r in rows)
print('par arabe :', byar.most_common(15))
bybook = Counter(r[0] for r in rows)
print('par livre :', bybook.most_common(12))
print()
for r in rows[:25]:
    print('  ', r[0], r[1], '|', r[2], '/', r[3], '→', r[4], '|', r[5])
json.dump([{'livre': r[0], 'doc': r[1], 'avant': r[2], 'apres': r[3], 'ar': r[4], 'ctx': r[5]} for r in rows],
          open('/home/z/my-project/scripts/r876-corps-rows.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
