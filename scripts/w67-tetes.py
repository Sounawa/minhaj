#!/usr/bin/env python3
"""W67 : OCR des en-têtes (bande haute) de pages du manuel tafsir-3-iadadi_text.pdf
pour repérer les titres de leçons. Usage: python3 w67-tetes.py <p1> <p2> ..."""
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

def ocr(page, y0, y1, psm='6'):
    im = Image.open(render(page)).convert('L')
    w, h = im.size
    c = im.crop((0, int(h*y0), w, int(h*y1)))
    c = ImageOps.autocontrast(c)
    cp = f'{BASE}/t{page}-{int(y0*100)}-{int(y1*100)}.png'
    c.save(cp)
    r = subprocess.run(['tesseract', cp, 'stdout', '-l', 'ara', '--psm', psm],
                       capture_output=True, text=True, timeout=240,
                       env={**os.environ, 'TESSDATA_PREFIX': TESS})
    return r.stdout

for a in sys.argv[1:]:
    page = int(a)
    txt = ocr(page, 0.01, 0.11)
    one = ' '.join(txt.split())
    print(f'p.{page}: {one[:120]}')
