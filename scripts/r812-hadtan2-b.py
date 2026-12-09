#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R812 — hadith-tanawi-2 poses B : leçons 8-14 (أحكام الصرف 2 → الحوالة والاحتكار)."""
import sys, json, io
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r812_hadtan2_lib import build_lesson, pose_lessons, REPO, BOOK

parsed = json.load(io.open(f"{REPO}/tr-tmp/r812-parsed.json", encoding="utf-8"))
book = json.load(io.open(f"{REPO}/content/books/{BOOK}.json", encoding="utf-8"))
TITLES = {x["docId"]: (x["titleAr"], x["titleFr"]) for x in book["lessons"]}

SECS = {
"pdf-hadtan2-8": [
 ("Objectifs", "consolider les règles du ṣarf et les appliquer à des modèles : la vente des bijoux contre numéraire, et le change des monnaies fiduciaires mesuré sur l'or et l'argent."),
 ("Mise en route", "après la condition de réciprocité et les règles de l'excès dans la monnaie, le cours se complète par des applications qui affirment la compétence juridique."),
 ("Suite du Muwaṭṭaʾ et du commentaire d'al-Zarqānī", "al-Zarqānī examine des branches multiples : la vente de bijoux d'or et d'argent contre numéraire — licite sans parité, les genres étant différents, la réciprocité seule étant requise ; la vente de la parure ouvrée contre de l'or au poids — détail : la façon de l'ouvrage entre dans son appréciation selon la mesure légale ; le change où une contrepartie reste retenue : la condition est la prise entière — ce qui demeure chez l'un sans réception corrompt le contrat."),
 ("Application", "les monnaies fiduciaires actuelles — après leur détachement de l'étalon or — sont ramenées par le fiqh contemporain au rang de la monnaie : parité dans le genre même, réciprocité dans leur échange mutuel. Cette analogie reste à recouper avec les ouvrages de fiqh comparé de référence."),
 ("Activité d'application", "je résous des cas : une femme a vendu une bague d'or contre des dirhams (jugement et ʿilla) ; un commerçant a échangé un dollar contre un dirham à délai (jugement et ʿilla) ; la vente d'une parcelle contre des dinars (hors champ du ṣarf)."),
 ("Questions", "1) Quel est le jugement du change des bijoux contre numéraire ? 2) L'analogie des monnaies de papier : à titre d'équivalence ou de supériorité ? 3) Quand le ṣarf est-il nul ?"),
],
"pdf-hadtan2-9": [
 ("Objectifs", "connaître la murāṭaba et la mubādala entre les genres de grains et de fruits ; fixer les règles de l'excès dans les deux ; établir les liens usuraires."),
 ("Mise en route", "la murāṭaba est l'échange de la denrée granulée dans le genre même ; la mubādala est plus large : l'échange des biens entre eux ; l'usure y est plus redoutée dans les grains et les fruits."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "ce qui est rapporté au livre des ventes du Prophète et des Compagnons sur l'éloignement de l'usure entre les genres comestibles : le récit de Bilāl b. Rabāḥ — il apporta au Prophète des dattes médiocres qu'il échangea contre une meilleure qualité ; il lui fut dit : « ne fais pas cela, cela est de l'usure… » — et on lui ordonna de vendre le médiocre puis d'acheter le bon avec son prix (texte du matn à recouper du Muwaṭṭaʾ)."),
 ("Gloses lexicales", "al-murāṭaba : la vente de denrée contre denrée du même genre avec excès ; al-mubādala : la vente d'un objet contre un objet ; le médiocre et le bon : la différence de qualité entre les deux contreparties."),
 ("Analyse en langue facile", "fondement de l'usure dans les denrées : l'excès dans le genre (interdiction légale absolue) et le délai (interdit dans le ṣarf et le salam). Le récit de Bilāl y fonde la règle : le Prophète a justifié par la vente de la denrée médiocre puis l'achat du bon avec le prix — l'échange direct cache une augmentation qui ouvre la route de l'exploitation. Quant à la complaisance entre contractants hors champ de l'usure, elle est hors de l'interdit, et l'école y a un chemin précis : nul genre contre le même genre avec excès, en garde contre l'avidité. Règle : si l'échange se fait sans prix ni garantie (don), les conditions tombent et demeure la valeur morale."),
 ("Activité d'application", "je classe des modèles : blé contre blé avec excès (jugement et ʿilla) ; dattes contre blé avec réciprocité (jugement) ; blé offert au voisin (jugement moral)."),
 ("Questions", "1) Définir la murāṭaba et la mubādala. 2) Quelle est l'exacte portée de l'interdiction dans le ḥadīth de Bilāl ? 3) Comment la vente interdite se transforme-t-elle en don licite ?"),
],
"pdf-hadtan2-10": [
 ("Objectifs", "fixer le jugement de la revente des denrées avant réception ; apercevoir la sagesse de l'interdiction de les faire circuler avant qu'elles ne deviennent une propriété reçue en main."),
 ("Mise en route", "les transactions rapides tournaient autour de la nourriture : l'homme achète la denrée puis la revend avant de l'avoir reçue ; la loi a conditionné la vente à la réception."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "d'ʿAbd Allāh b. ʿUmar : « qui achète une denrée ne la revende pas avant de l'avoir reçue pleinement ». Le ḥadīth insiste sur la réception pleine : que la denrée soit prise en entier avant que la disposition n'y soit licite."),
 ("Gloses lexicales", "al-qabḍ : la maîtrise du bien selon l'usage de chaque genre — le transport pour le mesuré et le pesé, le délaissement pour les immeubles ; al-istīfāʾ : la réception complète qui rend la marchandise cessible."),
 ("Analyse en langue facile", "lʿilla de l'interdiction chez Mālik : l'usure qui s'introduit par le retard de la réception — qui vendrait la denrée avant de la recevoir vendrait un bien dont il n'a pas la maîtrise ; la correspondance entre la marchandise et son prix se trouble, et il pourrait la vendre contre un équivalent de denrée : l'usure tombe. La règle de réception préserve les acteurs du commerce de l'ambiguïté : la vente des biens contractés ne se lie pleinement à l'objet qu'après réception, et ce qui n'est pas arrivé pur à l'acheteur n'est pas cessible. Chez les contemporains : vendre des grains en entrepôt avant leur arrivée — les règles mālikites exigent la prudence du qabḍ ḥukmī qui peut équivaloir au qabḍ réel."),
 ("Activité d'application", "je médite le sens du ḥadīth dans les ventes de détail modernes : la livraison par mandat (ordre de réception) équivaut-elle à la réception réelle ? J'appuie ma réponse sur une preuve."),
 ("Questions", "1) Quel est le jugement de la revente avant réception ? 2) Quelle en est lʿilla ? 3) Justifier la différence entre la réception réelle et la réception légale."),
],
"pdf-hadtan2-11": [
 ("Objectifs", "connaître la figure de la vente ʿīna ; apercevoir son jugement chez les mālikites ; réaliser que fuir le voile de l'usure par les ruses est une exigence religieuse."),
 ("Mise en route", "des marchands voulurent se purifier de l'usure par la ruse : l'homme vend la marchandise à crédit, puis la rachète aussitôt au comptant à prix moindre — une vente différée dont la surcharge retombe sur le comptant : c'est l'usure sous un autre nom."),
 ("Ḥadīths et transmissions du Muwaṭṭaʾ", "d'après Mālik, d'après plus d'un de ses compagnons : qu'ʿUmar — ou d'autres Compagnons — désapprouvait ce commerce largement pratiqué ; et Mālik a dit : « la vente ʿīna n'est pas licite chez nous : elle est une voie vers l'usure ». Un propos y renvoie : ceux que séduisent les ruses ramènent par elle l'usure interdite (transmission à documenter d'al-Zarqānī — le choix du texte dépend de la recoupe de l'original)."),
 ("Gloses lexicales", "bayʿ al-ʿīna : vendre un bien à crédit puis le racheter immédiatement au comptant à prix inférieur ; al-ḥīla al-sharʿiyya : les formes apparentes distinctes des fins interdites."),
 ("Analyse en langue facile", "Mālik a interdit la ʿīna pour corrompre la voie (sadd al-dharīʿa) : son apparence est double vente, sa réalité un prêt avec majoration — elle ramène le musulman au temps de l'usure interdite. Règle d'intérêt de l'école : restreindre l'apparent par la finalité — nul relâchement dans l'intention usuraire interdite, quel que soit l'élargissement des formes des contrats. L'école y a des branches de distinction : si la première intention contractuelle se tourne vers un besoin réel, la vente peut être licite ; le redouté est que la visée soit la restitution du numéraire comptant contre un prix différé. Morale : fuir l'équivoque est la voie la plus directe vers la rectitude des échanges."),
 ("Activité d'application", "je compare la ʿīna aux mécanismes contemporains (vente à crédit composée) et je dégage le critère de Mālik : la finalité du contrat et sa substance, avant sa forme."),
 ("Questions", "1) Définir la ʿīna avec sa figure. 2) Quel est son jugement chez Mālik ? En énoncer lʿilla. 3) Quelle est la différence entre la vente à crédit licite et la ʿīna interdite ?"),
],
"pdf-hadtan2-12": [
 ("Objectifs", "connaître le salam et sa nécessité ; fixer ses règles et conditions sur les denrées ; sentir le taysīr en faveur des cultivateurs et des besogneux."),
 ("Mise en route", "le cultivateur besogneux a besoin de provisions avant sa récolte ; sans le salam, il serait contraint de vendre sa récolte sur pied à prix bradé. Le salam est une licence conditionnée."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "d'Ibn ʿAbbās : « le Messager de Dieu arriva à Médine et les gens faisaient l'avance sur les fruits pour un an et deux ans ; il dit : quiconque fait une avance, que ce soit en une mesure connue, un poids connu, à un terme connu ». Le ḥadīth fonde le cadrage du salam : une denrée mesurée ou pesée, de description et de mesure connues, différée à un terme connu."),
 ("Gloses lexicales", "al-salam/al-salaf : la vente d'une chose différée contre un prix comptant ; raʾs al-māl du salam : le prix versé immédiatement ; al-muslam fīhi : la denrée différée ; al-muslim et al-mustaslim : l'acheteur et le vendeur."),
 ("Analyse en langue facile", "le salam est exception à la règle de ne vendre que ce qu'on peut livrer ; sa cause : le besoin général des cultivateurs et des artisans qui dépensent avant la production puis livrent après le terme. Ses conditions, d'après Ibn ʿAbbās : l'objet mesuré ou pesé connu, sa description connue, son terme connu, et son prix réceptionné avant la séparation. La meilleure voie d'application : ne pas salamer un fruit désigné en particulier, mais une description vérifiable — le désigné peut périr par une calamité et le litige demeurer. Mālik permet le salam sur les denrées, le bétail et les ʿurūḍ à condition que les conditions se réalisent, et l'interdit où règne un hasard manifeste. Sagesse : le présent contre le futur, sans dettes usurales — une économie agricole qui continue sans crédit usuraire."),
 ("Activité d'application", "je compare le salam licite à la vente à terme contemporaine en fiqh comparé, et je dégage les différences de conditions."),
 ("Questions", "1) Définir le salam et énoncer la cause de sa légitimité. 2) Quelles sont ses quatre conditions ? 3) Mesurer sur lui la vente des fruits avant la récolte."),
],
"pdf-hadtan2-13": [
 ("Objectifs", "fixer les règles de la vente de denrée contre denrée ; distinguer ce qui y est permis à conditions de ce qui est interdit par excès ou délai."),
 ("Mise en route", "après le détail des catégories usuraires — dattes et ṣarf —, les règles se rassemblent au chapitre de la denrée contre denrée en général, et les jugements se particularisent dans les nuances fines entre genre et espèce."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "le ḥadīth d'ʿUbāda b. al-Ṣāmit sur les six catégories règle le chapitre ; et ce qui est rapporté de Mālik : que le blé, l'orge, les dattes, les raisins secs et l'aqt (selon certains) sont des espèces semblables dont l'excès et le délai sont interdits absolument, avec la licence de l'échange entre genres différents à condition de réciprocité."),
 ("Gloses lexicales", "jins/ṣinf : la coïncidence économique dans l'usage et l'évaluation ; mumāthala : l'égalité en mesure (pour les mesurés) et en poids (pour les pesés) ; nasīʾa : le délai hors l'assemblée du contrat."),
 ("Analyse en langue facile", "règles rassemblées de la denrée : (1) le genre même (datte contre datte) : ni excès ni délai ; (2) les genres différents (datte contre blé) : l'excès est permis, le délai interdit ; (3) ce qui n'est pas des six catégories (d'autres comestibles) se mesure sur elles dans l'interdiction de l'excès chez Mālik, même si l'unité de genre y est faible. L'espèce chez Mālik demande un détail : la différence de variété des dattes (siḥwānī et barnī par exemple) — un groupe dit : un seul genre, les deux variétés étant unies par le nom et l'évaluation ; d'autres disent : l'excès y est permis sans le délai. La loi vise ainsi à écarter l'exploitation de la nourriture des gens tout en notant les usages des marchands."),
 ("Activité d'application", "je résous des exemples : bon blé contre blé médiocre ; dattes contre blé avec excès ; blé contre dattes à délai — et j'écris le jugement de chacun avec son ʿilla."),
 ("Questions", "1) Quelle est la règle de la vente d'un genre contre son genre ? 2) Quel est le jugement des genres différents ? 3) Quelle est lʿilla du durcissement des jugements sur la denrée ?"),
],
"pdf-hadtan2-14": [
 ("Objectifs", "connaître la hawāla et l'iḥtikār ; fixer le jugement de chacun ; apercevoir ce que l'interdiction de la monopolisation contient comme protection des couches faibles."),
 ("Mise en route", "deux questions de financement et de marché : transférer sa dette à autrui par une hawāla assurée ; ou monopoliser toute la nourriture du marché pour la vendre à prix gonflé. Un jugement pour chacune : licence de la première, interdiction de la seconde."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "d'Abū Hurayra : « le retard du riche est injustice ; quand l'un d'vous est suivi vers un solvable, qu'il soit suivi » — la hawāla y trouve sa légitimité ; et de Muʿammal b. Ismāʿīl : « seul le fautif accapare », et du Prophète : « qu'ils ne se précipitent pas les uns sur les ventes des autres… et nul n'accapare la nourriture » (chaînes à documenter à l'intégration)."),
 ("Gloses lexicales", "al-ḥawāla : le transfert de la dette de la responsabilité de l'assignateur à celle de l'assigné, avec acceptation de l'assigné ; al-iḥtikār : l'achat massif de la nourriture et sa rétention en attente de la hausse, avec abstention de vendre au temps du besoin ; al-malīʾ : le capable de payer."),
 ("Analyse en langue facile", "la hawāla est licite et recommandée chez les mālikites pour ce qu'elle contient de facilitation : le débiteur se décharge du poids de la dette et le créancier se tranquillise vers un solvable connu ; à la vérification, elle ne se conclut qu'avec l'accord des trois parties. Quant à l'iḥtikār, il est interdit de façon absolue pour ce qu'il contient d'injustice envers les besoins des gens à prix imposés ; le ḥadīth invite le débiteur insolvable au transfert vers le solvable, et la règle légale des échanges demeure : pas de préjudice ni de représailles. L'iḥtikār de la nourriture a un sens contemporain large : l'amoncellement de nourriture et de médicaments en temps de crise — la loi ne permet à personne de tyranniser la subsistance du commun."),
 ("Activité d'application", "j'extrais la différence d'objet entre la hawāla (intérêt commun) et l'iḥtikār (injustice sociale), et je la transfère sur un exemple contemporain."),
 ("Questions", "1) Définir la hawāla, ses parties et son jugement. 2) Quel est le jugement de l'iḥtikār et son ʿilla ? 3) Quel est le sens de l'interdiction de retenir la nourriture en temps de crise ?"),
],
}

