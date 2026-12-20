#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R871 — Correctif CORPUS : hygiène typographique de la couche FR des 64 livres
# + couche commentaires. Mêmes règles que R870 (fiqh-1ep) / R870-bis, étendues :
#   (1) balises <em> cassées : fusion termes arabes, dé-italisation mots français
#   (2) doubles parenthèses ( <em>X</em> <span>(ar)</span> ) → ( <em>X</em> <span>ar</span> )
#   (3) tirets cadratins « — » INCISES du texte fr → virgule ;
#       titres : « — suite / complément / annexe » → « (…) », alias « — Avicenne » → « (Avicenne) »,
#       reste des tirets de titres → virgule ; tirets pendus retirés
#       PRÉSERVÉS (convention C8 R871) : énumérations à tiret initial (« <p>— item »),
#       cellules-jokers ne contenant que « — », tirets isolés dans em/strong/li/th
#   (4) apostrophes dédoublées d''Abd → d'Abd
#   (5) <p> vides créés/résiduels retirés
# QA par livre après traitement ; le livre n'est écrit que si sa QA passe.
import json, re, os, sys

BOOKS = "/home/z/my-project/minhaj-repo/content/books"
COMMS = "/home/z/my-project/minhaj-repo/content/commentaires"

SPAN_RE = re.compile(r'<span[^>]*dir="rtl"[^>]*>.*?</span>|<span[^>]*lang="ar"[^>]*>.*?</span>', re.S)
CONT_AR = re.compile(r"[ʾʿāīūṭḍṣḥẓĀĪŪṬḌṢḤẒšŠǧǦṯṮḏḎḫḪḡḠġĠḳḵ]")
CONT_FR = re.compile(r"^[éeés]+s?$")
PH = "\uE000"  # marqueur de tiret protégé (restauré en fin)

stats = {"d_ayn": 0, "em_nest": 0, "em_merge": 0, "em_fr": 0, "em_prefix": 0, "em_adjacent": 0, "em_apos": 0,
         "dbl_par": 0, "dash": 0, "dash_suite": 0, "dash_pendu": 0, "dash_punct": 0,
         "title_suite": 0, "title_par": 0, "title_comma": 0,
         "apos": 0, "p_vide": 0, "prot_liste": 0, "prot_joker": 0}

# ---------- (0) élision française écrite avec ʿayn : dʿIbn → d’Ibn ----------
def fix_d_ayn(html):
    n = len(re.findall(r"d\u02BF", html))
    stats["d_ayn"] = stats.get("d_ayn", 0) + n
    html = html.replace("de\u02BF\u2014", "de ")
    return html.replace("d\u02BF", "d\u2019")

# ---------- (0-c) ems adjacents identiques : <em>X</em><em>X</em> → <em>X</em> ----------
def dedup_adjacent_ems(html):
    n = len(re.findall(r"<em>([^<]{2,60})</em><em>\1</em>", html))
    stats["em_dup"] = stats.get("em_dup", 0) + n
    return re.sub(r"<em>([^<]{2,60})</em><em>\1</em>", r"<em>\1</em>", html)

# ---------- (0-b) dé-nidification des <em> ----------
def unnest_ems(html):
    """aplatit les ems imbriqués et supprime les ems orphelins (paires cohérentes)"""
    tokens = []
    for m in re.finditer(r"<em>|</em>", html):
        tokens.append((m.group(0), m.start(), m.end()))
    if not tokens:
        return html
    drop = set()          # (start,end) des tokens supprimés
    stack = []            # (start, kept)
    for tk, s, e in tokens:
        if tk == "<em>":
            if any(k for _, k in stack):        # un em est déjà ouvert → imbriqué
                drop.add((s, e)); stack.append((s, False))
            else:
                stack.append((s, True))
        else:  # </em>
            if not stack:
                drop.add((s, e))
            else:
                _, kept = stack.pop()
                if not kept:
                    drop.add((s, e))
    # <em> ouverts jamais fermés → retirés
    for s, kept in stack:
        if kept:
            drop.add((s, s + 4))
    if not drop:
        return html
    out = []
    pos = 0
    for s, e in sorted(drop):
        out.append(html[pos:s])
        pos = e
    out.append(html[pos:])
    return "".join(out)

