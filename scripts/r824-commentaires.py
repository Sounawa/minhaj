#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R824-j — 9 commentaires pédagogiques v2 pour hadith-tanawi-1 (leçons manquantes)."""
import json, io

A = 'IA-1, tour R824 (11/12/2026)'
C = {}

C['13135'] = {
    'auteur': A,
    'resume': "La leçon fixe la définition de l’isolement (al-ʾizl), son statut juridique discuté et ses causes légales ou médicales : le hadith des Banū al-Muṣṭaliq ouvre la licéité, l’analyse en délimite les usages.",
    'notes': [
        {'cible': 'Le hadith d’Ibn Muhayriẓ auprès d’Abū Saʿīd al-Khudrī (Muwaṭṭaʾ, n° 1879)',
         'note': "C’est la pièce maîtresse : les compagnons hésitent — l’isolement leur paraît « meurtre caché » (al-waʾd al-khafī), fuite du destin — et le Prophète ﷺ répond « aucun mal à ce que vous ne le fassiez pas ». La réponse conjoint deux lectures relevées par al-Māzirī : l’abstention n’est pas obligation, ou bien la surabondance n’est pas nuisance."},
        {'cible': 'Le trace d’Ibn ʿAbbās et de sa servante (Muwaṭṭaʾ, n° 1884)',
         'note': "La pudeur de la servante qui avoue « je le fais » montre que la pratique existait en silence : le hadith lève l’ambiguïté sans l’ordonner. Servir la pédagogie du recueil : un jugement se prouve par la pratique reconnue, non par la seule permission."},
        {'cible': 'Le support du Ṣaḥīḥ — « nous pratiquions l’isolement et le Coran était révélé »',
         'note': "La leçon cite al-Bukhārī et Muslim pour montrer que l’isolement a coexisté avec la révélation : l’argument temporel ferme la porte à qui voudrait y voir une licence provisoire. C’est le tamhīd qui l’articule avec le hadith fondateur."},
        {'cible': 'Les causes listées dans l’analyse',
         'note': "La leçon distingue les causes légales (craindre la grossesse qui affaiblit, la maladie qui s’aggrave) des motivations relevées par al-Ghazālī (préserver la beauté, alléger la charge des enfants) : les premières fondent la licéité, les secondes l’expliquent sans la fonder — ne pas confondre les deux plans au contrôle."},
        {'cible': 'La mise en garde de clôture (texte fondateur)',
         'note': "L’isolement par crainte de la pauvreté est repoussé par le verset « ne tuez pas vos enfants par crainte de la pauvreté » (al-Isrāʾ 31) : la pourvoyance appartient à Dieu. La leçon sépare ainsi la cause légitime de la motivation repoussée — c’est la ligne d’examen de l’évaluation."},
    ],
    'points': [
        "Al-ʾizl = l’éjaculation hors de l’organe génital ; le terme technique se distingue du sens courant d’éloignement.",
        "La licéité est établie par le hadith des Banū al-Muṣṭaliq, appuyée par le trace d’Ibn ʿAbbās et le report du Ṣaḥīḥ.",
        "Les causes légales se séparent des motivations sociales : les premières disent le ḥukm, les secondes l’expliquent.",
        "L’isolement motivé par la pauvreté tombe sous le verset d’al-Isrāʾ : ne pas tuer les enfants par crainte du manque.",
    ],
}

