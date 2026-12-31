#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R894d — où vit le programme aujourd'hui ? sous-sites + sous-domaines + bibliothèque."""
import re, ssl, socket, time, urllib.request, urllib.parse
CTX = ssl.create_default_context(); CTX.check_hostname = False; CTX.verify_mode = ssl.CERT_NONE
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64)"}
BASE = "https://www.habous.gov.ma/"

def get(url, tries=4, timeout=50):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            if e.code in (522, 503, 429, 504) and i < tries - 1:
                time.sleep(7 * (i + 1)); continue
            return e.code, b""
        except Exception:
            if i < tries - 1:
                time.sleep(7); continue
            return None, b""
    return None, b""

# 1) sitemap : entrées /مواقع-الوزارة et /node
req = urllib.request.Request("https://www.habous.gov.ma/sitemap.xml", headers=UA)
with urllib.request.urlopen(req, timeout=60, context=CTX) as r:
    xml = r.read().decode("utf-8", "replace")
locs = re.findall(r"<loc>([^<]+)</loc>", xml)
dec = [urllib.parse.unquote(u) for u in locs]
print("== /مواقع-الوزارة et /node dans le sitemap ==")
for d, u in zip(dec, locs):
    if "/مواقع-الوزارة/" in d or d.endswith("/node") or "/mohawil" in d:
        print("  -", d[:160])

# 2) page مواقع-الوزارة/التعليم-العتيق-ومحو-الأمية
u1 = BASE + urllib.parse.quote("مواقع-الوزارة/التعليم-العتيق-ومحو-الأمية")
st, b = get(u1, tries=4)
print(f"\nمواقع-الوزارة/التعليم-العتيق: {st} {len(b)} o")
if st == 200 and b:
    h = b.decode("utf-8", "replace")
    for t, href in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', h, re.S):
        t2 = re.sub(r"<[^>]+>", "", t); t2 = re.sub(r"\s+", " ", t2).strip()
        if t2 and ("http" in href):
            print(f"   - {t2[:60]:<60} {href[:110]}")

# 3) sous-domaines probables
print("\n== DNS sous-domaines probables ==")
for sub in ["atiq", "enseignement", "talim", "library", "digital", "lib", "ketab", "kotob", "ebook", "education", "taalim", "ateek", "moassassa", "ecole"]:
    host = f"{sub}.habous.gov.ma"
    try:
        ip = socket.gethostbyname(host)
        print(f"  OK  {host} -> {ip}")
    except Exception:
        pass

# 4) bibliothèque numérique : curl lourd
st, b = get(BASE + urllib.parse.quote("المكتبة-الرقمية"), tries=4, timeout=70)
print(f"\nالمكتبة-الرقمية (direct): {st} {len(b)} o")
if st == 200 and b:
    h = b.decode("utf-8", "replace")
    n = 0
    for t, href in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', h, re.S):
        t2 = re.sub(r"<[^>]+>", "", t); t2 = re.sub(r"\s+", " ", t2).strip()
        if t2 and href not in ("#",) and "habous.gov.ma" in href or href.startswith("/"):
            print(f"   - {t2[:55]:<55} {href[:105]}")
            n += 1
            if n > 40: break
