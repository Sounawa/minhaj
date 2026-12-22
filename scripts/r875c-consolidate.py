#!/usr/bin/env python3
# R875-C — consolidation de la couche commentaires (34 fichiers, 948 entrées)
# Phase --dump : diagnostics + propositions de récupération depuis la leçon
# Phase --apply : écriture des correctifs (idempotence par re-run)
#
# Familles traitées :
#   T  troncatures « ls » / « l » (articles/pronoms amputés) — récupération
#      du littéral de la leçon par fenêtre de mots suivants ; table manuelle
#      en dernier ressort
#   Q  guillemets déséquilibrés : imbriquations «…«…»…» → " ", » orphelins
#   E  espace fine U+202F ENTRE deux lettres → espace ordinaire
#   V  vocabulaire : « ar » latin → translit (normalisation du schéma)
#   A  avertissement standard manquant
#   N  cibles de notes non ancrées → recalage sur les rubriques réelles
import json, re, sys, unicodedata, html as htmllib
from pathlib import Path
from collections import Counter, defaultdict

REPO = Path("/home/z/my-project/minhaj-repo")
CDIR = REPO / "content" / "commentaires"
BDIR = REPO / "content" / "books"
AP = '\u2019'
AR_RE = re.compile(r'[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF\uFDFD]')

WARN = ("Ce commentaire est un guide de lecture du manuel\u00a0; en cas de "
        "divergence d\u2019expression, le manuel et sa traduction savante font foi.")

def norm_text(t):
    """Normalisation de comparaison : sans balises, sans arabe, sans diacritiques."""
    t = htmllib.unescape(t)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = AR_RE.sub(' ', t)
    t = t.replace('\ufdfa', ' ').replace('\u00a0', ' ').replace('\u202f', ' ')
    t = t.replace(AP, "'").replace('\u02be', "'").replace('\u02bf', "'")
    t = unicodedata.normalize('NFD', t)
    t = ''.join(c for c in t if not unicodedata.category(c).startswith('M'))
    t = t.replace('’', "'")
    t = re.sub(r'[^a-z0-9 A-Za-z]', ' ', t.lower())
    return re.sub(r'\s+', ' ', t).strip()

def plain_lesson(h):
    t = htmllib.unescape(h)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = t.replace('\ufdfa', ' ').replace('\u00a0', ' ')
    t = re.sub(r'\s+', ' ', t)
    return t.strip()

def fields(e):
    b = [('resume', 'resume', e.get('resume') or '')]
    b += [(f'notes[{i}]', 'notes', str(n.get('note') or '')) for i, n in enumerate(e.get('notes') or []) if isinstance(n, dict)]
    b += [(f'points[{i}]', 'points', str(s)) for i, s in enumerate(e.get('points') or [])]
    b += [('avertissement', 'avert', e.get('avertissement') or '')]
    return b

MODE = sys.argv[1] if len(sys.argv) > 1 else '--dump'

books = {}
for p in sorted(BDIR.glob('*.json')):
    d = json.loads(p.read_text('utf-8'))
    slug = d.get('livre') or p.stem
    lessons = {l['docId']: l for l in d.get('lessons', [])}
    intro = d.get('intro') or {}
    if intro.get('docId'):
        lessons[intro['docId']] = intro
    books[slug] = lessons

# ============================================================ diagnostics
tronc_prop = []     # (slug, k, field, token, contexte, candidats-lesson)
quo_bad = []        # (slug, k, field, blob) blobs déséquilibrés
thin_bad = []       # espaces fines intra-mot
vocab_lat = []      # ar latin
vocab_empty_ar = []
no_warn = []
changed = Counter()