C['13136'] = {
    'auteur': A,
    'resume': "Le deuil (al-iḥdād) de la viduve : sens lexical, passage du deuil de l’ignorance au deuil légal, règles des quatre mois et dix — l’interdit porte sur la parure, non sur la vie.",
    'notes': [
        {'cible': 'Le sens lexical — l’empêchement (al-imtinaʿ)',
         'note': "Iḥdād vient de l’empêchement : la femme se retient des joys et des parures pour l’époux défunt. La racine éclaire les règles qui suivent — tout le chapitre est une précision de ce que la langue a déjà borné."},
        {'cible': 'Le deuil entre l’ignorance et l’islam',
         'note': "La leçon oppose les excursions jāhilites (un an dans la tente, la bouse, la nushra, les cris) aux bornes fixées par la Loi : un an devient quatre mois et dix, les pratiques impures cèdent au halāl. Le fil directeur : l’islam ne supprime pas le deuil, il le purge et le borne."},
        {'cible': 'La bouse (al-baʿra) et la nushra dans l’explication lexicale',
         'note': "Ces deux termes sont des vestiges du deuil ancien : la première — excrement durci dont on se frottait —, la seconde — incantation qui « dénoue » (yanshuru) la maladie. Les connaître évite d’y voir des pratiques légales : la leçon les cite pour les écarter."},
        {'cible': 'La règle des manifestations — « l’interdit du deuil porte sur la parure seule, point sur la vie »',
         'note': "Formule-clef de l’analyse : la viduve s’abstient de parfum, bijoux, teinture, vêtements d’apparat ; elle sort de jour par besoin, de nuit par nécessité ; le kohl contraint est permis. Ce calibrage — la parure, non la vie — est la réponse attendue au contrôle."},
        {'cible': 'La note du traducteur sur la série',
         'note': "L’ordre pédagogique du site intercale la leçon de l’isolement entre la viduité et celle-ci : lire le badge « leçon 24/31 » sans y voir une erreur de numérotation du manuel — deux séries d’origine coexistent dans le scan."},
    ],
    'points': [
        "Iḥdād = l’empêchement : la viduve s’abstient des parures et des joys, quatre mois et dix jours.",
        "Le deuil islamique borne et purifie le deuil jāhilite : un an devient quatre mois et dix, les pratiques impures cèdent.",
        "L’interdit touche la parure — parfum, bijoux, teinture, vêtements d’apparat — jamais la vie licite.",
        "Le kohl contraint et la sortie par nécessité restent permis : la règle sait faire place à la contrainte.",
    ],
}

C['13623'] = {
    'auteur': A,
    'resume': "Suite des illicites de l’allaitement : le nombre des tétées d’après le dire d’ʿĀʾisha (dix puis cinq), le renvoi des savants au ẓāhir du verset des prohibées, et les deux jugements qui découlent de l’allaitement prohibé.",
    'notes': [
        {'cible': 'Le dire d’ʿĀʾisha — dix tétées abrogées par cinq (Muwaṭṭaʾ n° 1918)',
         'note': "La leçon lit « le Messager trépassa tandis qu’elles étaient de ce qui se lit du Coran » comme la mention d’un Coran abrogé : les dix furent une lecture coranique, puis cinq — puis le verset des prohibées vint sans compte. C’est la pièce qui rend le débat sur le nombre intelligible."},
        {'cible': 'Le renvoi des savants au verset malgré les hadiths connus',
         'note': "La règle d’or citée : quand traditionnistes et imams rapportent un hadith sans l’agir, une cause existe — abrogation ou opposant. On revient au ẓāhir du Coran, et l’empêcheur avance devant le permetteur, car il est le plus prudent. Voilà pourquoi la majorité ne retient ni dix ni cinq comme compte probant."},
        {'cible': 'Le premier jugement — la prohibition du mariage par l’allaitement',
         'note': "La mère de lait vaut la mère engendrante, la sœur de lait la sœur de filiation : le verset d’an-Nisāʾ (4:23) proclame la prohibition sans compter. La leçon fonde là l’égalité des deux filiations en prohibé."},
        {'cible': 'La sagesse — l’allaitement crée une « parenté » que l’intimité a nourrie',
         'note': "La leçon invoque al-Baqara (2:233) pour la durée ordinaire et la préférence du lait maternel : la prohibition protège l’enfant nourri comme un enfant né. La prudence première est levée ensuite par l’absence de préjudice observé — c’est le mouvement de toute la section."},
    ],
    'points': [
        "ʿĀʾisha rapporte dix tétées abrogées en cinq : le débat du nombre naît de ce dire, la majorité n’en retient aucun compte probant.",
        "Le silence des savants sur un hadith connu signale abrogation ou opposant — l’empêcheur avance.",
        "L’allaitement prohibe ce que la filiation prohibe : mères et sœurs de lait aux rangs du sang (an-Nisāʾ 4:23).",
        "La sagesse : protéger l’enfant nourri — le verset d’al-Baqara fixe deux années complètes comme durée ordinaire.",
    ],
}

