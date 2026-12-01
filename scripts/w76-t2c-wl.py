#!/usr/bin/env python3
"""W76 t2c : worklog lot final (pdf-15..19) + fixes canon."""
wl = '/home/z/my-project/push-work/minhaj/worklog-ia3.md'
t = open(wl, encoding='utf-8').read()
entree = ('\n- W76 tournée 2c (2026-11-30) : **LOT FINAL posé — pdf-15..19 (5 leçons : الأيمان/النذر/الزواج/المحرمات من '
          'النساء/الرضاع) — fiqh-2es = 19/19 leçons arabes REMPLIES (html), QA 19/19 vertes** (5860-20076 car ; pdf-19 = la '
          'plus longue, 20k). **Bornes EXACTES découvertes : le manuel numérote « الدرس N » dans le scan** — الدرس 15 p.118, '
          '16 p.127, 17 p.135, 18 p.145, 19 p.153 (le fichier « thanawi » = un autre livre confirmé). Fixes canon : p.128 le '
          'متن du النذر restauré par canon الرسالة (الْمَشْيِ ×4, الْمَدِينَةِ, يَهُودِيٌّ sans lacune, اسْتِبْقَاءَ الشَّعْرِ) '
          '+ glosses (أعْلَامِ الحَجِّ, شَعْرِ الْإِنْسِ) ; p.168 « وقت [?] »→« وقتَ انكسار البال » (مدونة الأسرة المادة 20, '
          'canon légal) ; p.137 troncatures déclarées (النَّشَازَةِ, titre التَّعْلِيلُ) ; p.167 « بِأَنْنَا. [...] » '
          '(troncature) ; p.134 = page quasi blanche du manuel (0.22 % sombre, 3 lectures VLM vides) → txt vide légitime. '
          'NOTE CRITIQUE : les corrections du tour 1 (p.33 troncature, p.44 ينتوي, p.42 jonction) ont été PERDUES au '
          'recyclage du /tmp entre tours et re-appliquées ce tour — toujours copier les corrections vers work/w76-vlm '
          'immédiatement (le 1er cp continu du refine.sh couvre les pages re-lues mais pas les patches manuels). Pages '
          'administratives : p.95/134 = blanches. Reste W76b : cross-check fin des متن (Risala-Turath), pages '
          'administratives 8-9 exclues de pdf-1, compteur de leçons publiées inchangé (couche arabe déjà comptée).\n')
open(wl, 'a', encoding='utf-8').write(entree)
print('worklog lot final consigné')
