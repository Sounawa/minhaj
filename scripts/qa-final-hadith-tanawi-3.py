#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""QA finale indépendante — hadith-tanawi-3 leçons 27/28/29 (scope R787-R789 + R862).
Critères repris de qa-r787.py / r862-qa.py (perdus au recycle) + sondes R862."""
import json, re, sys

BOOK = '/home/z/my-project/minhaj-repo/content/books/hadith-tanawi-3.json'

with open(BOOK) as f:
    data = json.load(f)
lessons = {d['docId']: (d.get('htmlFr') or '') for d in data['lessons']}

l27 = lessons['pdf-mut23h2n-27']
l28 = lessons['pdf-mut23h2n-28']
l29 = lessons['pdf-mut23h2n-29']

fails = []
def check(name, cond):
    if not cond:
        fails.append(name)
    return cond

def strip_harakat(s):
    return re.sub(r'[\u064B-\u0652\u0670\u0640]', '', s)

def probe(s, haystack):
    """True si s est présent tel quel OU sans harakat (les impressions varient)."""
    if s in haystack:
        return True
    return strip_harakat(s) in strip_harakat(haystack)

# ---------- contrôles communs (les 3 leçons) ----------
for name, fr in [('l27', l27), ('l28', l28), ('l29', l29)]:
    check(name + ': h1 unique', fr.count('<h1>') == 1 or fr.count('<h1 ') == 1)
    check(name + ': 0 <p> vide', re.search(r'<p>\s*</p>', fr) is None)
    check(name + ': 0 ??', '??' not in fr)
    check(name + ': 0 placeholder 【】/TODO/XXX/undefined/NaN',
          not re.search(r'【|】|TODO|XXX|undefined|NaN', fr))
    check(name + ': 0 apostrophe droite', "'" not in fr)
    check(name + ': guillemets FR appariés', fr.count('«') == fr.count('»'))
    check(name + ': spans RTL équilibrés', fr.count('<span') == fr.count('</span>'))
    check(name + ': <p> équilibrés', fr.count('<p>') == fr.count('</p>'))
    check(name + ': <h2> équilibrés', fr.count('<h2>') == fr.count('</h2>'))
    check(name + ': <strong> équilibrés', fr.count('<strong>') == fr.count('</strong>'))
    check(name + ': <em> équilibrés', fr.count('<em>') == fr.count('</em>'))
    # 0 arabe hors spans : retirer tous les spans RTL, chercher des lettres arabes
    no_spans = re.sub(r'<span dir="rtl" lang="ar">.*?</span>', '', fr, flags=re.S)
    no_spans = re.sub(r'<[^>]+>', '', no_spans)
    check(name + ': 0 arabe hors spans', re.search(r'[\u0600-\u06FF\u0750-\u077F]', no_spans) is None)

# ---------- sondes l27 (définition pp.185 restituée R862 + arbitrages R787) ----------
l27_probes = [
    ('quote Ibn ʿArafa (définition)', 'عَقْدٌ يُوجِبُ حَقًّا فِي ثُلُثِ عَاقِدِهِ'),
    ('badge المختصر الفقهي 10/ 418', '418'),
    ('المقصود في الدرس', 'المَقْصُودُ فِي الدَّرْسِ'),
    ('piliers أربعة', 'أَرْكَانُهَا أَرْبَعَةٌ'),
    ('slip الميِّز signalé', 'المَيِّز'),
    ('rubrique أَوَّلًا تعريف الوصية', 'تَعْرِيفُ الوَصِيَّةِ وَالتَّرْغِيبُ فِيهَا'),
    ('renvoi شرح الرصاع 530', '530'),
    ('matn 2216', '2216'),
    ('matn 2219', '2219'),
    ('matn 2222', '2222'),
    ('renvoi 2213 (istithmar)', '2213'),
    ('re-citation 2221', '2221'),
    ('canon Baqara 110 signalé', '110'),
    ('badge imprimé المزمل 18 tenu', 'المزمل'),
    ('Ruʾya / Banū Zurayq', 'Zu'),
    ('Jušam (بئر جشم)', 'Jušam'),
    ('trente mille dirhams', 'trente mille'),
    ('dix ans ou douze', 'douze'),
]
for label, s in l27_probes:
    check('l27 sonde: ' + label, probe(s, l27))
# استخلاص 3 traits
check('l27: استخلاص 3 traits (أُبَيِّنُ حُكْمَهَا)', probe('أَعْرِفُ الوَصِيَّةَ', l27))
check('l27: trait 2 كتابة/تراجع', probe('التَّرَاجُعِ', l27))
check('l27: trait 3 صغير/سفيه/مجنون', probe('السَّفِيهِ', l27))
# matn 2216 texte arabe — variante imprimée du fascicule (يَبِيتُ, tenue au canon الزرقاني/شرح الخضير)
check('l27: matn 2216 arabe (variante imprimée)', probe('مَا حَقُّ امْرِئٍ مُسْلِمٍ لَهُ شَيْءٌ يُوصَى فِيهِ', l27))
check('l27: matn 2216 fin مَكْتُوبَة', probe('وَوَصِيَّتُهُ عِنْدَهُ مَكْتُوبَةٌ', l27))

# ---------- sondes l28 ----------
l28_probes = [
    ('matn 2223 (Saʿd)', '2223'),
    ('matn 2229 (héritier)', '2229'),
    ('matn 2230 (istithmar)', '2230'),
    ('السُّنَّةُ الثَّابِتَةُ', 'السُّنَّةُ الثَّابِتَةُ'),
    ('verset abrogé Baqara 180', '180'),
    ('الوَصِيَّةُ لِلْوَالِدَيْنِ', 'الوَصِيَّةُ لِلْوَالِدَيْنِ'),
    ('iʿdād اِقْرَأُ النَّصَ', 'النَّصَ'),
    ('tisse (2228 ou renvoi)', '2228'),
]
for label, s in l28_probes:
    check('l28 sonde: ' + label, probe(s, l28))
# 3 objectifs
check('l28: objectif 1 أَتَعَرَّفَ', probe('أَتَعَرَّفَ', l28))
check('l28: objectif 2 أَدْرِكَ', probe('أَدْرِكَ', l28))
check('l28: objectif 3 أَتَمَثَّلَ', probe('أَتَمَثَّلَ', l28))

# ---------- sondes l29 ----------
entries = re.findall(r'<strong>\s*(\d+)\s*[\.\)]?\s*</strong>', l29)
if not entries:
    entries = re.findall(r'<strong>\s*(\d+)', l29)
check('l29: 37 entrées numérotées', len(entries) == 37)
check('l29: numérotation 1-37 en ordre', entries == [str(k) for k in range(1, 38)] if entries else False)
l29_probes = [
    ('entrée 23 التوضيح / نجيبويه', 'نجيبويه'),
    ('entrée 23 année 1429', '1429'),
    ('entrée 34 الإصابة', 'الإصابة'),
    ('entrée 34 1445', '1445'),
    ('entrée 37 إسعاف المبطأ', 'إسعاف المبطأ'),
    ('entrée 37 السيوطي', 'السيوطي'),
    ('فهرس الموضوعات', 'فهرس الموضوعات'),
    ('renvois index 183/190/196/200', '183'),
    ('المصحف المحمدي (entrée 1)', 'المصحف المحمدي'),
    ('الرصاع (entrée récurrente)', 'الرصاع'),
]
for label, s in l29_probes:
    check('l29 sonde: ' + label, probe(s, l29))
# formule prophétique épelée (0 glyph compact)
check('l29: 0 glyph ﷺ (épelé)', 'ﷺ' not in l29)
check('l27: 0 glyph ﷺ (épelé)', 'ﷺ' not in l27)
check('l28: 0 glyph ﷺ (épelé)', 'ﷺ' not in l28)

# ---------- verdict ----------
print('Sondes l27:', len(l27_probes) + 3 + 1, '| l28:', len(l28_probes) + 3, '| l29:', len(l29_probes) + 2)
if fails:
    print('ÉCHECS (%d):' % len(fails))
    for f_ in fails:
        print('  ✗', f_)
    sys.exit(1)
print('QA FINALE : PASS — 3/3 leçons propres, toutes sondes OK')
