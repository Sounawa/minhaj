#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R824-m — commentaires v2 hadith-tanawi-3, lot 2 (leçons 16-29)."""
import json, io, os

A = 'IA-1, tour R824 (11/12/2026)'
C = {}

C['pdf-mut23h2n-16'] = {
    'auteur': A,
    'resume': "Le jugement dans les eaux et les règles du partage : le statut des eaux des rivières et des oueds, les puits des bestiaux, les puits possédés à l’origine, puis la définition de la qisma et son statut.",
    'notes': [
        {'cible': 'Le premier statut — les eaux des rivières et des oueds',
         'note': "Les eaux qui ne sont possédées par personne — rivières, oueds, sources naturelles — demeurent à la disposition commune selon l’ordre de la Sunna : boire avant d’abreuver, l’excédent aux troupeaux. La leçon ancre le premier statut sur le hadith cité et sur la règle du dépens commun."},
        {'cible': 'Les puits des bestiaux et les puits possédés à l’origine',
         'note': "Les deuxième et troisième parties séparent le puits ouvert aux bestiaux du puits possédé dès l’origine : la capacité et l’excédent déterminent le droit — la leçon rend les deux régimes côte à côte sans les confondre."},
        {'cible': 'La définition de la qisma et son statut',
         'note': "La qisma — le partage des eaux entre les bénéficiaires d’un même puits — se règle sur la proportion et le temps : la leçon définit le partage, son statut et sa mesure, avec la citation de sādḏ-ḏarāʾiʿ en borne."},
        {'cible': 'La notice d’ʿAmra bint ʿAbd ar-Raḥmān',
         'note': "La tarjama de l’Ansariyya, auteurité de la house d’ʿĀʾisha — « une des confiables savantes d’ʿĀʾisha les plus établies en son sujet » — périt vers la centième année : la chaîne de la matière passe par une des rares femmes-transmettrices de droit."},
    ],
    'points': [
        "Les eaux non possédées sont au commun : boire avant d’abreuver, l’excédent aux troupeaux.",
        "Le puits des bestiaux et le puits possédé portent deux régimes distincts — capacité et excédent tranchent.",
        "La qisma se règle au prorata et au temps ; la fermeture des chemins en borne l’usage.",
        "ʿAmra bint ʿAbd ar-Raḥmān : l’autorité de la matière est une femme-transmettrice de la house d’ʿĀʾisha.",
    ],
}

C['pdf-mut23h2n-17'] = {
    'auteur': A,
    'resume': "Les servitudes (irtifāq) : définition, statut et sagesse, puis les types de servitudes — passage, conduite d’eau, droits de voisinage — avec la règle « nul ne possède sur son frère que ce qu’il lui donne de bon gré ».",
    'notes': [
        {'cible': 'La règle de l’interdiction — le hadith de l’Haythamī',
         'note': "La leçon cite le hadith « nul ne possède sur son frère que ce qu’il lui donne de bon gré » et l’avis de Mālik, Abū Ḥanīfa et ash-Shāfiʿī au nouveau : le déni est pour la détestabilité, leur preuve le hadith du Bayhaqī — la servitude se fonde sur l’accord, non sur l’imposition."},
        {'cible': 'La définition de l’irtifāq et sa sagesse',
         'note': "La première partie définit la servitude — le droit qui s’attache à un bien au profit d’un autre bien voisin — et en établit la sagesse : faire circuler les utilités entre voisins sans détruire la propriété. La leçon relie la règle à sa fonction."},
        {'cible': 'Les types d’irtifāq',
         'note': "La deuxième partie énumère les types — passage, conduite d’eau, écoulement, prise de vue — chacun avec son régime : la leçon donne la carte des servitudes connues du fiqh mālikī avant le taqwīm."},
        {'cible': 'Le commentaire d’al-Qurṭubī sur l’exigence sans compensation',
         'note': "« quand on n’oblige pas Mālik à l’exigence de son bien par un droit, on l’oblige sans compensation » — la citation ferme la leçon sur la limite de la contrainte : le droit de passage s’impose, la spoliation jamais."},
    ],
    'points': [
        "La servitude se fonde sur l’accord — « nul ne possède sur son frère que ce qu’il lui donne de bon gré ».",
        "L’irtifāq attache un droit de voisinage à un bien au profit du bien voisin : passage, eau, écoulement.",
        "La contrainte s’arrête au passage nécessaire : jamais de spoliation sans compensation.",
    ],
}

