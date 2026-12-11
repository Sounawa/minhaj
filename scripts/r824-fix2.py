#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R824-f2 — réparation des guillemets orphelins, ancres exactes (U+202F inclus).
old doit exister EXACTEMENT une fois dans le htmlFr cible."""
import json, io, re, sys

NN = '\u202f'

PATCHES = [
    # 1. hadith-3es/pdf-mut23h2x-406 — ouvrir le bloc des questions citées
    ('hadith-3es', 'pdf-mut23h2x-406',
     'jamais corrigés]. Quelle est donc la sunna',
     'jamais corrigés]. « Quelle est donc la sunna'),
    # 2a. hadith-tanawi-1/12990 — fermer le hadith de la fille dʾUbayd Allah
    ('hadith-tanawi-1', '12990',
     'l’héritage.Numéro Al-Muwatta' + NN + ': 1646.',
     'l’héritage' + NN + '». Numéro Al-Muwatta' + NN + ': 1646.'),
    # 2b. 12990 — citation interne dʾUmar II en curly (le » final ferme lʾexterne)
    ('hadith-tanawi-1', '12990',
     'ouvriers' + NN + ': «' + NN + 'Tout ce qui stipulait',
     'ouvriers' + NN + ': “' + NN + 'Tout ce qui stipulait'),
    ('hadith-tanawi-1', '12990',
     'si elle le veut. Numéro Al-Muwatta' + NN + ': 1647.' + NN + '»',
     'si elle le veut.' + NN + '” Numéro Al-Muwatta' + NN + ': 1647.' + NN + '»'),
    # 2c. 12990 — fermer la sentence dʾUmar I
    ('hadith-tanawi-1', '12990',
     'alors la dot est obligatoire. Et lorsqu’il a été également prouvé',
     'alors la dot est obligatoire.' + NN + '» Et lorsqu’il a été également prouvé'),
    # 3a. hadith-tanawi-1/13135 — fermer le récit dʾAbū Saʿīd
    ('hadith-tanawi-1', '13135',
     'qui n’existera pas.' + NN + '” (<em>Muwaṭṭa</em>ʾ, n° 1879)' + NN + '»',
     'qui n’existera pas.' + NN + '”' + NN + '» (<em>Muwaṭṭa</em>ʾ, n° 1879)' + NN + '»'),
    # 3b. 13135 — fermer la citation de Judāma avant lʾappareil
    ('hadith-tanawi-1', '13135',
     'C’est le meurtre caché.' + NN + '” Rapporté par Muslim.</li>',
     'C’est le meurtre caché.' + NN + '”' + NN + '» Rapporté par Muslim.</li>'),
    # 4. hadith-tanawi-1/13625 — discours indirect, » parasite
    ('hadith-tanawi-1', '13625',
     'ne peuvent coexister.' + NN + '»</p>',
     'ne peuvent coexister.</p>'),
    # 5. hadith-tanawi-3/pdf-mut23h2n-8 — guillemets arabes visuels → logiques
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
    # 6. mantiq-tanawi-1/16167 — ouvrir le verset cité
    ('mantiq-tanawi-1', '16167',
     '<p><span>Chaque âme go',
     '<p><span>« Chaque âme go'),
    # 7. mantiq-tanawi-1/16171 — ouvrir la longue citation dʾal-Lūḥ
    ('mantiq-tanawi-1', '16171',
     '<p>Le besoin que comporte la connaissance des universaux',
     '<p>« Le besoin que comporte la connaissance des universaux'),
    # 8. mantiq-tanawi-1/16173 — ouvrir la citation incomplète
    ('mantiq-tanawi-1', '16173',
     'Quant à la définition par le genre et la différence incomplète et la définition',
     '« Quant à la définition par le genre et la différence incomplète et la définition'),
    # 9. mantiq-tanawi-1/16182 — ouvrir la citation dʾal-Banānī
    ('mantiq-tanawi-1', '16182',
     "<p>L’interdiction s’<em>applique</em>",
     "<p>« L’interdiction s’<em>applique</em>"),
    # 10. qiraat-tanawi-1/19159 — ouvrir la prière traduite (table du mathn seulement)
    ('qiraat-tanawi-1', '19159',
     '</tr>\n<tr><td>préserve-moi de l’ostentation',
     '</tr>\n<tr><td>« préserve-moi de l’ostentation'),
    # 11. qiraat-tanawi-1/19282 — ouvrir la glose traduite (table du mathn)
    ('qiraat-tanawi-1', '19282',
     '</td></tr>\n<tr><td>le plus juste' + NN + '; et par le féminin',
     '</td></tr>\n<tr><td>« le plus juste' + NN + '; et par le féminin'),
    # 12. qiraat-tanawi-1/19318 — » parasite après la queue ḍafā (table du mathn)
    ('qiraat-tanawi-1', '19318',
     'Vers 144-149</h3></td></tr>\n<tr><td><em>ḍafā</em>' + NN + '» — puis',
     'Vers 144-149</h3></td></tr>\n<tr><td><em>ḍafā</em> — puis'),
    # 13. sira-2es/14790 — ouvrir la citation dʾal-Tārīkh al-islāmī
    ('sira-2es', '14790',
     '<p>&nbsp;Le Messager de Dieu — que Dieu prie sur lui et le salue — revint',
     '<p>&nbsp;« Le Messager de Dieu — que Dieu prie sur lui et le salue — revint'),
    # 14. tafsir-2es/pdf-mut23h33-575 — citation externe Ibn Kathīr + verset interne curly
    ('tafsir-2es', 'pdf-mut23h33-575',
     'un agrément. Et Sa parole' + NN + ': «' + NN + 'Et la vie présente',
     'un agrément. « Et Sa parole' + NN + ': “' + NN + 'Et la vie présente'),
    ('tafsir-2es', 'pdf-mut23h33-575',
     'jouissance trompeuse' + NN + '», c’est-à-dire',
     'jouissance trompeuse' + NN + '”, c’est-à-dire'),
]

REGEX_PATCHES = [
    # 15. tafsir-tanawi-1/13596 — corps du verset absent (image) — 2e spot seulement
    ('tafsir-tanawi-1', '13596',
     r"(et le verset d’Allah, le Très-Haut"+NN+r":\s*)»</p>",
     r"\1[verset reproduit en image dans le manuel]</p>", 1),
]

SWAPS = [
    # 16a. taqtit-tanawi-1/19341 — réordonner les deux cellules de la rangée 3 (ordre logique du poème)
    ('taqtit-tanawi-1', '19341',
     '<td><em>miqra</em>ʾin' + NN + '», <em>abghī</em> nafʿa ummati <em>n-nabī</em></td>\n<td>&nbsp;</td>\n<td>sammaytuhu' + NN + ': «' + NN + '<em>al-muqni</em>ʿa <em>fī</em> ʿilmi <em>abī</em> <span dir="rtl" lang="ar">(أَبِي)</span></td>',
     '<td>sammaytuhu' + NN + ': «' + NN + '<em>al-muqni</em>ʿa <em>fī</em> ʿilmi <em>abī</em> <span dir="rtl" lang="ar">(أَبِي)</span></td>\n<td>&nbsp;</td>\n<td><em>miqra</em>ʾin' + NN + '», <em>abghī</em> nafʿa ummati <em>n-nabī</em></td>'),
    # 16b. 19341 — le » final après la consigne devient parasite
    ('taqtit-tanawi-1', '19341',
     'et je réponds à ce qui suit' + NN + ':' + NN + '”' + NN + '»</p>',
     'et je réponds à ce qui suit' + NN + ':' + NN + '”</p>'),
    # 17a. ulum-quran-2es/19274 — ouvrir la glose dʾĪjāz al-bayān
    ('ulum-quran-2es', '19274',
     ': 96] le grain (<em>ḥabba</em>) du cœur',
     ': 96] « le grain (<em>ḥabba</em>) du cœur'),
    # 17b. 19274 — ouvrir la glose de Gharāʾib al-Qurʾān
    ('ulum-quran-2es', '19274',
     '2:114)], les <em>mosqu</em>ées de Dieu',
     '2:114)], « les <em>mosqu</em>ées de Dieu'),
]

files = {}
applied, errors = 0, []

def get_lesson(book, did):
    if book not in files:
        files[book] = json.load(io.open(f'content/books/{book}.json', encoding='utf-8'))
    d = files[book]
    return d, next(x for x in d['lessons'] if str(x.get('docId')) == did)

for book, did, old, new in PATCHES + SWAPS:
    d, l = get_lesson(book, did)
    fr = l['htmlFr']
    n = fr.count(old)
    if n != 1:
        errors.append(f'{book}/{did}: ancre ×{n} (attendu 1) — {old[:60]!r}')
        continue
    l['htmlFr'] = fr.replace(old, new)
    applied += 1

for book, did, pat, rep, expected in REGEX_PATCHES:
    d, l = get_lesson(book, did)
    fr = l['htmlFr']
    ms = list(re.finditer(pat, fr))
    if len(ms) != expected:
        errors.append(f'{book}/{did}: regex ×{len(ms)} (attendu {expected}) — {pat[:60]!r}')
        continue
    l['htmlFr'] = re.sub(pat, rep, fr)
    applied += 1

if errors:
    print('ERREURS (aucune écriture) :')
    for e in errors:
        print(' ', e)
    sys.exit(1)

for book, d in files.items():
    json.dump(d, io.open(f'content/books/{book}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'patches appliqués : {applied}/{len(PATCHES)+len(SWAPS)+len(REGEX_PATCHES)} — fichiers : {", ".join(sorted(files))}')
