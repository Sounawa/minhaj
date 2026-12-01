#!/usr/bin/env python3
"""W61 OCR : découpe les pages 600 dpi du fiqh-2es en bandes et OCR chaque bande (tesseract ara).
Usage: python3 w61-ocr.py [pages...]  (ex: 166 167)"""
import os, subprocess, sys, glob

BASE = '/home/z/my-project/work/f2-w61'
TESS = '/tmp/tessdata'
os.makedirs(f'{BASE}/bands', exist_ok=True)
os.makedirs(f'{BASE}/ocr', exist_ok=True)

from PIL import Image

def crop_bands(page_no, n_bands=6):
    """Découpe la page 600 dpi en n bandes horizontales (avec chevauchement 3%)."""
    src = f'{BASE}/hi-{page_no}.png'
    if not os.path.exists(src):
        print(f'ABSENT {src}'); return []
    im = Image.open(src)
    w, h = im.size
    out = []
    for i in range(n_bands):
        y0 = max(0, int(h * i / n_bands) - int(h * 0.01))
        y1 = min(h, int(h * (i + 1) / n_bands) + int(h * 0.01))
        b = f'{BASE}/bands/p{page_no}-b{i}.png'
        im.crop((0, y0, w, y1)).save(b)
        out.append(b)
    return out

def ocr(path):
    env = dict(os.environ, TESSDATA_PREFIX=TESS)
    r = subprocess.run(['tesseract', path, 'stdout', '-l', 'ara', '--psm', '4'],
                       capture_output=True, text=True, env=env, timeout=120)
    return r.stdout

def main():
    pages = sys.argv[1:] or ['166', '167']
    for p in pages:
        bands = crop_bands(p)
        txt = []
        for b in bands:
            t = ocr(b)
            txt.append(t)
        full = '\n<<<band>>>\n'.join(txt)
        with open(f'{BASE}/ocr/p{p}.txt', 'w', encoding='utf-8') as f:
            f.write(full)
        print(f'=== p{p} ===')
        print(full[:2500])
        print(f'...(longueur totale: {len(full)})')

if __name__ == '__main__':
    main()
