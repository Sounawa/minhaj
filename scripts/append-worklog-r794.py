#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R794 — append de l'entrée worklog.md avec garde anti-doublon."""
import hashlib, io, re, sys

TRACE = hashlib.md5(b"r794-main").hexdigest()
ENTRY = """## R794 — 2026-12-08 — IA-1 — taqtit-tanawi-2 pdf-mut23h30-502 (leçon 3 كيفية التعامل مع اللوغاريتم — L'usage des logarithmes, pp.26-36) : pose neuve de la plus longue leçon du livre

- REPRISE R109 : fetch + rm .git/tmp_pack_* avant tout ; origin/main n'avait bougé que d'un commit CI (445ed8a) — aucun conflit ; IA-2 restée dans sa zone (rasm-5ep n.4 livrée, worklog-ia2).
- MATIÈRE : 11 pages rendues plein-cadre 200 dpi (pp.26-36, scripts/r794-prep-502.py, claim local posé) ; scan sans couche texte — lecture VLM intégrale ; 9 zooms 600 dpi (r794-zooms-502.py) ; budget d'images respecté (20 lectures, limite atteinte).
- ARBITRAGES (consignés) : ① bayt du matn : وَرَاعَ مَا يُذْعَوْنَهُ البَيَانِي *** فِي الجُزْءِ الأوَّلِ كَذَا فِي الثَّانِي (lettre à lettre) ; ② glose راعِ : « اعتبر ولا حفظ » telle qu'imprimée ; ③ particularités imprimées conservées sans restauration : لا تنقدي الثلاثة, جيتنّا/جينتّا (graphies ambiguës au scan 150 dpi), يازرها (pour يجاورها attendu), نجمه, نقف الدرجة بأعلى ; ④ le verbe du report d'unité نجبر (2 instances pp.29-30) consigné tel quel ; ⑤ examples tenus chiffre à chiffre de l'imprimé : log 310 = 2,49136, log 314 = 2,49693, log 3104 = 3,49192, log 3105 = 3,49206, inverse 2,18184 → 152, 1̄,19485 → 1566 (0,1566), arcs sin 15°35′ = 1̄,42917, tan 74°24′ = 0,55408, 1̄,59318 → 1̄,59307 → 23°04′, 0,36865 → 66°50′ ; ⑥ les valeurs de la table quinaire de l'imprimé font foi (décrochages mineurs vs calcul moderne consignés sans correction).
- POSE : scripts/r794-pose.py — leçon 3 : htmlFr neuf 24 118 car (badge 3/29, meta 3 rubriques, objectifs 3, tamhīd, bayt + 2 gloses + istikhlāṣ, taḥlīl en trois h3 : table quinaire (3 parties, grades abrogés), partie numérique (structure pp.1-149, page 21, chiffre excédentaire, étoile 1413, tables marginales ; règles a/c/e + 6 exemples), partie des arcs (90°, DEGRE, pp.140-184, squelette de page 0-44/45-89, légende Sin/Tang/Ctg/Cos ; règles a/c + 4 exemples) ; taqwīm (3 exercices + table des arcs 15°30′/29°49′/60°10′ avec cohérence interne notée), istithmār (tableau à compléter 206/3,40535/27467), iʿdād (3 items sur le baīnī) ; titleFr préexistant « L'usage des logarithmes » conservé.
- QA : qa-lesson.py PASS (24 119 car : 0 arabe hors spans, 39 paires de guillemets après rééquilibrage du bloc taḥlīl, balises appariées, 0 apostrophe droite) ; scripts/r794-qa.py 36/36 PASS.
- MATRICE : ligne 3 → prete (26 restantes) ; résumés recalés.
- REGISTRE : hand → 1196 (pdf-mut23h30-502 ajouté) ; miroir racine resynchronisé.
- AVANCEMENT : taqtit-tanawi-2 → 3/29 posé, 26 restantes.
- SUIVANT : R795 — leçon 4 العدد البياني وقاعدة التصرف فيه (Le nombre baīnī et la règle de son usage) pp.37-45 ; fetch avant toute reprise (R109).
- trace """ + TRACE + "\n"

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
ids = re.findall(r"## R(\d+) —", content)
last = max(int(x) for x in ids) if ids else 0
if last >= 794:
    print(f"REFUS : une entrée R{last} >= R794 existe déjà."); sys.exit(1)
if "pdf-mut23h30-502" in content:
    print("REFUS : pdf-mut23h30-502 déjà consigné au worklog."); sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print(f"worklog.md : entrée R794 ajoutée (dernière R{last}), trace {TRACE}")
