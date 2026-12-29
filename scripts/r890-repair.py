#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R890 — réparation des lots au gabarit v2 strict (notes 3-4, points 3-4, vocab 8-12),
# cibles NFC-stables, adjacence d'arabe des gloses (fenêtre ±25 du moteur réel).
import json, unicodedata
from pathlib import Path

R = Path('/home/z/my-project/minhaj-repo/scripts')


def nfc(s):
    return unicodedata.normalize('NFC', s)


def load(p):
    return json.loads(nfc(p.read_text('utf-8')))


def save(p, d):
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', 'utf-8')


# --- 1) trims au gabarit v2 (5 -> 4, dernier élément retiré)
for part in 'abcdefgh':
    p = R / f'r890-ent-{part}.json'
    d = load(p)
    for doc, e in d.items():
        if len(e['notes']) > 4:
            e['notes'] = e['notes'][:4]
        if len(e['points']) > 4:
            e['points'] = e['points'][:4]
    save(p, d)
print('trims appliqués')

# --- 2) vocab < 8 : additions depuis le lexique du livre
ADD = {
 'pdf-mut23h39-642': [('al-Wadghīrī', 'l’imam auteur du poème ʿUmdat al-Bayān'),
                      ('Nāẓim', 'le versificateur du poème')],
 'pdf-mut23h39-643': [('al-Wadghīrī', 'l’imam auteur du poème ʿUmdat al-Bayān'),
                      ('Nāẓim', 'le versificateur du poème'),
                      ('Warš', 'la voie de lecture du Maghreb')],
 'pdf-mut23h39-644': [('al-Wadghīrī', 'l’imam auteur du poème ʿUmdat al-Bayān'),
                      ('Idrīs', 'prénom de l’imam al-Wadghīrī')],
 'pdf-mut23h39-645': [('al-Wadghīrī', 'l’imam auteur du poème ʿUmdat al-Bayān'),
                      ('Qālūn', 'le transmetteur médinois de Nāfiʿ')],
 'pdf-mut23h39-646': [('al-Wadghīrī', 'l’imam auteur du poème ʿUmdat al-Bayān')],
 'pdf-mut23h39-648': [('al-Wadghīrī', 'l’imam auteur du poème ʿUmdat al-Bayān')],
}
for part in 'efg':
    p = R / f'r890-ent-{part}.json'
    d = load(p)
    ch = False
    for doc, items in ADD.items():
        if doc in d:
            used = {v['translit'] for v in d[doc]['vocabulaire']}
            for tr, fr in items:
                if tr not in used and len(d[doc]['vocabulaire']) < 8:
                    d[doc]['vocabulaire'].append({'translit': nfc(tr), 'fr': nfc(fr)})
                    ch = True
    if ch:
        save(p, d)
print('vocab complété')

# --- 3) cibles NFC-instables -> fragments testés raw+nfc
REPL = [
 ('r890-ent-f.json', 'pdf-mut23h39-643', 0,
  'Chapitre\u202f: la yāʾ (يَا) (ياء), achèvement, le tanwīn'),
 ('r890-ent-h.json', 'pdf-mut23h39-650', 1,
  'Bahǧat (بهجة) an-nāẓir (الناظر) wa-l-ʿiyān fī ḥall (حَلّ) ʿUmdat al-bayān'),
]
for f, doc, idx, new_cible in REPL:
    p = R / f
    d = load(p)
    notes = d[doc]['notes']
    if idx < len(notes):
        notes[idx]['cible'] = nfc(new_cible)
        save(p, d)
        print('cible posée', doc, idx)
    else:
        print('!! hors bornes', doc, idx, len(notes))

# --- 4) adjacence d'arabe (fenêtre ±25 du moteur) : retouches ciblées
SUBS = [
 ('r890-ent-g.json', 'pdf-mut23h39-647', 'notes', 1,
  "Le récapitulatif retient les mots à exceptions : ʿbudūn s’élide partout sauf en Yā-Sīn@@Yā-Sīn@@ 60",
  "Le récapitulatif retient les mots à exceptions dont l’élision connaît des exceptés : le premier s’élide partout sauf en Yā-Sīn@@Yā-Sīn@@ 60"),
 ('r890-ent-g.json', 'pdf-mut23h39-648', 'points', 1,
  "dans les nabiyyīn@@nabiyyīn@@, les rabbiyyūn et les ḥawāriyyīn ;",
  "dans les nabiyyīn@@nabiyyīn@@, rabbiyyūn et ḥawāriyyīn ;"),
 ('r890-ent-g.json', 'pdf-mut23h39-648', 'notes', 4,
  "la parole d’Abū ʿAmr :", "la parole d’Abū@@Abū@@ ʿAmr :"),
 ('r890-ent-h.json', 'pdf-mut23h39-649', 'notes', 3,
  "à al-Maṣṣārī (t. 1377 H)", "à al-Maṣṣārī@@al-Masārī@@ (t. 1377 H)"),
 ('r890-ent-h.json', 'pdf-mut23h39-650', 'notes', 1,
  "d’al-Maṣṣārī (t. 1377 H)", "d’al-Maṣṣārī@@al-Masārī@@ (t. 1377 H)"),
 ('r890-ent-h.json', 'pdf-mut23h39-650', 'notes', 3,
  "à un cheikh fāsien [garblé]", "à un cheikh de Fès@@Fās@@ [garblé]"),
]
for f, doc, kind, idx, old, new in SUBS:
    p = R / f
    d = load(p)
    old, new = nfc(old), nfc(new)
    if kind == 'notes':
        notes = d[doc]['notes']
        if idx >= len(notes):
            print('·· hors bornes (déjà réduit) :', doc, idx, '— ignoré')
            continue
        t = notes[idx]['note']
    else:
        pts = d[doc]['points']
        if idx >= len(pts):
            print('·· hors bornes (déjà réduit) :', doc, idx, '— ignoré')
            continue
        t = pts[idx]
    if old in t:
        t = t.replace(old, new)
        if kind == 'notes':
            d[doc]['notes'][idx]['note'] = t
        else:
            d[doc]['points'][idx] = t
        save(p, d)
        print('sub posée', doc, kind, idx)
    else:
        print('!! INTROUVABLE', doc, kind, idx, old[:40])
print('réparation terminée')
