#!/usr/bin/env python3
"""W83 — retélécharge le شرح نظم مرتقى الوصول (DOCX via miroir HF/waqfeya) et extrait le texte.
Chaîne : aljam3.com/ar/8854/22118 → URL huggingface → DOCX → sharh.txt."""
import re, urllib.request, urllib.parse, ssl, zipfile, os

OUT = '/home/z/my-project/work/w83'
os.makedirs(OUT, exist_ok=True)
ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
hdr = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'}

def get(url, binary=False):
    r = urllib.request.Request(url, headers=hdr)
    data = urllib.request.urlopen(r, timeout=120, context=ctx).read()
    return data if binary else data.decode('utf-8', 'replace')

# 1. page aljam3 avec le viewer → URL HF
html = get('https://aljam3.com/ar/8854/22118')
urls = sorted(set(re.findall(r'https://huggingface\.co/datasets/[^"\'\s]+', html)))
u_docx = [u for u in urls if '/docx/' in u][0]
print('URL DOCX (encodée):', u_docx[:110], '…')
open(f'{OUT}/hf-raw.txt', 'w').write('\n'.join(urls))

# 2. télécharge
fn = f'{OUT}/sharh.docx'
if not (os.path.exists(fn) and os.path.getsize(fn) > 100000):
    data = get(u_docx, binary=True)
    open(fn, 'wb').write(data)
    print('DOCX:', len(data) // 1024, 'k')
else:
    print('DOCX déjà présent')

# 3. extrait le texte
z = zipfile.ZipFile(fn)
xml = z.read('word/document.xml').decode('utf-8')
out = []
for p in xml.split('</w:p>'):
    t = ''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', p)).strip()
    if t:
        out.append(t)
open(f'{OUT}/sharh.txt', 'w', encoding='utf-8').write('\n'.join(out))
print('paragraphes:', len(out), '| caractères:', sum(len(x) for x in out))
