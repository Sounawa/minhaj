#!/usr/bin/env python3
"""W65 : rendu 600 dpi des pages tafsir-3-iadadi_text.pdf + OCR tesseract ara par bandes.
Usage: python3 w65-ocr.py <page1> <page2> ...
Sorties : work/w65-ocr/hi-<p>.png + work/t3-p<p>.txt."""
import os, subprocess, sys

BASE = '/home/z/my-project/work/w65-ocr'
PDF = '/home/z/my-project/push-work/minhaj/content/textbooks-src/tafsir-3-iadadi_text.pdf'
TESS = '/home/z/my-project/work/tessdata'
os.makedirs(BASE, exist_ok=True)
os.environ['TESSDATA_PREFIX'] = TESS
from PIL import Image, ImageOps

def render(page):
    p = f'{BASE}/hi-{page}.png'
    if not os.path.exists(p):
        tmp = f'{BASE}/rend-{page}'
        subprocess.run(['pdftoppm', '-f', str(page), '-l', str(page), '-r', '600',
                        '-png', '-singlefile', PDF, tmp], check=True)
        os.rename(tmp + '.png', p)
    return p

def ocr(page, y0, y1, x0=0.0, x1=1.0, psm='6'):
    im = Image.open(render(page)).convert('L')
    w, h = im.size
    c = im.crop((int(w*x0), int(h*y0), int(w*x1), int(h*y1)))
    c = ImageOps.autocontrast(c)
    cp = f'{BASE}/b{page}-{int(y0*100)}-{int(y1*100)}.png'
    c.save(cp)
    r = subprocess.run(['tesseract', cp, 'stdout', '-l', 'ara', '--psm', psm],
                       capture_output=True, text=True, timeout=240,
                       env={**os.environ, 'TESSDATA_PREFIX': TESS})
    return r.stdout

BANDES = [(0.02, 0.28), (0.28, 0.5), (0.5, 0.72), (0.72, 0.98)]
for page in sys.argv[1:]:
    page = int(page)
    out = f'/home/z/my-project/work/t3-p{page}.txt'
    if os.path.exists(out):
        print('cache déjà présent:', out)
        continue
    with open(out, 'w', encoding='utf-8') as f:
        for y0, y1 in BANDES:
            f.write(f'==== bande y{y0}-{y1} ====\n')
            f.write(ocr(page, y0, y1))
            f.write('\n')
    print('écrit:', out)
