#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R825-c — commentaires v2 tafsir-tanawi-1, lot A (leçons 1-11)."""
import json, io, os

A = 'IA-1, tour R825b (11/12/2026)'
C = {}

C['12580'] = {
    'auteur': A,
    'resume': "La présentation du manuel : le tafsīr d’Ibn ʿAṭiyya (al-Muḥarrar al-wajīz) comme base, avec al-Qāsimī et al-Ālūsī en renfort, les compétences visées et la méthode d’écriture — la clef de lecture de tout le fil d’An-Naḥl.",
    'notes': [
        {'cible': 'La base — « L’éditeur concis dans l’interprétation du livre puissant »',
         'note': "Le manuel suit le tafsīr d’Ibn ʿAṭiyya (al-Muḥarrar al-wajīz), en prenant aussi Maḥāsin at-Taʾwīl d’al-Qāsimī et Rūḥ al-Maʿānī : la leçon apprend à identifier la source d’une glose — la base, puis les renforts."},
        {'cible': 'La liste des leçons du fil d’An-Naḥl',
         'note': "L’index des leçons (versets 1-4, 5-9, 10-14…) donne la carte de la sourate : l’élève sait toujours où se trouve le passage étudié dans le fil de 128 versets."},
        {'cible': 'La méthode d’écriture — les dictons confirmés',
         'note': "Le livre confirme les dictons les plus corrects ou les plus connus et façonne tous les textes coraniques et prophétiques pour surmonter les difficultés : la méthode annonce la règle de lecture — le texte façonné ne remplace pas la source, il la sert."},
    ],
    'points': [
        "Base : Ibn ʿAṭiyya (al-Muḥarrar al-wajīz) ; renforts : al-Qāsimī, al-Ālūsī.",
        "Le fil d’An-Naḥl couvre les 128 versets en leçons numérotées.",
        "Les dictons sont confirmés : les plus corrects ou les plus connus — jamais un inventaire brut.",
    ],
}

C['13372'] = {
    'auteur': A,
    'resume': "Versets 1-4 : l’ordre de Dieu n’attend point — « leur commande ne s’attarde point » — le châtiment menacé, la Science de Dieu qui couvre le manifeste et le caché, puis la grâce dans la création du bétail.",
    'notes': [
        {'cible': 'La nouvelle de l’Heure — « leur commande ne s’attarde point »',
         'note': "La leçon ouvre sur la promesse de l’Heure et l’impatience des mécréants : le Prophète ﷺ dit « Moi et l’Heure avons été envoyés comme ceux-ci » [Muslim] — la proximité annoncée éclaire le ton du verset."},
        {'cible': 'Les manifestations de la puissance — le bétail, les chevaux, les mulets, les ânes',
         'note': "Le verset 3-4 verse la création de l’homme d’une goutte puis voici ce qu’il dispute : la leçon en tire la grâce de Dieu dans les montures et le bétail — la matière de grâce ouvre la sourate dite « la sourate des grâces »."},
        {'cible': 'La Sunna de Dieu concernant la guidée et l’égarement',
         'note': "L’évaluation demande la Sunna de Dieu dans la guidée et l’égarement : les versets posent la règle — Dieu égare l’abusif après la preuve établie — matière du verset 36 à venir."},
    ],
    'points': [
        "« Leur commande ne s’attarde point » : l’Heure est proche — le hadith de l’envoi conjoint (Muslim).",
        "La création de l’homme et du bétail : la grâce avant la polémique.",
        "La Sunna de la guidée : Dieu égare l’abusif après la preuve.",
    ],
}

C['13387'] = {
    'auteur': A,
    'resume': "Versets 5-9 : la création du bétail pour la vie des hommes — réchauffement, nourriture, portage vers les contrées inaccessibles — la grâce d’Allah déroulée en trois sections jusqu’au retour vers la contrée sacrée.",
    'notes': [
        {'cible': 'La grâce d’Allah envers l’homme — réchauffement et nourriture',
         'note': "« Vous en tenez un réchauffement et nombre d’utilités » : la leçon déroule les utilités du bétail — vêtement, nourriture, ornement — la grâce matérielle avant la grâce spirituelle."},
        {'cible': 'Le portage — « ils portent vos fardeaux vers une contrée que vous n’atteindriez qu’à force de peiner »',
         'note': "Le verset 7 : les montures portent les fardeaux vers les contrées lointaines — « votre Seigneur est certes plein de sollicitude et de miséricorde » — la leçon relie la peine humaine à la sollicitude divine."},
        {'cible': 'La numérotation — « leçon 2 » du fil imprimé, « Leçon 4/32 » du badge',
         'note': "La page se présente comme leçon 2 du fil consacré au Naḥl ; le badge du livre compte depuis l’introduction — les deux numérotations coexistent : la note du traducteur l’éclaire pour la navigation."},
    ],
    'points': [
        "Réchauffement, nourriture, portage : les utilités du bétail versets 5-7.",
        "« Une contrée que vous n’atteindriez qu’à force de peiner » : la grâce répond à la faiblesse.",
        "Deux numérotations coexistent : fil imprimé et badge du livre — les suivre sans les confondre.",
    ],
}

