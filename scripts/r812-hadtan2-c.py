#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R812 — hadith-tanawi-2 poses C : leçons 15-21 (ببيع الحيوان → الملامسة والمنابذة)."""
import sys, json, io
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r812_hadtan2_lib import build_lesson, pose_lessons, REPO, BOOK

parsed = json.load(io.open(f"{REPO}/tr-tmp/r812-parsed.json", encoding="utf-8"))
book = json.load(io.open(f"{REPO}/content/books/{BOOK}.json", encoding="utf-8"))
TITLES = {x["docId"]: (x["titleAr"], x["titleFr"]) for x in book["lessons"]}

SECS = {
"pdf-hadtan2-15": [
 ("Objectifs", "fixer ce qui est licite de la vente du bétail au comptant et à l'avance (salaf), et distinguer le salaf sur le bétail du salam sur la nourriture."),
 ("Mise en route", "l'attention portée au bétail dans la législation mālikite est ample : c'est un bien qu'on acquiert, élève et vend — la loi l'a réglé de ce qui préserve le bien et interdit la tromperie."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "ce qui vient au chapitre de la vente du bétail : la licence de vendre les bêtes au comptant présent, et la licence de l'avance sur le bétail différé à un terme connu selon une description connue ; le tout mesuré sur le ḥadīth du salam dans la nourriture, mais avec des détails : que la bête ne soit pas présente sans réception, et que la description, le montant et le lieu soient définis."),
 ("Gloses lexicales", "salaf sur le bétail : verser le prix dans l'achat d'un chameau, d'une vache ou d'une brebis décrite, livrée après terme ; ṣifa maʿlūma : espèce, type, âge et couleur."),
 ("Analyse en langue facile", "la vente du bétail présent au comptant est ordinaire comme le reste des ventes ; l'avance y est licite : l'animal se définit par une description qui tient lieu de mesure et de poids dans la nourriture — à condition que le livré soit de ce dont la description se vérifie de manière dominante, comme le chameau fixé en âge et en espèce, et que le prix soit reçu dans l'assemblée. Lʿilla : la facilité pour les éleveurs de troupeaux et la diffusion de la confiance dans les garanties commerciales. L'avance est interdite sur un animal individualisé présent : la perte possible y empêche la livraison avec l'individuation."),
 ("Questions", "1) Quand l'avance sur le bétail est-elle licite ? 2) Quelle est la différence avec la vente d'un animal présent non réceptionné ? 3) Comment la description connue se détermine-t-elle ?"),
],
"pdf-hadtan2-16": [
 ("Objectifs", "énumérer les figures interdites dans les ventes du bétail, et saisir lʿilla de l'interdiction dans chaque figure."),
 ("Mise en route", "l'interdiction du salaf et de l'excès a des effets qui s'étendent aux ventes du bétail : la loi a interdit de nombreuses figures par précaution contre le ribā et le hasard."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "ce qui vient du Prophète : l'interdiction de vendre bête contre bête à terme (nasīʾa), la vente de ce qui est dans les ventres des mères, et la vente de la pierre et du hasard. Chez al-Zarqānī : vendre la viande de l'animal contre l'animal de son genre est une interdiction proche de ce sens — objet de la leçon suivante."),
 ("Gloses lexicales", "al-ʿaṣaba : la part de l'homme dans les chameaux ou les moutons ; al-nasīʾa : la vente à terme ; ce qui est dans les flancs et les ventres : les fœtus et la descendance attendue."),
 ("Analyse en langue facile", "toute vente qui réunit incertitude (jahāla), hasard (gharar) ou usure est interdite : la vente de la descendance du fœtus avant sa stabilisation, la vente d'une bête contre une bête différée — une nasīʾa de type usuraire s'y glisse —, et la vente de ce qui est dans les flancs des étalons en comptant sur leur fécondation : c'est l'aveuglement sur la vérification. Le fiqh mālikite y est précis : qui vend deux bêtes contre deux pareilles, main à main, il est licite par analogie à l'interdiction de la parité dans la nourriture ; mais le délai est interdit — l'excès possible s'y glisse et les âmes s'attachent à la baisse ou à la hausse des deux contreparties."),
 ("Questions", "1) Citer trois figures interdites dans la vente du bétail. 2) Justifier l'interdiction de la bête contre la bête à terme. 3) Quel est le jugement de ce qui est dans le ventre de la mère ?"),
],
"pdf-hadtan2-17": [
 ("Objectifs", "fixer le jugement de la vente de viande contre viande, de l'animal contre la viande ; énoncer le lieu du désaccord entre les savants et le choix de Mālik."),
 ("Mise en route", "le chasseur et le boucher vendent la viande ; si la viande s'échangeait contre la viande, l'excès tomberait la plupart du temps — son cadrage relève du fiqh du ribā."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "du Prophète : « ne se rencontrent pas les nourritures les unes contre les autres… » (formule du ḥadīth) ; et des positions des Compagnons sur la viande : ce qui s'est répandu d'ʿAlī, d'Ibn ʿAbbās et d'autres du blâme de la viande contre viande avec excès. Chez Mālik : licite de vendre l'animal contre la viande d'un autre genre (une vache contre de la viande de mouton) ; la viande contre viande du même genre y demande un détail : blâmé ou interdit par crainte de l'excès."),
 ("Gloses lexicales", "al-laḥm : la chair comestible de l'animal ; al-ḥayawān : l'animal vivant entier ; la parité et le genre : les deux métriques de l'usure dans les denrées."),
 ("Analyse en langue facile", "règles des mālikites : (1) la viande contre viande du même genre (viande de mouton contre viande de mouton) : interdite avec excès et délai, par analogie aux catégories usuraires ; (2) l'animal contre sa viande : des savants l'ont admise — l'animal contient un surplus qui n'entre pas dans la mesure de la nourriture ; chez Mālik : blâme et attente ; (3) la viande contre l'animal d'un autre genre : licite main à main. La règle : la conservation de la viande parmi les denrées conservables la rapproche des jugements des grains."),
 ("Questions", "1) Quel est le jugement de la viande contre viande du même genre ? 2) La vache contre la viande de mouton est-elle licite — justifier. 3) Où se situe le détail dans la vente de l'animal contre sa viande ?"),
],
"pdf-hadtan2-18": [
 ("Objectifs", "connaître les ʿurūḍ et cadrer leur vente mutuelle et les règles de l'avance sur elles."),
 ("Mise en route", "après la nourriture, la monnaie et le bétail viennent les ʿurūḍ : tout le reste des marchandises — tissus, ustensiles, bêtes de trait non comestibles."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "ce qui se déduit de la généralité des ḥadīths des ventes légiférées : le ḥadīth rapporté par Muslim — « les musulmans sont tenus par leurs conditions », et le ḥadīth : « n'est pas licite le bien d'un musulman sans son plein consentement ». Chez al-Zarqānī : licite de vendre des ʿurūḍ les unes contre les autres avec excès et délai, le ribā n'y entrant pas comme dans la nourriture et la monnaie ; et l'avance y est licite avec les conditions connues du salam."),
 ("Gloses lexicales", "al-ʿurūḍ : les biens meubles hors denrée, monnaie et bétail ; le salaf sur les ʿurūḍ : avancer un montant contre des tissus décrits fabriqués après un délai."),
 ("Analyse en langue facile", "les ʿurūḍ sont hors du mètre du ribā : elles ne sont ni denrée ni monnaie — l'excès et le délai s'y étendent ; elles ne relèvent ni de la nourriture ni de la monnaie liées par la parité et la réciprocité. L'avance y est correcte : avancer un montant contre des tissus décrits à produire après un mois — le ribā n'y survient pas, et la condition est de cadrer la description, la quantité et le terme. Parmi les branches d'al-Zarqānī : l'excès entre deux ʿurūḍ (un tissu contre deux tissus) est licite pour l'intérêt qui coule sur le commerce, sans nuire aux intérêts des besogneux comme le nuirait la monopolisation de la nourriture ou l'excès dans la monnaie."),
 ("Questions", "1) Quelles sont les ʿurūḍ et quelle est la règle de leur vente ? 2) Justifier la licence de l'excès. 3) Quelles sont les conditions de l'avance sur les ʿurūḍ ?"),
],
"pdf-hadtan2-19": [
 ("Objectifs", "fixer les jugements de la vente des métaux hors les deux monnaies (cuivre, fer), et les distinguer de l'or et de l'argent."),
 ("Mise en route", "après que le cadrage de l'échange fut spécialisé à l'or et à l'argent, la loi a ouvert à l'homme le commerce de tous les autres métaux et équivalents sous ses propres règles."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "le livre des ventes mentionne la vente des dinars et des dirhams pesés ; chez al-Zarqānī et les principes de Mālik : la vente du cuivre contre le cuivre et du fer contre le fer est licite avec excès selon les prix ; or et argent, eux, sont séparés par les règles du ṣarf. Et il est connu que la vente de ce que l'on blâme d'échanger genre contre genre avec excès parmi les solides mesurés — si ce n'est ni denrée ni monnaie — comme le cuivre ouvré contre le cuivre, y soulève peu d'embarras."),
 ("Gloses lexicales", "al-ḥadīd et al-nuḥās : les métaux pesés hors les deux monnaies ; la pesée : la mesure qui les met en rapport avec l'or sans leur en prêter le jugement."),
 ("Analyse en langue facile", "pas de ribā hors les deux monnaies et les denrées ; le cuivre, le fer, le plomb et autres se vendent tous avec excès et délai chez Mālik, car ce sont des ʿurūḍ qui entrent dans la généralité des ventes légiférées, même pesées comme l'or l'est. Le secret : le ribā s'est arrêté à des lieux définis déjà exposés (la denrée et la monnaie), à la différence des autres pesées dont les industries et les fabriqués des gens tirent profit."),
 ("Questions", "1) Comparer le cuivre à l'or dans le jugement usuraire. 2) Le fer contre le fer avec excès et délai est-il licite ? 3) Par quoi expliquer la spécialisation du ribā à l'or et à l'argent ?"),
],
"pdf-hadtan2-20": [
 ("Objectifs", "connaître la vente double dans une vente unique ; fixer le sens de la vente du hasard et ses figures ; déduire les ʿillāt rassemblant l'interdiction."),
 ("Mise en route", "parmi les figures de tromperie dans les contrats : que le vendeur conditionne à l'acheteur une seconde vente dans la première pour ménager un espace de manœuvre ; et qu'il vende ce qu'il ne peut livrer — la loi a interdit ces deux figures et leurs sœurs."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "le ḥadīth d'Abū Hurayra : « le Messager de Dieu a interdit deux ventes en une » ; et son ḥadīth aussi : « le Messager de Dieu a interdit la vente du hasard ». Des figures du hasard chez Mālik : la vente du poisson dans l'eau, de l'esclave fugitif, et du bien absent qu'on ne peut maîtriser."),
 ("Gloses lexicales", "bayʿatān fī bayʿa : vendre à deux prix — l'un abouti, ou l'un tranché et l'autre abouti — dans une seule transaction ; al-gharar : toute marchandise qu'on ne peut livrer ou dont l'issue est inconnue."),
 ("Analyse en langue facile", "lʿilla de l'interdiction de deux ventes en une : la fraude sur l'usure — vendre contre dix au comptant ou contre vingt à un mois, l'acheteur s'engageant au prix supérieur — et autres façons de sursis du prix ; lʿilla de l'interdiction du hasard : la dévoration injuste du bien par une marchandise dont la livraison ne survient pas. Et les règles juridiques de Mālik autour de la notion de hasard : ce qu'il a distingué entre un hasard léger coutumier (comme la vente de l'assise intérieure des maisons) et un hasard flagrant — le premier n'est pas retenu comme motif d'interdiction. Effet dans la vie commerciale : le contrat reste pur de la ruse et de l'injustice du silence."),
 ("Questions", "1) Définir deux ventes en une. 2) Citer trois figures du hasard. 3) Justifier la réunion des deux interdictions en un chapitre."),
],
"pdf-hadtan2-21": [
 ("Objectifs", "connaître les figures de la mulāmasa et de la munābadha ; fixer le jugement de la vente sur description pour la marchandise absente."),
 ("Mise en route", "des ventes de la Jāhiliyya se concluaient par une touche ou un jet sans examen ; la loi les a interdites, puis a ouvert la porte de l'intérêt par la vente sur description définie."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "le ḥadīth d'Abū Hurayra : « le Messager de Dieu a interdit la mulāmasa et la munābadha » ; la mulāmasa : l'homme vend par le toucher d'un tissu ou autre sans regarder ni retourner. Et il vient au livre al-Ẓāhir mālikite : licite de vendre la chose absente sur description définie, comme la vente du livre écrit célèbre par ses copies avec une description précise, sans examen."),
 ("Gloses lexicales", "al-mulāmasa : la vente par toucher sans examen ; al-munābadha : la vente par le jet du tissu à l'acheteur sans qu'il le retourne ; la vente sur description : la vente de l'absent par une description qui lève l'ignorance."),
 ("Analyse en langue facile", "lʿilla de l'interdiction de la mulāmasa et de la munābadha : l'incertitude qui conduit à la tromperie — l'acheteur ne vérifie pas la qualité de la marchandise, son contentement n'est pas stable. Dans la doctrine mālikite : l'absent n'est pas interdit en soi — licite de vendre l'objet à description définie qui rend le reste d'ignorance léger, ne menant pas au litige ; si la description diverge, l'acheteur reçoit le choix. Parmi ses applications chez les contemporains : le commerce électronique fondé sur une description imagée définie."),
 ("Questions", "1) Définir la mulāmasa et la munābadha. 2) Justifier leur interdiction. 3) Quand la vente de l'absent est-elle licite ?"),
],
}

