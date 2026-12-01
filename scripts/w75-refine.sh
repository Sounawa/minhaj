#!/bin/bash
# W75 refine : re-lecture VLM 300 dpi des pages à [?] / contaminées ; remplace le txt seulement si le résultat est meilleur
set -u
PDF=/home/z/my-project/push-work/minhaj/content/textbooks-src/tafsir-3-thanawi_text.pdf
mkdir -p /tmp/tanawi3/v2 /tmp/tanawi3/j3
cd /tmp/tanawi3
PROMPT="Cette image est une page scannée d'un fascicule scolaire marocain en arabe (تفسير سورة الكهف, 3e année secondaire). Transcris VERBATIM tout le texte arabe visible, ligne par ligne, de haut en bas, en haute résolution. Reproduis exactement les titres de section (أهداف الدرس, تمهيد, الشرح, شرح الآيات, أولا, ثانيا, تثبيت...) précédés d'une ligne '## ', les numéros de versets entre parenthèses ou après ۞, et le numéro de page imprimé en pied de page. Lis très soigneusement chaque mot (diacritiques inclus). Signale chaque mot réellement illisible par [?]. N'ajoute AUCUNE traduction ni commentaire ni méta-texte, N'INVENTE rien, ne reformule pas."
for p in "$@"; do
  n=$(printf '%03d' $p)
  jpg="j3/p-$n.jpg"
  if [ ! -f "$jpg" ]; then
    pdftoppm -f $p -l $p -r 300 -jpeg -jpegopt quality=88 "$PDF" j3/x >/dev/null 2>&1
    mv j3/x-*.jpg "$jpg" 2>/dev/null || { echo "$n render-fail" >> v2/refine-fail.log; continue; }
  fi
  old="v2/vlm-p-$n.txt"
  [ -f "$old" ] || cp /home/z/my-project/work/w75-vlm/vlm-p-$n.txt "$old"
  ok=0
  for try in 1 2 3; do
    z-ai vision -p "$PROMPT" -i "$jpg" -o "v2/refine-p-$n.json" >/dev/null 2>&1
    if [ -s "v2/refine-p-$n.json" ]; then ok=1; break; fi
    sleep $((try * 45))
  done
  if [ $ok -eq 1 ]; then
    python3 -c "
import json
try:
    d=json.load(open('v2/refine-p-$n.json'))
    t=d.get('answer') or d.get('choices',[{}])[0].get('message',{}).get('content') or 'EMPTY'
except Exception as e:
    t='ERR '+str(e)
open('v2/new-p-$n.txt','w').write(t)"
    python3 -c "
import re
old=open('v2/vlm-p-$n.txt',encoding='utf-8').read()
new=open('v2/new-p-$n.txt',encoding='utf-8').read()
bad=lambda s: ('[?' in s) or bool(re.search(r'Actually|transcribe|EMPTY|^ERR ',s))
q=lambda s: s.count('[?')*10 + (50 if re.search(r'Actually|transcribe|Note',s) else 0) + (30 if len(s)<300 else 0) + (5 if '## ' not in s else 0) + 10*len(re.findall(r'[A-Za-zÀ-ÿ]{2,}',s))
if len(new)>200 and q(new)<q(old):
    open('v2/vlm-p-$n.txt','w',encoding='utf-8').write(new)
    print(f'$p: REMPLACE (q {q(old)}->{q(new)}, [?] {old.count(chr(91)+chr(63))}->{new.count(chr(91)+chr(63))})')
else:
    print(f'$p: garde ancien (q {q(old)}->{q(new)})')"
  else
    echo "$p FAILED (3 essais)" >> v2/refine-fail.log
    echo "$p FAILED"
  fi
  sleep 2
done
echo "refine terminé"
