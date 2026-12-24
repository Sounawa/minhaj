#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R882-G — passe de gloses : chaque mot translittéré diacritique reçoit l'arabe
# adjacent (AR) à sa 1ʳᵉ occurrence par champ, formes tirées du lexique du livre
# (pair_ok_v2) ou de la table manuelle validée. Réécrit les 6 fichiers ent-*.json.
import json, re, sys, unicodedata, warnings
from pathlib import Path
from collections import Counter, defaultdict
warnings.filterwarnings('ignore')
sys.path.insert(0, '/home/z/my-project/scripts')
from r874libv2 import pair_ok_v2

WORK = Path('/home/z/my-project/work/r882')
BOOKS = Path('/home/z/my-project/minhaj-repo/content/books/tafsir-2es.json')

# 1. lexique agrégé du livre (formes imprimées, déjà validées)
lex = json.loads((WORK / 'lexique-lecons.json').read_text('utf-8'))
LOOK = defaultdict(Counter)
for doc, pairs in lex.items():
    for w, ar in pairs.items():
        if 'بد منه' in ar or 'قامت الصلاة' in ar or 'تنازع' in ar:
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
    'muʿtazilites': 'المعتزلة', 'al-Ziriklī': 'الزركلي', 'ḥibr': 'حبر',
    'al-Qawānīn': 'القوانين', 'al-fiqhiyya': 'الفقهية', 'ʿĀriḍat': 'عارضة',
    'al-aḥwadhī': 'الأحوذي', 'al-Khālidī': 'الخالدي', 'al-Kashshāf': 'الكشاف',
    'al-Jarḥ': 'الجرح', 'Akhbār': 'الأخبار', 'Ikhtilāf': 'اختلاف',
    'al-Bāʿith': 'البَاعِث', 'Taqrīb': 'تقريب', 'Tartīb': 'ترتيب',
    'al-Ilmāʿ': 'الإلماع', 'Maqāṣid': 'مقاصد', 'al-Maḥāribī': 'المحاربي',
    'al-Gharnāṭī': 'الغرناطي', 'al-Maʿāfirī': 'المعافري', 'al-Ishbīlī': 'الإشبيلي',
    'al-Kalbī': 'الكلبي', 'al-Dīn': 'الدِّين', 'Athīr': 'أثير',
    'Shihāb': 'شِهَاب', 'al-Tūnisī': 'التونسي', 'al-Ḥusaynī': 'الحسيني',
    'al-Baghdādī': 'الْبَغْدَادِيّ', 'al-Zamakhcharī': 'الزمخشري',
    'al-maʿānī': 'معاني', 'al-Jāmiʿ': 'الْجَامِع', 'al-Ṭabarī': 'الطبري',
    'al-Bayhaqī': 'الْبَيْهَقِيّ', 'al-Kubrā': 'الكُبْرَى', 'al-Bayḍāwī': 'البيضاوي',
    'Ṭabarānī': 'الطبراني', 'al-awsaṭ': 'الأوسط', 'al-Muʿjam': 'المعجم',
    'al-Ṭāhir': 'الطَّاهِر', 'al-Tirmidhī': 'التِّرْمِذِيّ', 'al-Ḥasan': 'الحسن',
    'shaykh': 'الشيخ', 'fatwā': 'الفتوى', 'ijtihād': 'اجتهاد',
    'al-Ghassānī': 'الغساني', 'al-Fāsī': 'الْفَاسِيّ', 'al-Ṣūfī': 'الصوفي',
    'al-Anjarī': 'الأنجري', 'al-Ḥasanī': 'الْحَسَنِيّ', 'al-Nafzī': 'النفزي',
    'al-Jayyānī': 'الجياني', 'al-Gharnāṭī2': None, 'al-Qurashī': 'القرشي',
    'al-Baṣrī': 'البصري', 'al-Dimashqī': 'الدمشقي', 'al-Shāfiʿī': 'الشافعي',
    'Ḥanbal': 'حنبل', 'al-Shaybānī': 'الشيباني', 'al-Qushayrī': 'الْقُشَيْرِيّ',
    'al-Naysābūrī': 'النَّيْسَابُورِيّ', 'al-Khusrawjardī': 'الخُسْرَوْجِردي',
    'al-Khurāsānī': 'الْخُرَاسَانِيّ', 'al-Azdī': 'الْأَزْدِيّ',
    'al-Sijistānī': 'السجستاني', 'al-Qazwīnī': 'الْقَزْوِينِيّ',
    'al-Lakhmī': 'اللخمي', 'al-Shāmī': 'الشامي', 'al-Madanī': 'الْمَدَنِيّ',
    'al-Aṣbaḥī': 'الأصبحي', 'al-Yaḥṣubī': 'اليحصبي', 'al-Sabtī': 'السبتي',
    'al-Tamīmī': 'التميمي', 'al-Ḥanẓalī': 'الْحَنْظَلِيّ', 'al-Rāzī': 'الرازي',
    'al-Taymī': 'التيمي', 'al-Bakrī': 'البكري',
    'majālis': 'المَجَالِس', 'al-Ḥudaybiya': 'الحديبية', 'ḥafṣ': 'الحفص',
}

RE_TOK = re.compile(r'(?<![\w\u0600-\u06FF])([A-Za-z\u00C0-\u024F\u1E00-\u1EFF\u02BC\u02BE\u02BF\u2019-]{3,45})')
RE_AR = re.compile(r'[\u0600-\u06FF]')
TR = re.compile(r'[āīūṭḍṣšḥẓʾʿṯḏḫǧĀĪŪṬḌṢḤẒ]')
PREFIXES = ('d’', 'l’', 'dʿ', 'lʿ', 'qu’')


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
    """Insère les gloses manquantes, gauche à droite, en recalculant la fenêtre."""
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
        if not TR.search(w) or w.lower() in ('et', 'est', 'des', 'le', 'la', 'les'):
            continue
        if RE_AR.search(before) or RE_AR.search(after):
            continue
        ar = gloss_word(w)
        if ar:
            out.append(f' ({ar})')
            changed += 1
    return ''.join(out), changed


# 3. réécriture manuelle consignée (mot sans forme imprimée)
REWRITES = [
    ('réfutent les naturalistes, ṭabāʾiʿiyyūn, pour qui la nature', 'réfutent les naturalistes, pour qui la nature'),
    ('du poignardage dʿUmar', 'du poignardage d’ʿUmar'),
    ('dʿĀʾicha', 'd’ʿĀʾicha'),
    ('la note du traducteur consigne la fusion du verset 14 de l’école fondant ce que le décompte ḥafṣien numérote 14-15', 'la note du traducteur consigne la fusion : le muṣḥaf (مُصْحَف) de l’école fond ici en un seul verset 14 ce que l’autre décompte numérote 14-15'),
]

for part in 'abcdef':
    p = Path(f'/home/z/my-project/scripts/r882-ent-{part}.json')
    d = json.loads(p.read_text('utf-8'))
    tot = 0
    for doc, e in d.items():
        e['resume'], c = fix_text(e.get('resume') or '')
        tot += c
        for n in e.get('notes') or []:
            t = str(n.get('note') or '')
            for a, b in REWRITES:
                if a in t:
                    t = t.replace(a, b)
                    tot += 1
            n['note'], c = fix_text(t)
            tot += c
        for i, s in enumerate(e.get('points') or []):
            e['points'][i], c = fix_text(str(s))
            tot += c
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    print(f'ent-{part}: {tot} gloses posées')

print('passe terminée')
