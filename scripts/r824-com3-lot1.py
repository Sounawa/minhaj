#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R824-l — commentaires v2 hadith-tanawi-3, lot 1 (leçons 1-15)."""
import json, io

A = 'IA-1, tour R824 (11/12/2026)'
C = {}

C['pdf-mut23h2n-1'] = {
    'auteur': A,
    'resume': "La commandite (qirāḍ) : concept, licéité par dispense de nécessité, répartition de la dépense au prorata des parts — la leçon ouvre le chapitre des contrats et en pose les fondations avant la condition.",
    'notes': [
        {'cible': 'La sentence d’ouverture — la dépense répartie selon les parts de la richesse',
         'note': "Mālik règle le cas de l’ouvrier qui mêle le capital commandité à sa propre richesse : la dépense se répartit entre les deux capitaux selon la mesure des parts. La même sentence revient littéralement à la fin de la leçon — le manuel encadre ainsi sa matière."},
        {'cible': 'La licéité du qirāḍ par dispense de nécessité',
         'note': "Le charḥ rapporte qu’Ibn Rušd al-Ǧadd tient le qirāḍ pour un louage déformé : la coutume des gens y est allée, il fut dispensé pour nécessité — et cette raison en a fait une sunna. La leçon enseigne ainsi la voie du passage du raisonnement d’urgence à la règle établie."},
        {'cible': 'La triple structure du fiqh al-ḥadīth',
         'note': "La leçon déroule trois parties — la définition et la licéité, ce qui est licite dans le qirāḍ, la dépense au voyage : chaque partie ancre ses règles dans les sentences de Mālik reproduites du Muwaṭṭaʾ. La préparation préalable annonce exactement la leçon 2 (la condition)."},
    ],
    'points': [
        "Qirāḍ = la remise d’une richesse à un ouvrant pour le négoce partagé ; la dépense se proratise.",
        "La licéité naît d’une dispense de nécessité devenue coutume — et de nécessité à sunna.",
        "Le manuel encadre sa matière : la sentence d’ouverture revient en clôture de leçon.",
    ],
}

C['pdf-mut23h2n-2'] = {
    'auteur': A,
    'resume': "La condition dans la commandite : les stipulations licites — la part du bénéfice au prorata sans nombre fixé — contre les non licites qui ramènent le qirāḍ au louage.",
    'notes': [
        {'cible': 'La règle du prorata — la part connue sans nombre déterminé',
         'note': "Le charḥ lit : la part se fixe au prorata, non au nombre (le dirham, le dînâr) ; et le fond — que la proportion du bénéfice ne s’attache pas à un temps constant — si l’un stipule une proportion déterminée, c’est licite : aucun des deux ne reste sans part ; s’il stipule un nombre, cela ne passe pas, car ce nombre peut engloutir le bénéfice et y introduire l’ignorance."},
        {'cible': 'Le qirāḍ devenu louage quand la stipulation entre',
         'note': "Le texte du Muwaṭṭaʾ énumère ce qui corrompt : l’augmentation de l’or, de l’argent, de la nourriture — tout ce dont l’un augmente sur son maître — rend le qirāḍ louage, et le louage ne vaut que par une chose stable et connue. La leçon fait tenir la ligne de séparation : profit partagé contre redevance fixe."},
        {'cible': 'Les interdits posés au preneur',
         'note': "Il ne convient pas au preneur d’être rétribué pour sa prise de la richesse, ni de déléguer sa marchandise, ni d’en prendre en charge pour soi lorsque la richesse demeure — les trois stipulations qui dénatureraient le mandat de négoce."},
        {'cible': 'La préparation préalable — trois questions qui annoncent la leçon 3',
         'note': "Le rangement du capital en dettes du qirāḍ, la valeur du profit dans le qirāḍ, la part des créanciers de l’ouvrier avant le partage : les trois items de l’iʿdād dessinent exactement la dette et le rendu de comptes — le manuel enchaîne ses chapitres par ses propres questions."},
    ],
    'points': [
        "La part de bénéfice se stipule au prorata, jamais au nombre : le nombre engloutit le bénéfice et introduit l’ignorance.",
        "Toute stipulation qui ramène le profit à une redevance fixe dénature le qirāḍ en louage.",
        "Le preneur ne se rétribue pas pour la prise, ne délègue pas, ne charge pas le capital pour soi.",
    ],
}

