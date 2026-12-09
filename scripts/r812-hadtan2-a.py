#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R812 — hadith-tanawi-2 poses A : leçons 1-7 (بيع العربون → أحكام الصرف 1).
Traduction intégrale IA-1 des rubriques arabes ; synthèse IA-4 gardée en tête ;
rubrique « Ce qu'il faut retenir » rédigée IA-1."""
import sys, json, io
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r812_hadtan2_lib import build_lesson, pose_lessons, REPO, BOOK

parsed = json.load(io.open(f"{REPO}/tr-tmp/r812-parsed.json", encoding="utf-8"))
book = json.load(io.open(f"{REPO}/content/books/{BOOK}.json", encoding="utf-8"))
TITLES = {x["docId"]: (x["titleAr"], x["titleFr"]) for x in book["lessons"]}

SECS = {
"pdf-hadtan2-1": [
 ("Objectifs", "connaître la vente à arrhes (ʿarabūn) en langue et en loi ; fixer son jugement chez l'imam Mālik ; en dégager les preuves et les implications morales."),
 ("Mise en route", "parmi les ventes apparues anciennement dans les marchés : l'acheteur remet au vendeur une somme modeste qui manifeste le sérieux du contrat, à imputer sur le prix si la vente aboutit ; s'il renonce à l'achat, les arrhes restent au vendeur ou lui reviennent selon l'accord. Telles sont les arrhes : les juristes ont divergé sur leur jugement, et l'école de Mālik est célèbre pour l'interdiction."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "ce qui est rapporté dans le livre des ventes d'après les gens de science de Médine : la question de Yaḥyā b. Yaḥyā al-Laythī et d'autres — « nous avons appris que les gens de science désapprouvaient les arrhes dans la vente » ; Mālik s'y est arrêté, y voyant un hasard et une incertitude qui conduisent aux procès ; et nombre de savants ont désapprouvé cette vente et l'ont invalidée (sélection à recouper du texte du Muwaṭṭaʾ)."),
 ("Gloses lexicales", "al-ʿarabūn : ce que l'acheteur avance au vendeur pour affermir le contrat, dit aussi ʿarabān ; al-gharar : toute vente entachée d'incertitude dans la mesure, la description ou la livraison ; la licence et l'invalidation : la validité ou la corruption du contrat selon l'altération de ses conditions."),
 ("Analyse en langue facile", "la vente à arrhes n'est pas licite chez Mālik : elle comporte hasard et incertitude ; l'acheteur peut s'engager dans un contrat semé d'équivoques et les arrhes deviennent cause de la perte de son bien s'il renonce. Parmi les finalités de la loi : préserver le patrimoine et lever les différends ; la rectitude de la vente exige que le prix et l'objet soient évidents aux deux contractants, par crainte du litige. D'autres savants l'ont admise — leur preuve est l'usage commercial établi ; mais le propos médinois prime chez les suiveurs de Mālik, et se tenir au texte de l'imam est plus sûr pour la religion et pour le bien."),
 ("Activité d'application", "je dégage de l'école de Mālik lʿilla de l'interdiction des arrhes, je la compare à lʿilla de la vente du hasard, puis je cite un exemple contemporain mesuré sur elle, comme la réservation contre acompte dans les marchés en ligne."),
 ("Questions", "1) Définir la vente à arrhes. 2) Quel est son jugement chez Mālik et pourquoi ? 3) Classer lʿilla de l'interdiction sous la préservation du patrimoine et justifier."),
],
"pdf-hadtan2-2": [
 ("Objectifs", "fixer les règles de la vente des fruits sur l'arbre avant l'apparition de leur qualité et après ; distinguer la vente licite de la vente blâmée ; apercevoir la sagesse de l'interdiction de vendre la fruit avant que sa qualité ne paraisse."),
 ("Mise en route", "au Ḥijāz, les fruits étaient vendus avant la maturité, et la perte survenait par les calamités ; la loi est venue avec des règles qui préservent biens et cultures et lèvent les différends entre vendeurs et acheteurs."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "d'Anas b. Mālik : « le Messager de Dieu a interdit de vendre les fruits avant qu'ils ne montrent leur qualité » ; et dans le Muwaṭṭaʾ, d'Ibn Shihāb, d'Ḥumayd b. ʿAbd al-Raḥmān, d'Abū Hurayra : « le Messager de Dieu a interdit de vendre l'épi avant qu'il ne durcisse, et les fruits avant que leur qualité ne paraisse » (formulation à recouper de la riwāya du Muwaṭṭaʾ)."),
 ("Gloses lexicales", "tuzhī : la qualité du fruit se montre et sa couleur mûrit vers la rougeur ou la jaunisse ; ẓuhūr al-ṣalāḥ : l'assurance contre la calamité devient dominante et l'âme se tranquillise sur ce qui sera cueilli."),
 ("Analyse en langue facile", "la loi a interdit de vendre le fruit avant l'apparition de sa qualité : le fruit pourrait rester vert et impropre, ou une calamité le corrompre au détriment de l'acheteur — la vente serait hasardeuse. Après l'apparition de la qualité, la vente redevient licite par la généralité des ventes légiférées ; et celui qui veut vendre avant la floraison trouve dans l'école des détails : nullité du contrat ou restriction par l'engagement de prendre la récolte en l'état — certains savants l'ont admise à condition de prendre le fruit sur le mur en son état. Visée : préserver les échanges du différend et encourager l'investissement agricole avec des garanties claires."),
 ("Activité d'application", "je mets en balance une vente hasardeuse (avant l'apparition de la qualité) et une vente licite (après), puis j'en tire la règle : ce qui ne peut être vendu en principe ne peut porter le salaf ni rien de semblable."),
 ("Questions", "1) Que signifie l'apparition de la qualité du fruit ? 2) Justifier l'interdiction de vendre avant elle. 3) Citer un visage de la levée du hasard sur les ventes."),
],
"pdf-hadtan2-3": [
 ("Objectifs", "connaître la notion de vente ʿarīyya ; sentir la miséricorde de la loi envers les besogneux et les insolvables ; fixer les conditions de sa licence."),
 ("Mise en route", "l'homme peut manquer de nourriture pour ses dépendants sans avoir de monnaie à dépenser : il vend alors le fruit d'une palme de son mur contre des dattes existant ailleurs. La licence de lʿarīyya est venue en considération du besogneux."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "de Zayd b. Thābit : « le Messager de Dieu a accordé la licence pour les ʿarāyā estimées au khars en dattes » ; le khars : l'estimation à l'œil sans mesure ni poids. Parallèle : licite de vendre le fruit d'un palmier connu — parmi ce qui fut donné ou remis au besogneux — contre des dattes fraîches de valeur équivalente, en facilité pour les gens du besoin."),
 ("Gloses lexicales", "al-ʿarīyya : le fruit d'une palme ou d'une vigne que son propriétaire fait présent à un hôte ou à un indigent ; al-khars : l'estimation sans mesure ni poids ; dattes fraîches contre dattes : l'échange de genre à genre, non contre monnaie."),
 ("Analyse en langue facile", "le principe de parité refuserait l'échange du présent contre l'absent ; mais la loi a accordé une licence particularisée pour les ʿarāyā dénombrées, parce qu'une nécessité manifeste la justifie et que la licence est venue en considération des gens du besoin. Parmi ses sagesses : encourager la bienfaisance, approfondir l'esprit de voisinage et d'entraide au temps de la récolte, et préserver la dignité du besogneux sans lui imposer l'impossible."),
 ("Activité d'application", "je compare la vente ʿarīyya au prêt à usage et au don, et je dégage les règles du taysīr en cas de besoin dans la vente des fruits."),
 ("Questions", "1) Définir la vente ʿarīyya et ses conditions de licence. 2) En quel sens échappe-t-elle aux conditions générales du ribā ? 3) Quel sens social y trouvez-vous ?"),
],
"pdf-hadtan2-4": [
 ("Objectifs", "connaître la jaʾiḥa et ses figures dans les fruits ; fixer son jugement avant l'apparition de la qualité et après ; investir la vente dans les garanties qui écartent le préjudice."),
 ("Mise en route", "cultures et fruits ne sont pas à l'abri du gel, du froid et des sauterelles ; si l'homme vend le fruit de son mur puis vient la calamité qui le détruit — l'acheteur se retourne-t-il sur le vendeur, ou le vendeur s'accroche-t-il à la vente ? La loi a réglé la question."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "du propos de l'imam Mālik et des fuqahāʾ de Médine : « ce qui court chez nous : ce qui frappe un mur avant la vente de son fruit incombe au vendeur ; et après la vente des fruits, si la calamité vient avant l'apparition de la qualité, l'acheteur se retourne sur le vendeur à proportion de la perte ; si elle vient après l'apparition, pas de recours » — et sur ce propos l'opération est établie."),
 ("Gloses lexicales", "al-jaʾiḥa : la calamité céleste — froid, gel, sauterelles, maladie qui corrompt les fruits ; ẓuhūr al-ṣalāḥ : la manifestation qui rend le fruit sain ; l'acquisition du prix : sa fixation et la prise en charge de la récolte."),
 ("Analyse en langue facile", "avant la vente des fruits : la calamité incombe au vendeur seul, la marchandise n'étant pas encore livrée. Après la vente et avant l'apparition de la qualité : l'acheteur se retourne à proportion de la perte — la qualité n'était pas encore acquise du fruit. Après l'apparition : le contrat est définitif pour les deux parties — le fruit est devenu apte à la consommation, fût-il ensuite corrompu, et le vendeur a droit à son prix. Visée : répartir le préjudice équitablement entre contractants, être juste avec les deux, refuser que l'un impose à l'autre toute la perte."),
 ("Activité d'application", "je tire du jugement une règle : dans la calamité, le moment et l'intérêt sont considérés ; puis je la mesure sur le cas de la perte avant réception."),
 ("Questions", "1) Qu'est-ce que la jaʾiḥa et quelles sont les étapes de son jugement ? 2) Pourquoi le jugement varie-t-il avec l'apparition de la qualité ? 3) Comment ce jugement préserve-t-il vendeur et acheteur ensemble ?"),
],
"pdf-hadtan2-5": [
 ("Objectifs", "connaître les règles des échanges de dattes entre elles, contre dattes fraîches et autres ; fixer les conditions du ribā dans les monnaies et les denrées."),
 ("Mise en route", "la datte était nourriture des gens de Médine et leur sustentation ; la loi a réglé ses échanges pour que l'usure et l'exploitation ne s'y glissent pas."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "d'ʿUbāda b. al-Ṣāmit : « l'or contre l'or, l'argent contre l'argent, le blé contre le blé, l'orge contre l'orge, les dattes contre les dattes, le sel contre le sel : pareil contre pareil, main à main… et quand ces catégories diffèrent, vendez comme vous voulez, pourvu que ce soit main à main ». De là : datte contre datte — pareil contre pareil, main à main, sans excès ; datte fraîche contre dattes sèches : seulement dans les ʿarāyā dénombrées."),
 ("Gloses lexicales", "mithlan bi-mithl : l'égalité en mesure ou en poids ; yadan bi-yad : la réciprocité dans l'assemblée du contrat ; ṣinf/jins : l'espèce unifiée où la parité est exigée ; faḍl : toute supériorité d'une contrepartie sur l'autre."),
 ("Analyse en langue facile", "le ḥadīth d'ʿUbāda est fondement du ribā : dans les six catégories, les deux conditions usuraires sont réunies — la parité et la réciprocité. La datte en fait partie : genre contre genre, ni excès ni délai ; contre une autre catégorie, la réciprocité seule suffit. Sort de là ce qui fut licencié des ʿarāyā, déjà expliqué. Règle générale : l'usure est usure de l'essence (l'excès) ou usure du temps (le délai) — la loi coupe la route de l'exploitation des deux côtés."),
 ("Activité d'application", "je classe les exemples : datte contre datte pareille ; datte contre blé ; et je note le jugement de chaque exemple."),
 ("Questions", "1) Quelle est la condition de parité dans la datte contre la datte ? 2) L'excès est-il permis entre dattes et blé — justifier. 3) Rappeler les deux conditions du ḥadīth : parité et réciprocité."),
],
"pdf-hadtan2-6": [
 ("Objectifs", "connaître la muzābana et la muḥāqala ; sentir la sagesse de leur interdiction contre l'exploitation et la levée du hasard ; dégager les jugements de ce qui s'y mesure."),
 ("Mise en route", "les gens échangeaient les fruits du champ sur pied contre des dattes ou du blé mesuré : excès et désordre y survenaient ; l'interdiction légale est venue."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "d'ʿAbd Allāh b. ʿUmar : « le Messager de Dieu a interdit la muzābana et la muḥāqala ». La muzābana : vendre le fruit sur l'arbre contre des dattes sèches, du yaourt ou des raisins secs ; la muḥāqala : vendre le blé ou l'orge sur pied contre du grain mesuré à échéance."),
 ("Gloses lexicales", "al-muzābana : de la racine zābana (le sommage), la vente à l'échantillon ; dit aussi du croisement des palmes ; al-muḥāqala : du champ, la vente du blé sur pied contre grain mesuré différé (étymologie à recouper chez al-Zarqānī)."),
 ("Analyse en langue facile", "lʿilla commune de la muzābana et de la muḥāqala : l'incertitude des quantités et l'excès entre ce qui est sur pied et ce qui est mesuré — c'est la porte du ribā. S'y ajoute l'exploitation du pressé qui brade sa récolte par hâte et perd le profit de l'attente ; la loi a coupé cette voie en préservant les récoltes et le bien. Visée de l'interdiction : que le pressé ne vende pas sa récolte sur pied à un prix apparent contre un paiement différé — le piège se referme sur lui. Règle déductive : l'interdiction d'une vente vise un même objet — hasard plus excès plus délai ; toute vente qui les réunit est interdite."),
 ("Activité d'application", "j'extrais du ḥadīth deux éléments : l'interdiction des voies menant à l'excès, et la distinction entre le vendu sur pied et le vendu mesuré ; puis je les applique à une observation de l'agriculture contemporaine."),
 ("Questions", "1) Définir la muzābana et la muḥāqala. 2) Quelle est lʿilla commune de leur interdiction ? 3) Les comparer avec la ʿarīyya : laquelle est une licence, et pourquoi ?"),
],
"pdf-hadtan2-7": [
 ("Objectifs", "connaître le ṣarf et ses champs ; fixer la condition de réciprocité dans l'échange de monnaie contre monnaie ; distinguer le licite de l'interdit dans le change."),
 ("Mise en route", "l'or et l'argent étaient la monnaie des échanges ; si l'homme achète des dinars contre des dirhams ou vise la vente de monnaie contre monnaie avec excès ou délai, il tombe dans l'usure tranchée."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "d'ʿUbāda b. al-Ṣāmit : « l'or contre l'or… pareil contre pareil, main à main ; quand ces catégories diffèrent, vendez comme vous voulez, pourvu que ce soit main à main » ; et d'Abū Saʿīd al-Khudrī de teneur semblable ; chez Mālik, preuve que l'or contre l'or interdit l'excès et le délai ensemble."),
 ("Gloses lexicales", "al-ṣarf : l'échange de monnaie contre monnaie — or contre or, argent contre argent, or contre argent ; al-taqābuḍ : la prise de chaque contrepartie dans l'assemblée du contrat ; al-nasīʾa : le délai dans une contrepartie."),
 ("Analyse en langue facile", "condition principale du ṣarf : la réciprocité dans l'assemblée du contrat — la monnaie est valeur en soi et l'usure s'y glisse vite dès que le délai s'y ajoute. La parité est obligatoire dans le genre même : or contre or sans excès ; dans le différent (or contre argent), la parité tombe et demeure la condition majeure : la réciprocité. Si les deux parties diffèrent sur la contrepartie et se séparent avant la réciprocité, le contrat est nul chez Mālik. Sagesse : la monnaie est l'instrument de l'évaluation — la loi craint qu'elle ne devienne marchandise exploitée qui reproduit l'exploitation ; d'où l'interdiction de vendre les bijoux ouvrés au-delà de leur poids sans prudence, et la protection de l'équivoque qui ferait croire l'usure licite sous ses nouveaux noms."),
 ("Activité d'application", "je classe des cas : or contre or avec excès ; deux monnaies avec excès et délai ; et je donne le jugement de chacun."),
 ("Questions", "1) Qu'est-ce que le ṣarf et quelle est sa condition fondamentale ? 2) La parité est-elle requise entre or et argent ? 3) Justifier l'interdiction de l'excès dans le genre même."),
],
}

