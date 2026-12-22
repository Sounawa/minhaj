#!/usr/bin/env python3
# R875-C phase 2c — reconstruction de la colonne « ar » du vocabulaire des
# commentaires depuis les glossaires DES LEÇONS (items « terme (عربي) (fr) : def »).
# N'écrit que des paires re-validées pair_ok_v2. Résidus consignés.
import json, re, sys, unicodedata, html as htmllib, warnings
warnings.filterwarnings('ignore')
from pathlib import Path
from collections import Counter, defaultdict

REPO = Path("/home/z/my-project/minhaj-repo")
CDIR = REPO / "content" / "commentaires"
BDIR = REPO / "content" / "books"
OUT = REPO / "work" / "r875"
sys.path.insert(0, "/home/z/my-project/scripts")
from r874libv2 import pair_ok_v2

AR_RE = re.compile(r'[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]')
HARAKAT = re.compile(r'[\u064B-\u065F\u0670]')

def plain(h):
    t = htmllib.unescape(h)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = t.replace('\ufdfa', ' ').replace('\u00a0', ' ')
    return re.sub(r'\s+', ' ', t).strip()

def skeleton(s):
    t = unicodedata.normalize('NFD', s.lower())
    t = ''.join(c for c in t if not unicodedata.category(c).startswith('M'))
    t = t.replace('\u02be', '').replace('\u02bf', '').replace("'", "").replace('\u2019', '')
    return re.sub(r'[^a-z0-9]', '', t)

def glossary_index(hp, needed):
    """Index filtré : ne valide/indexe que les suffixes dont le squelette est
    dans « needed » (skeletons des translits/fr/arabes à réparer)."""
    idx = defaultdict(list)
    _W = r'A-Za-z\u00C0-\u024F\u1E00-\u1EFF\u02be\u02bf\u2019\u02BC'
    for m in re.finditer(r'\(([^()]*[\u0600-\u06FF][^()]*)\)', hp):
        arabic = m.group(1).strip()
        if not arabic or len(arabic) > 60:
            continue
        before = hp[:m.start()]
        wm = re.search(r'((?:[' + _W + r']{2,40}\s+){0,2}[' + _W + r']{2,40})\s*$', before)
        if not wm:
            continue
        words = wm.group(1).split()
        after = hp[m.end():m.end() + 80]
        frm = re.match(r'\s*\(([^()]{2,60})\)\s*:', after)
        fr = frm.group(1).strip() if frm else ''
        for n in range(min(3, len(words)), 0, -1):
            term_raw = ' '.join(words[-n:])
            term = re.sub(r'\([^)]*[\u0600-\u06FF][^)]*\)', ' ', term_raw)
            term = re.sub(r'\s+', ' ', term).strip(' ,;:')
            if not term:
                continue
            if skeleton(term) not in needed:
                continue
            try:
                if pair_ok_v2(term, arabic):
                    idx[skeleton(term)].append((term, arabic))
                    idx['AR#' + HARAKAT.sub('', arabic)].append((term, arabic))
                    if fr:
                        head = re.split(r'[:;]', fr)[0]
                        if len(head) >= 4:
                            idx['FR#' + skeleton(head)].append((term, arabic))
                    break
            except Exception:
                pass
    return idx

stats = Counter()
resid = []
for p in sorted(CDIR.glob('*.json')):
    slug = p.stem
    d = json.loads(p.read_text('utf-8'))
    com = d.get('commentaires', {})
    b = json.loads((BDIR / f'{slug}.json').read_text('utf-8'))
    les = {l['docId']: l for l in b.get('lessons', [])}
    intro = b.get('intro') or {}
    if intro.get('docId'):
        les[intro['docId']] = intro
    cache = {}
    def gidx(k, needed):
        if k not in cache:
            cache[k] = glossary_index(plain((les.get(k) or {}).get('htmlFr') or ''), needed)
        return cache[k]
    touched = False
    for k, e in com.items():
        # ne construit l'index que s'il existe des entrées à réparer
        has_bad = False
        for v in (e.get('vocabulaire') or []):
            if not isinstance(v, dict):
                continue
            ar = str(v.get('ar') or '').strip()
            tr = str(v.get('translit') or '').strip()
            if not ar:
                has_bad = True
                break
            try:
                if tr and not pair_ok_v2(tr, ar):
                    has_bad = True
                    break
            except Exception:
                pass
        if not has_bad:
            continue
        needed = set()
        frs = []
        for v in (e.get('vocabulaire') or []):
            if not isinstance(v, dict):
                continue
            ar = str(v.get('ar') or '').strip()
            tr = str(v.get('translit') or '').strip()
            fr = str(v.get('fr') or '').strip()
            if tr:
                needed.add(skeleton(tr))
            if fr:
                head = fr.split('\u202f:')[0].split(': ')[0].split(':')[0].strip('«\u202f »')
                if len(head) >= 4:
                    needed.add('FR#' + skeleton(head))
                    frs.append(head)
            if AR_RE.search(ar):
                needed.add('AR#' + HARAKAT.sub('', ar))
        idx = gidx(k, needed)
        for i, v in enumerate(e.get('vocabulaire') or []):
            if not isinstance(v, dict):
                continue
            ar = str(v.get('ar') or '').strip()
            tr = str(v.get('translit') or '').strip()
            fr = str(v.get('fr') or '').strip()
            bad = False
            if ar and tr:
                try:
                    bad = not pair_ok_v2(tr, ar)
                except Exception:
                    bad = False
            elif not ar:
                bad = True  # colonne ar vide : à reconstruire si possible
            if not bad:
                continue
            # candidats : par translit, par tête de fr, par squelette arabe
            cands = []
            if tr:
                cands += idx.get(skeleton(tr), [])
            head = fr.split('\u202f:')[0].split(': ')[0].split(':')[0]
            head = head.strip('«\u202f »')
            if len(head) >= 4:
                cands += idx.get('FR#' + skeleton(head), [])
            if AR_RE.search(ar):
                ask = HARAKAT.sub('', ar)
                for t2, a2 in idx.get('AR#' + ask, []):
                    cands.append((t2, a2))
            # dédoublonne + valide contre le translit courant
            seen, chosen = set(), None
            for t2, a2 in cands:
                key = (t2, a2)
                if key in seen:
                    continue
                seen.add(key)
                for use_tr in (tr, t2):
                    if not use_tr:
                        continue
                    try:
                        if pair_ok_v2(use_tr, a2):
                            chosen = (use_tr, a2)
                            break
                    except Exception:
                        pass
                if chosen:
                    break
            if chosen:
                use_tr, a2 = chosen
                if a2 != ar:
                    v['ar'] = a2
                    stats['ar_reconstruit'] += 1
                if use_tr and use_tr != tr:
                    v['translit'] = use_tr
                    stats['translit_lesson'] += 1
                touched = True
            else:
                if ar and AR_RE.search(ar) and not HARAKAT.search(ar):
                    continue  # arabe nu correct mais non vocalisé dans la leçon : consigné
                resid.append([slug, k, i, tr[:40], ar[:40], fr[:60]])
                stats['resid'] += 1
    if touched:
        (CDIR / f'{slug}.json').write_text(
            json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        stats['files'] += 1

print('stats:', dict(stats))
print('résidus:', len(resid))
for r in resid[:60]:
    print('   ', r)
(OUT / 'residu-vocab2.json').write_text(json.dumps(resid, ensure_ascii=False, indent=2), encoding='utf-8')
