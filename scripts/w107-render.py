#!/usr/bin/env python3
# W107 — rendu 300 dpi p.47-58 + demi-pages (leçons 600-601)
import subprocess, os
from PIL import Image
os.makedirs('/home/z/my-project/work/w107', exist_ok=True)
subprocess.run(['pdftoppm','-f','47','-l','58','-r','300','-png',
                '/home/z/my-project/work/w107/tafsir3.pdf',
                '/home/z/my-project/work/w107/q'], check=True)
files=sorted(f for f in os.listdir('/home/z/my-project/work/w107') if f.startswith('q-') and f.endswith('.png'))
for f in files:
    p=f'/home/z/my-project/work/w107/{f}'
    im=Image.open(p); w,h=im.size
    for tag,box in [('a',(0,0,w,h//2+40)),('b',(0,h//2-40,w,h))]:
        im.crop(box).save(f'/home/z/my-project/work/w107/hp-{f[2:-4]}-{tag}.png')
    print(f, im.size)
