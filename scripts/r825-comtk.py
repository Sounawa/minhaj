#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R825-f — commentaires v2 taqtit-tanawi-2, leçons livrées 500-507."""
import json, io, os

A = 'IA-1, tour R825c (11/12/2026)'
C = {}

C['pdf-mut23h30-500'] = {
    'auteur': A,
    'resume': "L’ouverture du manuel de tawqīt : la manẓūma ʿUmdat ahl ath-thabt de l’astronome al-ʿIlmī pose le double registre des méthodes — rapprochement contre vérification et certitude — avant la technique des tables.",
    'notes': [
        {'cible': 'Le double registre — « les méthodes sont nombreuses et les modes variés »',
         'note': "Le livre en fait un double registre puis un arbre récapitulatif : les méthodes se partagent entre ce qui tient du rapprochement et ce qui donne la vérification et la certitude — la leçon enseigne à classer chaque méthode avant de la calculer."},
        {'cible': 'La source — ʿUmdat ahl ath-thabt fī ʿilm al-awqāt wa-samt al-bayt',
         'note': "La manẓūma didactique de l’astronome Muḥammad al-ʿIlmī, glossée par son propre commentaire Ḥall al-ʿuqda : l’auteur commente lui-même son poème — la structure source + charḥ propre guide toute la série."},
        {'cible': 'La préparation finale — les questions annoncées',
         'note': "L’iʿdād répète son bandeau : les étapes de l’extraction de racine dans les travaux de calcul liés aux tables logarithmiques, ce à quoi multiplication et division aboutissent dans le calcul du logarithme — les deux questions dessinent la leçon 2."},
    ],
    'points': [
        "Deux registres de méthodes : rapprochement / vérification et certitude — classer avant de calculer.",
        "L’auteur commente sa propre manẓūma : Ḥall al-ʿuqda porte la glose.",
        "Le but du tawqīt : connaître les horaires des prières et l’azimut de la Qibla.",
    ],
}

C['pdf-mut23h30-501'] = {
    'auteur': A,
    'resume': "Les opérations arithmétiques sur les tables logarithmiques : l’extraction de racine posée pas à pas — la caractéristique négative donne la fraction décimale — et l’exemple appliqué du sinus de l’arc 30°.",
    'notes': [
        {'cible': 'L’exemple de la racine — 0,0834 → 0,2888',
         'note': "La leçon déroule le calcul : la caractéristique étant une unité négative, le nombre est une fraction décimale jointe à la virgule — 0,2888 — donc la racine du nombre 0,0834 est 0,2888 : la règle du signe de la caractéristique se lit sur l’exemple."},
        {'cible': 'L’exemple appliqué de la seconde partie — le sinus de l’arc 30°',
         'note': "L’imprimé porte « tu cherches la racine du sinus de l’arc 30° » : la leçon joint l’arithmétique des logarithmes à la matière du tawqīt — la racine du sinus sert les calculs d’horaires."},
        {'cible': 'L’extraction des contenus — baīnī et logarithme quinaire',
         'note': "L’istikhlāṣ demande : définir le baīnī (la caractéristique) et le logarithme quinaire à cinq décimales, expliquer la manière de manier la première puis la seconde partie, comparer les deux parties — la grille d’examen de la leçon est posée par elle-même."},
    ],
    'points': [
        "Caractéristique négative → fraction décimale : la règle du signe se lit sur 0,0834 → 0,2888.",
        "L’exemple appliqué joint le logarithme au sinus d’arc — la matière du tawqīt entre dans le calcul.",
        "Première et seconde parties des tables : manier puis comparer — la méthode de travail.",
    ],
}

C['pdf-mut23h30-502'] = {
    'auteur': A,
    'resume': "L’usage des logarithmes : la lecture de la table par la rencontre de la longueur et de la largeur — 3104 lu par (310) et (4) donnant 192 — et la fonction du nombre baīnī annoncée pour la leçon suivante.",
    'notes': [
        {'cible': 'La lecture de la table — « ce que la longueur et la largeur se rencontrent »',
         'note': "La leçon pose la règle de lecture : on entre avec (310) dans les nombres posés à la gauche des pages, avec le chiffre restant (4) au haut ou au bas de la table, on prend ce que la longueur et la largeur se rencontrent à l’intérieur — (192), avec le nombre baīnī : la table se manie par croisement."},
        {'cible': 'La préparation — la fonction du nombre baīnī',
         'note': "L’iʿdād demande : extraire de la manẓūma la fonction du nombre baīnī et sa nature, la manière de tenir compte du nombre baīnī, la règle de son traitement — la leçon 3 est déjà dessinée par les questions."},
    ],
    'points': [
        "La table se lit par croisement : nombre à la gauche, chiffre restant au haut ou au bas.",
        "La mantisse se complète par le baīnī — la fonction du nombre caractéristique annoncée.",
        "Le logarithme sert la multiplication et la division des calculs d’horaires.",
    ],
}

