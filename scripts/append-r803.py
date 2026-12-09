#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R803 — append de l'entrée worklog.md avec garde anti-doublon."""
import hashlib, io, re, sys

TRACE = hashlib.md5(b"r803-main").hexdigest()
ENTRY = """## R803 — 2026-12-09 — IA-1 — livraison IA-4 ficr2 p1+p3 + qiraat3 : qiraat-tanawi-3 complet 23/23 ; fusion fikr2 (11 leçons) ; QA 133/133 ; registre hand → 1334

- REÇU du propriétaire : 7 fichiers md IA-4 — fikr-islami-tanawi-2 parties 1 (L01-L06) et 3 (L13-L18) ; qiraat-tanawi-3 parties 1-5 (L01-L21). Consigne : « continue ».
- MAPPING fikr2 p3 ENCORE décalé de 1 (ses L13-L18 = docIds 155-160, pas 154-159) — réattribué par titre. Mapping qiraat3 cohérent (367 → 387).
- POSES qiraat-tanawi-3 (23/23 — scripts/r803-qiraat-a/b/c.py) : 21 leçons IA-4 (dernier tiers de la Shāṭibiyya, bays 343-444 consignés verbatim déclarés fermes : rāʾāt, lāmāt, waqf ʿalā awākhir al-kalim, waqf ʿalā marsūm al-khaṭṭ, yaʾāt al-iḍāfa (212), zawāʾid (62), clôture des uṣūl bays 442-444) + notices al-Shāṭibī (m. 590)/Ibn al-Qāṣḥ (m. 801) + 2 séances d'activités composées + 2 annexes (388 bibliographie repère ; 389 index réel avec bays et comptes canoniques).
- FUSION fikr2 (scripts/r803-fikr-a/b.py, remplacement contrôlé — garde anti-écrasement de pose_lessons contournée volontairement avec assert slot R802) : 142 (intro — maison de sagesse à trois apports), 144 (caractéristiques IA-4 : universalité, liaison au révélé, burhān, articulation des sagesses — remplace mes 4), 145 (tripartition des sources IA-4 remplace mes 4), 146 (chronologie en 5 temps, courbes andalouses Ibn Bājja/Ibn Ṭufayl/Ibn Rušd), 147 (tripartition philosophique mashshāʾiyya/ishrāq/ʿirfāniyya remplace mes 5 courants — mes muʿtazila/ašʿarisme écartés : leçon des écoles de la philosophie), 155 (Ibn Ḫaldūn enrichi : Muqaddima méthode des récits, philosophie de l'histoire), 156 (activités : fusion sa description + mes exercices), 157 (épistémologie : questions-mères + intelligences séparées), 158 (3 sources naql/ʿaql/ilhām-kashf + frontière huwiyya — remplace ma quadripartition), 159 (7 attributs + tanzīh + les deux bords), 160 (wājib/mumkin + école tardive de l'unité de l'être signalée avec sa réserve + convergence des voies). 143 GARDE sa pose R802 (IA-4 n'y apporte rien). Divergences R802/IA-4 résolues EN FAVEUR D'IA-4 (source primaire ancrée sources) ; documentées ici.
- FIXES français IA-4 : coquilles nettoyées (Ibn al-Qāṣiḥ → Ibn al-Qāṣḥ, la fourmis → des fourmis, jīo, cure nommée...), le décompte des bays du ḥirz (444 vs 1173) laissé en réserve explicite (leçon 21 qiraat3).
- QA (r800-qa.py) : fikr1 28/28, tajwid-3es 26/26, fikr2 28/28, qiraat2 28/28, qiraat3 23/23 — 133/133 OK, exit 0 (BOOKS étendu au 5e livre).
- REGISTRE : hand → 1334 (+23). MATRICE (scripts/r803-matrice.py) : 23 lignes qiraat3 → prete ; note de section fikr2 mise à jour (fusion R803).
- RÉSERVES consignées : fascicule habous toujours 404 (énoncés, bibliographies, détails des notices) ; bays qiraat2 ET qiraat3 à recroiser ; décompte des bays du ḥirz non tranché (444/1173) ; question sourates jabbārīn (R801) toujours ouverte.
- AVANCEMENT : qiraat-tanawi-3 23/23 · fikr-islami-tanawi-2 28/28 (fusion) · qiraat-tanawi-2 28/28 · fikr-islami-tanawi-1 28/28 · usul-fiqh-tanawi-2 30/30 audité · tajwid-3es 26/28 (annexes 473-474 IA-4).
- SUIVANT : annexes tajwid-3es (473-474) pour clore à 28/28 ; recroisement des bays qiraat2/qiraat3 ; fetch avant reprise.
- trace """ + TRACE + "\n"

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
ids = re.findall(r"## R(\d+) —", content)
last = max(int(x) for x in ids) if ids else 0
if last >= 803:
    print(f"REFUS : une entrée R{last} >= R803 existe déjà."); sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print(f"worklog.md : entrée R803 ajoutée (dernière R802), trace {TRACE}")
