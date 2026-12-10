#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R815 — squelette des 27 leçons d'usul-fiqh-tanawi-1 depuis le فهرس du manuel
officiel (usul-fiqh-1-thanawi_text.pdf, offset 0 vérifié, bornes pp.11-183).
docIds : préfixe nouveau pdf-mut23h3d (aucune collision, vérifié sur le corpus).
Leçons non livrées : pdfOnly=True, pdfUrl=None (précédent : 1024 leçons livrées
sans pdfUrl). Titres AR = فهرس p.199-200 ; titres FR = descriptifs.
Usage : python3 scripts/r815-usul1-init.py  (idempotent : refuse si déjà posé)"""
import json, os, sys

PATH = '/home/z/my-project/minhaj/content/books/usul-fiqh-tanawi-1.json'

# (n, titleAr, titleFr, pdf début, pdf fin) — فهرس الموضوعات pp.199-200, offset 0
LESSONS = [
    (1, 'مقدمة المنظومة', 'L’introduction de la manẓūma : le hamd et l’éloge du Prophète', 11, 16),
    (2, 'التعريف بالمنظومة', 'La présentation de la manẓūma : son auteur, son objet, sa voie', 17, 21),
    (3, 'مبادئ علم أصول الفقه', 'Les principes de la science des fondements du droit', 22, 28),
    (4, 'مصطلحات أصولية وأقسام الأدلة', 'Termes d’uṣūl et catégories des preuves', 29, 34),
    (5, 'الدليل وأقسامه', 'La preuve et ses catégories', 35, 41),
    (6, 'دليل الاستقراء والتمثيل', 'La preuve par induction et par analogie exemplaire', 42, 47),
    (7, 'حكم الأشياء قبل الشرع والقول في الوضع', 'Le statut des choses avant la Loi et la question de l’imposition des sens', 48, 53),
    (8, 'واضع اللغة ونسبة الألفاظ للمعاني', 'L’instituteur de la langue et le rapport des mots aux sens', 54, 58),
    (9, 'أحكام الاشتراك في الألفاظ', 'Les règles de l’homonymie dans les mots', 59, 64),
    (10, 'الحقيقة والمجاز', 'Le sens propre et le sens figuré', 65, 72),
    (11, 'أحكام التعارض بين المقتضيات الحكمية', 'Les règles du conflit entre les exigences légales', 73, 82),
    (12, 'لحن الخطاب وأقسامه', 'Le sens allusif du discours et ses catégories', 83, 88),
    (13, 'فحوى الخطاب ودلائله', 'La portée du discours et ses indicateurs', 89, 95),
    (14, 'الحكم الشرعي وأقسامه', 'Le statut légal et ses catégories', 96, 101),
    (15, 'أقسام الفرض', 'Les catégories de l’obligation', 102, 107),
    (16, 'المندوب والحرم والمكروه والباح', 'Le recommandé, l’interdit, le blâmé et le permis', 108, 114),
    (17, 'الحكم الوضعي وأقسامه', 'Le statut descriptif et ses catégories', 115, 121),
    (18, 'تعدد الحكم الوضعي', 'La pluralité du statut descriptif', 122, 127),
    (19, 'الصحة والفساد والعزيمة والرخصة', 'La validité, l’invalidité, la règle ordinaire et la dispense', 128, 134),
    (20, 'الأداء والقضاء', 'L’accomplissement et la régularisation tardive', 135, 139),
    (21, 'مقاصد الشريعة وأنواعها', 'Les visées de la Loi et leurs types', 140, 146),
    (22, 'النيابة في العبادات وقضايا الحيل', 'La substitution dans les actes d’adoration et les ruses légales', 147, 153),
    (23, 'مقاصد التكاليف وأقسامه وتعارض المصالح', 'Les visées des obligations, leurs catégories et le conflit des intérêts', 154, 161),
    (24, 'شروط المكلف والتكليف بما لا يطاق', 'Les conditions du sujet doué d’obligation et l’obligation au-delà des capacités', 162, 168),
    (25, 'أقسام الحقوق', 'Les catégories des droits', 169, 174),
    (26, 'أفعال المكلف', 'Les actes du sujet doué d’obligation', 175, 182),
    (27, 'أنشطة لاستمرار التعلمات ودعمها', 'Activités pour la continuité et la consolidation des apprentissages', 183, 185),
]


def main():
    d = json.load(open(PATH, encoding='utf-8'))
    if d.get('lessons'):
        print('REFUS : le livre possède déjà des leçons.')
        sys.exit(1)
    lessons = []
    for n, ar, fr, p1, p2 in LESSONS:
        lessons.append({
            'docId': f'pdf-mut23h3d-{n}',
            'titleAr': ar,
            'titleFr': fr,
            'pdfOnly': True,
            'pdfUrl': None,
            'html': '',
            'htmlFr': '',
        })
    d['lessons'] = lessons
    tmp = PATH + '.tmp'
    json.dump(d, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    open(tmp, 'a', encoding='utf-8').write('\n')
    os.replace(tmp, PATH)
    print(f'✓ 27 leçons posées (pdf-mut23h3d-1..27), bornes pp.11-185, offset 0')


if __name__ == '__main__':
    main()
