#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R824-g — sonder le texte BRUT (repr) autour de chaque ancre imprécise."""
import json, io, re, sys

PROBES = [
    ('hadith-tanawi-1', '12990', 'l’héritage.Numéro Al-Muwatta'),
    ('hadith-tanawi-1', '12990', 'Tout ce qui stipulait'),
    ('hadith-tanawi-1', '12990', 'Numéro Al-Muwatta : 1647'),
    ('hadith-tanawi-1', '12990', 'alors la dot est obligatoire. Et'),
    ('hadith-tanawi-1', '13135', 'existera pas.'),
    ('hadith-tanawi-1', '13135', 'le meurtre caché'),
    ('hadith-tanawi-1', '13625', 'ne peuvent coexister'),
    ('qiraat-tanawi-1', '19159', 'préserve-moi de l’ostentation'),
    ('qiraat-tanawi-1', '19282', 'le plus juste ;'),
    ('qiraat-tanawi-1', '19318', 'ḍafā'),
    ('tafsir-2es', 'pdf-mut23h33-575', 'Et Sa parole :'),
    ('tafsir-tanawi-1', '13596', 'le verset d’Allah, le Très-Haut : »'),
    ('taqtit-tanawi-1', '19341', 'miqra'),
    ('taqtit-tanawi-1', '19341', 'ce qui suit :'),
]
for book, did, needle in PROBES:
    d = json.load(io.open(f'content/books/{book}.json', encoding='utf-8'))
    l = next(x for x in d['lessons'] if str(x.get('docId')) == did)
    fr = l['htmlFr']
    for m in re.finditer(re.escape(needle), fr):
        p = m.start()
        print(f"--- {book}/{did} @{p}")
        print(repr(fr[max(0,p-70):p+80]))
    if not re.search(re.escape(needle), fr):
        print(f"--- {book}/{did}: INTROUVABLE: {needle!r}")
