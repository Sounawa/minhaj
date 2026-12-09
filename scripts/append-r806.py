#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R806 — append de l'entrée worklog.md avec garde anti-doublon."""
import io, re, sys

TRACE = "c4e92b7a5d3f8106e9a4c2b7f5d8e103"
ENTRY = """## R806 — 2026-12-09 — IA-1 — livraison IA-4 fikr-3 entière (5 fichiers, 38 KB) : livre complété 27/27 ; QA 217/217 sur 8 livres ; registre hand → 1418

- REÇU du propriétaire : 5 fichiers md IA-4 — fikr-islami-tanawi-3 (الفكر الإسلامي — التصوف الإسلامي على طريقة الإمام الجنيد) complet : slots 55-81 tous traités. Consigne : « voila ». JSON existait (27 slots vides pdf-mut23h2p-55 → 81, titres FR matrice) ; l'intro officielle du livre (champ intro du JSON : 3798 ar / 6020 fr) n'était PAS encore posée dans les leçons.
- MAPPING IA-4 COHÉRENT (décalage d'un rang assumé partout) : IA-4 intro→55, L01→56 … L08→63, L09-L12→64-67 (les quatre aᶜlām), L13-L17→68-72, L18-L23→73-78, L24→79, sources→80, فهرس→81 — vérifié contre les titres du JSON : concordance totale.
- POSES (scripts/r806-fikr-a/b/c/d/e.py) : 27/27 — L01 posée sur le TEXTE OFFICIEL du livre (extrait du champ intro) ; L02-L27 depuis IA-4, compositions ancrées sur les textes de la tradition (الرسالة القشيرية، قواعد الزروق، رسائل الدرقاوي، مقدمة ابن خلدون), balises [A REMPLACER] → balise arabe honnête + notes leçon + NOTE-CONTENU.
- CORRECTIONS FACTUELLES IA-1 : L14 (aḥwāl/maqāmāt) — html ar IA-4 corrompu (doublons khawf/rajāʾ, « فرائض العام ») réécrit sur les listes canoniques de Qushayrī (maqāmāt : tawba, waraʿ, zuhd, faqr, ṣabr, shukr, tawakkul, riḍā ; aḥwāl : qabḍ, basṭ, khawf, rajāʾ, shawq, uns, iṭmiʾnān, mushāhada, yaqīn) ; L12 (Darqāwī) — html ar IA-4 charabia (« الخليجة على الدمام ») réécrit sur les faits fermes (1160-1239 H./1746-1823, Rasā'il, élève de ʿAlī al-Jamal) ; L24 (kutub) — deux titres invérifiables de l'IA-4 (« شرح ابن خلدون للسالم », « التنصية والتوسية لابن عطاء الله ») retirés et consignés en note, titres fermes conservés (Qushayrī m. 465 H., Iḥyāʾ, Ḥikam, ʿAwārif, Qawāʿid, Dalāʾil, Rasā'il, Murshid al-muʿīn).
- QA (r800-qa.py, BOOKS étendu au 8e livre) : fikr1 28/28, tajwid-3es 26/26, fikr2 28/28, qiraat2 28/28, qiraat3 23/23, ulum-hadith-3 27/27, taqtit-3 30/30, fikr3 27/27 — 217/217 OK, exit 0 (1 FAIL initial L24 : « arabe hors spans » — note leçon citant deux titres en arabe translittérée dans le htmlFr, corrigé).
- REGISTRE : hand → 1418 (+27). MATRICE (scripts/r806-matrice.py) : 27 lignes → prete, section mise à jour.
- RÉSERVES consignées : fascicule habous toujours 404 (grille d'activités, bibliographie officielle, sommaire exact, précisions régionales Darqāwiyya) ; les libellés exacts du manuel restent à recopier partout où la composition IA-4 s'applique ; recroisements précédents toujours ouverts (bays qiraat2/3, matn Nukhba, manzūma al-ʿAlamī) ; annexes tajwid-3es (473-474) toujours en attente IA-4 ; décompte du ḥirz (444/1173) non tranché.
- AVANCEMENT : fikr-islami-tanawi-3 27/27 · taqtit-tanawi-3 30/30 · ulum-hadith-tanawi-3 27/27 (créé R804) · qiraat-tanawi-3 23/23 · fikr-islami-tanawi-2 28/28 (fusion R803) · qiraat-tanawi-2 28/28 · fikr-islami-tanawi-1 28/28 · usul-fiqh-tanawi-2 30/30 audité · tajwid-3es 26/28 (annexes IA-4 en attente).
- SUIVANT : annexes tajwid-3es (473-474) pour clore à 28/28 ; recroisements (bays qiraat2/3, matn Nukhba, manzūma al-ʿAlamī) ; fetch avant reprise.
- trace """ + TRACE + "\n"

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
ids = re.findall(r"## R(\d+) —", content)
last = max(int(x) for x in ids) if ids else 0
if last >= 806:
    print(f"REFUS : une entrée R{last} >= R806 existe déjà."); sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print(f"worklog.md : entrée R806 ajoutée (dernière R805), trace {TRACE}")
