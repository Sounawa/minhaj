#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R894g — fidélité du contenu hébergé vs PDF officiels versionnés (faraid-2, faraid-3, sira-3).
Pour chaque leçon hébergée : 4 shingles normalisés du texte arabe cherchés dans la couche texte du PDF officiel.
"""
import json, glob, re, subprocess, unicodedata, os

REPO = "/home/z/my-project/minhaj-repo"
DIA = re.compile(r"[\u064B-\u0652\u0670\u0640]")  # tashkeel + tatweel

def norm(s):
    s = DIA.sub("", s)
    s = s.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ى", "ي").replace("ة", "ه")
    s = re.sub(r"\s+", "", s)
    s = re.sub(r"[^\u0600-\u06FF]", "", s)  # arabe seul
    return s

def html_to_text(h):
    h = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S)
    h = re.sub(r"<[^>]+>", " ", h)
    h = h.replace("&nbsp;", " ").replace("&amp;", "&").replace("&gt;", ">").replace("&lt;", "<")
    return h

pdfs = {
    "faraid-tanawi-2": f"{REPO}/content/textbooks/faraid-2-thanawi-text.pdf",
    "faraid-tanawi-3": f"{REPO}/content/textbooks/faraid-3-thanawi.pdf",
    "sira-3es": f"{REPO}/content/textbooks/sira-3-thanawi.pdf",
}
corpora = {}
for slug, p in pdfs.items():
    if not os.path.exists(p):
        print("ABSENT:", p); continue
    out = f"/tmp/{slug}.txt"
    subprocess.run(["pdftotext", "-q", p, out], check=False)
    txt = open(out, encoding="utf-8", errors="replace").read()
    corpora[slug] = norm(txt)
    print(f"{slug}: pdf text {len(txt)} -> norm {len(corpora[slug])} caractères arabe")

report = {}
for slug, corpus in corpora.items():
    bf = f"{REPO}/content/books/{slug}.json"
    if not os.path.exists(bf):
        # essaie variante de slug
        cands = glob.glob(f"{REPO}/content/books/*{slug.split('-')[0]}*.json")
        print(f"books json introuvable pour {slug} — candidats: {[os.path.basename(c) for c in cands]}")
        continue
    d = json.load(open(bf, encoding="utf-8"))
    secs = ([d["intro"]] if d.get("intro") else []) + d.get("lessons", [])
    ok = part = ko = skip = 0
    details = []
    for s in secs:
        h = s.get("html") or s.get("text") or ""
        if not h or not h.strip():
            skip += 1; details.append([s["docId"], "sans-html"])
            continue
        t = norm(html_to_text(h))
        if len(t) < 120:
            skip += 1; details.append([s["docId"], "trop-court"])
            continue
        L = len(t)
        offs = [int(L * f) for f in (0.1, 0.35, 0.6, 0.82)]
        hits = 0
        for o in offs:
            sh = t[o:o + 60]
            if len(sh) >= 30 and sh in corpus:
                hits += 1
        if hits >= 3: ok += 1; verdict = "OK"
        elif hits >= 1: part += 1; verdict = f"PARTIEL({hits}/4)"
        else: ko += 1; verdict = f"KO(0/4)"
        details.append([s["docId"], verdict])
    report[slug] = {"leçons": len(secs), "ok": ok, "partiel": part, "ko": ko, "sansHtmlOuCourt": skip,
                    "details": details}
    print(f"\n== {slug} : {len(secs)} sections — OK {ok} | PARTIEL {part} | KO {ko} | sans html/court {skip} ==")
    for doc, v in details:
        if v not in ("OK", "sans-html", "trop-court"):
            print(f"   {doc} {v}")

json.dump(report, open("/home/z/my-project/work/r894-fidelite-pdfs.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("\nécrit /home/z/my-project/work/r894-fidelite-pdfs.json")
