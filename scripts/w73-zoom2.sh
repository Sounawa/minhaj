#!/bin/bash
# W73 v2 : rognages serrés (tableaux pp.204-205, en-têtes, notices ambigües) + lectures VLM
set -e
cd /tmp/tanawi3
python3 - <<'EOF'
from PIL import Image
import os
os.chdir('/tmp/tanawi3/z')
def strips(name, bands):
    im = Image.open(f'hp-{name}.jpg'); w,h = im.size
    for tag,(a,b) in bands.items():
        im.crop((0, int(h*a), w, int(h*b))).save(f'r-{name}-{tag}.jpg', quality=90)
        print(f'r-{name}-{tag}')
strips('204', {'s0':(0.14,0.24),'s1':(0.22,0.34),'s2':(0.32,0.44),'s3':(0.42,0.54),
               's4':(0.52,0.64),'s5':(0.62,0.74),'s6':(0.72,0.84),'s7':(0.82,0.95)})
strips('205', {'h':(0.02,0.13),'s0':(0.19,0.29),'s1':(0.27,0.37),'s2':(0.35,0.46),
               's3':(0.44,0.55),'s4':(0.53,0.64),'s5':(0.62,0.73)})
strips('206', {'h':(0.02,0.11)})
strips('209', {'m':(0.42,0.72),'b':(0.70,0.98)})
strips('211', {'m':(0.60,0.84)})
strips('212', {'m':(0.50,0.72)})
strips('215', {'m':(0.55,0.75)})
strips('220', {'m':(0.35,0.62)})
strips('221', {'b':(0.70,0.95)})
EOF
cd /tmp/tanawi3
mkdir -p z2-out
read_r () {
  [ -s "z2-out/$1.txt" ] && return
  z-ai vision -p "Transcris VERBATIM tout le texte arabe visible dans cette bande horizontale, ligne par ligne, sans traduction ni commentaire. Pour tout verset coranique calligraphié entre ﴿...﴾ transcris mot à mot ainsi que le numéro entre crochets [الكهف: N] exactement tel qu'imprimé. Signale chaque mot illisible par [?]." -i "z/$1.jpg" -o "z2-out/raw-$1.json" >/dev/null 2>&1
  python3 -c "
import json
try:
    d=json.load(open('z2-out/raw-$1.json'))
    t=d.get('answer') or d.get('choices',[{}])[0].get('message',{}).get('content') or json.dumps(d)[:200]
except Exception as e:
    t='ERR '+str(e)
open('z2-out/$1.txt','w').write(t)"
  echo "$1: $(wc -c < z2-out/$1.txt)"
}
for f in r-204-s0 r-204-s1 r-204-s2 r-204-s3 r-204-s4 r-204-s5 r-204-s6 r-204-s7 \
         r-205-h r-205-s0 r-205-s1 r-205-s2 r-205-s3 r-205-s4 r-205-s5 r-206-h \
         r-209-m r-209-b r-211-m r-212-m r-215-m r-220-m r-221-b; do read_r "$f"; done
