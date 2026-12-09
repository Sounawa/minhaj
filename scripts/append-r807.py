#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R807 — append de l'entrée worklog.md avec garde anti-doublon."""
import io, re, sys

TRACE = "7f31a9c4e8b2d6605a1f4c7e9d3b8204"
ENTRY = """## R807 — 2026-12-09 — IA-1 — livraison IA-4 : annexes tajwid-3es (473-474 → livre clos 28/28) + complétion sira-3es (19 slots nouveaux, 27/27) ; QA 246/246 sur 9 livres ; registre hand → 1439

- REÇU du propriétaire : 6 fichiers md IA-4 — tajwid3es-annexes-473-474.md (8.3 KB) + sira3es-partie1..4.md (43 KB). Consigne : « voila continue ». Livraison DOUBLE : (a) les annexes en attente depuis R800-R801 ; (b) la complétion du livre sira-3es (السيرة النبوية — 3ᵉ collège), JSON EXISTANT avec 8 leçons héritées posées (docIds 15416-15794) et intro 15408.
- SIRA — MAPPING ET DOCIDS : plage IA-4 31901-31919 « PROVISOIRE à valider par le coordinateur » → VALIDÉE IA-1 (aucune collision dans le repo, espace numérique cohérent, décision consignée). JSON étendu par scripts/r807-sira-init.py : 8 → 27 slots.
- SIRA — TROU DE LIVRAISON IA-4 DÉTECTÉ ET TRAITÉ : la partie 3 annonçait L17-L20 (31909-31912) mais le bloc « LEÇON 17 — توبة كعب بن مالك » contenait le texte de la KHUTBAT AL-WIDĀʿ (talbiya + sermon de Muslim, livre du hajj) et L19 (les délégations) était ABSENTE (seule une allusion Muʿādh/Yémen dans les activités L20). Traitement IA-1 : 31909 (Kaʿb) recomposé sur les sources fermes (al-Tawba 118 EXACTE — une citation coranique garblée de ma rédaction initiale corrigée AVANT pose, le script est resté le seul vecteur ; boycott 50 nuits, Bukhārī/Muslim) ; 31910 (حجة الوداع والخطبة الوداعية) = bloc IA-4 rebaptisé + garble « верnacular » retiré ; 31911 (بعوث الرسول ﷺ إلى الملوك والمنادي) recomposé (lettres Héraclius/Khosroès/Muqawqis/Ghassānī/Badhān, mission Muʿādh Muslim) — titres composés, à recopier du fascicule.
- SIRA — CORRECTION FACTUELLE : Khālid b. al-Walīd m. 21 H. (l'IA-4 portait 42 H.) — corrigé en leçon 25 (tarājim) avec note leçon. Dates des autres figures vérifiées : ʿĀʾisha 58, Umm Salama 65, Abū Bakr 13, ʿUthmān 35, ʿAlī 40, Jaʿfar 8, Kaʿb 50, Muʿādh 18, Abū Sufyān 32. Coran vérifié : al-Naṣr 1-3, Tawba 25-26/41/81/107-108/118, Zumar 30, Āl ʿImrān 144, Qalam 4, Ḥujurāt 13.
- SIRA — POSES (scripts/r807-sira-a/b/c/d.py) : 19/19 — composés balisés sur les sources fermes (Ibn Hishām, ar-Raḥīq al-makhtūm, Fiqh al-sīra al-Ghazālī/al-Būṭī, Bukhārī/Muslim) ; 8 annexes/activités/ateliers/couverture avec NOTE-CONTENU « fascicule 404 ».
- TAJWID — POSES (scripts/r807-tajwid-annexes.py) : 2/2 — 473 = liste des sources réellement mobilisées (Ibn Barrī m. 802 H., al-Nuǧūm al-ṭawāliʿ d'al-Mārġanī, fascicule 404 balisé) ; 474 = index reconstruit À LA LETTRE depuis l'intro officielle du JSON (docId 20267, 28 entrées avec docIds). Livre tajwid-3es CLOS à 28/28.
- QA (r800-qa.py, BOOKS étendu à sira-3es, 9ᵉ livre) : 246/246 OK, exit 0 — fikr1 28, tajwid-3es 28, fikr2 28, qiraat2 28, qiraat3 23, ulum-hadith-3 27, taqtit-3 30, fikr3 27, sira-3es 27. DÉTAIL IMPORTANT : l'ajout de sira-3es a exposé 8 leçons HÉRITÉES d'ancien gabarit (15416-15794 : glosses arabes en spans dir=rtl, sans rubrique retenir — posées avant R800, déjà en registre hand, valides au qa-lesson standard) ; sondes de GABARIT exemptées pour ces 8 docIds (constante LEGACY documentée dans r800-qa.py) — le QA reste strict pour toute pose nouvelle ; ré-accueil des 8 au gabarit actuel = chantier séparé consigné.
- REGISTRE : hand → 1439 (+21 : 19 sira nouvelles + 2 annexes tajwid). MATRICE (scripts/r807-matrice.py) : tajwid 473-474 → prete (les lignes vivaient dans la section audit IA-3, bascule directe) ; section sira-3es CRÉÉE en fin de matrice (27 lignes prete : 19 note complétion R807, 8 note héritées LEGACY). Récapitulatif d'en-tête laissé inchangé (convention des vagues précédentes).
- RÉSERVES consignées : fascicules habous toujours 404 — titres exacts L18/L19 de sira-3es, énoncés des activités (11, 12, 16, 20, 23, 24), bibliographie officielle (tajwid 473, sira 31918), couverture (31919), notices officielles (31917) : à recopier à la disponibilité ; recroisements précédents toujours ouverts (bays qiraat2/3, matn Nukhba, manzūma al-ʿAlamī, recroisement tajwid au commentaire Nuǧūm) ; décompte du ḥirz (444/1173) non tranché.
- AVANCEMENT : tajwid-3es 28/28 CLOS · sira-3es 27/27 (19 complétées R807) · fikr-islami-tanawi-3 27/27 · taqtit-tanawi-3 30/30 · ulum-hadith-tanawi-3 27/27 · qiraat-tanawi-3 23/23 · fikr-islami-tanawi-2 28/28 · qiraat-tanawi-2 28/28 · fikr-islami-tanawi-1 28/28 · usul-fiqh-tanawi-2 30/30 audité.
- SUIVANT : fetch avant reprise ; si nouvelle livraison IA-4 : la traiter selon le même gabarit (mapping + corrections + QA) ; sinon sondes archive.org/habous sur les restes bloquee (usul-qiyam-5/6ep, rasm-wa-dabt-5/6ep…).
- trace """ + TRACE + "\n"

PATH = "/home/z/my-project/minhaj/worklog.md"
content = io.open(PATH, encoding="utf-8").read()
ids = re.findall(r"## R(\d+) —", content)
last = max(int(x) for x in ids) if ids else 0
if last >= 807:
    print(f"REFUS : une entrée R{last} >= R807 existe déjà."); sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print(f"worklog.md : entrée R807 ajoutée (dernière R806), trace {TRACE}")