C['13624'] = {
    'auteur': A,
    'resume': "Définition et jugement de l’allaitement prohibant, puis ses quatre conditions — lait né d’un mariage valide, arrivée au gosier, allaitement dans les deux années, la tétée unique — et ce que le verset des prohibées couvre déjà.",
    'notes': [
        {'cible': 'La définition terminologique',
         'note': "La succion ou la boisson, en deçà des deux années, du lait d’une femme : chaque borne de la définition annonce une condition de l’analyse. La leçon enseigne à tirer les règles d’une définition bien faite."},
        {'cible': 'La première condition — un lait né d’un mariage valide',
         'note': "Le lait proclame la parenté par le mariage qui le porte : le cas du lait sans grossesse est renvoyé aux livres des branches, et la leçon tient la règle du lait né d’une grossesse de mariage valide — borne du manuel, non fermeture du débat."},
        {'cible': 'La seconde condition — l’arrivée du lait au gosier',
         'note': "Effectivement ou par doute — la précaution prohibe en cas de doute : la leçon distingue la condition selon la majorité de son extension prudentielle par certains. C’est l’exemple type du passage du ḥukm à l’iḥtiyāṭ."},
        {'cible': 'La quatrième condition — le peu et l’abondant, la tétée unique',
         'note': "La leçon tranche : le peu comme l’abondant prohibe dès lors que la condition est remplie — la tétée unique compte, contre les lectures qui l’écartent. Le hadith retenu comme texte en la prohibition prime la lecture énumératrice du Livre : la Sunna comble ce que l’énumération ne nomme point."},
        {'cible': 'La clôture sur an-Nisāʾ (4:23) et les exceptions couvertes par le sang',
         'note': "Les exceptions listées sont celles que le sang a déjà couvertes au premier degré : l’allaitement n’y ajoute rien — « le prohibé ne se double point ». La note du traducteur précise que le verset est cité selon le cache coranique, vérifié avant rédaction."},
    ],
    'points': [
        "Allaitement prohibant = succion ou boisson du lait d’une femme en deçà des deux années.",
        "Quatre conditions : lait né d’un mariage valide, arrivée au gosier, allaitement dans les deux années, le peu comme l’abondant — la tétée unique compte.",
        "La Sunna comble l’énumération du Livre : la mention du verset est énumératrice, non limitative.",
        "Les prohibés de sang couverts par le verset ne se doublent point par le lait.",
    ],
}

C['13625'] = {
    'auteur': A,
    'resume': "La compensation (mutʿa) de la répudiée : concept coranique, statut avant et après la consommation, montant et sagesse — consoler la souffrance de la séparation, droit des bienfaiteurs.",
    'notes': [
        {'cible': 'Le concept — ce que le mari donne pour compenser la souffrance',
         'note': "La leçon ancre la compensation dans le verset d’al-Baqara (2:234) — « il n’est pas de blâme contre vous pour ce qu’elles feront de leurs personnes selon les mœurs » : l’ordre y est susceptible de wājib ou de recommandé — tout le chapitre du statut naît de cette ambiguïté du phrasé coranique."},
        {'cible': 'Le statut avant la consommation',
         'note': "Abū Ḥanīfa obligé la compensation pour celle qu’on répudie avant consommation sans dot fixée ; le dire d’Ibn ʿUmar exclut de la compensation celle répudiée avant consommation avec dot fixée — sa part est la moitié de la dot — et par l’exclusion on déduit : celle sans dot fixée vaut celle consommée. La leçon enseigne à raisonner par exclusion."},
        {'cible': 'La position de Mālik sur le montant',
         'note': "La compensation se règle sur la mutʿa du divorce : selon le rapport retenu, celle qui a été consommée reçoit selon ce qui convient à son rang — la mesure suit la situation de l’épouse, non un tarif abstrait. Le montant n’est donc jamais détaché de la personne."},
        {'cible': 'La sagesse — consoler, non punir',
         'note': "La compensation console la souffrance de la séparation : c’est pourquoi celle qui choisit le divorce pour un prétexte sans dommage — ou dont le mari est bon — n’y a pas droit ; et l’institution est un ordre des deux époux par sens, non du seul mari. La sagesse éclaire les bornes du montant au lieu d’ajouter des règles."},
    ],
    'points': [
        "La mutʿa compense la souffrance de la répudiée ; l’ordre coranique (al-Baqara 2:234) oscille entre wājib et recommandé.",
        "Avant consommation : compensation obligée sans dot fixée ; avec dot fixée, la moitié de la dot et pas de compensation.",
        "Le montant suit le rang de l’épouse et la situation — pas de tarif détaché de la personne.",
        "Pas de compensation pour celle qui choisit la séparation sans dommage : la sagesse borne le droit.",
    ],
}

