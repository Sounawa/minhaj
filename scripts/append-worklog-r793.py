#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R793 — append de l'entrée worklog.md avec garde anti-doublon renforcée (R420)."""
import hashlib
import io
import re
import sys

TRACE = hashlib.md5(b"r793-main").hexdigest()
ENTRY = """## R793 — 2026-12-08 — IA-1 — taqtit-tanawi-2 pdf-mut23h30-501 (leçon 2 الأعمال الحسابية في الأنساب اللوغاريتمية — Les opérations arithmétiques sur les tables logarithmiques, pp.19-25) : pose neuve ; reprise après recyclage complet du workspace

- REPRISE R109 : workspace recyclé (aucun fichier local survivant) — clone partiel restauré depuis GitHub (source de vérité unique) : depth-1 + blob:none + sparse-checkout (books, scripts, worklogs, registres, manuel taqtit-2) ; le résumé de session périmé (R691/R692, hadith-3es 24/29) désavoué : l'état GitHub réel = hadith-3es 29/29, hadith-tanawi-3 29/29, taqtit-tanawi-2 1/29 (R792) ; fetch + rm .git/tmp_pack_* + pull --rebase avant push (R109).
- MATIÈRE : 7 pages rendues plein-cadre 200 dpi (pp.19-25, scripts/r793-prep-501.py, claim local posé) ; scan sans couche texte — lecture VLM intégrale ; 9 zooms 600 dpi (r793-zooms-501.py) + 2 micro-crops 1200 dpi (r793-micro-501.py) pour l'arbitrage lettre à lettre ; budget d'images respecté (18 lectures).
- ARBITRAGES (consignés) : ① attribution du matn : l'imprimé porte العلائمة (conservé tel quel sans restauration ; l'attendu usuel = al-ʿallāma) ; ② les en-têtes d'exemples portent systématiquement جذز (4 instances) là où les gloses et le bayt portent الجذر — particularité conservée et signalée ; ③ نصف الوتر (le demi-watar = le sinus plein, arc 90°, ratio 10,00000) : و/ن confondus au scan natif 150 dpi, tranché par la terminologie classique (الوتر = la corde) et par le sens — réserve consignée ; ④ التَّصَام عرض فاس : terme du livre pour le sinus du complément (jiba at-tamām), conservé + sens signalé en FR ; ⑤ la règle du tajdhīr porte فكم تقسم tel qu'imprimé (le sens : « tu la divises telle quelle »), signalé entre crochets sans restauration ; ⑥ glose du الجذر et citation de l'istithmār : graphies ambiguës للنسبة/للتسعة et النسبة/التسعة au scan 150 dpi — adjudiquées au sens (« de neuf » : 3×3=9 ; « les neuf et trente » : 25+39=64), réserves consignées ; ⑦ la barre suscrite (caractéristique négative 1̄/2̄/3̄) consignée par macron combinant, convention expliquée à la première occurrence.
- POSE : scripts/r793-pose.py (modèle r792-pose.py, HOME adapté) — leçon 2 : htmlFr neuf 20 649 car (badge 2/29, meta 3 rubriques, objectifs 3, tamhīd, bayt translittéré + consigné en arabe, charḥ 2 gloses + istikhlāṣ 2 items, taḥlīl : 3 règles encadrées + 4 exemples travaillés en matn-table ×9, taqwīm table 4 colonnes + 3 exercices, istithmār al-Khwārizmī [المختصر في حساب الجبر والمقابلة ص: 16-18] + أقرأ النص 3 items, iʿdād 3 items) ; titleFr préexistant conservé.
- RE-POSE CORRECTIVE (force documentée) : la leçon 1 (pdf-mut23h30-500) portait de l'arabe nu hors span RTL dans le dd « Position dans l'imprimé » (فهرس المحتويات + titre imprimé) — contrôle dur absent de sa QA R792 ; re-posée en spans R685 (17 727 car), contrôle dur ajouté à la QA du tour.
- QA : qa-lesson.py PASS sur les deux leçons (20 650 car : 0 arabe hors spans, 27 paires de guillemets, balises appariées, 0 apostrophe droite) ; scripts/r793-qa.py 39/39 PASS (matière adjudiquée ; contrôles numériques des 4 exemples vérifiés par calcul : log 256 = 2,40824 ; 2̄,92117 ÷ 2 = 1̄,46058 ; 9,40778 + 10,00000 = 19,40778 ; 19,40778 − 9,91823 = 9,48955 → 17°59′).
- MATRICE : la mise à jour R792 était restée locale — appliquée ce tour (scripts/r793-matrice.py) : taqtit-tanawi-2 29 lignes bloquee → source réelle (1-2 prete, 3-29 local, bornes فهرس p.219) ; hadith-tanawi-3 lignes 27-29 → prete avec bornes corrigées à l'extraction (28 : pp.190-195 ; 29 : pp.196-200) + en-têtes et résumés — zone IA-1 uniquement.
- REGISTRE : scripts-translate/savant-registry.json hand → 1195 (pdf-mut23h30-501 ajouté, 500 déjà porté) ; miroir racine savant-registry.json resynchronisé octet pour octet.
- AVANCEMENT : taqtit-tanawi-2 → 2/29 posé, 27 restantes (local, source en main).
- SUIVANT : R794 — leçon 3 كيفية التعامل مع اللوغاريتم (L'usage des logarithmes) pp.26-36 (11 pages, la plus longue du livre) ; fetch avant toute reprise (R109).
- trace """ + TRACE + "\n"

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()

ids = re.findall(r"## R(\d+) —", content)
last = max(int(x) for x in ids) if ids else 0
if last >= 793:
    print(f"REFUS : une entrée R{last} >= R793 existe déjà.")
    sys.exit(1)
if "pdf-mut23h30-501" in content:
    print("REFUS : pdf-mut23h30-501 déjà consigné au worklog.")
    sys.exit(1)

if not content.endswith("\n"):
    content += "\n"
content += "\n" + ENTRY
io.open(PATH, "w", encoding="utf-8").write(content)
print(f"worklog.md : entrée R793 ajoutée (dernière R{last} — garde levée), trace {TRACE}")