C['pdf-mut23h2n-18'] = {
    'auteur': A,
    'resume': "La responsabilité du bétail (ḍamān mā atlafat al-mawāshī) : le régime des dommages causés par les animaux — la règle du dépassement et de la négligence, la preuve et la garantie.",
    'notes': [
        {'cible': 'La règle générale du dommage du bétail',
         'note': "La leçon pose la règle : le bétail qui dépasse la nuit et cause dommage engage la garantie de son propriétaire — sauf preuve contraire ; la nuits gardées et la nuit laissée en pâturage se séparent, et le فَلَا غُرْمَ عَلَيْهِ (pas de garantie) suit la preuve d’innocence."},
        {'cible': 'La garantie du chameau — ضَامِنٌ لِلْجَمَلِ',
         'note': "Le cas du chamelier : la formule ضَمِنَ أَهْلِ الْمَاشِيَةِ الَّتِي نُفِشَتْ — la garantie des gens du bétail qui a été en quête — s’attache au berger négligent : le dépassement par تَفْرِيط (négligence) engage la garantie, la lecture consignée au fil des passes."},
        {'cible': 'La preuve — فَإِنْ كَانَتْ لَهُ بَيِّنَةٌ',
         'note': "La preuve du propriétaire de la bête renverse la règle : la leçon articule la charge de la preuve entre le victime et le possesseur — les formes consignées avec le canon, et l’hypothèse فَالتَّقْصِيرُ restée à vérifier hors source."},
    ],
    'points': [
        "Le bétail qui dépasse la nuit gardée engage la garantie du possesseur ; la preuve d’innocence la renverse.",
        "La négligence du berger (tafrīṭ) fonde la garantie du troupeau en quête.",
        "La charge de la preuve se répartit : bayyina au possesseur, serment au contraire.",
    ],
}

C['pdf-mut23h2n-19'] = {
    'auteur': A,
    'resume': "La commande d’ouvrage (istisnāʿ), la cession (ḥawāla) et le portage (ḥimāla) : le jugement dans les trois contrats de service — le cas du teinturier, le client qui se porte opposant, et la parole au fabricant.",
    'notes': [
        {'cible': 'Le cas du teinturier — la bête altérée et le serment du client',
         'note': "Le cas célèbre du vêtement altéré chez le teinturier : le client porte sa parole — le métier qui ne s’exerce pas à cette teinte ne saurait passer pour vrai ; si le teinturier refuse le serment après avoir rendu l’ouvrage, il est désavoué. La leçon en tire la charge de la preuve dans l’istisnāʿ."},
        {'cible': 'Le dire de Mālik sur le laveur — لا غَرَامَ عَلَى الَّذِي لَبِسَهُ',
         'note': "Yahyā de Mālik : le vêtement altéré passé à un autre porteur — pas de garantie sur celui qui l’a porté, et le laveur garantit au propriétaire — la garantie suit le mauvais compte du dépasseur, non l’usager de bonne foi."},
        {'cible': 'La parole au fabricant — l’opposant et le possesseur',
         'note': "Le cas du client qui autorise le travail puis nie l’ordre : il devient opposant et le fabricant possesseur de ce sur quoi il a travaillé — il ne mérite que son salaire ; la parole lui revient s’il revendique ce qui s’emploie en semblable, sinon au fabricant avec serment — la leçon déroule l’algorithme des deux serments."},
    ],
    'points': [
        "Le teinturier désavoué : le client jure sur la teinte impossible au métier — la preuve suit la spécialité.",
        "Pas de garantie sur l’usager de bonne foi du vêtement passé ; la garantie retombe sur le dépasseur.",
        "Le fabricant devient possesseur par son travail : le serment départage les revendications selon l’usage du bien.",
    ],
}

