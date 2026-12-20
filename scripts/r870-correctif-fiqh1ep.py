#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R870 — fiqh-1ep : reprise typographique complète de la couche française (30 leçons + intro)
#  (1) balises <em> cassées : fusion pour les termes arabes (wuḍū</em>ʾ → wuḍūʾ),
#      dé-italisation pour les mots français (mosqu</em>ée → mosquée)
#  (2) doubles parenthèses : (<em>X</em> <span>(ar)</span>) → (<em>X</em> <span>ar</span>)
#  (3) tirets cadratins « — » du texte fr → virgule (hors spans arabes ; « — suite » → « (suite) »)
#  (4) apostrophes dédoublées d''Abd → d'Abd
# Assertions strictes à chaque étape ; QA complète après écriture.
import json, re, sys

F = "/home/z/my-project/minhaj-repo/content/books/fiqh-1ep.json"
d = json.load(open(F, encoding="utf-8"))
docs = ([d["intro"]] if d.get("intro") else []) + d["lessons"]

SPAN_RE = re.compile(r'<span[^>]*dir="rtl"[^>]*>.*?</span>|<span[^>]*lang="ar"[^>]*>.*?</span>', re.S)
CONT_AR = re.compile(r"[ʾʿāīūṭḍṣḥẓĀĪŪṬḌṢḤẒ]")   # suite qui prolonge un terme arabe
CONT_FR = re.compile(r"^[éeés]+s?$")              # suite française : é, ée, ées…

stats = {"em_merge": 0, "em_fr": 0, "em_prefix": 0, "em_adjacent": 0, "em_apos": 0,
         "em_frfull": 0, "dbl_par": 0, "dash": 0,
         "dash_suite": 0, "dash_comma": 0, "apos": 0, "title_suite": 0}

def fail(msg):
    print("ABORT :", msg); sys.exit(1)

# ---------- (1-a) italiques parasites à l'ouverture en plein mot français ----------
def fix_em_open_fr(html):
    """é<em>voqu</em>ées → évoquées (mot français italique mal posé)"""
    global stats
    def rep(m):
        prefix, inner, cont = m.group(1), m.group(3), m.group(5)
        word = prefix + inner + cont
        if CONT_AR.search(word):
            return m.group(0)               # terme arabe : ne pas toucher
        stats["em_fr"] += 1
        return prefix + inner + cont
    return re.sub(r"([A-Za-zÀ-ÿ\u2019])(<em>)([A-Za-zÀ-ÿʾʿʼāīūṭḍṣḥẓĀĪŪṬḌṢḤẒ-]+)(</em>)(([A-Za-zÀ-ÿʾʿʼāīūṭḍṣḥẓ-]+)?)",
                  rep, html)

# ---------- (1-b) balises <em> cassées à la fermeture ----------
AMBIG = []
def fix_em(html):
    global stats
    out = []
    pos = 0
    for m in re.finditer(r"</em>([A-Za-zÀ-ÿʾʿʼāīūṭḍṣḥẓĀĪŪṬḌṢḤẒ-]+)", html):
        cont = m.group(1)
        # trouver l'ouverture <em> correspondante (la plus proche avant)
        open_pos = html.rfind("<em>", pos, m.start())
        if open_pos == -1:
            fail(f"em fermant sans ouvrant à {m.start()}: {html[m.start()-40:m.end()+40]!r}")
        inner = html[open_pos+4:m.start()]
        if CONT_AR.search(cont):           # terme arabe → tout dans l'em
            out.append(html[pos:open_pos])
            out.append("<em>" + inner + cont + "</em>")
            stats["em_merge"] += 1
        elif CONT_FR.match(cont):          # mot français → italique retiré
            out.append(html[pos:open_pos])
            out.append(inner + cont)
            stats["em_fr"] += 1
        else:
            # suite sans diacritique arabe : mot français (requête, acquittée…)
            out.append(html[pos:open_pos])
            out.append(inner + cont)
            stats["em_fr"] += 1
        pos = m.end()
    out.append(html[pos:])
    return "".join(out)

# ---------- (1-c) préfixes arabes hors de l'em : muṣ<em>ḥaf</em> → <em>muṣḥaf</em> ----------
def fix_em_prefix_ar(html):
    """fusionne le préfixe de translittération dans l'em (même mot arabisé)"""
    global stats
    out = []
    pos = 0
    for m in re.finditer(r"(?<![A-Za-zÀ-ÿ])([A-Za-zÀ-ÿʾʿʼāīūṭḍṣḥẓĀĪŪṬḌṢḤẒġĠ-]*)<em>([A-Za-zÀ-ÿʾʿʼāīūṭḍṣḥẓĀĪŪṬḌṢḤẒġ-]+)(</em>)", html):
        prefix, inner = m.group(1), m.group(2)
        if not prefix:
            continue
        word = prefix + inner
        if not CONT_AR.search(word):
            continue                       # mot français : déjà géré / ne pas toucher
        out.append(html[pos:m.start(1)])
        out.append("<em>" + word + "</em>")
        stats["em_prefix"] += 1
        pos = m.end()
    out.append(html[pos:])
    return "".join(out)

