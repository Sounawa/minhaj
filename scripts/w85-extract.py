#!/usr/bin/env python3
"""W85-extract : bays 376-444 du فصل الكتاب du شرح المحسي pour les leçons 176-181.
CORRECTION CLÉ par rapport à W84 : le tiret tatweel (ـ) est inclus dans le pattern des numéros
de bay — il était absent depuis W82 et masquait des bays entiers (399, 413, 424...).
Exclus (fins incertaines ou troncature OCR) : 381, 403, 405, 406, 409."""
import re, json

lines = open('/home/z/my-project/work/w83/sharh.txt', encoding='utf-8').read().split('\n')
raw = '\n'.join(lines[436:511])          # zone العموم والخصوص → المطلق والمقيد
raw = re.sub(r'\d{2,3}\s*[-–]\s*شرح نظم مرتقى الوصول إلى علم الأصول', '', raw)
raw = re.sub(r'الفصل الأول\s*:?\s*الكتاب', '', raw)
raw = re.sub(r'\s+', ' ', raw)
# le pattern inclut désormais le tiret tatweel ـ
ms = list(re.finditer(r'\b(37[6-9]|3[89][0-9]|4[0-4][0-9])\s*[-–ـ]', raw))
out = {}
for k, m in enumerate(ms):
    n = int(m.group(1))
    s, e = m.end(), ms[k+1].start() if k+1 < len(ms) else len(raw)
    t = raw[s:e].strip()
    if n not in out or len(t) > len(out[n]):
        out[n] = t
json.dump({str(k): v for k, v in out.items()},
          open('/home/z/my-project/work/w85-bays.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('bays trouvés:', len(out), '| manquants 376-444:',
      [n for n in range(376, 445) if n not in out])