RETENIR = {
"pdf-hadtan2-8": [
 "Bijoux ouvrés contre numéraire : licite sans parité — genres différents, réciprocité seule requise.",
 "Les monnaies fiduciaires modernes s'assimilent à la monnaie canonique : mêmes conditions de parité et de réciprocité (analogie à recouper).",
 "Tout ṣarf à délai, ou avec rétention d'une contrepartie, est nul chez Mālik faute de réciprocité entière.",
],
"pdf-hadtan2-9": [
 "La murāṭaba : denrée contre denrée du même genre avec excès — usure déguisée, interdite.",
 "Le récit de Bilāl fonde la voie licite : vendre le médiocre, puis acheter le bon au prix du marché.",
 "Le don libère de ces conditions : la complaisance n'est pas l'usure.",
],
"pdf-hadtan2-10": [
 "Interdiction de revendre la denrée avant réception pleine (ḥadīth dʿIbn ʿUmar).",
 "ʿilla : l'usure qui s'introduit quand la contrepartie se détache du bien non maîtrisé.",
 "Le qabḍ ḥukmī peut équivaloir au qabḍ réel selon les conditions — prudence exigée.",
],
"pdf-hadtan2-11": [
 "ʿīna : vente à crédit puis rachat immédiat au comptant à prix réduit — reconstitution du prêt à intérêt.",
 "Mālik l'interdit par sadd al-dharīʿa : la finalité du contrat prime sa forme.",
 "La vente à crédit ordinaire demeure licite quand un besoin réel fonde le contrat.",
],
"pdf-hadtan2-12": [
 "Salam : prix comptant contre denrée mesurée ou pesée, décrite, à terme connu (ḥadīth dʿIbn ʿAbbās).",
 "Quatre conditions : mesure ou poids, description, terme, réception du prix avant la séparation.",
 "Licence encadrée qui finance l'agriculture et l'artisanat sans crédit usuraire — non une règle générale.",
],
"pdf-hadtan2-13": [
 "Genre contre genre : parité et immédiateté — ni excès ni délai.",
 "Genres différents : excès possible, délai toujours interdit.",
 "Variétés d'une même denrée (siḥwānī/barnī) : discussion dans l'école — l'objet reste écarter la spéculation sur la nourriture.",
],
"pdf-hadtan2-14": [
 "Hawāla : transfert de dette vers un solvable, sans majoration, avec l'accord des trois parties — facilitation légitime.",
 "« Le retard du riche est injustice » et « seul le fautif accapare » : l'iḥtikār est interdit de façon absolue.",
 "La subsistance du commun est protégée : nul monopole sur la nourriture, surtout en temps de crise.",
],
}

L = []
for n in range(8, 15):
    doc = f"pdf-hadtan2-{n}"
    p = parsed[f"pdf-hadtan2-{n:02d}"]
    ta, tf = TITLES[doc]
    L.append(build_lesson(n, doc, ta, tf, p["ar"], p["fr"], SECS[doc], RETENIR[doc]))

pose_lessons(L)
