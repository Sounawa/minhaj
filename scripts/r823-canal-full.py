#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R823-b — re-scan COMPLET du canal mortgaalwsol : sauver tous les posts متن
(«قال ابن عاصم» ou *** ou ﴿) avec leur texte intégral, extraire les titres de فصل."""
import re, json, subprocess

posts = {}
cursor = 491
seen = set()
for rnd in range(30):
    url = f'https://t.me/s/mortgaalwsol?before={cursor}' if cursor else 'https://t.me/s/mortgaalwsol'
    r = subprocess.run(['curl', '-sL', '--max-time', '40', url], capture_output=True, text=True)
    h = r.stdout
    msgs = re.findall(r'data-post="mortgaalwsol/(\d+)".*?tgme_widget_message_text[^>]*>(.*?)</div>', h, re.S)
    if not msgs:
        break
    ids = [int(m[0]) for m in msgs]
    for pid, body in msgs:
        if pid in seen:
            continue
        seen.add(pid)
        txt = re.sub(r'<br/?>', '\n', body)
        txt = re.sub(r'<[^>]+>', '', txt).strip()
        if 'ابن عاصم' in txt or '***' in txt or 'فصل' in txt[:60]:
            posts[pid] = txt
    lo = min(ids)
    if lo <= 1 or len(ids) == 0:
        break
    cursor = lo

print(f'posts balayés : {len(seen)} | متن sauvés : {len(posts)}')
# titres de فصل dans les posts
fusl = {}
for pid, txt in posts.items():
    for m in re.finditer(r'(?:فصل|الفصل|باب)\s+[\u0600-\u06FF\s]{3,60}', txt[:300]):
        fusl.setdefault(m.group(0).strip()[:60], pid)
print('فصل détectés :')
for t, pid in sorted(fusl.items(), key=lambda x: x[1]):
    print(f'  id {pid}: {t}')
# recherche des sections cibles
print('--- posts évoquant المكلف/موانع/الحقوق/أفعال العباد :')
for pid in sorted(posts):
    t = posts[pid]
    if any(k in t for k in ['موانع', 'المكلف', 'أفعال العباد', 'أقسام الحقوق', 'الحقوق', 'البالغ', 'البلوغ', 'بما لا يطاق', 'ما لا يُطاق', 'ما لا يطاق']):
        print(f'  id {pid}:', ' '.join(t.split())[:180])
json.dump(posts, open('/home/z/my-project/minhaj/tr-tmp/r823-canal-all-matn.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('sauvé → tr-tmp/r823-canal-all-matn.json')