C['pdf-mut23h30-503'] = {
    'auteur': A,
    'resume': "Le nombre exprimé en toutes lettres (ʿadad bayānī) : la table du baīnī — zéro pour les unités, un pour les dizaines, deux pour les centaines — la règle de son usage avant le passage aux sinus.",
    'notes': [
        {'cible': 'La table du baīnī — la progression par puissances de dix',
         'note': "La leçon pose la table : le baīnī de 0,47712 est zéro ; de 1,47712 est un ; de 2,47712 est deux ; de 3,47712 est trois — si le nombre est des unités, des dizaines, des centaines, des milliers : la caractéristique compte les ordres de grandeur."},
        {'cible': 'La règle de l’usage du baīnī',
         'note': "Le baīnī se tient à part de la mantisse : on l’ajoute ou on le retranche selon l’opération — la leçon donne la règle de traitement qui gouverne toute la suite des calculs."},
        {'cible': 'La préparation — les sinus direct et inversé',
         'note': "L’iʿdād annonce : la définition du sinus direct (mabsūṭ) et inversé (mankūs), la règle de leur connaissance, la règle de l’extraction de l’arc à partir du sinus — la matière trigonométrique ouvre à la leçon suivante."},
    ],
    'points': [
        "Le baīnī compte les ordres de grandeur : unités → 0, dizaines → 1, centaines → 2, milliers → 3.",
        "Le baīnī se tient à part de la mantisse et se règle selon l’opération.",
        "La table des logarithmes travaille à cinq décimales (quinaire).",
    ],
}

C['pdf-mut23h30-504'] = {
    'auteur': A,
    'resume': "Le sinus direct (mabsūṭ) et inversé (mankūs) d’un arc et sa réciproque : la règle de conversion des degrés en minutes et secondes — « le zéro ne nuit pas » — et l’extraction de l’arc à partir du sinus.",
    'notes': [
        {'cible': 'La conversion des degrés — « six » au lieu de « soixante »',
         'note': "Le Nāẓim a exprimé « six » au lieu de « soixante » parce que le zéro ne nuit pas : puis tu composes ce qui reste, tu décales la dernière multiplication et tu la nommes minutes, et ainsi de suite pour les secondes — la règle de décalage expliquée par le texte même du poème."},
        {'cible': 'La réciproque — l’arc extrait du sinus',
         'note': "La leçon couvre les deux voies : du qaws au sinus, du sinus au qaws — la réciproque de la table double son usage pour les calculs d’horaires."},
        {'cible': 'La préparation — l’ombre (tangente)',
         'note': "L’iʿdād annonce : la définition de l’ombre directe (ẓill mabsūṭ) et inversée (mankūs), la règle de leur extraction à partir du qaws, la réciproque — la série trigonométrique s’enchîne par ses propres questions."},
    ],
    'points': [
        "Le zéro ne nuit pas : « six » tient lieu de « soixante » dans la règle de décalage.",
        "Deux voies symétriques : du qaws au sinus, du sinus au qaws.",
        "Le sinus se pose en degrés, minutes, secondes — le décalage à chaque étage.",
    ],
}

C['pdf-mut23h30-505'] = {
    'auteur': A,
    'resume': "L’ombre (tangente) directe et inversée d’un arc et sa réciproque : les six fragments du matn cités en gras, le vocabulaire des rangs des tables (ad-dafātiq) rattaché au baīnī, et les exemples appliqués d’extraction.",
    'notes': [
        {'cible': 'Le vocabulaire des rangs — ad-dafātiq',
         'note': "Le mot ad-dafātiq — « les rangs des tables » — rattache la leçon au vocabulaire du nombre baīnī de la quatrième leçon : la leçon enseigne la continuité du lexique technique entre les chapitres."},
        {'cible': 'Les six fragments cités en gras',
         'note': "Les six fragments cités en gras dans la prose sont consignés tels qu’imprimés : la garde du texte accompagne la matière — les fragments du matn portent la règle de l’extraction de l’ombre pour le qaws posé, directe ou inversée."},
        {'cible': 'La clôture du bloc — les activités des leçons 1 à 6',
         'note': "La préparation invite : « je révise mes leçons précédentes et je coopère avec mes amis pour réaliser les activités de valorisation et de consolidation » — le bloc d’activités suivant du livre couvre les leçons 1 à 6."},
    ],
    'points': [
        "Ẓill = la tangente : directe et inversée, avec sa réciproque.",
        "Ad-dafātiq — les rangs des tables : le lexique du baīnî se prolonge.",
        "Les fragments du matn consignés tels qu’imprimés — la règle portée par le texte.",
    ],
}