C['pdf-mut23h2n-3'] = {
    'auteur': A,
    'resume': "Dette et rendu de comptes dans la commandite : l’obligation d’atten le capital entier avant le partage, le comportement de Mālik face à l’ouvrier pressé, et les cas du prêt de l’ouvrier sur le capital.",
    'notes': [
        {'cible': 'La sentence du rendu de comptes — « il l’attend jusqu’à ce que son capital entier se présente »',
         'note': "Mālik : l’ouvrier presse de faire le partage attend que le capital se présente entier, puis il partage le bénéfice, puis le maître reprend son bien s’il veut ou le retient. La présence du capital est exigée par la crainte d’une perte non constatée — le maître aime qu’on ne lui en retire rien et qu’on le laisse en la main de l’ouvrier."},
        {'cible': 'La stipulation du semblable sur un capital absent',
         'note': "Si le maître stipule le semblable sachant sa richesse absente puis l’exige, c’est pour saisir ce qui est entre eux ou pour écraser l’ouvrier de son fardeau ; s’il refuse, sa richesse ne s’accroît point chez lui — la leçon démasque la stipulation abusive sans annuler le contrat."},
        {'cible': 'Le prêt de l’ouvrier et ses limites',
         'note': "L’emprunt de l’ouvrier auprès du maître de la richesse, ou l’obtention contre marchandise : les cas se règlent sur la distinction de ce qui est voué au négoce et de ce qui lui échappe — la préparation annonce la garantie du capital pour la leçon 4."},
    ],
    'points': [
        "Le partage attend le capital entier présent — la crainte de la perte fonde l’obligation.",
        "La stipulation du semblable sur un capital absent est démasquée : elle saisit ou écrase, elle n’accroît rien.",
        "Les dettes de l’ouvrier se règlent sur ce qui est voué ou non au négoce commandité.",
    ],
}

C['pdf-mut23h2n-4'] = {
    'auteur': A,
    'resume': "Le dépassement et la garantie dans la commandite : le comportement de l’ouvrier qui outrepasse, la garantie du capital et ses exceptions, et le prêt qui vise à s’approprier le bénéfice.",
    'notes': [
        {'cible': 'La sentence de la revendication du tiers du bénéfice (n° 2334)',
         'note': "L’ouvrier qui dit « ta commandite portait que les deux tiers sont à moi » : Mālik règle que la stipulation du bénéfice attaché à un membre du capital suit le capital lui-même — la leçon y lit la frontière entre la condition valable au prorata et la condition qui dénature."},
        {'cible': 'Le prêt qui vise l’appropriation du bénéfice',
         'note': "Qui prend une richesse sur voie de croissance ne peut la détourner vers autre chose : si l’ouvrier du qirāḍ outrepasse et emprunte sur le capital pour s’approprier le bénéfice, la découverte avant l’échéance lui impose le compte — la leçon rattache la fraude à la garantie."},
        {'cible': 'Les arbitrages de lecture consignés',
         'note': "Le membre كَانَ الْمُقَارِضُ شَرِيكًا tenu de la bande contre les passes — les formes consignées sans renumérotation : la leçon documente elle-même la fragilité de sa transmission et la méthode du double témoin."},
    ],
    'points': [
        "La stipulation attachée au capital suit le capital : la condition dénature si elle détache le bénéfice de la part.",
        "L’outrepassement de l’ouvrier — le prêt sur capital pour s’approprier le bénéfice — appelle la garantie.",
        "Le double témoin (bande + regard direct) arbitre les lectures : les écarts restent consignés.",
    ],
}

