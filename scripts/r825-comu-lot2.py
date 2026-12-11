#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R825-b — commentaires v2 usul-fiqh-tanawi-1, lot 2 (leçons 10-18)."""
import json, io, os

A = 'IA-1, tour R825 (11/12/2026)'
C = {}

C['pdf-mut23h3d-10'] = {
    'auteur': A,
    'resume': "Les deux notions maîtresses du changement de sens : la ḥaqīqa et ses trois espèces, le maǧāz et ses conditions, le retour de chacun dans l’usage et dans la Loi, puis le débat du sens propre légal.",
    'notes': [
        {'cible': 'Le sens propre et ses trois espèces',
         'note': "La ḥaqīqa se dit en trois lieux : la langue, l’usage coutumier, la Loi — le même mot change de rang selon la terre où il tombe. La leçon installe la règle qui permet de classer tout vocable avant de discuter son sens."},
        {'cible': 'Le passage et ses conditions',
         'note': "Le maǧāz exige une raison qui empêche le sens propre et un indice qui guide vers le figuré : les deux conditions ensemble distinguent le passage du simple polysémique — la leçon donne la méthode de vérification."},
        {'cible': 'Le débat du sens propre légal',
         'note': "Deux directions : pour l’une, le Législateur a pris les vocables de langue et y a enclavé des sens légaux — la prière et le jeûne ne sont ni propres de langue ni passages d’eux ; pour al-Bāqillānī, ce sont des sens de langue augmentés de conditions légales — la leçon rend les deux sans dépasser le poème."},
        {'cible': 'Le passage simple et ses relations',
         'note': "Le passage simple se divise en comparaison appuyée, excès et défaut ; ses relations : tout-partie, passé et à venir, voisinage — sans épuisement : la liste enseigne la variété des liens qui portent le figuré."},
    ],
    'points': [
        "Ḥaqīqa en trois terres : langue, usage, Loi — le même mot change de rang selon la terre.",
        "Maǧāz = empêchement du propre + indice du figuré : les deux conditions ensemble.",
        "Sens propre légal : enclavé (pour l’une) ou augmenté de conditions (al-Bāqillānī).",
        "Relations du passage : tout-partie, passé/à venir, voisinage — sans épuisement.",
    ],
}

C['pdf-mut23h3d-11'] = {
    'auteur': A,
    'resume': "Le conflit des porte-sens et la méthode du choix préférentiel : l’ordre des privilèges — spécification, restriction, précision, transfert — puis la réserve sur l’abrogation, dernière des issues.",
    'notes': [
        {'cible': 'La règle du choix préférentiel',
         'note': "L’origine est l’égalité entre les porte-sens ; le choix préférentiel les départage selon la force : la leçon pose l’ordre des privilèges — spécification devant le général, restriction devant le partagé, transfert devant le partagé — la méthode qui règle les conflits sans annuler aucun texte."},
        {'cible': 'Le verset de l’accomplissement et de l’ombrage',
         'note': "Les mālikites y lisent la spécification du texte par les deux cultes légiférés — l’accomplissement dit en passage pour l’entrée — et la spécification passe devant ; les shāfiʿites y voient l’ordre du devoir : l’exemple canonique du conflit réglé par la méthode."},
        {'cible': 'Le mot de vente dans le Livre',
         'note': "La spécification devant le devenu-arabe d’usage : le mot de vente porte soit le sens de langue — l’échange de bien contre bien, général — puis restreint : la leçon montre le privilège travaillant sur un vocable devenu-arabe d’usage."},
        {'cible': 'La réserve sur l’abrogation',
         'note': "L’abrogation est la dernière des issues : on n’y recourt qu’à défaut de toute autre prise dans le texte, le vocable abrogé tombant en caducité — la prudence uṣūlī qui protège le corpus des annulations hâtives ; les exemples du Livre et de la Sunna (le refrain de la Miséricorde, la prière sans pureté, le tour du Temple) montrent la méthode à l’œuvre."},
    ],
    'points': [
        "Conflit des porte-sens : égalité à l’origine, départage par la force des privilèges.",
        "Ordre : spécification devant général, restriction et transfert devant partagé.",
        "L’abrogation, dernière issue : le vocable abrogé tombe en caducité — jamais en première intention.",
        "Les exemples canoniques (refrain de la Miséricorde, prière sans pureté, tour du Temple) instruisent la méthode.",
    ],
}

