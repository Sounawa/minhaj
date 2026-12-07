#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R792 — mise à jour de MATRICE-SOURCES.md.

1. taqtit-tanawi-2 : 29 lignes bloquee → local (nouvelle source : livre officiel
   2022 acquis R792 via Drive, cartographie فهرس المحتويات p.219, offset PDF=imprimé 0) ;
   la ligne 1 (pdf-mut23h30-500) passe directement prete (livrée R792).
2. hadith-tanawi-3 lignes 27/28/29 : local → prete (livrées R787/R788/R789 —
   la mise à jour annoncée en R789 n'avait pas été appliquée ; défaut latent corrigé).
3. Résumés : taqtit-tanawi-2 → « 28 | local » ; hadith-tanawi-3 → « 0 | prete » ;
   inventaire textbooks-src 45 → 49 fichiers.
"""
import io
import re

PATH = "/home/z/my-project/minhaj-repo/scripts-translate/MATRICE-SOURCES.md"
src = io.open(PATH, encoding="utf-8").read()
lines = src.split("\n")

# bornes taqtit-tanawi-2 (فهرس المحتويات p.219 ; fin = début suivant − 1)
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
NOTE_COMMON = ("source réelle : livre officiel التوقيت من منظومة عمدة أهل الثبت (وزارة الأوقاف, "
               "édition 2022, ISBN 978-9920-770-96-5) acquis R792 (Drive id 1UfkZMdLkfkjt4UwnvjnUNoCClrgn3QVv, "
               "md5 original 15befe04c25567ecd3c70fce6b05501c, copie dépôt 31,5 Mo 150 dpi) ; "
               "bornes فهرس المحتويات p.219, offset PDF=imprimé 0 ; à revalider à l'extraction")

out = []
n_taq = n_had = 0
for ln in lines:
    m = re.match(r"\| taqtit-tanawi-2 \| (\d+) \| (pdf-mut23h30-\d+) \| ([^|]+) \| bloquee \|[^|]+\|", ln)
    if m:
        num = int(m.group(1))
        docid = m.group(2)
        titre = m.group(3).strip()
        a, b = PAGES[num]
        if num == 1:
            new = (f"| taqtit-tanawi-2 | 1 | {docid} | {titre} | prete | {SRC} pp.{a}-{b} | "
                   f"livrée R792 (htmlFr 17 657 car, QA 27/27 PASS ; bornes validées à l'extraction) ; "
                   + NOTE_COMMON + " ; ancienne source habous (1E0581.PDF) morte")
        else:
            new = (f"| taqtit-tanawi-2 | {num} | {docid} | {titre} | local | {SRC} pp.{a}-{b} | "
                   + NOTE_COMMON)
        out.append(new)
        n_taq += 1
        continue
    m = re.match(r"\| hadith-tanawi-3 \| (2[789]) \| (pdf-mut23h2n-\d+) \| ([^|]+) \| local \|([^|]+)\|", ln)
    if m:
        num, docid, titre, rest = m.group(1), m.group(2), m.group(3).strip(), m.group(4).rstrip(" |")
        R = {"27": ("R787", "44 172"), "28": ("R788", "29 846"), "29": ("R789", "24 621")}[num]
        new = (f"| hadith-tanawi-3 | {num} | {docid} | {titre} | prete | {rest} | "
               f"livrée {R[0]} (htmlFr {R[1]} car, QA PASS) ; bornes validées à l'extraction |")
        out.append(new)
        n_had += 1
        continue
    # résumés
    if ln == "| taqtit-tanawi-2 | التوقيت (taqṭīṭ) — 2e secondaire | 29 | bloquee |":
        out.append("| taqtit-tanawi-2 | التوقيت (taqṭīṭ) — 2e secondaire | 28 | local |")
        continue
    if ln == "| hadith-tanawi-3 | الحديث — 3e secondaire | 3 | local |":
        out.append("| hadith-tanawi-3 | الحديث — 3e secondaire | 0 | prete |")
        continue
    if ln.startswith("### taqtit-tanawi-2 — التوقيت (taqṭīṭ) — 2e secondaire ("):
        out.append("### taqtit-tanawi-2 — التوقيت (taqṭīṭ) — 2e secondaire (29 leçons : 1 prete, 28 local, 0 bloquee)")
        continue
    if ln.startswith("1. **local** : inventaire complet"):
        out.append(ln.replace("(45 fichiers)", "(49 fichiers)"))
        continue
    out.append(ln)

txt = "\n".join(out)
io.open(PATH, "w", encoding="utf-8").write(txt)
print(f"✓ lignes taqtit mises à jour : {n_taq} (1 prete + 28 local)")
print(f"✓ lignes hadith 27/28/29 → prete : {n_had}")
assert n_taq == 29 and n_had == 3, "comptage inattendu"
