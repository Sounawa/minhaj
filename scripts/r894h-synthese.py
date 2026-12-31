#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R894h — synthèse finale de la vérification des sources + journal versionné."""
import json, hashlib, os

REPO = "/home/z/my-project/minhaj-repo"
RJ = f"{REPO}/content/verif-sources-2026-12-31.json"
LOG = f"{REPO}/scripts-translate/verif-sources-R894.txt"

r = json.load(open(RJ, encoding="utf-8"))
res = r["results"]

syn = {
    "date": "2026-12-31",
    "contexte": "Le portail habous.gov.ma est de retour (nouvelle version Drupal). L'utilisateur demande la vérification de TOUTES les sources.",
    "method": [
        "Sonde HTTP de 1007 sources enregistrées du dépôt : 185 pages d'arborescence (content/source-tree.json), 816 pdfUrl habous.gov.ma distincts, 4 pages-états de section, accueil + sitemap (12 threads, 2 essais).",
        "Contre-sonde serveur (WebFetch) des pages en 522 depuis le sandbox.",
        "Sonde de l'API Wayback et de web.archive.org (serveur).",
        "Téléchargement et empreinte md5 des 2 pdfUrl Google Drive officiels.",
        "Confrontation du contenu hébergé aux PDF officiels versionnés (pdftotext + shingles arabe normalisé).",
    ],
    "portail": {
        "accueil": "200 — nouvelle version Drupal (sitemap simple_sitemap, 1591 URLs, aucune page de curriculum)",
        "section_officielle_ateiq": "page مواقع-الوزارة/التعليم-العتيق-ومحو-الأمية : « la section est actuellement en construction » (constaté serveur) — curriculum PAS encore republié",
        "pages_522_sandbox": "المكتبة-الرقمية, sous-site atiq, direction atiq, search/node : 522 en direct sandbox (blocage/throttling IP) mais chargent via fetch serveur — PANNE LOCALE, PAS GLOBALE",
        "ancien_cms": "toutes les URL du vieil arbre mortes (cf. résultats)",
    },
    "resultats": {
        "arborescence_185": "185/185 → 404",
        "pdf_habous_816": "816/816 → 404 (arbres /images/2024, /2025, /2026, /2017 définitivement morts)",
        "pdf_drive_2": "2/2 → 200 vivants (fiqh-2es, sira-3es)",
        "vérifiés_vivants_total": "4 sources vivantes sur 1007 : accueil, sitemap.xml, 2 PDF Google Drive",
    },
    "preuve_cryptographique": {
        "sira-3es": {
            "drive_id": "1B9eKUiN1vR5-_Rxx-z0WkKV3qVbEn5Rx",
            "md5": "20ee2f12abcf3af6b5ef0795bffad628",
            "octets": 47652986, "pages": 140,
            "conclusion": "content/textbooks/sira-3-thanawi.pdf (versionné) ≡ EXACTEMENT le PDF officiel encore vivant sur Google Drive (md5 identiques) — la source versionnée du dépôt EST le document officiel.",
            "couche_texte": "absente (scan pur, PyPDF3) — vérification texte hébergé↔PDF impossible sans OCR",
        },
        "fiqh-2es": {
            "drive_id": "1d0gjskFIfIgFrFzoiqhB4G3sw21h_AN3",
            "md5": "39dcb3b5e197b19fe800a581ceb5022b",
            "octets": 59184631, "pages": 236,
            "conclusion": "PDF officiel vivant et téléchargeable (19 leçons de fiqh-2es y réfèrent, toutes avec html hébergé) ; non versionné dans le dépôt (poids 59 Mo) — empreinte consignée.",
            "couche_texte": "absente (scan pur)",
        },
    },
    "fidelite_contenu_heberge": {
        "faraid-tanawi-2_vs_faraid-2-thanawi-text.pdf": "passages verbatim du préambule ministériel retrouvés dans le PDF officiel versionné (shingle +500 notamment) ; le texte des pages CMS du portail diffère rédactionnellement du livre imprimé — concordance partielle ATTENDUE, zéro indice de fabrication",
        "limites": "faraid-3-thanawi.pdf et sira-3-thanawi.pdf : scans sans couche texte (pdftotext ≈ 0 caractère) — confrontation textuelle nécessiterait OCR",
        "corpus": "1950 docIds référencés, 1492 sections avec contenu hébergé",
    },
    "wayback": {
        "reseau_sandbox": "archive.org et web.archive.org bloqués au niveau réseau du sandbox ce tour (Route A suspendue localement)",
        "serveur": "web.archive.org/web/2026/<pdfUrl> : pas d'instantané du PDF الرسم-و-الضبط-الخامس-ابتدائي/1.PDF testé",
    },
    "conclusion": "Le portail est revenu EN FORME (accueil, sitemap) mais le curriculum n'y est PAS encore republié (page officielle « en construction ») : 100 % des sources curriculum enregistrées (185 pages + 816 PDF) restent mortes. Les seules sources officielles vivantes vérifiées ce jour : les 2 PDF Google Drive (dont l'un prouvé md5-identique à la copie versionnée du dépôt). Aucune ré-ancrage des sources possible tant que le ministère ne republie pas — la veille continue (canari + sonde de republication ajoutée).",
    "suite": [
        "Veille : canari veille-portail.sh enrichi d'une sonde de republication (page التعليم العتيق).",
        "À la republication : re-crawl du nouvel arbre, re-mapping des 888 pdfOnly puis des 969 docIds CMS.",
        "Vague 34 des commentaires (ulum-quran-3es) inchangée — les commentaires s'appuient sur le contenu hébergé et les PDF versionnés, non affectés par ce constat.",
    ],
}
r["synthese"] = syn
json.dump(r, open(RJ, "w", encoding="utf-8"), ensure_ascii=False)