C['pdf-mut23h3d-12'] = {
    'auteur': A,
    'resume': "Le ton du discours (lḥān al-ḫiṭāb) : les trois voies de l’intelligibilité — énoncé, sous-entendu, indicateur — la nature du ton implicite et ses fondements, puis ses catégories : déclaration, insinuation, indication.",
    'notes': [
        {'cible': 'Les trois voies de l’intelligibilité',
         'note': "Le sens sort du discours par l’énoncé, par le sous-entendu (al-mafhūm) et par l’indicateur : la leçon pose la carte complète avant de détailler le ton — l’élève sait où se situe ce qu’il apprend."},
        {'cible': 'Le ton déclaratif et sa vérité suspendue au supplément implicite',
         'note': "Certains versets ne se vérifient qu’avec un supplément implicite — leur dénotation relève du ton déclaratif : la leçon montre que même l’énoncé apparent dépend parfois d’un implicite qu’il faut reconstruire."},
        {'cible': 'L’insinuation — invite et indication',
         'note': "La lettre insinue un sens soumis à des réserves : l’invite (al-īhām) annonce un sens dont la vérité ne dépend pas pour la validité de l’énoncé ; l’indication (al-išāra) le suppose autrement — la distinction fine entre les deux insinuations est la clé du chapitre."},
        {'cible': 'La préparation — versets à retenir et concept à venir',
         'note': "La préparation annonce le sous-entendu du discours (al-mafhūm), la différence entre concept conforme et concept contraire, et les conditions d’application selon les écoles : le fil pédagogique relie explicitement les deux leçons."},
    ],
    'points': [
        "Trois voies du sens : énoncé, sous-entendu, indicateur — la carte complète d’abord.",
        "Ton déclaratif : certains versets se vérifient par un supplément implicite.",
        "Insinuation : l’invite (īhām) et l’indication (išāra) — réserves différentes sur la vérité.",
    ],
}

C['pdf-mut23h3d-13'] = {
    'auteur': A,
    'resume': "La portée du discours : le concept conforme et ses deux niveaux de rappel, le concept contraire (dalīl al-ḫiṭāb), le désaccord d’al-Nuʿmān et les positions de Mālik et d’al-Šāfiʿī, puis les types du concept contraire.",
    'notes': [
        {'cible': 'Le concept conforme et ses deux niveaux',
         'note': "Le mafhūm al-muwāfiq rappelle ce que le discours ne désigne pas mais couvre : deux niveaux de rappel — la leçon les distingue par leurs exemples avant d’entrer dans le contraire."},
        {'cible': 'Le concept contraire et le désaccord d’al-Nuʿmān',
         'note': "Si le jugement d’un cas non visé vient contredire celui qui l’est, c’est le concept de contrariété : al-Nuʿmān (Abū Ḥanīfa) l’écarte pour son renoncement à sa validité ; Mālik et al-Šāfiʿī le suivent quand l’énoncé n’a pas de frein qui empêche — la leçon pose le tripartisme des écoles."},
        {'cible': 'Les conditions du commentaire d’al-Tilimsānī',
         'note': "La règle ne vaut qu’à conditions : le commentaire note les freins qui empêchent l’application — la leçon enseigne la prudence d’application plutôt que la règle nue."},
        {'cible': 'La préparation — statut légal et assujetti',
         'note': "La préparation annonce le ḥukm šarʿī, ses cinq catégories, l’attachement des statuts aux actes des assujettis et les conditions de l’assujetti : transition exacte vers la deuxième moitié du livre."},
    ],
    'points': [
        "Concept conforme : deux niveaux de rappel — le discours couvre plus qu’il ne désigne.",
        "Concept contraire : Abū Ḥanīfa l’écarte ; Mālik et al-Šāfiʿī l’admettent sans frein.",
        "L’application se règle sur les conditions : le frein dans l’énoncé empêche.",
    ],
}

