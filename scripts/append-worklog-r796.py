#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R796 — append de l'entrée worklog.md avec garde anti-doublon."""
import hashlib, io, re, sys

TRACE = hashlib.md5(b"r796-main").hexdigest()
ENTRY = """## R796 — 2026-12-08 — IA-1 — taqtit-tanawi-2 pdf-mut23h30-504 (leçon 5 الجيب المبسوط والمنكوس من القوس وعكسه — Le sinus direct (mabsūṭ) et inversé (mankūs) d'un arc, et sa réciproque, pp.46-54) : pose neuve ; suite du pointeur R795

- REPRISE R109 : origin/main = 0cc7428 (CI du R795), aucun conflit ; leçon 5 htmlFr vide, claim 504 libre ; claim local posé (trace r796-main).
- MATIÈRE : 9 pages rendues plein-cadre 200 dpi (pp.46-54, scripts/r796-prep-504.py) ; scan sans couche texte (sonde pdftotext 0 car) — lecture VLM intégrale ; 10 zooms 600 dpi préparés (r796-zooms-504.py), 20 lectures d'images (budget respecté au just ; le recadrage des boîtes Sin/Cos p52 a raté sa cible — étiquettes consignées d'après la lecture 200 dpi avec réserve).
- MATN À 10 VERS (zooms 600 dpi, consignés lettre à lettre) : V1-V10 ; mots fragiles/opaques consignés tels qu'imprimés : أَصْفَارِ تَلِي, الأَبْتَانِي / بُتَانِي / بْتَانِي (variance p46 vs citation p48), بِسْتٍ (la prose cite سِتَا), وَإِزْفِهِ, ذِي, فِزْنِ (prose فَزْنِ), جَبِبِ (prose جَيْب), تَظْيِرْهُ, وَالْقُسْمِ (prose وَأَقْسِمْ), مَا صَرَّ (prose هُمَا مَرَّ), الاَنْسَوْسِ, بِضْدِ, إِزْفِقِ, وَإِنْ لَمْ تَكْفَلَا, بَالْخَلَا, سِعَةِ, كَمْلِ ; V9-V10 consignés en lignes continues, hémistiches gauches identiques (مُرَبَّعِ الصَّادِ بِضْدِ وَإِزْفِقِ ×2) ; vers 6-7 arbitrés par la prose : مربع الصاد = 3600 (60²) confirme الصَّاد du vers (non صَدْر).
- ARBITRAGES (consignés) : ① objectifs p46 : بِنْتُوعِهِ consigné tel qu'imprimé ×2 (sens probable بأنواعه), أَتَدَرَّب (non أَحْدَث), encadré تَهْهِيد (forme imprimée du tamhīd) ; ② charḥ p47 : بَأْسِ قَوْسِ, مربع الصاد (الصاد×الصاد = 60×60 = 3600), الخِلَال/عَلَامَة consignés tels qu'imprimés ; ③ tableau des définitions p47 : lecture fine fragile — FR hedgé + réserve ; figure p48 : étiquettes قَوْس الدِّرْتَفَاع / قِطْر مَار بِهَدْإِ القَوْس consignées telles qu'imprimées ; ④ règle p50 : « بأن تردْه لاثنِ كسر فيه » consigné tel quel ; « مربع الأمية (216000) » consigné tel qu'imprimé — le sens exige le cube (60³ = 216000), confirmé par la prose du p51 et le schéma p53 ; ⑤ prose p49 : « وعبر الناظم بست بدل ستين » (le zéro ne nuit pas) — mécanisme ×6 établi ; ⑥ citation p54 : محمد بن محمد مكاوار (forme consignée telle quelle ; auteur de حل العقدة), source « الزبدة من حل العقدة, ص: 11 », أَيِّنْ/عَمَنْ consignés tels qu'imprimés ; ⑦ diagrammes p52-53 : étiquettes Sin/Cos ج + souscription « 2 » ambiguë au scan — réserve.
- POSE : scripts/r796-pose.py — leçon 5 : htmlFr neuf 26 489 car (badge 5/29, meta 3 rubriques, objectifs 3, tahhīd, matn 10 vers translittérés en table matn-table + réserves détaillées + V9-V10 en continu, charḥ 3 gloses + istikhlāṣ 1 item, taḥlīl : table définitions qaws/jayb/types + figure consignée par étiquettes, أولا règle jayb encadrée (p48-p49, verses V1-V5 cités) + exemple 20° (9,53405 → 3420 → 20°31′12″ → munkūs 70°), ثانيا règle qaws encadrée (p50-p51, V6-V8 + citations p51) + exemple 20°31′12″ (bisṭ 73872 → 216000 → 3420 → 3,53403 → +6 → 9,53403 → 20°), 2 tracés de synthèse, taqwīm 3 items, istithmār citation Makāwī + 3 items, iʿdād 3 items ẓill) ; titleFr préexistant conservé.
- QA : qa-lesson.py PASS (26 490 car après auto-fix : 0 arabe hors spans, 46 paires de guillemets, balises appariées) ; scripts/r796-qa.py 27/27 PASS (sondes corrigées : probes sans balises dans plain, V9-V10 consignés en continu) ; cohérence arithmétique des 2 exemples recalculée (scripts/r796-checks.py, 24/24 OK : 0,3420×60 = 20°31′12″ ; (20×60+31)×60+12 = 73872 ; 73872/216000 = 0,342 ; log10(3420) = 3,53403 ; +6 → 9,53403 → 20°).
- MATRICE : ligne 5 → prete (24 restantes) ; résumés recalés.
- REGISTRE : hand → 1198 (pdf-mut23h30-504 ajouté) ; miroir racine resynchronisé.
- AVANCEMENT : taqtit-tanawi-2 → 5/29 posé, 24 restantes.
- SUIVANT : R797 — leçon 6 الظل المبسوط والمنكوس (l'ombre directe et inversée) pp.55-63 ; fetch avant toute reprise (R109).
- trace """ + TRACE + "\n"

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
ids = re.findall(r"## R(\\d+) —", content) if False else re.findall(r"## R(\d+) —", content)
last = max(int(x) for x in ids) if ids else 0
if last >= 796:
    print(f"REFUS : une entrée R{last} >= R796 existe déjà."); sys.exit(1)
if "pdf-mut23h30-504" in content:
    print("REFUS : pdf-mut23h30-504 déjà consigné au worklog."); sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print(f"worklog.md : entrée R796 ajoutée (dernière R795), trace {TRACE}")