C['pdf-mut23h2n-5'] = {
    'auteur': A,
    'resume': "L’association à l’irrigation (musāqāt) : définition, statut et domaine — ce qui passe et ce qui ne passe pas des conditions, et la condition dans la musāqāt — la contrats agricoles joints au qirāḍ par la structure du partage.",
    'notes': [
        {'cible': 'La notice de Saʿīd b. al-Musayyib — « une science plus vaste que lui »',
         'note': "La tarjama du rapporteur : grand des Successeurs, ses transmissions détachées les plus fermes, ʿAlī b. al-Madīnī — « je ne connais pas parmi les Successeurs une science plus vaste que lui », périt en 94 H ou 93. La leçon pose ainsi l’autorité du narrateur avant la matière."},
        {'cible': 'La règle de la terre blanche — ce qui se loue pour son fruit ne se musāqāt point',
         'note': "Ce qui passe en vente pour un profit visé ne passe ni vente ni location sur une part de sa croissance externe : la musāqāt ne passe pas pour la terre qui se loue pour son profit visé — le fruit. Mālik : la terre blanche ne se musāqāt point, car son maître peut la louer pour or et argent — la règle sépare les deux voies de mise en valeur."},
        {'cible': 'La condition dans la musāqāt',
         'note': "La troisième partie traite la condition — ce qui passe et ce qui ne passe pas des stipulations entre propriétaire et arroseur, sur la même ligne que le qirāḍ : le partage contre le travail, sans redevance fixe."},
    ],
    'points': [
        "Musāqāt = l’association d’arrosage : le propriétaire donne les palmiers, l’associé donne le travail, le fruit se partage.",
        "La terre qui se loue pour son fruit ne passe pas en musāqāt — les deux voies ne se composent point.",
        "Saʿīd b. al-Musayyib : l’autorité du narrateur fonde l’autorité de la matière.",
    ],
}

C['pdf-mut23h2n-6'] = {
    'auteur': A,
    'resume': "La location de terre : les interdicteurs et les passants du bail — le récit d’ʿAbd ar-Raḥmān b. ʿAwf qui loua une terre à vie et régla son bail à sa mort — la règle du bail à durée humaine contre la perpétuité.",
    'notes': [
        {'cible': 'Le récit d’ʿAbd ar-Raḥmān b. ʿAwf (n° 2292)',
         'note': "Il prit à bail une terre qui ne cessa pas d’être dans ses mains jusqu’à sa mort ; son fils dit : je ne la voyais qu’à perpétuité ; à sa mort il commanda de régler ce qui était sur lui de son bail, or ou argent. La leçon lit le récit : le bail se règle à l’échéance humaine — la perpétuité apparente était la longévité du locataire, non la durée du contrat."},
        {'cible': 'La première partie — les interdicteurs du bail',
         'note': "Le fiqh du hadith déroule les cas où la location de terre ne passe pas — la nourriture comme contrepartie parmi les motifs discutés, la règle que le bail par ce qui n’est pas nourriture et le bail par tout connu cadrent la controverse des imams."},
        {'cible': 'Les arbitrages de la tarjama',
         'note': "Les lectures فَاسْتُصْغِرَهُ / فَاسْتُصْفِرَهُ, رُوِيَ عَنْهُ / رَوَى عَنْهُ, l’année 74 tenue contre le « 47 » inversé — chaque forme consignée : la leçon continue la discipline du double témoin propre à ce livre."},
    ],
    'points': [
        "Le bail de terre se règle à l’échéance du locataire : la perpétuité du récit est celle d’une vie, non d’un contrat.",
        "Les interdicteurs et les passants du bail cadrent la controverse sur la contrepartie en nourriture.",
        "La tarjama enseigne la fiabilité des lectures : chaque écart consigné, chaque forme tenue par témoins.",
    ],
}

C['pdf-mut23h2n-7'] = {
    'auteur': A,
    'resume': "Le droit de préemption (šufʿa) : définition, légitimité et sagesse, ce en quoi elle tombe — le bien transféré contre une contrepartie — et la controverse des défenseurs et des repousseurs du droit.",
    'notes': [
        {'cible': 'La définition et la légitimité',
         'note': "La leçon définit la šufʿa — le droit de suivre l’acheteur sur la part du voisin, en reprenant contre la valeur du prix payé — et en établit la légitimité par les hadiths des défenseurs, avec l’iʿtibār d’al-Šāfiʿī : la sage-sse du droit est de repousser le préjudice du voisin privé de la part qu’il désirait."},
        {'cible': 'La šufʿa dans ce qui s’est transféré contre une contrepartie',
         'note': "La clôture du fiqh le formule : la šufʿa tombe dans ce qui s’est transféré contre un équivalent — la vente. La règle ancre le droit dans le transfert onéreux : la donation et le legs échappent."},
        {'cible': 'Les arbitrages — بقيمة التواب contre بقيمة الثواب et les formes du zoom',
         'note': "Le vocabulaire technique tient la couche contre les passes, le zoom lit à l’article parallèle p.55 — les formes consignées et le badge 2248 tenu contre l’artefact inversé 8422 : la discipline de lecture accompagne la matière."},
    ],
    'points': [
        "Šufʿa = reprendre la part vendue du voisin contre la valeur du prix — le droit suit la vente onéreuse.",
        "La sagesse : écarter le préjudice du voisin joint au bien.",
        "La controverse se règle par les hadiths cités et l’iʿtibār d’al-Šāfiʿī.",
    ],
}