C['pdf-mut23h30-506'] = {
    'auteur': A,
    'resume': "Le bloc d’activités des leçons 1 à 6 : hors de la manẓūma, trois activités — lecture, tables et atelier du cercle aux points هـ et ي — qui consolident l’arithmétique des logarithmes et la trigonométrie posées.",
    'notes': [
        {'cible': 'Le slot hors manẓūma — « ce septième slot n’est pas un chapitre »',
         'note': "La leçon l’annonce elle-même : ce slot n’est pas un chapitre de la manẓūma ʿUmdat ahl ath-thabt — c’est le bloc pédagogique du manuel scolaire — la structure du livre scolaire et celle de la source sont distinguées."},
        {'cible': 'L’atelier du cercle — les points هـ et ي',
         'note': "L’atelier pose le cercle au diamètre horizontal ب-د, un point هـ sur la circonférence dans le quart supérieur droit, le rayon طهـ prolongé au-delà du centre jusqu’au point ي dans le quart inférieur gauche : la figure enseigne la lecture géométrique des sinus et des ombres."},
        {'cible': 'La fermeture du bloc — la préparation de la reprise',
         'note': "Le bloc se referme en préparant la leçon « le calcul du degré du soleil et sa distance à l’équinoxe le plus proche » qui commence à la page suivante de l’imprimé — la progression du manuel scolaire va par blocs."},
    ],
    'points': [
        "Le bloc d’activités est hors manẓūma : la distinction source / pédagogie assumée.",
        "Trois activités : lecture, tables, atelier du cercle — consolidation des leçons 1-6.",
        "L’atelier du cercle figure la géométrie des sinus et des ombres.",
    ],
}

C['pdf-mut23h30-507'] = {
    'auteur': A,
    'resume': "Le calcul du degré du soleil et de sa distance à l’équinoxe le plus proche : le tableau des mois agricoles et leurs noms consigné tel quel, à trois lignes et douze colonnes, lu de droite à gauche.",
    'notes': [
        {'cible': 'Le tableau des mois agricoles — جدول الشهور الفلاحية وأسموسها',
         'note': "Le titre est consigné tel qu’imprimé avec une réserve de consignation — lection naturelle أسماءها « et leurs noms » : la leçon documente la variante au lieu de la corriger."},
        {'cible': 'La lecture du tableau — trois lignes, douze colonnes',
         'note': "Le tableau, à trois lignes et douze colonnes, consigné tel quel — l’ordre de lecture du livre étant de droite à gauche, posé ici gauche-à-droite — donne pour chaque mois milādī le degré du soleil : la convention d’affichage est déclarée."},
        {'cible': 'Le chaînon vers la déclinaison',
         'note': "La leçon se referme sur le chaînon qui relie le calendrier au calcul des heures : le degré du soleil et sa distance à l’équinoxe sont connus, l’inclinaison partielle qui en découle sera extraite au prochain chapitre — la série des calculs d’horaires s’enchîne."},
    ],
    'points': [
        "Le degré du soleil se lit par mois dans le tableau des mois agricoles.",
        "La variante أسموسها/أسماءها consignée, non corrigée.",
        "Du degré à l’équinoxe vers la déclinaison partielle : le chaînon suivant annoncé.",
    ],
}

P = 'content/commentaires/taqtit-tanawi-2.json'
if os.path.exists(P):
    d = json.load(io.open(P, encoding='utf-8'))
else:
    d = {'livre': 'taqtit-tanawi-2', 'commentaires': {}}
cm = d.setdefault('commentaires', {})
if 'livre' not in d:
    d['livre'] = 'taqtit-tanawi-2'
added = 0
for did, entry in C.items():
    if did in cm:
        continue
    cm[did] = entry
    added += 1
json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'commentaires ajoutés : {added} — total taqtit-tanawi-2 : {len(cm)} (sur 8 leçons livrées)')
