"""W65 : choisir le prochain livre — tester les pdfUrl de chaque livre pdfOnly + sources locales."""
import json, os, re, subprocess

CLONE = '/home/z/my-project/push-work/minhaj'
LIVRES = f'{CLONE}/content/books'
REP = '/home/z/my-project/work/w65-choice.txt'
L = []

# 1. Sources locales disponibles (PDF entiers déjà dans le repo)
L.append('=== textbooks-src (PDF entiers locaux) ===')
src = sorted(os.listdir(f'{CLONE}/content/textbooks-src'))
L.extend(src)

# 2. Livres 100% pdfOnly → tester le 1er pdfUrl de chacun
L.append('\n=== test 1er pdfUrl des livres pdfOnly ===')
for f in sorted(os.listdir(LIVRES)):
    if not f.endswith('.json'):
        continue
    d = json.load(open(f'{LIVRES}/{f}', encoding='utf-8'))
    only = [x for x in d['lessons'] if x.get('pdfOnly')]
    if not only or len(only) != len(d['lessons']):
        continue
    url = only[0].get('pdfUrl') or only[0].get('url') or ''
    if not url:
        L.append(f'{f[:-5]}: pas de pdfUrl')
        continue
    r = subprocess.run(['curl', '-sIL', '--max-time', '40', '-o', '/dev/null', '-w', '%{http_code} %{size_download}',
                        url], capture_output=True, text=True, timeout=60)
    L.append(f'{f[:-5]}: HTTP {r.stdout.strip()}')

with open(REP, 'w', encoding='utf-8') as fh:
    fh.write('\n'.join(L) + '\n')
print('écrit:', REP)
