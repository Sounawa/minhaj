#!/usr/bin/env python3
# R875-C phase 2 — métadonnées des commentaires :
#   V  vocabulaire : « ar » latin (translit mal rangée) → translit
#      et arabe retrouvé dans la leçon quand il y est (table de vocab ou glose)
#   A  avertissement standard manquant → ligne commune du corpus
# Résidus consignés dans work/r875/residu-meta.json
import json, re, unicodedata, html as htmllib
from pathlib import Path
from collections import Counter

REPO = Path("/home/z/my-project/minhaj-repo")
CDIR = REPO / "content" / "commentaires"
BDIR = REPO / "content" / "books"
OUT = REPO / "work" / "r875"
AR_RE = re.compile(r'[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF\uFDFD]')
WARN = ("Ce commentaire est un guide de lecture du manuel\u00a0; en cas de "
        "divergence d\u2019expression, le manuel et sa traduction savante font foi.")

def plain_lesson(h):
    t = htmllib.unescape(h)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = t.replace('\ufdfa', ' ').replace('\u00a0', ' ')
    return re.sub(r'\s+', ' ', t).strip()

def strip_diac_ar(s):
    """arabe nu (sans harakat) pour la comparaison d'ancrage."""
    t = unicodedata.normalize('NFD', s)
    return ''.join(c for c in t if not unicodedata.category(c).startswith('M') or AR_RE.search(c))

# vocabulaire de la leçon : lignes « mot (ARABE) : définition » des listes
def lesson_vocab_ar(html_plain):
    """(translit/fr-tête) → arabe vocalisé, depuis les items « X (العربي) : »."""
    out = {}
    for m in re.finditer(r'([A-Za-zÀ-ÿ\u02be\u02bf’ʾʿ-]{2,})\s*(?:\(([^)]{1,60})\))?\s*:', html_plain):
        pass
    return out

stats = Counter()
resid = []
for p in sorted(CDIR.glob('*.json')):
    slug = p.stem
    d = json.loads(p.read_text('utf-8'))
    com = d.get('commentaires', {})
    b = json.loads((BDIR / f'{slug}.json').read_text('utf-8'))
    les = {l['docId']: l for l in b.get('lessons', [])}
    intro = b.get('intro') or {}
    if intro.get('docId'):
        les[intro['docId']] = intro
    touched = False
    for k, e in com.items():
        hp = plain_lesson((les.get(k) or {}).get('htmlFr') or '')
        hp_ar = plain_lesson((les.get(k) or {}).get('html') or '')
        # ---- V : ar latin sans translit
        for i, v in enumerate(e.get('vocabulaire') or []):
            if not isinstance(v, dict):
                continue
            ar_s = str(v.get('ar') or '').strip()
            tr_s = str(v.get('translit') or '').strip()
            fr_s = str(v.get('fr') or '').strip()
            if ar_s and not tr_s and not AR_RE.search(ar_s):
                # le terme latin part en translit ; l'arabe, s'il est dans la
                # leçon (forme vocalisée), vient compléter la colonne ar
                cand = None
                for m in re.finditer(re.escape(ar_s.split()[0][:6]), hp):
                    seg = hp[max(0, m.start() - 40):m.start() + 90]
                    mm = re.search(r'\(([^\n()]*[\u0600-\u06FF][^()\n]*)\)', seg)
                    if mm and len(mm.group(1).strip()) <= 40:
                        cand = mm.group(1).strip()
                        break
                v['translit'] = ar_s
                if cand:
                    v['ar'] = cand
                    stats['ar_retrouve'] += 1
                else:
                    v['ar'] = ''
                    stats['ar_absent'] += 1
                    resid.append([slug, k, i, ar_s, fr_s[:60]])
                touched = True
            elif not ar_s and not tr_s:
                # glose-phrase sans terme : chercher l'arabe de la citation
                head = fr_s.split(':')[0].strip('«\u202f »')
                head_n = re.sub(r'\s+', ' ', head).strip()
                if head_n and len(head_n) >= 8:
                    probe = head_n[:24].lower()
                    idx = hp.lower().find(probe)
                    if idx >= 0:
                        seg = hp[max(0, idx - 60):idx]
                        mm = re.findall(r'\(([^\n()]*[\u0600-\u06FF][^()\n]*)\)', seg)
                        if mm and len(mm[-1].strip()) <= 50:
                            v['ar'] = mm[-1].strip()
                            stats['phrase_ar'] += 1
                            touched = True
                            continue
                resid.append([slug, k, i, 'SANS-AR', fr_s[:70]])
                stats['phrase_resid'] += 1
        # ---- A : avertissement standard
        if not (e.get('avertissement') or '').strip():
            e['avertissement'] = WARN
            stats['avert_ajoute'] += 1
            touched = True
    if touched:
        (CDIR / f'{slug}.json').write_text(
            json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        stats['files'] += 1

print('stats:', dict(stats))
print('résidus:', len(resid))
for r in resid[:40]:
    print('   ', r)
(OUT / 'residu-meta.json').write_text(json.dumps(resid, ensure_ascii=False, indent=2), encoding='utf-8')
