#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R884-G — passe de gloses : chaque mot translittéré diacritique reçoit l'arabe
# adjacent (AR) à sa 1ʳᵉ occurrence par champ, formes tirées du lexique du livre
# (pair_ok_v2) ou de la table manuelle validée. Réécrit les 6 fichiers ent-*.json.
import json, re, sys, warnings
from pathlib import Path
from collections import Counter, defaultdict
warnings.filterwarnings('ignore')
sys.path.insert(0, '/home/z/my-project/scripts')
from r874libv2 import pair_ok_v2

REPO = Path('/home/z/my-project/minhaj-repo')

# 1. lexique agrégé du livre (formes imprimées, déjà validées)
agg = json.loads(Path('/home/z/my-project/work/r884/lexique-aggregat.json').read_text('utf-8'))
EXCL_ARTEFACTS = ('يَفْنَى الْمَاءُ', 'لِي تُحْصَى', 'لَا تَنَازَعُ', 'يا أمير المؤمنين',
                  'يَا', 'فِى', 'فِينَا')
EXCL_WORDS = {'Tinnīs', 'Idrīs', 'fuqarā', 'mʿa', 'ʿatīq', 'laṭāʾif', 'wa-qul',
              'Muʾassasat', 'al-Bannāʾ', 'al-Ǧuwaynī', 'ashʿarite', 'al-Ǧaʿdī',
              'fin', 'al-Hayʾa', 'fāʾ', 'fāʾa', 'Qār', 'Kaʿba', 'ʿAbla', 'l’an',
              'baʿ', 'Umm', 'ʿĀshūr', 'al-ma’āl', 'wa-faḍlihi', 'al-dīn',
              'al-karīm', 'al-Qurʾān', 'al-Maʿānī', 'al-amānī', 'al-nuzūl',
              'al-muwaṭṭaʾ', 'al-Muwaṭṭaʾ', 'Miʾa', 'miʾa', 'Lūsha'}
LOOK = defaultdict(Counter)
for w, ar in agg.items():
    if w in EXCL_WORDS:
        continue
    if any(a in ar for a in EXCL_ARTEFACTS):
        continue
    if ' ' in ar:
        continue
    if not pair_ok_v2(w, ar):
        continue
    LOOK[w][ar] += 1


def best_ar(word):
    cnt = LOOK.get(word)
    if not cnt:
        lw = word.lower()
        for k in LOOK:
            if k.lower() == lw:
                cnt = LOOK[k]
                break
    if not cnt:
        return None
    singles = [ar for ar in cnt if ' ' not in ar]
    return singles[0] if singles else cnt.most_common(1)[0][0]


# 2. table manuelle (paires validées pair_ok_v2 ci-dessus)
MANUAL = {
    'al-Zahrāwī': 'الزهراوي',
    'marḥaman': 'مَرْحَمَن', 'murḥaman': 'مُرْحَمَن',
    'Mujāḥid': 'مجاهد', 'Tamlīkhā': 'تَمْلِيخَا',
    'isrāʾīliyyāt': 'الإسرائيليات', 'istithnāʾ': 'الاستثناء',
    'sinīna': 'سنين', 'Lūsha': 'لوشة', 'Dāqyūs': 'داقيوس',
    'ʿUyayna': 'عين', 'bi-l-ghadāti': 'بِالْغَدَاةِ',
    'Qurʾān': 'القرآن', 'Maṣrif': 'مَصْرِفِ',
    'maqṣid': 'مقصد', 'Maqṣid': 'مقصد',
    'balāġī': 'البلاغي', 'kunyā': 'كنية',
    'Qarawiyyīn': 'القرويين', 'taḥrīr': 'تحرير',
    'sajʿ': 'سَجْع', 'Tinnīs': 'تِنِيس',
    'ʿaḍudan': 'عَضُدًا', 'al-Khalīl': 'خَلِيل',
    'ʿĀshūr': 'عاشور', 'al-Nābigha': 'النابغة',
}

RE_TOK = re.compile(r'(?<![\w\u0600-\u06FF])([A-Za-z\u00C0-\u024F\u1E00-\u1EFF\u02BC\u02BE\u02BF\u2019-]{3,45})')
RE_AR = re.compile(r'[\u0600-\u06FF]')
TR = re.compile(r'[āīūṭḍṣšḥẓʾʿṯḏḫǧĀĪŪṬḌṢḤẒ]')
PREFIXES = ('d’', 'l’', 'dʿ', 'lʿ', 'qu’')
SKIP = ('et', 'est', 'des', 'le', 'la', 'les', 'une', 'son', 'sur', 'sous')


def gloss_word(word):
    w = word
    for p in PREFIXES:
        if w.startswith(p) and len(w) > len(p) + 2:
            w = w[len(p):]
            break
    ar = best_ar(w) or MANUAL.get(w)
    if ar is None and w in MANUAL:
        ar = MANUAL[w]
    if ar and not pair_ok_v2(w, ar):
        return None
    return ar


def fix_text(txt):
    out = []
    pos = 0
    changed = 0
    while True:
        m = RE_TOK.search(txt, pos)
        if not m:
            out.append(txt[pos:])
            break
        w = m.group(1)
        before = txt[max(0, m.start() - 25):m.start()]
        after = txt[m.end():m.end() + 25]
        out.append(txt[pos:m.end()])
        pos = m.end()
        if not TR.search(w) or w.lower() in SKIP:
            continue
        if RE_AR.search(before) or RE_AR.search(after):
            continue
        ar = gloss_word(w)
        if ar:
            out.append(f' ({ar})')
            changed += 1
    return ''.join(out), changed


NB = 0
for part in 'abcdef':
    p = Path(REPO / 'scripts' / f'r884-ent-{part}.json')
    d = json.loads(p.read_text('utf-8'))
    tot = 0
    fail = []
    for doc, e in d.items():
        e['resume'], c = fix_text(e.get('resume') or '')
        tot += c
        for n in e.get('notes') or []:
            n['note'], c = fix_text(str(n.get('note') or ''))
            tot += c
        for i, s in enumerate(e.get('points') or []):
            e['points'][i], c = fix_text(str(s))
            tot += c
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    print(f'ent-{part}: {tot} gloses posées')
    NB += tot
print('total :', NB, 'gloses')