C['pdf-mut23h3d-14'] = {
    'auteur': A,
    'resume': "Le statut légal et ses cinq catégories, l’attachement des statuts aux actes et l’exigence d’intention, puis le devoir complété et le prescrit accru, et la différence entre prescrit et requis selon les deux écoles.",
    'notes': [
        {'cible': 'Les cinq statuts légaux',
         'note': "Le poème énumère les cinq : obligation, recommandé, interdit, blâmé, permis — la leçon installe le vocabulaire qui porte toute la seconde moitié du livre ; chaque catégorie recevra sa leçon propre."},
        {'cible': 'L’attachement des statuts aux actes — non aux choses',
         'note': "Les statuts s’attachent aux actes des assujettis, non aux choses : avec l’exigence d’intention — la leçon sépare le monde du droit du monde de la nature, fondement de toute la théorie du ḥukm."},
        {'cible': 'Le devoir complété — le prescrit accru',
         'note': "Le verset « ce par quoi s’accomplit un devoir prescrit devient prescrit d’ordre premier, acquis par l’annexe » : la pureté pour la prière, la marche pour le pèlerinage sont prescrites parce que le devoir ne s’accomplit pas sans elles — mais la règle ne vaut que si l’annexe est de la puissance du sujet et demandée par la Loi."},
        {'cible': 'Prescrit et requis : les deux écoles',
         'note': "La leçon rend la différence entre le prescrit et le requis et la position du poème — les deux écoles se départagent sur la force de l’exigence : la distinction porte sur le rang, non sur le contenu."},
    ],
    'points': [
        "Cinq statuts : obligation, recommandé, interdit, blâmé, permis — le vocabulaire de la seconde moitié.",
        "Les statuts attachent aux actes des assujettis, avec intention — non aux choses.",
        "L’annexe qui complète un devoir devient prescrite — si elle est en la puissance du sujet et demandée par la Loi.",
        "Prescrit et requis : deux écoles, une différence de rang, pas de contenu.",
    ],
}

C['pdf-mut23h3d-15'] = {
    'auteur': A,
    'resume': "Les catégories de l’obligation : individuel et collectif, l’obligation au choix, l’obligation au délai large ou serré, et l’attachement du devoir au temps selon les écoles.",
    'notes': [
        {'cible': 'Individuel et collectif',
         'note': "Le devoir individuel pèse sur chaque redevable ; le collectif suffit par son accomplissement par une partie : la leçon donne la partition et ses exemples — la base des règles de la communauté et de la dispense collective."},
        {'cible': 'L’obligation au choix',
         'note': "L’obligation au choix laisse au redevable deux voies équivalentes : la leçon rend la catégorie et son régime — le choix n’ôte pas l’obligation, il en multiplie les voies."},
        {'cible': 'Le délai large et le délai serré',
         'note': "L’obligation au délai large se fait en tout temps ; au délai serré, le temps ne passe pas sans excuse légitime : l’exemple des cinq prières qui ne sortent pas de leurs temps sinon par excuse — la leçon articule temps et excuse."},
        {'cible': 'L’attachement du devoir au temps selon les écoles',
         'note': "La leçon rend les positions : le devoir borné (cinq prières) et le devoir non borné (pèlerinage du devoir, serment différé) — les écoles se départagent sur l’attache de l’obligation au temps : la matière annonce le rattrapage de la leçon 20."},
    ],
    'points': [
        "Individuel/collectif : la communauté suffit par une partie — la dispense collective fondée.",
        "Obligation au choix : deux voies équivalentes, l’obligation demeure.",
        "Délai large/serré : les cinq prières ne sortent de leurs temps que par excuse légitime.",
        "Devoirs bornés et non bornés : pèlerinage et serment différé échappent au temps fixé.",
    ],
}

C['pdf-mut23h3d-16'] = {
    'auteur': A,
    'resume': "Le recommandé et ses deux catégories, la vérité de l’ordre à son sujet, le blâmé devant le refus, puis le permis et ses deux sens, la dispensation et les trois questions sur le permis.",
    'notes': [
        {'cible': 'Les deux catégories du recommandé',
         'note': "Le recommandé se divise selon la force de son ordre : la leçon rend les deux catégories et le régime de la récompense — la hiérarchie interne du mandūb avant la question de sa vérité."},
        {'cible': 'La vérité de l’ordre à son sujet et le blâmé',
         'note': "L’ordre au recommandé est-il un vrai ordre ? La leçon rend le débat ; puis le blâmé devant le refus : le rang inverse du recommandé — les deux catégories se pensent par symétrie."},
        {'cible': 'Le permis et ses deux sens',
         'note': "Le permis se dit en deux sens : le choix dans les deux actes — le permis par soi, appelé licite et admis ; et la levée de la gêne — la dispensation, jointe au permis dans son rang : la leçon sépare la permission de la dispense."},
        {'cible': 'La dispensation et les trois questions',
         'note': "La dispensation entre dans le permis selon l’anéantissement de son principe : les trois questions sur le permis et les réponses du poème — la leçon clos le quinquetuor des statuts."},
    ],
    'points': [
        "Recommandé : deux catégories selon la force de l’ordre — symétrique du blâmé.",
        "La vérité de l’ordre au recommandé se débat : le poème tient sa position sans imposer.",
        "Permis par soi (choix) et dispensation (levée de la gêne) : deux sens distincts.",
        "La dispensation suit l’anéantissement de son principe : les trois questions closent le chapitre.",
    ],
}