for p in sorted(CDIR.glob('*.json')):
    slug = p.stem
    d = json.loads(p.read_text('utf-8'))
    com = d.get('commentaires', {})
    les = books.get(slug, {})
    book_plains = {k: norm_text(l.get('htmlFr') or '') for k, l in les.items()}
    mod = False
    for k, e in com.items():
        nh = book_plains.get(k, '')
        for fname, fkey, txt in fields(e):
            if not txt:
                continue
            # ---- T : troncatures
            ntxt = norm_text(txt)
            for m in re.finditer(r'(?:^|[\s(«\u202f])((?:ls|l)\s)(?=[a-zà-ÿ])', txt):
                pos = m.start(1)
                # contexte suivant : jusqu'à 6 mots
                tail = ntxt and None
            # (le vrai travail de T se fait via les positions du texte BRUT)
            for m in re.finditer(r'(?:^|(?<=[\s(«\u202f\u00a0]))(ls|l)( (?=[a-zà-ÿ]))', txt):
                tok = m.group(1)
                start = m.start()
                after_raw = txt[m.end():m.end() + 70]
                after_n = norm_text(after_raw)
                words_after = after_n.split()[:5]
                cand = Counter()
                if words_after:
                    pat = ' ' + ' '.join(words_after)
                    for mm in re.finditer(re.escape(pat), nh):
                        # mot immédiatement avant dans la leçon
                        before = nh[:mm.start()].split()
                        if before:
                            cand[before[-1]] += 1
                    # aussi en tout début de leçon
                    if nh.startswith(' '.join(words_after)):
                        cand['<DEBUT>'] += 1
                if cand:
                    uniq = set(cand)
                    tronc_prop.append((slug, k, fname, tok, ' '.join(words_after[:4]), dict(cand)))
                else:
                    tronc_prop.append((slug, k, fname, tok, ' '.join(words_after[:4]), {}))
            # ---- Q : guillemets
            if txt.count('«') != txt.count('»'):
                quo_bad.append((slug, k, fname, txt))
            # ---- E : espace fine intra-mot
            if re.search(r'[A-Za-zÀ-ÿ]\u202f[A-Za-zÀ-ÿ]', txt):
                thin_bad.append((slug, k, fname, txt))
        # ---- V : vocab
        for i, v in enumerate(e.get('vocabulaire') or []):
            if not isinstance(v, dict):
                continue
            ar_s = str(v.get('ar') or '').strip()
            tr_s = str(v.get('translit') or '').strip()
            if ar_s and not tr_s and not AR_RE.search(ar_s):
                vocab_lat.append((slug, k, i, ar_s[:40]))
            if not ar_s and not tr_s:
                vocab_empty_ar.append((slug, k, i, str(v.get('fr') or '')[:60]))
        if not (e.get('avertissement') or '').strip():
            no_warn.append((slug, k))

print(f'TRUNCATIONS (ls|l)        : {len(tronc_prop)}')
print(f'GUILLEMETS déséquilibrés  : {len(quo_bad)}')
print(f'ESPACES FINES intra-mot   : {len(thin_bad)}')
print(f'VOCAB ar latin sans translit : {len(vocab_lat)}')
print(f'VOCAB ar et translit vides   : {len(vocab_empty_ar)}')
print(f'SANS AVERTISSEMENT        : {len(no_warn)}')
print()

# résumé des récupérations
ok = sum(1 for t in tronc_prop if t[5])
uniq_ok = sum(1 for t in tronc_prop if len(t[5]) == 1)
multi = sum(1 for t in tronc_prop if len(t[5]) > 1)
print(f'récupérables uniques : {uniq_ok} ; multi-candidats : {multi} ; sans candidat : {len(tronc_prop) - ok}')
print()
print('=== CANDIDATS MULTIPLES / VIDES (à trier) ===')
seen = Counter()
for slug, k, f, tok, ctx, cand in tronc_prop:
    if len(cand) != 1:
        print(f'  {slug}/{k}/{f} [{tok}] « {ctx} » → {cand}')
        seen[tok] += 1
print()
print('=== TOP CANDIDATS UNIQUES (autorisés automatiquement) ===')
auto_c = Counter()
for slug, k, f, tok, ctx, cand in tronc_prop:
    if len(cand) == 1:
        w = next(iter(cand))
        auto_c[(tok, w)] += 1
for (tok, w), n in auto_c.most_common(30):
    print(f'  [{tok}] → {w} ×{n}')
if MODE == '--dump':
    sys.exit(0)
