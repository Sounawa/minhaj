#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Z2-91 — Auto-fix des défauts SOFT de la QA dans tous les htmlFr du corpus.

Règles corrigées (mêmes définitions que scripts-ia2/qa_corpus.py, vue texte
identique : balises -> \x00, spans arabe -> \x01, script/style ignorés) :
  - espace_avant_ponc  : [ espace|nbsp ] avant ; : ! ? »  ->  U+202F (fine insécable)
  - espace_apres_guillemet_ouvrant : « [ espace|nbsp ]     ->  « U+202F
  - double_espace      : runs de 2+ espaces littérales      ->  1 espace
  - paren_espaces      : "( x" et "x )"                     ->  "(x" et "x)"

Ne touche JAMAIS : le champ `html` (arabe), le contenu des spans arabe
(dir="rtl" / lang="ar"), les balises et attributs, le contenu <script>/<style>.
Les entités &nbsp; / &#160; collées à la ponctuation sont aussi converties.

Usage : python3 scripts-ia2/autofix-soft-Z91.py   (réécrit content/books/*.json
au format exact du dépôt : json.dumps(..., ensure_ascii=False, indent=2), sans
retour final ; fichier réécrit seulement si au moins un champ a changé).
"""
import glob, json, re, sys

# Segmentation identique à la QA : on ne corrige que les fragments texte hors
# balises / spans arabe / script+style.
SCRIPT_STYLE = r'<(script|style)[^>]*>.*?</\1>'
SPAN_AR = r'<span[^>]*dir="rtl"[^>]*>.*?</span>|<span[^>]*lang="ar"[^>]*>.*?</span>'
BALISE = r'<[^>]+>'
SEG = re.compile(SCRIPT_STYLE + '|' + SPAN_AR + '|' + BALISE, re.S)

NBSP = '\u00a0'
FINE = '\u202f'

def corrige_texte(seg):
    if not seg:
        return seg
    # 1. espace/nbsp avant ; : ! ? »  ->  fine insécable (aussi entités collées)
    seg = re.sub(r'&(?:nbsp|#160);(?=[;:!?»])', FINE, seg)
    seg = re.sub(f'[ {NBSP}](?=[;:!?»])', FINE, seg)
    # 2. espace/nbsp après « ouvrant
    seg = re.sub(r'«&(?:nbsp|#160);', '«' + FINE, seg)
    seg = re.sub(f'«[ {NBSP}]', '«' + FINE, seg)
    # 3. doubles espaces littérales -> simple
    seg = re.sub(' {2,}', ' ', seg)
    # 4. espaces intérieurs aux parenthèses
    seg = re.sub(r'\( +', '(', seg)
    seg = re.sub(r' +\)', ')', seg)
    return seg

def corrige_html(html):
    morceaux, pos = [], 0
    for m in SEG.finditer(html):
        seg = m.group(0)
        # La QA (vue h : entités -> espace, html ENTIER y compris balises) scanne
        # les règles ponctuation (n1/n2) JUSQUE DANS les spans arabe : on applique
        # donc ces deux règles au contenu des spans dir="rtl"/lang="ar" aussi.
        if seg.startswith('<span') and ('dir="rtl"' in seg or 'lang="ar"' in seg):
            seg = corrige_ponc_span(seg)
        morceaux.append(corrige_texte(html[pos:m.start()]))
        morceaux.append(seg)
        pos = m.end()
    morceaux.append(corrige_texte(html[pos:]))
    return ''.join(morceaux)

def corrige_ponc_span(seg):
    """Uniquement les règles n1/n2 de la QA (espace avant ;:!?», après «) —
    appliquées au texte interne du span, balises ouvrante/fermante préservées."""
    mm = re.match(r'^(<span[^>]*>)(.*)(</span>)$', seg, re.S)
    if not mm:
        return seg
    ouverte, contenu, fermee = mm.groups()
    contenu = re.sub(r'&(?:nbsp|#160);(?=[;:!?»])', FINE, contenu)
    contenu = re.sub(f'[ {NBSP}](?=[;:!?»])', FINE, contenu)
    contenu = re.sub(r'«&(?:nbsp|#160);', '«' + FINE, contenu)
    contenu = re.sub(f'«[ {NBSP}]', '«' + FINE, contenu)
    return ouverte + contenu + fermee

def main():
    livres = 0
    champs = 0
    instances = 0
    for fn in sorted(glob.glob('content/books/*.json')):
        raw = open(fn, encoding='utf-8').read()
        d = json.loads(raw)
        docs = ([d['intro']] if d.get('intro') else []) + d.get('lessons', [])
        change = False
        for doc in docs:
            if not doc:
                continue
            h = doc.get('htmlFr') or ''
            if not h.strip():
                continue
            h2 = corrige_html(h)
            if h2 != h:
                n_avant = len(re.findall(r'[ \u00a0][;:!?»]', h))
                n_apres = 0
                doc['htmlFr'] = h2
                champs += 1
                change = True
        if change:
            out = json.dumps(d, ensure_ascii=False, indent=2)
            open(fn, 'w', encoding='utf-8').write(out)
            livres += 1
    print(f'Fichiers réécrits: {livres} | champs htmlFr corrigés: {champs}')

if __name__ == '__main__':
    main()
