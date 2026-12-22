#!/usr/bin/env python3
# R875 — Inventaire complet de la couche commentaires (34 fichiers) :
# couverture / leçons, générations (v1 resume|explication|points vs v2 notes),
# longueurs, vocabulaire, champs vides, clés orphelines.
import json, re, sys
from pathlib import Path

REPO = Path("/home/z/my-project/minhaj-repo")
CDIR = REPO / "content" / "commentaires"
BDIR = REPO / "content" / "books"

def words(s):
    return len(re.findall(r"\S+", s)) if isinstance(s, str) else 0

def field_words(v):
    if isinstance(v, list):
        return sum(words(x) for x in v if isinstance(x, str))
    if isinstance(v, str):
        return words(v)
    return 0

books = {}
for p in sorted(BDIR.glob("*.json")):
    d = json.loads(p.read_text("utf-8"))
    les = {}
    for l in d.get("lessons", []):
        les[l.get("docId")] = l.get("titleFr") or l.get("title") or ""
    intro = d.get("intro") or {}
    iid = intro.get("docId")
    if iid:
        les[iid] = intro.get("titleFr") or "introduction"
    books[d.get("livre") or p.stem] = les

total_lessons = sum(len(v) for v in books.values())

rows = []
tot_entries = 0
tot_v2 = 0
tot_v1_only = 0
tot_covered = 0
grand_words = 0
orphans_all = []
empty_entries = 0
for p in sorted(CDIR.glob("*.json")):
    slug = p.stem
    d = json.loads(p.read_text("utf-8"))
    com = d.get("commentaires", {})
    bk = books.get(slug, {})
    bkids = set(bk.keys())
    n = len(com)
    v2 = v1 = both = 0
    vocab_n = 0
    notes_n = 0
    w_resume = w_exp = w_pts = 0
    empty_f = 0
    orphan = []
    covered_ids = set()
    for k, e in com.items():
        tot_entries += 1
        if k not in bkids:
            orphan.append(k)
            continue
        covered_ids.add(k)
        has_v2 = bool(e.get("notes"))
        has_v1 = bool(e.get("resume") or e.get("explication") or e.get("points"))
        if has_v2:
            v2 += 1
            tot_v2 += 1
            notes_n += len(e.get("notes") or [])
        if has_v1:
            v1 += 1
            tot_v1_only += 0
        if has_v2 and has_v1:
            both += 1
        if has_v1 and not has_v2:
            tot_v1_only += 1
        if not (has_v2 or has_v1):
            empty_entries += 1
            empty_f += 1
        vocab_n += len(e.get("vocabulaire") or [])
        w_resume += field_words(e.get("resume"))
        w_exp += field_words(e.get("explication"))
        w_pts += field_words(e.get("points"))
    grand_words += w_resume + w_exp + w_pts
    missing = sorted(bkids - covered_ids)
    tot_covered += len(covered_ids & bkids)
    rows.append({
        "slug": slug, "n_entries": n, "orphan": len(orphan),
        "lessons_book": len(bkids), "covered": len(covered_ids & bkids),
        "missing": len(missing),
        "v2_notes": v2, "v1_only": v1 - both if v1 > both else v1,
        "vocab": vocab_n, "notes": notes_n,
        "w_resume": w_resume, "w_exp": w_exp, "w_pts": w_pts,
        "empty": empty_f,
        "orphan_ids": orphan[:5],
    })

print(f"LEÇONS TOTAL (64 livres, leçons+intros) : {total_lessons}")
print(f"ENTRÉES commentaires (toutes clés)      : {tot_entries}")
print(f"  couvertes (clé = leçon réelle)        : {tot_covered}")
print(f"  EN V2 (notes typées)                  : {tot_v2}")
print(f"  EN V1 uniquement (resume/exp/points)  : {tot_v1_only}")
print(f"  entrées vides (aucun champ)           : {empty_entries}")
print(f"MOTS resume+explication+points          : {grand_words}")
print()
hdr = f"{'livre':<22}{'entr':>5}{'leçons':>7}{'couv':>5}{'manq':>5}{'v2':>4}{'v1seul':>7}{'vocab':>6}{'notes':>6}{'wRes':>7}{'wExp':>7}{'wPts':>7}{'orph':>5}{'vid':>4}"
print(hdr)
for r in sorted(rows, key=lambda r: r["slug"]):
    print(f"{r['slug']:<22}{r['n_entries']:>5}{r['lessons_book']:>7}{r['covered']:>5}{r['missing']:>5}{r['v2_notes']:>4}{r['v1_only']:>7}{r['vocab']:>6}{r['notes']:>6}{r['w_resume']:>7}{r['w_exp']:>7}{r['w_pts']:>7}{r['orphan']:>5}{r['empty']:>4}")

print()
print("=== LIVRES SANS AUCUNE ENTRÉE ===")
for slug in sorted(books.keys()):
    if slug not in {r["slug"] for r in rows}:
        print(f"  {slug} ({len(books[slug])} leçons)")

# détail clés orphelines par livre
print()
print("=== CLÉS ORPHELINES (pas une leçon du livre) ===")
for r in rows:
    if r["orphan"]:
        print(f"  {r['slug']}: {r['orphan']} — ex: {r['orphan_ids']}")
