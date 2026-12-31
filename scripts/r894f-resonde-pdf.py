#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R894f — re-sonde des pdfUrl avec encodage URL correct + fusion dans le rapport."""
import json, glob, ssl, time, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from collections import Counter, defaultdict

CTX = ssl.create_default_context(); CTX.check_hostname = False; CTX.verify_mode = ssl.CERT_NONE
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"}
REPO = "/home/z/my-project/minhaj-repo"
RJ = f"{REPO}/content/verif-sources-2026-12-31.json"
J = f"{REPO}/tr-logs/verif-portail-2026-12-31.txt"

def enc(u):
    s = urllib.parse.urlsplit(u)
    return urllib.parse.urlunsplit((s.scheme, s.netloc, urllib.parse.quote(s.path, safe="/~._-"), s.query, s.frag if hasattr(s, "frag") else s.fragment))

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
    return {"url": url, "kind": kind, "ref": ref, "status": st, "bytes": n}

old = json.load(open(RJ, encoding="utf-8"))
items = []
seen = set()
for b in sorted(glob.glob(f"{REPO}/content/books/*.json")):
    slug = b.split("/")[-1][:-5]
    d = json.load(open(b, encoding="utf-8"))
    for sec in ([d.get("intro")] if d.get("intro") else []) + d.get("lessons", []):
        u = sec.get("pdfUrl")
        if u and u not in seen and not u.isascii():
            seen.add(u)
            items.append((enc(u), "pdf:" + slug, sec["docId"]))
print(f"pdf à re-sonder (encodées): {len(items)}")

results = []
t0 = time.time()
with ThreadPoolExecutor(max_workers=12) as ex:
    for i, r in enumerate(ex.map(probe, items)):
        results.append(r)
        if (i + 1) % 100 == 0:
            print(f"  {i+1}/{len(items)} — {time.time()-t0:.0f}s")

agg = Counter(str(r["status"]) for r in results)
print("statuts:", dict(agg))
alive = [r for r in results if r["status"] == 200]
print(f"\n== VIVANTS: {len(alive)} ==")
for r in alive[:15]:
    print(f"  200 {r['bytes']:>9} o  [{r['ref']}] {r['url'][:100]}")
h404 = [r for r in results if r["status"] == 404]
print(f"\n404: {len(h404)} — exemples:")
for r in h404[:3]:
    print(f"  [{r['ref']}] {r['url'][:110]}")

# fusion
keep = [r for r in old["results"] if not (r["kind"].startswith("pdf:") and r["status"] is None)]
merged = keep + results
by_kind = defaultdict(Counter)
for r in merged:
    by_kind[r["kind"].split(":")[0]][str(r["status"])] += 1
print("\n== AGRÉGATS FUSIONNÉS ==")
for k, c in by_kind.items():
    print(f"  {k:<12} {dict(c)}")

with open(J, "w", encoding="utf-8") as f:
    for r in merged:
        f.write(f"{r['status']}\t{r['bytes']}\t{r['kind']}\t{r['ref']}\t{r['url']}\n")
json.dump({"generatedAt": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()),
           "portal": "habous.gov.ma — nouvelle version (reprise constatée R894)",
           "totalProbes": len(merged),
           "byKind": {k: dict(c) for k, c in by_kind.items()},
           "alive": [{"url": r["url"], "kind": r["kind"], "ref": r["ref"], "bytes": r["bytes"]} for r in merged if r["status"] == 200],
           "results": merged}, open(RJ, "w", encoding="utf-8"), ensure_ascii=False)
print(f"\nécrit: {J} + {RJ} ({len(merged)} sources)")
