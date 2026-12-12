#!/usr/bin/env python3
"""R836c — JSON-LD : uniformisation de la transcription dans les métadonnées
schema.org (Book name, Article headline, descriptions) via _ld()."""
import sys

CHEMIN = '/home/z/my-project/minhaj/scripts/build-site.py'
s = open(CHEMIN, encoding='utf-8').read()
OLD = '''def _ld(objets):
    """Bloc <script type="application/ld+json"> (liste de dicts) ou ''."""
    if not objets:
        return ''
    texte = json.dumps(objets, ensure_ascii=False, separators=(',', ': '),
                       ).replace('<', '\\\\u003c')
    return '<script type="application/ld+json">' + texte + '</script>'
'''
NEW = '''def _ld(objets):
    """Bloc <script type="application/ld+json"> (liste de dicts) ou ''.
    Les chaînes passent par uniformiser_lettres : la transcription des
    métadonnées suit le tableau du site comme le reste du rendu."""
    if not objets:
        return ''
    def uni(o):
        if isinstance(o, str):
            return uniformiser_lettres(o)
        if isinstance(o, list):
            return [uni(x) for x in o]
        if isinstance(o, dict):
            return {k: uni(v) for k, v in o.items()}
        return o
    texte = json.dumps(uni(objets), ensure_ascii=False, separators=(',', ': '),
                       ).replace('<', '\\\\u003c')
    return '<script type="application/ld+json">' + texte + '</script>'
'''
n = s.count(OLD)
if n != 1:
    print(f'ÉCHEC : {n} occurrence(s) du bloc _ld')
    sys.exit(1)
open(CHEMIN, 'w', encoding='utf-8').write(s.replace(OLD, NEW))
print('R836c : _ld uniformisé.')
