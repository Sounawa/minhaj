#!/usr/bin/env python3
"""W76b : télécharge le متن de la Risala (Shamela book 1430, version Ṭaṭṭā'ī) page par page.
Stocke chaque page dans /home/z/my-project/work/w76-turath-canon/s-N.txt. S'arrête proprement
sur les pages vides/doublons (fin du livre). Reprise : saute les pages déjà téléchargées."""
import urllib.request, re, os, sys, time

D = '/home/z/my-project/work/w76-turath-canon'
os.makedirs(D, exist_ok=True)

def fetch(n, tries=3):
    for a in range(tries):
        try:
            req = urllib.request.Request(f'https://shamela.ws/book/1430/{n}',
                                         headers={'User-Agent': 'Mozilla/5.0 (ia3-w76)'})
            h = urllib.request.urlopen(req, timeout=60).read().decode('utf-8', 'ignore')
            i = h.find('class="nass"')
            if i < 0:
                return None, None
            pn = re.search(r'data-page-num="(\d+)"', h)
            j = h.find('</div>', i)
            paras = re.findall(r'<p[^>]*>(.*?)</p>', h[i:j if j > 0 else i+9000], re.S)
            txt = ' '.join(re.sub(r'<[^>]+>', '', p).strip() for p in paras)
            txt = re.sub(r'\s+', ' ', txt).strip()
            return (pn.group(1) if pn else '?'), txt
        except Exception as e:
            print(f'N={n} essai {a+1}: {type(e).__name__}', flush=True)
            time.sleep(8)
    return None, None

lo = int(sys.argv[1]) if len(sys.argv) > 1 else 75
hi = int(sys.argv[2]) if len(sys.argv) > 2 else 345
n_ok = 0
for n in range(lo, hi + 1):
    out = f'{D}/s-{n}.txt'
    if os.path.exists(out):
        continue
    pn, txt = fetch(n)
    if txt is None or len(txt) < 40:
        open(out, 'w', encoding='utf-8').write('')
        continue
    open(out, 'w', encoding='utf-8').write(txt)
    n_ok += 1
    if n_ok % 20 == 0:
        print(f'{n_ok} pages… (N={n})', flush=True)
    time.sleep(0.7)
print(f'done N={lo}-{hi}: {n_ok} pages stockées')
