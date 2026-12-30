#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# R891 — mise à jour du worklog : réordre chronologique (R890 replacé après R889)
# + ajout de l'entrée R891 en fin de fichier.
from pathlib import Path

F = Path('/home/z/my-project/minhaj-repo/worklog.md')
lines = F.read_text('utf-8').splitlines()

i890 = next(i for i, l in enumerate(lines) if l.startswith('## R890 '))
i889 = next(i for i, l in enumerate(lines) if l.startswith('## R889 '))
assert i890 < i889, (i890, i889)
blk890 = lines[i890:i889]          # R890 + ses puces + trace + ligne vide
rest = lines[:i890] + lines[i889:]
# supprime la ligne vide de fin de bloc en trop si rest finit par vide
out = rest + blk890
# retire les lignes vides multiples en fin de R890 bloc avant R889? (déjà dans blk890)
txt = '\n'.join(out).rstrip('\n') + '\n'

R891 = """## R891 — 2026-12-30 — IA-1 — VAGUE 31 : rasm-wa-dabt-6ep (intro 18646 + 29 leçons pdf-mut23h3a-652..680) — deuxième livre des 17 restants à zéro couvert au gabarit v2, compteur 1407 → 1437/1950 (exécution de la SUITE de R886→R890 : mandat « CONTINUE »)
- PÉRIMÈTRE : الرسم والضبط (6ᵉ année de l'enseignement primaire traditionnel : l'arǧūza ʿUmdat al-Bayān d'al-Wadghīrī avec le commentaire Bahǧat al-naẓar wa-l-ʿiyān d'al-Masārī) commenté en entier au gabarit v2 : intro (présentation du manuel, étapes pédagogiques des leçons — objectifs, matn, analyse, évaluation, exploitation, préparation —, ʿilal, pratique marocaine des muṣḥaf et des tablettes alwāḥ, table des matières) ; l'élision du wāw (deux motifs : iktifāʾ par la ḍamma dans les lexèmes d'usage abondant — yazʿ au verset 11 de la sourate 17, sanadʾ au verset 18 de la sourate 96 — et la rencontre de deux wāw jumeaux avec examen racine/additif) ; l'élision du nūn (second nūn additif) ; le lām redoublé (nom divin à deux lām sans alif intermédiaire au verset 1 de la sourate 96, lām de génitif réduit au verset 2 de la sourate 1, différend discuté dans le Fatḥ al-manān d'Ibn ʿĀshir) ; la graphie du hamza ×11 (début de mot ; noté wāw et élidé après quiescence ; médian et final après alif ; quiescent au milieu après voyelle et final ; final au nominatif noté wāw ; voyellé précédé d'une voyelle ; ḍammé après kasra suivi du wāw du pluriel ; succession de deux graphies ×2) ; hamz al-waṣl ×2 (lieux d'élision et suite) ; l'addition des alif ×2, du yāʾ et du wāw ; les deux yāʾ et les mots écrits séparément et liés ×6 (mā liée et disjointe, outils an/in et leurs sœurs, canons récapitulatifs, frontière entre l'arrêté et l'effort personnel) ; la graphie du tāʾ féminin ; la conclusion ×2 (le savoir, un don et une humilité ; louange, supplication et monologue avec l'achèvement du poème en dhū al-qaʿda 1229 de l'hégire et ses 387 bays) ; la liste des sources ; l'index — 30/30 documents commentés, couche books INTACTE (0 champ modifié), ANCRAGE SUR TRANSLITTÉRÉ ONLY.
- MÉTHODE : lecture intégrale des 30 documents (63 098 caractères plain extraits, scripts/r891-extract-lessons.py) avant rédaction ; cibles copiées programmatiquement du littéral des plain (espaces fines U+202F préservées au caractère près ; lignes-gabarit répétées « Le texte officiel du manuel étant acquis… » jamais utilisées comme cibles — ancrage ambigu ; séquences NFD des plain 663/677 contournées par des cibles NFC-stables) ; lexique du livre extrait avec validation pair_ok_v2 (scripts/r891-lexique.py, 153 mots ; retouche OCR consignée : Idrīs rétabli sur la forme imprimée du livre, paire Aʿrāb↔إعراب écartée) ; rédaction en huit lots parallèles (r891-ent-a..h) avec autovalidation par lot (scripts/r891-ent-validate.py : les 8 lots PASS au premier passage officiel — bornes post-gloses, cibles verbatim, clés au lexique, gloses à la 1ʳᵉ occurrence par champ, typographie ; zéro marqueur orphelin) ; gloses « phonétique + arabe » posées à la rédaction par marqueurs @@clé@@ remplacés par la passe automatique (376 gloses, 78 mots distincts, 92 clés toutes couvertes par r891-formes — AUCUNE forme arabe inventée ; mots diacritiques sans forme imprimée PARAPHRASÉS : yazʿ, ʿuthmānī, ḏī, arǧūza, Ibrāhīm, al-Kattānī…) ; vocabulaire 240 paires (8 par entrée) remplies depuis le lexique validé ; auteur/avertissement injectés depuis le littéral tafsir-3es EN LIGNE (R891, 30/12/2026) ; madda U+0622 canonisée décomposée.
- VALIDATION (r891-add.py + r891-assemble.py, joints) : ancres 0 sans ancre sur 30 entrées — 120 notes = 120 marqueurs ancre-comm posés (moteur ancrer_notes du builder, contre-lecture sur fichier RE-LU du disque, les 30/30 blocs d'ancrage de la 1ʳᵉ note retrouvés : Objectifs, La règle, Justification, témoins, Note méthodologique des sources, index) ; vocabulaire : 100 % des 240 paires ar↔translit validées pair_ok_v2 ; gabarit v2 respecté : resume 25-75 mots (comptage post-gloses), notes 3-4 de 35-90 mots, points 3-4, vocabulaire 8 par entrée ; typographie propre : 0 tiret cadratin, 0 apostrophe droite, guillemets appariés, 0 double espace, 0 parenthèse imbriquée, 0 HTML ; 0 glose diacritique sans arabe adjacent à la 1ʳᵉ occurrence par champ.
- QA : build --publier . 2016 pages + 2028 racine, commentaires 1407 → 1437/1950, avancement 1437, page du livre « ✧ 30 commentaires pédagogiques rédigés dans ce manuel » (29 leçons + intro), notes rendues vérifiées (introduction.html : 4 cartes ; pdf-mut23h3a-652/664/680 : 4 cartes chacune) ; qa-liens 2052 × 34685 PASS (0 404) ; qa-onglets 43/43 PASS (console sans erreur) ; qa-structure h1 PASS ; recherche : docIds pdf-mut23h3a-652..680 dans index-ep.js (29/30 — l'intro 18646 indexée par contenu sans docId listé, motif établi R889/R890) et sondes de contenu PASS ; qa-apparat 6 échecs pré-existants inchangés (hadith-3es, hors-ligne, index-es) ; scripts r891-*.py + r891-ent-a..h.json + r891-entries.json joints ; worklog R891 (entrée R890 remise en ordre chronologique après R889) ; SUIVANT vague 32 précisé (tawhid-1es, premier des 16 restants, puis ulum-quran-2/3es, ulum-hadith-tanawi-1/2, usul-fiqh-tanawi-2/3 + waraqat, fikr-islami-tanawi-1/2/3, mantiq-tanawi-1, taqtit-tanawi-1/3, faraid-tanawi-3).
- trace 1a2c7683814e9215
"""
txt = txt.rstrip('\n') + '\n\n' + R891
F.write_text(txt, 'utf-8')
n = len(txt.splitlines())
print('worklog réécrit :', n, 'lignes')
i890b = next(i for i, l in enumerate(txt.splitlines()) if l.startswith('## R890 '))
i889b = next(i for i, l in enumerate(txt.splitlines()) if l.startswith('## R889 '))
i891b = next(i for i, l in enumerate(txt.splitlines()) if l.startswith('## R891 '))
print('ordre : R889 ligne', i889b, '< R890 ligne', i890b, '< R891 ligne', i891b)