C['13459'] = {
    'auteur': A,
    'resume': "Versets 10-14 : la pluie descendue, les fruits, la nuit et le jour, le soleil et la lune, la mer exploitée — Dieu a accordé à l’humanité les moyens de guidage sur terre — la bénédiction qui oblige.",
    'notes': [
        {'cible': 'La pluie et les fruits — raisins et dattes nommés',
         'note': "Ibn ʿAṭiyya relève pourquoi le raisin et la datte sont nommés : les plus nobles de ce qui pousse et les plus d’avantages — puis la généralisation « et des fruits d’autres » : la leçon enseigne la règle du nommé et du généralisé."},
        {'cible': 'L’exploitation de la nuit et du jour',
         'note': "Le sommeil, la recherche de la grâce, les navires creusés qui voguent : la mer et le temps mis au service de l’homme — la leçon relie les versets 12-14 à la même ligne de grâce."},
        {'cible': 'La bénédiction qui oblige',
         'note': "La bénédiction de Dieu oblige : la grâce reçue appelle la reconnaissance — la leçon tire des versets la condition des polythéistes qui nomment les grâces sans en reconnaître la source."},
    ],
    'points': [
        "Raisin et datte nommés : les plus nobles — la règle du nommé et du généralisé.",
        "Nuit, jour, soleil, lune, mer : tout mis au service de l’homme.",
        "La bénédiction oblige : la reconnaissance est le contrepoids de la grâce.",
    ],
}

C['13472'] = {
    'auteur': A,
    'resume': "Versets 15-23 : les montagnes plantées, les rivières et les routes comme voies de guidage, les étoiles par lesquelles on se guide, puis la preuve de la création — « Celui qui crée est-il semblable à celui qui ne crée point ? » — et l’état des associants.",
    'notes': [
        {'cible': 'Les rivières et les routes — voies de guidage',
         'note': "« Il a soumis des rivières et des routes afin que peut-être les hommes se guident » : la géographie au service de la direction — la leçon relie les montagnes fixes, les jalons et les étoiles en une seule ligne de guidage."},
        {'cible': 'La preuve de la création — « Celui qui crée est-il semblable à celui qui ne crée point ? »',
         'note': "La deuxième section établit la preuve auprès des gens par la preuve de la création : le verset 17 oppose le Créateur au non-créateur — la leçon en fait la clef polémique du passage."},
        {'cible': 'La glose de l’unicité — an-Naḥl 22',
         'note': "La parenthèse explicative du cache (« l’unicité d’Allah ») est conservée telle quelle : la note du traducteur rappelle la fidélité au cache — le verset 22 porte « votre Dieu est un Dieu unique »."},
        {'cible': 'L’exposé de l’état des associants',
         'note': "La quatrième section expose l’état des associants : leurs dieux ne créent rien tandis qu’ils sont créés — la leçon pose la comparaison comme méthode d’argumentation du Livre."},
    ],
    'points': [
        "Montagnes, rivières, routes, étoiles : la géographie du guidage versets 15-16.",
        "« Celui qui crée est-il semblable à celui qui ne crée point ? » — la clef polémique (v. 17).",
        "Les dieux des associants : créés, non créateurs — la comparaison qui réfute.",
    ],
}

