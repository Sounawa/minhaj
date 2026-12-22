#!/usr/bin/env python3
# R875-C phase 2d — vocabulaire des commentaires : dernière passe
#   1. ré-assignation des « ar » décalés (ar[i] validé contre translit[j≠i])
#   2. vidage des « ar » ordures (latin mêlé à l'arabe, aucune paire possible)
#   3. consignation du résidu (ar partiels légitimes, tolérances du corpus)
import json, re, sys, warnings
warnings.filterwarnings('ignore')
from pathlib import Path
from collections import Counter

REPO = Path("/home/z/my-project/minhaj-repo")
CDIR = REPO / "content" / "commentaires"
OUT = REPO / "work" / "r875"
sys.path.insert(0, "/home/z/my-project/scripts")
from r874libv2 import pair_ok_v2

AR_RE = re.compile(r'[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]')
LAT_RE = re.compile(r'[A-Za-z\u00C0-\u024F\u1E00-\u1EFF]')

def safe_pair(tr, ar):
    try:
        return bool(pair_ok_v2(tr, ar))
    except Exception:
        return False

stats = Counter()
resid = []
for p in sorted(CDIR.glob('*.json')):
    d = json.loads(p.read_text('utf-8'))
    com = d.get('commentaires', {})
    touched = False
    for k, e in com.items():
        vocab = e.get('vocabulaire') or []
        n = len(vocab)
        for i, v in enumerate(vocab):
            if not isinstance(v, dict):
                continue
            ar = str(v.get('ar') or '').strip()
            tr = str(v.get('translit') or '').strip()
            if not ar or not tr or safe_pair(tr, ar):
                continue
            # 1) cet ar appartient-il à une autre ligne de la même liste ?
            target = None
            for j, v2 in enumerate(vocab):
                if j == i or not isinstance(v2, dict):
                    continue
                tr2 = str(v2.get('translit') or '').strip()
                ar2 = str(v2.get('ar') or '').strip()
                if tr2 and safe_pair(tr2, ar):
                    # la ligne j accepte cet ar ; on ne déplace que si la
                    # ligne j n'a pas déjà un ar valide
                    if (not ar2) or (tr and not safe_pair(tr, ar2) and safe_pair(tr, ar2) is False):
                        if (not ar2) or (not safe_pair(tr2, ar2)):
                            target = j
                    break
            if target is not None:
                vocab[target]['ar'] = ar
                v['ar'] = ''
                stats['reassigne'] += 1
                touched = True
                continue
            # 2) ar inutilisable : latin mêlé à l'arabe → vidage
            if AR_RE.search(ar) and LAT_RE.search(ar):
                v['ar'] = ''
                stats['garbage_lat_ar_vide'] += 1
                touched = True
                resid.append([p.stem, k, i, 'GARBAGE', tr[:36], ar[:36]])
                continue
            resid.append([p.stem, k, i, 'CONSIGNE', tr[:36], ar[:36]])
            stats['consigne'] += 1
    if touched:
        (CDIR / f'{p.stem}.json').write_text(
            json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        stats['files'] += 1

print('stats:', dict(stats))
print('consignés:', sum(1 for r in resid if r[3] == 'CONSIGNE'))
for r in resid[:35]:
    print('   ', r)
(OUT / 'residu-vocab3.json').write_text(json.dumps(resid, ensure_ascii=False, indent=2), encoding='utf-8')
