#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R815 — insertion de la section usul-fiqh-tanawi-1 dans MATRICE-SOURCES.md
(27 leçons créées sur le فهرس du scan restauré ; 3 livrées R815, 24 à faire)."""
import io

PATH = '/home/z/my-project/minhaj/scripts-translate/MATRICE-SOURCES.md'
ANCHOR = '### fikr-islami-tanawi-2'

BOUNDS = [(11, 16), (17, 21), (22, 28), (29, 34), (35, 41), (42, 47), (48, 53),
          (54, 58), (59, 64), (65, 72), (73, 82), (83, 88), (89, 95), (96, 101),
          (102, 107), (108, 114), (115, 121), (122, 127), (128, 134), (135, 139),
          (140, 146), (147, 153), (154, 161), (162, 168), (169, 174), (175, 182),
          (183, 185)]
TITLES = [
    "L’introduction de la manẓūma : le hamd de Dieu et l’éloge du Prophète",
    "La présentation de la manẓūma : son rang, son dessein, son nom",
    "Les principes de la science des fondements : utilité, définition, emprunts",
    "Termes d’uṣūl et catégories des preuves",
    "La preuve et ses catégories",
    "La preuve par induction et par analogie exemplaire",
    "Le statut des choses avant la Loi et la question de l’imposition des sens",
    "L’instituteur de la langue et le rapport des mots aux sens",
    "Les règles de l’homonymie dans les mots",
    "Le sens propre et le sens figuré",
    "Les règles du conflit entre les exigences légales",
    "Le sens allusif du discours et ses catégories",
    "La portée du discours et ses indicateurs",
    "Le statut légal et ses catégories",
    "Les catégories de l’obligation",
    "Le recommandé, l’interdit, le blâmé et le permis",
    "Le statut descriptif et ses catégories",
    "La pluralité du statut descriptif",
    "La validité, l’invalidité, la règle ordinaire et la dispense",
    "L’accomplissement et la régularisation tardive",
    "Les visées de la Loi et leurs types",
    "La substitution dans les actes d’adoration et les ruses légales",
    "Les visées des obligations, leurs catégories et le conflit des intérêts",
    "Les conditions du sujet doué d’obligation et l’obligation au-delà des capacités",
    "Les catégories des droits",
    "Les actes du sujet doué d’obligation",
    "Activités pour la continuité et la consolidation des apprentissages",
]
SIZES = {1: 4192, 2: 3663, 3: 4659}

head = (
    '### usul-fiqh-tanawi-1 — أصول الفقه (مرتقى الوصول) — 1re lycée (24 restantes : 24 local, 0 bloquee)\n\n'
    'Scan restauré R814 (copie dépôt 9,1 Mo, 200 p., couche texte ordre inversé par ligne — lecture visuelle obligatoire '
    'pour le متن ; source archive.org item 1_20220304_20220304_2251 « سلسلة كتب التعليم العتيق المغربي », contenu '
    'المملكة : وزارة الأوقاف) ; offset PDF=imprimé 0 vérifié (ص 198-200 = PDF 198-200) ; فهرس الموضوعات pp.199-200 '
    'lu visuellement et arbitré : مقدمة (5), كيف أستعمل كتابي (6), كيفيات تدريس (8), التوزيع الدوري (9), '
    '27 دروس (11→183), كشاف (186), الأعلام (190), المصادر (194) ; 27 slots créés R815 docIds pdf-mut23h3d-1→27 '
    '(préfixe neuf, collision vérifiée nulle), gabarit du livre sœur usul-fiqh-tanawi-2 (leçon compacte ~2,5-4,7 k car, '
    'h1 + chapô + 2-3 h2 + Ce quʾil faut retenir, 0 arabe dans le htmlFr — qa-lesson PASS) ; pdfUrl=None tant que '
    'l’URL ministère n’est pas trouvée (précédent : 1 024 leçons livrées sans pdfUrl) ; intro docId 15371 conservée.\n\n'
)
rows = []
for i, ((p1, p2), title) in enumerate(zip(BOUNDS, TITLES), start=1):
    if i <= 3:
        statut = 'prete'
        note = f'livrée R815 (htmlFr {SIZES[i]:,} car, qa-lesson PASS, registre hand 1576) ; matn bays lu visuellement 300 dpi (p.11) et recoupé sur les reprises du sharḥ pp.14-15'.replace(',', ' ')
    else:
        statut = 'afaire'
        note = 'bornes calées sur le فهرس pp.199-200 (offset 0) ; couche texte inversée — lecture visuelle requise pour le متن'
    rows.append(f'| usul-fiqh-tanawi-1 | {i} | pdf-mut23h3d-{i} | {title} | {statut} | '
                f'content/textbooks-src/usul-fiqh-1-thanawi_text.pdf pp.{p1}-{p2} | {note} |\n')
section = head + ''.join(rows)

content = io.open(PATH, encoding='utf-8').read()
if '### usul-fiqh-tanawi-1' in content:
    print('REFUS : section usul-fiqh-tanawi-1 déjà présente.')
    raise SystemExit(1)
idx = content.index(ANCHOR)
content = content[:idx] + section + '\n' + content[idx:]
io.open(PATH, 'w', encoding='utf-8').write(content)
print(f'✓ section usul-fiqh-tanawi-1 insérée ({len(rows)} lignes) avant {ANCHOR}')
