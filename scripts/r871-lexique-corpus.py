#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R871 phase 3 — mot arabe à côté de chaque translittération (moteur v2)
#  * fusion des consonnes géminées (Khaṭṭāb → خطاب), voyelle initiale → ا (uṣūl → اصول)
#  * variantes ال (termes à article et noms), hamza (porte/effacée), tāʾ marbūṭa,
#    digraphes français ch/sh/kh/th/dh/gh, prépositions wa/li/bi…, pluriels français -s
# Phase A : résolution unique par forme (paire vérifiée > LEX870 > sondes mots > n-grammes)
# Phase B : insertion à la première occurrence par leçon (convention R870)
import json, re, os, sys, collections

BOOKS = "/home/z/my-project/minhaj-repo/content/books"
COMMS = "/home/z/my-project/minhaj-repo/content/commentaires"
AR_LETTER = re.compile(r"[\u0621-\u064A]")
CONT_AR = re.compile(r"[ʾʿāīūṭḍṣḥẓĀĪŪṬḌṢḤẒšŠǧǦṯṮḏḎḫḪḡḠġĠ]")
FR_SUFFIX = re.compile(r"(ites?|\u012btes?|ismes?|iques?|iennes?|iens?|ures?|ances?|ences?|istes?|eries?|ements?|euse|euses)s?$")

CHARMAP = {
    "ā": "ا", "ī": "ي", "ū": "و",
    "ṭ": "ط", "ḍ": "ض", "ṣ": "ص", "ḥ": "ح", "ẓ": "ظ", "ṯ": "ث",
    "ḏ": "ذ", "ḫ": "خ", "ġ": "غ", "ḡ": "غ", "š": "ش", "ǧ": "ج",
    "ḳ": "ق", "ḵ": "ك", "ṇ": "ن", "ṛ": "ر", "ḣ": "ه", "ś": "س",
    "ŭ": "و", "ğ": "ج", "ģ": "ج", "đ": "د",
    "b": "ب", "t": "ت", "p": "ب", "r": "ر", "n": "ن", "m": "م", "l": "ل",
    "k": "ك", "q": "ق", "f": "ف", "s": "س", "d": "د", "z": "ز",
    "h": "ه", "w": "و", "y": "ي", "j": "ج", "g": "ج", "x": "خ",
    "c": "س", "v": "و",
}
DIGRAPHS = {"ch": "ش", "sh": "ش", "kh": "خ", "th": "ث", "dh": "ذ", "gh": "غ"}
VOWELS_SHORT = set("aeiouèéêàûôùîâ")
ARTICLE = re.compile(r"^(a(?:ch|sh|kh|th|dh|gh|l|ṣ|ḍ|ṭ|ṯ|ẓ|n|r|s|d|t|ḏ|š|k|z))-(.+)$")
ARTICLE2 = re.compile(r"^(ch|sh|kh|th|dh|gh|l|ṣ|ḍ|ṭ|ṯ|ẓ|n|r|s|d|t|ḏ|š|k|z)-(.+)$")
PREPOS = re.compile(r"^(li|bi|wa|ka|ta|l|b|k|w|f|n)-(.+)$")

