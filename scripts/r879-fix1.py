#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R879-fix1 — corrections parens imbriquées + gloses manquantes (NFC-safe)
import json, unicodedata
from pathlib import Path

D = Path('/home/z/my-project/scripts')
N = lambda s: unicodedata.normalize('NFC', s)

FIXES = {
    'r879-ent-c.json': [
        ("Lieu et temps gérés (al-Anfāl (الْأَنْفَال) 42-43) : le rendez-vous que les hommes auraient manqué.",
         "Lieu et temps gérés, al-Anfāl (الْأَنْفَال) 42-43 : le rendez-vous que les hommes auraient manqué."),
        ("Gravier lancé : « ce n’est pas toi qui lançais » (al-Anfāl 17).",
         "Gravier lancé : « ce n’est pas toi qui lançais », al-Anfāl (الْأَنْفَال) 17."),
        ("Sécurité : grâce corrélative (Quraysh (قريش) 3-4), défendue contre Quraysh, Banū Thaʿlaba, Ghaṭafān (غطفان), Qaynuqāʿ (قينقاع).",
         "Sécurité : grâce corrélative, Quraysh (قريش) 3-4, défendue contre Quraysh, Banū (بَنُو) Thaʿlaba, Ghaṭafān (غطفان), Qaynuqāʿ (قينقاع)."),
        ("La mosquée, enceinte du savoir : récompense du pèlerin parfait (al-Ḥākim (الحاكم), Mustadrak 311).",
         "La mosquée, enceinte du savoir : récompense du pèlerin parfait, al-Ḥākim (الحاكم) Mustadrak 311."),
        ("Examen qui épure : l’hypocrisie se démarque de la foi (Āl ʿImrān (عمران) 179, en exploitation).",
         "Examen qui épure : l’hypocrisie se démarque de la foi, Āl ʿImrān (عمران) 179 en exploitation."),
    ],
    'r879-ent-d.json': [
        ("Uḥud (أحد) : correction par l’accord, la constance, l’obéissance (al-Khuḍarī (الخضري) 127).",
         "Uḥud (أحد) : correction par l’accord, la constance, l’obéissance, al-Khuḍarī (الخضري) 127."),
    ],
    'r879-ent-e.json': [
        ("Le manuel fait extraire le contexte (lendemain d’Uḥud (أحد), hésitation de Quraysh (قريش)) et rédiger le paragraphe sur l’aiguisage de l’élan des Compagnons, que Dieu les agrée.",
         "Le manuel fait extraire le contexte, lendemain d’Uḥud (أحد) et hésitation de Quraysh (قريش), puis rédiger le paragraphe sur l’aiguisage de l’élan des Compagnons, que Dieu les agrée."),
        ("le Coran pivot (al-Jumuʾa 2), la mosquée fondée sur al-Nūr (نور) 36-37",
         "le Coran pivot selon al-Jumuʾa (الجمعة) 2, la mosquée fondée sur al-Nūr (نور) 36-37"),
        ("Coran pivot : récitation, étude, méditation, pratique (al-Jumuʾa 2 ; al-Mā-ida (الْمَائِدَة) 15-16).",
         "Coran pivot : récitation, étude, méditation, pratique ; al-Jumuʾa (الجمعة) 2 et al-Mā-ida (الْمَائِدَة) 15-16."),
        ("Mosquée : base de la foi, adoration, enseignement, unité (al-Nūr (نور) 36-37).",
         "Mosquée : base de la foi, adoration, enseignement, unité ; al-Nūr (نور) 36-37."),
        ("Le Coran comme moyen et fondement (al-Ḥashr (الحشر) 21 ; al-Shūrā (الشورى) 52-53).",
         "Le Coran comme moyen et fondement ; al-Ḥashr (الحشر) 21 et al-Shūrā (الشورى) 52-53."),
        ("Sincérité et détachement : « sois sincère envers Dieu à son sujet » (Fuṣṣilat (فُصِّلَت) 33).",
         "Sincérité et détachement : « sois sincère envers Dieu à son sujet », Fuṣṣilat (فُصِّلَت) 33."),
        ("Convenances du dialogue (al-Jābirī (الجابري)) : atmosphère, progressivité, preuve, belle parole.",
         "Convenances du dialogue chez al-Jābirī (الجابري) : atmosphère, progressivité, preuve, belle parole."),
        ("Égalité des qualités et de la rétribution (al-Aḥzāb (الْأَحْزَابُ) 35) : rang de la femme attesté.",
         "Égalité des qualités et de la rétribution, al-Aḥzāb (الْأَحْزَابُ) 35 : rang de la femme attesté."),
    ],
    'r879-ent-f.json': [
        ("rassemblant les cœurs (Āl ʿImrān (عمران) 159).",
         "rassemblant les cœurs, Āl ʿImrān (عمران) 159."),
        ("Douceur fruit de la miséricorde (Āl ʿImrān (عمران) 159) : consultation puis confiance en Dieu.",
         "Douceur fruit de la miséricorde, Āl ʿImrān (عمران) 159 : consultation puis confiance en Dieu."),
        ("valorise le rôle des femmes (ʿĀʾisha (عَائِشَة), Asmāʾ (أسماء)) ; le poème",
         "valorise le rôle des femmes, ʿĀʾisha (عَائِشَة) et Asmāʾ (أسماء) ; le poème"),
        ("contre les infidèles et les hypocrites (al-Tawba (التوبة) 129 en appui).",
         "contre les infidèles et les hypocrites, al-Tawba (التوبة) 129 en appui."),
        ("édition de la Fondation Muḥammadiyya du Maroc.",
         "édition de la Fondation Muḥammadiyya (المحمدية) du Maroc."),
        ("aux sources primaires (Ibn Hishām (هشام), Ibn Saʿd (سعد), Ṣaḥīḥ (صحيح) Muslim) et aux ouvrages modernes (al-Raḥīq (الرحيق) al-makhtūm (المختوم), Fiqh (فِقْه) al-sīra, atlas de la Sīra (سِيرَة)).",
         "aux sources primaires, Ibn Hishām (هشام), Ibn Saʿd (سعد) et Ṣaḥīḥ (صحيح) Muslim, puis aux ouvrages modernes, al-Raḥīq (الرحيق) al-makhtūم (المختوم), Fiqh (فِقْه) al-sīra et les atlas de la Sīra (سِيرَة)."),
    ],
}

total = 0
for fname, pairs in FIXES.items():
    p = D / fname
    data = json.loads(p.read_text('utf-8'))
    txt = unicodedata.normalize('NFC', json.dumps(data, ensure_ascii=False, indent=1))
    for old, new in pairs:
        o, n2 = N(old), N(new)
        if o in txt:
            txt = txt.replace(o, n2)
            total += 1
        else:
            print('NON TROUVÉ dans', fname, '->', o[:60])
    p.write_text(txt + '\n', 'utf-8')
print('corrections appliquées :', total)
