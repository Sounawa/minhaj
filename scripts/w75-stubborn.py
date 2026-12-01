#!/usr/bin/env python3
"""W75 stubborn : re-lit une page tenace en 2 crops 300dpi (haut/bas, recouvrement) puis
réconcile uniquement les lignes contenant [?] par recherche de la ligne la plus similaire
sans [?] dans les transcriptions de crops (difflib). Garde-fou : crops contaminés écartés."""
import json, subprocess, sys, os, re, difflib

PDF = '/home/z/my-project/push-work/minhaj/content/textbooks-src/tafsir-3-thanawi_text.pdf'
V = '/tmp/tanawi3'
PROMPT = ("Transcris VERBATIM tout le texte arabe visible dans cette image (moitié d'une page "
          "scannée d'un fascicule scolaire marocain en arabe), ligne par ligne, de haut en bas. "
          "Les titres de section sont précédés de '## '. Lis très soigneusement chaque mot. "
          "Signale chaque mot réellement illisible par [?]. AUCUNE traduction, AUCUN commentaire, "
          "N'INVENTE rien.")

def vlm(img):
    r = f'{V}/stub-{os.path.basename(img)}.json'
    subprocess.run(['z-ai', 'vision', '-p', PROMPT, '-i', img, '-o', r],
                   capture_output=True, timeout=300)
    try:
        d = json.load(open(r))
        return d.get('answer') or d.get('choices', [{}])[0].get('message', {}).get('content') or ''
    except Exception:
        return ''

def main(p):
    n = f'{p:03d}'
    jpg = f'{V}/j3/p-{n}.jpg'
    if not os.path.exists(jpg):
        subprocess.run(['pdftoppm', '-f', str(p), '-l', str(p), '-r', '300',
                        '-jpeg', '-jpegopt', 'quality=88', PDF, f'{V}/j3/x'], check=True)
        os.rename(f'{V}/j3/x-{n}.jpg' if os.path.exists(f'{V}/j3/x-{n}.jpg')
                  else f'{V}/j3/x-{int(n):d}.jpg', jpg)
    from PIL import Image
    im = Image.open(jpg)
    w, h = im.size
    a, b = f'{V}/crop-{n}-a.jpg', f'{V}/crop-{n}-b.jpg'
    im.crop((0, 0, w, int(h * 0.58))).save(a, quality=88)
    im.crop((0, int(h * 0.42), w, h)).save(b, quality=88)
    ta, tb = vlm(a), vlm(b)
    clean = lambda t: not re.search(r'Actually|transcribe|EMPTY|^ERR ', t)
    cands = []
    for t in (ta, tb):
        if t and clean(t):
            cands += [l.strip() for l in t.split('\n') if l.strip() and len(l.strip()) > 8]
    path = f'{V}/v2/vlm-p-{n}.txt'
    txt = open(path, encoding='utf-8').read()
    lines = txt.split('\n')
    rep, kept = 0, 0
    for i, ln in enumerate(lines):
        if '[?' not in ln:
            continue
        best, score = None, 0.0
        for c in cands:
            s = difflib.SequenceMatcher(None, ln, c).ratio()
            if s > score:
                best, score = c, s
        if best and score > 0.55 and '[?' not in best:
            lines[i] = best
            rep += 1
        else:
            kept += 1
    open(path, 'w', encoding='utf-8').write('\n'.join(lines))
    print(f'p.{p}: {rep} lignes corrigées, {kept} conservées ([?] restants: '
          f'{sum(l.count("[?") for l in lines)})')

if __name__ == '__main__':
    for p in sys.argv[1:]:
        main(int(p))
