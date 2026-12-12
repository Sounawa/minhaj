#!/usr/bin/env python3
"""Transcriptions VLM complètes des pages 106-116 (leçon 12 taqtit-tanawi-2).
Sauvegarde chaque lecture dans pdf-work/t12/lecture-pNNN.txt (idempotent)."""
import os, sys
sys.path.insert(0, "/home/z/my-project/scripts")
from vlm import vlm

OUT = "/home/z/my-project/pdf-work/t12"
PROMPT = """Transcription COMPLÈTE et VERBATIM de cette page d'un manuel marocain de علم التوقيت (astronomie des temps de prière). Règles absolues :
- Transcrivez TOUT le texte arabe visible, ligne par ligne, dans l'ordre de lecture (de droite à gauche, haut en bas), sans rien omettre ni reformuler.
- Marquez chaque rubrique/encadré par sa ligne exacte entourée de [RUBRIQUE: ...] (ex: [RUBRIQUE: التحليل], [RUBRIQUE: تقويم مكتسباتي]).
- Les titres de bannière : [BANNIERE: ...].
- Les textes encadrés (cadres) : précédez de [CADRE: ...].
- Les références en rouge entre crochets : transcrivez-les exactement entre [ ... ].
- Les tableaux : transcrivez ligne par ligne avec | comme séparateur de cellules, en donnant d'abord le nombre de colonnes.
- Les formules mathématiques : gardez les nombres ARABES tels qu'imprimés (٤٥, ٢٣°.٢٦′ etc.), ne convertissez pas.
- Les figures : décrivez brièvement entre [FIGURE: ...] avec les étiquettes arabes visibles exactes.
- Un vers poétique : transcrivez les deux hémistiches séparés par *** si la coupe est visible.
- N'ajoutez AUCUN commentaire d'interprétation ; transcrivez seulement ce qui est imprimé.
- Terminez par une ligne [FIN PAGE]."""

pages = [int(a) for a in sys.argv[1:]] or list(range(106, 117))
for p in pages:
    out = f"{OUT}/lecture-p{p:03d}.txt"
    if os.path.exists(out) and os.path.getsize(out) > 200:
        print(f"p{p}: déjà fait", flush=True)
        continue
    img = f"{OUT}/p{p:03d}-160-{p}.png"
    txt = vlm(img, PROMPT)
    with open(out, "w", encoding="utf-8") as f:
        f.write(txt)
    print(f"p{p}: {len(txt)} car", flush=True)
print("OK")
