#!/usr/bin/env python3
"""W76 t2 : consigne worklog reprise pdf-5/correction pdf-4."""
wl = '/home/z/my-project/push-work/minhaj/worklog-ia3.md'
t = open(wl, encoding='utf-8').read()
entree = ('\n- W76 tournée 2 (2026-11-30) : pdf-5 posée (8247 car — le متن du cours = le passage الخلطة « وكل خليطين… » '
          'pp.42-43 du scan, attribué à pdf-5 car le htmlFr pdf-4 (texte du cours) ne contient pas khaliṭān ; l\'analyse '
          'الخطاء = pp.44-49). **Correction pdf-4** : régénérée SANS le متن الخلطة (8963 car) pour la cohérence ar/fr — le '
          'html posé au lot 1 incluait par erreur les pages 42-43. Assembleur modifié : régénère toujours les fichiers '
          'work/w76 (le pose protège le JSON). Recyclage sandbox : vague 2 (57-75) récupérée depuis /tmp et persistée '
          'work/w76-vlm/ (70 pages) ; disque libéré (caches W61-63, PDFs textbooks non utilisés) → 1.8G.\n')
open(wl, 'a', encoding='utf-8').write(entree)
print('worklog consigné')
