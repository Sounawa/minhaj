#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R871 — Diagnostic CORPUS complet (64 livres + couche commentaires)
# Mêmes classes de défauts que le diagnostic R870 (fiqh-1ep), étendues à tout le corpus :
#   (a) balises <em> cassées (suffixe / préfixe / adjacent / jonction apostrophe)
#   (b) parenthèses à l'intérieur des spans RTL
#   (c) tirets cadratins « — » en texte fr (+ titres « — suite »)
#   (d) translittérations sans mot arabe (totales ET première occurrence par leçon)
#   (e) apostrophes dédoublées
#   (f) variantes al-Māʾida + doubles espaces
# Sorties : compteurs globaux, formes manquantes uniques avec contextes,
#           moisson des paires (translit, arabe) déjà présentes dans le corpus.
import json, re, os, collections

ROOT = "/home/z/my-project/minhaj-repo/content"
BOOKS = f"{ROOT}/books"
COMMS = f"{ROOT}/commentaires"

AR = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFD\uFE70-\uFEFF]")
CONT_AR = re.compile(r"[ʾʿāīūṭḍṣḥẓĀĪŪṬḌṢḤẒ]")
MAIDA = re.compile(r"M[aā]['\u2019\u02BE\u02BCʾ]?[iî]d[aā]", re.I)

def fr_text(h):
    h2 = re.sub(r'<span[^>]*dir="rtl"[^>]*>.*?</span>', ' ⟦ar⟧ ', h, flags=re.S)
    h2 = re.sub(r'<span[^>]*lang="ar"[^>]*>.*?</span>', ' ⟦ar⟧ ', h2, flags=re.S)
    return re.sub(r'<[^>]+>', '', h2)

tot = collections.Counter()
per_book = {}
missing = collections.Counter()          # forme translit -> occurrences totales
missing_first = collections.Counter()    # occurrences "première occurrence dans la leçon"
samples = {}                             # forme -> [(livre, doc, contexte)]
pairs = {}                               # translit -> set(arabe) moissonné
em_brk = collections.Counter()
par_in_span = []
dash_ctx = []
maida_hits = []
apos_hits = []
comment_dash = collections.Counter()
comment_translit = collections.Counter()

def scan_book(fn):
    d = json.load(open(f"{BOOKS}/{fn}", encoding="utf-8"))
    docs = ([("intro", d["intro"])] if d.get("intro") else []) \
         + [("l" + str(i + 1), l) for i, l in enumerate(d.get("lessons") or [])]
    b = collections.Counter()
    for where, x in docs:
        if not x: continue
        h = x.get("htmlFr") or ""
        if not h.strip(): continue
        did = str(x.get("docId") or where)
        t = fr_text(h)
        # (a) em cassés
        for m in re.finditer(r'<em>[^<]{1,40}</em>([A-Za-zÀ-ÿʾʿʼāīūṭḍṣḥẓĀĪŪṬḌṢḤẒ-]{1,20})', h):
            b["em_brk"] += 1
            em_brk[m.group(0)[:70]] += 1
        for m in re.finditer(r'(?<![A-Za-zÀ-ÿʾʿʼāīūṭḍṣḥẓĀĪŪṬḌṢḤẒ])([A-Za-zÀ-ÿʾʿʼāīūṭḍṣḥẓĀĪŪṬḌṢḤẒ]{1,15})<em>', h):
            b["em_pre"] += 1
        n_adj = len(re.findall(r"</em><em>", h))
        b["em_adj"] += n_adj
        # (b) parenthèses dans spans rtl
        for m in re.finditer(r'<span[^>]*dir="rtl"[^>]*>([^<]*)</span>', h):
            if "(" in m.group(1) or ")" in m.group(1):
                b["par_span"] += 1
                par_in_span.append((fn, did, m.group(0)[:90]))
        # (c) tirets
        n = t.count("\u2014")
        b["dash"] += n
        if n:
            for m in re.finditer(r'.{25}\u2014.{25}', t):
                if len(dash_ctx) < 40: dash_ctx.append((fn, did, m.group(0).replace("\n", " ")))
        # titre « — suite »
        if re.search(r"\s+\u2014\s+suite\b", x.get("titleFr") or ""): b["title_suite"] += 1
        # (d) translittérations sans arabe
        for m in re.finditer(r'<em>([A-Za-zÀ-ÿʾʿʼāīūṭḍṣḥẓĀĪŪṬḌṢḤẒ][^<]{0,40}?)</em>', h):
            term = m.group(1)
            end = m.end()
            after = h[end:end + 24]
            if re.match(r'\s*<span', after):
                # paire déjà présente → moisson
                mm = re.match(r'\s*<span[^>]*>\s*\(?([^<]*?)\)?\s*</span>', h[end:end + 220])
                if mm and CONT_AR.search(term):
                    pairs.setdefault(term, set()).add(mm.group(1).strip())
                continue
            if not CONT_AR.search(term):
                continue  # mots fr italiques : autre classe (fix_em)
            b["translit_miss"] += 1
            missing[term] += 1
            # première occurrence de cette forme exacte dans ce doc ?
            first_idx = h.find("<em>" + term + "</em>")
            is_first = (first_idx == m.start())
            if is_first:
                missing_first[term] += 1
            if term not in samples:
                samples[term] = []
            if len(samples[term]) < 3:
                i = t.find(term)
                samples[term].append((fn, did, (t[max(0, i - 60):i + 60] if i >= 0 else "?").replace("\n", " ")))
        # (e) apostrophes dédoublées
        for m in re.finditer(r'[\u2019\u02bc\u0027][\u2019\u02bc\u0027]+', h):
            b["apos2"] += 1
            if len(apos_hits) < 20: apos_hits.append((fn, did, h[max(0, m.start() - 40):m.end() + 25].replace("\n", " ")))
        # (f) al-Māʾida variantes + doubles espaces
        for m in MAIDA.finditer(t):
            b["maida"] += 1
            if len(maida_hits) < 30: maida_hits.append((fn, did, m.group(0)))
        b["dbl_sp"] += len(re.findall(r'[a-zà-ÿ]  +[a-zà-ÿ]', t))
    per_book[fn] = b
    tot.update(b)
    return d, docs

