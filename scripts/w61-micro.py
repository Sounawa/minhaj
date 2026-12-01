#!/usr/bin/env python3
"""W61 microcrops ciblés : zones précises des pages 600 dpi + OCR tesseract ara.
Usage: python3 w61-micro.py <page> <y0_pct> <y1_pct> [x0_pct x1_pct psm]"""
import os, subprocess, sys

BASE = '/home/z/my-project/work/f2-w61'
TESS = '/tmp/tessdata'
os.makedirs(f'{BASE}/crops', exist_ok=True)
from PIL import Image, ImageOps, ImageFilter

def zone(page, y0p, y1p, x0p=0.0, x1p=1.0, psm='6'):
    im = Image.open(f'{BASE}/hi-{page}.png').convert('L')
    w, h = im.size
    box = (int(w*x0p), int(h*y0p), int(w*x1p), int(h*y1p))
    c = im.crop(box)
    # prétraitement léger : autocontraste
    c = ImageOps.autocontrast(c)
    p = f'{BASE}/crops/p{page}-y{int(y0p*100)}-{int(y1p*100)}x{int(x0p*100)}-{int(x1p*100)}.png'
    c.save(p)
    env = dict(os.environ, TESSDATA_PREFIX=TESS)
    r = subprocess.run(['tesseract', p, 'stdout', '-l', 'ara', '--psm', psm],
                       capture_output=True, text=True, env=env, timeout=180)
    print(f'--- p{page} y{y0p}-{y1p} x{x0p}-{x1p} psm{psm} ---')
    print(r.stdout.strip())
    return r.stdout

if __name__ == '__main__':
    a = sys.argv
    zone(a[1], float(a[2]), float(a[3]),
         float(a[4]) if len(a) > 4 else 0.0, float(a[5]) if len(a) > 5 else 1.0,
         a[6] if len(a) > 6 else '6')