RETENIR = {
"pdf-hadtan2-15": [
 "Vente au comptant du bétail présent : ordinaire, comme le reste des ventes.",
 "Salaf licite sur bétail défini par description vérifiable — espèce, âge, couleur — à terme connu et prix reçu dans l'assemblée.",
 "Interdit : l'animal individualisé présent — la perte possible empêche la livraison.",
],
"pdf-hadtan2-16": [
 "Interdits : bête contre bête à terme (nasīʾa), le fœtus à naître, la part indivise de troupeau à échéance.",
 "Même principe partout : empêcher la spéculation sur l'inexistant et l'usure déguisée entre animaux.",
 "Deux bêtes contre deux pareilles main à main : licite — le délai seul rend la vente usuraire.",
],
"pdf-hadtan2-17": [
 "Viande contre viande du même genre : interdite avec excès ou délai — analogie aux catégories usuraires.",
 "Animal contre viande d'un autre genre : licite main à main.",
 "L'animal contre sa propre viande : réservé dans l'école — l'animal entier contient plus que sa viande pesée.",
],
"pdf-hadtan2-18": [
 "ʿurūḍ : biens meubles hors denrée, monnaie et bétail — hors du champ du ribā.",
 "Excès et délai y sont libres ; le salam y est ouvert avec description, quantité et terme définis.",
 "« Les musulmans sont tenus par leurs conditions » : base de la liberté contractuelle encadrée.",
],
"pdf-hadtan2-19": [
 "Cuivre, fer, plomb : hors du ribā malgré la pesée — ni monnaie canonique ni denrée.",
 "Excès et délai y sont licites chez Mālik : la prohibition est attachée à des catégories précises, non au fait d'être pesé.",
 "Or et argent seuls : soumis aux conditions du ṣarf — parité et réciprocité.",
],
"pdf-hadtan2-20": [
 "« Il a interdit deux ventes en une » : prix comptant et prix à terme entremêlés — ruse usuraire.",
 "Gharar : le poisson dans l'eau, l'esclave fugitif, le bien impossible à livrer.",
 "Le hasard léger et coutumier n'est pas assimilé au hasard flagrant — la mesure et la coutume font le jugement.",
],
"pdf-hadtan2-21": [
 "Mulāmasa et munābadha : interdites — l'acheteur n'examine rien, son contentement est instable.",
 "La vente sur description stable du bien absent est licite : hasard léger, utilité forte.",
 "Si le bien diffère de la description : l'acheteur reçoit le choix — base du commerce sur description.",
],
}

L = []
for n in range(15, 22):
    doc = f"pdf-hadtan2-{n}"
    p = parsed[f"pdf-hadtan2-{n:02d}"]
    ta, tf = TITLES[doc]
    L.append(build_lesson(n, doc, ta, tf, p["ar"], p["fr"], SECS[doc], RETENIR[doc]))

pose_lessons(L)
