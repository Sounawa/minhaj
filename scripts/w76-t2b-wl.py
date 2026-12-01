#!/usr/bin/env python3
"""W76 t2b : worklog lot 2 (pdf-7..14) + réserves."""
wl = '/home/z/my-project/push-work/minhaj/worklog-ia3.md'
t = open(wl, encoding='utf-8').read()
entree = ('\n- W76 tournée 2b (2026-11-30) : **lot 2 posé — pdf-7..14 (8 leçons, الحج/الأضحية/الذكاة/الكتاب والصيد), '
          'QA toutes vertes** (5860-12329 car). Corrections de lecture (crops 300 dpi + canon) : p.100 « ف_fidية »→« فَالْفِدْيَةُ » '
          '(v. 2:196 ; le fascicule étiquette « البقرة 195 » = numérotation fascicule ≠ canonique, comme W75) ; p.108 « صوف '
          'الْبِئْتِ »→« صوف الْقِطِّ » (canon الرسالة : ويُنتفع بصوف القطّ) ; p.113 « الفسريين »→« الفقَهَائِ » (mot non attesté), '
          '« مُحَلَّلٌ »→« حِلٌّ » (canon المائدة 5 ; le fascicule étiquette « آية 6 »), « مشرط »→« مشروط », « لا يستحل »→« لا '
          'يُسَلِّخِ » (lecture crop) ; p.95 = page quasi blanche du manuel (densité 0.26 %, 2 lectures VLM vides) — aucune '
          'perte. p.116 = ERREUR seed de la vague 3a, re-lue propre. **pdf-14 : le متن est titré « النص » dans le manuel '
          '(pas « المتن ») — assembleur adapté (ponctuation terminale des titres nettoyée) ; p.104/111 = pages de titre '
          'courtes (الدرس 13 / الدرس 11), normales. Incident de tournée : ma première persistance continue (ligne cp insérée '
          'dans le bloc python du refine.sh) a causé un SyntaxError — 47 lectures API perdues en écriture mais les JSONs '
          'refine-p-NN conservés → récupération complète par scripts/w76-json2txt.py (96 pages), refine.sh réparé (cp côté '
          'bash). Recyclage : les suppressions de PDFs du checkout bloquaient stash/rebase (patch too large) — solution : '
          'git restore content/textbooks-src puis rebase+push puis re-suppression. Reste : vague 4 (pp.119-170) en cours '
          '(pdf-15..19 + bornes 15/16/17/18 à vérifier : pdf-15 p.118 ✓, pdf-16 p.127 ✓, pdf-19 p.153 ✓ ; pdf-17/18 '
          'interpolations ~133/~145).\n')
open(wl, 'a', encoding='utf-8').write(entree)
print('worklog lot 2 consigné')
