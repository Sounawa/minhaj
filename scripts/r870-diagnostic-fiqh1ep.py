#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Diagnostic complet fiqh-1ep : inventaire exhaustif des défauts de contenu signalés
# (a) balises <em> cassées en plein mot   (b) parenthèses à l'intérieur des spans RTL
# (c) tirets cadratins " — " en texte fr  (d) translittérations sans mot arabe
# (e) apostrophes dédoublées              (f) divers : doubles espaces, ponctuation volante
import json, re, collections, unicodedata

F = "/home/z/my-project/minhaj-repo/content/books/fiqh-1ep.json"
d = json.load(open(F, encoding="utf-8"))
docs = ([("intro", d["intro"])] if d.get("intro") else []) + [("l"+str(i+1), l) for i, l in enumerate(d["lessons"])]

AR = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFD\uFE70-\uFEFF]")

def fr_text(h):
    """texte fr : spans arabes remplacés par ⟦ar⟧, balises retirées"""
    h2 = re.sub(r'<span[^>]*dir="rtl"[^>]*>.*?</span>', ' ⟦ar⟧ ', h, flags=re.S)
    h2 = re.sub(r'<span[^>]*lang="ar"[^>]*>.*?</span>', ' ⟦ar⟧ ', h2, flags=re.S)
    h2 = re.sub(r'<[^>]+>', '', h2)
    return h2

em_brk = collections.Counter()
par_in_span = []
dashes = collections.Counter()
dash_ctx = []
translits = collections.Counter()
dbl_apos = []
misc = collections.Counter()

for where, x in docs:
    h = x.get("htmlFr") or ""
    if not h.strip():
        continue
    did = x.get("docId", where)
    # (a) em cassé : </em> suivi direct de lettres/hamza
    for m in re.finditer(r'<em>[^<]{1,40}</em>([A-Za-zÀ-ÿʾʿʼāīūṭḍṣḥẓĀĪŪṬḌṢḤẒā-]{1,20})', h):
        em_brk[m.group(0)[:60]] += 1
    # (b) parenthèse(s) à l'intérieur d'un span rtl en htmlFr
    for m in re.finditer(r'<span[^>]*dir="rtl"[^>]*>([^<]*)</span>', h):
        inner = m.group(1)
        if "(" in inner or ")" in inner:
            par_in_span.append((did, m.group(0)[:80]))
    # (c) tirets cadratins en texte fr
    t = fr_text(h)
    for m in re.finditer(r'.{22}\u2014.{22}', t):
        dash_ctx.append((did, m.group(0).replace("\n", " ")))
    dashes[did] = t.count("\u2014")
    # (d) translittérations <em> sans arabe à côté
    for m in re.finditer(r'<em>([a-zāīūṭḍṣḥẓʾʿĀĪŪṬḌṢḤẒA-Zʾʿ][^<]{0,40}?)</em>(?!\s*<span)', h):
        # contexte : y a-t-il un span arabe dans les 30 car suivants ?
        after = h[m.end():m.end()+40]
        if not re.match(r'\s*<span', after):
            translits[m.group(1)] += 1
    # (e) apostrophes dédoublées
    for m in re.finditer(r'[\u2019\u02bc\u0027]{2,}|[\u2019\u02bc\u0027][\u2019\u02bc\u0027]', h):
        ctx = h[max(0,m.start()-30):m.end()+20]
        dbl_apos.append((did, ctx.replace("\n", " ")))
    # (f) divers
    if re.search(r'  +', fr_text(h)): misc["doubles_espaces"] += len(re.findall(r'  +', fr_text(h)))
    if re.search(r'[a-zà-ÿ] ;', fr_text(h)): misc["espace_avant_ptvirgule"] += len(re.findall(r'[a-zà-ÿ] ;', fr_text(h)))
    if "ﷺ" in fr_text(h): misc["fí_dans_fr"] += fr_text(h).count("ﷺ")

print("=== (a) EM CASSÉS ===", sum(em_brk.values()), "occurrences,", len(em_brk), "formes")
for k, v in em_brk.most_common(25): print("  ", v, "×", k)
print()
print("=== (b) PARENTHÈSES DANS SPAN RTL ===", len(par_in_span))
for x in par_in_span[:12]: print("  ", x[0], "|", x[1])
print()
print("=== (c) TIRETS — PAR DOC ===", sum(dashes.values()))
print("   par doc:", dict(list(dashes.items())[:12]))
print("   échantillon contextes:")
for x in dash_ctx[:18]: print("   ", x[0], "|", x[1])
import collections as c2
# caractères juste après le tiret
nxt = c2.Counter()
for _, x in dash_ctx:
    i = x.index("—")
    nxt[x[i+1:i+2]] += 1
print("   après — :", dict(nxt.most_common(10)))
prev = c2.Counter()
for _, x in dash_ctx:
    i = x.index("—")
    prev[x[i-1:i]] += 1
print("   avant — :", dict(prev.most_common(10)))
print()
print("=== (d) TRANSLITTÉRATIONS SANS ARABE ===", sum(translits.values()), "occurrences,", len(translits), "formes")
for k, v in translits.most_common(60): print("  ", v, "×", k)
print()
print("=== (e) APOSTROPHES DOUBLÉES ===", len(dbl_apos))
for x in dbl_apos[:10]: print("  ", x[0], "|", x[1])
print()
print("=== (f) DIVERS ===", dict(misc))