# ---------- (1-c) jonction apostrophe / hamza / ʿayn entre deux ems ----------
def fix_em_apos_junction(html):
    def norm(ch):
        return "\u02BF" if ch == "\u02BF" else "\u02BE"
    n = 0
    def rep(m):
        nonlocal n
        n += 1
        return "<em>" + m.group(1) + norm(m.group(2)) + m.group(3) + "</em>"
    html = re.sub(r"<em>([^<]+)</em>(['\u2019\u02BC\u02BE\u02BF])<em>([^<]+)</em>", rep, html)
    def rep2(m):
        nonlocal n
        n += 1
        return "<em>" + m.group(1) + norm(m.group(2)) + "</em> "
    html = re.sub(r"<em>([^<]+)</em>(['\u2019\u02BC\u02BE\u02BF]) (?=<em>)", rep2, html)
    stats["em_apos"] += n
    return html

# ---------- (1-a) italiques parasites à l'ouverture ----------
def fix_em_open_fr(html):
    def rep(m):
        prefix, inner, cont = m.group(1), m.group(3), m.group(5)
        word = prefix + inner + cont
        if CONT_AR.search(word):
            return m.group(0)
        stats["em_fr"] += 1
        return prefix + inner + cont
    return re.sub(r"([^\W_\u2019])(<em>)([\w-]+)(</em>)(([\w-]+)?)",
                  rep, html)

# ---------- (1-b) préfixes arabes hors de l'em ----------
def fix_em_prefix_ar(html):
    out = []
    pos = 0
    for m in re.finditer(r"([\w-]*)<em>([\w\u2019\u02BC\u0027 -]+)(</em>)", html):
        prefix, inner = m.group(1), m.group(2)
        if not prefix:
            continue
        word = prefix + inner
        out.append(html[pos:m.start(1)])
        if CONT_AR.search(word):
            out.append("<em>" + word + "</em>")
            stats["em_prefix"] += 1
        else:
            out.append(prefix + inner)          # mot français mal italique : dé-italisé
            stats["em_fr"] += 1
        pos = m.end()
    out.append(html[pos:])
    return "".join(out)

# ---------- (3-b') tirets collés à la ponctuation forte ----------
def fix_dash_punct(p):
    n = 0
    # « —: » « —; » « —! » « —? » « —» » « —… » (avec ou sans espace avant) → « : » etc.
    for punct in [";", ":", "!", "?", "\u00bb", "\u2026"]:
        found = re.findall(r"(?:\s+|[a-zà-ÿ\u2019\u02BF\u02BE])\u2014\s*" + re.escape(punct), p)
        n += len(found)
        p = re.sub(r"(?:\s+|[a-zà-ÿ\u2019\u02BF\u02BE])\u2014\s*" + re.escape(punct), " " + punct, p)
    # « —. » → «. » (point sans espace avant, espace après)
    found = re.findall(r"(?:\s+|[a-zà-ÿ\u2019\u02BF\u02BE])\u2014\s*\.", p)
    n += len(found)
    p = re.sub(r"(?:\s+|[a-zà-ÿ\u2019\u02BF\u02BE])\u2014\s*\.", ". ", p)
    stats["dash_punct"] += n
    return p

# ---------- (1-d) ems adjacents ----------
def fix_em_adjacent(html):
    n = len(re.findall(r"</em><em>", html))
    stats["em_adjacent"] += n
    return html.replace("</em><em>", "")

