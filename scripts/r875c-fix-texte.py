#!/usr/bin/env python3
# R875-C phase 1 — texte des commentaires :
#   T  troncatures « ls / l / lle » (articles/pronoms amputés) → littéral de la leçon
#   Q  guillemets déséquilibrés → » manquant avant le « suivant (bordure de
#      fragment), « manquant devant le fragment d'un » orphelin
#   E  espace fine U+202F entre deux lettres → espace ordinaire
# Garde : consignations d'artéfacts OCR (« l acquis », « acquitt ées ») intouchées.
# Résidus consignés dans work/r875/residu-texte.json
import json, re, sys, unicodedata, html as htmllib
from pathlib import Path
from collections import Counter

REPO = Path("/home/z/my-project/minhaj-repo")
CDIR = REPO / "content" / "commentaires"
BDIR = REPO / "content" / "books"
OUT = REPO / "work" / "r875"
OUT.mkdir(exist_ok=True)
AP = '\u2019'
AR_RE = re.compile(r'[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF\uFDFD]')

def norm_text(t):
    t = htmllib.unescape(t)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = AR_RE.sub(' ', t)
    t = t.replace('\ufdfa', ' ').replace('\u00a0', ' ').replace('\u202f', ' ')
    t = t.replace(AP, "'")
    t = unicodedata.normalize('NFD', t)
    t = ''.join(c for c in t if not unicodedata.category(c).startswith('M'))
    t = re.sub(r"[^a-z0-9 A-Za-z']", ' ', t.lower())
    return re.sub(r'\s+', ' ', t).strip()

def fields_of(e):
    b = [('resume', e.get('resume') or '')]
    b += [(f'notes[{i}]', str(n.get('note') or '')) for i, n in enumerate(e.get('notes') or []) if isinstance(n, dict)]
    b += [(f'points[{i}]', str(s)) for i, s in enumerate(e.get('points') or [])]
    b += [('avertissement', e.get('avertissement') or '')]
    return b

WH = {'le', 'la', 'les', 'il', 'elle', 'elles', 'ils', 'on', 'nous', 'je', 'tu',
      'un', 'une', 'des', 'du', 'de', 'au', 'aux', 'ce', 'cet', 'cette', 'ces',
      'sa', 'son', 'ses', 'leur', 'leurs', 'mon', 'ma', 'mes', 'ton', 'ta', 'tes',
      'notre', 'votre', 'nos', 'vos', 'chaque', 'tout', 'toute', 'tous', 'toutes',
      'plusieurs', 'quelques', 'aucun', 'aucune'}

# ------------- table manuelle (cas vérifiés à la main contre la leçon) --------
# clé = signature normalisée du contexte SUIVANT (norm_text, apostrophes = ')
MANUAL = {
    "parmi les heritiers par parente figure la mere": ('DEL', None),
    "maints rapports indiquant son rang et sa faveur": ('DEL', None),
    "suite des caracteristiques du style du noble coran": ('DEL', None),
    "l'ouverture comme a la quiescence": ('SET', 'à '),
    "est obligatoire impossible et contingent concernant": ('SET', 'ce qui est '),
    "permis de retirer al intiqa de la bete morte": ('SET', 'Il est '),
    "savons deja qu'elle recoivent les deux tiers": ('SET', 'Nous savons déjà qu’elles reçoivent '),
    # --- passe 3 : résidus vérifiés un à un contre les leçons ---
    "recoivent les deux tiers a titre de part fixe": ('SET', 'Elles '),
    "heritiers se divisent en trois classes": ('SET', 'Les '),
    "maniere d'acquitter les prieres manquees": ('SET', 'La '),
    "defauts qui rendent la bete sacrificielle valable": ('SET', 'Les '),
    "dimension sociale du sacrifice": ('SET', 'La '),
    "sortes de l'expiation kfara du serment": ('SET', 'Les '),
    "empechements ce qui l'empeche de naitre": ('SET', 'Les '),
    "conditions de l'acquittement de l'objet du salam": ('SET', 'Les '),
    "choix d'al dani en son taysir": ('SET', 'Le '),
    "presentation la celebration des transmetteurs": ('SET', 'La '),
    "presentation les voies par lesquelles": ('SET', 'La '),
    "presentation les symboles par lesquels": ('SET', 'La '),
    "presentation le poeme lui meme": ('SET', 'La '),
    "mutaqaribayn en deux mots seconde partie": ('SET', 'Le '),
    "mutaqaribayn en deux mots quatrieme partie": ('SET', 'Le '),
    "porteurs comme autorite": ('SET', 'les '),
    "arret du livre sur ses hommes": ('SET', 'l’'),
    "circonstantiel au verset precedent": ('SET', 'Le '),
    "hommes et les femmes leur lumiere courant": ('SET', 'Les '),
    "bonnes nouvelles des portes de paradis": ('SET', 'Les '),
    "hypocrites appeles de leur lumiere": ('SET', 'Les '),
    "amis d'allah et des messagers": ('SET', 'Les '),
    "rappel de la demeure": ('SET', 'Le '),
    "rapporta 8 210 hadiths": ('SET', 'Elle '),
    "mourut a nishapur en 468 h": ('SET', 'Il '),
    "notices biographiques des savants mentionnes": ('SET', 'Les '),
}
MANUAL2 = [
    ('ls manière de l’exprimer', 'La manière de l’exprimer'),
]

