#!/usr/bin/env python3
# R875-C phase 3 — recalage des cibles de notes non ancrées.
# Pour chaque note que le moteur du builder (ancrer_notes) n'ancre pas :
#   1. rubrique (h1-h6) la mieux recouverte par les tokens distinctifs de la note
#   2. sinon bloc (p/li/blockquote) le mieux recouvert
#   3. sinon titre de la leçon (note de chapeau)
# La cible écrite est un segment du texte plain du bloc → ancrage garanti par
# la passe 1 du builder. Vérification systématique par ancrer_notes après écriture.
import json, re, sys, unicodedata, html as htmllib, warnings
warnings.filterwarnings('ignore')
from pathlib import Path
from collections import Counter

REPO = Path("/home/z/my-project/minhaj-repo")
CDIR = REPO / "content" / "commentaires"
BDIR = REPO / "content" / "books"
OUT = REPO / "work" / "r875"
import importlib.util
spec = importlib.util.spec_from_file_location('bs', REPO / 'scripts' / 'build-site.py')
bs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bs)

CREUX = bs._TOKENS_CREUX
AR_RE = re.compile(r'[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]')

def plain(h):
    t = htmllib.unescape(h)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = t.replace('\ufdfa', ' ').replace('\u00a0', ' ')
    return re.sub(r'\s+', ' ', t).strip()

def note_tokens(txt):
    n = bs._txt_norm(txt)
    toks = []
    for m in re.split(r'[\s()«»,;:’\u202f]+', n):
        t = bs._norm_translit(m)
        if len(t) >= 4 and t not in CREUX:
            toks.append(t)
    return list(dict.fromkeys(toks))

def score(txt_tokens, block_plain):
    n = bs._txt_norm(block_plain)
    nt = bs._norm_translit(n)
    return sum(1 for t in txt_tokens if t in nt or t in n.lower())

def cut_cible(plain_txt, maxlen=90):
    t = plain_txt.strip()
    if len(t) <= maxlen:
        return t
    cut = t[:maxlen]
    sp = cut.rfind(' ')
    return cut[:sp].strip() if sp > 30 else cut.strip()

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
    for k, e in com.items():
        html = (les.get(k) or {}).get('htmlFr') or ''
        if not html or not e.get('notes'):
            continue
        notes = bs._notes_utiles(e)
        if not notes:
            continue
        _, restantes = bs.ancrer_notes(html, e)
        if not restantes:
            continue
        blocs = list(bs._RE_BLOC.finditer(html))
        heads = [m for m in blocs if m.group(1).lower().startswith('h')]
        heads_plain = [(m, plain(m.group(0))) for m in heads]
        blocs_plain = [(m, plain(m.group(0))) for m in blocs]
        h1_plain = cut_cible(blocs_plain[0][1]) if blocs_plain else ''
        for n in restantes:
            toks = note_tokens(str(n.get('note') or ''))
            best, best_s = None, 0
            for m, pl in heads_plain:
                s = score(toks, pl)
                if s > best_s:
                    best, best_s = (m, pl), s
            if best and best_s >= 2:
                cible = cut_cible(best[1])
            else:
                bestb, bs_ = None, 0
                for m, pl in blocs_plain:
                    s = score(toks, pl)
                    if s > bs_:
                        bestb, bs_ = pl, s
                if bestb and bs_ >= 2:
                    cible = cut_cible(bestb)
                else:
                    cible = h1_plain
                    stats['chapeau'] += 1
            if not cible:
                resid.append([slug, k, str(n.get('cible'))[:50], 'SANS-CIBLE'])
                stats['resid'] += 1
                continue
            n['cible'] = cible
            stats['recalees'] += 1
            touched = True
        # vérification finale de l'entrée
        _, rest2 = bs.ancrer_notes(html, e)
        if rest2:
            stats['rest_entry'] += len(rest2)
            for n in rest2:
                resid.append([slug, k, str(n.get('cible'))[:60], 'RESTE', str(n.get('note'))[:60]])
    if touched:
        (CDIR / f'{slug}.json').write_text(
            json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        stats['files'] += 1

print('stats:', dict(stats))
print('résidus:', len(resid))
for r in resid[:30]:
    print('   ', r)
(OUT / 'residu-ancres.json').write_text(json.dumps(resid, ensure_ascii=False, indent=2), encoding='utf-8')