# ---------- (1-e) fusion/dé-italisation à la fermeture ----------
def fix_em(html, errs, did):
    out = []
    pos = 0
    for m in re.finditer(r"</em>([\w\u2019\u02BC\u0027-]+)", html):
        cont = m.group(1)
        open_pos = html.rfind("<em>", pos, m.start())
        if open_pos == -1:
            errs.append((did, "em fermant sans ouvrant", html[max(0, m.start()-50):m.end()+30]))
            pos = m.end()
            continue
        inner = html[open_pos+4:m.start()]
        if CONT_AR.search(cont):
            out.append(html[pos:open_pos])
            out.append("<em>" + inner + cont + "</em>")
            stats["em_merge"] += 1
        else:
            out.append(html[pos:open_pos])
            out.append(inner + cont)
            stats["em_fr"] += 1
        pos = m.end()
    out.append(html[pos:])
    return "".join(out)

# ---------- (2) doubles parenthèses ----------
def fix_dbl_par(html):
    pat = re.compile(r'\(((?:\s|&nbsp;)*(?:<em>[^<]*</em>)?\s*<span[^>]*dir="rtl"[^>]*>)\s*\(([^<]*)\)\s*(</span>\s*\))')
    def rep(m):
        stats["dbl_par"] += 1
        return "(" + m.group(1) + m.group(2) + m.group(3)
    return pat.sub(rep, html)

# ---------- (3-a) protections tirets ----------
def protect_dashes(html, quiet=False):
    # cellules/listes/em/strong réduits à « — » (jokers)
    def joker(m):
        if not quiet: stats["prot_joker"] += 1
        return m.group(1) + PH + m.group(4)
    html = re.sub(r'(<(td|th|li|em|strong|blockquote|dd)(?:\s[^>]*)?>\s*(?:&nbsp;)?)(\u2014)((?:\s|&nbsp;)*</\2>)', joker, html)
    # notes éditoriales « [— … » et jokers « [—] », tirets entre virgules (jokers de tableaux)
    def bracket(m):
        if not quiet: stats["prot_note"] = stats.get("prot_note", 0) + 1
        return m.group(1) + PH
    html = re.sub(r'(\[\s*)(\u2014)', bracket, html)
    html = re.sub(r'(,\s*)\u2014(?=\s*(?:,|</td|</th))', bracket, html)
    html = re.sub(r'([\u00ab\u201c](?:\s|&nbsp;|\u00a0|\u202f)*)\u2014', bracket, html)
    html = re.sub(r'\u2014(?=\s*[\u00bb\u201d])', PH, html)
    # énumérations à tiret initial (p/h/li/td/th/blockquote/dd/dt/strong/em)
    def liste(m):
        if not quiet: stats["prot_liste"] += 1
        return m.group(1) + (m.group(2) or "") + PH
    html = re.sub(r'(<(?:p|h[1-6]|li|td|th|blockquote|dd|dt|strong|em)(?:\s[^>]*)?>)((?:\s|&nbsp;)+)?(\u2014)', liste, html)
    return html