C['pdf-mut23h3d-17'] = {
    'auteur': A,
    'resume': "Le statut rituel (waḍʿī) et ses trois attachements : la cause qui fait paraître le statut, la condition qui l’accompagne, l’empêchement qui le disperse — puis le mot de l’assemblage.",
    'notes': [
        {'cible': 'Les trois attachements',
         'note': "Le statut rituel s’attache à la cause (qui fait paraître), à la condition (sans laquelle il tombe) et à l’empêchement (dont la présence le disperse) : la leçon donne la triple architecture du ḥukm waḍʿī — cause, condition, empêchement portent chacun leur définition, leur preuve et leur effet."},
        {'cible': 'La condition et l’empêchement',
         'note': "La condition accompagne le statut sans le faire paraître ; l’empêchement le disperse : la leçon distingue les deux par leur effet sur le jugement — la condition manquante empêche la naissance, l’empêchement détruit ce qui est né."},
        {'cible': 'Une même chose, plusieurs rangs',
         'note': "La même chose ne passe pas d’un rang à l’autre dans un seul et même statut, sans quoi les rangs se confondent : une partie des causes est dans la puissance du redevable (vœu prononcé, serment prêté), une partie hors de sa puissance (la descente dans la tombe, l’eau courante, le vase)."},
        {'cible': 'Le mot de l’assemblage',
         'note': "La leçon traite le mot de l’assemblage selon ce qui s’y rapporte — la précision terminologique qui ferme le chapitre avant la pluralité de la leçon suivante."},
    ],
    'points': [
        "Triple architecture du statut rituel : cause (fait paraître), condition (accompagne), empêchement (disperse).",
        "Condition manquante = naissance empêchée ; empêchement présent = statut détruit.",
        "Les causes se partagent : en la puissance du redevable (vœu, serment) ou hors de sa puissance (mort, eau courante).",
    ],
}

C['pdf-mut23h3d-18'] = {
    'auteur': A,
    'resume': "La pluralité du statut rituel : une cause pour plusieurs effets, un effet pour plusieurs causes, la multiplication des conditions et des empêchements, puis la suffisance d’une seule cause et la ruine par une seule absence.",
    'notes': [
        {'cible': 'Une cause, plusieurs effets',
         'note': "Une même cause fait venir plusieurs effets : la leçon en donne les exemples et le régime — la cause n’est pas captive d’un seul statut."},
        {'cible': 'Un effet, plusieurs causes',
         'note': "Plusieurs causes font venir un même effet : la leçon pose la question de la suffisance — chaque cause vaut par soi, et le poème dit de la cause unique qu’elle suffit et qu’elle est prise en compte : l’exemple du devoir par la seule émission de semence, quand bien même l’introduction du membre n’aurait pas eu lieu."},
        {'cible': 'La ruine par le manque d’une seule condition',
         'note': "Le manque d’une seule condition suffit à faire perdre le statut : l’absence de propriété ruine, à elle seule, la vente — le statut tient à toutes ses conditions, et l’une qui manque le ruine : la symétrie exacte entre la suffisance de la cause et la fragilité de la condition."},
        {'cible': 'La fructification de la leçon',
         'note': "La leçon récapitule : plusieurs effets par une cause, plusieurs causes pour un effet, conditions comptées, empêchements multipliés — la fructification (l’iṯmār) fait l’exercice avant l’investigation finale."},
    ],
    'points': [
        "Une cause → plusieurs effets ; un effet ← plusieurs causes : les deux multiplicités.",
        "La cause unique suffit et se prend en compte — l’exemple de l’émission de semence.",
        "Une seule condition manquante ruine le statut : l’absence de propriété ruine la vente.",
    ],
}