C['pdf-mut23h2n-8'] = {
    'auteur': A,
    'resume': "Suite de la šufʿa : ce en quoi elle ne tombe pas, son statut dans la vente en copropriété, les présents silencieux, et la šufʿa dans le bien du défunt — avec la correction majeure du bornage consignée.",
    'notes': [
        {'cible': 'La šufʿa dans le bien du défunt — « comme elle est dans le bien du vivant »',
         'note': "Le texte n° 2264 : Mālik — la šufʿa est établie dans le bien du défunt comme dans le bien du vivant, si les héritiers craignent la dilapidation du bien du défunt, ils le partagent puis le vendent, et la šufʿa n’y est plus pour eux. L’item de la leçon porte la même sentence : le partage ouvre la vente, la vente ouvre le droit."},
        {'cible': 'Le quatrième item — pas de šufʿa dans les animaux et les meubles',
         'note': "L’item vert : pas de šufʿa dans les animaux et autres meubles (المُنَقَّوَلَاتِ) — le droit se borne à l’immobilier partagé : la leçon ferme le domaine du droit au lieu de l’étendre."},
        {'cible': 'La correction majeure du bornage',
         'note': "La leçon s’ouvre sur le bornage et sa correction consignée — le livre réel recadre la matière aux pages annoncées : la garde du corpus se voit au fil des leçons, sans jamais reformuler la source."},
        {'cible': 'La phrase d’ouverture de la leçon 9',
         'note': "L’iʿdād final annonce la leçon 9 par ses trois têtes — la définition du jugement et sa légitimité, le sens de « par l’indication du Messager ﷺ » et le jugement du juge selon son savoir, le jugement contre le réel — exactement la matière de la leçon suivante."},
    ],
    'points': [
        "La šufʿa passe dans le bien du défunt si les héritiers vendent : le partage ouvre la vente, la vente ouvre le droit.",
        "Pas de šufʿa dans les animaux et les meubles — le droit se borne à l’immobilier.",
        "Le bornage du scan se corrige au fil des leçons, chaque correction consignée.",
    ],
}

C['pdf-mut23h2n-9'] = {
    'auteur': A,
    'resume': "Les règles du jugement (qaḍāʾ) : définition et légitimité, l’humanité du Messager et le jugement par la science, puis le jugement du juge contre le réel — le hadith d’Umm Salama en ouvre la voie.",
    'notes': [
        {'cible': 'Le hadith d’Umm Salama — « les gens jugent et ne sont pas jugés »',
         'note': "Le texte n° 2116 pose le fondement : le Prophète ﷺ dit « vous me portez vos différends pour que je les tranche ; je ne suis qu’un homme — peut-être certains d’entre vous sont-ils plus éloquents que d’autres, je tranche selon ce que j’entends ; celui à qui je tranches un droit de son frère ne le prenne pas — c’est une braise ». La leçon en tire l’humanité du juge et la lourdeur du jugement erroné."},
        {'cible': 'La deuxième partie — le jugement par la science',
         'note': "Le sens de l’humanité du Messager n’affaiblit point le jugement des savants : celui qui juge par la science de ce qui lui est parvenu porte le jugement du réel, et sa forme reste — la leçon articule l’effort du juge avec la vérité du jugement."},
        {'cible': 'La troisième partie — le jugement contre le réel',
         'note': "Le juge qui tranche contre ce qu’il sait n’a point d’échappatoire : « le juge n’a point de stratagème en cela et point de reproche sur celui qui l’a informé » — le hadith cité en clôture borne la responsabilité du côté du rapporteur et la charge du côté du juge."},
        {'cible': 'La notice de Zayd b. Ḫālid al-Ǧuhanī',
         'note': "L’istiḫlāṣ demande la tarjama du compagnon allié du Prophète, connu pour le hadith « qui retient la main d’un mendiant ou de qui espère un bien, Dieu en fait le refuge » — la leçon montre que le rapporteur fait partie de la preuve."},
    ],
    'points': [
        "Le juge est un homme : il tranche selon ce qu’il entend — le vaincu qui possédait le droit ne prend rien, c’est une braise.",
        "Le jugement par la science porte le jugement du réel ; le jugement contre le réel n’a point d’échappatoire.",
        "Le rapporteur fait partie de la preuve : la tarjama de Zayd b. Ḫālid accompagne la matière.",
    ],
}