def bare_word(t):
    t = t.strip().strip(".,;:!?«»\"'’()\u202f\u00a0")
    if not t or len(t) > 40:
        return set()
    had_article = False
    n_dual = False
    pre_c = ""
    rest = t
    if rest.endswith("s") and len(rest) > 3 and not rest.endswith("ās"):
        rest = rest[:-1]                      # pluriel français
    m = PREPOS.match(rest)
    if m:
        pl = m.group(1)
        rest = m.group(2)
        if pl == "l":                          # l-ʿAbbās / l-Walīd = queue de l'article
            had_article = True
        elif pl == "n":                        # n-nāsi → الناس ; wa-n-ḥur → ونحر
            n_dual = True
            had_article = True
        else:
            c = CHARMAP.get(pl[0])
            if not c:
                return set()
            pre_c = c
            m3 = ARTICLE2.match(rest)          # wa-l-tanwīr → والتنوير
            if m3:
                had_article = True
                rest = m3.group(2)
    else:
        m2 = ARTICLE.match(rest)
        if m2:
            had_article = True
            rest = m2.group(2)
    base = []
    hamza_pos = []
    n = len(rest)
    i = 0
    while i < n:
        two = rest[i:i + 2].lower()
        if two in DIGRAPHS:
            fused = DIGRAPHS[two]
            split = "سه" if two in ("ch", "sh") else None
            base.append(("F", fused, split))
            i += 2
            continue
        ch = rest[i]
        if ch in ("ʾ", "’", "\u02bc", "أ", "ء", "إ"):
            nxt = rest[i + 1] if i + 1 < n else ""
            base.append(("H", "ا", nxt not in "āīū"))
            i += 1
            continue
        if ch in ("ʿ", "\u02bf"):
            base.append(("C2", "ع", None))
            i += 1
            continue
        if i == 0 and ch in "īī" and not pre_c:
            base.append(("C", "اي", None))
            i += 1
            continue
        if i == 0 and ch in "ūŪ" and not pre_c:
            base.append(("C", "او", None))
            i += 1
            continue
        low = ch.lower()
        if low == "h":
            base.append(("D", "ه", "ح"))
            i += 1
            continue
        if low in CHARMAP:
            base.append(("C", CHARMAP[low], None))
            i += 1
            continue
        if low in VOWELS_SHORT:
            if i == 0 and not pre_c:
                base.append(("C", "ا", None))
            i += 1
            continue
        if ch in "-‑–\u2011":
            i += 1
            continue
        return set()
    if len(base) < 2:
        return set()
    # slots : chaque position → liste de choix ("" = lettre supprimée)
    slots = []
    for j, (k, a, b) in enumerate(base):
        if k == "C":
            slots.append([a])
        elif k == "D":
            slots.append([a, b])            # ه / ح
        elif k == "F":
            slots.append([a] + ([b] if b else []))   # ش / سه…
        elif k == "H":
            slots.append([a] + ([""] if b else []))   # porteur d'hamza / effacé (pas devant voyelle longue)
        elif k == "C2":
            slots.append([a] + ([""] if j == len(base) - 1 else []))  # ʿ final seul peut tomber (ʿAlāʿ → علاء)
        # chaque slot ≤ 2 choix ; total borné à 64
    combos = [[]]
    for sl in slots:
        combos = [c + [s] for c in combos for s in sl]
        if len(combos) > 64:
            combos = combos[:64]
    variants = {"".join(c) for c in combos}
    # collapse des géminées comme variante supplémentaire
    def collapse(w):
        return re.sub(r"(.)\1+", r"\1", w)
    variants |= {collapse(v) for v in list(variants)}
    # terminaisons
    last = rest[-1]
    extra = set()
    for v in list(variants):
        if last in ("a", "e"):
            extra |= {v + "ة", v + "ا", v + "ه"}
        elif last in "uūw" and len(v) >= 2:
            extra.add(v + "ا")               # كانوا / قالوا
        elif last == "t" and len(v) >= 2:
            extra.add(v[:-1] + "ة")
        if len(rest) >= 3 and rest[-2:] in ("an", "un", "in") and rest[-3] not in "āīū":
            extra.add(v[:-2])
            if len(rest) >= 3 and rest[-3] == "t":
                extra.add(v[:-2] + "ة")      # Khāliṣatun → خالصة
    variants |= extra
    variants |= {collapse(e) for e in extra}
    # préfixe de préposition (wa-, li-…) porté par toutes les variantes
    if pre_c:
        variants = {pre_c + v for v in variants}
    # n- double : ن attaché (wa-n-ḥur) ET lecture article (n-nāsi → الناس)
    if n_dual:
        variants |= {"ن" + v for v in list(variants)}
    # variante avec ال (article explicite, nom capitalisé, ou défini dans le tirage)
    first_alpha = next((c for c in t if c.isalpha()), "")
    if first_alpha not in ("ʿ", "ʾ", "\u02bf", "\u02be"):
        if had_article and pre_c:
            variants |= {pre_c + "ال" + v[len(pre_c):] for v in variants}
        elif pre_c:
            variants |= {pre_c + "ال" + v[len(pre_c):] for v in variants}
        else:
            variants |= {"ال" + v for v in variants if not v.startswith("ال")}
    # variante ll- initial (llāhi → الله, lladhīna → الذين)
    if rest[:2] == "ll":
        variants |= {"ال" + v[1:] for v in variants if v.startswith("ل")}
    variants |= {re.sub(r"(.)\1+", r"\1", v) for v in list(variants)}
    return {v for v in variants if len(v) >= 2 and v not in ("ال", "ا")}

def norm_ar(w):
    w = re.sub(r"[\u064B-\u065F\u0670\u06D6-\u06ED\u0640\u08F0-\u08FF]", "", w)
    w = w.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ٱ", "ا")
    w = w.replace("ى", "ا")
    w = w.replace("ئ", "").replace("ؤ", "").replace("ء", "")
    return w