C['pdf-mut23h3d-19'] = {
    'auteur': A,
    'resume': "Les six attributs de l’acte du redevable : validité et nullité, obligation stricte et dispensation, accomplissement et rattrapage — avec la validité chez les juristes et chez les théologiens, et le rattrapage aboli.",
    'notes': [
        {'cible': 'Les six attributs',
         'note': "La leçon ouvre la troisième partie : trois paires d’attributs — validité/nullité, obligation stricte/dispensation, accomplissement/rattrapage — la carte complète de la vie juridique de l’acte."},
        {'cible': 'La validité chez les juristes et chez les théologiens',
         'note': "Chez les juristes, la validité est la conformité aux exigences ; chez les théologiens, elle est autrement posée : la leçon rend les deux définitions sans les confondre — le mot change de sens selon l’école, matière d’uṣūl même."},
        {'cible': 'La nullité et le rattrapage aboli',
         'note': "Le rattrapage aboli s’y subsiste par l’exécution : ce qui rend le rattrapage dû ne s’accordait pas à l’ordre premier, et ce qui s’accordait à l’ordre premier ne rend pas le rattrapage dû — le résultat est le même dans les deux écoles malgré les définitions différentes."},
        {'cible': 'La validité plus large que l’exécution',
         'note': "La validité se dit des adorations et des coutumes — les ventes et les mariages — tandis que l’exécution ne se dit que de ce qui est réclamé : la leçon borne le champ de chaque mot — la précision terminologique est la règle du livre."},
    ],
    'points': [
        "Six attributs en trois paires : validité/nullité, obligation/dispensation, accomplissement/rattrapage.",
        "Validité : définitions distinctes chez juristes et théologiens — le mot varie avec l’école.",
        "Le rattrapage aboli subsiste par l’exécution : même résultat dans les deux écoles.",
        "La validité est plus large que l’exécution : adoration et coutume contre ce qui est réclamé.",
    ],
}

C['pdf-mut23h3d-20'] = {
    'auteur': A,
    'resume': "L’accomplissement dans son temps et le rattrapage après son temps : le devoir qui fonde le rattrapage, la prière omise par le distrait, l’acte du régent et du châtier, et les cas où le rattrapage s’écoule.",
    'notes': [
        {'cible': 'Les deux attributs — l’acte fait dans son temps et après son temps',
         'note': "L’accomplissement est l’acte fait dans son temps ; le rattrapage l’acte fait après son temps : la leçon définit les deux et pose l’ordre nouveau demandé au rattrapage — un ordre de reprise, non une continuation."},
        {'cible': 'Le devoir du rattrapage et la prière du distrait',
         'note': "La question du devoir qui fonde le rattrapage traverse la leçon : la prière omise par le distrait — le sommeil et l’oubli en sont les excuses légitimes, le rattrapage reste dû — la leçon rend les cas avec leurs conditions."},
        {'cible': 'L’acte du régent et du châtier',
         'note': "Une objection est rapportée : l’acte du régent dans les adorations ne serait qu’une image blâmable — la majorité la rejette : le châtier sur l’acte que la Loi a ordonné à celui qui a omis son échéance exige un ordre de reprise — la leçon articule la reprise et la discipline."},
        {'cible': 'Les cas où le rattrapage s’écoule',
         'note': "Le rattrapage s’écoule quand l’acte devient impossible pour son titulaire : la femme en grande période rattrape ses prières après sa purification mais ne rattrape pas son jeûne — la leçon ferme la matière par la frontière du possible."},
    ],
    'points': [
        "Accomplissement = dans son temps ; rattrapage = après son temps, avec un ordre de reprise.",
        "Sommeil et oubli : excuses légitimes — la prière omise reste due au rattrapage.",
        "L’acte du régent n’est pas une image blâmable : la majorité exige un ordre de reprise.",
        "Le rattrapage s’écoule quand l’acte devient impossible — prières rattrapées, jeûne non.",
    ],
}

C['pdf-mut23h3d-21'] = {
    'auteur': A,
    'resume': "Les fins de la Loi (maqāṣid) : le sens des fins du Législateur, les trois espèces selon la force de leur nécessité — nécessaires, besoins, embellissements — les cinq conservations qui les portent, puis les règles de leur rang.",
    'notes': [
        {'cible': 'Les trois fins considérées',
         'note': "La nécessité porte ce sans quoi l’ordre terrestre ne tient pas ; le besoin ce qui lève la gêne ; l’embellissement ce qui adjoint les belles manières : la leçon pose la tripartition classique avant les cinq conservations."},
        {'cible': 'Les cinq conservations',
         'note': "Religion, personne, raison, descendance, biens : les cinq conservations portent les fins — la leçon en déroule les côtés d’où elles se tiennent, chacune appuyée sur ses prescriptions."},
        {'cible': 'Le besoin et l’embellissement — les permissions du voyageur',
         'note': "Le besoin établit la vie praticable sans excès ni pénitence : les permissions du voyageur et du malade, les dispenses du commerce en sont les exemples ; l’embellissement adjoint les bienséances de la table et des coutumes — la leçon relie les degrés aux cas vécus."},
        {'cible': 'Les règles de leur rang',
         'note': "Les degrés de l’utile se départagent par leur rang : la leçon donne les règles qui résolvent le conflit entre deux bénéfices en dispute — la balance qui préparera la leçon 23."},
    ],
    'points': [
        "Trois fins : nécessité, besoin, embellissement — de la survie à la bienséance.",
        "Cinq conservations : religion, personne, raison, descendance, biens.",
        "Le besoin rend la vie praticable : permissions du voyageur et du malade en exemples.",
        "Le rang des fins départage les bénéfices en dispute — la balance uṣūlī.",
    ],
}

