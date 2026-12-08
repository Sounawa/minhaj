#!/usr/bin/env python3
# W108 — rendu 300 dpi p.58-64 + demi-pages (leçon 602, الشورى 33-36)
import subprocess, os
os.makedirs('/home/z/my-project/work/w108', exist_ok=True)
subprocess.run(['pdftoppm','-f','58','-l','64','-r','300','-png',
                '/home/z/my-project/work/w107/tafsir3.pdf',
                '/home/z/my-project/work/w108/r'], check=True)
from PIL import Image
files=sorted(f for f in os.listdir('/home/z/my-project/work/w108') if f.startswith('r-') and f.endswith('.png'))
for f in files:
    p=f'/home/z/my-project/work/w108/{f}'
    im=Image.open(p); w,h=im.size
    for tag,box in [('a',(0,0,w,h//2+40)),('b',(0,h//2-40,w,h))]:
        im.crop(box).save(f'/home/z/my-project/work/w108/hp-{f[2:-4]}-{tag}.png')
    print(f, im.size)