C['13649'] = {
    'auteur': A,
    'resume': "Les illicites du mariage : le rassemblement entre la femme et sa tante dans une seule attache, le principe d’interdiction de la mère ou de la fille par le mariage, et le débat — le zinā rend-il illicite le licite ?",
    'notes': [
        {'cible': 'Le hadith du rassemblement — « on ne rassemble point entre la femme et sa tante paternelle… »',
         'note': "L’interdit frappe le rassemblement dans une seule attache : épouser les deux ensemble annule les deux mariages — aucune n’est plus digne de subsister — ; les épouser successivement annule la seconde, car le rassemblement s’est réalisé par elle. Le trace d’Abū Hurayra déploie la règle aux deux côtés de chaque paire."},
        {'cible': 'La sagesse de l’interdiction du rassemblement',
         'note': "Le respect du lien de parenté : la tante tient, envers sa nièce, le rang de la mère — la réunir à la nièce sous la même autorité manque à ce rang. La leçon relie la règle à sa raison plutôt qu’à une liste de cas."},
        {'cible': 'Le principe — la mère ou la fille par le mariage',
         'note': "Épouser la mère rend illicite sa fille ; épouser la fille rend illicite sa mère — la leçon en déroule le fil sur an-Nisāʾ (4:23) et distingue les clauses qui portent condition (les belles-filles — la consommation) de celles qui n’en portent point (les mères des femmes)."},
        {'cible': 'Le dire de Zayd ibn Thābit — « la condition n’est que dans les rabāʾib »',
         'note': "La mère est « ambiguë » : point de condition en elle. La règle uṣūliyya citée — « les conditions grammaticales sont des causes légales » — fait de la non-consommation une cause qui rend licite le mariage avec la fille : le phrasé du verset porte le jugement."},
        {'cible': 'Le débat — le zinā rend-il illicite le licite ?',
         'note': "La leçon met face à face les deux écoles du débat sans le trancher au-delà du manuel : la réponse du recueil reste celle des textes cités. La note du traducteur annonce la leçon à venir sur la wilāya et son régime dans la législation marocaine."},
    ],
    'points': [
        "On ne rassemble pas la femme et sa tante dans une seule attache : ensemble, les deux mariages tombent ; successivement, la seconde.",
        "La raison du rassemblement : la tante y tient le rang de la mère.",
        "Épouser la mère prohibe sa fille, épouser la fille prohibe sa mère ; la condition de consommation ne vaut que dans les rabāʾib.",
        "Les conditions grammaticales sont des causes légales : le phrasé du verset porte le jugement.",
        "Le zinā et le licite : débat rendu aux textes, sans tranchage au-delà du manuel.",
    ],
}