# ---------- (1-d) ems adjacents : <em>al-Nasā</em><em>ʾī</em> → <em>al-Nasāʾī</em> ----------
def fix_em_adjacent(html):
    global stats
    n = len(re.findall(r"</em><em>", html))
    stats["em_adjacent"] += n
    return html.replace("</em><em>", "")

# ---------- (1-e) jonction apostrophe : <em>ṭuma</em>'<em>nīna</em> → <em>ṭumaʾnīna</em> ----------
def fix_em_apos_junction(html):
    global stats
    n = 0
    # sans espace : l'apostrophe rejoint l'em précédent (normalisée en ʾ)
    html, k = re.subn(r"<em>([^<]+)</em>(['\u2019])<em>([^<]+)</em>", "<em>\\1\u02BE\\3</em>", html)
    n += k
    # avec espace : l'apostrophe ferme le mot précédent
    html, k = re.subn(r"<em>([^<]+)</em>(['\u2019]) (?=<em>)", "<em>\\1\u02BE</em> ", html)
    n += k
    stats["em_apos"] += n
    return html

# ---------- (1-f) mots français entiers en italique → texte droit ----------
FR_WORDS = {"lesquelles","linguistique","technique","pratiques","pratique","requise",
            "brique","islamique","auquel","lesquels","juridiques","juridique",
            "liquide","coranique","auxquelles","manquement","nuque","lequel",
            "appliquer","Mecque","cosmique","pathologique","mālikite","mu\u1e25ammadien","H\u0101shimite"}
def fix_em_french_full(html):
    global stats
    def rep(m):
        w = m.group(1).strip()
        if w.lower() in {x.lower() for x in FR_WORDS} or w in FR_WORDS:
            stats["em_frfull"] += 1
            return w
        return m.group(0)
    return re.sub(r"<em>([A-Za-zÀ-ÿāīūṭḍṣḥẓʾʿ][A-Za-zÀ-ÿāīūṭḍṣḥẓʾʿ -]{0,30})</em>", rep, html)

# ---------- (2) doubles parenthèses ----------
def fix_dbl_par(html):
    global stats
    # (  [em]  <span…>  (  X  )  </span>  )  →  (  [em]  <span…> X </span>  )
    pat = re.compile(r'\(((?:\s|&nbsp;)*(?:<em>[^<]*</em>)?\s*<span[^>]*dir="rtl"[^>]*>)\s*\(([^<]*)\)\s*(</span>\s*\))')
    def rep(m):
        stats["dbl_par"] += 1
        return "(" + m.group(1) + m.group(2) + m.group(3)
    return pat.sub(rep, html)

# ---------- (3) tirets ----------
def fix_dashes(html):
    global stats
    # segmenter hors spans arabes ; remplacer uniquement dans le texte fr
    parts = SPAN_RE.split(html)
    spans = SPAN_RE.findall(html)
    res = []
    # « — suite » (titres) avant tout : « … — suite » → « … (suite) »
    for i, p in enumerate(parts):
        n0 = len(re.findall(r"\s+\u2014\s+suite\b", p))
        stats["dash_suite"] += n0
        p = re.sub(r"\s+\u2014\s+suite\b", " (suite)", p)
        # « —, » et « , — » (tiret collé à une virgule)
        n1 = len(re.findall(r"\s+\u2014,\s+|\s+,\s+\u2014\s+", p))
        stats["dash_comma"] += n1
        p = re.sub(r"\s+\u2014,\s+", ", ", p)
        p = re.sub(r"\s+,\s+\u2014\s+", ", ", p)
        # tiret cadratin générique entouré de blancs (ou de &nbsp;)
        n2 = len(re.findall(r"(?:\s|&nbsp;)+\u2014(?:\s|&nbsp;)+", p))
        stats["dash"] += n2
        p = re.sub(r"(?:\s|&nbsp;)+\u2014(?:\s|&nbsp;)+", ", ", p)
        # collage résiduel : « mot— mot » ou « mot —mot »
        n3 = len(re.findall(r"[a-zà-ÿ\u2019]\u2014\s|\s\u2014[a-zà-ÿ]", p))
        if n3:
            p = re.sub(r"[a-zà-ÿ\u2019]\u2014\s", ", ", p)
            p = re.sub(r"\s\u2014[a-zà-ÿ]", ", ", p)
            stats["dash"] += n3
        # tiret pendu en fin de nœud texte (suivi de <br>, </p> ou fin) : retiré
        n4 = len(re.findall(r"(?:\s|&nbsp;)\u2014\s*(?=<br|</p|\Z)", p))
        stats["dash"] += n4
        p = re.sub(r"(?:\s|&nbsp;)\u2014\s*(?=<br|</p|\Z)", "", p)
        res.append(p)
    # reconstruire : parts et spans alternent (split conserve l'ordre)
    out = ""
    for i, p in enumerate(res):
        out += p
        if i < len(spans):
            out += spans[i]
    # nettoyage : doubles virgules / virgules orphelines avant ponctuation forte
    out = re.sub(r",\s*,+", ", ", out)
    out = re.sub(r",\s*([;:».!?])", r" \1", out)
    out = re.sub(r"«\s*,\s*", "« ", out)
    out = re.sub(r"[ \t]{2,}", " ", out)
    return out

