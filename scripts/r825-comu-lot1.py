#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R825-a — commentaires v2 usul-fiqh-tanawi-1, lot 1 (leçons 1-9)."""
import json, io, os

A = 'IA-1, tour R825 (11/12/2026)'
C = {}

C['pdf-mut23h3d-1'] = {
    'auteur': A,
    'resume': "L’ouverture du livre : les bienséances du savant à l’écriture, le hamd de Dieu déroulé attribut par attribut, puis l’éloge du Prophète et ses fonctions — la manẓūma commence par la science et l’humilité.",
    'notes': [
        {'cible': 'Les bienséances des savants à l’écriture',
         'note': "La leçon ouvre sur la bienséance avant la matière : le savant qui écrit commence par Dieu et par le Prophète, tient l’humilité dans le propos et laisse la porte ouverte à la correction. Le livre entier suit ce protocole — c’est la leçon la plus « méthodologique » de la manẓūma."},
        {'cible': 'Le hamd de Dieu et ses attributs déroulés',
         'note': "Chaque attribut du poème est appuyé par le commentaire sur un verset du Livre — l’élection, la rétribution, la guidée, l’envoi des messagers — et le détail est réservé à la science du tawḥīd : l’uṣūl ne revendique pas le théologique, il s’y appuie."},
        {'cible': 'La distinction du hamd et du šukr selon al-Raǧraǧī',
         'note': "Al-Raǧraǧī tient les deux éloges parfois synonymes, parfois l’un plus général que l’autre selon les avis : la leçon en fait une matière d’exercice en classe — montrer aux élèves qu’un même vocable se discute, c’est déjà faire de l’uṣūl."},
        {'cible': 'Les deux noms du Prophète — Muhammad et Ahmad',
         'note': "Les deux noms portent le sens de la louange multipliée : la glose relie l’onomastique à l’éloge — détail de langue qui sert la rhétorique du poème et son lien au Livre."},
    ],
    'points': [
        "La manẓūma s’ouvre par la bienséance : Dieu, le Prophète, l’humilité, la porte ouverte à la correction.",
        "Chaque attribut du hamd s’appuie sur un verset ; le détail est réservé au tawḥīd.",
        "Hamd et šukr se discutent : la synonymie partielle est matière d’exercice, non de polémique.",
    ],
}

C['pdf-mut23h3d-2'] = {
    'auteur': A,
    'resume': "L’auteur présente son poème : le rang de l’uṣūl qui justifie le vers, le dessein — faciliter le nécessaire — le nombre des bays et le nom choisi ; puis la critique suspendue à la science et à l’équité.",
    'notes': [
        {'cible': 'Le rang de la science et le choix du vers',
         'note': "L’uṣūl y gagne deux qualités que la prose rendait pénibles : l’abondance comptée par les mots et la pauvreté dans les expressions — le vers réunit ce que la prose sépare. C’est la justification classique de la manẓūma didactique : mettre la matière en mémoire."},
        {'cible': 'Le nombre des bays — environ huit cent cinquante',
         'note': "L’auteur annonce une approximation : environ 850, les copies en portant 849. La leçon enseigne au passage que les textes soufient de la transmission des nombres — l’approximation assumée est mieux qu’une précision inventée."},
        {'cible': 'Le nom — Marṭaqī al-Wuṣūl ilā l-ḍarūrī min al-Uṣūl',
         'note': "L’escabeau de l’accès au nécessaire : se nommer porteur du nécessaire seulement, hors introductions indispensables, est l’humilité méthodique de l’auteur — le poème annonce son propre périmètre, borné, sans prétention à l’exhaustivité."},
        {'cible': 'La critique suspendue à la science et à l’équité',
         'note': "L’auteur autorise d’avance la correction de toute faute : la critique légitime exige la science et l’équité ensemble — la leçon pose la règle du débat savant avant d’entrer dans la matière."},
    ],
    'points': [
        "Le vers sert la mémoire : abondance comptée et pauvreté dans les expressions réunies.",
        "Environ 850 bays (copies : 849) — l’approximation assumée face à la variation des copies.",
        "Marṭaqī al-Wuṣūl — l’escabeau du nécessaire : le périmètre annoncé par le nom même.",
        "Critique légitime = science + équité ; l’auteur autorise la correction d’avance.",
    ],
}

