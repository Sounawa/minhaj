#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R793 — mise à jour effective de MATRICE-SOURCES.md (zone IA-1 uniquement).

La mise à jour annoncée en R792 (r792-matrice.py) n'avait pas été poussée —
même réflexe que R789 (« la mise à jour annoncée n'avait pas été appliquée »).
Application :

1. taqtit-tanawi-2 : 29 lignes bloquee → source réelle (taqtit-2-thanawi.pdf,
   bornes فهرس المحتويات p.219) ; ligne 1 → prete (livrée R792), ligne 2 →
   prete (livrée R793), lignes 3-29 → local.
2. taqtit-tanawi-2 : résumé ligne tableau + en-tête de section → 27 restantes
   (2 livrées : 500/501), 27 local.
3. hadith-tanawi-3 (zone IA-1, livré R787-R789) : lignes 27/28/29 → prete avec
   bornes corrigées à l'extraction (28 : pp.190-195, 29 : pp.196-200) ;
   en-tête de section → 0 restantes ; résumé tableau → 0 | prete.
"""
import io
import re

PATH = "/home/z/my-project/minhaj/scripts-translate/MATRICE-SOURCES.md"
src = io.open(PATH, encoding="utf-8").read()
lines = src.split("\n")

# bornes taqtit-tanawi-2 (فهرس المحتويات p.219 ; offset PDF=imprimé 0 vérifié R792)
PAGES = {
    1: (12, 18), 2: (19, 25), 3: (26, 36), 4: (37, 45), 5: (46, 54),
    6: (55, 65), 7: (66, 69), 8: (70, 78), 9: (79, 89), 10: (90, 97),
    11: (98, 105), 12: (106, 116), 13: (117, 119), 14: (120, 125),
    15: (126, 133), 16: (134, 141), 17: (142, 146), 18: (147, 154),
    19: (155, 163), 20: (164, 168), 21: (169, 174), 22: (175, 184),
    23: (185, 193), 24: (194, 201), 25: (202, 204), 26: (205, 211),
    27: (212, 213), 28: (214, 216), 29: (217, 218),
}
SRC = "content/textbooks-src/taqtit-2-thanawi.pdf"
NOTE = ("source réelle : livre officiel التوقيت من منظومة عمدة أهل الثبت (وزارة الأوقاف, "
        "édition 2022, ISBN 978-9920-770-96-5) acquis R792 (copie dépôt 31,5 Mo 150 dpi) ; "
        "bornes فهرس المحتويات p.219, offset PDF=imprimé 0 vérifié R792 ; à revalider à l'extraction")

n_taq = n_had = 0
out = []
for ln in lines:
    # lignes leçons taqtit-tanawi-2 (bloquee → source réelle + statut)
    m = re.match(r"\| taqtit-tanawi-2 \| (\d+) \| (pdf-mut23h30-\d+) \| ([^|]+) \| bloquee \|[^|]+\|", ln)
    if m:
        num, docid, titre = int(m.group(1)), m.group(2), m.group(3).strip()
        a, b = PAGES[num]
        if num == 1:
            statut, note = "prete", "livrée R792 (htmlFr 17 727 car après correction spans RTL R793, QA 27/27 puis re-QA R793) ; " + NOTE
        elif num == 2:
            statut, note = "prete", "livrée R793 (htmlFr 20 649 car, qa-lesson + QA spécifique 39/39 PASS) ; " + NOTE
        else:
            statut, note = "local", "bornes calées sur le فهرس p.219 (R793, mise à jour R792 restée locale) ; " + NOTE
        out.append(f"| taqtit-tanawi-2 | {num} | {docid} | {titre} | {statut} | {SRC} pp.{a}-{b} | {note}")
        n_taq += 1
        continue
    # lignes 27-29 hadith-tanawi-3 → prete (livrées R787/R788/R789, bornes corrigées)
    m = re.match(r"\| hadith-tanawi-3 \| 2[789] \| (pdf-mut23h2n-2[789]) \| ([^|]+) \| local \| ([^|]+) \|", ln)
    if m:
        docid, titre, srcp = m.group(1), m.group(2).strip(), m.group(3).strip()
        notes = {
            "pdf-mut23h2n-27": "livrée R787 (pose corrigée IA-4, --force documentée) ; bornes pp.183-189 confirmées",
            "pdf-mut23h2n-28": "livrée R788 (vérification IA-4, corrections et repose) ; bornes corrigées pp.190-195 (déborde sur p.195)",
            "pdf-mut23h2n-29": "livrée R789 (pose neuve, entrées tenues verbatim) ; bornes corrigées pp.196-200 (lāʾiḥa s'ouvre p.196)",
        }
        out.append(f"| hadith-tanawi-3 | {docid[-2:]} | {docid} | {titre} | prete | {srcp} | {notes[docid]}")
        n_had += 1
        continue
    # résumés/en-têtes
    if ln == "| taqtit-tanawi-2 | التوقيت (taqṭīṭ) — 2e secondaire | 29 | bloquee |":
        out.append("| taqtit-tanawi-2 | التوقيت (taqṭīṭ) — 2e secondaire | 27 | local |")
        continue
    if re.match(r"### taqtit-tanawi-2 — .*\(29 restantes : 0 local, 29 bloquee\)", ln):
        out.append("### taqtit-tanawi-2 — التوقيت (taqṭīṭ) — 2e secondaire (27 restantes : 27 local, 0 bloquee)")
        continue
    if re.match(r"### hadith-tanawi-3 — .*\(3 restantes : 3 local, 0 bloquee\)", ln):
        out.append("### hadith-tanawi-3 — الحديث — 3e secondaire (0 restantes : livre livré R787-R790)")
        continue
    m = re.match(r"\| hadith-tanawi-3 \| الحديث — 3e secondaire \| 3 \| local \|", ln)
    if m:
        out.append("| hadith-tanawi-3 | الحديث — 3e secondaire | 0 | prete |")
        continue
    out.append(ln)

io.open(PATH, "w", encoding="utf-8").write("\n".join(out))
print(f"matrice mise à jour : {n_taq} lignes taqtit-tanawi-2, {n_had} lignes hadith-tanawi-3")
