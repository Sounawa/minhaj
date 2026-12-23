#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R876-E — passe de gloses des 19 entrées : chaque translit sans arabe adjacent
# reçoit sa forme arabe à la 1ʳᵉ occurrence par champ, depuis le lexique de la
# leçon elle-même (em/span, parens) + carte statique ; validation pair_ok_v2.
import json, re, sys, unicodedata, warnings
from pathlib import Path
from collections import Counter, defaultdict
warnings.filterwarnings('ignore')
REPO = Path('/home/z/my-project/minhaj-repo')
sys.path.insert(0, '/home/z/my-project/scripts')
from r874libv2 import pair_ok_v2

ENT_PATH = Path('/home/z/my-project/scripts/r876-entries.json')
ENT = json.loads(unicodedata.normalize('NFC', ENT_PATH.read_text('utf-8')))
AR = re.compile(r'[\u0600-\u06FF]')
HARAKAT = re.compile(r'[\u064B-\u065F\u0670\u0640]')
W = re.compile(r"[A-Za-z\u00C0-\u024F\u1E00-\u1EFF\u02BE\u02BF\u02BC\u2019-]{2,45}")
TR = re.compile(r'[āīūṭḍṣšḥẓʾʿṯḏḫǧĀĪŪṬḌṢḤẒ]')

STATIC = {
 'dāʾir': 'الدائر', 'faḍl': 'الفضل', 'demi-faḍl': 'نصف الفضل', 'ẓuhr': 'الظهر',
 'qāma': 'القامة', 'ghāya': 'الغاية', 'maḥfūẓ': 'المحفوظ', 'maḥfūẓān': 'المحفوظان',
 'muṭlaq': 'مطلق', 'aṣl': 'الأصل', 'taʿdīl': 'التعديل', 'zamān': 'الزمن',
 'ansāb': 'الأنساب', 'madār': 'المدار', 'quṭr': 'القطر', 'tamām': 'التمام',
 'istithmār': 'الاستثمار', 'tamhīd': 'التمهيد', 'taqwīm': 'التقويم',
 'iʿdād': 'الإعداد', 'mīqāt': 'الميقات', 'šafaq': 'الشفق', 'faǧr': 'الفجر',
 'ʿaṣr': 'العصر', 'išāʾ': 'العشاء', 'mijarra': 'المجرة', 'sirḥān': 'السرحان',
 'dhanab': 'ذنب', 'rubʿ': 'الربع', 'mujīb': 'المجيب', 'samt': 'السمت',
 'saʿa': 'السعة', 'miḥrāb': 'المحراب', 'ṣaff': 'الصف', 'naẓm': 'النظم',
 'bayt': 'البيت', 'ʿUmda': 'العمدة', 'ʿilla': 'علة', 'sharʿiyya': 'الشرعية',
 'nashāṭ': 'النشاط', 'Ḥaṭṭāb': 'الحطاب', 'Mawāhib': 'مواهب', 'jalīl': 'الجليل',
 'Qayrawānī': 'القيرواني', 'Qurṭubī': 'القرطبي', 'imām': 'الإمام',
 'shaʿbān': 'شعبان', 'rabīʿ': 'ربيع', 'muntaǧāt': 'المنتجات', 'kaššāf': 'الكشّاف',
 'muṣṭalaḥ': 'المصطلح', 'dalāla': 'الدلالة', 'tarāǧim': 'التراجم', 'aʿlām': 'الأعلام',
 'Ḫwārizmī': 'الخوارزمي', 'Rammašānī': 'الرمشاني', 'Būjīrfāwī': 'البوجيرفاوي',
 'istishhār': 'الاستشهار', 'dhirāʿ': 'الذراع', 'ʾījādiyya': 'الإيجادية',
 'al-ʿIlmī': 'العلمي', 'ʿIlmī': 'العلمي', 'Zarqānī': 'الزرقاني', 'Muwaṭṭaʾ': 'الموطأ',
 'Mālik': 'مالك', 'maʾmūm': 'المأموم', 'ḥadīth': 'الحديث', 'fiqh': 'الفقه',
 'Sunna': 'السنة', 'madhhab': 'المذهب', 'Fātiḥa': 'الفاتحة', 'āmīn': 'آمين',
 'tashahhud': 'التشهد', 'sahw': 'السهو', 'janāba': 'الجنابة', 'madhī': 'المذي',
 'istiḥāḍa': 'الاستحاضة', 'tayammum': 'التيمم', 'wuḍūʾ': 'الوضوء',
 'ṭahāra': 'الطهارة', 'ṣalāt': 'الصلاة', 'jumua': 'الجمعة', 'ʿatīq': 'العتيq',
 'Ramāḍān': 'رمضان', 'Ramaḍān': 'رمضان', 'kitāb': 'الكتاب', 'Risāla': 'الرسالة',
 'waršāt': 'الورشات', 'Marqāt': 'مرقاة', 'ḥisāb': 'الحساب', 'manẓūma': 'المنظومة',
 'hayʾa': 'الهيئة', 'istikhrāj': 'الاستخراج', 'istikhlāṣ': 'الاستخلاص',
 'muḍāmīn': 'المضامين', 'iʾjādiyya': 'الإيجادية', 'al-Būjīrfāwī': 'البوجيرفاوي',
 'al-Ḫwārizmī': 'الخوارزمي', 'al-Rammašānī': 'الرمشاني',
 'Šāṭir': 'الشاطر', 'Bannāʾ': 'البناء', 'Marrākušī': 'المراكشي', 'Razzāq': 'الرزاق',
 'ʿAbdallāh': 'عبدالله', 'Abū': 'أبو', 'al-Būjirfāwī': 'البوجيرفاوي',
 'ḥisāb': 'الحساب', 'qaṭ': 'قَطْ', 'qaz': 'قَزْ', 'ar-rubʿ': 'الربع', 'al-mujīb': 'المجيب', 'isfār': 'الإسفار',
 'Marrakushi': 'المراكشي', 'Raḥūnī': 'الرحوني', 'ʿAlmī': 'العلمي',
}
EXEMPT = {'demi-faḍl': 'نصف الفضل', 'sāma': 'سما'}
LESSON_RESIDUE = {'mālikite', 'mālikites'}