C['pdf-mut23h2n-10'] = {
    'auteur': A,
    'resume': "Les règles du témoignage (šahāda) : définition, les caractères du témoin, et le taʿlīq sur le dire d’ʿImrān — témoigner avant qu’on ne demande, signe des fins d’époques.",
    'notes': [
        {'cible': 'Le hadith des trois fois — « les fins d’époques n’adviendront que quand les gens témoigneront sans être interrogés »',
         'note': "Le texte n° 2118 et ses deux voies (n° 2119, 2120) : le Prophète ﷺ répète après son silence que les témoins sans demande s’accompagnent de trahison de l’amanite, de non-accomplissement de l’engagement et de non-accomplissement des vœux. La leçon lie l’inversion de l’ordre du témoignage à la corruption des temps."},
        {'cible': 'Les caractères dans l’istiḫlāṣ — le voisin du faux (ẓilẓīn)',
         'note': "Les gloses lexicales : on ne retient pas l’homme, le ẓilẓīn est celui qu’on pense proche du pair du témoignage, s’associant de faux avec lui — les vocables rares (نَثِيبَ / نِذَابَ) portés avec leurs formes consignées : la leçon enseigne que la précision lexicale porte le jugement."},
        {'cible': 'La position du fiqh — témoigner avant la demande',
         'note': "Le fiqh du hadith éclaire l’injonction : les savants ont des voies dans le rassemblement entre témoigner sur demande et témoigner spontanément — la leçon rend le débat sans le fermer au-delà du manuel."},
    ],
    'points': [
        "Témoigner sans être interrogé annonce les fins d’époques : l’ordre normal est qu’on demande au témoin.",
        "Le ẓilẓīn — le voisin du faux : la lexicographie porte le jugement sur les caractères du témoin.",
        "Les trois voies du même hadith (2118, 2119, 2120) se lisent ensemble pour la robustesse du sens.",
    ],
}

C['pdf-mut23h2n-11'] = {
    'auteur': A,
    'resume': "Le blocage du nantissement (ġalq al-rahn) : le gage ne se bloque pas — le créancier ne s’approprie pas le gage impayé — définition du rahn, son statut, et la sagesse de l’interdiction.",
    'notes': [
        {'cible': 'Le hadith fondateur — « le gage ne se bloque pas »',
         'note': "Le texte n° 2142 : le sens relevé par le charḥ — le nanti ne s’approprie point le gage si le nantisseur ne rachète ce sur quoi il l’a mis ; c’était un fait des gens de l’ignorance que le Prophète ﷺ a invalidé par « le gage ne se bloque pas ». La leçon sépare la garantie du gage de sa confiscation."},
        {'cible': 'La sentence de Mālik en sens du ġalq',
         'note': "Mālik explique dans ce qu’il voit : l’homme met en gage son gage chez l’autre pour qu’on le retienne jusqu’à la hauteur de sa dette — le gage demeure en la main du nanti comme un dépôt garanti, non comme un bien acquis."},
        {'cible': 'La tarjama d’Ibn Shihāb az-Zuhrī',
         'note': "Un des grands des juristes-traditionnistes Successeurs de Médine, vit dix compagnons, reçoit la recommandation de ʿUmar b. ʿAbd al-ʿAzīz — « vous ne trouverez personne plus savant que lui en la Sunna » — périt en 125 H : l’autorité du narrateur accompagne la matière technique."},
    ],
    'points': [
        "Ġalq al-rahn — la confiscation du gage impayé : une pratique jāhilite invalidée par le Prophète ﷺ.",
        "Le gage demeure garantie en la main du nanti : il se rachète, il ne se confisque pas.",
        "Ibn Shihāb az-Zuhrī : la recommandation d’ʿUmar b. ʿAbd al-ʿAzīz pose l’autorité du narrateur.",
    ],
}

