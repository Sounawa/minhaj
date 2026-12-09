#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R812 — hadith-tanawi-2 poses D : leçons 22-28 (المرابحة → ما ينهى عنه في البيع)."""
import sys, json, io
sys.path.insert(0, "/home/z/my-project/minhaj/scripts")
from r812_hadtan2_lib import build_lesson, pose_lessons, REPO, BOOK

parsed = json.load(io.open(f"{REPO}/tr-tmp/r812-parsed.json", encoding="utf-8"))
book = json.load(io.open(f"{REPO}/content/books/{BOOK}.json", encoding="utf-8"))
TITLES = {x["docId"]: (x["titleAr"], x["titleFr"]) for x in book["lessons"]}

SECS = {
"pdf-hadtan2-22": [
 ("Objectifs", "connaître la vente murābaḥa et ses conditions ; distinguer la murābaḥa à terme licite de la vente ʿīna interdite."),
 ("Mise en route", "parmi les ventes célèbres des marchés : l'homme apporte son argent au marchand et lui dit : achète-moi cette marchandise et réalise sur le capital tel profit ; le marchand l'achète puis la lui revend avec une augmentation connue. Telle est la murābaḥa — elle a dans la loi sa place et ses conditions."),
 ("Ḥadīths et transmissions du Muwaṭṭaʾ", "ce qui est rapporté des Anciens d'un désaccord sur la licence de la formule : « achète avec mon argent, à toi tel profit » ; certains Compagnons ont blâmé la murābaḥa à condition. Et du fiqh de Mālik : licite que le capital te soit alloué et que tu sois chargé de l'achat avec une augmentation connue, tant que l'affaire ne se mêle pas de tromperie ni de dissimulation."),
 ("Gloses lexicales", "al-murābaḥa : la vente au capital plus un profit connu ; al-musāwama : la vente à un prix négocié sans révélation du capital ; al-tawkīl bi-l-shirāʾ : charger un marchand d'acheter pour le revendre en murābaḥa."),
 ("Analyse en langue facile", "la licence de la murābaḥa est miséricorde pour la communauté : elle facilite l'achat à celui qui se confie à un marchand de confiance et récompense le marchand de la peine de l'achat et de la garde. Conditions chez les mālikites : (1) que l'acheteur mandaté achète avec sincérité — le capital se vérifie avec vérité ; (2) que le montant du profit soit connu de l'acheteur ; (3) que le but ne soit pas de contourner le ribā — comme si le marchand avançait d'abord le prix à crédit, cas où le blâme de Mālik se durcit. Différence avec la ʿīna : la murābaḥa réunit le dessein sincère de l'achat, et la marchandise ne revient pas au premier vendeur à prix différé — c'est un consentement légal déclaré, sans dissimulation."),
 ("Questions", "1) Définir la vente murābaḥa. 2) Citer les conditions de sa licence. 3) La comparer avec la vente ʿīna."),
],
"pdf-hadtan2-23": [
 ("Objectifs", "connaître le khiyār al-majlis, le khiyār al-sharṭ et le khiyār al-ʿayb ; fixer l'effet de chacun sur la fermeté de la vente."),
 ("Mise en route", "la loi a permis aux contractants de résilier le contrat dans un délai connu, par précaution contre le gouffre et la précipitation, comme elle a garanti à l'acheteur le retour pour le vice caché."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "le ḥadīth d'ʿAbd Allāh b. ʿUmar et le récit de la barīʿa de Ḥubs b. Sharāhīl : « les deux parties au contrat ont le droit d'option tant qu'ils ne se sont pas séparés » ; et le ḥadīth du mustarsil (concluant hors l'assemblée de vente) fonde le khiyār al-sharṭ dans ses narrations… (formulation à recouper de près, révision à l'intégration) ; et ce qui est répandu dans le Muwaṭṭaʾ de Mālik : la vente à option licite jusqu'à trois jours ou plus selon l'appréciation exposée."),
 ("Gloses lexicales", "khiyār al-majlis : l'option demeure jusqu'à la séparation de l'assemblée — à la doctrine d'al-Shāfiʿī et de ses partisans ; Mālik ne retient pas ce canon et a son détail connu ; khiyār al-sharṭ : un délai stipulé par le vendeur ou l'acheteur pour résilier ; khiyār al-ʿayb : le retour pour un vice de la marchandise ignoré de l'acheteur."),
 ("Analyse en langue facile", "se réalise dans l'école le khiyār al-sharṭ pour le vendeur et l'acheteur jusqu'au délai qu'ils conviennent, et le khiyār al-ʿayb si apparaît dans la marchandise une maladie ou un défaut caché — le contentement légal ne se réalise pas avec l'ignorance. Sagesse : la loi soutient la sincérité et l'équité des marchés — nul contractant ne se précipite, et l'autre n'est pas lésé par ce qui est caché. Résultat : confiance dans les échanges et fermeté des contrats après l'expiration du délai d'option."),
 ("Questions", "1) Quelle est la différence entre khiyār al-sharṭ et khiyār al-ʿayb ? 2) Quand le contrat de vente devient-il définitif ? 3) Justifier la légitimité de l'option depuis le contentement."),
],
"pdf-hadtan2-24": [
 ("Objectifs", "fixer le jugement du ribā dans les dettes ; cadrer le jugement de la hawāla de dette vers un solvable."),
 ("Mise en route", "réunion du fiqh du ribā : la dette peut demeurer sur un débiteur insolvable ; si un autre créancier vient à lui, le débiteur peut le renvoyer vers un créancier capable pour se libérer — c'est la hawāla, avec ses conditions ; et le ribā a des obstacles opposés."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "le ḥadīth d'Abū Hurayra : « le retard du riche est injustice ; quand l'un d'vous est suivi vers un solvable, qu'il soit suivi ». Dans les livres de Mālik sur le Muwaṭṭaʾ : la licence de la hawāla de dette vers le solvable, et l'interdiction d'augmenter la dette par le délai (accorder du temps contre une majoration — c'est le ribā jāhilite célèbre)."),
 ("Gloses lexicales", "al-dayn : un bien établi sur une responsabilité ; al-malīʾ : le capable de payer ; al-muṭl : le retard de la dette avec capacité ; ribā al-dayn : toute augmentation de la dette à cause du délai (ribā de la nasīʾa)."),
 ("Analyse en langue facile", "la différence d'objet entre la hawāla et le ribā de la nasīʾa : la hawāla transfère une dette existante d'une responsabilité à une autre, sans augmentation ni hasard — c'est la facilitation ; quant à différer la dette contre une augmentation, c'est vendre le temps même de l'argent — ribā jāhilite manifeste. Autre application : le retard du solvable est injustice — un abus qui mérite la correction, car dévorer le bien d'autrui injustement. Portée lointaine du cours : l'insolvable est, dans le Coran, de ceux qu'on attend ; le capable n'a pas droit d'étendre la privation — des bornes qui fondent la justice de l'échange financier."),
 ("Questions", "1) Définir la hawāla et son jugement. 2) Quelle est la figure du ribā de la nasīʾa ? 3) Comparer le retard du solvable et le délai de l'insolvable."),
],
"pdf-hadtan2-25": [
 ("Objectifs", "connaître les figures de la société dans les biens ; les règles de la procuration dans la vente et l'achat ; cadrer l'iqāla dans la vente."),
 ("Mise en route", "trois figures de la vie des affaires dans le fiqh des échanges : que deux s'associent dans un bien pour une œuvre commerciale ; que l'un confie à l'autre la vente ; que les deux conviennent de résilier une vente par consentement — toutes des intérêts licites sous des conditions qui préservent les droits."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "ce qui vient du ḥadīth qudsī que le Prophète rapporte de son Seigneur : « Je suis le tiers des deux associés tant qu'aucun ne trahit son compagnon » — la confiance y est la condition rassemblant la société financière. Et du fiqh de Mālik sur l'iqāla : elle est résiliation d'une vente par le consentement des deux contractants après qu'elle a été établie ; elle ne se retourne qu'avec leur accord à tous deux."),
 ("Gloses lexicales", "al-shirka : le partage d'un capital pour un but de gain ; al-tawliya/al-wakāla : confier à autrui la disposition par la vente et l'achat ; al-iqāla : la résiliation de la vente par consentement des deux parties sans préjudice."),
 ("Analyse en langue facile", "la société chez Mālik a des chapitres : société de capitaux et société d'œuvres ; ses conditions : définir le capital et les parts, et faire vivre la fidélité des associés — la transgression et la négligence sont deux causes de garantie. La wakāla : la disposition par procuration dans la vente et l'achat est licite — miséricorde envers celui qui ne sait pas se vendre ; ses conditions : la compétence du mandant et sa capacité, et le cadrage du champ de la procuration. L'iqāla : un chapitre de la douceur du contrat — l'objet et le prix reviennent par consentement, car l'insistance sur le vendeur ou l'acheteur peut mener au préjudice et au regret. Ensemble : la transparence est le fondement de la coopération financière, et la loi a remplacé ses offres de ruses par des conditions claires."),
 ("Questions", "1) Quels sont les types de société et quelle est sa condition rassemblante ? 2) Cadrer la procuration et son champ. 3) Définir l'iqāla et son effet."),
],
"pdf-hadtan2-26": [
 ("Objectifs", "fixer le droit du vendeur si l'acheteur fait faillite avant la livraison de la marchandise ou de son prix ; réviser la justice de la loi dans la répartition de la perte de faillite."),
 ("Mise en route", "si l'homme vend sa marchandise à terme, puis l'acheteur fait faillite avant l'échéance — à qui sera la marchandise si le vendeur la retrouve en nature, non consommée par l'acheteur ? La loi a tranché par les règles d'attribution."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "du Prophète : « qui retrouve son bien chez un homme qui a fait faillite, il a le plus de droit à lui » — fondement du chapitre : le droit préférentiel du vendeur sur sa marchandise subsistante chez le failli, avant tous les autres créanciers."),
 ("Gloses lexicales", "al-iflās : que la dette domine le bien du débiteur ; al-gharamāʾ : les détenteurs de dettes sur le failli ; al-ḥaqq bi-l-ʿayn : le droit de reprendre la marchandise en nature."),
 ("Analyse en langue facile", "si l'acheteur fait faillite sans que le vendeur ait reçu le prix, et que la marchandise demeure en nature — ni consommée ni revendue — : le vendeur la reprend avant les créanciers, son droit s'étant attaché à l'objet avant sa disparition. Si elle s'est mêlée au bien du failli ou qu'il l'a consommée : le vendeur devient créancier comme les autres créanciers, partageant le bien au prorata de sa dette. La règle sage : qui veut se précautionner veille à sa vente et s'enquiert de la garantie ; et le juge examine les créanciers selon la précédence des droits et leur force."),
 ("Questions", "1) Quand le vendeur reprend-il sa marchandise chez le failli ? 2) Quand devient-il créancier parmi les autres créanciers ? 3) Quelle est la sagesse du droit sur l'objet ?"),
],
"pdf-hadtan2-27": [
 ("Objectifs", "rassembler les conditions de l'avance (salaf) dans les différentes catégories ; distinguer ce qui y est licite de ce qui est interdit."),
 ("Mise en route", "après le détail des règles de l'avance sur la nourriture, le bétail et les ʿurūḍ dans les leçons précédentes vient la leçon de cadrage : qu'est-ce qui rassemble les licites de l'avance, et qu'est-ce qui les sort vers l'interdiction ?"),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "le ḥadīth d'Ibn ʿAbbās sur l'interdiction de l'avance hors des conditions connues (mesure connue, poids connu, terme connu) ; et du fiqh de Mālik : tout ce qui y court le ribā — comme la monnaie et la nourriture — ne porte l'avance qu'aux conditions conformes au texte ; la vente de dette contre dette n'est pas valide ; et le capital du salam se réceptionne avant la séparation."),
 ("Gloses lexicales", "rappel : al-salaf = al-salam ; raʾs al-māl : le prix comptant ; bayʿ al-dayn bi-l-dayn : l'achat d'une créance due contre une créance due — interdit."),
 ("Analyse en langue facile", "conditions de la licence : (1) que l'objet de l'avance soit cadré par son genre et sa mesure (mesure, poids, description vérifiée) ; (2) que le prix soit reçu dans l'assemblée ; (3) qu'un terme connu se détermine ; (4) que l'objet ne soit pas de ce dont la vérification est impossible — bête individualisée ou dette existante. Et l'interdit : la vente de dette contre dette (acheter de ce qu'on n'a pas de celui qui ne garantit pas), l'avance sur ce dont la description ne se vérifie pas, et l'avance qui se ramène à un prêt chargé d'un profit. Le tout s'inscrit sous une règle unique : écarter le ribā et fermer les voies du hasard."),
 ("Questions", "1) Citer les conditions du salaf correct. 2) Justifier l'interdiction de la dette contre dette. 3) Quelle est la différence entre le salaf et le prêt ?"),
],
"pdf-hadtan2-28": [
 ("Objectifs", "rassembler les bienséances licites de la vente : ce qui est interdit et ce qui est commandé ; sentir que le marché est adoration avant d'être un gain."),
 ("Mise en route", "clôture du livre des ventes : parmi les bienséances de la vente, des interdits et des commandements rassemblés qui préservent la dignité des contractants et la pureté du gain."),
 ("Ḥadīths de départ du Muwaṭṭaʾ", "le ḥadīth de Jābir b. ʿAbd Allāh : « que Dieu fasse miséricorde à l'homme indulgent quand il vend, quand il achète, quand il réclame » ; le ḥadīth d'Abū Saʿīd al-Khudrī : « le marchand véridique et digne de confiance sera avec les prophètes, les véridiques et les martyrs » (al-Tirmidhī) ; le ḥadīth de Ḥakīm b. Ḥizām : « les deux parties au contrat ont le choix tant qu'ils ne se sont pas séparés ; s'ils disent vrai et exposent, leur vente est bénie ; s'ils mentent et cachent, la bénédiction de leur vente est effacée »."),
 ("Gloses lexicales", "al-samāḥa : la facilité et la générosité dans la vente, l'achat et la réclamation ; al-ṣadūq al-amīn : celui qui réunit la vérité du propos et l'accomplissement de l'amanah."),
 ("Analyse en langue facile", "des interdits confirmés dans le Muwaṭṭaʾ : l'interdiction de vendre sur la vente de son frère musulman, le najsh (hausse de la marchandise sans intention d'acheter, pour que d'autres s'y fassent prendre), accueillir les caravanes (acheter les marchandises avant l'arrivée de leurs gens aux marchés), s'enquérir du prix d'un marchand pour son frère, et le mensonge et le serment mensonger dans la vente. Et ce qui est commandé : la vérité et l'exposition des défauts, la générosité dans la vente et l'achat, la fidélité dans la mesure et le poids, et le caractère amiable. Conclusion du jugement : quand le marché est droit, le droit y prospère — sa garantie est la loi des ventes rassemblée par ce cours : interdire le ribā, la tromperie et le hasard, et affirmer la bénédiction par la vérité et le contentement ; le marchand est entre l'encouragement de l'indulgence et le blâme de la ruse."),
 ("Questions", "1) Citer trois interdits dans la vente. 2) Quelle est la récompense du marchand véridique ? 3) Justifier sa parole : « la bénédiction de leur vente est effacée »."),
],
}

