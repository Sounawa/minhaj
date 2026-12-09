#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R802 — append de l'entrée worklog.md avec garde anti-doublon."""
import hashlib, io, re, sys

TRACE = hashlib.md5(b"r802-main").hexdigest()
ENTRY = """## R802 — 2026-12-09 — IA-1 — livraison IA-4 ficr2+qiraat2 : les 2 livres complets 28/28 chacun (56 poses) ; QA 110/110 ; registre hand → 1311

- REÇU du propriétaire : 10 fichiers md IA-4 (2 doublons md5 identiques, ignorés) — fikr-islami-tanawi-2 : parties 2 (L07-L12), 4 (L19-L24), 5 (L25+clôture) ; qiraat-tanawi-2 : parties 1 (L01-L06), 2 (L07-L12), 3 (L13-L18), 4 (L19-L25), 5 (L26+clôture). Consigne : « si manque des trucs fais le toi simplement » → rédaction IA-1 autorisée pour les leçons non fournies.
- MAPPING fikr2 CORRIGÉ : le mapping IA-4 était décalé de 1 (son « L07-L12 » = docIds 149-154 et non 148-153 ; son « L19-L24 » = 161-166 et non 160-165 ; sa « L25 » = 167 correct) — réattribution PAR TITRE partout (le titre du contenu IA-4 contre le titleAr/titleFr du JSON) ; sans cette correction, 13 leçons auraient été posées sur de mauvais slots.
- POSES qiraat-tanawi-2 (28/28 — scripts/r802-qiraat-a/b/c/d.py) : 24 leçons IA-4 (bays ash-Shāṭibiyya 183-342 consignés verbatim déclarés fermes par IA-4, 2 sections + retenir chacun) + 2 séances d'activités (IA-4 + 4 familles d'exercices composées, réserves « énoncés officiels à recopier ») + 2 annexes repères (bibliographie à recopier ; index réel généré depuis la table du livre).
- POSES fikr-islami-tanawi-2 (28/28 — scripts/r802-fikr-a/b/c/d/e.py) : 13 leçons IA-4 réattribuées (figures et thèmes : al-Kindī → Ibn Ḫaldūn, actes de Dieu → saʿāda, āthar) ; 15 rédigées IA-1 « simplement » (142-148 : introduction, répartition, notion/caractéristiques, fondements, naissance, écoles, originalité ; 155-160 : Ibn Ḫaldūn, activités, théorie de la connaissance ×2, attributs ×2) ; 2 annexes (168 bibliographie repère avec sources déclarées IA-4 ; 169 index généré).
- ARABE : bays qiraat2 posés tels que fournis (IA-4 déclare le texte ferme — recroisement restant) ; arabe fikr2 = compositions de travail réécrites proprement (les lignes IA-4 contenaient des non-mots : أغسطسطالس, نسقا من عشرة معاقل عشرة أذكية مفارقة...) sous marker.
- FIX QA : cornu coranique ﴿ ﴾ du titleFr JSON (docId 283 qiraat2) comptée arabe résiduel — retirée du h1 htmlFr (titleAr la garde) ; r800-qa.py étendu aux 4 livres (liste BOOKS + marker).
- QA (r800-qa.py) : fikr1 28/28, tajwid-3es 26/26, fikr2 28/28, qiraat2 28/28 — 110/110 OK, exit 0.
- REGISTRE : hand → 1311 (+56). MATRICE (scripts/r802-matrice.py) : 56 lignes bloquee → prete avec notes R802, notes de section mises à jour (0 restante actionnable) ; garde ajoutée sur les lignes de synthèse (5 colonnes) qui cassait le split.
- RÉSERVES consignées : fascicule habous toujours 404 (énoncés d'activités, bibliographies exactes) ; bays qiraat2 à recroiser ; question sourates jabbārīn (R801) toujours ouverte.
- AVANCEMENT : fikr-islami-tanawi-2 28/28 · qiraat-tanawi-2 28/28 · fikr-islami-tanawi-1 28/28 · tajwid-3es 26/28 (annexes 473-474 IA-4) · usul-fiqh-tanawi-2 30/30 audité.
- SUIVANT : annexes tajwid-3es (473-474) pour clore à 28/28 ; recroisement des bays qiraat2 ; fetch avant reprise.
- trace """ + TRACE + "\n"

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
ids = re.findall(r"## R(\d+) —", content)
last = max(int(x) for x in ids) if ids else 0
if last >= 802:
    print(f"REFUS : une entrée R{last} >= R802 existe déjà."); sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print(f"worklog.md : entrée R802 ajoutée (dernière R801), trace {TRACE}")
