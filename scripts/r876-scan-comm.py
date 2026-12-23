#!/usr/bin/env python3
# R876-B — scan des commentaires : gloses « (ARABE) » ancrées sur un mot français,
# absentes de l'état pré-S5 (ff4fc60a). Champs texte PUR (pas de spans).
import json, re, subprocess, sys
from pathlib import Path
from collections import Counter
sys.path.insert(0, '/home/z/my-project/scripts')
from r874lib import FRENCH

REPO = Path('/home/z/my-project/minhaj-repo')
CDIR = REPO / 'content' / 'commentaires'
BASE = 'ff4fc60a'
HARAKAT = re.compile(r'[\u064B-\u065F\u0670\u06D6-\u06ED\u0640]')
GL = re.compile(r'\(([\u0600-\u06FF][^()]{0,60}?)\)')
W_RE = re.compile(r"[A-Za-z\u00C0-\u024F\u1E00-\u1EFF\u02BE\u02BF\u02BC\u2019-]+")
FR_FN = set('''de du des le la les un une et ou à a en dans par pour sur qui que aux au ce cet cette ces
son sa ses leur leurs ne pas plus très bien aussi comme tout tous toute toutes autre autres même mêmes
entre vers chez sans sous dont où est sont été être avoir fait faire dit si non oui avec depuis lorsque
afin selon suivant pendant durant alors ainsi donc or ni car mais quand quoi parce jusque lors l d n s j c m t qu'''.split())
ELIDE = re.compile(r"^(?:qu|[dlncsjmtn]|jusqu|lorsqu|puisqu|quoiqu|parce)$")

ELIDE_HEADS = {'d','l','n','c','s','j','m','t','qu','jusqu','lorsqu','puisqu','quoiqu','parce'}
def is_fr(w):
    if not w: return False
    w2 = w.lower()
    if ELIDE.match(w2) or w2 in FR_FN or w2 in FRENCH: return True
    if "\u2019" in w2:
        head, _, core = w2.partition("\u2019")
        if head in ELIDE_HEADS and (not core or core in FR_FN or core in FRENCH):
            return True
    return False

def fields(e):
    yield 'resume', e.get('resume') or ''
    for i, n in enumerate(e.get('notes') or []):
        if isinstance(n, dict): yield f'notes[{i}]', str(n.get('note') or '')
    for i, s in enumerate(e.get('points') or []): yield f'points[{i}]', str(s)
    yield 'avertissement', e.get('avertissement') or ''

tot = Counter(); rows = []
for p in sorted(CDIR.glob('*.json')):
    cur = json.loads(p.read_text('utf-8'))
    old_raw = subprocess.run(['git', '-C', str(REPO), 'show', f'{BASE}:content/commentaires/{p.name}'],
                             capture_output=True)
    old = None
    try: old = json.loads(old_raw.stdout.decode('utf-8'))
    except Exception: pass
    old_pairs = set()
    if old:
        for k, e in (old.get('commentaires') or {}).items():
            for _, txt in fields(e):
                for m in GL.finditer(txt):
                    before = txt[:m.start()]
                    words = W_RE.findall(before)
                    wb = words[-1].lower() if words else ''
                    old_pairs.add((wb, HARAKAT.sub('', m.group(1).strip())))
    for k, e in (cur.get('commentaires') or {}).items():
        for fname, txt in fields(e):
            for m in GL.finditer(txt):
                before = txt[:m.start()]
                words = W_RE.findall(before)
                wb = words[-1].lower() if words else ''
                if is_fr(wb) and (wb, HARAKAT.sub('', m.group(1).strip())) not in old_pairs:
                    rows.append((p.stem, k, fname, wb, m.group(1)[:30], txt[max(0,m.start()-50):m.start()+60]))
                    tot['gloss'] += 1
print('TOTAL gloses ancrées sur mot FR absentes pré-S5 :', tot['gloss'])
print('par arabe :', Counter(r[4] for r in rows).most_common(10))
print('par mot :', Counter(r[3] for r in rows).most_common(10))
print('par livre :', Counter(r[0] for r in rows).most_common(10))
print()
for r in rows[:15]:
    print('  ', r[0], r[1], r[2], '|', r[3], '→', r[4], '|', re.sub(r'\s+',' ',r[5]))
json.dump([{'livre': r[0], 'doc': r[1], 'champ': r[2], 'mot': r[3], 'ar': r[4], 'ctx': r[5]} for r in rows],
          open('/home/z/my-project/scripts/r876-comm-rows.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
