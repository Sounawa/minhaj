#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R825-d — commentaires v2 tafsir-tanawi-1, lot B (leçons 13537-13616)."""
import json, io, os

A = 'IA-1, tour R825b (11/12/2026)'
C = {}

C['13537'] = {
    'auteur': A,
    'resume': "Versets 45-50 : le warning d’Allah aux mécréants confiants en leurs palais, l’information des associateurs sur les créatures humiliées — « n’ont-ils point vu ce qu’Allah a créé » — et la prosternation de toutes les créatures et leurs ombres.",
    'notes': [
        {'cible': 'Le warning — les créatures humiliées et soumises',
         'note': "La leçon expose le warning d’Allah : les créatures humiliées, soumises à leur Seigneur, dociles à Sa puissance — la soumission universelle contre l’insolence humaine."},
        {'cible': 'Les deux lectures — a-wa-lam taraw au tāʾ',
         'note': "La parole comporte deux visages : « N’ont-ils point vu » selon la lecture au tāʾ — la citation restaurée d’après le canon et vérifiée au cache coranique : la leçon enseigne la discipline des lectures au fil du passage."},
        {'cible': 'La prosternation des ombres matin et soir',
         'note': "Les ombres prosternées matin et soir — la leçon cite la lecture du texte d’ash-Shinqīṭī rendu par « au matin et au soir » : la nature entière se soumet — l’argument cosmique du passage."},
    ],
    'points': [
        "Les créatures humiliées et soumises : le warning contre la confiance insolente (v. 45-47).",
        "Deux visages du verset 48 : la lecture au tāʾ restaurée et vérifiée au cache.",
        "Les ombres prosternées matin et soir : la soumission universelle (v. 48-49).",
    ],
}

C['13547'] = {
    'auteur': A,
    'resume': "Versets 75-77 : la démonstration de l’égarement par la parabole de l’esclave possédé contre le Seigneur de la disposition, la démonstration de l’impuissance — « nul ne puise y retarder » — puis la création des cieux et la terre en vérité.",
    'notes': [
        {'cible': "La parabole de l'esclave possédé et du Seigneur de la disposition",
         'note': "La parabole oppose l’esclave possédé qui ne peut rien à Allah qui a la disposition sans que nul ne puisse y retarder : Ibn ʿAṭiyya dit que cette interprétation est la plus juste, car l’āya fait corps avec ce qui la précède et ce qui la suit — la clarification de l’affaire d’Allah et la réponse à l’affaire des idoles."},
        {'cible': "L'impuissance — « nul ne puise y retarder »",
         'note': "La deuxième section démontre l’impuissance des associants : la leçon relie la parabole au jugement — l’esclave et le maître ne se comparent point."},
        {'cible': "La création des cieux et de la terre en vérité",
         'note': "Le verset 77 : « Sois ! et elle fut » — la création en vérité et la fidélité à la promesse : la leçon ferme le passage sur la puissance et la parole divine."},
    ],
    'points': [
        "L’esclave possédé contre le Seigneur de la disposition : la parabole la plus juste selon Ibn ʿAṭiyya (v. 75).",
        "L’āya fait corps avec son contexte : la méthode de la cohérence du passage.",
        "« Sois ! et elle fut » : la création en vérité et la promesse tenue (v. 77).",
    ],
}

C['13576'] = {
    'auteur': A,
    'resume': "Versets 78-80 : la bienfaisance d’Allah — ouïe, yeux et cœurs donnés afin que vous soyez reconnaissants — la manifestation de la puissance dans la création et les moyens de perception chez l’homme.",
    'notes': [
        {'cible': "L'ouïe, les yeux et les cœurs — afin que vous soyez reconnaissants",
         'note': "« Il vous a donné l’ouïe, les yeux et les cœurs afin que vous soyez reconnaissants » : la leçon explique — Le remercier en utilisant Ses bienfaits pour ce pourquoi Il les a créés, acquitter Son adoration, s’aider de chaque membre pour Son obéissance : la reconnaissance définie par l’usage conforme."},
        {'cible': "Les moyens de perception chez l'homme",
         'note': "La leçon cite le tafsīr d’Ibn Jarīr aṭ-Ṭabarī : les langues différenciées des uns des autres — et demande d’indiquer l’importance des moyens de perception : la perception fonde l’adoration."},
    ],
    'points': [
        "Ouïe, yeux, cœurs : les instruments de la reconnaissance (v. 78).",
        "La reconnaissance = l’usage conforme des bienfaits.",
        "Les langues différenciées : la grâce du langage et de la perception (aṭ-Ṭabarī).",
    ],
}