C['pdf-mut23h2n-20'] = {
    'auteur': A,
    'resume': "Les vices cachés dans la vente : l’achat d’une marchandise altérée, le jour retenu pour la garantie du vice — le cas du vêtement teint qui vaut cinq cents dirhams, le partage des parts et le choix de l’acheteur.",
    'notes': [
        {'cible': 'La sentence du vêtement teint (n° 2191)',
         'note': "Le cas : une marchandise vendue avec vice caché — le teint valait cinq cents dirhams, les deux étaient associés dans le vêtement à la mesure de leurs parts ; le vendeur a les deux tiers, l’acheteur qui l’a rendu le tiers — et le surplus du teint dans le prix se règle à ce compte. La leçon y lit la répartition du gain du travail dépassé."},
        {'cible': 'La règle du choix de l’acheteur',
         'note': "Si l’acheteur a teint le vêtement d’un teint qui augmente son prix : il a le choix — le laisser et garder le vêtement déduction faite de ce que le vice a ôté de sa valeur, car le teint est sa richesse même ; ou devenir associé du vendeur — la leçon pose la règle du choix qui protège la valeur du travail."},
        {'cible': 'Le jour retenu pour la garantie du vice',
         'note': "La deuxième partie règle le délai : le jour auquel la garantie du vice court — la leçon rend les limites du délai et la citation d’al-Bājī qui ferme la leçon."},
    ],
    'points': [
        "Le gain du travail dépassé se partage aux parts des associés — la sentence du vêtement teint.",
        "L’acheteur qui a valorisé la marchandise a le choix : garder avec déduction ou devenir associé du vendeur.",
        "La garantie du vice court un jour retenu : le délai borne le recours.",
    ],
}

C['pdf-mut23h2n-21'] = {
    'auteur': A,
    'resume': "Ce qui est proscrit des donations et libéralités : la donation du père à un fils unique — le cas de Nuʿmān b. Bashīr — le hadith du rabattement, et le débat des trois dires sur l’égalité entre les enfants.",
    'notes': [
        {'cible': 'Le cas de Nuʿmān b. Bashīr (n° 2192)',
         'note': "Le père donne un esclave à son fils unique et demande au Prophète ﷺ d’en témoigner : « as-tu donné pareil à chacun de tes enfants ? » — non — « alors rapporte-le ». Le hadith fonde le débat : l’égalité entre enfants en donation — recommandation ou obligation ?"},
        {'cible': 'Le hadith d’Ibn ʿAbbās — « soyez équitables entre vos enfants dans la libéralité »',
         'note': "Le support cité — « si j’allais privilégier quelqu’un, je privilégierais les femmes » — porté par Saʿīd b. Manṣūr et al-Bayhaqī, isnād ḥasan : la leçon montre comment un hadith marfūʿ épingle la recommandation en direction."},
        {'cible': 'Les trois dires et la ḥiyāza dans la ʿaṭiyya',
         'note': "La leçon déroule les trois dires — l’égalité obligée, recommandée, ou libre — puis la ḥiyāza et l’annulation : la donation reprise par le père qui s’en repent, la citation d’al-Bājī qui ferme le débat."},
        {'cible': 'La tarjama de Nuʿmān — « le premier né des Ansār après l’Hégire »',
         'note': "Le premier né des Ansār quatorze mois après l’Hégire, gouverneur de Kūfa, mort en 65 H : la notice ancre le narrateur — fils de son père et de sa mère — dans l’histoire du hadith."},
    ],
    'points': [
        "« As-tu donné pareil à chacun de tes enfants ? » — non — « alors rapporte-le » : le cas fondateur du débat.",
        "Trois dires : l’égalité obligée, recommandée, libre — la leçon les met à leur place sans trancher au-delà du manuel.",
        "La ḥiyāza et l’annulation bornent la donation : le repentir du donneur ne suffit pas toujours.",
    ],
}

