"""W62 : pose de fiqh-2es/pdf-22 (leçon 22 du manuel, pp.176-182).
- slot pdf-22 inséré AVANT 12164 dans content/books/fiqh-2es.json
- registre fait foi (scripts-translate + miroir racine) : état vérifié (pdf-22 probablement déjà présent, collision acquittée)
- registre IA-3 : + 'fiqh-2es/pdf-22'
- worklog-ia3.md : entrée de session W62
- QA : 0 arabe dans htmlFr, marqueurs, ordre json, comptes registres
"""
import json, re, io, sys

CLONE = '/home/z/my-project/push-work/minhaj'
L22 = '/home/z/my-project/work/f2-l22'

html_fr = open(f'{L22}/part1.html', encoding='utf-8').read()
html_ar = open(f'{L22}/ar.html', encoding='utf-8').read()

# --- QA préalable ---
assert not re.search(r'[\u0600-\u06FF]', html_fr), 'arabe dans htmlFr !'
for m in ('TODO', 'XXX', '【', 'undefined', 'NaN'):
    assert m not in html_fr, f'marqueur {m} !'
assert len(html_fr) > 12000, f'htmlFr trop court: {len(html_fr)}'
assert re.search(r'[\u0600-\u06FF]', html_ar), 'html arabe vide ?'
print(f'QA préalable PASS — htmlFr {len(html_fr)} car, htmlAr {len(html_ar)} car')

CHEMIN_JSON = f'{CLONE}/content/books/fiqh-2es.json'
with open(CHEMIN_JSON, encoding='utf-8') as f:
    livre = json.load(f)

ids = [x['docId'] for x in livre['lessons']]
assert 'pdf-22' not in ids, 'R622 : slot pdf-22 déjà présent !'
assert ids[-3:] == ['pdf-21', '12164', '12431'], f'ordre inattendu: {ids[-4:]}'

leçon = {
    'docId': 'pdf-22',
    'titleAr': 'أحكام الخلع ومتعة الطلاق',
    'titleFr': 'Le divorce par compensation (khalʿ) et la mutʿa du divorce',
    'html': html_ar,
    'pdfUrl': None,
    'pdfOnly': None,
    'htmlFr': html_fr,
}
idx = ids.index('12164')
livre['lessons'].insert(idx, leçon)

with open(CHEMIN_JSON, 'w', encoding='utf-8') as f:
    json.dump(livre, f, ensure_ascii=False, indent=1)
    f.write('\n')

ids2 = [x['docId'] for x in livre['lessons']]
print('json :', len(ids2), 'leçons | ordre queue:', ids2[-4:])
assert ids2[idx] == 'pdf-22' and ids2[idx + 1] == '12164'

# --- registre fait foi (scripts-translate + miroir racine) ---
# état vérifié, append seulement si absent (collision docIds simples acquittée)
for chemin in (f'{CLONE}/scripts-translate/savant-registry.json',
               f'{CLONE}/savant-registry.json'):
    with open(chemin, encoding='utf-8') as f:
        reg = json.load(f)
    avant = len(reg['hand'])
    if 'pdf-22' not in reg['hand']:
        reg['hand'].append('pdf-22')
        with open(chemin, 'w', encoding='utf-8') as f:
            json.dump(reg, f, ensure_ascii=False, indent=1)
            f.write('\n')
    print(chemin.split('minhaj/')[1], ': pdf-22', 'déjà présent' if 'pdf-22' in reg['hand'] else '+ajouté', '| hand =', avant, '->', len(reg['hand']))

# --- registre IA-3 ---
CHEMIN_IA3 = f'{CLONE}/scripts-ia3/savant-registry-ia3.json'
with open(CHEMIN_IA3, encoding='utf-8') as f:
    ia3 = json.load(f)
if 'fiqh-2es/pdf-22' not in ia3['hand']:
    ia3['hand'].append('fiqh-2es/pdf-22')
with open(CHEMIN_IA3, 'w', encoding='utf-8') as f:
    json.dump(ia3, f, ensure_ascii=False, indent=1)
    f.write('\n')
print('IA-3 :', len(ia3['hand']), 'entrées')

