#!/usr/bin/env python3
# Inventaire précis des défauts DURS sur htmlFr de tout le corpus + double crochets/badges vides
# (reprise du chantier R861 après R864 ; scan identique à scripts-ia2/qa_corpus.py + extensions)
import json, os, re, sys

AR = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDF9\uFDFB-\uFDFF\uFE70-\uFEFF]")

def text_nodes(html):
    html2 = re.sub(r'<span[^>]*dir="rtl"[^>]*>.*?</span>', '\x01', html, flags=re.S)
    html2 = re.sub(r'<span[^>]*lang="ar"[^>]*>.*?</span>', '\x01', html2, flags=re.S)
    html2 = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', html2, flags=re.S)
    return re.sub(r'<[^>]+>', '\x00', html2)

books = sorted(os.listdir("content/books"))
print("=" * 90)
print("1) DEFAUTS DURS qa_corpus (apostrophes droites, guillemets déséquilibrés, balises, arabe hors span)")
print("=" * 90)
tot_hard_docs = 0
hard_detail = {}
for fn in books:
    b = json.load(open(f"content/books/{fn}"))
    docs = ([b["intro"]] if b.get("intro") else []) + b.get("lessons", [])
    for d in docs:
        if not d:
            continue
        h = d.get("htmlFr") or ""
        if not h.strip():
            continue
        t = text_nodes(h)
        hard = []
        n_ar = len(AR.findall(t))
        if n_ar: hard.append(f"arabe_hors_span:{n_ar}")
        n_ap = t.count("'")
        if n_ap: hard.append(f"apostrophe_droite:{n_ap}")
        no, nc = h.count("«"), h.count("»")
        if no != nc: hard.append(f"guillemets:{no}«/{nc}»")
        for tag in ["h1","h2","h3","h4","p","ul","ol","li","table","tr","td","th",
                    "blockquote","strong","em","b","i","sup","sub","dl","dt","dd"]:
            o = len(re.findall(rf"<{tag}[ >]", h)); c = len(re.findall(rf"</{tag}>", h))
            if o != c: hard.append(f"balise_{tag}:{o}o/{c}f")
        if hard:
            tot_hard_docs += 1
            hard_detail.setdefault(fn, []).append((d["docId"], hard))
            print(f"  {b['id']:<22} {d['docId']:<18} {'; '.join(hard)}")
print(f"TOTAL docs à défauts durs : {tot_hard_docs}")

print()
print("=" * 90)
print("2) hadith-tanawi-2 : doubles crochets badges fr + badge vide ar + anomalies duplicata (cible fix-r861)")
print("=" * 90)
F = "content/books/hadith-tanawi-2.json"
raw = open(F, encoding="utf-8").read()
b = json.load(open(F))
print(f"  niveau={b['level']} leçons={len(b['lessons'])}")
for pat, lab in [
    (r"\[(?:Muwaṭṭaʾ n°\s*[\d…]+|numéro du Muwaṭṭaʾ)\]\]", "double crochet badge fr"),
    (r"\[الموطأ رقم:\]", "badge ar vide"),
    (r"\[\[", "double crochet [["),
]:
    ms = [(m.start(), m.group(0)) for m in re.finditer(pat, raw)]
    print(f"  {lab}: {len(ms)}")
    for pos, g in ms[:12]:
        # retrouver la leçon
        ctx = raw[max(0,pos-40):pos+60].replace("\n"," ")
        print(f"     @{pos}: …{ctx}…")
