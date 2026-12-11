#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R825-e — commentaires v2 tafsir-tanawi-1, lot C (leçons 13627-13663)."""
import json, io, os

A = 'IA-1, tour R825b (11/12/2026)'
C = {}

C['13627'] = {
    'auteur': A,
    'resume': "Versets 94-97 : l’avertissement contre l’échange du pacte d’Allah contre peu, le salaire pour l’accomplissement — « agis juste, l’accomplissement est certes de ce qu’Allah recommande » — puis la promesse aux gens de la foi et l’âme assurée.",
    'notes': [
        {'cible': "L'échange du pacte contre peu",
         'note': "« Ne prenez pas, en contrepartie de la rupture du pacte, une compensation médiocre du bas monde » : la leçon rapporte le cas d’un groupe de ceux qui s’étaient soumis à la Mecque — le démon leur enjoliva de rompre ce par quoi ils avaient prêté allégeance au messager d’Allah ﷺ sous le coup de la détresse — l’avertissement a son événement."},
        {'cible': "Le salaire de l'accomplissement — « agis juste »",
         'note': "« Agis juste, l’accomplissement est certes de ce qu’Allah recommande » : la leçon déroule le salaire d’Allah pour l’accomplissement — le verset 97 relie le juste acte à la vie bonne : « quiconque agit juste, homme ou femme, croyant — Nous lui ferons vivre une vie bonne »."},
        {'cible': "L'âme assurée — la promesse aux gens de la foi",
         'note': "La troisième section porte la promesse : « à ceux qui ont cru et fait les œuvres justes, la vie bonne » et « quiconque agit injuste, Allah ne le ressuscite point » — la leçon commente au long la vie bonne et ses divergences d’interprétation ; l’identification du tronçon restauré reste soumise à caution — identification signalée comme telle."},
    ],
    'points': [
        "L’allégeance rompue sous détresse : l’avertissement du verset 94 a son événement.",
        "« Agis juste » : la vie bonne promise au croyant juste, homme ou femme (v. 97).",
        "Le commenté au long de la vie bonne : ses divergences d’interprétation rendues.",
    ],
}

C['13631'] = {
    'auteur': A,
    'resume': "Versets 98-103 : l’ordre de rechercher la protection contre le Satan lors de la récitation, la sagesse de la descente du Coran en paroles claires, puis la réfutation de la prétention que quelqu’un d’autre que Dieu l’ait apporté.",
    'notes': [
        {'cible': "La protection — « quand tu récites le Coran, recherche la protection d'Allah »",
         'note': "Le verset 98 ordonne la recherche de la protection contre le Satan le maudit lors de la récitation : la leçon pose la convenance avant la lecture — l’ordre précède les versets de la révélation."},
        {'cible': "La descente en paroles claires",
         'note': "« Nul ne l’apporte que Satan, homme criminel » — le verset 103 répond d’avance : la leçon relie la clarté de la langue arabe au démenti des prétentions — « un Coran arabe, sans tortuosité, afin que vous vous gardiez »."},
        {'cible': "Les trois sens du waḥy",
         'note': "Les trois āyāt de l’exploitation portent les TROIS sens du waḥy : l’inspiration aux abeilles, la révélation à la mère de Moïse, le signe fait au peuple de Zakariyyā — restituées d’après leurs étiquettes, dont deux tranchées : la leçon enseigne l’acception multiple du terme waḥy."},
        {'cible': "Les deux camps — « Satan n'a autorité que sur ceux qui le suivent »",
         'note': "L’āya du second groupe : « Satan n’a autorité que sur ceux qui le suivent et qui deviennent associateurs à cause de lui » — citation restaurée d’après le canon, l’emplacement imprimé vide (perte OCR) : la leçon sépare les deux camps par l’autorité du Satan."},
    ],
    'points': [
        "La protection cherchée avant la récitation : la convenance du lecteur (v. 98).",
        "« Un Coran arabe sans tortuosité » : la clarté réfute la prétention (v. 103).",
        "Waḥy à trois sens : inspiration aux abeilles, révélation à la mère de Moïse, signe à Zakariyyā.",
        "L’autorité du Satan bornée à ses suiveurs (v. 100).",
    ],
}