C['pdf-mut23h3d-3'] = {
    'auteur': A,
    'resume': "L’utilité de l’uṣūl et sa définition, les trois emprunts de la science — théologie, langue, statuts — puis la partition des percepts de l’intellect en conception et assentiment, chacun nécessaire ou théorique.",
    'notes': [
        {'cible': 'La définition de l’uṣūl et son ancrage chez al-Šāṭibī',
         'note': "L’uṣūl est la science des preuves communes du fiqh et des voies d’en tirer les statuts : le commentaire d’al-Šāṭibī y ajoute les utilités concrètes — extraire les statuts des cas nouveaux, connaître les méthodes des mujtahid, défendre l’école et montrer la force de ses preuves."},
        {'cible': 'Le connaître du fiqh comme condition de l’uṣūl',
         'note': "Qui exerce l’uṣūl doit connaître les questions du fiqh : elles donnent leurs exemples aux questions d’uṣūl — la règle inverse souvent oubliée par les débutants, qui séparent les deux sciences."},
        {'cible': 'Les trois emprunts — théologie, langue, statuts',
         'note': "L’uṣūl puise à la théologie (le certitude et le probable), à la langue arabe (les vocables et leurs sens) et aux statuts du fiqh (la matière des exemples) : le poème fait de cette triple source la carte de la discipline."},
        {'cible': 'La partition quadruple des percepts de l’intellect',
         'note': "Conception (le sens isolé) et assentiment (la relation affirmée ou niée), chacun en nécessaire — immédiat — et théorique — exigeant examen et inférence : la partition qui gouvernera toute la discussion des preuves dans la suite du livre."},
    ],
    'points': [
        "Uṣūl = preuves communes du fiqh + voies d’extraction des statuts ; al-Šāṭibī en déroule les utilités.",
        "Le fiqh conditionne l’uṣūl : les questions de l’une donnent leurs exemples à l’autre.",
        "Trois sources : théologie, langue, statuts — la carte de la discipline.",
        "Percepts de l’intellect : conception/assentiment × nécessaire/théorique — la quadruple partition.",
    ],
}

C['pdf-mut23h3d-4'] = {
    'auteur': A,
    'resume': "Les termes qui ouvrent la science : science, croyance, doute, opinion, illusion, puis reçu, conformité et célèbre — une gradation du certain au probable qui gouverne tout le livre.",
    'notes': [
        {'cible': 'La gradation des termes du certain au probable',
         'note': "Le poème range ces termes en échelle : la science est la certitude avec son sujet tel qu’il est ; l’opinion est le côté prévalu parmi les probables ; l’illusion survient au cœur et s’y insinue sans certitude — la leçon donne l’échelle qui pèse chaque preuve dans la suite."},
        {'cible': 'Le reçu — le récit du fiable qui apaise l’âme',
         'note': "À l’usage, le reçu est ce que rapporte un homme fiable — ou des fiables — sans atteindre la mesure du rapport massif : le récit apaise l’âme. Le terme clé du débat sur l’acceptation du khabar al-wāḥid — la leçon le définit sans encore trancher son effet."},
        {'cible': 'La conformité et le célèbre',
         'note': "La conformité est l’accord des gens — c’est le rapport massif ; le célèbre conduit au but rapporté au regard sain : les deux termes bornent l’échelle côté massif et côté réputé — leur distinction exacte est matière d’examen."},
        {'cible': 'L’illusion comptée parmi ce qui ne porte pas la certitude',
         'note': "Le poème le compte parmi ce qui ne porte pas la certitude : la gradation enseigne que même l’intuition intérieure a son rang épistémique — rien du discours n’échappe à la pesée."},
    ],
    'points': [
        "Échelle : science > opinion > illusion ; chaque terme a son rang épistémique exact.",
        "Le reçu — le fiable qui apaise l’âme sans atteindre la masse : le terme clé du khabar al-wāḥid.",
        "Conformité = rapport massif ; célèbre = le réputé au regard sain.",
    ],
}