C['pdf-mut23h2n-12'] = {
    'auteur': A,
    'resume': "Le nantissement du fruit et de l’animal : le statut du gage qui se nourrit ou se consomme, la remise du gage à deux personnes, et les deux options du cas mixte — la matière prolonge la leçon 11 aux gages vivants.",
    'notes': [
        {'cible': 'La sentence d’ouverture — le gage des deux hommes',
         'note': "Le texte n° 2147 règle le cas du gage remis à deux : la lecture retenue — فِي الرَّجُلَيْنِ يَكُونُ لَهُمَا رَهْنٌ — tient le pluriel de la suite contre les passes singulières ; et « il ne me l’a suspendu que pour l’arrêter sur sa forme, puis je lui donne son dû » — l’arbitrage de l’ouverture consigné avec ses trois lectures."},
        {'cible': 'Le statut du gage de l’animal',
         'note': "Le fiqh traite le gage qui dépense : la nourriture de l’animal gagé appartient à la zone du dépens — la leçon déroule le régime selon la charge et la période, avec la justification d’ʿUmar — « même si son principe passe dans le gage » — conservée littéralement malgré la zone corrompue de la p.90."},
        {'cible': 'La remise du gage à deux personnes',
         'note': "Comme la remise à un seul passe, la remise à deux passe : la leçon ouvre le cas des deux débiteurs conjoints et les deux options du créancier — la matière technique tient sa forme malgré les lectures الْمُتَرَاهِنِينَ maintenues telles qu’imprimées contre le standard."},
    ],
    'points': [
        "Le gage des fruits et des animaux se règle sur leur nature vivante : la dépense suit le régime du gage.",
        "La remise du gage à deux personnes passe comme la remise à un seul.",
        "Les lectures maintenues telles qu’imprimées contre le standard : la fidélité au manuel prime la correction grammaticale.",
    ],
}

C['pdf-mut23h2n-13'] = {
    'auteur': A,
    'resume': "La garantie du gage au péril : quand le gage périt chez le nanti, la garantie et le serment, la description après péril, et le désaccord des deux parties sur la qualité du gage et la mesure de la dette.",
    'notes': [
        {'cible': 'La règle du péril — la garantie quand la preuve d’innocence manque',
         'note': "Si le gage périt chez le nanti sans preuve d’innocence de l’accusation, la garantie est sur lui ; la parole est à lui quant à la description, avec le serment — et sur sa description les gens du savoir l’estiment : la leçon articule garantie, serment et estimation."},
        {'cible': 'Le désaccord sur la qualité après péril',
         'note': "Les deux parties divergent sur la description du gage après sa perte : la parole au nanti avec serment, l’estimation par les connaisseurs sur sa description, et si les valeurs s’égalisent — la leçon déroule les branches du cas sans en forcer la sortie."},
        {'cible': 'La position d’ash-Shāfiʿī et le désaccord sur la mesure',
         'note': "Les troisième et sixième parties donnent la position d’ash-Shāfiʿī puis le désaccord des débiteurs sur la mesure de la dette : la leçon garde chaque dire à sa place — la matière du rahn se clôt aux pages 98-99 par la seconde moitié de Muwaṭṭa 2150."},
    ],
    'points': [
        "Le gage perdu chez le nanti sans preuve d’innocence : garantie sur lui, parole et serment à lui en la description.",
        "L’estimation après péril passe par les gens du savoir sur la description du nanti.",
        "Le désaccord sur la qualité et sur la mesure se rend aux deux camps sans préférence hors le manuel.",
    ],
}