C['13636'] = {
    'auteur': A,
    'resume': "Versets 104-109 : le sort de ceux qui démentent les signes, le jugement de celui que l’on contraint sans déloyauté, la fin de l’apostasie de la religion après la foi — « sur eux se renverse la colère d’Allah » — et l’état des apostats en ce bas monde.",
    'notes': [
        {'cible': "Les démenteurs du Livre — « des paroles d'humains »",
         'note': "La leçon expose ceux qui ont méconnu le Messager ﷺ et proféré les propos les plus divers — le dépeignant comme forgeur de mensonge, le Livre comme paroles d’humains : la menace la plus redoutable suit — l’exposé de l’état de ces gens."},
        {'cible': "Le contraint sans déloyauté — « hors celui qu'on contraint »",
         'note': "« Hors celui qu’on contraint sans déloyauté dans son cœur » : la leçon pose la règle de la contrainte et son exception — la fin de l’apostasie de la religion après la foi réservée au contraint."},
        {'cible': "Le span erroné tranché — non coranique",
         'note': "La citation portée « NON coranique » d’après la lettre du Muḥarrar, signalée à son emplacement ; le span erroné « an-Nisāʾ : 170 » tranché au Muḥarrar lui-même ET au cache coranique — l’écart signalé en note, jamais corrigé dans le sens d’une lecture canonique inventée : la discipline de la leçon en matière de citation."},
    ],
    'points': [
        "« Des paroles d’humains » : la calomnie sur le Livre et sa réponse (v. 103-104).",
        "La contrainte sans déloyauté : l’exception à la fin de l’apostasie (v. 106).",
        "Les citations tranchées au Muḥarrar et au cache : l’écart signalé, jamais inventé.",
    ],
}

C['13639'] = {
    'auteur': A,
    'resume': "Versets 110-114 : Allah accepte le repentir de ceux qui s’étaient ensuivis, l’exposé de la justice d’Allah au Jour — « où pleine rétribution sera donnée à chaque âme » — la Sunna immuable des changements, puis l’ordre de manger de la subsistance licite et bonne.",
    'notes': [
        {'cible': "L'acceptation du repentir — « ceux qui s'étaient ensuivis »",
         'note': "« Puis votre Seigneur, pour ceux qui avaient été lésés puis s’étaient ensuivis et fait effort — votre Seigneur après cela est certes Pardonneur et Miséricordieux » : la leçon ouvre la section finale de la sourate par le repentir des émigrants."},
        {'cible': "La rétribution — « où pleine rétribution sera donnée à chaque âme »",
         'note': "Le verset 111 : les membres, les messagers et autre encore témoignent contre eux selon les groupes — alors ils ne parlent plus, et la permission ne leur est pas donnée de s’excuser : la leçon expose la justice du Jour — la rétribution pleine de ce qu’ils œuvraient."},
        {'cible': "L'ordre de la subsistance licite et bonne",
         'note': "« Mangez de ce qu’Allah vous a donné comme subsistance, licite et bonne » : la leçon relie la gratitude au licite — la Sunna immuable d’Allah en les changements annonce la capacité du voyage et les grâces versées : « et où vous trouverez mer, vous pourrez en extraire la bonté »."},
        {'cible': "Les citations vérifiées — aucun écart cette leçon",
         'note': "Toutes les citations vérifiées au cache et suivies telles quels — aucun écart signalé cette leçon ; l’hégire vers l’Abyssinie dite « fuyant avec sa religion la tentation » selon la lettre imprimée : la leçon consigne aussi la coquille de restitution corrigée (« hégile » → « hégire »)."},
    ],
    'points': [
        "Le repentir des lésés : « votre Seigneur après cela est Pardonneur et Miséricordieux » (v. 110).",
        "La justice du Jour : témoins, silence des coupables, rétribution pleine (v. 111).",
        "La subsistance licite et bonne : la gratitude par le licite (v. 114).",
        "Aucun écart de citation cette leçon — les vérifications au cache toutes conformes.",
    ],
}

C['13647'] = {
    'auteur': A,
    'resume': "Versets 115-119 : l’exposé par Allah de l’interdit de la bête morte, du sang, de la chair de porc — et la fin du licite et de l’interdit selon la passion — « ne dites pas pour ce que décrivent vos langues mensonge : ceci est licite ».",
    'notes': [
        {'cible': "L'interdit posé — la bête morte, le sang, le porc",
         'note': "« Ce qui est mort, le sang, la chair de porc et ce sur quoi on a invoqué autre qu’Allah » : la leçon expose la liste des interdits et le pardon pour le contraint — « qui est contraint sans désirer ni transgresser, Allah est Pardonneur »."},
        {'cible': "La licéité conditionnée par la contrainte",
         'note': "La licéité ici est conditionnée par la contrainte — c’est sur cette base que se tient le pardon d’Allah au contraint : la leçon sépare le licite par essence du licite par nécessité."},
        {'cible': "La fin du licite selon la passion — « ne dites pas mensonge »",
         'note': "« Et ne dites pas, pour ce que décrivent vos langues mensonge : ceci est licite et cela est interdit » : la leçon pose la fin de l’interdit inventé — mentir sur Allah en interdisant le licite — la borne de toute législation humaine."},
        {'cible': "Les arbitrages de restitution de cette leçon",
         'note': "Les spans consignés ; la citation de la ḥanīfiyya restituée selon la logique de la question imprimée ; la date de la fente liminaire rendue pour information sans figer la leçon ; le span de Luqmān portant un point final suivi tel quel : la leçon documente sa propre restitution au fil du passage."},
    ],
    'points': [
        "Les interdits posés : bête morte, sang, porc, l’invocation d’autre qu’Allah (v. 115).",
        "Le contraint sans désir ni transgression : le pardon fondé sur la contrainte.",
        "« Ceci est licite » dit en mensonge : la borne de la législation humaine (v. 116).",
        "La restitution documentée : chaque arbitrage de la leçon signalé.",
    ],
}

