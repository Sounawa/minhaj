#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R889 — lexique-complet définitif : agrégat + résolus + manuel (formes
# imprimées du livre), TOUT validé pair_ok_v2. Sortie : lexique-complet.json
# + liste des mots sans forme (à éviter dans les champs rédigés).
import json, re, sys, warnings
from pathlib import Path
from collections import defaultdict, Counter
warnings.filterwarnings('ignore')
sys.path.insert(0, '/home/z/my-project/scripts')
import r874lib as L
import r874libv2 as V
from r874lib import ar_skeleton, collapse

REPO = Path('/home/z/my-project/minhaj-repo')
WORK = Path('/home/z/my-project/work/r889')
d = json.loads((REPO / 'content/books/qiraat-tanawi-2.json').read_text('utf-8'))
AR = re.compile(r'[\u0600-\u06FF]')
by_skel = defaultdict(Counter)
units = [d.get('intro') or {}] + list(d['lessons'])
for u in units:
    txt = re.sub(r'<[^>]+>', ' ', (u.get('html') or '') + ' ' + (u.get('htmlFr') or ''))
    for tok in re.split(r'[\s\u00A0«»()؛،,.:!?﴿﴾\[\]\u2014\u2013]+', txt):
        if not AR.search(tok):
            continue
        sk = tuple(collapse(ar_skeleton(tok, False)))
        if len(sk) >= 2:
            by_skel[sk][tok] += 1

lex = json.load(open(WORK / 'lexique-aggregat.json', encoding='utf-8'))

MANUAL = {
    'ḥāʾ': 'هاء', 'ash-Shāṭibī': 'الشاطبي', 'iḏ': 'إِذْ', 'awṣadat': 'أَوْصَدَتْ',
    'wajhaha': 'وِجْهَهْ', 'adh-Ḍuḥā': 'الضحى', 'al-Layl': 'الليل', 'ar-ruʾyā': 'الرؤيا',
    'ishmām': 'الإشمام', 'ikhfāʾ': 'الإخفاء', 'an-Najm': 'النجم', 'Maryam': 'مريم',
    'idghām': 'إدغام', 'imāla': 'إمالة', 'Qunbul': 'قُنْبُلٌ',
    'ittakhadhtum': 'اتَّخَذْتُمْ', 'akhadhtum': 'أَخَذْتُمْ', 'arkab': 'ارْكَبْ',
    'yalhath': 'يَلْهَثْ', 'mishkāh': 'مِشْكَاةٍ', 'yuwārī': 'يُوَارِي',
    'ikrāhihinna': 'إِكْرَاهِهِنَّ', 'adhhabtum': 'أَذْهَبْتُمْ',
    'hāʾulāʾi': 'هَؤُلَاءِ', 'luʾluʾ': 'لُؤْلُؤٍ', 'ḥāʾ': 'هاء',
    'bāʾ': 'الباء', 'fatḥa': 'الفتح', 'bāb': 'باب', 'hadā': 'الهدى',
    'hudā': 'الهدى', 'madd': 'المد', 'rawm': 'الروم',
}