C['pdf-mut23h2n-22'] = {
    'auteur': A,
    'resume': "Ce qui est permis des libéralités et donations : la ʿaṭiyya attestée par témoins qui devient irrévocable, la ʿaṭiyya déniée et prouvée, et le nuḥl du père à son enfant mineur — le régime du don d’après le Muwaṭṭaʾ.",
    'notes': [
        {'cible': 'La ʿaṭiyya attestée par témoins',
         'note': "Le don sans contrepartie : s’il est fait attester par témoins, il s’établit au bénéficiaire et le donneur ne peut plus le reprendre — la seule exception son propre décès avant la prise ; l’attestation transfère la propriété, seule la prise demeure. La leçon y lit la frontière du rujūʿ."},
        {'cible': 'La ʿaṭiyya déniée par le donneur et prouvée',
         'note': "La deuxième partie traite le don dénié : la preuve du bénéficiaire et le serment du donneur — la leçon articule la charge de la preuve au fil du Muwaṭṭaʾ et du commentaire d’al-Muntaqā (6/108) cité."},
        {'cible': 'Le nuḥl du père à son enfant mineur',
         'note': "La troisième partie — le don du père au mineur : la leçon donne le régime du don fait par le père pour son enfant, avec les lectures consignées (فَامْتَنَعَ porté sous lecture incertaine, arbitrage différé sur al-Muntaqā 6/108) : la garde textuelle accompagne la matière."},
    ],
    'points': [
        "Le don attesté par témoins devient irrévocable : seule la mort avant la prise rouvre le retour.",
        "L’attestation transfère la propriété — la prise ne fait que parfaire.",
        "Le don dénié se règle sur la preuve du bénéficiaire et le serment du donneur.",
    ],
}

C['pdf-mut23h2n-23'] = {
    'auteur': A,
    'resume': "L’iʿtiṣār — la reprise du don par les parents : la définition de la hiba, le régime de la reprise du don du père à son fils, et le régime de la reprise de la ṣadaqa — la matière ouverte par le hadith de la leçon 22.",
    'notes': [
        {'cible': 'Le troisième texte — la sentence de Mālik sur l’iʿtiṣār',
         'note': "« Le cas commun chez nous : celui qui donne à son fils des palmiers ou un présent qui n’est pas ṣadaqa — il a le droit de le reprendre tant que le fils n’a pas contracté une dette que les gens paient par cela » — la leçon y lit la double borne : la reprise du parent et le droit du créancier qui ferme."},
        {'cible': 'Le régime de la reprise du don du père',
         'note': "Le fiqh déroule la hiba et son régime : le don du père reprend — sauf dette réputée — et la reprise de la ṣadaqa suit l’autre voie : la leçon sépare le don familial de la charité donnée."},
        {'cible': 'La garde du texte — فَأَشْهَدْهُ du canon contre فَأُشِهِدْ لَهُ de l’imprimé',
         'note': "L’arbitrage du zoom 1200 dpi tient l’imprimé (forme passive) contre le canon (forme active) — la variante consignée sans restauration : la leçon documente la discipline du texte au fil de la matière."},
    ],
    'points': [
        "L’iʿtiṣār — la reprise du don par les parents : licite tant que le fils n’a pas contracté de dette sur le don.",
        "La dette réputée du bénéficiaire ferme la reprise : le droit du créancier prime le droit du parent.",
        "La ṣadaqa suit un régime distinct du don familial : la charité ne se reprend point.",
    ],
}

