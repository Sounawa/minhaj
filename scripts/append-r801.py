#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R801 — append de l'entrée worklog.md avec garde anti-doublon."""
import hashlib, io, re, sys

TRACE = hashlib.md5(b"r801-main").hexdigest()
ENTRY = """## R801 — 2026-12-09 — IA-1 — complétion IA-4 : tajwid-3es 26/28 (447-450 + 455-458 posés) ; QA 54/54 ; registre hand → 1255

- REÇU du propriétaire : 2 fichiers md IA-4 — traduction-integrale-tajwid3es-partie1-l01-l05.md (leçons 01-04 rédigées + L05 repère « À RÉDIGER », déjà posée au R800 → sans objet) et traduction-integrale-tajwid3es-partie3-l09-l12.md (leçons 09-12). La partie 1 est de bien meilleure facture que les parties R800 : matn numéroté relu (shāmela adh-dhahabiyya 25300, 262 bays), sharḥ cité en arabe avec pages, docIds/pdfUrls lus dans le JSON du repo.
- POSES tajwid-3es +8 → 26/28 (scripts/r801-tajwid-c.py : 447-450 ; r801-tajwid-d.py : 455-458) ; titres h1 repris du JSON (titleAr/titleFr), marker « نص مؤقت… A REMPLACER » sur les 8 html.
- PARTIE 1 (447-450) : matn (bays 146-160) et sharḥ (pp. 89-102) consignés en blockquotes numérotés avec notes de croisement (variante shāmela du bay 156 « ثُمَّ هَا طَهَ وَحَا », libellé 159-160 confirmé par shāmela p. 17, bay 149 أُرِيكَهُمْ vs أَرَأَيْكُمْ) ; htmlFr IA-4 repris avec corrections (« particule d"arrêt », « la abondance », « nonobstant leur juge »), réserves IA-4 R1/R2/R3/W1/W2 conservées comme réserves de consignation ; la duplication des « trois sortes de lecture » (déjà L01) écartée de L02 ; 537→~2,5-3,5k car par leçon.
- PARTIE 3 (455-458) : réécriture propre des htmlFr IA-4 instables (« l'empire », « obturateur arch », « pores », « window », « denoucement », « al-qafīla », « lesharḥ », « ألَسِنَة المتشعبة ») sur la base des bays cités — bays plausibles en blockquote balisés [قراءة OCR غير مؤكدة], bays garbage OCR (إِذْ عَلَبَّ…, بَلْ صَافِرَتْ…) consignés « non restitués » au lieu d'être posés comme texte ; aucune doctrine ajoutée hors le md (fidélité aux bays du poème, recroisement pp. 106-112 du commentaire restant).
- FIX arabe hors spans : 6 segments arabes résiduels dans les réserves htmlFr (450 ذوات الواو/waqarʾ…, 456 bays garbage, 457 بشر/بشرر, 458 fin de bay) translittérés ou renvoyés au bloc arabe — qa-lesson re-passé.
- QA (r800-qa.py) : fikr-islami-tanawi-1 28/28 OK, tajwid-3es 26/26 OK (54/54) ; sondes 0 arabe hors spans, h1, retenir, guillemets, marker — exit 0.
- REGISTRE : hand → 1255 (+8). MATRICE (scripts/r801-matrice.py) : 8 lignes bloquee (notées « non fournies » au R800) → prete avec note R801 ; note de fusion IA-3 mise à jour (2 bloquee restantes : 473-474 annexes non fournies) ; tajwid-3es = 26/28.
- RÉSERVES consignées : archive.org toujours injoignable depuis le sandbox (000) — recroisement des bays OCR (partie 3 surtout, plus la variante W2 et le volet dhawāt al-wāw de la partie 1) reporté ; sourate(s) d'occurrence de jabbārīn non vérifiées localement (cache coran sans texte intégral) — consignées « à recroiser sur muṣḥaf ».
- AVANCEMENT : tajwid-3es 26/28 (restent 473/474 : annexes non fournies par IA-4) ; fikr-islami-tanawi-1 28/28 ; usul-fiqh-tanawi-2 30/30 audité R800.
- SUIVANT : demander à IA-4 le contenu des annexes 473-474 (ou clore le livre tel quel avec ces 2 slots documentés) ; re-sonder archive.org pour le recroisement OCR ; fetch avant reprise.
- trace """ + TRACE + "\n"

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
ids = re.findall(r"## R(\d+) —", content)
last = max(int(x) for x in ids) if ids else 0
if last >= 801:
    print(f"REFUS : une entrée R{last} >= R801 existe déjà."); sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print(f"worklog.md : entrée R801 ajoutée (dernière R800), trace {TRACE}")
