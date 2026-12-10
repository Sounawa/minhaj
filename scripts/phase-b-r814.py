#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R814 phase B — corrections mécaniques sûres sur htmlFr :
  1. arabe hors spans → <span dir="rtl" lang="ar">…</span> (45 docs)
  2. balises non appariées → réparation par pile (fermants manquants insérés,
     fermants orphelins retirés)
  3. leçons sans <h1> → h1 posé avec titleFr (2 docs)
  4. span dir="rtl" sans lang="ar" → lang ajouté (fiqh-3es/pdf-29)
  5. élisions françaises mal espacées (puisqu ’il) → espace retiré
  6. typos françaises à mots doublés, vérifiées une à une (remplacements exacts)

Invocations :
  python3 scripts/phase-b-r814.py --plan   # comptes prévus, rien n'écrit
  python3 scripts/phase-b-r814.py --run    # applique et écrit les JSON
"""
import json, os, re, sys

HOME = '/home/z/my-project/minhaj'
BOOKS = os.path.join(HOME, 'content', 'books')
AR = '\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDF9\uFDFB-\uFDFF\uFE70-\uFEFF'  # FDFA (ﷺ) exempté
AR_RUN = re.compile(f'[{AR}](?:[ \u00a0]?[{AR}\u060C\u061B\u061F\u06D4])*[{AR}]|[{AR}]')
RTL_SPAN = re.compile(r'<span[^>]*dir="rtl"[^>]*>.*?</span>', re.S)
TAG = re.compile(r'<[^>]+>')
TAGS = ('div', 'table', 'thead', 'tbody', 'tr', 'td', 'th', 'ul', 'ol', 'li',
        'dl', 'dt', 'dd', 'blockquote', 'h1', 'h2', 'h3', 'h4', 'p', 'strong',
        'em', 'i', 'b', 'span', 'small', 'sup', 'sub')
OPEN_RE = re.compile(r'<(/?)([a-z0-9]+)([^>]*)>')

# typos à mots doublés vérifiées (livre, docId, ancien, nouveau)
DUP_FIXES = [
    ('hadith-tanawi-1', 'intro', 'L’analyse L’analyse de la présentation', 'L’analyse de la présentation'),
    ('hadith-1ep', '12840', 's’en saisit saisit une part ample', 's’en saisit une part ample'),
    ('hadith-1ep', '12856', 's’en saisit saisit une part ample', 's’en saisit une part ample'),
    ('mantiq-tanawi-1', '16180', 'en une seule seule étape', 'en une seule étape'),
    ('hadith-3es', 'pdf-mut23h2x-401', 'Statut de la livraison livraison FR-seule', 'Statut de la livraison FR-seule'),
    ('hadith-3es', 'pdf-mut23h2x-402', 'Statut de la livraison livraison FR-seule', 'Statut de la livraison FR-seule'),
    ('fikr-islami-tanawi-3', 'pdf-mut23h2p-63', 'de l’Orient Orient (machriq)', 'de l’Orient (machriq)'),
    ('fikr-islami-tanawi-3', 'pdf-mut23h2p-63', 'du Maghreb Maghreb :', 'du Maghreb :'),
]

ELISION = re.compile(
    r'(?<![\w\u00c0-\u024f])'
    r'(puisqu|qu|lorsqu|jusqu|quoiqu|parce qu|afin qu|avant qu|après qu|bien qu'
    r'|s|n|d|l|j|m|t|c)[ \u00a0]’(?=(?:il|ils|elle|elles|on|un|une|y|en|hu|à|au|aucun))')
ELISION_HTML = re.compile(
    r'(?<![\w\u00c0-\u024f])'
    r'((?:puisqu|qu|lorsqu|jusqu|quoiqu|parce qu|afin qu|avant qu|après qu|bien qu'
    r'|s|n|d|l|j|m|t|c))[ \u00a0]’(?=((?:il|ils|elle|elles|on|un|une|y|en|hu|à|au|aucun)))')


def split_segments(html):
    """('span'|'tag'|'text', contenu) — indices absolus, spans couvrants."""
    events = [(m.start(), m.end(), 'tag') for m in TAG.finditer(html)]
    events += [(m.start(), m.end(), 'span') for m in RTL_SPAN.finditer(html)]
    events.sort(key=lambda e: (e[0], -(e[1] - e[0])))
    segs, pos = [], 0
    for s, e, kind in events:
        if s < pos:
            continue
        if s > pos:
            segs.append(('text', html[pos:s]))
        segs.append((kind, html[s:e]))
        pos = e
    if pos < len(html):
        segs.append(('text', html[pos:]))
    return segs


def wrap_arabic(html, stats, bid):
    """Enveloppe les suites arabes des nœuds texte hors spans RTL."""
    segs = split_segments(html)
    out, changed = [], 0
    for kind, txt in segs:
        if kind == 'text':
            new, k = AR_RUN.subn(lambda m: f'<span dir="rtl" lang="ar">{m.group(0)}</span>', txt)
            if k:
                changed += k
            out.append(new)
        else:
            out.append(txt)
    stats[bid]['ar_spans'] = stats[bid].get('ar_spans', 0) + changed
    return ''.join(out), changed


def repair_tags(html, stats, bid):
    """Répare l'appariement par pile : fermants manquants insérés juste avant
    le fermant englobant (ou en fin), fermants orphelins retirés."""
    out = []
    pos = 0
    stack = []
    inserted = removed = 0
    for m in OPEN_RE.finditer(html):
        out.append(html[pos:m.start()])
        closing, tag, attrs = m.group(1), m.group(2), m.group(3)
        if tag not in TAGS or (tag in ('i', 'b') and False):
            out.append(m.group(0))
            pos = m.end()
            continue
        if not closing:
            # balise ouvrante (les void ne sont pas dans TAGS)
            stack.append((tag, m.start()))
            out.append(m.group(0))
        else:
            # fermant : si le sommet ne correspond pas, fermer ce qui est au-dessus
            names = [t for t, _ in stack]
            if tag not in names:
                removed += 1                      # fermant orphelin → retiré
            else:
                while stack and stack[-1][0] != tag:
                    t, st = stack.pop()
                    out.append(f'</{t}>')
                    inserted += 1
                stack.pop()
                out.append(m.group(0))
        pos = m.end()
    out.append(html[pos:])
    while stack:
        t, _ = stack.pop()
        out.append(f'</{t}>')
        inserted += 1
    stats[bid]['tags_inserted'] = stats[bid].get('tags_inserted', 0) + inserted
    stats[bid]['tags_removed'] = stats[bid].get('tags_removed', 0) + removed
    return ''.join(out), inserted, removed


def process(mode):
    stats = {}
    changed_docs = 0
    data = []
    for fn in sorted(os.listdir(BOOKS)):
        if not fn.endswith('.json'):
            continue
        path = os.path.join(BOOKS, fn)
        d = json.load(open(path, encoding='utf-8'))
        data.append((path, d))
        bid = d['id']
        targets = []
        intro = d.get('intro') or {}
        if isinstance(intro, dict) and (intro.get('htmlFr') or '').strip():
            targets.append((f'{bid}/intro({intro.get("docId")})', intro, 'htmlFr'))
        for l in d.get('lessons', []):
            if (l.get('htmlFr') or '').strip():
                targets.append((f'{bid}/{l["docId"]}', l, 'htmlFr'))
        stats.setdefault(bid, {})
        for did, obj, fld in targets:
            html = obj[fld]
            orig = html
            stats.setdefault(bid, {})
            # 1. arabe hors spans
            html, k = wrap_arabic(html, stats, bid)
            # 2. balises
            if mode == 'run':
                html, ins, rem = repair_tags(html, stats, bid)
            # 3. h1 manquant
            if not did.split('/')[-1].startswith('intro') and '<h1' not in html:
                tfr = (obj.get('titleFr') or '').strip()
                if tfr:
                    html = f'<h1>{tfr}</h1>\n' + html
                    stats[bid]['h1_added'] = stats[bid].get('h1_added', 0) + 1
            # 4. span dir="rtl" sans lang="ar"
            html, k2 = re.subn(r'<span dir="rtl">(.*?)</span>',
                               r'<span dir="rtl" lang="ar">\1</span>', html, flags=re.S)
            if k2:
                stats[bid]['lang_added'] = stats[bid].get('lang_added', 0) + k2
            # 5. élisions françaises mal espacées
            html, k3 = ELISION_HTML.subn(r'\1’\2', html)
            if k3:
                stats[bid]['elision'] = stats[bid].get('elision', 0) + k3
            # 6. typos à mots doublés (remplacements exacts)
            for b, didf, old, new in DUP_FIXES:
                if b == bid and didf in did and old in html:
                    html = html.replace(old, new)
                    stats[bid]['dup_fixed'] = stats[bid].get('dup_fixed', 0) + 1
            if html != orig:
                obj[fld] = html
                changed_docs += 1
    total = {}
    for bid, s in stats.items():
        for k, v in s.items():
            total[k] = total.get(k, 0) + v
    print('=== COMPTES PHASE B ===')
    for k in sorted(total):
        print(f'{k:14s} : {total[k]}')
    if mode == 'run':
        for path, d in data:
            tmp = path + '.tmp'
            with open(tmp, 'w', encoding='utf-8') as fh:
                json.dump(d, fh, ensure_ascii=False, indent=2)
                fh.write('\n')
            os.replace(tmp, path)
        print(f'\n{changed_docs} docs modifiés ; JSON réécrits.')
    else:
        print(f'\n(plan) docs modifiés : {changed_docs}')


if __name__ == '__main__':
    mode = 'run' if '--run' in sys.argv else 'plan'
    print(f'=== R814 phase B — mode {mode} ===')
    process(mode)
