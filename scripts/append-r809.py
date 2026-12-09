#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R809 — append de l'entrée worklog.md avec garde anti-doublon."""
import hashlib, io, re, sys

TRACE = hashlib.md5(b"r809-main").hexdigest()
ENTRY = """## R809 — 2026-12-10 — IA-1 — livraison IA-4 usul-qiyam-6ep entière (2 fichiers, L475-L499) : livre complété 25/25 ; QA 300/300 sur 11 livres ; registre hand → 1493

- REÇU du propriétaire : 2 fichiers md IA-4 — usul-qiyam-6ep (أصول القيم في القرآن والسنة — 6ᵉ primaire) complet المقدمة + 20 leçons de valeurs + 2 أنشطة + مصادر + فهرس (docIds pdf-mut23h2z-475 → 499). Consigne : « nettoyer, vérifier, mettre au nombre des autres leçons » (livraison récupérée d'IA-4 et déposée en upload). JSON existait (25 slots vides 475-499, titres FR/AR matrice, pdfUrl habous 404 pour trace, intro docId 22192 déjà traduite). Conformément au « SUIVANT » de R807/R808 (restes bloquee : usul-qiyam-5/6ep).
- MAPPING IA-4 EXACT (docIds directs) : 25 sections = 25 slots du JSON — vérifié au parseur (scripts/r809-qiyam6-parse.py : 25/25, 0 docId manquant, 0 hors slot, 0 doublon). Pas de collision avec les 28 revendications pdf-mut23h2z-447→474 d'un autre livre.
- NETTOYAGE IA-1 (scripts/r809_qiyam_lib.py + poses a/b) : (a) html arabe — balise d'honnêteté sous le h1 de chaque leçon close par « — A REMPLACER » (convention taqtit/fikr), notes IA-4 [يُقابَل …] converties en balises arabes honnêtes, [A REMPLACER : …] réformées au même gabarit ; intro 475 = corps canonique du JSON (présentation docId 22192) reprise telle quelle, sans balise (page authentique) ; (b) htmlFr — paragraphe d'honnêteté d'armature, mentions « (à confronter : …) », rubrique « Ce qu'il faut retenir » (3 items × 25) ajoutée, réserve de consignation standard ; aucune invention de contenu, énoncés des activités non inventés (cadre seul).
- RECROISEMENT CORANIQUE IA-1 : 61 citations ﴿…﴾ vérifiées au corpus Tanzil quran-simple (scripts/r809-verses-check.py, comparateur tolérant Warš/Hafs avec squelette radical) — toutes conformes ; 3 artefacts d'outil tranchés à la main (طه 14 pris pour العنكبوت 45 par la recherche de référence ; الفاتحة 1 et البقرة 235/آل عمران 155 cités en mention textuelle ; السميع البصير sans référence).
- CORRECTIONS FACTUELLES IA-1 sur la matière IA-4 (~40, loguées par les poses) : hadith de La Mecque reformulé à la version attestée « والله إنك لخير أرض الله وأحب أرض الله إلى الله… » (al-Tirmidhī, sahih) ; « من لا يرحم الناس لا يرحمه الله » → « من لا يرحم لا يرحمه الله » (moutafaq ʿalayhi) ; garbles arabes (على خلفاء، الجنة كالجن من كالدرع، صمام الدين → عين الدين، وحد → حدّ، وومغفرة، رجعها كيوم ولدت، ما يتيه بأصل الاعتدال، سلم الرحمة يحرمانه، تأهب بدخول، تشريفه عليها لعموم، اقتفاء الآثار خلف الغيب، الإله البشري → التأله، تنفيذ → ينفصل، الاسقاع → إفشاء، أوصال → أعضاء، سبك → سلك، الأجنسة → الأجناس، بحرمة → بحرية الاجتهاد، قوام → قيام، وطبقة وتلاوم، تعليما رب الشخص، مقصودون، برك في عمره…) ; garbles français (le squelette de l'hypocrite → le signe, Thématiques ordonnées, la médianité découle la témoignage, occupation de leurs membres à rénover, en tous ses degrés, ses destinaires, l'offre d'affection, sauvegardee, apaissement, bénédiction dans l'âge, rarefie, en héritage de celle d'ici-bas…) ; « أولو الأمر: أهل الولاية والاعتبار » → « والأمر ».
- POSES (scripts/r809-qiyam6-a.py + b.py) : 25/25 — intro (475, corps canonique + retenir) + 20 leçons de valeurs (armature officielle : الأهداف/تهميد/النصوص المؤسسة/الشروح المعجمية/التحليل/أسئلة) + 2 séances d'activités (cadre seulement, énoncés officiels balisés) + مصادر (liste de sources de travail assurées) + فهرس (reconstitué, balisé).
- QA (scripts/r809-qa.py, standard r800 étendu au 11e livre) : 300/300 OK, exit 0 — fikr1 28, tajwid-3es 28, fikr2 28, qiraat2 28, qiraat3 23, ulum-hadith-3 27, taqtit-3 30, fikr3 27, sira-3es 27, rasm6 29, qiyam6 25. Détail qiyam6 : h1 partout, 0 arabe dans le htmlFr, ≥600 car., rubrique retenir ×25, guillemets appariés, balise arabe honnête présente (intro 475 exemptée : page authentique), qa-lesson auto-fix (apostrophes, NNBSP) réinjecté.
- REGISTRE : hand → 1493 (+25 docIds pdf-mut23h2z-475 → 499). MATRICE (scripts/r809-registre-matrice.py) : 25 lignes usul-qiyam-6ep bloquee → prete (notes de consignation conservées + note de livraison ajoutée) ; en-tête de section mis à jour (0 restante actionnable) ; récapitulatif d'en-tête inchangé (convention des vagues).
- RÉSERVES consignées : la sélection exacte des textes imprimés du fascicule ministériel 2026 reste invérifiable (portail habous hors service, aucune copie locale du 6ᵉ — contrairement au scan usul-qiyam-5ep acquis 29/11) — leçons posées sur des textes certains (muṣḥaf standard, hadiths canoniques au niveau de la collection), balises arabes honnêtes dans chaque leçon ; énoncés des deux séances d'activités non inventés ; pdfUrl habous 404 pour trace ; recroisements précédents toujours ouverts.
- AVANCEMENT : usul-qiyam-6ep 25/25 (livré R809) · rasm-wa-dabt-6ep 29/29 · tajwid-3es 28/28 · sira-3es 27/27 · fikr-islami-tanawi-3 27/27 · taqtit-tanawi-3 30/30 · ulum-hadith-tanawi-3 27/27 · qiraat-tanawi-3 23/23 · fikr-islami-tanawi-2 28/28 · qiraat-tanawi-2 28/28 · fikr-islami-tanawi-1 28/28 · usul-fiqh-tanawi-2 30/30 audité.
- SUIVANT : livraison IA-4 usul-qiyam-5ep reçue en upload — traitement au même gabarit (R810) ; extraction VLM des scans locaux (usul-qiyam-5ep 100 p., rasm6 130 p.) pour combler les balises honnêtes ; fetch avant reprise.
- trace """ + TRACE + "\n"

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
ids = re.findall(r"## R(\d+) —", content)
last = max(int(x) for x in ids) if ids else 0
if last >= 809:
    print(f"REFUS : une entrée R{last} >= R809 existe déjà."); sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print("worklog : entrée R809 ajoutée (trace", TRACE + ")")
