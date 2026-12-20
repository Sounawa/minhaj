#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R866 — Audit FINAL du corpus : sépare les DÉFAUTS DURS (bloquants) des CONVENTIONS
# documentées (miroir du tirage / squelette template), verdict exit 1 uniquement si un dur.
#
# DÉFAUTS DURS (critère R862/R865 étendu au corpus, couche FR) :
#   D1 apostrophes droites U+0027 dans les nœuds texte htmlFr (hors spans rtl/ar) et titleFr
#   D2 arabe hors span dans htmlFr
#   D3 balises déséquilibrées (h1..dd) dans htmlFr
#   D4 <p> vide dans htmlFr ; <h1> vide ou MULTIPLE dans htmlFr (0 h1 = légitime, muqaddimas)
#   D5 badge de RÉFÉRENCE vide ([…رقم:] / […numero:] sans numéro ni …) dans html ou htmlFr
#   D6 crochet parasite ]] / [[ dans un paragraphe à crochets déséquilibrés (faute de frappe ;
#      les imbriquations légitimes restent équilibrées par paragraphe)
#   D7 artefacts ?? / 【】 / TODO / XXX / undefined / NaN dans nœuds fr
#   D8 JSON invalide
#   D9 U+02BC résiduel (la convention corpus est U+2019 pour l'élision française)
# CONVENTIONS (non bloquantes, dénombrées pour le registre) :
#   C1 citation « » traversant des paragraphes (profondeur cohérente : jamais <0, 0 à la fin)
#   C2 citation traversant des spans RTL (guillemets du tirage transcrits)
#   C3 crochets imbriqués [x [y]] (consignations éditoriales)
#   C4 crochets [Label :] éditoriaux finissant par deux-points
#   C5 ﷺ présent dans les nœuds fr (livres antérieurs à R862)
#   C6 paires mixtes «…» / “…” miroir de la typographie du tirage (pile propre)
import json, os, re, sys

ROOT = "/home/z/my-project/minhaj-repo/content/books"
AR = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDF9\uFDFB-\uFDFF\uFE70-\uFEFF]")
REF_BADGE = re.compile(r"\[[^\[\]]*(?:رقم|الرقم|numéro|n°)\s*[:：]\s*\]")
LBL_BADGE = re.compile(r"\[[^\[\]]*[:：]\s*\]")

def fr_nodes(html):
    h = re.sub(r'<span[^>]*dir="rtl"[^>]*>.*?</span>', '\x01', html, flags=re.S)
    h = re.sub(r'<span[^>]*lang="ar"[^>]*>.*?</span>', '\x01', h, flags=re.S)
    h = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', h, flags=re.S)
    return re.sub(r'<[^>]+>', '\x00', h)

