# AUDIT-R875 — la couche « commentaires de chaque leçon » : état, verdict, consolidation

Audit demandé le 23/12/2026 : « JE PARLAIS SURTOUT DE FAIRE LES COMMENTAIRES DE
CHAQUE LEÇON COMME ÇA AVAIT ÉTÉ COMMENCÉ — TU POURRAS AUDITER POUR VOIR SI
L'EXISTANT VAUT LE COUP OU IL FAUT TOUT REPRENDRE OU IL FAUT ENCORE ARGUMENTER ».

## 1. Inventaire (au 23/12/2026, origin/main c8642c72 + R875-C)

- **34 fichiers** `content/commentaires/<livre>.json`, **948 entrées**, toutes au
  schéma v2 (resume + notes typées {cible, note} + points + vocabulaire + auteur +
  avertissement), 0 entrée vide, 0 clé orpheline, 36 tours d'auteurs (IA-1 R824-R825,
  IA-3 W115-W135, refontes C1-C6 du 10/12).
- Corpus : 1 950 documents = 63 intros + 65 pages sources/index + **1 822 vraies leçons**.
- **Couverture : 940 vraies leçons commentées (51,6 % des 1 822)** ; 8 entrées couvrent
  des pages sources. Les 34 livres traités sont complets sur leurs leçons SAUF
  `taqtit-tanawi-2` (18 leçons écrites mais jamais commentées — le statut
  « scan-bloquées » de R825c est obsolète : les htmlFr sont pleins, 15-61 k car) et
  `hadith-1es` (1 leçon, notice al-Zarqānī 13014).
- **30 livres sans aucun commentaire (848 leçons)** : sira-1/2/3es, tafsir-1/2/3es,
  tafsir-tanawi-3, fiqh-3es, fiqh-tanawi-3, hadith-2es, hadith-tanawi-2, qiraat-tanawi-2,
  rasm-wa-dabt-5/6ep, tawhid-1es, ulum-quran-2/3es, ulum-hadith-tanawi-1/2/3,
  usul-fiqh-tanawi-2/3 + waraqat, fikr-islami-tanawi-1/2/3, mantiq-tanawi-1,
  taqtit-tanawi-1/3, faraid-tanawi-3.

## 2. Verdict

1. **L'existant VAUT LE COUP — pas de reprise.** Format v2 homogène à 100 %, notes
   ancrées au bon passage du texte (moteur `ancrer_notes` du builder), fidélité
   factuelle vérifiée par sondes (numéros de textes, noms propres présents dans les
   leçons), typographie propre. Reprendre 940 leçons détruirait du travail sain.
2. **MAIS la couche avait des défauts réels, tous résorbés par R875-C** (voir §3) —
   dont une famille que tout le monde avait laissée passer : **333 troncatures
   « ls cas », « l grand-père », « lle rapporta »** (articles/pronoms amputés) dans
   14 livres de commentaires, ainsi que 151 notes jamais ancrées (les 105 notes de
   tajwid-3es portaient des cibles génériques tamhid/textes/glossaire absentes des
   rubriques réelles du livre) et 126 avertissements standard manquants.
3. **ENCORE ARGUMENTER : oui, mais ciblé.** Médiane 278 mots/entrée (resume + notes +
   points), notes de 54 mots — conforme au standard v2 « guide de lecture ». Sous-
   dimensionnés : `tawhid-2es` en entier (médiane 132 mots), `fiqh-tanawi-2` (198),
   `tafsir-tanawi-1` (202), `qiraat-tanawi-1/3` (207-209) + 21 entrées < 150 mots.
4. **LE VRAI CHANTIER EST LA COUVERTURE** : 867 leçons réelles sans commentaire
   (18 taqtit-tanawi-2 + 1 hadith-1es + 848 livres à zéro). Continuer le remplissage
   par vagues, un livre par vague, au gabarit v2.

## 3. Consolidation R875-C exécutée (ce dépôt, cette poussée)

- **Troncatures (333)** : récupération du littéral de la leçon par fenêtre de mots
  décroissante (283 auto, whitelist d'articles/pronouns, casse respectée) + table
  manuelle vérifiée cas par cas contre les leçons (Elles/Elle/Il/ce qui/à/…, 3
  amputations supprimées, « Nous savons déjà qu'elles reçoivent » réparé) — garde :
  les consignations d'artéfacts OCR (« l acquis », « acquitt ées ») restent intactes.
- **Guillemets (158)** : » manquant inséré à la bordure de fragment avant le «
  suivant ; « manquant inséré devant le fragment d'un » orphelin — équilibre 0.
- **Ancres (151)** : cibles recalées sur les rubriques réelles (recouvrement de
  tokens translittérés, h1-h6 puis blocs, 2 chapeaux) — re-test moteur : **0 note
  sans ancre sur 2 721**.
- **Avertissement standard (126)** posé (tafsir-tanawi-1/2, hadith-tanawi-1/3,
  usul-fiqh-tanawi-1, taqtit-tanawi-2).
- **Vocabulaire (1 556 entrées)** : 488 doublons latins vidés de la colonne `ar`
  (rendu translit inchangé), ~110 paires reconstruites depuis les glossaires des
  leçons avec validation `pair_ok_v2` systématique (dont la famille shifted de
  hadith-1ep 12797 : kāna rajulun كان رجل, shaṭnayn شَطَنَيْنِ), 3 caractères persans
  normalisés (ی→ي), 1 colonne décalée ré-assignée, 30 `ar` ordures vidées (sharḥ
  شَرْح…), 4 formes corrigées ancrées leçon (التخيير, المراطلة, الْأَقْوَاتِ,
  arkān az-zawāj) + **26 « az-zwrāj » corrigés dans la leçon fiqh-2es pdf-17**
  (couche livres). Résidu consigné : 100 paires = tolérances légitimes du corpus et
  divergences fr/ar des couches du tirage (ex. al-bayʿāt al-fāsida ↔ البيوع الفاسدة),
  496 colonnes `ar` mono-remplies (rendu translit, aucun arabe inventé sans ancrage).
- **Espaces fines intra-mot (2)** réparées.
- État final : **0 note sans ancre, 0 avertissement manquant, 0 guillemet
  déséquilibré, 0 apostrophe droite, 0 rendu vocabulaire cassé, 34/34 JSON valides**.
- Résidus détaillés : `work/r875/residu-{texte,meta,vocab,vocab2,vocab3,ancres}.json` ;
  scripts `scripts/r875-*.py` joints.

## 4. La suite (dans l'ordre)

1. **Vague 16** : taqtit-tanawi-2 (18 leçons mīqāt) + hadith-1es 13014 — achève les 34 livres.
2. **Vagues suivantes** : les 30 livres à zéro, un livre par vague, gabarit v2
   (resume 2-3 phrases, 3-5 notes ancrées de 40-80 mots, 3-6 points, vocabulaire
   complet, avertissement standard).
3. **Argumentation ciblée** : enrichissement de tawhid-2es (médiane 132 → standard),
   puis fiqh-tanawi-2, tafsir-tanawi-1, qiraat-tanawi-1/3 et les 21 entrées < 150 mots
   (au fil des vagues sur ces livres).
4. Les intros et pages sources restent hors périmètre (convention établie), sauf
   décision contraire.