RETENIR = {
"pdf-hadtan2-1": [
 "Les arrhes — acompte affermissant le contrat, perdu en cas de rétractation — comportent hasard et incertitude : Mālik les désapprouve et invalide cette vente.",
 "Lʿilla : préserver le bien de l'acheteur et écarter les différends que nourrit une contrepartie incertaine — ḥifẓ al-māl et levée des conflits.",
 "D'autres écoles les ont admises par l'usage des marchands ; l'école se tient à l'attitude médinoise la plus prudente : se tenir au texte de l'imam.",
],
"pdf-hadtan2-2": [
 "Interdit de vendre le fruit sur l'arbre avant l'apparition manifeste de sa qualité — risque de verdeur ou de perte (jaʾiḥa) au détriment de l'acheteur.",
 "Après l'apparition de la qualité, la vente est licite par la généralité des ventes légiférées.",
 "Sagesse : écarter l'incertitude et les litiges des échanges agricoles, et encourager l'investissement avec des garanties claires.",
],
"pdf-hadtan2-3": [
 "La ʿarīyya : vente par estimation (khars) du fruit d'une palme offerte en don, contre dattes sèches équivalentes.",
 "Licence prophétique particularisée pour l'indigent — dérogation mesurée à la parité générale des denrées.",
 "Elle incarne la solidarité du voisinage au temps de la récolte et préserve la dignité du besogneux.",
],
"pdf-hadtan2-4": [
 "La jaʾiḥa (gel, grêle, sauterelles) frappe la vente des fruits selon trois temps : avant la vente, entre vente et apparition de la qualité, après.",
 "Avant la vente : perte au vendeur ; entre les deux : recours proportionnel de l'acheteur ; après l'apparition : contrat définitif.",
 "Équité de la répartition du risque — nul n'impose à l'autre de porter seul toute la perte.",
],
"pdf-hadtan2-5": [
 "Les six catégories du ḥadīth dʿUbāda : parité (mithlan bi-mithl) et réciprocité (yadan bi-yad) exigées genre contre genre — la datte en fait partie.",
 "Datte contre autre denrée : excès permis, délai toujours interdit.",
 "Seule la ʿarīyya déroge, par nécessité et dénombrement — l'usure est de l'essence ou du temps, la loi coupe les deux voies.",
],
"pdf-hadtan2-6": [
 "Muzābana : fruits sur l'arbre contre denrées mesurées ; muḥāqala : récolte sur pied contre grain mesuré à terme — deux ventes interdites.",
 "ʿilla commune : incertitude des quantités et excès indu — porte du ribā et exploitation du vendeur pressé.",
 "La ʿarīyya, en contraste, est une licence encadrée par le dénombrement et la nécessité.",
],
"pdf-hadtan2-7": [
 "Ṣarf : la réciprocité (taqābuḍ) dans l'assemblée du contrat est la condition essentielle.",
 "Parité exigée dans le genre même (or contre or) ; entre or et argent, seul le taqābuḍ demeure.",
 "Séparation sans réciprocité : nullité chez Mālik — la monnaie est instrument d'évaluation, protégée de l'exploitation.",
],
}

L = []
for n in range(1, 8):
    doc = f"pdf-hadtan2-{n}"
    p = parsed[f"pdf-hadtan2-{n:02d}"]
    ta, tf = TITLES[doc]
    L.append(build_lesson(n, doc, ta, tf, p["ar"], p["fr"], SECS[doc], RETENIR[doc]))

pose_lessons(L)
