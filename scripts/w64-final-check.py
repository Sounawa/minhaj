"""W64 final : re-vérification de clôture pdf-28 (sorties → fichier, anti-ENOSPC)."""
import json, os, re, subprocess

SORTIE = '/home/z/my-project/work/w64-final-check.txt'
L = []
def p(*a):
    L.append(' '.join(str(x) for x in a))

# 1. Disque
p('=== DISQUE ===')
try:
    df = subprocess.run(['df', '-h', '/'], capture_output=True, text=True).stdout.strip().splitlines()
    p('\n'.join(df))
except Exception as e:
    p('df indisponible:', e)

# 2. part1.html / ar.html (leçon 28)
p('\n=== L28 : part1.html + ar.html ===')
ARABE = re.compile(r'[\u0600-\u06FF]')
for nom in ('part1.html', 'ar.html'):
    chemin = f'/home/z/my-project/work/f2-l28/{nom}'
    if not os.path.exists(chemin):
        p(f'{nom}: ABSENT')
        continue
    t = open(chemin, encoding='utf-8').read()
    p(f'{nom}: {len(t)} car')
    if nom == 'part1.html':
        frag = ARABE.findall(t)
        p(f'  arabe résiduel: {len(frag)} {"-> " + str(frag[:10]) if frag else "(aucun) OK"}')
        for m in ('TODO', 'XXX', '【', 'undefined', 'NaN', '|---'):
            if m in t:
                p(f'  marqueur «{m}»: PRÉSENT !')
    else:
        p(f'  arabe présent: {bool(ARABE.search(t))} OK')
        for m in ('TODO', 'XXX', '【', 'undefined', 'NaN'):
            if m in t:
                p(f'  marqueur «{m}»: PRÉSENT !')

# 3. Script QA persisté
p('\n=== SCRIPTS ===')
p('w64-qa.py:', os.path.exists('/home/z/my-project/scripts/w64-qa.py'))
p('w64e-poser.py:', os.path.exists('/home/z/my-project/scripts/w64e-poser.py'))

# 4. Clone + vérifs remote/local
p('\n=== CLONE / REMOTE ===')
clone = '/home/z/my-project/push-work/minhaj'
try:
    r = subprocess.run(['git', 'ls-remote', 'https://github.com/Sounawa/minhaj.git', 'main'],
                       capture_output=True, text=True, timeout=90)
    p('remote main:', r.stdout.strip() or r.stderr.strip())
except Exception as e:
    p('ls-remote indisponible:', e)

if os.path.isdir(clone):
    j = f'{clone}/content/books/fiqh-2es.json'
    d = json.load(open(j, encoding='utf-8'))
    ids = [x['docId'] for x in d['lessons']]
    p('fiqh-2es:', len(ids), 'entrées | queue:', ids[-4:])
    x = [l for l in d['lessons'] if l['docId'] == 'pdf-28'][0]
    fr, ar = x.get('htmlFr') or '', x.get('html') or ''
    p('pdf-28: titleFr =', x.get('titleFr'))
    p(f'  htmlFr {len(fr)} car | arabe résiduel: {len(ARABE.findall(fr))}')
    p(f'  html {len(ar)} car | arabe présent: {bool(ARABE.search(ar))}')
    p('  page rendue:', os.path.exists(f'{clone}/site/livres/fiqh-2es/pdf-28.html'))
    p('  registre IA-3 (pdf-28):', 'fiqh-2es/pdf-28' in json.load(open(f'{clone}/scripts-ia3/savant-registry-ia3.json', encoding='utf-8'))['hand'])
    p('  worklog W64e:', 'W64e' in open(f'{clone}/worklog-ia3.md', encoding='utf-8').read())
    p('  worklog W64f:', 'W64f' in open(f'{clone}/worklog-ia3.md', encoding='utf-8').read())
else:
    p('clone ABSENT (recyclage) — remote = source de vérité')

with open(SORTIE, 'w', encoding='utf-8') as f:
    f.write('\n'.join(L) + '\n')
print('écrit:', SORTIE)
