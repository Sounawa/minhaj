#!/usr/bin/env python3
"""W76 cartographie v2 : localisation précise des débuts de leçons (titres imprimés)."""
import subprocess, re

PDF = '/home/z/my-project/push-work/minhaj/content/textbooks-src/fiqh-2-iadadi_text.pdf'
txt = subprocess.run(['pdftotext', PDF, '-'], capture_output=True, text=True).stdout
pages = txt.split('\f')

# fragments de titres (sans condition أهداف) — zone zakaat fin → nikāh (p.12-170)
FRAGS = [
    ('pdf-2', 'عروض التجارة'), ('pdf-2b', 'زكاة عروض'),
    ('pdf-3', 'المستفاد'), ('pdf-4', 'زكاة الماشية'), ('pdf-4b', 'ماشية'),
    ('pdf-5', 'الخطاء'), ('pdf-6', 'زكاة الفطر'), ('pdf-6b', 'فطر'),
    ('pdf-7', 'أحكام الحج'), ('pdf-7b', 'مناسك'), ('pdf-8', 'العمرة'),
    ('pdf-10', 'الإحرام'), ('pdf-11', 'الأضحية'), ('pdf-12', 'الأضحية'),
    ('pdf-13', 'الذكاة'), ('pdf-14', 'العقيقة'), ('pdf-15', 'الأيمان'),
    ('pdf-16', 'النذر'), ('pdf-17', 'أحكام الزواج'), ('pdf-18', 'المحرمات'),
    ('pdf-19', 'الرضاع'),
]
for pno, ptxt in enumerate(pages, 1):
    if pno < 12 or pno > 175: continue
    t = re.sub(r'\s+', '', ptxt)
    hits = [tag for tag, f in FRAGS if f in t]
    if hits and ('أهداف' in t or 'الدرس' in t or 'إعداد' in t):
        print(f'p.{pno}: {",".join(hits)}')
