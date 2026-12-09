#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R808 — append de l'entrée worklog.md avec garde anti-doublon."""
import hashlib, io, re, sys

TRACE = hashlib.md5(b"r808-main").hexdigest()
ENTRY = """## R808 — 2026-12-09 — IA-1 — livraison IA-4 rasm-wa-dabt-6ep entière (6 fichiers, 90 KB, L01-L29) : livre complété 29/29 ; QA 275/275 sur 10 livres ; registre hand → 1468

- REÇU du propriétaire : 6 fichiers md IA-4 — rasm-wa-dabt-6ep (الرسم والضبط — 6ᵉ primaire, ʿUmdat al-Bayān d'al-Wadghīrī × Bahjat al-Naẓar d'al-Masārī) complet L01-L29 + sources + فهرس. Consigne : « nettoyer, vérifier, mettre au nombre des autres leçons » (livraison récupérée d'IA-4 et déposée en upload). JSON existait (29 slots vides pdf-mut23h3a-652 → 680, titres FR/AR matrice, pdfUrl habous 404 pour trace, intro 18646 déjà posée en registre hand).
- MAPPING IA-4 EXACT (docIds directs) : L01-L29 = slots 1-29 du JSON — vérifié titre par titre au parseur (scripts/r808-rasm-parse.py : 29/29, 0 docId manquant, 0 hors slot) ; seuls écarts : décoration « تابع 1..4 » IA-4 sur 652/671-674 (slots « تابع » gardés) et espace du titre 678 — bénins, docIds et contenus concordants.
- NETTOYAGE IA-1 (scripts/r808_rasm_lib.py + poses a-f) : (a) html arabe — chaque balise [A REMPLACER : ...] IA-4 convertie en balise arabe honnête conservant l'information de place, close par « — A REMPLACER » (convention taqtit/fikr), balise d'en-tête de présentation sous le h1 ; (b) htmlFr — paragraphes « Bays du matn » et balises inline convertis en mentions honnêtes (« à consigner de la source imprimée », « (à consigner : ...) ») sans la chaîne balise, rubrique « Ce qu'il faut retenir » (3 items × 29) ajoutée, réserve de consignation standard ; aucune invention de contenu.
- CORRECTIONS FACTUELLES IA-1 sur la matière IA-4 : L06 garble français « ou mains en mouvement » → « ou d'une lettre voyellée » (rendu de لحروف العلة أو المتحركة) ; L07 « dans la leçon en rond » → « lors de la lecture en rond » (مداورة القراءة) ; L01 iʿrāb du verset al-ʿAlaq 18 — الزَّبَانِيَةَ → الزَّبَانِيَةِ (annexion, sᵃnadʿu z-zabāniya) ; L28 artefact d'hésitation arabe « «النهضة? بل: الاستقصا» » nettoyé en « «الاستقصا» » (la liste française ne le portait pas). Exemples coraniques IA-4 recroisés IA-1 (Esra 11 يدع, ʿAlaq 18 سندع الزبانية, Nisāʾ 153 جاءت/سألوا/الصاعقة, Maʾida 60 سواء, Baqara 5 أولئك / 14 آمنوا / 61 اهبطوا / 90 بئسما, Hashr 7 لذي/كي/ابن السبيل/اتقوا/انتهوا, Isra 7 احسنتم/ليسوا/مرة, Fatiha 2 لله) — conformes au rasm ʿuthmānī (Tanzil) ; aucun exemple invérifié n'avancé par IA-4 (balisé).
- HONNÊTETÉ IA-4 consignée : les أبيات المتن (27 chapitres du poème) ne sont pas restituables depuis l'OCR dégradé du sharḥ (archive.org, scan CamScanner) — AUCUNE bay inventée ; le fascicule officiel local (content/textbooks-src/rasm-wa-dabt-6ep.pdf, scan 130 p. acquis 29/11, sans couche texte) est la voie de consignation des bays et recensements officiels ; réserve standard posée dans chaque leçon + balises arabes honnêtes.
- POSES (scripts/r808-rasm-a/b/c/d/e/f.py) : 29/29 — 27 leçons IA-4 (règles du rasm d'après le sharḥ éd. Maʿkūl 2022 + tradition maghrébine : élision wāw/nūn, lām redoublé, figuration du hamza en 8 chapitres, hamza de liaison en 2, addition des alif en 2, du yāʾ, du wāw, coupés/liés en 5, tāʾ féminin) + 2 conclusions du poème (1229 H., 387 bays, Wadghīrī al-Bakrāwī) + sources (al-Dānī 444, al-Kharrāz 718, al-Tanasī 899, Shāṭibiyya 298 bays, anciens traités) + index reconstruit à la lettre (652-680).
- QA (scripts/r808-qa.py, standard r800 étendu au 10e livre) : 275/275 OK, exit 0 — fikr1 28, tajwid-3es 28, fikr2 28, qiraat2 28, qiraat3 23, ulum-hadith-3 27, taqtit-3 30, fikr3 27, sira-3es 27, rasm6 29. Détail rasm6 : h1 partout, 0 arabe hors marqueurs dans le htmlFr, ≥600 car., rubrique retenir ×29, guillemets appariés, balise arabe honnête présente (sonde marker étendue au livre), qa-lesson auto-fix (apostrophes, NNBSP) réinjecté.
- REGISTRE : hand → 1468 (+29 docIds pdf-mut23h3a-652 → 680). MATRICE (scripts/r808-registre-matrice.py) : 29 lignes rasm6 local → prete (notes IA-3 d'acquisition conservées + note de livraison ajoutée) ; en-tête de section mis à jour (0 restante actionnable) ; récapitulatif d'en-tête inchangé (convention des vagues).
- RÉSERVES consignées : les أبيات المتن des 27 chapitres et les recensements officiels (حصر المواضع, listes de lexèmes) restent à consigner depuis le fascicule officiel local (scan 130 p. sans couche texte — extraction VLM page par page à faire) ou l'édition Maʿkūl 2022 ; pdfUrl habous 404 pour toutes les leçons (trace conservée) ; recroisements précédents toujours ouverts (bays qiraat2/3, matn Nukhba, manzūma al-ʿAlamī, recroisement tajwid au commentaire Nuǧūm) ; décompte du ḥirz (444/1173) non tranché.
- AVANCEMENT : rasm-wa-dabt-6ep 29/29 (livré R808) · tajwid-3es 28/28 · sira-3es 27/27 · fikr-islami-tanawi-3 27/27 · taqtit-tanawi-3 30/30 · ulum-hadith-tanawi-3 27/27 · qiraat-tanawi-3 23/23 · fikr-islami-tanawi-2 28/28 · qiraat-tanawi-2 28/28 · fikr-islami-tanawi-1 28/28 · usul-fiqh-tanawi-2 30/30 audité.
- SUIVANT : extraction VLM des أبيات du fascicule local rasm6 (130 p. scan) pour combler les balises honnêtes — même traitement pour rasm-wa-dabt-5ep si livraison ; recroisements précédents ; fetch avant reprise.
- trace """ + TRACE + "\n"

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
ids = re.findall(r"## R(\d+) —", content)
last = max(int(x) for x in ids) if ids else 0
if last >= 808:
    print(f"REFUS : une entrée R{last} >= R808 existe déjà."); sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print(f"worklog.md : entrée R808 ajoutée (dernière R{last}), trace {TRACE}")