def term_variants(term):
    term = term.strip()
    words = term.split()
    if not words or len(words) > 4:
        return []
    per_word = []
    for w in words:
        vs = bare_word(w)
        if not vs:
            return []
        per_word.append(sorted(vs))
    combos = [[]]
    for vs in per_word:
        combos = [c + [v] for c in combos for v in vs]
        if len(combos) > 512:
            combos = combos[:512]
    return combos

AR_TOKEN = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]+")
SPAN_AR = re.compile(r'<span[^>]*dir="rtl"[^>]*>(.*?)</span>|<span[^>]*lang="ar"[^>]*>(.*?)</span>', re.S)

def span_texts(h):
    for m in SPAN_AR.finditer(h):
        inner = m.group(1) if m.group(1) is not None else m.group(2)
        yield re.sub(r"<[^>]+>", " ", inner)

def main():
    apply_mode = "--apply" in sys.argv
    books = sorted(f for f in os.listdir(BOOKS) if f.endswith(".json"))
    lex_ns = {}
    lex_src = open("/home/z/my-project/minhaj-repo/scripts/r870-lexique-arabe-fiqh1ep.py", encoding="utf-8").read()
    m = re.search(r"LEX = \{(.*?)\n\}", lex_src, re.S)
    exec("LEX = {" + m.group(1) + "\n}", lex_ns)
    LEX870 = lex_ns["LEX"]
    _lex2 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "r871-lex2.json")
    if not os.path.exists(_lex2):
        _lex2 = "/home/z/my-project/scripts/r871-lex2.json"
    LEX2 = json.load(open(_lex2, encoding="utf-8"))

    corpus_tokens = []
    verified = {}
    doc_targets = []
    book_dicts = {}
    for fn in books:
        d = json.load(open(f"{BOOKS}/{fn}", encoding="utf-8"))
        book_dicts[fn] = d
        docs = ([d["intro"]] if d.get("intro") else []) + d.get("lessons") or []
        for xi, x in enumerate(docs):
            if not x: continue
            h = x.get("htmlFr") or ""
            if not h.strip(): continue
            did = str(x.get("docId") or xi)
            corpus_tokens.extend(AR_TOKEN.findall(re.sub(r"<[^>]+>", " ", x.get("html") or "")))
            for st in span_texts(h):
                corpus_tokens.extend(AR_TOKEN.findall(st))
            seen = set()
            targets = []
            for mm in re.finditer(r'<em>([^<]{1,60}?)</em>', h):
                term = mm.group(1).strip()
                end = mm.end()
                if re.match(r'\s*<span', h[end:end + 24]):
                    g = re.match(r'\s*<span[^>]*>\s*\(?([^<]{1,40}?)\)?\s*</span>', h[end:end + 240])
                    if g and CONT_AR.search(term) and term not in verified:
                        ar = g.group(1).strip()
                        if ar and AR_LETTER.search(ar) and not re.search(r'[.,;:!?«»"“”()—–]', ar) and len(ar) <= 30:
                            verified[term] = ar
                    continue
                if term in seen:
                    continue
                if not CONT_AR.search(term) or FR_SUFFIX.search(term):
                    continue
                if len(term) <= 2 or (term.isupper() and len(term) >= 3):
                    continue
                seen.add(term)
                targets.append((end, term))
            if targets:
                doc_targets.append((fn, xi, x, did, targets))
    # paires vérifiées + tokens des commentaires (cible contient du htmlFr)
    comm_terms = 0
    for fn in sorted(os.listdir(COMMS)):
        if not fn.endswith(".json"): continue
        d = json.load(open(f"{COMMS}/{fn}", encoding="utf-8"))
        stack = [d]
        while stack:
            o = stack.pop()
            if isinstance(o, str):
                corpus_tokens.extend(AR_TOKEN.findall(re.sub(r"<[^>]+>", " ", o)))
                for mm in re.finditer(r'<em>([^<]{1,60}?)</em>', o):
                    term = mm.group(1).strip()
                    g = re.match(r'\s*<span[^>]*>\s*\(?([^<]{1,40}?)\)?\s*</span>', o[mm.end():mm.end() + 240])
                    if g and CONT_AR.search(term) and term not in verified:
                        ar = g.group(1).strip()
                        if ar and AR_LETTER.search(ar) and not re.search(r'[.,;:!?«»"“”()—–]', ar) and len(ar) <= 30:
                            verified[term] = ar
            elif isinstance(o, list):
                stack.extend(o)
            elif isinstance(o, dict):
                stack.extend(o.values())
    print("tokens corpus :", len(corpus_tokens), "| paires vérifiées :", len(verified), file=sys.stderr)

    corpus_index = collections.defaultdict(collections.Counter)
    norm_tokens = [norm_ar(w) for w in corpus_tokens]
    for w, n in zip(corpus_tokens, norm_tokens):
        w2 = w.strip("\ufd3e\ufd3f\ufd3c\ufd3d\u066d\u06d4")
        if len(n) >= 2 and AR_LETTER.search(w2):
            corpus_index[n][w2] += 1
    phr_index = collections.defaultdict(collections.Counter)
    n = len(corpus_tokens)
    ok_tok = [bool(AR_LETTER.search(t)) for t in corpus_tokens]
    for L in (2, 3, 4):
        for i in range(n - L + 1):
            if not all(ok_tok[i:i + L]):
                continue
            seq = norm_tokens[i:i + L]
            if all(len(s) >= 2 for s in seq):
                phr_index[(L, tuple(seq))][" ".join(corpus_tokens[i:i + L])] += 1
    print("n-grammes :", len(phr_index), file=sys.stderr)

    all_terms = collections.Counter()
    for fn, xi, x, did, targets in doc_targets:
        for _, t in targets:
            all_terms[t] += 1
    gloss = {}
    n_pair = n_lex = n_word = n_phrase = 0
    unmatched = {}
    for term in sorted(all_terms):
        ar = verified.get(term)
        if ar:
            gloss[term] = ar; n_pair += 1; continue
        ar = LEX870.get(term)
        if not ar and "ch" in term:
            ar = LEX870.get(term.replace("ch", "š"))
        if ar:
            gloss[term] = ar; n_lex += 1; continue
        ar = LEX2.get(term)
        if ar:
            gloss[term] = ar; n_lex += 1; continue
        best = None
        for combo in term_variants(term):
            if len(combo) == 1:
                hit = corpus_index.get(combo[0])
                if hit:
                    form, cnt = hit.most_common(1)[0]
                    score = cnt * (0.4 if combo[0].endswith("ه") else 1.0)
                    if best is None or score > best[1]:
                        best = (form, score)
            else:
                hit = phr_index.get((len(combo), tuple(combo)))
                if hit:
                    form, cnt = hit.most_common(1)[0]
                    if best is None or cnt * 2 > best[1]:
                        best = (form, cnt * 2)
        if best:
            gloss[term] = best[0]
            n_word += 1
        else:
            unmatched[term] = all_terms[term]
    n_phrase = 0
    print(f"résolution : paires {n_pair} + LEX870 {n_lex} + sondes {n_word} = {len(gloss)} | non résolues {len(unmatched)} (occ. {sum(unmatched.values())})")
    json.dump(gloss, open("/home/z/my-project/scripts/r871-glosses.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(unmatched, open("/home/z/my-project/scripts/r871-unmatched.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    ins_total = 0
    per_book = collections.Counter()
    changed_books = {}
    for fn, xi, x, did, targets in doc_targets:
        d = book_dicts[fn]
        h = x.get("htmlFr") or ""
        inserts = []
        done = set()
        for end, term in targets:
            if term in done:
                continue
            done.add(term)
            ar = gloss.get(term)
            if not ar:
                continue
            mstart = h.rfind("<em>" + term + "</em>", 0, end)
            before = h[:mstart].rstrip() if mstart > 0 else ""
            in_paren = before.endswith("(") or before.endswith("&nbsp;(")
            span = f'<span dir="rtl" lang="ar">{ar}</span>' if in_paren \
                   else f'<span dir="rtl" lang="ar">({ar})</span>'
            inserts.append((end, span))
        if inserts:
            for end, span in sorted(inserts, key=lambda t: -t[0]):
                h = h[:end] + " " + span + h[end:]
            x["htmlFr"] = h
            ins_total += len(inserts)
            per_book[fn] += len(inserts)
            changed_books[fn] = d
    for fn, d in changed_books.items():
        if apply_mode:
            if not (d.get("lessons") or d.get("intro")):
                print(f"ABORT : {fn} n'a plus de lessons — écriture refusée", file=sys.stderr)
                sys.exit(1)
            json.dump(d, open(f"{BOOKS}/{fn}", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("insertions totales :", ins_total)
    for fn, n in per_book.most_common(12):
        print(f"   {fn.replace('.json',''):28s} {n}")
    if not apply_mode:
        print("MODE SONDAGE — relancer avec --apply pour écrire")

if __name__ == "__main__":
    main()
