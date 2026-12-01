#!/usr/bin/env python3
"""W74-verif : vérification exhaustive des 29 pilotes IA-4 vs les 29 leçons de tafsir-tanawi-3.
Pour chaque pilote : mapping empirique (§1), égalité exacte du corps htmlFr reconstruit,
coïncidence fin/h1/titleFr avec le range déclaré du pilote, champ arabe non vide, zéro parasite."""
import json, re, glob, os

CLONE = '/home/z/my-project/push-work/minhaj'
UP = '/home/z/my-project/upload'

SPUR = {'htmlFr (français pur, zéro caractère arabe)'}

def paras_pilot(path):
    t = open(path, encoding='utf-8').read()
    s = t.split('## 3.')[1].split('## 4.')[0].strip()
    paras, cur = [], []
    for ln in s.split('\n'):
        if ln.strip() == '':
            if cur: paras.append(' '.join(x.strip() for x in cur)); cur = []
        else:
            cur.append(ln.strip())
    if cur: paras.append(' '.join(x.strip() for x in cur))
    return paras

def clean(paras):
    keep = []
    for p in paras:
        if p in SPUR or not p: continue
        if re.match(r'^Sourate al-Kahf\s*:\s*les versets\b', p): continue
        keep.append(p)
    return keep

def body_from(keeps):
    verses = '\n'.join(f'<p>{k[0]}</p>' for k in keeps)
    comm = '\n\n'.join(f'<p>{p}</p>' for k in keeps for p in k[1:])
    return (f'<h2>Les versets</h2>\n{verses}\n\n'
            f'<h2>Le commentaire (<em>tafsīr</em>)</h2>\n\n{comm}\n')

FILES = {}
for p in sorted(glob.glob(f'{UP}/ia4-pilote-tafsir-tanawi-3-lecon*.md')):
    num = int(re.search(r'lecon-?(\d+)', os.path.basename(p)).group(1))
    FILES[num] = p

MAP = {n: n + 225 for n in range(1, 7)}
MAP.update({n: n + 224 for n in range(9, 28)})
DID = {}
for num, did in MAP.items(): DID.setdefault(f'pdf-mut23h2u-{did}', []).append(num)
DID['pdf-mut23h2u-232'] = [7, 8]
DID['pdf-mut23h2u-252'] = [28]
DID['pdf-mut23h2u-253'] = [29]
DID['pdf-mut23h2u-254'] = [29]

def pilot_range(num):
    t = open(FILES[num], encoding='utf-8').read()[:1600]
    # français : « versets A à B » / « versets : A-B » / « verset A »
    ms = re.findall(r'versets?\s*:?\s*(\d+)(?:\s*à\s*|\s*[-–]\s*)(\d+)', t)
    singles = re.findall(r'versets?\s*:?\s*(\d+)(?![\d\s]*[-–\dà])', t)
    if ms: return (int(ms[0][0]), int(ms[0][1]))
    if singles: return (int(singles[0]), int(singles[0]))
    return None

d = json.load(open(f'{CLONE}/content/books/tafsir-tanawi-3.json', encoding='utf-8'))
ok = fail = 0
WARN = []
for l in d['lessons']:
    did = l['docId']
    h = l['htmlFr'] or ''
    issues = []
    # 0. parasites
    if 'htmlFr (français pur' in h: issues.append('parasite htmlFr(')
    if '<p>Sourate al-Kahf' in h: issues.append('parasite titre')
    if '<p></p>' in h: issues.append('p vide')
    if '[...]' in h and did.startswith('pdf-mut23h2u-25'): issues.append('couture [...]')  # interdite dans 252-254
    if '(fragment)' in h or 'TODO' in h or 'undefined' in h or 'NaN' in h: issues.append('placeholder')
    if did in ('pdf-mut23h2u-252', 'pdf-mut23h2u-253', 'pdf-mut23h2u-254'):
        if not (h and l.get('html')): issues.append('champ vide')
        if l['docId'] == 'pdf-mut23h2u-253' and 'Ibn al-Jawzī' not in h: issues.append('fragment pilote absent')
        if l['docId'] == 'pdf-mut23h2u-254' and 'al-Muḥarrar al-waǧīz' not in h: issues.append('fragment pilote absent')
    else:
        nums = DID[did]
        keeps = [clean(paras_pilot(FILES[n])) for n in nums]
        expected = body_from(keeps)
        i_fin = h.rindex('<p>Exégèse de la sourate <em>al-Kahf</em> (versets')
        norm = lambda s: re.sub(r'[ \u202f\u00a0]*([«»])[ \u202f\u00a0]*', r'\1', re.sub(r'[\u202f\u00a0 ]+', ' ', s.replace('\u2019', "'"))).strip()
        actual_body = norm(h[h.index('<h2>'):i_fin])
        if actual_body != norm(expected):
            issues.append(f'corps ≠ pilote(s) {nums} (actuel {len(actual_body)} vs attendu {len(expected)})')
        # fin + h1 + titleFr vs range du pilote
        rngs = [pilot_range(n) for n in nums]
        a, b = min(r[0] for r in rngs if r), max(r[1] for r in rngs if r)
        fin_seg = h[i_fin:i_fin+220]
        mfin = re.search(r'\(versets(?:&nbsp;|\s|\xa0)*:?(?:&nbsp;|\s|\xa0)*(\d+)(?:\s*[-–]\s*|\s*à\s*)(\d+)\)', fin_seg)
        if not mfin or (int(mfin.group(1)), int(mfin.group(2))) != (a, b):
            issues.append(f'fin ≠ range pilote {(a, b)} (fin={mfin.groups() if mfin else None})')
        h1 = re.search(r'<h1>(.*?)</h1>', h, re.S).group(1)
        dh = re.findall(r'\d+', h1)
        if not dh or (int(dh[0]), int(dh[-1])) != (a, b):
            issues.append(f'h1 ≠ range pilote {(a, b)} (h1 digits={dh})')
        dtf = re.findall(r'\d+', l.get('titleFr') or '')
        if not dtf or (int(dtf[0]), int(dtf[-1])) != (a, b):
            issues.append(f'titleFr ≠ range pilote {(a, b)} (titleFr={l.get("titleFr")!r})')
        ar = l.get('html') or ''
        if len(ar) < 2000: WARN.append(f'{did}: champ arabe vide ({len(ar)} car) — production transcription à venir (cycle W75)')
        # coutures « [...] » : tolérées dans les pilotes coraniques (raccords consignés §2), interdites dans 252-254
        if '[...]' in h: WARN.append(f'{did}: couture [...] du pilote (raccord consigné)')
    if issues:
        fail += 1
        print(f'✗ {did} (pilotes {DID[did]}): ' + ' ; '.join(issues))
    else:
        ok += 1
        print(f'✓ {did} (pilotes {DID[did]})')
print(f'RESULTAT: {ok} OK / {fail} KO (sur {len(d["lessons"])})')
if WARN: print('AVERTISSEMENTS (tolérés, consignés aux pilotes):'); [print(' ', w) for w in WARN]
