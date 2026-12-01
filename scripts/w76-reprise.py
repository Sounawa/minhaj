#!/usr/bin/env python3
"""REPRISE : clôture W76 (fiqh-2es 19/19 en ligne)."""
wl='/home/z/my-project/work/REPRISE-W65.md'
t=open(wl,encoding='utf-8').read()
anchor='الشورى, 621-622.'
first=t.rindex(anchor)+len(anchor)
w76=('\n- **W76 tournée 3 (2026-11-30, fin) — LIVRE COMPLET : fiqh-2es 19/19 leçons arabes posées, poussées 965beff2f '
     '(CI success), VÉRIFIÉES EN LIGNE** (pdf-5/17/19 avec bascule FR/العربية + متن ✓). Résolutions finales : bornes '
     'exactes par le numéro « الدرس N » imprimé du scan (15→118, 16→127, 17→135, 18→145, 19→153) ; pdf-14 متن titré '
     '« النص » ; fixes canon (الرسالة النذر : الْمَشْيِ/الْمَدِينَةِ ; المائدة 5 : حِلٌّ ; Baqara 2:196 : فَالْفِدْيَةُ ; '
     'مدونة art.20 : وقتَ انكسار البال ; صوف القطّ) ; troncatures déclarées p.33/42/137/167 ; pages blanches du manuel '
     'p.95/134 (densité 0.2 %, lectures VLM vides = correct). Incidents gérés : le cp continu du refine.sh (v1) casse le '
     'python (SyntaxError) → récupération par w76-json2txt.py (96 JSONs) ; les patches manuels perdus au recyclage du '
     '/tmp re-appliqués (toujours copier vers work/w76-vlm immédiatement) ; stash des PDFs « patch too large » → '
     'restore+rebase+re-suppression. **W76 CLÔTURÉ — le champ arabe (html) est rempli pour TOUTES les leçons de fiqh-2es '
     '(28/28) et tafsir-tanawi-3 (29/29) et tafsir-2es (37/37) et tanawi-2 (20/20).** Compteur global inchangé : 1358/1813. '
     'Prochaines étapes possibles : W76b — cross-check fin des متن fiqh contre la Risala (Turath, identifier le book_id) ; '
     'tafsir-3es/591 ; audit doublons الشورى ; 621-622 ; les 3 collections pdf-mut23hXX restantes.')
t=t[:first]+w76+t[first:]
open(wl,'w',encoding='utf-8').write(t)
print('REPRISE W76 clôture consignée')
