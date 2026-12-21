#!/usr/bin/env python3
# R874 — audit exhaustif (exécution) — fonctions dans r874lib.py
import json, re, sys
from pathlib import Path
from collections import defaultdict, Counter
sys.path.insert(0, str(Path(__file__).parent))
import r874lib as _L
from r874lib import *
KNOWN_TRANS = _L.KNOWN_TRANS

# ---------------- collecte ----------------
docs = []
n_json_ok = 0
book_ar_skels = {}
book_id_map = {}
for f in sorted(BOOKS.glob('*.json')):
    try:
        d = json.load(open(f, encoding='utf-8'))
        n_json_ok += 1
    except Exception as ex:
        print(f'J-JSON INVALIDE {f.name}: {ex}')
        continue
    bid = d.get('id', f.stem)
    skels = set()
    for l in d.get('lessons') or []:
        h_ar = l.get('html') or ''
        txt = re.sub(r'<[^>]+>', ' ', h_ar)
        for tok in re.split(r'[\s\u00A0«»()؛،,.:!?﴿﴾\[\]\u2014\u2013]+', txt):
            if not AR.search(tok):
                continue
            sk = tuple(collapse(ar_skeleton(tok, False)))
            if len(sk) >= 2:
                skels.add(sk)
    book_ar_skels[bid] = skels
    intro = d.get('intro')
    if isinstance(intro, str) and intro.strip():
        docs.append((f'{bid}/intro', f'{bid} intro', intro, bid))
    elif isinstance(intro, dict):
        h = intro.get('htmlFr') or intro.get('html') or ''
        if h:
            docs.append((f'{bid}/intro', f'{bid} intro', h, bid))
    for i, l in enumerate(d.get('lessons') or [], 1):
        h = l.get('htmlFr') or ''
        if h:
            docs.append((f'{bid}/L{i}', f'{bid} L{i}', h, bid))

print(f'J: {n_json_ok}/64 JSON valides ; {len(docs)} docs livres')

# whitelist résidu R873
residue_pairs = set()
rf = ROOT / 'work' / 'r873' / 'residue-final.json'
if rf.exists():
    try:
        rj = json.load(open(rf, encoding='utf-8'))
        items = rj if isinstance(rj, list) else rj.get('pairs', rj.get('residue', []))
        for it in items:
            if isinstance(it, dict):
                ph = (it.get('ph') or '').strip()
                a = (it.get('ar') or '').strip()
                if ph and a:
                    residue_pairs.add((ph.lower(), HARAKAT.sub('', a)))
            elif isinstance(it, list) and len(it) >= 2:
                residue_pairs.add((str(it[0]).strip().lower(), HARAKAT.sub('', str(it[1]))))
        print(f'whitelist résidu R873 : {len(residue_pairs)} paires')
    except Exception as ex:
        print(f'whitelist illisible: {ex}')

comm_texts = []
for f in sorted(COMMS.glob('*.json')):
    d = json.load(open(f, encoding='utf-8'))
    for docid, c in (d.get('commentaires') or {}).items():
        for fk, fv in c.items():
            if fk == 'vocabulaire':
                continue
            items = fv if isinstance(fv, list) else [fv]
            for it in items:
                if isinstance(it, str) and len(it) > 20:
                    comm_texts.append((f'{f.stem}:{docid}:{fk}', it))
                elif isinstance(it, dict):
                    for sk, sv in it.items():
                        if isinstance(sv, str) and len(sv) > 20:
                            comm_texts.append((f'{f.stem}:{docid}:{fk}.{sk}', sv))

# passe 1 : KNOWN_TRANS strict
WORD2AR = defaultdict(Counter)
plains = {}
for key, label, html, bid in docs:
    plain, spans = to_plain(html)
    conf = CONF_5EP if bid in ('hadith-5ep', 'hadith-6ep') else CONF_BASE
    plains[key] = (plain, spans, label, html, bid, conf)
    for i, ar in enumerate(spans):
        pos = plain.find(f'{PH}{i}{PH}')
        if pos < 0:
            continue
        ws = contiguous_chain(plain, pos, max_words=3)
        if not ws:
            continue
        w = ws[-1]
        wl = norm(w)
        if wl in FRENCH or len(wl) < 3 or not re.match(r'^[A-Za-z\u00C0-\u1EFFʾʿ\u02BC\-]+$', w):
            continue
        if gloss_after(plain, pos) is not None and pair_ok(w, ar, conf) and eligible_translit(w):
            KNOWN_TRANS[wl] += 1
            KNOWN_TRANS[key_of(w)] += 1
            WORD2AR[wl][HARAKAT.sub('', ar)] += 1


