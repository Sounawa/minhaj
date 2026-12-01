#!/bin/bash
# W75 v2 : ouvrier VLM séquentiel avec retries/backoff (le parallélisme déclenche des rejets API)
set -u
S=$1; E=$2
mkdir -p /tmp/tanawi3/v2
cd /tmp/tanawi3
PROMPT="Cette image est une page scannée d'un fascicule scolaire marocain en arabe (تفسير سورة الكهف, 3e année secondaire). Transcris VERBATIM tout le texte arabe visible, ligne par ligne, de haut en bas. Reproduis exactement les titres de section (أهداف الدرس, تمهيد, الشرح, شرح الآيات, أولا, ثانيا, تثبيت...) précédés d'une ligne '## ', les numéros de versets entre parenthèses ou après ۞, et le numéro de page imprimé en pied de page. Signale chaque mot illisible par [?]. N'ajoute AUCUNE traduction ni commentaire, N'INVENTE rien, ne reformule pas."
for p in $(seq $S $E); do
  n=$(printf '%03d' $p)
  out="v2/vlm-p-$n.txt"
  if [ -s "$out" ] && ! head -c 4 "$out" | grep -q "EMPTY\|ERR "; then continue; fi
  jpg="j2/p-$n.jpg"
  [ -f "$jpg" ] || { echo "$n missing" >> v2/missing.log; continue; }
  ok=0
  for try in 1 2 3; do
    z-ai vision -p "$PROMPT" -i "$jpg" -o "v2/raw-p-$n.json" >/dev/null 2>&1
    if [ -s "v2/raw-p-$n.json" ]; then ok=1; break; fi
    sleep $((try * 45))
  done
  if [ $ok -eq 1 ]; then
    python3 -c "
import json
try:
    d=json.load(open('v2/raw-p-$n.json'))
    t=d.get('answer') or d.get('choices',[{}])[0].get('message',{}).get('content') or 'EMPTY'
except Exception as e:
    t='ERR '+str(e)
open('v2/vlm-p-$n.txt','w').write(t)"
    echo "$n ok $(wc -c < v2/vlm-p-$n.txt)"
  else
    echo "FAILED-$n" >> v2/failed.log
    echo "$n FAILED (3 essais)"
  fi
  sleep 3
done
echo "worker2 $S-$E terminé"
