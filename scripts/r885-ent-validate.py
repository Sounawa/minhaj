#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R885 — validateur d'un fichier d'entrées (ent-*.json) pour la vague fiqh-3es.
# Normalise NFC + madda décomposée en place, puis vérifie : schéma, cibles
# (sous-chaînes exactes du plain de la leçon), gabarit v2, vocab pair_ok_v2,
# typographie, gloses (1ʳᵉ occurrence par champ).
import json, re, sys, unicodedata, warnings
from pathlib import Path
warnings.filterwarnings('ignore')
sys.path.insert(0, '/home/z/my-project/scripts')
from r874libv2 import pair_ok_v2

REPO = Path('/home/z/my-project/minhaj-repo')
WORK = Path('/home/z/my-project/work/r885')

AR = re.compile(r'[\u0600-\u06FF]')
AR_LETTER = re.compile(r'[\u0621-\u064A]')
TR = re.compile(r'[āīūṭḍṣšḥẓʾʿṯḏḫǧĀĪŪṬḌṢḤẒ]')


def nfc(o):
    s = unicodedata.normalize('NFC', json.dumps(o, ensure_ascii=False))
    s = s.replace(chr(0x622), chr(0x627) + chr(0x653))
    return json.loads(s)


def plain_of(doc):
    if doc == '13876':
        return (WORK / 'l00-plain.txt').read_text('utf-8')
    m = re.fullmatch(r'pdf-(\d+)', doc)
    if not m:
        return None
    return (WORK / f'l{int(m.group(1)):02d}-plain.txt').read_text('utf-8')


def fields(e):
    yield 'resume', e.get('resume') or ''
    for i, n in enumerate(e.get('notes') or []):
        yield f'notes[{i}]', str(n.get('note') or '')
    for i, s in enumerate(e.get('points') or []):
        yield f'points[{i}]', str(s)


def main(path):
    p = Path(path)
    d = nfc(json.loads(p.read_text('utf-8')))
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    errs, warns = [], []
    for doc, e in sorted(d.items()):
        pl = plain_of(doc)
        if pl is None:
            errs.append(f'{doc}: plain introuvable')
            continue
        for k in ('resume', 'notes', 'points', 'vocabulaire'):
            if k not in e:
                errs.append(f'{doc}: champ manquant {k}')
        r = e.get('resume') or ''
        wr = len(r.split())
        if not (25 <= wr <= 75):
            errs.append(f'{doc}: resume {wr} mots (25-75)')
        nn = len(e.get('notes') or [])
        if not (3 <= nn <= 5):
            errs.append(f'{doc}: {nn} notes (3-4)')
        np_ = len(e.get('points') or [])
        if not (3 <= np_ <= 6):
            errs.append(f'{doc}: {np_} points (3-4)')
        for i, n in enumerate(e.get('notes') or []):
            w = len(str(n.get('note') or '').split())
            if not (35 <= w <= 90):
                errs.append(f'{doc}: note[{i}] {w} mots (35-90)')
            c = str(n.get('cible') or '')
            if not c:
                errs.append(f'{doc}: note[{i}] cible vide')
            elif c not in pl:
                errs.append(f'{doc}: CIBLE ABSENTE du plain: {c[:70]}')
        for i, s in enumerate(e.get('points') or []):
            if len(str(s).split()) < 8:
                warns.append(f'{doc}: point[{i}] court ({len(str(s).split())} mots)')
        # vocab
        for i, v in enumerate(e.get('vocabulaire') or []):
            ar, tr, fr = v.get('ar') or '', v.get('translit') or '', v.get('fr') or ''
            if not (ar and tr and fr):
                errs.append(f'{doc}: vocab[{i}] incomplet')
                continue
            if not AR_LETTER.search(ar):
                errs.append(f'{doc}: vocab[{i}] ar non arabe: {tr}|{ar}')
            elif not pair_ok_v2(tr, ar):
                errs.append(f'{doc}: vocab[{i}] PAIRE KO: {tr}|{ar}')
            for f2 in ('ar', 'translit', 'fr'):
                s2 = str(v.get(f2) or '')
                if '—' in s2 or "'" in s2:
                    errs.append(f'{doc}: vocab[{i}] typo {f2}: {s2[:40]}')
        # typographie
        for fname, txt in fields(e):
            if '—' in txt:
                errs.append(f'{doc}: TIRET dans {fname}')
            if "'" in txt:
                errs.append(f'{doc}: apostrophe droite dans {fname}')
            if txt.count('«') != txt.count('»'):
                errs.append(f'{doc}: guillemets dans {fname}: {txt[:60]}')
            if re.search(r'[ \t]{2,}', txt):
                errs.append(f'{doc}: doubles espaces dans {fname}')
            if '<' in txt:
                errs.append(f'{doc}: html dans {fname}')
            prof = 0
            for ch in txt:
                if ch == '(':
                    prof += 1
                    if prof > 1:
                        errs.append(f'{doc}: parenthèses imbriquées dans {fname}')
                        break
                elif ch == ')':
                    prof = max(0, prof - 1)
        # gloses : 1ʳᵉ occurrence diacritique sans arabe ± 25 car
        for fname, txt in fields(e):
            seen = set()
            for m in re.finditer(r'(?<![\w\u0600-\u06FF])([A-Za-z\u00C0-\u024F\u1E00-\u1EFF\u02BC\u02BE\u02BF\u2019-]{3,45})', txt):
                w = m.group(1)
                if not TR.search(w) or w.lower() in seen:
                    continue
                seen.add(w.lower())
                after = txt[m.end():m.end() + 25]
                before = txt[max(0, m.start() - 25):m.start()]
                if not AR.search(after) and not AR.search(before):
                    warns.append(f'{doc}: glose manquante {fname}: {w}')
    print('ERREURS :', len(errs))
    for x in errs[:60]:
        print('  ERR', x)
    print('AVERT :', len(warns))
    for x in warns[:40]:
        print('  W', x)
    return 0 if not errs else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
