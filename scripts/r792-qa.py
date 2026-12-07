#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R792 — QA de la leçon 1 taqtit-tanawi-2 (pdf-mut23h30-500)."""
import json
import sys

BOOK = "/home/z/my-project/minhaj-repo/content/books/taqtit-tanawi-2.json"
h = [l for l in json.load(open(BOOK, encoding="utf-8"))["lessons"]
     if l["docId"] == "pdf-mut23h30-500"][0]["htmlFr"]

checks = [
    ("h1 unique", h.count("<h1>") == 1),
    ("lesson-meta", 'class="lesson-meta"' in h),
    ("badge Leçon 1 / 29", "Leçon 1 / 29" in h),
    ("position imprimé pp.12-18", "12 à 18" in h),
    ("matn-table ×2 (poème + arbre)", h.count("matn-table") == 2),
    ("6 bayts en table", h.count("<tr>") >= 7),
    ("réserve bayt 1 documentée [?]", "[?]" in h),
    ("titre manzūma cité", "ʿUmdat ahl ath-thabat" in h.lower() or "ʿUmdat ahl ath-thabat" in h),
    ("glose قر بها présente", "قَرَّ بِهَا" in h),
    ("glose عمدة أهل الثبت présente", "عُمْدَةُ أَهْلِ الثَّبْتِ" in h),
    ("istikhlās 3 items", "Par quoi le <em>nāẓim</em>" in h),
    ("ḥukm ʿayn/kifāya", "kifāyatan awjabu" in h),
    ("al-Khalīl citation", "al-Khalīl" in h),
    ("al-Ḥaṭṭāb citation", "al-Ḥaṭṭāb" in h),
    ("trois espèces de calcul (a/b/c)", "al-maftūḥ" in h and "sittīniyya" in h),
    ("particularité الأنساب signalée", "نْسَابِ" in h and "sans restauration" in h),
    ("rubʿ majīb", "al-majīb" in h),
    ("arbre récapitulatif verdicts", "long et pénible" in h and "plus ingénieux" in h),
    ("définition lūghārītum", "instrument de calcul précis" in h),
    ("5 bienfaits (liste)", "se suffire à la charge des horaires" in h),
    ("taqwīm 3 items", h.count("<ol>") >= 2),
    ("istithmār Ramšānī", "ar-R<em>amšānī</em>" in h),
    ("source Tadhkira p.11", "Tadhkirat al-muwaqqitīn" in h and "p. 11" in h),
    ("proportions أ/ب/ج", "مَجْهُول" in h and h.count("مَجْهُول") == 3),
    ("iʿdād qablī matn du cours", "matn du cours qui vient" in h),
    ("0 placeholder indéfini", all(x not in h for x in ("undefined", "NaN", "TODO", "XXX"))),
    ("0 émoji", all(ord(c) < 0x1F000 or c in "ﷺ" for c in h)),
]
fails = 0
for name, ok in checks:
    print(("PASS  " if ok else "FAIL  ") + name)
    fails += 0 if ok else 1
print(f"\n{len(checks)-fails}/{len(checks)} PASS, {fails} FAIL")
sys.exit(1 if fails else 0)