C['pdf-mut23h2n-24'] = {
    'auteur': A,
    'resume': "L’usufruit viager (ʿumrā) : définition et régime — le don d’usufruit jusqu’à la mort du donataire — et le retour de l’ʿumrā à son titulaire ; la tarjama de Jābir b. ʿAbdallāh ouvre la matière.",
    'notes': [
        {'cible': 'La définition de l’ʿumrā',
         'note': "Le don d’usufruit viager : « ceci est pour toi tant que tu vis » — la leçon définit l’ʿumrā et son régime : l’usufruit passe au donataire sans la propriété du sol, et revient au titulaire à sa mort. La matière technique se règle sur le hadith d’Ibn ʿAbbās."},
        {'cible': 'La riqāba de la maison — « sa riqāba n’a été ni coupée ni sortie de sa propriété »',
         'note': "Le commentaire d’al-Muntaqā (6/119) cité avec déviation : l’ʿumrā sur la maison — les utilités reviennent au donataire sans la riqāba ; la maison revient aux héritiers car la propriété n’a point quitté le donateur — la leçon sépare l’usufruit de la propriété."},
        {'cible': 'La tarjama de Jābir b. ʿAbdallāh',
         'note': "Fils de ʿAmr b. Ḥarām, du clan des Khazraj, l’un des deux grands recruteurs du hadith (al-kathīrān), témoin de l’Aqaba, périt en 78 H : la notice pose l’autorité du narrateur de la matière."},
    ],
    'points': [
        "ʿUmra = le don d’usufruit viager : « ceci est pour toi tant que tu vis » — la propriété demeure au donateur.",
        "L’usufruit passe sans la riqāba : la maison revient aux héritiers à la mort du donataire.",
        "Jābir b. ʿAbdallāh — l’un des deux grands recruteurs du hadith — porte l’autorité de la matière.",
    ],
}

C['pdf-mut23h2n-25'] = {
    'auteur': A,
    'resume': "L’objet trouvé (luqaṭa) : définition et les deux premières règles, la durée de l’annonce — une année — et le sort de l’objet après l’année ; le hadith de Zayd b. Ḫālid — « annonce-la une année » en ouvre la voie.",
    'notes': [
        {'cible': 'Le hadith de Zayd b. Ḫālid — le dialogue bref',
         'note': "Un homme vient : j’ai trouvé un fouet — le Prophète ﷺ : annonce-la une année ; il revient : je l’ai annoncée — utilise-la — l’an passé il revient : c’est fait — « tu ne l’aurais pas prise » — la leçon relève le mieux eût été de ne pas ramasser du tout : la luqaṭa est une charge, non une chance."},
        {'cible': 'La durée de l’annonce — « annonce-la une année »',
         'note': "La troisième règle : l’annonce dure une année sans désaccord dans le hadith de Zayd — la leçon fixe la durée et en tire le sort de l’objet après l’année selon les branches du cas."},
        {'cible': 'Les arbitrages de lecture — تَرَى contre نَرَى, تَأْخُذْهَا contre تَأْكُلْهَا',
         'note': "Le verbe confirmé point à point contre la passe de la couche — les zooms 600-1200 dpi tiennent le texte : la leçon documente le double témoin au fil de la matière."},
    ],
    'points': [
        "La luqaṭa se prend pour sauvegarder, non pour acquérir : « tu ne l’aurais pas prise » — le mieux eût été de ne pas ramasser.",
        "L’annonce dure une année sans désaccord.",
        "Le sort après l’année se règle sur les branches du cas — l’objet dépensé, gardé, ou vendu avec garde du prix.",
    ],
}