def cap_form(word, txt, pos, next_word):
    m = re.match(r"^[A-ZÀ-Þ][A-ZÀ-Þ'\u2019-]+$", next_word or '')
    if m and len(next_word) >= 2:
        return word.upper()
    before = txt[:pos].replace('\u202f', ' ')
    if not before.strip() or re.search(r'(?:[.!?;:]|«)\s*$', before):
        return word[0].upper() + word[1:]
    return word

def recover(txt, nh, pos, end):
    """Candidat(s) = mot de la leçon immédiatement avant la fenêtre de mots
    qui suit la troncature. Fenêtre décroissante 5→2 mots (citations
    elliptiques), tolère apostrophe/ponctuation avant la fenêtre."""
    after_raw = txt[end:end + 110]
    wa_full = norm_text(after_raw).split()
    cands = []
    for size in (5, 4, 3, 2):
        wa = wa_full[:size]
        if len(wa) < 2:
            break
        pat = r"(?:^|[\s'’\u02be\u02bf(\[,;:»])" + re.escape(' '.join(wa))
        ms = list(re.finditer(pat, nh))
        if ms:
            for m in ms:
                toks = nh[:m.start()].rstrip().split()
                if toks:
                    cands.append(toks[-1])
            break
    return cands

def fix_troncations(txt, nh):
    actions, resid = [], []
    for _pass in range(30):
        m = None
        for m in re.finditer(r'(?:^|(?<=[\s(«\u202f\u00a0]))(ls|lle|l)( (?=[a-zà-ÿ]))', txt):
            tok = m.group(1)
            pos, end = m.start(), m.end()
            window = txt[max(0, pos - 90):pos + 90]
            if re.search(r'artéfact|consigné|parasite', window, re.I):
                continue
            sig = norm_text(txt[end:end + 70])
            hit = next(((a, r) for sg, (a, r) in MANUAL.items() if sig.startswith(sg) or sg in sig), None)
            if hit:
                act, rep = hit
                txt = txt[:pos] + txt[end:] if act == 'DEL' else txt[:pos] + rep + txt[end:]
                actions.append((tok, act))
                break
            done2 = False
            for frag, rep in MANUAL2:
                if txt[pos:pos + len(frag)] == frag:
                    txt = txt[:pos] + rep + txt[pos + len(frag):]
                    actions.append((tok, 'SET2'))
                    done2 = True
                    break
            if done2:
                break
            cands = recover(txt, nh, pos, end)
            nxt = txt[end:].split()
            next_word = nxt[0] if nxt else ''
            rep = None
            if cands:
                cc = Counter(cands).most_common()
                if len(cc) > 1 and cc[0][1] == cc[-1][1]:
                    resid.append((tok, sig[:60], sorted(set(cands))))
                    continue
                c = cc[0][0]
                if c in WH:
                    rep = cap_form(c, txt, pos, next_word) + ' '
                elif c == 'l':
                    hi = cap_form('l', txt, pos, next_word)[0].isupper()
                    rep = ('L’' if hi else 'l’')
                elif "'" in c:
                    parts = c.split("'")
                    if parts[0] == 'l':
                        rep = cap_form(c, txt, pos, next_word).replace("'", AP) + ' '
                    else:
                        rep = cap_form(parts[-1], txt, pos, next_word) + ' '
                else:
                    resid.append((tok, sig[:60], sorted(set(cands))))
                    continue
            else:
                resid.append((tok, sig[:60], []))
                continue
            txt = txt[:pos] + rep + txt[end:]
            actions.append((tok, rep))
            break
        else:
            break  # plus aucun match
        if not re.search(r'(?:^|(?<=[\s(«\u202f\u00a0]))(ls|lle|l)( (?=[a-zà-ÿ]))', txt):
            break
    return txt, actions, resid