RETENIR = {
"pdf-hadtan2-22": [
 "Murābaḥa : prix coûtant majoré d'un profit connu et déclaré — licite à conditions.",
 "Conditions : achat effectif et sincère par le mandataire, profit transparent, nulle ruse de prêt déguisé.",
 "Exactement l'inverse de la ʿīna : la marchandise ne revient pas au premier vendeur à prix différé.",
],
"pdf-hadtan2-23": [
 "Khiyār al-sharṭ : droit de résilier au délai convenu — établi pour les deux parties dans l'école.",
 "Khiyār al-ʿayb : retour du bien défectueux — le contentement légal suppose l'absence de vice caché.",
 "« Les deux parties ont le choix tant qu'ils ne se sont pas séparés » encadre le débat sur la fermeté immédiate du contrat.",
],
"pdf-hadtan2-24": [
 "Hawāla : transfert d'une dette vers un tiers solvable, sans majoration — licite et recommandé.",
 "Accorder un délai contre majoration de la dette : le ribā par excellence (ribā jāhilite manifeste).",
 "« Le retard du riche est injustice » : la dette protège l'insolvable, non le capable.",
],
"pdf-hadtan2-25": [
 "« Je suis le tiers des deux associés tant qu'aucun ne trahit son compagnon » — la confiance fonde la société.",
 "Procuration commerciale : licite moyennant compétence et champ défini.",
 "Iqāla : résiliation d'un commun accord d'une vente conclue — bien rendu contre prix rendu, soupape contre l'exécution forcée.",
],
"pdf-hadtan2-26": [
 "Droit préférentiel du vendeur sur sa marchandise subsistant en nature chez le failli — ḥadīth du Muwaṭṭaʾ.",
 "Consommée ou mêlée au bien du failli : le vendeur devient créancier au marc le franc avec les autres.",
 "Le droit sur l'objet prévaut sur le droit sur la dette — préfiguration du droit des sûretés.",
],
"pdf-hadtan2-27": [
 "Licite : avance payée comptant contre bien mesurable, pesable ou parfaitement décrit, à échéance connue.",
 "Illicite : dette contre dette, salam sur un bien désigné pouvant périr, mécanisme ramené au prêt rémunéré.",
 "Règle unique : écarter le ribā et fermer les voies du hasard — bilan de toute la matière des avances.",
],
"pdf-hadtan2-28": [
 "Interdits : vendre sur la vente d'autrui, najsh, accueillir les caravanes, le serment mensonger.",
 "Commandés : vérité, exposition des défauts, exactitude des mesures, indulgence dans la vente et la réclamation.",
 "« Le marchand véridique est avec les prophètes, les véridiques et les martyrs » — le marché est adoration avant d'être gain.",
],
}

L = []
for n in range(22, 29):
    doc = f"pdf-hadtan2-{n}"
    p = parsed[f"pdf-hadtan2-{n:02d}"]
    ta, tf = TITLES[doc]
    L.append(build_lesson(n, doc, ta, tf, p["ar"], p["fr"], SECS[doc], RETENIR[doc]))

pose_lessons(L)