C['pdf-mut23h2n-26'] = {
    'auteur': A,
    'resume': "La bête égarée (ḍālla) : définition et sort des bêtes en pâturage, le sort des chameaux aux trois époques — le hadith du mouton au loup et du chameau à lui-même, et le dire d’ʿUmar sur le chameau de al-Ḥarra.",
    'notes': [
        {'cible': 'Le hadith fondateur — le mouton au loup, le chameau à lui-même',
         'note': "La ḍālla recueille l’autre moitié du hadith de la luqaṭa : le mouton égaré — prends-le, il est à toi ; le chameau — laisse-le, il se suffit à lui-même : la leçon sépare les deux sorts selon la nature de la bête."},
        {'cible': 'Le cas du chameau de al-Ḥarra (n° 2210)',
         'note': "Thābit trouva un chameau dans al-Ḥarra et l’attacha ; ʿUmar lui ordonna de l’annoncer trois fois, puis — « il m’a occupé de ma propriété » — « renvoie-le où tu l’as trouvé » : la leçon relie l’annonce et la charge du gardien."},
        {'cible': 'Les deux lectures du mouton — « prends-la, elle est à toi » de la voie de al-Bukhārī',
         'note': "Le fiqh rend les deux lectures : la lecture de al-Bukhārī commande le take — Mālik s’y tient : qui la trouve en friche la possède sans garantie ni annonce ; le « profite-en » de l’autre lecture ne porte pas le sens de l’acquisition — la leçon rend le débat des deux voies."},
    ],
    'points': [
        "Le mouton égaré se prend (selon la voie de al-Bukhārī), le chameau se laisse — la nature de la bête départage.",
        "ʿUmar : trois annonces puis renvoie-le où tu l’as trouvé — l’annonce et la charge du gardien liées.",
        "Mālik tient la lecture de l’acquisition en friche : sans garantie ni annonce.",
    ],
}

C['pdf-mut23h2n-27'] = {
    'auteur': A,
    'resume': "Le testament (waṣīya) : définition, encouragement et statut, la rédaction et le retrait, puis le testament du mineur, du faible d’intellect et de l’accablé — la matière ouvre le chapitre final du livre.",
    'notes': [
        {'cible': 'La sentence sur les testaments du faible d’intellect (n° 2222)',
         'note': "« Le cas commun chez nous : les testaments du faible d’intellect, du dissipateur et de l’accablé qui revient parfois — passent quand il y a en eux de l’intellect ce qui leur fait connaître ce en quoi ils testent ; quant à celui qui n’a pas l’intellect de cela et est dominé de son esprit — pas de testament pour lui » : la leçon pose la règle de la lucidité temporaire."},
        {'cible': 'Le statut du testament — recommandation ou obligation',
         'note': "Le fiqh rend le débat : les uns argumentent l’obligation par le rapport précédent (ʿAṭāʾ, az-Zuhrī) ; la majorité se tourne vers la recommandation, jusqu’à ce qu’Ibn ʿAbd al-Barr la rapporte à l’unanimité hormis les dissidents — la leçon rend les deux voies sans fermer."},
        {'cible': 'La rédaction du testament et le retrait',
         'note': "Le fiqh II traite l’écriture du testament et son retrait : le testateur peut revenir tant qu’il vit — la leçon articule la rédaction avec la liberté du retrait."},
    ],
    'points': [
        "Le testament du faible d’esprit passe s’il revient à la lucidité : la connaissance de ce qu’on teste fonde la validité.",
        "Le testament est recommandé selon la majorité — Ibn ʿAbd al-Barr l’établit à l’unanimité hormis les dissidents.",
        "Le retrait reste ouvert tant que le testateur vit.",
    ],
}