C['pdf-mut23h3d-22'] = {
    'auteur': A,
    'resume': "La niyya dans les jeûnes et les cas des stratagèmes : l’ensemble des adorations exige la niyya sauf exception, la place du débordement dans les actes financiers selon les deux orientations, puis la niyya pleine et le jugement des ruses.",
    'notes': [
        {'cible': 'L’ensemble des adorations exige la niyya',
         'note': "Toute adoration bornée exige la niyya sauf exception : la leçon rend la règle et ses exceptions — la matière ouvre le chapitre de l’intention dans le poème."},
        {'cible': 'La place du débordement — « la personne née porte la charge d’une autre »',
         'note': "Dans les actes financiers, le débordement se règle selon les deux orientations : la personne née ne porte la charge d’une autre, quand bien même l’enceinte appellerait vers son portage — la leçon rend la règle avec son cas limite."},
        {'cible': 'La niyya pleine et la coutume',
         'note': "Tout ce qui n’est pas une adoration bornée, dont le jugement n’est pas resserré par la coutume ou par la Loi, la niyya s’y impose pleinement — à condition que le statut ne soit pas limité par la coutume ou par la Loi, car alors nulle nécessité : la leçon borne la niyya par les deux limites."},
        {'cible': 'Les cas des stratagèmes',
         'note': "Le jugement des ruses — les hiyal — se rend aux cas et au regard des gens de science : la leçon pose la matière sans la fermer — les ruses légales restent le terrain le plus discuté de l’uṣūl appliqué."},
    ],
    'points': [
        "Adoration bornée → niyya exigée, sauf exception : la règle et ses limites.",
        "Actes financiers : la personne née ne porte la charge d’une autre — même enceinte.",
        "La niyya pleine s’impose là où coutume et Loi ne bornent point.",
        "Les ruses légales se rendent au regard des gens de science — le chapitre reste ouvert.",
    ],
}

C['pdf-mut23h3d-23'] = {
    'auteur': A,
    'resume': "Les fins des prescriptions et le départage des bénéfices : le but des prescriptions, leur généralité sur les temps et les peuples, la division selon l’ordre et le refus, puis la balance qui départage les bénéfices en dispute.",
    'notes': [
        {'cible': 'Le but des prescriptions et leur généralité',
         'note': "Ce que la Loi vise en ordonnant et en interdisant vaut sur les temps et les peuples : la généralité des charges — la leçon pose l’universalité des fins avant leur division."},
        {'cible': 'L’ordre — l’appel se distingue de l’avis',
         'note': "L’ordre est l’exigence de ce qui est ordonné par la parole, avec la voie de la surélévation et de la contrainte : il n’y a pas d’ordre sans appel à l’acte, et l’appel se distingue de l’avis — l’avertisseur n’exige pas l’acte, il y autorise seulement, tandis que l’ordre l’exige selon ce qui lui est ordonné, obligation ou recommandation."},
        {'cible': 'Le bénéfice visé et le départage',
         'note': "Ce que la Loi vise par l’ordre se départage par la balance : la leçon cite l’extrait des règles des jugements puis la balance qui départage les bénéfices en dispute — le lien direct avec les maqāṣid de la leçon 21."},
        {'cible': 'La préparation — les entraves qui suspendent la charge',
         'note': "La préparation annonce ce qui retient la charge : les entraves qui suspendent la demande de la Loi chez le redevable — transition vers les conditions du sujet doué d’obligation."},
    ],
    'points': [
        "Les fins des prescriptions valent sur tous les temps et tous les peuples.",
        "L’ordre exige l’acte ; l’avis autorise seulement — la distinction par la force.",
        "La balance des bénéfices départage en dispute : le lien direct aux maqāṣid.",
        "Les entraves suspendent la charge : le sujet doué d’obligation annoncé.",
    ],
}

