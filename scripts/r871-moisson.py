#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R871 phase 2 — moisson des paires (translit → arabe) sur le balisage corrigé
# + statistiques de couverture : combien d'occurrences "première occurrence par leçon"
# sont couvertes par les N formes les plus fréquentes.
import json, re, os, collections

BOOKS = "/home/z/my-project/minhaj-repo/content/books"
CONT_AR = re.compile(r"[ʾʿāīūṭḍṣḥẓĀĪŪṬḌṢḤẒšŠǧǦṯṮḏḎḫḪḡḠġĠḳḵ]")

pairs = collections.defaultdict(collections.Counter)   # forme -> Counter(arabe)
firstocc = collections.Counter()                       # forme -> nb docs (première occ par leçon)

def gloss_of(h, end):
    m = re.match(r'\s*<span[^>]*>\s*\(?([^<]{1,40}?)\)?\s*</span>', h[end:end + 240])
    if not m:
        return None
    ar = m.group(1).strip()
    # filtre : l'arabe d'une glose = lettres + harakat, sans ponctuation lourde
    if not ar or re.search(r'[.,;:!?«»"“”()—–]', ar):
        return None
    if len(ar) > 30:
        return None
    return ar

books = sorted(f for f in os.listdir(BOOKS) if f.endswith(".json"))
for fn in books:
    d = json.load(open(f"{BOOKS}/{fn}", encoding="utf-8"))
    docs = ([d["intro"]] if d.get("intro") else []) + d.get("lessons") or []
    for x in docs:
        if not x: continue
        h = x.get("htmlFr") or ""
        if not h.strip(): continue
        seen = set()
        for m in re.finditer(r'<em>([^\W_][^<]{0,40}?)</em>', h):
            term = m.group(1)
            if not CONT_AR.search(term):
                continue
            end = m.end()
            if re.match(r'\s*<span', h[end:end + 24]):
                g = gloss_of(h, end)
                if g:
                    pairs[term][g] += 1
                continue
            if term not in seen:
                seen.add(term)
                firstocc[term] += 1

# ---- export ----
out_pairs = {k: v.most_common(1)[0][0] if len(v) == 1 else dict(v) for k, v in pairs.items()}
json.dump(out_pairs, open("/home/z/my-project/scripts/r871-paires.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)

print("formes avec paire moissonnée :", len(pairs))
multi = [k for k, v in pairs.items() if len(v) > 1]
print("formes à gloses multiples    :", len(multi))
print()
# ---- couverture cumulée ----
freq = sorted(firstocc.items(), key=lambda kv: -kv[1])
total = sum(firstocc.values())
print("total occurrences première-leçon :", total, "| formes :", len(firstocc))
for N in [500, 1000, 2000, 3000, 5000, 8000]:
    cover = sum(c for _, c in freq[:N])
    print(f"  top {N:5d} formes → {cover:6d} occ ({100*cover/total:.1f}%)")
print()
print("formes couvertes par la moisson :", sum(1 for k in pairs if k in firstocc), "/", len(firstocc))
cov_occ = sum(c for k, c in firstocc.items() if k in pairs)
print(f"occ couvertes par la moisson    : {cov_occ} ({100*cov_occ/total:.1f}%)")
# réutilisation du LEX fiqh-1ep
import importlib.util
spec = importlib.util.spec_from_file_location("lex", "/home/z/my-project/minhaj-repo/scripts/r870-lexique-arabe-fiqh1ep.py")
# on ne peut pas exécuter le script entier (il réécrit fiqh-1ep) : extraction du dict LEX
lex_src = open("/home/z/my-project/minhaj-repo/scripts/r870-lexique-arabe-fiqh1ep.py", encoding="utf-8").read()
m = re.search(r'LEX = \{(.*?)\n\}', lex_src, re.S)
ns = {}
exec("LEX = {" + m.group(1) + "\n}", ns)
LEX = ns["LEX"]
lex_cover = [k for k in firstocc if k in LEX]
cov2 = sum(firstocc[k] for k in lex_cover)
print("formes couvertes par LEX fiqh-1ep :", len(lex_cover), f"({cov2} occ, {100*cov2/total:.1f}%)")
union = set(pairs) | set(LEX)
cov3 = sum(firstocc[k] for k in firstocc if k in union)
print(f"union moisson+LEX : {len(union)} formes → {cov3} occ ({100*cov3/total:.1f}%)")
# top formes NON couvertes
rest = [(k, c) for k, c in freq if k not in union]
print()
print("top 40 formes NON couvertes :")
for k, c in rest[:40]:
    print(f"  {c} × {k!r}")
rest_occ = sum(c for _, c in rest)
print(f"\nreste : {len(rest)} formes, {rest_occ} occ ({100*rest_occ/total:.1f}%)")
