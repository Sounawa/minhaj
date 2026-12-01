#!/bin/bash
# W73 : zooms VLM ciblés sur les zones ambigües (tables pp.203-205, noms pp.208/215/218/219)
set -e
mkdir -p /tmp/tanawi3/z
cd /tmp/tanawi3
PDF=/home/z/my-project/push-work/minhaj/content/textbooks-src/tafsir-3-thanawi_text.pdf
for p in 203 204 205 208 215 218 219; do
  pdftoppm -f $p -l $p -r 300 -jpeg -jpegopt quality=88 "$PDF" z/hp >/dev/null 2>&1
done
ls z/
python3 - <<'EOF'
from PIL import Image
import glob, os
os.chdir('/tmp/tanawi3/z')
for f in sorted(glob.glob('hp-*.jpg')):
    im = Image.open(f)
    w, h = im.size
    n = f.split('-')[1].split('.')[0]
    im.crop((0, 0, w, int(h*0.52))).save(f'crop-{n}-a.jpg', quality=88)
    im.crop((0, int(h*0.46), w, h)).save(f'crop-{n}-b.jpg', quality=88)
    print(n, w, h)
EOF
