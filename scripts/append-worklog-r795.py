#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R795 — append de l'entrée worklog.md avec garde anti-doublon."""
import hashlib, io, re, sys

TRACE = hashlib.md5(b"r795-main").hexdigest()
ENTRY = """## R795 — 2026-12-08 — IA-1 — taqtit-tanawi-2 pdf-mut23h30-503 (leçon 4 العدد البياني وقاعدة التصرف فيه — Le nombre baīnī et la règle de son usage, pp.37-45) : pose neuve ; résumé de session périmé (R692, hadith-3es 414) désavoué

- REPRISE R109 : le résumé de session annonçait « R692 — leçon 25 pdf-mut23h2x-414 » : désavoué après vérification — hadith-3es est 29/29 (414 posé 42 867 car, registre hand, rendu CI vérifié badge « Par IA-1 », worklog R692 déjà consigné) ; la vraie suite = le pointeur SUIVANT de R794 (leçon 4 taqtit-tanawi-2) ; fetch + rm .git/tmp_pack_* avant tout (origin/main = 888730f, un seul commit CI, aucun conflit) ; IA-2 restée dans sa zone.
- MATIÈRE : 9 pages rendues plein-cadre 200 dpi (pp.37-45, scripts/r795-prep-503.py, claim local posé) ; scan sans couche texte (sonde pdftotext 0 car) — lecture VLM intégrale ; 15 zooms 600 dpi préparés (r795-zooms-503.py), 17 lectures d'images au total (budget 20 respecté).
- ARBITRAGES (consignés) : ① matn à 4 vers : le vers 1 reprend le bayt de la leçon 3 avec variantes graphiques p37 (يَذْغُونَهُ / الجِزْءِ) — chaque page consignée telle qu'imprimée ; vers 2 : رَثْيَةِ / فَاهْمِدْ fragiles au scan, consignés lettre à lettre, sens rétabli par la prose (« écart de rang par rapport aux unités ») ; vers 3 confirmé par les citations de la prose (الرَّفْع/الحَطّ) ; vers 4 : وَازْسُمُ / إِنْ لَمْسَابِ حَوْى تَفِي fragiles, consignés tels quels ; ② glose دَلْ/ارسم تَمَامَه consignées telles qu'imprimées ; ③ paragraphe des fractions : القائل/الكثير et يَقْظ النظر consignés tels qu'imprimés ; ④ règle du racine : وقلبه عشرة consigné tel quel, mécanisme établi par l'exemple (dizaine reportée sur la mantisse : 8 → 18) ; ⑤ tableau de synthèse p44 : barres des parenthèses fragiles — chaque ligne transposée après vérification arithmétique, la règle du texte servant d'arbitre (signe selon le surplus ; somme négative si le retranché-de est négatif) ; ⑥ toutes les valeurs tenues de l'imprimé et recalculées : 2195×0,031 = 68,045 (1,83279), 0,0031×295 = 0,9145 (1̄,96118), 676/3380 = 0,2 (1̄,30103), 0,1329/0,0000048 = 27687 (4,44228), 0,6/30 = 0,02 (2̄,30103), 0,06/30 = 0,002 (3̄,30103), sin 45°30′ → 1̄,85324 ÷ 2 → 1̄,92662 → 0,8445.
- POSE : scripts/r795-pose.py — leçon 4 : htmlFr neuf 22 576 car (badge 4/29, meta 3 rubriques, objectifs 3, tamhīd, matn 4 vers translittérés en table matn-table + consignés en arabe avec réserves, charḥ 2 gloses + istikhlāṣ 2 items, taḥlīl : définition + 3 noms table, مراعة + mécanisme des fractions + 2 tableaux de signes (entiers 1-1000 ; fractions 1̄-4̄) + rayon 10^10 + conversion +10, ثانيا règles multiplication/division/racine encadrées + 7 exemples travaillés + division posée 2̄,85324÷2, grand tableau de synthèse الجمع/الاتحاد/تخالف/التنصيف avec note de source إدريس العلمي ص:17 بتصرف, taqwīm 3 items + tableau 4 lignes, istithmār 3 opérations à compléter, iʿdād 3 items mabsūṭ/mankūs) ; titleFr préexistant conservé.
- QA : qa-lesson.py PASS (22 577 car après auto-fix : 0 arabe hors spans, 37 paires de guillemets, balises appariées, 0 apostrophe droite) ; scripts/r795-qa.py 31/31 PASS (sondes apostrophes typographiques corrigées ; cohérence arithmétique des 7 exemples recalculée).
- MATRICE : ligne 4 → prete (25 restantes) ; résumés recalés.
- REGISTRE : hand → 1197 (pdf-mut23h30-503 ajouté) ; miroir racine resynchronisé.
- AVANCEMENT : taqtit-tanawi-2 → 4/29 posé, 25 restantes.
- SUIVANT : R796 — leçon 5 الجيب المبسوط والمنكوس (Le sinus direct et inversé d'un arc, et sa réciproque) pp.46-54 ; fetch avant toute reprise (R109).
- trace """ + TRACE + "\n"

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
ids = re.findall(r"## R(\d+) —", content)
last = max(int(x) for x in ids) if ids else 0
if last >= 795:
    print(f"REFUS : une entrée R{last} >= R795 existe déjà."); sys.exit(1)
if "pdf-mut23h30-503" in content:
    print("REFUS : pdf-mut23h30-503 déjà consigné au worklog."); sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print(f"worklog.md : entrée R795 ajoutée (dernière R794), trace {TRACE}")
