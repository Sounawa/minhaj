#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Minhāj — extraction du canon Warš (v3) via indexMuhammadi (table de l'app).

textWarsh.js : export const textwarsh = [[muṣḥaf vocalisé, rasm nu], ...] — 6 214 items à plat.
indexMuhammadi.js : export default [[id, page, sourate, verset], ...] — 1:1 (id 1-based),
la table que l'app utilise elle-même (ayahText.ts → getAyahTextWarsh).
Produit interne/quran-warsh.json : {"surah": {"s": {"ayat": [[n, muṣḥaf, nu], ...]}}}.
Contrôles : total, couverture 114 sourates, spots Warš.
"""
import json, re, collections

SRC = '/tmp/warsh-src/mushaf-mauri/src/data/textWarsh.js'
IDX = '/tmp/warsh-src/mushaf-mauri/src/data/indexMuhammadi.js'
OUT = '/home/z/my-project/minhaj/interne/quran-warsh.json'

js = open(SRC, encoding='utf-8').read()
body = js[js.find('export const textwarsh =') + len('export const textwarsh ='):].strip().rstrip(';')
ayat = json.loads(body)
idx_txt = open(IDX, encoding='utf-8').read()
idx = json.loads(idx_txt[idx_txt.find('[['): idx_txt.rfind(']') + 1])
print('textWarsh :', len(ayat), '| indexMuhammadi :', len(idx))

def nu_norm(t):
    t = t.replace('﴿', ' ').replace('﴾', ' ')
    t = re.sub(r'\d+', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()

surah = collections.defaultdict(list)
for (voc, nu), row in zip(ayat, idx):
    s, a = int(row[2]), int(row[3])
    surah[s].append([a, voc.strip(), nu_norm(nu)])

total = sum(len(v) for v in surah.values())
print('sourates :', len(surah), '| versets mappés :', total)
monotone = all(
    all(surah[s][i][0] < surah[s][i+1][0] for i in range(len(surah[s])-1))
    for s in surah if len(surah[s]) > 1
)
print('numérotation monotone par sourate :', monotone)

json.dump({str(s): {'ayat': v} for s, v in sorted(surah.items())}, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('canon :', OUT)

def get(s, a):
    e = next((x for x in surah[s] if x[0] == a), None)
    return e[2] if e else None

print('1:1 :', get(1,1)[:70], '| 1:2 :', get(1,2)[:50])
print('2:1 :', get(2,1)[:80])
print('3:1 :', get(3,1)[:80])
h = [(x[0], x[2][:80]) for x in surah[18] if 'ربطن' in x[2]]
print('18 وربطنا :', h[:2])
h = [(x[0], x[2][:80]) for x in surah[21] if 'داو' in x[2]]
print('21 داوود :', h[:3])
h = [(x[0], x[2][:95]) for x in surah[42] if 'استجابوا' in x[2]]
print('42 استجابوا :', h[:2])
h = [(x[0], x[2][:85]) for x in surah[5] if 'انتم حرم' in x[2]]
print('5 حرم :', h[:2])
h = [(x[0], x[2][:85]) for x in surah[73] if 'فمن شاء' in x[2]]
print('73 فمن شاء :', h[:2])
h = [(x[0], x[2][:85]) for x in surah[17] if 'قلنا لك' in x[2]]
print('17:60 :', h[:1])
h = [(x[0], x[2][:85]) for x in surah[20] if 'اقم الصلوة' in x[2] or 'أقم الصلوة' in x[2] or 'اقم الصلاة' in x[2]]
print('20:14 :', h[:1])
