#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R894 — qualification du nouveau portail habous.gov.ma : structure + liens."""
import json, re, ssl, sys, urllib.request, urllib.parse
from collections import OrderedDict

CTX = ssl.create_default_context(); CTX.check_hostname = False; CTX.verify_mode = ssl.CERT_NONE
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64)"}
BASE = "https://www.habous.gov.ma/"

def get(url):
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=35, context=CTX) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:
        return None, str(e).encode()

def links(html):
    out = OrderedDict()
    for href, txt in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', html, re.S):
        t = re.sub(r"<[^>]+>", "", txt)
        t = re.sub(r"\s+", " ", t).strip()
        if href.startswith("/"):
            href = BASE.rstrip("/") + href
        if href.startswith("http") and "habous.gov.ma" not in href and "translate.goog" not in href:
            continue
        out.setdefault(href, t)
    return out

def show(tag, html, base_page, filt=None):
    print(f"\n== {tag} ==")
    ls = links(html)
    n = 0
    for href, t in ls.items():
        blob = (t + " " + href)
        if filt is None or any(f in blob for f in filt):
            print(f"  - {t[:56]:<56} {href[:120]}")
            n += 1
    print(f"  ({n} liens affichés / {len(ls)} totaux)")

st, body = get(BASE)
html = body.decode("utf-8", "replace") if st == 200 else ""
print(f"ACCUEIL {st} {len(body)} octets")
show("ACCUEIL — tous liens", html, BASE)

cibles = []
for href, t in links(html).items():
    if any(k in href for k in ["%D8%A7%D9%84%D9%85%D9%83%D8%AA%D8%A8%D8%A9-%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A%D8%A9"]) or "المكتبة" in t:
        cibles.append(("BIBLIOTHEQUE", t, href))
    if "عتيق" in t or "%D8%B9%D8%AA%D9%8A%D9%82" in href:
        cibles.append(("ATEIQ", t, href))

for tag, t, href in cibles[:8]:
    st2, b2 = get(href)
    h2 = b2.decode("utf-8", "replace") if st2 == 200 else ""
    print(f"\n##### {tag}: {t[:50]} -> {st2} {len(b2)} o  {href[:100]}")
    if h2:
        show("sous-liens filtrés (عتيق/مدرسية/كتب/درس/PDF)", h2, href, ["عتيق", "%D8%B9%D8%AA%D9%8A%D9%82", "%D8%A3%D8%AF%D8%B1%D8%B3", "درس", "مدرسية", ".pdf", ".PDF", "كتب", "برنامج"])
