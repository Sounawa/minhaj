#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R881 — correctifs de validation (gloses manquantes, paires vocab)
import json
from pathlib import Path

FIX = Path('/home/z/my-project/scripts')

def patch(fname, pairs):
    p = FIX / fname
    t = p.read_text('utf-8')
    n = 0
    for old, new in pairs:
        if old in t:
            t = t.replace(old, new)
            n += 1
        else:
            print(f'  !! NON TROUVÉ dans {fname}: {old[:60]}')
    p.write_text(t, 'utf-8')
    json.loads(t)  # sanity
    print(f'{fname}: {n}/{len(pairs)} remplacements')

# --- ent-a ---
patch('r881-ent-a.json', [
    ("Double ancrage : le Tashīl d’Ibn Juzayy comme ouvrage de base, les ouvrages-mères comme élargissement.",
     "Double ancrage : le Tashīl (التَّسْهِيل) d’Ibn Juzayy comme ouvrage de base, les ouvrages-mères comme élargissement."),
    ("puis la zakāt aux ayants droit d’al-Tawba (التوبة) 60",
     "puis la zakāt (زَكَاة) aux ayants droit d’al-Tawba (التوبة) 60"),
    ("Le commentaire identifie Luqmān,",
     "Le commentaire identifie Luqmān (لُقْمَانُ),"),
    ("avec les causes de révélation d’al-Wāḥidī.",
     "avec les causes de révélation d’al-Wāḥidī (الواحدي)."),
    ("l’exhortation de Luqmān à son fils",
     "l’exhortation de Luqmān (لُقْمَانُ) à son fils"),
    ("Luqmān : sage non prophète selon la majorité des exégètes.",
     "Luqmān (لُقْمَانُ) : sage non prophète selon la majorité des exégètes."),
    ("attesté par le hadith d’Abū Hurayra.",
     "attesté par le hadith d’Abū (أَبُو) Hurayra."),
    ("selon le Ṣaḥīḥ de Muslim.",
     "selon le Ṣaḥīḥ (صحيح) de Muslim."),
])

# --- ent-b ---
patch('r881-ent-b.json', [
    ("illustration d’al-Naḍr b. al-Ḥārith.",
     "illustration d’al-Naḍr (النَّضْر) b. al-Ḥārith (الحارث)."),
    ("et le singulier niʿma indique la multitude, avec le renvoi coranique du manuel.",
     "et le singulier niʿma (نعمة) indique la multitude, avec le renvoi coranique du manuel."),
    ("Niʿma au singulier : la multitude exprimée par un nom d’unité.",
     "Niʿma (نعمة) au singulier : la multitude exprimée par un nom d’unité."),
    ("L’article défini d’al-umūr : remise exhaustive des affaires à Dieu.",
     "L’article défini d’al-umūr (الأمور) : remise exhaustive des affaires à Dieu."),
    ("le sens apparent selon Ibn Abī Zayd, « Il a visé » selon d’autres, « istawlā » chez les Ashʿarites",
     "le sens apparent selon Ibn Abī (أَبِي) Zayd, « Il a visé » selon d’autres, « istawlā » (استولى) chez les Ashʿarites"),
])

# --- ent-c ---
patch('r881-ent-c.json', [
    ("L’enrichissement d’al-Shaʿrāwī, retouches : 19/11807, inverse l’argument",
     "L’enrichissement du Shaykh (الشيخ) al-Shaʿrāwī, retouches : 19/11807, inverse l’argument"),
    ("La mort, preuve à rebours de la véracité du Seigneur, selon al-Shaʿrāwī.",
     "La mort, preuve à rebours de la véracité du Seigneur, selon le Shaykh (الشيخ) al-Shaʿrāwī."),
    ("le hadith qudsī de ce qu’aucun œil n’a vu.",
     "le hadith qudsī (قُدْسِيّ) de ce qu’aucun œil n’a vu."),
    ("prière, zakāt, jeûne, pèlerinage.",
     "prière, zakāt (زَكَاة), jeûne, pèlerinage."),
    ("   {\"translit\": \"qurrat\", \"ar\": \"إع\", \"fr\": \"la réjouissance des yeux, récompense cachée des vertueux\"},",
     "   {\"translit\": \"al-Insān\", \"ar\": \"الْإِنْسَانُ\", \"fr\": \"sourate récitée à l’aurore du vendredi avec al-Sajda\"},"),
    ("   {\"translit\": \"al-jurz\", \"ar\": \"الأرض\", \"fr\": \"la terre desséchée où ne pousse aucune plante\"},",
     "   {\"translit\": \"al-ʿAnkabūt\", \"ar\": \"العنكبوت\", \"fr\": \"sourate citée sur les cités anéanties\"},"),
])

