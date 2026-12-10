#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R815 — append de l'entrée worklog.md avec garde anti-doublon."""
import io, sys

TRACE = "9d3a7e52c1b84f60a5e2d8c7f1b39644"
ENTRY = """## R815 — 2026-12-10 — IA-1 — déblocage usul-fiqh-tanawi-1 : 27 leçons créées sur le فهرس du scan restauré, leçons 1-3 livrées (QA PASS, registre hand → 1576) ; cap savant 1905/1905

- REÇU du propriétaire : « la suite » → exécution du SUIVANT de R814, priorité au trou de complétude usul-fiqh-tanawi-1 (0 leçon déclarée) rendu actionnable par la restauration du scan en R814.
- SYNC : ef8eaeb (miroir CI de R814), aucune poussée concurrente.
- SOURCE (usul-fiqh-tanawi-1) : content/textbooks-src/usul-fiqh-1-thanawi_text.pdf restauré en R814 (9,1 Mo, 200 p., couche texte avec ordre inversé par ligne — lignes re-dressées par inversion + ré-inversion des runs numériques/latins ; متن en police décorée : extraction bruitée, lecture VISUELLE obligatoire pour les bays) ; métadonnées : source archive.org item 1_20220304_20220304_2251 (سلسلة كتب التعليم العتيق المغربي) ; offset PDF=imprimé 0 vérifié (ص 198/199/200 = PDF 198/199/200).
- فهرس الموضوعات (pp.199-200) lu visuellement à 140 dpi et ARBITRÉ : مقدمة (5) — كيف أستعمل كتابي (6) — كيفيات تدريس مادة أصول الفقه (8) — التوزيع الدوري والأسبوعي (9) — 27 دروس (11→183) — كشاف المصطلحات (186) — التعريف بالأعلام (190) — المصادر (194) — الفهرس (199). Décision de structure : l’intro JSON existante (docId 15371, htmlFr 17 058 car) couvre le frontispice pédagogique (مقدمة/كيف أستعمل/كيفيات/التوزيع), les 27 دروس deviennent les leçons du livre (parallèle taqtit-tanawi-2) ; TOTAL LIVRE = intro + 27 leçons.
- SQUELETTE (scripts/r815-usul1-init.py) : 27 slots posés, docIds pdf-mut23h3d-1→27 (préfixe neuf — collision vérifiée nulle sur les 1 820 docIds du corpus), titres AR = فهرس à la lettre (corr. visuelle المندوب, الدليل أقسامه, العزيمة…), titres FR descriptifs, pdfOnly=True, pdfUrl=None (précédent : 1 024 leçons livrées sans pdfUrl ; URL ministère introuvable — pdfUrl posable dès qu’elle sera trouvée) ; bornes pp. du فهرس consignées dans la matrice (pas de clé pdfPage dans le JSON — convention conservée : docId/titleAr/titleFr/pdfOnly/pdfUrl/html/htmlFr).
- LEÇONS 1-3 LIVRÉES (scripts/r815-usul1-abc.py, gabarit du livre sœur usul-fiqh-tanawi-2 : chapô « leçon du manuel d’uṣūl al-fiqh de la première année, d’après la manẓūma Marṭaqī al-Wuṣūl dʿIbn ʿĀṣim » + 2-3 h2 + Ce quʾil faut retenir) :
  - 3d-1 « L’introduction de la manẓūma : le hamd de Dieu et l’éloge du Prophète » (pp.11-16, 4 192 car) : bienséances des savants à l’écriture ; hamd sunna du Coran et du Prophète (hadith « tout discours sans hamd est amputé », Abū Dāwūd) ; attributs déroulés par le متن (science enveloppante, jugement précédant les créatures, générosité de droit douce comme la pluie du nuage, création sans précédent, mesure des subsistances et des termes, obligation universelle, rétribution, guidée, envoi des messagers) — متن bays lu visuellement à 300 dpi (p.11) et recoupé sur les reprises du sharḥ pp.14-15 ; éloge du Prophète (sceau, rassembleur, effaceur, Muhammad/Ahmad) et fonctions (appel, explicitation, bonne nouvelle, avertissement — الأحزاب 45-46) ; الاستثمار : hamd/šukr selon al-Raǧraǧī.
  - 3d-2 « La présentation de la manẓūma : son rang, son dessein, son nom » (pp.17-21, 3 663 car) : rang de la science ; vertus du vers (facilité, mémoire ; exemples Tuḥfat al-ḥukkām, Alfiyya d’Ibn Mālik, Rasmūkiyya) ; dessein = faciliter l’uṣūl ; contenu borné au nécessaire (hors introductions indispensables : modes de signification, percepts de l’intellect) ; ~850 bays (copies 849) ; nom affiché par l’auteur Marṭaqī al-Wuṣūl ilā l-ḍarūrī min al-Uṣūl (humilité) ; critique suspendue à la science et à l’équité (وكم من عائب قولا صحيحا…) et porte de la correction ouverte d’avance.
  - 3d-3 « Les principes de la science des fondements » (pp.22-28, 4 659 car) : utilité (élévation du suiveur au mujtahid ; sans uṣūl les statuts s’établissent par ignorance et passion — Ibn Ǧuzayy, Taqrīb p.137) ; définition par le fiqh et l’origine ; certitude des origines (al-Šāṭibī, al-Muwāfaqāt 1/18 : les fondements du fiqh en religion sont certains non opinés) ; emprunts à trois sources (théologie, langue arabe — commandement/interdiction, particules, général/particulier, absolu/limité, propre/figuré, modes de signification —, statuts légaux) ; percepts de l’intellect : conception/assentiment, chacun nécessaire/théorique (partition quadruple ; exemples du manuel : ciel, « le ciel est au-dessus de nous », « intellect », « le monde est advenu »).
- QA : qa-lesson.py PASS ×3 (0 arabe dans le htmlFr, guillemets appariés, balises appariées, 0 apostrophe droite, auto-fix NNBSP appliqué) ; build-site vert sur données étendues : leçons 1 887 (1 842 transcrites), savant 1 905/1 905 — 0 en attente du cap, garde-h1 0/2 ; navigateur : /livres/usul-fiqh-tanawi-1/pdf-mut23h3d-1.html — h1 ✓, 4 h2 ✓, 5 items retenir ✓, 0 débordement 1440×900.
- REGISTRE : hand → 1 576 (+3 : pdf-mut23h3d-1/2/3) ; miroir racine resynchronisé.
- MATRICE (scripts/r815-usul1-matrice.py) : section usul-fiqh-tanawi-1 créée (27 lignes, bornes pp. du فهرس ; 3 prete R815, 24 afaire avec note « couche texte inversée — lecture visuelle requise pour le متن »).
- AVANCEMENT : leçons 1 860 → 1 887 (slots), 1 839 → 1 842 transcrites ; books complets inchangés ; usul-fiqh-tanawi-1 : 3/27.
- SUIVANT : leçons 4→27 du livre (prochaines fournées de 3-4 par round, متن par lecture visuelle) ; passe éditoriale guillemets (30 docs) ; refonte translittération hadith-6ep/hadith-5ep/rasm-wa-dabt-4ep aux scans ; ré-acquisition du scan taqtit-2 (ISBN 978-9920-770-96-5) ; fetch avant reprise.
- trace """ + TRACE + "\n"

PATH = "worklog.md"
content = io.open(PATH, encoding="utf-8").read()
if TRACE in content or "## R815" in content:
    print("REFUS : entrée R815 déjà présente.")
    sys.exit(1)
if not content.endswith("\n"):
    content += "\n"
io.open(PATH, "w", encoding="utf-8").write(content + "\n" + ENTRY)
print("worklog.md : entrée R815 ajoutée (dernière R814), trace", TRACE)
