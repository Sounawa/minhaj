#!/bin/bash
# W76 transcribe : transcription VLM 300 dpi des pages du manuel fiqh-2es (fiqh-2-iadadi_text.pdf).
# Si le txt de la page existe déjà: remplace seulement si meilleur (garde q-score). Sinon: transcription initiale.
set -u
PDF=/home/z/my-project/push-work/minhaj/content/textbooks-src/fiqh-2-iadadi_text.pdf
SEED=/home/z/my-project/work/w76-vlm
mkdir -p /tmp/tanawi3-fq/v2 /tmp/tanawi3-fq/j3 "$SEED"
cd /tmp/tanawi3-fq
PROMPT="Cette image est une page scannée d'un manuel scolaire marocain de fiqh malikite (2e année du cycle traditionnel, source: رسالة ابن أبي زيد القيرواني). Transcris VERBATIM tout le texte arabe visible, ligne par ligne, de haut en bas, en haute résolution. Reproduis exactement les titres de section (أهداف الدرس, نص الدرس, المتن, الشرح, الفهم, لغة, أصطلاحا, المسائل, أحكام, التمرين, النشاط, التقويم, إعداد قبلي...) précédés d'une ligne '## '. Le متن الرسالة cité en guillemets « » doit être transcrit MOT POUR MOT avec ses diacritiques. Lis très soigneusement chaque mot (diacritiques inclus). Signale chaque mot réellement illisible par [?]. N'ajoute AUCUNE traduction ni commentaire ni méta-texte, N'INVENTE rien, ne reformule pas."
for p in "$@"; do
  n=$(printf '%03d' $p)
  jpg="j3/p-$n.jpg"
  if [ ! -f "$jpg" ]; then
    pdftoppm -f $p -l $p -r 300 -jpeg -jpegopt quality=88 "$PDF" j3/x >/dev/null 2>&1
    mv j3/x-*.jpg "$jpg" 2>/dev/null || { echo "$n render-fail" >> v2/refine-fail.log; continue; }
  fi
  old="v2/vlm-p-$n.txt"
  if [ ! -f "$old" ]; then
    if [ -f "$SEED/vlm-p-$n.txt" ]; then cp "$SEED/vlm-p-$n.txt" "$old"; else echo 'ERREUR seed' > "$old"; fi
  fi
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
open('v2/new-p-$n.txt','w',encoding='utf-8').write(t)"
    python3 -c "
import re
old=open('v2/vlm-p-$n.txt',encoding='utf-8').read()
new=open('v2/new-p-$n.txt',encoding='utf-8').read()
q=lambda s: s.count('[?')*10 + (50 if re.search(r'Actually|transcribe|Note',s) else 0) + (30 if len(s)<300 else 0) + (5 if '## ' not in s else 0) + 10*len(re.findall(r'[A-Za-zÀ-ÿ]{2,}',s)) + (100 if s.startswith('ERREUR') else 0)
if len(new)>200 and q(new)<q(old):
    open('v2/vlm-p-$n.txt','w',encoding='utf-8').write(new)
    print(f'$p: REMPLACE (q {q(old)}->{q(new)}, [?] {old.count(chr(91)+chr(63))}->{new.count(chr(91)+chr(63))})')
else:
    print(f'$p: garde ancien (q {q(old)}->{q(new)})')"
  cp -f "v2/vlm-p-$n.txt" "/home/z/my-project/work/w76-vlm/vlm-p-$n.txt" 2>/dev/null
  else
    echo "$p FAILED (3 essais)" >> v2/refine-fail.log
    echo "$p FAILED"
  fi
  sleep 2
done
echo "transcription terminée"
