#!/usr/bin/env python3
"""W76 : cartographie leçons pdf-1..19 fiqh-2es → pages du manuel fiqh-2-iadadi_text.pdf."""
import subprocess, re, json

PDF = '/home/z/my-project/push-work/minhaj/content/textbooks-src/fiqh-2-iadadi_text.pdf'
txt = subprocess.run(['pdftotext', PDF, '-'], capture_output=True, text=True).stdout
pages = txt.split('\f')
print(f'pages extraites: {len(pages)}')

# titres (fragments caractéristiques, insensibles aux garbles pdftotext par variantes)
TITLES = {
    1: ['زكاة العين', 'الحرث', 'العين والحرث'],
    2: ['عروض التجارة'],
    3: ['الكبير والمال', 'المستفاد'],
    4: ['زكاة الماشية'],
    5: ['الخطاء'],
    6: ['زكاة الفطر'],
    7: ['أحكام الحج'],
    8: ['مناسك الحج'],
    9: ['تتمة'],
    10: ['الإحرام'],
    11: ['الأضحية'],
    13: ['الذكاة', 'الذكاة'],
    14: ['الكتاب والصيد', 'العقيقة'],
    15: ['الأيمان'],
    16: ['النذر'],
    17: ['أحكام الزواج'],
    18: ['المحرمات من النساء'],
    19: ['الرضا', 'الرضاع'],
}
found = {}
for pno, ptxt in enumerate(pages, 1):
    if pno > 236: break
    t = re.sub(r'\s+', '', ptxt)
    for n, frags in TITLES.items():
        if n in found: continue
        # le début de leçon = page contenant le titre + un marqueur de leçon (أهداف)
        for f in frags:
            if f in t and ('أهدافالد' in t or 'أهدافالرئيسية' in t):
                found.setdefault(n, []).append(pno)
                break
print('détections (leçon: pages candidates):')
for n in sorted(found): print(f'  pdf-{n}: {found[n]}')
json.dump({str(k): v for k, v in found.items()}, open('/tmp/w76-map.json', 'w'))