C['pdf-mut23h2n-14'] = {
    'auteur': A,
    'resume': "Le droit transgressif dans le louage et le gage d’achat : la bête altérée par le loueur, la portée littérale du « puis il dépasse », et le réparable semblable — le cas du teinturier et du marchand qui dépasse.",
    'notes': [
        {'cible': 'Le droit transgressif dans le louage — la bête altérée',
         'note': "La première partie règle le loueur qui dépasse : la bête altérée par son travail — le propriétaire a le choix : prendre la bête comme elle est ou la garantie de sa valeur ; la portée littérale du « puis il dépasse » borne le cas à l’excès après le louage."},
        {'cible': 'Le gage d’achat — la marchandise dépassée',
         'note': "Le cas du مُبْضَع : celui qui a vendu la marchandise à quelqu’un puis il dépasse — le propriétaire a le choix : prendre l’achat comme il est, ou le dépasseur lui garantit la valeur de ce qu’il a payé — et c’est le dire de Mālik. La leçon joint les deux cas sous une même structure de choix."},
        {'cible': 'Le cas du teinturier et le châtiment analogue',
         'note': "La leçon cite le verset du châtiment analogue et le débat du dentiste du fil : la récompense du travail suit la mesure du dépassement — la matière du taʿdī se joint au verset comme à la règle."},
        {'cible': 'Le hadith du dépôt rémunéré (Muwaṭṭa 2156)',
         'note': "L’istiṯmār porte le hadith du dépôt rémunéré : la leçon y lit la frontière du dépôt garanti et du dépôt rétribué — la matière s’ouvre aux cas d’espèce sans dépasser le manuel."},
    ],
    'points': [
        "Le dépassement dans le louage : le propriétaire choisit entre la bête altérée et la garantie de sa valeur.",
        "Le dépassement dans le gage d’achat : le choix entre l’objet et la valeur payée — le dire de Mālik.",
        "Le châtiment analogue (al-qiṣāṣ financier) cadre la réparation du travail dépassé.",
    ],
}

C['pdf-mut23h2n-15'] = {
    'auteur': A,
    'resume': "La revivification des terres mortes (iḥyāʾ al-mawāt) : le concept et son statut, la condition du revivificateur, le hadith du salaire du tueur, et l’oppression de la terre — le fiqh de Madīna en matière foncière.",
    'notes': [
        {'cible': 'Le hadith fondateur — « qui revivifie une terre morte, elle est plus en droit sienne »',
         'note': "La leçon cite le dire du Prophète ﷺ sur la terre morte : celui qui la revivifie est plus en droit sien — le statut de l’iḥyāʾ se fonde sur l’ouvrage posé, non sur l’origine du sol. La leçon en tire la condition du revivificateur et la mesure de la prise."},
        {'cible': 'Le hadith du salaire du tueur',
         'note': "La seconde pièce règle le cas du tueur rétribué : la leçon joint les deux citations — l’une fonde la revivification, l’autre borne l’ouvrage rétribué — la frontière entre la prise par ouvrage et la prise par salaire."},
        {'cible': 'L’oppression de la terre et l’étymologie d’al-Qāḍī ʿIyāḍ',
         'note': "La troisième partie traite l’oppression — celui qui opprime la terre par la force — et la leçon porte l’étymologie donnée par al-Qāḍī ʿIyāḍ : la langue éclaire le statut, la force ne fait pas de possession."},
        {'cible': 'Le récit du conflit du palmier (Sunan al-Bayhaqī)',
         'note': "L’istiṯmār rapporte le récit du conflit du palmier : la leçon illustre par le cas concret la règle du partage et de la qisma annoncée pour la leçon suivante."},
    ],
    'points': [
        "La terre morte revivifiée revient à l’ouvrage : « qui revivifie une terre morte, elle est plus en droit sienne ».",
        "L’ouvrage rétribué et l’ouvrage fondateur de droit se séparent : le hadith du salaire du tueur borne.",
        "La force n’a point de possession : l’oppression de la terre se repousse, l’étymologie éclaire le statut.",
    ],
}

P = 'content/commentaires/hadith-tanawi-3.json'
import os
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
print(f'lot 1 ajouté : {added} — total hadith-tanawi-3 : {len(cm)}')