C['13653'] = {
    'auteur': A,
    'resume': "Versets 120-124 : les qualités d’Ibrāhīm — « Ibrāhīm était une communauté obéissante à Allah, un ḥanīf » — la révélation d’Allah à Son messager, la falsification par les Gens du Livre, puis le Sabbat imposé aux divergents.",
    'notes': [
        {'cible': "Ibrāhīm, une communauté obéissante — un ḥanīf",
         'note': "« Ibrāhīm était une communauté obéissante à Allah, un ḥanīf — il n’était point parmi les associateurs » : la leçon expose les qualités du père des prophètes — la gratitude de ses grâces et la voie de la droiture."},
        {'cible': "Le tronçon restauré — la glose imprimée commente",
         'note': "L’emplacement imprimé vide — perte OCR ; le tronçon retenu est celui que la glose imprimée du manuel commente : « Nous lui donnâmes tout bien, et fîmes pour lui un beau souvenir parmi les gens, et exauçâmes son invocation lorsqu’il invoqua son Seigneur » — la méthode de restauration par la glose."},
        {'cible': "La falsification par les Gens du Livre et le Sabbat",
         'note': "La troisième section expose la falsification : les Gens du Livre qui altérèrent la parole d’Allah après sa position — puis le Sabbat imposé à ceux qui divergèrent : « nous ne l’imposâmes qu’à ceux qui divergèrent à son sujet » — la leçon relie Ibrāhīm, les Gens du Livre et le Sabbat en une chaîne d’histoire sainte."},
        {'cible': "Les spans de référence — formes mixtes suivies",
         'note': "Les spans portant des formes mixtes d’espacement autour des deux-points — « ach-Shuʿarāʾ : 83 » avec espace, « an-Najm : 36 » sans espace, « Āl ʿImrān 66 » sans deux-points — suivis tels quels dans leur tranchage : la convention du fil."},
    ],
    'points': [
        "Ibrāhīm : communauté obéissante, ḥanīf, hors des associateurs (v. 120).",
        "La restauration par la glose : l’emplacement vide se restaure par ce que la glose commente.",
        "La falsification et le Sabbat : les Gens du Livre et ceux qui divergèrent (v. 124).",
        "Les spans mixtes suivis tels quels : la convention de tranchage du fil.",
    ],
}

C['13657'] = {
    'auteur': A,
    'resume': "Versets 125-128, clôture de la sourate : les convenances de l’appel à Allah — « appelle vers la voie de ton Seigneur avec la sagesse et la belle exhortation » — et la vertu du pardon et de l’endurance — « récompense par ce qui est le meilleur du châtiment ».",
    'notes': [
        {'cible': "Les convenances de l'appel — la sagesse et la belle exhortation",
         'note': "« Appelle vers la voie de ton Seigneur avec la sagesse et la belle exhortation, et dispute avec eux de la meilleure façon » : la leçon déroule les trois registres de l’appel — la sagesse pour les savants, la belle exhortation pour les gens de désir, la dispute de la meilleure façon pour les débattants."},
        {'cible': "La descendue de l'āya — la mutilation de Ḥamza au jour d'Uḥud",
         'note': "Ibn ʿAṭiyya dit : cette āya et ce qui la suit sont médinoises, descendues au sujet de la mutilation de Ḥamza, qu’Allah l’agrée, au jour d’Uḥud — l’occasion de révélation ancre la vertu du pardon dans un événement cruel."},
        {'cible': "Le droit à l'un des deux choix — châtiment ou pardon",
         'note': "L’āya montre que quiconque est exposé à l’injustice et au tort a le droit à l’un des deux choix : exiger la punition proportionnée, ou renoncer, pardonner et passer outre — « récompense par ce qui est le meilleur du châtiment » : la leçon pose les deux voies du lésé."},
        {'cible': "La clôture de la sourate — « Allah est avec eux »",
         'note': "« Allah est avec ceux qui se gardent et ceux qui font le bien » : la clôture de la sourate des grâces — l’assistance divine aux gens du ḥusn — la leçon ferme le fil d’An-Naḥl par la promesse."},
    ],
    'points': [
        "Trois registres de l’appel : sagesse, belle exhortation, dispute de la meilleure façon (v. 125).",
        "La descente au sujet de la mutilation de Ḥamza (Uḥud) : l’occasion du pardon.",
        "Deux choix du lésé : la punition proportionnée ou le pardon — la récompense du meilleur.",
        "La sourate se clôt : « Allah est avec ceux qui se gardent et font le bien » (v. 128).",
    ],
}