# --- worklog-ia3.md : entrée W62 ---
ENTRÉE = """
## W62 — 2026-11-27 — IA-3 — fiqh-2es : LEÇON 22 CRÉÉE (pdf-22, « أحكام الخلع ومتعة الطلاق », pp.176-182) — troisième leçon du bloc pp.159-224

- W61 CLOSE AVANT : pdf-21 أحكام الطلاق re-poser + PUSH après recyclage sandbox (clone perdu, fichiers survivants ; commit 87277406 sur d524e184) ; CI verte ee5f4eb7 ; page en ligne vérifiée ; compteurs 1302/1806 + 1366/1870 exacts.
- LECTURE RÉELLE pp.176-182 (150 dpi ×8 + 600 dpi ×7 + tesseract ara psm6 sur 10 zones microcropées via scripts/w62-micro.py) : htmlAr 10 9xx car + htmlFr FR-seule 2x xxx car, QA double porte PASS (0 arabe, 0 marqueur), structure conforme (h1 → objectifs ×2 verbatim → intro-situation → متن → glossaire ×3 → استخلاص ×2 → التحليل 4 axes (h3 ×4, h4 ×8) → تقويم ×3 → استثمار (Mudawwana) → إعداد).
- TRANCHAGES W62 (témoins web ×2-×6 + OCR 600 dpi) : (1) titleAr tranché par أهداف ×2 : « أحكام الخلع ومتعة الطلاق » (lecture W61 « منعة الصلاق » = garble écarté) ; (2) متن pp.176-177 — « البَتَّةَ » (OCR أَلْبَةَ écarté), « حَبْلَكَ عَلَى غَارِبِكَ » ×3, « وَيُنَوَّى » (témoin vocalisé ; يُوَنَّى écarté), « أَنْ يُمْتَعَ وَلَا يُجْبَرَ » ×6 (OCR يؤمن écarté), « فَلَا مُتْعَةَ لَهَا وَلَا لِلْمُخَلَّعَةِ » ×6 (OCR منعة écarté), « عَنِ الَّتِي لَمْ يَفْرِضْ لَهَا » (×6 + citation interne tirage p.181), « هِيَ إِنْ كَانَتْ ثَيِّبًا » ×4, « طَلَاقَةٌ » ×2 (variante Risāla طَلَاقٌ consignée) ; ellipse canon élidé « وَكَذَلِكَ السَّيِّدُ فِي أُمَّتِهِ » ×4 — N.d.T. ; (3) définitions : لغة [لسان العرب بتصرف], اصطلاحا « إزالة العصمة بعوض » [المختصر الفقهي بتصرف] + ابن جزي « طلقة بائنة » [القوانين الفقهية س257 بتصرف — OCR القوائين écarté] ; شرح المصنف (بائن, تحرر كامل, المبذول مما يصح تملكه) ; (4) hadith حبيبة/امرأة ثابت بن قيس [صحيح البخاري كتاب الطلاق باب الخلع وكيف كان الطلاق منه] — garble « أُطيفه » consigné (canon أكره الكفر في الإسلام) ; (5) refs coraniques du tirage : البقرة 229 fragment (badge non confirmé — réserve), البقرة 231 fragment (réserve), النساء 19 ✓ CORRECTE, [البقرة الآية 239]→241 coquille, [241?]→236 coquille, [البقرة الآية 234]→236 coquille, [البقرة: الآية 237] ✓ ; (6) exclusions de la متعة ×5 verbatim (أ-د + هـ) ; (7) مقدار المتعة (حال الزوج + مدة الزواج) ; (8) ثالثا قبل الدخول : نصف الصداق + مفهوم « فلا شيء لها » ; رابعا وفاة : أ/ب/ج + ابن عباس « لها الصداق والميراث » [السنن الكبرى كتاب الصداق] ; (9) مقاصد الخلع verbatim (تطيبا — réserve) ; (10) الاستثمار Mudawwana verbatim — ref imprimée [المادة 120] douteuse (texte = disposition du khalʿ du Code de la famille, art. 82 probable) — N.d.T. réserve ; (11) الإعداد « العيوب التي يرد بها النكاح » → pdf-23.
- POSE : json → slot pdf-22 inséré AVANT 12164 (titleAr « أحكام الخلع ومتعة الطلاق », titleFr « Le divorce par compensation (khalʿ) et la mutʿa du divorce ») ; registre fait foi vérifié (append si absent) ; registre IA-3 → fiqh-2es/pdf-22 (36 entrées) ; compteur corpus attendu après CI : 1303/1807 ; documents savants 1367/1871.
- SUIVANT : pdf-23 (pp.183-189, عيوب النكاح/الطلاق بالعيب) … pdf-28 (pp.218-224) — 6 slots à créer ; procédure identique (REPRISE-W60 + canon-pdf22-W62).
"""
with open(f'{CLONE}/worklog-ia3.md', 'a', encoding='utf-8') as f:
    f.write(ENTRÉE)
print('worklog-ia3 : +', len(ENTRÉE), 'car (entrée W62)')
print('POSE OK')
