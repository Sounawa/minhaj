#!/usr/bin/env python3
# R875-C phase 2b — réparation des paires ar/translit du vocabulaire des
# commentaires à partir du vocabulaire DE LA LEÇON (formats : « terme (عربي) : »
# dans les listes, et « terme عربي » collé dans le matn).
# Chaque paire adoptée est re-validée par pair_ok_v2 (référent R874-C).
# Normalisation des caractères persans (ی ك) dans les colonnes arabes.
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
HARAKAT = re.compile(r'[\u064B-\u065F\u0670\u0640]')
PERSIAN = {'\u06CC': '\u064A', '\u06A9': '\u0643', '\u0640': '', '\u06AA': '\u0643'}

def plain_lesson(h):
    t = htmllib.unescape(h)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = t.replace('\ufdfa', ' ').replace('\u00a0', ' ')
    return re.sub(r'\s+', ' ', t).strip()

def skeleton(s):
    t = unicodedata.normalize('NFD', s.lower())
    t = ''.join(c for c in t if not unicodedata.category(c).startswith('M'))
    t = t.replace('\u02be', '').replace('\u02bf', '').replace("'", "").replace('\u2019', '')
    t = re.sub(r'[^a-z0-9]', '', t)
    return t

def ar_skeleton(s):
    s = HARAKAT.sub('', s)
    for k, v in PERSIAN.items():
        s = s.replace(k, v)
    return re.sub(r'[\s\u0627\u0644]', lambda m: '' , s)

def lesson_pairs(hp):
    """Paires (terme, arabe) adjacentes dans la leçon, validées pair_ok_v2."""
    out = defaultdict(list)
    # format parenthèses : terme (ARABE)
    for m in re.finditer(r'\b([A-Za-zÀ-ÿ\u02be\u02bf’ʾʿ-]{2,40}(?:\s+[A-Za-zÀ-ÿ\u02be\u02bf’ʾʿ-]{2,40})?)\s*\(([^()]*[\u0600-\u06FF][^()]*)\)', hp):
        term, ar = m.group(1).strip(), m.group(2).strip()
        try:
            if pair_ok_v2(term, ar):
                out[skeleton(term)].append((term, ar))
        except Exception:
            pass
    # format collé : terme ARABE (R871) — terme translittéré suivi d'arabe
    for m in re.finditer(r'\b([A-Za-zÀ-ÿ\u02be\u02bf’ʿ-]{3,40})\s+([\u0600-\u06FF][\u0600-\u06FF\u064B-\u065F\u0670\s]{1,60}?)(?=\s[A-Za-zÀ-ÿ0-9(«,;:.]|$)', hp):
        term, ar = m.group(1).strip(), m.group(2).strip()
        if not HARAKAT.search(ar):
            continue
        try:
            if pair_ok_v2(term, ar):
                out[skeleton(term)].append((term, ar))
        except Exception:
            pass
    return out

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
    touched = False
    # index par leçon, construit à la demande
    idx_cache = {}
    def get_idx(k):
        if k not in idx_cache:
            hp = plain_lesson((les.get(k) or {}).get('htmlFr') or '')
            idx_cache[k] = lesson_pairs(hp)
        return idx_cache[k]
    for k, e in com.items():
        idx = get_idx(k)
        for i, v in enumerate(e.get('vocabulaire') or []):
            if not isinstance(v, dict):
                continue
            ar = str(v.get('ar') or '').strip()
            tr = str(v.get('translit') or '').strip()
            # normalisation persane
            ar2 = ar
            for kk, vv in PERSIAN.items():
                ar2 = ar2.replace(kk, vv)
            if ar2 != ar:
                v['ar'] = ar2; ar = ar2; touched = True
                stats['persan_norm'] += 1
            if not ar or not tr:
                continue
            try:
                good = pair_ok_v2(tr, ar)
            except Exception:
                continue
            if good:
                continue
            # 1) recherche par translit
            key = skeleton(tr)
            cands = idx.get(key) or []
            fixed = False
            for term, arab in cands:
                try:
                    if pair_ok_v2(term, arab):
                        v['translit'] = term
                        v['ar'] = arab
                        touched = True; fixed = True
                        stats['fix_par_lesson'] += 1
                        break
                except Exception:
                    pass
            if fixed:
                continue
            # 2) recherche par squelette arabe (terme du vocab + forme de la leçon)
            if AR_RE.search(ar):
                ask = ar_skeleton(ar)
                for kk2, lst in idx.items():
                    for term, arab in lst:
                        if ar_skeleton(arab) == ask:
                            try:
                                if pair_ok_v2(term, arab):
                                    v['translit'] = term
                                    v['ar'] = arab
                                    touched = True; fixed = True
                                    stats['fix_par_arabe'] += 1
                            except Exception:
                                pass
                            break
                    if fixed:
                        break
            if fixed:
                continue
            # 3) ar latin dupliqué du translit sans forme de leçon → ar vide
            if not AR_RE.search(ar) and skeleton(ar) == skeleton(tr):
                v['ar'] = ''
                touched = True
                stats['latin_dup_vide'] += 1
                continue
            resid.append([slug, k, i, tr[:36], ar[:36]])
            stats['resid'] += 1
    if touched:
        (CDIR / f'{slug}.json').write_text(
            json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        stats['files'] += 1

print('stats:', dict(stats))
print('résidus:', len(resid))
for r in resid[:45]:
    print('   ', r)
(OUT / 'residu-vocab.json').write_text(json.dumps(resid, ensure_ascii=False, indent=2), encoding='utf-8')
