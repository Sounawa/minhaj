#!/usr/bin/env python3
"""W61 microcrop avec binarisation par canal rouge (isole les mots rouges + noir).
Usage: python3 w61-micro2.py <page> <y0p> <y1p> [x0p x1p psm mode]
mode: 'dark' (seuillage luminosité) ou 'red' (isole rouge)."""
import os, subprocess, sys

BASE = '/home/z/my-project/work/f2-w61'
TESS = '/tmp/tessdata'
os.makedirs(f'{BASE}/crops', exist_ok=True)
import numpy as np
from PIL import Image

def zone(page, y0p, y1p, x0p=0.0, x1p=1.0, psm='6', mode='dark'):
    im = Image.open(f'{BASE}/hi-{page}.png').convert('RGB')
    w, h = im.size
    box = (int(w*x0p), int(h*y0p), int(w*x1p), int(h*y1p))
    c = im.crop(box)
    a = np.asarray(c).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    if mode == 'red':
        # mots rouges : rouge dominant
        m = (r > 100) & (r > g + 30) & (r > b + 30)
        out = np.where(m, 0, 255).astype(np.uint8)
    else:
        # texte sombre (noir+rouge) sur fond clair
        lum = (0.299*r + 0.587*g + 0.114*b)
        out = np.where(lum < 150, 0, 255).astype(np.uint8)
    img = Image.fromarray(out)
    p = f'{BASE}/crops/p{page}-m2-y{int(y0p*100)}-{int(y1p*100)}-{mode}.png'
    img.save(p)
    env = dict(os.environ, TESSDATA_PREFIX=TESS)
    r2 = subprocess.run(['tesseract', p, 'stdout', '-l', 'ara', '--psm', psm],
                        capture_output=True, text=True, env=env, timeout=180)
    print(f'--- p{page} y{y0p}-{y1p} x{x0p}-{x1p} {mode} psm{psm} ---')
    print(r2.stdout.strip())
    return r2.stdout

if __name__ == '__main__':
    a = sys.argv
    zone(a[1], float(a[2]), float(a[3]),
         float(a[4]) if len(a) > 4 else 0.0, float(a[5]) if len(a) > 5 else 1.0,
         a[6] if len(a) > 6 else '6', a[7] if len(a) > 7 else 'dark')