C['pdf-mut23h3d-5'] = {
    'auteur': A,
    'resume': "Les preuves rationnelle, sensible et transmise, leurs espèces et leurs voies vers la certitude, puis les trois formes de l’argument rationnel — syllogisme, induction, analogie exemplaire.",
    'notes': [
        {'cible': 'Mesurer chaque preuve à son rang',
         'note': "La leçon pose la règle de mesure avant l’inventaire : chaque preuve se pèse à son rang — la sensible repousse la certitude à mentir est impossible, la transmise se rapporte, l’intellect examine ensuite la force : trois voies qui montrent ensemble du doute à l’opinion puis à la science."},
        {'cible': 'La preuve transmise qui donne la science',
         'note': "Trois sortes donnent la certitude : le texte coranique catégorique, la Sunna massive catégorique, le consensus explicite sur catégorique — la leçon ancre la hiérarchie des sources dans leur force épistémique, pas seulement dans leur origine."},
        {'cible': 'Les arguments rationnels : syllogisme, induction, analogie exemplaire',
         'note': "Le syllogisme — exceptionnel ou conjoint, donnant démonstration ou opinion —, l’induction et l’analogie exemplaire : les trois formes annoncées ici se déploient à la leçon suivante — la manẓūma procède par annonce puis déploiement."},
        {'cible': 'Le composé du discernement et de l’expérience',
         'note': "Le poème tresse discernement et expérience — avec eux une voie, et à la longue répétition la science : la formation de la certitude rationnelle est décrite comme un processus, non comme une intuition."},
    ],
    'points': [
        "Trois preuves : rationnelle, sensible, transmise — chacune se pèse à son rang.",
        "La certitude transmise : texte catégorique, Sunna massive, consensus explicite.",
        "Trois arguments rationnels : syllogisme, induction, analogie exemplaire — déployés à la leçon suivante.",
    ],
}

C['pdf-mut23h3d-6'] = {
    'auteur': A,
    'resume': "L’induction et ses deux espèces, l’analogie exemplaire comme origine de l’avis et source du fiqh, le rapport des deux preuves selon al-Šāṭibī, puis la controverse du beau et du laid entre Sunna et muʿtazila.",
    'notes': [
        {'cible': 'L’induction et ses deux espèces',
         'note': "L’induction parcourt les individus pour remonter à la règle : la leçon en donne les espèces et sa place dans la preuve — c’est le chemin des universaux de la Loi vers les cas."},
        {'cible': 'L’analogie exemplaire — origine de l’avis et source du fiqh',
         'note': "L’analogie est le raisonnement propre du fiqh : l’égalité dans la cause relie le cas nouveau au cas statué — le poème en fait l’origine de l’avis et la source du fiqh ; la leçon prépare ainsi tout l’appareil des cas et des causes."},
        {'cible': 'Le rapport des deux preuves selon al-Šāṭibī',
         'note': "Al-Šāṭibī formule la subordination : lorsque le transmis et l’intellect se prêtent appui sur les questions légales, le transmis doit précéder comme suivi, et l’intellect rester en arrière comme suivant — l’intellect ne se meut dans le champ de l’examen qu’à la mesure que le transmis lui concède."},
        {'cible': 'Le beau et le laid : les deux écoles',
         'note': "Pour la Sunna, beau et laid se tiennent par la Loi ; pour les muʿtazila par l’intellect avant la Loi — avec accord sur la perception rationnelle de certains aspects : la leçon rend la controverse à sa juste place, sans excéder le poème."},
    ],
    'points': [
        "Induction : des individus à la règle — le chemin des universaux vers les cas.",
        "L’analogie exemplaire : l’égalité dans la cause — origine de l’avis et source du fiqh.",
        "Al-Šāṭibī : le transmis précède, l’intellect suit — à la mesure que la Loi concède.",
        "Beau et laid : par la Loi (Sunna) ou par l’intellect avant elle (muʿtazila) — accord sur certains aspects.",
    ],
}

C['pdf-mut23h3d-7'] = {
    'auteur': A,
    'resume': "Les trois avis sur le statut des choses avant la venue de la Loi, la question de la gratitude due au Bienfaiteur, puis l’imposition des sens aux mots, l’usage et le rapport de l’auditeur — l’ordre de l’être du discours.",
    'notes': [
        {'cible': 'Les trois avis sur le statut avant la Loi',
         'note': "La leçon déroule les trois avis et les lie à la question du beau et du laid : les théologiens disent expressément que cette question est la même que celle qui précède — la leçon enseigne à reconnaître les questions jumelles à travers les chapitres."},
        {'cible': 'La gratitude due au Bienfaiteur',
         'note': "La question de la gratitude prolonge le débat : la gratitude est-elle due avant l’ordre qui la légalise ? La leçon rend les positions sans trancher au-delà du poème — l’élève apprend que la controverse a ses versets à elle."},
        {'cible': 'L’imposition des sens — faire du vocable un indice du sens',
         'note': "En langue, jeter une chose ; à l’usage, faire du vocable un indice du sens : le mot « homme » posé pour l’animal doué de parole — l’imposé d’origine, appelé l’immédiat, se prolonge en légal, en usage spécial d’un art et en usage général."},
        {'cible': 'L’ordre de l’être : imposition, usage, rapport',
         'note': "L’usage est le recours au vocable pour une intention ; le rapport est la conviction de l’auditeur — l’ordre de l’être du discours : imposition, usage, rapport. La leçon pose la triple architecture qui portera toute la théorie du sens du livre."},
    ],
    'points': [
        "Statut des choses avant la Loi : trois avis, jumeaux de la question du beau et du laid.",
        "L’imposition fait du vocable l’indice du sens : immédiat → légal, usage spécial, usage général.",
        "L’ordre de l’être : imposition, usage, rapport — la triple architecture du sens.",
    ],
}

