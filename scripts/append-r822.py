#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R822 — append de l'entrée worklog.md avec garde anti-doublon."""
import io, sys

TRACE = "b4d92e60a17c83f5e296b4d10c8a7f33"
ENTRY = f"""## R822 — 2026-12-11 — IA-1 — passe éditoriale guillemets livrée (corpus : 0 droit) ; leçons 24-27 et taqtit-2 BLOQUÉES (scans perdus au recycle, sources verrouillées)

- REÇU du propriétaire : « continue » → exécution du SUIVANT de R821.
- SYNC : origin/main = 5b975a1 (CI R821), pull ff-only propre, arbre propre.
- PERTE MATÉRIELLE (3e recycle) : content/textbooks-src/ (43 scans, 671 Mo) emporté — y compris usul-fiqh-1-thanawi_text.pdf (200 p., source du manuel usul-fiqh-tanawi-1). Ré-acquisition tentée et REFUSÉE par le réseau : archive.org (domaine 000, nœuds ia801604/ia601509 en 429 persistant), web.archive.org (000), miroirs marocains (alislah.ma sans liens exploitables, aimamaroc JS, wacmacom 403, Scribd login-wall, Drive : premier candidat = autre livre « جنّة المعروف وتعارف » Dar aḍ-Ḍiyāʾ 2005 [73 p. CamScanner], second = « Infected file » sans contournement possible), HuggingFace datasets = bibliothèques classiques uniquement (prophet-mosque/waqfeya/shamela — pas de manuels marocains). Canal mortgaalwsol figé à l'id 491 (القياس — aucun متن pour les leçons 20-27). → LEÇONS 24-27 (matrice 23/27) BLOQUÉES tant que le scan n'est pas ré-acquis ; taqtit-2 (ISBN 978-9920-770-96-5) : même verdict, même murs.
- ACQUIS DE SECOURS : martaqa-classic-KTB_0037300.pdf (édition classique de la manẓūma Marṭaqī al-Wuṣūl, via aljam3.com → HF ieasybooks-org/prophet-mosque-library, 159 p., SANS couche texte) copié vers content/textbooks-src/ (hors git, volatil) — sert au recroisement متن mais ne remplace pas le manuel scolaire (pas d'الشرح/الأهداف/الاستثمار imprimés).
- PIVOT exécuté : passe éditoriale guillemets (SUIVANT des rounds R814-R821), audit maison scripts/r822-audit-guillemets.py (comptage hors balises uniquement — le premier jet comptait les attributs HTML et donnait 1 339 faux positifs).
- CORRECTIONS LIVRÉES (49 JSON de livres modifiés, format indent=2/ensure_ascii conservé, garde-fous parité + longueur inchangée) :
  (a) conversion de masse scripts/r822-fix-guillemets.py — 1 328 docs balayés : " DANS un span « » → guillemets courbes imbriqués “ ” (convention R739), " hors span → paires « » ; 168 docs réellement convertis (1 343 " de texte), 8 à parité impaire exclus ;
  (b) 8 docs manuels (scripts/r822-fix-manuels.py + r822-fix-orphelins.py) : fiqh-1es/11443 (" orphelin avant « Ibn ʿUmar dit » supprimé puis conversion), hadith-tanawi-1/12925 (" fermant inséré après « Généreux, précieux, cher... », paire interne mal formée «Son frère» → “Son frère”, » externe inséré avant « Numéro Al-Muwatta »), tafsir-tanawi-1/13527 (" fermant inséré avant « Les mécréants dirent alors »), tafsir-tanawi-1/13587 (" fermant inséré avant le » final de la première occurrence du verset an-Naḥl 68-69), hadith-2es/pdf-20 (18 " → 9 paires, citations dialogue au niveau externe + imbriquées dans les notes), mantiq-tanawi-1/16146 («« doublé → «, citation interne en courbes, » externe inséré après [Sharh al-Bunani... p. 70]), fiqh-tanawi-1/11970 (mention métalinguistique du caractère dans la note du traducteur reformulée « un guillemet droit fermant sans ouvrant »), taqtit-tanawi-3/pdf-mut23h2w-340 (les 15 " = SECONDES D'ARC : → ″ U+2033 hors balises + minutes ʿ entre chiffres → ′ U+2032 — pas des citations !) ;
  (c) normalisation d'imbrication scripts/r822-normalise-imbrication.py — 287 docs, 3 698 marqueurs : toute paire « » ouverte à profondeur ≥ 2 → “ ” (convention), garde-fou comptes « == » ;
  (d) scripts/r822-fix-confinés.py — 39 « orphelins confinés à leur paragraphe → insertion de » + U+202F avant le </p> (convention R814) ;
  (e) scripts/r822-fix-fermants-redondants.py — 2 » redondants immédiatement après une ” supprimés (hadith-1es/12961, /12998).
- VÉRIFICATIONS : comptage global hors balises — 0 apostrophe droite, 0 guillemet droit dans TOUT le texte FR du corpus (64 livres) ; qa-lesson.py PASS ×4 sur échantillons corrigés (11443 : 11 paires, 13587 : 70, pdf-20 : 55, 12925 : 8 — 0 arabe, 0 apostrophe droite, balises appariées) ; build-site vert (1 991 pages, livres 64, savant 1925/1925 — 0 en attente, garde-h1 0/2, commentaires 79/1950).
- RÉSIDU CONSIGNÉ (défaut distinct, préexistant aux droits — rapport scripts-translate via tr-tmp/r822-orphelins.json commis) : 17 docs avec « » non appariés exigeant une lecture éditoriale par cas — 5 « orphelins NON confinés (hadith-tanawi-1/12990 ×3 : citations de hadiths à cheval sur paragraphes, /13135 ×2 dont une fin sans </p> [zone liste/table]), 16 » orphelins (14 docs ×1 : pdf-mut23h2x-406, 13625, pdf-mut23h2n-8, 16167, 16171, 16173, 16182, 19159, 19282, 19318, 14790, pdf-mut23h33-575, 13596, 19341 ; + ulum-quran-2es/19274 ×2) — placements à juger sur le sens des citations, pas mécaniquement (risque de corruption).
- AVANCEMENT : leçons 1 862 transcrites (inchangé — 0 nouvelle leçon ce round) ; matrice usul-fiqh-tanawi-1 : 23/27 (4 afaire, bloqués scan) ; typographie du corpus portée à 0 droit.
- SUIVANT : (1) ré-acquisition des scans usul-fiqh-1-thanawi_text.pdf et taqtit-2 (ISBN 978-9920-770-96-5) dès un accès archive.org/miroir retrouvé — débloque leçons 24-27 (dernière fournée usul-fiqh-tanawi-1) et 21 leçons taqtit-tanawi-2 ; (2) résidu « » orphelins (17 docs, rapport r822-orphelins.json) ; (3) refontes translittération hadith-6ep/hadith-5ep/rasm-wa-dabt-4ep — BLOQUÉES aussi (scans perdus) ; (4) fetch avant reprise.
- trace {TRACE}
"""

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
if TRACE in content or "## R822" in content:
    print("REFUS : entrée R822 déjà présente.")
    sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print("worklog.md : entrée R822 ajoutée, trace", TRACE)