C['13584'] = {
    'auteur': A,
    'resume': "Versets 81-85 : les manifestations de la grâce — abris, vêtements et armures — la négation par les associateurs de la résurrection, puis le warning d’Allah aux mécréants — « si tu pouvais voir quand ils seront placés devant leur Seigneur ».",
    'notes': [
        {'cible': "Les manifestations de la grâce — abris et vêtements",
         'note': "« Il vous a fait des abris de ce que vous possédez » : la leçon déroule les bienfaits — la nourriture, l’eau, la lumière et le navire au fil du passage — avec la citation restaurée d’après le canon (emplacement vide, perte OCR)."},
        {'cible': "Le laʿall exprime l'anticipation",
         'note': "Le laʿall exprime ici l’anticipation : l’anticipation de considérer ce qu’Il a étendu parmi les bienfaits afin que vous connaissiez le droit de Celui qui les a accordés — la leçon relève la portée du laʿall au-delà du simple espoir."},
        {'cible': "Le warning — « si tu pouvais voir »",
         'note': "Le warning d’Allah aux mécréants : « si tu pouvais voir quand ils seront placés devant leur Seigneur » — la leçon prépare la scène du Jour et demande d’extraire les conditions des associateurs au jour de la Résurrection et la finalité de la descente du Coran."},
    ],
    'points': [
        "Abris, vêtements, armures : la grâce matérielle versets 81-82.",
        "Le laʿall de l’anticipation : connaître le droit du Bienfaiteur.",
        "« Si tu pouvais voir » : la scène du Jour comme argument (v. 84-85).",
    ],
}

C['13585'] = {
    'auteur': A,
    'resume': "Versets 60-62 : Allah informe les associateurs de leur exemple mauvais — l’attribut d’Allah contre leurs attributs — la Sunna d’Allah du châtiment, puis l’attribution des filles à Allah alors qu’ils s’en affligeaient pour eux-mêmes.",
    'notes': [
        {'cible': "L'exemple mauvais — l'attribut d'Allah contre leurs attributs",
         'note': "« À Allah s’applique l’attribut suprême » : la leçon pose le contraste — l’attribut d’Allah contre les attributs des associateurs, avant le warning qui suit."},
        {'cible': "La Sunna d'Allah — « Si Allah s'en prenait aux gens pour leurs méfaits »",
         'note': "Après avoir qualifié leur acte de « jugement mauvais » et fait connaître leur croyance — ils ne croient pas en l’au-delà — Il suivit cela par le warning : « Si Allah s’en prenait aux gens pour leurs méfaits, Il ne laisserait sur elle aucune créature » — la Sunna du report et du châtiment."},
        {'cible': "L'attribution des filles alors qu'ils s'affligeaient",
         'note': "La troisième section expose la contradiction : attribuer à Allah ce qu’ils s’affligeaient de recevoir eux-mêmes — la leçon relie les versets 57-59 au verset 62 : la cohérence du passage sur les « filles d’Allah »."},
    ],
    'points': [
        "« L’attribut suprême » : le contraste fondateur (v. 60).",
        "La Sunna du report : le châtiment suspendu, la repentance ouverte (v. 61).",
        "La contradiction des associateurs : la fille honnie pour eux, fille pour Allah (v. 62).",
    ],
}

C['13586'] = {
    'auteur': A,
    'resume': "Versets 63-67 : les moyens du Satan dans la séduction, la limitation de la mission du Prophète ﷺ — « tu ne peux que leur transmettre » — puis la méditation sur les signes : le lait produit du sang et des excréments — « une preuve pour des gens qui raisonnent ».",
    'notes': [
        {'cible': "Les moyens du Satan dans la séduction",
         'note': "Le verset 63 : « Par Allah, des messagers venus avant toi ont été démentis — le Satan embellit leurs actes jusqu’à ce que la vérité leur apparût » : la leçon expose les moyens du Satan — l’embellissement des actes mauvais."},
        {'cible': "La limitation de la mission — « tu ne peux que leur transmettre »",
         'note': "La deuxième section limite la mission : le Prophète ﷺ ne peut que transmettre — la leçon relie les messagers antérieurs venus avec le même apport à la communauté."},
        {'cible': "Le lait — « une preuve pour des gens qui raisonnent »",
         'note': "Le verset 66 : du bétail vous buvez un lait au goût agréable, issu du milieu d’excréments et de sang — la leçon en tire la méditation sur le royaume d’Allah : le profit du verset ne s’obtient que par la réflexion et l’intelligence accordée à l’homme."},
    ],
    'points': [
        "Le Satan embellit les actes mauvais jusqu’à ce que la vérité apparût (v. 63).",
        "La mission limitée à la transmission : la responsabilité du messager définie (v. 35 déjà posée).",
        "Le lait issu de sang et d’excréments : la preuve pour ceux qui raisonnent (v. 66).",
    ],
}