# duplicata : occurrences des anciennes chaînes visées par fix-r861-tanawi2.py
probes = [
 ("فهو بيع الطعام قبل أن يُسْتَوْفَى» [الموطأ رقم: 2006].</p>", "L12 ar 2006 sans consignation"),
 ("cʼest une vente de nourriture avant réception pleine» [Muwaṭṭaʾ n° 2006].</p>", "L12 fr 2006 sans consignation"),
 ("بِقَدْرِ حَصَّةِ البُنْيَانِ» [الموطأ رقم: 2095].</p>", "L26 ar 2095 sans consignation"),
 ("à la mesure de la part de la bâtisse» [Muwaṭṭaʾ n° 2095].</p>", "L26 fr 2095 sans consignation"),
 ("[الموطأ رقم:]", "badge ar vide (chaîne brute)"),
 ("[numéro du Muwaṭṭaʾ]]", "badge fr vide à double crochet"),
 ("[Muwaṭṭaʾ n° 2087]]", "2087 double crochet"),
 ("[Muwaṭṭaʾ n° 2093]]", "2093 double crochet"),
 ("[Muwaṭṭaʾ n° 2095]]", "2095 double crochet"),
 ("[Muwaṭṭaʾ n° 2006].</p>", "2006 sans double crochet (contrôle)"),
]
print("  sondes fix-r861-tanawi2 :")
for s, lab in probes:
    print(f"    {lab:<42} ×{raw.count(s)}")

print()
print("=" * 90)
print("3) guillemets déséquilibrés hadith-tanawi-2 : détail par paragraphe (12 docs attendus)")
print("=" * 90)
F2 = "content/books/hadith-tanawi-2.json"
b2 = json.load(open(F2))
docs = ([b2["intro"]] if b2.get("intro") else []) + b2.get("lessons", [])
for d in docs:
    h = d.get("htmlFr") or ""
    if not h.strip(): continue
    no, nc = h.count("«"), h.count("»")
    if no != nc:
        print(f"  {d['docId']}: {no}« / {nc}» (diff {abs(no-nc)})")
        for p in re.split(r"(?=<p[ >])|(?=</p>)", h):
            po, pc = p.count("«"), p.count("»")
            if po != pc:
                tt = re.sub(r"<[^>]+>", "", p)
                print(f"      p({po}«/{pc}»): {tt[:180]}")

print()
print("=" * 90)
print("4) apostrophes droites hadith-tanawi-2 : contexte échantillon par doc")
print("=" * 90)
for d in docs:
    h = d.get("htmlFr") or ""
    if not h.strip(): continue
    t = text_nodes(h)
    n = t.count("'")
    if n:
        ctxs = [t[max(0,m.start()-30):m.start()+30].replace("\n"," ").replace("\x00","").replace("\x01","⟦ar⟧")
                for m in list(re.finditer("'", t))[:3]]
        print(f"  {d['docId']}: {n} apostrophes droites")
        for c in ctxs:
            print(f"      …{c}…")

print()
print("=" * 90)
print("5) ulum-hadith-tanawi-1/2 : détail des défauts durs attendus (2 docs)")
print("=" * 90)
for fn in ["ulum-hadith-tanawi-1.json", "ulum-hadith-tanawi-2.json"]:
    b = json.load(open(f"content/books/{fn}"))
    docs = ([b["intro"]] if b.get("intro") else []) + b.get("lessons", [])
    for d in docs:
        if not d: continue
        h = d.get("htmlFr") or ""
        if not h.strip(): continue
        t = text_nodes(h)
        hard = []
        if len(AR.findall(t)): hard.append(f"arabe_hors_span:{len(AR.findall(t))}")
        if t.count("'"): hard.append(f"apostrophe_droite:{t.count(chr(39))}")
        no, nc = h.count("«"), h.count("»")
        if no != nc: hard.append(f"guillemets:{no}«/{nc}»")
        if hard:
            print(f"  {fn} {d['docId']}: {'; '.join(hard)}")
            for p in re.split(r"(?=<p[ >])", h):
                pt = re.sub(r"<span[^>]*dir=\"rtl\"[^>]*>.*?</span>", "⟦AR⟧", p, flags=re.S)
                pt = re.sub(r"<span[^>]*lang=\"ar\"[^>]*>.*?</span>", "⟦AR⟧", pt, flags=re.S)
                pt = re.sub(r"<[^>]+>", "", pt)
                if "'" in pt or pt.count("«") != pt.count("»") or AR.search(re.sub(r"⟦AR⟧","",pt)):
                    print(f"      p: {pt[:200]}")
