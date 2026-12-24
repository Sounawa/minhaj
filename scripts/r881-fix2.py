#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R881 — correctifs de validation, round 2 (bons fichiers)
import json, unicodedata
from pathlib import Path

FIX = Path('/home/z/my-project/scripts')

def patch(fname, pairs):
    p = FIX / fname
    t = unicodedata.normalize('NFC', p.read_text('utf-8'))
    n = 0
    for old, new in pairs:
        old = unicodedata.normalize('NFC', old)
        if old in t:
            t = t.replace(old, new)
            n += 1
        else:
            print(f'  !! NON TROUVÉ dans {fname}: {old[:60]}')
    p.write_text(t, 'utf-8')
    json.loads(t)
    print(f'{fname}: {n}/{len(pairs)}')

patch('r881-ent-a.json', [
    ("illustration d’al-Naḍr b. al-Ḥārith.",
     "illustration d’al-Naḍr (النَّضْر) b. al-Ḥārith (الحارث)."),
    ("le premier conseil de Luqmān à son fils",
     "le premier conseil de Luqmān (لُقْمَانُ) à son fils"),
])
patch('r881-ent-b.json', [
    ("L’article défini de « al-umūr » est commenté",
     "L’article défini de « al-umūr » (الأمور) est commenté"),
    ("Article défini d’al-umūr : remise exhaustive des affaires à Dieu.",
     "Article défini d’al-umūr (الأمور) : remise exhaustive des affaires à Dieu."),
])
patch('r881-ent-d.json', [
    ("Le récit d’Anas b. Mālik, les moyens gradués du règlement",
     "Le récit d’Anas b. Mālik (مَالِك), les moyens gradués du règlement"),
    ("par le hadith d’Abū Hurayra dans les Sunan",
     "par le hadith d’Abū (أَبُو) Hurayra dans les Sunan"),
    ("Cause de révélation : délégation des Banū (بَنُو) Tamīm (تميم), dispute d’Abū Bakr et ʿUmar.",
     "Cause de révélation : délégation des Banū (بَنُو) Tamīm (تميم), dispute d’Abū Bakr et ʿUmar (عمر)."),
])
patch('r881-ent-e.json', [
    ("sur l’œuvre : foi, Salât, zakāt, jeûne, pèlerinage.",
     "sur l’œuvre : foi, Salât, zakāt (زَكَاة), jeûne, pèlerinage."),
    ("{\"translit\": \"Shuʿūban\", \"ar\": \"شعب\", \"fr\": \"les nations, groupes d’hommes comme Mudar et Rabīʿa\"}",
     "{\"translit\": \"shaʿb\", \"ar\": \"شعب\", \"fr\": \"le groupe d’hommes ; le pluriel désigne les nations comme Mudar et Rabīʿa\"}"),
])
print('OK')
