#!/bin/bash
# W73 : lecture VLM verbatim des pages 200-224 du fascicule tafsir-3-thanawi_text.pdf
set -e
mkdir -p /tmp/tanawi3/j
cd /tmp/tanawi3
pdftoppm -f 200 -l 224 -r 150 -jpeg -jpegopt quality=82 /home/z/my-project/push-work/minhaj/content/textbooks-src/tafsir-3-thanawi_text.pdf j/p
ls j/ | head -3; ls j/ | wc -l
for f in j/p-*.jpg; do
  n=$(basename "$f" .jpg)
  out="vlm-${n}.txt"
  [ -s "$out" ] && continue
  z-ai vision -p "Cette image est une page scannée d'un fascicule scolaire marocain en arabe (تفسير سورة الكهف). Transcris VERBATIM tout le texte arabe visible, ligne par ligne, de haut en bas : titres de section, numéros, consignes, et pour tout tableau : décris sa structure (colonnes) puis transcris chaque cellule dans l'ordre. Signale chaque mot illisible par [?]. N'ajoute AUCUNE traduction ni commentaire, N'INVENTE rien, ne reformule pas." -i "$f" -o "raw-${n}.json" >/dev/null 2>&1
  python3 -c "
import json,sys
try:
    d=json.load(open('raw-${n}.json'))
    t=d.get('answer') or d.get('choices',[{}])[0].get('message',{}).get('content') or json.dumps(d)[:200]
except Exception as e:
    t='ERR '+str(e)
open('vlm-${n}.txt','w').write(t)"
  echo "$n: $(wc -c < vlm-${n}.txt) chars"
done