# --- ent-d ---
patch('r881-ent-d.json', [
    ("le Ṣaḥīḥ (صحيح) d’al-Bukhārī (الْبُخَارِيّ) d’après ʿAbd Allāh b. al-Zubayr : la délégation des Banū Tamīm, la dispute d’Abū Bakr et ʿUmar,",
     "le Ṣaḥīḥ (صحيح) d’al-Bukhārī (الْبُخَارِيّ) d’après ʿAbd Allāh b. al-Zubayr : la délégation des Banū (بَنُو) Tamīm (تميم), la dispute d’Abū (أَبُو) Bakr et ʿUmar (عمر),"),
    ("ne pas dire « ô Muḥammad » mais",
     "ne pas dire « ô Muḥammad » (مُحَمَّدٌ) mais"),
    ("entre les Baṣriens et les Kūfiens.",
     "entre les Baṣriens (البصري) et les Kūfiens (الكوفيون)."),
    ("Cause de révélation : délégation des Banū Tamīm, dispute d’Abū Bakr et ʿUmar.",
     "Cause de révélation : délégation des Banū (بَنُو) Tamīm (تميم), dispute d’Abū Bakr et ʿUmar."),
    ("dans le Muwaṭṭaʾ (المُوَطَّأ) de l’imām Mālik.",
     "dans le Muwaṭṭaʾ (المُوَطَّأ) de l’imām Mālik (مَالِك)."),
    ("Le hadith « Méfiez-vous du soupçon » des deux Shaykh (الشيخ) d’après Abū Hurayra,",
     "Le hadith « Méfiez-vous du soupçon » des deux Shaykh (الشيخ) d’après Abū (أَبُو) Hurayra,"),
    ("   {\"translit\": \"sadd\", \"ar\": \"الذرائع\", \"fr\": \"l’obstruction des prétextes déduite du verset\"},",
     "   {\"translit\": \"al-dharāʾiʿ\", \"ar\": \"الذرائع\", \"fr\": \"les prétextes dont l’obstruction est déduite\"},"),
])

# --- ent-e ---
patch('r881-ent-e.json', [
    ("pour percevoir la zakāt (زَكَاة), il les craignit",
     "pour percevoir la zakāt (زَكَاة), il les craignit"),
    ("   {\"translit\": \"shuʿūb\", \"ar\": \"شعب\", \"fr\": \"les nations, groupes d’hommes comme Mudar et Rabīʿa\"},",
     "   {\"translit\": \"Shuʿūban\", \"ar\": \"شعب\", \"fr\": \"les nations, groupes d’hommes comme Mudar et Rabīʿa\"},"),
    ("l’interrogation visant la réfutation. Le commentaire cite le hadith qudsī « Le fils d’Adam M’a traité de menteur »",
     "l’interrogation visant la réfutation. Le commentaire cite le hadith qudsī (قُدْسِيّ) « Le fils d’Adam M’a traité de menteur »"),
    ("Restitution plus aisée que l’inauguration ; hadith qudsī du traité de menteur.",
     "Restitution plus aisée que l’inauguration ; hadith qudsī (قُدْسِيّ) du traité de menteur."),
])

# --- ent-f ---
patch('r881-ent-f.json', [
    ("Enfer parlant : sens propre établi par le hadith d’Anas b. Mālik.",
     "Enfer parlant : sens propre établi par le hadith d’Anas b. Mālik (مَالِك)."),
    ("muṣḥaf (مُصْحَف) muḥammadien de la fondation Muḥammad VI",
     "muṣḥaf (مُصْحَف) muḥammadien de la fondation Muḥammad (مُحَمَّدٌ) VI"),
])
print('OK')
