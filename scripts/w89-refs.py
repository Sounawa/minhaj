# -*- coding: utf-8 -*-
"""W89 — rétablissement des références coraniques des leçons 625 (nūn 132-135) et 626 (ṣād 136-139)
par recherche des formes pleines dans le cache coranique (graphie ʿUthmani normalisée sans diacritiques)."""
import json, re, unicodedata

q = json.load(open('/home/z/my-project/scripts-translate/quran-cache.json', encoding='utf-8'))

def norm(s):
    s = s.replace('\u0670', 'ا')  # alif superscript ʿUthmani = alif plein
    s = re.sub(r'[\u064B-\u0652\u0653-\u0655\u0640\u06D6-\u06ED\u06DE\u06E9]', '', s)
    return s.replace('ٱ', 'ا').replace('ﷺ', '').replace('آ', 'ا').replace('أ', 'ا').replace('إ', 'ا').replace('ى', 'ي')

corpus = []  # (sourate, verset, texte normalisé)
for sk, v in q.items():
    for i, ay in enumerate(v['ar'], 1):
        if isinstance(ay, list):
            ay = ay[1] if len(ay) > 1 else ay[0]
        corpus.append((sk, i, norm(ay)))

def find(forme, nmax=6):
    f = norm(forme)
    hits = [(sk, a) for sk, a, t in corpus if f in t]
    return hits[:nmax]

FORMES = [
    # — leçon 625 (nūn, vers 132-135) : élision d'alif médian après nūn / pronoms نا
    'المنافقين والمنافقات',   # المُنَفِقُون rasm — Tawba 67 attendu
    'المنافقون والمنافقات',
    'الناشطات نشطا',          # 79:2
    'الامانات',               # الأَمَنَت rasm — Muʾminūn 8
    'البيّنات',               # بَيِّنَات
    'ايمانا',                 # أَيْمَانًا
    'الظنون',                 # أَثْبَتْ الظُّنُون
    'منون',                   # مُنَوَّن rasm ?
    'تكتون',                  # وَتَكُونوا hmm (وَتَـكْـثُـنُـواْ VLM) — rasm وَتَكُنوا?
    'اكثنوا',                 # rasm اكتنوا ? hmm
    'اكتشا',                  # hmm
    'مناشد',                  # hmm
    # — leçon 626 (ṣād, vers 136-139) : élision/maintien de l'alif dans أصاب
    'اصابتم مصيبة',           # Āl ʿImrān 165
    'اصابهم مصيبة',           # Baqara 156
    'اصابكم يوم',             # Āl ʿImrān 166
    'ما اصاب من مصيبة',       # Taghābun 11 / Ḥadīd 22
    'ما اصابك من حسنة',       # Nisāʾ 79
    'فان اصابه',              # Ḥaǧǧ 11
    'اصابهم في',              # Āl ʿImrān 146 ?
    'الصابرات والقانتات',     # Aḥzāb 35 — rasm صرمين hmm
    'الصادرات',               # hmm
    'الصابرون',               # hmm
    'الصائمون',               # صُمّون rasm — 7:193? hmm rasm صمون
    'الصوفان',                # hmm
    'صابون',                  # صَابُون tamhīd 626
    'الصديقين',               # صَدِّقِين rasm — hmm
]
for f in FORMES:
    hits = find(f)
    print(f'{f!r:45s} → {hits}')
