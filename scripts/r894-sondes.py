#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R894 — sondes ciblées nouveau portail + inventaire complet des pdfUrl sources."""
import json, glob, re, ssl, time, urllib.request, urllib.parse
from collections import Counter

CTX = ssl.create_default_context(); CTX.check_hostname = False; CTX.verify_mode = ssl.CERT_NONE
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64)"}
BASE = "https://www.habous.gov.ma/"

def get(url, tries=3):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=40, context=CTX) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            if e.code in (522, 503, 429) and i < tries - 1:
                time.sleep(6 * (i + 1)); continue
            return e.code, b""
        except Exception:
            if i < tries - 1:
                time.sleep(6); continue
            return None, b""
    return None, b""

def q(a): return urllib.parse.quote(a)

# ---- inventaire des sources PDF dans les books ----
pdfs = Counter(); num_pages = Counter(); pdfOnly = 0
for b in sorted(glob.glob("/home/z/my-project/minhaj-repo/content/books/*.json")):
    d = json.load(open(b, encoding="utf-8"))
    for sec in ([d.get("intro")] if d.get("intro") else []) + d.get("lessons", []):
        u = sec.get("pdfUrl")
        if u:
            pdfs[u] += 1
            if sec.get("pdfOnly") in ("True", True): pdfOnly += 1
print(f"== INVENTAIRE : {sum(pdfs.values())} leçons portent un pdfUrl, {len(pdfs)} pdfUrl distincts, {pdfOnly} pdfOnly ==")
host = Counter(u.split('/')[2] for u in pdfs)
print("hosts:", dict(host))
pat = Counter("/".join(u.split('/')[3:5]) for u in pdfs)
print("sous-répertoires:", dict(list(pat.items())[:8]))
ext = Counter(u.rsplit('.', 1)[-1][:6].lower() for u in pdfs)
print("extensions:", dict(ext))

# ---- sondes ----
print("\n== SONDES NOUVEAU PORTAIL ==")
tests = [
    ("accueil", BASE),
    ("bibliotheque-numerique", BASE + q("المكتبة-الرقمية")),
    ("vieille-arborescence", BASE + q("الكتب-المدرسية")),
    ("programme-ateiq", BASE + q("برنامج-التعليم-العتيق-الرئيسية")),
    ("recherche-drupal", BASE + "search/node?keys=" + q("التعليم العتيق")),
    ("node-12572", BASE + "node/12572"),
]
for name, u in tests:
    st, body = get(u)
    print(f"  {name:<24} {st} {len(body)} o  {u[:90]}")
    if st == 200 and body and name in ("bibliotheque-numerique", "recherche-drupal", "node-12572"):
        h = body.decode("utf-8", "replace")
        for m in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>([^<]{3,60})<', h)[:14]:
            print("      -", m[1].strip()[:52], "=>", m[0][:100])
        if "عتيق" in h or "عمدة" in h:
            i = h.find("عتيق"); print("      ctx عتيق:", re.sub(r"<[^>]+>", " ", h[max(0, i-120):i+160])[:220])

# ---- un ancien pdfUrl exactement ----
old = next(iter(sorted(pdfs)))
print("\n== ANCIEN PDF (échantillon 1) ==")
print(" ", old[:150])
st, body = get(old, tries=2)
print(f"  -> {st} {len(body)} o  head={body[:8]!r}")
