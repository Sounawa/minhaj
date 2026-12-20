#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R866 — Audit indépendant complet de TOUS les livres (PAREIL POUR LES AUTRES)
# Critères :
#   A) apostrophes droites U+0027 dans les nœuds texte fr (hors spans RTL/lang ar)   = DUR
#   B) « » déséquilibrés par paragraphe (nodes fr) + équilibre interne des spans RTL = DUR
#   C) balises déséquilibrées (h1..dd)                                               = DUR
#   D) arabe hors span dans htmlFr                                                   = DUR
#   E) badges vides [X:] ar / doubles crochets ]] [[                                 = DUR
#   F) artefacts : ?? , 【】, TODO, XXX, undefined, NaN, <p> vide                    = DUR
#   G) ﷺ dans les nœuds texte fr (convention R862 : épellation complète)             = info
#   H) recensement codepoints apostrophe fr : U+2019 vs U+02BC par livre             = info
#   I) h1 multiples par doc                                                          = DUR
# Sortie : résumé par livre + liste des défauts ; exit 1 si un défaut DUR existe.
import json, os, re, sys

ROOT = "/home/z/my-project/minhaj-repo/content/books"
AR = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDF9\uFDFB-\uFDFF\uFE70-\uFEFF]")

def fr_nodes(html):
    h = re.sub(r'<span[^>]*dir="rtl"[^>]*>.*?</span>', '\x01', html, flags=re.S)
    h = re.sub(r'<span[^>]*lang="ar"[^>]*>.*?</span>', '\x01', h, flags=re.S)
    h = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', h, flags=re.S)
    return re.sub(r'<[^>]+>', '\x00', h)

hard = []          # (livre, docId, critère, détail)
info = []          # observations non bloquantes
books = sorted(f for f in os.listdir(ROOT) if f.endswith(".json"))
print(f"{len(books)} livres JSON")
for fn in books:
    try:
        b = json.load(open(f"{ROOT}/{fn}", encoding="utf-8"))
    except Exception as e:
        hard.append((fn, "*", "JSON_invalide", str(e)[:80])); continue
    docs = ([b["intro"]] if b.get("intro") else []) + b.get("lessons", [])
    cp = {"U2019": 0, "U02BC": 0}
    fr_docs = 0
    for d in docs:
        if not d:
            continue
        did = d.get("docId", "?")
        h = d.get("htmlFr") or ""
        if h.strip():
            fr_docs += 1
            t = fr_nodes(h)
            # A) apostrophes droites
            n = t.count("'")
            if n: hard.append((fn, did, "A_apostrophe_droite", str(n)))
            # B) guillemets par paragraphe (nodes fr)
            for i, p in enumerate(re.split(r"(?=<p[ >])", h)):
                pt = fr_nodes(p)
                po, pc = pt.count("«"), pt.count("»")
                if po != pc:
                    hard.append((fn, did, "B_guillemets_paragraphe", f"p{i}: {po}«/{pc}»"))
            # B2) équilibre interne des spans RTL
            for m in re.finditer(r'<span[^>]*dir="rtl"[^>]*>(.*?)</span>', h, flags=re.S):
                so, sc = m.group(1).count("«"), m.group(1).count("»")
                if so != sc:
                    hard.append((fn, did, "B2_span_rtl_guillemets", f"{so}«/{sc}»"))
            # C) balises
            for tag in ["h1","h2","h3","h4","p","ul","ol","li","table","tr","td","th",
                        "blockquote","strong","em","b","i","sup","sub","dl","dt","dd"]:
                o = len(re.findall(rf"<{tag}[ >]", h)); c = len(re.findall(rf"</{tag}>", h))
                if o != c: hard.append((fn, did, "C_balise", f"{tag}:{o}o/{c}f"))
            # D) arabe hors span
            na = len(AR.findall(t))
            if na: hard.append((fn, did, "D_arabe_hors_span", str(na)))
            # F) artefacts
            for pat, lab in [(r"\?\?", "??"), (r"【", "【"), (r"】", "】"),
                             (r"TODO", "TODO"), (r"XXX", "XXX"),
                             (r"undefined", "undefined"), (r"NaN", "NaN")]:
                nm = len(re.findall(pat, t))
                if nm: hard.append((fn, did, "F_artefact", f"{lab}:{nm}"))
            # F2) paragraphes vides
            nv = len(re.findall(r"<p(?:\s[^>]*)?>\s*(?:&nbsp;)?\s*</p>", h))
            if nv: hard.append((fn, did, "F2_p_vide", str(nv)))
            # G) ﷺ dans nœuds fr (info)
            nf = t.count("ﷺ")
            if nf: info.append((fn, did, "G_fi_dans_fr", str(nf)))
            # I) h1 multiples
            nh = len(re.findall(r"<h1[ >]", h))
            if nh > 1: hard.append((fn, did, "I_h1_multiples", str(nh)))
            cp["U2019"] += t.count("\u2019"); cp["U02BC"] += t.count("\u02BC")
        # E) badges vides / doubles crochets (champs ar + fr bruts)
        for field in ("html", "htmlFr"):
            v = d.get(field) or ""
            if not v: continue
            nb = len(re.findall(r"\[[^\[\]]*[:：]\s*\]", v))
            if nb: hard.append((fn, did, f"E_badge_vide_{field}", str(nb)))
            nd = v.count("]]") + v.count("[[")
            if nd: hard.append((fn, did, f"E_double_crochet_{field}", str(nd)))
        # titre fr : apostrophe droite
        tf = d.get("titleFr") or ""
        if "'" in tf: hard.append((fn, did, "A2_titleFr_apostrophe", tf[:40]))
    tot = cp["U2019"] + cp["U02BC"]
    print(f"  {fn.replace('.json',''):<26} docs_fr={fr_docs:>3}  U+2019={cp['U2019']:>5}  U+02BC={cp['U02BC']:>5}"
          + ("   MIXTE" if cp["U2019"] and cp["U02BC"] else ""))

print()
if info:
    print("— Observations (non bloquant) :")
    for x in info: print("   ", x)
print()
if hard:
    print(f"!!! {len(hard)} DEFAUTS DURS :")
    for x in hard: print("   ", x)
    sys.exit(1)
print("=== AUDIT CORPUS COMPLET : 0 DEFAUT DUR ===")