def norm_w(w):
    return w.replace('\u2019', '’')

def lesson_lexicon(html):
    lex = defaultdict(Counter)
    # word <span>(AR)</span> | <em>word</em> <span>AR</span> | word (AR)
    for m in re.finditer(r'([A-Za-z\u00C0-\u024F\u1E00-\u1EFF\u02BE\u02BF\u02BC\u2019-]{2,45})'
                         r'[\s\u00a0]*(?:</em>)?\s*(?:<em>\s*)?(?:\(\s*)?'
                         r'<span[^>]*>([^<]*[\u0600-\u06FF][^<]*)</span>\s*\)?', html):
        w, ar = m.group(1), m.group(2)
        ar = re.sub(r'^[()«»\s]+|[()«»\s]+$', '', ar.strip())
        if ar and pair_ok_v2(w, ar):
            lex[w][ar] += 1
    for m in re.finditer(r'([A-Za-z\u00C0-\u024F\u1E00-\u1EFF\u02BE\u02BF\u02BC\u2019-]{2,45})'
                         r'\s*\(([\u0600-\u06FF][^()]{1,40})\)', html):
        w, ar = m.group(1), m.group(2).strip()
        if pair_ok_v2(w, ar):
            lex[w][ar] += 1
    return {w: c.most_common(1)[0][0] for w, c in lex.items()}

def depth_at(text, pos):
    d = 0
    for ch in text[:pos]:
        if ch == '(': d += 1
        elif ch == ')': d -= 1
    return max(d, 0)

def gloss_field(txt, lex, docid):
    ins = []
    seen = set()
    for m in W.finditer(txt):
        w = m.group(0)
        wl = w.lower()
        if not TR.search(w) and wl not in STATIC and wl not in lex:
            continue
        key = wl
        if key in seen:
            continue
        seen.add(key)
        after = txt[m.end():m.end() + 25]
        before = txt[max(0, m.start() - 25):m.start()]
        if AR.search(after) or AR.search(before):
            continue
        ar = None
        cores = [w, wl, wl.rstrip('s')]
        if '\u2019' in wl:
            head, _, core = wl.partition('\u2019')
            cores += [core, core.rstrip('s')]
            if core.startswith('al-'):
                cores.append(core[3:])
        lex_low = {k.lower(): v for k, v in lex.items()}
        st_low = {k.lower(): v for k, v in STATIC.items()}
        for cand in cores:
            lex_hit = lex.get(cand) or lex.get(cand.lower()) or lex_low.get(cand.lower())
            if lex_hit:
                ar = lex_hit; break
        if not ar and wl in EXEMPT:
            ar = EXEMPT[wl]
        if not ar:
            for cand in cores:
                a = st_low.get(cand.lower()) or st_low.get(cand.lower().rstrip('s'))
                if a:
                    try:
                        if pair_ok_v2(cand, a) or pair_ok_v2(cand.lower(), a):
                            ar = a; break
                    except Exception:
                        pass
        if not ar:
            continue
        if len(ar.split()) > 4:
            continue
        fmt = ' (%s)' % ar if depth_at(txt, m.end()) == 0 else ' %s' % ar
        ins.append((m.end(), fmt, w))
    if not ins:
        return txt, []
    out, last, used = [], 0, []
    for pos, g, w in sorted(ins):
        out.append(txt[last:pos]); out.append(g); last = pos; used.append(w)
    out.append(txt[last:])
    return ''.join(out), used

stats = Counter(); residue = []
for doc, e in sorted(ENT.items()):
    slug = 'taqtit-tanawi-2' if doc.startswith('pdf-') else 'hadith-1es'
    bd = json.loads((REPO / 'content' / 'books' / f'{slug}.json').read_text('utf-8'))
    les = {l['docId']: l for l in bd.get('lessons', [])}
    html = les[doc].get('htmlFr') or ''
    lex = lesson_lexicon(html)
    def do(txt):
        t2, used = gloss_field(txt, lex, doc)
        if used:
            stats['inserts'] += len(used)
            residue.extend((doc, w) for w in used)
        return t2
    if e.get('resume'): e['resume'] = do(e['resume'])
    for n in e.get('notes') or []:
        if n.get('note'): n['note'] = do(n['note'])
    e['points'] = [do(p) for p in (e.get('points') or [])]
ENT_PATH.write_text(json.dumps(ENT, ensure_ascii=False, indent=1), 'utf-8')
print('inserts :', stats['inserts'])
