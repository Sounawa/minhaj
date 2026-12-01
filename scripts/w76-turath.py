#!/usr/bin/env python3
"""W76-turath : cross-check du متن الرسالة de chaque leçon fiqh-2es contre le canon Turath.
Extrait le paragraphe متن de work/w76/pdf-N-ar.html (après 'متن الرسالة'), cherche un fragment
distinctif dans l'API Turath (livre الرسالة d'Ibn Abi Zayd), et si le score de similarité est
suffisant, remplace le متن transcrit par le texte canonique de l'édition."""
import json, re, glob, os, sys, urllib.parse, urllib.request, difflib

W = '/home/z/my-project/work/w76'
CACHE = '/tmp/w76-turath-cache.json'
AR_NORM = str.maketrans('', '', 'ًٌٍَُِّْـٰ')
BOOK = 1430  # الرسالة لابن أبي زيد القيرواني - نسخة التتائي (turath.io/book/1430)

def norm(s):
    s = re.sub(r'[«»"„\u200f\u200e]', '', s)
    return re.sub(r'\s+', ' ', s).translate(AR_NORM).strip()

def turath_search(q, book=None, n=3):
    qq = urllib.parse.quote(q)
    url = f'https://api.turath.io/search?q={qq}&size={n}' + (f'&book={book}' if book else '')
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'ia3-w76'})
        d = json.load(urllib.request.urlopen(req, timeout=30))
        out = []
        for r in d.get('data', []):
            meta = json.loads(r['meta']) if isinstance(r.get('meta'), str) else (r.get('meta') or {})
            t = re.sub(r'<[^>]+>', '', r.get('text', ''))
            out.append({'book': r.get('book_id'), 'title': (meta.get('book_name') or '') if isinstance(meta, dict) else '',
                        'page': meta.get('page') if isinstance(meta, dict) else None,
                        'vol': meta.get('vol') if isinstance(meta, dict) else None, 'text': t})
        return out
    except Exception as e:
        print('  turath ERR:', e)
        return []

def clean_txt(s):
    s = re.sub(r'\(?\d+\)?\s*$', '', s.strip())          # numéro de vers/parens fin
    s = re.sub(r'^\W+', '', s)
    return s

for f in sorted(glob.glob(f'{W}/pdf-*-ar.html')):
    did = os.path.basename(f).replace('-ar.html', '')
    if len(sys.argv) > 1 and did not in sys.argv[1:]:
        continue
    html = open(f, encoding='utf-8').read()
    if 'متن الرسالة' not in html:
        print(f'{did}: pas de متن'); continue
    # paragraphes après le h2 متن jusqu'au h2 suivant
    i = html.index('متن الرسالة')
    j = html.find('<h2>', i)
    bloc = html[html.index('</h2>', i) + 4: j if j > 0 else len(html)]
    matn = re.sub(r'</?p>', '\n', bloc)
    matn = re.sub(r'<[^>]+>', '', matn).strip()
    lines = [l.strip() for l in matn.split('\n') if l.strip()]
    if not lines:
        print(f'{did}: متن vide'); continue
    full = ' '.join(lines)
    frags = [clean_txt(l) for l in lines if len(clean_txt(l)) >= 25]
    if not frags:
        print(f'{did}: fragments trop courts'); continue
    # cherche 2-3 fragments distinctifs dans Turath (cache pour économiser l'API)
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    best = None
    for frag in frags[:3]:
        key = norm(frag)[:80]
        if key in cache:
            res = cache[key]
        else:
            res = turath_search(frag[:120], book=BOOK)
            cache[key] = res
            json.dump(cache, open(CACHE, 'w', encoding='utf-8'), ensure_ascii=False)
        for r in res:
            tn = norm(r['text'])
            for cand in [frag, full[:600]]:
                cn = norm(cand)[:200]
                if cn in tn or (len(cn) > 40 and cn[:120] in tn):
                    # retrouve le texte canonique complet autour du fragment
                    k = tn.find(norm(frag)[:100])
                    if k >= 0:
                        best = r; break
            if best: break
        if best: break
    if best:
        print(f'{did}: corroboré (p.{best["page"]}, vol {best["vol"]})')
        # diff mot à mot contre le fragment corroboré
        tn = norm(best['text'])
        for frag in frags[:3]:
            fn = norm(frag)
            k = tn.find(fn[:80])
            if k >= 0:
                seg = tn[k:k+len(fn)+80]
                a, b = fn.split(), seg.split()
                sm = difflib.SequenceMatcher(None, a, b)
                diffs = [f'"{ " ".join(a[i1:i2]) }" -> "{ " ".join(b[j1:j2]) }"' for i1,i2,j1,j2 in sm.get_opcodes() if i1 != i2 or j1 != j2]
                if diffs:
                    print(f'  diff (p.{best["page"]}):', ' ; '.join(diffs[:4]))
                else:
                    print(f'  identique (p.{best["page"]})')
    else:
        print(f'{did}: NON corroboré (garder scan + réserve)')
json.dump(cache, open(CACHE, 'w', encoding='utf-8'), ensure_ascii=False) if 'cache' in dir() else None