# ---------- (3-b) tirets incises → virgule ----------
def fix_dashes(html):
    parts = SPAN_RE.split(html)
    spans = SPAN_RE.findall(html)
    res = []
    for p in parts:
        # « — suite » en corps de texte → « (suite) »
        n0 = len(re.findall(r"\s+\u2014\s+suite\b", p))
        stats["dash_suite"] += n0
        p = re.sub(r"\s+\u2014\s+suite\b", " (suite)", p)
        # boucle : les tirets consécutifs (« — — ») exigent plusieurs passes
        for _pass in range(6):
            before = p
            # « —, » / « , — » (virgule avec ou sans espace avant)
            p = re.sub(r"\s+\u2014,\s+", ", ", p)
            p = re.sub(r",\s*\u2014\s+", ", ", p)
            p = re.sub(r"\s+,\s+\u2014\s+", ", ", p)
            # « mot —, » → « mot, » (tiret pendu avant virgule, mot devant)
            p = re.sub(r"([a-zà-ÿ\u2019\u02BF\u02BE])\s+\u2014\s*,", r"\1,", p)
            # tiret collé à la ponctuation forte (« —: », « —; », « —. » …)
            p = fix_dash_punct(p)
            # tiret générique entouré de blancs
            n2 = len(re.findall(r"(?:\s|&nbsp;)+\u2014(?:\s|&nbsp;)+", p))
            stats["dash"] += n2
            p = re.sub(r"(?:\s|&nbsp;)+\u2014(?:\s|&nbsp;)+", ", ", p)
            # collage résiduel
            n3 = len(re.findall(r"[a-zà-ÿ\u20190-9]\u2014\s|\s\u2014[a-zà-ÿ]", p))
            if n3:
                p = re.sub(r"[a-zà-ÿ\u20190-9]\u2014\s", ", ", p)
                p = re.sub(r"\s\u2014[a-zà-ÿ]", ", ", p)
                stats["dash"] += n3
            # label à tiret avant </em>/</strong> (N.d.T. — , a —) → « : »
            p = re.sub(r"([.;:a-zà-ÿ\u2019\u02BF\u02BE])\s*\u2014\s*(?=</(em|strong)>)", r"\1 : ", p)
            # tiret en début de chaîne (extrait de citation) → retiré
            p = re.sub(r"^\s*\u2014\s+", "", p)
            # tiret pendu (avant balise fermante, ] ou ) ou <br>)
            n4 = len(re.findall(r"(?:\s|&nbsp;)?\u2014\s*(?=<br|</p|</li|</td|</th|</h[1-6]|</em|</strong|\]|\)|,|\Z)", p))
            stats["dash_pendu"] += n4
            p = re.sub(r"(?:\s|&nbsp;)?\u2014\s*(?=<br|</p|</li|</td|</th|</h[1-6]|</em|</strong|\]|\)|,|\Z)", "", p)
            if p == before:
                break
        res.append(p)
    out = ""
    for i, p in enumerate(res):
        out += p
        if i < len(spans):
            out += spans[i]
    out = re.sub(r",\s*,+", ", ", out)
    out = re.sub(r",\s*([;:».!?])", r" \1", out)
    out = re.sub(r"«\s*,\s*", "« ", out)
    out = re.sub(r"[ \t]{2,}", " ", out)
    return out

# ---------- (3-c) titres ----------
def fix_title(t):
    if "—" not in t:
        return t
    t = re.sub(r"\s+\u2014,\s+", ", ", t)
    t = re.sub(r"\s+,\s+\u2014\s+", ", ", t)
    t = re.sub(r"\s+\u2014\s+suite\b", " (suite)", t)
    stats["title_suite"] += 1
    n = len(re.findall(r"\s+\u2014\s+complément\b", t))
    if n: stats["title_par"] += n
    t = re.sub(r"\s+\u2014\s+complément\b", " (complément)", t)
    t = re.sub(r"\s+\u2014\s+annexe\b(?=\))", ", annexe", t)
    n = len(re.findall(r"\s+\u2014\s+annexe\b", t))
    if n: stats["title_par"] += n
    t = re.sub(r"\s+\u2014\s+annexe\b", " (annexe)", t)
    t = re.sub(r"\s+\u2014\s+(Avicenne|Averroès)\b", r" (\1)", t)
    n = len(re.findall(r"\s+\u2014\s+", t))
    stats["title_comma"] += n
    t = re.sub(r"\s+\u2014\s+", ", ", t)
    t = re.sub(r"^\s*\u2014\s*", "", t)
    t = re.sub(r"\s+\u2014\s*$", "", t)
    t = re.sub(r",\s*,+", ", ", t)
    t = re.sub(r",\s*([;:.!?])", r"\1", t)
    t = re.sub(r"[ \t]{2,}", " ", t)
    return t.strip()