books = sorted(f for f in os.listdir(BOOKS) if f.endswith(".json"))
for fn in books:
    scan_book(fn)

# ---- couche commentaires : tirets, apostrophes, translits ----
for fn in sorted(os.listdir(COMMS)):
    if not fn.endswith(".json"): continue
    try:
        d = json.load(open(f"{COMMS}/{fn}", encoding="utf-8"))
    except Exception as e:
        print("ERR comment", fn, e); continue
    def walk(x, key):
        if isinstance(x, str):
            if "\u2014" in x: comment_dash[fn] += x.count("\u2014")
            if re.search(r'[\u2019\u02bc\u0027][\u2019\u02bc\u0027]', x): comment_translit[fn + ":apos2"] += 1
        elif isinstance(x, dict):
            for k, v in x.items(): walk(v, k)
        elif isinstance(x, list):
            for v in x: walk(v, key)
    walk(d, fn)

# ---- rapports ----
print("=== TOTAUX CORPUS (64 livres) ===", dict(tot))
print()
print("=== PAR LIVRE (non nuls) ===")
for fn, b in sorted(per_book.items()):
    nz = {k: v for k, v in b.items() if v}
    if nz: print(f"  {fn.replace('.json','')}: {nz}")
print()
print(f"=== TRANSLITS SANS ARABE : {sum(missing.values())} occurrences, {len(missing)} formes uniques ===")
print(f"    dont 'première occurrence leçon' : {sum(missing_first.values())} occurrences, {len(missing_first)} formes")
print("  top 60 formes (total × forme | 1re-occ) :")
for k, v in missing.most_common(60):
    print(f"    {v} × {k!r} (1re: {missing_first.get(k, 0)})")
print()
print("=== PAIRES MOISSONNÉES ===", len(pairs), "formes")
print()
print("=== EM CASSÉS (top 25) ===", sum(em_brk.values()))
for k, v in em_brk.most_common(25): print("  ", v, "×", k)
print()
print("=== PARENTHÈSES DANS SPANS RTL ===", len(par_in_span))
for x in par_in_span[:15]: print("  ", x[0], x[1], "|", x[2])
print()
print("=== TIRETS — (échantillon) ===")
for x in dash_ctx[:40]: print("  ", x[0], x[1], "|", x[2])
print()
print("=== MAIDA ===", len(maida_hits))
for x in maida_hits[:30]: print("  ", x)
print()
print("=== APOSTROPHES DOUBLÉES ===", len(apos_hits))
for x in apos_hits[:15]: print("  ", x)
print()
print("=== COMMENTAIRES : tirets ===", dict(comment_dash))
print("=== COMMENTAIRES : apostrophes doubles ===", dict(comment_translit))
print()
print("=== « — suite » titres ===", tot["title_suite"])

# ---- exports pour l'étape lexique ----
out = {
    "missing": {k: {"total": v, "first": missing_first.get(k, 0), "samples": samples.get(k, [])}
                for k, v in missing.most_common()},
    "pairs": {k: sorted(v) for k, v in pairs.items()},
}
json.dump(out, open("/home/z/my-project/scripts/r871-missing.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print()
print("export : r871-missing.json (", len(out["missing"]), "formes manquantes,", len(out["pairs"]), "paires )")