# journal versionné (tr-logs est gitignored)
L = []
L.append("VÉRIFICATION DES SOURCES — R894 — 2026-12-31")
L.append("Contexte : portail habous.gov.ma de retour (nouvelle version). Mission utilisateur : vérifier TOUTES les sources.")
L.append("")
L.append("1) CANARI + REPRISE (règle cx')")
L.append("   PORTE|OUVERTE — bannière de maintenance absente ; accueil 200 (101 262 o).")
L.append("   Sonde C reprise-portail.sh : les 5 anciens arbres /images/* → 404.")
L.append("")
L.append("2) SONDE EXHAUSTIVE (1007 sources)")
L.append("   arbre (185 pages du vieil arbre source-tree.json) : 185/185 → 404")
L.append("   pdf habous (816 pdfUrl distincts /images/2024|2025|2026|2017) : 816/816 → 404")
L.append("   pdf drive.google (2) : 2/2 → 200")
L.append("   état : accueil 200 ; sitemap.xml 200 (1591 URLs) ; bibliothèque numérique, sous-site atiq, direction atiq, search → 522 direct sandbox")
L.append("")
L.append("3) CONTRE-SONDES SERVEUR (WebFetch)")
L.append("   المكتبة الرقمية : charge côté serveur — sections أحدث الإصدارات/المحاور ; liens التعليم العتيق (id=15) et منصة مدرسة ابن يوسف (id=101)")
L.append("   مواقع-الوزارة/التعليم-العتيق-ومحو-الأمية : « la section est actuellement en construction » — curriculum NON republié")
L.append("   → les 522 sont un blocage/throttling IP du sandbox, pas une panne du portail")
L.append("")
L.append("4) SITEMAP NOUVEAU PORTAIL")
L.append("   1591 URLs : المواعيد 658, الاصلاح 178, التوريد 158, البناء 138, الأشغال 132… AUCUNE page de كتب/دروس التعليم العتيق")
L.append("")
L.append("5) PDF GOOGLE DRIVE OFFICIELS")
L.append("   sira-3es 1B9eKUiN1vR5-_Rxx-z0WkKV3qVbEn5Rx : 200, 47 652 986 o, 140 pages, md5 20ee2f12abcf3af6b5ef0795bffad628")
L.append("     ≡ md5 IDENTIQUE à content/textbooks/sira-3-thanawi.pdf versionné → la copie du dépôt EST l'original officiel vivant")
L.append("   fiqh-2es 1d0gjskFIfIgFrFzoiqhB4G3sw21h_AN3 : 200, 59 184 631 o, 236 pages, md5 39dcb3b5e197b19fe800a581ceb5022b (non versionné, empreinte consignée)")
L.append("   Les deux : scans PyPDF3 sans couche texte.")
L.append("")
L.append("6) FIDÉLITÉ DU CONTENU HÉBERGÉ")
L.append("   faraid-tanawi-2 ↔ faraid-2-thanawi-text.pdf (versionné, couche texte 228 891 o) : passages verbatim du préambule ministériel retrouvés ;")
L.append("   textes CMS du portail ≠ livre imprimé rédactionnellement — concordance partielle attendue, 0 indice de fabrication.")
L.append("   faraid-3-thanawi.pdf, sira-3-thanawi.pdf : scans sans couche texte → confrontation textuelle impossible sans OCR.")
L.append("")
L.append("7) WAYBACK")
L.append("   archive.org + web.archive.org bloqués réseau sandbox ce tour ; côté serveur : pas d'instantané du PDF الرسم-و-الضبط testé.")
L.append("")
L.append("CONCLUSION : portail revenu EN FORME mais curriculum non republié (page officielle « en construction »).")
L.append("100 % des sources curriculum enregistrées restent mortes (185 pages + 816 PDF). Sources officielles vivantes vérifiées : 2 PDF Google Drive.")
L.append("Détail machine complet : content/verif-sources-2026-12-31.json (1007 résultats + synthèse).")

open(LOG, "w", encoding="utf-8").write("\n".join(L) + "\n")
print("synthèse écrite dans", RJ)
print("journal écrit dans", LOG, f"({os.path.getsize(LOG)} o)")