def fix_guillemets(txt):
    actions = []
    for _ in range(15):
        stack = []
        orphan = None
        for m in re.finditer(r'[«»]', txt):
            if m.group(0) == '«':
                stack.append(m.start())
            elif stack:
                stack.pop()
            else:
                orphan = m.start()
                break
        if orphan is None and not stack:
            return txt, actions
        if stack:
            op = stack[-1]
            nxt = txt.find('«', op + 1)
            if nxt == -1:
                actions.append(('RESID-unclosed', op))
                return txt, actions
            seg = txt[op + 1:nxt]
            puncts = [m.start() for m in re.finditer(r'[,;:]', seg)]
            ins = op + 1 + (puncts[-1] if puncts else len(seg.rstrip()))
            txt = txt[:ins] + '\u202f»' + txt[ins:]
            actions.append(('»-inséré', ins))
        else:
            prev = txt.rfind('»', 0, orphan)
            # insérer « juste avant le premier mot après le » précédent
            mm = re.search(r'\S', txt[prev + 1:orphan])
            ins = prev + 1 + (mm.start() if mm else 0)
            txt = txt[:ins] + '« ' + txt[ins:]
            actions.append(('«-inséré', ins))
    return txt, actions

def main():
    stats = Counter()
    residus = []
    for p in sorted(CDIR.glob('*.json')):
        slug = p.stem
        d = json.loads(p.read_text('utf-8'))
        com = d.get('commentaires', {})
        b = json.loads((BDIR / f'{slug}.json').read_text('utf-8'))
        les = {l['docId']: l for l in b.get('lessons', [])}
        intro = b.get('intro') or {}
        if intro.get('docId'):
            les[intro['docId']] = intro
        plains = {k: norm_text(l.get('htmlFr') or '') for k, l in les.items()}
        touched = False

        def do(fkey, txt, nh):
            nonlocal touched
            if not txt:
                return txt
            t2, actions, resid = fix_troncations(txt, nh)
            seen_r = set()
            for r in resid:
                if r[1] in seen_r:
                    continue
                seen_r.add(r[1])
                residus.append([slug, k, fkey, r[0], r[1], r[2]])
            if actions:
                stats['tronc_fix'] += len(actions)
                touched = True
            t2, qacts = fix_guillemets(t2)
            if qacts:
                stats['guil_fix'] += len(qacts)
                touched = True
                for a in qacts:
                    if a[0].startswith('RESID'):
                        residus.append([slug, k, fkey, 'QUOTE', a, ''])
            t3 = re.sub(r'(?<=[A-Za-zÀ-ÿ])\u202f(?=[A-Za-zÀ-ÿ])', ' ', t2)
            if t3 != t2:
                stats['thin_fix'] += 1
                touched = True
            return t3

        for k, e in com.items():
            nh = plains.get(k, '')
            nr = do('resume', e.get('resume') or '', nh)
            if nr != (e.get('resume') or ''):
                e['resume'] = nr
            for i, n in enumerate(e.get('notes') or []):
                if isinstance(n, dict):
                    nn = do(f'notes[{i}]', str(n.get('note') or ''), nh)
                    if nn != str(n.get('note') or ''):
                        n['note'] = nn
            for i, s in enumerate(e.get('points') or []):
                nn = do(f'points[{i}]', str(s), nh)
                if nn != str(s):
                    e['points'][i] = nn
            na = do('avertissement', e.get('avertissement') or '', nh)
            if na != (e.get('avertissement') or ''):
                e['avertissement'] = na
        if touched:
            (CDIR / f'{slug}.json').write_text(
                json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
            stats['files'] += 1
    print('stats:', dict(stats))
    print('résidus:', len(residus))
    for r in residus[:80]:
        print('   ', r)
    (OUT / 'residu-texte.json').write_text(
        json.dumps(residus, ensure_ascii=False, indent=2), encoding='utf-8')

if __name__ == '__main__':
    main()
