#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R804 — append de l'entrée worklog.md avec garde anti-doublon."""
import hashlib, io, re, sys

TRACE = hashlib.md5(b"r804-main").hexdigest()
ENTRY = """## R804 — 2026-12-09 — IA-1 — livraison IA-4 ulum-hadith-3 entière (5 fichiers, L00-L25 + sources) : livre créé 27/27 ; QA 160/160 ; registre hand → 1361

- REÇU du propriétaire : 5 fichiers md IA-4 — ulum-hadith-tanawi-3 complet (74 KB) : parties 1-5. Consigne : « voila ». Le JSON n'existait pas → LIVRE CRÉÉ.
- CRÉATION (scripts/r804-create.py) : content/books/ulum-hadith-tanawi-3.json — 27 slots depuis la matrice (docIds pdf-mut23h31-529 → 555, titres FR matrice, pdfUrl habous de la matrice, pdfOnly=true) ; subject ulum-hadith / level tanawi-3 / levelAr علوم-الحديث-الثالثة-ثانوي-عتيق (pattern qiraat3) ; intro null (aucun docId d'intro connu — pas d'invention). Titre N04 affiné : « selon son terme » (منتهاه) et non « selon son origine » (le titre matrice était un contresens).
- MAPPING IA-4 COHÉRENT, décalage -1 : ses L00-L25 = matrice N01-N26 (vérifié titre par titre — concordants avec les noms de fichiers du catalogue habous). N27 (555, sources) = à composer, fait.
- MATN : la livraison IA-5 (partie 5) contient le matn Nukhbat al-Fikr ENTIÉR vocalisé (damas.nur.nu × ar.wikisource.org — sections manquantes de damas comblées : ṣaḥīḥ li-dhātihi, ḥasan, fard nisbī) + sa traduction intégrale paragraphe par paragraphe. Posé VERBATIM à la leçon 26 (N26, docId 554) en 11 paragraphes bq() ; htmlFr = présentation + usage pédagogique (la traduction des dossiers est distribuée dans les leçons 2-24, cette leçon est le texte de référence complet).
- POSES (scripts/r804-ulum-a/b/c/d/e.py) : 27/27 — 21 leçons de dossiers IA-4 (matn cité fermes), N01 repère cas dévié (NOTE-CONTENU : document ministériel d'encadrement du pèlerinage 1446 introuvable), 4 séances d'activités composées avec exemples (NOTE-CONTENU), N26 matn entier, N27 bibliographie repère.
- QA (r800-qa.py, BOOKS étendu au 6e livre) : fikr1 28/28, tajwid-3es 26/26, fikr2 28/28, qiraat2 28/28, qiraat3 23/23, ulum-hadith-3 27/27 — 160/160 OK, exit 0.
- REGISTRE : hand → 1361 (+27). MATRICE (scripts/r804-matrice.py) : 27 lignes → prete, section mise à jour (livre créé et livré R804).
- RÉSERVES consignées : fascicule habous toujours 404 (énoncés d'activités, bibliographie, contenu de la N01 cas dévié) ; textes IA-4 du matn à recroiser avec une édition imprimée (Nukhba citée de damas.nur.nu × wikisource — croisée par l'IA-4 mais sans édition imprimée) ; bays qiraat2/qiraat3 toujours à recroiser ; décompte du ḥirz (444/1173) non tranché.
- AVANCEMENT : ulum-hadith-tanawi-3 27/27 (créé) · qiraat-tanawi-3 23/23 · fikr-islami-tanawi-2 28/28 (fusion R803) · qiraat-tanawi-2 28/28 · fikr-islami-tanawi-1 28/28 · usul-fiqh-tanawi-2 30/30 audité · tajwid-3es 26/28 (annexes 473-474 IA-4).
- SUIVANT : annexes tajwid-3es (473-474) pour clore à 28/28 ; recroisements (bays qiraat2/3, matn Nukhba) ; fetch avant reprise.
- trace """ + TRACE + "\n"

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
ids = re.findall(r"## R(\d+) —", content)
last = max(int(x) for x in ids) if ids else 0
if last >= 804:
    print(f"REFUS : une entrée R{last} >= R804 existe déjà."); sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print(f"worklog.md : entrée R804 ajoutée (dernière R803), trace {TRACE}")