C['pdf-mut23h2n-28'] = {
    'auteur': A,
    'resume': "Suite et fin du testament : la mesure du tiers et sa sagesse, le testament dépassant le tiers, et le testament pour un héritier — le cas de Saʿd b. Abī Waqqāṣ ouvre et ferme la matière.",
    'notes': [
        {'cible': 'Le cas de Saʿd — « est-ce que je léguerai le tiers de mon bien ? »',
         'note': "Saʿd demande : resterai-je en arrière après mes compagnons ? — le Prophète ﷺ lui répond par le degré et l’élévation, puis : « peut-être resterai-je en arrière jusqu’à ce que des gens profitent de toi et que d’autres te nuisent » — la leçon y lit la réponse du tiers : la sagesse protège les héritiers, le légataire sert les siens."},
        {'cible': 'La sagesse du tiers — « si tu meurs, tu laisses tes héritiers riches »',
         'note': "Le charḥ rend la pensée : si tu meurs, tes héritiers sont riches ; si tu vis, tu fais l’aumône et tu dépenses — la récompense t’est acquise dans les deux cas ; dans les deux Ṣaḥīḥ : « jusqu’à la bouchée que tu mets à la bouche de ton épouse » — la leçon ferme la mesure du testament sur la bienfaisance courante."},
        {'cible': 'Le testament dépassant le tiers et le testament pour un héritier',
         'note': "Le fiqh II rend le statut du testament qui dépasse le tiers — permis quand les héritiers l’y autorisent — et du testament pour un héritier — avec justification quand ils l’autorisent : la leçon donne les deux règles avec leurs justifications."},
    ],
    'points': [
        "La mesure du testament : le tiers — la sagesse protège les héritiers sans fermer la bienfaisance.",
        "Le dépassement du tiers passe si les héritiers l’autorisent.",
        "Le testament pour un héritier passe quand les autres héritiers l’autorisent, avec justification.",
    ],
}

C['pdf-mut23h2n-29'] = {
    'auteur': A,
    'resume': "La liste des sources et des références — clôture du manuel : le Coran de Warsh en tête, les livres de hadith, leurs commentaires, le tafsīr, le fiqh, les dictionnaires, les biographies, puis l’index des matières.",
    'notes': [
        {'cible': 'L’ouverture — le Coran de Warsh (p.196)',
         'note': "La liste s’ouvre par le muṣḥaf de Warsh — la lecture coranique du recueil : la source première précède toutes les autres, la liste dit l’ordre de l’autorité."},
        {'cible': 'Les rubriques — hadith, commentaires, tafsīr, fiqh, dictionnaires, biographies',
         'note': "Les six rubriques déroulent l’appareil du livre : les Sunan (at-Tirmidhī, an-Nasāʾī, al-Bayhaqī…), les commentaires, le tafsīr d’Ibn ʿAṭiyya (sa chaîne d’ascendance conservée telle quelle — بن تمام بن عطية), le fiqh — le Mukhtaṣar de Khalīl en tête —, les dictionnaires et les biographies."},
        {'cible': 'L’index des matières (p.200)',
         'note': "Le fihrist final range les leçons sous leurs titres — les leçons 27 et 28 sous أحكام الوصية (183) et (تتمة) (190), concordance exacte avec les médaillons tenus aux pages citées : la liste se vérifie elle-même au fil des pages du livre."},
    ],
    'points': [
        "Le muṣḥaf de Warsh ouvre la liste : l’ordre de la liste est l’ordre de l’autorité.",
        "Six rubriques couvrent l’appareil : hadith, commentaires, tafsīr, fiqh, langue, biographies.",
        "L’index final concorde avec les médaillons du livre : la liste se vérifie elle-même.",
    ],
}

P = 'content/commentaires/hadith-tanawi-3.json'
if os.path.exists(P):
    d = json.load(io.open(P, encoding='utf-8'))
else:
    d = {'livre': 'hadith-tanawi-3', 'commentaires': {}}
cm = d.setdefault('commentaires', {})
added = 0
for did, entry in C.items():
    if did in cm:
        continue
    cm[did] = entry
    added += 1
if 'livre' not in d:
    d['livre'] = 'hadith-tanawi-3'
json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'lot 2 ajouté : {added} — total hadith-tanawi-3 : {len(cm)}')