durs, convs = [], []
books = sorted(f for f in os.listdir(ROOT) if f.endswith(".json"))
for fn in books:
    try:
        b = json.load(open(f"{ROOT}/{fn}", encoding="utf-8"))
    except Exception as e:
        durs.append((fn, "*", "D8_JSON_invalide", str(e)[:80])); continue
    docs = ([b["intro"]] if b.get("intro") else []) + b.get("lessons", [])
    for d in docs:
        if not d: continue
        did = d.get("docId", "?")
        h = d.get("htmlFr") or ""
        if h.strip():
            t = fr_nodes(h)
            # D1
            n = t.count("'")
            if n: durs.append((fn, did, "D1_apostrophe_droite_fr", str(n)))
            if "'" in (d.get("titleFr") or ""):
                durs.append((fn, did, "D1_apostrophe_droite_titleFr", ""))
            # D9
            if "\u02BC" in t: durs.append((fn, did, "D9_U02BC_residuel", str(t.count("\u02BC"))))
            # D2
            na = len(AR.findall(t))
            if na: durs.append((fn, did, "D2_arabe_hors_span", str(na)))
            # D3
            for tag in ["h1","h2","h3","h4","p","ul","ol","li","table","tr","td","th",
                        "blockquote","strong","em","b","i","sup","sub","dl","dt","dd"]:
                o = len(re.findall(rf"<{tag}[ >]", h)); c = len(re.findall(rf"</{tag}>", h))
                if o != c: durs.append((fn, did, "D3_balise", f"{tag}:{o}o/{c}f"))
            # D4
            if re.search(r"<p(?:\s[^>]*)?>\s*(?:&nbsp;)?\s*</p>", h):
                durs.append((fn, did, "D4_p_vide_fr", ""))
            nh = len(re.findall(r"<h1[ >]", h))
            if nh > 1: durs.append((fn, did, "D4_h1_multiple", str(nh)))
            if re.search(r"<h1(?:\s[^>]*)?>\s*</h1>", h): durs.append((fn, did, "D4_h1_vide", ""))
            # D7
            for pat, lab in [(r"\?\?", "??"), (r"【", "【"), (r"】", "】"),
                             (r"TODO", "TODO"), (r"XXX", "XXX"),
                             (r"undefined", "undefined"), (r"NaN", "NaN")]:
                nm = len(re.findall(pat, t))
                if nm: durs.append((fn, did, "D7_artefact", f"{lab}:{nm}"))
            # C5
            nf = t.count("ﷺ")
            if nf: convs.append((fn, did, "C5_fi_dans_fr", str(nf)))
            # C1/C6/C7 : critère dur officiel = équilibre « » par DOC sur le brut (qa_corpus) ;
            # la pile complète « » “ ” (nœuds fr) = diagnostic : orphelins → observation C7
            no, nc = h.count("«"), h.count("»")
            if no != nc: durs.append((fn, did, "D_guillemets_brut", f"{no}«/{nc}»"))
            stack = []; orphan = 0; cross = 0
            for ch in t:
                if ch in "«“": stack.append(ch)
                elif ch in "»”":
                    if not stack: orphan += 1
                    else:
                        o = stack.pop()
                        if (o, ch) in (("«", "”"), ("“", "»")): cross += 1
            if orphan or stack:
                convs.append((fn, did, "C7_marques_non_appariees_style_ancien", f"orph={orphan},residu={len(stack)}"))
            elif cross:
                convs.append((fn, did, "C6_paire_mixte_miroir_tirage", str(cross)))
            # C1 (inventaire) : imbalances par paragraphe qui se compensent entre eux
            npar = 0
            for p in re.split(r"(?=<p[ >])", h):
                pt = fr_nodes(p)
                if pt.count("«") != pt.count("»"): npar += 1
            if npar: convs.append((fn, did, "C1_quote_multo_parag", f"{npar} par."))
            # C2
            for m in re.finditer(r'<span[^>]*dir="rtl"[^>]*>(.*?)</span>', h, flags=re.S):
                if m.group(1).count("«") != m.group(1).count("»"):
                    convs.append((fn, did, "C2_span_rtl_quote_tirage", ""))
        # D5 / D6 / C3 / C4 sur html et htmlFr
        for field in ("html", "htmlFr"):
            v = d.get(field) or ""
            if not v: continue
            for m in REF_BADGE.finditer(v):
                durs.append((fn, did, f"D5_badge_reference_vide_{field}", m.group(0)[:40]))
            for i, p in enumerate(re.split(r"(?=<p[ >])", v)):
                if ("[[" in p or "]]" in p) and (p.count("[") != p.count("]")):
                    durs.append((fn, did, f"D6_crochet_parasite_{field}", f"p{i}"))
            nnest = len(re.findall(r"\[\w[^\[\]]{0,80}\[[^\[\]]{1,80}\]\]", v))
            if nnest: convs.append((fn, did, f"C3_crochets_imbriques_{field}", str(nnest)))
            nlab = len(LBL_BADGE.findall(v))
            if nlab: convs.append((fn, did, f"C4_crochet_label_{field}", str(nlab)))

print(f"{len(books)} livres — DÉFAUTS DURS : {len(durs)} — CONVENTIONS documentées : {len(convs)}")
if durs:
    print()
    print("!!! DÉFAUTS DURS :")
    for x in durs: print("   ", x)
import collections
if convs:
    c = collections.Counter(x[2].split("_")[0] for x in convs)
    print("   conventions :", dict(c))
print()
if durs:
    sys.exit(1)
print("=== AUDIT FINAL R866 : 0 DÉFAUT DUR — corpus propre ===")