WORDS = ['qirāʾāt', 'matn', 'Shāṭibiyya', 'Ḥirz', 'Sirāj', 'Ṣirāj', 'riwāya', 'talaqqī',
         'adāʾ', 'dirāya', 'naẓar', 'taʿlīl', 'taʿlīm', 'qurrāʾ', 'muṣḥaf', 'Ḥamza',
         'Ḥafṣ', 'Qālūn', 'hamza', 'tashīl', 'alif', 'Warsh', 'al-Aḥqāf', 'adhhabtum',
         'fuṣṣilat', 'āmantum', 'kāna', 'yuʾtā', 'ṭā-hā', 'al-Aʿrāf', 'ash-Shuʿarāʾ',
         'wāw', 'al-mulk', 'Ibn', 'Kathīr', 'Shuʿba', 'Āl', 'ʿImrān', 'lām', 'ālāna',
         'aʾinnā', 'fatḥa', 'aʾinnaka', 'ṣād', 'Hishām', 'Hišām', 'amrunā', 'min',
         'as-samāʾi', 'awliyāʾa', 'al-Bazzī', 'yāʾ', 'al-bighāʾi', 'tafīʾu', 'ilā',
         'nashāʾu', 'aṣabnā', 'aqyas', 'al-aqyas', 'ibdāl', 'l’ibdāl', 'bāb', 'fāʾ',
         'muʾajjala', 'as-Sūsī', 'tasūʾu', 'nashaʾa', 'yashāʾ', 'ḥayāʾ', 'anbiʾhum',
         'nabbiʾ', 'nabbiʾhum', 'tuʾwī', 'tuʾwīhi', 'hayyiʾ', 'adāʾ', 'bāriʾakum',
         'Ġalbūn', 'biʾr', 'biʾsa', 'adh-dhiʾb', 'al-Kisāʾī', 'luʾluʾ', 'ad-Dūrī',
         'yaʾtikum', 'laʾallā', 'an-nasīʾ', 'ʿazm', 'ādam', 'naql', 'Khalaf', 'Nāfiʿ',
         'al-Anbiyāʾ', 'ʿāʾd', 'al-ūlā', 'tanwīn', 'al-Baṣrī', 'rasm', 'al-Akhfash',
         'mustahziʾūna', 'hāʾ', 'bāʾ', 'mīm', 'ishmām', 'ikhfāʾ', 'isqāṭ', 'iẓhār',
         'l’iẓhār', 'idghām', 'ḏāl', 'iḏ', 'dāl', 'qad', 'tāʾ', 'hal', 'bal', 'zayyanā',
         'Dhakwān', 'an-Nisāʾ', 'khallād', 'ar-Raʿd', 'Ḥammād', 'rāʾ', 'Yā-Sīn',
         'ḥirmiyy', 'ṭā-sīn-mīm', 'ḍāʿa', 'yalhath', 'al-Baqara', 'ġunna', 'yarmalūn',
         'imāla', 'aṣāla', 'hadā', 'al-hawā', 'hudāhum', 'kayfa', 'annā', 'matā',
         'ʿasā', 'ladā', 'zakā', 'baʿdu', 'ḥattā', 'ʿalā', 'zakkāhā', 'anjā', 'ibtalā',
         'aḥyā', 'ruʾyāya', 'ar-ruʾyā', 'marḍāti', 'khaṭāyā', 'maḥyāhum', 'ḥaqqa',
         'tuqātihi', 'hadānī', 'ansānī', 'ʿaṣānī', 'ātānī', 'adhaʿtu', 'al-Kahf',
         'talāhā', 'ṭaḥāhā', 'sajā', 'daḥāhā', 'ḍuḥāhā', 'aḍ-Ḍuḥā', 'adh-Ḍuḥā',
         'ar-ribā', 'al-quwā', 'ruʾyāka', 'mathwāya', 'mishkāh', 'an-Nūr', 'hudā',
         'an-Najm', 'ash-Shams', 'al-Aʿlā', 'al-Layl', 'iqraʾ', 'an-Nāziʿāt',
         'al-Qiyāma', 'al-Maʿārij', 'al-Isrāʾ', 'ramā', 'aʿmā', 'thāniyan', 'suwā',
         'sudā', 'tarāʾā', 'Hūd', 'bayna', 'ruʾūs', 'waylatā', 'ḥasratā', 'asafā',
         'khāba', 'khāfa', 'ṭāba', 'ḍāqat', 'zāghu', 'shāʾa', 'zāda', 'abṣārihim',
         'ad-dāri', 'al-ḥimāri', 'ḥimārika', 'al-kuffāri', 'al-kāfirīn', 'jabbārīn',
         'al-jār', 'taqlīl', 'l’iḍjāʿ', 'abrār', 'tammīm', 'sāriʿū', 'al-bārī',
         'ādhānihim', 'ṭughyānihim', 'yusāriʿūna', 'al-jawārī', 'yuwārī', 'mashāriba',
         'lāmiʿ', 'al-kāfirūna', 'ʿābid', 'al-miḥrāb', 'ikrāhihinna', 'al-ḥimār',
         'Imrān', 'dhikrā', 'ad-dār', 'ʿaṣā', 'ḍighāṭ', 'khaẓā', 'laʿibraha', 'māʾahā',
         'wajhaha', 'awṣadat', 'al-Qāṣiḥ', 'al-Qāṣḥ', 'Luqmān', 'ʿīsā', 'yaʾtikum',
         'hāʾulāʾi', 'luʾluʾ', 'arkab', 'ittakhadhtum', 'akhadhtum', 'Qunbul',
         'al-Amānī', 'al-Qāsim', 'l-Qāsim', 'ʿAlī', 'ʿUthmān', 'al-Baqāʾ', 'Abū',
         'Muḥammad', 'yatub', 'ʿūdhtu', 'nakhshif']

out, missing = {}, []
for w in WORDS:
    if lex.get(w):
        out[w] = lex[w]
        continue
    if w in MANUAL:
        out[w] = MANUAL[w]
    else:
        cands = []
        for tv in V.tr_variants_v2(w):
            sk = tuple(collapse(list(tv)))
            c = by_skel.get(sk)
            if c:
                for tok, n in c.most_common(8):
                    if V.pair_ok_v2(w, tok):
                        cands.append((n, tok))
        cands.sort(reverse=True)
        out[w] = cands[0][1] if cands else None
if out.get('ummatun'):
    pass

for w in sorted(out):
    a = out[w]
    ok = V.pair_ok_v2(w, a) if a else False
    if not ok or not a:
        missing.append(w)
        print('REJET/MISSING:', repr(w), '→', repr(a))
json.dump(out, open(WORK / 'lexique-complet.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1, sort_keys=True)
print('total :', len(out), '| à éviter :', len(missing))
json.dump(missing, open(WORK / 'a-eviter.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
