#!/usr/bin/env python3
"""W67 : OCR fin d'une zone verticale d'une page (sous-bandules, plusieurs psm).
Usage: python3 w67-fin.py <page> <y0> <y1> [psms]"""
import os, subprocess, sys

BASE = '/home/z/my-project/work/w65-ocr'
PDF = '/home/z/my-project/push-work/minhaj/content/textbooks-src/tafsir-3-iadadi_text.pdf'
TESS = '/home/z/my-project/work/tessdata'
os.environ['TESSDATA_PREFIX'] = TESS
from PIL import Image, ImageOps

page = int(sys.argv[1]); y0 = float(sys.argv[2]); y1 = float(sys.argv[3])
psms = sys.argv[4].split(',') if len(sys.argv) > 4 else ['6', '11', '4']
p = f'{BASE}/hi-{page}.png'
if not os.path.exists(p):
    tmp = f'{BASE}/rend-{page}'
    subprocess.run(['pdftoppm', '-f', str(page), '-l', str(page), '-r', '600',
                    '-png', '-singlefile', PDF, tmp], check=True)
    os.rename(tmp + '.png', p)
im = Image.open(p).convert('L')
w, h = im.size
n = 4
for i in range(n):
    a = y0 + (y1 - y0) * i / n
    b = y0 + (y1 - y0) * (i + 1) / n + 0.012
    c = im.crop((0, int(h*a), w, int(h*min(b, 1.0))))
    c = ImageOps.autocontrast(c)
    for psm in psms:
        cp = f'{BASE}/fin{page}-{int(a*1000)}-{psm}.png'
        c.save(cp)
        r = subprocess.run(['tesseract', cp, 'stdout', '-l', 'ara', '--psm', psm],
                           capture_output=True, text=True, timeout=240,
                           env={**os.environ, 'TESSDATA_PREFIX': TESS})
        t = ' '.join(r.stdout.split())
        if t:
            print(f'-- sous-b {a:.2f}-{b:.2f} psm{psm}: {t[:180]}')
