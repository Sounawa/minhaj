#!/bin/bash
# W75 : ouvrier VLM verbatim — pages $1..$2 du fascicule tafsir-3 (offset PDF=imprimé=0 vérifié)
set -u
S=$1; E=$2
mkdir -p /tmp/tanawi3/v2
cd /tmp/tanawi3
for p in $(seq $S $E); do
  n=$(printf "%03d" $p)
  out="v2/vlm-p-$n.txt"
  [ -s "$out" ] && continue
  jpg="j2/p-$n.jpg"
  for i in $(seq 1 40); do [ -f "$jpg" ] && break; sleep 15; done
  [ -f "$jpg" ] || { echo "$n missing" >> v2/missing.log; continue; }
  z-ai vision -p "Cette image est une page scannée d'un fascicule scolaire marocain en arabe (تفسير سورة الكهف, 3e année secondaire). Transcris VERBATIM tout le texte arabe visible, ligne par ligne, de haut en bas. Reproduis exactement les titres de section (أهداف الدرس, تمهيد, الشرح, شرح الآيات, أولا, ثانيا, تثبيت...) précédés d'une ligne '## ', les numéros de versets entre parenthèses ou après ۞, et le numéro de page imprimé en pied de page. Signale chaque mot illisible par [?]. N'ajoute AUCUNE traduction ni commentaire, N'INVENTE rien, ne reformule pas." -i "$jpg" -o "v2/raw-p-$n.json" >/dev/null 2>&1
  python3 -c "
import json
try:
    d=json.load(open('v2/raw-p-$n.json'))
    t=d.get('answer') or d.get('choices',[{}])[0].get('message',{}).get('content') or 'EMPTY'
except Exception as e:
    t='ERR '+str(e)
open('v2/vlm-p-$n.txt','w').write(t)"
done
echo "worker $S-$E terminé: $(ls v2/vlm-p-*.txt 2>/dev/null | wc -l) fichiers"