C['pdf-mut23h3d-24'] = {
    'auteur': A,
    'resume': "Les six conditions du devoir moral et leur examen face aux cas contraires, l’obligation au-delà des capacités et le débat sur le décret, puis la condition requise pour la validité et la convocation des mécréants aux branches.",
    'notes': [
        {'cible': 'Les six conditions du devoir moral',
         'note': "La leçon énumère les six conditions du sujet doué d’obligation et les examine face aux cas contraires : chaque condition reçoit son cas limite — la matière la plus dense du livre (13 785 caractères), réservée aux leçons finales."},
        {'cible': 'L’obligation au-delà des capacités — la réfutation des deux preuves',
         'note': "Les théologiens n’ont pas trouvé que Dieu ait ordonné l’impossible : alors ils ont dit — possible par la raison, mais cela ne s’est pas produit dans la Loi. Le commentaire réfute leurs deux preuves : l’appel « Ne nous charge pas de ce que nous ne pouvons porter » demande d’alléger les charges lourdes, non les impossibles — ainsi l’explique Ibn Ǧarīr ; et Abū Lahab était capable de la foi, puisque des hommes moins dotés que lui l’avaient embrassée."},
        {'cible': 'La condition requise et le calame levé sur trois',
         'note': "La leçon rend la condition requise pour la validité avec l’exemple propre à chacune, et le hadith du calame levé sur trois : l’assujetti se définit par la capacité et par la responsabilité conjointes."},
        {'cible': 'La convocation des mécréants aux branches',
         'note': "Le désaccord sur la convocation des mécréants aux branches est préparé pour l’activité finale du livre : la leçon laisse la question ouverte vers l’exercice — le poème sait réserver ses débats."},
    ],
    'points': [
        "Six conditions du devoir moral, chacune éprouvée par son cas contraire.",
        "L’impossible n’est pas ordonné : l’appel d’al-Baqara vise la charge lourde, non l’impossible (Ibn Ǧarīr).",
        "Abū Lahab était capable de la foi : la capacité n’est pas la réalisation.",
        "La convocation des mécréants aux branches : débat réservé à l’activité finale.",
    ],
}

C['pdf-mut23h3d-25'] = {
    'auteur': A,
    'resume': "Les catégories des droits : la place des droits dans l’ordonnance du poème, la nature du droit et sa source dans la Loi, le droit pur et le droit partagé, le droit déterminé et l’indéterminé — avec leurs conséquences sur la dette.",
    'notes': [
        {'cible': 'La place des droits dans l’ordonnance du poème',
         'note': "La troisième partie du discours sur le devoir moral : la méthode du poème réserve aux droits un chapitre propre — la leçon montre l’ordonnance d’ensemble avant le détail des catégories."},
        {'cible': 'Le droit pur et le droit partagé — la limite de la calomnie',
         'note': "Le droit pur de Dieu et de l’homme — la dette dont l’abandon par le créancier est effectif — et le droit partagé comme la limite de la calomnie : c’est le foyer du désaccord — les uns font prévaloir le droit des hommes dans ce droit, d’autres disent que le droit de Dieu y est plus contraignant."},
        {'cible': 'La conséquence uṣūlī du partage',
         'note': "Le devoir du droit pur de Dieu ne s’éteint que par la mort : la conséquence uṣūlī du partage gouverne le maintien et l’extinction du devoir — la catégorie n’est pas un classement décoratif, elle produit des effets."},
        {'cible': 'Les exemples du poème et la préparation',
         'note': "La limite de la calomnie, l’entretien de l’épouse, l’ordre du convenable en exemples selon les deux partages ; la préparation relit la parole de Muʿāḏ sur les droits de Dieu et le verset de l’équité — la leçon relie droit et morale."},
    ],
    'points': [
        "Droit pur (Dieu / homme) et droit partagé — la limite de la calomnie en foyer du désaccord.",
        "Le droit pur de Dieu ne s’éteint que par la mort : la catégorie produit des effets sur la dette.",
        "Exemples : zakat (pur de Dieu), dette (pur de l’homme), limite de la calomnie (partagé).",
        "Déterminé / indéterminé : la mesure du droit se règle sur sa détermination.",
    ],
}