C['pdf-mut23h3d-8'] = {
    'auteur': A,
    'resume': "L’origine des langues en quatre avis, le refus de l’analogie en matière de langue, puis le chapitre des rapports des vocables : divergent, massif, gradué, synonyme — le partagé annoncé pour la leçon suivante.",
    'notes': [
        {'cible': 'L’origine des langues : quatre avis',
         'note': "Le commentaire d’Ibn Ǧinnī rend les quatre avis sur l’origine des langues — la révélation des noms à Adam, l’invention humaine, l’imposition divine, et les positions mixtes : la leçon sépare ce qui relève du rapport transmis de ce qui relève de l’accord des hommes."},
        {'cible': 'Le refus de l’analogie dans les langues',
         'note': "Sans preuve catégorique, l’intellect n’a pas de champ dans les langues : elles viennent des usages des peuples et de leurs habitudes plus que de toute démonstration — la règle de méthode est de ne pas donner à l’analogie dans les langues la force qu’elle a dans la Loi."},
        {'cible': 'Les rapports des vocables — les quatre espèces',
         'note': "Divergent (éloquent et orateur d’un même homme), massif (les individus égaux), gradué (la lumière par ses degrés), synonyme (les deux noms du blé) : chaque espèce est portée par son exemple — la méthode du livre : le cas illustre la catégorie."},
        {'cible': 'Le partagé annoncé',
         'note': "Le partagé — un vocable, plusieurs sens, comme l’œil — est annoncé pour la leçon suivante : la manẓūma ménage ses transitions — l’élève sait toujours où va le fil."},
    ],
    'points': [
        "Quatre avis sur l’origine des langues ; la révélation des noms à Adam relève du rapport transmis.",
        "L’analogie n’a pas de champ dans les langues : usages des peuples, non démonstrations.",
        "Quatre rapports : divergent, massif, gradué, synonyme — chacun par son exemple.",
    ],
}

C['pdf-mut23h3d-9'] = {
    'auteur': A,
    'resume': "Le mot partagé : la condition de l’imposition à chaque sens, le débat sur son emportement à ses sens d’un seul coup, le mot devenu arabe d’usage, et la substitution licite entre synonymes.",
    'notes': [
        {'cible': 'La condition du partagé — l’imposition à chaque sens',
         'note': "Le partagé ne vaut que si chaque sens a reçu sa propre imposition : la leçon pose la condition qui distingue le vrai mushārak du vocable polysémique de hasard — la condition précède le débat."},
        {'cible': 'L’emportement du partagé à ses sens d’un seul coup',
         'note': "Le débat : le partagé porte-t-il ses sens ensemble ou l’un après l’autre selon le contexte ? La leçon rend les deux voies et l’exemple du flux menstruel — la réponse influe sur tout le régime du doute dans le sens."},
        {'cible': 'Le mot devenu arabe d’usage dans le Livre',
         'note': "La plupart des uṣūlīs refusent l’occurrence du non-arabe dans le Livre — venu en langue arabe claire — mais le poème en compte quelques vocables : la balance, la niche de fenêtre, empruntés aux peuples voisins et entrés dans le texte ; un groupe refuse tout partage — ce qu’on y prend est sens propre, passage ou massif."},
        {'cible': 'La substitution entre synonymes — le grain et le blé',
         'note': "La substitution entre synonymes est juste sauf réservation légale ou précision du terme : l’exemple du grain et du blé montre où le droit attache un sens à un mot — la leçon clôt le chapitre du lexique."},
    ],
    'points': [
        "Partagé = imposition propre à chaque sens : la condition précède le débat.",
        "Emportement d’un coup ou par contexte : les deux voies rendues, l’exemple du flux menstruel.",
        "Le non-arabe dans le Livre : refusé par la plupart, compté par le poème — la balance, la niche de fenêtre.",
        "La substitution des synonymes passe sauf réservation légale — grain et blé.",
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
print(f'lot 1 ajouté : {added} — total usul-fiqh-tanawi-1 : {len(cm)}')