C['13478'] = {
    'auteur': A,
    'resume': "Versets 24-29 : la suspicion des mécréants — « fables des anciens » — le récit d’al-Naḍr b. al-Ḥārith et de Kalīla wa-Dimna, le châtiment des nations antérieures — « Allah attaqua les bases mêmes de leur bâtisse » — et l’état des mécréants au moment de la mort.",
    'notes': [
        {'cible': 'La suspicion — « fables des anciens »',
         'note': "La glose dit que la récitation des Mecquois est « empruntée aux livres des générations passées » : le récit d’al-Naḍr b. al-Ḥārith et de Kalīla wa-Dimna illustre précisément l’accusation — la leçon ancre la polémique dans son événement historique."},
        {'cible': 'Le châtiment — « Allah attaqua les bases mêmes de leur bâtisse »',
         'note': "Le verset 26 vise la totalité de ceux qui ont mécré parmi les nations antérieures : le châtiment descendit sur eux — la leçon relève la restauration de l’ouverture du verset (emplacement vide, perte OCR), rendue d’après le canon."},
        {'cible': 'L’état des mécréants au moment de la mort',
         'note': "La troisième section expose les anges frappant le visage et le dos des mécréants à la mort : « goûtez le châtiment de l’opprobre » — la leçon relie la mort, les anges et le châtiment en une seule scène."},
    ],
    'points': [
        "« Fables des anciens » : l’accusation d’al-Naḍr b. al-Ḥārith et de Kalīla wa-Dimna.",
        "« Les bases mêmes de leur bâtisse » : le châtiment des nations antérieures (v. 26).",
        "La mort des mécréants : les anges frappent visage et dos — la scène du verset 28.",
    ],
}

C['13494'] = {
    'auteur': A,
    'resume': "Versets 30-35 : la demeure dernière des pieux — jardins sous lesquels coulent les rivières — la récompense dans ce monde et l’au-delà, la fête de Dieu pour les incrédulants, puis le débat des polythéistes sur la résurrection.",
    'notes': [
        {'cible': 'La condition des pieux — la demeure dernière',
         'note': "« Ceux qui font le bien auront le meilleur et un surcroît » : la leçon explique la récompense double — le bien dans ce monde et le bonheur dans l’au-delà — le hadith d’Anas appuie : Dieu ne fait pas de tort au croyant."},
        {'cible': 'La fête de Dieu pour les incrédulants',
         'note': "La troisième section montre la dérision divine des mécréants : la leçon relie la promesse aux pieux et la dérision aux mécréants — les deux versets 30-33 se lisent par contraste."},
        {'cible': 'Le débat sur la résurrection',
         'note': "Les polythéistes demandent quand la promesse s’accomplit : la leçon prépare la réponse du verset 36-40 — la fonction des prophètes et des messagers annoncée pour la leçon suivante."},
    ],
    'points': [
        "« Le meilleur et un surcroît » : la double récompense du croyant (v. 30).",
        "Le hadith d’Anas : Dieu ne fait pas de tort au croyant.",
        "La promesse posée, la dérision rendue : les versets 30-33 par contraste.",
    ],
}

C['13508'] = {
    'auteur': A,
    'resume': "Versets 36-40 : la fonction des prophètes et des messagers — « Nous avons envoyé dans chaque communauté un messager » — le déni des associants de la résurrection, et l’établissement de la capacité — la réponse du serment.",
    'notes': [
        {'cible': 'La fonction des prophètes — l’envoi dans chaque communauté',
         'note': "« Nous avons envoyé dans chaque communauté un messager : servez Allah et évitez le tāghūt » : la leçon expose la fonction universelle de la prophétie — le double contenu de tout appel."},
        {'cible': 'Le serment du mécréant et la descente du verset',
         'note': "Un mécréant prêta serment, s’efforçant dans son serment, qu’Allah ne ressusciterait personne après la mort — le verset descendit pour cela : la leçon relie l’occasion de révélation à la réponse « Bien au contraire ! »."},
        {'cible': 'Le commentaire du serment — les deux masdars',
         'note': "Le commentaire s’appuie sur les deux masdars explicites du verset — le comble et les serments : la note du traducteur rappelle que l’identification des citations suit l’ordre des gloses subsistantes de l’imprimé."},
    ],
    'points': [
        "« Dans chaque communauté un messager » : l’universalité de l’appel — servir Allah, éviter le tāghūt.",
        "Le serment du mécréant : l’occasion de la réponse coranique.",
        "Les deux masdars (le comble, les serments) portent le commentaire.",
    ],
}

