#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R805 — append de l'entrée worklog.md avec garde anti-doublon."""
import io, re, sys

TRACE = "8b31f0a7c4d92e651a3f7c08b2d4e916"
ENTRY = """## R805 — 2026-12-09 — IA-1 — livraison IA-4 taqtit-3 entière (5 fichiers, 32 KB) : livre complété 30/30 ; QA 190/190 sur 7 livres ; registre hand → 1391

- REÇU du propriétaire : 5 fichiers md IA-4 — taqtit-tanawi-3 (التوقيت 3e, al-Jāmiʿ al-Mufīd d'al-ʿAlamī) complet : entrées 337-366 traitées. Consigne : « voila ». JSON existait déjà (30 slots vides pdf-mut23h2w-337 → 366, titres FR matrice).
- MAPPING IA-4 EXACT (docIds directs) : 337 répartition, 338 schéma taʿdīl, 339=L03 intro, 340=L04, 341=L05, 342-348=L06-L12, 349-355=L13-L19 (dont 350 activités), 356-361=L20-L25 (dont 361 activités), 362 manzūma, 363 lexique, 364 tarājim, 365-366 index (non traités IA-4 → composés IA-1).
- HONNÊTETÉ IA-4 consignée dans la livraison : le matn poétique منظومة الجامع المفيد d'al-ʿAlamī (m. 1373 H./1954) est INTROUVABLE en ligne (recherche ciblée du 09/12/2026, homonymes seulement) — compositions pédagogiques fondées sur la science mīqāt marocaine (al-Marrākushī Jāmiʿ al-mabādī + titres officiels), AUCUNE bay inventée, balises [A REMPLACER] → remplacées par balise arabe honnête + notes leçon + NOTE-CONTENU. BALISE BLOQUANTE IA-4 RESPECTÉE : aucune version devancée du matn poussée (leçon 26 = repère documenté).
- POSES (scripts/r805-taq-a/b/c/d/e.py) : 30/30 — 24 leçons IA-4 structurées + exemples numériques vérifiés en Python (addition 25°30'15"+40°40'50"=66°11'5" ; soustraction 120°45'30"−65°50'45"=54°54'45" ; interpolation 34°→2°18' ; 354 mod 7=4) + 2 séances d'activités composées + lexique composé des définitions du cours + tarājim (al-Marrākushī m. ≈660 H., al-ʿAlamī m. 1373 H.) + 365/366 composées.
- QA (r800-qa.py, BOOKS étendu au 7e livre) : fikr1 28/28, tajwid-3es 26/26, fikr2 28/28, qiraat2 28/28, qiraat3 23/23, ulum-hadith-3 27/27, taqtit-3 30/30 — 190/190 OK, exit 0.
- REGISTRE : hand → 1391 (+30). MATRICE (scripts/r805-matrice.py) : 30 lignes → prete, section mise à jour.
- RÉSERVES consignées : fascicule habous toujours 404 (grille exacte, seuils du commentaire, lexique officiel, bibliographie, énoncés d'activités) ; MATN POÉTIQUE D'AL-ʿALAMĪ TOUJOURS À RECUEILLIR (édition imprimée/manuscrit + Taqrīb al-baʿīd) — repère bloquant posé à la leçon 26 ; coefficients d'al-ʿAlamī non vérifiés (tables introuvables) ; recroisements précédents toujours ouverts (bays qiraat2/3, matn Nukhba) ; annexes tajwid-3es (473-474) toujours en attente IA-4 ; décompte du ḥirz (444/1173) non tranché.
- AVANCEMENT : taqtit-tanawi-3 30/30 · ulum-hadith-tanawi-3 27/27 (créé R804) · qiraat-tanawi-3 23/23 · fikr-islami-tanawi-2 28/28 (fusion R803) · qiraat-tanawi-2 28/28 · fikr-islami-tanawi-1 28/28 · usul-fiqh-tanawi-2 30/30 audité · tajwid-3es 26/28 (annexes IA-4 en attente).
- SUIVANT : annexes tajwid-3es (473-474) pour clore à 28/28 ; recroisements (bays qiraat2/3, matn Nukhba, manzūma al-ʿAlamī) ; fetch avant reprise.
- trace """ + TRACE + "\n"

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
ids = re.findall(r"## R(\d+) —", content)
last = max(int(x) for x in ids) if ids else 0
if last >= 805:
    print(f"REFUS : une entrée R{last} >= R805 existe déjà."); sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print(f"worklog.md : entrée R805 ajoutée (dernière R804), trace {TRACE}")
