#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R800 — append de l'entrée worklog.md avec garde anti-doublon."""
import hashlib, io, re, sys

TRACE = hashlib.md5(b"r800-main").hexdigest()
ENTRY = """## R800 — 2026-12-09 — IA-1 — livraison IA-4 nettoyée : fikr-islami-tanawi-1 28/28 + tajwid-3es 18/28 posés, usul-fiqh-tanawi-2 audité conforme ; registre hand → 1247

- REÇU du propriétaire : 10 fichiers md de l'IA-4 dans upload/ — traductions-completes-usul-fiqh-tanawi-2.md (75k, compilation des 30 leçons), fikr1-partie1..5 (leçons 01-26 + clôture), traduction-integrale-tajwid3es-partie2/4/5/6 (leçons 05-08, 13-18, 19-21, 22-26). Tâche : nettoyage, vérification qualité, mise au niveau des autres fichiers.
- ÉTAT DES LIEUX : fikr-islami-tanawi-1 (28 leçons, 0 posées) et tajwid-3es (28, 0) vierges ; usul-fiqh-tanawi-2 déjà posé 30/30 (vagues W80/W83 d'IA-3 + bloc 170-181) ; les trois livres = zone R777 (traduction seule, pdfOnly conservés) déclarée bloquee faute de source (habous 404, archive.org 429/000 — re-sondé ce jour : toujours 000).
- AUDIT usul-fiqh-tanawi-2 (scripts/r800-usul-audit.py, rapport tr-tmp/r800-usul-audit.txt) : CONFORME — 30/30 htmlFr > 500 car, html arabe > 200 car sur 30, pdfOnly 30/30, zéro arabe hors spans (convention FR-seule respectée), h1 partout, aucune leçon < 1000 car ; 3 signatures du md (bays أَصْلُ الْأَدِلَّةِ…, مَا كُتِبَ فِي الْمُصْحَفِ, وَلُغَةُ الْعَرَبِ…) présentes dans le JSON posé → le md IA-4 est bien la compilation des poses existantes ; aucun re-pose.
- FIX de chaîne : le module r800-pose-lib.py avait été créé avec des tirets (r800-pose-lib.py) alors que les data l'importaient souligné — renommé r800_pose_lib.py.
- POSES fikr-islami-tanawi-1 28/28 (scripts/r800-fikr-a.py L01-L12 + r800-fikr-b.py L13-L26 + clôture 445/446, docIds 419-446) : html = composition de travail IA-4 ancrée sur les sources classiques (al-Lumaʿ, Maqālāt, al-Irshād, al-Mawāqif, al-Milal, al-Farq, Sanūsiyya, Umm al-Barāhīn, Jawharat at-tawḥīd) avec marker visible « نص مؤقت… A REMPLACER » en tête de chaque html ; htmlFr structuré au format R777 calibré sur usul L01 (h1 titleFr + intro de cadrage honnête + 2 h2 + « Ce qu'il faut retenir » en ol) — 1,6-2,2k car par leçon.
- POSES tajwid-3es 18/28 (scripts/r800-tajwid-a.py : 451-454 + 459-464 ; r800-tajwid-b.py : 465-472) : matn ad-Durar al-lawāmiʿ — html avec bays consignés en blockquote et balises honnêtes [قراءة OCR غير مؤكدة], bays détruits à l'OCR consignés en réserve (454 maqṣūr, 461 second bay, 470 rāʾ at-Tawba) ; htmlFr nettoyé des corruptions lexicales IA-4 (« befis bay », « shalels », « gesse terzificier », « testiculaire », « surail », « diyalècte », « 창 ٔ+mère », « telferender », docId L08 coupé « pdf-mut23h\\n\\n2z-454 ») et structuré au même format R777.
- RÉATTRIBUTION honnête du bloc waqf : le md IA-4 décalait les sujets (16 ishmām, 17 rāwm/iskān, 18 hāʾ) ; posé selon les titres du livre — 462 تعريف الوقف وأنواعه (définition + 3 espèces), 463 الإشمام (définition/domaine/mواقيع), 464 الوقف على مرسوم الخط (rāwm/iskān + hāʾ, réattribué depuis les md 17-18) ; L26/472 réattribuée au titre réel الأبيات المقررة من متن الدرر اللوامع (le matn du livre identifié par le titre du JSON).
- FIX décalage d'arguments : les leçons activités 459/471 posées avec num=None (« None du manuel… » dans l'intro) et la 472 avec arguments glissés (la string intro itérée comme liste de bays → ValueError) — slots réinitialisés puis re-posés proprement.
- QA (scripts/r800-qa.py, rapport tr-tmp/r800-qa-report.txt) : qa-lesson.py OK 46/46 avec auto-fix typographique et ré-injection (JSON = version corrigée) ; corrections ciblées (« délégation-créeation » 441 → « délégation de la création », « recueille le reste… recueil » 468 → « rassemble ») ; sondes spécifiques : 0 arabe hors spans, h1 en tête, « faut retenir » présent (sonde corrigée après détection de l'auto-fix d'apostrophe), tailles ≥ 600 car (445 clôture sans doctrine exemptée du seuil strict), guillemets appariés, marker A REMPLACER présent sur les 46 html.
- REGISTRE : hand → 1247 (+46 docIds). MATRICE (scripts/r800-matrice.py) : 46 lignes bloquee → prete avec note de livraison (recroisement OCR noté pour tajwid), 10 lignes tajwid notées « IA-4 n'a pas fourni cette leçon (livraison partielle) », note de fusion IA-3 mise à jour (fikr-islami-tanawi-1 28/28 livré, tajwid-3es 18/28, usul-fiqh-tanawi-2 audité conforme).
- RÉSERVES consignées : archive.org inaccessible depuis le sandbox (000) → recroisement des ~15 balises OCR tajwid au commentaire al-Nujūm aṭ-Ṭawāliʿ reporté, balises conservées ; le détail des exercices des séances d'activités (fikr 431/444, tajwid 459/471) reste au fascicule officiel (404) ; sources officielles fikr1 (445) et index (446) posés avec réserves honnêtes.
- AVANCEMENT : fikr-islami-tanawi-1 28/28 (livré) ; tajwid-3es 18/28 (restent L01-L04, L09-L12, 473-474 — à produire quand IA-4 livrera les parties 1 et 3) ; usul-fiqh-tanawi-2 30/30 audité conforme.
- SUIVANT : récupérer les parties manquantes de tajwid-3es (L01-L04 = باب الفتح والإمالة début ; L09-L12 = باب ترقيق الراءات) auprès d'IA-4 ; re-sonder archive.org pour le recroisement OCR ; fetch avant toute reprise.
- trace """ + TRACE + "\n"

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
ids = re.findall(r"## R(\d+) —", content)
last = max(int(x) for x in ids) if ids else 0
if last >= 800:
    print(f"REFUS : une entrée R{last} >= R800 existe déjà."); sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print(f"worklog.md : entrée R800 ajoutée (dernière R799), trace {TRACE}")