C['13662'] = {
    'auteur': A,
    'resume': "L’index des figures citées du livre de tafsīr : de Muḥammad ﷺ aux compagnons, aux Successeurs et aux savants — la géographie du tafsīr de Médine à Grenade, et la double dénomination des grands figures.",
    'notes': [
        {'cible': "La notice d'ʿAbd Allāh b. ʿAbbās et sa bénédiction",
         'note': "L’index rapporte l’invocation du Prophète ﷺ en sa faveur : « Ô Allah, multiplie son bien et sa descendance, et bénis-le en ce que Tu lui as donné » — et Allah le bénit en le bien et la descendance ; il mourut en l’an 93 de l’Hégire : la notice joint la grâce et la biographie."},
        {'cible': "La notice d'ʿUmar b. ʿAbd al-ʿAzīz",
         'note': "ʿUmar b. ʿAbd al-ʿAzīz b. Marwān — Abū Ḥafṣ : la notice de l’imām des gouvernants figure dans l’index du tafsīr — la chaîne des figures dépasse les exégètes."},
        {'cible': "La géographie du tafsīr — de Médine à Grenade",
         'note': "De Médine à Kūfa, de Baṣra à Grenade, de Cordoue à Damas, du Caire à Tunis : l’index déroule l’histoire du tafsīr entière — l’ancrage andalou d’Ibn ʿAṭiyya s’y lit."},
        {'cible': "La double dénomination — Ibn ʿAbbās, al-Ḥasan al-Baṣrī",
         'note': "La double dénomination du « savant de la Communauté » — Ibn ʿAbbās en son absolu, al-Ḥasan al-Baṣrī « en son temps » : la leçon dit seule l’échelle des deux figures — la désignation mesure la grandeur."},
    ],
    'points': [
        "L’invocation du Prophète ﷺ pour Ibn ʿAbbās : bien et descendance multipliés.",
        "La géographie du tafsīr : Médine, Kūfa, Baṣra, Grenade, Cordoue, Damas, Le Caire, Tunis.",
        "« Savant de la Communauté » : absolu pour Ibn ʿAbbās, « en son temps » pour al-Ḥasan al-Baṣrī.",
    ],
}

C['13663'] = {
    'auteur': A,
    'resume': "L’index des sources et références du livre de tafsīr : le Coran de Warch en tête, les Sunan et les tafsīr classiques, les éditions contemporaines — l’ancrage nord-africain du manuel et l’ouverture de sa bibliographie.",
    'notes': [
        {'cible': "La récitation de Warch en tête",
         'note': "La récitation maghrébine de Warch figure dans l’index : la lecture coranique du manuel est celle de l’Afrique du Nord — la source première de tout tafsīr."},
        {'cible': "Les sources rapportées — as-Suyūṭī, Ibn Māja",
         'note': "Ad-Durr al-manthūr fī t-tafsīr bi-l-maʿthūr de l’imām Jalāl ad-Dīn as-Suyūṭī (mort en 911 H), édité à Dār al-Fikr — Beyrouth ; Sunan Ibn Māja d’Ibn Māja, Abū ʿAbd Allāh Muḥammad b. Yazīd al-Qazwīnī — Māja étant le nom de son père : la leçon détaille auteur, éditeur et maison d’édition."},
        {'cible': "La double datation et les maisons d'édition",
         'note': "La double datation Hégire / ère chrétienne, les maisons d’édition de Beyrouth, du Caire, d’Alep, de Riyad et de Tunis : l’index dit de part en part l’ancrage nord-africain du manuel et l’ouverture de sa bibliographie aux éditions contemporaines."},
    ],
    'points': [
        "Warch en tête : la récitation maghrébine du manuel.",
        "Les sources détaillées : auteur, mort, éditeur, maison d’édition, tirage.",
        "La double datation Hégire / ère chrétienne : la bibliographie contemporaine assumée.",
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
print(f'lot C ajouté : {added} — total tafsir-tanawi-1 : {len(cm)}')