C['13587'] = {
    'auteur': A,
    'resume': "Versets 68-70 : la belle œuvre d’Allah dans la création de l’abeille — « inspire à ton Seigneur pour l’abeille » — et la sagesse d’Allah dans la mortalité : la faiblesse, la force et la mort inscrites.",
    'notes': [
        {'cible': "L'inspiration à l'abeille — manger de tous les fruits",
         'note': "« Et ton Seigneur inspira à l’abeille » : ceci est de l’inspiration d’Allah pour l’abeille — qu’elle mange de tous les fruits, de leur doux et de leur amer, et parcoure les voies facilitées pour quêter les fruits et les fleurs : la leçon expose l’instinct comme législation divine."},
        {'cible': "La citation restaurée — perte OCR",
         'note': "La citation imprimée après l’appel est entièrement disparue dans la source numérisée, sans emplacement ni span subsistant — perte OCR : la note du traducteur consigne la perte — la garde du corpus préfère le vide honnête."},
        {'cible': "La mortalité — « de leur ventre sort un breuvage aux couleurs variées »",
         'note': "« De leur ventre sort un breuvage aux couleurs variées, où est un remède pour les gens » — puis la mortalité inscrite : la leçon relie la sagesse dans la création à la sagesse dans la mort."},
    ],
    'points': [
        "L’abeille inspirée : manger de tous les fruits, parcourir les voies facilitées (v. 68).",
        "Le miel — « où est un remède pour les gens » : la grâce médicinales (v. 69).",
        "La citation perdue à l’OCR : la perte consignée, le canon suivi sans invention.",
    ],
}

C['13588'] = {
    'auteur': A,
    'resume': "Versets 71-74 : la préférence d’Allah pour certains sur d’autres dans la subsistance, le rappel des grâces — et l’interdiction de faire des paraboles pour Allah : « ne faites pas de paraboles pour Allah ».",
    'notes': [
        {'cible': "La préférence d'Allah — la subsistance distribuée",
         'note': "« Allah a préféré les uns d’entre vous sur les autres dans la subsistance » : la leçon expose la distribution inégale comme test et sagesse — les preferés et les disfavoured se rejoignent dans l’épreuve."},
        {'cible': "Les rapports conjugaux et l'obligation ferme",
         'note': "« Comment prenez-vous cela alors que vous avez eu des rapports conjugaux avec elle, et qu’elle en a pris une obligation ferme ? » : la leçon relève l’argument de la fermeté de l’engagement contre la parabole des « partenaires »."},
        {'cible': "L'interdiction des paraboles pour Allah",
         'note': "« Ne faites pas de paraboles pour Allah » : la leçon ferme le passage — les paraboles indignes interdites, Allah sait ce que vous faites — et l’homme ne désire qu’aller au-delà de ce qu’il a déjà."},
    ],
    'points': [
        "La subsistance distribuée avec préférence : test et sagesse (v. 71).",
        "L’obligation ferme du mariage contre la parabole associante (v. 72).",
        "« Ne faites pas de paraboles pour Allah » : la clôture polémique (v. 74).",
    ],
}

C['13590'] = {
    'auteur': A,
    'resume': "Versets 86-89 : les scènes de l’état des associateurs le Jour — leurs dieux les désavouent — le témoignage des prophètes contre leurs communautés, et l’exposé de la sagesse de la comparaison des peuples.",
    'notes': [
        {'cible': "Les dieux désavouent leurs adorateurs",
         'note': "« Et ils ont attribué une part à Allah de ce qu’Il a créé » : la leçon évoque la scène du Jour — les dieux associés désavouent leurs adorateurs — l’isolement du tawḥīd rendu visible."},
        {'cible': "Le témoignage des prophètes contre leurs communautés",
         'note': "« Et ainsi Nous avons fait de vous une communauté du milieu pour que vous soyez témoins envers les gens » : la leçon expose le témoignage des prophètes contre leurs communautés — la fonction testimoniale de la communauté."},
        {'cible': "La sagesse de la comparaison des peuples",
         'note': "« Et ainsi Nous avons séparé les mécréants les uns des autres » — puis « Ce jour-là, ils suivront le Convocateur sans tortuosité » : la leçon expose la sagesse de la comparaison — la séparation des mécréants et le convoiement universel, avec la citation de as-Sajda 12 suivie telle quelle."},
    ],
    'points': [
        "Les dieux associés désavouent leurs adorateurs le Jour (v. 86).",
        "La communauté du milieu : témoin envers les gens, et le Prophète témoin sur elle (v. 89).",
        "« Ils suivront le Convocateur sans tortuosité » : la scène universelle (as-Sajda 12 citée).",
    ],
}

