#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R802 — module partagé des poses fikr-islami-tanawi-2 / qiraat-tanawi-2 (livraison IA-4 + rédactions IA-1)."""
import sys, json, io
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r800_pose_lib import pose_lessons, MARKER  # noqa: F401

REPO = "/home/z/my-project/minhaj"
_TITLES = {}


def titles(book):
    if book not in _TITLES:
        d = json.load(io.open(f"{REPO}/content/books/{book}.json", encoding="utf-8"))
        _TITLES[book] = {x["docId"]: (x["titleAr"], x["titleFr"]) for x in d["lessons"]}
    return _TITLES[book]


NOTE_QIRAAT = ("Le texte officiel du manuel étant indisponible (portail habous hors service), les bays du poème "
               "ash-Shāṭibiyya (Ḥirz al-Amānī) sont consignés de la livraison IA-4, déclarés fermes par elle et à "
               "recroiser avant intégration ; la traduction française est la matière du cours, revérifiée avant "
               "l'intégration du contenu officiel.")

NOTE_FIKR = ("Le texte officiel du manuel étant indisponible (portail habous hors service, copie absente des dépôts), "
             "l'arabe du site est une composition de travail à remplacer à l'identique du fascicule officiel ; la "
             "traduction française est la matière du cours, revérifiée avant l'intégration du contenu officiel.")


def lesson(book, docId, sujet, num, arabe, secs, retenir, reserve="", note=None):
    titleAr, titleFr = titles(book)[docId]
    if note is None:
        note = NOTE_QIRAAT if book == "qiraat-tanawi-2" else NOTE_FIKR
    fr = [f"<h1>{titleFr}</h1>",
          f"<p>{num} du manuel de la deuxième année du cycle secondaire. {note} {sujet}</p>"]
    for h, p in secs:
        fr.append(f"<h2>{h}</h2>")
        fr.append(f"<p>{p}</p>")
    if reserve:
        fr.append(f"<p>Réserves de consignation : {reserve}</p>")
    fr.append("<h2>Ce qu'il faut retenir</h2>")
    fr.append("<ol>" + "".join(f"<li>{i}</li>" for i in retenir) + "</ol>")
    html = f"<h1>{titleAr}</h1>\n<p>{MARKER}</p>\n{arabe}"
    return {"docId": docId, "html": html, "htmlFr": "\n".join(fr)}


def bq(rows):
    """rows : str ou (texte, balise)."""
    out = "<blockquote>" + "".join(
        f"<p>{r}</p>" if isinstance(r, str) else f"<p>{r[0]}</p>" for r in rows) + "</blockquote>"
    return out


def bays_md(md_text):
    """Extrait les bays numérotés d'un bloc markdown du md IA-4 → liste de str."""
    rows = []
    for ln in md_text.strip().splitlines():
        ln = ln.strip().lstrip("> ").strip()
        if ln and ln[0].isdigit():
            rows.append(ln)
    return rows
