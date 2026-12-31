#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R894 — VÉRIFICATION EXHAUSTIVE DES SOURCES (portail de retour).
Sonde TOUTES les sources enregistrées du corpus :
  A. source-tree.json (185 pages portail : 124 livres + 61 leçons)
  B. tous les pdfUrl des 64 books (816 habous.gov.ma + 2 drive.google)
  C. pages-états du nouveau portail (accueil, sitemap, bibliothèque, sous-site atiq, recherche)
Sortie : tr-logs/verif-portail-2026-12-31.txt + content/verif-sources-2026-12-31.json
"""
import json, glob, ssl, time, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from collections import Counter, defaultdict

CTX = ssl.create_default_context(); CTX.check_hostname = False; CTX.verify_mode = ssl.CERT_NONE
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"}
REPO = "/home/z/my-project/minhaj-repo"
J = "/home/z/my-project/minhaj-repo/tr-logs/verif-portail-2026-12-31.txt"
RJ = "/home/z/my-project/minhaj-repo/content/verif-sources-2026-12-31.json"

def q(a): return urllib.parse.quote(a)

def probe(item):
    url, kind, ref = item
    st, n = None, 0
    for attempt in (1, 2):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=35, context=CTX) as r:
                st, n = r.status, len(r.read())
                break
        except urllib.error.HTTPError as e:
            st = e.code
            if st in (522, 503, 429, 504) and attempt == 1:
                time.sleep(4); continue
            break
        except Exception:
            st = None
            if attempt == 1:
                time.sleep(4); continue
            break
        finally:
            try: n = n or 0
            except Exception: n = 0
    return {"url": url, "kind": kind, "ref": ref, "status": st, "bytes": n}

items = []
# A. source-tree
t = json.load(open(f"{REPO}/content/source-tree.json", encoding="utf-8"))
for e in t["entries"]:
    items.append(("https://www.habous.gov.ma/" + q(e["pathAr"]), "arbre:" + ("livre" if t else "leçon"), e["docId"]))
# B. pdfUrl
seen = set()
for b in sorted(glob.glob(f"{REPO}/content/books/*.json")):
    slug = b.split("/")[-1][:-5]
    d = json.load(open(b, encoding="utf-8"))
    for sec in ([d.get("intro")] if d.get("intro") else []) + d.get("lessons", []):
        u = sec.get("pdfUrl")
        if u and u not in seen:
            seen.add(u)
            kind = "pdf:" + slug
            items.append((u, kind, sec["docId"]))
# C. pages-états
items += [
    ("https://www.habous.gov.ma/", "etat:accueil", "-"),
    ("https://www.habous.gov.ma/sitemap.xml", "etat:sitemap", "-"),
    ("https://www.habous.gov.ma/" + q("المكتبة-الرقمية"), "etat:bibliotheque", "-"),
    ("https://www.habous.gov.ma/" + q("مواقع-الوزارة/التعليم-العتيق-ومحو-الأمية"), "etat:soussite-ateiq", "-"),
    ("https://www.habous.gov.ma/" + q("المديريات/مديرية-التعليم-العتيق-ومحو-الأمية-بالمساجد"), "etat:direction-ateiq", "-"),
    ("https://www.habous.gov.ma/search/node?keys=" + q("التعليم العتيق"), "etat:recherche", "-"),
]
print(f"total sondes: {len(items)}")

results = []
t0 = time.time()
with ThreadPoolExecutor(max_workers=12) as ex:
    for i, r in enumerate(ex.map(probe, items)):
        results.append(r)
        if (i + 1) % 100 == 0:
            print(f"  {i+1}/{len(items)} — {time.time()-t0:.0f}s")

# agrégats
by_kind = defaultdict(Counter)
for r in results:
    k = r["kind"].split(":")[0]
    by_kind[k][str(r["status"])] += 1
print("\n== AGRÉGATS ==")
for k, c in by_kind.items():
    print(f"  {k:<12} {dict(c)}")

# échantillons de statuts vivants (200)
alive = [r for r in results if r["status"] == 200]
print(f"\n== VIVANTS (200) : {len(alive)} ==")
for r in alive[:20]:
    print(f"  {r['status']} {r['bytes']:>8} o  [{r['kind']}] {r['ref']} — {r['url'][:90]}")

with open(J, "w", encoding="utf-8") as f:
    for r in results:
        f.write(f"{r['status']}\t{r['bytes']}\t{r['kind']}\t{r['ref']}\t{r['url']}\n")
json.dump({"generatedAt": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()),
           "portal": "habous.gov.ma — nouvelle version (reprise constatée R894)",
           "totalProbes": len(items),
           "byKind": {k: dict(c) for k, c in by_kind.items()},
           "alive": [{"url": r["url"], "kind": r["kind"], "ref": r["ref"], "bytes": r["bytes"]} for r in alive],
           "results": results}, open(RJ, "w", encoding="utf-8"), ensure_ascii=False)
print(f"\nécrit: {J}\nécrit: {RJ}")