# ---------- (4) apostrophes dédoublées ----------
def fix_apos(html):
    n = len(re.findall(r"[\u2019\u02bc\u0027][\u2019\u02bc\u0027]+", html))
    stats["apos"] += n
    return re.sub(r"([\u2019\u02bc\u0027])[\u2019\u02bc\u0027]+", r"\1", html)

# ---------- (5) <p> vides ----------
def fix_p_vide(html):
    n = len(re.findall(r"<p(?:\s[^>]*)?>(?:\s|&nbsp;|,|;|\u00a0)*</p>", html))
    stats["p_vide"] += n
    return re.sub(r"<p(?:\s[^>]*)?>(?:\s|&nbsp;|,|;|\u00a0)*</p>", "", html)

# ---------- QA ----------
AR = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDF9\uFDFB-\uFDFF\uFE70-\uFEFF]")  # ﷺ exclu (conv. C5)

def fr_text(h):
    h2 = SPAN_RE.sub(' ', h)
    return re.sub(r"<[^>]+>", "", h2)

def qa_doc(h, did, errs):
    t = fr_text(h)
    # tirets : masquage des protections puis exclusion des spans ; il doit rester 0 « — »
    probe = protect_dashes(h, quiet=True)
    probe = SPAN_RE.sub(' ', probe)
    probe = re.sub(r"<[^>]+>", "", probe)
    rest = probe.count("\u2014")
    if rest:
        bad = [m.group(0)[:70] for m in re.finditer(r'.{0,45}\u2014.{0,45}', probe)][:2]
        errs.append((did, "tiret incise résiduel", bad[0] if bad else str(rest)))
    if re.search(r"<em>[^<]{1,40}</em>[\w-]", h):
        errs.append((did, "em cassé (suffixe)", ""))
    if re.search(r"[\w-]<em>", h):
        errs.append((did, "em cassé (préfixe)", ""))
    if re.search(r"</em><em>", h):
        errs.append((did, "em adjacent", ""))
    if re.search(r"[\u2019\u02bc\u0027][\u2019\u02bc\u0027]", h):
        errs.append((did, "apostrophe double", ""))
    if re.search(r'\((?:\s|&nbsp;)*(?:<em>[^<]*</em>)?\s*<span[^>]*dir="rtl"[^>]*>\s*\([^<]*\)\s*</span>\s*\)', h):
        errs.append((did, "double parenthèse", ""))
    o = len(re.findall(r"<span[ >]", h)); c = len(re.findall(r"</span>", h))
    if o != c: errs.append((did, "span", f"{o}/{c}"))
    for tag in ["p", "h1", "h2", "h3", "h4", "h5", "h6", "em", "strong", "ul", "ol", "li",
                "table", "tr", "td", "th", "blockquote", "sup", "sub", "dl", "dt", "dd"]:
        oo = len(re.findall(rf"<{tag}[ >]", h)); cc = len(re.findall(rf"</{tag}>", h))
        if oo != cc: errs.append((did, "balise", f"{tag}:{oo}/{cc}"))
    if re.search(r"<p(?:\s[^>]*)?>\s*(?:&nbsp;)?\s*</p>", h):
        errs.append((did, "p vide", ""))
    na = len(AR.findall(t))
    if na: errs.append((did, "arabe hors span", str(na)))
    if re.search(r"\?\?|【|】|TODO|XXX|undefined|NaN", t):
        errs.append((did, "artefact", ""))

def protect_dashes_count(h):
    probe = protect_dashes(h, quiet=True)
    return probe.count(PH)