# ---------- (4) apostrophes dédoublées ----------
def fix_apos(html):
    global stats
    n = len(re.findall(r"[\u2019\u02bc][\u2019\u02bc\u0027]|[\u0027][\u2019\u02bc]", html))
    stats["apos"] += n
    return re.sub(r"([\u2019\u02bc\u0027])[\u2019\u02bc\u0027]+", r"\1", html)

# ---------- application ----------
for x in docs:
    if not x: continue
    h = x.get("htmlFr") or ""
    if not h.strip(): continue
    h2 = fix_em_open_fr(h)
    h2 = fix_em_prefix_ar(h2)
    h2 = fix_em_apos_junction(h2)
    h2 = fix_em_adjacent(h2)
    h2 = fix_em(h2)
    h2 = fix_em_french_full(h2)
    h2 = fix_dbl_par(h2)
    h2 = fix_dashes(h2)
    h2 = fix_apos(h2)
    if h2 != h:
        x["htmlFr"] = h2
    t = x.get("titleFr") or ""
    t2, n = re.subn(r"\s+\u2014\s+suite\b", " (suite)", t)
    if n: stats["title_suite"] += n; x["titleFr"] = t2

print("STATISTIQUES :", stats)

# ---------- QA post-correctif ----------
AR = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]")
def fr_text(h):
    h2 = re.sub(r'<span[^>]*dir="rtl"[^>]*>.*?</span>', ' ', h, flags=re.S)
    h2 = re.sub(r'<span[^>]*lang="ar"[^>]*>.*?</span>', ' ', h2, flags=re.S)
    return re.sub(r"<[^>]+>", "", h2)

errs = []
for x in docs:
    if not x: continue
    did = x.get("docId", "?")
    h = x.get("htmlFr") or ""
    if not h.strip(): continue
    t = fr_text(h)
    if "—" in t:
        errs.append(("tiret résiduel", did, [m.group(0)[:60] for m in re.finditer(r".{25}\u2014.{25}", t)][:3]))
    if re.search(r"<em>[^<]{1,40}</em>[A-Za-zÀ-ÿʾʿʼāīūṭḍṣḥẓĀĪŪṬḌṢḤẒ-]", h):
        errs.append(("em cassé résiduel (suffixe)", did, ""))
    if re.search(r"[A-Za-zÀ-ÿʾʿʼāīūṭḍṣḥẓĀĪŪṬḌṢḤẒ]<em>", h):
        errs.append(("em cassé résiduel (préfixe)", did, ""))
    if re.search(r"[\u2019\u02bc\u0027][\u2019\u02bc\u0027]", h):
        errs.append(("apostrophe double", did, ""))
    if re.search(r"\((?:\s|&nbsp;)*(?:<em>[^<]*</em>)?\s*<span[^>]*dir=\"rtl\"[^>]*>\s*\([^<]*\)\s*</span>\s*\)", h):
        errs.append(("double parenthèse", did, ""))
    for tag in ["p","h1","h2","h3","em","strong","span","ul","li","ol"]:
        o = len(re.findall(rf"<{tag}[ >]", h)); c = len(re.findall(rf"</{tag}>", h))
        if o != c: errs.append(("balise", did, f"{tag}:{o}/{c}"))
    if re.search(r"<p(?:\s[^>]*)?>\s*(?:&nbsp;)?\s*</p>", h):
        errs.append(("p vide", did, ""))
    na = len(AR.findall(re.sub(r"<[^>]+>", "", fr_text(h))))
    if na: errs.append(("arabe hors span", did, str(na)))
    if re.search(r"\?\?|【|】|TODO|XXX|undefined|NaN", t):
        errs.append(("artefact", did, ""))

if errs:
    print("QA : ÉCHEC —", len(errs), "problèmes :")
    for e in errs[:20]: print("  ", e)
    sys.exit(1)

json.dump(d, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("QA : 0 problème — JSON réécrit")
print("leçons :", len(d["lessons"]), "| intro :", "oui" if d.get("intro") else "non")
