#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Minhāj — patcher Warš R830 : conversions revues une à une (liste explicite)."""
import json, re
from pathlib import Path

ROOT = Path('/home/z/my-project/minhaj')

PATCHES = [
    # (livre, docId, champ, cherche, remplace)
    ('rasm-wa-dabt-5ep', 'pdf-mut23h39-632', 'htmlFr',
     'وَالْقَانِتِينَ وَالْقَانِتَاتِ', 'وَالْقَٰنِتِينَ وَالْقَٰنِتَٰتِ'),
    ('tafsir-tanawi-3', 'pdf-mut23h2u-230', 'html',
     'حسبت أن أصحاب الكهف', 'حسبت أن أصحب الكهف'),
    ('tafsir-tanawi-3', 'pdf-mut23h2u-245', 'html',
     'ولم يكن له كفواً أحد', 'ولم يكن له كفؤاً أحد'),
    ('tafsir-tanawi-3', 'pdf-mut23h2u-252', 'html',
     'وَكَانَ أَبُوهُمَا صَالِحًا', 'وَكَانَ أَبُوهُمَا صَٰلِحًا'),
    ('fiqh-2es', 'pdf-12', 'html',
     'وأنتم حرموم ومن قتل', 'وأنتم حرم ومن قتل'),
    ('fiqh-2es', 'pdf-12', 'html',
     'أو به أذى من رأسه فَالْفِدْيَةُ', 'أو به أذي من رأسه فَفِدْيَةٌ'),
    ('tafsir-3es', 'pdf-mut23h36-602', 'html',
     'وَأَقَامُوا الصَّلَاةَ وَأَمْرُهُمْ شُورَى بَيْنَهُمْ', 'وَأَقَامُوا الصَّلَوٰةَ وَأَمْرُهُمْ شُورَيٰ بَيْنَهُمْ'),
    ('tafsir-tanawi-2', '13620', 'htmlFr',
     'وإذا قلنا لك إن ربك أحاط بالناس', 'وإذ قلنا لك إن ربك أحاط بالناس'),
    ('tafsir-tanawi-2', '13659', 'htmlFr',
     'ولا الملائكة المقربون', 'ولا الملئكة المقربون'),
    # R835 — livraisons IA-2/IA-3 (usul-qiyam) : conversions Warš
    ('usul-qiyam-4ep', 'pdf-mut23h2o-36', 'html',
     'يَا أَيُّهَا الَّذِينَ آمَنُوا اتَّقُوا اللَّهَ وَكُونُوا مَعَ الصَّادِقِينَ',
     'يَا أَيُّهَا الَّذِينَ ءَامَنُوا اتَّقُوا اللَّهَ وَكُونُوا مَعَ الصَّٰدِقِينَ'),
    ('usul-qiyam-5ep', 'pdf-mut23h2t-220', 'html',
     'فَاعْتَبِرُوا يَا أُولِي الْأَبْصَارِ',
     'فَاعْتَبِرُوا يَا أُولِي الْأَبْصَٰرِ'),
]

# bloc de versets rétabli au canon (leçon 229, sūrat al-Kahf 13-16)
BLOC_229_CANON = ('نحن نقص عليك نبأهم بالحق إنهم فتية امنوا بربهم وزدنهم هدي {o13} '
                  'وربطنا علي قلوبهم إذ قاموا فقالوا ربنا رب السموت والارض لن ندعوا من دونه آلهة '
                  'لقد قلنا إذا شططا {o14} هؤلاء قومنا اتخذوا من دونه آلهة لولا ياتون عليهم '
                  'بسلطن بين فمن اظلم ممن افتري علي الله كذبا {o15} وإذ اعتزلتموهم وما يعبدون '
                  'إلا الله فأوا إلي الكهف ينشر لكم ربكم من رحمته ويهيء لكم من امركم مرفقا {o16}')

ok = 0
for slug, did, champ, cherche, remplace in PATCHES:
    f = ROOT / f'content/books/{slug}.json'
    d = json.loads(f.read_text(encoding='utf-8'))
    n = 0
    for l in d['lessons']:
        if str(l.get('docId')) != did:
            continue
        t = l.get(champ) or ''
        if cherche in t:
            l[champ] = t.replace(cherche, remplace)
            n += 1
    if n:
        f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(f'OK  {slug}/{did}/{champ} : {cherche[:40]!r} → …')
        ok += 1
    else:
        print(f'!!  INTROUVABLE  {slug}/{did}/{champ} : {cherche[:40]!r}')

# ---- bloc 229 : reconstruction du bloc de versets 13-16
f = ROOT / 'content/books/tafsir-tanawi-3.json'
d = json.loads(f.read_text(encoding='utf-8'))
for l in d['lessons']:
    if str(l.get('docId')) != 'pdf-mut23h2u-229':
        continue
    t = l.get('html') or ''
    i0 = t.find('نحن نقص')
    i1 = t.find('سورة الكهف: 13')
    if i0 < 0 or i1 < 0 or i1 < i0:
        print('!! bloc 229 introuvable')
        break
    bloc = t[i0:i1]
    # convention d'ornement du bloc original (copiée sur ﴿13﴾ tel qu'imprimé)
    m = re.search(r'(﴿|﴾)13(﴿|﴾)', bloc)
    if not m:
        print('!! ornement 13 introuvable dans le bloc 229')
        break
    o, c = m.group(1), m.group(2)
    o13, o14 = f'{o}13{c}', f'{o}14{c}'
    o15, o16 = f'{o}15{c}', f'{o}16{c}'
    # préserve l'ornement d'ouverture avant نحن نقص
    avant = t[:i0]
    neuf = BLOC_229_CANON.format(o13=o13, o14=o14, o15=o15, o16=o16)
    l['html'] = avant + neuf + ' ' + t[i1:]
    f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('OK  bloc 229 rétabli au canon (Kahf 13-16)')
    ok += 1
print(f'\n{ok} patches appliqués')