print(f'B/E: set de référence strict = {len(KNOWN_TRANS)} mots')

# passe 2 : audit
all_defects = []
resid = Counter()
for key, (plain, spans, label, html, bid, conf) in plains.items():
    all_defects.extend(audit_html(html, key, label, book_ar_skels.get(bid, set()), conf))
    first_seen = set()
    for s, e, w in words_iter(plain):
        wl = norm(w)
        if wl in FRENCH or len(wl) < 3 or not has_diac(w):
            continue
        k = key_of(w)
        if k in first_seen:
            continue
        first_seen.add(k)
        if wl in KNOWN_TRANS or gloss_after(plain, e) is not None:
            continue
        if not anchor_match(w, book_ar_skels.get(bid, set()), conf):
            resid[bid] += 1

all_defects.extend(audit_vocab_pairs())

# champs texte commentaires : A/D/F
for key, txt in comm_texts:
    for m in re.finditer(re.escape(DASH), txt):
        j = m.start() - 1
        while j >= 0 and txt[j] in SPACES:
            j -= 1
        prot = (j < 0 or txt[j] in '[«“') or bool(re.match(r'[\s\u00A0\u202F]{0,3}[»”"]', txt[m.start()+1:m.start()+6]))
        if not prot:
            all_defects.append({'class': 'A-tiret', 'doc': key, 'label': 'commentaire',
                                'detail': 'tiret hors convention', 'ctx': txt[max(0, m.start()-70):m.start()+50]})
    for m in RE_MAIDA.finditer(txt):
        if norm(m.group(0)) != 'mā-ida':
            all_defects.append({'class': 'D-maida', 'doc': key, 'label': 'commentaire',
                                'detail': f'variante : « {m.group(0)} »', 'ctx': txt[max(0, m.start()-40):m.end()+40]})
    for m in RE_AP3.finditer(txt):
        all_defects.append({'class': 'F-apostrophes', 'doc': key, 'label': 'commentaire',
                            'detail': f'apostrophes ×{len(m.group(0))}', 'ctx': txt[max(0, m.start()-40):m.end()+40]})

# filtrage whitelist résidu pour C
if residue_pairs:
    before = len(all_defects)
    res_by_ar = defaultdict(list)
    for ph, a in residue_pairs:
        res_by_ar[a].append(ph)
    def _res_ok(d):
        if not d['class'].startswith('C-'):
            return False
        w = re.search(r'« (.*?) »', d['detail']).group(1)
        a = re.search(r'↔ « (.*?) »', d['detail']).group(1)
        return any(w.lower() in ph for ph in res_by_ar.get(a, []))
    all_defects = [d for d in all_defects if not _res_ok(d)]
    print(f'whitelist C : {before - len(all_defects)} paires retirées')

by_class = Counter(d['class'] for d in all_defects)
print('\n===== RÉSULTAT GLOBAL =====')
for k, v in sorted(by_class.items()):
    print(f'  {k}: {v}')
print(f'  B3-residu (hors défaut): {sum(resid.values())}')
print(f'  TOTAL défauts: {sum(by_class.values())}')

rep = {'counts': dict(by_class), 'residu_B3': dict(resid), 'defects': all_defects}
(OUT / 'audit-v4.json').write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding='utf-8')
print(f'\nrapport: {OUT}/audit-v4.json')

seen = defaultdict(list)
for d in all_defects:
    seen[d['class']].append(d)
print('\n===== ÉCHANTILLONS =====')
for cls, items in sorted(seen.items()):
    print(f'\n--- {cls} ({len(items)}) ---')
    docs_of = Counter(d['doc'].split('/')[0] if '/' in d['doc'] else d['doc'].split(':')[0] for d in items)
    print('  par doc:', dict(list(docs_of.items())[:14]))
    for d in items[:4]:
        print(f"  [{d['doc']}] {d['detail']}")
        print(f"    …{d['ctx'][:150]}…")