C['13740'] = {
    'auteur': A,
    'resume': "Le divorce avant la consommation — le triple divorce n’oblige pas, un seul suffit — et le divorce du malade : l’héritage établi contre le dessein du divorçant, nature de la maladie et jugement de la répudiée.",
    'notes': [
        {'cible': 'Le jugement du triple divorce avant la consommation',
         'note': "Le dire du Muwaṭṭaʾ (n° 1801) : « s’il l’a dissous avant de la toucher, elle va comme la vierge : l’un la dissout, et les trois la rendent prohibée jusqu’à ce qu’elle épouse un autre époux » — le compte se règle sur la seule absence de consommation : vierge et vidue égales. Les trois n’obligent point ; un divorce unique suffit."},
        {'cible': 'Le divorce décisif (al-batta) dans l’explication lexicale',
         'note': "Du batt, la coupure : trois divorces, ou un unique valant le dernier des trois — comme si l’époux coupait l’inviolabilité et n’en gardait rien en sa main. La leçon relie l’étymologie au jugement : la formule décisive supprime le retour."},
        {'cible': 'La philosophie de l’héritage du malade',
         'note': "La Sharīʿa traite l’époux au rebours de son dessein : ce qu’il voulut comme coupure — priver l’épouse de l’héritage — la Loi en fait un lien qui lui survit. La règle répond au préjudice, non à la formule."},
        {'cible': 'La nature de la maladie avec laquelle se fait l’héritage',
         'note': "Les jurisconsultes divergent sur la détermination de la maladie — la leçon en rend les lignes sans fermer le débat : c’est l’affaire qui compte, non la dénomination. L’examen attend la distinction entre maladie héritière et maladie ordinaire."},
        {'cible': 'La clôture sur Ḥabbān — la nourriture et l’héritage joints',
         'note': "La répudiée du malade qui allaitait ne compte point de retraite tant qu’elle allaite : une année passa, le mari périt, elle n’eut point de règles — ʿUthmān jugea l’héritage pour elle. La retraite non écoulée ne coupe point le lien que la maladie a fixé : le cas joint les deux chapitres du livre."},
    ],
    'points': [
        "Avant consommation, le triple divorce n’oblige point : un divorce unique dissout comme pour la vierge (Muwaṭṭaʾ n° 1801).",
        "Al-batta — la coupure : le divorce décisif supprime le retour, étymologie et jugement liés.",
        "L’héritage du malade répond au préjudice : ce que le divorçant voulut couper, la Loi en fait un lien.",
        "La retraite de la nourrice ne coupe point l’héritage fixé par la maladie — le cas de Ḥabbān joint les deux chapitres.",
    ],
}

C['13758'] = {
    'auteur': A,
    'resume': "Annexe de clôture : la liste des sources du recueil — lecture méthodologique, non ornement — et son sens : de l’édition au droit positif, la chaîne qui relie le Muwaṭṭaʾ à la Moudawwana.",
    'notes': [
        {'cible': '« Une liste de sources n’est pas un ornement… elle est la signature même de la méthode »',
         'note': "La leçon-appareil enseigne à lire une bibliographie : chaque entrée dit une voie de preuve — recueils de hadith, commentaires, livres de fiqh. Savoir qui est cité, c’est savoir de quoi la leçon se défend."},
        {'cible': 'Les livres de hadith — les Six et leurs éditions',
         'note': "Les Sunan d’at-Tirmidhī, an-Nasāʾī, Ibn Mājah, etc., cités avec éditeurs et années : la leçon montre que le hadith se cite par édition contrôlée — l’élève apprend que la référence a une matérialité, pas seulement un titre."},
        {'cible': 'Les commentaires — al-Muntaqā d’al-Bājī, le Fatḥ al-Bārī d’Ibn Ḥajar',
         'note': "Le commentaire canon du Muwaṭṭaʾ et le commentaire du Ṣaḥīḥ : la liste situe al-Zurqānī — le commentaire propre du manuel — dans la chaîne des sharḥ. C’est l’arbre savant derrière chaque glose des leçons."},
        {'cible': 'L’entrée 29 — la Moudawwana (Code de la famille marocain, loi n° 70.03)',
         'note': "Sa présence au terme d’une liste de fiqh mālikī dit que l’enseignement du hadith débouche sur le droit positif en vigueur : la Moudawwana de 2004 se réclame de l’école mālikī — la boucle se ferme entre le recueil et la loi du pays."},
    ],
    'points': [
        "La liste des sources est la signature de la méthode : chaque entrée est une voie de preuve.",
        "Le hadith se cite par édition contrôlée — éditeurs et années font partie de la référence.",
        "Al-Zurqānī se situe dans la chaîne des commentaires : al-Muntaqā, Fatḥ al-Bārī.",
        "L’entrée finale — la Moudawwana — relie le hadith enseigné au droit positif marocain.",
    ],
}