C['13596'] = {
    'auteur': A,
    'resume': "Verset 90 : « Allah ordonne la justice, la bienfaisance et le don aux proches, et Il interdit l’infamie, le blâmable et l’abus » — le verset-clé de la sourate : les trois ordres et les trois interdits déroulés.",
    'notes': [
        {'cible': "Les trois ordres — justice, bienfaisance, don aux proches",
         'note': "La leçon développe les trois qualités : la justice est l’équité et de donner le droit à son titulaire — Ibn ʿAṭiyya dit : « C’est d’accomplir tout ce qui est obligatoire » ; la bienfaisance dépasse la justice ; le don aux proches joint la grâce au lien de parenté."},
        {'cible': "Les trois interdits — l'infamie, le blâmable, l'abus",
         'note': "Le verset interdit en symétrie : l’infamie (faḥshāʾ), le blâmable (munkar), l’abus (baghy) — la leçon relie les interdits aux ordres : chaque interdit est l’ombre d’un ordre."},
        {'cible': "La place du verset — la base de la cohésion",
         'note': "La leçon rappelle la place du verset : la bienfaisance est la base de la cohésion entre les individus et les groupes — l’évaluation demande d’analyser les qualités du verset et sa place, appuyée par des textes sacrés connus."},
    ],
    'points': [
        "Trois ordres : justice (le droit à son titulaire), bienfaisance (au-delà du droit), don aux proches (grâce + lien).",
        "Trois interdits en symétrie : faḥshāʾ, munkar, baghy.",
        "Le verset 90 : le résumé éthique de la sourate des grâces.",
    ],
}

C['13616'] = {
    'auteur': A,
    'resume': "Versets 91-93 : l’obligation d’accomplir les engagements d’Allah, la mise en garde d’annuler les serments après leur affirmation, puis la loi divine d’épreuve — « s’il avait voulu, Il aurait fait de vous une seule communauté ».",
    'notes': [
        {'cible': "L'obligation d'accomplir les engagements",
         'note': "« Accomplissez l’engagement d’Allah quand vous vous engagez » : la leçon pose l’obligation du serment et l’exemple d’al-Aḥzāb 23 — les hommes qui furent sincères dans ce qu’ils promettaient à Allah, dont l’un périt et l’autre n’attendit pas, et Allah agréa la repentance de celui qui revenait."},
        {'cible': "La mise en garde d'annuler les serments",
         'note': "La deuxième section met en garde ceux qui étaient récemment entrés dans l’Islam de ne pas rompre l’engagement d’Allah : le discours du verset est général — accomplissez ce que vous avez promis — la leçon note la généralité du propos."},
        {'cible': "La loi d'épreuve — « Il aurait fait de vous une seule communauté »",
         'note': "« S’il avait voulu, Il aurait fait de vous une seule communauté, mais Il ne fait pas ce qu’Il veut » — la citation redoublée dans la source : la leçon expose la loi d’épreuve — la multiplicité des voies ne relâche point la charge."},
    ],
    'points': [
        "« Accomplissez l’engagement d’Allah » : le serment obligé, l’exemple d’al-Aḥzāb 23 (v. 91).",
        "La généralité du discours : la mise en garde vaut tous les engagés.",
        "La loi d’épreuve : la multiplicité des communautés ne relâche point la charge (v. 93).",
    ],
}

P = 'content/commentaires/tafsir-tanawi-1.json'
if os.path.exists(P):
    d = json.load(io.open(P, encoding='utf-8'))
else:
    d = {'livre': 'tafsir-tanawi-1', 'commentaires': {}}
cm = d.setdefault('commentaires', {})
if 'livre' not in d:
    d['livre'] = 'tafsir-tanawi-1'
added = 0
for did, entry in C.items():
    if did in cm:
        continue
    cm[did] = entry
    added += 1
json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'lot B ajouté : {added} — total tafsir-tanawi-1 : {len(cm)}')
