#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R866 — « PAREIL POUR LES AUTRES » : hygiene typographique du corpus entier (couche FR uniquement)
#  F1) hadith-tanawi-2 : 3670 apostrophes ʼ (U+02BC) → ’ (U+2019) dans htmlFr — normalisation
#      sur la CONVENTION RÉELLE du corpus (63/64 livres = U+2019 exclusivement ; muqaddima de
#      tanawi-2 elle-même = U+2019 ; le worklog R865 disait « convention du corpus » à tort).
#      Translittération ʾ U+02BE / ʿ U+02BF intouchée. Pages ar intouchées.
#  F2) titleFr (leçons + livres) : apostrophes droites ' (U+0027) → ’ (U+2019) — attendu 452.
#  F3) htmlFr : <p> vides (<p></p>, <p>&nbsp;</p>, <p>&nbsp; </p>, <p> </p>) supprimés —
#      critère QA R862 « aucun <p> vide » ; les <p></p> du html ar = séparateurs de pages
#      du tirage, CONVENTION, intouchés.
#  F4) htmlFr : <h1></h1> vide supprimé (taqtit-tanawi-1 19324) — le h1 doit être unique.
# Méthode R865 : remplacements au niveau du texte JSON-échappé (formatage préservé, diff
# minimal), assertions strictes compte-par-compte, abort si ≠ attendu, JSON revalidé.
import json, os, re, sys

ROOT = "/home/z/my-project/minhaj-repo/content/books"
books = sorted(f for f in os.listdir(ROOT) if f.endswith(".json"))
EMPTY_P = re.compile(r"<p(?:\s[^>]*)?>\s*(?:&nbsp;)?\s*</p>")
EMPTY_H1 = re.compile(r"<h1(?:\s[^>]*)?>\s*</h1>\s*")
TITLEFR = re.compile(r'("titleFr"\s*:\s*)"((?:[^"\\]|\\.)*)"')

TOTALS = {"f1": 0, "f2": 0, "f3": 0, "f4": 0, "files": 0}
errors = []

# ---------- F1 : U+02BC → U+2019 dans htmlFr de hadith-tanawi-2 ----------
F1 = f"{ROOT}/hadith-tanawi-2.json"
raw = open(F1, encoding="utf-8").read()
b = json.loads(raw)
docs = ([b["intro"]] if b.get("intro") else []) + b["lessons"]
n_02bc = 0
for d in docs:
    if not d: continue
    v = d.get("htmlFr") or ""
    if v:
        for sp in re.findall(r'<span[^>]*>.*?</span>', v, flags=re.S):
            if "\u02BC" in sp:
                errors.append(f"F1: U+02BC dans span {d['docId']}")
        n_02bc += v.count("\u02BC")
    if "\u02BC" in (d.get("html") or ""):
        errors.append(f"F1: U+02BC dans html ar {d['docId']}")
if n_02bc != 3670:
    errors.append(f"F1: attendu 3670 U+02BC, trouvé {n_02bc}")
if not errors:
    for d in docs:
        if not d: continue
        v = d.get("htmlFr") or ""
        if "\u02BC" not in v: continue
        esc_old = json.dumps(v, ensure_ascii=False)
        esc_new = esc_old.replace("\u02bc", "\u2019")
        c = raw.count(esc_old)
        if c != 1:
            errors.append(f"F1: valeur {d['docId']} trouvée ×{c}"); break
        raw = raw.replace(esc_old, esc_new)
        TOTALS["f1"] += esc_old.count("\u02bc")
    if not errors and TOTALS["f1"] != 3670:
        errors.append(f"F1: fait {TOTALS['f1']} ≠ 3670")
    if not errors:
        json.loads(raw)
        open(F1, "w", encoding="utf-8").write(raw)
        print(f"F1 hadith-tanawi-2 : {TOTALS['f1']} × U+02BC → U+2019")

# ---------- F2/F3/F4 : tous les livres ----------
if not errors:
    for fn in books:
        path = f"{ROOT}/{fn}"
        r = open(path, encoding="utf-8").read()
        bk = json.loads(r)
        orig = r
        n2 = n3 = n4 = 0
        # F2 : titleFr via regex ciblée (préserve le formatage)
        def repl(m):
            nonlocal_count = 0
            val = m.group(2)
            if "'" in val:
                return m.group(1) + '"' + val.replace("'", "\u2019") + '"'
            return m.group(0)
        r2, k = TITLEFR.subn(lambda m: (m.group(1) + '"' + m.group(2).replace("'", "\u2019") + '"') if "'" in m.group(2) else m.group(0), r)
        if k:
            # compter les remplacements réels
            n2 = sum(m.group(2).count("'") for m in TITLEFR.finditer(r) if "'" in m.group(2))
            r = r2
        # F3/F4 : par valeur htmlFr (comme R865)
        for d in ([bk.get("intro")] if bk.get("intro") else []) + bk.get("lessons", []):
            if not d: continue
            v = d.get("htmlFr") or ""
            if not v: continue
            nv, a3 = EMPTY_P.subn("", v)
            nv, a4 = EMPTY_H1.subn("", nv)
            if a3 or a4:
                esc_old = json.dumps(v, ensure_ascii=False)
                esc_new = json.dumps(nv, ensure_ascii=False)
                c = orig.count(esc_old)
                if c != 1:
                    errors.append(f"F3/F4 {fn} {d['docId']}: valeur ×{c}")
                    break
                r = r.replace(esc_old, esc_new)
                n3 += a3; n4 += a4
        if errors: break
        if n2 or n3 or n4:
            json.loads(r)  # validité
            open(path, "w", encoding="utf-8").write(r)
            TOTALS["f2"] += n2; TOTALS["f3"] += n3; TOTALS["f4"] += n4
            TOTALS["files"] += 1
            print(f"   {fn}: titleFr {n2}, p_vides {n3}, h1_vides {n4}")

if errors:
    print()
    print("ABORT :")
    for e in errors: print("  ", e)
    sys.exit(1)

print()
print(f"TOTAUX : F1={TOTALS['f1']} U+02BC→U+2019 ; F2={TOTALS['f2']} ' → ’ dans titleFr ; F3={TOTALS['f3']} <p> vides retirés ; F4={TOTALS['f4']} <h1> vides retirés ; fichiers modifiés={TOTALS['files']}")
print("OK — corrections posées")