C['pdf-mut23h3d-26'] = {
    'auteur': A,
    'resume': "La dernière partie du discours : le partage de l’acte en fin et en moyen à travers les cinq jugements, puis les dix actes par lesquels les droits naissent, se transfèrent ou s’éteignent — instaurer, transférer, renoncer, etc.",
    'notes': [
        {'cible': 'Moyen et fin — le partage de l’acte',
         'note': "L’acte se partage en fin et en moyen à travers les cinq jugements : la leçon pose la grille qui classe tout acte légal avant l’inventaire des dix."},
        {'cible': 'Les dix actes et leurs effets croisés',
         'note': "La compensation éteint les droits conjugaux et fait naître la dette de la contrepartie ; le compromis sur une dette éteint le droit compromis et fait naître la dette de la compensation — et sans contrepartie elle n’y fait rien naître : elle éteint seulement les droits anciens, comme la renonciation pour le visage de Dieu — la leçon montre les effets croisés : extinction et naissance ensemble."},
        {'cible': 'La réception forcée — le relèvement d’Ibn Ǧuzayy',
         'note': "La réception forcée est la mise en pouvoir du titulaire de son dû — Ibn Ǧuzayy l’a nommée le relèvement : parmi les dix actes, celui qui n’a pas besoin de la volonté du débiteur — la leçon distingue les actes volontaires de l’exécution forcée."},
        {'cible': 'L’exercice de clôture — dix actes en une ligne chacun',
         'note': "La préparation demande les dix actes en une ligne chacun, avec un exemple tiré des contrats connus des élèves — la vente, le don, le divorce contre compensation, l’hospitalité, le prêt d’usage : la méthode du manuel — chaque règle rendue par un contrat familier."},
    ],
    'points': [
        "Acte = fin ou moyen, à travers les cinq jugements : la grille de classement.",
        "Dix actes par lesquels les droits naissent, se transfèrent ou s’éteignent.",
        "Compensation et compromis : extinction et naissance de droits ensemble — les effets croisés.",
        "La réception forcée (le relèvement d’Ibn Ǧuzayy) échappe à la volonté du débiteur.",
    ],
}

C['pdf-mut23h3d-27'] = {
    'auteur': A,
    'resume': "Les activités finales du manuel : quatre exercices qui reviennent sur les visées des prescriptions, les conditions du sujet doué d’obligation, les catégories des droits et les actes du redevable — la consolidation avant l’évaluation de fin d’année.",
    'notes': [
        {'cible': 'La première et la deuxième activité',
         'note': "Les activités reviennent sur les visées des prescriptions et leur départage, puis sur les conditions du sujet doué d’obligation — avec la réfutation du commentaire des deux preuves des théologiens, l’appel au secours contre la charge lourde et le cas d’Abū Lahab : la consolidation reprend les points les plus fins du livre."},
        {'cible': 'La troisième activité — classer les droits',
         'note': "Classer les droits selon les deux partages du poème — pur et partagé, déterminé et indéterminé — en précisant pour chacun sa conséquence dans la dette du redevable : la zakat, la dette d’un prêt, la limite de la calomnie, l’entretien de l’épouse — l’exercice vérifie que les catégories produisent des effets."},
        {'cible': 'La quatrième activité et la préparation',
         'note': "La dernière activité porte sur les actes du redevable : signaler au professeur les questions restées obscures et préparer les réponses avant l’évaluation — la leçon enseigne la gestion de son propre incompris."},
        {'cible': 'La relecture du prologue — la promesse tenue',
         'note': "Relire le prologue du poème et montrer comment sa promesse — un poème borné aux fondements, dégagé de la langue et de la logique — s’est réalisée à travers l’ordonnance des leçons : la clôture du livre reprend sa déclaration d’intention et la vérifie — l’élève juge le livre à sa promesse."},
    ],
    'points': [
        "Quatre activités consolident les chapitres fins : maqāṣid, assujetti, droits, actes.",
        "Le classement des droits vérifie les effets : chaque catégorie a sa conséquence dans la dette.",
        "Signaler ce qui reste obscur et préparer les réponses : la gestion de l’incompris fait partie de la leçon.",
        "La relecture du prologue vérifie la promesse du livre — l’élève juge l’ouvrage à sa déclaration.",
    ],
}

P = 'content/commentaires/usul-fiqh-tanawi-1.json'
if os.path.exists(P):
    d = json.load(io.open(P, encoding='utf-8'))
else:
    d = {'livre': 'usul-fiqh-tanawi-1', 'commentaires': {}}
cm = d.setdefault('commentaires', {})
if 'livre' not in d:
    d['livre'] = 'usul-fiqh-tanawi-1'
added = 0
for did, entry in C.items():
    if did in cm:
        continue
    cm[did] = entry
    added += 1
json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'lot 2 ajouté : {added} — total usul-fiqh-tanawi-1 : {len(cm)}')
