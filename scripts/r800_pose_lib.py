#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R800 — module de pose commun pour la livraison IA-4 nettoyée (fikr-islami-tanawi-1 + tajwid-3es).

Pose des champs html (arabe, composition de travail balisée) et htmlFr (français structuré
au format zone R777 : h1 + intro de cadrage + h2 + « Ce qu'il faut retenir ») sur les slots
vides des deux livres. Convention honnête : chaque html porte une note « نص مؤقت — A REMPLACER ».
"""
import json, io, sys

REPO = "/home/z/my-project/minhaj"
MARKER = "[نص مؤقت مُعاد صياغته من المصادر الكلاسيكية المذكورة في الدرس — يُستبدل بنص الكتاب الرسمي عند عودة المصادر — A REMPLACER]"
NOTE_FIKR = ("Le texte officiel du manuel étant indisponible (portail habous hors service, copie absente des dépôts), "
             "la matière doctrinale de cette leçon est restituée de travail et ancrée sur les sources classiques citées.")
NOTE_TAJW = ("Le texte officiel du manuel étant indisponible (portail habous hors service), les vers du poème sont consignés "
             "depuis la copie archive.org du commentaire avec balises de lecture OCR honnêtes, recroisement au commentaire "
             "al-Nujūm al-Ṭawāliʿ restant à faire dès réaccessibilité du dépôt.")


def pose_lessons(slug, lessons):
    """lessons: liste de dicts {docId, html, htmlFr}. Remplit les slots vides seulement."""
    path = f"{REPO}/content/books/{slug}.json"
    d = json.load(io.open(path, encoding="utf-8"))
    by_id = {x.get("docId"): x for x in d["lessons"]}
    done, skipped = [], []
    for l in lessons:
        x = by_id.get(l["docId"])
        if x is None:
            skipped.append((l["docId"], "docId absent du JSON")); continue
        if len(x.get("htmlFr", "") or "") > 200:
            skipped.append((l["docId"], "slot déjà rempli — refus d'écraser")); continue
        x["html"] = l["html"]
        x["htmlFr"] = l["htmlFr"]
        done.append(l["docId"])
    io.open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
    print(f"{slug}: {len(done)} pose(s) — {', '.join(done)}")
    for s in skipped:
        print(f"  SKIP {s[0]}: {s[1]}")
    return done, skipped


def fikr_html(titleAr, body):
    return f"<h1>{titleAr}</h1>\n<p>{MARKER}</p>\n{body}"


def tajwid_html(titleAr, intro, bays_html, note_bays=""):
    parts = [f"<h1>{titleAr}</h1>", f"<p>{MARKER}</p>"]
    if intro:
        parts.append(f"<p>{intro}</p>")
    if bays_html:
        parts.append(bays_html)
    if note_bays:
        parts.append(f"<p>{note_bays}</p>")
    return "\n".join(parts)


def fr(num, note, titleFr, sections, retenir):
    """Construit le htmlFr standardisé. sections: liste [(titre h2, [paragraphes])]."""
    out = [f"<h1>{titleFr}</h1>"]
    intro = f"<p>{num} {note} {sections[0][0]}</p>"  # non utilisé, gardé pour signature
    return None