C['13768'] = {
    'auteur': A,
    'resume': "Dernière pièce du volume : l’index des figures citées — les compagnons, les narrateurs, les imams des chaînes — et son sens : connaître le peuple des chaînes pour lire les leçons en toute confiance.",
    'notes': [
        {'cible': '« Une chaîne de transmission n’est pas une formule : c’est une suite de personnes »',
         'note': "Le préambule donne la clé d’usage : chaque nom des leçons renvoie à une notice — celui qui connaît les figures vérifie les attributions au lieu de les subir. L’index est un outil de travail, pas un lexique décoratif."},
        {'cible': 'Les califes bien guidés et ʿUmar ibn ʿAbd al-ʿAzīz',
         'note': "Les notices majeures (Abū Bakr martyr en 23 H, ʿUmar, ʿUthmān, ʿAlī) portent ce que les leçons supposent : justice, ascèse, obstination sur la vérité. ʿUmar ibn ʿAbd al-ʿAzīz — petit-fils d’ʿUmar par sa mère Umm ʿĀṣim — joint la chaîne des narrateurs à celle des gouvernants."},
        {'cible': 'La notice d’az-Zubayr ibn ʿAbd ar-Raḥmān — l’erreur de composition signalée',
         'note': "La notice imprimée reproduit par erreur celle de Yaḥyā ibn Saʿīd ; la leçon le consigne au lieu de l’inventer : c’est l’exemple type de la garde du corpus — signaler la lacune de la source, ne pas la combler par invention."},
        {'cible': 'ʿĀṣim ibn ʿAdī et le ṣahm de Badr',
         'note': "« De ceux pour qui le sort fut tiré à Badr » : l’institution du ṣahm — une part tirée pour les absents que la raison empêchait de campagne. L’index retient la figure pour le jugement qui la concerne, non pour l’anecdote de l’âge."},
        {'cible': 'Umm Sharīk et Ḥumayd aṭ-Ṭawīl — femmes rapportrices et narrateurs fiables',
         'note': "La notice d’Umm Sharīk (épouse de ʿUthmān ibn Maẓʿūn, rapportée d’elle par Saʿd, ʿUrwa et Saʿīd ibn al-Musayyib) et celle de Ḥumayd (le fiable, mort debout en prière en 142 H) donnent le goût du genre : une notice = nisba, fiabilité, qui rapporta de qui."},
    ],
    'points': [
        "L’index des figures sert à vérifier les attributions : nom → notice → fiabilité.",
        "Les notices portent nisba, fiabilité, générations : la chaîne est un peuple, pas une formule.",
        "La lacune d’az-Zubayr est signalée, non comblée : la garde du corpus préfère le vide honnête à l’invention.",
        "Le ṣahm de Badr — la part tirée pour les absents — se lit sur la figure d’ʿĀṣim ibn ʿAdī.",
    ],
}

P = 'content/commentaires/hadith-tanawi-1.json'
d = json.load(io.open(P, encoding='utf-8'))
cm = d['commentaires']
added = 0
for did, entry in C.items():
    if did in cm:
        print('déjà présent :', did, '— sauté')
        continue
    cm[did] = entry
    added += 1
json.dump(d, io.open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'commentaires ajoutés : {added} — total hadith-tanawi-1 : {len(cm)}')