# ---------- application livres ----------
book_errors = {}
processed = []
for fn in sorted(os.listdir(BOOKS)):
    if not fn.endswith(".json"):
        continue
    F = f"{BOOKS}/{fn}"
    d = json.load(open(F, encoding="utf-8"))
    docs = ([d["intro"]] if d.get("intro") else []) + d.get("lessons") or []
    errs = []
    for x in docs:
        if not x: continue
        h = x.get("htmlFr") or ""
        if not h.strip():
            continue
        did = str(x.get("docId") or "?")
        h2 = fix_d_ayn(h)
        h2 = unnest_ems(h2)
        h2 = dedup_adjacent_ems(h2)
        h2 = fix_em_open_fr(h2)
        h2 = fix_em_prefix_ar(h2)
        h2 = fix_em_apos_junction(h2)
        h2 = fix_em_adjacent(h2)
        h2 = fix_em(h2, errs, did)
        h2 = fix_dbl_par(h2)
        h2 = protect_dashes(h2)
        h2 = fix_dashes(h2)
        h2 = h2.replace(PH, "\u2014")
        h2 = fix_p_vide(h2)
        h2 = fix_apos(h2)
        if h2 != h:
            x["htmlFr"] = h2
        t = x.get("titleFr") or ""
        t2 = fix_title(t)
        if t2 != t:
            x["titleFr"] = t2
    # QA du livre (re-boucle sur l'état écrit)
    for x in docs:
        if not x: continue
        h = x.get("htmlFr") or ""
        if not h.strip(): continue
        qa_doc(h, str(x.get("docId") or "?"), errs)
    if errs:
        book_errors[fn] = errs[:12]
        print(f"  SKIP {fn} : {len(errs)} problème(s)")
        continue
    json.dump(d, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    processed.append(fn)

print()
print("STATISTIQUES :", stats)
print()
print(f"livres traités : {len(processed)} / 64")
if book_errors:
    print("LIVRES EN ÉCHEC :", list(book_errors))
    for fn, es in book_errors.items():
        for e in es:
            print("   ", fn, "|", e)
    sys.exit(1)

cstats = {"dash": 0, "apos": 0, "champs": 0, "em": 0}

def fix_field(o, path=""):
    """pipeline complet du livre, appliqué à chaque chaîne de la couche commentaires"""
    if isinstance(o, str):
        h = fix_d_ayn(o)
        h = unnest_ems(h)
        h = dedup_adjacent_ems(h)
        h = fix_em_open_fr(h)
        h = fix_em_prefix_ar(h)
        h = fix_em_apos_junction(h)
        h = fix_em_adjacent(h)
        errs = []
        h = fix_em(h, errs, path)
        h = fix_dbl_par(h)
        h = protect_dashes(h)
        h = fix_dashes(h)
        h = h.replace(PH, "\u2014")
        h = fix_p_vide(h)
        h2 = fix_apos(h)
        if h2 != o:
            cstats["champs"] += 1
        return h2
    if isinstance(o, list):
        return [fix_field(x, path + f"[{k}]") for k, x in enumerate(o)]
    if isinstance(o, dict):
        return {k: fix_field(v, path + "." + str(k)) for k, v in o.items()}
    return o

n_comm = 0
for fn in sorted(os.listdir(COMMS)):
    if not fn.endswith(".json"): continue
    F = f"{COMMS}/{fn}"
    d = json.load(open(F, encoding="utf-8"))
    resid = 0
    def scan(o):
        # les tirets protégés (citations « — », notes [—], listes) ne comptent pas
        global resid
        if isinstance(o, str):
            probe = protect_dashes(o, quiet=True)
            resid += probe.count("\u2014")
        elif isinstance(o, list):
            for x in o: scan(x)
        elif isinstance(o, dict):
            for v in o.values(): scan(v)
    d2 = fix_field(d, fn)
    scan(d2)
    if resid:
        print(f"  SKIP commentaires {fn} : {resid} tirets résiduels")
        continue
    if d2 != d:
        json.dump(d2, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        n_comm += 1
print()
print("COMMENTAIRES :", cstats, "| fichiers réécrits :", n_comm)
print("R871-CORRECTIF : terminé")
