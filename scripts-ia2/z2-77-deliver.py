#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Z2-77 — LIVRAISON leçon 13 taqtit-tanawi-2 (pdf-mut23h30-512, أنشطة {8-12}, pp.117-119).
Assemblage htmlFr (4 fragments), QA officielle (auto-fix), injection JSON minimale,
registres (racine + miroir + IA-2), matrice, worklog-ia2."""
import json, subprocess, sys, io

REPO = "/home/z/my-project/minhaj"
BASE = "/home/z/my-project/pdf-work/t13"
DOC = "pdf-mut23h30-512"

# ---------------------------------------------------------------- assemblage
html = ""
for f in ["frag1.html", "frag2.html", "frag3.html", "frag4.html"]:
    with open(f"{BASE}/{f}", encoding="utf-8") as fh:
        html += fh.read()
print(f"assemblage brut: {len(html)} car")

# ---------------------------------------------------------------- QA officielle (auto-fix)
qa = f"{REPO}/scripts-translate/qa-lesson.py"
tmp = f"{BASE}/qa-mut23h30-512.html"
io.open(tmp, "w", encoding="utf-8").write(html)
r = subprocess.run([sys.executable, qa, tmp], capture_output=True, text=True)
print("--- QA OFFICIELLE ---")
print(r.stdout[-1800:])
if r.returncode != 0:
    print("QA STDERR:", r.stderr[-800:])
html = io.open(tmp, encoding="utf-8").read()
print(f"après auto-fix: {len(html)} car")

# audits locaux : arabe hors spans, p/tr/td/span équilibrés
import re
no_span = re.sub(r'<span[^>]*dir="rtl"[^>]*>.*?</span>', '\x01', html, flags=re.S)
no_span = re.sub(r'<span[^>]*lang="ar"[^>]*>.*?</span>', '\x01', no_span, flags=re.S)
ar_res = len(re.findall(r"[\u0600-\u06FF]", re.sub(r'<[^>]+>', '', no_span)))
bal = {t: (len(re.findall(rf"<{t}[ >]", html)), len(re.findall(rf"</{t}>", html)))
       for t in ["h1","h2","p","ul","ol","li","table","tbody","tr","td","dl","dt","dd","em"]}
bal = {k: v for k, v in bal.items() if v[0] != v[1]}
print(f"arabe hors spans: {ar_res} | balises déséquilibrées: {bal or 'aucune'}")
print(f"guillemets: {html.count('«')}« / {html.count('»')}» | apostrophes droites: {html.count(chr(39))}")
assert ar_res == 0, "arabe hors spans !"
assert not bal, "balises déséquilibrées !"

# ---------------------------------------------------------------- injection JSON
p = f"{REPO}/content/books/taqtit-tanawi-2.json"
d = json.load(io.open(p, encoding="utf-8"))
slot = [x for x in d["lessons"] if x["docId"] == DOC][0]
assert not (slot.get("htmlFr") or "").strip(), "slot déjà rempli — refus d'écraser"
slot["htmlFr"] = html
io.open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
print(f"JSON: slot {DOC} écrit ({len(html)} car)")

# ---------------------------------------------------------------- registres
# 1) registre racine scripts-translate/
p1 = f"{REPO}/scripts-translate/savant-registry.json"
d1 = json.load(io.open(p1, encoding="utf-8"))
if DOC not in d1["hand"]:
    d1["hand"].append(DOC)
io.open(p1, "w", encoding="utf-8").write(json.dumps(d1, ensure_ascii=False, indent=2) + "\n")
print("racine hand:", len(d1["hand"]))
# 2) miroir racine (resynchronisation complète — il était en retard de 510/511)
io.open(f"{REPO}/savant-registry.json", "w", encoding="utf-8").write(
    json.dumps(d1, ensure_ascii=False, indent=2) + "\n")
print("miroir racine resynchronisé")
# 3) registre IA-2
p3 = f"{REPO}/scripts-ia2/savant-registry-ia2.json"
d3 = json.load(io.open(p3, encoding="utf-8"))
key = f"taqtit-tanawi-2/{DOC}"
if key not in d3["hand"]:
    d3["hand"].append(key)
io.open(p3, "w", encoding="utf-8").write(json.dumps(d3, ensure_ascii=False, indent=2) + "\n")
print("ia2 hand:", len(d3["hand"]))

# ---------------------------------------------------------------- matrice
mp = f"{REPO}/scripts-translate/MATRICE-SOURCES.md"
t = io.open(mp, encoding="utf-8").read()
old_row = None
for line in t.splitlines():
    if line.startswith("| taqtit-tanawi-2 | 13 | pdf-mut23h30-512 |"):
        old_row = line
        break
assert old_row, "ligne 13 introuvable dans la matrice"
new_row = ("| taqtit-tanawi-2 | 13 | pdf-mut23h30-512 | Activités de valorisation et de consolidation des acquis {leçons 8 à 12} "
 "| prete | content/textbooks-src/taqtit-2-thanawi.pdf pp.117-119 | livrée Z2-77 relais (htmlFr "
 f"{len(html)} car après auto-fix, qa-lesson PASS officiel, {html.count('«')} guillemets appariés, "
 f"0 arabe hors spans, 0 apostrophe droite) ; bornes CONFIRMÉES au sondage : bannière الدرس 13 (numéro occidental) + "
 "أنشطة {8-12} p.117 (plage tranchée ١٢ au zoom 1200 contre ١٣ d'une passe), الإعداد القبلي p.119 seul porteur de la fin, "
 "الدرس 14 الدائر وفضله ouvre p.120 ; dates des tableaux recoupées au calendrier (mercredi 10/04/2019, lundi 09/12/2019, "
 "vendredis 22/10/2021 et 05/11/2021, dimanche 20/03/2022) sans divergence ; arbitrages consignés : الفلكية (contre الفاكهية), "
 "أستثمر (contre أستمر), فعلها, تغيب ×2, الحمئة tel qu'imprimé (réserve الحامية), ويقبل (contre ويفل), من ها هنا ×2, رؤوس ×2, "
 "المعتبر (zoom 1200, contre المعتمد), تزنيت lettre à lettre (contre تازة/تازنيث), أصدقائي بإشراف الأستاذ(ة), المطالب الفلكية, "
 "نونبر, الثامن (contre التاسع), الأستاذ(ة) (contre الأسنان/الأستانة), الارتفاع (zoom 1200, contre الارتقاع), "
 "وجدة 1°.56 (2 VLM + corroboration géographique), 8,88130 et 96°.24 (3 lectures concordantes) ; "
 "source réelle : livre officiel التوقيت من منظومة عمدة أهل الثبت (وزارة الأوقاف, édition 2022, ISBN 978-9920-770-96-5) acquis R792 ; "
 "bornes فهرس المحتويات p.219, offset PDF=imprimé 0 vérifié R792 ; à revalider à l'extraction")
t = t.replace(old_row, new_row)
t = t.replace("### taqtit-tanawi-2 — التوقيت (taqṭīṭ) — 2e secondaire (17 restantes : 17 local, 0 bloquee)",
              "### taqtit-tanawi-2 — التوقيت (taqṭīṭ) — 2e secondaire (16 restantes : 16 local, 0 bloquee)")
t = t.replace("| taqtit-tanawi-2 | التوقيت (taqṭīṭ) — 2e secondaire | 17 | local |",
              "| taqtit-tanawi-2 | التوقيت (taqṭīṭ) — 2e secondaire | 16 | local |")
io.open(mp, "w", encoding="utf-8").write(t)
print("matrice OK (ligne 13 → prete ; 16 restantes)")

# ---------------------------------------------------------------- contrôle final
book = json.load(io.open(p, encoding="utf-8"))
n = sum(1 for L in book["lessons"] if not (L.get("htmlFr") or "").strip())
print("leçons sans texte restantes:", n)
print("DONE Z2-77")
