#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R824-f — réparation des 23 guillemets orphelins dans 17 docs.
Chaque patch : (book, did, old, new) — old doit exister EXACTEMENT une fois."""
import json, io, sys

PATCHES = [
    # 1. hadith-3es/pdf-mut23h2x-406 : ouvrir le bloc des quatre questions citées
    ('hadith-3es', 'pdf-mut23h2x-406',
     'jamais corrigés]. Quelle est donc la sunna',
     'jamais corrigés]. « Quelle est donc la sunna'),
    # 2a. hadith-tanawi-1/12990 : fermer le hadith de la fille dʾUbayd Allah
    ('hadith-tanawi-1', '12990',
     'l’héritage.Numéro Al-Muwatta : 1646.',
     'l’héritage. » Numéro Al-Muwatta : 1646.'),
    # 2b. 12990 : la citation dʾUmar II devient interne (le » final ferme lʾexterne)
    ('hadith-tanawi-1', '12990',
     'ouvriers : « Tout ce qui stipulait',
     'ouvriers : “ Tout ce qui stipulait'),
    ('hadith-tanawi-1', '12990',
     'si elle le veut. Numéro Al-Muwatta : 1647. »',
     'si elle le veut. ” Numéro Al-Muwatta : 1647. »'),
    # 2c. 12990 : fermer la sentence dʾUmar I après « obligatoire »
    ('hadith-tanawi-1', '12990',
     'alors la dot est obligatoire. Et lorsqu’il a été également prouvé',
     'alors la dot est obligatoire. » Et lorsqu’il a été également prouvé'),
    # 3a. hadith-tanawi-1/13135 : fermer le récit dʾAbū Saʿīd (le » final ferme le récit dʾIbn Muhayriẓ)
    ('hadith-tanawi-1', '13135',
     'qui n’existera pas. ” (<em>Muwaṭṭa</em>ʾ, n° 1879) »',
     'qui n’existera pas. ” » (<em>Muwaṭṭa</em>ʾ, n° 1879) »'),
    # 3b. 13135 : fermer la citation de Judāma avant lʾappareil de citation
    ('hadith-tanawi-1', '13135',
     'C’est le meurtre caché. ” Rapporté par Muslim.</li>',
     'C’est le meurtre caché. ” » Rapporté par Muslim.</li>'),
    # 4. hadith-tanawi-1/13625 : discours indirect — le » est parasite
    ('hadith-tanawi-1', '13625',
     'ne peuvent coexister. »</p>',
     'ne peuvent coexister.</p>'),
    # 5. hadith-tanawi-3/pdf-mut23h2n-8 : guillemets arabes en ordre visuel → ordre logique
    ('hadith-tanawi-3', 'pdf-mut23h2n-8',
     'قَالَ  مَالِكٌ : »',
     'قَالَ  مَالِكٌ : «'),
    ('hadith-tanawi-3', 'pdf-mut23h2n-8',
     'فِيهِ  شُفْعَةٌ«.',
     'فِيهِ  شُفْعَةٌ».'),
    ('hadith-tanawi-3', 'pdf-mut23h2n-8',
     'قَوْلَهُ : »',
     'قَوْلَهُ : «'),
    ('hadith-tanawi-3', 'pdf-mut23h2n-8',
     'فِي  مَالِ  الْحَيِّ«',
     'فِي  مَالِ  الْحَيِّ»'),
    ('hadith-tanawi-3', 'pdf-mut23h2n-8',
     'قَوْلِهِ  »',
     'قَوْلِهِ  «'),
    ('hadith-tanawi-3', 'pdf-mut23h2n-8',
     'فِي  مَالِ  الْمَيِّتِ«',
     'فِي  مَالِ  الْمَيِّتِ»'),
    # 6. mantiq-tanawi-1/16167 : ouvrir le verset cité
    ('mantiq-tanawi-1', '16167',
     '<p><span>Chaque âme go',
     '<p><span>« Chaque âme go'),
    # 7. mantiq-tanawi-1/16171 : ouvrir la longue citation dʾal-Lūḥ
    ('mantiq-tanawi-1', '16171',
     '<p>Le besoin que comporte la connaissance des universaux',
     '<p>« Le besoin que comporte la connaissance des universaux'),
    # 8. mantiq-tanawi-1/16173 : ouvrir la citation incomplète
    ('mantiq-tanawi-1', '16173',
     'Quant à la définition par le genre et la différence incomplète et la définition',
     '« Quant à la définition par le genre et la différence incomplète et la définition'),
    # 9. mantiq-tanawi-1/16182 : ouvrir la citation dʾal-Banānī
    ('mantiq-tanawi-1', '16182',
     "<p>L’interdiction s’<em>applique</em>",
     "<p>« L’interdiction s’<em>applique</em>"),
    # 10. qiraat-tanawi-1/19159 : ouvrir la prière traduite
    ('qiraat-tanawi-1', '19159',
     '<td>préserve-moi de l’ostentation — en parole et en acte ».</td>',
     '<td>« préserve-moi de l’ostentation — en parole et en acte ».</td>'),
    # 11. qiraat-tanawi-1/19282 : ouvrir la glose traduite
    ('qiraat-tanawi-1', '19282',
     '<td>le plus juste ; et par le féminin et le pluriel, il s’alourdit.</td>',
     '<td>« le plus juste ; et par le féminin et le pluriel, il s’alourdit.</td>'),
    # 12. qiraat-tanawi-1/19318 : » parasite après la queue de mot ḍafā
    ('qiraat-tanawi-1', '19318',
     '<td><em>ḍafā</em> » — puis « zuhdun »',
     '<td><em>ḍafā</em> — puis « zuhdun »'),
    # 13. sira-2es/14790 : ouvrir la citation dʾal-Tārīkh al-islāmī
    ('sira-2es', '14790',
     '<p>&nbsp;Le Messager de Dieu — que Dieu prie sur lui et le salue — revint',
     '<p>&nbsp;« Le Messager de Dieu — que Dieu prie sur lui et le salue — revint'),
    # 14. tafsir-2es/pdf-mut23h33-575 : la parole dʾIbn Kathīr devient citation externe, le verset interne
    ('tafsir-2es', 'pdf-mut23h33-575',
     'un agrément. Et Sa parole : « Et la vie présente n’est que jouissance trompeuse », c’est-à-dire',
     'un agrément. « Et Sa parole : “ Et la vie présente n’est que jouissance trompeuse ”, c’est-à-dire'),
    # 15. tafsir-tanawi-1/13596 : corps du verset absent (image) — note conventionnelle
    ('tafsir-tanawi-1', '13596',
     ', et le verset d’Allah, le Très-Haut : »</p>',
     ', et le verset d’Allah, le Très-Haut : [verset reproduit en image dans le manuel]</p>'),
    # 16a. taqtit-tanawi-1/19341 : » parasite après miqraʾin
    ('taqtit-tanawi-1', '19341',
     '<em>miqra</em>ʾin », <em>abghī</em>',
     '<em>miqra</em>ʾin, <em>abghī</em>'),
    # 16b. 19341 : fermer la citation du nom du livre après l-hāchimī
    ('taqtit-tanawi-1', '19341',
     '<td>muṣallian ʿ<em>alā</em> n-nabiyyi <em>l-hāchimī</em></td>',
     '<td>muṣallian ʿ<em>alā</em> n-nabiyyi <em>l-hāchimī</em> »</td>'),
    # 16c. 19341 : le » final après la consigne devient parasite
    ('taqtit-tanawi-1', '19341',
     'et je réponds à ce qui suit : ”  »</p>',
     'et je réponds à ce qui suit : ”</p>'),
    # 17a. ulum-quran-2es/19274 : ouvrir la glose dʾĪjāz al-bayān avant « le grain »
    ('ulum-quran-2es', '19274',
     ': 96] le grain (<em>ḥabba</em>) du cœur',
     ': 96] « le grain (<em>ḥabba</em>) du cœur'),
    # 17b. 19274 : ouvrir la glose de Gharāʾib al-Qurʾān après la note du verset
    ('ulum-quran-2es', '19274',
     '2:114)], les <em>mosqu</em>ées de Dieu',
     '2:114)], « les <em>mosqu</em>ées de Dieu'),
]

files = {}
applied, errors = 0, []
for book, did, old, new in PATCHES:
    if book not in files:
        files[book] = json.load(io.open(f'content/books/{book}.json', encoding='utf-8'))
    d = files[book]
    l = next(x for x in d['lessons'] if str(x.get('docId')) == did)
    fr = l['htmlFr']
    n = fr.count(old)
    if n != 1:
        errors.append(f'{book}/{did}: «{old[:50]}…» trouvé {n} fois (attendu 1)')
        continue
    l['htmlFr'] = fr.replace(old, new)
    applied += 1

if errors:
    print('ERREURS (aucune écriture) :')
    for e in errors:
        print(' ', e)
    sys.exit(1)

for book, d in files.items():
    json.dump(d, io.open(f'content/books/{book}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'patches appliqués : {applied}/{len(PATCHES)} — fichiers écrits : {", ".join(files)}')
