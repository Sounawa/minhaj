#!/usr/bin/env python3
# R875 — AUDIT QUALITATIF de la couche commentaires (34 fichiers, 948 entrées v2)
# 1) test O : chaque note s'ancrée-t-elle dans sa leçon (moteur du builder) ?
# 2) profondeur : mots par entrée (resume + notes + points), distribution
# 3) champs : type des notes, vocabulaire translit/ar/fr complets, auteur, avertissement
# 4) conventions : apostrophes droites, guillemets appariés, tirets —
import json, re, sys, unicodedata
from pathlib import Path
from collections import Counter

REPO = Path("/home/z/my-project/minhaj-repo")
sys.path.insert(0, str(REPO / "scripts"))
import importlib.util
_spec = importlib.util.spec_from_file_location("bs", REPO / "scripts" / "build-site.py")
bs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bs)  # import sans __main__ : OK

CDIR = REPO / "content" / "commentaires"
BDIR = REPO / "content" / "books"

def words(s):
    return len(re.findall(r"\S+", s)) if isinstance(s, str) else 0

books = {}
for p in sorted(BDIR.glob("*.json")):
    d = json.loads(p.read_text("utf-8"))
    les = {}
    for l in d.get("lessons", []):
        les[l.get("docId")] = l.get("htmlFr") or ""
    intro = d.get("intro") or {}
    if intro.get("docId"):
        les[intro.get("docId")] = intro.get("htmlFr") or ""
    books[d.get("livre") or p.stem] = les

stats = {
    "n_notes": 0, "sans_ancre": 0, "sans_type": 0,
    "vocab_ok": 0, "vocab_ko": 0, "vocab_total": 0,
    "sans_avert": 0, "sans_auteur": 0,
    "droits": 0, "guil_ko": 0,
}
par_livre = []
note_words_dist = []
entry_words_dist = []
types_counter = Counter()
sans_ancre_detail = []
thin_entries = []  # entrées < 120 mots

for p in sorted(CDIR.glob("*.json")):
    slug = p.stem
    d = json.loads(p.read_text("utf-8"))
    com = d.get("commentaires", {})
    bk = books.get(slug, {})
    n_ent = len(com)
    ent_words = []
    unres = 0
    for k, e in com.items():
        html = bk.get(k)
        notes = e.get("notes") or []
        n_notes = 0
        for n in notes:
            if not (isinstance(n, dict) and str(n.get("note") or "").strip()):
                continue
            n_notes += 1
            stats["n_notes"] += 1
            types_counter[n.get("type") or "SANS_TYPE"] += 1
            if not n.get("type"):
                stats["sans_type"] += 1
            note_words_dist.append(words(n.get("note")))
        # TEST O — moteur du builder
        restantes = []
        if html and notes:
            _, restantes = bs.ancrer_notes(html, e)
        unres += len(restantes)
        stats["sans_ancre"] += len(restantes)
        for n in restantes:
            sans_ancre_detail.append((slug, k, str(n.get('cible'))[:60]))
        # vocabulaire
        for v in (e.get("vocabulaire") or []):
            stats["vocab_total"] += 1
            if isinstance(v, dict) and v.get("ar") and v.get("translit") and v.get("fr"):
                stats["vocab_ok"] += 1
            else:
                stats["vocab_ko"] += 1
        if not (e.get("avertissement") or "").strip():
            stats["sans_avert"] += 1
        if not (e.get("auteur") or "").strip():
            stats["sans_auteur"] += 1
        w = words(e.get("resume")) + sum(note_words_dist[-n_notes:]) + sum(words(x) for x in (e.get("points") or []))
        ent_words.append(w)
        entry_words_dist.append(w)
        if w < 120:
            thin_entries.append((slug, k, w))
        # conventions sur tous les champs texte
        blobs = [str(e.get("resume") or ""), " ".join(e.get("points") or []),
                 " ".join(str(n.get("note")) for n in notes), str(e.get("avertissement") or "")]
        for b in blobs:
            stats["droits"] += b.count("'")  # apostrophe droite interdite hors ’
        for b in blobs:
            stats["guil_ko"] += b.count("«") != b.count("»")
    par_livre.append({
        "slug": slug, "n": n_ent, "unres": unres,
        "med_w": sorted(ent_words)[len(ent_words)//2] if ent_words else 0,
        "min_w": min(ent_words) if ent_words else 0,
        "max_w": max(ent_words) if ent_words else 0,
    })

def med(v):
    v = sorted(v); return v[len(v)//2] if v else 0

print(f"NOTES typées                 : {stats['n_notes']} (médiane {med(note_words_dist)} mots/note)")
print(f"  SANS champ « type »        : {stats['sans_type']}")
print(f"  NOTES SANS ANCRE (test O)  : {stats['sans_ancre']}")
print(f"VOCABULAIRE                  : {stats['vocab_total']} entrées ({stats['vocab_ko']} incomplètes)")
print(f"ENTRÉES sans avertissement   : {stats['sans_avert']} / sans auteur : {stats['sans_auteur']}")
print(f"APOSTROPHES DROITES '        : {stats['droits']}")
print(f"GUILLEMETS déséquilibrés (blocs) : {stats['guil_ko']}")
print(f"MOTS PAR ENTRÉE : médiane {med(entry_words_dist)} — min {min(entry_words_dist)} — max {max(entry_words_dist)} — entrées < 120 mots : {len(thin_entries)}")
print()
print("TYPES de notes déclarés :", dict(types_counter.most_common(12)))
print()
print(f"{'livre':<22}{'entr':>5}{'sansAncre':>10}{'medW':>6}{'minW':>6}{'maxW':>6}")
for r in sorted(par_livre, key=lambda x: x["slug"]):
    flag = " ⚠" if r["unres"] or r["min_w"] < 120 else ""
    print(f"{r['slug']:<22}{r['n']:>5}{r['unres']:>10}{r['med_w']:>6}{r['min_w']:>6}{r['max_w']:>6}{flag}")
print()
print("=== DÉTAIL NOTES SANS ANCRE (30 max) ===")
for s in sans_ancre_detail[:30]:
    print("  ", s)
print("=== ENTRÉES FAIBLES (<120 mots, 30 max) ===")
for s in thin_entries[:30]:
    print("  ", s)
