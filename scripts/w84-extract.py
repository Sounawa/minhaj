#!/usr/bin/env python3
"""W84-extract : bays du matn (312-375) du فصل الكتاب du شرح المحسي pour les leçons 170-175.
Méthode W82/W83 : nettoyage des en-têtes de page + découpe sur les numéros de bay, vérification manuelle après."""
import re, json

lines = open('/home/z/my-project/work/w83/sharh.txt', encoding='utf-8').read().split('\n')
raw = '\n'.join(lines[384:440])          # zone القرآن→القراءات→المحكم→المبين→البيان (bays 312-375)
raw = re.sub(r'\d{2,3}\s*[-–]\s*شرح نظم مرتقى الوصول إلى علم الأصول', '', raw)
raw = re.sub(r'الفصل الأول\s*:?\s*الكتاب', '', raw)
raw = re.sub(r'\s+', ' ', raw)
ms = list(re.finditer(r'\b(3[0-7][0-9])\s*[-–]', raw))
out = {}
for k, m in enumerate(ms):
    s, e = m.end(), ms[k+1].start() if k+1 < len(ms) else len(raw)
    out[int(m.group(1))] = raw[s:e].strip()
json.dump({str(k): v for k, v in out.items()},
          open('/home/z/my-project/work/w83/bays-kitab.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('bays trouvés:', sorted(out))
print('manquants 312-375:', [n for n in range(312, 376) if n not in out])
for n in sorted(out):
    print(f'{n}| {out[n][:150]}')
