#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Croisement canon mushaf.ma (quran-warsh.json) × texte KFGQPC Warš (musammi).
Compare le rasm à la lettre après démaquillage du balisage de police des deux côtés."""
import json, re, unicodedata
from collections import Counter
from pathlib import Path

MINHAJ = Path('/home/z/my-project/minhaj')
CANON = MINHAJ / 'interne/quran-warsh.json'
KFG = Path('/home/z/my-project/sources-warsh/musammi/client/public/riwayat/warsh/quran.json')

# marque à retirer : tashkīl + balisage de police des mushafs numériques (KFGQPC/mushaf-mauri)
MARKS = re.compile('[\u0640\u064B-\u065F\u0670\u06D6-\u06DE\u06DF-\u06E8\u06EA-\u06ED\u0660-\u0669﴿﴾﮲-﮳]')

def norm(txt):
    txt = txt.replace('ﷲ', 'الله')
    txt = txt.replace('\u06D5\u0654', 'ء')   # ۀ → ء (يهيّۓ)
    txt = MARKS.sub('', txt)
    txt = txt.replace('\u06D5', 'ي')          # ە (yāʾ d'imāla KFGQPC) → ي
    txt = txt.replace('\u0622', 'ا')          # آ → ا (le madda est déjà retiré)
    txt = txt.replace('\u0671', 'ا')          # ٱ → ا
    return ' '.join(re.findall(r'[\u0621-\u063A\u0641-\u064A]+', txt))

def norm2(txt):
    """Pass 2 : unifie les conventions d'encodage (pas le rasm).
    ى→ي (yāʾ finale : علي/على, هدي/هدى, موسى...) ; لله→الله (le canon écrit لله)."""
    t = norm(txt)
    t = ' '.join('الله' if w == 'لله' else w for w in t.split())
    t = t.replace('ى', 'ي')
    # basmala en tête de sourate : KFGQPC ne le stocke qu'en 1:1 et 27:30
    # (le canon écrit les deux formes : بسم الله الرحمن الرحيم et بسم الله الرحمن)
    for b in ('بسم الله الرحمن الرحيم ', 'بسم الله الرحمن '):
        if t.startswith(b):
            t = t[len(b):]
    return t

# basmalas en tête : sourates 2+ (canon les a, KFGQPC non) ; 27:30 dans le corps (les deux)
BASMALA = 'بسم الله الرحمن الرحيم'

canon = json.load(CANON.open(encoding='utf-8'))
kfg = json.load(KFG.open(encoding='utf-8'))
kfg_idx = {(e['s'], e['a']): e['t'] for e in kfg}

print('KFGQPC :', len(kfg), 'versets')
n_canon = sum(len(v['ayat']) for v in canon.values())
print('canon  :', n_canon, 'versets')

# 1) décompte par sourate
diff_counts = []
for s, v in canon.items():
    n1 = len(v['ayat'])
    n2 = sum(1 for (s2, _a) in kfg_idx if int(s2) == int(s))
    if n1 != n2:
        diff_counts.append((s, n1, n2))
print('sourates avec décompte différent :', diff_counts or 'aucune')

# 2) comparaison du rasm verset par verset — pass 1 (brut) puis pass 2 (conventions unifiées)
diffs = []
ident = 0
diffs2 = []
ident2 = 0
for s, v in canon.items():
    for num, t, _c in v['ayat']:
        nk = kfg_idx.get((int(s), int(num)))
        if nk is None:
            continue
        n1, n2 = norm(t), norm(nk)
        if n1 == n2:
            ident += 1
        else:
            diffs.append((s, num, n1, n2))
        m1, m2 = norm2(t), norm2(nk)
        if m1 == m2:
            ident2 += 1
        else:
            diffs2.append((s, num, m1, m2))
total = ident + len(diffs)
print(f'pass 1 (brut)      : {total} versets | identiques {ident} ({100*ident/total:.2f}%) | diffs {len(diffs)}')
print(f'pass 2 (unifié)    : {total} versets | identiques {ident2} ({100*ident2/total:.2f}%) | vrais diffs {len(diffs2)}')

# 3) mots en désaccord (fréquence) — pass 2
mot_diffs = Counter()
for s, num, n1, n2 in diffs2:
    w1, w2 = set(n1.split()), set(n2.split())
    for w in w1 ^ w2:
        mot_diffs[w] += 1
print('\n— mots en désaccord réel (pass 2) :')
for w, c in mot_diffs.most_common(20):
    print(f'   {w} ×{c}')

# 4) échantillon de vrais désaccords
print('\n— échantillon de désaccords réels :')
for s, num, n1, n2 in diffs2[:12]:
    print(f'  {s}:{num}')
    print(f'    canon: {n1[:90]}')
    print(f'    KFGQPC: {n2[:90]}')

# 5) vérification ciblée des citations corrigées (R830) dans le texte KFGQPC
cibles = [(33, 35, 'القانطين القانتات'), (18, 9, 'اصحب'), (18, 13, 'وزدنهم هدي'),
          (112, 4, 'كفؤا'), (18, 81, 'صالحا'), (42, 38, 'الصلوة شورى'), (17, 60, 'واذ'),
          (4, 172, 'الملائكه'), (18, 16, 'اعتزلتموهم'), (2, 195, 'فديه')]
print('\n— citations corrigées (R830) recoupées dans KFGQPC :')
for s, a, sons in cibles:
    t = norm(kfg_idx.get((s, a), ''))
    # sons = approximation sans hamza : comparaison souple
    probe = sons.split()[0]
    ok = probe in t
    print(f'   {s}:{a} → {"trouvé" if ok else "VÉRIFIER"} ({probe} in {t[:50]})')

# rapport
rapport = {
    'source_kfgqpc': 'musammi (kmbenjel) client/public/riwayat/warsh/quran.json — texte KFGQPC Warš ʿan Nāfiʿ ṭarīq al-Azraq',
    'source_canon': 'mushaf.ma (Zizwar/mushaf-mauri textWarsh.js)',
    'versets_kfgqpc': len(kfg), 'versets_canon': n_canon,
    'sourates_decompte_diff': diff_counts,
    'pass1_brut_identiques': ident, 'pass1_brut_diff': len(diffs),
    'pass2_unifie_identiques': ident2, 'pass2_vrais_diff': len(diffs2),
    'conventions_unifiees': ['ى→ي (glyphes finaux)', 'لله→الله', 'bas-mala en tête de sourate retiré du côté canon'],
    'mots_desaccord_reel': mot_diffs.most_common(60),
    'versets_en_desaccord_reel': [{'ref': f'{s}:{n}', 'canon': a, 'kfgqpc': b} for s, n, a, b in diffs2[:120]],
}
out = MINHAJ / 'interne/audit-croisement-kfgqpc.json'
json.dump(rapport, out.open('w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('\nrapport :', out)
