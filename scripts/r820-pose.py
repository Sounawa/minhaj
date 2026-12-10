#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R820 — pose des leçons 16-19 d'usul-fiqh-tanawi-1 (htmlFr depuis tr-tmp/,
QA qa-lesson préalable PASS ×4) + inscription au registre hand (fait foi)."""
import importlib.util, sys

REPO = '/home/z/my-project/minhaj'
spec = importlib.util.spec_from_file_location('hs', f'{REPO}/scripts-translate/hand-set.py')
hs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hs)
hs.HOME = REPO
hs.REGISTRY = f'{REPO}/scripts-translate/savant-registry.json'
hs.LOCK = hs.REGISTRY + '.lock'

DOCS = ['pdf-mut23h3d-16', 'pdf-mut23h3d-17', 'pdf-mut23h3d-18', 'pdf-mut23h3d-19']
BOOK = 'usul-fiqh-tanawi-1'

for did in DOCS:
    src = f'{REPO}/tr-tmp/{did}.html'
    sys.argv = ['hand-set.py', BOOK, did, src]
    hs.main()
print('✓ leçons 16-19 posées et inscrites (usul-fiqh-tanawi-1)')
