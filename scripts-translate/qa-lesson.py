#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Minhāj — QA typographique d'une traduction main (et auto-fix).

Usage: python3 tr-tmp/qa-lesson.py tr-tmp/<docId>.html

Auto-fix (dans les nœuds texte uniquement, jamais dans les balises) :
  - espace fine insécable U+202F avant  ; : ! ? »
  - espace fine insécable U+202F après  «
  - apostrophe droite ' -> U+2019
  - double espace -> espace simple (dans les nœuds texte)

Vérifications dures (échec si non nulles) :
  1. 0 caractère arabe résiduel
  2. guillemets « » appariés (comptes égaux)
  3. balises appariées (h1-h4, p, dl, dt, dd, ul, ol, li, strong, em, i, b, table, thead, tbody, tr, td, th, blockquote, sup, sub, small)
  4. 0 apostrophe droite résiduelle
"""
import re
import sys

NB = "\u202f"   # narrow no-break space
# NB : U+FDFA (ﷺ, ligature de la salawat) est EXEMPTEE — convention du corpus
# savant (cf. hadith-2es/10960, fiqh-6ep/14116...) : symbole de vénération,
# non du texte arabe residuel.
ARABIC = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDF9\uFDFB-\uFDFF\uFE70-\uFEFF]")
VOID = {"br", "hr", "img", "input", "meta", "link"}
PAIRED = {"h1", "h2", "h3", "h4", "h5", "p", "dl", "dt", "dd", "ul", "ol", "li",
          "strong", "em", "i", "b", "table", "thead", "tbody", "tr", "td", "th",
          "blockquote", "sup", "sub", "small", "span", "div"}


def fix_text(t: str) -> str:
    # protéger les entités HTML (&nbsp; &amp; &#8230; …) avant toute transformation
    entities: list = []

    def _protect(m):
        entities.append(m.group(0))
        return f"\x00{len(entities) - 1}\x00"

    t = re.sub(r"&[a-zA-Z]+;|&#\d+;", _protect, t)
    # apostrophe droite -> typographique
    t = t.replace("'", "\u2019")
    # espace (y compris NBSP existant) avant ; : ! ? » -> NNBSP
    t = re.sub(r"[ \u00a0\u202f]*([;:!?»])", NB + r"\1", t)
    # espace après « -> NNBSP
    t = re.sub(r"«[ \u00a0\u202f]*", "«" + NB, t)
    # doubles espaces -> simple
    t = re.sub(r" {2,}", " ", t)
    # restaurer les entités protégées
    t = re.sub(r"\x00(\d+)\x00", lambda m: entities[int(m.group(1))], t)
    return t


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: qa-lesson.py <fichier.html>")
        sys.exit(1)
    path = sys.argv[1]
    with open(path, "r", encoding="utf-8") as fh:
        html = fh.read()

    # découpe balises / nœuds texte, auto-fix des nœuds texte.
    # R692 (414) : les spans RTL (arabe du tirage) sont exemptés du fix —
    # la typographie française (NNBSP avant ;) ne doit pas altérer la
    # ponctuation collée du tirage arabe (précédent corpus : 0 NNBSP+ponct
    # dans les spans de 410/412/413).
    AR_SPAN = re.compile(r'(<span dir="rtl" lang="ar">[^<]*</span>)')
    fixed = []
    for seg in AR_SPAN.split(html):
        if seg.startswith('<span dir="rtl" lang="ar">'):
            fixed.append(seg)
            continue
        for p in re.split(r"(<[^>]+>)", seg):
            fixed.append(fix_text(p) if not p.startswith("<") else p)
    out = "".join(fixed)
    if out != html:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(out)
        print("auto-fix typographique appliqué (NNBSP, apostrophes, doubles espaces)")

    errors = []
    # 1. arabe résiduel — convention phonétique R685 : l'écriture arabe est
    #    licite dans <span dir="rtl" lang="ar">…</span> (enrichissement
    #    enrich-layout.py, commit 548880f) ; elle reste interdite HORS de ces spans.
    body_no_ar_spans = re.sub(r'<span dir="rtl" lang="ar">[^<]*</span>', '', out)
    m = ARABIC.findall(body_no_ar_spans)
    if m:
        ctx = []
        for x in ARABIC.finditer(out):
            s = max(0, x.start() - 40)
            ctx.append(out[s:x.start() + 40].replace("\n", " "))
        errors.append(f"1. ARABE RESIDUEL ({len(m)} car) : " + " | ".join(ctx[:3]))
    # 2. guillemets
    n_o, n_c = out.count("«"), out.count("»")
    if n_o != n_c:
        errors.append(f"2. GUILLEMETS non apparies : {n_o} ouvrants vs {n_c} fermants")
    # 3. balises appariées
    counts = {}
    for m2 in re.finditer(r"<(/?)([a-zA-Z][a-zA-Z0-9]*)", out):
        closing, name = m2.group(1) == "/", m2.group(2).lower()
        if name in VOID or name not in PAIRED:
            continue
        c = counts.setdefault(name, [0, 0])
        c[0 if not closing else 1] += 1
    for name, (o, c) in sorted(counts.items()):
        if o != c:
            errors.append(f"3. BALISE <{name}> non appairee : {o} ouvrantes vs {c} fermantes")
    # 4. apostrophe droite résiduelle (nœuds texte)
    resid = []
    for p in re.split(r"(<[^>]+>)", out):
        if not p.startswith("<") and "'" in p:
            resid.append(p[:60])
    if resid:
        errors.append(f"4. APOSTROPHE DROITE residuelle : " + " | ".join(resid[:3]))
    # 5. parasites d'extraction (W74) — en-têtes de pilote et rappels de titre
    #    fuis dans le corps lors des poses W70-W72 (26 leçons tafsir-tanawi-3) ;
    #    contrôle dur depuis le cycle W74 (scripts/w73-repair.py, w74-verif.py).
    for pat, label in (
        ("htmlFr (français pur", "en-tête pilote « htmlFr (français pur…) »"),
        ("<p>Sourate al-Kahf", "rappel de titre « Sourate al-Kahf : les versets… »"),
        ("<p></p>", "paragraphe vide"),
    ):
        if pat in out:
            errors.append(f"5. PARASITE d'extraction : {label}")

    if errors:
        print("ECHEC QA :")
        for e in errors:
            print("  " + e)
        sys.exit(1)
    print(f"QA OK : {len(out)} car — 0 arabe, guillemets apparies ({n_o}), "
          f"balises appariees ({len(counts)}), 0 apostrophe droite")


if __name__ == "__main__":
    main()
