#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Z2-76 — LIVRAISON leçon 12 taqtit-tanawi-2 (pdf-mut23h30-511, pp.106-116).
Assemblage htmlFr (4 fragments + tableau EoT généré), QA officielle + audits,
arithmétique recalculée, injection JSON minimal diff."""
import json, re, subprocess, sys

BASE = "/home/z/my-project/pdf-work/t12"
REPO = "/home/z/my-project/repo-minhaj"
DOC = "pdf-mut23h30-511"

# ---------------------------------------------------------------- fragments
html = ""
for f in ["frag1.html", "frag2.html", "frag3.html", "frag4.html"]:
    with open(f"{BASE}/{f}", encoding="utf-8") as fh:
        html += fh.read()

# ---------------------------------------------------------------- tableau EoT
MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "ماي", "يونيو", "يوليوز",
          "غشت", "شتنبر", "أكتوبر", "نونبر", "دجنبر"]
EOT = [
 (1,  "+3","+14","+13","+4","-3","-3","+3","+6","0","-10","-16","-11"),
 (2,  "+4","+14","+12","+4","-3","-2","+4","+6","0","-10","-16","-11"),
 (3,  "+4","+14","+12","+4","-3","-2","+4","+6","0","-11","-16","-11"),
 (4,  "+5","+14","+12","+3","-3","-2","+4","+6","-1","-11","-16","-10"),
 (5,  "+5","+14","+12","+3","-3","-2","+4","+6","-1","-11","-16","-10"),
 (6,  "+6","+14","+12","+2","-3","-2","+4","+6","-1","-12","-16","-9"),
 (7,  "+6","+14","+11","+2","-3","-2","+5","+6","-2","-12","-16","-9"),
 (8,  "+6","+14","+11","+2","-4","-1","+5","+6","-2","-12","-16","-8"),
 (9,  "+7","+14","+11","+2","-4","-1","+5","+6","-2","-12","-16","-8"),
 (10, "+7","+14","+11","+2","-4","-1","+5","+5","-3","-13","-16","-8"),
 (11, "+8","+14","+10","+1","-4","-1","+5","+5","-3","-13","-16","-7"),
 (12, "+8","+14","+10","+1","-4","-1","+5","+5","-3","-13","-16","-7"),
 (13, "+8","+14","+10","+1","-4","0","+5","+5","-4","-13","-16","-6"),
 (14, "+9","+14","+10","+1","-4","0","+6","+5","-4","-14","-16","-6"),
 (15, "+9","+14","+9","0","-4","0","+6","+5","-4","-14","-16","-5"),
 (16, "+10","+14","+9","0","-4","0","+6","+4","-5","-14","-15","-5"),
 (17, "+10","+14","+9","0","-4","0","+6","+4","-5","-14","-15","-4"),
 (18, "+10","+14","+8","0","-4","+1","+6","+4","-5","-15","-15","-4"),
 (19, "+11","+14","+8","-1","-4","+1","+6","+4","-6","-15","-15","-3"),
 (20, "+11","+14","+8","-1","-4","+1","+6","+4","-6","-15","-15","-3"),
 (21, "+11","+14","+7","-1","-4","+1","+6","+3","-7","-15","-14","-2"),
 (22, "+11","+14","+7","-2","-4","+2","+6","+3","-7","-15","-14","-2"),
 (23, "+12","+14","+7","-2","-3","+2","+6","+3","-7","-15","-14","-1"),
 (24, "+12","+14","+7","-2","-3","+2","+6","+3","-8","-16","-14","-1"),
 (25, "+12","+13","+6","-2","-3","+2","+6","+2","-8","-16","-13","0"),
 (26, "+12","+13","+6","-2","-3","+2","+6","+2","-8","-16","-13","0"),
 (27, "+13","+13","+6","-2","-3","+3","+6","+2","-9","-16","-13","+1"),
 (28, "+13","+13","+5","-2","-3","+3","+6","+1","-9","-16","-12","+1"),
 (29, "+13","+13","+5","-3","-3","+3","+6","+1","-9","-16","-12","+2"),
 (30, "+13","","+5","-3","-3","+3","+6","+1","-10","-16","-12","+2"),
 (31, "+13","","+5","","-3","","+6","+1","","-16","","+3"),
]

def eot_table():
    parts = ['<table dir="ltr" class="matn-table">', "<tbody>"]
    hdr1 = "<tr><td><span dir=\"rtl\" lang=\"ar\">الشهور</span></td>" + "".join(
        f'<td><span dir="rtl" lang="ar">{m}</span></td>' for m in MONTHS) + "</tr>"
    hdr2 = "<tr><td><span dir=\"rtl\" lang=\"ar\">الأيام</span></td>" + "".join(
        '<td><span dir="rtl" lang="ar">ق</span></td>' for _ in MONTHS) + "</tr>"
    parts.append(hdr1); parts.append(hdr2)
    for day, *vals in EOT:
        cells = "".join(f"<td>{v}</td>" if v else "<td> </td>" for v in vals)
        parts.append(f"<tr><td>{day}</td>{cells}</tr>")
    parts.append("</tbody></table>")
    return "\n".join(parts)

html = html.replace("<!--EOT_TABLE-->", eot_table())

# ---------------------------------------------------------------- QA locale
ARABIC = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDF9\uFDFB-\uFDFF\uFE70-\uFEFF]")

def strip_spans(t):
    return re.sub(r'<span dir="rtl" lang="ar">[^<]*</span>', "", t)

sans = strip_spans(html)
bad = ARABIC.findall(sans)
print("arabe hors spans:", len(bad), (set(bad) if bad else ""))
assert not bad

ap = html.count("<p>") + html.count("<p ")
print("<p>:", ap, "| fermants:", html.count("</p>"))
assert ap == html.count("</p>")
for tag in ["h1", "h2", "h3", "dl", "dt", "dd", "ul", "ol", "li", "strong",
            "em", "table", "tbody", "tr", "td", "span", "blockquote"]:
    o = len(re.findall(rf"<{tag}[ >]", html))
    c = html.count(f"</{tag}>")
    if tag == "li":
        o = len(re.findall(r"<li[ >]", html))
    assert o == c, f"{tag}: {o} != {c}"
print("balises appariées OK")
ntab = html.count("<table")
ntr = html.count("<tr>")
ntd = html.count("<td")
print("tables:", ntab, "| tr:", ntr, "| td:", ntd, "| span ar:", html.count('<span dir="rtl" lang="ar">'))
assert "'" not in re.sub(r"&[a-zA-Z]+;|&#\d+;", "", re.sub(r"<[^>]+>", "", html)), "apostrophe droite!"
print("0 apostrophe droite OK")

# ---------------------------------------------------------------- écrit fichier QA
with open(f"{BASE}/{DOC}.html", "w", encoding="utf-8") as fh:
    fh.write(html)
r = subprocess.run(["python3", f"{REPO}/scripts-translate/qa-lesson.py", f"{BASE}/{DOC}.html"],
                   capture_output=True, text=True)
print("--- qa-lesson.py (officielle) ---")
print(r.stdout[-1800:] or r.stderr[-800:])
if "FAIL" in (r.stdout + r.stderr):
    sys.exit("QA officielle FAIL")

# ---------------------------------------------------------------- arithmétique
print("--- ARITHMÉTIQUE recalculée indépendamment ---")
ok = lambda name, cond: print(("PASS " if cond else "FAIL ") + name)
# demi-arces (Rabat 15f : niṣf al-faḍla 8°51′)
nf = 8 + 51/60
ok("90-8°51′ = 81°09′", abs((90 - nf) - (81 + 9/60)) < 1e-9)
ok("90+8°51′ = 98°51′", abs((90 + nf) - (98 + 51/60)) < 1e-9)
# conversion شروق: 98°51′ → 6h35′24″ ; −8′ → 6h27′24″
h = 98 * 3600 + 51 * 60
s = h / 15
ok("98°51′ → 6h35m24s", abs(s - (6*3600 + 35*60 + 24)) < 1e-6)
ok("شروق شرعي 6h27m24s", abs(s - 8*60 - (6*3600 + 27*60 + 24)) < 1e-6)
# conversion غروب: 81°09′ → 5h24′36″ ; +10′ → 5h34′36″
h2 = 81 * 3600 + 9 * 60
s2 = h2 / 15
ok("81°09′ → 5h24m36s", abs(s2 - (5*3600 + 24*60 + 36)) < 1e-6)
ok("غروب شرعي 5h34m36s", abs(s2 + 10*60 - (5*3600 + 34*60 + 36)) < 1e-6)
# longitude 6°51′ → 0h27′24″
s3 = (6 * 3600 + 51 * 60) / 15
ok("6°51′ → 0h27m24s", abs(s3 - (27*60 + 24)) < 1e-6)
# الفرق = 27′24″ + 14′ = 41′24″
ok("الفرق 0h41m24s", abs(s3 + 14*60 - (41*60 + 24)) < 1e-6)
# Greenwich: 6h27′24″+41′24″ = 7h08′48″ → جبرا 7h09′ ; 5h34′36″+41′24″ = 6h16′00″
g1 = (6*3600 + 27*60 + 24) + (41*60 + 24)
ok("شروق غرينتش 7h08m48s", abs(g1 - (7*3600 + 8*60 + 48)) < 1e-6)
ok("جبرا 7h09′ (48″≥30″)", abs(g1 - (7*3600 + 9*60)) < 30)
g2 = (5*3600 + 34*60 + 36) + (41*60 + 24)
ok("غروب غرينتش 6h16m00s", abs(g2 - (6*3600 + 16*60)) < 1e-6)
# تقويم 2: 110°05′ → 7h20′20″
s4 = (110*3600 + 5*60) / 15
ok("110°05′ → 7h20m20s", abs(s4 - (7*3600 + 20*60 + 20)) < 1e-6)
# contrôle trans-leçon : 98°51′+81°09′ = 180°
ok("النهار+الليل = 180°", abs((98+51/60)+(81+9/60) - 180) < 1e-9)
# cohérence EoT فبراير 15 = +14 (donnée de l'exemple)
ok("EoT 15/02 = +14", EOT[14][2] == "+14")

print(f"htmlFr: {len(html)} car")

# ---------------------------------------------------------------- injection JSON
path = f"{REPO}/content/books/taqtit-tanawi-2.json"
with open(path, encoding="utf-8") as fh:
    book = json.load(fh)
hit = [L for L in book["lessons"] if L["docId"] == DOC]
assert len(hit) == 1, "slot introuvable"
before = hit[0]["htmlFr"]
print("slot avant:", len(before or ""), "car — après:", len(html))
assert not (before or "").strip(), "slot déjà rempli!"
hit[0]["htmlFr"] = html
with open(path, "w", encoding="utf-8") as fh:
    json.dump(book, fh, ensure_ascii=False, indent=2)
print("JSON injecté OK (ensure_ascii=False, indent=2)")
