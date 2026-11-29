#!/usr/bin/env python3
"""W75 shamela : résolution des [?] des SECTIONS COMMENTAIRE (texte du Muḥarrar) par croisement
avec l'édition DKI 1422 H (Turath api 23632). Les [?] des sections fascicule-original (fasm,
أنشطة) ne sont PAS touchés (aucune source externe — VLM requis).
Remplace une ligne seulement si : fragment trouvé dans la leçon de Shamela du range de la leçon,
similarité ≥ 0.55, ligne de remplacement sans [?]. Journal complet pour le worklog."""
import json, re, subprocess, sys, difflib, urllib.parse, urllib.request, glob

V = '/tmp/tanawi3/v2'
LOG = []
RANGES = {245: (530, 534), 246: (532, 536), 250: (543, 545)}   # pages imprimées DKI t.3 par leçon

def search(q):
    u = 'https://api.turath.io/search?q=' + urllib.parse.quote(q) + '&book=23632'
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'ia3-w75'})
        d = json.load(urllib.request.urlopen(req, timeout=30))
        out = []
        for r in d.get('data', []):
            m = json.loads(r['meta'])
            t = re.sub(r'<[^>]+>', '', r.get('text', ''))
            for ln in re.split(r'[\n]+|(?<=[.؛؟])\s+', t):
                ln = ln.strip()
                if len(ln) > 15:
                    out.append((m.get('page', 0), ln))
        return out
    except Exception as e:
        return []

def norm(s):
    s = re.sub(r'[\u064B-\u0652\u0670\u06D6-\u06ED\u0640]', '', s)  # tashkeel + tatweel
    return re.sub(r'\s+', ' ', s).strip()

def comm_sec(sec):
    return any(k in sec for k in ('شرح', 'الفهم', 'التفسير', 'الآيات', 'أولا', 'ثانيا', 'ثالثا', 'رابعا'))

def main(page, lesson, rng, prev_sec=['?']):
    f = f'{V}/vlm-p-{page:03d}.txt'
    txt = open(f, encoding='utf-8').read()
    lines = txt.split('\n')
    sec = prev_sec[0]
    rep = kept = 0
    for i, ln in enumerate(lines):
        if ln.startswith('## '):
            sec = ln[3:]
            prev_sec[0] = sec
        if '[?' not in ln or not comm_sec(sec):
            continue
        frags = [x.strip() for x in re.split(r'\[\?\]', ln) if len(x.split()) >= 3]
        if not frags:
            kept += 1; continue
        frag = max(frags, key=lambda s: len(s))
        got = search(frag)
        best, score = None, 0.0
        for pg, tl in got:
            if rng and not (rng[0] <= pg <= rng[1]):
                continue
            s = difflib.SequenceMatcher(None, norm(ln), norm(tl)).ratio()
            if s > score:
                best, score = tl, s
        if best and score >= 0.55 and '[?' not in best:
            LOG.append(f'p.{page} L{i+1}: {score:.2f} | {ln[:60]} => {best[:60]}')
            lines[i] = best
            rep += 1
        else:
            kept += 1
            LOG.append(f'p.{page} L{i+1}: NON RÉSOLUE (best {score:.2f}) | {ln[:60]}')
    open(f, 'w', encoding='utf-8').write('\n'.join(lines))
    print(f'p.{page} (leçon {lesson}): {rep} remplacées, {kept} gardées, [?] restants '
          f'{open(f,encoding="utf-8").read().count("[?")}')

if __name__ == '__main__':
    # pages dont les [?] sont (en partie) au commentaire : 63(233), 84?, ... — on traite par leçon
    for spec in sys.argv[1:]:
        page, lesson = int(spec.split(':')[0]), int(spec.split(':')[1])
        main(page, lesson, RANGES.get(lesson))
    open(f'{V}/shamela-log.txt', 'a', encoding='utf-8').write('\n'.join(LOG) + '\n')
    print('log:', f'{V}/shamela-log.txt')