C['13518'] = {
    'auteur': A,
    'resume': "Versets 51-56 : l’interdiction du shirk — « ne prenez point deux dieux » — Allah seul objet de la crainte et de l’espérance, puis le forgé des associants en attribuant des filles à Allah.",
    'notes': [
        {'cible': 'L’interdiction du shirk — « ne prenez point deux dieux »',
         'note': "« Il n’est qu’un Dieu unique : Me craignez donc » — la leçon déroule la preuve : après que vous avez su que le dieu du monde est un, et que tout ce qui est autre que Lui a besoin de Lui dans son existence et sa subsistance, comment serait-il pensable qu’un homme éprouve désir ou crainte envers autre que Lui ?"},
        {'cible': 'Allah seul objet de la crainte et de l’espérance',
         'note': "Le verset 53 : « Lui seul possède les grâces et Lui seul possède la récompense » — la leçon relie le bénéfice et le mal à leur unique source : la doctrine du tawḥīd posée en trois versets."},
        {'cible': 'Le forgé des associants — les filles d’Allah',
         'note': "La troisième section expose le forgé : prétendre que les anges seraient les filles d’Allah — la leçon annonce la réfutation détaillée à la leçon suivante (versets 57-59)."},
    ],
    'points': [
        "« Ne prenez point deux dieux » : l’unicité déroulée par la dépendance universelle (v. 51).",
        "Le bénéfice et le mal tiennent à Allah seul (v. 53).",
        "Les « filles d’Allah » : le forgé des associants — réfutation à la leçon suivante.",
    ],
}

C['13519'] = {
    'auteur': A,
    'resume': "Versets 57-59 : la sanctification d’Allah contre l’attribution d’une descendance, l’exposé de la situation des gens de l’ignorance à la naissance d’une fille — la nouvelle funeste enfouie dans la poussière.",
    'notes': [
        {'cible': 'La sanctification d’Allah — l’attribution d’une descendance contredit',
         'note': "La première voie de la réponse : attribuer une descendance à Allah contredit la nécessité de son existence — la leçon pose la réfutation rationnelle avant l’exposé des mœurs."},
        {'cible': 'La situation des gens de l’ignorance à la naissance d’une fille',
         'note': "« Quand la naissance d’une fille est annoncée à l’un d’eux, son visage s’assombrit » — la nouvelle funeste : il s’enfouit dans la poussière — la leçon expose la cruauté de l’ignorance contre la grâce du Livre."},
        {'cible': 'Les notes du traducteur — at-Takwīr 8 et la glose orpheline',
         'note': "Le verset 8 d’at-Takwīr, s’inscrivant dans la continuation du verset 7, a vu son initiale portée en majuscule ; la glose orpheline « le chagrin, l’opprobre et la pudeur mauvais » rendue d’après le texte imprimé tel quel — les notes rappellent la discipline de transcription."},
    ],
    'points': [
        "Deux voies de réfutation : la descendance contredit la nécessité de l’existence divine.",
        "La naissance d’une fille dans l’ignorance : visage assombri, enfouissement — la cruauté dénoncée (v. 58-59).",
        "Les notes du traducteur documentent la transcription : majuscule portée, glose orpheline tenue.",
    ],
}

C['13527'] = {
    'auteur': A,
    'resume': "Versets 41-44 : la récompense des émigrants — la belle demeure d’ici-bas et la demeure de l’au-delà — certaines des qualités des émigrants, et l’humanité du Prophète ﷺ — « Nous ne t’avons envoyé que comme annonciateur et avertisseur ».",
    'notes': [
        {'cible': 'La récompense des émigrants — la belle demeure',
         'note': "« Ceux qui émigrent pour Allah après avoir subi l’injustice, Nous leur donnerons une belle demeure dans la vie d’ici-bas » : le traducteur rend ḥasana par « une belle demeure où réside leur gloire » — la glose des mots éclaire le terme coranique."},
        {'cible': 'Le hadith — « Entrave-la, puis place ta confiance »',
         'note': "La leçon répartit les gens en degrés sur la confiance : celui qui en fait la méthode de sa vie — licite tant qu’il ne se jette pas dans la ruine ; celui qui place sa confiance tout en activant les moyens — conforme au hadith « Entrave-la, puis place ta confiance » ; sa chaîne d’attribution est signalée au compte des irrégularités."},
        {'cible': 'L’humanité du Prophète ﷺ — annonciateur et avertisseur',
         'note': "« Nous ne t’avons envoyé que comme annonciateur et avertisseur » : l’une des qualités du Prophète ﷺ — la leçon relie l’émigration récompensée et l’humanité du messager en un seul passage."},
    ],
    'points': [
        "Ḥasana : la belle demeure d’ici-bas pour les émigrés lésés (v. 41).",
        "La confiance en Allah se répartit en degrés : méthode de vie, ou confiance avec les moyens — « Entrave-la, puis place ta confiance ».",
        "L’humanité du Prophète ﷺ : annonciateur et avertisseur (v. 44).",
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
print(f'lot A ajouté : {added} — total tafsir-tanawi-1 : {len(cm)}')
